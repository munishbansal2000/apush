#!/usr/bin/env python3
"""Write APUSH Unit 5 Topic 5.12 questions (fresh authoring, draft status).
Stimuli first, keys locked before explanations. Run after writing:
  python3 build_512.py && python3 check_512.py
"""
import json, os

QDIR = os.path.expanduser("~/workspace/apush/build/passmaster/questions")

BOOKS = {
    "barrons": {"book": "barrons-2027", "chapter": "Chapter 7",
                "section": "Topic 5.12 Comparison in Period 5"},
    "steps14": {"book": "5steps-2024", "chapter": "Chapter 14",
                "section": "Sectional Conflict and the Compromise of 1850"},
    "steps15": {"book": "5steps-2024", "chapter": "Chapter 15",
                "section": "The Civil War"},
    "steps16": {"book": "5steps-2024", "chapter": "Chapter 16",
                "section": "Era of Reconstruction (1865-1877)"},
    "princeton": {"book": "princeton-25e", "chapter": "Chapter 9",
                  "section": "Unit 5: Toward the Civil War and Reconstruction (1844-1877)"},
}

def G(*bs, primary=None):
    books = [BOOKS[b] for b in bs]
    g = {"books": books}
    if primary:
        g["primary_sources"] = primary
    return g

def mcq(num, pool, diff, key, skills, themes, reasoning, grounding,
        stimulus, stim_set, source, stem, opts, rationales, figures=None,
        topics=None):
    q = {
        "id": f"apush-mcq-{num:04d}",
        "type": "mcq",
        "unit": 5,
        "topics": topics or ["5.12"],
        "lesson": "apush-u5-l5",
        "status": "draft",
        "pool": pool,
        "difficulty": diff,
        "answerKey": key,
        "skills": skills,
        "themes": themes,
        "reasoning": reasoning,
        "grounding": grounding,
        "stimulus": stimulus,
        "stimulus_set": stim_set,
        "source": source,
        "stem": stem,
        "options": opts,
        "rationales": rationales,
    }
    if figures:
        if figures: q["figures"] = figures
    return q

def opt(key, text, misc=None):
    o = {"key": key, "text": text}
    if misc is not None:
        o["misconception"] = misc
    return o

def fig(qnum, file, source_url, license_, caption, alt, suffix=None):
    fid = f"fig-apush-mcq-{qnum:04d}" + (suffix or "")
    return {"id": fid, "file": file, "source_url": source_url,
            "license": license_, "caption": caption, "alt": alt}

# ---------------------------------------------------------------- Set A
# North vs South, 1860: railroad map + census table.
TABLE_A = (
    "Railroads operating in the United States, 1860 (see map). "
    "The 1860 census counted about 31 million people in the United States. "
    "The table below gives the two sections in 1860, from census figures:\n\n"
    "|  | Free states (North) | Slave states (South) |\n"
    "|---|---|---|\n"
    "| Population | about 19 million | about 12 million, including about 4 million enslaved people |\n"
    "| Railroad miles | about 22,000 | about 9,000 |\n"
    "| Share of the nation's manufacturing output | about 90 percent | about 10 percent |\n"
    "| Leading product | manufactured goods, grain, and coal | cotton, grown by enslaved labor |\n\n"
    "Source: figures from the 1860 United States census, as summarized in the course books."
)
STIM_A = {
    "kind": "mixed",
    "text": TABLE_A,
    "source_note": "Map: Railroads Operating in the U.S., 1860, Wikimedia Commons (public domain, pre-1930). Table: 1860 census figures as summarized in Barron's Premium 2027, Chapter 7, and 5 Steps 2024, Chapters 14-15. The map shows railroad lines in red; the dense web covers the Northeast and the Midwest, with far fewer lines in the South.",
}
FIG_A = lambda n: [fig(n, "unperioded/test-05-doc6.png",
    "https://upload.wikimedia.org/wikipedia/commons/3/33/Railroads_Operating_in_the_US_in_1860.png",
    "Public domain",
    "Railroad lines operating in the United States in 1860",
    "A map of the United States in 1860 with railroad lines in red, dense across the Northeast and Midwest and sparse across the South")]
SRC_A = "original; stimulus as noted in stimulus.source_note"
GA = G("barrons", "steps14", "steps15", "princeton")
GB = G("barrons", "steps14", "princeton")

ITEMS = []

ITEMS.append(mcq(1573, "practice", 2, "B", ["5.A", "1.A"], ["GEO", "WXT"],
    "comparison", GA, STIM_A, "railroads-1860-north-south", SRC_A,
    "The map and the table together most directly support which conclusion about the two sections in 1860?",
    [opt("A", "The South held a clear advantage in moving troops and supplies quickly.",
         "The map shows the South with far fewer railroad lines, not more."),
     opt("B", "The North held a large advantage in population, railroads, and manufacturing."),
     opt("C", "The two sections were evenly matched in industry and transportation.",
         "The table gives the North about 90 percent of manufacturing and most of the railroad miles."),
     opt("D", "The South's cotton crop made up for its smaller population in wartime.",
         "Background: cotton earned money abroad, but it could not move men or supplies without railroads and factories.")],
    {"A": "The red lines are thin in the South and thick in the North, and the table gives the South only about 9,000 railroad miles.",
     "B": "Every row points the same way: more people, more than twice the railroad miles, and about 90 percent of manufacturing in the North.",
     "C": "Background: the table is lopsided, not even. The North leads in all three measures given.",
     "D": "Background: cotton was a cash crop, not a railroad or a factory. The map shows the transport gap plainly.",
     "general": "1. Start with the map: the red web of railroads is thick in the North and thin in the South.\n2. Check the table: the North has about 19 million people to the South's 12 million.\n3. Add manufacturing: about 90 percent sits in the North, and the South's leading product is cotton.\n4. Put the rows together and one side holds the men, the rails, and the factories.\nRemember: when a table and a map point the same way, read them together and let the pattern carry the answer."},
    figures=FIG_A(1573), topics=["5.12", "5.5"]))

ITEMS.append(mcq(1574, "practice", 3, "D", ["5.A", "2.A"], ["SOC", "WXT"],
    "comparison", GA, STIM_A, "railroads-1860-north-south", SRC_A,
    "Compared with the North, how did the South's labor system shape its economy in 1860?",
    [opt("A", "It gave the South a larger free workforce for its factories.",
         "Background: enslaved workers were not free labor, and the South had few factories."),
     opt("B", "It made Southern farming depend on paid immigrant labor.",
         "Background: the table names cotton grown by enslaved labor, not by paid immigrants."),
     opt("C", "It let the South match the North's manufacturing output.",
         "The table gives the South only about 10 percent of manufacturing output."),
     opt("D", "It tied the South's wealth to enslaved labor growing cotton for sale.")],
    {"A": "Background: enslaved labor was forced labor, and the table shows the South with about 10 percent of manufacturing.",
     "B": "The table's last row names the South's leading product as cotton, grown by enslaved labor.",
     "C": "The table gives the South about 10 percent of manufacturing, not a match for the North.",
     "D": "The table says it plainly: the South's leading product was cotton, and it was grown by enslaved labor.",
     "general": "1. Find the South's leading product in the table: cotton, grown by enslaved labor.\n2. Compare the workforces: the North's factories ran on free labor, while the South's fields ran on enslaved labor.\n3. That difference explains the manufacturing gap: enslaved labor served the plantation, not the factory.\n4. So the South's wealth came from one crop and one forced labor system.\nRemember: compare labor systems by asking who does the work and what the work produces."},
    figures=FIG_A(1574), topics=["5.12", "5.5"]))

ITEMS.append(mcq(1575, "practice", 4, "A", ["5.B", "3.A"], ["WOR", "GEO"],
    "comparison", GA, STIM_A, "railroads-1860-north-south", SRC_A,
    "The pattern shown in the map best explains why the Union's wartime plan to blockade Southern ports and seize the Mississippi River would hurt the Confederacy more than a similar plan would have hurt the Union.",
    [opt("A", "The South had few railroads and little manufacturing, so losing its rivers and ports cut off its movement of goods."),
     opt("B", "The South had more railroad miles than the North, so it depended on trains instead of rivers for moving goods.",
         "The table gives the South about 9,000 railroad miles to the North's 22,000."),
     opt("C", "The North's factories needed Southern cotton, so a blockade would starve Northern industry first.",
         "Background: Northern factories made goods and weapons; the blockade cut the South off from selling cotton abroad."),
     opt("D", "The two sections had equal transport networks, so the plan would hurt both sides the same.",
         "The map shows a dense Northern network and a thin Southern one, not equal networks.")],
    {"A": "With few railroads and about 10 percent of manufacturing, the South leaned on its rivers and ports. Closing them cut its lifeline.",
     "B": "The table gives the South far fewer railroad miles, so it could not fall back on trains.",
     "C": "Background: the blockade stopped the South from exporting cotton and importing supplies; Northern factories kept running.",
     "D": "The map shows the two networks are far from equal, and the table confirms it.",
     "general": "1. Read the map as a transport system: the South's red lines are sparse, so rivers and ports carry the load.\n2. Read the table: about 9,000 railroad miles and about 10 percent of manufacturing leave no backup.\n3. A blockade plus control of the Mississippi takes away the rivers and the ports at once.\n4. The Union, with its dense rails and factories, could absorb the same blow; the Confederacy could not.\nRemember: a strategy works when it strikes the side that has no second way to move and make things."},
    figures=FIG_A(1575), topics=["5.12", "5.8"]))

# ---------------------------------------------------------------- Set B
# The two compromises: 1850 vs 1877 (original summary table).
TABLE_B = (
    "Two bargains, twenty-seven years apart. The table below summarizes each compromise in the books' own terms:\n\n"
    "|  | Compromise of 1850 | Compromise of 1877 |\n"
    "|---|---|---|\n"
    "| The crisis | The Mexican Cession raised the question of slavery in new territories, and the Union seemed ready to break. | The election of 1876 was disputed, with both parties claiming the presidency. |\n"
    "| What each side gave up | The North accepted a stronger Fugitive Slave Act; the South accepted California as a free state and the end of the slave trade in Washington, D.C. | The Democrats accepted Rutherford B. Hayes as president; the Republicans agreed to withdraw the last federal troops from the South. |\n"
    "| What it settled | The immediate fight over the new territories, for a time. | Who would be president. |\n"
    "| What it left unresolved | Whether slavery could spread into the territories. | The rights and safety of Black Southerners once federal troops left. |\n\n"
    "Source: original summary table drawn from Barron's Premium 2027, Chapter 7, and 5 Steps 2024, Chapters 14 and 16."
)
STIM_B = {
    "kind": "table",
    "text": TABLE_B,
    "source_note": "Original summary table written for this question from the course books; no quotation. Barron's Premium 2027, Chapter 7; 5 Steps 2024, Chapters 14 and 16.",
}
SRC_B = "original; stimulus as noted in stimulus.source_note"

ITEMS.append(mcq(1576, "practice", 2, "C", ["5.A", "1.A"], ["PCE", "NAT"],
    "comparison", GB, STIM_B, "two-compromises", SRC_B,
    "The two compromises were most similar in which way?",
    [opt("A", "Both ended slavery in the United States.",
         "Background: slavery ended with the Thirteenth Amendment in 1865, not with either compromise."),
     opt("B", "Both were written into the Constitution as amendments.",
         "Background: neither compromise was an amendment; both were political bargains."),
     opt("C", "Both settled an immediate crisis by trading concessions between the sides."),
     opt("D", "Both were imposed on the South by the Supreme Court.",
         "Background: both were bargains struck by politicians, not rulings by the Court.")],
    {"A": "Background: the 1850 bargain came fifteen years before emancipation, and the 1877 bargain came twelve years after it.",
     "B": "Background: the table describes trades between political sides, not amendments to the Constitution.",
     "C": "Each row shows a trade: in 1850 a fugitive-slave law for a free California, in 1877 a presidency for the withdrawal of troops.",
     "D": "Background: the Court decided no part of either bargain; party leaders struck both deals.",
     "general": "1. Look at the crisis row: each compromise faced one urgent fight, over territory in 1850 and over the presidency in 1876.\n2. Look at the trade row: each side gave something up and got something back.\n3. Neither bargain ended the deeper fight; both bought time instead.\n4. That trade-for-time pattern is what the two have in common.\nRemember: compromises settle the crisis in front of them by trading, not by solving the cause."},
    topics=["5.12", "5.4"]))

ITEMS.append(mcq(1577, "test", 3, "A", ["5.A", "3.B"], ["PCE", "SOC"],
    "comparison", GB, STIM_B, "two-compromises", SRC_B,
    "The Compromise of 1877 differed from the Compromise of 1850 most importantly in what it did to Reconstruction.",
    [opt("A", "The 1850 bargain kept the Union together, while the 1877 bargain ended federal protection of Black Southerners."),
     opt("B", "The 1850 bargain ended Reconstruction, while the 1877 bargain started it.",
         "Background: Reconstruction began in 1865 and ended with the 1877 bargain, not the other way around."),
     opt("C", "The 1850 bargain withdrew federal troops, while the 1877 bargain sent new troops South.",
         "Background: the troop withdrawal belongs to 1877; in 1850 there were no federal troops enforcing Reconstruction."),
     opt("D", "The 1850 bargain settled the election of 1876, while the 1877 bargain settled the Mexican Cession.",
         "The table assigns the Mexican Cession to 1850 and the disputed election to 1877, the reverse of this option.")],
    {"A": "The table shows 1850 buying time for the Union, while 1877 trades the presidency for pulling troops out of the South.",
     "B": "Background: the dates run the other way. Reconstruction came after the war, and the 1877 bargain closed it.",
     "C": "Background: the troop withdrawal is the 1877 side of the trade, not the 1850 side.",
     "D": "The table pairs each crisis with its own bargain, and this option swaps them.",
     "general": "1. Ask what each bargain did to the Union: 1850 held it together for another decade.\n2. Ask what 1877 did: it handed Hayes the presidency and pulled the last troops out.\n3. Troops were the federal shield for Black voters and officeholders in the South.\n4. So the two bargains point in opposite directions: one preserves the Union, the other abandons Reconstruction.\nRemember: compare bargains by their results, not only by their trades."},
    topics=["5.12", "5.11"]))

ITEMS.append(mcq(1578, "practice", 4, "D", ["5.B", "6.A"], ["PCE", "ARC"],
    "comparison", GB, STIM_B, "two-compromises", SRC_B,
    "A historian comparing the two compromises would most likely conclude that both bargains show the same weakness in American politics of the period.",
    [opt("A", "Both bargains gave the South everything it asked for and the North nothing.",
         "The table shows both sides giving something up in each bargain."),
     opt("B", "Both bargains were struck by the Supreme Court instead of by elected leaders.",
         "Background: both were political bargains struck by party leaders, not Court rulings."),
     opt("C", "Both bargains settled the status of slavery in the territories for good.",
         "Background: the 1850 bargain left the territories question open, and it exploded again within four years."),
     opt("D", "Both bargains bought short-term peace by postponing the rights of Black Americans.")],
    {"A": "The trade row shows each side giving and getting something in both bargains, not a one-sided win.",
     "B": "Background: the table describes trades between political sides, and the Court took no part in either.",
     "C": "Background: the territories question came back with the Kansas-Nebraska Act in 1854, four years after the 1850 bargain.",
     "D": "In 1850 the unpaid bill was slavery in the territories; in 1877 it was the safety and rights of Black Southerners.",
     "general": "1. Look past the trades to the last row: each bargain left the hardest question open.\n2. In 1850 the open question was slavery in the territories; in 1877 it was Black rights after the troops left.\n3. In both cases the people whose rights were postponed were Black Americans.\n4. The shared weakness is buying peace now by leaving their rights for later.\nRemember: a compromise that postpones a rights question has not solved it, only rescheduled it."},
    topics=["5.12", "5.11"]))

# ---------------------------------------------------------------- Set C
# Reconstruction plans: Lincoln vs Johnson vs Congress (original table).
TABLE_C = (
    "Three plans for rebuilding the Union after the Civil War. The table below summarizes each plan in the books' own terms:\n\n"
    "|  | Lincoln's Ten Percent Plan (1863) | Johnson's Presidential Reconstruction (1865) | Congressional Reconstruction (1867) |\n"
    "|---|---|---|---|\n"
    "| Who led | The president | The president | Congress |\n"
    "| Terms for a state to return | Ten percent of its 1860 voters swear loyalty and accept emancipation | White voters swear loyalty, and the state ratifies the Thirteenth Amendment | New state constitutions written with Black men voting, and ratification of the Fourteenth Amendment |\n"
    "| Who could vote | White men who took the loyalty oath | White men, with pardons for most former Confederates | Black men could vote; leading former Confederates were barred from office |\n"
    "| Federal muscle | None beyond the army already in the field | None; Southern states ran their own affairs | The South was divided into military districts under federal generals |\n\n"
    "Source: original summary table drawn from Barron's Premium 2027, Chapter 7, and 5 Steps 2024, Chapter 16."
)
STIM_C = {
    "kind": "table",
    "text": TABLE_C,
    "source_note": "Original summary table written for this question from the course books; no quotation. Barron's Premium 2027, Chapter 7; 5 Steps 2024, Chapter 16.",
}
SRC_C = "original; stimulus as noted in stimulus.source_note"
GC = G("barrons", "steps16", "princeton")

ITEMS.append(mcq(1579, "practice", 4, "B", ["5.A", "2.A"], ["PCE", "SOC"],
    "comparison", GC, STIM_C, "reconstruction-plans", SRC_C,
    "The three plans differed most fundamentally over which question?",
    [opt("A", "Whether the Southern states should be allowed to keep their old names.",
         "The table says nothing about state names; the fight was over power and rights."),
     opt("B", "Who would control Reconstruction, and who would count as a citizen and voter."),
     opt("C", "Whether the Union should keep a standing army in peacetime.",
         "Background: the army question was minor; the table shows the army used only under the Congressional plan."),
     opt("D", "Whether the war had been fought over tariffs or over slavery.",
         "Background: the table is about rebuilding after the war, not about why the war began.")],
    {"A": "The table's rows are about leadership, voting, and terms of return, not about names.",
     "B": "Lincoln and Johnson put the president in charge with white voters; Congress put itself in charge with Black men voting.",
     "C": "Background: federal troops appear only in the Congressional column, as a tool, not as the question itself.",
     "D": "Background: the plans all assume the war is over; they argue about what comes next, not about its cause.",
     "general": "1. Read the leadership row: two plans are run by the president, one by Congress.\n2. Read the voting row: two plans rest on white voters, one gives Black men the vote.\n3. Those two rows together are the real argument: who decides, and who counts.\n4. The terms of return and the troops follow from those two answers.\nRemember: compare plans by asking who holds power and who gets a voice, not by their dates."},
    topics=["5.12", "5.10"]))

ITEMS.append(mcq(1580, "practice", 3, "C", ["5.A", "1.A"], ["PCE", "NAT"],
    "comparison", GC, STIM_C, "reconstruction-plans", SRC_C,
    "Johnson's plan was closer to Lincoln's plan than to Congress's plan in which way?",
    [opt("A", "Both Johnson's and Lincoln's plans divided the South into military districts run by federal generals.",
         "The table gives military districts only to the Congressional plan."),
     opt("B", "Both Johnson's and Lincoln's plans gave Black men the vote.",
         "The table gives Black men the vote only under the Congressional plan."),
     opt("C", "Both left Reconstruction in the president's hands and asked little of the South."),
     opt("D", "Both required the Southern states to ratify the Fourteenth Amendment.",
         "The table requires the Fourteenth Amendment only under the Congressional plan.")],
    {"A": "The table puts military districts in the Congressional column alone.",
     "B": "The table gives Black men the vote only under the Congressional plan.",
     "C": "Both presidential plans are led by the president, rest on white voters, and use no federal muscle beyond the army in the field.",
     "D": "The table asks the Fourteenth Amendment only of states under the Congressional plan.",
     "general": "1. Check the leadership row: Lincoln's and Johnson's plans are both run by the president.\n2. Check the voting row: both rest on white men taking a loyalty oath.\n3. Check the muscle row: neither uses federal generals to govern the South.\n4. On all three rows the two presidential plans stand together against the Congressional plan.\nRemember: two plans are close when they agree on who leads, who votes, and how much force backs it."},
    topics=["5.12", "5.10"]))

ITEMS.append(mcq(1581, "practice", 4, "A", ["5.A", "3.A"], ["PCE", "SOC"],
    "comparison", GC, STIM_C, "reconstruction-plans", SRC_C,
    "Congressional Reconstruction differed from both presidential plans most importantly in its use of federal power.",
    [opt("A", "It used military districts and constitutional amendments to remake Southern politics and protect Black rights."),
     opt("B", "It pardoned every former Confederate and restored them all to office at once.",
         "Background: the Congressional plan barred leading former Confederates from office, the opposite of a general pardon."),
     opt("C", "It let each Southern state write its own terms of return without any conditions.",
         "The table shows Congress setting the terms: new constitutions, Black suffrage, and the Fourteenth Amendment."),
     opt("D", "It ended Reconstruction by withdrawing all federal troops from the South.",
         "Background: the troop withdrawal came with the Compromise of 1877, ten years after the Congressional plan.")],
    {"A": "The table shows military districts, Black suffrage, and the Fourteenth Amendment together, a federal remaking of Southern politics.",
     "B": "Background: the table bars leading former Confederates from office under the Congressional plan.",
     "C": "The table lists Congress's conditions plainly: new constitutions, Black men voting, and the Fourteenth Amendment.",
     "D": "Background: the withdrawal of troops ended Reconstruction in 1877; the Congressional plan of 1867 brought troops in.",
     "general": "1. Compare the muscle row: only the Congressional plan divides the South into military districts.\n2. Compare the voting row: only the Congressional plan gives Black men the vote.\n3. Compare the terms row: only the Congressional plan demands the Fourteenth Amendment.\n4. Together those three rows are a federal rebuilding of Southern politics, not a pardon.\nRemember: a plan's use of power shows in its enforcement, its voters, and its conditions together."},
    topics=["5.12", "5.10"]))

with open("/tmp/build_512_part1.json", "w") as f:
    json.dump([q["id"] for q in ITEMS], f)
print("part1 items:", len(ITEMS))

# ---------------------------------------------------------------- Set D
# The three Reconstruction amendments: verbatim Section 1 texts.
TEXT_D = (
    "Thirteenth Amendment, Section 1 (ratified 1865):\n"
    "\u201cNeither slavery nor involuntary servitude, except as a punishment for crime whereof the party shall have been duly convicted, shall exist within the United States, or any place subject to their jurisdiction.\u201d\n\n"
    "Fourteenth Amendment, Section 1 (ratified 1868):\n"
    "\u201cAll persons born or naturalized in the United States, and subject to the jurisdiction thereof, are citizens of the United States and of the State wherein they reside. No State shall make or enforce any law which shall abridge the privileges or immunities of citizens of the United States; nor shall any State deprive any person of life, liberty, or property, without due process of law; nor deny to any person within its jurisdiction the equal protection of the laws.\u201d\n\n"
    "Fifteenth Amendment, Section 1 (ratified 1870):\n"
    "\u201cThe right of citizens of the United States to vote shall not be denied or abridged by the United States or by any State on account of race, color, or previous condition of servitude.\u201d"
)
STIM_D = {
    "kind": "text",
    "text": TEXT_D,
    "source_note": "Section 1 of each amendment, quoted verbatim from the United States Constitution (Constitution Annotated, Library of Congress, constitution.congress.gov). Public domain.",
}
SRC_D = "original; stimulus as noted in stimulus.source_note"
GD = G("barrons", "steps16", "princeton",
       primary=["United States Constitution, Amendments XIII, XIV, XV, Section 1"])

ITEMS.append(mcq(1582, "test", 2, "D", ["5.A", "1.A"], ["PCE", "SOC"],
    "comparison", GD, STIM_D, "three-amendments", SRC_D,
    "The Thirteenth Amendment differs from the Fourteenth Amendment in that the Thirteenth Amendment does which of the following?",
    [opt("A", "Defines who is a citizen of the United States.",
         "The Fourteenth Amendment's first sentence defines citizenship, not the Thirteenth."),
     opt("B", "Protects the right to vote against denial on account of race.",
         "The Fifteenth Amendment protects voting; the Thirteenth ends slavery."),
     opt("C", "Guarantees the equal protection of the laws.",
         "The equal protection clause is the last clause of the Fourteenth Amendment, not the Thirteenth."),
     opt("D", "Ends slavery itself, rather than defining the rights of free people.")],
    {"A": "The citizenship sentence opens the Fourteenth Amendment, not the Thirteenth.",
     "B": "The voting clause belongs to the Fifteenth Amendment.",
     "C": "Equal protection is the closing clause of the Fourteenth Amendment.",
     "D": "The Thirteenth says slavery shall not exist anywhere under United States jurisdiction, while the Fourteenth builds rights for people now free.",
     "general": "1. Read the Thirteenth first: it bans slavery and involuntary servitude everywhere in the country.\n2. Read the Fourteenth: it starts by saying who is a citizen, then lists rights.\n3. The Thirteenth removes a status; the Fourteenth defines what follows from being free.\n4. That is the difference: one ends slavery, the other builds citizenship on top of freedom.\nRemember: read each amendment for the job it does, not for the year it passed."},
    topics=["5.12", "5.10"]))

ITEMS.append(mcq(1583, "practice", 3, "B", ["5.A", "6.A"], ["PCE", "ARC"],
    "comparison", GD, STIM_D, "three-amendments", SRC_D,
    "Taken together, the three amendments in the stimulus show which pattern?",
    [opt("A", "Each amendment took rights away from freedpeople in turn.",
         "Each amendment adds a right: freedom, then citizenship, then voting."),
     opt("B", "Freedom widened in steps: slavery ended, then citizenship, then voting rights."),
     opt("C", "Each amendment applied only to the Southern states.",
         "The Thirteenth reaches the whole country, and the Fourteenth and Fifteenth bind every state."),
     opt("D", "Each amendment was written to protect the rights of former Confederates.",
         "The amendments protect freedpeople and all citizens, not former Confederates.")],
    {"A": "Read the three in order: each one adds something, and none takes a right away.",
     "B": "The Thirteenth ends slavery, the Fourteenth makes freedpeople citizens, and the Fifteenth guards their vote.",
     "C": "The Thirteenth says slavery shall not exist within the United States, not only in the South.",
     "D": "The texts speak of citizens and persons generally; they grant nothing to former Confederates.",
     "general": "1. Line the three up by date: 1865, 1868, 1870.\n2. Ask what each adds: the Thirteenth ends slavery, the Fourteenth adds citizenship, the Fifteenth adds the vote.\n3. Each step assumes the last one and builds on it.\n4. The pattern is widening freedom, one layer at a time.\nRemember: a sequence of amendments is a staircase, so check what each new step adds."},
    topics=["5.12", "5.10"]))

ITEMS.append(mcq(1584, "practice", 4, "C", ["5.B", "3.B"], ["PCE", "SOC"],
    "comparison", GD, STIM_D, "three-amendments", SRC_D,
    "The Fifteenth Amendment's wording left an opening that Southern states later used to keep Black men from voting. Which feature of the wording created that opening?",
    [opt("A", "It gave Congress no power to enforce the amendment.",
         "Background: Section 2 of each amendment gives Congress power to enforce it by appropriate legislation."),
     opt("B", "It limited voting rights to people born in the United States, leaving immigrants without protection.",
         "The amendment says nothing about birthplace; that condition comes from the Fourteenth Amendment's citizenship clause."),
     opt("C", "It barred denial of the vote only on account of race, color, or previous servitude."),
     opt("D", "It applied only to federal elections, not to state elections.",
         "The amendment binds the United States and every state alike.")],
    {"A": "Background: Section 2 of the amendment gives Congress enforcement power; the gap lies in Section 1.",
     "B": "The Fifteenth Amendment never mentions birthplace; the opening is in the list of forbidden reasons.",
     "C": "Because only race, color, and previous servitude are named, states could demand poll taxes and literacy tests and claim the reason was not race.",
     "D": "The text says the right shall not be denied by the United States or by any State, so it covers state elections too.",
     "general": "1. Read the Fifteenth Amendment closely: it names three forbidden reasons for denying the vote.\n2. Notice what it does not name: taxes on voting, reading tests, or property rules.\n3. Background: after Reconstruction, Southern states used poll taxes and literacy tests that fell hardest on Black voters.\n4. The gap is in the list itself: anything not listed could be used as a barrier.\nRemember: a ban that names only some reasons leaves every unlisted reason open."},
    topics=["5.12", "5.11"]))

# ---------------------------------------------------------------- Set E
# Emancipation in stages: painting + Proclamation + Thirteenth Amendment.
TEXT_E = (
    "Source 1: The painting shows President Lincoln reading the Emancipation Proclamation to his cabinet in 1862. It was painted by Francis Bicknell Carpenter in 1864.\n\n"
    "Source 2: The Emancipation Proclamation, January 1, 1863:\n"
    "\u201cAnd by virtue of the power, and for the purpose aforesaid, I do order and declare that all persons held as slaves within said designated States, and parts of States, are, and henceforward shall be free; and that the Executive government of the United States, including the military and naval authorities thereof, will recognize and maintain the freedom of said persons.\u201d\n\n"
    "Source 3: Thirteenth Amendment, Section 1 (ratified 1865):\n"
    "\u201cNeither slavery nor involuntary servitude, except as a punishment for crime whereof the party shall have been duly convicted, shall exist within the United States, or any place subject to their jurisdiction.\u201d"
)
STIM_E = {
    "kind": "mixed",
    "text": TEXT_E,
    "source_note": "Painting: Francis Bicknell Carpenter, First Reading of the Emancipation Proclamation of President Lincoln, 1864, U.S. Capitol collection (public domain). Proclamation: final Emancipation Proclamation, January 1, 1863, quoted verbatim (National Archives transcription). Amendment: U.S. Constitution, Amendment XIII, Section 1 (Constitution Annotated, Library of Congress).",
}
FIG_E = lambda n: [fig(n, "u5/pr25e-test2-q38.png",
    "https://upload.wikimedia.org/wikipedia/commons/2/2b/First_Reading_of_the_Emancipation_Proclamation_of_President_Lincoln_by_Francis_Bicknell_Carpenter.png",
    "Public domain",
    "Lincoln reading the Emancipation Proclamation to his cabinet, 1862",
    "A painting of Abraham Lincoln seated at a table reading a paper to seven men of his cabinet gathered around him")]
SRC_E = "original; stimulus as noted in stimulus.source_note"
GE = G("barrons", "steps15", "steps16", "princeton",
       primary=["Emancipation Proclamation, January 1, 1863",
                "United States Constitution, Amendment XIII, Section 1"])

ITEMS.append(mcq(1585, "practice", 2, "A", ["5.A", "1.A"], ["PCE", "SOC"],
    "comparison", GE, STIM_E, "emancipation-two-steps", SRC_E,
    "Compared with the Emancipation Proclamation, the Thirteenth Amendment did which of the following?",
    [opt("A", "Made emancipation permanent and nationwide, including places the Proclamation had left out."),
     opt("B", "Freed enslaved people only in the states still in rebellion.",
         "That limit belongs to the Proclamation, which named only designated states in rebellion."),
     opt("C", "Rested on the president's war powers as commander in chief.",
         "Background: the Proclamation rested on war powers; the amendment is part of the Constitution itself."),
     opt("D", "Could be undone by the next president with a single order.",
         "Background: an amendment can only be undone by another amendment, not by a presidential order.")],
    {"A": "The Proclamation freed people in designated states in rebellion; the amendment bans slavery everywhere in the country, for good.",
     "B": "The Proclamation's limit was the states in rebellion; the amendment has no such limit.",
     "C": "Background: war powers belong to the Proclamation; the amendment draws its force from the Constitution.",
     "D": "Background: a constitutional amendment outlasts any president, which is why it was needed after the Proclamation.",
     "general": "1. Read the Proclamation: it frees people in said designated States, the ones in rebellion.\n2. Read the amendment: it says slavery shall not exist within the United States, anywhere.\n3. A proclamation is a president's order; an amendment is written into the Constitution.\n4. So the amendment took a wartime act and made it permanent and nationwide.\nRemember: compare a wartime order and an amendment by asking how far each reaches and how long each lasts."},
    figures=FIG_E(1585), topics=["5.12", "5.9"]))

ITEMS.append(mcq(1586, "practice", 3, "C", ["1.A", "5.A"], ["PCE", "WOR"],
    "comparison", GE, STIM_E, "emancipation-two-steps", SRC_E,
    "The painting in Source 1 best supports which conclusion about the Emancipation Proclamation?",
    [opt("A", "Lincoln wrote the Proclamation alone, without consulting anyone.",
         "The painting shows Lincoln reading it to his cabinet, a room full of advisers."),
     opt("B", "The Proclamation was issued the day Lincoln was inaugurated.",
         "Background: the Proclamation came in January 1863, nearly two years after the inauguration of March 1861."),
     opt("C", "Emancipation was a deliberate presidential war measure, weighed with the cabinet first."),
     opt("D", "The cabinet voted the Proclamation down and Lincoln issued it anyway.",
         "Background: the painting shows a reading to the cabinet, not a vote, and the Proclamation was issued.")],
    {"A": "The painting shows seven cabinet members gathered around the table, listening as Lincoln reads.",
     "B": "Background: the Proclamation is dated January 1, 1863; Lincoln took office in March 1861.",
     "C": "Lincoln reads the draft aloud to his advisers in 1862, months before it took effect, which is how a major war measure is prepared.",
     "D": "Background: the image shows a reading, not a vote, and nothing in it shows the cabinet rejecting the plan.",
     "general": "1. Look at the scene: Lincoln sits at a table reading a paper, and his cabinet listens.\n2. The painting is dated 1864 and shows a meeting in 1862, months before the Proclamation took effect.\n3. A president reading a draft to his advisers is deliberating, not acting on impulse.\n4. So the painting shows emancipation as a considered war measure, not a sudden stroke.\nRemember: a scene of deliberation is evidence about how a decision was made."},
    figures=FIG_E(1586), topics=["5.12", "5.9"]))

ITEMS.append(mcq(1587, "test", 4, "B", ["5.B", "6.A"], ["PCE", "ARC"],
    "comparison", GE, STIM_E, "emancipation-two-steps", SRC_E,
    "A historian would use Sources 2 and 3 together to argue which of the following about how freedom came?",
    [opt("A", "Freedom came in a single act that settled the whole question at once, with nothing left to do.",
         "The two sources are dated two years apart, 1863 and 1865, and they do different jobs."),
     opt("B", "Freedom came in stages: a wartime act first, then an amendment to make it permanent."),
     opt("C", "Freedom came from the courts, which struck slavery down in both cases.",
         "Background: neither source is a court ruling; one is a presidential proclamation and the other is an amendment."),
     opt("D", "Freedom came only after the Southern states voluntarily gave up slavery.",
         "Background: the Proclamation was imposed on states in rebellion, and the amendment bound the whole country.")],
    {"A": "The Proclamation is dated 1863 and the amendment 1865; a single act would need only one date.",
     "B": "The Proclamation freed people in rebel states by war power, and the amendment then banned slavery everywhere, for good.",
     "C": "Background: the sources are a proclamation and an amendment, and no court appears in either one.",
     "D": "Background: the Proclamation was a war measure against states in rebellion, not a voluntary Southern gift.",
     "general": "1. Date the two sources: the Proclamation in 1863, the amendment in 1865.\n2. Ask what each one does: the Proclamation frees people in designated states; the amendment bans slavery everywhere.\n3. Ask why both were needed: a president's order could be challenged or undone, but an amendment stands.\n4. Together they show freedom arriving in steps, each step fixing the weakness of the last.\nRemember: when two sources do the same job in different years, ask what the second one adds."},
    figures=FIG_E(1587), topics=["5.12", "5.9"]))

# ---------------------------------------------------------------- Set F
# Lincoln vs Davis, 1861: paired passages.
TEXT_F = (
    "Source 1: Abraham Lincoln, First Inaugural Address, March 4, 1861:\n"
    "\u201cI have no purpose, directly or indirectly, to interfere with the institution of slavery in the States where it exists. I believe I have no lawful right to do so, and I have no inclination to do so.\u201d\n\n"
    "Source 2: Jefferson Davis, Farewell Address to the United States Senate, January 21, 1861:\n"
    "\u201c... I have for many years advocated, as an essential attribute of State sovereignty, the right of a State to secede from the Union. Therefore, if I had not believed there was justifiable cause; if I had thought that Mississippi was acting without sufficient provocation, or without an existing necessity, I should still, under my theory of the Government, because of my allegiance to the State of which I am a citizen, have been bound by her action. I, however, may be permitted to say that I do think she has justifiable cause, and I approve of her act.\u201d"
)
STIM_F = {
    "kind": "text",
    "text": TEXT_F,
    "source_note": "Source 1: Abraham Lincoln, First Inaugural Address, March 4, 1861, quoted verbatim (verified against Barron's Premium 2027, Chapter 7, and the Collected Works). Source 2: Jefferson Davis, Farewell Address to the Senate, January 21, 1861, quoted verbatim from the Papers of Jefferson Davis, Rice University (jeffersondavis.rice.edu). The leading ellipsis marks dropped opening words. Both sources are public domain.",
}
SRC_F = "original; stimulus as noted in stimulus.source_note"
GF = G("barrons", "steps14", "steps15", "princeton",
       primary=["Abraham Lincoln, First Inaugural Address, March 4, 1861",
                "Jefferson Davis, Farewell Address to the Senate, January 21, 1861"])

ITEMS.append(mcq(1588, "practice", 3, "D", ["5.A", "1.A"], ["PCE", "NAT"],
    "comparison", GF, STIM_F, "lincoln-davis-1861", SRC_F,
    "The two passages differ most importantly in what each man claims about the Union.",
    [opt("A", "Lincoln says the South may leave, while Davis says it must stay.",
         "The passages say the reverse: Lincoln will not interfere with slavery where it exists, and Davis defends leaving."),
     opt("B", "Lincoln says slavery should be abolished at once, while Davis says it should spread into the territories.",
         "Lincoln says he has no purpose to interfere with slavery where it exists."),
     opt("C", "Both men agree that states may leave the Union whenever they wish.",
         "Lincoln never grants a right to secede; his address defends the Union."),
     opt("D", "Lincoln claims no right to touch slavery where it exists, while Davis claims a state's right to leave.")],
    {"A": "Lincoln's passage promises not to touch slavery; Davis's passage defends secession, the opposite pairing.",
     "B": "Lincoln says plainly that he has no purpose to interfere with slavery where it exists.",
     "C": "Davis claims a right to secede; Lincoln's whole address is a plea to keep the Union whole.",
     "D": "Lincoln limits his own power over slavery, and Davis asserts the states' power to leave.",
     "general": "1. Take Lincoln's claim first: he says he has no lawful right to interfere with slavery where it exists.\n2. Take Davis's claim: a state may secede because states are sovereign.\n3. One man shrinks federal power over slavery; the other grows state power to leave.\n4. The two claims pull in opposite directions, and that gap is the split of 1861.\nRemember: compare claims by asking what power each speaker asserts and what power each gives up."},
    topics=["5.12", "5.7"]))

ITEMS.append(mcq(1589, "practice", 4, "A", ["5.B", "2.A"], ["PCE", "NAT"],
    "comparison", GF, STIM_F, "lincoln-davis-1861", SRC_F,
    "Despite their differences, the two passages have which of the following in common?",
    [opt("A", "Both men appeal to the Constitution to justify their side's position."),
     opt("B", "Both men call for the immediate abolition of slavery.",
         "Lincoln promises not to interfere with slavery where it exists, and Davis defends Mississippi's secession."),
     opt("C", "Both men agree that the Union should be dissolved peacefully.",
         "Lincoln's address aims to preserve the Union, not dissolve it."),
     opt("D", "Both men speak as leaders of governments already at war.",
         "Background: both spoke in early 1861, before the firing on Fort Sumter in April.")],
    {"A": "Lincoln argues from what he has no lawful right to do, and Davis argues from state sovereignty under his theory of the Government.",
     "B": "Neither passage calls for abolition; Lincoln pledges the opposite for slavery where it exists.",
     "C": "Lincoln's address is a defense of the Union, while Davis announces his state's separation from it.",
     "D": "Background: Davis spoke in January 1861 and Lincoln in March, and the war began in April 1861.",
     "general": "1. Listen for the language of law: Lincoln speaks of lawful right, Davis of his theory of the Government.\n2. Each man frames his side as the lawful one, not as a matter of force.\n3. Their facts differ, but their method matches: both argue from the Constitution.\n4. That shared method is why the crisis was a constitutional argument before it became a war.\nRemember: opponents can share a method while reaching opposite conclusions, so watch how each side argues."},
    topics=["5.12", "5.7"]))

ITEMS.append(mcq(1590, "practice", 4, "C", ["5.B", "3.A"], ["PCE", "WOR"],
    "comparison", GF, STIM_F, "lincoln-davis-1861", SRC_F,
    "Lincoln's claim in Source 1 and his Emancipation Proclamation of 1863 together show which change in the Union's war aims?",
    [opt("A", "The Union began the war to end slavery and later gave up that goal.",
         "Background: Lincoln began by promising not to touch slavery where it existed; emancipation came later."),
     opt("B", "The Union began the war to conquer the South and later settled for a truce instead of victory.",
         "Background: the Union fought to preserve itself, and emancipation strengthened that fight rather than replacing it."),
     opt("C", "The Union began fighting to preserve itself alone, and later fought to preserve it by ending slavery."),
     opt("D", "The Union never changed its war aims at any point in the war.",
         "The 1861 pledge and the 1863 proclamation state different aims, two years apart.")],
    {"A": "Background: the 1861 passage pledges not to interfere with slavery; ending slavery came later, not first.",
     "B": "Background: the Union never settled for a truce; it fought until the Confederacy surrendered in 1865.",
     "C": "In 1861 Lincoln promises to leave slavery alone; by 1863 he frees enslaved people in rebel states as a war measure.",
     "D": "The two documents, two years apart, show the aim widening from union alone to union through emancipation.",
     "general": "1. Fix the 1861 aim: Lincoln promises not to interfere with slavery where it exists.\n2. Fix the 1863 aim: the Proclamation frees enslaved people in the states in rebellion.\n3. Background: the Proclamation was a war measure, meant to weaken the Confederacy and strengthen the Union cause.\n4. The war aim did not flip; it widened, from saving the Union alone to saving it by ending slavery.\nRemember: a war aim can grow without changing its core, so track what is added."},
    topics=["5.12", "5.9"]))

print("part2 items:", len(ITEMS))

# ---------------------------------------------------------------- Set G
# The United States in 1844 vs 1877: Gast painting + table.
TABLE_G = (
    "The painting is John Gast's American Progress (1872). A woman in white leads settlers, railroads, and telegraph wire westward, while Native American families and buffalo herds move away ahead of her. The table below gives the United States at the two ends of Period 5:\n\n"
    "|  | 1844 | 1877 |\n"
    "|---|---|---|\n"
    "| States in the Union | 26 | 38 |\n"
    "| Slavery | Legal in 15 states, with nearly 3 million people enslaved | Abolished by the Thirteenth Amendment (1865) |\n"
    "| Crossing the continent | No railroad or telegraph spanned the continent | A transcontinental railroad had run since 1869, and telegraph wires crossed the country |\n"
    "| The West | Mostly Native American homelands and Mexican territory | Settled by miners, farmers, and railroads, with Native peoples pushed onto reservations |\n\n"
    "Source: figures from the United States census and the course books; the painting is John Gast, American Progress, 1872 (public domain)."
)
STIM_G = {
    "kind": "mixed",
    "text": TABLE_G,
    "source_note": "Painting: John Gast, American Progress, 1872, Wikimedia Commons (public domain). Table: original summary from census figures and the course books (Barron's Premium 2027, Chapter 7; 5 Steps 2024, Chapters 14-16).",
}
FIG_G = lambda n: [fig(n, "u5/original-ctx-u5-02.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/f/fd/American_Progress_%28John_Gast_painting%29.jpg",
    "Public domain",
    "American Progress, John Gast, 1872",
    "A painting of a woman in white floating westward leading settlers, a covered wagon, trains, and telegraph wire, while Native American families and buffalo herds flee ahead of her")]
SRC_G = "original; stimulus as noted in stimulus.source_note"
GG = G("barrons", "steps14", "steps16", "princeton")

ITEMS.append(mcq(1591, "practice", 3, "B", ["6.A", "5.A"], ["WXT", "GEO"],
    "continuity-change", GG, STIM_G, "america-1844-1877", SRC_G,
    "The painting and the table together best support which conclusion about the United States between 1844 and 1877?",
    [opt("A", "The country stayed the same size and kept slavery through the whole period.",
         "The table shows 26 states becoming 38, and slavery abolished in 1865."),
     opt("B", "Expansion, railroads, and emancipation together remade the nation in one generation."),
     opt("C", "The West remained Native American homelands, untouched by settlement.",
         "The table and the painting both show settlers, railroads, and Native peoples pushed aside."),
     opt("D", "The telegraph was the only important change of the period.",
         "The table lists new states, the end of slavery, and the railroad alongside the telegraph.")],
    {"A": "The table shows twelve new states and slavery abolished, the opposite of staying the same.",
     "B": "The painting shows the push west, and the table adds twelve states, a transcontinental railroad, and the end of slavery.",
     "C": "The painting shows Native families fleeing ahead of the settlers, and the table says they were pushed onto reservations.",
     "D": "The table names the railroad, new states, and emancipation as well as the telegraph.",
     "general": "1. Read the painting as movement: settlers, trains, and wires travel west together.\n2. Read the table: 26 states become 38, and the continent is spanned by rail and telegraph.\n3. Add the middle row: slavery, legal in 1844, is abolished by 1865.\n4. Three great changes in one generation: a bigger country, a connected country, and a country without slavery.\nRemember: a before-and-after table works when you read every row, not just the first one."},
    figures=FIG_G(1591), topics=["5.12", "5.2"]))

ITEMS.append(mcq(1592, "test", 4, "D", ["1.A", "5.B"], ["MIG", "SOC"],
    "continuity-change", GG, STIM_G, "america-1844-1877", SRC_G,
    "The painting celebrates westward expansion, but a historian comparing 1844 with 1877 would note which cost of that expansion shown in the painting itself?",
    [opt("A", "The railroad never reached the Pacific coast.",
         "Background: the transcontinental railroad was completed in 1869, and the table says so."),
     opt("B", "No new states joined the Union after 1844, and the map of the country stayed the same.",
         "The table shows 26 states in 1844 and 38 in 1877."),
     opt("C", "Slavery spread into every new Western state.",
         "Background: slavery was abolished in 1865, and the table says so."),
     opt("D", "Native peoples were displaced and the buffalo herds driven off, as the painting shows.")],
    {"A": "Background: the railroad reached the Pacific in 1869, and the painting shows trains crossing the plains.",
     "B": "The table counts twelve new states between 1844 and 1877.",
     "C": "Background: the Thirteenth Amendment ended slavery in 1865, before the painting was made.",
     "D": "On the left of the painting, Native families and buffalo herds move away ahead of the settlers and the trains.",
     "general": "1. Look at the left side of the painting, not only at the woman in white.\n2. Native families on horseback and on foot move away, and buffalo herds run ahead of them.\n3. The table confirms it: by 1877 Native peoples had been pushed onto reservations.\n4. The painting celebrates the advance and shows its cost in the same frame.\nRemember: a painting that celebrates something can still show who paid for it, so look at the edges."},
    figures=FIG_G(1592), topics=["5.12", "5.2"]))

ITEMS.append(mcq(1593, "practice", 4, "A", ["3.A", "5.A"], ["PCE", "SOC"],
    "continuity-change", GG, STIM_G, "america-1844-1877", SRC_G,
    "Which change between 1844 and 1877 was most directly caused by the Civil War?",
    [opt("A", "The end of slavery, through the Thirteenth Amendment."),
     opt("B", "The admission of twelve new states to the Union.",
         "Background: most new states came from settlement and the Mexican Cession, not from the war itself."),
     opt("C", "The building of the transcontinental railroad.",
         "Background: the railroad was planned before the war and built after it, but the war did not cause it."),
     opt("D", "The spread of the telegraph across the country.",
         "Background: the telegraph crossed the country before the war, with the first line in 1844.")],
    {"A": "The war destroyed slavery, and the Thirteenth Amendment wrote that destruction into the Constitution in 1865.",
     "B": "Background: new states came from westward settlement and the lands won from Mexico, a longer process than the war.",
     "C": "Background: the railroad was chartered in 1862 but built by companies after the war; the war cleared the politics, it did not lay the track.",
     "D": "Background: the first telegraph line ran in 1844, before the war, and the network grew with settlement.",
     "general": "1. Ask of each change whether the war itself produced it.\n2. New states, railroads, and telegraphs all grew from settlement and technology across the whole period.\n3. Slavery is different: it stood in 1861, and the war broke it.\n4. The Thirteenth Amendment of 1865 made the war's result permanent.\nRemember: a change caused by the war must need the war to happen, not merely happen after it."},
    figures=FIG_G(1593), topics=["5.12", "5.10"]))

# ---------------------------------------------------------------- Set H
# Promise vs reality: Fifteenth Amendment print (1870) + Nast cartoon (1874).
TEXT_H = (
    "Source 1: The Fifteenth Amendment. Celebrated May 19th, 1870, a lithograph after James C. Beard. The center shows a parade celebrating the amendment. Around the border are small scenes: Black men voting, a classroom, a wedding, Black legislators, and portraits of President Grant, Vice President Colfax, and Abraham Lincoln.\n\n"
    "Source 2: Thomas Nast, The Union as it was. The Lost Cause, worse than slavery, Harper's Weekly, October 24, 1874. A White League man on the left and a hooded Ku Klux Klan member on the right join hands over a skull and crossbones, above a Black family crouching in fear. Behind them are a lynched man and a burning schoolhouse."
)
STIM_H = {
    "kind": "mixed",
    "text": TEXT_H,
    "source_note": "Source 1: The Fifteenth Amendment. Celebrated May 19th, 1870, lithograph after James C. Beard (Library of Congress, LCCN2003690776; public domain). Source 2: Thomas Nast, Harper's Weekly, October 24, 1874 (Library of Congress, LCCN2001696840; public domain). Both images viewed before writing.",
}
FIG_H = lambda n: [
    fig(n, "u5/5s24-ch16-mcq-05.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/0/0d/The_Fifteenth_Amendment._Celebrated_May_19th%2C_1870_-_from_an_original_design_by_James_C._Beard._LCCN2003690776.jpg",
        "Public domain",
        "The Fifteenth Amendment, celebrated May 19, 1870",
        "A colorful 1870 lithograph with a central parade celebrating the Fifteenth Amendment, surrounded by small scenes of Black men voting, a classroom, a wedding, and Black legislators",
        suffix="-a"),
    fig(n, "u5/5s24-exam2-mcq-17.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/4/45/The_Union_as_it_was_The_lost_cause%2C_worse_than_slavery_-_-_Th._Nast._LCCN2001696840.jpg",
        "Public domain",
        "The Union as it was, Thomas Nast, 1874",
        "A Thomas Nast cartoon from 1874 showing a White League man and a hooded Ku Klux Klan member joining hands over a skull, above a frightened Black family with a burning schoolhouse behind them",
        suffix="-b"),
]
SRC_H = "original; stimulus as noted in stimulus.source_note"
GH = G("barrons", "steps16", "princeton")

ITEMS.append(mcq(1594, "practice", 2, "C", ["5.A", "1.A"], ["SOC", "PCE"],
    "comparison", GH, STIM_H, "promise-and-reality", SRC_H,
    "The two images together show which contrast of Reconstruction?",
    [opt("A", "The North and the South agreed on Black voting rights by 1874, ending the argument.",
         "The cartoon shows armed men terrorizing Black families, not agreement."),
     opt("B", "The Fifteenth Amendment was never ratified by any state.",
         "Background: the amendment was ratified in 1870, and the print celebrates that ratification."),
     opt("C", "The celebration of Black voting in 1870 gave way to terror against Black voters."),
     opt("D", "Black Southerners stopped voting after 1870 because they lost interest.",
         "The cartoon shows fear and violence keeping them from the polls, not lost interest.")],
    {"A": "The 1874 cartoon shows a White League man and a Klansman joining hands over a skull, the opposite of agreement.",
     "B": "Background: the amendment was ratified in 1870; the print is a celebration of that fact.",
     "C": "The 1870 print shows Black men voting and holding office, and the 1874 cartoon shows armed terror driving them from the polls.",
     "D": "The cartoon shows a crouching family, a lynched man, and a burning schoolhouse, which is fear, not lost interest.",
     "general": "1. Read the 1870 print first: parades, ballots, classrooms, and Black legislators celebrate the vote.\n2. Read the 1874 cartoon: a White League man and a Klansman join hands over a skull.\n3. Four years separate the two images, and the mood has flipped from celebration to fear.\n4. Together they show the promise of Reconstruction meeting its undoing.\nRemember: two images from different years are a before-and-after, so ask what changed between them."},
    figures=FIG_H(1594), topics=["5.12", "5.11"]))

ITEMS.append(mcq(1595, "practice", 3, "B", ["5.B", "2.A"], ["SOC", "ARC"],
    "comparison", GH, STIM_H, "promise-and-reality", SRC_H,
    "Nast's cartoon calls the Lost Cause \u201cworse than slavery.\u201d Compared with the 1870 print, the cartoon's message is which of the following?",
    [opt("A", "The Fifteenth Amendment had solved every problem facing Black Southerners.",
         "The cartoon shows terror and murder four years after the amendment, so the problems were not solved."),
     opt("B", "The rights celebrated in 1870 were being undone by violence in 1874."),
     opt("C", "Black Southerners welcomed the White League and the Ku Klux Klan.",
         "The cartoon shows a Black family crouching in fear beneath the two armed men."),
     opt("D", "The federal government had already stopped all Southern violence by 1874.",
         "Background: the cartoon was drawn because violence continued; federal troops left the South in 1877.")],
    {"A": "The cartoon's burning schoolhouse and lynched man show the amendment's promise under attack, not fulfilled.",
     "B": "The print celebrates the vote, the classroom, and the ballot box, and the cartoon shows each of them threatened by armed men.",
     "C": "The family in the cartoon crouches in fear, and the men above them carry weapons.",
     "D": "Background: violence went on until the troops withdrew in 1877; the cartoon protests that the government had not stopped it.",
     "general": "1. List what the 1870 print celebrates: voting, school, marriage, and officeholding.\n2. List what the 1874 cartoon threatens: the same family, a schoolhouse on fire, and a lynched man.\n3. Nast calls the Lost Cause worse than slavery because it used terror to take back what the law had given.\n4. The cartoon is not a new subject; it is the print's promise under attack.\nRemember: when a later image attacks an earlier one's subject, the point is the reversal."},
    figures=FIG_H(1595), topics=["5.12", "5.11"]))

# ---------------------------------------------------------------- Set I
# Period 5 vs the Revolutionary era: Declaration vs Gettysburg.
TEXT_I = (
    "Source 1: The Declaration of Independence, July 4, 1776:\n"
    "\u201c... We hold these truths to be self-evident, that all men are created equal, that they are endowed by their Creator with certain unalienable Rights, that among these are Life, Liberty and the pursuit of Happiness.\u201d\n\n"
    "Source 2: Abraham Lincoln, the Gettysburg Address, November 19, 1863:\n"
    "\u201c... Four score and seven years ago our fathers brought forth on this continent, a new nation, conceived in Liberty, and dedicated to the proposition that all men are created equal. ... we here highly resolve that these dead shall not have died in vain\u2014that this nation, under God, shall have a new birth of freedom\u2014and that government of the people, by the people, for the people, shall not perish from the earth.\u201d"
)
STIM_I = {
    "kind": "text",
    "text": TEXT_I,
    "source_note": "Source 1: The Declaration of Independence, July 4, 1776, quoted verbatim (National Archives). The leading ellipsis marks dropped opening words. Source 2: Abraham Lincoln, Gettysburg Address, November 19, 1863 (Bliss copy), quoted verbatim; ellipses mark omissions between non-adjacent passages. Both sources are public domain.",
}
SRC_I = "original; stimulus as noted in stimulus.source_note"
GI = G("barrons", "steps15", "princeton",
       primary=["The Declaration of Independence, July 4, 1776",
                "Abraham Lincoln, Gettysburg Address, November 19, 1863"])

ITEMS.append(mcq(1596, "practice", 3, "D", ["5.A", "2.A"], ["NAT", "ARC"],
    "comparison", GI, STIM_I, "two-revolutions", SRC_I,
    "Lincoln's use of the Declaration's words in 1863 shows which of the following about the Civil War?",
    [opt("A", "Lincoln believed the Declaration had been a mistake.",
         "Lincoln quotes the Declaration's central claim approvingly and builds his speech on it."),
     opt("B", "Lincoln wanted the United States to return to British rule.",
         "Background: the Gettysburg Address defends the Union, not a return to Britain."),
     opt("C", "Lincoln thought the war had nothing to do with the founding of the nation.",
         "Lincoln opens by counting back to the founding, eighty-seven years before 1863."),
     opt("D", "Lincoln tied the war to the Revolution's promise, making emancipation part of the founding.")],
    {"A": "Lincoln repeats the Declaration's words, all men are created equal, as the nation's founding proposition.",
     "B": "Background: the address defends a government of the people that shall not perish, not a return to monarchy.",
     "C": "Lincoln dates the nation from the founding, four score and seven years ago, and measures the war against it.",
     "D": "By quoting the Declaration in 1863, Lincoln claims the war is finishing the founders' work on equality.",
     "general": "1. Catch the borrowed words: all men are created equal appears in both sources.\n2. Lincoln does not quote by accident; he dates the nation from the founding and judges the war by it.\n3. In 1776 the promise left slavery in place; in 1863 Lincoln calls for a new birth of freedom.\n4. The war becomes the second founding, the moment the promise is extended.\nRemember: when a later speaker quotes a founding text, ask what new work the old words are doing."},
    topics=["5.12", "5.9"]))

ITEMS.append(mcq(1597, "practice", 4, "A", ["5.B", "6.A"], ["NAT", "SOC"],
    "continuity-change", GI, STIM_I, "two-revolutions", SRC_I,
    "Compared with the Revolutionaries of 1776, the Union in 1863 faced which difference in the fight for the idea that all men are created equal?",
    [opt("A", "The Union had to extend that idea to enslaved people the founders had left out."),
     opt("B", "The Union fought to win independence from a foreign king across the sea.",
         "Background: the Union fought to preserve itself against secession, not to leave an empire."),
     opt("C", "The Union rejected the Declaration's words entirely.",
         "Lincoln quotes the Declaration's central claim as the nation's founding proposition."),
     opt("D", "The Union fought only for territory, not for any idea about freedom or equality.",
         "The Gettysburg Address frames the war as a test of whether a nation dedicated to equality can endure.")],
    {"A": "In 1776 the promise was written while slavery stood; by 1863 the war was fought over whether that promise would finally include enslaved people.",
     "B": "Background: independence from Britain was the Revolution's fight; the Union's fight was against secession at home.",
     "C": "Lincoln builds his whole address on the Declaration's words, the opposite of rejecting them.",
     "D": "The address says the war tests whether any nation dedicated to the proposition can long endure.",
     "general": "1. Ask what the idea covered in 1776: the founders wrote equality while slavery stood.\n2. Ask what it had to cover in 1863: the war was deciding whether enslaved people would be free.\n3. Background: the Emancipation Proclamation of 1863 and the Thirteenth Amendment of 1865 extended the promise.\n4. The idea stayed the same; the people it had to include grew.\nRemember: compare two eras by asking who the shared idea left out the first time."},
    topics=["5.12", "5.9"]))

# ---------------------------------------------------------------- SAQs
def saq(num, slot, kind, skills, themes, reasoning, grounding, stimulus,
        source, parts):
    return {
        "id": f"apush-saq-{num:04d}",
        "type": "saq",
        "unit": 5,
        "topics": ["5.12"],
        "lesson": "apush-u5-l5",
        "status": "draft",
        "pool": "practice",
        "difficulty": 3,
        "skills": skills,
        "themes": themes,
        "reasoning": reasoning,
        "grounding": grounding,
        "source": source,
        "saq_slot": slot,
        "stimulus": stimulus,
        "stimulus_set": None,
        "totalPoints": 3,
        "parts": parts,
    }

def part(letter, prompt, model, criterion, not_earned):
    return {"part": letter, "points": 1, "prompt": prompt,
            "modelAnswer": model,
            "scoring": [{"points": 1, "criterion": criterion,
                         "notEarned": not_earned}]}

SAQS = []
SAQS.append(saq(166, 1, "text", ["5.A", "2.A"], ["PCE", "SOC"], "comparison",
    G("barrons", "steps14", "steps16", "princeton"),
    {"kind": "text",
     "text": "Historians often pair the Compromise of 1850 with the Compromise of 1877. Each ended a crisis that threatened to break the Union or block a presidency, and each did so by trading something one side wanted for something the other side wanted. But the two bargains pointed in opposite directions: the first kept the Union together for another decade, while the second brought Reconstruction to an end.",
     "source_note": "Original secondary-style passage written for this question; not a quotation from any historian. Drawn from Barron's Premium 2027, Chapter 7, and 5 Steps 2024, Chapters 14 and 16."},
    "original; stimulus as noted in stimulus.source_note",
    [part("a", "Identify ONE thing the Compromise of 1850 and the Compromise of 1877 had in common.",
          "Both compromises settled an urgent crisis by trading concessions between the sides. In 1850 each side gave something up to hold the Union together, and in 1877 each side gave something up to settle the disputed election. Neither bargain solved the deeper conflict underneath the crisis.",
          "Earns the point for identifying one thing the two compromises had in common, such as trading concessions, settling an immediate crisis, or postponing the deeper conflict.",
          "Naming a fact about only one compromise does not earn the point."),
     part("b", "Explain ONE way the Compromise of 1877 differed from the Compromise of 1850 in its effect on Black Americans.",
          "The Compromise of 1850 left slavery in place and postponed the question of its spread, but the Compromise of 1877 took away the federal troops that protected Black voters and officeholders in the South. Once the troops left, Redeemer governments and terror groups could strip Black Southerners of the rights the amendments had promised. The 1877 bargain did not postpone Black rights; it abandoned their protection.",
          "Earns the point for explaining one way the 1877 compromise differed in its effect on Black Americans, such as ending federal protection, enabling Redeemer rule, or exposing Black voters to violence and disenfranchisement.",
          "Saying only that the two compromises happened in different years does not earn the point."),
     part("c", "Explain ONE reason the Compromise of 1850 did not settle the sectional conflict over slavery.",
          "The Compromise of 1850 settled the fight over the Mexican Cession lands, but it left open whether slavery could spread into the territories. Within four years the Kansas-Nebraska Act reopened that very question by letting settlers decide it, and the result was Bleeding Kansas. A bargain that leaves the central question open cannot hold once that question returns.",
          "Earns the point for explaining one reason the 1850 compromise did not settle the conflict, such as leaving slavery in the territories unresolved, the Kansas-Nebraska Act, or the Fugitive Slave Act's anger in the North.",
          "Saying only that the compromise happened long ago does not earn the point.")]))
SAQS.append(saq(167, 2, "text", ["1.A", "5.A"], ["PCE", "NAT"], "comparison",
    G("barrons", "steps15", "princeton",
      primary=["Abraham Lincoln, Second Inaugural Address, March 4, 1865"]),
    {"kind": "text",
     "text": "Abraham Lincoln, Second Inaugural Address, March 4, 1865:\n"
             "\u201cOn the occasion corresponding to this four years ago all thoughts were anxiously directed to an impending civil war. All dreaded it, all sought to avert it. ... Both parties deprecated war, but one of them would make war rather than let the nation survive, and the other would accept war rather than let it perish, and the war came. ... With malice toward none, with charity for all, with firmness in the right as God gives us to see the right, let us strive on to finish the work we are in, to bind up the nation's wounds, to care for him who shall have borne the battle and for his widow and his orphan, to do all which may achieve and cherish a just and lasting peace among ourselves and with all nations.\u201d",
     "source_note": "Abraham Lincoln, Second Inaugural Address, March 4, 1865, quoted verbatim from the Avalon Project, Yale Law School (avalon.law.yale.edu/19th_century/lincoln2.asp). Ellipses mark omissions between non-adjacent passages. Public domain."},
    "original; stimulus as noted in stimulus.source_note",
    [part("a", "Identify ONE thing Lincoln says both sides agreed on in 1861.",
          "Lincoln says that four years earlier all thoughts were anxiously directed to an impending civil war, and that all dreaded it and all sought to avert it. Both sides feared the war that was coming and tried to avoid it. Neither side went into 1861 wanting the war that followed.",
          "Earns the point for identifying one thing both sides agreed on, such as dreading the war, seeking to avert it, or fearing civil war.",
          "Naming something only one side wanted does not earn the point."),
     part("b", "Explain ONE way Lincoln's account of who started the war differs from the Confederate view of the war's cause.",
          "Lincoln says one side would make war rather than let the nation survive, placing the choice for war on the side that chose secession over the Union. The Confederate view, by contrast, held that the North forced the war by refusing to respect Southern rights and the states' choice to leave. Lincoln blames the decision to break the Union, while Confederates blamed Northern coercion.",
          "Earns the point for explaining one difference between Lincoln's account and the Confederate view, such as who chose war, secession versus coercion, or the role of slavery and Southern rights.",
          "Restating Lincoln's words without comparing them to the Confederate view does not earn the point."),
     part("c", "Explain ONE way Lincoln's closing call for peace points to a different Reconstruction from the one Radical Republicans wanted.",
          "Lincoln calls for malice toward none and charity for all, which points to a lenient peace that binds up the nation's wounds and brings the South back quickly. Radical Republicans, by contrast, wanted Congress to remake the South, protect Black rights with federal power, and bar former Confederate leaders from office. Lincoln's tone promises reconciliation, while the Radical plan promised a remade South.",
          "Earns the point for explaining one way Lincoln's closing points to a different Reconstruction, such as leniency versus punishment, quick reunion versus a remade South, or charity versus federal enforcement of Black rights.",
          "Saying only that Lincoln wanted peace, without contrasting it with the Radical plan, does not earn the point.")]))

# ---------------------------------------------------------------- write
for q in ITEMS + SAQS:
    path = os.path.join(QDIR, q["id"] + ".json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(q, f, ensure_ascii=False, indent=1)
        f.write("\n")
print("wrote", len(ITEMS), "MCQ and", len(SAQS), "SAQ")
print("MCQ ids:", ITEMS[0]["id"], "to", ITEMS[-1]["id"])
