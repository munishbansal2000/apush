#!/usr/bin/env python3
"""APUSH Unit 4, Topic 4.4 writer — generates 32 MCQ + 2 SAQ + 1 DBQ + 1 LEQ
as draft question JSON under ~/workspace/apush/build/passmaster/questions/.
Includes a self-check pass (word counts, key length, tone, blocks) before writing.
"""
import json, os, re, sys

QDIR = os.path.expanduser("~/workspace/apush/build/passmaster/questions")
BANNED = [r"\btrap\b", r"\btraps\b", r"trick question", r"\bgotcha\b",
          r"fall for", r"designed to catch", r"don't be fooled",
          r"watch out for", r"don't fall for"]

G_BARRONS_44 = {"book": "barrons-2027", "chapter": "Chapter 6",
                "section": "Topic 4.4 America on the World Stage, A. Trade, Diplomacy, and the Expansion of American Influence"}
G_5S12_LA = {"book": "5steps-2024", "chapter": "Chapter 12", "section": "The Louisiana Purchase"}
G_5S12_WAR = {"book": "5steps-2024", "chapter": "Chapter 12", "section": "The War of 1812"}
G_5S13 = {"book": "5steps-2024", "chapter": "Chapter 13", "section": "The Rise of Manufacturing"}
G_5S13_MONROE = {"book": "5steps-2024", "chapter": "Chapter 13", "section": "Monroe Doctrine"}
G_PR_LA = {"book": "princeton-25e", "chapter": "Chapter 8", "section": "The Louisiana Purchase"}
G_PR_WAR = {"book": "princeton-25e", "chapter": "Chapter 8", "section": "Madison's Presidency and the War of 1812"}
G_PR_EFF = {"book": "princeton-25e", "chapter": "Chapter 8", "section": "Effects of the War of 1812"}
G_PR_MONROE = {"book": "princeton-25e", "chapter": "Chapter 8", "section": "Monroe's Presidency"}

def mcq(qid, pool, diff, key, sset, kind, stim_text, source_note, stem,
        opts, rats, general, skills, themes, reasoning, grounding,
        figures=None, source=None):
    """opts: list of (letter, text, misconception-or-None for key)."""
    options = []
    for letter, text, misc in opts:
        o = {"key": letter, "text": text}
        if misc:
            o["misconception"] = misc
        options.append(o)
    q = {
        "id": qid, "type": "mcq", "unit": 4, "topics": ["4.4"],
        "lesson": "apush-u4-l2", "status": "draft", "pool": pool,
        "difficulty": diff, "answerKey": key, "skills": skills,
        "themes": themes, "reasoning": reasoning,
        "grounding": {"books": grounding, "primary_sources": []},
        "stimulus": {"kind": kind, "text": stim_text, "source_note": source_note},
        "stimulus_set": sset,
        "source": source or "original; stimulus as described in the stimulus source note",
        "stem": stem, "options": options,
        "rationales": dict(rats, general=general),
    }
    if figures:
        if figures: q["figures"] = figures
    return q

def fig(qid, file, source_url, caption, alt):
    return {"id": f"fig-{qid}", "file": file, "source_url": source_url,
            "license": "Public domain", "caption": caption, "alt": alt}

QS = []

# ---------------------------------------------------------------- SET A: Louisiana Purchase map
MAP_LA_TEXT = ("This map, titled \u201cTerritory of Louisiana 1803\u20131819,\u201d shows the "
    "Louisiana Purchase territory shaded red and labeled \u201cLOUISIANA PURCHASE.\u201d "
    "A note in the corner reads: \u201cLouisiana Purchase Territory ceded by FRANCE to the "
    "UNITED STATES by treaty of April 30, 1803, as asserted and maintained by the American "
    "Government.\u201d The shaded land stretches from the Mississippi River west to the Rocky "
    "Mountains and from the Gulf of Mexico north to Canada. New Orleans sits at the mouth "
    "of the Mississippi River.")
MAP_LA_NOTE = "Map of the Louisiana Purchase Territory, National Archives (NARA 594889); public domain."
MAP_LA_FIG = lambda qid: [fig(qid, "u3/saq-set-24-q3.jpg",
    "https://commons.wikimedia.org/wiki/File:Map_of_the_Louisiana_Purchase_Territory_-_NARA_-_594889.jpg",
    "Territory of Louisiana, 1803\u20131819, showing the Louisiana Purchase",
    "Map of the United States with the Louisiana Purchase territory shaded red from the Mississippi River to the Rocky Mountains")]
G_A = [G_BARRONS_44, G_5S12_LA, G_PR_LA]

QS.append(mcq("apush-mcq-0858", "practice", 2, "B", "louisiana-purchase-map", "map",
    MAP_LA_TEXT, MAP_LA_NOTE,
    "The map best supports which of the following conclusions about the Louisiana Purchase?",
    [("A", "It gave the United States its first port on the Pacific Ocean",
      "The shaded land reaches the Rocky Mountains, not the Pacific; the Oregon Country came later."),
     ("B", "It roughly doubled the size of the United States", None),
     ("C", "It was purchased from Spain after the War of 1812",
      "The corner note says the land was ceded by France in 1803, nine years before the war."),
     ("D", "It settled the boundary between the United States and Canada",
      "The northern boundary stayed unsettled; Oregon and the 49th parallel came decades later.")],
    {"A": "The purchase reached the Rocky Mountains, not the Pacific coast. A Pacific port came only with the Oregon settlement of 1846.",
     "B": "The red shading covers land as large as the United States itself, from the Mississippi to the Rockies. One purchase nearly doubled the country.",
     "C": "The corner note names France, not Spain, and dates the treaty April 30, 1803, nine years before the War of 1812 began.",
     "D": "The map shows the purchase, not a settled northern border. The Canadian boundary in the West was fixed only with the Oregon compromise of 1846."},
    "1. Read the corner note. The land was \u201cceded by FRANCE to the UNITED STATES by treaty of April 30, 1803.\u201d\n"
    "2. Look at the size. The red shading runs from the Mississippi River to the Rocky Mountains, a stretch as large as the United States itself.\n"
    "3. Put it together. Buying land that big in one stroke nearly doubled the nation's size.\n"
    "Background: The purchase cost $15 million, and Jefferson sent Lewis and Clark to explore the new land.\n"
    "Remember: when a map shades a huge new territory, ask how much it changed the country's size.",
    ["1.A"], ["GEO", "WXT"], "causation", G_A, figures=MAP_LA_FIG("apush-mcq-0858")))

QS.append(mcq("apush-mcq-0859", "practice", 4, "D", "louisiana-purchase-map", "map",
    MAP_LA_TEXT, MAP_LA_NOTE,
    "President Jefferson's decision to buy Louisiana is best understood as an example of",
    [("A", "a president who followed his party's strict reading of the Constitution without exception",
      "A strict reading gave the president no power to buy land; Jefferson acted against his own rule."),
     ("B", "Congress refusing to spend money on western land",
      "Congress approved the purchase; the money question was Jefferson's, not Congress's refusal."),
     ("C", "France forcing the United States to accept the whole territory",
      "France offered the whole territory; Jefferson chose to take the offer, he was not forced."),
     ("D", "a president setting aside his own constitutional doubts for a practical gain", None)],
    {"A": "Jefferson had argued for a strict reading of the Constitution, and nothing in it authorized buying land. His decision broke his own rule.",
     "B": "Congress went along with the purchase and paid the $15 million. The doubt was Jefferson's, not a congressional refusal.",
     "C": "Napoleon offered the whole territory because he needed cash and had lost Haiti. Jefferson weighed the offer and chose to accept it.",
     "D": "Jefferson believed the Constitution gave him no power to buy land, and he thought about seeking an amendment. He went ahead anyway, using his treaty power, because the land was too valuable to refuse."},
    "1. Recall Jefferson's rule. He had argued for a strict reading of the Constitution, with only the powers it names.\n"
    "2. Find the gap. Nothing in the Constitution authorizes a president to buy land from another country.\n"
    "3. Watch what he did. He considered an amendment, then bought Louisiana anyway under his power to make treaties.\n"
    "Background: Napoleon offered the whole territory for $15 million because he needed money for war in Europe and his army in Haiti had been destroyed by disease.\n"
    "Remember: when a leader breaks his own stated rule, ask what practical gain was worth the break.",
    ["1.B", "5.B"], ["PCE", "WXT"], "causation", G_A, figures=MAP_LA_FIG("apush-mcq-0859")))

QS.append(mcq("apush-mcq-0860", "practice", 4, "A", "louisiana-purchase-map", "map",
    MAP_LA_TEXT, MAP_LA_NOTE,
    "A historian studying the map would most likely note that it leaves out which of the following?",
    [("A", "The Native peoples who already lived on the shaded land", None),
     ("B", "The Mississippi River as the eastern edge of the purchase",
      "The river is drawn on the map and forms the eastern edge of the red shading."),
     ("C", "The city of New Orleans at the river's mouth",
      "New Orleans appears on the map at the mouth of the Mississippi."),
     ("D", "The date the treaty was signed",
      "The corner note gives the date: April 30, 1803.")],
    {"A": "The map shades a vast territory as if it were empty land changing hands between France and the United States. Dozens of Native nations already lived there, and none consented to the sale.",
     "B": "The Mississippi River is drawn clearly and bounds the red shading on the east, so it is not left out.",
     "C": "New Orleans is marked on the map at the mouth of the Mississippi, so it is shown, not left out.",
     "D": "The corner note states the treaty date, April 30, 1803, so the date is on the map."},
    "1. Ask what the map shows. It shows a transfer of land between two governments, France and the United States.\n"
    "2. Ask who is missing. The red shading covers the homelands of dozens of Native nations, and no Native name appears on the transfer.\n"
    "3. Put it together. A map of a sale that leaves out the people living on the land is telling a one-sided story.\n"
    "Background: Jefferson hoped Native peoples would become farmers, but he also laid the ground for removal policies that later presidents carried out.\n"
    "Remember: when a map shows land changing hands, ask whose home that land already was.",
    ["3.A", "2.C"], ["MIG", "GEO"], "continuity-change", G_A, figures=MAP_LA_FIG("apush-mcq-0860")))

# ---------------------------------------------------------------- SET B: Thulstrup transfer painting
THUL_TEXT = ("This painting shows the transfer of Louisiana at New Orleans in 1803. In a public "
    "square, the American flag rises on a tall flagpole while the French tricolor is lowered "
    "beside it. Soldiers in uniform fire a salute, drums beat, and a crowd watches from the "
    "balconies of the buildings around the square.")
THUL_NOTE = "Thure de Thulstrup, Louisiana Purchase flag-raising ceremony at New Orleans, 1803; public domain."
THUL_FIG = lambda qid: [fig(qid, "u4/louisiana-purchase-thulstrup.jpg",
    "https://commons.wikimedia.org/wiki/File:Louisiana_Purchase_New_Orleans_Thure_de_Thulstrup.jpg",
    "The transfer of Louisiana at New Orleans, 1803",
    "Painting of soldiers firing a salute as the American flag rises and the French flag is lowered in a New Orleans square")]
G_B = [G_BARRONS_44, G_5S12_LA, G_PR_LA]

QS.append(mcq("apush-mcq-0861", "test", 2, "C", "louisiana-transfer-new-orleans", "image",
    THUL_TEXT, THUL_NOTE,
    "The ceremony in the painting marked",
    [("A", "the end of the War of 1812",
      "The painting is dated 1803, nine years before the war began."),
     ("B", "the signing of the Adams-On\u00eds Treaty with Spain in 1819",
      "That treaty with Spain came in 1819, sixteen years later."),
     ("C", "the transfer of Louisiana from France to the United States", None),
     ("D", "the opening of the Erie Canal",
      "The canal opened in 1825, in New York, not New Orleans.")],
    {"A": "The War of 1812 began in 1812. This ceremony took place in 1803, so it cannot mark the war's end.",
     "B": "The Adams-On\u00eds Treaty transferred Florida from Spain in 1819. This is the Louisiana transfer from France in 1803.",
     "C": "One flag comes down and the other goes up: the French tricolor is lowered as the American flag rises over New Orleans in 1803.",
     "D": "The Erie Canal opened in 1825 and linked New York City to the Great Lakes. It has nothing to do with this New Orleans ceremony."},
    "1. Read the flags. The French tricolor comes down while the American flag goes up.\n"
    "2. Read the date. The transfer happened at New Orleans in 1803, when the Louisiana Purchase took effect.\n"
    "3. Put it together. A flag ceremony with one flag lowered and another raised marks a change of ownership.\n"
    "Background: Jefferson first tried to buy only New Orleans.\n"
    "Remember: when two flags trade places in a ceremony, ask which country is giving up the land.",
    ["1.A"], ["WXT", "GEO"], "causation", G_B, figures=THUL_FIG("apush-mcq-0861")))

QS.append(mcq("apush-mcq-0862", "practice", 3, "B", "louisiana-transfer-new-orleans", "image",
    THUL_TEXT, THUL_NOTE,
    "The United States wanted New Orleans most of all because the city",
    [("A", "was the largest and most important city in all of North America",
      "New Orleans was small; Philadelphia and New York were much larger."),
     ("B", "controlled trade down the Mississippi River to the Gulf of Mexico", None),
     ("C", "was the capital of Spanish Florida",
      "Florida's capital was St. Augustine; New Orleans was the port of Louisiana."),
     ("D", "held the only gold mines in the Louisiana Territory",
      "There were no gold mines; the value was the river and the port.")],
    {"A": "New Orleans was a small port city in 1803. Its value was its position, not its size.",
     "B": "Western farmers shipped their crops down the Mississippi, and New Orleans sat at its mouth. Whoever held the city controlled that trade.",
     "C": "New Orleans belonged to Louisiana, not Florida. Florida's capital was St. Augustine, far to the east.",
     "D": "No gold mines made New Orleans valuable. The prize was the port at the mouth of the Mississippi River."},
    "1. Find the city on a map. New Orleans sits where the Mississippi River meets the Gulf of Mexico.\n"
    "2. Ask who used the river. Western farmers floated their crops down the Mississippi to sell them abroad.\n"
    "3. Put it together. Holding the city meant holding the outlet for the whole river valley's trade.\n"
    "Background: Spain had closed the port to American trade in 1802, which pushed Jefferson to try to buy the city.\n"
    "Remember: when a port sits at a river's mouth, ask whose goods must pass through it.",
    ["1.B"], ["GEO", "WXT"], "causation", G_B, figures=THUL_FIG("apush-mcq-0862")))

# ---------------------------------------------------------------- SET C: Tecumseh 1810
TEC_TEXT = ("Tecumseh, a Shawnee leader, spoke to William Henry Harrison, governor of the Indiana "
    "Territory, at Vincennes in August 1810:\n\n"
    "\u201cBrother, since the peace was made, you have killed some of the Shawanoes, the Winnebagos, "
    "the Delawares and the Miamis, and have taken our lands. . . . The way, and the only way, to "
    "check and to stop this evil, is for all the red men to unite in claiming a common and equal "
    "right in the land, as it was at first, and should be yet, for it was never divided, but "
    "belongs to all.\u201d")
TEC_NOTE = ("Tecumseh to William Henry Harrison, Vincennes, August 1810, as printed in Benjamin B. "
    "Thatcher, Indian Biography (1832); wording verified against Wikisource. Public domain.")
G_C = [G_BARRONS_44, G_5S12_WAR, G_PR_WAR]

QS.append(mcq("apush-mcq-0863", "practice", 3, "D", "tecumseh-1810", "text",
    TEC_TEXT, TEC_NOTE,
    "Tecumseh's main argument in the excerpt is that",
    [("A", "the United States should pay Native peoples for the land it took",
      "He rejects sales entirely; a better price would not satisfy him."),
     ("B", "each tribe should make its own separate treaty with the United States and sell its own land",
      "He says the opposite: no single tribe can sell what belongs to all."),
     ("C", "the British should govern the Indiana Territory",
      "He wants British help, not British rule over the territory."),
     ("D", "the land belongs to all Native peoples in common, so no single tribe can sell it", None)],
    {"A": "Tecumseh does not ask for payment. He says the land \u201cwas never divided, but belongs to all,\u201d so it cannot be sold at all.",
     "B": "Separate treaties are exactly what he opposes: he says the United States buys land from village chiefs \u201cwho have no right to sell.\u201d",
     "C": "Tecumseh never asks Britain to govern the territory. His argument is about who owns the land, not who should rule it.",
     "D": "His claim is that the land \u201cbelongs to all\u201d in common, so a sale by one tribe alone is not valid. Only all the peoples together could agree."},
    "1. Find his rule. The land \u201cwas never divided, but belongs to all.\u201d\n"
    "2. Apply it to the sales. If the land belongs to all, one tribe's chiefs cannot sell it on their own.\n"
    "3. Put it together. His argument is about common ownership, not about price or who governs.\n"
    "Background: Harrison had bought large tracts at the Treaty of Fort Wayne in 1809 from chiefs Tecumseh said had no right to sell.\n"
    "Remember: when a speaker says land belongs to all, ask who he thinks may not sell it alone.",
    ["3.A"], ["MIG", "PCE"], "causation", G_C))

QS.append(mcq("apush-mcq-0864", "practice", 4, "A", "tecumseh-1810", "text",
    TEC_TEXT, TEC_NOTE,
    "Tecumseh's confederacy allied with Britain during the War of 1812 mainly because Britain could provide",
    [("A", "muskets, powder, and a great-power ally against American expansion", None),
     ("B", "a written constitution that protected Native land rights",
      "Britain offered no constitution or legal protection for Native land."),
     ("C", "free passage for Native peoples to settle in Canada",
      "The alliance was about holding land in the West, not leaving it for Canada."),
     ("D", "payment for the land American settlers had already taken",
      "Britain did not buy the land back; it supplied arms for resistance.")],
    {"A": "Tecumseh needed what only a great power could give: guns, powder, and an ally strong enough to check the United States. Britain supplied all three.",
     "B": "Britain made no constitutional promise about Native land. Its help was military and diplomatic, not legal.",
     "C": "Tecumseh's people were fighting to keep their homelands, not to move to Canada. Passage north was never the point of the alliance.",
     "D": "No payment was on offer. Britain armed the confederacy so it could resist further American expansion."},
    "1. Ask what the confederacy lacked. It had warriors and a cause, but few muskets and no great-power backing.\n"
    "2. Ask what Britain had. Britain had guns, powder, and an army already at war with the United States.\n"
    "3. Put it together. The alliance was a practical trade: British supplies for a Native force that tied down American troops.\n"
    "Background: Tecumseh died at the Battle of the Thames in 1813 fighting alongside the British, and his confederacy fell apart after his death.\n"
    "Remember: when a smaller force allies with a great power, ask what only the great power can supply.",
    ["1.B"], ["WXT", "PCE"], "causation", G_C))

QS.append(mcq("apush-mcq-0865", "practice", 3, "C", "tecumseh-1810", "text",
    TEC_TEXT, TEC_NOTE,
    "Tecumseh's call for Native peoples to unite best illustrates which of the following responses to American expansion?",
    [("A", "Accepting removal west of the Mississippi in exchange for payment",
      "Removal came later, under Jackson; Tecumseh resisted giving up land."),
     ("B", "Adopting American farming and joining the United States as citizens",
      "That was Jefferson's hope for Native peoples, not Tecumseh's plan."),
     ("C", "Building a pan-Indian alliance to resist land sales and settlement", None),
     ("D", "Appealing to the Supreme Court to protect Native land titles",
      "That was the Cherokee strategy in the 1830s, not Tecumseh's in 1810.")],
    {"A": "Tecumseh refused to give up land at all, so removal for payment is the opposite of his position.",
     "B": "Jefferson hoped Native peoples would become farmers and join American society. Tecumseh called instead for united resistance.",
     "C": "Tecumseh tells Harrison that \u201call the red men\u201d must unite and claim the land in common. His confederacy joined Shawnees, Delawares, Miamis, and others into one resistance.",
     "D": "No court appeal appears here. Tecumseh's answer was a military and political alliance, and the Cherokee court cases came twenty years later."},
    "1. Find his plan. He wants \u201call the red men to unite\u201d in claiming the land in common.\n"
    "2. Ask what unity was for. United tribes could refuse sales that divided tribes fell for one by one.\n"
    "3. Put it together. His response was a cross-tribe alliance, not removal, farming, or a lawsuit.\n"
    "Background: His brother Tenskwatawa, called the Prophet, led a religious revival that fed the same movement.\n"
    "Remember: when a leader calls separate groups to act as one, ask what dividing them had let the other side do.",
    ["1.B", "5.B"], ["MIG", "PCE"], "continuity-change", G_C))

# ---------------------------------------------------------------- SET D: Ograbme cartoon
OGR_TEXT = ("This American cartoon from 1807\u20131808 is titled \u201cOGRABME, or, The American "
    "Snapping-turtle.\u201d A giant snapping turtle labeled \u201cOgrabme\u201d bites the leg of an "
    "American merchant who is carrying a barrel of goods toward the harbor. The merchant cries, "
    "\u201cOh! this cursed Ograbme.\u201d A man standing behind the turtle says, \u201cD\u2014n it, how "
    "he nicks 'em.\u201d In the harbor behind them, a British ship waits with its sails ready.")
OGR_NOTE = "Ograbme, or, The American Snapping-turtle, American cartoon, 1807\u20131808; public domain."
OGR_FIG = lambda qid: [fig(qid, "u4/original-misc-worldstage-02.jpg",
    "https://commons.wikimedia.org/wiki/File:Ograbme.jpg",
    "Ograbme, or, The American Snapping-turtle, 1807\u20131808",
    "Cartoon of a snapping turtle labeled Ograbme biting an American merchant carrying a barrel, with a British ship waiting in the harbor")]
G_D = [G_BARRONS_44, G_5S12_WAR, G_PR_WAR]

QS.append(mcq("apush-mcq-0866", "test", 2, "B", "ograbme-cartoon", "image",
    OGR_TEXT, OGR_NOTE,
    "The name \u201cOgrabme\u201d in the cartoon is",
    [("A", "the name of a British warship that attacked American trade",
      "The ship in the harbor is British, but Ograbme is the turtle."),
     ("B", "the word \u201cembargo\u201d spelled backward", None),
     ("C", "the nickname of the president who signed the Embargo Act",
      "Jefferson signed the act; the name is a word trick, not his nickname."),
     ("D", "a French word for the tax on American exports",
      "There was no such tax, and Ograbme is English spelled backward.")],
    {"A": "A British ship does wait in the harbor, but the label \u201cOgrabme\u201d is written on the turtle, not on the ship.",
     "B": "Read the label backward: O-g-r-a-b-m-e spells embargo. The turtle is the Embargo Act itself, biting the merchant.",
     "C": "President Jefferson signed the Embargo Act of 1807, but nobody called him Ograbme. The name is a backward spelling.",
     "D": "Ograbme is not French and not a tax. Reverse the letters and the English word embargo appears."},
    "1. Read the label. The turtle is marked \u201cOgrabme.\u201d\n"
    "2. Reverse the letters. O-g-r-a-b-m-e spelled backward is e-m-b-a-r-g-o.\n"
    "3. Put it together. The turtle is the Embargo Act, drawn as an animal biting the merchant it was supposed to help.\n"
    "Background: Jefferson's Embargo Act of 1807 banned American ships from sailing to foreign ports.\n"
    "Remember: when a cartoon labels an animal with a strange word, try reading the word backward.",
    ["3.A"], ["WXT", "PCE"], "causation", G_D, figures=OGR_FIG("apush-mcq-0866")))

QS.append(mcq("apush-mcq-0867", "practice", 3, "D", "ograbme-cartoon", "image",
    OGR_TEXT, OGR_NOTE,
    "The cartoonist's main point is that the Embargo Act",
    [("A", "forced Britain to respect American ships at sea",
      "The British ship waits unharmed; the bite lands on the American."),
     ("B", "was popular with merchants in New England",
      "The merchant is the victim here, and New England's trade collapsed under the embargo."),
     ("C", "opened new markets for American goods in Asia",
      "The embargo closed ports; the China trade came through other means."),
     ("D", "hurt American merchants more than it hurt Britain", None)],
    {"A": "Britain is shown waiting in the harbor, sails ready and untouched. The embargo did not force Britain to respect American ships.",
     "B": "The merchant is being bitten, not cheering. New England merchants hated the embargo because it stopped their trade.",
     "C": "Nothing in the cartoon shows new markets. The merchant cannot even reach the harbor with his barrel.",
     "D": "The turtle bites the American merchant while the British ship sails on untouched. The embargo punished the Americans it was meant to protect."},
    "1. Find the victim. The turtle's teeth are in the American merchant's leg, not in the British ship.\n"
    "2. Find the bystander. The British ship waits in the harbor, ready to sail, unhurt by the embargo.\n"
    "3. Put it together. A policy that bites its own people while its target sails on has backfired.\n"
    "Background: American exports fell from $108 million in 1807 to $22 million in 1808, while Britain found new markets elsewhere.\n"
    "Remember: in a cartoon, ask who gets bitten and who walks away unhurt.",
    ["3.A", "3.B"], ["WXT", "PCE"], "causation", G_D, figures=OGR_FIG("apush-mcq-0867")))

QS.append(mcq("apush-mcq-0868", "practice", 4, "A", "ograbme-cartoon", "image",
    OGR_TEXT, OGR_NOTE,
    "One unintended result of the Embargo Act and the War of 1812 was that they",
    [("A", "pushed Americans to build their own factories instead of buying British goods", None),
     ("B", "made the United States dependent on French manufactured goods",
      "France was cut off too; the point is that Americans began making goods at home."),
     ("C", "ended the trade in enslaved people to the American South",
      "The 1807 ban on the slave trade was a separate law; cotton and slavery kept growing."),
     ("D", "gave New England merchants a monopoly on all trade with Canada",
      "Smuggling happened, but no monopoly followed; the lasting effect was manufacturing.")],
    {"A": "Cut off from British goods, Americans had to make their own. New England became a manufacturing center during the war, and the United States came out less dependent on imports.",
     "B": "France was also blockaded and embargoed, so Americans could not simply switch to French goods. They had to produce at home.",
     "C": "Congress did ban the international slave trade in 1807, but that was a different law, and slavery expanded with cotton after the war.",
     "D": "Some merchants smuggled goods across the Canadian border, but smuggling is not a monopoly, and the lasting change was in manufacturing."},
    "1. Start with the cutoff. The embargo and then the war stopped British goods from reaching American shops.\n"
    "2. Ask what Americans did. With nothing to buy, they built mills and workshops to make the goods themselves.\n"
    "3. Put it together. A policy meant to punish Britain ended up building American industry.\n"
    "Background: The Tariff of 1816 then protected those new factories, and the Second Bank of the United States was chartered the same year.\n"
    "Remember: when trade is cut off, ask what the cut-off country starts making for itself.",
    ["1.B", "5.B"], ["WXT", "PCE"], "causation", G_D, figures=OGR_FIG("apush-mcq-0868")))

# ---------------------------------------------------------------- SET E: embargo trade table
TABLE_TEXT = ("The table shows the value of American foreign trade before and after the Embargo "
    "Act of 1807, which banned American ships from sailing to foreign ports.\n\n"
    "| Year | Value of U.S. exports | Value of U.S. imports |\n"
    "|------|----------------------|----------------------|\n"
    "| 1807 | $108 million | $138 million |\n"
    "| 1808 | $22 million | $56 million |")
TABLE_NOTE = ("Trade figures from U.S. trade statistics; export figures corroborated by Digital "
    "History, University of Houston.")
G_E = [G_BARRONS_44, G_5S12_WAR, G_PR_WAR]

QS.append(mcq("apush-mcq-0869", "practice", 2, "C", "embargo-trade-table", "table",
    TABLE_TEXT, TABLE_NOTE,
    "According to the table, the Embargo Act was followed by",
    [("A", "a small rise in both exports and imports",
      "Both columns fall sharply, so nothing rose."),
     ("B", "a rise in exports and a fall in imports",
      "Exports fell from $108 million to $22 million."),
     ("C", "a sharp fall in both exports and imports", None),
     ("D", "no change in the value of American trade",
      "Exports fell by about four-fifths in a single year.")],
    {"A": "Both columns fall: exports from $108 million to $22 million, imports from $138 million to $56 million.",
     "B": "Exports did not rise. They fell from $108 million in 1807 to $22 million in 1808.",
     "C": "Both columns drop hard in one year. Exports fall by about four-fifths and imports by more than half.",
     "D": "Trade changed a great deal. Exports fell from $108 million to $22 million, and imports from $138 million to $56 million."},
    "1. Read the 1807 row. Exports were $108 million and imports $138 million.\n"
    "2. Read the 1808 row. Exports were $22 million and imports $56 million.\n"
    "3. Put it together. Both columns fell sharply in the year the embargo took hold.\n"
    "Background: The Embargo Act banned American ships from sailing to foreign ports, so harbors went quiet.\n"
    "Remember: when a table shows before and after, compare the same column across the two rows.",
    ["3.B"], ["WXT", "PCE"], "causation", G_E))

QS.append(mcq("apush-mcq-0870", "practice", 3, "A", "embargo-trade-table", "table",
    TABLE_TEXT, TABLE_NOTE,
    "Jefferson called the embargo \u201cpeaceful coercion\u201d because he believed that",
    [("A", "cutting off American goods would force Britain and France to respect American ships", None),
     ("B", "the United States Navy could defeat the British Navy at sea in battle",
      "The U.S. Navy was far too small; that is why he chose an embargo instead of war."),
     ("C", "American merchants would grow rich by smuggling goods to Canada",
      "Smuggling happened, but it was a problem for the embargo, not the plan."),
     ("D", "a trade ban would make the United States fully self-sufficient",
      "Self-sufficiency was an unintended result, not the aim of the embargo.")],
    {"A": "Jefferson thought Britain and France needed American food and cotton so badly that losing them would force both to leave American ships alone, all without a war.",
     "B": "The United States Navy could not match Britain's. Jefferson chose the embargo precisely because a naval war was unwinnable.",
     "C": "Smuggling across the Canadian border did happen, but it weakened the embargo. No president plans a policy around breaking his own law.",
     "D": "The embargo did push Americans toward making their own goods, but that was an accident of the policy, not Jefferson's reason for it."},
    "1. Ask what Jefferson refused to do. He would not go to war, because the U.S. Navy could not beat Britain's.\n"
    "2. Ask what weapon he chose instead. He chose trade: take American goods away and let Britain and France feel the loss.\n"
    "3. Put it together. \u201cPeaceful coercion\u201d meant pressure without guns: hurt them in the marketplace until they respected American ships.\n"
    "Background: The embargo was meant to punish both Britain and France, which were seizing American ships and sailors.\n"
    "Remember: when a leader picks a trade ban over war, ask what he thinks the other side cannot live without.",
    ["1.B"], ["WXT", "PCE"], "causation", G_E))

QS.append(mcq("apush-mcq-0871", "test", 4, "D", "embargo-trade-table", "table",
    TABLE_TEXT, TABLE_NOTE,
    "The embargo's failure best helps explain why the United States",
    [("A", "gave up its claim to the Mississippi River",
      "The United States kept the river; Louisiana had already been bought in 1803."),
     ("B", "signed a treaty giving Florida back to Spain",
      "The United States gained Florida in 1819; it never gave it back."),
     ("C", "joined the British Navy to fight France",
      "The United States never joined Britain's navy."),
     ("D", "declared war on Britain in 1812", None)],
    {"A": "The Mississippi was American since the Louisiana Purchase of 1803. The embargo's failure had nothing to do with the river.",
     "B": "Florida moved the other way: Spain gave it to the United States in the Adams-On\u00eds Treaty of 1819.",
     "C": "No such alliance ever happened. The United States declared war on Britain, it did not join Britain's navy.",
     "D": "The embargo was tried first because Jefferson and Madison wanted to avoid war. When it hurt Americans and changed nothing at sea, the War Hawks pressed for war, and Madison asked Congress to declare it in June 1812."},
    "1. Recall the plan. The embargo was the peaceful answer to British seizures of American ships.\n"
    "2. Read the result. The table shows the embargo crushed American trade while Britain found other markets.\n"
    "3. Put it together. With peaceful pressure spent, the next step was war, and the War Hawks pushed Madison to take it.\n"
    "Background: Britain was about to stop interfering with American shipping just as Congress voted for war, but the news arrived too late.\n"
    "Remember: when a peaceful policy fails, ask what harder step its failure makes likely.",
    ["1.B", "5.B"], ["WXT", "PCE"], "causation", G_E))

# ---------------------------------------------------------------- SET F: Clay speech 1812
CLAY_TEXT = ("Henry Clay, a congressman from Kentucky, spoke in the House of Representatives on "
    "January 22, 1812, urging the United States to build up its navy:\n\n"
    "\u201cSir, if you wish to avoid foreign commerce; give up all your prosperity. It is the "
    "thing protected, not the instrument of protection, that involves you in war. Commerce "
    "engenders collision, collision war, and war, the argument supposes, leads to despotism. "
    "Would the councils of that statesman be deemed who would recommend that the nation should "
    "be unarmed\u2014that in the art of war, the material spirit, and martial exercises, should "
    "be prohibited\u2014and that the great body of the people should be taught that the national "
    "happiness was to be found in perpetual peace alone? No, sir.\u201d")
CLAY_NOTE = ("Henry Clay, Speech on the Increase of the Navy, House of Representatives, January 22, "
    "1812; wording verified against Wikiquote's sourced text. Public domain.")
G_F = [G_BARRONS_44, G_5S12_WAR, G_PR_WAR]

QS.append(mcq("apush-mcq-0872", "practice", 3, "C", "clay-navy-speech-1812", "text",
    CLAY_TEXT, CLAY_NOTE,
    "Clay's main argument in the speech is that",
    [("A", "the United States should give up foreign trade to stay out of war",
      "He says giving up commerce means giving up prosperity."),
     ("B", "navies cause wars, so the United States should stay unarmed",
      "He says commerce, not the navy, brings war."),
     ("C", "protecting American commerce is worth the risk of war", None),
     ("D", "Britain and France should be allowed to seize American ships",
      "He wants to defend the ships, not hand them over.")],
    {"A": "Clay's first line turns that idea around: avoid foreign commerce and you give up all your prosperity.",
     "B": "Clay says the thing protected, commerce, is what involves the nation in war, not the navy that protects it.",
     "C": "Commerce brings collision and collision brings war, Clay says, but abandoning commerce means abandoning prosperity. The trade is worth defending, even at the risk of war.",
     "D": "Clay is arguing for a navy to protect American ships, not for letting Britain and France seize them."},
    "1. Find his first move. Avoiding commerce means giving up prosperity, so commerce is not optional.\n"
    "2. Find his second move. It is the trade being protected, not the navy, that brings the nation into war.\n"
    "3. Put it together. If trade is worth having, the nation must accept the risk of defending it.\n"
    "Background: Clay spoke as a leader of the War Hawks, the southern and western congressmen pushing Madison toward war with Britain.\n"
    "Remember: when a speaker says a good thing brings risk, ask whether he thinks the good is worth the risk.",
    ["3.A"], ["WXT", "PCE"], "causation", G_F))

QS.append(mcq("apush-mcq-0873", "practice", 2, "B", "clay-navy-speech-1812", "text",
    CLAY_TEXT, CLAY_NOTE,
    "Clay was a leader of the group known as the",
    [("A", "Federalists",
      "Federalists opposed the war; Clay pushed for it."),
     ("B", "War Hawks", None),
     ("C", "Hartford Convention delegates",
      "Those were New England Federalists who opposed the war."),
     ("D", "Essex Junto",
      "That was an earlier New England Federalist group, against the Louisiana Purchase.")],
    {"A": "The Federalists opposed war with Britain because it wrecked their trade. Clay was on the other side, pressing for war.",
     "B": "Clay of Kentucky and John C. Calhoun of South Carolina led the War Hawks, the young southern and western congressmen who wanted war with Britain.",
     "C": "The Hartford Convention met in 1814, two years later, and its delegates were New England Federalists protesting the war Clay wanted.",
     "D": "The Essex Junto was a group of New England Federalists who opposed the Louisiana Purchase around 1803, not Clay's war party of 1812."},
    "1. Place the speaker. Clay is urging Congress to build a navy and accept the risk of war.\n"
    "2. Ask who wanted war in 1812. The young southern and western congressmen, called War Hawks, did.\n"
    "3. Put it together. Clay led that group, with John C. Calhoun of South Carolina beside him.\n"
    "Background: The War Hawks also wanted Canada and Florida, and they blamed Britain for arming Native peoples in the West.\n"
    "Remember: when a speaker urges war, ask which group in Congress was already urging the same thing.",
    ["1.A"], ["PCE", "WXT"], "causation", G_F))

QS.append(mcq("apush-mcq-0874", "practice", 4, "A", "clay-navy-speech-1812", "text",
    CLAY_TEXT, CLAY_NOTE,
    "Clay's speech was most directly aimed at critics who argued that",
    [("A", "the United States should stay unarmed and accept peace at any price", None),
     ("B", "the United States should invade Canada immediately",
      "War Hawks wanted Canada; Clay was one of them, not their critic."),
     ("C", "the Embargo Act of 1807 should be made permanent law",
      "The embargo had already failed and been repealed in 1809."),
     ("D", "the United States should form an alliance with France against Britain",
      "No one in Congress was pushing a French alliance in 1812.")],
    {"A": "Clay asks whether any wise statesman would recommend that the nation be unarmed and its people taught that happiness lies in perpetual peace alone. His answer, \u201cNo, sir,\u201d is aimed at exactly those critics.",
     "B": "Invading Canada was the War Hawks' own goal. Clay shared it, so he would not argue against it.",
     "C": "The Embargo Act was repealed in 1809, three years before this speech. Nobody in 1812 was arguing to make it permanent.",
     "D": "France was also seizing American ships, and no faction in Congress wanted a French alliance. Clay's target was the peace-at-any-price argument."},
    "1. Find his question. He asks whether a wise statesman would tell the nation to stay unarmed and seek peace alone.\n"
    "2. Find his answer. \u201cNo, sir.\u201d He rejects that advice outright.\n"
    "3. Put it together. The speech answers people who said the United States should disarm and accept whatever Britain did.\n"
    "Background: Clay spoke in January 1812, six months before Congress declared war, while Madison was still holding out for a peaceful answer.\n"
    "Remember: when a speaker asks a question and answers it himself, the question tells you who he is arguing against.",
    ["2.B", "3.D"], ["PCE", "WXT"], "causation", G_F))

# ---------------------------------------------------------------- SET G: War of 1812 campaigns map
MAP12_TEXT = ("This map, titled \u201cEastern United States, 1812: The War of 1812 \u2014 Principal "
    "Campaigns of the War,\u201d shows the theaters of the war. Notes on the map describe three "
    "theaters. The Canadian theater note says Americans tried to invade Canada from several "
    "directions in 1812 and 1813 and \u201call of these operations were repulsed.\u201d The "
    "Chesapeake theater note says British naval supremacy let Britain attack Washington and "
    "Baltimore, and that Washington was burned in August 1814. The New Orleans theater note says "
    "the British attacked New Orleans in January 1815, after the Treaty of Ghent was signed, and "
    "were defeated by Andrew Jackson's forces. A timeline along the bottom runs from the "
    "declaration of war in June 1812 to the Battle of New Orleans in January 1815.")
MAP12_NOTE = "Principal Campaigns of the War of 1812, map (Cartography Associates); public domain."
MAP12_FIG = lambda qid: [fig(qid, "u4/saq-set-14-q3.gif",
    "https://upload.wikimedia.org/wikipedia/commons/5/56/Principal_Campaigns_of_the_War_of_1812.gif",
    "Eastern United States, 1812: principal campaigns of the War of 1812",
    "Map of the eastern United States showing the Canadian, Chesapeake, and New Orleans theaters of the War of 1812, with battle sites and a timeline")]
G_G = [G_BARRONS_44, G_5S12_WAR, G_PR_EFF]

QS.append(mcq("apush-mcq-0875", "practice", 3, "D", "war-of-1812-campaigns-map", "map",
    MAP12_TEXT, MAP12_NOTE,
    "According to the map, the British attack on Washington in 1814 was possible because",
    [("A", "the United States had no army at all to defend its capital",
      "The United States had an army; it was small and ill-prepared."),
     ("B", "American forces had already captured Montreal",
      "The Canada invasions were repulsed; Montreal was never taken."),
     ("C", "the Treaty of Ghent had already ended the war",
      "Ghent was signed in December 1814, after Washington burned in August."),
     ("D", "British control of the sea let them strike the Chesapeake coast", None)],
    {"A": "The United States did have an army, but it was small, and much of the fighting went badly. Having no army at all is not what the map shows.",
     "B": "The Canadian theater note says all the American invasions of Canada were repulsed. Montreal stayed British.",
     "C": "The timeline runs to January 1815, and Ghent was signed in December 1814, months after Washington burned in August.",
     "D": "The Chesapeake note says British naval supremacy on the high seas let Britain strike Washington and Baltimore. Command of the sea put the capital within reach."},
    "1. Read the Chesapeake note. It credits British naval supremacy for the attack on Washington.\n"
    "2. Check the date. Washington burned in August 1814, months before the Treaty of Ghent.\n"
    "3. Put it together. A navy that owned the sea could land troops almost anywhere on the coast.\n"
    "Background: With Napoleon defeated in Europe, Britain could send veteran troops and ships against the United States.\n"
    "Remember: when an enemy reaches your capital, ask which road, land or sea, let them in.",
    ["3.B"], ["GEO", "WXT"], "causation", G_G, figures=MAP12_FIG("apush-mcq-0875")))

QS.append(mcq("apush-mcq-0876", "test", 4, "B", "war-of-1812-campaigns-map", "map",
    MAP12_TEXT, MAP12_NOTE,
    "The map's New Orleans note best supports which of the following conclusions?",
    [("A", "The Battle of New Orleans forced Britain to sign the Treaty of Ghent",
      "Ghent was signed first, in December 1814."),
     ("B", "The battle was fought after the war had officially ended", None),
     ("C", "Jackson's victory gave the United States control of Canada",
      "Canada was never taken; the invasions there were repulsed."),
     ("D", "The battle ended British aid to Native peoples in the West",
      "That aid had already faded, and the battle was about New Orleans.")],
    {"A": "The Treaty of Ghent was signed on December 24, 1814, two weeks before the battle. The battle could not have forced a treaty that already existed.",
     "B": "The note says the British attacked New Orleans in January 1815, after the Treaty of Ghent was signed. Neither side knew the war was over.",
     "C": "The Canadian theater note says every American invasion of Canada was repulsed. New Orleans changed nothing in Canada.",
     "D": "British aid to western tribes had mattered before the war, but the New Orleans battle was fought over the port city, not over that aid."},
    "1. Read the dates. The Treaty of Ghent was signed in December 1814, and the battle was fought in January 1815.\n"
    "2. Ask what the fighters knew. News crossed the Atlantic by ship, so Jackson and the British both fought unaware the war was over.\n"
    "3. Put it together. The war's most famous American victory happened after the war had officially ended.\n"
    "Background: The Treaty of Ghent restored the prewar boundary and said nothing about impressment or aid to Native peoples.\n"
    "Remember: when a battle comes after a treaty, ask how long the news took to travel.",
    ["3.B", "4.A"], ["WXT", "PCE"], "causation", G_G, figures=MAP12_FIG("apush-mcq-0876")))

QS.append(mcq("apush-mcq-0877", "practice", 3, "C", "war-of-1812-campaigns-map", "map",
    MAP12_TEXT, MAP12_NOTE,
    "The map's Canadian theater note shows that the American plan to conquer Canada",
    [("A", "succeeded in taking Montreal in 1813",
      "The note says all of these operations were repulsed."),
     ("B", "was never tried because Congress refused to fund it",
      "Invasions were attempted from several directions."),
     ("C", "failed on every attempt in 1812 and 1813", None),
     ("D", "was abandoned after the burning of Washington",
      "The invasions failed in 1812\u201313, before Washington burned.")],
    {"A": "Montreal was never taken. The Canadian note says every invasion attempt was repulsed.",
     "B": "The invasions were tried, from Lake Champlain, from Sackett's Harbor, and from the Niagara Peninsula. They failed in the field, not in Congress.",
     "C": "The note says Americans tried to invade Canada from several directions in 1812 and 1813, and \u201call of these operations were repulsed.\u201d",
     "D": "Washington burned in August 1814, after the Canada invasions had already failed. The burning did not cause the failure."},
    "1. Read the Canadian note. It lists invasions from several directions in 1812 and 1813.\n"
    "2. Read the result. \u201cAll of these operations were repulsed.\u201d\n"
    "3. Put it together. The plan to conquer Canada was tried more than once and failed every time.\n"
    "Background: The War Hawks had promised that taking Canada would be easy; the repulses showed the American army was small and ill-prepared.\n"
    "Remember: when a note says all operations were repulsed, the plan failed everywhere, not just once.",
    ["3.B"], ["GEO", "WXT"], "causation", G_G, figures=MAP12_FIG("apush-mcq-0877")))

# ---------------------------------------------------------------- SET H: Battle of New Orleans engraving
NO_TEXT = ("This engraving, published in 1816, shows the Battle of New Orleans on January 8, 1815. "
    "American troops fire from behind earthworks along the Mississippi River while British soldiers "
    "advance in formation across an open field. The title printed below the image reads "
    "\u201cBATTLE OF NEW-ORLEANS. January 8th 1815.\u201d")
NO_NOTE = "Battle of New Orleans, engraving by P. S. Duval after H. B. Laclotte, published 1816; public domain."
NO_FIG = lambda qid: [fig(qid, "u4/battle-of-new-orleans-duval.jpg",
    "https://commons.wikimedia.org/wiki/File:Battle_of_New_Orleans_Duval_engraving.jpg",
    "Battle of New Orleans, January 8, 1815, engraving published 1816",
    "Engraving of American troops firing from earthworks at British soldiers advancing across a field beside the Mississippi River")]
G_H = [G_BARRONS_44, G_5S12_WAR, G_PR_EFF]

QS.append(mcq("apush-mcq-0878", "practice", 4, "A", "battle-new-orleans-1815", "image",
    NO_TEXT, NO_NOTE,
    "The fact that this engraving was published in 1816, a year after the battle, best suggests that",
    [("A", "Americans were eager to celebrate the victory as a national triumph", None),
     ("B", "the battle was still being fought in 1816",
      "The battle lasted one day, January 8, 1815."),
     ("C", "the engraving was made as a British report on the defeat",
      "It was published in Philadelphia for an American audience."),
     ("D", "Jackson had ordered the engraving as a campaign poster",
      "Jackson ran for president in 1828, not 1816, and no evidence ties him to the print.")],
    {"A": "A detailed battle print published a year later, for buyers in American cities, shows a public hungry for images of the victory. The battle became the war's most celebrated moment.",
     "B": "The title dates the battle January 8, 1815. Nothing was still being fought a year later.",
     "C": "The engraving was published in Philadelphia by an American firm, for Americans proud of the victory, not as a British report.",
     "D": "Jackson's presidential campaigns came in 1824 and 1828. In 1816 he was a general, not a candidate ordering posters."},
    "1. Read the dates. The battle was January 8, 1815, and the print came out in 1816.\n"
    "2. Ask who buys a battle print a year later. People who want to remember and celebrate a victory do.\n"
    "3. Put it together. A market for heroic prints is evidence of a public eager to celebrate.\n"
    "Background: The victory fed a wave of postwar nationalism, and Jackson's fame from it carried him to the presidency in 1828.\n"
    "Remember: when a victory is still being pictured a year later, ask what the audience wanted to remember.",
    ["2.A", "4.A"], ["ARC", "PCE"], "continuity-change", G_H, figures=NO_FIG("apush-mcq-0878")))

QS.append(mcq("apush-mcq-0879", "practice", 4, "D", "battle-new-orleans-1815", "image",
    NO_TEXT, NO_NOTE,
    "Jackson's victory at New Orleans mattered most politically because it",
    [("A", "won Florida for the United States",
      "Florida came through the Adams-On\u00eds Treaty in 1819."),
     ("B", "forced Britain to end the practice of impressment of American sailors",
      "The Treaty of Ghent said nothing about impressment."),
     ("C", "gave the United States control of the Mississippi River",
      "The United States had controlled the river since 1803."),
     ("D", "made Jackson a national hero and fed a wave of postwar nationalism", None)],
    {"A": "Florida was gained by treaty in 1819, four years after New Orleans. The battle did not win it.",
     "B": "Impressment was never mentioned in the Treaty of Ghent. The practice ended because the Napoleonic Wars ended, not because of this battle.",
     "C": "The Mississippi had been American since the Louisiana Purchase of 1803. The battle defended New Orleans, it did not win the river.",
     "D": "The victory was the war's only clear-cut American triumph, and it came after the treaty was signed, so its power was symbolic: it made Jackson a hero and fed the national pride that followed the war."},
    "1. Ask what the battle changed on paper. Nothing: the Treaty of Ghent was already signed and restored the old boundary.\n"
    "2. Ask what it changed in people's minds. A lopsided victory over the British army felt like a triumph, not a draw.\n"
    "3. Put it together. Its power was political: a hero, a story, and a wave of national feeling.\n"
    "Background: Jackson's fame carried him to the White House in 1828.\n"
    "Remember: when a battle changes no borders, ask what it changed in reputation and feeling.",
    ["1.B", "5.B"], ["PCE", "NAT"], "causation", G_H, figures=NO_FIG("apush-mcq-0879")))

# ---------------------------------------------------------------- SET I: Monroe Doctrine
MON_TEXT = ("President James Monroe spoke to Congress on December 2, 1823:\n\n"
    "\u201c. . . the American continents, by the free and independent condition which they have "
    "assumed and maintain, are henceforth not to be considered as subjects for future colonization "
    "by any European powers. . . . We owe it, therefore, to candor and to the amicable relations "
    "existing between the United States and those powers to declare that we should consider any "
    "attempt on their part to extend their system to any portion of this hemisphere as dangerous "
    "to our peace and safety. With the existing colonies or dependencies of any European power we "
    "have not interfered and shall not interfere.\u201d")
MON_NOTE = ("James Monroe, seventh annual message to Congress, December 2, 1823; wording verified "
    "against the Avalon Project, Yale Law School. Public domain.")
G_I = [G_BARRONS_44, G_5S13_MONROE, G_PR_MONROE]

QS.append(mcq("apush-mcq-0880", "practice", 2, "C", "monroe-doctrine-1823", "text",
    MON_TEXT, MON_NOTE,
    "Monroe's first sentence states that the American continents are",
    [("A", "open to new colonies from any European power",
      "He says the opposite: the continents are not subjects for future colonization."),
     ("B", "to be governed jointly by the United States and Britain",
      "No joint rule is proposed anywhere in the excerpt."),
     ("C", "closed to future colonization by European powers", None),
     ("D", "to be cleared of all existing European colonies",
      "He says the United States will not interfere with existing colonies.")],
    {"A": "Monroe says the continents \u201care henceforth not to be considered as subjects for future colonization.\u201d That closes them, not opens them.",
     "B": "Britain is not mentioned in the excerpt. The Doctrine is an American statement, not a joint government.",
     "C": "Monroe's words are plain: the American continents are \u201chenceforth not to be considered as subjects for future colonization by any European powers.\u201d",
     "D": "Monroe draws a line: new colonization is off limits, but \u201cwith the existing colonies or dependencies\u201d the United States \u201cshall not interfere.\u201d"},
    "1. Find the key sentence. The continents \u201care henceforth not to be considered as subjects for future colonization by any European powers.\u201d\n"
    "2. Read it plainly. \u201cNot to be considered\u201d means no new colonies, from any European power.\n"
    "3. Put it together. Monroe is closing the hemisphere to future colonization, not opening it.\n"
    "Background: Monroe spoke after Latin American nations won independence from Spain and Russia claimed the Pacific Northwest.\n"
    "Remember: when a sentence says \u201chenceforth not,\u201d it is drawing a line for the future.",
    ["3.A"], ["WXT", "PCE"], "causation", G_I))

QS.append(mcq("apush-mcq-0881", "test", 3, "B", "monroe-doctrine-1823", "text",
    MON_TEXT, MON_NOTE,
    "The Monroe Doctrine is best described as a policy of",
    [("A", "American intervention in every war in Europe",
      "Monroe says the United States will stay out of Europe's quarrels."),
     ("B", "mutual noninterference between the United States and Europe", None),
     ("C", "a military alliance with the new Latin American republics",
      "No alliance was signed with any Latin American republic."),
     ("D", "annexation of the remaining Spanish colonies",
      "The United States annexed nothing in 1823.")],
    {"A": "The Doctrine's other half is that the United States will not meddle in Europe. Intervention in European wars is the opposite of its bargain.",
     "B": "Monroe's deal runs both ways: Europe stays out of the Americas, and the United States stays out of Europe's affairs and leaves existing colonies alone.",
     "C": "No treaty of alliance was signed. The Doctrine was a unilateral American statement, not a military pact.",
     "D": "Monroe warned Europe against new colonies; he did not claim Spanish colonies for the United States."},
    "1. Read the American side. Europe must not colonize or extend its system in the Americas.\n"
    "2. Read the European side. The United States will not interfere with existing colonies, and it stays out of Europe's affairs.\n"
    "3. Put it together. Each side stays out of the other's sphere: mutual noninterference.\n"
    "Background: The Doctrine became a cornerstone of American foreign policy alongside Washington's Farewell Address.\n"
    "Remember: when a policy tells both sides to stay out, it is a bargain of noninterference, not a conquest.",
    ["1.B"], ["WXT", "PCE"], "comparison", G_I))

QS.append(mcq("apush-mcq-0882", "practice", 4, "A", "monroe-doctrine-1823", "text",
    MON_TEXT, MON_NOTE,
    "The Monroe Doctrine was respected by European powers in the 1820s mainly because",
    [("A", "the British navy, not the American military, kept other Europeans out of the Americas", None),
     ("B", "the United States had the world's largest navy in 1823",
      "The U.S. Navy was small; it could not enforce the Doctrine."),
     ("C", "Spain and France had already agreed to the Doctrine in a written treaty",
      "Neither agreed; they simply lacked the power to act."),
     ("D", "the Holy Alliance had disbanded before Monroe spoke",
      "The Holy Alliance was active and was the threat Monroe feared.")],
    {"A": "The United States could not enforce its own warning, but Britain could and did: the British navy wanted Latin American trade kept open, so it kept Spain and France out.",
     "B": "In 1823 the United States had only a small navy. No European power feared American ships; the warning worked for other reasons.",
     "C": "Spain and France never signed on to the Doctrine. They stayed out because they lacked the strength, and because Britain stood in the way.",
     "D": "The Holy Alliance of Russia, Prussia, and Austria was very much alive in 1823, and its talk of restoring Spain's colonies is what alarmed Monroe."},
    "1. Ask who could enforce the warning. The United States had a small navy and no power to stop a European fleet.\n"
    "2. Ask who did the enforcing. Britain's navy, the world's strongest, also wanted Latin American trade open.\n"
    "3. Put it together. The Doctrine worked because British power, not American power, kept other Europeans out.\n"
    "Background: After the Napoleonic Wars, Spain and France lacked the military strength to retake their former colonies even without Britain.\n"
    "Remember: when a bold statement is obeyed, ask whose guns actually backed it up.",
    ["1.B", "5.B"], ["WXT", "PCE"], "causation", G_I))

QS.append(mcq("apush-mcq-0883", "practice", 3, "D", "monroe-doctrine-1823", "text",
    MON_TEXT, MON_NOTE,
    "Which of the following was Monroe's position toward European colonies that already existed in the Americas?",
    [("A", "The United States would help Latin American republics seize them",
      "Monroe promised noninterference with existing colonies."),
     ("B", "The United States would buy them from their European owners",
      "No purchase was proposed in the message."),
     ("C", "The United States would demand their immediate independence",
      "He warned only against new colonization and intervention."),
     ("D", "The United States would not interfere with them", None)],
    {"A": "Monroe says plainly that with existing colonies \u201cwe have not interfered and shall not interfere.\u201d Helping seize them would break that promise.",
     "B": "Buying colonies is nowhere in the message. Monroe's statement is about warning, not purchase.",
     "C": "Monroe demands nothing about colonies that already exist. His warning covers future colonization and intervention in independent governments.",
     "D": "His own words settle it: \u201cWith the existing colonies or dependencies of any European power we have not interfered and shall not interfere.\u201d"},
    "1. Find the sentence. Monroe says of existing colonies, \u201cwe have not interfered and shall not interfere.\u201d\n"
    "2. Draw the line. The warning covers new colonization and meddling with independent governments, not old colonies.\n"
    "3. Put it together. The Doctrine left existing colonies alone while closing the hemisphere to new ones.\n"
    "Background: Monroe had already recognized the new Latin American republics, which is why he distinguished them from existing colonies.\n"
    "Remember: when a doctrine draws a line, notice what falls on each side of it.",
    ["3.A"], ["WXT", "PCE"], "comparison", G_I))

# ---------------------------------------------------------------- SET J: Hartford Convention
HAR_TEXT = ("Paraphrase of the report of the Hartford Convention, January 1815: In December 1814, "
    "as diplomats negotiated an end to the War of 1812, Federalist delegates from New England met "
    "at Hartford, Connecticut, to protest the war and the power of the Democratic-Republican "
    "government. A few radical delegates talked of New England leaving the Union, but the "
    "convention rejected secession. Instead it proposed amendments to the Constitution, including "
    "requiring a two-thirds vote of Congress to declare war, to admit new states, or to restrict "
    "trade, and barring two presidents in a row from the same state. The convention sent delegates "
    "to Washington to present its demands, and arrived just as news came that the war had ended.")
HAR_NOTE = ("Paraphrase of the Report of the Hartford Convention, January 1815. Paraphrased, not "
    "quoted; public domain source.")
G_J = [G_BARRONS_44, G_5S12_WAR, G_PR_EFF]

QS.append(mcq("apush-mcq-0884", "practice", 2, "B", "hartford-convention-1814", "text",
    HAR_TEXT, HAR_NOTE,
    "The Hartford Convention met",
    [("A", "after the War of 1812 had ended in victory",
      "It met in December 1814, while the war was still on."),
     ("B", "during the War of 1812, while peace was being negotiated", None),
     ("C", "before the United States declared war on Britain",
      "War was declared in June 1812, two and a half years earlier."),
     ("D", "after the Monroe Doctrine was announced",
      "The Doctrine came in 1823, eight years later.")],
    {"A": "The convention met in December 1814, and the war did not end until the Treaty of Ghent, signed later that month and ratified in 1815.",
     "B": "The passage says the delegates met in December 1814 \u201cas diplomats negotiated an end to the War of 1812.\u201d The war was still on.",
     "C": "Congress declared war in June 1812. The convention met two and a half years later, near the war's end.",
     "D": "The Monroe Doctrine was announced in December 1823, eight years after Hartford. It cannot frame a meeting from 1814."},
    "1. Read the first line. The delegates met in December 1814, \u201cas diplomats negotiated an end to the War of 1812.\u201d\n"
    "2. Ask what that means. Negotiating an end means the war was still going.\n"
    "3. Put it together. The convention met during the war, not after it.\n"
    "Background: The Federalists met because New England merchants had lost their trade with Britain during the war.\n"
    "Remember: when a passage says delegates met while peace was negotiated, the war was still on.",
    ["4.A"], ["PCE", "NAT"], "causation", G_J))

QS.append(mcq("apush-mcq-0885", "practice", 4, "C", "hartford-convention-1814", "text",
    HAR_TEXT, HAR_NOTE,
    "The Hartford Convention is most significant in American politics because it",
    [("A", "won New England the right to secede from the Union",
      "Secession was talked about but rejected at the convention."),
     ("B", "forced Congress to adopt all of its proposed amendments",
      "None of the amendments were adopted."),
     ("C", "made the Federalist Party look disloyal and helped destroy it", None),
     ("D", "ended the War of 1812 on terms favorable to Britain",
      "The war ended at Ghent, not at Hartford.")],
    {"A": "A few radical delegates raised secession, but the convention rejected it and proposed amendments instead. No right to secede was won.",
     "B": "The delegates carried their amendments to Washington, but Congress adopted none of them. The proposals died with the party.",
     "C": "The delegates arrived in Washington just as news came that the war had ended in an American victory. Meeting to protest a war that was already won made the Federalists look disloyal, and their national party dissolved soon after.",
     "D": "The Treaty of Ghent ended the war, and Hartford had no part in it. The convention's significance is what it did to the Federalists, not to the peace."},
    "1. Ask what the convention did. It protested a war that was about to end in an American victory.\n"
    "2. Ask how that looked. Delegates demanding limits on the government while the nation celebrated a victory looked disloyal.\n"
    "3. Put it together. The timing turned a protest into a reputation for treason, and the party never recovered.\n"
    "Background: The Federalist Party had opposed the war from the start, and the Hartford meeting was its last act as a national party.\n"
    "Remember: when a protest arrives just as its cause disappears, ask what it does to the protesters' reputation.",
    ["1.B", "5.B"], ["PCE", "NAT"], "causation", G_J))

# ---------------------------------------------------------------- SET K: Adams-Onis / Florida
AO_TEXT = ("Paraphrase of the Adams-On\u00eds Treaty, 1819: The United States gained Florida from "
    "Spain in a treaty negotiated by Secretary of State John Quincy Adams. Spain gave up Florida, "
    "the United States gave up any claim to Texas, and the two nations fixed the boundary between "
    "the Louisiana Territory and Spanish land to the west. Florida had become a concern because "
    "enslaved people escaping from Georgia found refuge there. General Andrew Jackson had invaded "
    "Florida during the First Seminole War (1817\u20131818) to attack Seminole villages, and an "
    "earlier British-built fort on the Apalachicola River, which had passed into the hands of "
    "fugitive slaves and Seminoles, was destroyed by American forces in 1816.")
AO_NOTE = ("Paraphrase of the Adams-On\u00eds Treaty, 1819, and the First Seminole War. Paraphrased, "
    "not quoted; public domain sources.")
G_K = [G_BARRONS_44, G_5S13, G_PR_MONROE]

QS.append(mcq("apush-mcq-0886", "test", 3, "A", "adams-onis-florida-1819", "text",
    AO_TEXT, AO_NOTE,
    "Under the Adams-On\u00eds Treaty, the United States",
    [("A", "gained Florida and gave up its claim to Texas", None),
     ("B", "gained Texas and gave up its claim to Florida",
      "The reverse happened: Florida came in, Texas was given up."),
     ("C", "bought Florida from Britain after the War of 1812",
      "Florida was Spanish, not British."),
     ("D", "gained Florida in exchange for the Oregon Country",
      "Oregon was settled with Britain in 1846, not with Spain.")],
    {"A": "The passage states the bargain plainly: Spain gave up Florida, and the United States gave up any claim to Texas.",
     "B": "The treaty runs the other way. The United States gained Florida and surrendered its claim to Texas.",
     "C": "Florida belonged to Spain. Britain had nothing to sell, and the treaty was negotiated with Spain.",
     "D": "The Oregon Country was settled with Britain in 1846, twenty-seven years later. It was not part of this treaty with Spain."},
    "1. Find the bargain. Spain gave up Florida, and the United States gave up any claim to Texas.\n"
    "2. Check the direction. Florida comes to the United States; the Texas claim goes away.\n"
    "3. Put it together. The treaty traded one claim for one territory, and Florida was what the United States gained.\n"
    "Background: The treaty also fixed the boundary between Louisiana and Spanish land to the west.\n"
    "Remember: when a treaty swaps claims, track which side gains the land and which side drops a claim.",
    ["1.A"], ["WXT", "GEO"], "causation", G_K))

QS.append(mcq("apush-mcq-0887", "practice", 4, "D", "adams-onis-florida-1819", "text",
    AO_TEXT, AO_NOTE,
    "Jackson's invasion of Florida during the First Seminole War best shows that",
    [("A", "Spain had invited the United States to govern Florida",
      "Spain protested the invasion; it did not invite it."),
     ("B", "the Seminoles had allied with Britain against the United States",
      "The Seminole War was about fugitive slaves and border raids, not a British alliance."),
     ("C", "Congress had voted to annex Florida in 1817",
      "Congress never voted to annex Florida; Jackson acted on his own authority."),
     ("D", "American expansion moved by military action as well as by diplomacy", None)],
    {"A": "Spain protested Jackson's invasion and demanded he be punished. An invitation is the opposite of what happened.",
     "B": "The Seminoles fought Jackson over their villages and the refuge they gave escaped slaves, not as part of a British alliance.",
     "C": "No vote to annex Florida took place in 1817. Jackson marched in on his own authority, and the treaty followed two years later.",
     "D": "Jackson's invasion seized the ground first, and diplomats then wrote the treaty that made the seizure legal. Expansion moved by soldiers and by treaties together."},
    "1. Ask who ordered the invasion. Jackson marched into Spanish Florida on his own authority, without a vote of Congress.\n"
    "2. Ask what followed. Two years later, the Adams-On\u00eds Treaty gave the United States the Florida Jackson had already entered.\n"
    "3. Put it together. The treaty ratified what the army had already done on the ground.\n"
    "Background: Spain was too weak to hold Florida or to punish Jackson, which is why it chose to sell rather than fight.\n"
    "Remember: when a treaty follows an invasion, ask whether the treaty made legal what soldiers had already seized.",
    ["1.B", "5.B"], ["WXT", "PCE"], "causation", G_K))

# ---------------------------------------------------------------- SET L: Oregon / Webster-Ashburton
OR_TEXT = ("Paraphrase of the Oregon and Maine boundary settlements: Britain and the United States "
    "had shared the Oregon Country since 1818 under \u201cjoint occupation.\u201d By the 1840s "
    "American settlers were pouring in along the Oregon Trail, and the cry \u201cFifty-four forty or "
    "fight\u201d demanded the whole territory to the line of 54\u00b040\u2032 latitude. In 1846 "
    "President Polk, already at war with Mexico, compromised with Britain at the 49th parallel, the "
    "present border. Four years earlier, the Webster-Ashburton Treaty of 1842 had settled a "
    "different border fight: it split the disputed land along the Maine\u2013New Brunswick border "
    "after the bloodless \u201cAroostook War\u201d of 1838\u20131839, and it closed the Caroline "
    "incident of 1837, in which British forces had burned an American ship, with both sides "
    "admitting wrongdoing.")
OR_NOTE = ("Paraphrase of the Webster-Ashburton Treaty (1842) and the Oregon boundary settlement "
    "(1846). Paraphrased, not quoted; public domain sources.")
G_L = [G_BARRONS_44, G_5S13, G_PR_MONROE]

QS.append(mcq("apush-mcq-0888", "practice", 4, "B", "oregon-webster-ashburton", "text",
    OR_TEXT, OR_NOTE,
    "Polk accepted the 49th parallel for Oregon rather than fighting for 54\u00b040\u2032 mainly because",
    [("A", "Britain had already agreed to give up all of Oregon without a fight",
      "Britain refused; the 49th parallel was a compromise."),
     ("B", "the United States was at war with Mexico and could not fight Britain too", None),
     ("C", "American settlers had refused to move to Oregon in large numbers",
      "Settlers were pouring in; that was the pressure for the whole territory."),
     ("D", "Congress had voted to abandon the Oregon Country entirely",
      "Congress never voted to abandon it.")],
    {"A": "Britain held firm on keeping part of Oregon. The 49th parallel was a compromise, not a British surrender.",
     "B": "Polk's slogan promised the whole territory, but by 1846 the United States was at war with Mexico. Fighting Britain at the same time would have meant two wars at once, so he settled.",
     "C": "The passage says settlers were pouring in along the Oregon Trail. Their arrival pushed Polk to claim the land, not to give it up.",
     "D": "No such vote took place. The decision was Polk's, made because a second war was more than the country could fight."},
    "1. Read the slogan. \u201cFifty-four forty or fight\u201d demanded the whole Oregon Country.\n"
    "2. Read the timing. Polk compromised in 1846, the same year the war with Mexico began.\n"
    "3. Put it together. A president already fighting one war cannot start a second one over a border.\n"
    "Background: The 49th parallel became the present border between the western United States and Canada.\n"
    "Remember: when a bold slogan ends in compromise, ask what other fight was already under way.",
    ["1.B", "5.B"], ["WXT", "GEO"], "causation", G_L))

QS.append(mcq("apush-mcq-0889", "practice", 4, "C", "oregon-webster-ashburton", "text",
    OR_TEXT, OR_NOTE,
    "The Webster-Ashburton Treaty's handling of the Caroline incident best illustrates that in the 1840s the United States and Britain",
    [("A", "were preparing for a full-scale war over Canada",
      "The treaty settled disputes; war was avoided, not prepared."),
     ("B", "had agreed that Britain could attack American ships at will",
      "Both sides admitted wrongdoing, which is the opposite."),
     ("C", "preferred negotiated settlements to war over border incidents", None),
     ("D", "had ended all disputes over the Canadian border",
      "The Oregon border was still unsettled until 1846.")],
    {"A": "The treaty split the disputed Maine land and closed the Caroline incident peacefully. Nothing in it prepares for war.",
     "B": "The treaty closed the incident with both sides admitting wrongdoing. That is a rebuke of the attack, not permission to repeat it.",
     "C": "A burned ship, a threatened execution, and a border standoff all ended in a treaty that split the land and shared the blame. Both governments chose a bargain over a war.",
     "D": "The Maine border was settled in 1842, but Oregon was still shared under joint occupation until the 1846 compromise."},
    "1. List what was at stake. A burned American ship, a Canadian sheriff threatened with execution, and disputed land in Maine.\n"
    "2. Read the outcome. The treaty split the land and had both sides admit wrongdoing over the ship.\n"
    "3. Put it together. Two governments with a war scare on their hands chose a negotiated settlement instead.\n"
    "Background: The Aroostook War of 1838\u20131839 was bloodless brawling over the same disputed Maine land.\n"
    "Remember: when both sides admit fault in a treaty, the treaty is the alternative to war.",
    ["1.B", "5.B"], ["WXT", "PCE"], "causation", G_L))

# ---------------------------------------------------------------- SAQ 0108 (slot 1, secondary text)
QS.append({
    "id": "apush-saq-0108", "type": "saq", "unit": 4, "topics": ["4.4"],
    "lesson": "apush-u4-l2", "status": "draft", "pool": "practice", "difficulty": 3,
    "saq_slot": 1, "totalPoints": 3,
    "skills": ["1.B", "5.B"], "themes": ["WXT", "PCE"], "reasoning": "causation",
    "grounding": {"books": [G_BARRONS_44, G_5S13], "primary_sources": []},
    "stimulus": {
        "kind": "text",
        "text": ("Paraphrase of Barron's Premium 2027, Chapter 6, on Topic 4.4: In the early 1800s "
            "the United States tried to build trade across both oceans. In the Mediterranean, the "
            "Barbary states of North Africa demanded tribute payments from trading nations and "
            "seized the ships of those that refused. Jefferson refused a higher demand from Tripoli "
            "in 1801, and the First Barbary War followed; a second war in 1815 finally ended "
            "American tribute payments. In Asia, American merchants opened a profitable trade with "
            "China after the Revolution, selling furs and buying tea, porcelain, and silk. The "
            "Chinese saw this trade as a favor granted by the emperor in return for tribute, while "
            "Americans saw trade as a right. In 1844 the Treaty of Wanghia gave the United States "
            "the same trading privileges in China that Britain held."),
        "source_note": "Secondary text: paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.4 A. Paraphrased, not quoted."
    },
    "stimulus_set": None,
    "source": "original; stimulus is a secondary-text paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.4 A",
    "parts": [
        {"part": "a", "points": 1,
         "prompt": "Briefly explain ONE reason the United States fought the Barbary Wars in the early 1800s.",
         "modelAnswer": ("The Barbary states demanded tribute payments and seized American merchant ships "
            "that did not pay. Jefferson refused Tripoli's higher demand in 1801, and the war was fought "
            "to protect American shipping in the Mediterranean without paying tribute."),
         "scoring": [{"points": 1,
            "criterion": "Earns the point for explaining one reason the United States fought the Barbary Wars, such as protecting American shipping from seizure or refusing to pay tribute.",
            "notEarned": "Naming the Barbary Wars with no reason for fighting them does not earn the point."}]},
        {"part": "b", "points": 1,
         "prompt": "Briefly explain ONE way American trade with China differed from the way the Chinese government viewed that trade.",
         "modelAnswer": ("Americans saw trade as a basic right and a way to build wealth, so they expected "
            "open commerce. Chinese officials saw trade as a favor the emperor granted in return for "
            "tribute, and they looked down on commerce itself."),
         "scoring": [{"points": 1,
            "criterion": "Earns the point for explaining one difference between the American and Chinese views of trade, such as trade as a right versus trade as an imperial favor for tribute.",
            "notEarned": "Naming a traded good with no difference in views explained does not earn the point."}]},
        {"part": "c", "points": 1,
         "prompt": "Briefly explain ONE similarity between the Barbary Wars and the China trade as examples of early American foreign policy.",
         "modelAnswer": ("Both show the United States pushing American commerce into new parts of the world. "
            "In the Mediterranean it used warships to protect its merchants, and in China it used diplomacy "
            "to win the same trading rights Britain held."),
         "scoring": [{"points": 1,
            "criterion": "Earns the point for explaining one similarity between the Barbary Wars and the China trade, such as both extending American commerce abroad by force or by diplomacy.",
            "notEarned": "Repeating the answer to part (a) or part (b) with no similarity drawn does not earn the point."}]},
    ]
})

# ---------------------------------------------------------------- SAQ 0109 (slot 2, primary text)
QS.append({
    "id": "apush-saq-0109", "type": "saq", "unit": 4, "topics": ["4.4"],
    "lesson": "apush-u4-l2", "status": "draft", "pool": "practice", "difficulty": 3,
    "saq_slot": 2, "totalPoints": 3,
    "skills": ["3.A", "4.B"], "themes": ["WXT", "PCE"], "reasoning": "causation",
    "grounding": {"books": [G_BARRONS_44, G_5S13_MONROE, G_PR_MONROE], "primary_sources": [
        "James Monroe, seventh annual message to Congress, December 2, 1823"]},
    "stimulus": {
        "kind": "text",
        "text": ("President James Monroe spoke to Congress on December 2, 1823:\n\n"
            "\u201cWith the existing colonies or dependencies of any European power we have not "
            "interfered and shall not interfere. But with the Governments who have declared their "
            "independence and maintain it, and whose independence we have, on great consideration "
            "and on just principles, acknowledged, we could not view any interposition for the "
            "purpose of oppressing them, or controlling in any other manner their destiny, by any "
            "European power in any other light than as the manifestation of an unfriendly "
            "disposition toward the United States.\u201d"),
        "source_note": ("James Monroe, seventh annual message to Congress, December 2, 1823; wording "
            "verified against the Avalon Project, Yale Law School. Public domain.")
    },
    "stimulus_set": None,
    "source": "original; stimulus is a verbatim excerpt from Monroe's seventh annual message to Congress, December 2, 1823 (public domain, verified against the Avalon Project)",
    "parts": [
        {"part": "a", "points": 1,
         "prompt": "Identify ONE principle about existing European colonies that Monroe states in the excerpt.",
         "modelAnswer": ("Monroe states that the United States has not interfered with existing European "
            "colonies and will not interfere with them. The Doctrine warned against new colonization and "
            "intervention, not against colonies that already existed."),
         "scoring": [{"points": 1,
            "criterion": "Earns the point for identifying Monroe's principle of noninterference with existing European colonies.",
            "notEarned": "Stating the non-colonization principle with no mention of existing colonies does not earn the point."}]},
        {"part": "b", "points": 1,
         "prompt": "Briefly explain ONE reason Monroe issued this warning in 1823.",
         "modelAnswer": ("Latin American nations had won independence from Spain, and Monroe feared the Holy "
            "Alliance of Russia, Prussia, and Austria would help Spain take them back. He also opposed "
            "Russia's claim to the Pacific Northwest above the 51st parallel."),
         "scoring": [{"points": 1,
            "criterion": "Earns the point for explaining one reason for the 1823 warning, such as the Holy Alliance threatening Latin American independence or Russia's claim in the Pacific Northwest.",
            "notEarned": "Naming the Monroe Doctrine with no reason for its timing does not earn the point."}]},
        {"part": "c", "points": 1,
         "prompt": "Briefly explain ONE limit of the Monroe Doctrine as a statement of American power in 1823.",
         "modelAnswer": ("The United States had no navy strong enough to enforce the Doctrine against Europe. "
            "It was respected mainly because the British navy, which also wanted Latin American trade open, "
            "kept other European powers out."),
         "scoring": [{"points": 1,
            "criterion": "Earns the point for explaining one limit of the Doctrine, such as the small American navy or the reliance on British naval power for enforcement.",
            "notEarned": "Saying the Doctrine was weak with no specific limit explained does not earn the point."}]},
    ]
})

# ---------------------------------------------------------------- DBQ 0021
QS.append({
    "id": "apush-dbq-0021", "type": "dbq", "unit": 4, "topics": ["4.4"],
    "lesson": "apush-u4-l2", "status": "draft", "pool": "practice", "difficulty": 4,
    "skills": ["6.A", "6.B"], "themes": ["WXT", "PCE"], "reasoning": "causation",
    "grounding": {"books": [G_BARRONS_44, G_5S12_LA, G_5S12_WAR, G_5S13_MONROE, G_PR_MONROE],
                  "primary_sources": [
                      "Tecumseh to William Henry Harrison, August 1810",
                      "Henry Clay, Speech on the Increase of the Navy, January 22, 1812",
                      "James Monroe, seventh annual message to Congress, December 2, 1823"]},
    "stimulus": {"kind": "mixed", "source_note": "Seven documents, 1803-1844. See documents."},
    "stimulus_set": None,
    "source": ("original; documents are public-domain primary sources or paraphrases of them "
               "(see each document's sourcing note); Tecumseh, Clay, and Monroe excerpts verified "
               "against Wikisource and the Avalon Project"),
    "prompt": ("Evaluate the extent to which the United States expanded its power and territory "
               "on the world stage in the period 1800-1848."),
    "documents": [
        {"n": 1, "kind": "text", "date": "1803",
         "title": "The Louisiana Purchase",
         "source": "Treaty between the United States and France, April 30, 1803, paraphrased. Public domain.",
         "sourcing": "The treaty France and the United States signed after Napoleon offered the whole Louisiana Territory.",
         "text": ("France ceded the Louisiana Territory to the United States for $15 million. The land "
            "stretched from the Mississippi River to the Rocky Mountains and from the Gulf of Mexico to "
            "Canada, and it included New Orleans, the port at the mouth of the Mississippi. The purchase "
            "nearly doubled the size of the United States in a single treaty.")},
        {"n": 2, "kind": "text", "date": "1810",
         "title": "Tecumseh warns Harrison",
         "source": "Tecumseh to William Henry Harrison, Vincennes, August 1810, abridged. Public domain.",
         "sourcing": "Tecumseh, a Shawnee leader, speaking to the governor of the Indiana Territory about land sales.",
         "text": ("\u201cBrother, since the peace was made, you have killed some of the Shawanoes, the "
            "Winnebagos, the Delawares and the Miamis, and have taken our lands. . . . The way, and the "
            "only way, to check and to stop this evil, is for all the red men to unite in claiming a "
            "common and equal right in the land, as it was at first, and should be yet, for it was never "
            "divided, but belongs to all.\u201d")},
        {"n": 3, "kind": "text", "date": "1812",
         "title": "Henry Clay urges war",
         "source": "Henry Clay, Speech on the Increase of the Navy, House of Representatives, January 22, 1812, abridged. Public domain.",
         "sourcing": "Clay, a leader of the War Hawks, urging Congress to build a navy six months before war was declared.",
         "text": ("\u201cSir, if you wish to avoid foreign commerce; give up all your prosperity. It is "
            "the thing protected, not the instrument of protection, that involves you in war. Commerce "
            "engenders collision, collision war, and war, the argument supposes, leads to despotism. . . . "
            "No, sir.\u201d")},
        {"n": 4, "kind": "text", "date": "1814",
         "title": "The Treaty of Ghent",
         "source": "Treaty of Ghent, December 24, 1814, paraphrased. Public domain.",
         "sourcing": "The peace treaty that ended the War of 1812, signed in Belgium after two and a half years of war.",
         "text": ("The treaty ended the war where it had begun. Both sides agreed to stop fighting, to give "
            "back any territory seized during the war, and to recognize the boundary between the United "
            "States and Canada that had been fixed before the war. The treaty said nothing about the "
            "American grievances that had caused the war: aid to Native peoples, interference with "
            "American shipping, or the impressment of American sailors.")},
        {"n": 5, "kind": "text", "date": "1815",
         "title": "The Hartford Convention",
         "source": "Report of the Hartford Convention, January 1815, paraphrased. Public domain.",
         "sourcing": "Federalist delegates from New England, meeting in Hartford, Connecticut, to protest the war.",
         "text": ("In December 1814, as diplomats negotiated an end to the War of 1812, Federalist "
            "delegates from New England met at Hartford to protest the war and the power of the "
            "Democratic-Republican government. A few radical delegates talked of New England leaving "
            "the Union, but the convention rejected secession. It proposed amendments to the "
            "Constitution, including a two-thirds vote of Congress to declare war, and sent delegates "
            "to Washington, arriving just as news came that the war had ended.")},
        {"n": 6, "kind": "text", "date": "1819",
         "title": "The Adams-On\u00eds Treaty",
         "source": "Adams-On\u00eds Treaty, 1819, paraphrased. Public domain.",
         "sourcing": "The treaty negotiated by Secretary of State John Quincy Adams, transferring Florida from Spain.",
         "text": ("Spain gave Florida to the United States, and the United States gave up any claim to "
            "Texas. The two nations also fixed the boundary between the Louisiana Territory and Spanish "
            "land to the west. Florida had become a concern because enslaved people escaping from Georgia "
            "found refuge there, and because General Andrew Jackson had invaded Florida during the First "
            "Seminole War.")},
        {"n": 7, "kind": "text", "date": "1844",
         "title": "The Treaty of Wanghia",
         "source": "Treaty of Wanghia, 1844, paraphrased. Public domain.",
         "sourcing": "The treaty the United States signed with China after Britain won trading privileges there.",
         "text": ("In the Treaty of Wanghia, China extended to the United States the same trading "
            "privileges it had extended to Great Britain. American merchants could trade at Chinese ports "
            "on the same terms as the British, ending the unofficial Old China Trade that had run since "
            "the Revolution. The treaty carried American commerce into Asia on terms set by a European "
            "power's earlier bargain.")},
    ],
    "rubric": [
        {"points": 1, "skill": "6.A",
         "criterion": "Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which the United States expanded its power and territory on the world stage, with a clear line of reasoning.",
         "notEarned": "Restating the prompt with no claim about the extent of expansion does not earn the point."},
        {"points": 1, "skill": "4.B",
         "criterion": "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as the Napoleonic Wars disrupting American trade, the Louisiana Purchase opening the West, or the new Latin American republics winning independence.",
         "notEarned": "A sentence of background with no link to the argument does not earn the point."},
        {"points": 1, "skill": "6.B",
         "criterion": "Evidence from documents (first point): earns the point for describing the content of at least three documents relevant to the argument, such as the Louisiana Purchase, Clay's speech, or the Monroe Doctrine.",
         "notEarned": "Quoting documents without describing what they show does not earn the point."},
        {"points": 1, "skill": "6.B",
         "criterion": "Evidence from documents (second point): earns the point for using the content of at least six documents to support the argument, including documents that show the limits of expansion.",
         "notEarned": "Using fewer than six documents, or using six without tying them to the argument, does not earn the point."},
        {"points": 1, "skill": "6.B",
         "criterion": "Evidence beyond the documents: earns the point for describing a specific relevant example not in the documents, such as the Barbary Wars, the Monroe Doctrine of 1823, the Webster-Ashburton Treaty of 1842, or the Oregon settlement of 1846.",
         "notEarned": "A vague reference to outside knowledge with no specific example does not earn the point."},
        {"points": 1, "skill": "6.B",
         "criterion": "Sourcing: earns the point for explaining how the audience, purpose, historical situation, or point of view of at least two documents shapes the argument, such as Tecumseh speaking to the governor who bought the land, or Clay urging war before it was declared.",
         "notEarned": "Naming a document's author without explaining how it shapes the argument does not earn the point."},
        {"points": 1, "skill": "6.B",
         "criterion": "Complexity: earns the point for a complex argument, such as qualifying the thesis by showing where the United States expanded and where it did not, or weighing territorial gains against the limits of American power.",
         "notEarned": "A second example with no qualification or weighing does not earn the point."},
    ],
    "modelOutline": ("Thesis: The United States expanded its territory enormously between 1800 and 1848, "
        "nearly doubling in 1803 and adding Florida and a Pacific claim, but its power on the world "
        "stage grew more slowly: it could buy land and warn Europe, but it could not win a war outright "
        "or enforce its own warnings.\n"
        "Context: The Napoleonic Wars left American trade at the mercy of Britain and France, and the "
        "new republic's army and navy were small. Napoleon needed cash for war in Europe and had lost "
        "Haiti, which is why he sold Louisiana at all.\n"
        "Evidence of expansion: Document 1 gives the Louisiana Purchase, $15 million for land to the "
        "Rockies; Document 6 gives Florida from Spain in 1819; Document 7 shows American trade reaching "
        "China on British terms by 1844.\n"
        "Evidence of limits: Document 2 has Tecumseh resisting the land sales that expansion depended on; "
        "Document 3 shows Clay urging war because peaceful pressure had failed; Document 4 has the Treaty "
        "of Ghent ending the war with no territory gained and no grievance answered; Document 5 shows "
        "New England Federalists protesting the war itself.\n"
        "Beyond the documents: The Monroe Doctrine of 1823 warned Europe out of the Americas, but the "
        "British navy enforced it; the Webster-Ashburton Treaty of 1842 and the Oregon compromise of 1846 "
        "settled borders by bargain, not by force.\n"
        "Complexity: Expansion was real but uneven: the United States bought and bargained its way to a "
        "continental size, while its power abroad rested on other nations' navies and on the weakness of "
        "Spain and France, not on its own strength."),
    "totalPoints": 7,
})

# ---------------------------------------------------------------- LEQ 0036
QS.append({
    "id": "apush-leq-0036", "type": "leq", "unit": 4, "topics": ["4.4"],
    "lesson": "apush-u4-l2", "status": "draft", "pool": "practice", "difficulty": 4,
    "skills": ["6.A", "6.B"], "themes": ["WXT", "PCE"], "reasoning": "causation",
    "grounding": {"books": [G_BARRONS_44, G_5S12_WAR, G_5S13_MONROE, G_PR_WAR, G_PR_EFF, G_PR_MONROE],
                  "primary_sources": []},
    "stimulus": {"kind": "none", "source_note": "No stimulus; LEQ prompt only."},
    "stimulus_set": None,
    "source": "original; prompt written for this question",
    "prompt": ("Evaluate the extent to which the War of 1812 changed American foreign policy "
               "in the period 1800-1848."),
    "rubric": [
        {"points": 1, "skill": "6.A",
         "criterion": "Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which the War of 1812 changed American foreign policy, with a clear line of reasoning.",
         "notEarned": "Restating the prompt with no claim about the extent of change does not earn the point."},
        {"points": 1, "skill": "4.B",
         "criterion": "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as the Napoleonic Wars and impressment before 1812, or the Era of Good Feelings and nationalism after it.",
         "notEarned": "A sentence of background with no link to the argument, or background from a later century, does not earn the point."},
        {"points": 1, "skill": "6.B",
         "criterion": "Evidence (first point): earns the point for describing specific and relevant examples of change after the war, such as the Monroe Doctrine, the Adams-On\u00eds Treaty, or the Rush-Bagot agreement limiting warships on the Great Lakes.",
         "notEarned": "General statements about change with no specific example do not earn the point."},
        {"points": 1, "skill": "6.B",
         "criterion": "Evidence (second point): earns the point for describing specific and relevant examples of continuity, such as the persistence of neutrality, the continuing pursuit of trade, or the reliance on diplomacy over military force.",
         "notEarned": "Repeating the same change example, or naming a continuity with no specific detail, does not earn the point."},
        {"points": 1, "skill": "6.B",
         "criterion": "Analysis and reasoning (causation): earns the point for explaining how the evidence shows the war causing changes in foreign policy, linking examples to the thesis rather than listing them.",
         "notEarned": "Listing examples with no explanation of how the war caused the changes does not earn the point."},
        {"points": 1, "skill": "6.B",
         "criterion": "Analysis and reasoning (complexity): earns the point for a complex argument, such as qualifying the thesis by showing where the war changed policy and where it did not, or weighing the war's effects against longer trends.",
         "notEarned": "A second example with no qualification or weighing does not earn the point."},
    ],
    "modelOutline": ("Thesis: The War of 1812 changed American foreign policy more in confidence than in "
        "substance: it ended the era of begging Europe to respect American ships and opened an era of "
        "assertive claims in the hemisphere, but neutrality, trade, and diplomacy stayed the core of "
        "American policy.\n"
        "Context: Before the war, Jefferson and Madison answered British seizures with the embargo and "
        "peaceful coercion, and the United States could not defend its ships. The war itself ended in a "
        "draw at Ghent, with no grievance answered.\n"
        "Evidence of change: The Monroe Doctrine of 1823 warned Europe out of the Americas, a claim no "
        "American president would have made in 1800. The Adams-On\u00eds Treaty of 1819 won Florida, and "
        "the Rush-Bagot agreement of 1817 demilitarized the Great Lakes with Britain. The Federalist "
        "opposition to war collapsed, leaving one party and a freer hand abroad.\n"
        "Evidence of continuity: Neutrality stayed the rule, as Washington had set it, and the United "
        "States still relied on trade and treaties rather than a large navy. The Monroe Doctrine was "
        "enforced by the British navy, not the American one.\n"
        "Complexity: The war changed what the United States dared to claim, not what it could enforce. "
        "Its boldest postwar statements rested on British power and European weakness, so the change was "
        "in ambition and tone, while the means stayed diplomatic."),
    "totalPoints": 6,
})

# ---------------------------------------------------------------- self-check + write
def wc(s):
    return len(str(s).split())

problems = []
for q in QS:
    qid = q["id"]
    if q["type"] == "mcq":
        g = q["rationales"]["general"]
        gw = wc(g)
        if not (60 <= gw <= 120):
            problems.append(f"{qid}: general note {gw} words (want 60-120)")
        qwords = wc(q["stem"]) + sum(wc(o["text"]) for o in q["options"]) + wc(q["stimulus"].get("text", ""))
        if gw >= qwords:
            problems.append(f"{qid}: general {gw}w NOT shorter than question {qwords}w")
        if "Remember:" not in g:
            problems.append(f"{qid}: general lacks Remember: line")
        key = q["answerKey"]
        keylen = wc([o for o in q["options"] if o["key"] == key][0]["text"])
        longest_dist = max(wc(o["text"]) for o in q["options"] if o["key"] != key)
        if keylen > longest_dist + 1:
            problems.append(f"{qid}: key {keylen}w vs longest distractor {longest_dist}w (sole longest by >1)")
        for o in q["options"]:
            if o["key"] == key:
                if "misconception" in o:
                    problems.append(f"{qid}: key carries misconception")
            elif len(o.get("misconception", "")) < 10:
                problems.append(f"{qid}: distractor {o['key']} misconception too short")
        for k in ("A", "B", "C", "D"):
            r = q["rationales"].get(k, "")
            if len(r.strip()) < 25:
                problems.append(f"{qid}: rationale {k} too short")
            if len([l for l in r.split("\n") if l.strip()]) > 2:
                problems.append(f"{qid}: rationale {k} over 2 lines")
        for field in ("stem", "general"):
            pass
        # tone + block checks on all our prose
        texts = [q["stem"], g] + [o["text"] for o in q["options"]] + \
                [o.get("misconception", "") for o in q["options"]] + \
                [q["rationales"][k] for k in ("A", "B", "C", "D")]
        for t in texts:
            for pat in BANNED:
                if re.search(pat, t, re.I):
                    problems.append(f"{qid}: banned tone {pat!r} in {t[:60]!r}")
            for blk in re.split(r"\n\s*\n|\n", t):
                if wc(blk) > 90:
                    problems.append(f"{qid}: block {wc(blk)}w over 90: {blk[:60]!r}")
        if re.search(r"\bNOT\b|\bEXCEPT\b", q["stem"]):
            problems.append(f"{qid}: NOT/EXCEPT stem")
    elif q["type"] == "saq":
        for p in q["parts"]:
            ns = len([x for x in re.split(r"[.!?]\s+", p["modelAnswer"].strip()) if x.strip()])
            if not (2 <= ns <= 4):
                problems.append(f"{qid} part {p['part']}: modelAnswer {ns} sentences (want 2-4)")
            for t in (p["modelAnswer"], p["prompt"]):
                for pat in BANNED:
                    if re.search(pat, t, re.I):
                        problems.append(f"{qid}: banned tone in SAQ")
    elif q["type"] == "dbq":
        if len(q["documents"]) != 7:
            problems.append(f"{qid}: {len(q['documents'])} documents")
        if sum(r["points"] for r in q["rubric"]) != 7:
            problems.append(f"{qid}: rubric sums wrong")
        for d in q["documents"]:
            yr = int(str(d["date"])[:4])
            if not (1800 <= yr <= 1848):
                problems.append(f"{qid} doc {d['n']}: date {d['date']} outside prompt range 1800-1848")
    elif q["type"] == "leq":
        if sum(r["points"] for r in q["rubric"]) != 6:
            problems.append(f"{qid}: rubric sums wrong")
        if len(q["modelOutline"]) < 30 or not isinstance(q["modelOutline"], str):
            problems.append(f"{qid}: modelOutline bad")

if problems:
    print(f"SELF-CHECK: {len(problems)} problems")
    for p in problems:
        print("  -", p)
    sys.exit(1)

os.makedirs(QDIR, exist_ok=True)
for q in QS:
    path = os.path.join(QDIR, q["id"] + ".json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(q, f, indent=1, ensure_ascii=False)
        f.write("\n")
print(f"WROTE {len(QS)} files to {QDIR}")

# summary
from collections import Counter
mcqs = [q for q in QS if q["type"] == "mcq"]
print("MCQ:", len(mcqs), "difficulty:", Counter(q["difficulty"] for q in mcqs),
      "keys:", Counter(q["answerKey"] for q in mcqs),
      "test:", sorted(q["id"] for q in mcqs if q["pool"] == "test"))
print("SAQ:", sorted(q["id"] for q in QS if q["type"] == "saq"),
      "DBQ:", sorted(q["id"] for q in QS if q["type"] == "dbq"),
      "LEQ:", sorted(q["id"] for q in QS if q["type"] == "leq"))
