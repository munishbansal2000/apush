#!/usr/bin/env python3
"""Writer for APUSH Unit 7, Topic 7.14 'Postwar Diplomacy'.
Writes 31 draft questions: MCQ 2383-2410, SAQ 0231-0232, DBQ 0083.
Stimuli first (shared dicts, byte-identical within each set), then stems +
options with keys locked, then explanations.
Grounding: Barron's Premium 2027 Ch 9 (Topic 7.14), 5 Steps 2024 Ch 24,
Princeton Review 25e Ch 11 (content in 053_c011_sup.xhtml), plus the U7
lesson script. Book errors corrected, never repeated:
- Barron's spells the British prime minister "Clement Atlee"; correct
  spelling is Attlee. Attlee used throughout.
- Barron's says about thirty American judges took part in the Nuremberg
  trials (the International Military Tribunal had four judges, one per
  nation); the trials are not used as a question subject here.
- Princeton says the Potsdam Declaration included removing the emperor
  from power; the Declaration was silent on the emperor's fate. The
  declaration is used only for its demand of unconditional surrender.
- Princeton dates the first Manhattan Project test to Bikini; the first
  test was Trinity, Alamogordo, NM, July 16, 1945 (per the 7.13 writer's
  note and 5 Steps Ch 24). Alamogordo used.
- Dates verified: Yalta Feb 4-11, 1945; Potsdam July 17-Aug 2, 1945;
  UN Charter signed June 26, 1945, in force Oct 24, 1945; Bretton Woods
  July 1944, 44 nations; Tehran Nov 28-Dec 1, 1943; Atlantic Charter
  Aug 1941; Potsdam Declaration July 26, 1945.
- Baruch Plan is 1946 and out of period; not used.
Survivor rewrite: 5s24-ch24-mcq-03 (Yalta criticism) -> apush-mcq-2393.
The survivor used a banned EXCEPT stem; rewritten with a positive stem,
fresh options, and fresh explanations (see MCQ 2393).
"""
import json, os

QDIR = os.path.expanduser("~/workspace/apush/build/passmaster/questions")
TEST_IDS = {2387, 2393, 2399, 2405, 2409}

BOOKS = [
    {"book": "barrons-2027", "chapter": "Chapter 9",
     "section": "Topic 7.14 Postwar Diplomacy"},
    {"book": "5steps-2024", "chapter": "Chapter 24",
     "section": "World War II (1933-1945)"},
    {"book": "princeton-25e", "chapter": "Chapter 11",
     "section": "New Deal and WWII (1934-1945)"},
]

# ---------------------------------------------------------------- stimuli
STIM = {}

STIM["tehran"] = {
    "kind": "text",
    "text": ("Paraphrase: In November and December 1943, President Franklin Roosevelt, "
             "Prime Minister Winston Churchill, and Soviet leader Joseph Stalin met for the "
             "first time together at Tehran, Iran. Stalin had long demanded that the United "
             "States and Britain open a second front in Western Europe to ease the pressure "
             "on Soviet armies, which were carrying most of the fighting against Germany. At "
             "Tehran the three leaders agreed that the Allied invasion of France would go "
             "forward in 1944, timed with a major Soviet offensive in the east. Stalin also "
             "promised that the Soviet Union would join the war against Japan once Germany "
             "was defeated. The three leaders agreed in principle to form a new "
             "international organization to keep the peace after the war."),
    "source_note": ("Original secondary summary drawn from Barron's Chapter 9 (Tehran "
                    "Conference, November 1943) and Princeton Chapter 11 (first meeting of "
                    "the 'big three' at Tehran)."),
}

STIM["atlantic"] = {
    "kind": "text",
    "text": ("Paraphrase: In August 1941, before the United States entered World War II, "
             "President Franklin Roosevelt and Prime Minister Winston Churchill met aboard "
             "ships off Newfoundland and issued a joint statement of war aims known as the "
             "Atlantic Charter. The statement said neither nation sought new territory, that "
             "all peoples had the right to choose their own form of government, that trade "
             "should be open and free, and that all nations should be free from fear and "
             "want. It also called for disarming aggressor nations and building a wider "
             "system of general security after the war."),
    "source_note": ("Original secondary summary of the Atlantic Charter, August 1941, as "
                    "described in Barron's Chapter 9 and Princeton Chapter 11."),
}

STIM["bretton"] = {
    "kind": "table",
    "text": ("Agreed at Bretton Woods, New Hampshire, in July 1944, at a meeting of "
             "44 nations.\n\n"
             "| Institution | Purpose |\n"
             "| International Monetary Fund (IMF) | Lend to nations short of foreign currency and help keep exchange rates steady |\n"
             "| International Bank for Reconstruction and Development (World Bank) | Lend money to rebuild economies damaged by the war |"),
    "source_note": ("Table compiled from Barron's Chapter 9 (Bretton Woods Conference, July "
                    "1944: 44 nations; International Monetary Fund established). The World "
                    "Bank's formal name is the International Bank for Reconstruction and "
                    "Development."),
}

STIM["yalta-photo"] = {
    "kind": "image",
    "text": ("Photograph of the three Allied leaders seated together on the patio of the "
             "Livadia Palace at Yalta, Crimea, in February 1945. From left to right: "
             "British Prime Minister Winston Churchill, in a heavy overcoat and holding a "
             "cigar; President Franklin Roosevelt, in the center, smiling; and Soviet "
             "leader Joseph Stalin, in a light-colored military tunic. Military advisers "
             "stand behind them, and ornate rugs lie under their chairs."),
    "source_note": ("Photograph by a U.S. Army Signal Corps photographer, February 9, 1945, "
                    "Livadia Palace, Yalta (NARA 111-SC-260486). Public domain as a work of "
                    "the U.S. federal government. Viewed before use."),
}

STIM["yalta-decisions"] = {
    "kind": "text",
    "text": ("Paraphrase: At Yalta, in the Crimea, from February 4 to 11, 1945, Roosevelt, "
             "Churchill, and Stalin made the main decisions about postwar Europe. Germany "
             "would be divided into four zones of occupation, run by the United States, "
             "Britain, France, and the Soviet Union. Poland's borders would shift west, "
             "and a Soviet-backed government would rule at once, with a promise of free "
             "elections to follow. The Soviet Union would enter the war against Japan "
             "within three months of Germany's defeat, and in return it would gain the "
             "Kuril Islands, the southern half of Sakhalin Island, and railroad rights in "
             "Manchuria. The leaders also agreed to create a new United Nations, with a "
             "Security Council in which the great powers could block action."),
    "source_note": ("Original secondary summary drawn from Barron's Chapter 9 (Yalta "
                    "Conference) and 5 Steps Chapter 24 (Yalta: Germany divided into four "
                    "zones; free elections promised in Eastern Europe; Soviet Union to join "
                    "the war against Japan)."),
}

STIM["potsdam-photo"] = {
    "kind": "image",
    "text": ("Color photograph of the three Allied leaders seated in wicker chairs outdoors "
             "at the Potsdam Conference, Germany, in late July or early August 1945. From "
             "left to right: British Prime Minister Clement Attlee, in a dark suit; "
             "President Harry S. Truman, in a dark suit and bow tie, holding papers; and "
             "Soviet leader Joseph Stalin, in a white military tunic. Four advisers stand "
             "behind them: Admiral William Leahy, Foreign Minister Ernest Bevin, Secretary "
             "of State James Byrnes, and Foreign Minister Vyacheslav Molotov."),
    "source_note": ("Photograph by a U.S. Army Signal Corps photographer, Potsdam, circa July "
                    "28 to August 1, 1945 (USA C-1860, U.S. National Archives). Public domain "
                    "as a work of the U.S. federal government. Viewed before use. Attlee "
                    "replaced Churchill as British prime minister during the conference, "
                    "after the British election of July 1945."),
}

STIM["un-council"] = {
    "kind": "table",
    "text": ("The Security Council as designed in the United Nations Charter, signed "
             "June 26, 1945.\n\n"
             "| Members | Who they were | Power |\n"
             "| 5 permanent members | United States, Soviet Union, Britain, France, China | Any one could veto a Council decision |\n"
             "| 6 rotating members | Elected by the General Assembly for two-year terms | Voted, but held no veto |"),
    "source_note": ("Table drawn from the design of the United Nations Charter (San Francisco, "
                    "June 1945): five permanent members with the veto and six elected members "
                    "in the original Council. The elected membership grew to ten in 1965."),
}

STIM["san-francisco"] = {
    "kind": "text",
    "text": ("Paraphrase: From April to June 1945, delegates from 50 nations met in San "
             "Francisco to write the charter of a new world organization. On June 26, 1945, "
             "they signed the United Nations Charter, which set out the purposes of the "
             "United Nations: to keep the peace, to settle disputes without war, and to "
             "encourage cooperation among nations. The Charter came into force on October "
             "24, 1945, once enough nations, including the United States, had ratified it. "
             "The United States Senate approved the Charter by a wide margin, and the "
             "United States became a founding member."),
    "source_note": ("Original secondary summary of the San Francisco Conference and the "
                    "United Nations Charter, April to June 1945. Dates verified against the "
                    "United Nations Charter record: signed June 26, 1945; in force "
                    "October 24, 1945."),
}

STIM["cold-war"] = {
    "kind": "text",
    "text": ("Paraphrase: By the end of 1945, the wartime alliance was fraying. In Poland, "
             "Romania, and Bulgaria, governments backed by the Soviet Union held power, and "
             "the free elections promised at Yalta had not taken place. The United States "
             "and the Soviet Union also disagreed over Germany: the Soviets took heavy "
             "reparations from their zone, while the Western Allies wanted Germany rebuilt "
             "enough to feed itself. The United States had tested the atomic bomb on July "
             "16, 1945, and used it on Japan in August, giving it a weapon no other nation "
             "held. The two former allies still sat together in the new United Nations, but "
             "they no longer agreed on what the peace should look like."),
    "source_note": ("Original secondary summary drawn from Barron's Chapter 9 (critics faulted "
                    "the Yalta agreements over Eastern Europe), Princeton Chapter 11 (Soviet "
                    "satellites and the Iron Curtain), and 5 Steps Chapter 24 (atomic bomb "
                    "tested July 16, 1945)."),
}

SETS = {
    "tehran": ("tehran-1943", None),
    "atlantic": ("atlantic-charter-1941", None),
    "bretton": ("bretton-woods-1944", None),
    "yalta-photo": ("yalta-photo-1945", "yalta"),
    "yalta-decisions": ("yalta-decisions-1945", None),
    "potsdam-photo": ("potsdam-photo-1945", "potsdam"),
    "un-council": ("un-security-council-1945", None),
    "san-francisco": ("san-francisco-1945", None),
    "cold-war": ("cold-war-foundations-1945", None),
}

YALTA_FIG = {
    "file": "u7/yalta-big-three-1945.jpg",
    "source_url": "https://commons.wikimedia.org/wiki/File:Yalta_Conference_(Churchill,_Roosevelt,_Stalin)_(B%26W).jpg",
    "license": "Public domain (U.S. Army Signal Corps photograph, February 1945; NARA 111-SC-260486)",
    "caption": "Churchill, Roosevelt, and Stalin at Yalta, February 1945.",
    "alt": "Three men seated side by side on a palace patio: Churchill in a heavy coat on the left, Roosevelt smiling in the center, Stalin in a light tunic on the right, with uniformed advisers standing behind them.",
}
POTSDAM_FIG = {
    "file": "u7/potsdam-big-three-1945.jpg",
    "source_url": "https://commons.wikimedia.org/wiki/File:Clement_Attlee,_Harry_S._Truman,_and_Joseph_Stalin_at_the_Potsdam_Conference,_July_1945,_USA_C-1860_(26246410746).jpg",
    "license": "Public domain (U.S. Army Signal Corps photograph, 1945; USA C-1860)",
    "caption": "Attlee, Truman, and Stalin at Potsdam, summer 1945.",
    "alt": "Three men seated in wicker chairs outdoors: Attlee in a dark suit on the left, Truman in a bow tie in the center, Stalin in a white tunic on the right, with four advisers standing behind them.",
}

# ---------------------------------------------------------------- helpers
def mcq(num, diff, key, stem, opts, misc, rats, general, stim_key, skills,
        themes, reasoning, primary_sources=None):
    set_name, fig_key = SETS[stim_key]
    q = {
        "id": f"apush-mcq-{num}",
        "type": "mcq",
        "unit": 7,
        "topics": ["7.14"],
        "lesson": "apush-u7-l5",
        "status": "draft",
        "pool": "test" if num in TEST_IDS else "practice",
        "difficulty": diff,
        "skills": skills,
        "themes": themes,
        "reasoning": reasoning,
        "grounding": {"books": BOOKS, "primary_sources": primary_sources or []},
        "stimulus": STIM[stim_key],
        "stimulus_set": set_name,
        "source": "original; stimulus drawn from book-grounded paraphrases, tables, and photographs (see source_note)",
        "stem": stem,
        "options": [],
        "answerKey": key,
        "rationales": dict(rats, general=general),
    }
    for letter, text in zip("ABCD", opts):
        o = {"key": letter, "text": text}
        if letter != key:
            o["misconception"] = misc[letter]
        q["options"].append(o)
    if fig_key == "yalta":
        fig = dict(YALTA_FIG)
        fig["id"] = f"fig-apush-mcq-{num}"
        q["figures"] = [fig]
    elif fig_key == "potsdam":
        fig = dict(POTSDAM_FIG)
        fig["id"] = f"fig-apush-mcq-{num}"
        q["figures"] = [fig]
    return q

def write(q):
    path = os.path.join(QDIR, q["id"] + ".json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(q, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    return path

# ============================================================ Set A: Tehran
write(mcq(2383, 2, "C",
    "At Tehran, what did the three Allied leaders agree would happen in 1944?",
    ["The Soviet Union would invade Japan right away",
     "Britain would make a separate peace with Germany",
     "The Allies would open a second front in France",
     "The United States would leave the war in Europe"],
    {"A": "Japan came later; the pledge was to join the war against Japan after Germany was defeated.",
     "B": "Britain stayed in the alliance and fought in France in 1944.",
     "D": "The United States stayed in Europe and led the invasion of France."},
    {"A": "Background from the books: Stalin promised to join the war against Japan only after Germany was defeated, not at once.",
     "B": "Background from the books: Britain stayed in the alliance and fought in France in 1944.",
     "C": "The Tehran agreement timed the invasion of France with a Soviet offensive in the east, so Germany would have to fight on two fronts at once.",
     "D": "Background from the books: the United States stayed in Europe and led the invasion of France."},
    ("1. The stimulus says Stalin had long demanded a second front in Western Europe.\n"
     "2. At Tehran the leaders agreed the invasion of France would go forward in 1944.\n"
     "3. Background: the invasion, called D-Day, landed in Normandy on June 6, 1944.\n"
     "4. It was timed with a Soviet offensive, so Germany had to fight in the east and the west at once.\n"
     "Remember: a second front means opening a new place to fight, which splits the enemy's strength."),
    "tehran", ["2.B"], ["WOR"], "causation"))

write(mcq(2384, 3, "A",
    "Why did Stalin press the United States and Britain to open a second front?",
    ["Soviet armies were carrying most of the fighting against Germany",
     "Stalin wanted to keep the war out of Eastern Europe",
     "The Soviet Union had no navy to invade France itself",
     "Stalin hoped to delay the invasion of Germany for years"],
    {"B": "The war was already in Eastern Europe, and Soviet cities had been under attack since 1941.",
     "C": "Stalin wanted the Allies to invade France; a Soviet navy was not the issue.",
     "D": "Stalin wanted the second front opened soon, not delayed."},
    {"A": "By 1943 Soviet troops had done most of the fighting against Germany, and a second front in the west would force Germany to split its armies.",
     "B": "Background from the books: the war was already in Eastern Europe, and Soviet cities had been under attack since 1941.",
     "C": "Background from the books: Stalin wanted the Allies to invade France; a Soviet navy was not the issue.",
     "D": "Background from the books: Stalin wanted the second front opened soon, not delayed."},
    ("1. The stimulus says Soviet armies were carrying most of the fighting against Germany.\n"
     "2. Germany could aim nearly all its strength east while no second front existed.\n"
     "3. Background: the books note that nearly 90 percent of German casualties came at Soviet hands.\n"
     "4. A landing in France would pull German troops west and ease the pressure on the Soviet Union.\n"
     "Remember: when one ally does most of the fighting, it will push hard for the others to open another front."),
    "tehran", ["3.A"], ["WOR"], "causation"))

write(mcq(2385, 4, "D",
    "What does the Tehran Conference best show about the wartime alliance?",
    ["The Allies had settled the borders of postwar Europe by 1943",
     "Churchill and Roosevelt had agreed to let Stalin rule Eastern Europe",
     "The Soviet Union had accepted American leadership of the alliance",
     "The alliance agreed on military strategy while political goals diverged"],
    {"A": "The borders of postwar Europe were decided at Yalta and Potsdam, not at Tehran.",
     "B": "No such agreement was made at Tehran; the future of Eastern Europe was left open.",
     "C": "Stalin bargained as an equal at Tehran, not as a follower of American leadership."},
    {"A": "Background from the books: the borders of postwar Europe were decided at Yalta and Potsdam, not at Tehran.",
     "B": "Background from the books: no agreement on Eastern Europe was made at Tehran; the question was left open.",
     "C": "Background from the books: Stalin bargained as an equal at Tehran, not as a follower of American leadership.",
     "D": "Tehran settled the timing of the invasion and the Soviet pledge on Japan, but it left the shape of postwar Europe open, and that open question later split the alliance."},
    ("1. The stimulus lists what Tehran decided: the invasion, the Soviet offensive, and the Japan pledge.\n"
     "2. Nothing in the stimulus settles Poland's borders or Eastern Europe's governments.\n"
     "3. Background: those political questions were left for Yalta and Potsdam, where the leaders disagreed.\n"
     "4. The alliance worked when the task was beating Germany and strained when the task became building the peace.\n"
     "Remember: allies can share an enemy without sharing a vision of the peace."),
    "tehran", ["3.B"], ["WOR", "PCE"], "continuity-change"))

# ============================================================ Set B: Atlantic Charter
write(mcq(2386, 2, "B",
    "According to the Atlantic Charter, what right did all peoples hold?",
    ["The right to trade only with the United States",
     "The right to choose their own form of government",
     "The right to keep the territory they had conquered",
     "The right to build armies without any limits"],
    {"A": "The Charter called for open trade among all nations, not trade with one nation alone.",
     "C": "The Charter said neither nation sought new territory from the war.",
     "D": "The Charter called for disarming aggressor nations, not for unlimited armies."},
    {"A": "Background from the books: the Charter called for open trade among all nations, not trade with one nation alone.",
     "B": "The Charter promised self-determination, so peoples could choose their own governments instead of having rule imposed on them.",
     "C": "Background from the books: the Charter said neither nation sought new territory.",
     "D": "Background from the books: the Charter called for disarming aggressor nations, not for unlimited armies."},
    ("1. The stimulus says the Charter gave all peoples the right to choose their own form of government.\n"
     "2. It also said neither nation sought new territory from the war.\n"
     "3. Background: Roosevelt and Churchill issued the Charter in August 1941, before the United States entered the war.\n"
     "4. Self-determination meant peoples would not be handed from one ruler to another as spoils.\n"
     "Remember: self-determination means a people picks its own government."),
    "atlantic", ["2.A"], ["WOR"], "causation"))

write(mcq(2387, 4, "A",
    "How did the Atlantic Charter shape the peace that followed World War II?",
    ["Its promises of self-determination and security shaped the United Nations Charter",
     "Its terms forced Germany to pay heavy reparations to the Allies",
     "Its terms divided Germany into four Allied occupation zones",
     "Its promises ended all colonial rule right after the war"],
    {"B": "Reparations were settled at Yalta and Potsdam, not in the Charter.",
     "C": "The four occupation zones were agreed at Yalta, four years after the Charter.",
     "D": "Colonial rule lasted for decades after the war; the Charter promised a right, not instant independence."},
    {"A": "The Charter's promises of self-determination, open trade, and a wider system of security became the aims the United Nations wrote into its Charter in 1945.",
     "B": "Background from the books: reparations were settled at Yalta and Potsdam, not in the Charter.",
     "C": "Background from the books: the four zones were agreed at Yalta, four years after the Charter.",
     "D": "Background from the books: colonial rule lasted for decades after the war; the Charter promised a right, not instant independence."},
    ("1. The stimulus says the Charter promised self-determination and a wider system of general security.\n"
     "2. Background: those promises were repeated in the United Nations Declaration of 1942 and the Charter of 1945.\n"
     "3. The Charter named no reparations and drew no occupation zones.\n"
     "4. It worked as a statement of aims, and the postwar institutions were built to carry those aims out.\n"
     "Remember: war aims written early often become the blueprint for the peace."),
    "atlantic", ["4.A"], ["WOR", "PCE"], "continuity-change"))

# ============================================================ Set C: Bretton Woods
write(mcq(2388, 2, "D",
    "What was the main purpose of the Bretton Woods meeting?",
    ["To divide Germany into four Allied occupation zones",
     "To plan the Allied invasion of France in 1944",
     "To write the charter of the new United Nations",
     "To build a stable postwar system for money and trade"],
    {"A": "Germany's occupation zones were agreed at Yalta, not at Bretton Woods.",
     "B": "The invasion of France was planned by military leaders, not by the Bretton Woods delegates.",
     "C": "The United Nations Charter was written at San Francisco in 1945."},
    {"A": "Background from the books: Germany's zones were agreed at Yalta, not at Bretton Woods.",
     "B": "Background from the books: the invasion of France was planned by military leaders, not by the Bretton Woods delegates.",
     "C": "Background from the books: the United Nations Charter was written at San Francisco in 1945.",
     "D": "Forty-four nations met to agree on rules for money and lending, so trade could recover without the currency chaos of the 1930s."},
    ("1. The table says 44 nations met at Bretton Woods in July 1944.\n"
     "2. They created the IMF to steady exchange rates and the World Bank to lend for rebuilding.\n"
     "3. Background: the 1930s had shown that currency chaos and collapsed trade could deepen a depression.\n"
     "4. The meeting aimed to give the postwar world money rules before the war even ended.\n"
     "Remember: stable money rules let nations trade without fearing sudden collapse."),
    "bretton", ["2.B"], ["WXT", "WOR"], "causation"))

write(mcq(2389, 3, "B",
    "Which new institution lent money to rebuild economies damaged by the war?",
    ["The International Monetary Fund, which steadied currencies",
     "The International Bank for Reconstruction and Development",
     "The League of Nations, which kept the peace",
     "The United Nations Security Council, which kept order"],
    {"A": "The IMF lent to nations short of foreign currency; rebuilding loans were the Bank's job.",
     "C": "The League of Nations ended with World War II and made no rebuilding loans.",
     "D": "The Security Council dealt with peace and security, not with loans."},
    {"A": "Background from the books: the IMF lent to nations short of foreign currency; rebuilding loans were the Bank's job.",
     "B": "The table gives the Bank the job of lending to rebuild war-damaged economies, while the IMF handled short-term currency needs.",
     "C": "Background from the books: the League of Nations ended with World War II and made no rebuilding loans.",
     "D": "Background from the books: the Security Council dealt with peace and security, not with loans."},
    ("1. The table lists two institutions created at Bretton Woods.\n"
     "2. It gives the IMF the job of steadying exchange rates.\n"
     "3. It gives the Bank the job of lending to rebuild economies damaged by the war.\n"
     "4. The two jobs differ: one steadies money day to day, the other funds rebuilding over years.\n"
     "Remember: match each institution to its job, not to its name."),
    "bretton", ["1.A"], ["WXT"], "causation"))

write(mcq(2390, 4, "C",
    "Why did the United States push for new economic institutions before the war ended?",
    ["To keep the Soviet Union out of postwar trade entirely",
     "To make the dollar the only currency used in Europe",
     "To prevent another depression from wrecking trade and feeding war",
     "To pay for the invasion of France with foreign loans"],
    {"A": "The Soviet Union attended Bretton Woods; the meeting aimed to include nations, not exclude them.",
     "B": "Bretton Woods set exchange rules, but it did not make the dollar Europe's only currency.",
     "D": "The invasion was paid for by the Allies' own treasuries, not by Bretton Woods loans."},
    {"A": "Background from the books: the Soviet Union attended Bretton Woods; the meeting aimed to include nations, not exclude them.",
     "B": "Background from the books: Bretton Woods set exchange rules, but it did not make the dollar Europe's only currency.",
     "C": "The Depression had taught that collapsed trade and unstable money could wreck economies and feed extremism, so the United States wanted stable rules in place before the peace.",
     "D": "Background from the books: the invasion was paid for by the Allies' own treasuries, not by Bretton Woods loans."},
    ("1. The table says the meeting happened in July 1944, while the war was still being fought.\n"
     "2. Background: in the 1930s, nations had raised tariffs and let currencies slide, and trade collapsed.\n"
     "3. That collapse deepened the Depression, and the Depression fed the rise of aggressive regimes.\n"
     "4. Planning the money rules early meant the peace would start with stable trade instead of chaos.\n"
     "Remember: economic rules written before the peace help stop the next war's causes."),
    "bretton", ["3.B"], ["WXT", "WOR"], "causation"))

# ============================================================ Set D: Yalta photograph
write(mcq(2391, 2, "A",
    "Who are the three men seated in the photograph?",
    ["Churchill, Roosevelt, and Stalin",
     "Truman, Churchill, and Stalin",
     "Roosevelt, Attlee, and Churchill",
     "Stalin, Truman, and Eisenhower"],
    {"B": "Truman became president in April 1945, two months after this photograph was taken.",
     "C": "Attlee became prime minister in July 1945, after Churchill lost the British election.",
     "D": "Eisenhower commanded the invasion of France, but he did not sit with the three leaders at Yalta."},
    {"A": "The photograph was taken at Yalta in February 1945, when Churchill, Roosevelt, and Stalin met; Truman became president only after Roosevelt died in April.",
     "B": "Background from the books: Truman became president in April 1945, two months after this photograph was taken.",
     "C": "Background from the books: Attlee became prime minister in July 1945, after Churchill lost the British election.",
     "D": "Background from the books: Eisenhower commanded the invasion of France, but he did not sit with the three leaders at Yalta."},
    ("1. The photograph shows three leaders seated together at Yalta in February 1945.\n"
     "2. From left to right they are Churchill, Roosevelt, and Stalin.\n"
     "3. Background: Roosevelt died in April 1945, so Truman took his place at the next meeting, Potsdam.\n"
     "4. The photograph captures the only wartime meeting of these three men.\n"
     "Remember: match the faces to the date, since the leaders changed within months."),
    "yalta-photo", ["2.A"], ["WOR"], "causation",
    ["Photograph of Churchill, Roosevelt, and Stalin at Yalta, February 1945"]))

write(mcq(2392, 3, "D",
    "What does the date of the photograph tell a historian about the meeting?",
    ["The leaders met after Germany had already surrendered",
     "The leaders met before the United States entered the war",
     "The leaders met to celebrate the founding of the United Nations",
     "The leaders met while the war still raged to plan the peace"],
    {"A": "Germany surrendered in May 1945, three months after Yalta.",
     "B": "The United States had been at war since December 1941.",
     "C": "The United Nations Charter was signed at San Francisco in June 1945, after Yalta."},
    {"A": "Background from the books: Germany surrendered in May 1945, three months after Yalta.",
     "B": "Background from the books: the United States had been at war since December 1941.",
     "C": "Background from the books: the United Nations Charter was signed at San Francisco in June 1945, after Yalta.",
     "D": "Yalta met in February 1945, months before Germany surrendered in May, so the leaders were planning the peace while still fighting the war."},
    ("1. The photograph was taken in February 1945 at Yalta.\n"
     "2. Background: Germany did not surrender until May 1945, and Japan fought on until September.\n"
     "3. The leaders were therefore deciding the shape of the peace before the war was won.\n"
     "4. That timing matters: promises made at Yalta had to survive the fighting that followed.\n"
     "Remember: the date of a meeting tells you what its leaders could and could not yet know."),
    "yalta-photo", ["3.A"], ["WOR"], "continuity-change",
    ["Photograph of Churchill, Roosevelt, and Stalin at Yalta, February 1945"]))

# REWRITE of staged survivor 5s24-ch24-mcq-03 (fivesteps-2024/ch24-mcq.json).
# The survivor used a banned EXCEPT stem ("attacked Yalta for all of the
# following EXCEPT") and claimed the Japan pledge was vague and Roosevelt's
# health was a criticism of the agreements. Rewritten here: positive stem
# asking for the central criticism, fresh options, fresh explanations. The
# survivor's key (Germany was divided into four zones) survives only as
# distractor A, now stated as the critics' false claim rather than the key.
write(mcq(2393, 4, "B",
    "Which criticism did later critics most often make of the Yalta agreements?",
    ["They gave the Soviet Union control of most of Germany",
     "They left Eastern Europe under Soviet control despite promised elections",
     "They refused the Soviet Union any role against Japan",
     "They ended the wartime alliance between the Allies at once"],
    {"A": "Germany was divided into four occupation zones, and the Soviet Union held only one of them.",
     "C": "Yalta gave the Soviet Union a role against Japan, with the USSR pledging to enter the war within three months.",
     "D": "The alliance continued to Potsdam in the summer of 1945 and through the defeat of Japan."},
    {"A": "Background from the books: Germany was divided into four occupation zones, and the Soviet Union held only one of them.",
     "B": "Yalta promised free elections in liberated Europe, but Soviet-backed governments took power instead, and critics said Roosevelt and Churchill had abandoned Eastern Europe to Moscow.",
     "C": "Background from the books: Yalta gave the Soviet Union a role against Japan, with the USSR pledging to enter the war within three months.",
     "D": "Background from the books: the alliance continued to Potsdam in the summer of 1945 and through the defeat of Japan."},
    ("1. The photograph shows the three leaders who made the Yalta agreements in February 1945.\n"
     "2. Background: the agreements promised free elections in the nations freed from German rule.\n"
     "3. Soviet-backed governments took power in Eastern Europe instead, and the elections never came.\n"
     "4. Critics charged that the West had accepted Soviet control in return for Soviet help against Japan.\n"
     "Remember: a promise of elections is only as strong as the power that enforces it."),
    "yalta-photo", ["3.B"], ["WOR", "PCE"], "causation",
    ["Photograph of Churchill, Roosevelt, and Stalin at Yalta, February 1945"]))

write(mcq(2394, 4, "C",
    "What most limited the ability of Roosevelt and Churchill to resist Stalin at Yalta?",
    ["The British public opposed any deal with the Soviet Union",
     "The United States had not yet built the atomic bomb",
     "The Red Army already occupied most of Eastern Europe",
     "The Soviet Union threatened to leave the United Nations"],
    {"A": "Britain had allied with the Soviet Union since 1941, and the limit was Soviet troops on the ground, not British opinion.",
     "B": "The bomb was not tested until July 1945, but even a bomb could not have removed Soviet armies from Poland.",
     "D": "The United Nations did not yet exist at Yalta, so no one could threaten to leave it."},
    {"A": "Background from the books: Britain had allied with the Soviet Union since 1941, and the limit was Soviet troops on the ground, not British opinion.",
     "B": "Background from the books: the bomb was not tested until July 1945, but even a bomb could not have removed Soviet armies from Poland.",
     "C": "Soviet troops already stood across Eastern Europe, and the Western Allies could not have pushed them out without starting a new war.",
     "D": "Background from the books: the United Nations did not yet exist at Yalta, so no one could threaten to leave it."},
    ("1. The photograph shows the three leaders meeting in February 1945.\n"
     "2. Background: by then the Red Army had driven the Germans out of Poland and much of Eastern Europe.\n"
     "3. Stalin's armies gave him facts on the ground that words at a table could not undo.\n"
     "4. Roosevelt and Churchill could protest, but they could not force a withdrawal without fighting the Soviet Union itself.\n"
     "Remember: in diplomacy, troops on the ground often matter more than words on paper."),
    "yalta-photo", ["3.B"], ["WOR"], "causation",
    ["Photograph of Churchill, Roosevelt, and Stalin at Yalta, February 1945"]))

# ============================================================ Set E: Yalta decisions
write(mcq(2395, 3, "A",
    "How was Germany to be governed after its surrender, according to the Yalta agreements?",
    ["Divided into four occupation zones run by the Allies",
     "Ruled as one country by a Soviet-chosen government",
     "Returned at once to a freely elected German government",
     "Placed under the direct control of the United Nations"],
    {"B": "No single government ruled Germany after the surrender; each zone had its own military government.",
     "C": "No German national government existed until 1949, four years after the surrender.",
     "D": "The United Nations had no power to govern Germany; the four occupying powers did."},
    {"A": "The Yalta agreements divided Germany into four occupation zones, one run by each of the four powers. Background: Berlin, which lay inside the Soviet zone, was divided into four sectors as well.",
     "B": "Background from the books: no single government ruled Germany after the surrender; each zone had its own military government.",
     "C": "Background from the books: no German national government existed until 1949, four years after the surrender.",
     "D": "Background from the books: the United Nations had no power to govern Germany; the four occupying powers did."},
    ("1. The stimulus says Germany would be divided into four zones of occupation.\n"
     "2. The four powers were the United States, Britain, France, and the Soviet Union.\n"
     "3. Background: Berlin was divided into four sectors as well, even though it lay inside the Soviet zone.\n"
     "4. Each zone was run by its own military government until the Cold War split Germany in two.\n"
     "Remember: occupation zones divide a defeated country among its conquerors."),
    "yalta-decisions", ["1.A"], ["WOR"], "causation"))

write(mcq(2396, 4, "D",
    "What did the Yalta arrangement for Poland reveal about the alliance?",
    ["The Allies agreed that Poland would join the Soviet Union",
     "The Allies agreed to give Poland to Germany after the war",
     "The Allies agreed that Britain would govern Poland alone",
     "The Allies papered over a disagreement with a promise of elections"],
    {"A": "Poland stayed an independent state; it did not join the Soviet Union.",
     "B": "Germany lost Polish territory at Yalta; it gained none.",
     "C": "Britain had gone to war over Poland in 1939, but it did not govern Poland after the war."},
    {"A": "Background from the books: Poland stayed an independent state; it did not join the Soviet Union.",
     "B": "Background from the books: Germany lost Polish territory at Yalta; it gained none.",
     "C": "Background from the books: Britain had gone to war over Poland in 1939, but it did not govern Poland after the war.",
     "D": "Yalta let a Soviet-backed government rule Poland at once while promising free elections later, so the agreement hid a disagreement the Allies could not settle."},
    ("1. The stimulus says a Soviet-backed government would rule Poland at once, with free elections promised to follow.\n"
     "2. Background: the elections never came, and the Soviet-backed government stayed.\n"
     "3. The two sides wanted different Polands: the West wanted a free Poland, and Stalin wanted a friendly one.\n"
     "4. Yalta's words let both sides claim a win while the facts on the ground favored Moscow.\n"
     "Remember: a compromise that promises two different futures usually favors the side holding the ground."),
    "yalta-decisions", ["3.B"], ["WOR", "PCE"], "continuity-change"))

write(mcq(2397, 4, "B",
    "What bargain did the Yalta agreements strike over the war against Japan?",
    ["The Soviet Union would stay neutral if Japan left China alone",
     "The Soviet Union would join the war against Japan for Asian gains",
     "The United States would give Japan the Kuril Islands",
     "Britain would fight Japan alone after Germany surrendered"],
    {"A": "The Soviet Union promised to join the war against Japan, not to stay neutral.",
     "C": "Japan lost the Kuril Islands; it did not receive them.",
     "D": "The United States carried the main war against Japan, and the Soviet pledge was meant to add Soviet help, not to leave Britain alone."},
    {"A": "Background from the books: the Soviet Union promised to join the war against Japan, not to stay neutral.",
     "B": "Stalin promised to enter the war against Japan within three months of Germany's defeat, and in return the Soviet Union gained the Kuril Islands, southern Sakhalin, and railroad rights in Manchuria.",
     "C": "Background from the books: Japan lost the Kuril Islands; it did not receive them.",
     "D": "Background from the books: the United States carried the main war against Japan, and the Soviet pledge was meant to add Soviet help, not to leave Britain alone."},
    ("1. The stimulus says the Soviet Union would enter the war against Japan within three months of Germany's defeat.\n"
     "2. In return it would gain the Kuril Islands, southern Sakhalin, and railroad rights in Manchuria.\n"
     "3. Background: the United States wanted Soviet help to shorten the Pacific war and save American lives.\n"
     "4. Critics later said the price was too high, since Japan was already near defeat by the summer of 1945.\n"
     "Remember: wartime bargains trade present help for future gains, and the price is judged later."),
    "yalta-decisions", ["2.B"], ["WOR"], "causation"))

# ============================================================ Set F: Potsdam photograph
write(mcq(2398, 2, "C",
    "Two of the three seated leaders differ from the men in the Yalta photograph. What changed between February and July 1945?",
    ["Stalin had died and been replaced by Foreign Minister Molotov",
     "Churchill had resigned and been replaced by Anthony Eden",
     "Roosevelt had died and Churchill had lost the British election",
     "Truman had resigned and been replaced by Secretary Byrnes"],
    {"A": "Stalin stayed in power and sat at Potsdam; Molotov stood behind him.",
     "B": "Churchill led the British delegation at first, and Attlee, not Eden, replaced him.",
     "D": "Truman stayed president through the conference; Byrnes served as his secretary of state."},
    {"A": "Background from the books: Stalin stayed in power and sat at Potsdam; Molotov stood behind him.",
     "B": "Background from the books: Churchill led the British delegation at first, and Attlee, not Eden, replaced him.",
     "C": "Roosevelt died in April 1945, so Truman took his seat, and Churchill lost the British election in July, so Attlee replaced him during the conference.",
     "D": "Background from the books: Truman stayed president through the conference; Byrnes served as his secretary of state."},
    ("1. The photograph shows Attlee, Truman, and Stalin seated together at Potsdam.\n"
     "2. At Yalta the seats had held Churchill, Roosevelt, and Stalin.\n"
     "3. Background: Roosevelt died in April 1945, and Churchill lost the British election held during the conference.\n"
     "4. Attlee took Churchill's seat partway through, so two of the three faces changed in five months.\n"
     "Remember: a photograph's date matters, because leaders can change fast in wartime."),
    "potsdam-photo", ["2.A"], ["WOR"], "continuity-change",
    ["Photograph of Attlee, Truman, and Stalin at Potsdam, summer 1945"]))

write(mcq(2399, 4, "A",
    "What did the Potsdam Conference decide about the future of Germany?",
    ["Germany would be demilitarized, denazified, and run zone by zone",
     "Germany would be divided into two permanent separate states",
     "Germany would keep its army under Allied supervision",
     "Germany would pay no reparations to any Allied nation"],
    {"B": "Potsdam did not create two German states; the split into East and West Germany came in 1949.",
     "C": "Potsdam ordered Germany demilitarized, so it would keep no army at all.",
     "D": "Potsdam set reparations rules, with the Soviet Union taking heavily from its own zone."},
    {"A": "Potsdam set out denazification, demilitarization, and joint administration of the zones, with each power taking reparations mainly from its own zone.",
     "B": "Background from the books: Potsdam did not create two German states; the split into East and West Germany came in 1949.",
     "C": "Background from the books: Potsdam ordered Germany demilitarized, so it would keep no army at all.",
     "D": "Background from the books: Potsdam set reparations rules, with the Soviet Union taking heavily from its own zone."},
    ("1. The photograph shows the leaders who met at Potsdam in the summer of 1945.\n"
     "2. Background: they agreed to strip Germany of its military, remove Nazis from public life, and run the zones together.\n"
     "3. Reparations would come mainly from each power's own zone, which let the Soviet Union take heavily from the east.\n"
     "4. The plan assumed the four powers would keep working together, and that assumption soon failed.\n"
     "Remember: a plan that needs four rivals to cooperate will strain as soon as the common enemy is gone."),
    "potsdam-photo", ["3.A"], ["WOR", "PCE"], "causation",
    ["Photograph of Attlee, Truman, and Stalin at Potsdam, summer 1945"]))

write(mcq(2400, 3, "D",
    "What did the Potsdam Declaration of July 26, 1945, demand of Japan?",
    ["Japan must pay reparations to the Soviet Union",
     "Japan must keep its emperor with full powers",
     "Japan must divide itself into occupation zones",
     "Japan must surrender unconditionally to the Allies"],
    {"A": "The declaration said nothing about Soviet reparations; it demanded surrender.",
     "B": "The declaration said nothing about the emperor's future, which was left undecided.",
     "C": "Japan was occupied as one country under American command, not divided into zones like Germany."},
    {"A": "Background from the books: the declaration said nothing about Soviet reparations; it demanded surrender.",
     "B": "Background from the books: the declaration said nothing about the emperor's future, which was left undecided.",
     "C": "Background from the books: Japan was occupied as one country under American command, not divided into zones like Germany.",
     "D": "The Potsdam Declaration called on Japan to surrender unconditionally, warning of prompt and utter destruction if it refused."},
    ("1. The photograph shows the leaders meeting at Potsdam in July 1945.\n"
     "2. Background: on July 26 they issued the Potsdam Declaration, calling on Japan to surrender.\n"
     "3. The demand was unconditional surrender, with a warning of prompt and utter destruction if Japan refused.\n"
     "4. Japan did not accept at once, and the atomic bombings of August followed.\n"
     "Remember: unconditional surrender means giving up with no terms promised in return."),
    "potsdam-photo", ["1.A"], ["WOR"], "causation",
    ["Photograph of Attlee, Truman, and Stalin at Potsdam, summer 1945"]))

# ============================================================ Set G: UN Security Council
write(mcq(2401, 2, "B",
    "Which nations held permanent seats on the Security Council as designed in 1945?",
    ["The United States, Germany, Japan, Italy, and Great Britain",
     "The United States, the Soviet Union, Britain, France, and China",
     "The United States, Canada, Brazil, India, and Australia",
     "The Soviet Union, Poland, Romania, Bulgaria, and Yugoslavia"],
    {"A": "Germany, Japan, and Italy were the defeated Axis powers, not permanent members.",
     "C": "Canada, Brazil, India, and Australia could serve as rotating members, but they held no permanent seats.",
     "D": "Poland, Romania, Bulgaria, and Yugoslavia were not permanent members; the Soviet Union was the only one of these five that was."},
    {"A": "Background from the books: Germany, Japan, and Italy were the defeated Axis powers, not permanent members.",
     "B": "The table names the five permanent members: the United States, the Soviet Union, Britain, France, and China.",
     "C": "Background from the books: Canada, Brazil, India, and Australia could serve as rotating members, but they held no permanent seats.",
     "D": "Background from the books: Poland, Romania, Bulgaria, and Yugoslavia were not permanent members; the Soviet Union was the only one of these five that was."},
    ("1. The table names five permanent members of the Security Council.\n"
     "2. They are the United States, the Soviet Union, Britain, France, and China.\n"
     "3. Background: these were the leading Allied powers, and China held a seat even though its government was weak.\n"
     "4. Each permanent member could veto a Council decision, so no action could pass against a great power's will.\n"
     "Remember: the permanent seats went to the victors, not to every nation."),
    "un-council", ["1.A"], ["WOR"], "causation"))

write(mcq(2402, 3, "C",
    "What did the veto power mean for the Security Council?",
    ["The General Assembly could overrule any Council decision",
     "The Council could act only when all nations agreed",
     "Any one permanent member could block a Council decision",
     "The Council could veto the decisions of member nations"],
    {"A": "The General Assembly could discuss and recommend, but it could not overrule the Council.",
     "B": "Only the five permanent members held the veto; the rotating members did not.",
     "D": "The veto blocked the Council itself, not the decisions of individual nations."},
    {"A": "Background from the books: the General Assembly could discuss and recommend, but it could not overrule the Council.",
     "B": "Background from the books: only the five permanent members held the veto; the rotating members did not.",
     "C": "The table says any one permanent member could veto a Council decision, so a single great power could stop the Council from acting.",
     "D": "Background from the books: the veto blocked the Council itself, not the decisions of individual nations."},
    ("1. The table gives the five permanent members the power to veto a Council decision.\n"
     "2. A veto means one member alone can block action, even if all the others agree.\n"
     "3. Background: the veto was meant to keep the great powers inside the United Nations, since none would join a body that could act against it.\n"
     "4. The cost was clear: the Council could be frozen whenever the great powers disagreed.\n"
     "Remember: a veto trades action for membership, since no great power joins a club that can rule against it."),
    "un-council", ["2.B"], ["WOR", "PCE"], "causation"))

write(mcq(2403, 4, "A",
    "Why did the founders give the great powers a veto in the Security Council?",
    ["To keep the great powers inside the United Nations, unlike the League",
     "To let the great powers run the General Assembly as well",
     "To give small nations a stronger voice than large ones",
     "To let the Council declare war without any debate"],
    {"B": "The General Assembly gave every member one vote, and the veto applied only in the Security Council.",
     "C": "The veto strengthened the great powers, not the small nations.",
     "D": "The veto limited the Council's power; it did not let the Council rush into war."},
    {"A": "The League of Nations had failed partly because great powers stayed out or walked away, so the veto promised them that the United Nations could never act against their will.",
     "B": "Background from the books: the General Assembly gave every member one vote, and the veto applied only in the Security Council.",
     "C": "Background from the books: the veto strengthened the great powers, not the small nations.",
     "D": "Background from the books: the veto limited the Council's power; it did not let the Council rush into war."},
    ("1. The table shows five permanent members, each able to veto a Council decision.\n"
     "2. Background: the League of Nations had failed when the United States never joined and other great powers left.\n"
     "3. The founders believed the new organization would fail the same way if a great power could be outvoted on war and peace.\n"
     "4. The veto was the price of keeping the great powers in the room, even though it could freeze the Council.\n"
     "Remember: institutions built to keep the powerful inside often give them a way to say no."),
    "un-council", ["3.B"], ["WOR", "PCE"], "comparison"))

# ============================================================ Set H: San Francisco
write(mcq(2404, 3, "D",
    "What did the delegates at San Francisco create in June 1945?",
    ["The League of Nations, to replace the United Nations",
     "The Bretton Woods system of international lending",
     "A military alliance against the Soviet Union",
     "The United Nations, to keep the peace among nations"],
    {"A": "The League of Nations had ended with the war; San Francisco created its replacement.",
     "B": "Bretton Woods was agreed in New Hampshire in July 1944, a year earlier.",
     "C": "The Soviet Union was a founding member of the United Nations, not its target."},
    {"A": "Background from the books: the League of Nations had ended with the war; San Francisco created its replacement.",
     "B": "Background from the books: Bretton Woods was agreed in New Hampshire in July 1944, a year earlier.",
     "C": "Background from the books: the Soviet Union was a founding member of the United Nations, not its target.",
     "D": "The delegates signed the United Nations Charter on June 26, 1945, creating an organization to keep the peace and settle disputes without war."},
    ("1. The stimulus says delegates from 50 nations met in San Francisco from April to June 1945.\n"
     "2. On June 26 they signed the United Nations Charter.\n"
     "3. The Charter set out the purposes of the new organization: to keep the peace and settle disputes without war.\n"
     "4. Background: the Charter came into force on October 24, 1945, once enough nations had ratified it.\n"
     "Remember: a charter is a founding document, and its signing date marks the birth of the organization."),
    "san-francisco", ["1.A"], ["WOR"], "causation"))

write(mcq(2405, 4, "B",
    "Why did the United States join the United Nations after rejecting the League of Nations in 1919?",
    ["The Charter gave the United Nations command of the American army",
     "The Charter protected American freedom of action through the veto",
     "The Charter banned the United States from ever using force",
     "The Charter required every nation to join the League first"],
    {"A": "The United States kept command of its own forces; the Charter gave the United Nations no standing army.",
     "C": "The Charter allowed force to keep the peace; it did not ban the use of force.",
     "D": "The League of Nations was gone by 1945, and no nation had to join it first."},
    {"A": "Background from the books: the United States kept command of its own forces; the Charter gave the United Nations no standing army.",
     "B": "The veto meant the United Nations could never order the United States into action against its will, which answered the Senate's fear from 1919 that membership would drag America into foreign wars.",
     "C": "Background from the books: the Charter allowed force to keep the peace; it did not ban the use of force.",
     "D": "Background from the books: the League of Nations was gone by 1945, and no nation had to join it first."},
    ("1. The stimulus says the Senate approved the Charter by a wide margin.\n"
     "2. Background: in 1919 the Senate had rejected the League, fearing it would drag the United States into foreign wars.\n"
     "3. The veto changed that fear: no Council action could pass over an American veto.\n"
     "4. The lesson of the 1930s also mattered: staying out had not kept America safe from war.\n"
     "Remember: a nation joins an organization when it trusts the rules to protect its own freedom to choose."),
    "san-francisco", ["3.A"], ["WOR", "PCE"], "comparison"))

write(mcq(2406, 4, "C",
    "What did the San Francisco Conference show about the changing role of the United States?",
    ["The United States had returned to isolation from world affairs",
     "The United States had left the Allies to build the peace alone",
     "The United States had become the architect of the postwar order",
     "The United States had given up its seat on the Security Council"],
    {"A": "Joining the United Nations was the opposite of isolation; the United States took a leading role.",
     "B": "The United States hosted the conference and shaped the Charter.",
     "D": "The United States held a permanent Security Council seat from the start."},
    {"A": "Background from the books: joining the United Nations was the opposite of isolation; the United States took a leading role.",
     "B": "Background from the books: the United States hosted the conference and shaped the Charter.",
     "C": "The United States hosted the conference and took a permanent Security Council seat, moving from wartime partner to builder of the postwar system.",
     "D": "Background from the books: the United States held a permanent Security Council seat from the start."},
    ("1. The stimulus says 50 nations met in San Francisco to write the Charter.\n"
     "2. The United States hosted the meeting and became a founding member.\n"
     "3. Background: after World War I, the United States had refused to join the League of Nations.\n"
     "4. In 1945 it did the opposite, taking a permanent seat and helping to design the new organization.\n"
     "Remember: hosting the conference that writes the rules is a sign of leadership, not of standing aside."),
    "san-francisco", ["4.A"], ["WOR", "PCE"], "continuity-change"))

# ============================================================ Set I: Cold War foundations
write(mcq(2407, 3, "A",
    "What was the first clear sign that the wartime alliance was breaking down?",
    ["Soviet-backed governments took power where free elections were promised",
     "The United States withdrew from the United Nations at once",
     "Britain and France signed a separate peace with Germany",
     "The Soviet Union joined the war against Japan too late"],
    {"B": "The United States stayed in the United Nations and took a permanent Security Council seat.",
     "C": "Britain and France signed no separate peace; Germany surrendered to all the Allies together.",
     "D": "The Soviet Union entered the war against Japan on August 8, 1945, days before Japan surrendered, which was the timing Yalta had set."},
    {"A": "The stimulus says Soviet-backed governments held power in Poland, Romania, and Bulgaria while the free elections promised at Yalta never took place.",
     "B": "Background from the books: the United States stayed in the United Nations and took a permanent Security Council seat.",
     "C": "Background from the books: Britain and France signed no separate peace; Germany surrendered to all the Allies together.",
     "D": "Background from the books: the Soviet Union entered the war against Japan on August 8, 1945, days before Japan surrendered, which was the timing Yalta had set."},
    ("1. The stimulus says Soviet-backed governments held power in Poland, Romania, and Bulgaria.\n"
     "2. Free elections had been promised for those nations at Yalta.\n"
     "3. Background: the elections never came, and the Soviet-backed governments stayed in place.\n"
     "4. The broken promise was the first clear sign that the alliance's shared aims had split.\n"
     "Remember: a broken promise about elections is often the first visible crack in an alliance."),
    "cold-war", ["3.A"], ["WOR"], "causation"))

write(mcq(2408, 4, "D",
    "How did the atomic bomb affect diplomacy in 1945?",
    ["It ended all disagreement between the United States and the Soviet Union",
     "It forced the Soviet Union to leave Eastern Europe at once",
     "It gave the League of Nations power to enforce the peace",
     "It gave the United States a weapon no other nation held"],
    {"A": "Disagreements over Poland and Germany grew through 1945; the bomb settled none of them.",
     "B": "Soviet troops stayed in Eastern Europe, and the bomb did not remove them.",
     "C": "The League of Nations was gone by 1945, and the bomb belonged to the United States, not to any world body."},
    {"A": "Background from the books: disagreements over Poland and Germany grew through 1945; the bomb settled none of them.",
     "B": "Background from the books: Soviet troops stayed in Eastern Europe, and the bomb did not remove them.",
     "C": "Background from the books: the League of Nations was gone by 1945, and the bomb belonged to the United States, not to any world body.",
     "D": "The United States tested the bomb in July 1945 and used it in August, holding a monopoly on the most powerful weapon in the world while the other Allies had none."},
    ("1. The stimulus says the United States tested the atomic bomb on July 16, 1945, and used it on Japan in August.\n"
     "2. No other nation held such a weapon, so the United States alone had it.\n"
     "3. Background: Truman told Stalin about the new weapon at Potsdam, and Stalin showed little surprise.\n"
     "4. The monopoly gave Washington leverage, but it could not settle Eastern Europe, where Soviet troops already stood.\n"
     "Remember: a new weapon changes the balance of power, but it cannot undo armies already on the ground."),
    "cold-war", ["3.B"], ["WOR"], "causation"))

write(mcq(2409, 4, "C",
    "Which best explains why the wartime alliance broke down after 1945?",
    ["The Allies had never agreed on how to defeat Germany",
     "The Allies had run out of money to fight the war",
     "The partners agreed on defeating Germany but not on the postwar order",
     "The partners had never met face to face during the war"],
    {"A": "The Allies agreed on the Europe-first strategy and the invasion of France.",
     "B": "The United States ended the war as the world's richest nation, and money was not the cause.",
     "D": "The three leaders met at Tehran, Yalta, and Potsdam, and their foreign ministers met often."},
    {"A": "Background from the books: the Allies agreed on the Europe-first strategy and the invasion of France.",
     "B": "Background from the books: the United States ended the war as the world's richest nation, and money was not the cause.",
     "C": "Tehran, Yalta, and Potsdam all settled how to win the war, but they left the shape of postwar Europe open, and the partners wanted different Europes.",
     "D": "Background from the books: the three leaders met at Tehran, Yalta, and Potsdam, and their foreign ministers met often."},
    ("1. The stimulus says the two former allies still sat together in the United Nations.\n"
     "2. It also says they no longer agreed on what the peace should look like.\n"
     "3. Background: they had agreed on beating Germany, but Stalin wanted friendly governments on his borders and the West wanted free elections.\n"
     "4. Once Germany was gone, the shared enemy was gone too, and the disagreement underneath showed.\n"
     "Remember: an alliance built on a shared enemy strains once that enemy is gone."),
    "cold-war", ["4.A"], ["WOR", "PCE"], "causation"))

write(mcq(2410, 3, "B",
    "Why was Poland the central dispute between the Western Allies and the Soviet Union?",
    ["Poland held the largest gold reserves in Europe",
     "Poland lay between Germany and Russia and tested free elections",
     "Poland had refused to join the United Nations in 1945",
     "Poland had sided with Germany throughout the war"],
    {"A": "Poland's gold reserves were not the issue; its location and its government were.",
     "C": "Poland signed the United Nations Charter and became a founding member.",
     "D": "Germany invaded Poland in 1939, and Poland fought the Germans throughout the war."},
    {"A": "Background from the books: Poland's gold reserves were not the issue; its location and its government were.",
     "B": "Poland sat on the invasion route between Germany and Russia, so Stalin wanted a friendly government there, while the West saw Poland as the test of the free elections promised at Yalta.",
     "C": "Background from the books: Poland signed the United Nations Charter and became a founding member.",
     "D": "Background from the books: Germany invaded Poland in 1939, and Poland fought the Germans throughout the war."},
    ("1. The stimulus names Poland first among the nations where Soviet-backed governments held power.\n"
     "2. Background: Germany had invaded Russia through Poland twice in thirty years, so Stalin wanted a friendly Poland.\n"
     "3. The West had gone to war over Poland in 1939 and saw its free elections as the test of the Yalta promises.\n"
     "4. Both sides cared deeply, which is why Poland became the central dispute.\n"
     "Remember: a country caught between rivals becomes the test case for their promises."),
    "cold-war", ["3.B"], ["WOR", "GEO"], "causation"))

# ============================================================ SAQ 0231 (slot 1, secondary text)
def saq_part(letter, prompt, model, criterion, not_earned):
    return {"part": letter, "points": 1, "prompt": prompt,
            "modelAnswer": model,
            "scoring": [{"points": 1, "criterion": criterion,
                         "notEarned": not_earned}]}

def saq(num, slot, stim, source, parts, skills, themes, reasoning,
        primary_sources=None):
    return {
        "id": f"apush-saq-{num:04d}",
        "type": "saq",
        "unit": 7,
        "topics": ["7.14"],
        "lesson": "apush-u7-l5",
        "status": "draft",
        "pool": "practice",
        "difficulty": 3,
        "skills": skills,
        "themes": themes,
        "reasoning": reasoning,
        "grounding": {"books": BOOKS, "primary_sources": primary_sources or []},
        "stimulus": stim,
        "stimulus_set": None,
        "source": source,
        "saq_slot": slot,
        "totalPoints": 3,
        "parts": parts,
    }

write(saq(231, 1,
    {"kind": "text",
     "text": ("Secondary text: Historians describe the Yalta Conference of February 1945 as "
              "the high point of wartime cooperation and the seed of the Cold War. At Yalta "
              "the three leaders agreed to divide Germany into occupation zones, promised "
              "free elections in the nations freed from German rule, and agreed to create "
              "the United Nations. Within months, Soviet-backed governments held power in "
              "Eastern Europe, and the free elections never came. The United States, which "
              "had refused to join the League of Nations after World War I, became a "
              "founding member of the United Nations in 1945."),
     "source_note": "Original secondary text summarizing Barron's Chapter 9 (Yalta Conference) and Princeton Chapter 11 (Yalta and the United Nations)."},
    "original; stimulus is original secondary text grounded in Barron's Chapter 9 and Princeton Chapter 11",
    [saq_part("a",
              "Identify ONE decision made at the Yalta Conference.",
              "At Yalta the leaders agreed to divide Germany into four occupation zones, one run by each of the four Allied powers. The division was meant to keep Germany from threatening Europe again.",
              "Names a decision made at Yalta, such as the four occupation zones, the promise of free elections, or the creation of the United Nations.",
              "Naming a fact about the war with no decision made at Yalta."),
     saq_part("b",
              "Explain ONE reason the United States supported creating the United Nations in 1945.",
              "The United States had learned from the 1930s that staying out of world affairs did not keep it safe, since isolation had not prevented Pearl Harbor or the war. The United Nations offered a way to settle disputes without war while the American veto protected the United States from being forced into action it opposed.",
              "Explains a reason for American support, such as the lesson of the 1930s, the veto protecting American freedom of action, or the wish to settle disputes without war.",
              "Stating that the United States joined the United Nations, with no reason it did so."),
     saq_part("c",
              "Explain ONE way the American approach to the postwar world in 1945 differed from its approach after World War I.",
              "After World War I the Senate rejected the League of Nations and the United States stayed out of the new world organization. In 1945 the Senate approved the United Nations Charter by a wide margin, and the United States became a founding member with a permanent seat on the Security Council.",
              "Explains a difference between 1919 and 1945, such as rejecting the League versus joining the United Nations, with a specific contrast.",
              "Naming one year alone, or describing the United Nations with no contrast to 1919.")],
    ["2.B", "3.B"], ["WOR", "PCE"], "continuity-change"))

# ============================================================ SAQ 0232 (slot 2, primary text)
write(saq(232, 2,
    {"kind": "text",
     "text": ("Paraphrase of the Potsdam Declaration, issued July 26, 1945, by the United "
              "States, Britain, and China: The declaration called on Japan to surrender "
              "without conditions. It warned that refusal would bring swift and total ruin "
              "upon Japan. It promised that the Japanese people would not be enslaved or "
              "wiped out as a nation, but it said the military leaders who had led Japan "
              "into war would have to give up power for good."),
     "source_note": "Paraphrase of the Potsdam Declaration, July 26, 1945 (United States, Britain, and China). The 1945 declaration is paraphrased, not quoted verbatim."},
    "original; stimulus is a paraphrase of the Potsdam Declaration, July 26, 1945",
    [saq_part("a",
              "Identify the demand the Potsdam Declaration made of Japan.",
              "The declaration demanded that Japan surrender unconditionally to the Allies. It offered no negotiated terms and warned that refusal would bring swift and total ruin.",
              "Names the demand: unconditional surrender.",
              "Naming a fact about the Potsdam Conference with no demand made of Japan."),
     saq_part("b",
              "Explain ONE reason the Allies issued the declaration before invading Japan.",
              "The Allies hoped a clear demand for surrender might end the war without an invasion, which American planners feared would cost hundreds of thousands of lives. A public declaration also let Japan's leaders see the terms before the atomic bombs were used in August.",
              "Explains a reason for issuing the declaration, such as avoiding a costly invasion or giving Japan a chance to surrender first.",
              "Stating that the declaration demanded surrender, with no reason it was issued first."),
     saq_part("c",
              "Explain ONE way the Potsdam Conference showed growing tension between the United States and the Soviet Union.",
              "At Potsdam the leaders disagreed over Germany's future, with the Soviets taking heavy reparations from their zone while the Western Allies wanted Germany rebuilt enough to feed itself. The change of leaders also mattered: Truman, who distrusted Stalin more than Roosevelt had, now spoke for the United States.",
              "Explains a sign of tension at Potsdam, such as disagreement over Germany or reparations, or the change from Roosevelt to Truman.",
              "Naming a Potsdam decision with no link to American-Soviet tension.")],
    ["2.B", "3.B"], ["WOR"], "causation",
    ["Paraphrase of the Potsdam Declaration, July 26, 1945"]))

# ============================================================ DBQ 0083
def dbq_doc(n, kind, date, title, source, text, sourcing):
    return {"n": n, "kind": kind, "date": date, "title": title,
            "source": source, "text": text, "sourcing": sourcing}

DBQ_RUBRIC = [
    {"points": 1, "skill": "6.A",
     "criterion": "Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which the wartime conferences of 1943-1945 laid the foundations for the Cold War, with a clear line of reasoning.",
     "notEarned": "Restating the prompt with no claim about the extent does not earn the point."},
    {"points": 1, "skill": "4.B",
     "criterion": "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as the wartime alliance against Germany and Japan, the failure of the League of Nations, or the Soviet Union carrying most of the fighting against Germany before 1944.",
     "notEarned": "A sentence of background with no link to the argument, or background from a later century, does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence from documents (first point): earns the point for describing specific and relevant evidence from at least three documents to support an argument.",
     "notEarned": "Naming documents without describing their content does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence from documents (second point): earns the point for using the content of at least six documents to support an argument.",
     "notEarned": "Using fewer than six documents, or describing them without tying them to the argument, does not earn the point."},
    {"points": 1, "skill": "6.B",
     "criterion": "Evidence beyond the documents: earns the point for describing a specific and relevant example beyond the documents, such as the Soviet installation of a Communist government in Poland, the division of Berlin, the atomic monopoly, or the Potsdam Declaration's demand for Japan's unconditional surrender.",
     "notEarned": "A vague reference to the Cold War with no specific example does not earn the point."},
    {"points": 1, "skill": "3.B",
     "criterion": "Sourcing: earns the point for explaining the relevance of a document's author, purpose, audience, or historical situation, such as a promise made by all three leaders that later failed, a protocol agreed after Germany's surrender, or a photograph that shows new faces but the same Soviet leader.",
     "notEarned": "Naming an author without explaining why the authorship matters does not earn the point."},
    {"points": 1, "skill": "6.C",
     "criterion": "Complexity: earns the point for showing a complex understanding, such as explaining that the conferences both built shared institutions and left the disputes that split the alliance, or weighing cooperation against conflict across the documents.",
     "notEarned": "A one-sided argument that treats the conferences as only cooperative or only divisive does not earn the point."},
]

write({
    "id": "apush-dbq-0083",
    "type": "dbq",
    "unit": 7,
    "topics": ["7.14"],
    "lesson": "apush-u7-l5",
    "status": "draft",
    "pool": "practice",
    "difficulty": 4,
    "skills": ["6.A", "6.B"],
    "themes": ["WOR", "PCE"],
    "reasoning": "causation",
    "grounding": {"books": BOOKS, "primary_sources": [
        "Paraphrase of the Atlantic Charter, August 1941",
        "Paraphrase of the Declaration on Liberated Europe, Yalta, February 1945",
        "Paraphrase of the Potsdam Protocol's decisions on Germany, August 1945",
        "Paraphrase of the United Nations Charter, signed June 26, 1945",
        "Description of the photograph of the Allied leaders at Potsdam, 1945",
    ]},
    "stimulus_set": None,
    "source": "original; documents drawn from paraphrases of 1941-1945 conference declarations and charters, a table of the occupation zones, and a description of a 1945 photograph",
    "prompt": "Evaluate the extent to which the wartime conferences of 1943-1945 laid the foundations for the Cold War.",
    "documents": [
        dbq_doc(1, "text", "1941", "The Atlantic Charter",
            "Paraphrase of the Atlantic Charter, the joint statement by President Roosevelt and Prime Minister Churchill, August 1941.",
            "Paraphrase: The two leaders said neither nation sought new territory, all peoples had the right to choose their own form of government, trade should be open, and all nations should be free from fear and want. They called for disarming aggressor nations and building a wider system of general security after the war.",
            "A joint statement of war aims issued before the United States entered the war. It states hopes, not agreements with the Soviet Union."),
        dbq_doc(2, "text", "1943", "The Tehran Conference",
            "Paraphrase of the agreements reached at Tehran, Iran, November-December 1943, as described in Barron's Chapter 9.",
            "Paraphrase: Roosevelt, Churchill, and Stalin agreed that the invasion of France would go forward in 1944, timed with a major Soviet offensive. Stalin promised that the Soviet Union would join the war against Japan once Germany was defeated. The leaders agreed in principle to form a new international organization to keep the peace.",
            "An account of a wartime meeting of the three leaders. It records military agreements, not a settlement of postwar Europe."),
        dbq_doc(3, "text", "1945", "The Declaration on Liberated Europe",
            "Paraphrase of the Declaration on Liberated Europe, agreed at Yalta, February 1945.",
            "Paraphrase: The three leaders declared that the peoples freed from German rule had the right to choose their own governments through free elections. The Allied governments promised to help those peoples form democratic governments and to hold free elections as soon as possible.",
            "A promise made by all three leaders, including Stalin. Students should weigh the promise against what followed in Eastern Europe."),
        dbq_doc(4, "table", "1945", "Germany's occupation zones",
            "Table of the four occupation zones agreed at Yalta and confirmed at Potsdam, 1945.",
            "| Zone | Occupying power |\n| Southern Germany | United States |\n| Northwestern Germany | Britain |\n| Southwestern Germany | France |\n| Eastern Germany | Soviet Union |\n\nBerlin, inside the Soviet zone, was divided into four sectors.",
            "A table of the agreed division. The zones were meant to be temporary, but they became the lines of the Cold War."),
        dbq_doc(5, "text", "1945", "The Potsdam decisions on Germany",
            "Paraphrase of the Potsdam Protocol's decisions on Germany, August 1945.",
            "Paraphrase: The leaders agreed to strip Germany of its military power, remove Nazis from public life, and rebuild German life on a democratic basis. Each occupying power would take reparations mainly from its own zone, and the Soviet Union would also receive part of the industrial equipment removed from the western zones.",
            "A protocol agreed by the three powers after Germany's surrender. Its reparations rule let each power treat its own zone as it chose."),
        dbq_doc(6, "text", "1945", "The United Nations Charter",
            "Paraphrase of the purposes set out in the United Nations Charter, signed at San Francisco, June 26, 1945.",
            "Paraphrase: The Charter said the United Nations would keep the peace, settle disputes without war, and encourage cooperation among nations. In the Security Council, five permanent members, the United States, the Soviet Union, Britain, France, and China, could each block a decision by veto.",
            "A founding document signed by 50 nations. It shows the Allies still building shared institutions even as they disagreed over Europe."),
        dbq_doc(7, "image", "1945", "The new leaders at Potsdam",
            "Description of the photograph of the Allied leaders at Potsdam, circa July 28 to August 1, 1945 (USA C-1860).",
            "Description: The photograph shows three men seated in wicker chairs outdoors: British Prime Minister Clement Attlee, President Harry S. Truman, and Soviet leader Joseph Stalin. Four advisers stand behind them. Two of the seated men differ from the leaders photographed at Yalta five months earlier.",
            "A photograph taken during the conference. It shows new faces, but the Soviet leader, Stalin, is the one face that did not change."),
    ],
    "rubric": DBQ_RUBRIC,
    "modelOutline": ("Thesis: the conferences laid the foundations for the Cold War to a large "
        "extent, because they settled how to win the war while leaving the shape of postwar "
        "Europe open, and the open questions were then settled by armies on the ground rather "
        "than by agreement.\n\n"
        "Group 1, cooperation: Documents 1, 2, and 6, the Atlantic Charter, Tehran, and the "
        "United Nations Charter, show the Allies building shared aims and institutions. "
        "Group 2, promises that failed: Documents 3 and 4, the Declaration on Liberated Europe "
        "and the occupation zones, promised free elections and temporary zones, but Soviet-backed "
        "governments took power and the zones hardened into borders. Group 3, new tensions: "
        "Documents 5 and 7, the Potsdam reparations rule and the photograph of new leaders, "
        "show the powers drifting apart once Germany was gone.\n\n"
        "Outside evidence: the Soviet installation of a Communist government in Poland, the "
        "division of Berlin, and the American atomic monopoly. Complexity: the same conferences "
        "that built the United Nations also drew the lines the Cold War followed, so cooperation "
        "and conflict came from the same meetings."),
    "totalPoints": 7,
})

print("wrote 28 MCQ + 2 SAQ + 1 DBQ for Topic 7.14")
