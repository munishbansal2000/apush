#!/usr/bin/env python3
"""Write APUSH Unit 4 Topic 4.14 (Causation in Period 4): 17 MCQ (1166-1182)
+ 2 SAQ (0131-0132). All draft status. Last topic of Unit 4.
Stimuli verified against published texts and public data (see source_note
fields). Run: python3 tools/write_u4t414.py  (from build/passmaster/)
"""
import json, os, re, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QDIR = os.path.join(ROOT, "questions")
POOL = "/home/hatch/workspace/apush/assets/images"

G_41 = {"book": "barrons-2027", "chapter": "Chapter 6",
        "section": "Topic 4.1 Contextualizing Period 4"}
G_43 = {"book": "barrons-2027", "chapter": "Chapter 6",
        "section": "Topic 4.3 Politics and Regional Interests"}
G_45 = {"book": "barrons-2027", "chapter": "Chapter 6",
        "section": "Topic 4.5 The Market Revolution: Economic Transformations"}
G_48 = {"book": "barrons-2027", "chapter": "Chapter 6",
        "section": "Topic 4.8 Jackson and Federal Power"}
G_411 = {"book": "barrons-2027", "chapter": "Chapter 6",
         "section": "Topic 4.11 An Age of Reform"}
G_413 = {"book": "barrons-2027", "chapter": "Chapter 6",
         "section": "Topic 4.13 The Society of the South in the Early Republic"}
G_414 = {"book": "barrons-2027", "chapter": "Chapter 6",
         "section": "Topic 4.14 Subject to Debate"}
G_5S_MFG = {"book": "5steps-2024", "chapter": "Chapter 13",
            "section": "The Rise of Manufacturing"}
G_5S_REF = {"book": "5steps-2024", "chapter": "Chapter 13",
            "section": "An Age of Reform"}
G_5S_JACK = {"book": "5steps-2024", "chapter": "Chapter 13",
             "section": "Jacksonian Democracy"}
G_PR_SUM = {"book": "princeton-25e", "chapter": "Chapter 8",
            "section": "Chapter 8 Summary"}

ERIE_FIG = {
    "file": "u4/original-misc-us-culture-02.png",
    "source_url": "https://upload.wikimedia.org/wikipedia/commons/f/f1/New_York_celebration_for_the_Erie_Canal_1825.png",
    "license": "Public domain",
    "caption": "New York harbor celebrates the Erie Canal's opening, 1825. Flag-decked ships and steamboats crowd the water.",
    "alt": "A print of New York harbor in 1825: dozens of sailing ships and steamboats, flags flying, crowd the water to celebrate the opening of the Erie Canal",
}

# --- verified stimuli -------------------------------------------------------
S_ERIE = ("This print shows New York harbor in 1825, crowded with sailing ships "
 "and steamboats flying flags to celebrate the opening of the Erie Canal.\n\n"
 "The Erie Canal, completed in 1825, joined the Hudson River to the Great Lakes. "
 "Canal boats soon carried farm goods east to New York City and manufactured goods "
 "west to the Great Lakes.")

S_POP = ("Population of the United States, counted by the federal census:\n\n"
 "| Year | Population |\n| --- | --- |\n| 1800 | 5,308,483 |\n| 1820 | 9,638,453 |\n| 1840 | 17,069,453 |\n\n"
 "Miles of railroad track in operation: 23 miles in 1830 and 2,818 miles in 1840.\n\n"
 "Source: United States census counts, 1800\u20131840; National Bureau of Economic "
 "Research, Business Annals, railroad mileage.")

S_TOCQ = ("Alexis de Tocqueville, Democracy in America (1835), on the peoples of "
 "the United States:\n\n"
 "\u201cThree races naturally distinct, and I might almost say hostile to each other, "
 "are discoverable among them at the first glance. ... fortune has brought them "
 "together on the same soil, where, although they are mixed, they do not amalgamate, "
 "and each race fulfils its destiny apart.\u201d\n\n"
 "\u201cAs soon as it is admitted that the whites and the emancipated blacks are placed "
 "upon the same territory in the situation of two alien communities, it will readily "
 "be understood that there are but two alternatives for the future; the negroes and "
 "the whites must either wholly part or wholly mingle.\u201d\n\n"
 "\u201cI do not imagine that the white and black races will ever live in any country "
 "upon an equal footing.\u201d\n\n"
 "Background: Tocqueville, a French visitor, traveled in the United States in "
 "1831\u20131832 and published Democracy in America in 1835.")

S_JACKSON = ("Andrew Jackson, Farewell Address, March 4, 1837:\n\n"
 "\u201cAt every hazard, and by every sacrifice, this Union must be preserved.\u201d\n\n"
 "\u201cIf the sordid feelings of mere selfishness shall usurp the place which ought "
 "to be filled by public spirit, the legislation of Congress will soon be converted "
 "into a scramble for personal and sectional advantages.\u201d\n\n"
 "Background: Jackson spoke as he left the presidency after two terms that included "
 "the nullification crisis of 1832\u20131833, when South Carolina tried to void the "
 "federal tariff.")

S_GRIMKE = ("Angelina Grimk\u00e9, Appeal to the Christian Women of the South (1836):\n\n"
 "\u201cBut perhaps you will be ready to query, why appeal to women on this subject? "
 "We do not make the laws which perpetuate slavery. No legislative power is vested "
 "in us; we can do nothing to overthrow the system, even if we wished to do so. To "
 "this I reply, I know you do not make the laws, but I also know that you are the "
 "wives and mothers, the sisters and daughters of those who do; and if you really "
 "suppose you can do nothing to overthrow slavery, you are greatly mistaken. You can "
 "do much in every way: four things I will name. 1st. You can read on this subject. "
 "2d. You can pray over this subject. 3d. You can speak on this subject. 4th. You can "
 "act on this subject.\u201d\n\n"
 "Grimk\u00e9 added that laws forbidding Southerners to free enslaved people or teach "
 "them to read, \u201csuch wicked laws ought to be no barrier in the way of your "
 "duty.\u201d\n\n"
 "Background: Grimk\u00e9 was born into a slaveholding family in Charleston, South "
 "Carolina, and had moved north to join the abolitionist cause.")


def mcq(num, pool, diff, key, skills, themes, grounding, prim, stim, stim_set,
        source, stem, opts, rats, general):
    """opts: list of (letter, text, misconception-or-None). Key carries None."""
    options = []
    for letter, text, misc in opts:
        o = {"key": letter, "text": text}
        if misc is not None:
            o["misconception"] = misc
        options.append(o)
    r = dict(rats)
    r["general"] = general
    q = {
        "id": f"apush-mcq-{num:04d}",
        "type": "mcq",
        "unit": 4,
        "topics": ["4.14"],
        "lesson": "apush-u4-l5",
        "status": "draft",
        "pool": pool,
        "difficulty": diff,
        "answerKey": key,
        "skills": skills,
        "themes": themes,
        "reasoning": "causation",
        "grounding": {"books": grounding, "primary_sources": prim},
        "stimulus": stim,
        "stimulus_set": stim_set,
        "source": source,
        "stem": stem,
        "options": options,
        "rationales": r,
    }
    return q


def erie_stim():
    return {"kind": "image", "text": S_ERIE,
            "source_note": "Print: New York celebration for the Erie Canal, 1825, "
            "public domain (Wikimedia Commons). Canal facts from Barron's Premium "
            "2027, Chapter 6, Topic 4.5."}


def erie_fig(num):
    f = dict(ERIE_FIG)
    f["id"] = f"fig-apush-mcq-{num:04d}"
    return f


def text_stim(text, note):
    return {"kind": "text", "text": text, "source_note": note}


QUESTIONS = []

# --- Set 1: erie-celebration-1825 (1166-1168) -------------------------------
for num, pool, diff, key, skills, themes, stem, opts, rats, general in [
 (1166, "practice", 2, "C", ["1.B", "3.A"], ["WXT", "NAT"],
  "What does the celebration in the print best show about how New Yorkers viewed the canal?",
  [("A", "They saw it as a private business deal that concerned only merchants",
    "The public parade of ships shows the canal was a civic event, not a private deal."),
   ("B", "They saw it as a military victory over Britain",
    "No battle or enemy appears in the print; the canal was a peacetime project."),
   ("C", "They saw it as a great public achievement for their city and state", None),
   ("D", "They saw it as a religious festival to bless the harvest",
    "The ships and flags mark a civic celebration, not a church festival.")],
  {"A": "The harbor parade was public, not private. A city-wide fleet celebration shows the canal belonged to everyone, not only to merchants.",
   "B": "Nothing in the print shows a war. The ships fly flags of celebration, and the canal was built in peacetime.",
   "C": "The whole harbor turned out to cheer the canal. New Yorkers treated its opening as a triumph for their city and state, not as routine news.",
   "D": "The print shows ships, not worship. A harbor full of flag-decked boats marks a civic celebration, not a religious festival."},
  "1. Look at what is happening. A whole harbor of ships, flags flying, has gathered to cheer one event.\n"
  "2. Ask why a city would celebrate a ditch full of water. The canal joined the Hudson to the Great Lakes, so it promised trade and growth.\n"
  "3. Name the feeling. People do not throw a fleet parade for routine news. They celebrate what they see as a great public achievement.\n"
  "Remember: when a crowd celebrates a project, ask what the project promised them."),
 (1167, "practice", 3, "A", ["1.B", "3.A"], ["WXT", "NAT"],
  "The print shows sailing ships and steamboats together in the harbor. What does that mix best show about transport in the 1820s?",
  [("A", "Steam power was joining sail, not yet replacing it, on American waters", None),
   ("B", "Sailing ships had already vanished from American harbors by 1825",
    "The print itself shows sailing ships everywhere in the harbor."),
   ("C", "Steamboats had made canals useless before the canal even opened",
    "The celebration is for the canal, and steamboats and canals worked together."),
   ("D", "Only the federal government owned ships that could use the canal",
    "The harbor shows many merchant ships, not a fleet owned by the federal government.")],
  {"A": "Both kinds of ship share the harbor. Steam was new and growing, but sail still carried most trade, so the change came step by step.",
   "B": "Look at the print again. Sailing ships fill the harbor, so sail had not vanished.",
   "C": "The crowd is cheering the canal. Canals and steamboats worked together; neither made the other useless.",
   "D": "The ships wear many flags and carry cargo. They are merchant vessels, not a fleet owned by the federal government."},
  "1. Look at the mix. Tall sailing ships stand beside low steamboats in the same harbor.\n"
  "2. Ask what the mix means. If steam had already won, sail would be gone. If steam had not arrived, no steamboats would be there.\n"
  "3. Name the pattern. New transport joined old transport, and the change came step by step, not all at once.\n"
  "Remember: when old and new appear side by side, the change is still under way."),
 (1168, "practice", 4, "D", ["2.B", "4.A"], ["WXT", "SOC", "NAT"],
  "The canal tied the East to the West, yet by the 1840s the nation was more divided than in 1825. Which fact best explains that puzzle?",
  [("A", "The canal's tolls drove New York City into bankruptcy",
    "Tolls made the canal pay, and New York City grew into the nation's busiest port."),
   ("B", "Western farmers stopped selling grain to the East after 1825",
    "Western farm trade to the East grew after the canal opened."),
   ("C", "The canal carried only Southern cotton, so the North gained nothing",
    "The canal ran east and west, carrying grain east; cotton traveled down the Mississippi."),
   ("D", "The canal linked free-labor regions, while Southern cotton depended on enslaved labor", None)],
  {"A": "The canal paid for itself from tolls. New York City grew, so bankruptcy is the wrong story.",
   "B": "The canal's purpose was western grain for eastern buyers. That trade grew, so farmers did not stop selling.",
   "C": "Check the map. The canal runs east and west, not south. Cotton went down the Mississippi, not through the canal.",
   "D": "The same market tied the free-labor North and West together, while the cotton South ran on enslaved labor. One market held two labor systems, and the gap between them widened."},
  "1. Start with what the canal did. It tied eastern cities to western farms, so the free-labor regions grew together.\n"
  "2. Ask what it did not tie. The South sold cotton grown by enslaved labor, a different economy on a different river system.\n"
  "3. Name the puzzle's answer. Better links joined the like-minded regions and left the unlike region further apart.\n"
  "Background: The South's cotton crop grew from 73,000 bales in 1800 to more than 1.3 million bales in 1840.\n"
  "Remember: a link that joins similar places can still leave different places further apart."),
]:
    q = mcq(num, pool, diff, key, skills, themes, [G_45, G_414, G_5S_MFG],
            ["New York celebration for the Erie Canal, 1825 (print)"],
            erie_stim(), "erie-celebration-1825",
            "original; print public domain, New York celebration for the Erie Canal, 1825",
            stem, opts, rats, general)
    q["figures"] = [erie_fig(num)]
    QUESTIONS.append(q)

# --- Set 2: population-railroads-1840 (1169-1171) ---------------------------
POP_STIM = text_stim(S_POP,
    "Population from United States census counts, 1800-1840; railroad mileage "
    "from National Bureau of Economic Research, Business Annals (23 miles in 1830; "
    "2,818 miles in 1840).")
for num, pool, diff, key, skills, themes, stem, opts, rats, general in [
 (1169, "test", 2, "A", ["1.A", "3.A"], ["MIG", "GEO"],
  "According to the tables, about how many times larger was the population in 1840 than in 1800?",
  [("A", "About three times larger", None),
   ("B", "About two times larger",
    "Two times 5.3 million is about 10.6 million, well short of 17 million."),
   ("C", "About ten times larger",
    "Ten times 5.3 million is about 53 million, far above 17 million."),
   ("D", "About the same size",
    "The population more than tripled, so it was far from the same size.")],
  {"A": "Divide 17 million by 5.3 million. The answer is about 3.2, so about three times larger is right.",
   "B": "Two times 5.3 million is 10.6 million. The 1840 count of 17 million is much larger than that.",
   "C": "Ten times 5.3 million is 53 million. The 1840 count of 17 million is much smaller than that.",
   "D": "The table shows 5.3 million in 1800 and 17 million in 1840. The population grew, so it was not the same size."},
  "1. Read the two numbers. The census counted about 5.3 million people in 1800 and about 17.1 million in 1840.\n"
  "2. Divide to compare. Seventeen divided by five is about three, with a little left over.\n"
  "3. Name the size of the change. A country that triples in forty years is growing fast.\n"
  "Remember: to compare two counts, divide the later one by the earlier one."),
 (1170, "practice", 3, "C", ["2.B", "3.A"], ["GEO", "WXT"],
  "The population more than tripled while railroad mileage grew from 23 miles to more than 2,800 miles. Taken together, what do the two tables best show about the United States by 1840?",
  [("A", "The nation had grown smaller and easier to govern",
    "Both tables show growth, not shrinking."),
   ("B", "Farming had given way to factory work for most Americans by 1840",
    "Most Americans still farmed in 1840; factories employed only a small share."),
   ("C", "The nation had grown far larger and more connected than in 1800", None),
   ("D", "Railroads had replaced farming as the main American livelihood",
    "Railroads carried goods; they did not employ most Americans, who still farmed.")],
  {"A": "The tables point the other way. Population tripled and railroads spread, so the nation grew larger, not smaller.",
   "B": "The tables say nothing about factory jobs. In 1840 most Americans still worked the land.",
   "C": "Three times the people and a hundred times the railroad miles mean a bigger, better-linked nation than the small republic of 1800.",
   "D": "Railroads moved goods and people. They did not replace farming, which still fed and employed most Americans."},
  "1. Put the two tables together. People tripled, and railroad miles grew more than a hundred times over in a single decade.\n"
  "2. Ask what both changes mean. More people spread over more land, joined by faster transport, is a larger and more connected nation.\n"
  "3. Name the scale. The republic of 1800 was small and coastal; by 1840 it was continental in reach.\n"
  "Remember: when two measures of size both jump, the whole country has changed scale."),
 (1171, "practice", 4, "B", ["2.B", "4.A"], ["PCE", "SOC"],
  "By 1840 the nation held three times as many people and far more railroad miles than in 1800. Why did that rapid growth make the slavery question harder to settle?",
  [("A", "Growth ended the cotton trade, so the South had nothing left to defend",
    "The cotton trade grew with the nation, so the South had more, not less, to defend."),
   ("B", "Each new territory forced a fresh decision about slavery's spread", None),
   ("C", "Railroads let Congress ban slavery everywhere at once",
    "Congress passed no such ban, and railroads do not make laws."),
   ("D", "Population growth made voters stop caring about slavery",
    "Growth sharpened the fight, as the Missouri crisis and later debates showed.")],
  {"A": "Cotton kept growing through the whole period. The South defended slavery more fiercely, not less.",
   "B": "Growth meant new land and new states. Every new territory raised the same question the Missouri Compromise had only postponed.",
   "C": "Railroads carry freight, not laws. No Congress of this period banned slavery everywhere.",
   "D": "Voters cared more, not less. Each new territory made the slavery question a live election issue."},
  "1. Follow the growth. More people and more land meant new territories asking to join the Union.\n"
  "2. Ask what each new territory forced. Every admission raised the same question: would slavery spread there or not?\n"
  "3. Name the pattern. The Missouri Compromise had settled one case, not the question, so growth kept reopening it.\n"
  "Background: The Missouri Compromise of 1820 admitted Missouri as a slave state and Maine as a free state, and drew a line at 36 degrees 30 minutes.\n"
  "Remember: when growth keeps adding new cases, one compromise cannot settle the question for good."),
]:
    QUESTIONS.append(mcq(num, pool, diff, key, skills, themes, [G_41, G_414, G_5S_MFG],
        ["United States census counts, 1800-1840"],
        POP_STIM, "population-railroads-1840",
        "original; data from United States census counts and National Bureau of Economic Research, Business Annals",
        stem, opts, rats, general))

# --- Set 3: tocqueville-three-races-1835 (1172-1175) -------------------------
TOCQ_STIM = text_stim(S_TOCQ,
    "Quotations verbatim from Alexis de Tocqueville, Democracy in America, vol. 1, "
    "ch. 18 (Reeve translation, 1835), public domain, as printed on Wikisource.")
for num, pool, diff, key, skills, themes, stem, opts, rats, general in [
 (1172, "practice", 3, "B", ["1.B", "3.A"], ["SOC", "NAT"],
  "What did Tocqueville mean when he wrote that the three races 'do not amalgamate'?",
  [("A", "They had never met before Tocqueville arrived",
    "The passage says fortune brought them together on the same soil."),
   ("B", "They shared the soil but stayed separate peoples", None),
   ("C", "They had already blended into one American people",
    "The passage says the opposite: they do not mix into one people."),
   ("D", "They lived on separate continents and never traded",
    "The passage places them together on the same soil.")],
  {"A": "The passage says fortune brought them together on the same soil. They had met; they had not mixed.",
   "B": "Mixed but not joined: the races shared the soil while each fulfilled its destiny apart.",
   "C": "Amalgamate means to blend into one. Tocqueville says plainly that they do not.",
   "D": "The passage puts all three on the same soil. Separate continents is the opposite of what he describes."},
  "1. Read the sentence slowly. The races are mixed on the same soil, yet they do not amalgamate.\n"
  "2. Translate the hard word. To amalgamate is to blend into one people, so not amalgamating means staying apart.\n"
  "3. Name the meaning. They shared the land while each race followed its own separate path.\n"
  "Remember: when a writer says two things are mixed but not joined, look for the wall between them."),
 (1173, "practice", 3, "D", ["2.B", "3.A"], ["SOC", "NAT"],
  "Tocqueville wrote that freed Black people and whites stood as 'two alien communities.' What did he think that meant for the future?",
  [("A", "Slavery would end quietly on its own",
    "Tocqueville describes a hard choice ahead, not a quiet ending."),
   ("B", "The races would soon forget their differences",
    "He doubted the races would ever live on an equal footing."),
   ("C", "The federal government would force the races to mix together",
    "Tocqueville names no government power that could force mixing."),
   ("D", "The races must part or mix, and he doubted equal footing", None)],
  {"A": "Nothing in the passage promises a quiet end. Tocqueville sees a choice between parting and mixing, both hard.",
   "B": "He says the opposite. He does not imagine the races ever living on an equal footing.",
   "C": "The passage gives no such power to the government. The choice he names is between the peoples themselves.",
   "D": "Only two futures are open, parting or mixing, and he doubts equal footing will ever come."},
  "1. Read the choice Tocqueville offers. Two peoples on one territory must either wholly part or wholly mingle.\n"
  "2. Add his doubt. He does not imagine the white and black races ever living on an equal footing.\n"
  "3. Name the future he expects. Separation or mixing, with equality unlikely, is a hard road either way.\n"
  "Remember: when a writer lists only two futures, both of them are usually hard."),
 (1174, "test", 4, "A", ["2.B", "4.A"], ["PCE", "NAT"],
  "Tocqueville wrote in 1835, when the Missouri Compromise still held and abolitionism was young. Why does his warning matter for understanding the rest of Period 4?",
  [("A", "He named slavery as the danger that could break the Union", None),
   ("B", "He predicted the exact year the Union would break",
    "Tocqueville gave no date; he warned about a danger, not a calendar."),
   ("C", "He proved that the North and South had no economic ties",
    "The North and South were deeply tied by cotton and trade."),
   ("D", "He showed that Native peoples would soon govern the West",
    "Tocqueville described hardship for Native peoples, not power.")],
  {"A": "He looked past tariffs and trade to the three races. Slavery was the divide he thought could break the Union.",
   "B": "No year appears in the passage. Tocqueville warns of a danger, not a date.",
   "C": "The regions were tied together by cotton, mills, and trade. Tocqueville never says otherwise.",
   "D": "The passage gives Native peoples no such future. Tocqueville writes of their suffering and decline."},
  "1. Note the date. Tocqueville wrote in 1835, before Texas, before the Mexican War, before the fiercest slavery fights.\n"
  "2. Ask what he saw early. He saw three peoples who did not mix, and slavery as the divide between two of them.\n"
  "3. Name why it matters. The fights of the 1840s over new land were the danger he had already named.\n"
  "Background: The Missouri Compromise of 1820 had postponed the slavery question, not settled it.\n"
  "Remember: an early warning matters when later events follow the path it traced."),
 (1175, "practice", 3, "C", ["3.B", "3.A"], ["SOC", "NAT"],
  "A historian using this passage should be most careful about which of the following?",
  [("A", "Tocqueville wrote in French, so no American read his book",
    "The book was translated into English and widely read in America."),
   ("B", "Tocqueville never visited the United States at all",
    "Tocqueville toured the United States in 1831 and 1832."),
   ("C", "Tocqueville wrote in 1835, before Texas and the Mexican War", None),
   ("D", "Tocqueville supported slavery and wanted it to spread",
    "Nothing in the passage defends slavery. Tocqueville writes about it as a danger to the Union, not as a good.")],
  {"A": "The book was translated and read in America. Writing first in French did not keep Americans from reading it.",
   "B": "The background note says he traveled in the United States in 1831 and 1832. He saw the country himself.",
   "C": "A witness from 1835 cannot describe the 1840s. His warning predates Texas and the Mexican War, so use it for its own time.",
   "D": "Nothing in the passage defends slavery. Tocqueville writes about it as a danger to the Union, not as a good."},
  "1. Ask when the witness wrote. Tocqueville published in 1835, after a tour in 1831 and 1832.\n"
  "2. Ask what came later. Texas joined the Union in 1845, and the Mexican War followed in 1846.\n"
  "3. Name the limit. His warning is strong evidence about 1835, and only a forecast about the 1840s.\n"
  "Background: Tocqueville was a French aristocrat writing for French readers, not an American voter.\n"
  "Remember: always check a source's date against the events you want it to explain."),
]:
    QUESTIONS.append(mcq(num, pool, diff, key, skills, themes, [G_413, G_414, G_PR_SUM],
        ["Alexis de Tocqueville, Democracy in America, 1835"],
        TOCQ_STIM, "tocqueville-three-races-1835",
        "original; stimulus verbatim from Alexis de Tocqueville, Democracy in America, vol. 1, ch. 18 (1835), public domain",
        stem, opts, rats, general))

# --- Set 4: jackson-farewell-1837 (1176-1179) -------------------------------
JACK_STIM = text_stim(S_JACKSON,
    "Quotations verbatim from Andrew Jackson, Farewell Address, March 4, 1837, "
    "public domain, as printed by the University of Texas Core Texts collection.")
for num, pool, diff, key, skills, themes, stem, opts, rats, general in [
 (1176, "practice", 2, "D", ["1.A", "3.A"], ["PCE", "NAT"],
  "What did Jackson say must be preserved 'at every hazard'?",
  [("A", "The Second Bank of the United States",
    "Jackson destroyed the Bank; he would not call for preserving it."),
   ("B", "The right of states to nullify federal laws",
    "Jackson fought nullification in 1833, so he would not defend it here."),
   ("C", "The spoils system",
    "The passage says nothing about government jobs or the spoils system."),
   ("D", "The Union", None)],
  {"A": "Jackson vetoed the Bank's recharter and removed its deposits. Preserving the Bank is the opposite of his policy.",
   "B": "Jackson answered nullification with a proclamation and a Force Bill. He would not call nullification worth preserving.",
   "C": "The passage never mentions offices or appointments. The spoils system is not what Jackson says to preserve.",
   "D": "His own words give the answer. The Union must be preserved at every hazard and by every sacrifice."},
  "1. Read the sentence. Jackson names one thing to preserve at every hazard and by every sacrifice.\n"
  "2. Check the words. The sentence ends with the Union, not the Bank, not nullification, not offices.\n"
  "3. Name the answer. The Union is the thing Jackson says comes first.\n"
  "Remember: when a writer names one thing above all, that thing is the answer."),
 (1177, "practice", 3, "B", ["1.B", "3.A"], ["PCE", "NAT"],
  "According to Jackson, what would turn Congress into 'a scramble for personal and sectional advantages'?",
  [("A", "Too many states joining the Union at once",
    "Jackson feared selfishness, not the number of states."),
   ("B", "Lawmakers putting section first, ahead of the common good", None),
   ("C", "The president vetoing too many bills in Congress",
    "Jackson names selfishness in Congress, not vetoes by the president."),
   ("D", "Foreign nations interfering in American trade",
    "The passage is about selfishness at home, not interference from abroad.")],
  {"A": "Jackson warns about motives, not size. More states do not by themselves make a scramble.",
   "B": "Selfishness usurping public spirit means each section grabbing for itself. That is the scramble Jackson fears.",
   "C": "The veto is the president's tool, not Congress's. Jackson blames the spirit inside Congress itself.",
   "D": "No foreign nation appears in the passage. The scramble Jackson fears is made at home."},
  "1. Read the warning. Selfishness takes the place of public spirit, and then Congress scrambles for sectional gain.\n"
  "2. Translate the words. Public spirit means serving the whole country; selfishness means serving your own section.\n"
  "3. Name the cause. When lawmakers serve their section first, lawmaking becomes a scramble.\n"
  "Remember: a warning about motives is a warning about what people will do next."),
 (1178, "practice", 4, "A", ["2.B", "4.A"], ["PCE", "NAT"],
  "Jackson had crushed nullification in 1833, yet in 1837 he still warned that the Union was in danger. What does that pair of facts best show?",
  [("A", "Defeating nullification once did not end the sectional quarrels", None),
   ("B", "Jackson had changed his mind and now supported nullification",
    "In 1837 he still insists the Union must be preserved, so he had not changed sides."),
   ("C", "The tariff had been abolished entirely by 1837",
    "The Compromise Tariff lowered rates step by step; tariffs were not abolished."),
   ("D", "South Carolina had already left the Union by 1837",
    "South Carolina stayed in the Union after the compromise of 1833.")],
  {"A": "One victory settled one crisis. The selfishness Jackson names in 1837 is the same quarrel, still alive.",
   "B": "His 1837 words repeat his 1833 stand. He still says the Union must be preserved at every hazard.",
   "C": "The Compromise Tariff of 1833 cut rates over ten years. A tariff still stood in 1837.",
   "D": "South Carolina accepted the Compromise Tariff and stayed. No state had left the Union in 1837."},
  "1. Put the two dates together. Jackson beat nullification in 1833 and still feared for the Union in 1837.\n"
  "2. Ask what survived the victory. The tariff fight ended, but the habit of putting section before Union did not.\n"
  "3. Name the lesson. Winning one fight does not cure the quarrel behind it.\n"
  "Background: The Compromise Tariff of 1833 lowered rates gradually over ten years and ended the crisis.\n"
  "Remember: when a danger outlives its first defeat, look for the quarrel underneath it."),
 (1179, "test", 3, "C", ["2.B", "4.A"], ["PCE", "GEO"],
  "Which development of the 1840s most directly proved Jackson's fear right?",
  [("A", "The building of the first railroads",
    "Railroads were a transport change, not a fight over sectional advantage in Congress."),
   ("B", "The Second Great Awakening's camp meetings in the 1830s",
    "Revivals were about religion, not about sections scrambling for advantage in Congress."),
   ("C", "The annexation of Texas, and the fight over slavery's spread", None),
   ("D", "The invention of the telegraph",
    "The telegraph carried news faster; it did not set sections against each other in Congress.")],
  {"A": "Railroads linked the country. They did not make Congress scramble for sectional advantage.",
   "B": "Camp meetings spread religion. Jackson's fear was about selfish lawmaking, not about revivals.",
   "C": "Texas brought slavery's spread back into Congress. Each side scrambled for its own section's advantage, just as Jackson warned.",
   "D": "The telegraph was a tool for sending messages. It did not cause the sectional scramble Jackson feared."},
  "1. Recall the fear. Jackson warned that selfishness would turn Congress into a scramble for sectional advantage.\n"
  "2. Ask what the 1840s supplied. Texas annexation forced Congress to decide whether slavery would spread west.\n"
  "3. Name the proof. The fight over Texas was exactly the scramble Jackson had described.\n"
  "Background: Texas, where settlers had brought slavery onto cotton land, was annexed in 1845.\n"
  "Remember: a warning is proved when later events play out the way it described."),
]:
    QUESTIONS.append(mcq(num, pool, diff, key, skills, themes, [G_48, G_414, G_5S_JACK],
        ["Andrew Jackson, Farewell Address, March 4, 1837"],
        JACK_STIM, "jackson-farewell-1837",
        "original; stimulus verbatim from Andrew Jackson, Farewell Address, March 4, 1837, public domain",
        stem, opts, rats, general))

# --- Set 5: grimke-appeal-1836 (1180-1182) ----------------------------------
GRIM_STIM = text_stim(S_GRIMKE,
    "Quotations verbatim from Angelina Grimk\u00e9, Appeal to the Christian Women "
    "of the South, The Anti-Slavery Examiner, September 1836, public domain, as "
    "printed on Wikisource.")
for num, pool, diff, key, skills, themes, stem, opts, rats, general in [
 (1180, "practice", 2, "B", ["1.B", "3.A"], ["SOC", "PCE"],
  "Why did Grimk\u00e9 appeal to women, even though she admits they 'do not make the laws'?",
  [("A", "Women already held most seats in Congress",
    "Women could not vote or hold office in 1836."),
   ("B", "Women could reach the lawmakers, and read, pray, speak, and act", None),
   ("C", "Women owned most of the enslaved people in the South",
    "Grimk\u00e9 says nothing of the kind; she appeals to women as wives and mothers, not as owners."),
   ("D", "Women were the only Southerners who opposed slavery",
    "Grimk\u00e9 appeals to women because many had not yet acted, not because they alone opposed slavery.")],
  {"A": "Women held no seats in Congress in 1836. Grimk\u00e9 knows this, which is why she appeals to them differently.",
   "B": "They are the wives and mothers, the sisters and daughters of lawmakers. They can reach the lawmakers, and they can act themselves.",
   "C": "The passage never says women owned most enslaved people. Grimk\u00e9 addresses them as family members of lawmakers.",
   "D": "Grimk\u00e9 is trying to wake her readers to action. If they already led the opposition, her appeal would be needless."},
  "1. Read Grimk\u00e9's own question. She asks why she appeals to women who make no laws.\n"
  "2. Read her answer. Women are the wives and mothers of the lawmakers, and they can read, pray, speak, and act.\n"
  "3. Name the point. Power without a vote still counts, when it reaches the people who vote.\n"
  "Remember: when a writer admits a weakness, look for the strength she offers instead."),
 (1181, "practice", 3, "A", ["2.B", "3.A"], ["SOC", "ARC"],
  "Grimk\u00e9's appeal best illustrates which chain of causes in Period 4?",
  [("A", "The Awakening's belief in perfecting society led converts into abolition", None),
   ("B", "The cotton gin made slavery unprofitable, so Southerners welcomed abolition",
    "The cotton gin made slavery more profitable, not less."),
   ("C", "Congress had already banned slavery, and Grimk\u00e9 was celebrating the fact",
    "Slavery was legal and growing in 1836; Congress had banned nothing of the kind."),
   ("D", "The market revolution ended all reform movements by 1836",
    "Reform was growing in the 1830s, not ending.")],
  {"A": "Revival preaching taught that people could perfect themselves and then perfect society. Grimk\u00e9 carries that belief straight into abolition.",
   "B": "The gin cleaned cotton fast, so planters grew more of it. Slavery grew with the gin, it did not fade.",
   "C": "Congress banned only the importation of enslaved people, in 1808. Slavery itself stayed legal and grew.",
   "D": "The 1830s were the great decade of reform: temperance, abolition, schools, and women's rights all grew."},
  "1. Start with the revival. The Second Great Awakening taught that converts could perfect themselves and then perfect society.\n"
  "2. Follow the belief. Grimk\u00e9, raised in a slaveholding family, turned that belief against slavery itself.\n"
  "3. Name the chain. Revival made reformers, and reformers made abolitionists.\n"
  "Background: William Lloyd Garrison's Liberator, begun in 1831, demanded immediate emancipation.\n"
  "Remember: to trace a movement, follow one belief from the pulpit to the petition."),
 (1182, "test", 3, "D", ["2.B", "3.A"], ["SOC", "PCE"],
  "Grimk\u00e9 told Southern women they could 'act on this subject,' and that laws protecting slavery 'ought to be no barrier in the way of your duty.' Why did that message alarm Southern leaders?",
  [("A", "She was asking Northern women to move to the South",
    "Grimk\u00e9 addresses Southern women where they already live."),
   ("B", "She was defending slavery as a positive good",
    "Grimk\u00e9 calls slavery a sin and urges action against it."),
   ("C", "She was asking Congress to raise the tariff",
    "The passage says nothing about tariffs."),
   ("D", "She was telling Southern women to disobey laws that protected slavery", None)],
  {"A": "Her readers are Southern women already. She does not ask anyone to move.",
   "B": "The whole appeal attacks slavery. A defense of slavery as a positive good is the opposite of her argument.",
   "C": "Tariffs never appear in the passage. Grimk\u00e9 writes about slavery and duty, not trade.",
   "D": "She tells readers that wicked laws should not stop them from acting. That is a call to disobey the laws that guard slavery."},
  "1. Read the boldest line. Grimk\u00e9 says laws protecting slavery ought to be no barrier to duty.\n"
  "2. Ask who hears that line. Southern leaders enforced those laws and banned abolitionist writing.\n"
  "3. Name the alarm. A call to disobey, sent to Southern women, struck at the laws themselves.\n"
  "Background: Southern states banned the circulation of abolitionist pamphlets in the 1830s.\n"
  "Remember: a message alarms rulers when it tells ordinary people to disobey."),
]:
    QUESTIONS.append(mcq(num, pool, diff, key, skills, themes, [G_411, G_414, G_5S_REF],
        ["Angelina Grimk\u00e9, Appeal to the Christian Women of the South, 1836"],
        GRIM_STIM, "grimke-appeal-1836",
        "original; stimulus verbatim from Angelina Grimk\u00e9, Appeal to the Christian Women of the South (1836), public domain",
        stem, opts, rats, general))

# --- SAQs -------------------------------------------------------------------
S_SAQ131 = ("Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.1: The first "
 "half of the nineteenth century witnessed a series of economic, territorial, and "
 "demographic changes that led to struggles over the definition and limits of "
 "democratic control. The economy was rapidly changing and growing, as an older "
 "semi-subsistence economy gave way to a market economy with national, and even "
 "international, reach. The \u201cmarket revolution\u201d affected various parts of the "
 "country differently. In some ways, the regions became more interlinked as local "
 "economies were drawn into national markets, but at the same time, the issue of "
 "free labor versus slave labor pushed the country further apart.")

S_SAQ132 = ("John Quincy Adams, diary, January 10, 1820, writing as Secretary of State "
 "during the Missouri crisis:\n\n"
 "\u201cI take it for granted that the present question is a mere preamble\u2014a "
 "title-page to a great tragic volume. ... The President thinks this question will "
 "be winked away by a compromise. But so do not I. Much am I mistaken if it is not "
 "destined to survive his political and individual life and mine.\u201d\n\n"
 "Background: The Missouri Compromise, admitting Missouri as a slave state and Maine "
 "as a free state, was completed in Congress in March 1820.")


def saq(num, slot, skills, themes, grounding, prim, stim, source, parts):
    return {
        "id": f"apush-saq-{num:04d}",
        "type": "saq",
        "unit": 4,
        "topics": ["4.14"],
        "lesson": "apush-u4-l5",
        "status": "draft",
        "pool": "practice",
        "difficulty": 3,
        "skills": skills,
        "themes": themes,
        "reasoning": "causation",
        "grounding": {"books": grounding, "primary_sources": prim},
        "saq_slot": slot,
        "totalPoints": 3,
        "stimulus": stim,
        "stimulus_set": None,
        "source": source,
        "parts": parts,
    }


def part(letter, prompt, model, criterion, not_earned):
    return {"part": letter, "points": 1, "prompt": prompt,
            "modelAnswer": model,
            "scoring": [{"points": 1, "criterion": criterion,
                         "notEarned": not_earned}]}


QUESTIONS.append(saq(131, 1, ["1.B", "2.B"], ["WXT", "SOC", "NAT"],
    [G_41, G_414, G_5S_MFG], [],
    text_stim(S_SAQ131,
        "Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.1 "
        "(economic, territorial, and demographic change; market revolution; free "
        "labor versus slave labor)."),
    "original; stimulus paraphrased from Barron's Premium 2027, Chapter 6, Topic 4.1",
    [
     part("a",
          "Briefly identify ONE change described in the passage that reshaped the United States in the first half of the nineteenth century.",
          "The passage describes an older semi-subsistence economy giving way to a market economy with national and international reach. It also describes rapid territorial and population growth.",
          "Earns the point for naming one change the passage describes, such as the rise of a market economy, territorial growth, or population growth.",
          "Naming a change the passage does not describe does not earn the point."),
     part("b",
          "Briefly explain ONE way the market revolution pushed the regions further apart, as the passage describes.",
          "The market revolution gave the North wage labor and factories while the South grew cotton with enslaved labor. The two regions therefore came to depend on opposite labor systems, free labor and slave labor, which pulled them apart.",
          "Earns the point for explaining one way the market revolution divided the regions, such as opposite labor systems or different regional economies.",
          "Restating that the regions grew apart without explaining how does not earn the point."),
     part("c",
          "Briefly explain ONE limitation of the passage as evidence about how ordinary Americans experienced the market revolution.",
          "The passage is a textbook summary that describes the whole period in broad terms. It gives no voice to the farmers, mill workers, or enslaved people who lived through the change, so it cannot show how they experienced it.",
          "Earns the point for explaining one limit, such as the passage being a broad summary with no voices of ordinary people.",
          "Saying the passage is short without naming whose experience it leaves out does not earn the point."),
    ]))

QUESTIONS.append(saq(132, 2, ["2.B", "3.B"], ["PCE", "SOC"],
    [G_43, G_414, G_PR_SUM],
    ["John Quincy Adams, diary, January 10, 1820"],
    text_stim(S_SAQ132,
        "Quotation verbatim from John Quincy Adams, diary, January 10, 1820, "
        "Memoirs of John Quincy Adams, vol. 5, public domain."),
    "original; stimulus verbatim from John Quincy Adams, diary, January 10, 1820, public domain",
    [
     part("a",
          "Briefly identify ONE claim Adams makes in the passage about the Missouri question.",
          "Adams claims the Missouri question is only a preamble, a title page to a great tragic volume. He says it will outlive both President Monroe and himself.",
          "Earns the point for naming one claim the passage makes, such as the Missouri question being only a preamble, or its outliving Monroe and Adams.",
          "Naming a claim the passage does not make does not earn the point."),
     part("b",
          "Briefly explain ONE reason Adams doubted the compromise would settle the question.",
          "Adams doubted the compromise because it settled only Missouri, while the underlying fight over slavery's spread would return with each new territory. A bargain over one state could not end a conflict rooted in the whole country.",
          "Earns the point for explaining one reason for Adams's doubt, such as the compromise settling one state while the slavery question remained, or the fight returning with new territories.",
          "Restating Adams's claim without explaining why he doubted the compromise does not earn the point."),
     part("c",
          "Briefly explain ONE limitation of the passage as evidence about how most Americans viewed the Missouri crisis.",
          "Adams was one man, the Secretary of State, writing privately in his diary. His passage shows his own fear, not what most Americans, North or South, thought about the crisis.",
          "Earns the point for explaining one limit, such as Adams writing as one elite official in a private diary rather than speaking for most Americans.",
          "Saying the passage is one-sided without naming whose view it leaves out does not earn the point."),
    ]))

# --- self-checks ------------------------------------------------------------
BANNED = ["trap", "trick question", "gotcha", "fall for", "designed to catch",
          "don't be fooled", "watch out for"]


def wc(text):
    # Conservative count: em-dash and en-dash count as separate word tokens.
    return len(re.findall(r"[^\s\u2014\u2013]+", text)) + text.count("\u2014") + text.count("\u2013")


def check():
    errs = []
    keys = Counter()
    diffs = Counter()
    sets = Counter()
    for q in QUESTIONS:
        qid = q["id"]
        if q["type"] == "mcq":
            keys[q["answerKey"]] += 1
            diffs[q["difficulty"]] += 1
            sets[q["stimulus_set"]] += 1
            opts = q["options"]
            w = {o["key"]: wc(o["text"]) for o in opts}
            k = q["answerKey"]
            longest_dist = max(v for kk, v in w.items() if kk != k)
            if w[k] > longest_dist + 1:
                errs.append(f"{qid}: LENGTH TELL key {w[k]}w vs longest distractor {longest_dist}w")
            g = q["rationales"]["general"]
            gw = wc(g)
            if not (60 <= gw <= 120):
                errs.append(f"{qid}: general {gw}w (want 60-120)")
            for line in g.split("\n"):
                if wc(line) > 90:
                    errs.append(f"{qid}: general line {wc(line)}w > 90")
            qw = wc(q["stem"]) + sum(w.values()) + wc(q["stimulus"]["text"])
            if gw >= qw:
                errs.append(f"{qid}: general {gw}w not shorter than question {qw}w")
            kr = q["rationales"][k]
            ns = len([x for x in re.split(r"[.!?]\s+", kr.strip()) if x.strip()])
            if not (1 <= ns <= 3):
                errs.append(f"{qid}: key rationale {ns} sentences (want 1-3)")
            if len(kr.split("\n")) > 2:
                errs.append(f"{qid}: key rationale over 2 lines")
            for o in opts:
                if o["key"] == k:
                    if "misconception" in o:
                        errs.append(f"{qid}: key carries misconception")
                elif len(o.get("misconception", "")) < 10:
                    errs.append(f"{qid}: distractor {o['key']} misconception too short")
                if len(o["text"].split("\n")) > 2:
                    errs.append(f"{qid}: option {o['key']} over 2 lines")
            for kk in ("A", "B", "C", "D"):
                if len(q["rationales"][kk].split("\n")) > 2:
                    errs.append(f"{qid}: rationale {kk} over 2 lines")
        else:
            for p in q["parts"]:
                ns = len([x for x in re.split(r"[.!?]\s+", p["modelAnswer"].strip()) if x.strip()])
                if not (2 <= ns <= 4):
                    errs.append(f"{qid} part {p['part']}: modelAnswer {ns} sentences (want 2-4)")
        blob = json.dumps(q, ensure_ascii=False)
        for b in BANNED:
            if b.lower() in blob.lower():
                errs.append(f"{qid}: banned phrase {b!r}")
        if "!" in blob:
            errs.append(f"{qid}: exclamation mark present")
    for s, n in sets.items():
        if not (2 <= n <= 5):
            errs.append(f"set {s}: {n} questions (want 2-5)")
    print("keys:", dict(keys), "diffs:", dict(diffs), "sets:", dict(sets))
    # bank-wide checks: set-name uniqueness, duplicate stems / stimulus texts
    # (excluding this topic's own 19 files, written just before the check)
    own_ids = {q["id"] for q in QUESTIONS}
    bank_sets = set()
    bank_stems = {}
    bank_stim = {}
    for f in sorted(os.listdir(QDIR)):
        if not f.endswith(".json"):
            continue
        d = json.load(open(os.path.join(QDIR, f), encoding="utf-8"))
        if d.get("id") in own_ids:
            continue
        if d.get("stimulus_set"):
            bank_sets.add(d["stimulus_set"])
        st = (d.get("stem") or d.get("prompt") or "").strip().lower()
        if st:
            bank_stems.setdefault(st, []).append(d["id"])
        sx = (d.get("stimulus") or {}).get("text", "").strip()
        if sx:
            bank_stim.setdefault(sx, []).append(d["id"])
    for s in sets:
        if s in bank_sets:
            errs.append(f"set name collision with bank: {s}")
    for q in QUESTIONS:
        st = (q.get("stem") or q.get("prompt") or "").strip().lower()
        if st in bank_stems:
            errs.append(f"{q['id']}: duplicate stem of {bank_stems[st]}")
        sx = (q.get("stimulus") or {}).get("text", "").strip()
        if sx in bank_stim:
            errs.append(f"{q['id']}: duplicate stimulus text of {bank_stim[sx]}")
        for fig in q.get("figures", []):
            if not os.path.isfile(os.path.join(POOL, fig["file"])):
                errs.append(f"{q['id']}: figure file missing {fig['file']}")
            if len(fig["caption"].split()) > 35:
                errs.append(f"{q['id']}: caption over 35 words")
            if len(fig["alt"]) < 20:
                errs.append(f"{q['id']}: alt too short")
    if errs:
        print("SELF-CHECK FAILURES:")
        for e in errs:
            print(" -", e)
        return 1
    print("self-checks pass")
    return 0


def main():
    for q in QUESTIONS:
        path = os.path.join(QDIR, q["id"] + ".json")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(q, fh, indent=1, ensure_ascii=False)
            fh.write("\n")
        print("wrote", path)
    return check()


if __name__ == "__main__":
    sys.exit(main())
