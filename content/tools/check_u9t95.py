#!/usr/bin/env python3
"""Self-check for Topic 9.5 files: difficulty, keys, lengths, tells, figures."""
import json, os, re, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QDIR = os.path.join(ROOT, "questions")
POOL = os.path.expanduser("~/workspace/apush/assets/images")
IDS = [f"apush-mcq-{n:04d}" for n in range(2939, 2958)] + \
      [f"apush-saq-{n:04d}" for n in range(287, 292)] + \
      [f"apush-leq-{n:04d}" for n in range(96, 98)]
BANNED = [r"\btrap\b", r"\btraps\b", r"trick question", r"\bgotcha\b", r"fall for",
          r"designed to catch", r"don't be fooled", r"watch out for", r"!"]
ABBR = re.compile(r"\b(U\.S\.|e\.g\.|i\.e\.|Dr\.|Mr\.|Mrs\.|Sen\.|Rep\.)")

def sentences(t):
    t = ABBR.sub(lambda m: m.group(0).replace(".", "\x00"), t)
    return [s.strip() for s in re.split(r"[.!?]\s+", t.replace("\x00", ".")) if s.strip()]

fails = []
def fail(m):
    fails.append(m)

mcqs = []
for qid in IDS:
    q = json.load(open(os.path.join(QDIR, qid + ".json"), encoding="utf-8"))
    if q["type"] == "mcq":
        mcqs.append(q)
    # figures resolve
    for fig in q.get("figures") or []:
        if not os.path.isfile(os.path.join(POOL, fig["file"])):
            fail(f"{qid}: figure missing {fig['file']}")
        if len(fig["caption"].split()) > 35:
            fail(f"{qid}: caption {len(fig['caption'].split())}w > 35")
    # tone + paragraphs over all own prose (skip stimulus text = source)
    def scan(text, where):
        if not isinstance(text, str):
            return
        for pat in BANNED:
            if re.search(pat, text, re.I):
                fail(f"{qid} {where}: banned {pat!r}")
        for blk in re.split(r"\n\s*\n|\n", text):
            if len(blk.split()) > 90:
                fail(f"{qid} {where}: block {len(blk.split())}w > 90: {blk[:60]!r}")
    if q["type"] == "mcq":
        scan(q["stem"], "stem")
        for o in q["options"]:
            scan(o["text"], f"option {o['key']}")
            scan(o.get("misconception", ""), f"misc {o['key']}")
        for k, v in q["rationales"].items():
            scan(v, f"rationale {k}")
        # key note sentences
        key = q["answerKey"]
        n = len(sentences(q["rationales"][key]))
        if not (1 <= n <= 3):
            fail(f"{qid}: key note {n} sentences (want 1-3)")
        for bad in ("Correct.", "By definition", "This is the correct answer"):
            if q["rationales"][key].startswith(bad):
                fail(f"{qid}: key note banned opener {bad!r}")
        # general length
        g = len(q["rationales"]["general"].split())
        qw = len(q["stem"].split()) + sum(len(o["text"].split()) for o in q["options"]) \
            + len((q["stimulus"].get("text") or "").split())
        if not (60 <= g <= 120):
            fail(f"{qid}: general {g}w outside 60-120")
        if not g < qw:
            fail(f"{qid}: general {g}w NOT shorter than question {qw}w")
        if "Remember:" not in q["rationales"]["general"]:
            fail(f"{qid}: general missing Remember:")
        # option lengths: key not sole longest by >1 word
        lens = {o["key"]: len(o["text"].split()) for o in q["options"]}
        mx = max(lens.values())
        if lens[key] == mx and mx - sorted(lens.values())[-2] > 1:
            fail(f"{qid}: key sole longest by {mx - sorted(lens.values())[-2]}: {lens}")
        print(f"{qid} diff={q['difficulty']} key={key} general={g}w qwords={qw}w optlens={lens} keysent={n}")
    elif q["type"] == "saq":
        for p in q["parts"]:
            ns = len(sentences(p["modelAnswer"]))
            if not (2 <= ns <= 4):
                fail(f"{qid} part {p['part']}: modelAnswer {ns} sentences (want 2-4)")
            scan(p["modelAnswer"], f"part {p['part']} model")
            scan(p["prompt"], f"part {p['part']} prompt")
        print(f"{qid} slot={q['saq_slot']} kindsent={[len(sentences(p['modelAnswer'])) for p in q['parts']]}")
    elif q["type"] == "leq":
        for blk in q["modelOutline"].split("\n"):
            if len(blk.split()) > 90:
                fail(f"{qid}: outline block {len(blk.split())}w > 90")
        scan(q["prompt"], "prompt")
        scan(q["modelOutline"], "outline")
        print(f"{qid} rubric={sum(r['points'] for r in q['rubric'])} outline_words={len(q['modelOutline'].split())}")

diff = Counter(q["difficulty"] for q in mcqs)
keys = Counter(q["answerKey"] for q in mcqs)
print("difficulty (2=easy,3=med,4=hard):", dict(sorted(diff.items())))
print("keys:", dict(sorted(keys.items())), "n=", len(mcqs))
for k, v in keys.items():
    if not (0.10 <= v / len(mcqs) <= 0.40):
        fail(f"key {k} share {v/len(mcqs):.0%} outside 10-40%")
sets = Counter(q["stimulus_set"] for q in mcqs)
print("sets:", dict(sets))
for s, n in sets.items():
    if not (2 <= n <= 5):
        fail(f"set {s}: {n} questions")
print("FAILS:", len(fails))
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
