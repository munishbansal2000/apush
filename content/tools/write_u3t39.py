#!/usr/bin/env python3
"""Writer for APUSH PassMaster Topic 3.9, "The Constitution" (U3).
Writes 34 MCQ (0619-0652), 3 SAQ (0089-0091), 1 DBQ (0013), 1 LEQ (0031),
all status draft, lesson apush-u3-l4. Self-checks length/key/tone rules
before writing; run the validator after.
Grounding: Barron's 2027 Ch.5 Topic 3.9; 5 Steps 2024 Ch.11; Princeton Ch.7.
Stimuli: Constitution text (public domain), engrossed Bill of Rights p.1
and Constitution p.3 (viewed, harvested from Wikimedia Commons, public
domain), Capitol in 1800 (shared pool, viewed).
"""
import json, os, re, sys
from collections import Counter

QDIR = os.path.expanduser("~/workspace/apush/build/passmaster/questions")

BARRONS_39 = {"book": "barrons-2027", "chapter": "Chapter 5",
              "section": "Topic 3.9 The Constitution"}
BARRONS_39A = {"book": "barrons-2027", "chapter": "Chapter 5",
               "section": "Topic 3.9 The Constitution, A. The Structure of Government Under the Constitution"}
BARRONS_39F = {"book": "barrons-2027", "chapter": "Chapter 5",
               "section": "Topic 3.9 The Constitution, Federalism\u2014the National Government and the States"}
STEPS_CONV = {"book": "5steps-2024", "chapter": "Chapter 11",
              "section": "The Constitutional Convention"}
STEPS_RAT = {"book": "5steps-2024", "chapter": "Chapter 11",
             "section": "The Ratification Battle"}
STEPS_BOR = {"book": "5steps-2024", "chapter": "Chapter 11",
             "section": "The Bill of Rights"}
PRIN_NEW = {"book": "princeton-25e", "chapter": "Chapter 7",
            "section": "A New Constitution"}

def gnd(books, primary=None):
    d = {"books": books}
    if primary:
        d["primary_sources"] = primary
    return d

def fig(qid, file, caption, alt, source_url, license="Public domain"):
    return {"id": f"fig-apush-mcq-{qid}", "file": file, "caption": caption,
            "alt": alt, "license": license, "source_url": source_url}

def mcq(num, pool, difficulty, skills, themes, reasoning, sset, stimulus,
        stem, opts, key, rats, grounding, source, figures=None):
    """opts: list of (letter, text, misconception-or-None) in A-D order."""
    options = []
    for letter, text, misc in opts:
        o = {"key": letter, "text": text}
        if misc:
            o["misconception"] = misc
        options.append(o)
    q = {
        "id": f"apush-mcq-{num:04d}",
        "lesson": "apush-u3-l4",
        "type": "mcq",
        "pool": pool,
        "unit": 3,
        "topics": ["3.9"],
        "skills": skills,
        "themes": themes,
        "reasoning": reasoning,
        "difficulty": difficulty,
        "stimulus_set": sset,
        "stimulus": stimulus,
        "source": source,
        "grounding": grounding,
        "status": "draft",
        "stem": stem,
        "options": options,
        "answerKey": key,
        "rationales": rats,
    }
    if figures:
        if figures: q["figures"] = figures
    return q

def txt_stim(text, note):
    return {"kind": "text", "text": text, "source_note": note}

PREAMBLE = (
    "\u201cWe the People of the United States, in Order to form a more perfect Union, "
    "establish Justice, insure domestic Tranquility, provide for the common defence, "
    "promote the general Welfare, and secure the Blessings of Liberty to ourselves and "
    "our Posterity, do ordain and establish this Constitution for the United States "
    "of America.\u201d\n\n"
    "\u2014Preamble to the Constitution of the United States, September 17, 1787")
PREAMBLE_STIM = txt_stim(PREAMBLE, "Preamble to the Constitution of the United States, September 17, 1787. Public domain.")
PREAMBLE_GND = gnd([BARRONS_39, STEPS_CONV, PRIN_NEW],
                   ["Constitution of the United States, Preamble (September 17, 1787)"])
PREAMBLE_SRC = "original; stimulus viewed before writing \u2014 Preamble to the Constitution of the United States, September 17, 1787, public domain."

QUESTIONS = []

# ---- Set 1: preamble-1787 (0619-0621) ----
QUESTIONS.append(mcq(619, "practice", 2, ["1.A"], ["PCE"], "causation",
    "preamble-1787", PREAMBLE_STIM,
    "Which purpose listed in the Preamble best matches Congress's power to raise and support armies?",
    [("A", "establish Justice",
      "Establishing justice means fair courts and laws, not raising armies."),
     ("B", "insure domestic Tranquility",
      "Domestic tranquility is peace at home, not defence against outside attack."),
     ("C", "provide for the common defence", None),
     ("D", "secure the Blessings of Liberty to ourselves and our Posterity",
      "Securing liberty is a broad aim, not the power to raise armies.")],
    "C",
    {"C": "The Preamble lists \u201cprovide for the common defence\u201d as a purpose, and raising armies is how a government defends the country.",
     "A": "Establishing justice is about courts and fair laws, not about armies.",
     "B": "Background: domestic tranquility means peace inside the country, and it points to order at home rather than defence.",
     "D": "Securing liberty is the Constitution\u2019s broad aim, not the specific power to raise armies.",
     "general": "1. The Preamble lists six purposes for the Constitution.\n2. Raising and supporting armies is an act of defence against outside threats.\n3. Of the six purposes, \u201cprovide for the common defence\u201d is the one about defence.\n4. The other purposes cover justice, peace at home, welfare, and liberty, not armies at all.\nRemember: match the power to the purpose that names the same job."},
    PREAMBLE_GND, PREAMBLE_SRC))

QUESTIONS.append(mcq(620, "practice", 4, ["3.A"], ["PCE", "NAT"], "continuity-change",
    "preamble-1787", PREAMBLE_STIM,
    "The Preamble says the Constitution was ordained \u201cto form a more perfect Union.\u201d What does that phrase most directly imply about the government it replaced?",
    [("A", "The Articles of Confederation had given Congress too much power over the states.",
      "The complaint against the Articles was weakness, not too much power."),
     ("B", "The Union under the Articles of Confederation was loose and too weak, and it needed strengthening.", None),
     ("C", "The states had asked to give up their governments and be absorbed into one national government.",
      "The states kept their governments; the Constitution divided power between two levels."),
     ("D", "The Constitution kept the Articles of Confederation unchanged.",
      "A \u201cmore perfect Union\u201d meant replacing the Articles, not keeping them.")],
    "B",
    {"B": "Background: \u201cmore perfect\u201d means the old Union was imperfect, and the Articles had left Congress unable to tax, raise troops, or enforce its laws.",
     "A": "The Articles were faulted for a weak Congress, not a strong one.",
     "C": "The Constitution kept state governments in place under federalism.",
     "D": "The Preamble announces a new Constitution, not the old Articles kept as they were.",
     "general": "1. \u201cMore perfect\u201d compares the new Union with the one before it.\n2. Background: under the Articles, Congress could not tax, raise troops, or make states obey its laws.\n3. The framers called the old Union imperfect because it was too loose and weak to govern.\n4. So the phrase points to strengthening the Union, not to keeping it as it was.\nRemember: when a document says \u201cmore perfect,\u201d ask what was imperfect before."},
    PREAMBLE_GND, PREAMBLE_SRC))

QUESTIONS.append(mcq(621, "practice", 4, ["3.A", "4.B"], ["NAT", "PCE"], "continuity-change",
    "preamble-1787", PREAMBLE_STIM,
    "The Preamble names \u201courselves and our Posterity\u201d as the people the Constitution serves. What does that choice most directly show about how the framers saw the document?",
    [("A", "They meant it as a lasting frame of government for future generations, not a temporary bargain.", None),
     ("B", "They meant it to apply only to the generation that wrote and ratified it.",
      "\u201cPosterity\u201d means the generations to come, not only the writers."),
     ("C", "They meant future generations could set the Constitution aside whenever they wished.",
      "Naming posterity does not give later generations a free pass to ignore the document."),
     ("D", "They meant it to bind only the thirteen states that ratified it in 1787 and 1788.",
      "Posterity reaches beyond the original states to the people who would come after.")],
    "A",
    {"A": "\u201cPosterity\u201d is the generations to come, so the framers wrote for the future as well as for themselves.",
     "B": "The word \u201cPosterity\u201d points forward to later generations, not back to the writers alone.",
     "C": "The Preamble claims lasting authority, and the Constitution provides an amendment process instead of an open exit.",
     "D": "The Preamble speaks of \u201cthe People of the United States,\u201d not of thirteen states alone.",
     "general": "1. \u201cPosterity\u201d means the children and grandchildren of the people who wrote the document.\n2. A document written for posterity is meant to last past its own generation.\n3. The Preamble therefore claims the Constitution as a lasting frame, not a bargain for one moment.\n4. The amendment process in Article V is how later generations were meant to change it.\nRemember: \u201cposterity\u201d in a founding document always points forward in time."},
    PREAMBLE_GND, PREAMBLE_SRC))

# ---- Set 2: article-one-section-8 (0622-0625) ----
ART18 = (
    "\u201cThe Congress shall have Power To lay and collect Taxes, Duties, Imposts and Excises, "
    "to pay the Debts and provide for the common Defence and general Welfare of the United "
    "States; . . . To regulate Commerce with foreign Nations, and among the several States, "
    "and with the Indian Tribes; . . . To coin Money, regulate the Value thereof, and of "
    "foreign Coin, and fix the Standard of Weights and Measures; . . . To establish Post "
    "Offices and post Roads; . . . To declare War, grant Letters of Marque and Reprisal, "
    "and make Rules concerning Captures on Land and Water; . . . To make all Laws which "
    "shall be necessary and proper for carrying into Execution the foregoing Powers, and "
    "all other Powers vested by this Constitution in the Government of the United States, "
    "or in any Department or Officer thereof.\u201d\n\n"
    "\u2014Constitution of the United States, Article I, Section 8, September 17, 1787")
ART18_STIM = txt_stim(ART18, "Constitution of the United States, Article I, Section 8, September 17, 1787. Public domain.")
ART18_GND = gnd([BARRONS_39A, STEPS_CONV, PRIN_NEW],
                ["Constitution of the United States, Article I, Section 8 (September 17, 1787)"])
ART18_SRC = "original; stimulus viewed before writing \u2014 Constitution of the United States, Article I, Section 8, September 17, 1787, public domain."

QUESTIONS.append(mcq(622, "test", 3, ["1.A"], ["PCE"], "causation",
    "article-one-section-8", ART18_STIM,
    "According to the passage, which of the following is a power Congress holds?",
    [("A", "Establish public schools",
      "Public schools are not in the list of powers in Section 8."),
     ("B", "License doctors and lawyers",
      "Licensing professions is not in the list of powers in Section 8."),
     ("C", "Set the age at which citizens may vote",
      "The voting age is not in the list of powers in Section 8."),
     ("D", "Coin money", None)],
    "D",
    {"D": "The passage lists the power \u201cTo coin Money\u201d among Congress\u2019s powers.",
     "A": "Establishing schools is not among the powers listed in the passage.",
     "B": "Licensing doctors and lawyers is not among the powers listed in the passage.",
     "C": "Setting the voting age is not among the powers listed in the passage.",
     "general": "1. Section 8 lists Congress\u2019s powers one by one.\n2. Coining money appears in the list, between regulating commerce and fixing weights and measures.\n3. Public schools, licensing, and the voting age do not appear anywhere in the list.\n4. So the answer is the one power the passage itself names.\nRemember: for a listed power, the list itself is the evidence."},
    ART18_GND, ART18_SRC))

QUESTIONS.append(mcq(623, "practice", 2, ["1.A"], ["PCE"], "causation",
    "article-one-section-8", ART18_STIM,
    "The clause at the end of the passage, the \u201cnecessary and proper\u201d clause, is most often called the",
    [("A", "supremacy clause",
      "The supremacy clause is in Article VI, not at the end of Section 8."),
     ("B", "elastic clause", None),
     ("C", "commerce clause",
      "The commerce clause is the power to regulate trade, earlier in the passage."),
     ("D", "due process clause",
      "Due process appears in the Fifth Amendment, not in Section 8.")],
    "B",
    {"B": "Background: the clause stretches Congress\u2019s listed powers, so it is called the elastic clause.",
     "A": "Background: the supremacy clause, in Article VI, makes federal law supreme over state law.",
     "C": "The commerce clause is the power to regulate trade, which appears earlier in the passage.",
     "D": "Background: due process is a Fifth Amendment protection, not a clause in Section 8.",
     "general": "1. The last clause lets Congress make laws \u201cnecessary and proper\u201d to carry out its listed powers.\n2. That power stretches the list, so it bends to new needs as they arise.\n3. Background: because it stretches, the books call it the elastic clause.\n4. The other names belong to other clauses in other parts of the Constitution.\nRemember: a clause that stretches a list of powers is called elastic."},
    ART18_GND, ART18_SRC))

QUESTIONS.append(mcq(624, "practice", 4, ["3.A"], ["PCE", "WXT"], "causation",
    "article-one-section-8", ART18_STIM,
    "A member of Congress proposes a law creating a national bank, arguing it will help Congress collect taxes and borrow money. Which clause would the member most likely cite to defend the law?",
    [("A", "The necessary and proper clause", None),
     ("B", "The power to declare war",
      "A bank has nothing to do with declaring war."),
     ("C", "The power to establish post offices",
      "Post offices are a listed power, but they do not cover a bank."),
     ("D", "The power to coin money",
      "Coining money is a listed power, but a bank is not coining money.")],
    "A",
    {"A": "Background: a bank is not listed in Section 8, so its defenders cited the clause letting Congress pass laws necessary and proper to carry out its listed powers.",
     "B": "Declaring war is a listed power, but it has no link to a bank.",
     "C": "Establishing post offices is a listed power, but it does not cover a bank.",
     "D": "Coining money is a listed power, but running a bank is not coining money.",
     "general": "1. A national bank does not appear in the list of powers in Section 8.\n2. Collecting taxes and borrowing money do appear in that list.\n3. The necessary and proper clause lets Congress pass laws that carry those listed powers into effect.\n4. So a bank\u2019s defenders would cite that clause, not a power that names a bank.\nRemember: when a power is not listed, look for the clause that extends the list."},
    ART18_GND, ART18_SRC))

QUESTIONS.append(mcq(625, "practice", 4, ["3.A", "6.C"], ["PCE", "NAT"], "causation",
    "article-one-section-8", ART18_STIM,
    "Which of the following best explains why the framers listed Congress\u2019s powers in Section 8 instead of giving Congress a general power to make any law it wished?",
    [("A", "They wanted Congress to share its lawmaking power equally with the president.",
      "Lawmaking belongs to Congress under Article I, Section 1; the president does not share it."),
     ("B", "They expected the states to list their own powers in the same section.",
      "Section 8 lists only the national government\u2019s powers; the states\u2019 powers are covered elsewhere."),
     ("C", "They wanted Congress limited to the powers listed, plus what carries them out.", None),
     ("D", "They believed Congress would never need any power beyond those listed.",
      "The necessary and proper clause shows they expected new needs to arise.")],
    "C",
    {"C": "Background: a list of powers, called enumerated powers, limits Congress to what is named, and the elastic clause covers only what carries those powers out.",
     "A": "Article I, Section 1 vests all legislative power in Congress, not in the president.",
     "B": "Section 8 names the national government\u2019s powers; it says nothing about the states\u2019 powers.",
     "D": "The elastic clause at the end of the list shows the framers expected new needs.",
     "general": "1. Section 8 names Congress\u2019s powers one by one instead of granting a general lawmaking power.\n2. A list works as a limit: what is not listed is not granted.\n3. The elastic clause only reaches laws that carry the listed powers into effect.\n4. So the list itself is the framers\u2019 way of keeping Congress bounded.\nRemember: in the Constitution, a list of powers is also a limit on power."},
    ART18_GND, ART18_SRC))

# ---- Set 3: constitution-page-3 (0626-0628) ----
P3_TEXT = (
    "The third page of the engrossed Constitution, signed at Philadelphia on September 17, 1787, "
    "carries the end of Article II and the start of Article III. It says the person with the most "
    "electoral votes shall be President \u201cif such Number be a Majority of the whole Number of "
    "Electors appointed,\u201d and that if no person has a majority, \u201cthe House of Representatives "
    "shall in like Manner chuse the President\u201d from the five highest on the list. Section 2 names "
    "the president \u201cCommander in Chief of the Army and Navy of the United States\u201d and gives "
    "power, \u201cby and with the Advice and Consent of the Senate, to make Treaties\u201d and to appoint "
    "ambassadors and \u201cJudges of the supreme Court.\u201d Article III, Section 1 vests judicial power "
    "in \u201cone supreme Court,\u201d and says judges \u201cshall hold their Offices during good Behaviour\u201d "
    "and that their pay \u201cshall not be diminished during their Continuance in Office.\u201d")
P3_STIM = {"kind": "image", "text": P3_TEXT,
           "source_note": "Constitution of the United States, third page, engrossed by Jacob Shallus, signed September 17, 1787. Public domain."}
P3_GND = gnd([BARRONS_39A, STEPS_CONV, PRIN_NEW],
             ["Constitution of the United States, Article II and Article III (September 17, 1787)"])
P3_SRC = "original; stimulus viewed before writing \u2014 Constitution of the United States, third page, engrossed by Jacob Shallus, signed September 17, 1787, public domain."
P3_FIG_URL = "https://commons.wikimedia.org/wiki/File:Constitution_of_the_United_States,_page_3.jpg"
P3_FIG = lambda n: [fig(f"{n:04d}", "u3/constitution-page-3-1787.jpg",
                        "Third page of the engrossed Constitution, 1787",
                        "Handwritten third page of the Constitution showing Article II on the presidency and Article III on the judiciary, with the words Commander in Chief and good Behaviour visible",
                        P3_FIG_URL)]

QUESTIONS.append(mcq(626, "practice", 3, ["2.B"], ["PCE"], "causation",
    "constitution-page-3", P3_STIM,
    "According to the page, what happens if no candidate for president wins a majority of the electoral votes?",
    [("A", "The Senate chooses the president from the two highest vote-getters.",
      "The page gives the choice to the House, not the Senate, and from five names, not two."),
     ("B", "The candidate with the most votes becomes president without a majority.",
      "The page requires a majority; without one, the House chooses."),
     ("C", "A new election is held with the same electors voting again.",
      "The page says the House chooses, not that the electors vote again."),
     ("D", "The House chooses the president from the five highest on the list.", None)],
    "D",
    {"D": "The page says that if no person has a majority, the House shall choose the president \u201cfrom the five highest on the List.\u201d",
     "A": "The page gives this choice to the House of Representatives, not the Senate.",
     "B": "The page requires a majority of electors; the most votes alone are not enough.",
     "C": "The page sends the choice to the House, not back to the electors.",
     "general": "1. The page sets the rule for choosing a president: the most votes, if that number is a majority of electors.\n2. It then covers the case where no person has a majority.\n3. In that case the House of Representatives chooses, from the five highest on the list.\n4. The Senate gets no role in this choice, and no new election is held.\nRemember: when the electors fail to pick a winner, the Constitution sends the choice to the House."},
    P3_GND, P3_SRC, figures=P3_FIG(626)))

QUESTIONS.append(mcq(627, "practice", 4, ["3.A"], ["PCE"], "causation",
    "constitution-page-3", P3_STIM,
    "The page says judges \u201cshall hold their Offices during good Behaviour\u201d and that their pay \u201cshall not be diminished during their Continuance in Office.\u201d What was the purpose of those two rules?",
    [("A", "To let judges serve only while the president approves of their rulings",
      "Life tenure during good behaviour frees judges from the president, not the reverse."),
     ("B", "To protect judges from pressure by the president or Congress", None),
     ("C", "To give judges the power to veto laws passed by Congress",
      "Judges do not veto laws; the veto belongs to the president."),
     ("D", "To require judges to retire at a fixed age",
      "Good behaviour sets no age limit; judges serve as long as they behave well.")],
    "B",
    {"B": "Background: a judge who cannot be fired or docked in pay for an unpopular ruling can decide cases on the law alone.",
     "A": "Good behaviour tenure means judges do not serve at the president\u2019s pleasure.",
     "C": "The veto is the president\u2019s check on Congress, not a judicial power.",
     "D": "The page sets no retirement age; it ties tenure to behaviour.",
     "general": "1. The page gives federal judges tenure during good behaviour, not a fixed term.\n2. It also forbids cutting their pay while they serve.\n3. A judge who cannot be removed or punished in pay for a ruling is free to rule against the powerful.\n4. So both rules shield the judiciary from the other two branches.\nRemember: life tenure and protected pay are independence, written as rules."},
    P3_GND, P3_SRC, figures=P3_FIG(627)))

QUESTIONS.append(mcq(628, "practice", 4, ["2.B", "3.A"], ["PCE"], "causation",
    "constitution-page-3", P3_STIM,
    "According to the page, which of the following can the president do only with the Senate\u2019s agreement?",
    [("A", "Make treaties with other nations", None),
     ("B", "Command the armed forces",
      "The page names the president commander in chief with no Senate role attached."),
     ("C", "Grant pardons for offences against the United States",
      "The page gives the pardon power with no Senate role attached, except in cases of impeachment."),
     ("D", "Receive ambassadors and other public ministers",
      "The page lists receiving ambassadors among the president\u2019s own duties in Section 3.")],
    "A",
    {"A": "The page says the president may make treaties \u201cby and with the Advice and Consent of the Senate,\u201d with two-thirds of senators present concurring.",
     "B": "Commander in chief is listed as the president\u2019s own power, with no Senate agreement needed.",
     "C": "The pardon power is listed without a Senate role, except that it does not reach cases of impeachment.",
     "D": "Receiving ambassadors is listed in Section 3 as the president\u2019s own duty.",
     "general": "1. Section 2 on the page lists the president\u2019s powers one by one.\n2. Treaties carry the words \u201cby and with the Advice and Consent of the Senate.\u201d\n3. Commanding the armed forces, granting pardons, and receiving ambassadors carry no such words.\n4. So treaties are the power on the list that needs the Senate\u2019s agreement.\nRemember: \u201cadvice and consent\u201d in the text is the mark of a shared power."},
    P3_GND, P3_SRC, figures=P3_FIG(628)))

# ---- Set 4: federalism-powers-table (0629-0632) ----
FED_TABLE = (
    "| Power | National government | State governments | Both |\n"
    "|---|---|---|---|\n"
    "| Levy taxes |  |  | X |\n"
    "| Coin money | X |  |  |\n"
    "| Regulate trade between the states | X |  |  |\n"
    "| Establish public schools |  | X |  |\n"
    "| Declare war | X |  |  |\n"
    "| Establish courts |  |  | X |\n"
    "| Make treaties with other nations | X |  |  |")
FED_STIM = {"kind": "table", "text": FED_TABLE,
            "source_note": "Table drawn from the Constitution: Article I, Section 8 (national powers), Article I, Section 10 (powers forbidden to the states), and the Tenth Amendment (powers reserved to the states)."}
FED_GND = gnd([BARRONS_39F, STEPS_CONV, PRIN_NEW],
              ["Constitution of the United States, Article I, Sections 8 and 10, and the Tenth Amendment (1787-1791)"])
FED_SRC = "original; table drawn from the Constitution \u2014 Article I, Sections 8 and 10, and the Tenth Amendment."

QUESTIONS.append(mcq(629, "test", 3, ["3.A"], ["PCE", "NAT"], "comparison",
    "federalism-powers-table", FED_STIM,
    "According to the table, which power shows that the states kept a real sphere of their own under the Constitution rather than becoming mere agents of the national government?",
    [("A", "Coin money",
      "Coining money belongs to the national government alone, so it shows national power, not state power."),
     ("B", "Declare war",
      "Declaring war belongs to the national government alone, so it shows national power, not state power."),
     ("C", "Establish public schools", None),
     ("D", "Make treaties with other nations",
      "Making treaties belongs to the national government alone, so it shows national power, not state power.")],
    "C",
    {"C": "The table gives public schools to the states alone, so the states kept their own work to do.",
     "A": "Coining money sits in the national column, so it cannot show state power.",
     "B": "Declaring war sits in the national column, so it cannot show state power.",
     "D": "Making treaties sits in the national column, so it cannot show state power.",
     "general": "1. The table divides powers between the national government, the states, and both.\n2. A state-only row is the proof that the states kept work of their own.\n3. Coining money, declaring war, and making treaties are all national-only rows.\n4. Establishing public schools is the only state-only row, so it carries the point.\nRemember: in a powers table, a row owned by one level alone shows that level kept its own sphere."},
    FED_GND, FED_SRC))

QUESTIONS.append(mcq(630, "practice", 3, ["1.A"], ["PCE"], "comparison",
    "federalism-powers-table", FED_STIM,
    "According to the table, which two powers are concurrent powers, held by both the national government and the states?",
    [("A", "Coin money and declare war",
      "Both of those sit in the national column alone."),
     ("B", "Levy taxes and establish courts", None),
     ("C", "Regulate trade between states and make treaties",
      "Both of those sit in the national column alone."),
     ("D", "Establish public schools and coin money",
      "Public schools sit in the state column and coining money in the national column.")],
    "B",
    {"B": "The table marks both rows with an X in the \u201cBoth\u201d column.",
     "A": "Coining money and declaring war are both marked national only.",
     "C": "Regulating interstate trade and making treaties are both marked national only.",
     "D": "Public schools are marked state only, and coining money national only.",
     "general": "1. A concurrent power is one both levels of government hold.\n2. In the table, concurrent powers carry an X in the \u201cBoth\u201d column.\n3. Levying taxes and establishing courts are the two rows marked that way.\n4. Every other pair mixes a national-only row with something else.\nRemember: \u201cconcurrent\u201d means shared, so look for the rows marked for both levels."},
    FED_GND, FED_SRC))

QUESTIONS.append(mcq(631, "practice", 4, ["3.A"], ["PCE"], "causation",
    "federalism-powers-table", FED_STIM,
    "A state passes a law to print its own paper money. A merchant challenges the law. Which row of the table most directly supports the merchant\u2019s side?",
    [("A", "Levy taxes",
      "Taxing is a shared power and says nothing about printing money."),
     ("B", "Establish public schools",
      "Public schools are a state power and say nothing about printing money."),
     ("C", "Establish courts",
      "Courts are a shared power and say nothing about printing money."),
     ("D", "Coin money", None)],
    "D",
    {"D": "Background: the table gives coining money to the national government alone, and Article I, Section 10 forbids the states to coin money.",
     "A": "Levying taxes is shared by both levels and does not cover printing money.",
     "B": "Establishing schools is a state power and does not cover printing money.",
     "C": "Establishing courts is shared by both levels and does not cover printing money.",
     "general": "1. The merchant must show that printing money belongs to the national government alone.\n2. The table\u2019s \u201cCoin money\u201d row sits in the national column only.\n3. Background: Article I, Section 10 also forbids the states to coin money.\n4. So that row, not a shared or state row, supports the merchant.\nRemember: when a state claims a power, check whether the table gives it to the nation alone."},
    FED_GND, FED_SRC))

QUESTIONS.append(mcq(632, "practice", 3, ["3.A"], ["PCE"], "comparison",
    "federalism-powers-table", FED_STIM,
    "Congress passes a law regulating trade between New York and New Jersey. A New Jersey merchant challenges the law, saying trade is a state matter. Which row of the table most directly supports Congress\u2019s side?",
    [("A", "Regulate trade between the states", None),
     ("B", "Levy taxes",
      "Taxing is a shared power, but this law regulates trade, not taxes."),
     ("C", "Establish public schools",
      "Public schools are a state power and have nothing to do with this law."),
     ("D", "Make treaties with other nations",
      "Treaties concern other nations, not trade between two states.")],
    "A",
    {"A": "The table gives regulating trade between the states to the national government, and the law does exactly that.",
     "B": "The law regulates trade, not taxes, so the tax row does not cover it.",
     "C": "Public schools are a state power and have nothing to do with interstate trade.",
     "D": "Treaties are with other nations, not trade between New York and New Jersey.",
     "general": "1. The merchant\u2019s claim is that trade between states belongs to the states.\n2. The table gives that very power, regulating trade between the states, to the national government.\n3. The other rows cover taxes, schools, and treaties, none of which is this law.\n4. So the interstate trade row is the one that answers the merchant.\nRemember: match the challenged law to the row that names the same power."},
    FED_GND, FED_SRC))

# ---- Set 5: supremacy-article-six (0633-0635) ----
ART6 = (
    "\u201cThis Constitution, and the Laws of the United States which shall be made in Pursuance "
    "thereof; and all Treaties made, or which shall be made, under the Authority of the United "
    "States, shall be the supreme Law of the Land; and the Judges in every State shall be bound "
    "thereby, any Thing in the Constitution or Laws of any State to the Contrary notwithstanding. "
    ". . . no religious Test shall ever be required as a Qualification to any Office or public "
    "Trust under the United States.\u201d\n\n"
    "\u2014Constitution of the United States, Article VI, September 17, 1787")
ART6_STIM = txt_stim(ART6, "Constitution of the United States, Article VI, September 17, 1787. Public domain.")
ART6_GND = gnd([BARRONS_39F, STEPS_RAT, PRIN_NEW],
               ["Constitution of the United States, Article VI (September 17, 1787)"])
ART6_SRC = "original; stimulus viewed before writing \u2014 Constitution of the United States, Article VI, September 17, 1787, public domain."

QUESTIONS.append(mcq(633, "practice", 3, ["2.B"], ["PCE", "NAT"], "causation",
    "supremacy-article-six", ART6_STIM,
    "According to the passage, what happens when a state law conflicts with a federal law made under the Constitution?",
    [("A", "The federal law prevails, and state judges must follow it.", None),
     ("B", "The state law prevails, because the states ratified the Constitution.",
      "The passage calls federal law the supreme Law of the Land, not state law."),
     ("C", "Both laws stand, and each citizen may choose which to obey.",
      "The passage says state judges are bound by federal law, not that citizens may pick."),
     ("D", "The conflict is settled by a vote of the state legislatures.",
      "The passage gives no vote to the state legislatures; it binds their judges.")],
    "A",
    {"A": "The passage calls the Constitution and federal law \u201cthe supreme Law of the Land\u201d and binds state judges to follow them.",
     "B": "The passage puts federal law above state law, not the other way around.",
     "C": "The passage leaves no choice: state judges are bound by the supreme law.",
     "D": "The passage settles the conflict by binding judges, not by a vote of legislatures.",
     "general": "1. The passage names the Constitution, federal laws, and treaties as \u201cthe supreme Law of the Land.\u201d\n2. It then binds the judges in every state to follow that supreme law.\n3. \u201cAny thing in the Constitution or laws of any state to the contrary notwithstanding\u201d means a conflicting state law gives way.\n4. So a federal law made under the Constitution beats a state law that clashes with it.\nRemember: \u201csupreme Law of the Land\u201d means federal law wins a direct clash."},
    ART6_GND, ART6_SRC))

QUESTIONS.append(mcq(634, "practice", 2, ["1.A"], ["PCE", "SOC"], "causation",
    "supremacy-article-six", ART6_STIM,
    "The passage says \u201cno religious Test shall ever be required as a Qualification to any Office or public Trust under the United States.\u201d What does that rule most directly mean?",
    [("A", "Only members of one church may hold federal office.",
      "A religious test would pick one faith; the passage forbids any such test."),
     ("B", "Federal officeholders must swear an oath on a Bible.",
      "The passage forbids a religious test, so it cannot require a Bible oath."),
     ("C", "A person\u2019s religion cannot bar them from federal office.", None),
     ("D", "Churches may not own property in the United States.",
      "The passage is about holding office, not about churches owning property.")],
    "C",
    {"C": "If no religious test may be required, then religion cannot be used to keep a person out of office.",
     "A": "One church only would itself be a religious test, which the passage forbids.",
     "B": "Requiring a Bible oath would be a religious test, which the passage forbids.",
     "D": "The passage covers qualifications for office, not church property.",
     "general": "1. A religious test is a rule that a person must hold a certain faith to take office.\n2. The passage says no such test \u201cshall ever be required\u201d for any federal office.\n3. So a person\u2019s religion cannot be used to bar them from serving.\n4. The rule says nothing about church property, which is a different matter.\nRemember: \u201cno religious test\u201d means faith is not a qualification for office."},
    ART6_GND, ART6_SRC))

QUESTIONS.append(mcq(635, "practice", 4, ["3.A", "6.C"], ["PCE"], "causation",
    "supremacy-article-six", ART6_STIM,
    "Why does the passage bind \u201cthe Judges in every State\u201d to the Constitution and federal law, rather than leaving the matter to the state legislatures?",
    [("A", "State legislatures had asked to be bound by federal law.",
      "The passage does not say the legislatures asked for this; it commands their judges."),
     ("B", "State judges were the only officials who could read.",
      "Nothing in the passage turns on who could read; it turns on which law a judge follows in a case."),
     ("C", "The framers wanted state courts to write federal law.",
      "State courts apply the law in cases before them; they do not write federal law."),
     ("D", "State courts decide clashing cases, so they follow the higher law.", None)],
    "D",
    {"D": "Background: when a state law and a federal law clash in a lawsuit, the judge in that case must pick one, and the passage tells state judges to pick the federal law.",
     "A": "The passage binds judges by command, not because legislatures asked for it.",
     "B": "The passage says nothing about reading; it is about which law a judge follows in a case.",
     "C": "Judges apply law in the cases before them; writing federal law belongs to Congress.",
     "general": "1. A clash between a state law and a federal law is settled in court, in a case before a judge.\n2. Many such cases come before state judges, not federal judges.\n3. If state judges could follow their own state\u2019s law, the supreme law would fail in those courts.\n4. So the passage binds state judges directly to the higher law.\nRemember: a supremacy rule has to reach the judges who actually decide the clashing cases."},
    ART6_GND, ART6_SRC))

# ---- Set 6: amendment-article-five (0636-0638) ----
ART5 = (
    "\u201cThe Congress, whenever two thirds of both Houses shall deem it necessary, shall propose "
    "Amendments to this Constitution, or, on the Application of the Legislatures of two thirds of "
    "the several States, shall call a Convention for proposing Amendments, which, in either Case, "
    "shall be valid to all Intents and Purposes, as Part of this Constitution, when ratified by the "
    "Legislatures of three fourths of the several States, or by Conventions in three fourths "
    "thereof, as the one or the other Mode of Ratification may be proposed by the Congress. . . . "
    "no State, without its Consent, shall be deprived of its equal Suffrage in the Senate.\u201d\n\n"
    "\u2014Constitution of the United States, Article V, September 17, 1787")
ART5_STIM = txt_stim(ART5, "Constitution of the United States, Article V, September 17, 1787. Public domain.")
ART5_GND = gnd([BARRONS_39, STEPS_BOR, PRIN_NEW],
               ["Constitution of the United States, Article V (September 17, 1787)"])
ART5_SRC = "original; stimulus viewed before writing \u2014 Constitution of the United States, Article V, September 17, 1787, public domain."

QUESTIONS.append(mcq(636, "test", 3, ["2.B"], ["PCE"], "causation",
    "amendment-article-five", ART5_STIM,
    "According to the passage, which of the following is a way an amendment to the Constitution can be proposed?",
    [("A", "By a majority vote of the House of Representatives alone",
      "The passage requires two-thirds of both houses, not a majority of one house."),
     ("B", "By two-thirds of both houses of Congress or by a state-called convention", None),
     ("C", "By the president, with the agreement of the Supreme Court",
      "The passage gives the president and the Court no role in proposing amendments."),
     ("D", "By a majority of the states voting in a national referendum",
      "The passage provides no national referendum; it provides Congress, a convention, and ratification by the states.")],
    "B",
    {"B": "The passage names both routes: two-thirds of both houses of Congress, or a convention called when two-thirds of the state legislatures apply.",
     "A": "The passage requires two-thirds of both houses, not a majority of the House alone.",
     "C": "The passage gives neither the president nor the Court a part in proposing amendments.",
     "D": "The passage sets out proposal by Congress or convention, not a national referendum.",
     "general": "1. Article V offers two routes for proposing an amendment.\n2. The first is a vote of two-thirds of both houses of Congress.\n3. The second is a convention called when the legislatures of two-thirds of the states apply.\n4. The president, the Court, and a national referendum appear in neither route.\nRemember: amendments are proposed by Congress or by a convention, never by one house or one official."},
    ART5_GND, ART5_SRC))

QUESTIONS.append(mcq(637, "practice", 2, ["1.A"], ["PCE"], "causation",
    "amendment-article-five", ART5_STIM,
    "According to the passage, what share of the states must ratify an amendment before it becomes part of the Constitution?",
    [("A", "Three-fourths of the states", None),
     ("B", "Two-thirds of the states",
      "Two-thirds is the share needed to propose, not to ratify."),
     ("C", "A majority of the states",
      "A bare majority is not enough; the passage requires three-fourths."),
     ("D", "All of the states",
      "The passage requires three-fourths, not every state.")],
    "A",
    {"A": "The passage says an amendment is valid \u201cwhen ratified by the Legislatures of three fourths of the several States, or by Conventions in three fourths thereof.\u201d",
     "B": "Two-thirds is the share for proposing an amendment, not for ratifying one.",
     "C": "The passage sets the bar at three-fourths, well above a bare majority.",
     "D": "The passage requires three-fourths of the states, not all of them.",
     "general": "1. Article V separates proposing an amendment from ratifying one.\n2. Proposing takes two-thirds, either of Congress or of the state legislatures.\n3. Ratifying takes a higher share: three-fourths of the states.\n4. So the answer is the ratification share, not the proposal share, and the three-fourths bar is what makes amendments hard to pass.\nRemember: proposing takes two-thirds, ratifying takes three-fourths."},
    ART5_GND, ART5_SRC))

QUESTIONS.append(mcq(638, "practice", 4, ["3.A", "4.B"], ["PCE", "NAT"], "continuity-change",
    "amendment-article-five", ART5_STIM,
    "The passage protects each state\u2019s \u201cequal Suffrage in the Senate\u201d from amendment without that state\u2019s consent. What does that protection most directly show?",
    [("A", "The framers expected the Senate to be abolished by amendment.",
      "Protecting a state\u2019s equal vote shows the Senate was meant to last, not to be abolished."),
     ("B", "The framers wanted the Senate to grow with each new state.",
      "Equal suffrage is about each state having the same two votes, not about growth."),
     ("C", "The small states\u2019 equal Senate voice was a bargain locked in place.", None),
     ("D", "The framers believed the House would always outvote the Senate.",
      "The passage says nothing about the House outvoting the Senate.")],
    "C",
    {"C": "Background: the Senate\u2019s equal representation was the Great Compromise that won the small states\u2019 support, and Article V shields that bargain from later change.",
     "A": "A shield around equal suffrage guards the Senate, it does not point to abolishing it.",
     "B": "Equal suffrage means two votes per state, not a growing Senate.",
     "D": "The passage is about amending equal suffrage, not about the House outvoting the Senate.",
     "general": "1. The passage lets most of the Constitution be amended, then carves out one exception.\n2. That exception is a state\u2019s equal vote in the Senate, which cannot be taken without the state\u2019s own consent.\n3. Background: equal Senate representation was the bargain that brought the small states into the Constitution.\n4. Shielding it from amendment locks that bargain in place.\nRemember: the one thing Article V shields from amendment is the bargain that made the Union possible."},
    ART5_GND, ART5_SRC))

# ---- Set 7: first-amendment (0639-0641) ----
AM1 = (
    "\u201cCongress shall make no law respecting an establishment of religion, or prohibiting the "
    "free exercise thereof; or abridging the freedom of speech, or of the press; or the right of "
    "the people peaceably to assemble, and to petition the Government for a redress of "
    "grievances.\u201d\n\n"
    "\u2014First Amendment to the Constitution, proposed September 25, 1789, ratified December 15, 1791")
AM1_STIM = txt_stim(AM1, "First Amendment to the Constitution, proposed September 25, 1789, ratified December 15, 1791. Public domain.")
AM1_GND = gnd([BARRONS_39, STEPS_BOR, PRIN_NEW],
              ["First Amendment to the Constitution (proposed September 25, 1789; ratified December 15, 1791)"])
AM1_SRC = "original; stimulus viewed before writing \u2014 First Amendment to the Constitution, proposed September 25, 1789, ratified December 15, 1791, public domain."

QUESTIONS.append(mcq(639, "practice", 4, ["3.A"], ["PCE", "SOC"], "causation",
    "first-amendment", AM1_STIM,
    "According to the passage, which of the following laws would violate the First Amendment?",
    [("A", "A law letting each state set its own rules for public schools",
      "The passage limits what Congress may do, and school rules are not among the freedoms it lists."),
     ("B", "A law requiring every citizen to serve on a jury when called",
      "Jury service is not one of the freedoms the passage protects."),
     ("C", "A law closing a public park at night to all visitors",
      "Closing a park at night limits no listed freedom on its own terms."),
     ("D", "A law making one church the official church of the United States", None)],
    "D",
    {"D": "The passage forbids Congress to make a law \u201crespecting an establishment of religion,\u201d and an official church is exactly that.",
     "A": "The passage restricts Congress and lists five freedoms; state school rules touch none of them.",
     "B": "Jury service is a duty the passage never mentions, so requiring it breaks no listed freedom.",
     "C": "A night closing of a park, applied to everyone, touches no freedom the passage names.",
     "general": "1. The passage lists five freedoms Congress may not take away: religion, speech, press, assembly, and petition.\n2. An official church would be a law \u201crespecting an establishment of religion,\u201d the first freedom named.\n3. School rules, jury service, and a park closing touch none of the five freedoms.\n4. So only the official church breaks the passage as written.\nRemember: test a law against the five freedoms the amendment actually names."},
    AM1_GND, AM1_SRC))

QUESTIONS.append(mcq(640, "practice", 2, ["1.A"], ["PCE", "SOC"], "causation",
    "first-amendment", AM1_STIM,
    "The passage protects \u201cthe right of the people peaceably to assemble.\u201d Which of the following best shows that right in use?",
    [("A", "A crowd blocking a road so no one can pass",
      "Blocking a road is not peaceable assembly; the passage protects peaceable gathering."),
     ("B", "Citizens gathering in a town square to sign a petition", None),
     ("C", "A newspaper printing an editorial against the president",
      "A newspaper editorial shows freedom of the press, not assembly."),
     ("D", "A church holding a service on a Sunday morning",
      "A church service shows free exercise of religion, not assembly.")],
    "B",
    {"B": "Gathering in a square to sign a petition is people assembling peaceably, and petitioning is the next freedom the passage names.",
     "A": "Blocking a road is not peaceable, so it falls outside the right the passage protects.",
     "C": "An editorial shows freedom of the press, a different freedom in the same passage.",
     "D": "A church service shows free exercise of religion, a different freedom in the same passage.",
     "general": "1. The passage protects the right of the people to assemble peaceably.\n2. Citizens gathering in a square to sign a petition are doing just that.\n3. A blocked road is not peaceable, and an editorial and a church service show other freedoms.\n4. So the gathering in the square is the one that shows assembly in use.\nRemember: each freedom in the First Amendment has its own shape; match the act to the freedom."},
    AM1_GND, AM1_SRC))

QUESTIONS.append(mcq(641, "practice", 4, ["2.B", "3.A"], ["PCE"], "causation",
    "first-amendment", AM1_STIM,
    "The passage says Congress shall make no law \u201crespecting an establishment of religion.\u201d What did that phrase most directly forbid?",
    [("A", "Congress setting up an official, government-supported church", None),
     ("B", "Congress passing any law that mentions religion at all",
      "The passage forbids laws about an establishment, not every law that mentions religion."),
     ("C", "States keeping their own established churches",
      "The passage binds Congress; in 1791 it did not reach the states\u2019 own churches."),
     ("D", "Citizens worshipping in the religion of their choice",
      "The passage protects free exercise; it does not forbid worship.")],
    "A",
    {"A": "Background: an \u201cestablishment of religion\u201d was a church set up and supported by the government, and the passage forbids Congress to make a law about one.",
     "B": "The passage bars laws \u201crespecting an establishment,\u201d not every law that happens to mention religion.",
     "C": "The passage says \u201cCongress shall make no law,\u201d so it binds Congress, not the states, in 1791.",
     "D": "The passage protects the free exercise of religion; it does not forbid worship.",
     "general": "1. The passage opens with a ban on laws \u201crespecting an establishment of religion.\u201d\n2. In the language of the time, an establishment was a church set up and supported by the government.\n3. So the ban forbids Congress to create or support an official church.\n4. It does not forbid worship, and in 1791 it bound Congress, not the states.\nRemember: \u201cestablishment\u201d meant a government church, and the ban is on Congress making one."},
    AM1_GND, AM1_SRC))

# ---- Set 8: bill-of-rights-engrossed (0642-0644) ----
BOR_TEXT = (
    "The page, dated September 25, 1789, opens \u201cCongress of the United States, begun and held at "
    "the City of New York, on Wednesday the fourth of March, one thousand seven hundred and eighty "
    "nine.\u201d It records that Congress resolved, with \u201ctwo thirds of both Houses concurring,\u201d to "
    "propose \u201cArticles in addition to, and Amendment of the Constitution of the United States of "
    "America, . . . pursuant to the fifth Article of the Original Constitution.\u201d Twelve articles "
    "follow, headed \u201cArticle the first\u201d through \u201cArticle the twelfth.\u201d At the foot appear "
    "the names of Frederick Augustus Muhlenberg, Speaker of the House of Representatives, and John "
    "Adams, Vice President of the United States and President of the Senate.")
BOR_STIM = {"kind": "image", "text": BOR_TEXT,
            "source_note": "The engrossed Bill of Rights, proposed September 25, 1789, National Archives and Records Administration. Public domain."}
BOR_GND = gnd([BARRONS_39, STEPS_BOR, PRIN_NEW],
              ["Bill of Rights, proposed September 25, 1789; ratified December 15, 1791"])
BOR_SRC = "original; stimulus viewed before writing \u2014 the engrossed Bill of Rights, proposed September 25, 1789, National Archives and Records Administration, public domain."
BOR_FIG_URL = "https://commons.wikimedia.org/wiki/File:Bill_of_Rights_Pg1of1_AC.jpg"
BOR_FIG = lambda n: [fig(f"{n:04d}", "u3/bill-of-rights-engrossed-1789.jpg",
                         "The engrossed Bill of Rights, proposed September 25, 1789",
                         "Handwritten first page of the proposed amendments headed Congress of the United States, listing twelve articles and signed by Frederick Augustus Muhlenberg and John Adams",
                         BOR_FIG_URL)]

QUESTIONS.append(mcq(642, "practice", 3, ["2.A"], ["PCE"], "causation",
    "bill-of-rights-engrossed", BOR_STIM,
    "What does the page show Congress doing?",
    [("A", "Ratifying the Constitution in the state conventions",
      "The Constitution was ratified by the states in 1787 and 1788; this page is dated 1789."),
     ("B", "Electing the first president of the United States",
      "The page proposes amendments; it does not elect a president."),
     ("C", "Proposing twelve amendments for the states to ratify", None),
     ("D", "Repealing the first ten amendments to the Constitution",
      "The page proposes articles; it repeals nothing, and the ten amendments did not yet exist.")],
    "C",
    {"C": "The page records Congress resolving to propose articles \u201cin addition to, and Amendment of the Constitution,\u201d for the states to ratify.",
     "A": "Ratification of the Constitution came earlier, in 1787 and 1788; this page is from 1789.",
     "B": "The page proposes amendments; the election of a president appears nowhere on it.",
     "D": "The page proposes new articles; it repeals nothing.",
     "general": "1. The page is dated September 25, 1789, in the First Congress.\n2. It records Congress resolving, with two-thirds of both houses agreeing, to propose articles amending the Constitution.\n3. Twelve articles follow, numbered \u201cArticle the first\u201d through \u201cArticle the twelfth.\u201d\n4. So the page shows proposal, not ratification, election, or repeal.\nRemember: proposing is Congress\u2019s job in Article V; ratifying is the states\u2019 job."},
    BOR_GND, BOR_SRC, figures=BOR_FIG(642)))

QUESTIONS.append(mcq(643, "test", 4, ["3.A", "4.B"], ["PCE", "NAT"], "continuity-change",
    "bill-of-rights-engrossed", BOR_STIM,
    "The page lists twelve articles, yet the Bill of Rights has ten amendments. What happened to the other two?",
    [("A", "Congress withdrew them before sending the page to the states.",
      "Congress sent all twelve to the states; the page itself is the copy sent out."),
     ("B", "The Supreme Court struck them down in 1790.",
      "The Court did not strike them down; they simply went unratified."),
     ("C", "The states ratified them, but the president vetoed them.",
      "The president has no veto over amendments, and the states did not ratify these two in 1791."),
     ("D", "They went unratified in 1791; one later became the Twenty-seventh Amendment.", None)],
    "D",
    {"D": "Background: ten of the twelve were ratified by December 15, 1791; the other two fell short, and the one on congressional pay was ratified in 1992 as the Twenty-seventh Amendment.",
     "A": "The page itself is the copy Congress sent to the states, with all twelve articles on it.",
     "B": "No court struck them down; they failed to win ratification by three-fourths of the states.",
     "C": "Amendments need no presidential approval, and these two simply lacked enough state ratifications in 1791.",
     "general": "1. The page shows twelve articles proposed by Congress in 1789.\n2. An amendment takes effect only when three-fourths of the states ratify it.\n3. Background: by December 15, 1791, ten of the twelve had won ratification, and two had not.\n4. The unratified article on congressional pay was later ratified in 1992 as the Twenty-seventh Amendment.\nRemember: proposed is not ratified; an amendment counts only when three-fourths of the states approve it."},
    BOR_GND, BOR_SRC, figures=BOR_FIG(643)))

QUESTIONS.append(mcq(644, "practice", 3, ["2.B"], ["PCE"], "causation",
    "bill-of-rights-engrossed", BOR_STIM,
    "The page says the articles were proposed \u201cpursuant to the fifth Article of the Original Constitution.\u201d What does that phrase tell the student about the amendments?",
    [("A", "They were written by the president.",
      "The page shows Congress proposing them, not the president writing them."),
     ("B", "They followed the amendment process set out in Article V.", None),
     ("C", "They replaced the first five articles of the Constitution.",
      "The phrase points to Article V, the amendment article, not to replacing Articles I through V."),
     ("D", "They were ratified by the Constitutional Convention.",
      "The Convention wrote the Constitution in 1787; these amendments were proposed by Congress in 1789.")],
    "B",
    {"B": "Article V is the Constitution\u2019s amendment article, and the page says the proposal followed it.",
     "A": "The page is signed by the Speaker and the Vice President as officers of Congress, not by the president as author.",
     "C": "\u201cThe fifth Article\u201d means Article V, not the first five articles of the Constitution.",
     "D": "The Convention had finished its work in 1787; Congress proposed these amendments in 1789.",
     "general": "1. The page says the articles were proposed \u201cpursuant to the fifth Article of the Original Constitution.\u201d\n2. Article V is the article that sets out how the Constitution is amended.\n3. The phrase therefore shows Congress following its own amendment rules, with two-thirds of both houses agreeing.\n4. It says nothing about the president writing them or the Convention ratifying them.\nRemember: \u201cpursuant to\u201d means \u201cfollowing the rule in\u201d; here the rule is Article V."},
    BOR_GND, BOR_SRC, figures=BOR_FIG(644)))

# ---- Set 9: amendments-four-eight (0645-0648) ----
AM48 = (
    "\u201cThe right of the people to be secure in their persons, houses, papers, and effects, "
    "against unreasonable searches and seizures, shall not be violated, and no Warrants shall issue, "
    "but upon probable cause, supported by Oath or affirmation, and particularly describing the "
    "place to be searched, and the persons or things to be seized.\u201d \u2014Fourth Amendment\n\n"
    "\u201cNo person shall be held to answer for a capital, or otherwise infamous crime, unless on a "
    "presentment or indictment of a Grand Jury, . . . nor shall any person be subject for the same "
    "offence to be twice put in jeopardy of life or limb; nor shall be compelled in any criminal case "
    "to be a witness against himself, nor be deprived of life, liberty, or property, without due "
    "process of law; nor shall private property be taken for public use, without just "
    "compensation.\u201d \u2014Fifth Amendment\n\n"
    "\u201cIn all criminal prosecutions, the accused shall enjoy the right to a speedy and public "
    "trial, by an impartial jury of the State and district wherein the crime shall have been "
    "committed, . . . to be informed of the nature and cause of the accusation; to be confronted "
    "with the witnesses against him; to have compulsory process for obtaining witnesses in his favor, "
    "and to have the Assistance of Counsel for his defence.\u201d \u2014Sixth Amendment\n\n"
    "\u201cExcessive bail shall not be required, nor excessive fines imposed, nor cruel and unusual "
    "punishments inflicted.\u201d \u2014Eighth Amendment\n\n"
    "\u2014Amendments IV, V, VI, and VIII to the Constitution, proposed September 25, 1789, ratified December 15, 1791")
AM48_STIM = txt_stim(AM48, "Amendments IV, V, VI, and VIII to the Constitution, proposed September 25, 1789, ratified December 15, 1791. Public domain.")
AM48_GND = gnd([BARRONS_39, STEPS_BOR, PRIN_NEW],
               ["Fourth, Fifth, Sixth, and Eighth Amendments (proposed September 25, 1789; ratified December 15, 1791)"])
AM48_SRC = "original; stimulus viewed before writing \u2014 Amendments IV, V, VI, and VIII to the Constitution, proposed September 25, 1789, ratified December 15, 1791, public domain."

QUESTIONS.append(mcq(645, "practice", 2, ["1.A"], ["PCE", "SOC"], "causation",
    "amendments-four-eight", AM48_STIM,
    "According to the Fourth Amendment in the passage, when may officers search a person\u2019s house?",
    [("A", "Only with a warrant on probable cause naming the place", None),
     ("B", "Whenever they suspect a crime may have happened",
      "Suspicion alone is not enough; the passage requires a warrant on probable cause."),
     ("C", "Whenever the president orders the search",
      "The passage says nothing about presidential orders; it requires a warrant."),
     ("D", "Only after the person has been convicted of a crime",
      "A search comes before a trial, not after a conviction.")],
    "A",
    {"A": "The passage says no warrants shall issue \u201cbut upon probable cause,\u201d describing the place to be searched.",
     "B": "The passage demands probable cause and a warrant, not mere suspicion.",
     "C": "The passage sets the warrant rule; it gives the president no power to order a search.",
     "D": "Searches happen while a crime is investigated, before any conviction.",
     "general": "1. The Fourth Amendment protects people against unreasonable searches and seizures.\n2. It says warrants issue only on probable cause, supported by oath, and describing the place to be searched.\n3. Suspicion alone, a presidential order, or a conviction do not meet that rule.\n4. So a search of a house needs a warrant built on probable cause.\nRemember: a lawful search starts with a warrant, probable cause, and a named place."},
    AM48_GND, AM48_SRC))

QUESTIONS.append(mcq(646, "practice", 3, ["3.A"], ["PCE"], "causation",
    "amendments-four-eight", AM48_STIM,
    "A person is tried for a crime and found not guilty. The government then tries the same person again for the same crime. Which amendment in the passage does that violate?",
    [("A", "The Fourth Amendment",
      "The Fourth Amendment covers searches and seizures, not a second trial."),
     ("B", "The Sixth Amendment",
      "The Sixth Amendment covers a speedy trial, not a second trial for the same crime."),
     ("C", "The Fifth Amendment", None),
     ("D", "The Eighth Amendment",
      "The Eighth Amendment covers bail, fines, and punishments, not a second trial.")],
    "C",
    {"C": "The Fifth Amendment says no person shall \u201cbe subject for the same offence to be twice put in jeopardy of life or limb.\u201d",
     "A": "The Fourth Amendment covers searches and seizures, not trials.",
     "B": "The Sixth Amendment covers a speedy and public trial, not a second trial for the same offence.",
     "D": "The Eighth Amendment covers bail, fines, and punishments, not a second trial.",
     "general": "1. The question is about being tried twice for the same offence.\n2. The Fifth Amendment in the passage forbids putting a person \u201ctwice in jeopardy of life or limb\u201d for the same offence.\n3. The Fourth covers searches, the Sixth a speedy trial, and the Eighth bail and punishments.\n4. So the second trial breaks the Fifth Amendment\u2019s rule.\nRemember: \u201ctwice in jeopardy\u201d is the Fifth Amendment\u2019s ban on a second trial for the same offence."},
    AM48_GND, AM48_SRC))

QUESTIONS.append(mcq(647, "practice", 3, ["3.A"], ["PCE"], "causation",
    "amendments-four-eight", AM48_STIM,
    "A man is arrested and held for two years without a trial date. Which protection in the passage has been denied him?",
    [("A", "The right to be secure against unreasonable searches",
      "That is the Fourth Amendment; the man\u2019s complaint is about waiting for trial."),
     ("B", "The right to a speedy and public trial", None),
     ("C", "The right not to be tried twice for the same offence",
      "That is the Fifth Amendment; the man has not been tried at all."),
     ("D", "The right against excessive bail",
      "That is the Eighth Amendment; the man\u2019s complaint is about the wait, not bail.")],
    "B",
    {"B": "The Sixth Amendment in the passage gives the accused \u201cthe right to a speedy and public trial,\u201d and two years with no trial date denies it.",
     "A": "The Fourth Amendment covers searches and seizures, not the wait for a trial.",
     "C": "The Fifth Amendment bans a second trial; this man has had no trial at all.",
     "D": "The Eighth Amendment covers bail and fines; the man\u2019s complaint is the two-year wait.",
     "general": "1. The man\u2019s complaint is the wait: two years in custody with no trial date.\n2. The Sixth Amendment in the passage promises the accused \u201ca speedy and public trial.\u201d\n3. A two-year delay with no date breaks that promise.\n4. The other amendments cover searches, a second trial, and bail, not the speed of a trial.\nRemember: \u201cspeedy\u201d in the Sixth Amendment is a promise about time, and a two-year wait breaks it."},
    AM48_GND, AM48_SRC))

QUESTIONS.append(mcq(648, "practice", 4, ["3.A"], ["PCE"], "causation",
    "amendments-four-eight", AM48_STIM,
    "A court fines a person a very large sum for a minor offence and orders a whipping as punishment. Which amendment in the passage covers both the fine and the punishment?",
    [("A", "The Fourth Amendment",
      "The Fourth Amendment covers searches and seizures, not fines or punishments."),
     ("B", "The Fifth Amendment",
      "The Fifth Amendment covers indictment, double jeopardy, self-incrimination, and due process, not fines or punishments."),
     ("C", "The Sixth Amendment",
      "The Sixth Amendment covers the trial itself, not fines or punishments."),
     ("D", "The Eighth Amendment", None)],
    "D",
    {"D": "The Eighth Amendment in the passage forbids both \u201cexcessive fines\u201d and \u201ccruel and unusual punishments,\u201d so it covers the fine and the whipping.",
     "A": "The Fourth Amendment covers searches and seizures, not fines or punishments.",
     "B": "The Fifth Amendment covers how a person is charged and tried, not fines or punishments.",
     "C": "The Sixth Amendment covers the trial, not the fine or the punishment that follows it.",
     "general": "1. The question names two things: a very large fine for a minor offence, and a whipping.\n2. The Eighth Amendment in the passage forbids \u201cexcessive fines\u201d and \u201ccruel and unusual punishments.\u201d\n3. A fine out of proportion to the offence is excessive, and a whipping is the kind of punishment the clause reaches.\n4. No other amendment in the passage touches both the fine and the punishment.\nRemember: the Eighth Amendment is the one that limits both fines and punishments."},
    AM48_GND, AM48_SRC))

# ---- Set 10: amendments-nine-ten (0649-0650) ----
AM910 = (
    "\u201cThe enumeration in the Constitution, of certain rights, shall not be construed to deny "
    "or disparage others retained by the people.\u201d \u2014Ninth Amendment\n\n"
    "\u201cThe powers not delegated to the United States by the Constitution, nor prohibited by it "
    "to the States, are reserved to the States respectively, or to the people.\u201d \u2014Tenth Amendment\n\n"
    "\u2014Amendments IX and X to the Constitution, proposed September 25, 1789, ratified December 15, 1791")
AM910_STIM = txt_stim(AM910, "Amendments IX and X to the Constitution, proposed September 25, 1789, ratified December 15, 1791. Public domain.")
AM910_GND = gnd([BARRONS_39F, STEPS_BOR, PRIN_NEW],
                ["Ninth and Tenth Amendments (proposed September 25, 1789; ratified December 15, 1791)"])
AM910_SRC = "original; stimulus viewed before writing \u2014 Amendments IX and X to the Constitution, proposed September 25, 1789, ratified December 15, 1791, public domain."

QUESTIONS.append(mcq(649, "practice", 3, ["1.A"], ["PCE", "NAT"], "causation",
    "amendments-nine-ten", AM910_STIM,
    "According to the Tenth Amendment, who holds the powers the Constitution neither gives to the national government nor forbids to the states?",
    [("A", "The states, or the people", None),
     ("B", "The president alone",
      "The passage gives the powers to the states or the people, not to the president."),
     ("C", "The Supreme Court",
      "The passage gives the powers to the states or the people, not to the Court."),
     ("D", "Congress, under the necessary and proper clause",
      "The passage reserves these powers away from the national government, not to Congress.")],
    "A",
    {"A": "The passage says such powers \u201care reserved to the States respectively, or to the people.\u201d",
     "B": "The passage names the states or the people, not the president.",
     "C": "The passage names the states or the people, not the Supreme Court.",
     "D": "The passage reserves these powers to the states or the people, not to Congress.",
     "general": "1. The Tenth Amendment covers powers the Constitution neither delegates to the United States nor forbids to the states.\n2. It says those powers \u201care reserved to the States respectively, or to the people.\u201d\n3. The president, the Court, and Congress are all part of the national government, not the states or the people.\n4. So the powers sit with the states or the people.\nRemember: if the Constitution neither gives a power away nor forbids it, the Tenth Amendment keeps it with the states or the people."},
    AM910_GND, AM910_SRC))

QUESTIONS.append(mcq(650, "test", 4, ["3.A", "4.B"], ["PCE", "NAT"], "continuity-change",
    "amendments-nine-ten", AM910_STIM,
    "The Ninth Amendment says that listing certain rights \u201cshall not be construed to deny or disparage others retained by the people.\u201d What fear was that sentence written to answer?",
    [("A", "The fear that the states would refuse to ratify any amendment",
      "The sentence is about rights, not about whether states would ratify."),
     ("B", "The fear that the president would veto the Bill of Rights",
      "The president has no veto over amendments, and the sentence is about rights."),
     ("C", "The fear that listing some rights would imply the people had no others", None),
     ("D", "The fear that the courts would refuse to enforce the Bill of Rights",
      "The sentence is about how the list of rights is read, not about the courts enforcing it.")],
    "C",
    {"C": "Background: critics warned that writing down some rights would be read as a full list, leaving unlisted rights unprotected, and the Ninth Amendment answers that warning.",
     "A": "The sentence speaks about rights the people retain, not about states refusing to ratify.",
     "B": "Amendments need no presidential approval, and the sentence is about rights, not a veto.",
     "D": "The sentence guides how the list is read, not whether courts will enforce it.",
     "general": "1. The Ninth Amendment speaks about rights the Constitution does not list.\n2. It says the listed rights must not be read as denying others the people keep.\n3. Background: the fear was that a written list would be treated as complete, so any right left off it would count as surrendered.\n4. The amendment answers that fear by saying the list is not the whole of the people\u2019s rights.\nRemember: a list of rights can mislead by looking complete; the Ninth Amendment says it is not."},
    AM910_GND, AM910_SRC))

# ---- Set 11: capitol-1800 (0651-0652) ----
CAP_TEXT = (
    "The drawing, titled \u201cThe Capitol in 1800,\u201d shows the north wing of the United States "
    "Capitol in Washington, taken from an advanced proof of plate 38 in Glenn Brown\u2019s History of "
    "the United States Capitol. The building stands nearly alone on open ground, with a small cluster "
    "of low buildings at the left and two tiny figures for scale.")
CAP_STIM = {"kind": "image", "text": CAP_TEXT,
            "source_note": "The Capitol in 1800, from an advanced proof of plate 38, History of the United States Capitol by Glenn Brown. Library of Congress. Public domain."}
CAP_GND = gnd([BARRONS_39A, STEPS_CONV, PRIN_NEW],
              ["Glenn Brown, History of the United States Capitol, plate 38 (Library of Congress)"])
CAP_SRC = "original; stimulus viewed before writing \u2014 The Capitol in 1800, from Glenn Brown, History of the United States Capitol, plate 38, Library of Congress, public domain."
CAP_FIG_URL = "https://commons.wikimedia.org/wiki/File:The_Capitol_in_1800_taken_from_advanced_proof_of_plate_38_History_of_the_United_States_Capitol_by_Glenn_Brown_LCCN2014649261.jpg"
CAP_FIG = lambda n: [fig(f"{n:04d}", "u3/capitol-in-1800-glenn-brown.jpg",
                         "The Capitol in 1800, from Glenn Brown\u2019s History of the United States Capitol",
                         "Drawing of the north wing of the United States Capitol in 1800, a plain stone building standing nearly alone on open ground with a few low buildings at the left",
                         CAP_FIG_URL)]

QUESTIONS.append(mcq(651, "practice", 2, ["2.A"], ["PCE", "GEO"], "causation",
    "capitol-1800", CAP_STIM,
    "What does the building in the drawing house?",
    [("A", "The headquarters of the army in Washington",
      "The army had no headquarters in the Capitol; the building is Congress\u2019s."),
     ("B", "Congress, the Senate and the House of Representatives", None),
     ("C", "The president and his cabinet at work",
      "The president worked from the President\u2019s House, not the Capitol."),
     ("D", "The national bank and its offices",
      "The bank stood in Philadelphia; the Capitol is the home of Congress.")],
    "B",
    {"B": "Background: the Capitol is the building where Congress meets, with the Senate in one wing and the House in the other.",
     "A": "The army had no headquarters in the Capitol; the building belongs to Congress.",
     "C": "The president worked from the President\u2019s House, not the Capitol.",
     "D": "The bank stood in Philadelphia; the Capitol in Washington is the home of Congress.",
     "general": "1. The drawing is titled \u201cThe Capitol in 1800.\u201d\n2. Background: the Capitol is the building Congress was given to meet in, with a wing for the Senate and a wing for the House.\n3. The president, the army, and the bank each had their own places, not this building.\n4. So the building in the drawing houses Congress.\nRemember: the Capitol is Congress\u2019s building; the name itself is the clue."},
    CAP_GND, CAP_SRC, figures=CAP_FIG(651)))

QUESTIONS.append(mcq(652, "practice", 4, ["2.A", "3.A"], ["PCE", "GEO"], "continuity-change",
    "capitol-1800", CAP_STIM,
    "The drawing shows the Capitol in 1800 standing nearly alone on open ground. What does that setting most directly show about the new capital?",
    [("A", "The capital had been moved to escape a British attack.",
      "The capital moved to Washington under the Residence Act, not to escape an attack."),
     ("B", "Congress met outdoors because the building had no roof.",
      "The drawing shows a finished wing with a roof; Congress met inside."),
     ("C", "The Capitol was built far from the city to keep Congress apart from the people.",
      "The building stood alone because the city was new, not to separate Congress from the people."),
     ("D", "Washington was a new city, still mostly unbuilt around the Capitol.", None)],
    "D",
    {"D": "Background: Washington was laid out as a new capital in the 1790s, and in 1800 the government moved into a city that was still mostly open ground.",
     "A": "The move to Washington came from the Residence Act of 1790, not from a British attack.",
     "B": "The drawing shows a roofed wing; Congress met inside the building.",
     "C": "The open ground around the Capitol was a new city not yet built, not a plan to keep Congress apart.",
     "general": "1. The drawing shows the Capitol\u2019s north wing standing nearly alone, with open ground around it.\n2. Background: Washington was a new city laid out in the 1790s, and the government moved there in 1800.\n3. A new city has few buildings yet, so the Capitol stands by itself on the ground.\n4. The setting therefore shows a capital still being built, not a city under attack or a roofless hall.\nRemember: an empty landscape around a new public building usually means a new city, not a ruined one."},
    CAP_GND, CAP_SRC, figures=CAP_FIG(652)))

# ---- SAQ 0089 (slot 1, secondary text) ----
def part(letter, prompt, model, criterion, not_earned):
    return {"part": letter, "points": 1, "prompt": prompt, "modelAnswer": model,
            "scoring": [{"points": 1, "criterion": criterion, "notEarned": not_earned}]}

def saq(num, slot, skills, themes, reasoning, difficulty, stimulus, parts, grounding, source, figures=None):
    q = {
        "id": f"apush-saq-{num:04d}",
        "lesson": "apush-u3-l4",
        "type": "saq",
        "pool": "practice",
        "unit": 3,
        "topics": ["3.9"],
        "skills": skills,
        "themes": themes,
        "reasoning": reasoning,
        "difficulty": difficulty,
        "stimulus_set": None,
        "source": source,
        "grounding": grounding,
        "status": "draft",
        "saq_slot": slot,
        "stimulus": stimulus,
        "parts": parts,
        "totalPoints": 3,
    }
    if figures:
        if figures: q["figures"] = figures
    return q

SAQ89_STIM = {
    "type": "text",
    "text": "The Constitution built a national government of three branches. Congress makes the laws, the president carries them out, and the courts interpret them, and each branch can check the others: the president can veto a bill, Congress can override the veto, and the courts can strike down a law that breaks the Constitution. Power was also divided between two levels of government. The national government received listed powers, such as taxing, regulating trade between the states, and declaring war, while the states kept the powers not given away, such as running schools. The Constitution could be changed, but only by the hard road in Article V: two-thirds of Congress or a convention of the states to propose, and three-fourths of the states to ratify.",
    "source": "Original secondary passage written for this question, facts from Barron's 2027 Chapter 5, 5 Steps 2024 Chapter 11, and Princeton Review Chapter 7.",
    "rights": "Original.",
    "source_note": "Original secondary passage written for this question, facts from Barron's 2027 Chapter 5, 5 Steps 2024 Chapter 11, and Princeton Review Chapter 7.",
}
QUESTIONS.append(saq(89, 1, ["1.A", "3.A"], ["PCE", "NAT"], "causation", 3, SAQ89_STIM,
    [part("a", "Identify ONE feature of the Constitution's structure described in the passage.",
          "One feature is the division of the national government into three branches: Congress, the president, and the courts. Each branch has its own job, and each can check the others, so no one branch holds all power.",
          "Names one feature of the Constitution's structure from the passage, such as three branches, checks and balances, federalism, or the Article V amendment process.",
          "Naming a feature from another period, such as the Articles of Confederation, does not earn the point."),
     part("b", "Explain ONE way a feature described in the passage limited the power of the national government.",
          "The veto and the override limit power because a bill needs both Congress and the president to become law, and a two-thirds vote of Congress can still defeat a veto. Neither side can act alone, so each must win the other's agreement or a supermajority.",
          "Explains one way a feature in the passage limited national power, such as the veto, the override, judicial review, enumerated powers, or the two-thirds and three-fourths bars in Article V.",
          "Restating that the branches check each other without explaining how a limit works does not earn the point."),
     part("c", "Explain ONE way the Bill of Rights added a further limit on the national government.",
          "The Bill of Rights added limits on what the government may do to people, not just how its branches share power. The First Amendment bars Congress from establishing a church or abridging speech, so even a law passed by both houses and signed by the president cannot do those things.",
          "Explains one way the Bill of Rights further limited the national government, such as the First Amendment's ban on an established church or its protections for speech, or the Fourth Amendment's warrant rule.",
          "Saying only that the Bill of Rights protects rights, with no specific limit, does not earn the point.")],
    gnd([BARRONS_39A, STEPS_CONV, PRIN_NEW],
        ["Constitution of the United States, Articles I, II, III, and V (September 17, 1787)"]),
    "original; secondary passage written for this question, facts from Barron's 2027 Chapter 5, 5 Steps 2024 Chapter 11, and Princeton Review Chapter 7."))

# ---- SAQ 0090 (slot 2, primary text) ----
SAQ90_STIM = {
    "type": "text",
    "text": "Paraphrased from James Madison's speech in the House of Representatives, June 8, 1789: Madison said that many who opposed the Constitution disliked it because it contained no guard for particular rights. He urged Congress to add amendments protecting freedom of conscience, freedom of speech, freedom of the press, and trial by jury, and he argued that adding such amendments would give the government the confidence of the people and quiet the fears of those who doubted it.",
    "source": "Paraphrased from James Madison, speech in the House of Representatives, June 8, 1789. Public domain.",
    "rights": "Public domain.",
    "source_note": "Paraphrased from James Madison, speech in the House of Representatives, June 8, 1789. Public domain.",
}
QUESTIONS.append(saq(90, 2, ["2.B", "3.A"], ["PCE", "NAT"], "causation", 3, SAQ90_STIM,
    [part("a", "Identify ONE protection Madison proposed in the speech.",
          "One protection Madison proposed was trial by jury, which the Bill of Rights later guaranteed in criminal cases. He also named freedom of conscience, freedom of speech, and freedom of the press as rights the amendments should guard.",
          "Names one protection Madison proposed, such as freedom of conscience, speech, the press, or trial by jury.",
          "Naming a protection with no link to the speech, such as a power of Congress, does not earn the point."),
     part("b", "Explain ONE reason Madison gave for adding amendments to the Constitution.",
          "Madison said the amendments would give the government the confidence of the people. Many Americans doubted the new government because it contained no guard for their rights, and he argued that adding the amendments would quiet those fears.",
          "Explains one reason Madison gave, such as winning the people's confidence, quieting the fears of opponents, or guarding particular rights the Constitution had left unprotected.",
          "Saying only that Madison wanted amendments, without giving his reason, does not earn the point."),
     part("c", "Explain ONE limit of the speech as evidence about how the amendments were received.",
          "The speech shows what Madison wanted, not what the states decided, and the amendments still needed ratification by three-fourths of the states. Madison was also speaking to the House, trying to win its support, so his words show his case for amendments rather than the outcome.",
          "Explains one limit of the speech as evidence, such as that it shows Madison's view rather than the states' votes, that it predates ratification, or that it was written to persuade the House.",
          "Saying only that one speech cannot show everything, with no specific limit, does not earn the point.")],
    gnd([BARRONS_39, STEPS_BOR, PRIN_NEW],
        ["James Madison, speech in the House of Representatives, June 8, 1789"]),
    "original; stimulus paraphrased from James Madison, speech in the House of Representatives, June 8, 1789, public domain."))

# ---- SAQ 0091 (slot 3, non-text image) ----
SAQ91_STIM = {
    "type": "image",
    "text": "The drawing, titled \u201cThe Capitol in 1800,\u201d shows the north wing of the United States Capitol in Washington, taken from an advanced proof of plate 38 in Glenn Brown\u2019s History of the United States Capitol. The building stands nearly alone on open ground, with a small cluster of low buildings at the left and two tiny figures for scale.",
    "source": "The Capitol in 1800, from an advanced proof of plate 38, History of the United States Capitol by Glenn Brown. Library of Congress. Public domain.",
    "rights": "Public domain.",
    "source_note": "The Capitol in 1800, from Glenn Brown, History of the United States Capitol, plate 38, Library of Congress. Public domain.",
}
SAQ91_FIG = [{"id": "fig-apush-saq-0091", "file": "u3/capitol-in-1800-glenn-brown.jpg",
              "caption": "The Capitol in 1800, from Glenn Brown\u2019s History of the United States Capitol",
              "alt": "Drawing of the north wing of the United States Capitol in 1800, a plain stone building standing nearly alone on open ground with a few low buildings at the left",
              "license": "Public domain",
              "source_url": CAP_FIG_URL}]
QUESTIONS.append(saq(91, 3, ["2.A", "3.A"], ["PCE", "GEO"], "continuity-change", 3, SAQ91_STIM,
    [part("a", "Identify ONE detail in the drawing that shows the building is the home of Congress.",
          "One detail is the title itself, \u201cThe Capitol in 1800,\u201d since the Capitol is the building where Congress meets. The large stone building with its two wings is the seat of the Senate and the House of Representatives.",
          "Names one detail showing the building is the home of Congress, such as the title \u201cThe Capitol,\u201d the size and form of the building, or its two wings for the two houses.",
          "Describing the building without connecting a detail to Congress does not earn the point."),
     part("b", "Explain ONE way the drawing reflects the Constitution's design for Congress.",
          "The drawing shows a single building with two wings, matching the Constitution's bicameral Congress of a Senate and a House of Representatives. Both houses meet under one roof, as Article I puts all legislative power in one Congress of two houses.",
          "Explains one way the drawing reflects the Constitution's design for Congress, such as the two wings for the two houses, the single building for one Congress, or the Capitol as the seat of the legislative branch.",
          "Saying only that Congress meets in the Capitol, without linking the drawing to the Constitution's design, does not earn the point."),
     part("c", "Explain ONE limit of the drawing as evidence about Congress in 1800.",
          "The drawing shows only the outside of one wing, not Congress at work, so it cannot show what the Senate or the House debated or decided. It is also a later rendering from Glenn Brown's history, not a view made in 1800, so it shows the building as the historian reconstructed it.",
          "Explains one limit of the drawing as evidence, such as that it shows only the building's outside, that it shows no session of Congress, or that it is a later rendering rather than a view made in 1800.",
          "Saying only that one drawing cannot show everything, with no specific limit, does not earn the point.")],
    gnd([BARRONS_39A, STEPS_CONV, PRIN_NEW],
        ["Glenn Brown, History of the United States Capitol, plate 38 (Library of Congress)"]),
    "original; stimulus viewed before writing \u2014 The Capitol in 1800, from Glenn Brown, History of the United States Capitol, plate 38, Library of Congress, public domain.",
    figures=SAQ91_FIG))

# ---- DBQ 0013 ----
DBQ_DOCS = [
    {"n": 1, "kind": "text", "date": "September 17, 1787",
     "title": "Preamble to the Constitution",
     "source": "Constitution of the United States, Preamble, signed September 17, 1787. Public domain.",
     "sourcing": "The opening words of the Constitution, stating the purposes the new government was meant to serve.",
     "text": "\u201cWe the People of the United States, in Order to form a more perfect Union, establish Justice, insure domestic Tranquility, provide for the common defence, promote the general Welfare, and secure the Blessings of Liberty to ourselves and our Posterity, do ordain and establish this Constitution for the United States of America.\u201d"},
    {"n": 2, "kind": "text", "date": "September 17, 1787",
     "title": "Constitution of the United States, Article I, Section 8",
     "source": "Constitution of the United States, Article I, Section 8, signed September 17, 1787. Public domain.",
     "sourcing": "The Constitution's own list of Congress's powers, showing how far the national government's reach extended.",
     "text": "\u201cThe Congress shall have Power To lay and collect Taxes, Duties, Imposts and Excises, to pay the Debts and provide for the common Defence and general Welfare of the United States; . . . To regulate Commerce with foreign Nations, and among the several States, and with the Indian Tribes; . . . To coin Money, regulate the Value thereof, and of foreign Coin; . . . To declare War, grant Letters of Marque and Reprisal, and make Rules concerning Captures on Land and Water; . . . To make all Laws which shall be necessary and proper for carrying into Execution the foregoing Powers.\u201d"},
    {"n": 3, "kind": "text", "date": "September 17, 1787",
     "title": "Constitution of the United States, Article VI",
     "source": "Constitution of the United States, Article VI, signed September 17, 1787. Public domain.",
     "sourcing": "The Constitution's own words on which law stands highest when laws clash.",
     "text": "\u201cThis Constitution, and the Laws of the United States which shall be made in Pursuance thereof; and all Treaties made, or which shall be made, under the Authority of the United States, shall be the supreme Law of the Land; and the Judges in every State shall be bound thereby, any Thing in the Constitution or Laws of any State to the Contrary notwithstanding.\u201d"},
    {"n": 4, "kind": "text", "date": "June 8, 1789",
     "title": "James Madison, Speech in the House of Representatives",
     "source": "Paraphrased from James Madison, speech in the House of Representatives, June 8, 1789. Public domain.",
     "sourcing": "Madison speaking to the House to win support for amendments, showing why he thought the Constitution needed them.",
     "text": "Paraphrase: Madison said that many who opposed the Constitution disliked it because it contained no guard for particular rights. He urged Congress to add amendments protecting freedom of conscience, freedom of speech, freedom of the press, and trial by jury, arguing that adding such amendments would give the government the confidence of the people and quiet the fears of those who doubted it."},
    {"n": 5, "kind": "text", "date": "Proposed September 25, 1789; ratified December 15, 1791",
     "title": "First Amendment",
     "source": "First Amendment to the Constitution, proposed September 25, 1789, ratified December 15, 1791. Public domain.",
     "sourcing": "The first of the amendments added to the Constitution, limiting what Congress may do.",
     "text": "\u201cCongress shall make no law respecting an establishment of religion, or prohibiting the free exercise thereof; or abridging the freedom of speech, or of the press; or the right of the people peaceably to assemble, and to petition the Government for a redress of grievances.\u201d"},
    {"n": 6, "kind": "text", "date": "Proposed September 25, 1789; ratified December 15, 1791",
     "title": "Tenth Amendment",
     "source": "Tenth Amendment to the Constitution, proposed September 25, 1789, ratified December 15, 1791. Public domain.",
     "sourcing": "The last amendment of the Bill of Rights, on the powers the states and the people kept.",
     "text": "\u201cThe powers not delegated to the United States by the Constitution, nor prohibited by it to the States, are reserved to the States respectively, or to the people.\u201d"},
    {"n": 7, "kind": "image", "date": "September 25, 1789",
     "title": "The Engrossed Bill of Rights",
     "source": "The engrossed Bill of Rights, proposed September 25, 1789, National Archives and Records Administration. Public domain.",
     "sourcing": "The page Congress sent to the states, showing twelve proposed articles where the Bill of Rights would later hold ten.",
     "figure": "u3/bill-of-rights-engrossed-1789.jpg",
     "text": "The page opens \u201cCongress of the United States, begun and held at the City of New York, on Wednesday the fourth of March, one thousand seven hundred and eighty nine.\u201d It records Congress resolving, with two-thirds of both houses concurring, to propose \u201cArticles in addition to, and Amendment of the Constitution,\u201d and twelve articles follow, headed \u201cArticle the first\u201d through \u201cArticle the twelfth.\u201d"},
]
DBQ_RUBRIC = [
    {"points": 1, "skill": "6.A",
     "criterion": "Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which the Constitution balanced power with liberty, with a clear line of reasoning.",
     "notEarned": "Restating the prompt with no claim about the extent does not earn the point."},
    {"points": 1, "skill": "4.B",
     "criterion": "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as the weaknesses of the Articles of Confederation, the fear of distant authority after British rule, or the demand for a bill of rights during ratification.",
     "notEarned": "A sentence of background with no link to the argument does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence from documents (first point): earns the point for describing the content of at least three documents relevant to the argument about how the Constitution balanced power with liberty.",
     "notEarned": "Quoting documents without describing what they show does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence from documents (second point): earns the point for using the content of at least six documents to support the argument, including documents showing both the powers the Constitution granted and the limits it set.",
     "notEarned": "Using fewer than six documents, or using six without tying them to the argument, does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence beyond the documents: earns the point for describing a specific relevant example not in the documents, such as the Article V amendment process, the president's veto and Congress's override, the life tenure of federal judges, or the December 15, 1791 ratification of the Bill of Rights.",
     "notEarned": "A vague reference to outside knowledge with no specific example does not earn the point."},
    {"points": 1, "skill": "3.B",
     "criterion": "Sourcing: earns the point for explaining how the audience, purpose, historical situation, or point of view of at least two documents shapes the argument, such as Madison speaking to persuade the House, the Preamble stating purposes rather than powers, or the engrossed page as the official proposal sent to the states.",
     "notEarned": "Naming a document's author without explaining how it shapes the argument does not earn the point."},
    {"points": 1, "skill": "6.D",
     "criterion": "Complexity: earns the point for a complex argument, such as qualifying the thesis by showing that the balance protected liberty for some while leaving slavery and the status of Native peoples unaddressed, or that the same document that limited power also made the national government far stronger than before.",
     "notEarned": "A second example with no qualification or weighing does not earn the point."},
]
DBQ_OUTLINE = (
    "Thesis: The Constitution balanced power with liberty to a great extent, because it gave the national government real power to act while binding it with divided powers, a supreme law that still left the states their own sphere, and a Bill of Rights that put named freedoms beyond the government's reach, though the balance left slavery and Native peoples outside its protection.\n"
    "Context: The Articles had left Congress unable to tax, raise troops, or stop disorders, and Americans still feared distant power after British rule, so the framers had to build a government strong enough to work and limited enough to trust.\n"
    "Power granted: Document 2 shows Congress given the powers to tax, regulate trade, coin money, and declare war, and Document 3 shows federal law made supreme over state law, so the new government could act where the Articles could not.\n"
    "Power divided: Document 1 lists the purposes the government must serve, and Document 6 reserves the powers not delegated to the states or the people, so the grant of power in Document 2 was bounded by a federal division.\n"
    "Liberty guarded: Document 5 bars Congress from establishing a church or abridging speech, press, assembly, and petition, and Document 4 shows Madison urging these amendments so the government would win the people's confidence.\n"
    "The proposal itself: Document 7 shows the twelve articles Congress sent to the states in 1789, of which ten were ratified by December 15, 1791, so the Bill of Rights was itself the product of the amendment process.\n"
    "Beyond the documents: The Article V amendment process, the president's veto with Congress's two-thirds override, and the life tenure of federal judges were further checks that kept any one branch from ruling alone.\n"
    "Complexity: The balance was real but partial, because the same Constitution that limited power also counted enslaved people for representation and protected the slave trade until 1808, so liberty was guarded for some while denied to others.")
DBQ = {
    "id": "apush-dbq-0013",
    "lesson": "apush-u3-l4",
    "type": "dbq",
    "pool": "practice",
    "unit": 3,
    "topics": ["3.9"],
    "skills": ["6.A", "6.B"],
    "themes": ["PCE", "NAT"],
    "reasoning": "causation",
    "difficulty": 4,
    "stimulus_set": None,
    "source": "original; documents viewed before writing \u2014 all pre-1930 public-domain sources.",
    "grounding": gnd([BARRONS_39, BARRONS_39F, STEPS_BOR, PRIN_NEW],
                     ["Constitution of the United States, Preamble, Article I, Section 8, and Article VI (September 17, 1787)",
                      "James Madison, speech in the House of Representatives, June 8, 1789",
                      "First and Tenth Amendments (proposed September 25, 1789; ratified December 15, 1791)",
                      "The engrossed Bill of Rights, proposed September 25, 1789"]),
    "status": "draft",
    "totalPoints": 7,
    "stimulus": {"kind": "mixed", "source_note": "Seven documents, 1787-1791. See documents."},
    "prompt": "Evaluate the extent to which the Constitution created a government that balanced power with liberty in the period 1787\u20131791.",
    "documents": DBQ_DOCS,
    "figures": [{"id": "fig-apush-dbq-0013", "file": "u3/bill-of-rights-engrossed-1789.jpg",
                 "caption": "The engrossed Bill of Rights, proposed September 25, 1789",
                 "alt": "Handwritten first page of the proposed amendments headed Congress of the United States, listing twelve articles and signed by Frederick Augustus Muhlenberg and John Adams",
                 "license": "Public domain", "source_url": BOR_FIG_URL}],
    "rubric": DBQ_RUBRIC,
    "modelOutline": DBQ_OUTLINE,
}
QUESTIONS.append(DBQ)

# ---- LEQ 0031 ----
LEQ_RUBRIC = [
    {"points": 1, "skill": "6.A",
     "criterion": "Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which separated powers and checks and balances kept any one branch from dominating the others, with a clear line of reasoning.",
     "notEarned": "Restating the prompt with no claim about the extent does not earn the point."},
    {"points": 1, "skill": "4.B",
     "criterion": "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as the fear of distant authority after British rule, the weaknesses of the Articles of Confederation, or the demand for limits on power during ratification.",
     "notEarned": "A sentence of background with no link to the argument, or background from a later century, does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence (first point): earns the point for describing specific and relevant examples of the checks the Constitution placed on each branch, such as the veto and the override, the Senate's advice and consent, or the life tenure of federal judges.",
     "notEarned": "General statements with no specific example do not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence (second point): earns the point for describing specific and relevant examples of the branches contesting power in the period, such as Congress debating the national bank, the Senate's role in treaties, or the courts' place under the Judiciary Act of 1789.",
     "notEarned": "Repeating the same example, or naming a branch with no specific detail, does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Analysis and reasoning: earns the point for explaining how the evidence shows the checks working or failing, linking the design of the branches to what actually happened rather than listing them.",
     "notEarned": "Listing checks on each branch with no explanation of how they worked in practice does not earn the point."},
    {"points": 1, "skill": "6.D",
     "criterion": "Analysis and reasoning (complexity): earns the point for a complex argument, such as qualifying the thesis by showing that the system channeled conflict into institutions without ending it, as in the fierce partisan fights of the 1790s, or that the presidency grew through Washington's precedents even inside the checks.",
     "notEarned": "A second example with no qualification or weighing does not earn the point."},
]
LEQ_OUTLINE = (
    "Thesis: The system of separated powers and checks and balances kept any one branch from dominating the others to a great extent, because each branch held a weapon against the others and each needed the others to act, though the system channeled conflict into the institutions rather than ending it.\n"
    "Context: The framers wrote after British rule, when Americans feared distant and unchecked power, and after the Articles, when a government too weak to act had failed, so they built a government strong enough to govern and divided enough to be checked.\n"
    "Checks on Congress: The president could veto a bill, and only a two-thirds vote of both houses could override the veto, so Congress could not legislate alone and the president could not legislate at all.\n"
    "Checks on the president: The Senate had to consent to treaties and to appointments of ambassadors and judges, and the House could impeach and the Senate try a president, so the executive answered to the legislature.\n"
    "Checks on the courts: Judges held office during good behaviour with pay that could not be cut, so they could rule against the other branches, while Congress set the lower courts and could impeach a judge.\n"
    "The system at work: In the 1790s the branches contested power openly, as in the debate over the national bank and the Senate's part in treaties, and each fight ran through the checks rather than around them.\n"
    "Complexity: The checks held, but they did not stop fierce partisan struggle, and the presidency grew through Washington's precedents, so the system limited domination without removing rivalry.")
LEQ = {
    "id": "apush-leq-0031",
    "lesson": "apush-u3-l4",
    "type": "leq",
    "pool": "practice",
    "unit": 3,
    "topics": ["3.9"],
    "skills": ["6.A", "6.B"],
    "themes": ["PCE", "NAT"],
    "reasoning": "causation",
    "difficulty": 4,
    "stimulus_set": None,
    "source": "original; prompt written for this topic",
    "grounding": gnd([BARRONS_39A, STEPS_CONV, PRIN_NEW],
                     ["Constitution of the United States, Articles I, II, and III (September 17, 1787)"]),
    "status": "draft",
    "totalPoints": 6,
    "stimulus": {"kind": "none", "source_note": "No stimulus; LEQ prompt only."},
    "prompt": "Evaluate the extent to which the Constitution\u2019s system of separated powers and checks and balances prevented any single branch of the national government from dominating the others in the period 1787\u20131800.",
    "rubric": LEQ_RUBRIC,
    "modelOutline": LEQ_OUTLINE,
}
QUESTIONS.append(LEQ)

# ---- Self-checks ----
BANNED = [r"\btrap\b", r"\btraps\b", r"trick question", r"\bgotcha\b",
          r"fall for", r"designed to catch", r"don't be fooled", r"watch out for"]
def words(s):
    return len(str(s).split())

problems = []
mcqs = [q for q in QUESTIONS if q["type"] == "mcq"]
for q in mcqs:
    qid = q["id"]
    g = q["rationales"]["general"]
    gw = words(g)
    if not (60 <= gw <= 120):
        problems.append(f"{qid}: general note {gw} words (want 60-120)")
    if "Remember:" not in g:
        problems.append(f"{qid}: general lacks Remember:")
    qw = words(q["stem"]) + sum(words(o["text"]) for o in q["options"]) + words(q["stimulus"].get("text", ""))
    if gw > qw:
        problems.append(f"{qid}: general {gw}w longer than question {qw}w")
    key = q["answerKey"]
    kn = q["rationales"][key]
    ns = len([x for x in re.split(r"[.!?]\s+", kn.strip()) if x.strip()])
    if not (1 <= ns <= 3):
        problems.append(f"{qid}: key note {ns} sentences (want 1-3)")
    for k in "ABCD":
        r = q["rationales"][k]
        if len(r.split("\n")) > 2:
            problems.append(f"{qid}: rationale {k} over 2 lines")
        if len(r.strip()) < 25:
            problems.append(f"{qid}: rationale {k} too short")
    counts = {o["key"]: words(o["text"]) for o in q["options"]}
    kmax = max(v for k, v in counts.items() if k != key)
    if counts[key] > kmax + 1:
        problems.append(f"{qid}: keyed option longest by {counts[key]-kmax} words {counts}")
    for o in q["options"]:
        if len(o["text"].split()) == 0:
            problems.append(f"{qid}: empty option {o['key']}")
    if re.search(r"\bNOT\b|\bEXCEPT\b", q["stem"]):
        problems.append(f"{qid}: stem uses NOT/EXCEPT phrasing")
    for field in [q["stem"], g] + [o["text"] for o in q["options"]] + [o.get("misconception", "") for o in q["options"]] + list(q["rationales"].values()):
        for pat in BANNED:
            if re.search(pat, field, re.I):
                problems.append(f"{qid}: banned phrase {pat!r}")
    for blk in re.split(r"\n\s*\n|\n", g):
        if words(blk) > 90:
            problems.append(f"{qid}: general block over 90 words")
for q in QUESTIONS:
    if q["type"] == "saq":
        for p in q["parts"]:
            ns = len([x for x in re.split(r"[.!?]\s+", p["modelAnswer"].strip()) if x.strip()])
            if not (2 <= ns <= 4):
                problems.append(f"{q['id']} part {p['part']}: modelAnswer {ns} sentences (want 2-4)")
    if q["type"] in ("dbq", "leq"):
        for i, blk in enumerate(q["modelOutline"].split("\n")):
            if words(blk) > 90:
                problems.append(f"{q['id']}: modelOutline paragraph {i} is {words(blk)} words (max 90)")
    for f in list(q.get("figures") or []):
        path = os.path.join(os.path.expanduser("~/workspace/apush/assets/images"), f["file"])
        if not os.path.isfile(path):
            problems.append(f"{q['id']}: figure file missing {f['file']}")
        if len(f["caption"].split()) > 35:
            problems.append(f"{q['id']}: caption over 35 words")
        if len(f["alt"]) < 20:
            problems.append(f"{q['id']}: alt too short")

print(f"topic 3.9: {len(QUESTIONS)} questions "
      f"({len(mcqs)} MCQ, {sum(1 for q in QUESTIONS if q['type']=='saq')} SAQ, "
      f"{sum(1 for q in QUESTIONS if q['type']=='dbq')} DBQ, "
      f"{sum(1 for q in QUESTIONS if q['type']=='leq')} LEQ)")
print("difficulty:", dict(sorted(Counter(q['difficulty'] for q in mcqs).items())))
print("keys:", dict(sorted(Counter(q['answerKey'] for q in mcqs).items())))
print("test MCQ:", sorted(q['id'] for q in mcqs if q['pool'] == 'test'))
sets = Counter(q['stimulus_set'] for q in mcqs)
print("sets:", dict(sorted(sets.items())))
if problems:
    print(f"{len(problems)} SELF-CHECK PROBLEMS:")
    for p in problems:
        print("  -", p)
    sys.exit(1)
print("self-checks pass; writing files")
for q in QUESTIONS:
    path = os.path.join(QDIR, q["id"] + ".json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(q, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
print("wrote", len(QUESTIONS), "files")
