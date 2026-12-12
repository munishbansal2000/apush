#!/usr/bin/env python3
"""Build APUSH Unit 4 Topic 4.9 questions (draft). Writer: topic 4.9 agent.
Writes questions/apush-mcq-1014..1043, apush-saq-0120..0121,
apush-dbq-0029, apush-leq-0041. Self-checks counts/lengths; the parent
runs the validator. Run from ~/workspace/apush/build/passmaster/."""
import json, os, re, sys

QDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "questions")
BANNED = [r"\btrap\b", r"trick question", r"\bgotcha\b", r"fall for",
          r"designed to catch", r"don't be fooled", r"watch out for"]
ERRORS = []

def w(s):
    return len(str(s).split())

def check_tone(s, where):
    for pat in BANNED:
        if re.search(pat, str(s), re.I):
            ERRORS.append(f"{where}: banned phrase {pat!r} in {str(s)[:60]!r}")

def mcq(num, diff, key, pool, set_id, stim_kind, stim_text, stim_note,
        stem, opts, rat, general, skills, themes, reasoning, figs=None,
        books=None, prim=None):
    """opts: list of 4 (text, misconception-or-None) in A-D order."""
    assert len(opts) == 4 and len(rat) == 4
    keys = ["A", "B", "C", "D"]
    assert key in keys
    for k, (text, misc) in zip(keys, opts):
        check_tone(text, f"mcq-{num} option {k}")
        if misc:
            check_tone(misc, f"mcq-{num} misc {k}")
            assert len(misc) >= 10, f"mcq-{num} misc {k} too short"
        if k == key:
            assert misc is None, f"mcq-{num}: key {k} must not carry misconception"
        else:
            assert misc is not None, f"mcq-{num}: distractor {k} needs misconception"
    # key-length rule: key not sole longest by more than 1 word vs longest distractor
    lens = [w(t) for t, _ in opts]
    ki = keys.index(key)
    longest_dist = max(l for i, l in enumerate(lens) if i != ki)
    assert lens[ki] <= longest_dist + 1, (
        f"mcq-{num}: key {lens[ki]}w vs longest distractor {longest_dist}w")
    # general note 60-120 words, ends with Remember line
    gw = w(general)
    assert 60 <= gw <= 120, f"mcq-{num}: general {gw}w (want 60-120)"
    assert "Remember:" in general, f"mcq-{num}: general needs Remember line"
    assert general.strip().split("\n")[-1].strip().startswith("Remember:"), \
        f"mcq-{num}: general must END with Remember line"
    for line in general.split("\n"):
        assert w(line) <= 90, f"mcq-{num}: general line {w(line)}w"
    for k in keys:
        r = rat[k]
        assert len(r.strip()) >= 25, f"mcq-{num}: rationale {k} too short"
        assert len([l for l in r.split("\n") if l.strip()]) <= 2, \
            f"mcq-{num}: rationale {k} over 2 lines"
        check_tone(r, f"mcq-{num} rationale {k}")
    check_tone(stem, f"mcq-{num} stem")
    qwords = w(stem) + sum(lens) + w(stim_text)
    assert gw < qwords, f"mcq-{num}: general {gw}w not shorter than question {qwords}w"
    assert "!" not in general and "!" not in stem, f"mcq-{num}: exclamation mark"
    q = {
        "id": f"apush-mcq-{num:04d}", "type": "mcq", "unit": 4,
        "topics": ["4.9"], "lesson": "apush-u4-l4", "status": "draft",
        "pool": pool, "difficulty": diff, "answerKey": key,
        "skills": skills, "themes": themes, "reasoning": reasoning,
        "grounding": {"books": books, "primary_sources": prim or []},
        "stimulus": {"kind": stim_kind, "text": stim_text, "source_note": stim_note},
        "stimulus_set": set_id,
        "source": "original; stimulus as described in the stimulus source note",
        "stem": stem,
        "options": [{"key": k, "text": t, **({"misconception": m} if m else {})}
                    for k, (t, m) in zip(keys, opts)],
        "rationales": {**rat, "general": general},
    }
    if figs:
        q["figures"] = figs
    return q

B49A = {"book": "barrons-2027", "chapter": "Chapter 6",
        "section": "Topic 4.9 The Development of an American Culture, A. The Emergence of a National Culture"}
B49B = {"book": "barrons-2027", "chapter": "Chapter 6",
        "section": "Topic 4.9 The Development of an American Culture, B. European Romanticism and American Culture"}
B410T = {"book": "barrons-2027", "chapter": "Chapter 6",
         "section": "Topic 4.10 The Second Great Awakening, Transcendentalism"}
P8 = {"book": "princeton-25e", "chapter": "Chapter 8",
      "section": "Religious and Social Movements"}

def fig(qid, file, url, caption, alt):
    return {"id": f"fig-{qid}", "file": file, "source_url": url,
            "license": "Public domain", "caption": caption, "alt": alt}

OXBOW_URL = "https://upload.wikimedia.org/wikipedia/commons/b/b1/Cole_Thomas_The_Oxbow_%28The_Connecticut_River_near_Northampton_1836%29.jpg"
OXBOW_CAP = "Thomas Cole, The Oxbow, 1836. Stormy wilderness at left, sunny farmland at right."
OXBOW_ALT = "Thomas Cole's 1836 painting The Oxbow: a storm-darkened wooded hillside at left, the Connecticut River bending through sunny farmland at right, a tiny artist with an easel on the rocks below"
COE_URL = "https://upload.wikimedia.org/wikipedia/commons/6/64/Cole_Thomas_The_Course_of_Empire_Destruction_1836.jpg"
COE_CAP = "Thomas Cole, The Course of Empire: Destruction, 1836. A burning classical city, crowds fleeing, a statue toppling."
COE_ALT = "Thomas Cole's 1836 painting of a burning classical city: crowds flee across a bridge while a huge statue topples from its pedestal at right and smoke fills the sky"
FULLER_URL = "https://upload.wikimedia.org/wikipedia/commons/9/9c/Margaret_Fuller_by_John_Plumbe%2C_Jr.%2C_1846%2C_sixth-plate_daguerreotype%2C_from_the_National_Portrait_Gallery_-_NPG-B8000006C_1.jpg"
FULLER_CAP = "Margaret Fuller, daguerreotype, 1846. Fuller sits reading, her hand to her forehead."
FULLER_ALT = "An 1846 daguerreotype of Margaret Fuller in a gilt case, seated in profile reading a book on a stand, her hand raised to her forehead"

QS = []

# ---------------- Set A: Webster's dictionary ----------------
STIM_A = ("In 1828 Noah Webster published An American Dictionary of the English "
          "Language. Webster gave American words American spellings: color for "
          "colour, center for centre, defense for defence, traveling for "
          "travelling. He wanted a dictionary that belonged to the United "
          "States, not to Britain.")
NOTE_A = ("Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.9 A: Webster "
          "sought to codify a specifically American dictionary, separate from "
          "British English, publishing his American Dictionary of the English "
          "Language in 1828. Spelling examples are Webster's standard American "
          "forms. Original synthesis, not a quotation.")
QS.append(mcq(1014, 2, "B", "practice", "webster-dictionary-49", "text", STIM_A, NOTE_A,
    "Webster's dictionary best illustrates which of the following developments?",
    [("The growth of factory towns along New England rivers",
      "Mills and dictionaries both grew in the 1820s, so it is easy to tie any new book to the factories."),
     ("The growth of a distinct American national culture",
      None),
     ("The religious revivals of the Second Great Awakening",
      "Revival preachers also published books, so it is easy to link Webster's work to religion."),
     ("The spread of slavery into the southwestern territories",
      "Slavery spread in the same decades, so it is easy to attach any 1820s development to it.")],
    {"A": "The dictionary was about language and national identity, not about mill towns or factory work.",
     "B": "Webster deliberately made American English its own system, separate from British English.",
     "C": "Webster's project was about words and spelling, not about revival preaching or conversion.",
     "D": "The dictionary said nothing about slavery or where it spread; its subject was American English."},
    "1. Ask what Webster actually did. He wrote a dictionary with American spellings.\n"
    "2. Ask why that mattered. A nation that spells its own words is saying its language is its own.\n"
    "Background: Barron's places Webster in the national culture that grew after the War of 1812.\n"
    "Remember: a dictionary can be a declaration of independence, written one spelling at a time.",
    ["2.A"], ["ARC", "NAT"], "continuity-change", books=[B49A]))

QS.append(mcq(1015, 3, "D", "practice", "webster-dictionary-49", "text", STIM_A, NOTE_A,
    "Webster's choice of American spellings most directly reflected which of the following?",
    [("A belief that British books were better than American ones",
      "Webster borrowed the dictionary form from Britain, so it is easy to think he admired British books."),
     ("A desire to make trade with Britain easier",
      "Dictionaries and trade both cross the Atlantic, so it is easy to tie spelling to commerce."),
     ("The spread of public schools in the South",
      "Schools used Webster's books, so it is easy to work backward from classrooms to his motive."),
     ("Postwar national pride, and a wish for American English",
      None)],
    {"A": "Webster broke from British spelling on purpose; he did not treat British books as better.",
     "B": "Spelling reform does not help merchants sell goods; its purpose was cultural, not commercial.",
     "C": "Schools came later and used the dictionary; they did not cause Webster to change the spellings.",
     "D": "After the War of 1812, Americans wanted a culture of their own, and Webster gave their language an American shape."},
    "1. Start with the stimulus. Webster changed colour to color and centre to center.\n"
    "2. Ask what those changes announce. They mark the language as plainly American, not British.\n"
    "Background: the War of 1812 stirred national feeling, and Barron's ties Webster's dictionary to that mood.\n"
    "Remember: small differences in spelling can carry a large claim about who a people are.",
    ["3.A"], ["ARC", "NAT"], "causation", books=[B49A]))

QS.append(mcq(1016, 3, "A", "practice", "webster-dictionary-49", "text", STIM_A, NOTE_A,
    "Which of the following would Webster's work most likely have encouraged?",
    [("American writers using American settings and American speech",
      None),
     ("Merchants importing more British books for American readers",
      "American readers still bought British books, so it is easy to think Webster wanted more of them."),
     ("Churches returning to British prayer books",
      "Churches and dictionaries are both books, so it is easy to connect them."),
     ("States adopting British common law without any change",
      "American law did borrow from Britain, so it is easy to extend that borrowing to everything.")],
    {"A": "Once the language itself was declared American, writers could claim American subjects in American words.",
     "B": "Webster wanted Americans to rely less on Britain, not to import more British books.",
     "C": "Webster wrote about spelling and language, not about how churches should worship.",
     "D": "Webster's whole point was to change what America took from Britain, not to adopt it unchanged."},
    "1. Follow the logic of the dictionary. If American English is its own language, it deserves its own books.\n"
    "2. Picture the next step. Writers take the hint and set stories in America, in American speech.\n"
    "Background from the books: Irving and Cooper soon did exactly that, turning American places into literature.\n"
    "Remember: when a people name their language as their own, their stories usually follow.",
    ["4.B"], ["ARC", "WXT"], "causation", books=[B49A, B49B]))

# ---------------- Set B: The Oxbow ----------------
STIM_B = ("Thomas Cole's The Oxbow (View from Mount Holyoke, Northampton, "
          "Massachusetts, after a Thunderstorm), painted in 1836, looks down from "
          "a high, storm-darkened hillside. On the left, a gnarled tree leans over "
          "wild forest under black clouds. On the right, the Connecticut River "
          "bends through sunny, cleared farmland dotted with fields and small "
          "boats. A tiny figure with an easel stands on the rocks at lower right.")
NOTE_B = ("Painting: Thomas Cole, The Oxbow, 1836 (Metropolitan Museum of Art). "
          "Public domain; image viewed before writing. Description records only "
          "what the painting visibly shows.")
QS.append(mcq(1017, 4, "C", "test", "cole-oxbow-49", "image", STIM_B, NOTE_B,
    "The contrast between the two halves of the painting most directly suggests which of the following?",
    [("Cole believed farming would destroy every American forest within a decade",
      "The dark storm clouds look like a warning, so it is easy to read a fixed deadline into them."),
     ("The Connecticut River valley was still unsettled wilderness in 1836",
      "The wild left half is so vivid that it is easy to miss the farms on the right."),
     ("American nature, both wild and being settled, held meaning for painters",
      None),
     ("European ruins were the best subject for American painters",
      "European landscape painting used ruins, so it is easy to assume Cole wanted them too.")],
    {"A": "Cole shows farms already thriving on the right; he does not predict a date for the forests to vanish.",
     "B": "The sunny right half plainly shows cleared fields and boats, so the valley was already settled.",
     "C": "The painting holds wilderness and farmland side by side, and the storm light makes the meeting feel momentous.",
     "D": "America had no ancient ruins, so Cole painted wilderness instead; ruins were Europe's subject, not his."},
    "1. Read the painting in two halves. Left: storm, wild forest, a leaning tree. Right: sun, river, farms.\n"
    "2. Ask what the split means. Cole is watching settlement arrive in the wilderness, and he paints the meeting itself.\n"
    "Background from the books: Hudson River School painters prized wild nature and felt civilization closing in on it.\n"
    "Remember: when a painting splits its scene in two, compare the halves before you decide what it means.",
    ["2.C"], ["ARC", "GEO"], "continuity-change",
    figs=[fig("apush-mcq-1017", "u4/original-misc-us-culture-13.jpg", OXBOW_URL, OXBOW_CAP, OXBOW_ALT)],
    books=[B49B, P8]))

QS.append(mcq(1018, 2, "A", "practice", "cole-oxbow-49", "image", STIM_B, NOTE_B,
    "The Oxbow is most closely associated with which of the following?",
    [("The Hudson River School",
      None),
     ("The Ashcan School",
      "Both are named American art schools, so it is easy to pick the familiar-sounding one."),
     ("Abstract expressionism",
      "Both are famous American art movements, so it is easy to pick the better-known name."),
     ("Federalist portrait painting",
      "Early American painting means portraits to many students, so it is easy to answer with portraits.")],
    {"A": "Cole founded the Hudson River School, and The Oxbow is one of its best-known landscapes.",
     "B": "The Ashcan School painted city streets a century later, not wilderness in the 1830s.",
     "C": "Abstract expressionism belongs to the twentieth century, long after Cole's death.",
     "D": "Federalist-era painters made portraits of leaders; Cole painted vast landscapes instead."},
    "1. Name the painter. The stimulus names Thomas Cole and the year 1836.\n"
    "2. Match the painter to his school. Cole founded the Hudson River School of American landscape painting.\n"
    "Background: the school flourished from the 1820s to the 1870s, painting the wild American wilderness.\n"
    "Remember: link the work to its maker first, then link the maker to the movement.",
    ["1.B"], ["ARC"], "comparison",
    figs=[fig("apush-mcq-1018", "u4/original-misc-us-culture-13.jpg", OXBOW_URL, OXBOW_CAP, OXBOW_ALT)],
    books=[B49B, P8]))

QS.append(mcq(1019, 4, "D", "practice", "cole-oxbow-49", "image", STIM_B, NOTE_B,
    "Cole's tiny figure with an easel at lower right most likely shows which of the following?",
    [("The painter was paid by the farmers whose land he painted",
      "The figure stands near the farmland, so it is easy to assume the farmers hired him."),
     ("The scene was painted outdoors in a single stormy afternoon",
      "The storm looks freshly observed, so it is easy to think Cole finished it on the spot."),
     ("Cole thought artists should stay out of nature entirely",
      "The figure is so small that it is easy to read it as unimportant or unwelcome."),
     ("The artist placing himself inside the landscape, watching civilization meet wilderness",
      None)],
    {"A": "Nothing in the painting says who paid Cole; the figure is an artist at work, not a receipt.",
     "B": "A canvas this large was finished in the studio from sketches, not in one afternoon on a hilltop.",
     "C": "The figure is painting the view, not avoiding it; Cole put himself in the scene on purpose.",
     "D": "The tiny easel figure is Cole himself, standing where wild land and farmed land meet."},
    "1. Find the figure. The stimulus places a tiny artist with an easel on the rocks at lower right.\n"
    "2. Ask why Cole shrank himself into his own painting. He is a witness, small against the land, watching the change.\n"
    "Background: Hudson River School painters often set small figures in vast nature to show its scale.\n"
    "Remember: a tiny figure in a huge landscape is usually there to show you how big the land is.",
    ["3.B"], ["ARC", "GEO"], "causation",
    figs=[fig("apush-mcq-1019", "u4/original-misc-us-culture-13.jpg", OXBOW_URL, OXBOW_CAP, OXBOW_ALT)],
    books=[B49B]))

# ---------------- Set C: Emerson, Self-Reliance ----------------
STIM_C = ('Ralph Waldo Emerson, "Self-Reliance," 1841: "Trust thyself: every '
          'heart vibrates to that iron string. Accept the place the divine '
          'providence has found for you, the society of your contemporaries, '
          'the connection of events."')
NOTE_C = ("Verbatim quotation from Ralph Waldo Emerson, \"Self-Reliance,\" "
          "Essays: First Series (1841). Public domain; wording checked against "
          "the published text.")
QS.append(mcq(1020, 3, "B", "practice", "emerson-self-reliance-49", "text", STIM_C, NOTE_C,
    "Emerson's main idea in this passage is that individuals should do which of the following?",
    [("Obey the customs of their society without question",
      "Emerson mentions 'the society of your contemporaries,' so it is easy to read that as obedience."),
     ("Trust their own judgment over the expectations of others",
      None),
     ("Seek wealth through hard work in factories",
      "Self-reliance sounds like getting ahead by work, so it is easy to tie it to wages."),
     ("Leave the United States to study in Europe",
      "Emerson knew European thought well, so it is easy to think he sent readers back to Europe.")],
    {"A": "Emerson's first words are 'Trust thyself,' the opposite of obeying custom without question.",
     "B": "The iron string is the reader's own heart; Emerson tells the reader to trust it, not the crowd.",
     "C": "The passage says nothing about factories or wealth; its subject is judgment, not wages.",
     "D": "Emerson wanted Americans to stop imitating Europe, not to sail there to study."},
    "1. Read the first two words. 'Trust thyself' is a command to the reader, not to a crowd.\n"
    "2. Read the image. A heart vibrating to an iron string means an inner guide, not outside opinion.\n"
    "Background: 'Self-Reliance' is the best-known statement of transcendentalist self-trust.\n"
    "Remember: when a passage opens with a command, that command is usually its main idea.",
    ["2.A"], ["ARC", "SOC"], "comparison",
    books=[B410T, P8], prim=["Ralph Waldo Emerson, \"Self-Reliance,\" 1841"]))

QS.append(mcq(1021, 4, "C", "practice", "emerson-self-reliance-49", "text", STIM_C, NOTE_C,
    "The passage best reflects which belief of the transcendentalists?",
    [("Truth comes mainly from careful scientific measurement",
      "Transcendentalists respected nature, so it is easy to think they meant laboratory science."),
     ("Churches and governments should guide each person's conscience",
      "Emerson mentions divine providence, so it is easy to think he meant churches should lead."),
     ("Each person holds something divine within, known by intuition",
      None),
     ("Salvation is decided before birth and cannot be changed",
      "Emerson grew up among New England churches, so it is easy to attach the old Puritan doctrine to him.")],
    {"A": "Transcendentalists put intuition above measurement; the passage appeals to the heart, not to data.",
     "B": "Emerson tells the reader to trust the self, not to hand conscience over to a church or a government.",
     "C": "The divine providence Emerson names works inside the person, through the heart's own string.",
     "D": "Predestination is the old Puritan view the transcendentalists left behind; Emerson preaches self-trust instead."},
    "1. Ask where Emerson puts authority. Not in a book or a church, but in the reader's own heart.\n"
    "2. Name that belief. The divine lives within each person, and intuition can reach it.\n"
    "Background from the books: transcendentalists valued intuition over empirical observation and distrusted institutions.\n"
    "Remember: 'within' is the key word for transcendentalism — truth lives inside the person.",
    ["3.C"], ["ARC", "SOC"], "causation",
    books=[B410T, P8], prim=["Ralph Waldo Emerson, \"Self-Reliance,\" 1841"]))

QS.append(mcq(1022, 4, "A", "test", "emerson-self-reliance-49", "text", STIM_C, NOTE_C,
    "Emerson's essay most directly challenged which of the following?",
    [("Imitating European thought and conforming to custom",
      None),
     ("The growth of canals and railroads",
      "Canals and railroads were the big changes of the 1840s, so it is easy to tie any protest to them."),
     ("The election of Andrew Jackson",
      "Emerson wrote in the age of Jackson, so it is easy to make the essay about Jackson."),
     ("The spread of the Second Great Awakening",
      "Revival meetings were everywhere in these years, so it is easy to make the essay answer them.")],
    {"A": "Self-trust is the opposite of copying others; Emerson's whole essay attacks conformity and imitation.",
     "B": "The passage says nothing about canals, railroads, or transportation of any kind.",
     "C": "Emerson does not name Jackson or any election; his target is how people think, not who governs.",
     "D": "The revivals preached conversion through feeling, while Emerson preached trusting the self; they were neighbors, not his target."},
    "1. Ask what 'trust thyself' pushes against. It pushes against taking your opinions from others.\n"
    "2. Widen the lens. Emerson's larger target was Americans repeating Europe and repeating each other.\n"
    "Background: in 'The American Scholar' Emerson called for an end to apprenticeship to foreign learning.\n"
    "Remember: to find what a writer challenges, look for the opposite of what the writer praises.",
    ["4.A"], ["ARC", "NAT"], "continuity-change",
    books=[B410T, P8], prim=["Ralph Waldo Emerson, \"Self-Reliance,\" 1841"]))

# ---------------- Set D: Cooper ----------------
STIM_D = ("James Fenimore Cooper's Leatherstocking Tales, including The Last of "
          "the Mohicans (1826), follow the frontiersman Natty Bumppo through "
          "the forests of New York during the wars of the 1700s. Cooper's "
          "novels mixed adventure with descriptions of the wilderness, and they "
          "sold widely in the United States and in Europe.")
NOTE_D = ("Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.9 B: Cooper "
          "was perhaps the most successful American romantic writer, and his "
          "Leatherstocking Tales, including The Last of the Mohicans (1826), "
          "captured the danger and fascination of the frontier experience. "
          "Original synthesis, not a quotation.")
QS.append(mcq(1023, 2, "D", "practice", "cooper-mohicans-49", "text", STIM_D, NOTE_D,
    "Cooper's novels were distinctively American mainly because they did which of the following?",
    [("Retold British legends about kings and castles",
      "Cooper admired the British writer Sir Walter Scott, so it is easy to think he copied Scott's settings."),
     ("Were written in French for European readers",
      "The novels sold in Europe, so it is easy to think they were written for Europeans."),
     ("Copied the style of Sir Walter Scott without any change",
      "Scott's influence was real, so it is easy to turn influence into exact copying."),
     ("Set popular fiction on the American frontier and in its forests",
      None)],
    {"A": "Cooper set his novels in American forests, not in British castles or courts.",
     "B": "Cooper wrote in English; Europeans read him in translation.",
     "C": "Cooper borrowed Scott's romantic spirit but gave it American settings, which is the point of the stimulus.",
     "D": "The frontier, Natty Bumppo, and the wilderness were new subjects, and readers on both sides of the Atlantic loved them."},
    "1. Ask what is new in the stimulus. A frontiersman in New York forests, not a knight in a castle.\n"
    "2. Ask why that counts as American. The setting itself — the frontier — had never carried a popular novel before.\n"
    "Background: Barron's calls Cooper the most successful American romantic writer, rooted in the frontier.\n"
    "Remember: a new setting can make a whole literature new.",
    ["1.B"], ["ARC", "GEO"], "comparison",
    books=[B49B]))
QS.append(mcq(1024, 3, "B", "practice", "cooper-mohicans-49", "text", STIM_D, NOTE_D,
    "The wide popularity of Cooper's novels in Europe best shows which of the following?",
    [("European readers had stopped reading their own writers",
      "Cooper sold well abroad, so it is easy to think he replaced every European writer."),
     ("American frontier stories that won readers abroad as well",
      None),
     ("The United States had banned British books",
      "American books were now competing with British ones, so it is easy to imagine a ban."),
     ("Cooper wrote mainly to please British critics",
      "Europeans praised Cooper, so it is easy to think he wrote for their approval.")],
    {"A": "Europeans kept reading Scott and their own writers; Cooper joined them on the shelf, he did not clear it.",
     "B": "The stimulus says the novels sold widely in the United States and in Europe alike.",
     "C": "No ban existed; British books still filled American shelves, which is why Cooper's success mattered.",
     "D": "Cooper wrote American frontier stories; European praise followed the books, it did not shape them."},
    "1. Stick to what the stimulus says. The novels 'sold widely in the United States and in Europe.'\n"
    "2. Ask what that proves. An American subject — the frontier — could hold foreign readers too.\n"
    "Background: Barron's notes that Cooper and Irving were internationally popular.\n"
    "Remember: sales across an ocean are evidence that a subject travels, not just a book.",
    ["5.A"], ["ARC", "WXT"], "causation",
    books=[B49B]))

QS.append(mcq(1025, 4, "C", "practice", "cooper-mohicans-49", "text", STIM_D, NOTE_D,
    "A historian using Cooper's novels as evidence about Native peoples should be most careful because the novels do which of the following?",
    [("Were published too recently to be studied as history",
      "The novels feel modern to a student today, so it is easy to call 1826 too recent."),
     ("Contain no information about real attitudes of the time",
      "The novels are fiction, so it is easy to say they show nothing real at all."),
     ("Picture Native peoples through a romantic stereotype, the vanishing Indian",
      None),
     ("Were banned in the South and never read there",
      "The novels deal with race and the frontier, so it is easy to imagine them banned.")],
    {"A": "1826 is deep inside the period; the novels are primary evidence for their own time, not too recent.",
     "B": "Fiction still shows what its readers believed and enjoyed; it is evidence about attitudes, not empty pages.",
     "C": "Cooper's Native heroes are noble figures fading before white settlement, a white writer's image, not a Native voice.",
     "D": "The novels were not banned in the South; they sold across the whole country."},
    "1. Ask who is speaking in the novel. Cooper, a white New York writer, imagines Native characters for white readers.\n"
    "2. Ask what picture he paints. Noble warriors who vanish as the frontier advances — a stereotype, not a self-portrait.\n"
    "Background from the books: the frontier became the first distinctively American literary subject, with the vanishing Indian at its center.\n"
    "Remember: a novel can be true evidence about its author's world and still be a poor witness about the people it pictures.",
    ["3.B"], ["ARC", "SOC"], "continuity-change",
    books=[B49B]))

# ---------------- Set E: Irving ----------------
STIM_E = ("Washington Irving's \"Rip Van Winkle\" (1819) tells of a Dutch "
          "settler in the Catskill Mountains who drinks with strange men, falls "
          "asleep for twenty years, and wakes to find his village changed: the "
          "portrait of King George III has become one of George Washington, and "
          "his neighbors argue about the new republic. Irving first invented the "
          "fictional historian Diedrich Knickerbocker in 1809 to tell a whimsical "
          "history of old New Amsterdam.")
NOTE_E = ("Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.9 B: Irving's "
          "humorous short stories, \"Rip Van Winkle\" (1819) and \"The Legend of "
          "Sleepy Hollow\" (1820), portrayed a fanciful version of America, and "
          "in an 1809 novel he invented the fictional historian Diedrich "
          "Knickerbocker. Original synthesis, not a quotation.")
QS.append(mcq(1026, 3, "A", "practice", "irving-sleepy-hollow-49", "text", STIM_E, NOTE_E,
    "Irving's story most clearly shows the influence of romanticism in which of the following?",
    [("Playful fantasy, fond of an imagined simpler past",
      None),
     ("Its careful statistics about trade and population",
      "The village changes over twenty years, so it is easy to expect numbers about that change."),
     ("Its argument that the Revolution was a mistake",
      "Rip is confused by the new republic, so it is easy to read his confusion as Irving's verdict."),
     ("Its call for Americans to copy British writers",
      "Irving was popular in Britain, so it is easy to think he told Americans to copy Britain.")],
    {"A": "A man sleeping twenty years and waking to a changed world is fantasy with a backward, affectionate glance.",
     "B": "The story gives no trade figures or census numbers; its evidence is a tale, not a table.",
     "C": "Rip's confusion is a joke, not an argument; Irving celebrates the new republic's energy even as he laughs at it.",
     "D": "Irving's American stories were the point; he showed Americans could write their own tales, not copy Britain's."},
    "1. Name the strange part. A twenty-year sleep, strange men in the mountains, a village transformed overnight.\n"
    "2. Match it to romanticism. Feeling, fantasy, and a fond backward glance are the movement's marks.\n"
    "Background from the books: romanticism prized emotion and an imagined past over cold routine.\n"
    "Remember: when a story runs on wonder instead of facts, ask which feeling it is built to give you.",
    ["2.B"], ["ARC"], "comparison",
    books=[B49B]))

QS.append(mcq(1027, 4, "B", "test", "irving-sleepy-hollow-49", "text", STIM_E, NOTE_E,
    "The change from King George's portrait to Washington's in the story most directly points to which of the following?",
    [("Irving's support for returning to British rule",
      "King George's portrait hangs at the start, so it is easy to think Irving missed it."),
     ("The Revolution remaking everyday life in one small village",
      None),
     ("The village's decision to ban all portraits",
      "One portrait replaces another, so it is easy to think portraits themselves were the issue."),
     ("Rip's twenty-year sleep as a real historical event",
      "The story gives exact dates for the sleep, so it is easy to treat it as history.")],
    {"A": "Washington's portrait replaces the king's; the story celebrates the change, it does not mourn it.",
     "B": "A portrait swap on a tavern wall is Irving's shorthand for a whole political world turning over.",
     "C": "Portraits are not banned; one hero simply takes the other's place on the wall.",
     "D": "The sleep is a tall tale, a device that lets Rip miss the Revolution and wake inside its results."},
    "1. Look at the one detail Irving chose. A portrait on a wall, swapped while Rip slept.\n"
    "2. Ask what a swapped portrait stands for. The village's loyalty itself has changed hands.\n"
    "Background: the story compresses twenty years of revolution into one man's nap, so small changes carry large meanings.\n"
    "Remember: in a story, a small object that changes hands often stands for a large change.",
    ["3.D"], ["ARC", "PCE"], "causation",
    books=[B49B]))

QS.append(mcq(1028, 4, "D", "practice", "irving-sleepy-hollow-49", "text", STIM_E, NOTE_E,
    "Irving's invention of Diedrich Knickerbocker best illustrates which of the following?",
    [("A historian who documented New Amsterdam from Dutch archives",
      "Knickerbocker writes a history, so it is easy to take him for a real historian."),
     ("The failure of American writers to find readers",
      "Early American writers struggled, so it is easy to read any invention as a sign of failure."),
     ("Irving's wish to write only for British audiences",
      "Irving sold books in Britain, so it is easy to think Britain was his only audience."),
     ("An American writer inventing a humorous, homegrown voice",
      None)],
    {"A": "Knickerbocker was invented by Irving; the stimulus calls him fictional, and the history is whimsical, not archival.",
     "B": "The Knickerbocker book sold well and made Irving famous; it was a success, not a failure.",
     "C": "Irving wrote American stories for American readers first, and British readers enjoyed them too.",
     "D": "A made-up Dutch historian telling jokes about old New York is an American voice, invented on the spot."},
    "1. Check the stimulus label. Knickerbocker is 'fictional,' and his history is 'whimsical.'\n"
    "2. Ask what inventing him achieved. Irving gave America a comic storyteller of its own, not borrowed from Europe.\n"
    "Background from the books: Irving's stories set the stage for the more serious American writers who followed.\n"
    "Remember: an invented narrator can be the most original thing in a book.",
    ["4.B"], ["ARC", "NAT"], "continuity-change",
    books=[B49B]))

# ---------------- Set F: Thoreau, Walden ----------------
STIM_F = ('Henry David Thoreau, Walden; or, Life in the Woods (1854): "I went '
          'to the woods because I wished to live deliberately, to front only '
          'the essential facts of life, and see if I could not learn what it '
          'had to teach, and not, when I came to die, discover that I had not '
          'lived." Thoreau built a cabin at Walden Pond near Concord, '
          'Massachusetts, and lived there for two years, from 1845 to 1847.')
NOTE_F = ("Verbatim quotation from Henry David Thoreau, Walden; or, Life in the "
          "Woods (1854). Public domain; wording checked against the published "
          "text. The cabin dates are from the book's account.")
QS.append(mcq(1029, 2, "C", "practice", "thoreau-walden-49", "text", STIM_F, NOTE_F,
    "Thoreau went to the woods mainly to do which of the following?",
    [("Survey land for a new railroad",
      "Thoreau lived near a growing town, so it is easy to tie him to its building projects."),
     ("Hide from the government after committing a crime",
      "Thoreau later went to jail, so it is easy to move that jail stay to the start of the story."),
     ("Live simply and learn what life truly required",
      None),
     ("Write a guidebook for farmers",
      "Thoreau grew beans at the pond, so it is easy to think he wrote a farming manual.")],
    {"A": "Thoreau built a cabin to live in, not to survey a railroad line.",
     "B": "The jail stay came later, over a tax; the woods came first, as an experiment in living.",
     "C": "'Live deliberately' and 'the essential facts of life' say it plainly: strip life down and see what it teaches.",
     "D": "Thoreau farmed a little to feed himself, but Walden is a book about living, not a farmer's guide."},
    "1. Read the quote slowly. 'Live deliberately' and 'the essential facts of life' are the whole purpose.\n"
    "2. Match the purpose to the act. A cabin, two years, few possessions — an experiment in simple living.\n"
    "Background: Thoreau lived at the pond from 1845 to 1847 and wrote Walden about it.\n"
    "Remember: when an author states his purpose in his own words, take him at his word.",
    ["2.A"], ["ARC", "SOC"], "causation",
    books=[B410T, P8], prim=["Henry David Thoreau, Walden; or, Life in the Woods (1854)"]))

QS.append(mcq(1030, 3, "A", "practice", "thoreau-walden-49", "text", STIM_F, NOTE_F,
    "Thoreau's experiment at Walden Pond most directly criticized which of the following?",
    [("A market society measuring people by earnings and possessions",
      None),
     ("The building of the Erie Canal across New York",
      "Canals were the great building project of the age, so it is easy to tie any protest to them."),
     ("The growth of American literature and its writers",
      "Thoreau was a writer, so it is easy to think his target was other writers."),
     ("The spread of public schools across Massachusetts",
      "Schools were spreading in Massachusetts, so it is easy to make them the thing he opposed.")],
    {"A": "Living deliberately was Thoreau's answer to a world that priced everything, including people, by output.",
     "B": "The canal opened in 1825, twenty years before Walden; Thoreau's target was how people lived, not a ditch.",
     "C": "Thoreau wrote a book to make his point; he was not protesting books or writers.",
     "D": "Thoreau said nothing against schools; his protest was against measuring life by getting and spending."},
    "1. Ask what 'deliberately' pushes against. A life lived without thinking, chasing wages and goods.\n"
    "2. Name the system behind that life. The market revolution taught people to measure themselves by output.\n"
    "Background from the books: the transcendentalists protested a society that measured people by what they produced.\n"
    "Remember: a protest against a way of life is a protest against the economy that shaped it.",
    ["5.B"], ["ARC", "WXT"], "causation",
    books=[B410T, P8], prim=["Henry David Thoreau, Walden; or, Life in the Woods (1854)"]))

QS.append(mcq(1031, 4, "B", "practice", "thoreau-walden-49", "text", STIM_F, NOTE_F,
    "Thoreau's later essay on civil disobedience (1849) applied the same thinking to politics by arguing which of the following?",
    [("Citizens should always obey the law, whatever it commands",
      "Most writers on government stress obedience, so it is easy to assume Thoreau did too."),
     ("Conscience outranking law, and refusal to support unjust government",
      None),
     ("Only judges may decide whether a law is just",
      "Courts decide laws, so it is easy to hand the whole question to judges."),
     ("Voting is the only proper way to protest",
      "Voting is the usual protest, so it is easy to think Thoreau allowed no other.")],
    {"A": "Thoreau argued the opposite: obedience to an unjust law is itself a failure of conscience.",
     "B": "The essay grew from Thoreau's own night in jail for refusing a poll tax during the Mexican War.",
     "C": "Thoreau put the decision in each person's conscience, not in a courtroom.",
     "D": "Thoreau refused to pay the tax itself; his protest was a deed, not only a ballot."},
    "1. Carry the Walden idea into politics. If the self must live deliberately, it must also judge the laws it lives under.\n"
    "2. Recall the deed behind the essay. Thoreau spent a night in jail rather than pay a tax to a government at war.\n"
    "Background: the essay was written after his 1846 arrest for refusing the poll tax during the Mexican War.\n"
    "Remember: a philosophy of the self becomes a politics the moment it meets a law.",
    ["6.B"], ["ARC", "PCE"], "continuity-change",
    books=[B410T, P8], prim=["Henry David Thoreau, \"Resistance to Civil Government\" (1849)"]))

# ---------------- Set G: Course of Empire ----------------
STIM_G = ("Thomas Cole, The Course of Empire: Destruction, 1836, is the fourth "
          "of five paintings tracing an imaginary city's rise and fall. A "
          "burning classical city fills the canvas: crowds flee across a "
          "bridge, a great statue topples from its pedestal at right, and smoke "
          "darkens the sky. Cole signed and dated the pedestal \"1836.\"")
NOTE_G = ("Painting: Thomas Cole, The Course of Empire: Destruction, 1836 "
          "(New-York Historical Society). Public domain; image viewed before "
          "writing. Description records only what the painting visibly shows.")
QS.append(mcq(1032, 4, "D", "test", "cole-course-empire-49", "image", STIM_G, NOTE_G,
    "Cole's painting most directly warns that which of the following?",
    [("American cities should copy Roman buildings",
      "The city looks Roman, so it is easy to think Cole wanted Americans to copy it."),
     ("The United States had already fallen like Rome",
      "The city is in ruins, so it is easy to think Cole meant America was already ruined."),
     ("Only war can destroy a great nation",
      "Soldiers and flames fill the scene, so it is easy to name war as the only cause."),
     ("Empires collapsing when luxury and pride overtake them",
      None)],
    {"A": "Cole paints Rome burning, not shining; the classical city is a warning, not a model.",
     "B": "The city is imaginary and the series traces a full rise and fall; America is the audience, not the ruin.",
     "C": "The series blames decline on luxury and pride as much as on invaders; war is the end, not the whole cause.",
     "D": "Five paintings carry one city from wilderness to glory to ruin, so the warning is that no empire is safe."},
    "1. Place this canvas in its series. It is the fourth of five: the city has already risen, and now it falls.\n"
    "2. Ask what the series is for. A warning that empires, like republics, can fall.\n"
    "Background from the books: Cole's Course of Empire warned that republics could fall as empires had.\n"
    "Remember: a series tells its story across all its parts — never judge one canvas alone.",
    ["2.C"], ["ARC", "PCE"], "continuity-change",
    figs=[fig("apush-mcq-1032", "u4/original-misc-us-culture-14.jpg", COE_URL, COE_CAP, COE_ALT)],
    books=[B49B, P8]))

QS.append(mcq(1033, 3, "C", "practice", "cole-course-empire-49", "image", STIM_G, NOTE_G,
    "The fact that Cole painted an imaginary classical city, rather than an American scene, best shows which of the following?",
    [("He had never seen an American landscape",
      "The city is not American, so it is easy to think Cole had never painted America."),
     ("American painters were forbidden to paint American places",
      "No American city appears, so it is easy to imagine a rule against painting one."),
     ("The past as a mirror for their own republic",
      None),
     ("He wanted his paintings sold in Europe only",
      "Classical scenes sold well in Europe, so it is easy to think Europe was his only market.")],
    {"A": "Cole painted American wilderness all his life; The Oxbow alone proves he knew it well.",
     "B": "No such rule existed; Cole's other paintings are full of American scenes.",
     "C": "An imaginary Rome lets every American viewer ask whether their own republic could fall the same way.",
     "D": "The series was painted for an American patron in New York, not for sale abroad."},
    "1. Ask why an American painter would paint Rome. Not to show Rome, but to show America something.\n"
    "2. Ask what Rome lends him. A finished story of rise and fall, ready to hold up as a mirror.\n"
    "Background: Cole's series warned that empires, like republics, could fall, and Americans were its audience.\n"
    "Remember: when an artist borrows a distant past, ask what present fear it is dressed to carry.",
    ["3.A"], ["ARC", "NAT"], "comparison",
    figs=[fig("apush-mcq-1033", "u4/original-misc-us-culture-14.jpg", COE_URL, COE_CAP, COE_ALT)],
    books=[B49B]))

QS.append(mcq(1034, 4, "A", "practice", "cole-course-empire-49", "image", STIM_G, NOTE_G,
    "The Course of Empire series as a whole best reflects which concern of the 1830s?",
    [("Fear that the young republic could decline like earlier republics",
      None),
     ("Confidence that American cities would never change at all",
      "America was growing fast, so it is easy to think everyone trusted growth to last forever."),
     ("The belief that history always moves upward",
      "The series starts with a rise, so it is easy to stop there and miss the fall."),
     ("A call to build more classical temples",
      "The paintings are full of temples, so it is easy to read them as an architect's wish list.")],
    {"A": "The series ends in ruin, and its American audience in the 1830s was arguing over the republic's future.",
     "B": "A series that ends with a burning city is not a vote of confidence in changeless cities.",
     "C": "The arc runs up and then down; Cole's history is a cycle, not a staircase.",
     "D": "Cole painted temples to show a civilization's pride, not to order more of them built."},
    "1. Follow the whole arc. Wilderness, glory, destruction: the series is a rise and a fall.\n"
    "2. Ask who needed that warning. Americans in the 1830s, proud of their republic and arguing about its fate.\n"
    "Background from the books: the five-part series warned that empires, like republics, could fall.\n"
    "Remember: judge a series by its ending, not its brightest canvas.",
    ["5.A"], ["ARC", "PCE"], "continuity-change",
    figs=[fig("apush-mcq-1034", "u4/original-misc-us-culture-14.jpg", COE_URL, COE_CAP, COE_ALT)],
    books=[B49B, P8]))

# ---------------- Set H: American Renaissance table ----------------
STIM_H = ("The table lists major works of the American Renaissance, the "
          "flowering of American literature in the early 1850s.\n\n"
          "| Work | Author | Year |\n|---|---|---|\n"
          "| The Scarlet Letter | Nathaniel Hawthorne | 1850 |\n"
          "| The House of the Seven Gables | Nathaniel Hawthorne | 1851 |\n"
          "| Moby-Dick | Herman Melville | 1851 |\n"
          "| Walden | Henry David Thoreau | 1854 |\n"
          "| Leaves of Grass | Walt Whitman | 1855 |")
NOTE_H = ("Table compiled from Barron's Premium 2027, Chapter 6, Topic 4.9 A, "
          "which names these five works as the peak of the American Renaissance "
          "in the early 1850s. Titles, authors, and years are as given in the "
          "book. Original synthesis, not a quotation.")
QS.append(mcq(1035, 2, "B", "practice", "renaissance-table-49", "table", STIM_H, NOTE_H,
    "According to the table, which work appeared first?",
    [("Moby-Dick",
      "Moby-Dick is the most famous title here, so it is easy to pick it first."),
     ("The Scarlet Letter",
      None),
     ("Walden",
      "Walden is the best-known transcendentalist book, so it is easy to put it first."),
     ("Leaves of Grass",
      "Whitman is often named first among American poets, so it is easy to put him first.")],
    {"A": "Moby-Dick appeared in 1851, one year after The Scarlet Letter.",
     "B": "The table dates The Scarlet Letter to 1850, the earliest year listed.",
     "C": "Walden appeared in 1854, four years after The Scarlet Letter.",
     "D": "Leaves of Grass appeared in 1855, the latest year in the table."},
    "1. Read the Year column top to bottom: 1850, 1851, 1851, 1854, 1855.\n"
    "2. Take the smallest year. 1850 belongs to The Scarlet Letter.\n"
    "3. Check the row. The 1850 row names Hawthorne's The Scarlet Letter.\n"
    "Background: the table gathers the early-1850s peak of the American Renaissance.\n"
    "Remember: with a table, read the column the question asks about before you read the names.",
    ["1.A"], ["ARC"], "comparison",
    books=[B49A]))

QS.append(mcq(1036, 3, "D", "practice", "renaissance-table-49", "table", STIM_H, NOTE_H,
    "The works in the table are grouped together as the American Renaissance mainly because they did which of the following?",
    [("Were all written before 1800, in the colonial era",
      "Old books feel like classics, so it is easy to push these famous titles a century earlier."),
     ("Were all plays performed in New York",
      "New York was the publishing capital, so it is easy to turn these books into plays."),
     ("Were all written by Southern authors",
      "The period's most famous region was the South, so it is easy to place these writers there."),
     ("American voices wrestling with religion, the past, and democracy",
      None)],
    {"A": "Every year in the table is 1850 or later; none of these books predates 1800.",
     "B": "These are novels, a book of essays in story form, and poems — none of them is a stage play.",
     "C": "Hawthorne, Melville, Thoreau, and Whitman were Northern writers, rooted in New England and New York.",
     "D": "A Puritan scarlet letter, a white whale, a pond cabin, and free verse all wrestle with America's past and promise."},
    "1. Ask what the books share. Different authors, different forms, but all American subjects in American voices.\n"
    "2. Ask what they wrestle with. Sin and the Puritan past, nature, democracy's promise and its contradictions.\n"
    "Background from the books: this literature grappled with the Puritan legacy and the contradictions of the democratic experiment.\n"
    "Remember: a literary movement is a shared set of questions, not a shared address.",
    ["6.C"], ["ARC", "NAT"], "comparison",
    books=[B49A]))

QS.append(mcq(1037, 4, "C", "test", "renaissance-table-49", "table", STIM_H, NOTE_H,
    "The table best supports which conclusion about American literature by the 1850s?",
    [("American writers still depended entirely on British publishers",
      "British books still sold in America, so it is easy to think nothing had changed."),
     ("No American writer had yet found a wide audience",
      "These books are serious and demanding, so it is easy to think nobody read them."),
     ("Serious American literature of its own, beyond British books",
      None),
     ("American literature had turned away from American subjects",
      "Melville sails far from America, so it is easy to think American subjects were left behind.")],
    {"A": "Five major books in five years, by four American authors, is the opposite of total dependence.",
     "B": "Cooper and Irving had already won wide audiences decades earlier, and these books followed them.",
     "C": "The table is a shelf of American classics, written in America about American questions, within a single half-decade.",
     "D": "Moby-Dick sails the world, but its captain, its ship, and its questions are American through and through."},
    "1. Count what the table shows. Five serious books, four American authors, five years.\n"
    "2. Ask what that cluster means. A country that could fill a shelf like that in five years had its own literature.\n"
    "Background: in 1800 American shelves were stocked with British authors; by the 1850s that had changed.\n"
    "Remember: a cluster of dates can be an argument — five books in five years is a movement, not a coincidence.",
    ["5.B"], ["ARC", "NAT"], "continuity-change",
    books=[B49A, B49B]))

# ---------------- Set I: Romanticism and Scott ----------------
STIM_I = ("In the early 1800s many Americans loved the novels of the British "
          "writer Sir Walter Scott. His Ivanhoe, set in twelfth-century "
          "England, was full of castles, knights, and heroic figures. American "
          "writers admired Scott's romantic spirit — its feeling, imagination, "
          "and love of a colorful past — but they set their own stories in "
          "American places: forests, frontiers, and small towns.")
NOTE_I = ("Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.9 B: "
          "Americans were captivated by Scott's novels, with classical "
          "historical settings (Ivanhoe was set in twelfth-century England) and "
          "larger-than-life heroic figures, and American authors then created "
          "literature that drew on Scott's romanticism but was distinctly "
          "American. Original synthesis, not a quotation.")
QS.append(mcq(1038, 2, "A", "practice", "romanticism-scott-49", "text", STIM_I, NOTE_I,
    "Romanticism in the early 1800s is best described as a movement that valued which of the following?",
    [("Feeling, imagination, and nature over cold reason and routine",
      None),
     ("Factory efficiency and careful bookkeeping",
      "Factories were the new thing, so it is easy to attach any new movement to them."),
     ("Strict rules for how art must be painted",
      "Art movements have rules, so it is easy to think romanticism was a rule book."),
     ("The study of ancient Greek grammar",
      "Romantic writers loved the past, so it is easy to think they meant ancient languages.")],
    {"A": "The stimulus names romanticism's marks: feeling, imagination, and love of a colorful past.",
     "B": "Romanticism reacted against factory routine; it did not celebrate bookkeeping.",
     "C": "Romantics prized emotion over accuracy, the opposite of strict rules for painting.",
     "D": "The past romantics loved was a colorful, imagined one, not a grammar lesson."},
    "1. Use the stimulus's own words. Romantic spirit means 'feeling, imagination, and love of a colorful past.'\n"
    "2. Flip it around. Feeling and imagination stand against cold reason and daily routine.\n"
    "Background from the books: romanticism reacted to industrialization, the ordering of work, and the valuing of wealth.\n"
    "Remember: a movement's definition is often hiding in the sentence that introduces it.",
    ["1.B"], ["ARC"], "comparison",
    books=[B49B]))

QS.append(mcq(1039, 3, "B", "practice", "romanticism-scott-49", "text", STIM_I, NOTE_I,
    "Romanticism appealed to many Americans in part because it did which of the following?",
    [("Praised the new factories and their daily routines",
      "Factories were new and impressive, so it is easy to think every new movement praised them."),
     ("An escape from routine into nature and an imagined past",
      None),
     ("Demanded that all American art copy European castles exactly",
      "Scott's castles are the most vivid image here, so it is easy to make them the rule."),
     ("Rejected all interest in the American past",
      "Romanticism came from Europe, so it is easy to think it ignored America entirely.")],
    {"A": "Romanticism was a reaction against industrial routine, not a hymn to it.",
     "B": "The market revolution ordered work into routines; romanticism offered forests, feeling, and an older world instead.",
     "C": "American romantics kept the spirit and dropped the castles, setting stories in forests and frontiers.",
     "D": "American writers used romantic feeling on American places and the American past, not against them."},
    "1. Ask what Americans were escaping. The market revolution was turning work into ordered routine.\n"
    "2. Ask what romanticism offered instead. Nature, feeling, and a past that felt simpler and more authentic.\n"
    "Background from the books: romanticism reacted to work becoming ordered around routines and to the valuing of wealth.\n"
    "Remember: to explain why a movement appealed, find the pressure it relieved.",
    ["4.A"], ["ARC", "WXT"], "causation",
    books=[B49B]))

QS.append(mcq(1040, 4, "D", "practice", "romanticism-scott-49", "text", STIM_I, NOTE_I,
    "American romantic writers differed from Scott mainly in that they did which of the following?",
    [("Refused to write novels at all",
      "Cooper and Irving wrote stories and novels, so it is easy to misremember their forms."),
     ("Wrote only about the cities of Europe",
      "Scott set books in Europe, so it is easy to think his admirers did the same."),
     ("Ignored nature and the past entirely",
      "American writers look practical, so it is easy to think they skipped nature and the past."),
     ("Romantic feeling in American settings: wilderness, not castles",
      None)],
    {"A": "Cooper's Leatherstocking Tales are novels, and Irving's stories filled books; they wrote plenty of fiction.",
     "B": "The stimulus says American writers set stories in American places, not in European cities.",
     "C": "Nature and the past are exactly what Cooper and Irving wrote about, in forests and old Dutch towns.",
     "D": "Scott gave them the feeling; America gave them the scenery — frontier forests in place of medieval castles."},
    "1. Hold the two halves of the stimulus apart. Scott's spirit on one side, American places on the other.\n"
    "2. Ask what changed in the crossing. The castles stayed in England; the forests and frontiers took their place.\n"
    "Background: the United States lacked ancient ruins, so its painters and writers turned to pristine wilderness.\n"
    "Remember: influence is not imitation — look for what the borrower changed.",
    ["2.B"], ["ARC", "WXT"], "comparison",
    books=[B49B]))

# ---------------- Set J: Margaret Fuller ----------------
STIM_J = ("Margaret Fuller, a member of Emerson's circle in Concord, published "
          "Woman in the Nineteenth Century in 1845. She argued that women, "
          "like men, should be free to develop their minds and characters, and "
          "she edited the transcendentalist journal The Dial. The photograph "
          "shows Fuller in 1846, seated in profile, reading a book on a stand "
          "with her hand raised to her forehead.")
NOTE_J = ("Paraphrase of the lesson script on transcendentalism: Emerson's "
          "circle included Margaret Fuller, whose 1845 Woman in the Nineteenth "
          "Century fed the Seneca Falls generation. Photograph: daguerreotype "
          "of Margaret Fuller by John Plumbe, Jr., 1846 (National Portrait "
          "Gallery). Public domain; image viewed before writing. Description "
          "records only what the photograph visibly shows.")
QS.append(mcq(1041, 3, "C", "practice", "fuller-transcendental-49", "image", STIM_J, NOTE_J,
    "Fuller's book best shows that transcendentalist ideas about the individual did which of the following?",
    [("Applied only to men in Concord",
      "The circle met in Concord among men, so it is easy to think its ideas stopped there."),
     ("Were rejected by every reformer of the 1840s",
      "Transcendentalists kept their distance from reform groups, so it is easy to think reformers rejected them."),
     ("Extended to argue for women's equality and self-development",
      None),
     ("Had nothing to do with reform movements",
      "Thoreau and Emerson criticized reform groups, so it is easy to cut transcendentalism off from reform.")],
    {"A": "Fuller herself was in the circle, and her book applies self-trust to women directly.",
     "B": "Fuller's book fed the Seneca Falls generation; reformers took the ideas up, they did not reject them.",
     "C": "If each person carries something divine within, then women too may develop mind and character freely.",
     "D": "The same confidence in the individual powered temperance, abolition, and women's rights."},
    "1. Take Emerson's idea and change the subject. Self-trust for every person — then ask who 'every person' leaves out.\n"
    "2. Watch Fuller close the gap. She argues women, like men, should develop their minds and characters.\n"
    "Background: Fuller's 1845 book fed the generation that met at Seneca Falls in 1848.\n"
    "Remember: a big idea is tested by asking who it leaves out — and who picks it up to include them.",
    ["6.D"], ["ARC", "SOC"], "causation",
    figs=[fig("apush-mcq-1041", "u4/original-misc-us-culture-12.jpg", FULLER_URL, FULLER_CAP, FULLER_ALT)],
    books=[B410T, P8]))

QS.append(mcq(1042, 4, "A", "test", "fuller-transcendental-49", "image", STIM_J, NOTE_J,
    "Fuller's place in Emerson's circle best illustrates which feature of transcendentalism?",
    [("A small New England circle, not a mass movement",
      None),
     ("It drew its largest crowds in the South",
      "Revivals drew crowds in the South, so it is easy to give transcendentalism the same map."),
     ("It was organized as a church with ordained ministers",
      "Emerson had been a minister, so it is easy to think the movement was a church."),
     ("It taught that individuals should obey institutions",
      "Movements usually have rules, so it is easy to assume this one taught obedience.")],
    {"A": "The stimulus names a circle in Concord: Emerson, Thoreau, Fuller, and a few friends, not a national crowd.",
     "B": "The circle was centered in Concord, Massachusetts; its writers were New Englanders, not Southern crowds.",
     "C": "Transcendentalists distrusted institutions, including churches; they were writers and thinkers, not a denomination.",
     "D": "Their core teaching was self-trust against institutions, the opposite of obedience to them."},
    "1. Count the circle. The stimulus names Emerson's circle in Concord — a roomful of writers, not a revival tent.\n"
    "2. Ask what smallness means. A circle of friends can change how a few thinkers write, without becoming a mass movement.\n"
    "Background from the books: transcendentalism was never a mass movement, but it fueled the reform era's ideas.\n"
    "Remember: size matters — a circle and a crowd are different kinds of power.",
    ["3.C"], ["ARC", "SOC"], "comparison",
    figs=[fig("apush-mcq-1042", "u4/original-misc-us-culture-12.jpg", FULLER_URL, FULLER_CAP, FULLER_ALT)],
    books=[B410T, P8]))

QS.append(mcq(1043, 3, "B", "practice", "fuller-transcendental-49", "image", STIM_J, NOTE_J,
    "Fuller's argument most directly connects transcendentalism to which later development?",
    [("The building of the transcontinental railroad across the West",
      "Railroads were the era's great project, so it is easy to tie any 1840s idea to them."),
     ("The women's rights movement meeting at Seneca Falls in 1848",
      None),
     ("The annexation of Texas into the United States",
      "Texas joined the Union in 1845, the year Fuller published, so it is easy to link the two."),
     ("The founding of the Whig Party in the 1830s",
      "The Whigs were the great opposition party, so it is easy to attach any reform idea to them.")],
    {"A": "Fuller wrote about women's minds and characters, not about rails, engines, or western routes.",
     "B": "Fuller's book fed the Seneca Falls generation, which met three years after it appeared.",
     "C": "Texas annexation was a political and territorial act; Fuller's subject was women's equality.",
     "D": "The Whigs formed in the 1830s around banks and tariffs, not around Fuller's argument about women."},
    "1. Follow the book forward. Woman in the Nineteenth Century appeared in 1845; ask who read it next.\n"
    "2. Match the readers to the meeting. The Seneca Falls generation took up Fuller's claim for women in 1848.\n"
    "Background: Fuller's book is the bridge from transcendentalist self-trust to organized women's rights.\n"
    "Remember: an idea's children are the movements that quote it a few years later.",
    ["6.B"], ["ARC", "SOC"], "causation",
    figs=[fig("apush-mcq-1043", "u4/original-misc-us-culture-12.jpg", FULLER_URL, FULLER_CAP, FULLER_ALT)],
    books=[B410T, P8]))

# ---------------- FRQs ----------------
def saq(num, slot, stim_kind, stim_text, stim_note, parts, skills, themes,
        reasoning, books, prim=None, figs=None):
    for p in parts:
        ns = len([x for x in re.split(r"[.!?]\s+", p["modelAnswer"].strip()) if x.strip()])
        assert 2 <= ns <= 4, f"saq-{num} part {p['part']}: {ns} sentences in modelAnswer"
        assert len(p["modelAnswer"]) >= 30
        assert w(p["modelAnswer"]) <= 90
    q = {
        "id": f"apush-saq-{num:04d}", "type": "saq", "unit": 4,
        "topics": ["4.9"], "lesson": "apush-u4-l4", "status": "draft",
        "pool": "practice", "difficulty": 3, "saq_slot": slot,
        "totalPoints": 3, "skills": skills, "themes": themes,
        "reasoning": reasoning,
        "grounding": {"books": books, "primary_sources": prim or []},
        "stimulus": {"kind": stim_kind, "text": stim_text, "source_note": stim_note},
        "stimulus_set": None,
        "source": "original; stimulus as described in the stimulus source note",
        "parts": parts,
    }
    if figs:
        q["figures"] = figs
    return q

def part(letter, prompt, model, criterion, not_earned):
    return {"part": letter, "points": 1, "prompt": prompt,
            "modelAnswer": model,
            "scoring": [{"points": 1, "criterion": criterion, "notEarned": not_earned}]}

QS.append(saq(120, 1, "text",
    "In the decades before the Civil War, American literature flowered. The "
    "early 1850s saw Herman Melville's Moby-Dick (1851), the first edition of "
    "Walt Whitman's Leaves of Grass (1855), Nathaniel Hawthorne's The Scarlet "
    "Letter (1850) and The House of the Seven Gables (1851), and Henry David "
    "Thoreau's Walden (1854). This literature grappled with religious and "
    "existential questions raised by the legacy of the Puritans and with the "
    "promise and the contradictions of America's democratic experiment.",
    "Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.9 A: the "
    "antebellum period experienced a renaissance in literature, reaching its "
    "peak in the early 1850s with these works, which grappled with the Puritan "
    "legacy and the promise and contradictions of the democratic experiment. "
    "Original synthesis, not a quotation.",
    [part("a",
          "Briefly identify ONE work named in the passage and its author.",
          "The passage names The Scarlet Letter by Nathaniel Hawthorne, published in 1850. It also names Moby-Dick by Herman Melville and Walden by Henry David Thoreau.",
          "Earns the point for naming one work from the passage with its author, such as The Scarlet Letter by Hawthorne or Moby-Dick by Melville.",
          "Naming a work without its author, or naming a work not in the passage, does not earn the point."),
     part("b",
          "Briefly explain ONE reason American literature flowered in the decades before the Civil War.",
          "National pride after the War of 1812 made Americans want a culture of their own instead of living on British books. Writers like Cooper and Irving showed that American settings could sell, so a new generation wrote American stories.",
          "Earns the point for explaining one reason for the flowering, such as post-1812 nationalism, the example of Cooper and Irving, or the market for American books.",
          "Saying literature improved without giving a reason does not earn the point."),
     part("c",
          "Briefly explain ONE limitation of the passage as evidence about American culture in the 1850s.",
          "The passage covers a small circle of mostly New England writers, nearly all white men. It says nothing about the culture of enslaved people, immigrants, or frontier settlers, so it shows only one corner of American life.",
          "Earns the point for explaining one limit, such as the narrow circle of authors, the absence of enslaved or immigrant voices, or the focus on elite literature.",
          "Saying the passage is incomplete without naming what it leaves out does not earn the point.")],
    ["1.B", "3.A"], ["ARC", "NAT"], "causation", [B49A, B49B]))

QS.append(saq(121, 2, "text",
    'Ralph Waldo Emerson, "The American Scholar," an address delivered at '
    'Cambridge, Massachusetts, August 31, 1837: "Our day of dependence, our '
    'long apprenticeship to the learning of other lands, draws to a close. '
    'The millions that around us are rushing into life cannot always be fed '
    'on the sere remains of foreign harvests. Events, actions arise, that '
    'must be sung, that will sing themselves."',
    "Verbatim quotation from Ralph Waldo Emerson, \"The American Scholar\" "
    "(1837). Public domain; wording checked against the published text. "
    "Oliver Wendell Holmes later called the address America's intellectual "
    "Declaration of Independence.",
    [part("a",
          "Briefly identify Emerson's main claim in this passage.",
          "Emerson claims that America's long dependence on European learning is ending. Americans must now think and write for themselves instead of feeding on foreign books.",
          "Earns the point for identifying the claim that American dependence on European learning was ending.",
          "Restating the quotation without stating the claim does not earn the point."),
     part("b",
          "Briefly explain ONE way the address reflects cultural nationalism after the War of 1812.",
          "After the War of 1812, Americans wanted a culture to match their political independence. Emerson's call for an intellectual Declaration of Independence turns that national pride into a demand for American thought and literature.",
          "Earns the point for connecting the address to post-1812 nationalism, such as the wish for a distinct American culture or literature.",
          "Naming nationalism without linking it to the address does not earn the point."),
     part("c",
          "Briefly explain ONE limitation of the address as evidence about American culture in the 1830s.",
          "Emerson spoke to the Phi Beta Kappa Society at Harvard, an audience of educated men. His call speaks for a small, elite, male circle and says little about the popular culture of farmers, workers, or enslaved people.",
          "Earns the point for explaining one limit, such as the elite Harvard audience, the male and educated circle, or the silence on popular culture.",
          "Saying the address is limited without naming the limit does not earn the point.")],
    ["2.A", "3.A"], ["ARC", "NAT"], "continuity-change", [B410T, P8],
    prim=["Ralph Waldo Emerson, \"The American Scholar,\" 1837"]))

# ---------------- DBQ 0029 ----------------
DBQ_DOCS = [
    {"n": 1, "kind": "text", "date": "1828",
     "title": "Webster's American dictionary",
     "source": "Paraphrase of Noah Webster, An American Dictionary of the English Language, 1828. Public domain.",
     "sourcing": "A dictionary maker states his purpose: American words spelled the American way.",
     "text": "Webster published a dictionary of American English, giving American words American spellings: color for colour, center for centre, defense for defence. He meant the book to belong to the United States, not to Britain, and to teach American children to spell as Americans."},
    {"n": 2, "kind": "text", "date": "1819",
     "title": "Rip Van Winkle wakes up",
     "source": "Paraphrase of Washington Irving, \"Rip Van Winkle,\" 1819. Public domain.",
     "sourcing": "A popular story writer sets a fantasy in an American village after the Revolution.",
     "text": "A Dutch settler in the Catskill Mountains falls asleep for twenty years and wakes to a changed village: the portrait of King George III has become one of George Washington, and his neighbors argue about the new republic. The tale mixes humor, fantasy, and a fond look at a simpler past."},
    {"n": 3, "kind": "text", "date": "1826",
     "title": "Cooper's frontier novels",
     "source": "Paraphrase of James Fenimore Cooper, The Last of the Mohicans, 1826. Public domain.",
     "sourcing": "A novelist describes his own frontier stories, which sold widely at home and abroad.",
     "text": "Cooper's Leatherstocking Tales follow the frontiersman Natty Bumppo through the forests of New York during the wars of the 1700s. The novels mixed adventure with descriptions of the wilderness and sold widely in the United States and in Europe."},
    {"n": 4, "kind": "image", "date": "1836",
     "title": "Cole paints The Oxbow",
     "source": "Thomas Cole, The Oxbow (View from Mount Holyoke, Northampton, Massachusetts, after a Thunderstorm), 1836 (Metropolitan Museum of Art). Public domain.",
     "sourcing": "A landscape painter shows the American wilderness meeting settled farmland.",
     "text": "The painting looks down from a storm-darkened hillside. On the left, a gnarled tree leans over wild forest under black clouds. On the right, the Connecticut River bends through sunny, cleared farmland. A tiny figure with an easel stands on the rocks at lower right.",
     "figure": "u4/original-misc-us-culture-13.jpg"},
    {"n": 5, "kind": "text", "date": "1837",
     "title": "Emerson's American Scholar",
     "source": "Ralph Waldo Emerson, \"The American Scholar,\" address at Cambridge, Massachusetts, August 31, 1837. Public domain.",
     "sourcing": "A lecturer tells Harvard's Phi Beta Kappa Society that American learning must stand on its own.",
     "text": "\"Our day of dependence, our long apprenticeship to the learning of other lands, draws to a close. The millions that around us are rushing into life cannot always be fed on the sere remains of foreign harvests. Events, actions arise, that must be sung, that will sing themselves.\""},
    {"n": 6, "kind": "text", "date": "1841",
     "title": "Emerson on self-reliance",
     "source": "Ralph Waldo Emerson, \"Self-Reliance,\" Essays: First Series, 1841. Public domain.",
     "sourcing": "An essayist tells readers to trust their own judgment over custom and conformity.",
     "text": "\"Trust thyself: every heart vibrates to that iron string. Accept the place the divine providence has found for you, the society of your contemporaries, the connection of events.\""},
    {"n": 7, "kind": "text", "date": "1845",
     "title": "Fuller on women",
     "source": "Paraphrase of Margaret Fuller, Woman in the Nineteenth Century, 1845. Public domain.",
     "sourcing": "A writer in Emerson's circle extends the idea of self-trust to women.",
     "text": "Fuller argued that women, like men, should be free to develop their minds and characters. She wrote as a member of the transcendentalist circle in Concord, and her book fed the generation that met for women's rights at Seneca Falls in 1848."},
]
DBQ_RUBRIC = [
    {"points": 1, "skill": "6.A",
     "criterion": "Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which a distinct American culture developed, with a clear line of reasoning.",
     "notEarned": "Restating the prompt with no claim about the extent of change does not earn the point."},
    {"points": 1, "skill": "4.B",
     "criterion": "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as national pride after the War of 1812, the market revolution, or the expansion of white male democracy.",
     "notEarned": "A sentence of background with no link to the argument does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence from documents (first point): earns the point for describing the content of at least three documents relevant to the argument.",
     "notEarned": "Quoting documents without describing what they show does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence from documents (second point): earns the point for using the content of at least six documents to support the argument.",
     "notEarned": "Using fewer than six documents, or using six without tying them to the argument, does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence beyond the documents: earns the point for describing a specific relevant example not in the documents, such as the Hudson River School, Thoreau's Walden, Hawthorne and Melville, or the Lowell Offering.",
     "notEarned": "A vague reference to outside knowledge with no specific example does not earn the point."},
    {"points": 1, "skill": "3.B",
     "criterion": "Sourcing: earns the point for explaining how the audience, purpose, historical situation, or point of view of at least two documents shapes the argument.",
     "notEarned": "Naming a document's author without explaining how it shapes the argument does not earn the point."},
    {"points": 1, "skill": "6.D",
     "criterion": "Complexity: earns the point for a complex argument, such as qualifying the thesis by showing where American culture became distinct and where it still borrowed from Europe, or who the new culture included and left out.",
     "notEarned": "A second example with no qualification or weighing does not earn the point."},
]
DBQ_OUTLINE = ("Thesis: A distinct American culture developed to a great extent between 1800 and 1848, as writers, painters, and thinkers gave American subjects an American voice, yet it stayed rooted in European forms and spoke mostly for white, educated men.\n"
    "Context: The War of 1812 stirred national pride, the market revolution remade daily life, and white male democracy expanded, all pushing Americans to ask what was American about them.\n"
    "Grouping: Documents 1, 2, and 3 show the new culture in language and story: Webster's American spellings, Irving's American village tale, and Cooper's frontier novels selling abroad. Documents 4, 5, and 6 show it in paint and philosophy: Cole's wilderness landscape, Emerson's call for intellectual independence, and his doctrine of self-trust. Document 7 extends it: Fuller carries self-trust to women.\n"
    "Beyond the documents: The Hudson River School painted wilderness where Europe had ruins, Thoreau lived the philosophy at Walden Pond, and Hawthorne and Melville made the Puritan past into American novels.\n"
    "Complexity: The culture was distinct in subject and voice but European in form — romanticism itself was imported — and its audience was narrow: enslaved people, immigrants, and most women stood outside the circle it celebrated.")
QS.append({
    "id": "apush-dbq-0029", "type": "dbq", "unit": 4, "topics": ["4.9"],
    "lesson": "apush-u4-l4", "status": "draft", "pool": "practice",
    "difficulty": 4, "skills": ["6.A", "6.B"], "themes": ["ARC", "NAT"],
    "reasoning": "continuity-change",
    "grounding": {"books": [B49A, B49B, B410T, P8],
                  "primary_sources": [
                      "Noah Webster, An American Dictionary of the English Language, 1828",
                      "Washington Irving, \"Rip Van Winkle,\" 1819",
                      "James Fenimore Cooper, The Last of the Mohicans, 1826",
                      "Ralph Waldo Emerson, \"The American Scholar,\" 1837",
                      "Ralph Waldo Emerson, \"Self-Reliance,\" 1841",
                      "Margaret Fuller, Woman in the Nineteenth Century, 1845"]},
    "stimulus": {"kind": "mixed", "source_note": "Seven documents, 1819-1845. See documents."},
    "stimulus_set": None,
    "source": "original; documents are public-domain primary sources or paraphrases of them (see each document's sourcing note)",
    "prompt": "Evaluate the extent to which a distinct American culture developed in the period 1800-1848.",
    "documents": DBQ_DOCS, "rubric": DBQ_RUBRIC,
    "modelOutline": DBQ_OUTLINE, "totalPoints": 7,
})

# ---------------- LEQ 0041 ----------------
LEQ_RUBRIC = [
    {"points": 1, "skill": "6.A",
     "criterion": "Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which American culture became distinct from European culture, with a clear line of reasoning.",
     "notEarned": "Restating the prompt with no claim about the extent of change does not earn the point."},
    {"points": 1, "skill": "4.B",
     "criterion": "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as national pride after the War of 1812, the market revolution, or the Second Great Awakening.",
     "notEarned": "A sentence of background with no link to the argument, or background from a later century, does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence (first point): earns the point for describing specific and relevant examples of American culture becoming distinct, such as Webster's dictionary, Cooper and Irving, the Hudson River School, or Emerson and Thoreau.",
     "notEarned": "General statements about change with no specific example do not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence (second point): earns the point for describing specific and relevant examples of the limits of that change, such as romanticism's European roots, the continued popularity of British books, or the narrow circle the new culture spoke for.",
     "notEarned": "Repeating an example of distinctness, or naming a limit with no specific detail, does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Analysis and reasoning (continuity and change): earns the point for explaining how American culture changed and where it stayed European, linking examples to the thesis rather than listing them.",
     "notEarned": "Listing examples of change with no explanation of how the culture shifted does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Analysis and reasoning (complexity): earns the point for a complex argument, such as qualifying the thesis by showing where the new culture was distinct in subject but European in form, or who it included and left out.",
     "notEarned": "A second example with no qualification or weighing does not earn the point."},
]
LEQ_OUTLINE = ("Thesis: American culture became distinct from European culture to a great extent between 1800 and 1848, finding its own subjects, settings, and voices, yet it kept European forms and spoke mainly for a narrow circle, so the break was real but partial.\n"
    "Context: The War of 1812 left a wave of national pride, the market revolution was remaking daily life, and white men were voting in numbers the founders never imagined, all pressing Americans to define what was theirs.\n"
    "Evidence for distinctness: Webster gave American English its own spellings in 1828. Cooper set popular novels on the American frontier and Irving set comic tales in American villages, and both sold in Europe. Cole and the Hudson River School painted wilderness where Europe had ruins, and Emerson called for an intellectual Declaration of Independence in 1837.\n"
    "Evidence for limits: Romanticism itself was a European import, Scott's novels stayed beloved, and British books still filled American shelves. Thoreau and Emerson wrote for a small Concord circle, and the new culture left out enslaved people, immigrants, and most women.\n"
    "Complexity: The distinctness was in subject and voice more than in form: Americans took a European movement, romanticism, and aimed it at American forests, rivers, and selves, so the culture was both borrowed and new at once.")
QS.append({
    "id": "apush-leq-0041", "type": "leq", "unit": 4, "topics": ["4.9"],
    "lesson": "apush-u4-l4", "status": "draft", "pool": "practice",
    "difficulty": 4, "skills": ["6.A", "6.B"], "themes": ["ARC", "NAT"],
    "reasoning": "continuity-change",
    "grounding": {"books": [B49A, B49B, B410T, P8],
                  "primary_sources": [
                      "Ralph Waldo Emerson, \"The American Scholar,\" 1837",
                      "Ralph Waldo Emerson, \"Self-Reliance,\" 1841",
                      "Henry David Thoreau, Walden; or, Life in the Woods (1854)"]},
    "stimulus": {"kind": "none", "source_note": "No stimulus; LEQ prompt only."},
    "stimulus_set": None,
    "source": "original; prompt written for this question",
    "prompt": "Evaluate the extent to which American culture became distinct from European culture in the period 1800-1848.",
    "rubric": LEQ_RUBRIC, "modelOutline": LEQ_OUTLINE, "totalPoints": 6,
})

def main():
    from collections import Counter
    os.makedirs(QDIR, exist_ok=True)
    for q in QS:
        p = os.path.join(QDIR, q["id"] + ".json")
        with open(p, "w", encoding="utf-8") as f:
            json.dump(q, f, indent=1, ensure_ascii=False)
            f.write("\n")
    mcqs = [q for q in QS if q["type"] == "mcq"]
    print(f"wrote {len(QS)} files: {len(mcqs)} MCQ, "
          f"{sum(1 for q in QS if q['type']=='saq')} SAQ, "
          f"{sum(1 for q in QS if q['type']=='dbq')} DBQ, "
          f"{sum(1 for q in QS if q['type']=='leq')} LEQ")
    print("difficulty:", Counter(q["difficulty"] for q in mcqs))
    print("keys:", Counter(q["answerKey"] for q in mcqs))
    print("test MCQ:", sorted(q["id"] for q in mcqs if q["pool"] == "test"))
    print("sets:", Counter(q["stimulus_set"] for q in mcqs))
    print("figures:", [(q["id"], [f["id"] for f in q.get("figures", [])])
                       for q in QS if q.get("figures")])
    if ERRORS:
        print(f"{len(ERRORS)} TONE ISSUES:")
        for e in ERRORS:
            print(" ", e)
        sys.exit(1)
    print("self-checks passed")

if __name__ == "__main__":
    main()
