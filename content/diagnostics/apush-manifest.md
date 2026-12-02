# APUSH Diagnostic — Manifest (Forms A/B)

Build: 2026-12-02. Repo: ~/workspace/apush at head 6d332f3f. Spec: DIAGNOSTIC-SPEC.md §1-2, §8.5.
Source pool: content/questions/apush-mcq-*.json with pool='practice' (2,450 items; all status='final').
Form files: content/diagnostics/apush-form-a.json, apush-form-b.json (24 items each, 30 minutes, MCQ only).
Writer read all 48 selected items end to end as a student (stimulus, stem, options, key, per-option rationales).
Blind verification (apush-verify.md, 2026-12-02) found 48/48 keys correct, census zero, 0 length tells, and 2 major
grid defects: D1 (Form A pos 3, apush-mcq-0024 counted map_chart but the map was not required) and D2 (Form B pos 1,
apush-mcq-0005 counted primary but the stimulus was a modern photograph plus modern synthesis).
Repair round (2026-12-02): exactly 2 replacements, all other 46 items and form entries byte-identical —
Form A pos 3 apush-mcq-0024 → apush-mcq-0390 (CR medium table; covering the table blocks the solve, per D1 criteria);
Form B pos 1 apush-mcq-0005 → apush-mcq-0113 (CR easy verbatim period letter, per D2 criteria).
The fix writer read both replacements end to end as a student, solved each blind to its key, and verified a single
defensible key, topic uniqueness, stimulus-set disjointness, census, and length gates. Blind re-verification of the
repaired forms by a second reader is still owed before ship (fix writer is not the verifier).

## Grid proof

Spec targets (§8.5 + §1-2): 24/form; difficulty 7 easy / 11 medium / 6 hard (±1); every area at least 1 easy;
hardest items concentrated in the highest-weight areas; at least 18 stimulus-based; all 9 periods spanned;
stimulus mix CR primary 3 / map-chart 1 / secondary 1; ECW primary 3 / secondary 2 / chart 1;
IG primary 3 / secondary 2 / map-chart 2; CWM primary 3 / secondary 2 / chart 1.
Order: Colonial&Revolution, then Expansion&CivilWar, then Industrial&Global, then ColdWar&Modern; easy to hard within each block.

### Form A
| Area | Items | Easy | Medium | Hard | Primary | Secondary | Map/chart | Units |
|---|---|---|---|---|---|---|---|---|
| colonial_revolution | 5 | 2 | 2 | 1 | 3 | 1 | 1 | U1:1, U2:1, U3:3 |
| expansion_civil_war | 6 | 2 | 3 | 1 | 3 | 2 | 1 | U4:3, U5:3 |
| industrial_global | 7 | 1 | 4 | 2 | 3 | 2 | 2 | U6:3, U7:4 |
| cold_war_modern | 6 | 2 | 2 | 2 | 3 | 2 | 1 | U8:4, U9:2 |
| **Total** | **24** | **7** | **11** | **6** | **12** | **7** | **5** | U1-U9 all present |

### Form B
| Area | Items | Easy | Medium | Hard | Primary | Secondary | Map/chart | Units |
|---|---|---|---|---|---|---|---|---|
| colonial_revolution | 5 | 2 | 2 | 1 | 3 | 1 | 1 | U1:1, U2:2, U3:2 |
| expansion_civil_war | 6 | 2 | 3 | 1 | 3 | 2 | 1 | U4:3, U5:3 |
| industrial_global | 7 | 1 | 4 | 2 | 3 | 2 | 2 | U6:4, U7:3 |
| cold_war_modern | 6 | 2 | 2 | 2 | 3 | 2 | 1 | U8:4, U9:2 |
| **Total** | **24** | **7** | **11** | **6** | **12** | **7** | **5** | U1-U9 all present |

Both forms hit every §8.5 stimulus-mix cell exactly (primary 12 / secondary 7 / map_chart 5 per form;
CR reads 3 primary / 1 secondary / 1 map-chart in each form, now under the verifier's independent classification
as well as the writer's — see repair round above),
difficulty exactly 7/11/6, every area has at least 1 easy, hard items sit 1/1/2/2 across CR/ECW/IG/CWM
(concentrated in the two highest-weight areas after IG), all 9 periods present in each form (every period ≥1;
Form A CR periods are U1:1 U2:1 U3:3 after repair, Form B CR U1:1 U2:2 U3:2),
and 24 of 24 items are stimulus-based (requirement: at least 18). Forms are matched on area x difficulty x stimulus-mix;
unit spread differs by design (A: U1x1 U2x1 U3x3, U6x3 U7x4; B: U1x1 U2x2, U6x4 U7x3) so the retake form is parallel, not identical.

Starting-unit map for the code lane (§8.5): weakest area starts at its first period — Colonial&Revolution to Period 1 (U1),
Expansion&CivilWar to Period 4 (U4), Industrial&Global to Period 6 (U6), ColdWar&Modern to Period 8 (U8);
periods ordered chronologically within the weak area.

## Selection rules applied

- Practice pool only; diagnostic items remain practiceable after the diagnostic.
- Stimulus type classified from stimulus content (text + attribution), documented per item below:
  - primary = period document/speech/letter/law/treaty/opinion presented verbatim or in close paraphrase with period attribution, or a period image (photograph, engraving, painting) of the era.
  - secondary = historian interpretation: an explicit historian argument/debate, a modern historian's work, or an authored modern synthesis that narrates and interprets events/patterns without presenting a period document's voice. (This bank's secondary passages are mostly authored syntheses; named-historian debates cluster in Period 2.)
  - map_chart = map, chart, table, graph, or political cartoon read as visual data (cartoon-as-data), including tables/maps embedded in text-kind stimuli and map-anchored mixed stimuli.
- Stimulus necessity: every selected item was judged on read to require its stimulus — the stem targets the passage's argument, evidence, data pattern, image symbol, or sourcing limits, and the key cannot be reached from the stem alone with the stimulus as decoration. Items failing this on read were rejected (see Exclusions).
- No two items in a form share a stimulus_set; forms share no items and no stimulus_sets.
- Micro-skill uniqueness: no two items in a form share a topic code at all (stronger than the topics+reasoning rule; verified pairwise, 0 overlaps in each form).
- Per-option feedback: rationales A-D present and substantive on all 48 (minimum rationale length checked; no thin feedback).
- Student-visible census on the 48 selected items (stimulus text + source_note + stem + options + rationales): zero hits for publisher brands (Barron's, Princeton, Kaplan, Five Steps/5 Steps, College Board), zero 'written for this question' / 'for this question' production text, zero 'legacy bank', zero license/production lines, zero use of the word 'stimulus' as test-maker jargon. Internal provenance fields (source/grounding) were ignored for census per brief. Primary and map/chart items carry clean attribution (author/title/date or data source); secondary syntheses carry topical attribution titles (no single period author exists for an authored synthesis) — see Caveats.
- Answer-key balance (after repair): Form A A5 B6 C5 D8; Form B A5 B5 C9 D5. No key is the strictly-longest option by more than 15 characters on any selected item (length-tell check; largest margin remains apush-mcq-0482 at +14).

## Form A — per-item rationale

| Pos | Item | Unit/Period | Diff | Type | Topics | Skills | Key | Stimulus type rationale | Necessity note |
|---|---|---|---|---|---|---|---|---|---|
| 1 | apush-mcq-0001 | U1 | easy | primary | 1.1, 1.4 | 2.A | B | Paraphrase of Las Casas, A Short Account of the Destruction of the Indies (1542), clean period attribution. | Purpose sourcing: stimulus names the audience (Prince Philip) and the plea; distractors (geography, praise, trade record) fail against the passage's stated aim. |
| 2 | apush-mcq-0482 | U3 | easy | primary | 3.5 | 3.A | D | Verbatim excerpt, Massachusetts Government Act 1774. | Archaic legal text must be parsed — annual election replaced by royal appointment — to reach the key. |
| 3 | apush-mcq-0390 | U3 | medium | map_chart | 3.2 | 3.C, 4.A | B | Data table: British national debt 1754-1763 and forces in North America during the Seven Years' War (debt figures: UK Parliament historical national debt figures). Repair replacement for D1. | Evaluation stem: the £133 million debt figure and the 24,000 provincials must be read as cost/effort, not profit/motive; covering the table blocks the A/C checks. Stem supplies no figures. |
| 4 | apush-mcq-0201 | U2 | medium | secondary | 2.3 | 3.B | A | Authored comparative synthesis: Jamestown vs Massachusetts Bay settler composition and motives. | Evidence stem: the 'colder yet survived' contrast that rules out climate is stated only in the passage. |
| 5 | apush-mcq-0584 | U3 | hard | primary | 3.8 | 2.B, 5.B | D | Verbatim letter, Washington to David Humphreys, 22 Oct 1786. | Hard inference from the letter's alarm ('no opposition... to divide and crumble them') to the Articles' lack of coercive power. |
| 6 | apush-mcq-0792 | U4 | easy | primary | 4.2 | 3.A | C | Verbatim excerpt, Jefferson First Inaugural Address 1801. | Quoted line ('we are all Republicans...') interpreted against passage context ('brethren of the same principle'). |
| 7 | apush-mcq-1310 | U5 | easy | secondary | 5.4 | 3.A, 1.B | C | Authored synthesis of how the Compromise of 1850 passed (Omnibus failure, Douglas unbundling). | 'According to the passage' causal stem: the split-coalition mechanism is stated in the stimulus. |
| 8 | apush-mcq-1128 | U4 | medium | secondary | 4.12 | 4.B, 5.B | A | Authored synthesis juxtaposing the 1830 National Negro Convention with NY 1821 and PA 1838 voting rules. | Conclusion requires both passage facts together: white property test dropped, Black test kept or imposed. |
| 9 | apush-mcq-1207 | U5 | medium | primary | 5.2 | 1.B, 3.A | B | Verbatim excerpt, O'Sullivan 'Annexation' 1845. | Argument analysis: key restates the passage's Providence claim; distractors invent treaty/vote facts absent from the text. |
| 10 | apush-mcq-1390 | U5 | medium | map_chart | 5.7 | 3.A | D | Data table: 1860 presidential election returns (popular + electoral votes). | Every option is a table check: 39.8% plurality, 12 vs 72 electoral votes, split Democratic labels. |
| 11 | apush-mcq-1046 | U4 | hard | primary | 4.10 | 2.A, 3.D | D | Verbatim excerpt, Finney Lectures on Revivals of Religion 1835. | Historian-use stem: the passage's public conversion scene grounds the reform-carryover inference. |
| 12 | apush-mcq-1741 | U6 | easy | primary | 6.6 | 1.A | A | Verbatim excerpt, Sumner What Social Classes Owe to Each Other 1883. | Passage names the Forgotten Man directly; distractors are other figures named in the text. |
| 13 | apush-mcq-1775 | U6 | medium | primary | 6.7 | 3.C | D | Verbatim excerpt, Knights of Labor Preamble and Declaration of Principles 1878. | Key's reforms (eight-hour day, child-labor ban, equal pay) are listed in the passage; distractors contradicted by text. |
| 14 | apush-mcq-1683 | U6 | medium | map_chart | 6.3 | 1.A | D | Data table: Native land, western population, homesteading 1865-1934. | 138M to 48M acres comparison computed from table rows. |
| 15 | apush-mcq-2066 | U7 | medium | secondary | 7.3 | 3.A | C | Authored synthesis of Spanish reconcentration in Cuba 1895-1898. | Purpose conclusion ('cut off support for the rebels') is the policy design as stated in the passage. |
| 16 | apush-mcq-2210 | U7 | medium | map_chart | 7.8 | 3.A | C | Political cartoon (cartoon-as-data): Rollin Kirby, 'Classroom in Proposed Bryan University of Tennessee' 1925. | Gagged-teacher visual symbol must be read against the Scopes/Butler Act context. |
| 17 | apush-mcq-2061 | U7 | hard | primary | 7.2 | 4.B | B | Period photograph: American soldiers, Philippine-American War 1899 (Library of Congress). | Contextualization: photograph identifies the war; key links it to the annexation debate, distractors belong to other eras. |
| 18 | apush-mcq-2124 | U7 | hard | secondary | 7.4 | 5.B | D | Authored synthesis: Progressivism and race (white acceptance of segregation, Wilson resegregation, Black self-organization). | Hard synthesis: conclusion combines all three passage facts. |
| 19 | apush-mcq-2452 | U8 | easy | primary | 8.2 | 1.A | B | Paraphrase of Kennan Long Telegram 1946 and 'The Sources of Soviet Conduct' 1947, clean attribution. | Containment defined from Kennan's argument as presented; distractors invert or overstate it. |
| 20 | apush-mcq-2987 | U9 | easy | secondary | 9.7 | 5.B, 3.D | D | Authored synthesis of the post-1991 unipolar moment and 1990s interventions. | Passage lists the interventions and frames the act-or-stay-out question the stem asks about. |
| 21 | apush-mcq-2680 | U8 | medium | secondary | 8.9 | 1.B | A | Authored synthesis: Great Society critics from left and right, with legacy assessment. | Conservative vs left criticism distinguished only by the passage's attribution. |
| 22 | apush-mcq-2925 | U9 | medium | primary | 9.4 | 5.B | B | Paraphrase of Clinton NAFTA signing remarks, 8 Dec 1993. | Party-split conclusion builds on the passage's jobs-vs-factory-flight debate. |
| 23 | apush-mcq-2812 | U8 | hard | primary | 8.14 | 3.B, 6.B | C | Paraphrase of California Proposition 13 (Jarvis-Gann Initiative, 1978), a period ballot measure. | Hard inference: stimulus's spread sentence ('similar tax limits soon appeared in other states') grounds the national-mood conclusion; key adds the 1980 link. |
| 24 | apush-mcq-2630 | U8 | hard | map_chart | 8.8 | 3.A | A | Data table: U.S. troop strength in Vietnam 1965-1969, plus stated no-declaration fact. | Growth pattern (184k to 543k) read from table and combined with the stated fact. |

## Form B — per-item rationale

| Pos | Item | Unit/Period | Diff | Type | Topics | Skills | Key | Stimulus type rationale | Necessity note |
|---|---|---|---|---|---|---|---|---|---|
| 1 | apush-mcq-0113 | U1 | easy | primary | 1.6 | 1.A | C | Verbatim excerpt, Hernando Cortes, Second Letter to Charles V, 30 Oct 1520 (idols cast down, Christian images installed). Repair replacement for D2. | Remonstrance plus belief/fear content (idols bestowed temporal good, gifts withheld, people will rise) distinguishes defense of Native religion from agreement or welcome. |
| 2 | apush-mcq-0260 | U2 | easy | secondary | 2.5 | 1.B | D | Authored secondary synthesis: English-Powhatan relations 1607-1644. | Causal sequence (corn trade, growing demands, raids) traced in the passage. |
| 3 | apush-mcq-0215 | U2 | medium | primary | 2.3 | 6.C | B | Verbatim excerpt, Franklin Observations Concerning the Increase of Mankind 1751. | Fear inference: 'Germanize us' wording measures the German population's size. |
| 4 | apush-mcq-0533 | U3 | medium | map_chart | 3.6 | 3.A | D | Data table: gradual emancipation actions 1777-1799 by state/territory. | All-northern pattern and southern absence read from the rows. |
| 5 | apush-mcq-0688 | U3 | hard | primary | 3.11 | 3.A, 6.B | D | Verbatim excerpt, Crevecoeur Letters from an American Farmer, Letter III 1782. | Hard identity inference from the passage's melting/new-government language. |
| 6 | apush-mcq-0905 | U4 | easy | secondary | 4.5 | 1.B | C | Authored synthesis: Embargo, Non-Intercourse, War of 1812 and early manufacturing. | Cause (British goods cut off) stated in the passage. |
| 7 | apush-mcq-1210 | U5 | easy | primary | 5.2 | 1.B | A | Verbatim excerpt, Polk Inaugural Address 1845. | Texas-right basis quoted in passage ('now independent... right to dispose of her territory'). |
| 8 | apush-mcq-0863 | U4 | medium | primary | 4.4 | 3.A | D | Speech excerpt: Tecumseh to Harrison, Vincennes 1810 (as printed in Thatcher 1832). | Common-land claim quoted in passage; key paraphrases 'belongs to all'. |
| 9 | apush-mcq-0949 | U4 | medium | secondary | 4.6 | 5.A, 1.B | B | Authored synthesis: westward settlement and immigration patterns 1800-1860. | Regional-replication pattern stated at the passage's close. |
| 10 | apush-mcq-1419 | U5 | medium | map_chart | 5.7 | 3.A | A | Data table: secession ordinances by state and date 1860-1861. | Two-wave pattern and the April 1861 gap read from the dates. |
| 11 | apush-mcq-1436 | U5 | hard | primary | 5.8 | 2.A, 3.A | C | Period photograph: Gardner, Confederate dead at Antietam, Sept 1862. | Battlefield-dead photograph plus first-photos context support the bloodier-war conclusion. |
| 12 | apush-mcq-1988 | U6 | easy | map_chart | 6.14 | 2.A | B | Data table: railroad mileage and steel output 1870-1900. | Both series' growth read across table rows. |
| 13 | apush-mcq-1892 | U6 | medium | primary | 6.11 | 1.A | C | Participant memoir excerpt: Jane Addams, Twenty Years at Hull-House (1910), recounting the 1891 boarding club. | Purpose from the girls' quoted request ('stand by each other') and the self-management detail. |
| 14 | apush-mcq-1853 | U6 | medium | secondary | 6.9 | 3.C | A | Authored synthesis: Chinese immigrants in California 1852-1882 (miners' tax, People v. Hall, railroad, exclusion pressure). | Two-step pattern (pushed from mining, then blamed for wages) sequenced in the passage. |
| 15 | apush-mcq-2125 | U7 | medium | primary | 7.5 | 1.B | B | Verbatim excerpts, Wilson War Message to Congress, 2 Apr 1917. | War aims named in passage; distractors contradicted by 'no conquest... no indemnities'. |
| 16 | apush-mcq-2272 | U7 | medium | secondary | 7.10 | 2.B | B | Authored synthesis: Roosevelt's Hundred Days programs (banking, CCC, AAA, NIRA). | NIRA wage-and-price codes in the passage ground the tension inference; relief distractor falsified by the CCC in the same passage. |
| 17 | apush-mcq-1690 | U6 | hard | map_chart | 6.4 | 2.C | A | Political cartoon (cartoon-as-data): Keppler, 'The New South — The Triumph of Free Labor', Puck 1895. | Evidence-against stem: student must read the cartoon's prosperity claim, then counter it with sharecropping reality. |
| 18 | apush-mcq-2166 | U7 | hard | primary | 7.6 | 4.B | C | Verbatim opinion excerpt: Schenck v. United States, 249 U.S. 47 (1919), Holmes. | Hard cross-era purpose comparison anchored in the quoted clear-and-present-danger test. |
| 19 | apush-mcq-2449 | U8 | easy | secondary | 8.1 | 1.A | C | Authored synthesis: reconversion and the GI Bill after WWII. | Birthrate cause tied in passage to veterans marrying and starting families. |
| 20 | apush-mcq-2895 | U9 | easy | primary | 9.3 | 1.A | C | Paraphrase of Reagan address to the National Association of Evangelicals, 8 Mar 1983. | Purpose of the moral framing read from passage language. |
| 21 | apush-mcq-2665 | U8 | medium | primary | 8.9 | 1.A | C | Paraphrase of the Economic Opportunity Act 1964 with quoted statutory phrases. | Job Corps design (residential centers, ages 16-21) stated in the passage. |
| 22 | apush-mcq-2862 | U9 | medium | secondary | 9.1 | 4.B, 2.B | D | Authored secondary synthesis: rise of the conservative movement, 1970s-1980. | Cultural-drift grievance in the passage grounds the broader-development inference. |
| 23 | apush-mcq-2626 | U8 | hard | map_chart | 8.8 | 3.A | A | Data table: U.S. military advisors in South Vietnam 1961-1963. | 700 to 16,000 growth combined with the passage's no-combat-troops fact. |
| 24 | apush-mcq-2773 | U8 | hard | primary | 8.13 | 3.B, 4.A | C | Period photograph: USGS aerial view, Santa Barbara oil spill 1969, with spill context. | Historian-use stem: visible disaster scale in the stimulus supports the concern-to-law argument. |

## Exclusions

Pool-wide candidacy exclusions: items whose student-visible text uses the word 'stimulus' (71 items, mostly in rationales) and items with stimulus text under 150 characters were excluded from candidacy; 2,358 of 2,450 practice items remained eligible before slot constraints.

Items rejected or re-slotted during the writer's student read (examples of each defect class; all were replaced, none shipped):
- Table misfiled as secondary text: apush-mcq-0186 (charter-comparison table; key also needed founder knowledge the table does not state).
- Multi-source primary set misfiled as chart: apush-mcq-1586 (painting + Emancipation Proclamation + Thirteenth Amendment; stem uses only the painting).
- Cartoon misfiled as secondary: apush-mcq-2487 (Herblock 1954 cartoon described in text; attribution also carried 'described here rather than reproduced' production wording).
- Modern synthesis misfiled as primary: apush-mcq-2531 (Interstate Highway/Sunbelt narration), apush-mcq-1358 (Bleeding Kansas account), apush-mcq-2292 (Wagner/Flint narration whose key, the CIO, is never named in the passage).
- Map/cartoon misfiled as primary image: apush-mcq-0168 (John Smith map), apush-mcq-0423 (Franklin 'Colonies Reduced' cartoon engraving).
- Caption giveaway / literal-comprehension only: apush-mcq-1732 (Harper's Weekly electric-light image whose printed title states the answer).
- Production text in attribution: apush-mcq-1422 (1860 election map whose source_note ends with a license line); replaced by the clean-attribution election table apush-mcq-1390.
- Weak restate-the-cell table item: apush-mcq-0133 (maize cell restated as key); replaced at build by apush-mcq-0024 (evidence-limits stem), which blind verification then failed as D1 (stem supplied the decisive facts; map unused) and the repair round replaced with apush-mcq-0390.
- Repair-round rejections on the verifier's cover test (examples): apush-mcq-0033 (stem states the farming/hierarchy pattern; table decorative), apush-mcq-0365 (table cell states 'the age of salutary neglect ends'), apush-mcq-0057 (modern charter summary, not a verbatim/labeled-paraphrase period document; stem repeats stimulus facts), apush-mcq-0059/0079/0082 (stems repeat image features; images not needed for the asked inference). Selected replacements were required to block the solve when the stimulus is covered (Form A) or to present a verbatim period voice (Form B).
- Hybrid narration-plus-quote items were avoided for primary slots where a clean period document was available (e.g., apush-mcq-2690 Birmingham narration).

## Pool-shortfall notes (honest cells)

No §8.5 cell is left unfilled in either form. Three scarcities shaped slot placement and are recorded here rather than papered over:
- Period 9 hard items are scarce: only 5 of 123 Period-9 practice items are tagged hard (primary hard 3, secondary hard 2, map/chart hard 0 by content classification). Both forms therefore place Period-9 slots at easy/medium and carry ColdWar&Modern hard items in Period 8. A Period-9 hard slot cannot be honestly filled twice over from this pool today.
- Period 6 secondary items are thin (40 by content classification, only 3 hard; none carries an explicit internal secondary label — all are authored syntheses identified from stimulus content). Form A carries both Industrial&Global secondary slots in Period 7; Form B carries one Period-6 secondary (apush-mcq-1853, medium). No Period-6 secondary hard slot was attempted.
- Period 2 map/chart-kind stimuli are thin (8 table-kind items; 31 by content classification once tables embedded in text stimuli are counted). Colonial&Revolution map/chart slots are placed in Period 3 in both forms after repair (Form A apush-mcq-0390, 3.2 war-debt table; Form B apush-mcq-0533, 3.6 emancipation table), not Period 2.
- Period 8/9 chart-hard pool is adequate but not deep (21 Period-8 map/chart hard items); both forms' ColdWar&Modern chart slots are Period-8 hard tables.

## Caveats

- Difficulty is the bank's authored tag (2 easy / 3 medium / 4 hard), not calibrated difficulty; §5 recalibration from response data applies.
- Secondary classification rests on content: authored modern syntheses count as secondary interpretation. A stricter 'named historian only' reading would leave Expansion&CivilWar, Industrial&Global and ColdWar&Modern secondary cells unfillable from this pool (explicit historian-debate items cluster in Period 2: 34 text stimuli mention historians). The per-item rationale states the basis for every secondary pick so the verifier can re-check it.
- Political cartoons are counted as map_chart (cartoon-as-data) per the brief's definition; photographs/engravings/paintings count as primary. Form A map/chart slots after repair: 4 tables, 1 cartoon. Form B: 4 tables, 1 cartoon.
- Repair note: no modern photograph of an ancient site remains in a primary slot. Form B pos 1 is now a verbatim 1520 letter (apush-mcq-0113); Form A pos 3 is now a data table whose figures the options directly test (apush-mcq-0390).
- Answer keys after repair run D-plurality in Form A (8 of 24) and C-plurality in Form B (9 of 24). The grid does not constrain key balance; flagged here for the verifier's awareness.
- SAQ/DBQ/LEQ writing is not measured (§8.5 plan rule: week 1 includes one SAQ set + one DBQ outline regardless of band; code-lane plan logic, not a form property).
