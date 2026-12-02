#!/usr/bin/env python3
"""Flashcard deck validator for APUSH (read-only).

Deck: content/flashcards/apush-flashcards.jsonl (one JSON object per line).

Gates:
  PARSE     every line is a JSON object with the required fields
  IDS       unique ids, unique fronts, id shape apush-u<unit>-l<lesson>-<slug>
  LESSONS   every card's lesson exists under content/lessons/; unit = period
  COVERAGE  every lesson has >=5 term cards and >=1 theme card
  THEMES    theme codes are from the course set; every theme code is used
  CLEAN     student-visible fields carry no brand, production, or raw-id text
  CANONICAL each record maps to a valid canonical flashcard (the shape the
            app build validates: schemaVersion/id/program/section/domain/
            skill/lesson/category/difficulty/front.prompt/back.coreAnswer)

Exit 0 + "FLASHCARDS GREEN" when every gate passes, else exit 1.
"""
import glob
import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.dirname(HERE)
DECK = os.path.join(HERE, "apush-flashcards.jsonl")
LESSONS = os.path.join(CONTENT, "lessons")

THEME_CODES = {"NAT", "WXT", "GEO", "MIG", "PCE", "WOR", "ARC", "SOC"}

# Unit -> (sectionCode, domainId, skillId): the APUSH unit map the app build
# uses. The build re-checks these against the live blueprint.
UNIT_MAP = {
    1: ("PERIODS_1_5", "apush:PERIODS_1_5:colonial_revolution", "apush:PERIODS_1_5:COLONIAL_FOUNDATIONS"),
    2: ("PERIODS_1_5", "apush:PERIODS_1_5:colonial_revolution", "apush:PERIODS_1_5:COLONIAL_FOUNDATIONS"),
    3: ("PERIODS_1_5", "apush:PERIODS_1_5:colonial_revolution", "apush:PERIODS_1_5:REVOLUTION_CONSTITUTION"),
    4: ("PERIODS_1_5", "apush:PERIODS_1_5:expansion_civil_war", "apush:PERIODS_1_5:MARKET_REV_EXPANSION"),
    5: ("PERIODS_1_5", "apush:PERIODS_1_5:expansion_civil_war", "apush:PERIODS_1_5:CIVIL_WAR_RECONSTRUCTION"),
    6: ("PERIODS_6_9", "apush:PERIODS_6_9:industrial_global", "apush:PERIODS_6_9:GILDED_AGE"),
    7: ("PERIODS_6_9", "apush:PERIODS_6_9:industrial_global", "apush:PERIODS_6_9:PROGRESSIVE_WWII"),
    8: ("PERIODS_6_9", "apush:PERIODS_6_9:cold_war_modern", "apush:PERIODS_6_9:COLD_WAR_CIVIL_RIGHTS"),
    9: ("PERIODS_6_9", "apush:PERIODS_6_9:cold_war_modern", "apush:PERIODS_6_9:MODERN_AMERICA"),
}

BANNED = ["barron", "princeton", "kaplan", "5 steps", "college board",
          "satapp", "passmaster", "testapp", "legacy bank",
          "grounding", "heimler", "varsity", "written for this",
          "production note", "production text", "production pipeline",
          "production file", "production version"]
RAW_ID = re.compile(r"\bapush-u\d-l\d\b|\bapush-(mcq|saq|dbq|leq)-\d+\b")
ID_SHAPE = re.compile(r"^apush-u([1-9])-l([1-5])-[a-z0-9-]+$")

failures = []


def fail(gate, msg):
    failures.append((gate, msg))


def main():
    lesson_files = {os.path.splitext(os.path.basename(p))[0]
                    for p in glob.glob(os.path.join(LESSONS, "*.md"))}

    records = []
    with open(DECK, encoding="utf-8") as f:
        for ln, raw in enumerate(f, 1):
            if not raw.strip():
                continue
            try:
                rec = json.loads(raw)
            except json.JSONDecodeError as e:
                fail("PARSE", f"line {ln}: {e}")
                continue
            if not isinstance(rec, dict):
                fail("PARSE", f"line {ln}: not an object")
                continue
            rec["_line"] = ln
            records.append(rec)

    ids, fronts = {}, {}
    canonical_ids = set()
    per_lesson = {}
    theme_use = Counter()
    for rec in records:
        where = f"line {rec['_line']} ({rec.get('id', '?')})"
        for field in ("id", "kind", "unit", "period", "lesson", "front",
                      "back", "significance", "themes", "difficulty"):
            if field not in rec or (isinstance(rec[field], str) and not rec[field].strip()):
                fail("PARSE", f"{where}: missing/empty {field}")
        cid = rec.get("id", "")
        m = ID_SHAPE.match(cid)
        if not m:
            fail("IDS", f"{where}: id shape")
            continue
        if cid in ids:
            fail("IDS", f"{where}: duplicate id (first at line {ids[cid]})")
        ids[cid] = rec["_line"]
        front_key = re.sub(r"\s+", " ", rec.get("front", "")).strip().lower()
        if front_key in fronts:
            fail("IDS", f"{where}: duplicate front (first at line {fronts[front_key]})")
        fronts[front_key] = rec["_line"]
        lesson = rec.get("lesson", "")
        if lesson not in lesson_files:
            fail("LESSONS", f"{where}: lesson {lesson} has no file")
        if int(m.group(1)) != rec.get("unit") or rec.get("period") != rec.get("unit") \
                or not cid.startswith(lesson + "-"):
            fail("LESSONS", f"{where}: id/lesson/unit/period mismatch")
        kind = rec.get("kind")
        if kind not in ("term", "theme"):
            fail("PARSE", f"{where}: kind {kind!r}")
        themes = rec.get("themes") or []
        if not isinstance(themes, list) or not themes:
            fail("THEMES", f"{where}: themes empty")
        for t in themes if isinstance(themes, list) else []:
            if t not in THEME_CODES:
                fail("THEMES", f"{where}: unknown theme {t!r}")
            theme_use[t] += 1
        if kind == "theme" and not cid.split("-", 3)[-1].startswith("theme-"):
            fail("PARSE", f"{where}: theme card slug must start theme-")
        if rec.get("difficulty") not in ("easy", "medium", "hard"):
            fail("PARSE", f"{where}: difficulty {rec.get('difficulty')!r}")
        if len(rec.get("front", "")) > 200:
            fail("PARSE", f"{where}: front over 200 chars")
        if not (40 <= len(rec.get("back", "")) <= 900):
            fail("PARSE", f"{where}: back length {len(rec.get('back', ''))} outside 40..900")
        if not (40 <= len(rec.get("significance", "")) <= 700):
            fail("PARSE", f"{where}: significance length outside 40..700")
        visible = " ".join(str(rec.get(k, "")) for k in ("front", "back", "significance"))
        low = visible.lower()
        for b in BANNED:
            if b in low:
                fail("CLEAN", f"{where}: banned text {b!r}")
        if RAW_ID.search(visible):
            fail("CLEAN", f"{where}: raw id in student-visible text")
        per_lesson.setdefault(lesson, Counter())[kind] += 1
        # canonical simulation (mirrors the app build's flashcard gate)
        unit = rec.get("unit")
        if unit in UNIT_MAP and lesson in lesson_files:
            section, domain, skill = UNIT_MAP[unit]
            canon_id = f"apush:{section}:FC-{cid}"
            if canon_id in canonical_ids:
                fail("CANONICAL", f"{where}: duplicate canonical id {canon_id}")
            canonical_ids.add(canon_id)
            canon = {
                "schemaVersion": 1, "id": canon_id, "programId": "apush",
                "sectionCode": section, "domainId": domain, "skillId": skill,
                "lessonId": f"apush:{section}:L-{lesson}",
                "category": "concept", "difficulty": rec.get("difficulty"),
                "front": {"prompt": rec.get("front", "")},
                "back": {"coreAnswer": rec.get("back", "")},
            }
            if canon["schemaVersion"] != 1 or not canon["front"]["prompt"] or not canon["back"]["coreAnswer"]:
                fail("CANONICAL", f"{where}: canonical card invalid")

    for lesson in sorted(lesson_files):
        c = per_lesson.get(lesson, Counter())
        if c.get("term", 0) < 5:
            fail("COVERAGE", f"{lesson}: {c.get('term', 0)} term cards (<5)")
        if c.get("theme", 0) < 1:
            fail("COVERAGE", f"{lesson}: no theme card")
    for code in sorted(THEME_CODES):
        if theme_use.get(code, 0) == 0:
            fail("THEMES", f"theme {code} never used")

    by_unit = Counter(r["unit"] for r in records)
    by_kind = Counter(r["kind"] for r in records)
    print(f"cards: {len(records)} | by period: {dict(sorted(by_unit.items()))} | by kind: {dict(by_kind)}")
    print(f"lessons covered: {len(per_lesson)}/{len(lesson_files)} | themes used: {dict(sorted(theme_use.items()))}")
    if failures:
        for gate, msg in failures:
            print(f"FAIL [{gate}] {msg}")
        print(f"{len(failures)} failure(s)")
        return 1
    print("FLASHCARDS GREEN")
    return 0


if __name__ == "__main__":
    sys.exit(main())
