# PassMaster APUSH Blueprint — Unit 9 (coordinator's quota file)

Unit 9: Period 9, 1980–present, exam weight 4–6%.
Totals (validator-authoritative, tools/validate_passmaster.py QUOTAS/TEST_QUOTAS):
150 MCQ / 33 SAQ / 0 DBQ / 12 LEQ = 195 questions.
Test pool: 27 MCQ / 3 SAQ / 0 DBQ / 2 LEQ = 32.
Difficulty target (MCQ, 150): easy 30 / medium 53 / hard 67 (20/35/45).
No DBQs — the DBQ document range is 1754–1980, which ends before Period 9.

Topics from cb-codes.json (Fall 2026 CED, verified 2026-11-26):
9.1 Contextualizing Period 9, 9.2 Reagan and Conservatism,
9.3 The End of the Cold War, 9.4 A Changing Economy,
9.5 Migration and Immigration in the 1990s and 2000s,
9.6 Challenges of the 21st Century, 9.7 Causation in Period 9.

Method (same as Units 1–3): content topics weighted over the framing
topics (9.1 contextualizing, 9.7 causation capstone). Honest difficulty
labels govern — never relabel to hit a quota.

## Per-topic quotas

| Topic | Title | MCQ | SAQ | LEQ | MCQ test | Difficulty E/M/H |
|---|---|---:|---:|---:|---:|---|
| 9.1 | Contextualizing Period 9 | 14 | 3 | 1 | 3 | 3/5/6 |
| 9.2 | Reagan and Conservatism | 26 | 6 | 2 | 5 | 5/9/12 |
| 9.3 | The End of the Cold War | 24 | 5 | 2 | 4 | 5/8/11 |
| 9.4 | A Changing Economy | 24 | 5 | 2 | 4 | 5/8/11 |
| 9.5 | Migration and Immigration in the 1990s and 2000s | 22 | 5 | 2 | 4 | 4/8/10 |
| 9.6 | Challenges of the 21st Century | 26 | 6 | 2 | 5 | 5/9/12 |
| 9.7 | Causation in Period 9 | 14 | 3 | 1 | 2 | 3/6/5 |
| **Total** | | **150** | **33** | **12** | **27** | **30/53/67** |

Check: MCQ 14+26+24+24+22+26+14 = 150. SAQ 3+6+5+5+5+6+3 = 33.
LEQ 1+2+2+2+2+2+1 = 12. Test MCQ 3+5+4+4+4+5+2 = 27.
Easy 3+5+5+5+4+5+3 = 30. Medium 5+9+8+8+8+9+6 = 53.
Hard 6+12+11+11+10+12+5 = 67.

## Test-pool assignment

- SAQ test: 3, one per 2027 slot — 9.2 slot 1, 9.4 slot 2, 9.6 slot 3.
- LEQ test: 2, topics 9.2 and 9.6.
- The remaining 123 MCQ + 30 SAQ + 10 LEQ are practice pool.

## ID ranges (FINAL — mapping applied 2026-11-26)

Mapping file read: `verification/practice-test-01-mapping.json`. Exam 01 consumes
3 U9 test MCQs, all topic 9.5 (test Q53-55, foreign-born chart 1970-2020,
difficulties 2/2/3, keys D/C/B), holding IDs apush-mcq-2998/2999/3000.
SAQ/LEQ untouched. Fresh test MCQ quota for U9: 27 - 3 = 24.

Fresh MCQ: 147 (150 - 3), IDs 2851-2997, re-cut per topic (9.5 writes 19 fresh,
not 22 — its other 3 are the Exam 01 items):
- 9.1 2851-2864 (14, test 3), 9.2 2865-2890 (26, test 5),
  9.3 2891-2914 (24, test 4), 9.4 2915-2938 (24, test 4),
  9.5 2939-2957 (19 fresh, test 1 — ID 2957; Exam 01 holds 2998-3000),
  9.6 2958-2983 (26, test 5), 9.7 2984-2997 (14, test 2).
Reserved end block: 2998-3000 (Exam 01, topic 9.5). No fresh writer touches it.
- 9.5 fresh difficulty: 2 easy / 7 medium / 10 hard (Exam 01 contributes
  easy 2 + medium 1 toward the topic's 4/8/10 target over all 22).
- SAQ (33 fresh, blocks unchanged): 9.1 0268-0270, 9.2 0271-0276,
  9.3 0277-0281, 9.4 0282-0286, 9.5 0287-0291, 9.6 0292-0297, 9.7 0298-0300.
  Test SAQs: 0271 (9.2, slot 1), 0282 (9.4, slot 2), 0292 (9.6, slot 3).
- LEQ (12 fresh, blocks unchanged): 9.1 0089, 9.2 0090-0091, 9.3 0092-0093,
  9.4 0094-0095, 9.5 0096-0097, 9.6 0098-0099, 9.7 0100.
  Test LEQs: 0090 (9.2), 0098 (9.6).

## Lesson-grouping mismatch (flagged for the parent)

The mapping assigns its three 9.5 questions to lesson `apush-u9-l3`, but this
file groups 9.5 under L4 (apush-u9-l4, "Migration and Immigration"), with L3
= 9.4 alone. The mapping carries no `lesson_groupings` entry for U9, so its
L3 assignment cannot be reconciled from the file. BLUEPRINT-u9's grouping
governs the fresh writing (all fresh 9.5 questions carry apush-u9-l4); the
parent should correct the three converted questions' lesson field to
apush-u9-l4 at merge, or rule otherwise.

## Lesson grouping (5 lessons, adjacent topics)

| Lesson | Title (working) | Topics | Questions |
|---|---|---|---:|
| apush-u9-l1 | The Conservative Turn | 9.1, 9.2 | 52 |
| apush-u9-l2 | The End of the Cold War | 9.3 | 31 |
| apush-u9-l3 | A Changing Economy | 9.4 | 31 |
| apush-u9-l4 | Migration and Immigration | 9.5 | 29 |
| apush-u9-l5 | Challenges of the 21st Century | 9.6, 9.7 | 52 |

## Skill coverage

All 17 skill codes must be exercised across the unit's 150 MCQ, with the
CED's suggested skills honored per topic and the other skills spread so no
skill code goes untested in the unit.
