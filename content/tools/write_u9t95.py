#!/usr/bin/env python3
"""Writer for APUSH Topic 9.5 — Migration and Immigration in the 1990s and 2000s.
Writes 19 MCQ (2939-2957), 5 SAQ (0287-0291), 2 LEQ (0096-0097) as draft.
All facts grounded in Barron's 2027 Ch. 11, 5 Steps 2024 Ch. 29-31,
Princeton Review Ch. 13, and primary sources cited in source_notes.
Data tables verified against DHS Yearbook Table 1, CBP southwest border
apprehensions, U.S. Census Bureau decennial censuses (see source_notes).
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QDIR = os.path.join(ROOT, "questions")
LESSON = "apush-u9-l4"

BARRONS_95 = {"book": "barrons-2027", "chapter": "Chapter 11",
              "section": "Topic 9.5 Migration and Immigration, 1980 to the Present"}
FIVE29 = {"book": "5steps-2024", "chapter": "Chapter 29",
          "section": "Prosperity and a New World Order (1988\u20132000)"}
FIVE30 = {"book": "5steps-2024", "chapter": "Chapter 30",
          "section": "Threat of Terrorism, Increase of Presidential Power, and Economic Crisis (2001\u20132016)"}
PRIN_DEMO = {"book": "princeton-25e", "chapter": "Chapter 13",
             "section": "Changing Demographics"}
PRIN_DIV = {"book": "princeton-25e", "chapter": "Chapter 13",
            "section": "Diversity: Asset or Liability?"}

SRC = "original; stimulus from the shared image pool, paraphrased from the grounding books, or drawn from cited public data"

def mcq(num, pool, diff, skills, themes, reasoning, stem, opts, key, rats, general,
        stim_kind, stim_text, stim_note, stim_set, figures, grounding_books, primary=None, source=None):
    options = []
    for k, text, misc in opts:
        o = {"key": k, "text": text}
        if misc:
            o["misconception"] = misc
        options.append(o)
    q = {
        "id": f"apush-mcq-{num:04d}",
        "type": "mcq",
        "pool": pool,
        "unit": 9,
        "topics": ["9.5"],
        "skills": skills,
        "themes": themes,
        "reasoning": reasoning,
        "difficulty": diff,
        "status": "draft",
        "lesson": LESSON,
        "source": source or SRC,
        "source_notes": "Barron's Premium 2027 Ch. 11, Topic 9.5; 5 Steps 2024 Ch. 29/30; Princeton Review Ch. 13. " + stim_note,
        "grounding": {"books": grounding_books, "primary_sources": primary or []},
        "stem": stem,
        "options": options,
        "answerKey": key,
        "rationales": dict(rats, general=general),
        "stimulus": {"kind": stim_kind, "source_note": stim_note, "text": stim_text},
        "stimulus_set": stim_set,
    }
    if figures: q["figures"] = figures
    return q

REAGAN_FIG = {
    "id": "fig-apush-mcq-2939",
    "file": "u9/reagan-signs-irca-1986.jpg",
    "caption": "President Ronald Reagan signing the Immigration Reform and Control Act, November 6, 1986",
    "alt": "President Ronald Reagan seated at a desk signing a bill while Vice President George H. W. Bush and the bill's sponsors stand behind him",
    "license": "Public domain (U.S. federal government work; White House Photographic Office, National Archives)",
    "source_url": "https://commons.wikimedia.org/wiki/File:President_Ronald_Reagan_in_The_Roosevelt_Room_Signing_S._1200_Immigration_Reform_and_Control_Act_of_1986_with_Dan_Lungren_Strom_Thurmond_George_Bush_Romano_Mazzoli_and_Alan_Simpson_-_DPLA_-_89f06ca8c3dde2b7ec4ab6b7f6d1f2f7.jpg",
}

IRCA_STIM = (
    "Photograph of President Ronald Reagan signing the Immigration Reform and Control Act of 1986 "
    "in the Roosevelt Room of the White House on November 6, 1986. Reagan sits at a desk signing the bill "
    "while Vice President George H. W. Bush and the bill's sponsors, Senators Alan Simpson and Romano Mazzoli, "
    "stand behind him. In remarks at the signing, Reagan described the law as the most far-reaching reform of "
    "immigration law since 1952, and said it would pair legal status for some longtime residents with penalties "
    "for employers who hired workers without legal papers. (Remarks paraphrased, not quoted.)"
)
IRCA_NOTE = ("Photograph: White House Photographic Office, November 6, 1986, National Archives. "
             "Public domain (U.S. federal government work).")

LPR_STIM = (
    "| Decade | People gaining lawful permanent resident status |\n"
    "| 1971\u20131980 | 4.4 million |\n"
    "| 1981\u20131990 | 7.3 million |\n"
    "| 1991\u20132000 | 9.1 million |\n"
    "| 2001\u20132010 | 10.5 million |\n"
    "| 2011\u20132020 | 10.3 million |\n\n"
    "Source: U.S. Department of Homeland Security, Yearbook of Immigration Statistics, Table 1. Simplified for this test."
)
LPR_NOTE = "U.S. Department of Homeland Security, Yearbook of Immigration Statistics, Table 1 (public data)."

HISP_STIM = (
    "| Year | Hispanic share of the U.S. population |\n"
    "| 1980 | 6.4% |\n"
    "| 1990 | 9.0% |\n"
    "| 2000 | 12.5% |\n"
    "| 2010 | 16.3% |\n"
    "| 2020 | 18.7% |\n\n"
    "Source: U.S. Census Bureau, decennial censuses. Simplified for this test."
)
HISP_NOTE = "U.S. Census Bureau, decennial censuses (public data)."

APPORT_STIM = (
    "| 2020 census reapportionment | Change in House seats |\n"
    "| Texas | +2 |\n"
    "| North Carolina, Florida, Montana, Oregon, Colorado | +1 each |\n"
    "| Pennsylvania, Illinois, Michigan, Ohio, New York, West Virginia | \u22121 each |\n"
    "| California | \u22121 (first loss ever) |\n\n"
    "Source: U.S. Census Bureau, 2020 apportionment results, as summarized in Barron's AP U.S. History Premium, 2027, Chapter 11. Simplified for this test."
)
APPORT_NOTE = "U.S. Census Bureau, 2020 apportionment results, as summarized in Barron's Premium 2027, Chapter 11."

BORDER_STIM = (
    "| Fiscal year | U.S. Border Patrol apprehensions, southwest border |\n"
    "| 2000 | 1,643,679 |\n"
    "| 2005 | 1,171,396 |\n"
    "| 2010 | 447,731 |\n"
    "| 2017 | 303,916 |\n"
    "| 2019 | 851,508 |\n\n"
    "Source: U.S. Customs and Border Protection, U.S. Border Patrol southwest border apprehensions. Simplified for this test."
)
BORDER_NOTE = "U.S. Customs and Border Protection, U.S. Border Patrol southwest border apprehensions (public data)."

DEBATE_STIM = (
    "Paraphrase of a secondary account: Since the 1960s, immigration has remade the United States. "
    "Newcomers from Latin America and Asia, and their children, have made the country more diverse, "
    "and both parties now compete for their votes. Americans disagree about what this change means. "
    "Some point to new businesses, new workers, and new cultures as strengths. Others worry that large "
    "numbers of newcomers, including many who cross without papers, strain schools and public services "
    "and change the country's culture. Congress has repeatedly failed to pass a broad reform, so presidents "
    "have acted on their own: in 2012, President Obama shielded some young people brought here as children "
    "from deportation, and later presidents reversed course by executive action of their own."
)
DEBATE_NOTE = "Secondary account paraphrased from the grounding books (Princeton Review Ch. 13; Barron's Premium 2027 Ch. 11)."

QUESTIONS = []

# ---- Set A: IRCA signing photo (2939-2941) ----
QUESTIONS.append(mcq(
    2939, "practice", 2, ["1.A"], ["MIG", "PCE"], "causation",
    "The photograph most directly shows which of the following?",
    [("A", "A president vetoing an immigration bill passed by Congress",
      "Reagan holds a pen over the bill at a signing desk, and the bill became law, so this is a signing, not a veto."),
     ("B", "A president signing a major immigration law in 1986", None),
     ("C", "A president announcing a new border wall along the southern border",
      "No wall was announced in 1986; the wall promise came in the 2016 presidential campaign, thirty years later."),
     ("D", "A president ending all legal immigration to the United States",
      "The law reformed immigration and gave legal status to some residents; it did not end legal immigration.")],
    "B",
    {"A": "Reagan is signing the bill, not vetoing it, and the law took effect on November 6, 1986.",
     "B": "Reagan is shown signing the bill into law, with the sponsors standing behind him. Background: the Immigration Reform and Control Act became law on November 6, 1986.",
     "C": "Background: the border wall was a promise of the 2016 campaign, not part of the 1986 signing.",
     "D": "Background: the law legalized about 2.7 million longtime residents, so legal immigration continued."},
    "1. Look at what Reagan is doing. He holds a pen over a document at a desk, with lawmakers standing behind him.\n"
    "2. Read the caption. The date is November 6, 1986, and the bill is the Immigration Reform and Control Act.\n"
    "3. A signing makes a bill law, the opposite of a veto.\n"
    "4. Nothing in the scene mentions a wall or an end to legal immigration.\n"
    "Remember: a signing photo shows a law being made, so match the image to the law named in the caption.",
    "image", IRCA_STIM, IRCA_NOTE, "irca-signing-1986", [REAGAN_FIG],
    [BARRONS_95, FIVE29, PRIN_DEMO]))

QUESTIONS.append(mcq(
    2940, "practice", 3, ["1.A"], ["MIG", "PCE"], "causation",
    "The law Reagan is signing combined which two approaches to immigration?",
    [("A", "Open borders and an end to all deportations",
      "The law kept enforcement and added employer penalties; it did not open the border or end deportations."),
     ("B", "Higher legal quotas and a ban on family-based visas",
      "The law did not raise quotas or ban family visas; family reunification stayed central to immigration law."),
     ("C", "Legal status for some longtime residents and penalties for employers who hired workers without papers", None),
     ("D", "A guest-worker program only, with no change at all in any worker's legal status",
      "Guest workers were a small part of the law; the big change was legalization plus employer sanctions.")],
    "C",
    {"A": "Background: the law added enforcement, including employer penalties, so the border did not open.",
     "B": "Background: family reunification remained the main path to a green card after 1986.",
     "C": "The law paired legalization for people who had lived here since before 1982 with new penalties for employers who knowingly hired workers without papers. Background: about 2.7 million people eventually gained legal status under it.",
     "D": "Background: the law's center was legalization plus sanctions, not a guest-worker program alone."},
    "1. Start with the signing remarks. The law offered legal status to longtime residents.\n"
    "2. Note the other half. It also barred employers from hiring workers without legal papers.\n"
    "3. That pairing is the point: one side legalized, the other side punished hiring.\n"
    "4. The other choices give only one half, or invent a change the law never made.\n"
    "Remember: when a law pairs two moves, the answer must name both of them.",
    "image", IRCA_STIM, IRCA_NOTE, "irca-signing-1986", [REAGAN_FIG],
    [BARRONS_95, FIVE29, PRIN_DEMO]))

QUESTIONS.append(mcq(
    2941, "practice", 4, ["2.A"], ["MIG", "PCE"], "causation",
    "Which of the following best explains why unauthorized immigration continued after the 1986 law took effect?",
    [("A", "Employer penalties were rarely enforced, so jobs for unauthorized workers remained available", None),
     ("B", "The law ended the family-based visa system, pushing migrants to cross without papers",
      "Family-based visas continued after 1986; the 1965 act's family preference stayed in place."),
     ("C", "The law legalized every unauthorized immigrant, so no one needed papers afterward",
      "Only about 2.7 million people gained status, and millions more arrived in later years."),
     ("D", "The law closed the border with Mexico to all crossings",
      "The border stayed open to legal travel and trade; the law targeted hiring, not the border itself.")],
    "A",
    {"A": "Background: employers faced few penalties, so the demand for low-wage labor kept drawing workers across the border. The law changed the rules on paper without changing the job market.",
     "B": "Background: family reunification remained the largest path to legal status after 1986.",
     "C": "Background: about 2.7 million people were legalized, but the unauthorized population kept growing afterward.",
     "D": "Background: the law aimed at employers inside the United States, not at closing the border."},
    "1. Ask what the law actually changed. It punished employers who hired workers without papers.\n"
    "2. Ask whether that punishment bit. In practice, employers faced few penalties and checks were easy to evade.\n"
    "3. Follow the jobs. With work still available, people kept coming without papers.\n"
    "4. The other choices fail on the facts: family visas continued, legalization was limited, and the border stayed open.\n"
    "Remember: a law that is not enforced leaves the incentive it was meant to remove.",
    "image", IRCA_STIM, IRCA_NOTE, "irca-signing-1986", [REAGAN_FIG],
    [BARRONS_95, FIVE29, PRIN_DEMO]))

# ---- Set B: lawful permanent residents by decade (2942-2944) ----
QUESTIONS.append(mcq(
    2942, "practice", 3, ["3.A"], ["MIG", "WXT"], "continuity-change",
    "Which pattern does the table best support?",
    [("A", "Legal immigration fell in every decade after 1980",
      "The numbers rose in each decade until 2011-2020, which stayed near the peak."),
     ("B", "Legal immigration stayed about the same from 1970 to 2020, with little change",
      "It more than doubled, from 4.4 million in the 1970s to 10.3 million in the 2010s."),
     ("C", "Legal immigration peaked in the 1980s and then fell sharply",
      "The 1980s total was lower than the 1990s and the 2000s, not a peak."),
     ("D", "Legal immigration rose sharply after the 1970s and stayed near its peak through 2020", None)],
    "D",
    {"A": "The totals climb through the 1990s and 2000s; only the 2010s level off, and at a high level.",
     "B": "The table runs from 4.4 million to 10.3 million, which is growth, not stability.",
     "C": "The peak decades are the 2000s and 2010s, each above 10 million.",
     "D": "The totals climb from 4.4 million in the 1970s to more than 10 million in each decade after 2000. Background: the rise followed the 1965 act, which opened immigration from Asia and Latin America."},
    "1. Read the column from top to bottom: 4.4, then 7.3, then 9.1, then 10.5, then 10.3 million.\n"
    "2. The direction is up for three decades in a row, and the last two decades sit near the top.\n"
    "3. Any choice that says the numbers fell or stayed flat contradicts the column.\n"
    "4. The rise lines up with the 1965 act opening immigration beyond Europe.\n"
    "Remember: read a table column as a trend first, and only then ask what caused it.",
    "table", LPR_STIM, LPR_NOTE, "lpr-by-decade", [],
    [BARRONS_95, FIVE29, PRIN_DEMO]))

QUESTIONS.append(mcq(
    2943, "practice", 4, ["2.B"], ["MIG", "PCE"], "causation",
    "The sharp rise in the late 1980s and early 1990s most directly reflects which of the following?",
    [("A", "The North American Free Trade Agreement, which opened the border to workers in 1994",
      "NAFTA, signed in 1993, cut tariffs on goods; it did not open the border to workers."),
     ("B", "The 1986 legalization, which recorded about 2.7 million longtime residents as new permanent residents", None),
     ("C", "The end of the Cold War, which brought millions of Soviet refugees",
      "Soviet refugees were a small share of the total; most of the legalization came from Latin America."),
     ("D", "A new law that doubled the annual quota for European immigrants",
      "No such doubling happened, and Europe's share of immigration kept falling after 1965.")],
    "B",
    {"A": "Background: NAFTA was a trade agreement, and it took effect in 1994, after the rise began.",
     "B": "Background: the 1986 law let about 2.7 million longtime residents gain legal status, and those approvals were counted as new permanent residents in 1989 through 1991. That is why the yearly totals spiked above 1.5 million.",
     "C": "Background: refugees from the former Soviet Union were real but small next to the legalization numbers.",
     "D": "Background: after 1965, most legal immigrants came from Latin America and Asia, not Europe."},
    "1. Find the spike. Yearly totals jumped past 1.5 million in 1990 and 1991.\n"
    "2. Ask what was counted then. The 1986 legalization was being processed, and each approval counted as a new permanent resident.\n"
    "3. Check the timing. NAFTA came later, the Cold War's end brought few refugees, and no European quota doubled.\n"
    "4. A one-time legalization explains a short spike better than a slow trend does.\n"
    "Remember: a sharp spike in a table usually marks a one-time event, not a slow change.",
    "table", LPR_STIM, LPR_NOTE, "lpr-by-decade", [],
    [BARRONS_95, FIVE29, PRIN_DEMO]))

QUESTIONS.append(mcq(
    2944, "practice", 4, ["2.C"], ["MIG", "GEO"], "comparison",
    "Compared with the 1970s, legal immigration in the 2010s differed most clearly in which way?",
    [("A", "It came almost entirely from Europe, as it had before the 1965 act",
      "After 1965, most legal immigrants came from Latin America and Asia, not Europe."),
     ("B", "It was smaller in total, because the border had been closed",
      "The 2010s total of 10.3 million was more than double the 1970s total of 4.4 million."),
     ("C", "It was far larger, and most newcomers came from Latin America and Asia", None),
     ("D", "It consisted only of refugees, with no family-based admissions",
      "Family reunification remained the largest path to a green card in the 2010s.")],
    "C",
    {"A": "Background: the 1965 act ended the quotas that had favored Europe, and Europe's share kept falling.",
     "B": "The table shows growth, from 4.4 million to 10.3 million, not a smaller total.",
     "C": "The decade total more than doubled, from 4.4 million to 10.3 million. Background: the 1965 act had shifted the main sources from Europe to Latin America and Asia, and that pattern held through the 2010s.",
     "D": "Background: family reunification, not refugee admissions, was the largest route to legal status."},
    "1. Compare the two decades in the table: 4.4 million in the 1970s, 10.3 million in the 2010s.\n"
    "2. The size difference is the clearest change, so any choice saying it shrank is out.\n"
    "3. Add the source shift. After 1965, most newcomers came from Latin America and Asia, not Europe.\n"
    "4. Refugees alone cannot explain the totals, since family admissions were larger.\n"
    "Remember: compare both size and source when a question asks how two eras differ.",
    "table", LPR_STIM, LPR_NOTE, "lpr-by-decade", [],
    [BARRONS_95, FIVE29, PRIN_DEMO]))

# ---- Set C: Hispanic share of the population (2945-2947) ----
QUESTIONS.append(mcq(
    2945, "practice", 2, ["3.A"], ["MIG", "SOC"], "continuity-change",
    "The table best supports which of the following conclusions?",
    [("A", "The Hispanic share of the population nearly tripled between 1980 and 2020", None),
     ("B", "The Hispanic share of the population fell after 2000 and kept falling",
      "The share rose at every census shown, from 12.5 percent in 2000 to 18.7 percent in 2020."),
     ("C", "Hispanics were a majority of the population by 2020",
      "At 18.7 percent, Hispanics were less than a fifth of the population, not a majority."),
     ("D", "The Hispanic population stopped growing after 2010",
      "The share rose from 16.3 percent in 2010 to 18.7 percent in 2020.")],
    "A",
    {"A": "The share rises from 6.4 percent to 18.7 percent, which is just under three times the 1980 figure. The table shows steady growth at every census.",
     "B": "The column rises at every step; nothing in it falls after 2000.",
     "C": "A share of 18.7 percent is well short of a majority.",
     "D": "The 2010 to 2020 step is still upward, from 16.3 to 18.7 percent."},
    "1. Read the column: 6.4, 9.0, 12.5, 16.3, then 18.7 percent.\n"
    "2. Compare the ends. 18.7 is just under three times 6.4, so the share nearly tripled.\n"
    "3. Check the wrong readings. Nothing falls, no figure passes 50 percent, and growth never stops.\n"
    "4. The steady rise at every census is the pattern the table shows.\n"
    "Remember: compare the first and last numbers before you judge how big a change is.",
    "table", HISP_STIM, HISP_NOTE, "hispanic-share", [],
    [BARRONS_95, FIVE30, PRIN_DEMO]))

QUESTIONS.append(mcq(
    2946, "practice", 3, ["2.A"], ["MIG", "SOC"], "causation",
    "Which of the following most directly helps explain the growth shown in the table?",
    [("A", "The return of large-scale immigration from Europe after 1965",
      "Post-1965 immigration came mainly from Latin America and Asia, not Europe."),
     ("B", "A federal law that barred immigration from Latin America",
      "No such ban existed; the 1965 act set limits, but immigration from Latin America grew anyway."),
     ("C", "The closing of the border with Mexico in the 1990s to all crossings",
      "The border was never closed, and crossings continued through the 1990s."),
     ("D", "Immigration from Latin America and children born in the United States to immigrant parents", None)],
    "D",
    {"A": "Background: after 1965, the main sources of immigration were Latin America and Asia.",
     "B": "Background: the 1965 act capped Western Hemisphere immigration for the first time, but the flow still grew.",
     "C": "Background: the southwest border stayed open to legal travel and trade through the 1990s.",
     "D": "Background: most post-1965 immigrants came from Latin America, and their U.S.-born children added to the Hispanic population. Both flows pushed the share upward."},
    "1. Ask who was arriving. After 1965, most immigrants came from Latin America and Asia.\n"
    "2. Ask what happened next. Their children, born in the United States, counted as Hispanic too.\n"
    "3. Two flows together, new arrivals plus their children, explain steady growth over forty years.\n"
    "4. Europe, a ban, and a closed border all contradict what the books say happened.\n"
    "Remember: population growth comes from arrivals and from births, so check both.",
    "table", HISP_STIM, HISP_NOTE, "hispanic-share", [],
    [BARRONS_95, FIVE29, PRIN_DEMO]))

QUESTIONS.append(mcq(
    2947, "practice", 4, ["5.A"], ["MIG", "PCE"], "causation",
    "The growth shown in the table most directly contributed to which political change?",
    [("A", "The end of the two-party system in national elections",
      "Democrats and Republicans still dominate national elections today."),
     ("B", "Both parties competing harder for Hispanic voters in national elections", None),
     ("C", "A constitutional amendment giving new citizens extra votes",
      "No such amendment exists; each citizen gets one vote."),
     ("D", "The removal of immigration from presidential campaigns",
      "Immigration became more central to campaigns, not less.")],
    "B",
    {"A": "Background: the two-party system survived the demographic change intact.",
     "B": "Background: as Hispanics grew to nearly a fifth of the population, their votes mattered more in close elections. Both parties began courting Hispanic voters openly.",
     "C": "Background: the Constitution gives every citizen one vote, and no amendment changed that.",
     "D": "Background: immigration stayed at the center of presidential campaigns, from 2016 onward."},
    "1. Turn the numbers into votes. Nearly a fifth of the population is a large voting bloc.\n"
    "2. In close elections, a bloc that size can decide states, so parties chase it.\n"
    "3. The books note both parties openly courting Hispanic voters as the population grew.\n"
    "4. The other choices describe changes that never happened: no third party takeover, no extra votes, no fading issue.\n"
    "Remember: when a group grows, ask who wants its votes and why.",
    "table", HISP_STIM, HISP_NOTE, "hispanic-share", [],
    [BARRONS_95, FIVE30, PRIN_DEMO]))

# ---- Set D: 2020 reapportionment (2948-2950) ----
QUESTIONS.append(mcq(
    2948, "practice", 3, ["3.A"], ["MIG", "GEO"], "continuity-change",
    "Which pattern in the table best describes the change after the 2020 census?",
    [("A", "The Northeast and Midwest gained House seats after the 2020 census",
      "Those states lost seats: Pennsylvania, Illinois, Michigan, Ohio, and New York each lost one."),
     ("B", "House seats shifted from the South to the Northeast",
      "The shift ran the other way, toward the South and West."),
     ("C", "Political power shifted toward the South and West after the 2020 census", None),
     ("D", "California gained seats because its population grew fastest",
      "California lost a House seat for the first time, despite still growing.")],
    "C",
    {"A": "The losing column is full of Northeast and Midwest states.",
     "B": "The gaining states are Texas, Florida, and other Southern and Western states.",
     "C": "Every gaining state sits in the South or West, while every losing state except California sits in the Northeast or Midwest. The seat count followed the population.",
     "D": "Background: California grew more slowly than the country as a whole, so it lost a seat for the first time."},
    "1. Sort the table by region. Gainers: Texas, Florida, North Carolina, Montana, Oregon, Colorado.\n"
    "2. Losers: Pennsylvania, Illinois, Michigan, Ohio, New York, West Virginia, plus California.\n"
    "3. The gainers cluster in the South and West, the losers in the Northeast and Midwest.\n"
    "4. House seats follow population, so the map of seats follows the map of people.\n"
    "Remember: reapportionment moves seats the same way people move.",
    "table", APPORT_STIM, APPORT_NOTE, "sunbelt-apportionment", [],
    [BARRONS_95, FIVE30, PRIN_DEMO]))

QUESTIONS.append(mcq(
    2949, "practice", 4, ["2.A"], ["MIG", "GEO"], "causation",
    "Which of the following most directly helps explain the population shift behind the table?",
    [("A", "Immigration from Latin America and Asia, plus Americans moving south and west for jobs and retirement", None),
     ("B", "A federal law that moved the nation's capital from Washington south to the Sun Belt",
      "The capital stayed in Washington, D.C.; no law moved it."),
     ("C", "The collapse of farming in the South and West",
      "The South and West grew, and farm collapse would push people out, not draw them in."),
     ("D", "A sharp fall in immigration after 1965",
      "Immigration rose sharply after 1965; it did not fall.")],
    "A",
    {"A": "Background: immigrants from Latin America and Asia settled heavily in California, Texas, Florida, and Arizona, while retirees and workers moved south and west for jobs and warmer weather. Both flows fed the Sun Belt's growth.",
     "B": "Background: Washington, D.C., remains the capital, and the seat count follows people, not the capital.",
     "C": "Background: the Sun Belt grew through defense work, services, and retirees, not through farm collapse.",
     "D": "Background: legal immigration more than doubled between the 1970s and the 2010s."},
    "1. Ask who moved to the gaining states. Immigrants from Latin America and Asia settled heavily there.\n"
    "2. Ask who else moved. Retirees headed for Florida, and workers followed jobs south and west.\n"
    "3. Two flows together, immigration from abroad and migration within the country, built the Sun Belt.\n"
    "4. A moved capital, a farm collapse, and falling immigration all point the wrong way.\n"
    "Remember: a regional shift usually has two engines, one from abroad and one from home.",
    "table", APPORT_STIM, APPORT_NOTE, "sunbelt-apportionment", [],
    [BARRONS_95, FIVE29, PRIN_DEMO]))

QUESTIONS.append(mcq(
    2950, "practice", 4, ["3.B"], ["MIG", "PCE"], "causation",
    "The shift shown in the table most directly affected which of the following?",
    [("A", "The number of justices on the Supreme Court",
      "The Court's size is set by law, not by the census."),
     ("B", "The length of presidential terms",
      "Presidential terms are fixed at four years by the Constitution."),
     ("C", "The voting age in federal elections",
      "The voting age is set by the Twenty-sixth Amendment, not by apportionment."),
     ("D", "Each state's votes in the Electoral College", None)],
    "D",
    {"A": "Background: Congress sets the number of justices, and the census does not touch it.",
     "B": "Background: the Constitution fixes presidential terms at four years.",
     "C": "Background: the Twenty-sixth Amendment sets the voting age at eighteen.",
     "D": "Background: a state's electoral votes equal its House seats plus its two senators. Gaining or losing a House seat changes its Electoral College weight by the same amount."},
    "1. Ask what a House seat carries with it. Each seat adds one vote in the Electoral College.\n"
    "2. Texas gained two seats, so it gained two electoral votes; the losing states each lost one.\n"
    "3. The Court, term lengths, and voting age are fixed by law or amendment, not by the census.\n"
    "4. Only the Electoral College moves when House seats move.\n"
    "Remember: House seats, electoral votes, and population move together after each census.",
    "table", APPORT_STIM, APPORT_NOTE, "sunbelt-apportionment", [],
    [BARRONS_95, FIVE30, PRIN_DEMO]))

# ---- Set E: southwest border apprehensions (2951-2953) ----
QUESTIONS.append(mcq(
    2951, "practice", 3, ["3.A"], ["MIG", "PCE"], "continuity-change",
    "Which trend does the table best support?",
    [("A", "Apprehensions rose steadily from 2000 to 2019",
      "They fell for most of the period before rising again in 2019."),
     ("B", "Apprehensions fell sharply from 2000 to 2017, then rose again by 2019", None),
     ("C", "Apprehensions stayed near 1.6 million in every year shown in the table",
      "Only 2000 was near 1.6 million; the later years were far lower."),
     ("D", "Apprehensions reached their lowest point in 2000",
      "The year 2000 was the highest year shown, not the lowest.")],
    "B",
    {"A": "The column falls from 1.6 million to about 304,000 before it rises.",
     "B": "The count drops from over 1.6 million to about 304,000, then climbs back above 850,000. The pattern is a long fall followed by a rebound.",
     "C": "Only the first row is near 1.6 million; 2010 and 2017 are far below it.",
     "D": "The lowest figure in the table is 303,916 in 2017."},
    "1. Read the column: 1.6 million, 1.2 million, 448,000, 304,000, then 852,000.\n"
    "2. The direction is down for seventeen years, then up in the last step.\n"
    "3. Steady rise, flat line, and lowest in 2000 all contradict the column.\n"
    "4. Name the shape: a long fall followed by a rebound.\n"
    "Remember: read the whole column before naming a trend, including the last row.",
    "table", BORDER_STIM, BORDER_NOTE, "border-apprehensions", [],
    [BARRONS_95, FIVE30, PRIN_DEMO]))

QUESTIONS.append(mcq(
    2952, "practice", 4, ["3.B"], ["MIG", "PCE"], "comparison",
    "A student claims the table proves that exactly 303,916 people crossed the border without papers in 2017. Which response best corrects that claim?",
    [("A", "The table counts legal crossings, not unauthorized ones",
      "Apprehensions are enforcement stops of people crossing without authorization."),
     ("B", "The table counts only crossings in Texas, not the whole border",
      "The figures cover the whole southwest border, not one state."),
     ("C", "Apprehensions count stops, and some crossers are never caught while others are caught twice", None),
     ("D", "The table counts deportations ordered by courts, not stops made at the border",
      "Apprehensions happen at the border; court-ordered deportations are a separate count.")],
    "C",
    {"A": "Background: Border Patrol apprehensions are stops of people crossing without authorization.",
     "B": "Background: the table covers all nine southwest border sectors, not Texas alone.",
     "C": "Background: an apprehension is one arrest, so one person can be counted twice, and people who cross without being seen are never counted. The table measures enforcement activity, not total crossings.",
     "D": "Background: deportation orders come from immigration courts, while apprehensions happen at the border."},
    "1. Ask what the table counts. It counts apprehensions, which are enforcement stops.\n"
    "2. Ask what a stop misses. People who cross unseen are never counted at all.\n"
    "3. Ask what a stop double counts. One person caught twice counts as two apprehensions.\n"
    "4. So the number measures enforcement activity, not the exact number of people who crossed.\n"
    "Remember: a count of arrests is not a count of people, so read it as enforcement, not as crossings.",
    "table", BORDER_STIM, BORDER_NOTE, "border-apprehensions", [],
    [BARRONS_95, FIVE30, PRIN_DEMO]))

QUESTIONS.append(mcq(
    2953, "practice", 4, ["2.B"], ["MIG", "GEO"], "causation",
    "The 2019 rebound in the table most directly reflects which change in who was arriving?",
    [("A", "Families from Central America seeking asylum made up more than half of apprehensions", None),
     ("B", "A surge of European tourists overstaying visas at airports",
      "Visa overstays happen at airports, not at the southwest border."),
     ("C", "A wave of Canadian workers crossing the northern border",
      "The table covers the southwest border with Mexico, not the northern border."),
     ("D", "A rise in crossings by single adults from Mexico, as in 2000",
      "By 2019 the flow had shifted toward Central American families, not single Mexican adults.")],
    "A",
    {"A": "Background: in 2019, families were 473,682 of the 851,508 apprehensions, more than half, and migrants from El Salvador, Guatemala, and Honduras made up 81 percent of all apprehensions. In 2000, single adults from Mexico dominated.",
     "B": "Background: tourists who overstay visas are counted at airports, not in Border Patrol apprehensions.",
     "C": "Background: the table covers the border with Mexico, where the 2019 arrivals came from Central America.",
     "D": "Background: single adults were only 301,806 of the 851,508 apprehensions in 2019."},
    "1. Compare the two years. In 2000, single adults from Mexico dominated the flow.\n"
    "2. In 2019, families were 473,682 of 851,508 apprehensions, more than half.\n"
    "3. Most of those families came from El Salvador, Guatemala, and Honduras, not Mexico.\n"
    "4. The rebound was a change in who arrived, not just in how many arrived.\n"
    "Remember: when a total jumps, ask whether the people behind it changed too.",
    "table", BORDER_STIM, BORDER_NOTE, "border-apprehensions", [],
    [BARRONS_95, FIVE30, PRIN_DEMO]))

# ---- Set F: the immigration debate (2954-2957) ----
QUESTIONS.append(mcq(
    2954, "practice", 3, ["1.B"], ["MIG", "SOC"], "comparison",
    "According to the passage, the central disagreement about immigration concerns which of the following?",
    [("A", "Whether immigrants should be allowed to become citizens at all in America",
      "The passage debates immigration's effects, not whether citizenship should exist."),
     ("B", "Whether the United States should trade with Latin America",
      "Trade is not the passage's subject; immigration is."),
     ("C", "Whether Congress or the courts should write immigration law",
      "The passage notes congressional failure, but the debate it describes is about immigration's effects."),
     ("D", "Whether immigration strengthens the country or strains its schools, services, and culture", None)],
    "D",
    {"A": "The passage never questions whether immigrants may become citizens.",
     "B": "The passage says nothing about trade with Latin America.",
     "C": "Congress and the courts appear only in the last lines, about who acts, not about what the debate is.",
     "D": "The passage sets two views against each other: newcomers as a source of workers and culture, and newcomers as a strain on schools, services, and culture. That clash is the heart of the debate."},
    "1. Find the two sides. One side points to new businesses, workers, and cultures.\n"
    "2. Find the other side. It worries about schools, public services, and culture.\n"
    "3. The disagreement is about effects: strength or strain.\n"
    "4. Citizenship, trade, and who writes the law are not what the two sides argue about.\n"
    "Remember: a debate passage answers to the two views it sets against each other.",
    "text", DEBATE_STIM, DEBATE_NOTE, "immigration-debate", [],
    [BARRONS_95, FIVE30, PRIN_DIV]))

QUESTIONS.append(mcq(
    2955, "practice", 4, ["5.B"], ["MIG", "SOC"], "continuity-change",
    "The debate described in the passage most closely continues which earlier pattern in American history?",
    [("A", "The debate over whether to admit new states to the Union as equals",
      "Statehood is a different question from immigration's effects."),
     ("B", "Earlier arguments over whether each new wave of immigrants would fit into American life", None),
     ("C", "The debate over whether the federal government should build railroads",
      "Railroads are not about immigration and culture."),
     ("D", "The debate over whether to keep the gold standard",
      "Money policy is unrelated to immigration.")],
    "B",
    {"A": "Background: admitting states was a question of territory and slavery, not of newcomers fitting in.",
     "B": "Background: each wave of newcomers, from the Irish in the 1840s to southern and eastern Europeans in the 1900s, faced the same worry that it would not fit in. The passage shows that argument continuing with Latin American and Asian immigrants.",
     "C": "Background: railroad building was a question of federal spending and western settlement.",
     "D": "Background: the gold standard was a debate about money, not about immigrants."},
    "1. Name the worry in the passage: newcomers changing the country's culture.\n"
    "2. Ask when Americans worried that way before. The Irish in the 1840s faced it, and so did southern and eastern Europeans in the 1900s.\n"
    "3. The group changes, but the worry repeats with each new wave.\n"
    "4. Statehood, railroads, and money policy never carried that worry.\n"
    "Remember: when a debate sounds familiar, ask which earlier group faced the same charge.",
    "text", DEBATE_STIM, DEBATE_NOTE, "immigration-debate", [],
    [BARRONS_95, FIVE30, PRIN_DIV]))

QUESTIONS.append(mcq(
    2956, "practice", 4, ["5.A"], ["MIG", "PCE"], "causation",
    "The passage's account of presidents acting on their own best illustrates which of the following?",
    [("A", "The Supreme Court writing immigration law",
      "The passage describes presidents, not courts."),
     ("B", "Congress passing a broad immigration reform law at last",
      "The passage says Congress repeatedly failed to pass one."),
     ("C", "Executive action filling the gap left by congressional deadlock", None),
     ("D", "State governments taking over border enforcement",
      "The passage describes presidential action, not state action.")],
    "C",
    {"A": "Background: courts appear in the story, but the passage's actors are presidents.",
     "B": "Background: no broad reform passed; the 2013 Senate bill died in the House.",
     "C": "Background: with Congress deadlocked, Obama created DACA by executive action in 2012, and later presidents used the same tool to reverse course. The presidency moved while Congress stood still.",
     "D": "Background: states like California acted on their own in the 1990s, but the passage describes presidents."},
    "1. Find the failure. Congress repeatedly failed to pass a broad reform.\n"
    "2. Find the response. Presidents acted on their own, starting with Obama in 2012.\n"
    "3. The pattern is deadlock in one branch and action in another.\n"
    "4. Courts writing law, Congress passing reform, and states taking over all contradict the passage.\n"
    "Remember: when Congress stalls, look for which branch moves instead.",
    "text", DEBATE_STIM, DEBATE_NOTE, "immigration-debate", [],
    [BARRONS_95, FIVE30, PRIN_DEMO]))

QUESTIONS.append(mcq(
    2957, "test", 3, ["1.A"], ["MIG", "PCE"], "continuity-change",
    "Which development best shows that the immigration debate described in the passage stayed central to national politics after 2012?",
    [("A", "The 2016 presidential campaign, in which building a wall along the southern border was a central promise", None),
     ("B", "The passage of a broad immigration reform law by Congress in 2013 after years of debate",
      "The 2013 Senate bill died in the House; no broad reform passed."),
     ("C", "The end of all deportations after 2012",
      "Deportations continued under Obama and later presidents."),
     ("D", "The closing of the Department of Homeland Security in 2017",
      "The department continued operating after 2017.")],
    "A",
    {"A": "Background: in 2016, Donald Trump made the border wall a central campaign promise, and immigration stayed at the center of national politics through the elections that followed. The debate did not fade after 2012.",
     "B": "Background: the Senate passed a reform bill in 2013, but the House never voted on it.",
     "C": "Background: Obama deported more people than any earlier president, and deportations continued afterward.",
     "D": "Background: the Department of Homeland Security, created in 2003, still operates today."},
    "1. Ask what happened after 2012. The debate did not fade; it grew louder.\n"
    "2. In 2016, the border wall became a central promise of the winning presidential campaign.\n"
    "3. Immigration stayed at the center of national politics through the elections that followed.\n"
    "4. No reform passed, deportations never ended, and Homeland Security never closed.\n"
    "Remember: a debate stays central when campaigns keep running on it.",
    "text", DEBATE_STIM, DEBATE_NOTE, "immigration-debate", [],
    [BARRONS_95, FIVE30, PRIN_DEMO]))

# ---- SAQ ----
def part(letter, prompt, model, criterion, not_earned):
    return {"part": letter, "points": 1, "prompt": prompt, "modelAnswer": model,
            "scoring": [{"points": 1, "criterion": criterion, "notEarned": not_earned}]}

def saq(num, slot, skills, themes, reasoning, diff, stim_kind, stim_text, stim_note,
        parts, figures, grounding_books, primary=None, source=None):
    q = {
        "id": f"apush-saq-{num:04d}",
        "type": "saq",
        "pool": "practice",
        "unit": 9,
        "topics": ["9.5"],
        "skills": skills,
        "themes": themes,
        "reasoning": reasoning,
        "difficulty": diff,
        "status": "draft",
        "lesson": LESSON,
        "source": source or SRC,
        "source_notes": "Barron's Premium 2027 Ch. 11, Topic 9.5; 5 Steps 2024 Ch. 29/30; Princeton Review Ch. 13. " + stim_note,
        "grounding": {"books": grounding_books, "primary_sources": primary or []},
        "stimulus": {"kind": stim_kind, "source_note": stim_note, "text": stim_text},
        "stimulus_set": None,
        "saq_slot": slot,
        "parts": parts,
        "totalPoints": 3,
    }
    if figures: q["figures"] = figures
    return q

QUESTIONS.append(saq(
    287, 1, ["1.A", "2.A"], ["MIG", "WXT"], "causation", 3,
    "text",
    "Paraphrase of a historian's account: The Immigration and Nationality Act of 1965 ended the national-origins "
    "quotas that had favored Europe since the 1920s. Its authors expected the flow to stay mostly European, but family "
    "reunification and new limits on the Western Hemisphere opened the door wider than expected. By 2000, the foreign-born "
    "population had risen from about 10 million to 31 million, and just over half of the foreign-born had been born in "
    "Latin America. Immigration, once a small share of population growth, now accounted for about a third of it.",
    "Secondary account paraphrased from the grounding books (Princeton Review Ch. 13; Barron's Premium 2027 Ch. 11).",
    [part("a", "Identify one change the 1965 act made to immigration law.",
          "The 1965 act ended the national-origins quota system that had favored immigrants from northern and western Europe since the 1920s. In its place, it set annual limits and gave priority to family reunification and skilled workers.",
          "Earns the point for identifying one change the 1965 act made, such as ending the national-origins quotas or setting family-based priorities.",
          "Naming a change from a different law, or a vague answer with nothing identified, does not earn the point."),
     part("b", "Briefly explain ONE cause of the growth in the foreign-born population after 1965.",
          "The act opened immigration from Asia and Latin America, which the old quotas had kept small. Family reunification then multiplied the flow, as each new citizen could sponsor relatives.",
          "Earns the point for explaining one cause, such as the end of the quotas, the opening to Asia and Latin America, or family reunification.",
          "Naming a cause with no explanation, or describing an effect instead, does not earn the point."),
     part("c", "Briefly explain ONE effect of post-1965 immigration on American politics.",
          "As Hispanic and Asian populations grew, both parties began competing for their votes in national elections. The growth also shifted House seats and Electoral College votes toward the South and West, where many newcomers settled.",
          "Earns the point for explaining one political effect, such as parties courting Hispanic and Asian voters or the shift of House seats to the South and West.",
          "Naming an effect with no explanation, or describing a cause instead, does not earn the point.")],
    [], [BARRONS_95, FIVE29, PRIN_DEMO]))

QUESTIONS.append(saq(
    288, 2, ["2.A", "3.A"], ["MIG", "PCE"], "causation", 3,
    "text",
    "Paraphrase of President Ronald Reagan's statement on signing the Immigration Reform and Control Act, November 6, 1986: "
    "Reagan called the law the most far-reaching reform of immigration law since 1952. He said it would grant legal status "
    "to people who had lived in the United States for years while barring employers from hiring workers without legal papers. "
    "He also warned that the law would work only if its enforcement provisions were carried out.",
    "Paraphrase of a public-domain primary source: President Ronald Reagan, statement on signing the Immigration Reform and Control Act of 1986, November 6, 1986.",
    [part("a", "Identify one provision of the 1986 law described in the statement.",
          "The law granted legal status to longtime residents who had lived in the United States for years. It also barred employers from hiring workers without legal papers.",
          "Earns the point for identifying one provision, such as legalization for longtime residents or penalties for employers who hired workers without papers.",
          "Naming a provision from a different law, or a vague answer with nothing identified, does not earn the point."),
     part("b", "Briefly explain ONE reason Reagan supported the law.",
          "Reagan wanted a law that both settled the status of longtime residents and discouraged future unauthorized immigration. Pairing legalization with employer penalties let him present the law as both fair and firm.",
          "Earns the point for explaining one reason Reagan supported the law, such as settling longtime residents' status while discouraging future unauthorized immigration.",
          "Naming a reason with no explanation, or describing an effect instead, does not earn the point."),
     part("c", "Briefly explain ONE way the law fell short of its goals.",
          "Unauthorized immigration continued after 1986, because employer penalties were rarely enforced and jobs remained available. The unauthorized population grew from about 3 million in 1986 to more than 12 million by 2007.",
          "Earns the point for explaining one shortfall, such as weak enforcement of employer penalties or the continued growth of the unauthorized population.",
          "Naming a shortfall with no explanation, or describing a provision instead, does not earn the point.")],
    [], [BARRONS_95, FIVE29, PRIN_DEMO],
    primary=["Ronald Reagan, statement on signing the Immigration Reform and Control Act of 1986 (November 6, 1986), paraphrased"]))

QUESTIONS.append(saq(
    289, 3, ["2.A", "3.A"], ["MIG", "GEO"], "causation", 3,
    "image",
    "Photograph of the beach at the United States-Mexico border, seen from the Mexican side near Tijuana in 2006. "
    "A tall metal fence runs across the sand and out into the Pacific Ocean. People gather on the beach on both sides of the fence.",
    "Photograph by James Reyes, October 2006. Public domain (released by the author).",
    [part("a", "Identify one thing the photograph shows about the United States-Mexico border.",
          "The photograph shows a tall metal fence running across the beach and out into the Pacific Ocean. People gather on the sand on both sides of the fence.",
          "Earns the point for identifying one thing the photograph shows, such as the fence running into the ocean or people on both sides of it.",
          "Naming something the photograph does not show, or a vague answer with nothing identified, does not earn the point."),
     part("b", "Briefly explain ONE cause of the border fencing shown in the photograph.",
          "Congress and presidents in the 1990s and 2000s pushed to harden the border as unauthorized crossings rose. Fences went up first in busy urban areas like San Diego and Tijuana to push crossings into harder terrain.",
          "Earns the point for explaining one cause, such as rising unauthorized crossings or the policy of hardening urban border areas first.",
          "Naming a cause with no explanation, or describing an effect instead, does not earn the point."),
     part("c", "Briefly explain ONE effect of the border enforcement shown in the photograph.",
          "Apprehensions at the southwest border fell from over 1.6 million in 2000 to about 304,000 in 2017, but crossings shifted to remote deserts. The shift made the journey more dangerous for migrants.",
          "Earns the point for explaining one effect, such as the fall in apprehensions or the shift of crossings to more dangerous desert routes.",
          "Naming an effect with no explanation, or describing a cause instead, does not earn the point.")],
    [{
        "id": "fig-apush-saq-0289",
        "file": "u9/border-fence-playas-tijuana-2006.jpg",
        "caption": "The United States-Mexico border fence at the beach near Tijuana, 2006",
        "alt": "A tall metal fence runs across a sandy beach and out into the Pacific Ocean, with people gathered on the sand on both sides",
        "license": "Public domain (released by the author, James Reyes)",
        "source_url": "https://commons.wikimedia.org/wiki/File:Borderbeachtj.jpg",
    }], [BARRONS_95, FIVE30, PRIN_DEMO]))

QUESTIONS.append(saq(
    290, 1, ["1.A", "5.A"], ["MIG", "PCE"], "causation", 3,
    "text",
    "Paraphrase of a secondary account: In 2012, President Barack Obama announced the Deferred Action for Childhood Arrivals "
    "policy, known as DACA. It let young people who had been brought to the United States without papers as children apply for "
    "protection from deportation and for work permits. Obama acted after Congress failed to pass the DREAM Act, a bill that would "
    "have given the same group a path to citizenship. DACA protected its recipients from deportation, but it gave them no path to "
    "citizenship, and later presidents moved to end or restore it.",
    "Secondary account paraphrased from the grounding books (Barron's Premium 2027 Ch. 11; 5 Steps 2024 Ch. 30).",
    [part("a", "Identify one thing the DACA policy did.",
          "DACA let young people brought to the United States without papers as children apply for protection from deportation. It also made them eligible for work permits.",
          "Earns the point for identifying one thing DACA did, such as protection from deportation or eligibility for work permits.",
          "Naming something DACA did not do, or a vague answer with nothing identified, does not earn the point."),
     part("b", "Briefly explain ONE reason Obama created DACA through executive action.",
          "Congress had failed to pass the DREAM Act, which would have given the same group a path to citizenship. With legislation blocked, Obama used his executive authority to protect the group in the meantime.",
          "Earns the point for explaining one reason, such as Congress failing to pass the DREAM Act or Obama using executive authority while legislation was blocked.",
          "Naming a reason with no explanation, or describing an effect instead, does not earn the point."),
     part("c", "Briefly explain ONE limit of DACA as a solution to the status of its recipients.",
          "DACA gave no path to citizenship, so recipients remained in a temporary status. It could also be undone by a later president, which left its recipients uncertain about their future.",
          "Earns the point for explaining one limit, such as the lack of a path to citizenship or the policy's vulnerability to reversal by a later president.",
          "Naming a limit with no explanation, or describing what DACA did instead, does not earn the point.")],
    [], [BARRONS_95, FIVE30, PRIN_DEMO]))

QUESTIONS.append(saq(
    291, 2, ["2.A", "3.B"], ["MIG", "PCE"], "causation", 3,
    "text",
    "Paraphrase of California Proposition 187, a ballot measure approved by California voters in November 1994: The measure "
    "barred people without legal immigration status from public schools, publicly funded health care, and other public services "
    "in California. It required teachers, health workers, and other public employees to check the immigration status of the "
    "people they served and report suspected violations. Supporters said the measure would discourage unauthorized immigration "
    "and cut public costs.",
    "Paraphrase of a primary source: California Proposition 187, approved by voters November 8, 1994 (59 percent to 41 percent).",
    [part("a", "Identify one thing Proposition 187 did.",
          "Proposition 187 barred people without legal status from public schools and publicly funded health care in California. It also required public employees to check immigration status and report suspected violations.",
          "Earns the point for identifying one thing Proposition 187 did, such as barring public schooling or health care or requiring status checks by public employees.",
          "Naming something the measure did not do, or a vague answer with nothing identified, does not earn the point."),
     part("b", "Briefly explain ONE reason supporters backed Proposition 187.",
          "Supporters argued that unauthorized immigration strained California's schools and public services. They said denying services would discourage new arrivals and cut public costs.",
          "Earns the point for explaining one reason supporters backed the measure, such as strain on public services or discouraging new unauthorized immigration.",
          "Naming a reason with no explanation, or describing an effect instead, does not earn the point."),
     part("c", "Briefly explain ONE effect of Proposition 187.",
          "A federal judge ruled most of the measure unconstitutional in 1997, so it was never fully put into effect. The fight over the measure also mobilized Latino voters in California, pushing many toward the Democratic Party.",
          "Earns the point for explaining one effect, such as the 1997 court ruling blocking the measure or the mobilization of Latino voters in California.",
          "Naming an effect with no explanation, or describing a provision instead, does not earn the point.")],
    [], [BARRONS_95, FIVE30, PRIN_DEMO],
    primary=["California Proposition 187 (1994), paraphrased"]))

# ---- LEQ ----
LEQ_RUBRIC = [
    {"points": 1, "skill": "6.A",
     "criterion": "Thesis: earns the point for a historically defensible claim that answers the prompt, with a clear line of reasoning.",
     "notEarned": "Restating the prompt with no claim does not earn the point."},
    {"points": 1, "skill": "4.B",
     "criterion": "Contextualization: earns the point for describing a broader historical context relevant to the prompt.",
     "notEarned": "A sentence of background with no link to the argument does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence (first point): earns the point for describing specific and relevant examples supporting one side of the argument.",
     "notEarned": "General statements with no specific example do not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence (second point): earns the point for describing specific and relevant examples supporting the other side of the argument or the limits of the first.",
     "notEarned": "Repeating the same example, or naming a limit with no specific detail, does not earn the point."},
    {"points": 1, "skill": "6.C",
     "criterion": "Analysis and reasoning: earns the point for using historical reasoning to explain relationships among pieces of evidence, linking examples to the thesis rather than listing them.",
     "notEarned": "Listing examples with no explanation of how they support the argument does not earn the point."},
    {"points": 1, "skill": "6.D",
     "criterion": "Analysis and reasoning (complexity): earns the point for a complex argument, such as corroborating, qualifying, or modifying the thesis with diverse evidence.",
     "notEarned": "A second example with no qualification or weighing does not earn the point."},
]

def leq(num, skills, themes, reasoning, diff, prompt, outline, grounding_books, source=None):
    return {
        "id": f"apush-leq-{num:04d}",
        "type": "leq",
        "pool": "practice",
        "unit": 9,
        "topics": ["9.5"],
        "skills": skills,
        "themes": themes,
        "reasoning": reasoning,
        "difficulty": diff,
        "status": "draft",
        "lesson": LESSON,
        "source": source or "original; prompt written for this question",
        "source_notes": "Barron's Premium 2027 Ch. 11, Topic 9.5; 5 Steps 2024 Ch. 29/30; Princeton Review Ch. 13.",
        "grounding": {"books": grounding_books, "primary_sources": []},
        "prompt": prompt,
        "modelOutline": outline,
        "rubric": LEQ_RUBRIC,
        "stimulus": {"kind": "none", "source_note": "No stimulus; LEQ prompt only."},
        "stimulus_set": None,
        "totalPoints": 6,
    }

QUESTIONS.append(leq(
    96, ["6.A", "6.B"], ["MIG", "GEO", "PCE"], "causation", 4,
    "Evaluate the extent to which immigration caused the shift of political power toward the South and West between 1980 and 2020.",
    "Thesis: Immigration was the main engine of the South and West's rise, since newcomers from Latin America and Asia settled heavily there, but internal migration shared the credit, so immigration caused most, not all, of the shift.\n"
    "Context: After 1965, immigration rose sharply and its sources shifted from Europe to Latin America and Asia, while the Sun Belt's defense industries, cheap land, and air conditioning had already been drawing Americans south and west since World War II.\n"
    "Evidence of immigration: Legal immigration rose from 4.4 million in the 1970s to more than 10 million in each decade after 2000, with most newcomers from Latin America and Asia settling in California, Texas, Florida, and Arizona; the Hispanic share of the population rose from 6.4 percent in 1980 to 18.7 percent in 2020.\n"
    "Evidence of the shift: After the 2020 census, Texas gained two House seats and Florida, North Carolina, Montana, Oregon, and Colorado each gained one, while the Northeast and Midwest lost seats, shifting Electoral College weight south and west.\n"
    "Evidence of the other engine: Retirees moved to Florida, workers followed defense and service jobs to the Sun Belt, and California even lost a House seat in 2020 as its growth slowed, showing that internal migration mattered too.\n"
    "Complexity: Immigration and internal migration reinforced each other, since newcomers filled Sun Belt jobs and their children added to the region's growth, but the shift began before the immigration wave peaked, so immigration sped up a move already under way.",
    [BARRONS_95, FIVE29, PRIN_DEMO]))

QUESTIONS.append(leq(
    97, ["6.A", "6.B"], ["MIG", "PCE"], "continuity-change", 4,
    "Evaluate the extent to which United States immigration policy changed between 1965 and 2016.",
    "Thesis: Immigration policy changed deeply in who could enter, yet stayed the same in its core tension, since every reform after 1965 opened some doors while tightening enforcement at the border.\n"
    "Context: The 1920s national-origins quotas had favored northern and western Europe for forty years, and the 1965 act ended them, setting family reunification and skilled workers as the new priorities.\n"
    "Evidence of change: The 1965 act shifted the main sources from Europe to Latin America and Asia; the 1986 Immigration Reform and Control Act legalized about 2.7 million longtime residents and added employer penalties; in 2012, Obama created DACA by executive action for young people brought here as children.\n"
    "Evidence of continuity: Enforcement never went away, since the 1986 law added employer sanctions, the 1990s brought border fencing and the Prevention Through Deterrence strategy, and the 2016 campaign promised a border wall.\n"
    "Evidence of limits: Congress repeatedly failed to pass a broad reform, including the 2007 bill and the 2013 Senate bill, so policy moved by executive action instead, and DACA gave no path to citizenship.\n"
    "Complexity: The change was real but uneven, since the door opened wider for legal immigrants while closing harder for unauthorized ones, and the same Congress that legalized millions in 1986 could not agree on the next reform for thirty years.",
    [BARRONS_95, FIVE30, PRIN_DEMO]))

if __name__ == "__main__":
    os.makedirs(QDIR, exist_ok=True)
    for q in QUESTIONS:
        path = os.path.join(QDIR, q["id"] + ".json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(q, f, indent=1, sort_keys=True)
            f.write("\n")
        print("wrote", path)
    print(f"total {len(QUESTIONS)} questions")
