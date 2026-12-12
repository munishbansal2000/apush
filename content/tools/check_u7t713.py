#!/usr/bin/env python3
"""Self-check for APUSH U7 Topic 7.13 (MCQ 2353-2382, SAQ 0229-0230,
DBQ 0082, LEQ 0076). Reports counts; exits 1 on any failure."""
import json, os, re, sys
from collections import Counter, defaultdict

QDIR = os.path.expanduser("~/workspace/apush/build/passmaster/questions")
POOL = os.path.expanduser("~/workspace/apush/assets/images")
fails, notes = [], []

def fail(m):
    fails.append(m)

def wc(s):
    return len(str(s or "").split())

def nsent(s):
    return len([x for x in re.split(r"[.!?]\s+", str(s or "").strip()) if x.strip()])

BANNED = [r"\btrap\b", r"trick question", r"\bgotcha\b", r"fall for",
          r"designed to catch", r"don't be fooled", r"watch out for"]
mcqs, saqs, dbqs, leqs = [], [], [], []
for n in range(2353, 2383):
    mcqs.append(json.load(open(f"{QDIR}/apush-mcq-{n}.json")))
for n in (229, 230):
    saqs.append(json.load(open(f"{QDIR}/apush-saq-{n:04d}.json")))
dbqs.append(json.load(open(f"{QDIR}/apush-dbq-0082.json")))
leqs.append(json.load(open(f"{QDIR}/apush-leq-0076.json")))
allq = mcqs + saqs + dbqs + leqs
print(f"files: {len(allq)} (MCQ {len(mcqs)}, SAQ {len(saqs)}, DBQ {len(dbqs)}, LEQ {len(leqs)})")

for q in allq:
    if q.get("status") != "draft":
        fail(f"{q['id']}: status {q.get('status')}")
    if q.get("topics") != ["7.13"]:
        fail(f"{q['id']}: topics {q.get('topics')}")
    if q.get("lesson") != "apush-u7-l5":
        fail(f"{q['id']}: lesson {q.get('lesson')}")
    if q.get("unit") != 7:
        fail(f"{q['id']}: unit {q.get('unit')}")

test = sorted(q["id"] for q in mcqs if q.get("pool") == "test")
print("test MCQs:", test)
if test != ["apush-mcq-2357", "apush-mcq-2363", "apush-mcq-2369",
            "apush-mcq-2375", "apush-mcq-2381"]:
    fail(f"test pool mismatch: {test}")

diff = Counter(q["difficulty"] for q in mcqs)
print("difficulty (2=easy,3=med,4=hard):", dict(sorted(diff.items())))
keys = Counter(q["answerKey"] for q in mcqs)
print("key distribution:", dict(sorted(keys.items())), "n=", sum(keys.values()))
for pos in "ABCD":
    if not (0.10 <= keys[pos] / 30 <= 0.40):
        fail(f"key {pos} share out of bounds: {keys[pos]}/30")

# stimulus sets
sets = defaultdict(list)
for q in mcqs:
    if q.get("stimulus_set"):
        sets[q["stimulus_set"]].append(q)
for name, qs in sorted(sets.items()):
    if not (2 <= len(qs) <= 5):
        fail(f"set {name}: {len(qs)} questions")
    texts = {json.dumps(q["stimulus"], sort_keys=True) for q in qs}
    if len(texts) != 1:
        fail(f"set {name}: stimulus text not byte-identical")
    print(f"set {name}: {len(qs)} Qs {[q['id'][-4:] for q in qs]}")
if len(sets) != 10:
    fail(f"expected 10 sets, got {len(sets)}")
singles = [q["id"] for q in mcqs if not q.get("stimulus_set")]
if singles:
    fail(f"MCQs without stimulus_set: {singles}")

for q in mcqs:
    stem, opts = q["stem"], q["options"]
    if re.search(r"\b(NOT|EXCEPT|LEAST)\b", stem):
        fail(f"{q['id']}: NOT/EXCEPT/LEAST stem")
    if wc(stem) > 90:
        fail(f"{q['id']}: stem {wc(stem)}w > 90")
    ow = [wc(o["text"]) for o in opts]
    srt = sorted(ow, reverse=True)
    if srt[0] - srt[1] > 1:
        fail(f"{q['id']}: option sole-longest by {srt[0]-srt[1]}w: {ow} key={q['answerKey']}")
    for o in opts:
        t = o["text"]
        if t and t[0].isalpha() and not t[0].isupper():
            fail(f"{q['id']} option {o['key']}: not capitalized")
        if o["key"] == q["answerKey"]:
            if "misconception" in o:
                fail(f"{q['id']}: key carries misconception")
        else:
            if len(o.get("misconception", "")) < 10:
                fail(f"{q['id']} option {o['key']}: misconception too short")
    r = q["rationales"]
    if nsent(r[q["answerKey"]]) not in (1, 2, 3):
        fail(f"{q['id']}: key note {nsent(r[q['answerKey']])} sentences")
    for k in "ABCD":
        lines = [l for l in str(r.get(k, "")).split("\n") if l.strip()]
        if len(lines) > 2:
            fail(f"{q['id']}: rationale {k} is {len(lines)} lines")
        if len(str(r.get(k, "")).strip()) < 25:
            fail(f"{q['id']}: rationale {k} too short")
        for blk in str(r.get(k, "")).split("\n"):
            if wc(blk) > 90:
                fail(f"{q['id']}: rationale {k} block >90w")
    g = str(r.get("general", ""))
    gw = wc(g)
    if not (60 <= gw <= 120):
        fail(f"{q['id']}: general {gw}w not in 60-120")
    qw = wc(stem) + sum(ow) + wc(q.get("stimulus", {}).get("text", ""))
    if gw >= qw:
        fail(f"{q['id']}: general {gw}w >= question {qw}w")
    if "Remember:" not in g:
        fail(f"{q['id']}: general lacks Remember line")
    if q.get("stimulus") is None:
        fail(f"{q['id']}: missing stimulus")
    for fig in q.get("figures", []):
        if not os.path.isfile(os.path.join(POOL, fig["file"])):
            fail(f"{q['id']}: figure file missing {fig['file']}")
        if len(fig.get("alt", "")) < 20:
            fail(f"{q['id']}: figure alt too short")
        if wc(fig.get("caption", "")) > 35:
            fail(f"{q['id']}: figure caption >35w")
    # tone + blocks across own prose (stimulus text exempt as source)
    for where, text in [("stem", stem), ("general", g)] + \
            [(f"option {o['key']}", o["text"]) for o in opts] + \
            [(f"rationale {k}", r.get(k, "")) for k in "ABCD"] + \
            [(f"misconception {o['key']}", o.get("misconception", "")) for o in opts]:
        for pat in BANNED:
            if re.search(pat, str(text), re.I):
                fail(f"{q['id']} {where}: banned tone {pat!r}")
    for blk in re.split(r"\n\s*\n|\n", g):
        if wc(blk) > 90:
            fail(f"{q['id']}: general block >90w")

for q in saqs:
    if q.get("saq_slot") not in (1, 2, 3):
        fail(f"{q['id']}: bad saq_slot")
    if q.get("stimulus_set") is not None:
        fail(f"{q['id']}: saq stimulus_set must be null")
    if len(q.get("parts", [])) != 3:
        fail(f"{q['id']}: not 3 parts")
    for p in q.get("parts", []):
        n = nsent(p.get("modelAnswer", ""))
        if not (2 <= n <= 4):
            fail(f"{q['id']} part {p['part']}: modelAnswer {n} sentences")
        if len(str(p.get("modelAnswer", ""))) < 30:
            fail(f"{q['id']} part {p['part']}: modelAnswer too short")
        if sum(s.get("points", 0) for s in p.get("scoring", [])) != 1:
            fail(f"{q['id']} part {p['part']}: scoring != 1")
    if q.get("totalPoints") != 3:
        fail(f"{q['id']}: totalPoints != 3")

for q in dbqs:
    if len(q.get("documents", [])) != 7:
        fail(f"{q['id']}: {len(q.get('documents', []))} documents")
    if sum(r.get("points", 0) for r in q.get("rubric", [])) != 7:
        fail(f"{q['id']}: rubric != 7")
    if q.get("totalPoints") != 7:
        fail(f"{q['id']}: totalPoints != 7")
    if not isinstance(q.get("modelOutline"), str) or len(q["modelOutline"]) < 30:
        fail(f"{q['id']}: modelOutline too short / not a string")
    for d in q.get("documents", []):
        if len(str(d.get("sourcing", ""))) < 10:
            fail(f"{q['id']} doc {d.get('n')}: sourcing too short")
        for blk in re.split(r"\n\s*\n|\n", str(d.get("text", ""))):
            if wc(blk) > 90:
                fail(f"{q['id']} doc {d.get('n')}: block >90w")

for q in leqs:
    if sum(r.get("points", 0) for r in q.get("rubric", [])) != 6:
        fail(f"{q['id']}: rubric != 6")
    if q.get("totalPoints") != 6:
        fail(f"{q['id']}: totalPoints != 6")
    if not isinstance(q.get("modelOutline"), str) or len(q["modelOutline"]) < 30:
        fail(f"{q['id']}: modelOutline too short / not a string")

# grounding shape
for q in allq:
    for b in (q.get("grounding", {}).get("books") or []):
        if not isinstance(b, dict) or not b.get("book") or not b.get("chapter"):
            fail(f"{q['id']}: bad grounding book entry {b!r}")

print()
if fails:
    print(f"FAILURES ({len(fails)}):")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("ALL SELF-CHECKS PASSED")
