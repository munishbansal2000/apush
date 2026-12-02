# APUSH Diagnostic — Blind Verification (Forms A/B)

Verifier: independent blind reader (not the writer). Date: 2026-12-02.
Spec: DIAGNOSTIC-SPEC.md §8.5 (+ §1–2). Files verified: apush-form-a.json, apush-form-b.json,
apush-manifest.md; item records in content/questions/apush-mcq-*.json (pool='practice').
Method: grid recomputed from item records (unit, difficulty, topics, stimulus_set, stimulus content),
not from the manifest. Every item solved from stimulus + stem + options with answerKey covered,
then compared. Stimulus type classified independently: primary = period document (verbatim or
labeled paraphrase with period attribution, incl. period photographs); secondary = historian
interpretation incl. authored modern syntheses; map_chart = map/chart/table/graph/cartoon read as data.
Necessity tested by covering the stimulus: an item fails if the stem itself supplies the decisive
facts or the classified stimulus component (e.g. the map) is never needed.

## Headline counts

- Blind keys agreed: **48/48** (Form A 24/24, Form B 24/24). No wrong keys. No double-keys.
- Grid match (independent recomputation): **NO** — area, difficulty, periods, order, disjointness,
  and topic uniqueness all match; the stimulus-mix fails one Colonial & Revolution cell in each form
  (see Defects D1, D2).
- Student-visible census zero: **YES** (details below).
- Length tells (>15 chars): **0** (largest key-over-distractor margin: 14 chars, apush-mcq-0482).
- Defects: 2 major (grid-breaking classification/necessity), 7 minor (feedback/wording/sufficiency).
- Verdict: **Form A FAIL** (1 major), **Form B FAIL** (1 major). Both are one-item replacements away
  from passing; no key, census, or length repairs are owed.

## 1. Grid proof (recomputed from item records)

Form-record consistency: every form entry matches its item record on unit, difficulty
(2=easy, 3=medium, 4=hard), topics, and skills. All 48 records: pool='practice', status='final'.
Area-unit mapping holds for all 48 (CR=U1–3, ECW=U4–5, IG=U6–7, CWM=U8–9).

### Form A
| Area | Items | Easy | Medium | Hard | Primary (form) | Secondary (form) | Map/chart (form) | Primary (verifier) | Secondary (verifier) | Map/chart (verifier) | Units |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Colonial & Revolution | 5 | 2 | 2 | 1 | 3 | 1 | 1 | 3 | 2 | **0** | U1:2 U2:1 U3:2 |
| Expansion & Civil War | 6 | 2 | 3 | 1 | 3 | 2 | 1 | 3 | 2 | 1 | U4:3 U5:3 |
| Industrial & Global | 7 | 1 | 4 | 2 | 3 | 2 | 2 | 3 | 2 | 2 | U6:3 U7:4 |
| Cold War & Modern | 6 | 2 | 2 | 2 | 3 | 2 | 1 | 3 | 2 | 1 | U8:4 U9:2 |
| **Total** | **24** | **7** | **11** | **6** | **12** | **7** | **5** | **12** | **8** | **4** | U1–U9 all present |

### Form B
| Area | Items | Easy | Medium | Hard | Primary (form) | Secondary (form) | Map/chart (form) | Primary (verifier) | Secondary (verifier) | Map/chart (verifier) | Units |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Colonial & Revolution | 5 | 2 | 2 | 1 | 3 | 1 | 1 | **2** | **2** | 1 | U1:1 U2:2 U3:2 |
| Expansion & Civil War | 6 | 2 | 3 | 1 | 3 | 2 | 1 | 3 | 2 | 1 | U4:3 U5:3 |
| Industrial & Global | 7 | 1 | 4 | 2 | 3 | 2 | 2 | 3 | 2 | 2 | U6:4 U7:3 |
| Cold War & Modern | 6 | 2 | 2 | 2 | 3 | 2 | 1 | 3 | 2 | 1 | U8:4 U9:2 |
| **Total** | **24** | **7** | **11** | **6** | **12** | **7** | **5** | **11** | **8** | **5** | U1–U9 all present |

Spec targets (§8.5): CR 3P/1S/1M, ECW 3P/2S/1M, IG 3P/2S/2M, CWM 3P/2S/1M. Under independent
classification, Form A CR reads 3P/2S/0M and Form B CR reads 2P/2S/1M — each misses one cell.

Other grid checks (both forms, recomputed):
- Difficulty exactly 7 easy / 11 medium / 6 hard per form (target 7/11/6 ±1). Every area ≥1 easy
  (CR 2, ECW 2, IG 1, CWM 2). Hard distribution 1/1/2/2 across CR/ECW/IG/CWM.
- Stimulus-based: 24/24 per form (requirement ≥18). Stimulus-required: 23/24 per form
  (Form A apush-mcq-0024 fails, D1; Form B all 24 require their stimulus in the AP sense of
  stimulus + course knowledge, with two partial-giveaway notes D6–D7).
- All 9 periods present in each form (unit counts above).
- Forms disjoint: 0 shared items, 0 shared stimulus_sets across forms; 0 duplicate stimulus_sets
  within either form.
- Topic codes: 0 shared topic codes within either form (pairwise check over all topics lists).
- Presentation order: easy→hard within every area block in both forms (verified position by position).
- Answer-key balance (recomputed): Form A A5 B5 C5 D9; Form B A5 B6 C8 D5 — matches manifest.
  The spec sets no key-balance constraint; Form A's D-heavy run is noted, not a defect.
- Figure files for all 7 image/mixed items exist under assets/images/ and captions/alts are clean.

Classification agreements (46/48): all verbatim period excerpts and labeled paraphrases
(Las Casas, Kennan, Clinton, Proposition 13, Reagan, Economic Opportunity Act) = primary;
period photographs (Philippine-American War 1899, Antietam 1862, Santa Barbara 1969) and the
Addams participant memoir = primary; authored modern syntheses = secondary; tables (incl. tables
embedded in text-kind stimuli: 1860 returns, secession ordinances, Vietnam advisors) and both
political cartoons (Kirby 1925, Keppler 1895) = map_chart. One hybrid noted without disagreement:
apush-mcq-1128 (A8) is a modern synthesis built from paraphrased primary material (1830 convention,
NY 1821 / PA 1838 constitutions) — counted secondary under the authored-synthesis definition.
Disagreements: D1 (A3) and D2 (B1) below.

## 2. Blind-solve results (48/48)

Solved blind (key covered), then compared. "Stimulus needed" = covering the stimulus blocks or
materially weakens the solve; AP contextualization items that pair stimulus identification with
course knowledge count as needed.

### Form A
| Pos | Item | Blind | Key | Verdict | Stimulus needed |
|---|---|---|---|---|---|
| 1 | apush-mcq-0001 | B | B | PASS | Yes (purpose stated in passage) |
| 2 | apush-mcq-0482 | D | D | PASS | Yes (archaic legal text must be parsed) |
| 3 | apush-mcq-0024 | D | D | KEY OK — item FAILS necessity/classification (D1) | **No — stem repeats the decisive facts; map unused** |
| 4 | apush-mcq-0201 | A | A | PASS | Yes ('colder yet survived' contrast) |
| 5 | apush-mcq-0584 | D | D | PASS | Yes (inference from 'no opposition') |
| 6 | apush-mcq-0792 | C | C | PASS | Yes |
| 7 | apush-mcq-1310 | C | C | PASS | Yes (split-coalition mechanism) |
| 8 | apush-mcq-1128 | A | A | PASS | Yes (both voting rules together) |
| 9 | apush-mcq-1207 | B | B | PASS | Yes (Providence claim) |
| 10 | apush-mcq-1390 | D | D | PASS | Yes (every option is a table check) |
| 11 | apush-mcq-1046 | D | D | PASS (key's reform carryover is historian inference, licensed by stem) | Yes (public conversion scene) |
| 12 | apush-mcq-1741 | A | A | PASS | Yes (passage names the Forgotten Man) |
| 13 | apush-mcq-1775 | D | D | PASS | Yes (reform list in passage) |
| 14 | apush-mcq-1683 | D | D | PASS (138M→48M = 65% ≈ two-thirds) | Yes |
| 15 | apush-mcq-2066 | C | C | PASS | Yes (stated purpose) |
| 16 | apush-mcq-2210 | C | C | PASS | Yes (gagged-teacher symbol + Butler Act context) |
| 17 | apush-mcq-2061 | B | B | PASS | Yes (photograph/caption identifies the war) |
| 18 | apush-mcq-2124 | D | D | PASS | Yes (three passage facts combined) |
| 19 | apush-mcq-2452 | B | B | PASS | Yes |
| 20 | apush-mcq-2987 | D | D | PASS (closest call: B trade debate is in the passage, but 'freedom of action' + the closing act-or-stay-out question select D; not a double-key) | Yes |
| 21 | apush-mcq-2680 | A | A | PASS ('conservative' inferred from cost/dependency complaints; passage does not use the label — acceptable at medium) | Yes |
| 22 | apush-mcq-2925 | B | B | PASS (party-split conclusion needs course knowledge + passage debate; normal AP contextualization) | Yes |
| 23 | apush-mcq-2812 | C | C | PASS (1980 link is inference from the spread sentence; alternatives contradicted) | Yes |
| 24 | apush-mcq-2630 | A | A | PASS with minor sufficiency note (D5) | Yes (growth pattern + no-declaration fact) |

### Form B
| Pos | Item | Blind | Key | Verdict | Stimulus needed |
|---|---|---|---|---|---|
| 1 | apush-mcq-0005 | B | B | KEY OK — item FAILS classification (D2) | Yes (stimulus text supplies city/farming/trade) |
| 2 | apush-mcq-0260 | D | D | PASS | Yes (causal sequence) |
| 3 | apush-mcq-0215 | B | B | PASS | Yes ('Germanize us' measures numbers) |
| 4 | apush-mcq-0533 | D | D | PASS with minor giveaway note (D6) | Partial (stem states the pattern; table verifies) |
| 5 | apush-mcq-0688 | D | D | PASS | Yes (melting/new-government language) |
| 6 | apush-mcq-0905 | C | C | PASS | Yes |
| 7 | apush-mcq-1210 | A | A | PASS | Yes (quoted independence basis) |
| 8 | apush-mcq-0863 | D | D | PASS (feedback minor D4) | Yes ('belongs to all') |
| 9 | apush-mcq-0949 | B | B | PASS | Yes (regional-replication close) |
| 10 | apush-mcq-1419 | A | A | PASS with minor giveaway note (D7) | Partial (intro states two waves; dates assign Deep/Upper) |
| 11 | apush-mcq-1436 | C | C | PASS | Yes (battlefield-dead photograph + first-photos context) |
| 12 | apush-mcq-1988 | B | B | PASS | Yes (both series read across rows) |
| 13 | apush-mcq-1892 | C | C | PASS | Yes ('stand by each other' + self-management) |
| 14 | apush-mcq-1853 | A | A | PASS | Yes (two-step sequence) |
| 15 | apush-mcq-2125 | B | B | PASS | Yes ('no conquest… no indemnities') |
| 16 | apush-mcq-2272 | B | B | PASS (key's wage/price outcome needs course knowledge; alternatives falsified by passage) | Yes |
| 17 | apush-mcq-1690 | A | A | PASS | Yes (cartoon's prosperity claim read, then countered) |
| 18 | apush-mcq-2166 | C | C | PASS | Yes (quoted clear-and-present-danger test) |
| 19 | apush-mcq-2449 | C | C | PASS | Yes (marrying/families tie) |
| 20 | apush-mcq-2895 | C | C | PASS | Yes (moral framing language) |
| 21 | apush-mcq-2665 | C | C | PASS | Yes (residential centers, ages 16–21) |
| 22 | apush-mcq-2862 | D | D | PASS | Yes (cultural-drift grievance) |
| 23 | apush-mcq-2626 | A | A | PASS | Yes (700→16,000 + no-combat-troops fact) |
| 24 | apush-mcq-2773 | C | C | PASS (concern-to-law link needs course knowledge; historian-use stem licenses it) | Yes (visible disaster scale) |

Unanswerable-from-student-bytes items: none. Every key is reachable from stimulus + stem +
options + standard course knowledge. Double-keys: none found; the nearest approach is A20
(apush-mcq-2987) option B, rejected above with reasons.

## 3. Defects

### Major (grid-breaking; replacement required)

**D1 — Form A pos 3, apush-mcq-0024 (CR map/chart slot): map not required; classification fails.**
Evidence: stimulus kind='mixed'. The figure is Hutchins's 1771 map of the (French) village of
Cahokia; it shows no mounds, plazas, or palisade. The stem — "Archaeologists have mapped
Cahokia's mounds, plazas, and defensive palisade. Which question … can this kind of
archaeological evidence answer most reliably?" — supplies the decisive facts itself and asks
about archaeological evidence, not about the map. Covering the stimulus leaves the solve intact
(D). Under the map_chart definition (map read as data) the item is a modern archaeological
synthesis with a decorative period map: verifier classification secondary. Either way the item
defects: as map_chart it violates stimulus-necessity for its classified component; as secondary
the CR map/chart cell empties (Form A CR 3P/2S/0M vs spec 3P/1S/1M).
Replacement criteria: CR (Periods 1–3), medium (difficulty 3), genuine map/chart/table item whose
visual data pattern must be read to reach the key (covering the visual must block the solve);
topic code outside Form A's CR set {1.1, 1.4, 3.5, 2.3, 3.8}; single blind-verifiable key;
rationales A–D substantive; clean attribution; no shared stimulus_set with Form B.

**D2 — Form B pos 1, apush-mcq-0005 (CR primary slot): stimulus is not a period document.**
Evidence: stimulus kind='image'; source_note "Powell's Mound at Cahokia, aerial photograph,
U.S. Army Air Service" — a 20th-century aerial photograph of a pre-contact earthwork (Cahokia's
height c. 1100–1200). The stimulus text is a modern synthesis ("Cahokia was the largest city of
the Mississippian culture… Its people built large earthen mounds, farmed maize, and traded…")
that states the key's content. Under primary = period document, a modern photograph of an
ancient site plus modern narration is secondary visual evidence, not a primary source. Verifier
classification: secondary. Form B CR therefore reads 2P/2S/1M vs spec 3P/1S/1M. The key (B) is
correct and the item is answerable; the defect is the grid cell it was counted in.
Replacement criteria: CR (Periods 1–3), easy (difficulty 2), true primary — a period document,
period artifact/engraving/photograph of its own era, or labeled paraphrase of one, with clean
period attribution; stimulus-required; topic code outside Form B's CR set {2.5, 2.3, 3.6, 3.11}
(1.1/1.2 may be retained only if the replacement's topics stay unique within the form);
single key; rationales A–D substantive; no shared stimulus_set with Form A.

### Minor (feedback / wording / sufficiency; fix in place or accept with note)

**D3 — apush-mcq-1310 (A7), rationale D garbled.** "California never withdrew its application
until 1851 or otherwise; its admission was one of the bills that passed." The "until 1851 or
otherwise" clause is nonsensical and implies a withdrawal that never occurred. The true reason D
fails (California was admitted in 1850 as one of the five bills) is recoverable but misstated.
Fix: rewrite rationale D plainly.

**D4 — apush-mcq-0863 (B8), rationale B quotes text not in the excerpt.** Rationale B cites
Tecumseh saying the United States buys land from chiefs "who have no right to sell" — that
phrase does not appear in the student-visible excerpt (which ends "but belongs to all"). The
diagnosis is historically true of the fuller speech but ungrounded in the bytes the student saw.
Fix: ground rationale B in the quoted common-ownership claim, or extend the excerpt.

**D5 — apush-mcq-2630 (A24), key phrase unsupported by the table.** Key A reads "A small
advisory mission grew into a large war fought without a declaration," but the table begins at
~184,000 troops (end of 1965); no advisory-phase figures appear in the stimulus. A remains the
only defensible option (B, C, D are contradicted), so the key stands, but "small advisory
mission" must be imported from course knowledge and neither rationale A nor the general
rationale justifies that phrase. Fix: add an advisory-phase row/fact to the stimulus or reword
option A to the growth the table shows.

**D6 — apush-mcq-0533 (B4), stem states the pattern.** The stem itself asserts "action in
northern states and the Northwest Territory, and none in the South," so D is largely reachable
before reading rows. The table still verifies and the item discriminates on the alternatives;
necessity is weakened, not voided. Optional fix: move the pattern claim out of the stem.
Related factual simplification in the same table: Vermont 1777 is glossed "Slavery banned
outright"; the 1777 constitution barred slavery with age-bound servitude (males to 21, females
to 18). Does not affect the key; correct the gloss if the item is retained.

**D7 — apush-mcq-1419 (B10), stimulus intro gives away the wave structure.** The intro sentence
("Seven states seceded before Lincoln's inauguration…; four more followed after the firing on
Fort Sumter") states key A's two-wave claim; the dates are needed only to assign Deep vs Upper
South. Necessity weakened, not voided. Optional fix: drop the intro sentence so the gap must be
read from the dates.

**D8 — apush-mcq-0024 (A3), rationale C overstates.** "Beliefs about the afterlife leave no
direct trace in mounds and plazas alone" is too absolute — burial practice is archaeological
evidence about belief. D remains most reliable, so the key is safe, but the wrong-option
diagnosis overclaims. (Moot if D1's replacement proceeds.)

**D9 — apush-mcq-2773 (B24), general rationale misdates the spill.** "The passage dates the
spill to a single day: January 28, 1969" contradicts the passage's own "escaped over about
eleven days" (Jan 28 was the blowout). Key rationale C is accurate (NEPA/Clean Air Act/EPA
within two years). Fix: "dates the blowout to January 28, 1969."

Feedback otherwise clean: rationales A–D present and substantive on all 48 (shortest 52 chars,
apush-mcq-1988 D — a true one-line table diagnosis); every wrong-option rationale states a true
reason the option fails except D3/D4/D8 above; every key rationale justifies rather than
restates, with one thin case noted — apush-mcq-1436 (B11) key rationale C ("Antietam was the
bloodiest single day of the Civil War," 55 chars) asserts the supporting fact without tying it
to the photograph, though its general rationale carries the full reasoning. Not counted a defect;
strengthen if the item is ever revised.

Attribution/factual audit: all attributions checked (author/date/source_note against the text).
No missing or wrong attributions found. Mediated sources are honestly labeled (Tecumseh via
Thatcher 1832; Knights via Powderly 1890; paraphrases labeled as paraphrases). Spot-verified
figures all hold: 1860 returns and the 2,228,221 combined Democratic vote; Native land
138M→48M acres; Vietnam troop and advisor series; Prop 13 terms and ~57% revenue fall;
Chinese population 63,000 (1870); railroad/steel series; secession dates; reconcentration
scale. The one factual simplification is D6's Vermont gloss.

## 4. Census (student-visible fields)

Scope: stimulus text + source_note + stem + options + rationales (general + A–D) + figure
captions/alts, all 48 items. Internal source/grounding fields exempt (they carry book provenance
by design and were not counted).

- Publisher brands (Barron's, Princeton, Kaplan, Five Steps/5 Steps, College Board, Pearson,
  McGraw): **0 hits**.
- Production text ("written for this question", "for this question", "legacy bank", license
  lines): **0 hits**. The single regex hit for "License" is the historical "Foreign Miners'
  License Tax of 1852" — content, not production text.
- Test-maker jargon (the word "stimulus"): **0 hits**.
- Raw IDs (apush-mcq-####, fig-…): **0 hits** in student-visible text.
- TeX/math leaks: **0**. The "$250" in apush-mcq-1128 is a dollar amount in prose, not math markup.
- Source attributions naming repositories (Library of Congress, American Presidency Project,
  Avalon Project, Wikimedia Commons, U.S. Geological Survey, Department of Defense) are clean
  data-source attributions, not brands; "Paraphrase of…" labels are honesty labels and stay.

Census result: **zero — YES**, both forms.

Length tell: no key exceeds every distractor by more than 15 chars. Largest margins:
apush-mcq-0482 +14, apush-mcq-2925 +13, apush-mcq-1419 +12. Key is strictly longest on 13/48
items, all within the threshold. **0 tells.**

## 5. Verdicts

- **Form A: FAIL** — 1 major defect (D1). Keys 24/24, census zero, length clean, all other grid
  cells exact. Passes on replacement of apush-mcq-0024 per D1 criteria (plus optional D3/D5 fixes).
- **Form B: FAIL** — 1 major defect (D2). Keys 24/24, census zero, length clean, all other grid
  cells exact. Passes on replacement of apush-mcq-0005 per D2 criteria (plus optional D4/D6/D7/D9 fixes).

No other repairs are owed: no wrong keys, no double-keys, no unanswerable items, no census hits,
no length tells in either form.

---

# APUSH Diagnostic — Re-verification After Repair (Forms A/B)

Re-verifier: independent blind reader (not the writer, not the fix writer). Date: 2026-12-02.
Scope: the two repair replacements only — Form A pos 3 apush-mcq-0390 (for D1) and Form B pos 1
apush-mcq-0113 (for D2) — plus a full grid re-proof from item records and a position-by-position
diff against the original verification above. Method unchanged: replacements solved blind
(stimulus + stem + options, key covered) before comparison; stimulus type classified from content
(primary = period document incl. labeled paraphrase/period image of its era; secondary = authored
modern synthesis/historian interpretation; map_chart = map/chart/table/graph/cartoon read as data);
necessity by cover test; grid recomputed from content/questions/apush-mcq-*.json records, not the
manifest or form entries.

## Verdicts

- **Form A: PASS** — D1 closed. Replacement apush-mcq-0390 blind-solves to a single key (B),
  requires its table, classifies map_chart, census clean, no length tell, rationales correct.
- **Form B: PASS** — D2 closed. Replacement apush-mcq-0113 blind-solves to a single key (C), is a
  true period document (primary), census clean, no length tell, rationales correct.
- Grid re-proof: **exact on every cell in both forms** (areas 5/6/7/6, difficulty 7/11/6, CR
  3P/1S/1M under independent classification, all 9 periods ≥1 per form, forms disjoint, topics
  unique, easy→hard within every block).
- Diff: exactly 2 positions changed (A3, B1); the other 46 item IDs match the original verify
  record position by position.
- Pre-existing minor notes D3–D7 and D9 are unchanged (their items are untouched) and remain
  non-blocking fix-or-accept items; D8 is moot (its item was replaced). No new defects found.

## 1. Replacement 1 — Form A pos 3, apush-mcq-0390 (CR medium, table)

Record: unit 3, difficulty 3 (medium), topics [3.2], skills [3.C, 4.A], pool='practice',
status='final', stimulus_set='war-debt-table', stimulus kind='table'. Form entry matches the
record on unit, difficulty, topics, and skills.

Student-visible stimulus: a five-row data table — British national debt about £75M (1754) rising
to about £133M (1763), annual interest more than £4.4M, 25,000 British regulars sent to North
America, about 24,000 colonial provincials alongside them. Source note: "British national debt and
forces in North America during the Seven Years' War, 1754–1763. Debt figures: UK Parliament
historical national debt figures" — clean data-source attribution. Figures check: the debt series
and interest figure match the UK Parliament historical series; France ceded Canada in 1763; the
war's North American fighting began over the Ohio Valley. No factual errors found.

Stem: "A student claims the table proves the Seven Years' War was fought mainly to make money for
Britain. Which of the following best evaluates that claim?"

**Blind solve (key covered): B.** The table lists what the war cost — a debt nearly doubled to
about £133M, interest above £4.4M a year, and troop counts. Nothing in it records revenue or
profit, so it cannot prove a profit motive; that is option B ("The claim is not supported: the
table shows costs and debts, not profits"). Option A misreads the £133M debt figure as a gain.
Option C treats the 24,000 provincials — a measure of effort — as proof of commercial motive.
Option D reaches "not supported" through a false premise (France did not keep Canada; Britain
won it in 1763). **Single key; agrees with answerKey B. No double-key.** Note the stem evaluates
what *the table proves*, so B stands even though imperial/trade rivalry formed part of the war's
background: a cost table cannot establish a profit motive, which is exactly the evaluation asked.

**Cover test (stimulus genuinely required): PASS.** The stem supplies no figures. With the table
covered, option A cannot be evaluated — only the row label "British national debt, 1763" tells the
student that £133M is money owed, not gained; option B's description of the table (costs and debts,
not profits) cannot be affirmed without the debt/interest rows; option C's 24,000 cannot be weighed
as effort-versus-motive without the forces rows that frame it. Course knowledge alone eliminates
only D (Canada's cession), leaving A/B/C undecidable. Reading the table's labels and pattern is
what reaches the key — the classified component is the decisive component, unlike D1's decorative
map. D1's replacement criteria are met: CR Period 3, medium, genuine table whose data must be read,
topic 3.2 outside Form A's prior CR set {1.1, 1.4, 3.5, 2.3, 3.8}, single blind-verifiable key,
substantive rationales, clean attribution, stimulus_set shared with neither form.

**Classification: map_chart — correct.** A data table read as data (debt growth, interest burden,
force sizes), kind='table', no period voice and no modern narrative synthesis doing the work.

**Census: clean.** Stimulus text + source_note + stem + options + rationales: 0 publisher brands,
0 production text, 0 uses of "stimulus", 0 raw IDs, 0 TeX. (The internal `source`/`grounding`
fields name reference books, as on all 48 items; out of census scope by the original rule.)

**Length: no tell.** Key B is 73 chars against distractors A 81 / C 92 / D 83 — margin −19 (the key
is the shortest option). Well within the ≤15 gate.

**Rationales: correct and substantive** (A 113, B 344, C 103, D 138 chars, plus a four-step general
rationale). A correctly identifies £133M as debt owed, not gained. C correctly separates effort
from motive. D correctly rejects the France-kept-Canada premise and names the claim's real flaw.
B correctly limits the table to proving expense, not purpose; its closing phrase ("it proves the
opposite, that the war was enormously expensive") reads as expense-versus-profit and is properly
bounded by the general rationale's "it cannot show why it was fought." B's supporting history
(Ohio Valley origins, territory-and-security outcome) is accurate. No rationale overclaims in a
way that could mislead; no defect.

## 2. Replacement 2 — Form B pos 1, apush-mcq-0113 (CR easy, period letter)

Record: unit 1, difficulty 2 (easy), topics [1.6], skills [1.A], pool='practice', status='final',
stimulus_set='cortes-temple', stimulus kind='text'. Form entry matches the record.

Student-visible stimulus: a first-person excerpt from Hernando Cortés's Second Letter to Charles V,
dated October 30, 1520 (source_note so attributed): Cortés casts the idols down the temple steps,
installs images of Our Lady and the Saints, and records that Montezuma ("Muteczuma" in the text)
and the inhabitants "at first remonstrated," warning the people would rise, believing their idols
"bestowed on them all temporal good" and would "be angry and withhold their gifts" if ill-treated.
Editorial marks are honest: a bracketed "[the idols]" and a marked ellipsis. This is a **true
period document** — the conqueror's own 1520 account in period voice (in standard translation),
not a modern photograph of an ancient site with modern narration as in D2. **Classification:
primary — correct.**

Stem: "In the passage, Montezuma and the inhabitants remonstrate when Cortes replaces their idols.
What does their response best show?"

**Blind solve (key covered): C.** The response is a protest grounded in belief: they warn of a
rising, credit the idols with all temporal good, and fear the idols' anger — a defense of their
own religion against Spanish imposition (C). A (agreed the idols were false) is contradicted by
the stated belief; B (no religion of their own) is contradicted by the temple, idols, and
sacrifices Cortés is busy destroying; D (welcomed the Christian images) is contradicted by the
remonstrance itself. **Single key; agrees with answerKey C. No double-key.** Difficulty 2 is
honest: the inference is one step (protest + belief/fear content → defense), appropriate for the
opening easy slot.

**Necessity: PASS.** The stem frames the passage's premise (the remonstrance), as AP stems
routinely do, but the decisive content is in the stimulus: the belief that the idols bestowed
temporal good and the fear they would withhold gifts are what separate C (defense of religion)
from a merely political objection and what falsify A. Covering the passage leaves only the verb
"remonstrate" to work from; the belief/fear evidence that settles A versus C exists nowhere else.
This is stimulus-plus-course-knowledge in the normal AP sense, not a D1-style stem giveaway: the
stem repeats no decisive facts beyond naming the passage's action, and every option is evaluated
against passage content. D2's criteria are met: CR Period 1, easy, verbatim period document with
clean period attribution, stimulus-required, topic 1.6 outside Form B's CR set {2.5, 2.3, 3.6,
3.11} and unique in the form, single key, substantive rationales, stimulus_set unshared.

**Census: clean** (0 brands, 0 production text, 0 "stimulus", 0 raw IDs, 0 TeX across stimulus,
source_note, stem, options, rationales).

**Length: no tell.** Key C is 66 chars against A 50 / B 50 / D 62 — margin +4, within the ≤15 gate.

**Rationales: correct and substantive** (A 129, B 120, C 192, D 71 chars, plus general). A grounds
the rejection in the bestowed-good belief; C cites the objection, the rising warning, and the
withheld-gifts fear; D correctly glosses "remonstrate" as protest (in post-answer feedback, where
a gloss is legitimate). B's diagnosis (a living religion, shown by temple and idols) is grounded
in the excerpt; its mention of "priests" is a fair inference from the passage's sacrifices rather
than a quoted claim, and the core diagnosis stands on text the student saw. No defect.

## 3. Grid re-proof (recomputed from item records)

Form-record consistency: all 48 form entries match their item records on unit, difficulty
(2/3/4 → easy/medium/hard), topics, and skills; all 48 records pool='practice', status='final';
area-unit mapping holds throughout (CR=U1–3, ECW=U4–5, IG=U6–7, CWM=U8–9).

### Form A
| Area | Items | Easy | Medium | Hard | Primary | Secondary | Map/chart | Units |
|---|---|---|---|---|---|---|---|---|
| Colonial & Revolution | 5 | 2 | 2 | 1 | 3 | 1 | 1 | U1:1 U2:1 U3:3 |
| Expansion & Civil War | 6 | 2 | 3 | 1 | 3 | 2 | 1 | U4:3 U5:3 |
| Industrial & Global | 7 | 1 | 4 | 2 | 3 | 2 | 2 | U6:3 U7:4 |
| Cold War & Modern | 6 | 2 | 2 | 2 | 3 | 2 | 1 | U8:4 U9:2 |
| **Total** | **24** | **7** | **11** | **6** | **12** | **7** | **5** | U1–U9 all present |

### Form B
| Area | Items | Easy | Medium | Hard | Primary | Secondary | Map/chart | Units |
|---|---|---|---|---|---|---|---|---|
| Colonial & Revolution | 5 | 2 | 2 | 1 | 3 | 1 | 1 | U1:1 U2:2 U3:2 |
| Expansion & Civil War | 6 | 2 | 3 | 1 | 3 | 2 | 1 | U4:3 U5:3 |
| Industrial & Global | 7 | 1 | 4 | 2 | 3 | 2 | 2 | U6:4 U7:3 |
| Cold War & Modern | 6 | 2 | 2 | 2 | 3 | 2 | 1 | U8:4 U9:2 |
| **Total** | **24** | **7** | **11** | **6** | **12** | **7** | **5** | U1–U9 all present |

Independent CR classification (replacements classified in §§1–2 above; six-plus other CR items
spot-checked from their records): Form A — apush-mcq-0001 primary (labeled Las Casas paraphrase,
1542), apush-mcq-0482 primary (verbatim Massachusetts Government Act, 1774), apush-mcq-0390
map_chart (debt/forces table), apush-mcq-0201 secondary (authored Jamestown/Massachusetts Bay
synthesis, no period voice), apush-mcq-0584 primary (verbatim Washington-to-Humphreys letter,
1786) → **3P/1S/1M**. Form B — apush-mcq-0113 primary (Cortés, 1520), apush-mcq-0260 secondary
(authored English–Powhatan synthesis), apush-mcq-0215 primary (verbatim Franklin, 1751),
apush-mcq-0533 map_chart (emancipation-actions table), apush-mcq-0688 primary (verbatim
Crèvecœur, 1782) → **3P/1S/1M**. Both CR mixes now meet spec under independent classification,
not only the writer's. The remaining areas' mixes were re-proved from records against the
original verification's 46 agreed classifications (those items are unchanged; see §4) and match
spec exactly: ECW 3P/2S/1M, IG 3P/2S/2M, CWM 3P/2S/1M in each form.

Other checks (both forms, recomputed):
- Areas exactly 5/6/7/6; difficulty exactly 7 easy / 11 medium / 6 hard; every area ≥1 easy
  (CR 2, ECW 2, IG 1, CWM 2); hard split 1/1/2/2 across CR/ECW/IG/CWM.
- All 9 periods ≥1 per form (unit counts above; Form A CR is now U1:1 U2:1 U3:3, Form B CR
  U1:1 U2:2 U3:2 — the repair moved one Form A CR slot from Period 1 to Period 3 without
  emptying any period).
- Disjointness: 0 shared items and 0 shared stimulus_sets across forms; 0 duplicate
  stimulus_sets within either form ('war-debt-table' and 'cortes-temple' each occur once).
- Topic uniqueness: 0 shared topic codes within either form (pairwise over all topics lists;
  25 distinct codes in Form A, 24 in Form B). Replacement topics 3.2 (A) and 1.6 (B) collide
  with nothing.
- Order: easy→hard within every area block in both forms, verified position by position
  (both CR blocks now read easy, easy, medium, medium, hard).
- Stimulus-based 24/24 per form (requirement ≥18); both replacements stimulus-required (§§1–2),
  so stimulus-required is now 24/24 in Form A and 24/24 in Form B (with D6/D7's partial-giveaway
  notes unchanged).
- Answer-key balance (recomputed): Form A A5 B6 C5 D8; Form B A5 B5 C9 D5 — matches the repaired
  manifest. No spec constraint; noted only.
- Census re-run over all 48 items in proper scope (stimulus text + source_note + stem + options +
  rationales + figure captions/alts): **zero hits in both forms.** Length tells: **0** in both
  forms (largest margins unchanged: Form A apush-mcq-0482 +14; Form B apush-mcq-1419 +12).

## 4. Diff check against the original verification

Position-by-position comparison of current form item IDs against the original verify record
(§2 tables above): **Form A differs at exactly one position** — pos 3, apush-mcq-0024 →
apush-mcq-0390; **Form B differs at exactly one position** — pos 1, apush-mcq-0005 →
apush-mcq-0113. All other 46 positions carry the same item IDs as originally verified, confirming
the manifest's "exactly 2 replacements, all other 46 items and form entries byte-identical"
claim at the form level. Consequences carried forward unchanged: the original 46 blind-solve
agreements, census zero, and length results stand; minor notes D3 (apush-mcq-1310 rationale D),
D4 (apush-mcq-0863 rationale B), D5 (apush-mcq-2630 advisory-mission phrase), D6 (apush-mcq-0533
stem pattern + Vermont gloss), D7 (apush-mcq-1419 intro giveaway), and D9 (apush-mcq-2773 spill
dating) remain open as fix-or-accept minors on untouched items. D8 is moot — apush-mcq-0024 is no
longer in either form.

## 5. Re-verification verdicts

- **Form A: PASS.** D1 closed by apush-mcq-0390 (blind B = key B; table required under cover
  test; map_chart; census clean; margin −19; rationales correct). Grid exact on every cell.
- **Form B: PASS.** D2 closed by apush-mcq-0113 (blind C = key C; true 1520 period document,
  primary; census clean; margin +4; rationales correct). Grid exact on every cell.

No further replacements are owed. The only outstanding items are the pre-existing non-blocking
minors D3–D7 and D9, unchanged by the repair and available for in-place fixes at the owner's
discretion; none affects a key, a grid cell, the census, or ship-readiness of the forms.
