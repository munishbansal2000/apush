#!/usr/bin/env python3
"""Writer for APUSH Unit 5, Topic 5.11 'Failure of Reconstruction'.
Writes 36 MCQ (1537-1572), 2 SAQ (0164-0165), 2 DBQ (0049-0050), 1 LEQ (0054)
as draft question JSON files, then self-checks word counts, key balance,
difficulty split, and the longest-option rule.
"""
import json, os, re, sys
from collections import Counter

QDIR = os.path.expanduser("~/workspace/apush/build/passmaster/questions")
GROUNDING = {"books": [
    {"book": "barrons-2027", "chapter": "Chapter 7", "section": "Topic 5.11 Failure of Reconstruction"},
    {"book": "5steps-2024", "chapter": "Chapter 16", "section": "Era of Reconstruction (1865\u20131877)"},
    {"book": "princeton-25e", "chapter": "Chapter 9", "section": "Unit 5: Toward the Civil War and Reconstruction (1844\u20131877)"},
]}
LESSON = "apush-u5-l5"

def mcq(num, pool, diff, key, skills, themes, reasoning, stim, stim_set, stem,
        options, rationales, general, primary_sources, figures=None):
    """options: list of (key, text, misconception-or-None)."""
    opts = []
    for k, text, misc in options:
        o = {"key": k, "text": text}
        if misc:
            o["misconception"] = misc
        opts.append(o)
    r = dict(rationales)
    r["general"] = general
    q = {
        "id": f"apush-mcq-{num:04d}", "type": "mcq", "unit": 5,
        "topics": ["5.11"], "lesson": LESSON, "status": "draft", "pool": pool,
        "difficulty": diff, "answerKey": key, "skills": skills, "themes": themes,
        "reasoning": reasoning, "grounding": dict(GROUNDING),
        "stimulus": stim, "stimulus_set": stim_set,
        "source": "original; stimulus as noted in stimulus.source_note",
        "stem": stem, "options": opts, "rationales": r,
    }
    q["grounding"]["primary_sources"] = primary_sources
    if figures:
        if figures: q["figures"] = figures
    return q

def fig(qnum, kind, file, caption, alt, source_url, license_="Public domain"):
    return {"id": f"fig-apush-{kind}-{qnum:04d}", "file": file, "caption": caption,
            "alt": alt, "source_url": source_url, "license": license_}

NAST_FILE = "u5/5s24-exam2-mcq-17.jpg"
NAST_URL = "https://upload.wikimedia.org/wikipedia/commons/4/45/The_Union_as_it_was_The_lost_cause%2C_worse_than_slavery_-_-_Th._Nast._LCCN2001696840.jpg"
NAST_CAPTION = "Thomas Nast, \u201cThe Union as It Was \u2014 The Lost Cause, Worse than Slavery,\u201d Harper\u2019s Weekly, October 24, 1874"
NAST_ALT = "Nast cartoon from 1874: a White League man and a hooded Klansman shake hands over a shield showing a grieving Black family, with a lynched man and a burning schoolhouse behind them"

QUESTIONS = []

# ---------------------------------------------------------------- Set 1: Washington
WASH_TEXT = ("\u201c\u2026some man who seemed to be a stranger (a United States officer, I presume) made a little speech "
    "and then read a rather long paper\u2014the Emancipation Proclamation, I think. After the reading we were told that we were all free, "
    "and could go when and where we pleased. My mother, who was standing by my side, leaned over and kissed her children, while tears of joy "
    "ran down her cheeks. She explained to us what it all meant, that this was the day for which she had been so long praying, but fearing "
    "that she would never live to see.\u201d\n\n\u2014Booker T. Washington, Up From Slavery: An Autobiography (1901), Chapter 1")
WASH_STIM = {"kind": "text", "text": WASH_TEXT,
    "source_note": "Booker T. Washington, Up From Slavery: An Autobiography (1901), Chapter 1, \u201cA Slave Among Slaves.\u201d Public domain (Project Gutenberg eBook #2376). Wording verified against the Gutenberg text; the excerpt begins mid-sentence, marked with a leading ellipsis."}
WASH_SRC = ["Booker T. Washington, Up From Slavery: An Autobiography (1901), Chapter 1"]

QUESTIONS.append(mcq(1537, "practice", 3, "C", ["3.D", "1.A"], ["SOC", "PCE"], "continuity-change",
    WASH_STIM, "washington-emancipation",
    "Which of the following developments from 1863 to 1900 could best be used to challenge the picture of freedom in Washington\u2019s account?",
    [("A", "The passage of the Military Reconstruction Act in 1867.",
      "Background: the Act put the Army behind enforcing the new amendments, a gain for Black rights rather than a limit on freedom."),
     ("B", "The creation of the Freedmen\u2019s Bureau in 1865.",
      "Background: the Bureau gave freedpeople food, schools, and work, which helped freedom rather than limiting it."),
     ("C", "The spread of sharecropping across the South.", None),
     ("D", "The passage of the Enforcement Acts in 1870 and 1871.",
      "Background: the Enforcement Acts used federal power against the Ku Klux Klan to protect Black voters, a defense of freedom rather than a limit.")],
    {"A": "Background: the Military Reconstruction Act put the Army behind the new amendments, which strengthened Black rights rather than limiting them.",
     "B": "Background: the Freedmen\u2019s Bureau gave freedpeople food, schools, and work, which helped freedom rather than limiting it.",
     "C": "Sharecropping tied freed families to a landowner\u2019s fields and to debt at the plantation store. A family that could not leave until its debts were settled was free on paper and bound in practice, which cuts against the joy of the day Washington describes.",
     "D": "Background: the Enforcement Acts used federal power against the Ku Klux Klan to protect Black voters, which defended freedom rather than limiting it."},
    "1. Washington remembers freedom arriving as a gift announced by a stranger, with his mother\u2019s tears of joy.\n2. Background: the question asks what later fact undercuts that picture of freedom fully won.\n3. Sharecropping kept freed families working the same land under debt, so leaving was often impossible in practice.\n4. The other choices all strengthened freedom: military enforcement, the Bureau\u2019s aid, and the Enforcement Acts.\nRemember: a celebration of freedom and the limits on freedom can both be true, and the limit is the stronger challenge.",
    WASH_SRC))

QUESTIONS.append(mcq(1538, "practice", 2, "B", ["2.A"], ["SOC"], "causation",
    WASH_STIM, "washington-emancipation",
    "Washington\u2019s account best supports which of the following conclusions about emancipation?",
    [("A", "Enslaved people had organized a revolt to free themselves.",
      "The passage shows freedom announced by an officer reading a paper, not won by a revolt."),
     ("B", "For enslaved people, freedom arrived as news from a stranger.", None),
     ("C", "Washington\u2019s mother had expected to live to see freedom.",
      "The passage says his mother feared she would never live to see the day."),
     ("D", "Freedom meant that formerly enslaved families immediately owned land.",
      "Background: the passage says nothing about land, and most freed families owned no land.")],
    {"A": "The passage shows freedom announced by an officer reading a paper, not won by a revolt.",
     "B": "Washington remembers a stranger reading a paper, then the words that they were free and could go where they pleased. Freedom came to his family as an announcement, not as something they seized that day.",
     "C": "The passage says his mother feared she would never live to see the day, so she did not expect it.",
     "D": "Background: the passage says nothing about land, and most freed families owned no land."},
    "1. Washington names the moment exactly: a stranger, a little speech, a long paper read aloud.\n2. Then came the words that they were all free and could go when and where they pleased.\n3. His mother\u2019s tears show how much the news meant, and how little warning it came with.\n4. Nothing in the passage shows a revolt, a land grant, or a confident expectation.\nRemember: for many enslaved people, freedom began as news from someone else, not as an act of their own.",
    WASH_SRC))

QUESTIONS.append(mcq(1539, "practice", 4, "D", ["5.A", "6.B"], ["SOC", "ARC"], "continuity-change",
    WASH_STIM, "washington-emancipation",
    "Washington wrote his memoir in 1901, looking back on the day of emancipation. Which of the following best explains why his memory of joy and the later history of Reconstruction can both be true?",
    [("A", "The Emancipation Proclamation freed enslaved people in every state at once.",
      "Background: the Proclamation applied only to Confederate-held territory, not to the border states."),
     ("B", "The Thirteenth Amendment was ratified before the Proclamation was read.",
      "Background: the amendment came in December 1865, after the Proclamation of January 1863."),
     ("C", "Washington\u2019s family left Virginia for Kansas in 1879.",
      "Background: Washington went to Hampton Institute in Virginia, not to Kansas with the Exodusters."),
     ("D", "Emancipation ended slavery, but not the question of what freedom would mean.", None)],
    {"A": "Background: the Proclamation applied only to Confederate-held territory, not to the border states.",
     "B": "Background: the Thirteenth Amendment came in December 1865, after the Proclamation of January 1863.",
     "C": "Background: Washington went to Hampton Institute in Virginia, not to Kansas with the Exodusters.",
     "D": "The joy was real: slavery was over and the family was free. But freedom\u2019s meaning \u2014 land, wages, voting, safety \u2014 was still fought over for decades, so a joyful memory and a hard history fit together."},
    "1. Washington\u2019s joy is about one day: the day his family learned they were free.\n2. Background: the decades after that day decided what freedom would mean in work, voting, and safety.\n3. Those decades brought sharecropping, violence, and laws that narrowed Black rights.\n4. A true memory of joy and a true history of limits describe two different things.\nRemember: an event can be real and wonderful while its promise stays unfinished.",
    WASH_SRC))

# ---------------------------------------------------------------- Set 2: Nast cartoon
NAST_TEXT = ("Thomas Nast\u2019s cartoon \u201cThe Union as It Was \u2014 The Lost Cause, Worse than Slavery,\u201d Harper\u2019s Weekly, October 24, 1874. "
    "A man marked \u201cWhite League,\u201d a rifle on his back, shakes hands with a hooded Klansman marked \u201cK.K.\u201d over a shield. Above them an eagle carries "
    "the words \u201cThe Union as It Was\u201d and \u201cThis Is a White Man\u2019s Government.\u201d Inside the shield, a Black mother and father crouch over their baby in grief, "
    "while behind them a freedman hangs from a tree and a schoolhouse burns. A child\u2019s primer lies dropped on the ground.")
NAST_STIM = {"kind": "image", "text": NAST_TEXT,
    "source_note": "Thomas Nast, \u201cThe Union as It Was \u2014 The Lost Cause, Worse than Slavery,\u201d Harper\u2019s Weekly, October 24, 1874, p. 878 (Library of Congress, LCCN2001696840). Public domain. Image viewed before writing; details described from the image itself."}
NAST_SRC = ["Thomas Nast, \u201cThe Union as It Was \u2014 The Lost Cause, Worse than Slavery,\u201d Harper\u2019s Weekly, October 24, 1874"]

def nast_fig(n):
    return [fig(n, "mcq", NAST_FILE, NAST_CAPTION, NAST_ALT, NAST_URL)]

QUESTIONS.append(mcq(1540, "practice", 3, "A", ["3.A"], ["PCE", "SOC"], "causation",
    NAST_STIM, "nast-lost-cause",
    "Nast\u2019s cartoon most directly argues that",
    [("A", "white terrorist groups were undoing Reconstruction by violence.", None),
     ("B", "the federal government had already withdrawn its troops from the South.",
      "Background: federal troops stayed in the South until 1877, three years after the cartoon."),
     ("C", "Black Southerners welcomed the return of Democratic rule.",
      "The grieving family at the center shows fear, not welcome."),
     ("D", "the White League and the Ku Klux Klan were enemies of each other.",
      "The two men shake hands, so the cartoon shows them as partners, not enemies.")],
    {"A": "The White League man and the Klansman clasp hands over a grieving Black family, with a lynching and a burning schoolhouse behind them. Nast shows two violent groups working together to crush the freedom Reconstruction promised.",
     "B": "Background: federal troops stayed in the South until 1877, three years after the cartoon.",
     "C": "The grieving family at the center shows fear, not welcome.",
     "D": "The two men shake hands, so the cartoon shows them as partners, not enemies."},
    "1. The handshake is the cartoon\u2019s center: the White League and the Klan join hands.\n2. Above them the eagle proclaims a white man\u2019s government, and below them a Black family grieves.\n3. Behind the family, a man hangs from a tree and a schoolhouse burns.\n4. Nast is not reporting a single crime; he is showing a system of terror at work.\nRemember: a cartoon\u2019s handshake can name an alliance that words alone would take a paragraph to prove.",
    NAST_SRC, figures=nast_fig(1540)))

QUESTIONS.append(mcq(1541, "test", 4, "C", ["3.B", "1.A"], ["PCE", "SOC"], "causation",
    NAST_STIM, "nast-lost-cause",
    "The cartoon calls the scene \u201cworse than slavery.\u201d Which of the following best explains what Nast meant?",
    [("A", "Slavery had given Black families more protection than freedom did.",
      "Nast is not praising slavery; he is saying the terror after emancipation betrayed freedom\u2019s promise."),
     ("B", "The federal government had re-enslaved Black Southerners by law.",
      "Background: no federal law re-enslaved anyone; the Fourteenth and Fifteenth Amendments still stood."),
     ("C", "Freedom\u2019s promise was being destroyed by murder and intimidation.", None),
     ("D", "Black Southerners preferred slavery to the sharecropping system.",
      "The cartoon shows a family in terror, not a family choosing slavery.")],
    {"A": "Nast is not praising slavery; he is saying the terror after emancipation betrayed freedom\u2019s promise.",
     "B": "Background: no federal law re-enslaved anyone; the Fourteenth and Fifteenth Amendments still stood.",
     "C": "Under slavery, Black families suffered bondage; after emancipation, Nast shows them facing lynching, a burning school, and armed men who mean to rule by fear. The \u201cworse\u201d is that freedom itself was being murdered.",
     "D": "The cartoon shows a family in terror, not a family choosing slavery."},
    "1. The words \u201cworse than slavery\u201d sit over a skull, so Nast is measuring a new horror.\n2. Under slavery the evil was bondage; here the evil is murder aimed at free people.\n3. The lynching, the burning school, and the armed handshake all attack freedom itself.\n4. Nast\u2019s point is that a freedom no one will defend can be worse than the bondage it replaced.\nRemember: a cartoon\u2019s harshest phrase is usually aimed at the betrayal, not at the thing betrayed.",
    NAST_SRC, figures=nast_fig(1541)))

QUESTIONS.append(mcq(1542, "practice", 3, "B", ["2.A"], ["SOC", "ARC"], "causation",
    NAST_STIM, "nast-lost-cause",
    "The burning schoolhouse and the dropped primer in the cartoon most directly show that the attackers were targeting",
    [("A", "the federal troops stationed in Southern cities.",
      "No soldiers appear in the cartoon; the victims are a Black family."),
     ("B", "Black education and the chance to rise through learning.", None),
     ("C", "the Republican Party\u2019s campaign funds in the South.",
      "The burning building is labeled \u201cSchool House,\u201d not a party office."),
     ("D", "the railroads that carried freedpeople out of the South.",
      "Background: no railroad appears in the cartoon, and the Exoduster migration came later, in 1879.")],
    {"A": "No soldiers appear in the cartoon; the victims are a Black family.",
     "B": "The schoolhouse burns while a child\u2019s alphabet primer lies dropped in the dirt. Nast shows the attackers striking at Black schooling itself, the path freed families hoped would lift their children.",
     "C": "The burning building is labeled \u201cSchool House,\u201d not a party office.",
     "D": "Background: no railroad appears in the cartoon, and the Exoduster migration came later, in 1879."},
    "1. Nast labels the burning building plainly: \u201cSchool House.\u201d\n2. The primer on the ground is a child\u2019s first book, dropped in flight.\n3. Schools were where freed families put their hopes for the next generation.\n4. Burning a school says the attackers feared Black learning as much as Black voting.\nRemember: in a cartoon, a small labeled object often carries the whole argument.",
    NAST_SRC, figures=nast_fig(1542)))

# ---------------------------------------------------------------- Set 3: Slaughter-House
SL_TEXT = ("\u201cIt is quite clear, then, that there is a citizenship of the United States, and a citizenship of a State, which are distinct from each other, "
    "and which depend upon different characteristics or circumstances in the individual. . . . it is only the former which are placed by this clause under the "
    "protection of the Federal Constitution, and that the latter, whatever they may be, are not intended to have any additional protection by this paragraph "
    "of the amendment.\u201d\n\n\u2014Justice Samuel F. Miller, majority opinion, Slaughter-House Cases, 1873")
SL_STIM = {"kind": "text", "text": SL_TEXT,
    "source_note": "Slaughter-House Cases, 83 U.S. 36 (1873), majority opinion of Justice Samuel F. Miller. Public domain (U.S. Supreme Court opinion; text verified against the National Constitution Center excerpt and Cornell LII). Ellipses mark omissions inside the passage."}
SL_SRC = ["Slaughter-House Cases, 83 U.S. 36 (1873), majority opinion of Justice Samuel F. Miller"]

QUESTIONS.append(mcq(1543, "practice", 4, "D", ["1.B", "3.C"], ["PCE"], "causation",
    SL_STIM, "slaughter-house",
    "The Court\u2019s distinction between the two kinds of citizenship most directly meant that",
    [("A", "states could no longer define citizenship at all.",
      "The ruling left state citizenship in the states\u2019 hands; that is the point of the distinction."),
     ("B", "the Fourteenth Amendment protected every right a citizen held.",
      "The Court said the opposite: only federal rights got the amendment\u2019s protection."),
     ("C", "the federal government could enforce the Bill of Rights against the states.",
      "Background: the Court refused to nationalize the Bill of Rights; that came much later."),
     ("D", "most everyday rights were left to the states, beyond federal protection.", None)],
    {"A": "The ruling left state citizenship in the states\u2019 hands; that is the point of the distinction.",
     "B": "The Court said the opposite: only federal rights got the amendment\u2019s protection.",
     "C": "Background: the Court refused to nationalize the Bill of Rights; that came much later.",
     "D": "Miller split citizenship in two and put only the small set of federal rights under the amendment\u2019s shield. Everyday rights, the ones state laws touched, stayed with the states, so the amendment could not reach them."},
    "1. Miller draws a sharp line: citizenship of the United States is one thing, citizenship of a State another.\n2. Only the first kind, he says, sits under the Federal Constitution\u2019s protection.\n3. The second kind, the one that covers most of daily life, gets no new protection.\n4. So a state law that touched everyday rights could stand, even after the amendment.\nRemember: when a court splits one idea into two, ask which half carries the protection.",
    SL_SRC))

QUESTIONS.append(mcq(1544, "practice", 3, "A", ["4.A"], ["PCE", "SOC"], "causation",
    SL_STIM, "slaughter-house",
    "Which of the following later developments best shows the effect of the Slaughter-House ruling on Reconstruction?",
    [("A", "Southern states passed Jim Crow laws the federal courts left standing.", None),
     ("B", "Congress passed the Reconstruction Acts to put the South under military rule.",
      "Background: the Reconstruction Acts came in 1867, six years before the ruling."),
     ("C", "The Freedmen\u2019s Bureau built schools across the South.",
      "Background: the Bureau\u2019s schools came in the 1860s, before the ruling narrowed the amendment."),
     ("D", "The Fifteenth Amendment gave Black men the vote.",
      "Background: the amendment was ratified in 1870, three years before the ruling.")],
    {"A": "By reading the Privileges or Immunities Clause narrowly, the Court left state laws largely alone. Southern legislatures then wrote segregation into law, and the federal courts mostly let those laws stand.",
     "B": "Background: the Reconstruction Acts came in 1867, six years before the ruling.",
     "C": "Background: the Freedmen\u2019s Bureau built its schools in the 1860s, before the ruling narrowed the amendment.",
     "D": "Background: the Fifteenth Amendment was ratified in 1870, three years before the ruling."},
    "1. The ruling took the Privileges or Immunities Clause, the amendment\u2019s broad shield, and made it narrow.\n2. Background: state laws on daily life, from schools to railroads, were left to the states.\n3. Southern legislatures used that opening to write segregation into law.\n4. The federal courts, following Miller\u2019s lead, mostly refused to strike those laws down.\nRemember: a narrow reading of one clause can open a wide road for the laws it no longer blocks.",
    SL_SRC))

QUESTIONS.append(mcq(1545, "practice", 4, "B", ["3.C", "5.A"], ["PCE"], "causation",
    SL_STIM, "slaughter-house",
    "The butchers who brought the case argued that Louisiana\u2019s slaughterhouse monopoly violated their rights. The Court\u2019s answer mattered for Reconstruction mainly because",
    [("A", "it upheld the Louisiana legislature\u2019s power to regulate business.",
      "The business ruling is the case\u2019s surface; its lasting effect was the narrow reading of the Fourteenth Amendment."),
     ("B", "it narrowed the Fourteenth Amendment for later civil rights cases.", None),
     ("C", "it struck down the Fourteenth Amendment as unconstitutional.",
      "The Court upheld the amendment; it narrowed what the amendment protected."),
     ("D", "it ordered Louisiana to end its Reconstruction government.",
      "Background: the Court did no such thing; Louisiana\u2019s Reconstruction government fell later, by politics.")],
    {"A": "The business ruling is the case\u2019s surface; its lasting effect was the narrow reading of the Fourteenth Amendment.",
     "B": "The case was about butchers, but Miller\u2019s reasoning about citizenship became the tool later courts used to turn away civil rights claims. A business dispute ended up shrinking the amendment meant to protect freedpeople.",
     "C": "The Court upheld the amendment; it narrowed what the amendment protected.",
     "D": "Background: the Court did no such thing; Louisiana\u2019s Reconstruction government fell later, by politics."},
    "1. The butchers were white tradesmen fighting a monopoly, not freedpeople fighting for rights.\n2. But Miller answered them by defining the Fourteenth Amendment\u2019s reach.\n3. His narrow definition became the rule later courts quoted when civil rights claims came before them.\n4. So a case about meat markets ended up shrinking the amendment that guarded freedom.\nRemember: the most important part of a case is often not the dispute that started it.",
    SL_SRC))

# ---------------------------------------------------------------- Set 4: Cruikshank / Reese
CR_TEXT = ("\u201cThe fourteenth amendment prohibits a State from depriving any person of life, liberty, or property, without due process of law; but this adds "
    "nothing to the rights of one citizen as against another. . . . The fourteenth amendment prohibits a State from denying to any person within its jurisdiction "
    "the equal protection of the laws; but this provision does not, any more than the one which precedes it, and which we have just considered, add any thing "
    "to the rights which one citizen has under the Constitution against another.\u201d\n\n\u2014Chief Justice Morrison Waite, majority opinion, United States v. Cruikshank, 1876")
CR_STIM = {"kind": "text", "text": CR_TEXT,
    "source_note": "United States v. Cruikshank, 92 U.S. 542 (1876), majority opinion of Chief Justice Morrison Waite. Public domain (U.S. Supreme Court opinion; text verified against Cornell LII). Ellipses mark omissions inside the passage."}
CR_SRC = ["United States v. Cruikshank, 92 U.S. 542 (1876), majority opinion of Chief Justice Morrison Waite",
          "United States v. Reese, 92 U.S. 214 (1876), majority opinion of Chief Justice Morrison Waite"]

QUESTIONS.append(mcq(1546, "test", 4, "A", ["1.B"], ["PCE"], "causation",
    CR_STIM, "cruikshank-reese",
    "Waite\u2019s reasoning most directly meant that the federal government could NOT",
    [("A", "prosecute private citizens for violating another citizen\u2019s rights.", None),
     ("B", "enforce the Fourteenth Amendment against a state law.",
      "Waite says the amendment does restrain states; the limit is on reaching private acts."),
     ("C", "use federal troops to keep order in the South.",
      "Background: the ruling was about criminal prosecutions, not about the Army\u2019s presence."),
     ("D", "pass any law about voting rights.",
      "Background: the Fifteenth Amendment still let Congress punish race-based denial of the vote by officials.")],
    {"A": "Waite reads the amendment as a limit on states, not on private people. When a mob attacked Black citizens, the federal government could not step in; only the state could, and the state would not.",
     "B": "Waite says the amendment does restrain states; the limit is on reaching private acts.",
     "C": "Background: the ruling was about criminal prosecutions, not about the Army\u2019s presence.",
     "D": "Background: the Fifteenth Amendment still let Congress punish race-based denial of the vote by officials."},
    "1. Waite reads the amendment twice, and twice he stresses the same word: a State.\n2. The amendment stops a state from depriving a person of life, liberty, or property.\n3. But it adds nothing, he says, to the rights of one citizen as against another.\n4. So when private men attacked Black citizens, the federal courthouse door was shut.\nRemember: an amendment that binds only the government leaves private violence to the very state that looks away.",
    CR_SRC))

QUESTIONS.append(mcq(1547, "practice", 3, "C", ["2.A", "3.D"], ["PCE", "SOC"], "causation",
    CR_STIM, "cruikshank-reese",
    "The Cruikshank decision came after the Colfax Massacre, in which white attackers killed Black defenders of a Louisiana courthouse. The decision\u2019s most important result for Reconstruction was that",
    [("A", "the attackers were all convicted in federal court.",
      "Background: the Court overturned the convictions, so the attackers went free."),
     ("B", "Louisiana\u2019s Republican government gained new federal protection.",
      "The ruling pulled federal protection away, leaving the state government exposed."),
     ("C", "white violence against Black voters largely escaped federal punishment.", None),
     ("D", "Congress immediately passed a stronger Enforcement Act.",
      "Background: Congress passed no stronger act; enforcement faded after the ruling.")],
    {"A": "Background: the Court overturned the convictions, so the attackers went free.",
     "B": "The ruling pulled federal protection away, leaving the state government exposed.",
     "C": "The Court threw out the federal convictions, ruling that private violence was a state matter. With the states unwilling to prosecute, white attackers learned that terror against Black voters would go unpunished.",
     "D": "Background: Congress passed no stronger act; enforcement faded after the ruling."},
    "1. Background: at Colfax in 1873, white attackers killed more than 100 Black men defending a courthouse.\n2. Federal prosecutors convicted some of the attackers under the Enforcement Act.\n3. Waite\u2019s Court threw those convictions out: the amendment binds states, not private men.\n4. The message to every armed group in the South was plain: the federal government could not touch you.\nRemember: when a court frees the attackers, it teaches the next attackers that they are safe.",
    CR_SRC))

QUESTIONS.append(mcq(1548, "practice", 4, "D", ["5.B", "1.B"], ["PCE"], "causation",
    CR_STIM, "cruikshank-reese",
    "In the same year, the Court decided United States v. Reese, holding that \u201cthe Fifteenth Amendment does not confer the right of suffrage upon any one.\u201d Taken together, Cruikshank and Reese most directly opened the way for Southern states to",
    [("A", "deny the vote to Black citizens openly because of their race.",
      "Background: Reese still barred denying the vote on account of race; the trick was to use rules that did not name race."),
     ("B", "leave the Union and form a separate confederacy.",
      "Background: secession had been settled by the Civil War; no state tried it again."),
     ("C", "pass laws that applied only to white citizens.",
      "Laws that named race were exactly what the amendments still barred."),
     ("D", "limit voting with race-neutral rules like poll taxes and literacy tests.", None)],
    {"A": "Background: Reese still barred denying the vote on account of race; the trick was to use rules that did not name race.",
     "B": "Background: secession had been settled by the Civil War; no state tried it again.",
     "C": "Laws that named race were exactly what the amendments still barred.",
     "D": "Reese said the amendment only barred race-based denial of the vote, and Cruikshank said private acts were beyond federal reach. States then wrote poll taxes, literacy tests, and grandfather clauses that kept Black men from voting without ever naming race."},
    "1. Reese narrowed the Fifteenth Amendment to one thing: no denial of the vote on account of race.\n2. Cruikshank narrowed the Fourteenth Amendment the same way: it binds states, not private men.\n3. Together they left a wide open road: voting rules that never mention race.\n4. Poll taxes, literacy tests, and grandfather clauses walked straight down that road.\nRemember: a right that only bans naming the reason can be beaten by rules that never name it.",
    CR_SRC))

# ---------------------------------------------------------------- Set 5: House 1874 table
H74_TEXT = ("| House election | Democrats | Republicans | Others |\n"
    "| 1872 | 88 | 199 | 5 |\n"
    "| 1874 | 182 | 103 | 8 |\n\n"
    "Seats in the House of Representatives after the 1872 and 1874 elections.")
H74_STIM = {"kind": "table", "text": H74_TEXT,
    "source_note": "Seats in the House of Representatives after the 1872 and 1874 elections, from the Office of the House Historian, \u201cMajority Changes in the House of Representatives, 1856 to Present\u201d (history.house.gov)."}
H74_SRC = ["Office of the House Historian, \u201cMajority Changes in the House of Representatives, 1856 to Present\u201d"]

QUESTIONS.append(mcq(1549, "practice", 3, "B", ["2.B"], ["PCE", "WXT"], "causation",
    H74_STIM, "house-1874",
    "The table best supports which of the following conclusions about the 1874 election?",
    [("A", "Republicans kept control of the House by a narrow margin.",
      "The table shows Democrats with 182 seats, a clear majority."),
     ("B", "Democrats won the House for the first time since the Civil War.", None),
     ("C", "The Democrats won control of both houses of Congress.",
      "Background: Republicans kept the Senate in 1874; only the House changed hands."),
     ("D", "Third parties won enough seats to decide control of the House.",
      "The eight other seats were far too few to decide a 182-seat majority.")],
    {"A": "The table shows Democrats with 182 seats, a clear majority.",
     "B": "The Democrats jumped from 88 seats to 182, a majority, while Republicans fell by half. It was the first Democratic House since before the war, and it meant Reconstruction\u2019s party had lost half of Congress.",
     "C": "Background: Republicans kept the Senate in 1874; only the House changed hands.",
     "D": "The eight other seats were far too few to decide a 182-seat majority."},
    "1. Read the two rows side by side: Democrats rise from 88 seats to 182, Republicans fall from 199 to 103.\n2. A majority of the House is 147 seats, so 182 is control, not a tie.\n3. Background: no Democratic House had sat since before the Civil War.\n4. The party that had driven Reconstruction now faced a House run by its opponents.\nRemember: a table of seats is a story of power, and a swing of ninety seats is a landslide with a message.",
    H74_SRC))

QUESTIONS.append(mcq(1550, "practice", 4, "A", ["4.A", "5.A"], ["WXT", "PCE"], "causation",
    H74_STIM, "house-1874",
    "The Panic of 1873 began with the failure of the banking house Jay Cooke & Company and grew into a long depression. The 1874 result in the table most directly shows that the depression",
    [("A", "turned Northern voters from Reconstruction toward hard times.", None),
     ("B", "convinced Southern voters to support Republican candidates.",
      "The South voted Democratic; the swing came from Northern voters turning away from the Republicans."),
     ("C", "ended the Democratic Party\u2019s opposition to Reconstruction.",
      "The Democrats who won in 1874 opposed Reconstruction; that is why the result mattered."),
     ("D", "caused Congress to pass new civil rights laws.",
      "Background: no new civil rights law followed the 1874 election; the 1875 Act came from the outgoing Congress.")],
    {"A": "Banks failed, railroads stalled, and jobs vanished, and voters blamed the party in power. Northern voters who had backed Reconstruction turned to their own empty pockets, and the Democrats rode that anger into the House.",
     "B": "The South voted Democratic; the swing came from Northern voters turning away from the Republicans.",
     "C": "The Democrats who won in 1874 opposed Reconstruction; that is why the result mattered.",
     "D": "Background: no new civil rights law followed the 1874 election; the 1875 Act came from the outgoing Congress."},
    "1. The Panic began in September 1873, a year before the election, and the depression that followed was long and grinding.\n2. Background: banks failed, railroad building stopped, and unemployment rose across the North.\n3. Voters blamed the Republicans in power, and the table shows the punishment: half their seats gone.\n4. Reconstruction had depended on Northern voters caring about the South; hard times made them care about themselves.\nRemember: a depression does not argue about policy, it changes what voters care about first.",
    H74_SRC))

QUESTIONS.append(mcq(1551, "test", 2, "D", ["1.A"], ["PCE"], "causation",
    H74_STIM, "house-1874",
    "Which of the following was the most important consequence of the 1874 House election for Reconstruction?",
    [("A", "Grant resigned the presidency.",
      "Background: Grant served out his full second term, until March 1877."),
     ("B", "The Supreme Court overturned the Reconstruction Acts.",
      "Background: the Court never overturned the Reconstruction Acts."),
     ("C", "The Freedmen\u2019s Bureau was created.",
      "Background: the Bureau was created in 1865, nine years earlier."),
     ("D", "Reconstruction\u2019s party lost its grip on Congress.", None)],
    {"A": "Background: Grant served out his full second term, until March 1877.",
     "B": "Background: the Court never overturned the Reconstruction Acts.",
     "C": "Background: the Freedmen\u2019s Bureau was created in 1865, nine years earlier.",
     "D": "Reconstruction had been Congress\u2019s project, and the Republicans had run Congress. After 1874 the Democrats held the House, so no new Reconstruction law could pass and the old ones could not be enforced with confidence."},
    "1. The table shows the Republicans losing half their House seats in a single election.\n2. Reconstruction was a program of laws, and laws need a Congress willing to pass and fund them.\n3. With Democrats holding the House, that willingness was gone.\n4. The 1874 result did not end Reconstruction in a day, but it cut off its supply line.\nRemember: a reform that loses its legislature loses its future, even before any law is repealed.",
    H74_SRC))

# ---------------------------------------------------------------- Set 6: Amnesty Act 1872
AM_TEXT = ("\u201cThat all political disabilities imposed by the third section of the fourteenth article of amendments of the Constitution of the United States "
    "are hereby removed from all persons whomsoever, except Senators and Representatives of the thirty-sixth and thirty-seventh Congresses, officers in the judicial, "
    "military, and naval service of the United States, heads of departments, and foreign ministers of the United States.\u201d\n\n\u2014Amnesty Act, May 22, 1872 (17 Stat. 142)")
AM_STIM = {"kind": "text", "text": AM_TEXT,
    "source_note": "Amnesty Act of May 22, 1872, ch. 193, 17 Stat. 142. Public domain (federal statute; text verified against the Statutes at Large as quoted by the U.S. Court of Appeals for the Fourth Circuit and Congress.gov)."}
AM_SRC = ["Amnesty Act of May 22, 1872, ch. 193, 17 Stat. 142"]

QUESTIONS.append(mcq(1552, "practice", 3, "C", ["2.A"], ["PCE"], "causation",
    AM_STIM, "amnesty-act-1872",
    "The Amnesty Act\u2019s main effect was to",
    [("A", "pardon Confederate soldiers for all crimes committed during the war.",
      "The Act removed political disabilities, the bar on holding office, not criminal punishment."),
     ("B", "give freedpeople the right to vote in Southern elections.",
      "Background: Black voting rights came from the Fifteenth Amendment, not from the Amnesty Act."),
     ("C", "let most former Confederates hold public office again.", None),
     ("D", "remove federal troops from the Southern states.",
      "Background: troops stayed until 1877; the Act said nothing about the Army.")],
    {"A": "The Act removed political disabilities, the bar on holding office, not criminal punishment.",
     "B": "Background: Black voting rights came from the Fifteenth Amendment, not from the Amnesty Act.",
     "C": "The Fourteenth Amendment had barred former Confederates who broke their oaths from holding office. The Act lifted that bar for nearly everyone, so the men who had led the rebellion could run the South\u2019s governments again.",
     "D": "Background: troops stayed until 1877; the Act said nothing about the Army."},
    "1. The Act\u2019s key words are \u201cpolitical disabilities,\u201d the penalty the Fourteenth Amendment laid on oath-breakers.\n2. It removes those disabilities from \u201call persons whomsoever,\u201d with only a few high officials excepted.\n3. That means the men who led the rebellion could hold office again.\n4. The exception list is small, so the restoration was nearly complete.\nRemember: removing a penalty is a policy choice, and this one chose to welcome the old leadership back.",
    AM_SRC))

QUESTIONS.append(mcq(1553, "practice", 4, "B", ["4.B", "5.A"], ["PCE"], "continuity-change",
    AM_STIM, "amnesty-act-1872",
    "Congress passed the Amnesty Act with the two-thirds vote the Fourteenth Amendment required. Its passage in 1872 best shows that",
    [("A", "Congress had given up on protecting Black voting rights entirely.",
      "Congress still passed the Enforcement Acts and, in 1875, the Civil Rights Act; the turn was gradual, not total."),
     ("B", "Northern leaders were shifting from punishment toward reconciliation with the South.", None),
     ("C", "Southern Democrats had already won control of Congress.",
      "Background: Republicans still held both houses in 1872; the Democrats took the House in 1874."),
     ("D", "the Supreme Court had ordered Congress to restore Confederate officeholders.",
      "Background: the Court issued no such order; Congress acted on its own.")],
    {"A": "Congress still passed the Enforcement Acts and, in 1875, the Civil Rights Act; the turn was gradual, not total.",
     "B": "A two-thirds vote means even many Republicans agreed to lift the penalties. Seven years after the war, the North\u2019s mood was shifting from remaking the South to letting it govern itself again.",
     "C": "Background: Republicans still held both houses in 1872; the Democrats took the House in 1874.",
     "D": "Background: the Court issued no such order; Congress acted on its own."},
    "1. The Fourteenth Amendment demanded two-thirds of each house to lift the officeholding ban.\n2. The Act passed, so that supermajority existed, including many Republicans.\n3. Background: in 1872 the Liberal Republicans were already breaking with Reconstruction over corruption and fatigue.\n4. The vote is the mood made visible: punishment was giving way to reconciliation.\nRemember: a supermajority vote is a weather vane, and this one pointed toward letting the South go.",
    AM_SRC))

QUESTIONS.append(mcq(1554, "practice", 2, "A", ["1.A"], ["PCE"], "causation",
    AM_STIM, "amnesty-act-1872",
    "The Amnesty Act named the \u201cthird section of the fourteenth article.\u201d That section had originally",
    [("A", "barred former Confederates from holding office.", None),
     ("B", "given Black men the right to vote.",
      "Background: voting rights are in the Fifteenth Amendment, not the Fourteenth."),
     ("C", "abolished slavery throughout the United States.",
      "Background: slavery was abolished by the Thirteenth Amendment."),
     ("D", "divided the South into military districts.",
      "Background: the military districts came from the Reconstruction Acts of 1867.")],
    {"A": "Section 3 of the Fourteenth Amendment barred anyone who had sworn to uphold the Constitution and then joined the rebellion from holding office. The Amnesty Act removed that bar for nearly all of them.",
     "B": "Background: voting rights are in the Fifteenth Amendment, not the Fourteenth.",
     "C": "Background: slavery was abolished by the Thirteenth Amendment.",
     "D": "Background: the military districts came from the Reconstruction Acts of 1867."},
    "1. The Act removes \u201cpolitical disabilities imposed by the third section.\u201d\n2. A disability is a penalty, and this one was the ban on holding office.\n3. It fell on men who had sworn an oath to the Constitution and then joined the rebellion.\n4. The Act lifts the ban, which only makes sense if the ban had kept them out of office.\nRemember: to read a repeal, first ask what was being repealed.",
    AM_SRC))

# ---------------------------------------------------------------- Set 7: Election of 1876 table
E76_TEXT = ("| 1876 presidential election | Samuel J. Tilden (Democrat) | Rutherford B. Hayes (Republican) |\n"
    "| Popular vote | 4,288,546 | 4,034,311 |\n"
    "| Electoral votes, first count | 184 | 165 |\n\n"
    "Twenty electoral votes were disputed: Florida (4), Louisiana (8), South Carolina (7), and one from Oregon. "
    "A candidate needed 185 electoral votes to win.")
E76_STIM = {"kind": "table", "text": E76_TEXT,
    "source_note": "Popular and electoral vote figures from the Rutherford B. Hayes Presidential Library & Museums, \u201cFrequently Asked Questions on the 1876 Election.\u201d"}
E76_SRC = ["Rutherford B. Hayes Presidential Library & Museums, \u201cFrequently Asked Questions on the 1876 Election\u201d"]

QUESTIONS.append(mcq(1555, "practice", 3, "D", ["2.B"], ["PCE"], "causation",
    E76_STIM, "election-1876",
    "The table shows that the 1876 election was disputed mainly because",
    [("A", "Hayes won the popular vote but lost the electoral vote.",
      "The table shows Tilden ahead in the popular vote; Hayes lost it by about 250,000 votes."),
     ("B", "neither candidate won a majority of the popular vote.",
      "Background: Tilden won a majority of the popular vote, about 51 percent; the problem was the electoral count."),
     ("C", "the House of Representatives had to choose the president.",
      "Background: the House never chose; Congress created an Electoral Commission instead."),
     ("D", "Tilden stood one electoral vote short, with 20 votes disputed.", None)],
    {"A": "The table shows Tilden ahead in the popular vote; Hayes lost it by about 250,000 votes.",
     "B": "Background: Tilden won a majority of the popular vote, about 51 percent; the problem was the electoral count.",
     "C": "Background: the House never chose; Congress created an Electoral Commission instead.",
     "D": "Tilden needed 185 electoral votes and held 184, while 20 more sat in dispute. One disputed state either way would decide the presidency, so both parties claimed the same votes."},
    "1. Read the popular vote row: Tilden leads by about 250,000 votes, so the popular result is clear.\n2. Read the electoral row: Tilden has 184, one short of the 185 needed to win.\n3. Read the note: 20 more electoral votes are disputed across four states.\n4. With one vote short and twenty in doubt, the election had no lawful winner yet.\nRemember: an election becomes a crisis when the rules give no winner and both sides can claim the same votes.",
    E76_SRC))

QUESTIONS.append(mcq(1556, "test", 4, "B", ["3.C", "5.A"], ["PCE"], "causation",
    E76_STIM, "election-1876",
    "Congress created a 15-member Electoral Commission of senators, representatives, and Supreme Court justices to settle the dispute. The commission gave all 20 disputed votes to Hayes. The Compromise of 1877 that followed is best understood as",
    [("A", "a court ruling that the Constitution required Hayes to win.",
      "Background: the commission was Congress\u2019s creation, and the compromise was an informal political bargain, not a court ruling."),
     ("B", "a bargain trading Hayes\u2019s presidency for the end of Reconstruction.", None),
     ("C", "a new amendment that changed how electoral votes are counted.",
      "Background: no amendment followed; the Electoral Count Act came a decade later, in 1887."),
     ("D", "an agreement that Tilden would become president in 1880.",
      "Background: no such promise was made; Hayes served the full term.")],
    {"A": "Background: the commission was Congress\u2019s creation, and the compromise was an informal political bargain, not a court ruling.",
     "B": "Democrats stopped blocking Hayes\u2019s inauguration, and in return the last federal troops left the South. The presidency changed hands on a deal, and Reconstruction ended as the price of the deal.",
     "C": "Background: no amendment followed; the Electoral Count Act came a decade later, in 1887.",
     "D": "Background: no such promise was made; Hayes served the full term."},
    "1. The table shows why a deal was needed: the count was deadlocked and both sides held rival electors.\n2. Background: the commission voted 8 to 7, along party lines, for Hayes, and Democrats in the House threatened to block the count.\n3. At the Wormley Conference, party leaders struck an informal bargain to break the deadlock.\n4. Democrats accepted Hayes, and Hayes withdrew the troops; the presidency was the price of Reconstruction\u2019s end.\nRemember: when the rules cannot name a winner, politicians trade something else, and here they traded Reconstruction.",
    E76_SRC))

QUESTIONS.append(mcq(1557, "practice", 2, "C", ["1.A"], ["PCE", "SOC"], "causation",
    E76_STIM, "election-1876",
    "The Compromise of 1877 ended Reconstruction. Its most direct result in the South was that",
    [("A", "the Fourteenth and Fifteenth Amendments were repealed.",
      "Background: the amendments stayed in the Constitution; they were simply no longer enforced in the South."),
     ("B", "Black men lost the right to vote under federal law.",
      "Background: the Fifteenth Amendment still stood; Southern states limited the vote with other rules instead."),
     ("C", "federal troops left, and Democratic \u201cRedeemer\u201d governments took full control.", None),
     ("D", "the Freedmen\u2019s Bureau reopened its schools.",
      "Background: the Bureau had closed in 1872, five years earlier.")],
    {"A": "Background: the amendments stayed in the Constitution; they were simply no longer enforced in the South.",
     "B": "Background: the Fifteenth Amendment still stood; Southern states limited the vote with other rules instead.",
     "C": "The bargain\u2019s price was the withdrawal of the last federal troops from South Carolina and Louisiana. With the soldiers gone, Democratic governments that called themselves Redeemers ruled the South without federal interference.",
     "D": "Background: the Freedmen\u2019s Bureau had closed in 1872, five years earlier."},
    "1. The disputed votes in the table all came from states where federal troops still guarded Republican governments.\n2. The bargain gave Hayes those votes, and Hayes gave the Democrats what they wanted in return.\n3. What they wanted was the troops gone and their own governments in charge.\n4. By the spring of 1877, the last soldiers had left and the Redeemers ruled alone.\nRemember: Reconstruction was enforced by soldiers, so removing the soldiers removed Reconstruction.",
    E76_SRC))

# ---------------------------------------------------------------- Set 8: Hayes inaugural
HY_TEXT = ("\u201cThe evils which afflict the Southern States can only be removed or remedied by the united and harmonious efforts of both races, actuated by motives "
    "of mutual sympathy and regard; and while in duty bound and fully determined to protect the rights of all by every constitutional means at the disposal of my "
    "Administration, I am sincerely anxious to use every legitimate influence in favor of honest and efficient local self-government as the true resource of those "
    "States for the promotion of the contentment and prosperity of their citizens.\u201d\n\n\u2014President Rutherford B. Hayes, Inaugural Address, March 5, 1877")
HY_STIM = {"kind": "text", "text": HY_TEXT,
    "source_note": "Rutherford B. Hayes, Inaugural Address, March 5, 1877. Public domain (presidential address; text verified against the Miller Center transcript and Wikisource)."}
HY_SRC = ["Rutherford B. Hayes, Inaugural Address, March 5, 1877"]

QUESTIONS.append(mcq(1558, "practice", 3, "A", ["2.A"], ["PCE"], "causation",
    HY_STIM, "hayes-inaugural",
    "In this passage, Hayes\u2019s call for \u201chonest and efficient local self-government\u201d most directly signaled that he would",
    [("A", "withdraw federal troops and let Southern states govern themselves.", None),
     ("B", "send more federal troops to protect Black voters.",
      "\u201cLocal self-government\u201d points the other way, toward removing federal power, not adding it."),
     ("C", "ask Congress to pass a new Reconstruction Act.",
      "Background: Hayes asked for no new Reconstruction law; his program was reconciliation."),
     ("D", "refuse to take office until the disputed election was settled in court.",
      "Background: Hayes took office in March 1877 after the Electoral Commission\u2019s decision.")],
    {"A": "\u201cLocal self-government\u201d was Hayes\u2019s polite way of saying the federal occupation was over. Within weeks, the last troops left South Carolina and Louisiana, and Southern Democrats took charge.",
     "B": "\u201cLocal self-government\u201d points the other way, toward removing federal power, not adding it.",
     "C": "Background: Hayes asked for no new Reconstruction law; his program was reconciliation.",
     "D": "Background: Hayes took office in March 1877 after the Electoral Commission\u2019s decision."},
    "1. Hayes calls local self-government the South\u2019s \u201ctrue resource,\u201d the thing that will bring contentment.\n2. Local self-government means government by Southerners, not by federal soldiers and officials.\n3. Background: within weeks of this address, Hayes ordered the last troops out of South Carolina and Louisiana.\n4. The phrase was the public announcement of the bargain struck to settle the election.\nRemember: presidents often announce a hard decision in gentle words, so listen for what the gentle words actually do.",
    HY_SRC))

QUESTIONS.append(mcq(1559, "practice", 4, "D", ["5.A", "3.C"], ["PCE"], "causation",
    HY_STIM, "hayes-inaugural",
    "Hayes also promised to \u201cprotect the rights of all by every constitutional means.\u201d The tension in his address is best explained by the fact that",
    [("A", "the Constitution gave the president no power over the states at all.",
      "Background: the president could still use federal law and the courts; the limit was political will, not constitutional power."),
     ("B", "Hayes had lost the popular vote and had no authority to act.",
      "Background: Hayes was the lawful president; the problem was the bargain that had put him there."),
     ("C", "Southern Democrats had promised to protect Black voting rights.",
      "Background: the Redeemer governments did the opposite; they moved to limit Black voting."),
     ("D", "his promise depended on the very federal power his bargain was giving up.", None)],
    {"A": "Background: the president could still use federal law and the courts; the limit was political will, not constitutional power.",
     "B": "Background: Hayes was the lawful president; the problem was the bargain that had put him there.",
     "C": "Background: the Redeemer governments did the opposite; they moved to limit Black voting.",
     "D": "Hayes pledged to guard Black rights, but the only tool strong enough to do it, federal troops and enforcement, was what he traded away for the presidency. The promise and the bargain pulled in opposite directions."},
    "1. Hayes makes two promises in one sentence: protect all rights, and favor local self-government.\n2. Background: protecting Black rights in 1877 needed federal troops, marshals, and prosecutions.\n3. Local self-government meant removing those very tools and trusting Southern governments instead.\n4. So the address promises a result while giving up the means to reach it.\nRemember: when a speech promises two things that need opposite actions, one of them is the real policy.",
    HY_SRC))

QUESTIONS.append(mcq(1560, "practice", 2, "B", ["1.A"], ["PCE"], "causation",
    HY_STIM, "hayes-inaugural",
    "Hayes gave this address in March 1877, days after the disputed election was settled. The address is best understood as",
    [("A", "a declaration of war against the Southern states.",
      "The address preaches reconciliation and harmony, not war."),
     ("B", "the new president\u2019s public case for ending Reconstruction.", None),
     ("C", "a veto of the Compromise of 1877.",
      "Background: the compromise was an informal bargain, not a bill Hayes could veto."),
     ("D", "an order disbanding the Democratic Party.",
      "The address treats both parties as partners in reunion, not enemies to disband.")],
    {"A": "The address preaches reconciliation and harmony, not war.",
     "B": "Hayes speaks of harmony between the races and of local self-government for the South. It is a president telling the country that the era of federal rebuilding is over and reconciliation has begun.",
     "C": "Background: the compromise was an informal bargain, not a bill Hayes could veto.",
     "D": "The address treats both parties as partners in reunion, not enemies to disband."},
    "1. The date matters: March 1877, days after the Electoral Commission settled the disputed election.\n2. Hayes speaks of harmony, mutual sympathy, and local self-government for the South.\n3. Those are the words of a president closing an era, not opening a new campaign.\n4. Within weeks, the troops were gone, and the country understood the message.\nRemember: an inaugural address is a president\u2019s first statement of direction, so its silences speak as loudly as its words.",
    HY_SRC))

# ---------------------------------------------------------------- Set 9: Civil Rights Act 1875
CRA_TEXT = ("\u201cThat all persons within the jurisdiction of the United States shall be entitled to the full and equal enjoyment of the accommodations, advantages, "
    "facilities, and privileges of inns, public conveyances on land or water, theaters, and other places of public amusement; subject only to the conditions and "
    "limitations established by law, and applicable alike to citizens of every race and color, regardless of any previous condition of servitude.\u201d\n\n"
    "\u2014Civil Rights Act of 1875, Section 1 (March 1, 1875)")
CRA_STIM = {"kind": "text", "text": CRA_TEXT,
    "source_note": "Civil Rights Act of March 1, 1875, Section 1, 18 Stat. 335. Public domain (federal statute; text verified against Cornell LII, Civil Rights Cases, 109 U.S. 3 (1883))."}
CRA_SRC = ["Civil Rights Act of March 1, 1875, Section 1, 18 Stat. 335",
           "Civil Rights Cases, 109 U.S. 3 (1883), majority opinion of Justice Joseph P. Bradley"]

QUESTIONS.append(mcq(1561, "test", 4, "C", ["2.A"], ["PCE", "SOC"], "causation",
    CRA_STIM, "civil-rights-act-1875",
    "The Civil Rights Act of 1875 was Congress\u2019s last great Reconstruction law. The act most directly tried to",
    [("A", "give Black men the vote in federal elections.",
      "Background: voting rights came from the Fifteenth Amendment; this act is about inns, trains, and theaters."),
     ("B", "divide the South into military districts.",
      "Background: the military districts came from the Reconstruction Acts of 1867."),
     ("C", "guarantee Black citizens equal access to public accommodations.", None),
     ("D", "provide land to freed families in the South.",
      "Background: Congress never passed a land-redistribution law; \u201cforty acres\u201d remained a broken promise.")],
    {"A": "Background: voting rights came from the Fifteenth Amendment; this act is about inns, trains, and theaters.",
     "B": "Background: the military districts came from the Reconstruction Acts of 1867.",
     "C": "The act names inns, trains, theaters, and other public places, and promises every person their full and equal enjoyment. It aimed at daily life, where a Black citizen could sleep, sit, and eat, not at the ballot box.",
     "D": "Background: Congress never passed a land-redistribution law; \u201cforty acres\u201d remained a broken promise."},
    "1. The act lists the places of daily life: inns, trains, theaters, and other public amusements.\n2. It promises every person the full and equal enjoyment of those places.\n3. The promise applies alike to citizens of every race and color.\n4. So the act reaches past the ballot box into the ordinary day of a Black citizen.\nRemember: a law\u2019s list of places tells you exactly which part of life it was written to change.",
    CRA_SRC))

QUESTIONS.append(mcq(1562, "practice", 3, "A", ["3.C", "1.B"], ["PCE"], "causation",
    CRA_STIM, "civil-rights-act-1875",
    "In the Civil Rights Cases of 1883, the Supreme Court struck down the act. Justice Bradley wrote that once a man \u201chas emerged from slavery . . . he takes the rank of a mere citizen.\u201d The Court\u2019s ruling most directly meant that",
    [("A", "Congress could not reach discrimination by private businesses.", None),
     ("B", "states were forbidden to pass Jim Crow segregation laws.",
      "The ruling did the opposite: it left states free to segregate, as Plessy confirmed in 1896."),
     ("C", "the Fourteenth Amendment was repealed.",
      "Background: the amendment stayed in the Constitution; the Court narrowed what Congress could do under it."),
     ("D", "Black citizens lost their citizenship.",
      "Background: citizenship itself was never in question; the ruling was about what Congress could enforce.")],
    {"A": "Bradley held that the Fourteenth Amendment restrains states, not private innkeepers or railroad companies. A Black traveler turned away from a hotel had no federal remedy, only a state court that would not help.",
     "B": "The ruling did the opposite: it left states free to segregate, as Plessy confirmed in 1896.",
     "C": "Background: the amendment stayed in the Constitution; the Court narrowed what Congress could do under it.",
     "D": "Background: citizenship itself was never in question; the ruling was about what Congress could enforce."},
    "1. Bradley\u2019s phrase \u201cmere citizen\u201d means a person with no special federal protection left.\n2. Background: the Court held that the amendments restrain states, not private businesses.\n3. An innkeeper or a railroad that refused Black customers was a private actor, so the act could not reach him.\n4. The traveler\u2019s only remedy was a Southern state court, which would not give one.\nRemember: a right with no remedy in the court that will hear it is a sentence, not a shield.",
    CRA_SRC))

QUESTIONS.append(mcq(1563, "practice", 2, "D", ["5.A"], ["PCE"], "continuity-change",
    CRA_STIM, "civil-rights-act-1875",
    "The Civil Rights Act of 1875 and the Court\u2019s 1883 decision striking it down together best show that",
    [("A", "Congress and the Court agreed on Reconstruction from start to finish.",
      "Congress passed the act and the Court struck it down; the two branches pulled apart."),
     ("B", "the Supreme Court wrote the Civil Rights Act.",
      "Background: Congress wrote and passed the act; the Court judged it."),
     ("C", "Reconstruction ended because the amendments were repealed.",
      "Background: the amendments were never repealed; they were narrowed and left unenforced."),
     ("D", "Black rights rose in Congress and fell in the courts.", None)],
    {"A": "Congress passed the act and the Court struck it down; the two branches pulled apart.",
     "B": "Background: Congress wrote and passed the act; the Court judged it.",
     "C": "Background: the amendments were never repealed; they were narrowed and left unenforced.",
     "D": "Congress kept reaching for new protections as late as 1875, while the Court kept narrowing them: Slaughter-House in 1873, Cruikshank in 1876, the Civil Rights Cases in 1883. The laws were written, then the courts took their force away."},
    "1. The act itself is Congress reaching for protection as late as 1875.\n2. Background: the Court had already narrowed the amendments in Slaughter-House and Cruikshank.\n3. In 1883 the Court finished the pattern by striking the act down.\n4. Two branches, two directions: one writing protections, one removing them.\nRemember: a reform can be defeated without a single repeal, one court decision at a time.",
    CRA_SRC))

# ---------------------------------------------------------------- Set 10: Exodus 1879
EX_TEXT = ("\u201cIn the spring of 1879, thousands of colored people, unable longer to endure the intolerable hardships, injustice, and suffering inflicted upon them "
    "by a class of Democrats in the South, had, in utter despair, fled panic-stricken from their homes and sought protection among strangers in a strange land. . . . "
    "Homeless, penniless, and in rags, these poor people were thronging the wharves of Saint Louis, crowding the steamers on the Mississippi River, and in pitiable "
    "destitution throwing themselves upon the charity of Kansas.\u201d\n\n\u2014Minority report, Senate Select Committee to Investigate the Causes of the Removal of the Negroes from the Southern States to the Northern States, 1880")
EX_STIM = {"kind": "text", "text": EX_TEXT,
    "source_note": "Minority report of the Senate Select Committee investigating the Negro Exodus, Senate Report 693, 46th Congress, 2nd Session (1880). Public domain (congressional report; text verified against the National Archives, \u201cExodus to Kansas,\u201d Prologue, Summer 2008). Ellipses mark omissions inside the passage."}
EX_SRC = ["Minority report, Senate Select Committee to Investigate the Causes of the Removal of the Negroes from the Southern States to the Northern States, Senate Report 693 (1880)"]

QUESTIONS.append(mcq(1564, "practice", 3, "C", ["2.A"], ["MIG", "SOC"], "causation",
    EX_STIM, "exodus-1879",
    "According to the report, the Exodusters left the South mainly because",
    [("A", "the federal government offered them free land in Kansas.",
      "Background: the government offered no such program; migrants went on their own, hoping to homestead."),
     ("B", "Kansas factories were hiring thousands of workers.",
      "Background: Kansas offered farmland, not factory jobs; most Exodusters hoped to farm."),
     ("C", "they could no longer endure violence and injustice in the South.", None),
     ("D", "the Supreme Court had ordered Southern states to pay them damages.",
      "Background: the Court issued no such order; it narrowed Black rights instead.")],
    {"A": "Background: the government offered no such program; migrants went on their own, hoping to homestead.",
     "B": "Background: Kansas offered farmland, not factory jobs; most Exodusters hoped to farm.",
     "C": "The report says they fled \u201cin utter despair\u201d from \u201cintolerable hardships, injustice, and suffering.\u201d They were not pulled west by a promise; they were pushed out by what the South had become after Reconstruction\u2019s end.",
     "D": "Background: the Court issued no such order; it narrowed Black rights instead."},
    "1. The report\u2019s first words name the cause: hardships, injustice, and suffering they could no longer endure.\n2. The migrants fled \u201cin utter despair\u201d and \u201cpanic-stricken,\u201d the words of people escaping, not of people choosing.\n3. They arrived homeless, penniless, and in rags, which shows no one had paid their way.\n4. Kansas was the refuge, but the South\u2019s violence was the reason.\nRemember: when people flee in rags, ask what they were fleeing, not what they were promised.",
    EX_SRC))

QUESTIONS.append(mcq(1565, "practice", 4, "A", ["5.A", "3.D"], ["MIG", "SOC"], "causation",
    EX_STIM, "exodus-1879",
    "The Exodus of 1879 is best understood as evidence that",
    [("A", "Black Southerners sought freedom on their own when federal protection failed.", None),
     ("B", "the Compromise of 1877 had improved life for Black Southerners.",
      "The migration came because life got worse after 1877, not better."),
     ("C", "Northern states welcomed Black migrants with open arms.",
      "Background: the migrants arrived homeless and in rags, dependent on charity; Kansas was a refuge, not a feast."),
     ("D", "sharecropping had made most Black families wealthy enough to move.",
      "Background: sharecropping kept families in debt; the migrants fled poverty, not from plenty.")],
    {"A": "No law sent them west and no army escorted them. When the troops left and the Redeemers took over, thousands of Black families packed what they owned and walked toward Kansas. It was self-help on a mass scale, the vote with their feet.",
     "B": "The migration came because life got worse after 1877, not better.",
     "C": "Background: the migrants arrived homeless and in rags, dependent on charity; Kansas was a refuge, not a feast.",
     "D": "Background: sharecropping kept families in debt; the migrants fled poverty, not from plenty."},
    "1. The report describes thousands moving on their own, crowding steamers and wharves.\n2. Background: the Compromise of 1877 had removed the troops that once guarded Black rights.\n3. With no federal protection left, the migrants protected themselves by leaving.\n4. Their movement was a political act: a people choosing the road over a home that had turned against them.\nRemember: migration is an argument made with feet, and the Exodusters were answering the failure of Reconstruction.",
    EX_SRC))

QUESTIONS.append(mcq(1566, "test", 2, "C", ["1.A"], ["MIG"], "causation",
    EX_STIM, "exodus-1879",
    "The Exodusters got their name because",
    [("A", "they followed the route of the Oregon Trail.",
      "Background: they traveled by riverboat and rail toward Kansas, not the Oregon Trail."),
     ("B", "they were led out of the South by the biblical figure Moses.",
      "No Moses led them; organizers like Benjamin Singleton did, and the name is a comparison, not a leader\u2019s name."),
     ("C", "their journey recalled the Israelites\u2019 Exodus from Egypt to a promised land.", None),
     ("D", "they left the South during the Exodus of 1879, a war.",
      "The Exodus was a migration, not a war.")],
    {"A": "Background: they traveled by riverboat and rail toward Kansas, not the Oregon Trail.",
     "B": "No Moses led them; organizers like Benjamin Singleton did, and the name is a comparison, not a leader\u2019s name.",
     "C": "\u201cExoduster\u201d joins \u201cExodus,\u201d the Israelites\u2019 flight from Egypt, to the migrants\u2019 flight from the South. Like the Israelites, they saw Kansas as a promised land where they could live free.",
     "D": "The Exodus was a migration, not a war."},
    "1. The name itself is the clue: \u201cExoduster\u201d is built from \u201cExodus.\u201d\n2. The Exodus is the Bible\u2019s story of a people fleeing bondage for a promised land.\n3. The migrants saw their own journey the same way: out of the South, toward Kansas.\n4. The name was given by others, but the migrants\u2019 own churches and songs used the same story.\nRemember: a people\u2019s nickname often tells you the story they saw themselves living.",
    EX_SRC))

# ---------------------------------------------------------------- Set 11: Sharecropping contract
SC_TEXT = ("\u201c\u2026the Parties of the second Part are entitled to receive one half of all crops they may cultivate after a full and entire settlement of all claims "
    "the Party of the first Part may have against them arising under this Contract\u2026 they further agree that said portion of all crops \u2026 shall not be used or "
    "removed from the Plantation until all their indebtedness to the Party of the first Part is fully and satisfactorily settled.\u201d\n\n\u2014Labor contract, Freedmen\u2019s Bureau records for Mississippi (1865\u20131872)")
SC_STIM = {"kind": "text", "text": SC_TEXT,
    "source_note": "Labor contract from the Records of the Field Offices for the State of Mississippi, Bureau of Refugees, Freedmen, and Abandoned Lands, 1865\u20131872 (National Archives Microfilm M1907, roll 47), transcribed by the National Museum of African American History and Culture. Public domain (federal record). Ellipses mark omissions inside the passage; \u201cthe Party of the first Part\u201d is the landowner and \u201cthe Parties of the second Part\u201d are the freed workers."}
SC_SRC = ["Labor contract, Records of the Field Offices for the State of Mississippi, Bureau of Refugees, Freedmen, and Abandoned Lands, 1865\u20131872 (National Archives Microfilm M1907, roll 47)"]

QUESTIONS.append(mcq(1567, "practice", 4, "D", ["2.A", "3.D"], ["WXT", "SOC"], "causation",
    SC_STIM, "sharecropping-contract",
    "Under this contract, the freed workers\u2019 share of the crop was paid only after",
    [("A", "the landowner sold the cotton in New Orleans.",
      "The contract says nothing about where the cotton was sold; the condition is the settlement of claims."),
     ("B", "the workers bought the land they farmed.",
      "Background: the workers owned no land; that is why they signed the contract."),
     ("C", "the Freedmen\u2019s Bureau approved the harvest.",
      "The Bureau recorded contracts but did not approve harvests; the landowner controlled the settlement."),
     ("D", "every claim the landowner held against them was settled.", None)],
    {"A": "The contract says nothing about where the cotton was sold; the condition is the settlement of claims.",
     "B": "Background: the workers owned no land; that is why they signed the contract.",
     "C": "The Bureau recorded contracts but did not approve harvests; the landowner controlled the settlement.",
     "D": "The contract pays the workers half the crop only \u201cafter a full and entire settlement of all claims\u201d the landowner holds. Since the landowner kept the books and sold the supplies, the debts rarely cleared, and the workers rarely got paid in full."},
    "1. The contract\u2019s first promise is a half share of the crop, which sounds fair.\n2. But the half comes only \u201cafter a full and entire settlement of all claims.\u201d\n3. The claims are the landowner\u2019s: supplies, tools, and food bought on credit during the year.\n4. The landowner kept the books, so the settlement usually left the workers still owing.\nRemember: in a contract, the condition on the payment matters more than the size of the payment.",
    SC_SRC))

QUESTIONS.append(mcq(1568, "practice", 3, "B", ["3.A"], ["WXT", "SOC"], "causation",
    SC_STIM, "sharecropping-contract",
    "The contract also forbids the workers to remove their share of the crop from the plantation until their debts are settled. This rule most directly shows that sharecropping",
    [("A", "gave freed workers the same freedom as white farmers.",
      "A white farmer could sell his crop where he pleased; these workers could not move theirs."),
     ("B", "tied freed workers to one plantation through debt.", None),
     ("C", "was a fair bargain between equals.",
      "The landowner wrote the terms, kept the accounts, and held the crop; the two sides were not equal."),
     ("D", "ended when the Freedmen\u2019s Bureau closed in 1872.",
      "Background: sharecropping lasted into the twentieth century, long after the Bureau closed.")],
    {"A": "A white farmer could sell his crop where he pleased; these workers could not move theirs.",
     "B": "A worker who cannot take his own crop off the farm cannot leave the farm. Debt became the chain: each year\u2019s supplies were charged against the next harvest, so the family stayed put, working the same land.",
     "C": "The landowner wrote the terms, kept the accounts, and held the crop; the two sides were not equal.",
     "D": "Background: sharecropping lasted into the twentieth century, long after the Bureau closed."},
    "1. The rule is plain: no crop leaves the plantation until the debts are settled.\n2. The crop is the worker\u2019s only pay and only way to leave.\n3. Holding the crop holds the worker, as surely as a locked gate.\n4. Each year\u2019s supplies added new debt, so the settlement kept slipping further away.\nRemember: a chain made of debt holds as firmly as a chain made of iron, and it needs no lock.",
    SC_SRC))

QUESTIONS.append(mcq(1569, "practice", 3, "A", ["1.A"], ["WXT"], "causation",
    SC_STIM, "sharecropping-contract",
    "The sharecropping system spread across the South after the Civil War mainly because",
    [("A", "freedpeople lacked land, and landowners lacked cash for wages.", None),
     ("B", "the federal government ordered all farms to use it.",
      "Background: the government never ordered sharecropping; it grew from bargains between landowners and workers."),
     ("C", "Black families preferred it to owning their own farms.",
      "Background: freedpeople wanted land of their own, \u201cforty acres,\u201d and took sharecropping only because land never came."),
     ("D", "the Supreme Court required it in the Slaughter-House Cases.",
      "Background: the Slaughter-House Cases were about citizenship and butchers, not about farm labor.")],
    {"A": "Emancipation freed the workers but gave them no land, and the war left landowners with fields but no money. Sharecropping was the bargain both sides fell into: the landowner gave land and supplies, the worker gave labor, and the crop split the difference.",
     "B": "Background: the government never ordered sharecropping; it grew from bargains between landowners and workers.",
     "C": "Background: freedpeople wanted land of their own, \u201cforty acres,\u201d and took sharecropping only because land never came.",
     "D": "Background: the Slaughter-House Cases were about citizenship and butchers, not about farm labor."},
    "1. Emancipation ended slavery but gave freed families no land to work.\n2. The war left landowners with fields and no cash to hire hands.\n3. Each side had what the other needed: land on one side, labor on the other.\n4. The crop share was the bargain they struck, and it spread because nothing better was offered.\nRemember: a system spreads when it solves the problem in front of people, even if it solves it badly.",
    SC_SRC))

# ---------------------------------------------------------------- Set 12: Du Bois color-line
DB_TEXT = ("\u201cThe problem of the twentieth century is the problem of the color-line,\u2014the relation of the darker to the lighter races of men in Asia and Africa, "
    "in America and the islands of the sea. It was a phase of this problem that caused the Civil War; and however much they who marched South and North in 1861 may "
    "have fixed on the technical points, of union and local autonomy as a shibboleth, all nevertheless knew, as we know, that the question of Negro slavery was the "
    "real cause of the conflict.\u201d\n\n\u2014W. E. B. Du Bois, The Souls of Black Folk (1903), Chapter 2, \u201cOf the Dawn of Freedom\u201d")
DB_STIM = {"kind": "text", "text": DB_TEXT,
    "source_note": "W. E. B. Du Bois, The Souls of Black Folk (1903), Chapter 2, \u201cOf the Dawn of Freedom.\u201d Public domain (Project Gutenberg eBook #408). Wording verified against the Gutenberg text."}
DB_SRC = ["W. E. B. Du Bois, The Souls of Black Folk (1903), Chapter 2, \u201cOf the Dawn of Freedom\u201d"]

QUESTIONS.append(mcq(1570, "practice", 4, "C", ["4.B", "1.A"], ["SOC", "ARC"], "continuity-change",
    DB_STIM, "dubois-color-line",
    "Du Bois opens his chapter on Reconstruction\u2019s aftermath with the \u201ccolor-line.\u201d His point is that",
    [("A", "the Civil War had settled the question of race in America.",
      "Du Bois says the color-line is the problem of the new century, unsettled, not settled."),
     ("B", "slavery was a minor cause of the Civil War.",
      "Du Bois says the opposite: slavery was \u201cthe real cause of the conflict.\u201d"),
     ("C", "the racial struggle behind the war would define the century that followed.", None),
     ("D", "Reconstruction had solved the problems of the freedpeople.",
      "The whole chapter measures Reconstruction\u2019s failures; Du Bois opens with the problem still unsolved.")],
    {"A": "Du Bois says the color-line is the problem of the new century, unsettled, not settled.",
     "B": "Du Bois says the opposite: slavery was \u201cthe real cause of the conflict.\u201d",
     "C": "Du Bois looks back at the war and forward to the century ahead, and sees one line running through both: the color-line. The war was one phase of it, and the unfinished work of Reconstruction would be the next.",
     "D": "The whole chapter measures Reconstruction\u2019s failures; Du Bois opens with the problem still unsolved."},
    "1. Du Bois names the new century\u2019s problem in his first line: the color-line.\n2. He then ties it backward: a phase of this same problem caused the Civil War.\n3. The war\u2019s fighters talked of union and local autonomy, but all knew slavery was the real cause.\n4. So the line did not end at Appomattox; it ran on into the century Du Bois was writing in.\nRemember: a writer\u2019s opening line is often the whole argument in miniature.",
    DB_SRC))

QUESTIONS.append(mcq(1571, "practice", 4, "D", ["5.A", "6.B"], ["SOC"], "continuity-change",
    DB_STIM, "dubois-color-line",
    "Du Bois wrote in 1903, a generation after Reconstruction ended. His judgment in this passage best supports which of the following conclusions about Reconstruction?",
    [("A", "It had ended racial inequality in the United States.",
      "Du Bois names the color-line as the century\u2019s problem, so inequality endured."),
     ("B", "It had failed because Black Southerners refused to work.",
      "Du Bois blames no such thing; his chapter blames the nation\u2019s failure to protect freedpeople."),
     ("C", "It had been forgotten by everyone who lived through it.",
      "Du Bois is writing about it in 1903 precisely because it was not forgotten."),
     ("D", "It had left the central question of Black freedom unresolved.", None)],
    {"A": "Du Bois names the color-line as the century\u2019s problem, so inequality endured.",
     "B": "Du Bois blames no such thing; his chapter blames the nation\u2019s failure to protect freedpeople.",
     "C": "Du Bois is writing about it in 1903 precisely because it was not forgotten.",
     "D": "Writing nearly thirty years after 1877, Du Bois still calls race the problem of the century. If Reconstruction had settled the question, there would be no color-line left to name, but the line was still there."},
    "1. Count the years: Du Bois writes in 1903, a full generation after the troops left in 1877.\n2. He still calls the color-line the problem of the century he is living in.\n3. A problem that still defines a century was not solved by the generation before it.\n4. Reconstruction changed the law, but the line between Black and white still shaped daily life.\nRemember: a later writer\u2019s verdict is evidence too, and Du Bois\u2019s verdict is that the work was unfinished.",
    DB_SRC))

QUESTIONS.append(mcq(1572, "practice", 4, "B", ["4.B", "3.D"], ["SOC", "ARC"], "continuity-change",
    DB_STIM, "dubois-color-line",
    "Du Bois\u2019s chapter \u201cOf the Dawn of Freedom\u201d studies the years 1861 to 1872. Which of the following best explains why a historian of Reconstruction would open with the color-line rather than with a battle or a law?",
    [("A", "Du Bois believed that battles and laws did not matter.",
      "The chapter is full of laws and institutions, the Bureau and the amendments; Du Bois weighs them carefully."),
     ("B", "The color-line explains why emancipation alone could not finish the work.", None),
     ("C", "Du Bois had no sources for the battles and laws.",
      "Background: Du Bois was a trained historian with full access to the record; the choice is interpretive, not a gap."),
     ("D", "The color-line was a phrase invented by the Supreme Court.",
      "Background: the phrase is Du Bois\u2019s own, from this book.")],
    {"A": "The chapter is full of laws and institutions, the Bureau and the amendments; Du Bois weighs them carefully.",
     "B": "Laws freed the slaves and made them citizens, but the line between Black and white kept shaping who could vote, learn, and earn. Du Bois opens with the line because it is the reason the laws were not enough.",
     "C": "Background: Du Bois was a trained historian with full access to the record; the choice is interpretive, not a gap.",
     "D": "Background: the phrase is Du Bois\u2019s own, from this book."},
    "1. A battle or a law would tell the story of one event; Du Bois wants the story of the whole era.\n2. The color-line is his answer to why emancipation did not end the struggle.\n3. Laws changed status, but the line still decided who could vote, learn, and earn.\n4. Opening with the line tells the reader what to watch for in every law that follows.\nRemember: historians open with the cause that explains the rest, not with the first event on the timeline.",
    DB_SRC))

# ---------------------------------------------------------------- SAQ
def saq(num, slot, kind, stim_text, source_note, parts, skills, themes, reasoning,
        difficulty, primary_sources, figures=None):
    q = {
        "id": f"apush-saq-{num:04d}", "type": "saq", "unit": 5,
        "topics": ["5.11"], "lesson": LESSON, "status": "draft", "pool": "practice",
        "difficulty": difficulty, "skills": skills, "themes": themes,
        "reasoning": reasoning, "grounding": dict(GROUNDING),
        "source": "original; stimulus as noted in stimulus.source_note",
        "saq_slot": slot,
        "stimulus": {"kind": kind, "text": stim_text, "source_note": source_note},
        "stimulus_set": None, "totalPoints": 3, "parts": parts,
    }
    q["grounding"]["primary_sources"] = primary_sources
    if figures:
        if figures: q["figures"] = figures
    return q

def saq_part(letter, prompt, answer, criterion, not_earned):
    return {"part": letter, "points": 1, "prompt": prompt, "modelAnswer": answer,
            "scoring": [{"points": 1, "criterion": criterion, "notEarned": not_earned}]}

QUESTIONS.append(saq(164, 1, "text",
    "Paraphrase of the secondary account in Barron\u2019s Premium AP U.S. History 2027, Chapter 7, Topic 5.11, and Princeton Review, Chapter 9 supplement: "
    "Reconstruction failed because several forces acted together. An economic depression after the Panic of 1873 turned Northern voters toward hard times. "
    "The Supreme Court narrowed the new amendments in the Slaughter-House Cases, Cruikshank, and Reese. White Southerners used violence and \u201cRedeemer\u201d "
    "governments to retake power, while Northern voters grew tired of the effort. By 1877 the troops were gone, but the amendments, Black churches, and Black schools remained.",
    "Paraphrase of the secondary account in Barron\u2019s Premium AP U.S. History 2027, Chapter 7, Topic 5.11, and Princeton Review, Chapter 9 supplement. The wording is original; the facts follow the books.",
    [saq_part("a", "Identify ONE cause of the failure of Reconstruction named in the passage.",
        "One cause named in the passage is the economic depression that followed the Panic of 1873. The depression turned Northern voters toward their own hard times and away from Reconstruction. Once Northern voters stopped caring, Congress lost the will to enforce the new amendments.",
        "Earns the point for identifying one cause of the failure of Reconstruction named in the passage, such as the depression, the Court\u2019s rulings, Southern violence, or Northern fatigue.",
        "Naming a cause not in the passage, with no link to it, does not earn the point."),
     saq_part("b", "Explain ONE way the Supreme Court contributed to the failure of Reconstruction.",
        "The Court narrowed the new amendments so they protected freedpeople less. In the Slaughter-House Cases it read the Fourteenth Amendment to cover only federal rights, and in Cruikshank it ruled that private violence was a state matter. With the amendments narrowed, neither Congress nor the courts could reach the violence and laws that undid Black rights.",
        "Earns the point for explaining one way the Court contributed to the failure, such as narrowing the Fourteenth or Fifteenth Amendment in Slaughter-House, Cruikshank, or Reese.",
        "Naming a case with no explanation of what it did does not earn the point."),
     saq_part("c", "Explain ONE way Reconstruction\u2019s legacy endured after 1877 despite its failure.",
        "One legacy that endured was the set of Black institutions built during Reconstruction, especially churches and schools. Black churches became centers of community life and politics, and Black schools, including Howard and Fisk Universities, trained teachers and leaders. These institutions survived the Redeemers and carried the struggle forward into the next century.",
        "Earns the point for explaining one way Reconstruction\u2019s legacy endured, such as the amendments, Black churches, Black schools, or Black colleges.",
        "Naming a legacy with no explanation of how it endured does not earn the point.")],
    ["2.A", "3.B"], ["PCE", "SOC"], "causation", 3,
    ["Barron\u2019s Premium AP U.S. History 2027, Chapter 7, Topic 5.11 (secondary account, paraphrased)",
     "Princeton Review, Chapter 9 supplement (secondary account, paraphrased)"]))

QUESTIONS.append(saq(165, 2, "text",
    "\u201cHo for Kansas! Brethren, Friends, & Fellow Citizens: I feel thankful to inform you that the Real Estate and Homestead Association, will leave here "
    "the 15th of April, 1878, In pursuit of Homes in the Southwestern Lands of America, at Transportation Rates, cheaper than ever was known before. \u2026 "
    "Beware of Speculators and Adventurers, as it is a dangerous thing to fall in their hands.\u201d\n\n"
    "\u2014\u201cHo for Kansas!\u201d handbill, Benjamin \u201cPap\u201d Singleton\u2019s Real Estate and Homestead Association, Nashville, Tennessee, March 18, 1878",
    "Benjamin \u201cPap\u201d Singleton, \u201cHo for Kansas!\u201d handbill, Nashville, Tennessee, March 18, 1878 (Library of Congress, LC-DIG-ds-17729). Public domain. Wording verified against the Library of Congress copy as reproduced by the American Battlefield Trust and the National Park Service. Ellipses mark omissions inside the passage.",
    [saq_part("a", "Identify ONE thing the handbill promises to people who join the migration.",
        "The handbill promises homes in the southwestern lands of America, reached at transportation rates cheaper than ever known before. It offers land of their own, not wages on someone else\u2019s farm. The promise of a home is the heart of the appeal.",
        "Earns the point for identifying one promise in the handbill, such as homes, land, or cheap transportation to Kansas.",
        "Naming a promise not in the handbill does not earn the point."),
     saq_part("b", "Explain ONE reason Black Southerners chose to leave the South for Kansas in the late 1870s.",
        "Black Southerners left because the end of Reconstruction had left them exposed to violence and to laws that stripped their rights. With federal troops gone and Redeemer governments in power, staying meant living under terror and debt. Kansas promised land and a government that would let them live as citizens.",
        "Earns the point for explaining one reason Black Southerners left the South, such as violence, loss of federal protection, disenfranchisement, or sharecropping debt.",
        "Saying they left with no reason given does not earn the point."),
     saq_part("c", "Explain ONE limitation of the handbill as evidence for what life in Kansas was actually like for the migrants.",
        "One limitation is that the handbill is an advertisement, written to recruit migrants, so it promises the best and hides the worst. It says nothing about the hard winters, the scarce farmland, or the poverty that met the migrants in Kansas. A sales pitch shows what the organizer wanted people to believe, not what they found when they arrived.",
        "Earns the point for explaining one limitation of the handbill as evidence, such as its purpose as an advertisement or what it leaves out about Kansas.",
        "Saying the handbill is old, with no link to its limits as evidence, does not earn the point.")],
    ["3.B", "2.A"], ["MIG", "SOC"], "causation", 3,
    ["Benjamin \u201cPap\u201d Singleton, \u201cHo for Kansas!\u201d handbill, Nashville, Tennessee, March 18, 1878"]))

# ---------------------------------------------------------------- DBQ
DBQ_RUBRIC = [
    {"points": 1, "skill": "6.A",
     "criterion": "Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which Reconstruction failed by 1877, with a clear line of reasoning.",
     "notEarned": "Restating the prompt with no claim about the extent does not earn the point."},
    {"points": 1, "skill": "4.B",
     "criterion": "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as emancipation during the Civil War, the Reconstruction Acts, or the debate over who would control Reconstruction.",
     "notEarned": "A sentence of background with no link to the argument, or background from a later century, does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence from documents (first point): earns the point for describing specific and relevant evidence from at least three documents to support an argument about the prompt.",
     "notEarned": "Using fewer than three documents, or quoting documents without describing what they show, does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence from documents (second point): earns the point for using the content of at least six documents to support an argument, with the evidence accurately described and tied to the claim.",
     "notEarned": "Using fewer than six documents, or listing documents without connecting them to the argument, does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence beyond the documents: earns the point for describing a specific and relevant example beyond the documents, such as the Panic of 1873, the Mississippi Plan of 1875, the Exodus of 1879, sharecropping, or the Civil Rights Cases of 1883.",
     "notEarned": "A general statement with no specific example beyond the documents does not earn the point."},
    {"points": 1, "skill": "3.B",
     "criterion": "Sourcing: earns the point for explaining the relevance of a document\u2019s author, purpose, audience, or historical situation to the argument, for at least two documents.",
     "notEarned": "Identifying an author without explaining why it matters, or sourcing only one document, does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Complexity: earns the point for demonstrating a complex understanding, such as qualifying the extent of the claim, showing how the same development pulled in opposite directions, or weighing change against continuity.",
     "notEarned": "A second example with no qualification or weighing does not earn the point."},
]

def dbq(num, prompt, documents, outline, primary_sources, figures=None, rubric=None):
    q = {
        "id": f"apush-dbq-{num:04d}", "type": "dbq", "unit": 5,
        "topics": ["5.11"], "lesson": LESSON, "status": "draft", "pool": "practice",
        "difficulty": 4, "skills": ["6.A", "6.B"], "themes": ["PCE", "SOC"],
        "reasoning": "causation", "grounding": dict(GROUNDING),
        "source": "original; documents are public-domain primary sources and real data (see each document\u2019s sourcing note)",
        "stimulus": None, "stimulus_set": None, "prompt": prompt,
        "totalPoints": 7, "documents": documents,
        "rubric": rubric or DBQ_RUBRIC, "modelOutline": outline,
    }
    q["grounding"]["primary_sources"] = primary_sources
    if figures:
        if figures: q["figures"] = figures
    return q

def doc(n, kind, date, title, source, sourcing, text, figure=None):
    d = {"n": n, "kind": kind, "date": date, "title": title, "source": source,
         "sourcing": sourcing, "text": text}
    if figure:
        d["figure"] = figure
    return d

QUESTIONS.append(dbq(49,
    "Evaluate the extent to which Reconstruction had failed by 1877.",
    [
        doc(1, "text", "May 22, 1872", "Amnesty Act restores former Confederates to office",
            "Amnesty Act of May 22, 1872, ch. 193, 17 Stat. 142. Public domain.",
            "Congress, voting by the two-thirds the Fourteenth Amendment required, lifting the officeholding ban on former Confederates.",
            "\u201cThat all political disabilities imposed by the third section of the fourteenth article of amendments of the Constitution of the United States are hereby removed from all persons whomsoever, except Senators and Representatives of the thirty-sixth and thirty-seventh Congresses, officers in the judicial, military, and naval service of the United States, heads of departments, and foreign ministers of the United States.\u201d"),
        doc(2, "text", "1873", "Slaughter-House: two kinds of citizenship",
            "Slaughter-House Cases, 83 U.S. 36 (1873), majority opinion of Justice Samuel F. Miller. Public domain.",
            "Justice Miller, writing for a 5\u20134 Court, defining what the Fourteenth Amendment protects.",
            "\u201cIt is quite clear, then, that there is a citizenship of the United States, and a citizenship of a State, which are distinct from each other, and which depend upon different characteristics or circumstances in the individual. . . . it is only the former which are placed by this clause under the protection of the Federal Constitution, and that the latter, whatever they may be, are not intended to have any additional protection by this paragraph of the amendment.\u201d"),
        doc(3, "image", "October 24, 1874", "Nast: \u201cThe Lost Cause, Worse than Slavery\u201d",
            "Thomas Nast, \u201cThe Union as It Was \u2014 The Lost Cause, Worse than Slavery,\u201d Harper\u2019s Weekly, October 24, 1874 (Library of Congress, LCCN2001696840). Public domain.",
            "Thomas Nast, a pro-Reconstruction Northern cartoonist, drawing for the readers of Harper\u2019s Weekly.",
            "A man marked \u201cWhite League,\u201d a rifle on his back, shakes hands with a hooded Klansman marked \u201cK.K.\u201d over a shield. Above them an eagle carries the words \u201cThe Union as It Was\u201d and \u201cThis Is a White Man\u2019s Government.\u201d Inside the shield, a Black mother and father crouch over their baby in grief, while behind them a freedman hangs from a tree and a schoolhouse burns. A child\u2019s primer lies dropped on the ground.",
            figure=NAST_FILE),
        doc(4, "table", "1872 and 1874", "House seats swing to the Democrats",
            "Office of the House Historian, \u201cMajority Changes in the House of Representatives, 1856 to Present\u201d (history.house.gov).",
            "The House Historian\u2019s count of seats after the 1872 and 1874 elections.",
            "| House election | Democrats | Republicans | Others |\n| 1872 | 88 | 199 | 5 |\n| 1874 | 182 | 103 | 8 |"),
        doc(5, "text", "1876", "Cruikshank: the amendment binds states, not private men",
            "United States v. Cruikshank, 92 U.S. 542 (1876), majority opinion of Chief Justice Morrison Waite. Public domain.",
            "Chief Justice Waite, overturning the federal convictions from the Colfax Massacre prosecutions.",
            "\u201cThe fourteenth amendment prohibits a State from depriving any person of life, liberty, or property, without due process of law; but this adds nothing to the rights of one citizen as against another. . . . The fourteenth amendment prohibits a State from denying to any person within its jurisdiction the equal protection of the laws; but this provision does not, any more than the one which precedes it, and which we have just considered, add any thing to the rights which one citizen has under the Constitution against another.\u201d"),
        doc(6, "table", "1876", "The disputed presidential election",
            "Rutherford B. Hayes Presidential Library & Museums, \u201cFrequently Asked Questions on the 1876 Election.\u201d",
            "The Hayes Presidential Library\u2019s figures for the disputed election of 1876.",
            "| 1876 presidential election | Samuel J. Tilden (Democrat) | Rutherford B. Hayes (Republican) |\n| Popular vote | 4,288,546 | 4,034,311 |\n| Electoral votes, first count | 184 | 165 |\n\nTwenty electoral votes were disputed: Florida (4), Louisiana (8), South Carolina (7), and one from Oregon. A candidate needed 185 electoral votes to win."),
        doc(7, "text", "March 5, 1877", "Hayes promises local self-government",
            "Rutherford B. Hayes, Inaugural Address, March 5, 1877. Public domain.",
            "President Hayes, days after the disputed election was settled, telling the country his policy for the South.",
            "\u201cThe evils which afflict the Southern States can only be removed or remedied by the united and harmonious efforts of both races, actuated by motives of mutual sympathy and regard; and while in duty bound and fully determined to protect the rights of all by every constitutional means at the disposal of my Administration, I am sincerely anxious to use every legitimate influence in favor of honest and efficient local self-government as the true resource of those States for the promotion of the contentment and prosperity of their citizens.\u201d"),
    ],
    "Thesis: Reconstruction had failed to a great extent by 1877, because the federal government gave up the tools that protected Black rights, though the amendments and Black institutions survived its end.\n"
    "Grouping 1 \u2014 the North steps back: the Amnesty Act (Doc 1) restores former Confederates to office, and the 1874 House swing (Doc 4) shows Northern voters turning from Reconstruction to hard times.\n"
    "Grouping 2 \u2014 the courts narrow the amendments: Slaughter-House (Doc 2) splits citizenship and Cruikshank (Doc 5) leaves private violence to the states.\n"
    "Grouping 3 \u2014 the end on the ground: Nast (Doc 3) shows terror undoing freedom, the disputed election (Doc 6) forces a bargain, and Hayes (Doc 7) announces local self-government as the troops leave.\n"
    "Outside evidence: the Panic of 1873; the Mississippi Plan of 1875; United States v. Reese (1876); the Exodus of 1879.\n"
    "Complexity: the same five years that ended federal enforcement left the amendments in the Constitution and Black churches and schools standing, so the failure was of enforcement, not of every gain.",
    ["Amnesty Act of May 22, 1872, ch. 193, 17 Stat. 142",
     "Slaughter-House Cases, 83 U.S. 36 (1873)",
     "Thomas Nast, Harper\u2019s Weekly, October 24, 1874",
     "United States v. Cruikshank, 92 U.S. 542 (1876)",
     "Rutherford B. Hayes, Inaugural Address, March 5, 1877"],
    figures=[fig(49, "dbq", NAST_FILE, NAST_CAPTION, NAST_ALT, NAST_URL)]))

QUESTIONS.append(dbq(50,
    "Evaluate the extent to which the promises of Reconstruction were kept for African Americans between 1865 and 1903.",
    [
        doc(1, "text", "1867", "Sharecropping contract: half the crop, after the debts are settled",
            "Labor contract, Records of the Field Offices for the State of Mississippi, Bureau of Refugees, Freedmen, and Abandoned Lands, 1865\u20131872 (National Archives Microfilm M1907, roll 47). Public domain.",
            "A Freedmen\u2019s Bureau labor contract from Mississippi, written between a landowner and freed workers.",
            "\u201c\u2026the Parties of the second Part are entitled to receive one half of all crops they may cultivate after a full and entire settlement of all claims the Party of the first Part may have against them arising under this Contract\u2026 they further agree that said portion of all crops \u2026 shall not be used or removed from the Plantation until all their indebtedness to the Party of the first Part is fully and satisfactorily settled.\u201d"),
        doc(2, "text", "March 1, 1875", "Civil Rights Act: equal enjoyment of public places",
            "Civil Rights Act of March 1, 1875, Section 1, 18 Stat. 335. Public domain.",
            "Congress, in its last great Reconstruction law, promising equal access to inns, trains, and theaters.",
            "\u201cThat all persons within the jurisdiction of the United States shall be entitled to the full and equal enjoyment of the accommodations, advantages, facilities, and privileges of inns, public conveyances on land or water, theaters, and other places of public amusement; subject only to the conditions and limitations established by law, and applicable alike to citizens of every race and color, regardless of any previous condition of servitude.\u201d"),
        doc(3, "text", "1876", "Reese: the amendment does not confer the vote",
            "United States v. Reese, 92 U.S. 214 (1876), majority opinion of Chief Justice Morrison Waite. Public domain.",
            "Chief Justice Waite, in the first Supreme Court decision on the Fifteenth Amendment.",
            "\u201cThe Fifteenth Amendment does not confer the right of suffrage upon any one. It prevents the States, or the United States, however, from giving preference, in this particular, to one citizen of the United States over another on account of race, color, or previous condition of servitude.\u201d"),
        doc(4, "text", "1880", "Senate report: the flight to Kansas",
            "Minority report, Senate Select Committee investigating the Negro Exodus, Senate Report 693, 46th Congress, 2nd Session (1880). Public domain.",
            "The minority of a Senate committee, reporting on why Black Southerners were fleeing to Kansas.",
            "\u201cIn the spring of 1879, thousands of colored people, unable longer to endure the intolerable hardships, injustice, and suffering inflicted upon them by a class of Democrats in the South, had, in utter despair, fled panic-stricken from their homes and sought protection among strangers in a strange land. . . . Homeless, penniless, and in rags, these poor people were thronging the wharves of Saint Louis, crowding the steamers on the Mississippi River, and in pitiable destitution throwing themselves upon the charity of Kansas.\u201d"),
        doc(5, "text", "1883", "Civil Rights Cases: \u201ca mere citizen\u201d",
            "Civil Rights Cases, 109 U.S. 3 (1883), majority opinion of Justice Joseph P. Bradley. Public domain.",
            "Justice Bradley, for an 8\u20131 Court, striking down the Civil Rights Act of 1875.",
            "\u201cWhen a man has emerged from slavery, and, by the aid of beneficent legislation, has shaken off the inseparable concomitants of that state, there must be some stage in the progress of his elevation when he takes the rank of a mere citizen, and ceases to be the special favorite of the laws, and when his rights as a citizen, or a man, are to be protected in the ordinary modes by which other men\u2019s rights are protected.\u201d"),
        doc(6, "text", "1901", "Washington remembers the day of freedom",
            "Booker T. Washington, Up From Slavery: An Autobiography (1901), Chapter 1. Public domain.",
            "Booker T. Washington, remembering as an adult the day his family learned they were free.",
            "\u201c\u2026some man who seemed to be a stranger (a United States officer, I presume) made a little speech and then read a rather long paper\u2014the Emancipation Proclamation, I think. After the reading we were told that we were all free, and could go when and where we pleased. My mother, who was standing by my side, leaned over and kissed her children, while tears of joy ran down her cheeks. She explained to us what it all meant, that this was the day for which she had been so long praying, but fearing that she would never live to see.\u201d"),
        doc(7, "text", "1903", "Du Bois: the problem of the color-line",
            "W. E. B. Du Bois, The Souls of Black Folk (1903), Chapter 2, \u201cOf the Dawn of Freedom.\u201d Public domain.",
            "W. E. B. Du Bois, opening his chapter on the aftermath of Reconstruction.",
            "\u201cThe problem of the twentieth century is the problem of the color-line,\u2014the relation of the darker to the lighter races of men in Asia and Africa, in America and the islands of the sea. It was a phase of this problem that caused the Civil War; and however much they who marched South and North in 1861 may have fixed on the technical points, of union and local autonomy as a shibboleth, all nevertheless knew, as we know, that the question of Negro slavery was the real cause of the conflict.\u201d"),
    ],
    "Thesis: the promises of Reconstruction were kept only to a small extent, because freedom and citizenship were written into law but never secured in daily life, though Black institutions and the amendments themselves endured.\n"
    "Grouping 1 \u2014 the economic promise broken: the sharecropping contract (Doc 1) shows freed workers bound by debt instead of given land.\n"
    "Grouping 2 \u2014 the legal promise narrowed: the Civil Rights Act (Doc 2) promises equal public life, but Reese (Doc 3) and the Civil Rights Cases (Doc 5) take the promise apart in the courts.\n"
    "Grouping 3 \u2014 the human answer: the Exodus report (Doc 4) shows families fleeing, while Washington (Doc 6) remembers freedom\u2019s joy and Du Bois (Doc 7) names the color-line that remained.\n"
    "Outside evidence: the Freedmen\u2019s Bureau schools and Howard and Fisk Universities; the Compromise of 1877; the Mississippi Plan of 1875; Plessy v. Ferguson (1896).\n"
    "Complexity: the same era that failed to keep its promises still left Black churches, schools, and colleges standing, and the amendments waiting to be enforced again.",
    ["Labor contract, Freedmen\u2019s Bureau records for Mississippi (National Archives Microfilm M1907, roll 47)",
     "Civil Rights Act of March 1, 1875, Section 1, 18 Stat. 335",
     "United States v. Reese, 92 U.S. 214 (1876)",
     "Minority report, Senate Report 693 (1880)",
     "Civil Rights Cases, 109 U.S. 3 (1883)",
     "Booker T. Washington, Up From Slavery (1901)",
     "W. E. B. Du Bois, The Souls of Black Folk (1903)"]))

# ---------------------------------------------------------------- LEQ
LEQ_RUBRIC = [
    {"points": 1, "skill": "6.A",
     "criterion": "Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which Reconstruction changed the lives of African Americans between 1865 and 1877, with a clear line of reasoning.",
     "notEarned": "Restating the prompt with no claim about the extent does not earn the point."},
    {"points": 1, "skill": "4.B",
     "criterion": "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as the Civil War and emancipation, the destruction of slavery, or the debate over who would control Reconstruction.",
     "notEarned": "A sentence of background with no link to the argument, or background from a later century, does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence (first point): earns the point for describing at least two specific and relevant pieces of evidence, such as the examples named in the outline.",
     "notEarned": "General statements with no specific example do not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence (second point): earns the point for using evidence to support the argument throughout, not as a list, showing how the evidence builds the claim step by step.",
     "notEarned": "Listing examples with no explanation of how they support the argument does not earn the point."},
    {"points": 1, "skill": "6.C",
     "criterion": "Analysis and reasoning (continuity and change): earns the point for explaining how the evidence shows continuity and change over time, linking examples to the thesis.",
     "notEarned": "Listing examples with no explanation of how they show continuity or change does not earn the point."},
    {"points": 1, "skill": "6.D",
     "criterion": "Analysis and reasoning (complexity): earns the point for a complex argument, such as qualifying the thesis by region or by group, or weighing change against continuity.",
     "notEarned": "A second example with no qualification or weighing does not earn the point."},
]

QUESTIONS.append({
    "id": "apush-leq-0054", "type": "leq", "unit": 5,
    "topics": ["5.11"], "lesson": LESSON, "status": "draft", "pool": "practice",
    "difficulty": 4, "skills": ["6.A", "6.B"], "themes": ["PCE", "SOC"],
    "reasoning": "continuity-change", "grounding": dict(GROUNDING),
    "source": "original; no stimulus",
    "stimulus": None, "stimulus_set": None,
    "prompt": "Reconstruction promised Black Southerners citizenship, the vote, and a new start, yet by 1877 federal troops had left the South and white Democrats ruled every former Confederate state.\n\nEvaluate the extent to which Reconstruction changed the lives of African Americans between 1865 and 1877.\n\nYour argument must address continuity and change over time, and must be supported by specific evidence from the period 1865\u20131877.",
    "totalPoints": 6, "rubric": LEQ_RUBRIC,
    "modelOutline": "Thesis: Reconstruction changed the lives of African Americans to a great extent in law and politics, because it ended slavery and made them citizens and voters, but only to a small extent in daily life, because land, safety, and steady work stayed out of reach.\n"
    "Evidence bucket 1 \u2014 law and citizenship: the Thirteenth, Fourteenth, and Fifteenth Amendments; the Civil Rights Act of 1866; the Freedmen\u2019s Bureau and its schools; Black officeholding, including Hiram Revels and Blanche K. Bruce in the Senate.\n"
    "Evidence bucket 2 \u2014 the undoing: the Panic of 1873 and the Democratic House of 1874; the Amnesty Act of 1872; the Slaughter-House Cases, Cruikshank, and Reese; the Mississippi Plan of 1875; the Compromise of 1877 and the withdrawal of troops.\n"
    "Evidence bucket 3 \u2014 daily life and continuity: sharecropping and debt replacing slavery\u2019s labor system; the White League and the Ku Klux Klan; Black churches, schools, and colleges that endured.\n"
    "Complexity: the same era that rewrote the Constitution left land ownership almost untouched, so political citizenship changed faster than economic life, and the rights that needed federal troops faded when the troops left.",
})
QUESTIONS[-1]["grounding"]["primary_sources"] = [
    "Thirteenth Amendment to the Constitution (ratified December 6, 1865)",
    "Fourteenth Amendment to the Constitution (ratified 1868)",
    "Fifteenth Amendment to the Constitution (ratified 1870)",
    "Slaughter-House Cases, 83 U.S. 36 (1873)",
    "United States v. Cruikshank, 92 U.S. 542 (1876)",
    "United States v. Reese, 92 U.S. 214 (1876)",
    "Amnesty Act of May 22, 1872, ch. 193, 17 Stat. 142",
    "Rutherford B. Hayes, Inaugural Address, March 5, 1877",
]

# ---------------------------------------------------------------- Write + self-check
def words(s):
    return len(str(s).split())

def check():
    errs, warns = [], []
    mcqs = [q for q in QUESTIONS if q["type"] == "mcq"]
    keys = Counter(q["answerKey"] for q in mcqs)
    diffs = Counter(q["difficulty"] for q in mcqs)
    print("MCQ keys:", dict(keys), "difficulty (2/3/4):", diffs.get(2, 0), diffs.get(3, 0), diffs.get(4, 0))
    print("test pool:", sorted(q["id"] for q in QUESTIONS if q.get("pool") == "test"))
    if sorted(keys.values()) != [9, 9, 9, 9]:
        errs.append(f"key distribution not 9/9/9/9: {dict(keys)}")
    if (diffs.get(2, 0), diffs.get(3, 0), diffs.get(4, 0)) != (7, 13, 16):
        errs.append(f"difficulty not 7/13/16: {dict(diffs)}")
    seen_sets = {}
    for q in QUESTIONS:
        qid = q["id"]
        if q["type"] == "mcq":
            st = q.get("stimulus") or {}
            qw = words(q["stem"]) + sum(words(o["text"]) for o in q["options"]) + words(st.get("text", ""))
            gw = words(q["rationales"]["general"])
            if not (60 <= gw <= 120):
                errs.append(f"{qid}: general {gw}w (want 60-120)")
            if gw >= qw:
                errs.append(f"{qid}: general {gw}w not shorter than question {qw}w")
            if "Remember:" not in q["rationales"]["general"]:
                errs.append(f"{qid}: general missing Remember:")
            # key longest rule
            ow = {o["key"]: words(o["text"]) for o in q["options"]}
            mx = max(ow.values())
            longest = [k for k, v in ow.items() if v == mx]
            if len(longest) == 1 and longest[0] == q["answerKey"] and mx - sorted(ow.values())[-2] > 1:
                errs.append(f"{qid}: key sole longest by >1 word: {ow}")
            # rationale lines / sentences
            for k in "ABCD":
                r = q["rationales"][k]
                if len([l for l in r.split("\n") if l.strip()]) > 2:
                    errs.append(f"{qid}: rationale {k} >2 lines")
            kn = q["rationales"][q["answerKey"]]
            ns = len([x for x in re.split(r"[.!?]\s+", kn.strip()) if x.strip()])
            if not (1 <= ns <= 3):
                errs.append(f"{qid}: key note {ns} sentences (want 1-3)")
            # banned tone
            blob = json.dumps(q, ensure_ascii=False)
            for pat in [r"\btrap\b", r"trick question", r"\bgotcha\b", r"fall for", r"designed to catch"]:
                if re.search(pat, blob, re.I):
                    errs.append(f"{qid}: banned tone {pat}")
            if "!" in q["stem"] or "!" in q["rationales"]["general"]:
                warns.append(f"{qid}: exclamation mark present")
            s = q.get("stimulus_set")
            if s:
                seen_sets.setdefault(s, []).append(qid)
        if q["type"] == "saq":
            for p in q["parts"]:
                ns = len([x for x in re.split(r"[.!?]\s+", p["modelAnswer"].strip()) if x.strip()])
                if not (2 <= ns <= 4):
                    errs.append(f"{qid} part {p['part']}: modelAnswer {ns} sentences (want 2-4)")
        if q["type"] in ("dbq", "leq"):
            if isinstance(q.get("modelOutline"), str):
                for i, line in enumerate(q["modelOutline"].split("\n")):
                    if words(line) > 90:
                        errs.append(f"{qid}: modelOutline line {i} {words(line)}w >90")
    for s, ids in sorted(seen_sets.items()):
        print(f"set {s}: {len(ids)} {ids}")
        if not (2 <= len(ids) <= 5):
            errs.append(f"set {s}: {len(ids)} questions")
    # byte-identical stimuli within sets
    for s, ids in seen_sets.items():
        stims = {json.dumps(next(q for q in QUESTIONS if q["id"] == i)["stimulus"], sort_keys=True, ensure_ascii=False) for i in ids}
        if len(stims) != 1:
            errs.append(f"set {s}: stimuli not byte-identical")
    print("ERRORS:", len(errs))
    for e in errs:
        print("  ERR:", e)
    print("WARNINGS:", len(warns))
    for w in warns:
        print("  WARN:", w)
    return errs

def main():
    for q in QUESTIONS:
        path = os.path.join(QDIR, q["id"] + ".json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(q, f, ensure_ascii=False, indent=1)
            f.write("\n")
    print(f"wrote {len(QUESTIONS)} files")
    errs = check()
    sys.exit(1 if errs else 0)

if __name__ == "__main__":
    main()
