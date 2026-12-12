#!/usr/bin/env python3
"""Writer for APUSH Unit 7, Topic 7.13 'World War II: Military'.
Writes 35 draft questions: MCQ 2353-2382, SAQ 0229-0230, DBQ 0082, LEQ 0076.
Stimuli first (shared dicts, byte-identical within each set), then stems +
options with keys locked, then explanations.
Grounding: Barron's Premium 2027 Ch 9 (Topic 7.13), 5 Steps 2024 Ch 24,
Princeton Review 25e Ch 11 (content in 053_c011_sup.xhtml), plus the U7
lesson script. Book errors corrected, never repeated:
- Barron's dates Kristallnacht to 1937 (actual Nov 1938) -- not used.
- Barron's says Germany surrendered May 7 (signed May 7, effective May 8;
  V-E Day is May 8) -- May 8 used.
- Princeton says the Manhattan Project tested bombs at Bikini (the first
  test was Trinity, Alamogordo, NM, July 16, 1945; Bikini was postwar) --
  Alamogordo used.
- The Nagasaki photo in CATALOG.json (saq-set-26-q3) carries a wrong
  license note ('PD: pre-1930 / CC0'); it is a 1945 U.S. government
  photograph (Lt. Charles Levy), public domain as a federal work.
Survivor rewrite: 5s24-ch24-saq-01 -> apush-saq-0230 (see SAQ section).
"""
import json, os

QDIR = os.path.expanduser("~/workspace/apush/build/passmaster/questions")

BOOKS = [
    {"book": "barrons-2027", "chapter": "Chapter 9",
     "section": "Topic 7.13 World War II: Military"},
    {"book": "5steps-2024", "chapter": "Chapter 24",
     "section": "World War II (1933-1945)"},
    {"book": "princeton-25e", "chapter": "Chapter 11",
     "section": "New Deal and WWII (1934-1945)"},
]

# ---------------------------------------------------------------- stimuli
STIM = {}

STIM["pearl"] = {
    "kind": "table",
    "text": ("American losses in the Japanese attack on Pearl Harbor, December 7, 1941.\n\n"
             "| Americans killed | 2,403 |\n"
             "| Americans wounded | 1,178 |\n"
             "| Battleships sunk or damaged | 8 |\n"
             "| Aircraft destroyed | 188 |\n"
             "| Japanese aircraft lost | 29 |"),
    "source_note": ("Figures from the Department of Defense 50th Anniversary of World War II "
                    "Commemorative Committee summary of the attack, corroborated by the 5 Steps "
                    "day-item record (2,403 killed, 1,178 wounded). All eight battleships present "
                    "were damaged, four sunk; six returned to service during the war."),
}
STIM["europe-first"] = {
    "kind": "text",
    "text": ("Paraphrase: At their first wartime meetings, President Roosevelt and Prime Minister "
             "Churchill agreed that Germany would be defeated first, even though Japan had attacked "
             "the United States directly. Britain and the Soviet Union were already fighting Germany, "
             "and American planners judged that Germany, with its industry and armies in Europe, was "
             "the greater danger. American forces would still fight Japan in the Pacific, but the main "
             "weight of American effort would go to Europe first."),
    "source_note": ("Original secondary summary of the Europe-first decision reached at the Washington "
                    "(Arcadia) conference, December 1941-January 1942, and reaffirmed at Casablanca in "
                    "January 1943, as described in Barron's Chapter 9 and 5 Steps Chapter 24."),
}
STIM["north-africa"] = {
    "kind": "text",
    "text": ("Paraphrase: In November 1942, American troops under General Dwight D. Eisenhower landed "
             "in Morocco and Algeria, the first American offensive against Nazi-held territory. Moving "
             "east, they joined British forces driving west, and by May 1943 all of North Africa was in "
             "Allied hands. The Allies then landed in Sicily in June 1943 and in Italy that September. "
             "Churchill had called Italy the 'soft underbelly' of the Axis, but German troops fought for "
             "every mile, and Rome did not fall until June 1944."),
    "source_note": ("Original secondary summary drawn from Barron's Chapter 9 ('Fighting in North "
                    "Africa'; 'The Soft Underbelly of the Axis') and 5 Steps Chapter 24."),
}
STIM["midway"] = {
    "kind": "table",
    "text": ("Aircraft carriers lost at two Pacific naval battles in 1942.\n\n"
             "| Battle | Date | Japanese carriers lost | American carriers lost |\n"
             "| Coral Sea | May 1942 | 1 | 1 |\n"
             "| Midway | June 1942 | 4 | 1 |"),
    "source_note": ("Figures from 5 Steps Chapter 24 (Midway: Japan lost four aircraft carriers and over "
                    "200 planes; the United States lost one carrier) and Barron's Chapter 9 (Coral Sea: the "
                    "U.S. Navy stopped a Japanese fleet headed to New Guinea)."),
}
STIM["island-hop"] = {
    "kind": "text",
    "text": ("Paraphrase: By the end of 1943, American forces in the Pacific were using a strategy called "
             "'island hopping.' Instead of attacking every Japanese-held island, they seized only the islands "
             "that mattered most, such as airfields and positions that could block enemy ships. Islands they "
             "skipped were cut off by blockade, so the Japanese forces left on them, in the words of the "
             "time, 'withered on the vine.' Marines landed on Guadalcanal in August 1942, the first American "
             "offensive in the Pacific, and months of jungle fighting followed before the Japanese withdrew "
             "in February 1943."),
    "source_note": ("Original secondary summary drawn from Barron's Chapter 9 ('Island Hopping'; "
                    "Guadalcanal) and 5 Steps Chapter 24."),
}
STIM["dday"] = {
    "kind": "text",
    "text": ("Paraphrase: On June 6, 1944, Allied forces under General Dwight D. Eisenhower carried out the "
             "D-Day landings on the beaches of Normandy, France, the largest amphibious landing of its time. "
             "Casualties were heavy, but the landing succeeded, and by the end of July more than two million "
             "Allied troops were crowded into the beachhead. After a breakout in late July, Allied forces "
             "swept across France, and Paris was liberated in August 1944. At the same time, Soviet armies "
             "drove German forces back toward Germany from the east."),
    "source_note": ("Original secondary summary drawn from 5 Steps Chapter 24 (D-Day; Paris liberated in "
                    "August; over 2 million troops by end of July) and Barron's Chapter 9 ('D-Day and the "
                    "Allied Assault on Europe')."),
}
STIM["segregated"] = {
    "kind": "text",
    "text": ("Paraphrase: More than a million Black Americans served in the armed forces during World War II, "
             "most of them in segregated units. The best-known Black combat units were the Tuskegee Airmen, "
             "the first Black military pilots, who flew escort missions over Europe, and the 761st Tank "
             "Battalion. Japanese American soldiers of the 442nd Regimental Combat Team fought in Italy and "
             "France while many of their families were held in relocation camps at home. Navajo Marines in "
             "the Pacific sent radio messages in a code built on the Navajo language that Japanese "
             "code-breakers never broke. Black leaders called the fight the 'Double V': victory over fascism "
             "abroad and victory over racism at home."),
    "source_note": ("Original secondary summary drawn from Barron's Chapter 9 (Tuskegee Airmen; 761st Tank "
                    "Battalion; Double V; 1.2 million Black Americans served; desegregation in 1948) and "
                    "standard accounts of the 442nd Regimental Combat Team and the Navajo code talkers, "
                    "verified against public sources. The books do not name the 442nd or the code talkers; "
                    "both are named in the topic scope."),
}
STIM["nagasaki"] = {
    "kind": "image",
    "text": ("This photograph, taken from the air on August 9, 1945, shows the mushroom-shaped cloud rising "
             "over Nagasaki, Japan, after the second atomic bomb used in war was dropped that morning. A wide "
             "white cloud cap spreads at the top, a dark column of smoke rises beneath it, and smaller clouds "
             "drift below."),
    "source_note": ("Photograph of the Nagasaki atomic bombing, August 9, 1945, taken by Lieutenant Charles "
                    "Levy from a B-29 (U.S. government photograph, public domain). Viewed before use; listed "
                    "in the shared image pool as saq-set-26-q3. The catalog license note reads 'PD: pre-1930 / "
                    "CC0,' which is wrong for a 1945 photograph; the correct basis is that it is a U.S. "
                    "government work."),
}
STIM["bulge"] = {
    "kind": "text",
    "text": ("Paraphrase: In December 1944, German forces made one last desperate attack in the Ardennes "
             "region of Belgium, pushing a bulge into the Allied lines in what became known as the Battle of "
             "the Bulge. American counterattacks under General George S. Patton halted the advance, at a cost "
             "of more than 85,000 American troops killed, wounded, or captured. In the spring of 1945, Allied "
             "troops crossed the Rhine in March, and Soviet troops stormed Berlin in April. Hitler killed "
             "himself on April 30, and Germany surrendered on May 8, 1945, a day celebrated as V-E Day, "
             "Victory in Europe Day."),
    "source_note": ("Original secondary summary drawn from 5 Steps Chapter 24 (Battle of the Bulge; 85,000 "
                    "American casualties; Rhine March 1945; Hitler's suicide April 30; surrender May 8, V-E "
                    "Day) and Barron's Chapter 9."),
}
STIM["atlantic"] = {
    "kind": "text",
    "text": ("Paraphrase: For much of the war, German submarines, called U-boats, hunted Allied supply ships "
             "in the Atlantic Ocean, trying to starve Britain of food and war goods. New technology, "
             "including sonar, helped the Allies find and sink the submarines, and by 1943 the Allies were "
             "winning the Battle of the Atlantic. In the Pacific, American submarines did the same work in "
             "reverse: by late 1944 they were sinking large numbers of Japanese merchant ships and tankers, "
             "cutting Japan off from the oil and resources its war effort needed."),
    "source_note": ("Original secondary summary drawn from 5 Steps Chapter 24 (Battle of the Atlantic; sonar; "
                    "American submarines cutting Japan off from resources by late 1944)."),
}

NAGASAKI_FIG = {
    "source_url": "https://upload.wikimedia.org/wikipedia/commons/e/e0/Nagasakibomb.jpg",
    "license": "Public domain (U.S. government photograph)",
    "file": "u8/saq-set-26-q3.jpg",
    "caption": "The mushroom cloud over Nagasaki, August 9, 1945",
    "alt": ("Aerial photograph of a huge white mushroom-shaped cloud rising above smaller clouds, "
            "with a dark column of smoke beneath it"),
}

SETS = {
    "pearl": ("pearl-harbor-losses-1941", [2353, 2354, 2355]),
    "europe-first": ("europe-first-strategy-1942", [2356, 2357, 2358]),
    "north-africa": ("north-africa-italy-1943", [2359, 2360, 2361]),
    "midway": ("midway-carriers-1942", [2362, 2363, 2364]),
    "island-hop": ("island-hopping-pacific-1943", [2365, 2366, 2367]),
    "dday": ("d-day-normandy-1944", [2368, 2369, 2370, 2371]),
    "segregated": ("segregated-units-1944", [2372, 2373, 2374]),
    "nagasaki": ("atomic-bomb-nagasaki-1945", [2375, 2376, 2377]),
    "bulge": ("bulge-surrender-1945", [2378, 2379, 2380]),
    "atlantic": ("atlantic-submarines-1943", [2381, 2382]),
}
TEST_IDS = {2357, 2363, 2369, 2375, 2381}

# ---------------------------------------------------------------- helpers
def mcq(num, diff, key, stem, opts, misc, rats, general, stim_key, skills,
        themes, reasoning):
    set_name, _ = SETS[stim_key]
    q = {
        "id": f"apush-mcq-{num}",
        "type": "mcq",
        "unit": 7,
        "topics": ["7.13"],
        "lesson": "apush-u7-l5",
        "status": "draft",
        "pool": "test" if num in TEST_IDS else "practice",
        "difficulty": diff,
        "skills": skills,
        "themes": themes,
        "reasoning": reasoning,
        "grounding": {"books": BOOKS, "primary_sources": []},
        "stimulus": STIM[stim_key],
        "stimulus_set": set_name,
        "source": "original; stimulus drawn from book-grounded figures and paraphrases (see source_note)",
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
    if stim_key == "nagasaki":
        fig = dict(NAGASAKI_FIG)
        fig["id"] = f"fig-apush-mcq-{num}"
        q["figures"] = [fig]
    return q

def write(q):
    path = os.path.join(QDIR, q["id"] + ".json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(q, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    return path

# ============================================================ Set A: Pearl Harbor
write(mcq(2353, 2, "C",
    "The losses in the table came from the Japanese attack on Pearl Harbor on December 7, 1941. What did the attack lead most directly to?",
    ["Japan surrendered to the United States",
     "The United States joined the League of Nations",
     "The United States declared war on Japan",
     "Germany declared war on the Soviet Union"],
    {"A": "Japan did not surrender until 1945, after two atomic bombs and years of war.",
     "B": "The United States never joined the League of Nations; the Senate rejected membership in 1919.",
     "D": "Germany had already invaded the Soviet Union in June 1941; it declared war on the United States, not the Soviet Union."},
    {"A": "Japan fought on for nearly four more years; surrender came in 1945, not 1941.",
     "B": "The United States never joined the League; the Senate rejected the Treaty of Versailles in 1919.",
     "C": "Congress declared war on Japan on December 8, 1941, the day after the attack.",
     "D": "Germany invaded the Soviet Union in June 1941, months before Pearl Harbor."},
    ("1. The table shows a surprise attack that killed more than 2,400 Americans and crippled the Pacific Fleet.\n"
     "2. Before the attack, most Americans wanted to stay out of the war.\n"
     "3. Background from the books: the attack ended that debate overnight, and Congress declared war on Japan the next day.\n"
     "4. The other choices place later events in 1941 or describe things that never happened.\n"
     "Remember: a surprise attack on American forces usually ends debate about entering a war."),
    "pearl", ["2.B"], ["WOR"], "causation"))

write(mcq(2354, 3, "A",
    "The table shows heavy losses to battleships and aircraft, yet the attack failed to cripple the American war effort in the Pacific. Which of the following best explains why?",
    ["The aircraft carriers were at sea, and the fuel stores and repair yards survived",
     "Japan sank only old battleships, while the newest American ships were in the Atlantic",
     "The attack destroyed the submarine base, but submarines played no role in the Pacific war",
     "Japan captured the Hawaiian Islands, but the islands had no military value"],
    {"B": "The carriers, not the battleships, became the decisive ships of the Pacific war.",
     "C": "The submarine base was not destroyed, and American submarines later strangled Japan's supply lines.",
     "D": "Japan never captured Hawaii; the attack was a raid, and the islands stayed in American hands."},
    {"A": "The carriers were at sea, and the untouched fuel and repair yards let the fleet recover.",
     "B": "The age of the battleships mattered less than the survival of the carriers.",
     "C": "The submarine base survived, and submarines later cut Japan off from oil and supplies.",
     "D": "Japan never captured Hawaii; its planes struck and left, and the base stayed American."},
    ("1. The table counts battleships and planes, but it does not list aircraft carriers.\n"
     "2. Background from the books: the carriers were at sea on December 7, and the attack left the fuel stores and repair yards standing.\n"
     "3. Carriers became the decisive ships of the Pacific war, and the surviving yards repaired the damaged fleet.\n"
     "4. So the attack hurt the fleet badly without destroying its ability to fight back.\n"
     "Remember: when judging an attack, ask what it missed, not only what it hit."),
    "pearl", ["3.A"], ["WOR", "GEO"], "causation"))

write(mcq(2355, 3, "D",
    "Before December 1941, the United States had cut off oil shipments to Japan. What did Japan hope to gain by attacking Pearl Harbor?",
    ["Control of the Panama Canal and the Atlantic sea lanes",
     "A peace settlement that left China under Japanese rule",
     "A new alliance with Germany against the Soviet Union",
     "Freedom to seize Southeast Asian oil without American naval interference"],
    {"A": "Japan's target was the Pacific Fleet and Southeast Asia, not the Atlantic or the canal.",
     "B": "Japan sought to cripple the fleet so it could expand, not to negotiate over China.",
     "C": "Japan and Germany were already allies; the attack aimed at the Pacific, not the Soviet Union."},
    {"A": "The attack struck the Pacific Fleet in Hawaii, far from the canal and the Atlantic.",
     "B": "Japan wanted room to expand into Southeast Asia, not a settlement over China.",
     "C": "Japan and Germany were already allied under the Tripartite Pact of 1940.",
     "D": "With the Pacific Fleet crippled, Japan could seize the oil and resources of Southeast Asia."},
    ("1. Background from the books: Japan depended on imported oil, and the American embargo threatened its war in China.\n"
     "2. Japan needed the oil and rubber of Southeast Asia to keep fighting.\n"
     "3. A crippled Pacific Fleet could not stop Japan from taking those resources.\n"
     "4. So the attack was a gamble to win freedom of action in Southeast Asia.\n"
     "Remember: states go to war for resources they need, so follow the oil to find the motive."),
    "pearl", ["2.B"], ["WOR", "WXT"], "causation"))

# ============================================================ Set B: Europe-first
write(mcq(2356, 2, "B",
    "According to the passage, why did the Allies agree to defeat Germany first?",
    ["Japan had already surrendered by the time the decision was made",
     "Germany was judged the greater danger to Britain and the Soviet Union",
     "The United States had no navy left in the Pacific",
     "Britain refused to fight Japan under any terms"],
    {"A": "Japan fought on until 1945; it had just attacked Pearl Harbor.",
     "C": "The United States still had carriers and submarines in the Pacific.",
     "D": "Britain fought Japan in Asia throughout the war."},
    {"A": "Japan had just attacked Pearl Harbor and fought on until 1945.",
     "B": "The passage calls Germany the greater danger, with Britain and the Soviet Union already fighting it.",
     "C": "The passage says American forces would still fight Japan in the Pacific.",
     "D": "Britain fought Japan in Burma and the Pacific throughout the war."},
    ("1. The passage says Roosevelt and Churchill agreed to defeat Germany first.\n"
     "2. It gives the reason: Germany was judged the greater danger to Britain and the Soviet Union.\n"
     "3. Background from the books: Germany's armies and industry in Europe threatened both allies directly.\n"
     "4. Japan had attacked the United States, but the planners still ranked Germany first.\n"
     "Remember: strategy ranks dangers, so look for which enemy the planners feared most."),
    "europe-first", ["2.A"], ["WOR"], "causation"))

write(mcq(2357, 4, "A",
    "The passage says the main weight of American effort would go to Europe first. Which of the following best shows that the strategy was harder to carry out in practice than on paper?",
    ["More American troops went to the Pacific than to Europe in the first year",
     "The Soviet Union refused to fight Germany until Japan was defeated first",
     "Britain demanded that all American troops land in France during 1942",
     "The United States sent no troops to Europe at any point in the war"],
    {"B": "The Soviet Union had been fighting Germany since June 1941 and wanted a second front.",
     "C": "Churchill opposed an early invasion of France, fearing a repeat of the trenches.",
     "D": "American troops landed in North Africa in 1942 and in France in 1944."},
    {"A": "The books note that more troops went to the Pacific in the first year, despite the Europe-first plan.",
     "B": "The Soviet Union had fought Germany since 1941 and begged for a second front.",
     "C": "Churchill opposed landing in France in 1942, fearing another trench war.",
     "D": "American troops fought in North Africa in 1942 and landed in France in 1944."},
    ("1. The passage states the Europe-first plan: Germany first, Japan second.\n"
     "2. Background from the books: through the first year, the United States actually sent more troops to the Pacific than to Europe.\n"
     "3. Japan had attacked the United States directly, so the Pacific demanded troops at once.\n"
     "4. The plan guided priorities, but events on the ground pulled troops the other way.\n"
     "Remember: a strategy states a priority, and events can still pull resources the other way."),
    "europe-first", ["3.B"], ["WOR"], "continuity-change"))

write(mcq(2358, 4, "C",
    "Which of the following best explains why Stalin pressed the Allies to open a second front in Western Europe?",
    ["Stalin wanted American troops to occupy Berlin before the war ended",
     "The Soviet Union had signed a treaty with Japan and feared attack from the east",
     "Soviet forces were carrying most of the fighting against Germany and suffering enormous losses",
     "Stalin wanted to keep the United States out of Europe entirely"],
    {"A": "Berlin fell to Soviet troops in 1945; Stalin's demand was about relieving his armies.",
     "B": "The Soviet Union had a neutrality pact with Japan, but its demand was about the German front.",
     "D": "Stalin begged for an Allied landing in France; he wanted the United States in Europe."},
    {"A": "Stalin's demand was about relieving his armies, not about who would take Berlin.",
     "B": "The pact with Japan mattered, but the demand came from the German front.",
     "C": "Soviet troops did most of the fighting against Germany and paid a terrible price.",
     "D": "Stalin wanted the Allies in France; he pressed for the second front for years."},
    ("1. Background from the books: before June 1944, most of the fighting against Germany was done by the Soviet Union.\n"
     "2. Soviet losses ran into the millions, and Stalin wanted the Allies to share the burden.\n"
     "3. A landing in France would force Germany to split its armies between east and west.\n"
     "4. So the second front was a demand for relief, not a diplomatic courtesy.\n"
     "Remember: when an ally begs for a new front, ask what burden it is already carrying."),
    "europe-first", ["2.B"], ["WOR"], "causation"))

# ============================================================ Set C: North Africa / Italy
write(mcq(2359, 2, "D",
    "The passage describes the first American offensive against Nazi-held territory. Where did that offensive take place?",
    ["On the beaches of Normandy in France",
     "In the Philippine Islands in the Pacific",
     "On the beaches of southern England",
     "In North Africa, in Morocco and Algeria"],
    {"A": "Normandy came in June 1944, a year and a half later.",
     "B": "The Philippines were fought over in the Pacific, not in this offensive.",
     "C": "Southern England was a base for the Allies, not a battlefield."},
    {"A": "Normandy came in June 1944, well after the North Africa landings.",
     "B": "The Philippines belonged to the Pacific war, not this offensive.",
     "C": "Southern England held Allied bases; the fighting was across the Channel.",
     "D": "The passage names Morocco and Algeria as the landing places in November 1942."},
    ("1. The passage names the landing places: Morocco and Algeria, in November 1942.\n"
     "2. It calls this the first American offensive against Nazi-held territory.\n"
     "3. Background from the books: the troops then moved east while British forces drove west.\n"
     "4. By May 1943, all of North Africa was in Allied hands.\n"
     "Remember: firsts matter on the exam, so pin the first offensive to its place and date."),
    "north-africa", ["1.A"], ["WOR", "GEO"], "causation"))

write(mcq(2360, 3, "B",
    "What does the passage suggest about Churchill's description of Italy as the 'soft underbelly' of the Axis?",
    ["It was accurate, because German troops withdrew from Italy without a fight",
     "It was misleading, because German troops resisted the Allied advance up the peninsula",
     "It was accurate, because Italy left the Axis before the Allies landed",
     "It was misleading, because the Allies never landed in Italy at all"],
    {"A": "German troops fought for every mile, and Rome did not fall until June 1944.",
     "C": "Italy left the Axis only after the Allies landed in Sicily and Italy.",
     "D": "The Allies landed in Italy in September 1943, as the passage says."},
    {"A": "German troops fought hard in Italy, and Rome fell only in June 1944.",
     "B": "The passage says German troops fought for every mile up the peninsula.",
     "C": "Italy left the Axis after the landings, not before them.",
     "D": "The Allies landed in Italy in September 1943, as the passage states."},
    ("1. The passage quotes Churchill calling Italy the 'soft underbelly' of the Axis.\n"
     "2. It then reports the opposite: German troops fought for every mile.\n"
     "3. Background from the books: the Allies took Rome in June 1944 but kept fighting in northern Italy until 1945.\n"
     "4. So the label promised an easy campaign and delivered a hard one.\n"
     "Remember: a colorful label is a claim, so test it against what actually happened next."),
    "north-africa", ["3.A"], ["WOR"], "continuity-change"))

write(mcq(2361, 4, "A",
    "Why did Roosevelt and Churchill choose North Africa and Italy before attempting an invasion of France?",
    ["They wanted to fight Germany somewhere without invading France before the Allies were ready",
     "Stalin demanded that the Allies invade North Africa instead of France",
     "German troops had already withdrawn from France by the year 1942",
     "The United States had no troops available for an invasion of France in 1942"],
    {"B": "Stalin wanted a second front in France; North Africa was the Allies' choice, not his.",
     "C": "German troops held France until the Normandy landings in 1944.",
     "D": "American troops were available; they landed in North Africa in November 1942."},
    {"A": "The Allies opened a front in North Africa while building up for France.",
     "B": "Stalin pressed for a landing in France, not for North Africa.",
     "C": "German troops held France until D-Day in June 1944.",
     "D": "American troops were available; they landed in North Africa in November 1942."},
    ("1. Background from the books: Churchill opposed invading France at once, fearing a repeat of the trench warfare of World War I.\n"
     "2. Roosevelt and Churchill agreed instead to open a front in North Africa, then Italy.\n"
     "3. Those campaigns gave the Allies experience and tied down German troops.\n"
     "4. The invasion of France waited until June 1944, when the Allies were ready.\n"
     "Remember: when an invasion is delayed, look for the safer front the Allies chose instead."),
    "north-africa", ["2.B"], ["WOR"], "causation"))

# ============================================================ Set D: Midway
write(mcq(2362, 2, "C",
    "The table shows a sharp change between the two battles. What did the Battle of Midway mark for the war in the Pacific?",
    ["The last battle fought by aircraft carriers",
     "The Japanese capture of the Hawaiian Islands",
     "The turning point, after which Japan fought on the defensive",
     "The first time American and Japanese ships fired on each other"],
    {"A": "Carriers fought many more battles after Midway, including Leyte Gulf.",
     "B": "Japan never captured Hawaii; Midway itself is a small island northwest of Hawaii.",
     "D": "The Coral Sea battle, fought a month earlier, came first."},
    {"A": "Carriers kept fighting after Midway, notably at Leyte Gulf in 1944.",
     "B": "Japan never captured Hawaii; Midway is a small atoll northwest of it.",
     "C": "After losing four carriers, Japan fought on the defensive for the rest of the war.",
     "D": "The Coral Sea battle came a month before Midway."},
    ("1. The table shows Japan losing one carrier at Coral Sea and four at Midway.\n"
     "2. Background from the books: the United States lost one carrier at Midway, and Japan could not replace its losses.\n"
     "3. From Midway on, Japan fought on the defensive while American shipbuilding surged.\n"
     "4. That shift is why historians call Midway the turning point of the Pacific war.\n"
     "Remember: a turning point shows in the numbers, so compare the losses on each side."),
    "midway", ["1.A"], ["WOR"], "continuity-change"))

write(mcq(2363, 4, "B",
    "The table shows Japan lost four carriers at Midway while the United States lost one. Why did that loss matter more to Japan than the American loss mattered to the United States?",
    ["Japan had no other warships left anywhere in the Pacific after Midway",
     "Japan could not replace its carriers and pilots, while American factories built new ships",
     "The United States had already decided to surrender the Philippine Islands",
     "Japan's carriers were its only weapons, and the United States fought only with submarines"],
    {"A": "Japan still had a large navy after Midway; it lost the initiative, not every ship.",
     "C": "The Philippines had already fallen in May 1942; the issue was replacing ships.",
     "D": "Both sides used many kinds of ships, and Japan kept fighting for three more years."},
    {"A": "Japan kept a large navy after Midway; it lost the initiative, not every ship.",
     "B": "Japan could not replace its carriers and pilots, while American factories built new ships.",
     "C": "The Philippines had fallen in May 1942; the question is about replacing losses.",
     "D": "Both sides fought with many kinds of ships for three more years."},
    ("1. The table shows a four-to-one carrier loss against Japan.\n"
     "2. Background from the books: Japan could not replace its heavy losses, including trained pilots.\n"
     "3. American industry, the 'arsenal of democracy,' built new ships faster than Japan could sink them.\n"
     "4. So the same battle cost Japan its initiative and cost the United States a ship it could replace.\n"
     "Remember: in a long war, the side that can replace its losses wins the war of attrition."),
    "midway", ["2.B"], ["WOR", "WXT"], "causation"))

write(mcq(2364, 3, "D",
    "The Battle of the Coral Sea, fought in May 1942, was unusual for a naval battle. What made it different?",
    ["It was fought entirely by submarines",
     "No American ships took part in the fighting",
     "It was the first battle in which Japan ever lost a warship at sea",
     "The opposing ships never saw each other; the fighting was done by carrier aircraft"],
    {"A": "The battle was fought by carrier aircraft, not by submarines.",
     "B": "American carriers took part; the Lexington was lost in the battle.",
     "C": "Japan had lost ships before Coral Sea, including in earlier Pacific fighting."},
    {"A": "Carrier aircraft did the fighting, not submarines.",
     "B": "American carriers fought there, and the Lexington was lost.",
     "C": "Japan had lost ships in earlier fighting; Coral Sea was new for another reason.",
     "D": "The ships never saw each other; carrier aircraft did all the fighting."},
    ("1. Background from the books: Coral Sea was the first major naval battle in which the ships never saw each other.\n"
     "2. All the fighting was carried out by aircraft flying from carriers.\n"
     "3. The battle stopped a Japanese fleet headed for New Guinea.\n"
     "4. It set the pattern for Midway a month later, where carriers again decided the battle.\n"
     "Remember: a first in warfare often names a new technology, so look for what the ships did not do."),
    "midway", ["1.B"], ["WOR"], "comparison"))

# ============================================================ Set E: Island hopping
write(mcq(2365, 3, "A",
    "According to the passage, what was the main idea of island hopping?",
    ["Seize only the most useful islands and blockade the rest",
     "Attack every Japanese-held island in order, starting with the closest",
     "Avoid the Pacific islands and invade Japan directly by sea",
     "Let Japan keep its islands while American ships sailed around them"],
    {"B": "Island hopping skipped islands on purpose; it did not attack them in order.",
     "C": "The strategy worked through the islands, not by sailing past them all.",
     "D": "Skipped islands were blockaded, not simply left alone."},
    {"A": "The passage says to seize the islands that mattered most and blockade the rest.",
     "B": "Island hopping skipped fortified islands on purpose.",
     "C": "The strategy advanced through key islands toward Japan.",
     "D": "Skipped islands were cut off by blockade, not ignored."},
    ("1. The passage defines island hopping: seize the islands that matter most and skip the rest.\n"
     "2. Skipped islands were cut off by blockade, so their garrisons 'withered on the vine.'\n"
     "3. Background from the books: the useful islands served as airfields or positions to block enemy ships.\n"
     "4. The strategy saved lives and time by avoiding the most heavily fortified islands.\n"
     "Remember: a strategy that skips targets is choosing where not to fight, so name what it skips."),
    "island-hop", ["2.A"], ["WOR", "GEO"], "causation"))

write(mcq(2366, 4, "C",
    "The passage describes Guadalcanal as the first American offensive in the Pacific. What did the months of fighting there show about the Pacific war?",
    ["Japanese forces surrendered quickly whenever American troops landed",
     "American forces could take any island without a fight",
     "Japanese troops fought fiercely for each island, making the advance slow and costly",
     "The United States had decided to abandon the Pacific and fight only in Europe"],
    {"A": "Japanese troops fought to the last man on island after island.",
     "B": "Guadalcanal took months of jungle fighting before Japan withdrew.",
     "D": "The United States fought in both theaters; Guadalcanal was an offensive, not a retreat."},
    {"A": "Japanese troops fought fiercely, often to the last man.",
     "B": "Guadalcanal took months of jungle fighting.",
     "C": "Months of fighting showed each island would be slow and costly to take.",
     "D": "Guadalcanal was an American offensive in the Pacific, not an abandonment."},
    ("1. The passage says months of jungle fighting followed the Guadalcanal landing.\n"
     "2. Background from the books: the Japanese fought fanatically, often to the last man.\n"
     "3. The campaign set the pattern for the Pacific war: slow, costly advances against determined defenders.\n"
     "4. So Guadalcanal warned American planners that the road to Japan would be long.\n"
     "Remember: the first battle of a campaign sets the pattern, so read what it cost."),
    "island-hop", ["3.B"], ["WOR"], "continuity-change"))

write(mcq(2367, 4, "B",
    "Why did American planners prefer to blockade the islands they skipped rather than attack them?",
    ["The skipped islands had no Japanese soldiers stationed on them at all",
     "Attacking fortified islands cost lives and time, while blockade starved the garrisons",
     "American ships could not reach the skipped islands in the Pacific",
     "The Japanese had already agreed to surrender those islands to the Allies"],
    {"A": "Skipped islands held Japanese garrisons; blockade cut off their supplies.",
     "C": "American ships reached the islands to blockade them; they chose not to land.",
     "D": "Japan never agreed to surrender those islands; they were starved out."},
    {"A": "Skipped islands held Japanese garrisons, cut off from supplies.",
     "B": "Blockade starved the garrisons without the cost of an assault.",
     "C": "American ships reached the islands to blockade them.",
     "D": "Japan never agreed to surrender those islands."},
    ("1. The passage says island hopping skipped the most heavily fortified islands.\n"
     "2. Attacking a fortified island meant heavy losses for the attackers.\n"
     "3. Background from the books: blockade cut off supply ships, so the bypassed garrisons 'withered on the vine.'\n"
     "4. Skipping the island achieved the same result as taking it, at far lower cost.\n"
     "Remember: a siege can beat an assault, so ask whether a target must be taken or only neutralized."),
    "island-hop", ["2.B"], ["WOR", "GEO"], "causation"))

# ============================================================ Set F: D-Day
write(mcq(2368, 3, "D",
    "What did the D-Day landings open that Stalin had long demanded?",
    ["A supply route to Japan through the Arctic",
     "A new front in North Africa",
     "An invasion of Italy from the sea",
     "A second front against Germany in Western Europe"],
    {"A": "Supplies to the Soviet Union came by other routes; D-Day opened a front in France.",
     "B": "The North African front had opened in 1942, two years earlier.",
     "C": "The Allies had already landed in Italy in 1943."},
    {"A": "D-Day opened a front in France, not a supply route to Japan.",
     "B": "The North African front opened in 1942, two years before D-Day.",
     "C": "The Allies landed in Italy in 1943, a year before D-Day.",
     "D": "The landings opened the second front in Western Europe that Stalin had demanded."},
    ("1. The passage describes the D-Day landings in Normandy in June 1944.\n"
     "2. Background from the books: Stalin had pressed the Allies for years to open a second front in Western Europe.\n"
     "3. Soviet troops had carried most of the fighting against Germany until then.\n"
     "4. The landings forced Germany to fight in the west while Soviet armies pressed from the east.\n"
     "Remember: a second front splits the enemy, so ask who was already carrying the war."),
    "dday", ["2.A"], ["WOR"], "causation"))

write(mcq(2369, 4, "A",
    "The passage says more than two million Allied troops were in the beachhead by the end of July 1944. Which of the following best explains why Germany could not push them back into the sea?",
    ["Germany fought two fronts at once, with Soviet armies pressing from the east",
     "Germany had already surrendered before the landings had even begun",
     "German troops had all been sent away to fight in the Pacific Ocean",
     "The Allies had destroyed every single German ship before D-Day"],
    {"B": "Germany fought on until May 1945, nearly a year after D-Day.",
     "C": "German troops fought in Europe, not in the Pacific.",
     "D": "German ships still fought; the landings succeeded on land, not by destroying every ship."},
    {"A": "Germany had to split its armies between France and the Soviet front.",
     "B": "Germany fought on until May 1945, nearly a year after D-Day.",
     "C": "German troops fought in Europe, not in the Pacific.",
     "D": "The landings won on land; German ships were not all destroyed."},
    ("1. The passage says more than two million Allied troops were ashore by the end of July.\n"
     "2. Background from the books: at the same time, Soviet offensives drove German armies back toward Germany.\n"
     "3. Germany could not mass enough troops in France while fighting in the east.\n"
     "4. So the beachhead held, and the breakout in late July swept across France.\n"
     "Remember: a two-front war divides the defender, so count the fronts before judging one battle."),
    "dday", ["2.B"], ["WOR"], "causation"))

write(mcq(2370, 3, "C",
    "Why was the liberation of Paris in August 1944 important beyond the city itself?",
    ["Paris was the capital city of Germany itself",
     "Paris held the only port that the Allies could use",
     "It showed German control of France collapsing after the Normandy breakout",
     "It ended the war in Europe during that same month"],
    {"A": "Paris was the capital of France; Berlin was the capital of Germany.",
     "B": "The Allies used ports in Normandy and elsewhere; Paris is not a port.",
     "D": "The war in Europe lasted until May 1945, nine months later."},
    {"A": "Paris was the capital of France; Berlin was Germany's capital.",
     "B": "The Allies used Normandy ports; Paris is inland, not a port.",
     "C": "Paris fell weeks after the breakout, showing German control of France collapsing.",
     "D": "The war in Europe lasted until May 1945."},
    ("1. The passage says Paris was liberated in August 1944, weeks after the breakout.\n"
     "2. A capital falls when the army defending it can no longer hold the country.\n"
     "3. Background from the books: Allied forces then swept across France toward Germany.\n"
     "4. So Paris marked the collapse of German rule in France, not just the loss of one city.\n"
     "Remember: a capital's fall signals the collapse of control, so read it as a turning point."),
    "dday", ["3.B"], ["WOR"], "causation"))

write(mcq(2371, 4, "B",
    "The D-Day landings came in June 1944, more than two years after the United States entered the war. Which of the following best explains the delay?",
    ["The Allies waited until Germany had withdrawn all of its troops from France",
     "The Allies needed time to build up, and Britain feared a rushed invasion would fail",
     "The Soviet Union refused to allow the Western Allies to invade France at all",
     "Eisenhower was not appointed to command the invasion until after Paris was liberated"],
    {"A": "German troops held France until D-Day; the Allies landed against them.",
     "C": "Stalin begged for an invasion of France; he never refused one.",
     "D": "Eisenhower commanded the landings in June 1944, two months before Paris fell."},
    {"A": "German troops held France until D-Day; the Allies landed against them.",
     "B": "The Allies built up troops and supplies, and Britain feared a rushed invasion.",
     "C": "Stalin begged for an invasion of France for years.",
     "D": "Eisenhower commanded the landings in June 1944, before Paris fell."},
    ("1. Background from the books: Churchill opposed invading France at once, fearing a repeat of the trench warfare of World War I.\n"
     "2. The Allies first fought in North Africa and Italy while building up troops and supplies in Britain.\n"
     "3. Only in June 1944, with a huge force ready, did they attempt the Normandy landings.\n"
     "4. The delay was preparation, not hesitation: a failed landing would have been a disaster.\n"
     "Remember: a delayed invasion usually means a build-up, so look for what was being gathered."),
    "dday", ["2.C"], ["WOR"], "causation"))

# ============================================================ Set G: Segregated units
write(mcq(2372, 2, "D",
    "According to the passage, who were the Tuskegee Airmen?",
    ["Japanese American soldiers who fought in Italy and France",
     "Navajo Marines who sent coded radio messages in the Pacific",
     "White bomber pilots who flew bombing missions over Japan",
     "The first Black military pilots, who flew escort missions over Europe"],
    {"A": "That describes the 442nd Regimental Combat Team, not the Tuskegee Airmen.",
     "B": "That describes the Navajo code talkers, not the Tuskegee Airmen.",
     "C": "The Tuskegee Airmen were Black fighter pilots who escorted bombers over Europe."},
    {"A": "The 442nd was Japanese American and fought in Italy and France.",
     "B": "The Navajo code talkers sent coded messages in the Pacific.",
     "C": "The Tuskegee Airmen were Black pilots, not white bomber pilots.",
     "D": "The passage calls them the first Black military pilots, flying escort over Europe."},
    ("1. The passage names the Tuskegee Airmen as the first Black military pilots.\n"
     "2. It says they flew escort missions over Europe.\n"
     "3. Background from the books: they served in segregated units, like most Black troops in the war.\n"
     "4. Their record helped make the case for desegregating the armed forces in 1948.\n"
     "Remember: a unit's name often tells its story, so match each unit to its own description."),
    "segregated", ["1.A"], ["WOR", "SOC"], "comparison"))

write(mcq(2373, 3, "A",
    "What did the 'Double V' campaign mean to the Black leaders who promoted it?",
    ["Victory over fascism abroad and victory over racism at home",
     "Victory in Europe and victory in the Pacific theaters",
     "Victory for the Allies and victory for the Axis",
     "Victory over Germany and victory over Japan abroad"],
    {"B": "That names the two theaters of war, not the two victories of Double V.",
     "C": "The Allies and the Axis were enemies; no campaign sought victory for both.",
     "D": "Those are the two enemy nations, not the two victories."},
    {"A": "The passage defines Double V as victory over fascism abroad and racism at home.",
     "B": "The two theaters were Europe and the Pacific, not the two victories.",
     "C": "No campaign sought victory for both the Allies and the Axis.",
     "D": "Germany and Japan were the enemies abroad; the second victory was at home."},
    ("1. The passage quotes Black leaders calling the fight the 'Double V.'\n"
     "2. The first V was victory over fascism abroad.\n"
     "3. The second V was victory over racism at home, where Black Americans still faced segregation.\n"
     "4. Background from the books: many hoped wartime service would raise their standing at home.\n"
     "Remember: a slogan with two parts names two goals, so read both halves."),
    "segregated", ["2.A"], ["WOR", "SOC"], "causation"))

write(mcq(2374, 4, "C",
    "The passage describes the 442nd Regimental Combat Team fighting in Europe while their families were held in camps. What does that contrast best illustrate about the war?",
    ["Japanese American soldiers were not allowed to fight at all",
     "The camps were built to train soldiers for combat",
     "Soldiers from a group the government distrusted still served with distinction",
     "The government released all internees as soon as the 442nd was formed"],
    {"A": "The 442nd fought in Italy and France; Japanese Americans did serve.",
     "B": "The camps held families, including children, not soldiers in training.",
     "D": "Most internees stayed in the camps until the war was nearly over."},
    {"A": "The 442nd fought in Italy and France, so Japanese Americans did serve.",
     "B": "The camps held civilian families, not soldiers in training.",
     "C": "The 442nd served with distinction while their families were held in camps.",
     "D": "Most internees stayed in the camps until late in the war."},
    ("1. The passage says the 442nd fought in Italy and France.\n"
     "2. It also says many of their families were held in relocation camps at home.\n"
     "3. Background: the government had removed Japanese Americans from the West Coast as suspected enemies.\n"
     "4. Yet the soldiers of the 442nd became one of the most decorated units of the war.\n"
     "Remember: a contrast between treatment and service shows what service had to overcome."),
    "segregated", ["3.B"], ["WOR", "SOC", "PCE"], "comparison"))

# ============================================================ Set H: Nagasaki photo
write(mcq(2375, 4, "B",
    "Which of the following best describes the debate over President Truman's decision to use the atomic bombs?",
    ["The decision was never questioned by anyone at all",
     "Supporters cite lives an invasion would cost; critics cite civilian deaths",
     "Truman dropped the bombs to force Germany to surrender",
     "The bombs were dropped only after Japan had already surrendered"],
    {"A": "Critics have questioned the decision since the war, and supporters still defend it.",
     "C": "Germany had surrendered in May 1945, three months before the bombs.",
     "D": "Japan surrendered after the bombs, not before them."},
    {"A": "The decision has been debated ever since the war.",
     "B": "Supporters cite the lives an invasion would have cost; critics cite the civilian deaths.",
     "C": "Germany surrendered in May 1945, before the bombs were dropped.",
     "D": "Japan surrendered after the bombs, in September 1945."},
    ("1. The photograph shows the cloud over Nagasaki, the second bomb, dropped August 9, 1945.\n"
     "2. Background from the books: Truman and his planners feared an invasion of Japan would cost hundreds of thousands of American lives.\n"
     "3. Critics answer that Japan was already beaten and that the bombs killed civilians.\n"
     "4. Both sides agree the bombs ended the war quickly; they disagree about whether the cost was justified.\n"
     "Remember: a debate with two live sides needs both arguments stated fairly before you judge."),
    "nagasaki", ["4.A"], ["WOR", "PCE"], "causation"))

write(mcq(2376, 3, "D",
    "The photograph was taken on August 9, 1945. What happened less than a month later?",
    ["The United States entered the war",
     "Germany surrendered in Europe",
     "Japan attacked Pearl Harbor",
     "Japan formally surrendered, ending World War II"],
    {"A": "The United States entered the war in December 1941, nearly four years earlier.",
     "B": "Germany surrendered in May 1945, three months earlier.",
     "C": "Japan attacked Pearl Harbor in December 1941."},
    {"A": "The United States entered the war in December 1941.",
     "B": "Germany surrendered in May 1945, three months earlier.",
     "C": "Japan attacked Pearl Harbor in December 1941.",
     "D": "Japan signed the formal surrender on September 2, 1945."},
    ("1. The photograph dates from August 9, 1945, the day of the Nagasaki bombing.\n"
     "2. Background from the books: Japan then agreed to surrender, and the formal surrender came on September 2.\n"
     "3. That is less than a month after the photograph was taken.\n"
     "4. The other choices all happened years or months earlier.\n"
     "Remember: a date in the stimulus sets a clock, so measure the other choices against it."),
    "nagasaki", ["1.A"], ["WOR"], "continuity-change"))

write(mcq(2377, 4, "A",
    "Why did American planners consider invading Japan's home islands so costly that a new weapon seemed worth using?",
    ["Iwo Jima and Okinawa showed Japan would defend its home islands fiercely",
     "Japan had already sunk every American ship in the whole Pacific Ocean",
     "American troops refused to fight in the Pacific at all anymore",
     "The Soviet Union had promised to defend Japan against invasion"],
    {"B": "American ships were still fighting in 1945; Japan had not sunk the fleet.",
     "C": "American troops fought across the Pacific, including at Iwo Jima and Okinawa.",
     "D": "The Soviet Union declared war on Japan in August 1945; it never promised to defend Japan."},
    {"A": "Iwo Jima and Okinawa showed Japan would defend its home islands fiercely.",
     "B": "American ships were still fighting in 1945; Japan had not sunk the fleet.",
     "C": "American troops fought at Iwo Jima and Okinawa in 1945.",
     "D": "The Soviet Union declared war on Japan in August 1945."},
    ("1. Background from the books: Iwo Jima cost about 7,000 American lives and Okinawa about 12,000.\n"
     "2. Both were small islands, far from Japan itself.\n"
     "3. Planners read those losses as a warning: an invasion of the home islands would cost far more.\n"
     "4. That fear is the core of the case Truman's supporters still make for using the bombs.\n"
     "Remember: planners judge the next battle by the last one, so compare the costs."),
    "nagasaki", ["2.B"], ["WOR"], "causation"))

# ============================================================ Set I: Bulge / surrender
write(mcq(2378, 2, "C",
    "The passage describes a German attack in December 1944 that pushed a bulge into Allied lines. What was that battle called?",
    ["The Battle of Midway",
     "The Battle of the Coral Sea",
     "The Battle of the Bulge",
     "The Battle of Leyte Gulf"],
    {"A": "Midway was a naval battle in the Pacific in June 1942.",
     "B": "The Coral Sea was a naval battle in the Pacific in May 1942.",
     "D": "Leyte Gulf was a naval battle in the Philippines in October 1944."},
    {"A": "Midway was a Pacific naval battle in June 1942.",
     "B": "The Coral Sea was a Pacific naval battle in May 1942.",
     "C": "The passage names the December 1944 attack in Belgium the Battle of the Bulge.",
     "D": "Leyte Gulf was a Pacific naval battle in October 1944."},
    ("1. The passage places the attack in Belgium in December 1944.\n"
     "2. It says German forces pushed a bulge into the Allied lines.\n"
     "3. That shape gave the battle its name: the Battle of the Bulge.\n"
     "4. The other choices are all Pacific naval battles, fought at sea.\n"
     "Remember: a battle's nickname often describes its shape, so match the name to the picture."),
    "bulge", ["1.A"], ["WOR"], "causation"))

write(mcq(2379, 3, "B",
    "Why did the Battle of the Bulge fail to change the outcome of the war in Europe?",
    ["German troops never actually attacked the Allied lines",
     "American counterattacks stopped the advance, and the Allies kept advancing",
     "The Soviet Union surrendered to Germany during that winter",
     "The Allies withdrew from Europe entirely after the battle"],
    {"A": "German troops did attack, in December 1944, and pushed a bulge into the lines.",
     "C": "The Soviet Union was advancing on Berlin, not surrendering.",
     "D": "The Allies crossed the Rhine in March 1945, months after the battle."},
    {"A": "German troops did attack in December 1944.",
     "B": "American counterattacks stopped the advance, and the Allies kept advancing.",
     "C": "The Soviet Union was advancing on Berlin, not surrendering.",
     "D": "The Allies crossed the Rhine in March 1945."},
    ("1. The passage calls the attack Germany's last desperate attempt to stop the Allied advance.\n"
     "2. American counterattacks under Patton halted the Germans, at heavy cost.\n"
     "3. Background from the books: by spring, Allied troops had crossed the Rhine and Soviet troops were in Berlin.\n"
     "4. A last attack that fails does not reverse a war already being lost.\n"
     "Remember: a last gamble that fails confirms the outcome, so ask what happened next."),
    "bulge", ["2.B"], ["WOR"], "continuity-change"))

write(mcq(2380, 4, "D",
    "The passage ends with Germany's surrender on May 8, 1945. Which of the following best explains why the war in the Pacific continued for three more months?",
    ["Japan had already surrendered, but the Allies refused to accept its surrender",
     "Germany's surrender freed Japan to attack the United States directly",
     "The United States had not yet entered the war against Japan at all",
     "Japan refused to surrender, and its forces prepared to defend the home islands"],
    {"A": "Japan did not surrender until September 1945, after the atomic bombs.",
     "B": "Germany's surrender freed Allied troops; it did not help Japan.",
     "C": "The United States had fought Japan since December 1941."},
    {"A": "Japan did not surrender until September 1945, after the atomic bombs.",
     "B": "Germany's surrender freed Allied troops; it did not help Japan.",
     "C": "The United States had fought Japan since December 1941.",
     "D": "Japan refused to surrender and prepared to defend the home islands."},
    ("1. The passage ends the European war on May 8, 1945, with Germany's surrender.\n"
     "2. Background from the books: Japan's government refused to surrender, and its military prepared to defend the home islands.\n"
     "3. The bloody fights for Iwo Jima and Okinawa showed how costly that defense would be.\n"
     "4. So the Pacific war ran on until the atomic bombs and the September surrender.\n"
     "Remember: two enemies surrender on their own clocks, so one surrender never ends both wars."),
    "bulge", ["2.B"], ["WOR"], "continuity-change"))

# ============================================================ Set J: Atlantic / submarines
write(mcq(2381, 4, "A",
    "The passage describes submarine warfare in both oceans. What did control of the sea lanes decide in each case?",
    ["Whether Britain and Japan received the food, oil, and goods they needed",
     "Whether Germany could invade the United States directly by sea",
     "Whether the Soviet Union would join the war against Japan in Asia",
     "Whether aircraft carriers would ever be built again after the war"],
    {"B": "Germany never planned to invade the United States; its U-boats hunted supply ships.",
     "C": "The Soviet Union joined the war against Japan in August 1945, for its own reasons.",
     "D": "Carriers were built throughout the war and after it."},
    {"A": "Britain needed supplies across the Atlantic, and Japan needed oil across the Pacific.",
     "B": "Germany's U-boats hunted supply ships; no invasion of the United States was planned.",
     "C": "The Soviet Union entered the war against Japan in August 1945.",
     "D": "Carriers were built throughout the war and after it."},
    ("1. The passage shows U-boats trying to starve Britain of food and war goods.\n"
     "2. It then shows American submarines cutting Japan off from oil and resources.\n"
     "3. Background from the books: both Britain and Japan depended on ships for what their war efforts needed.\n"
     "4. So in each ocean, the side that lost the sea lanes lost its supplies.\n"
     "Remember: island nations live or die by shipping, so follow the supply lines."),
    "atlantic", ["3.B"], ["WOR", "GEO"], "comparison"))

write(mcq(2382, 3, "C",
    "According to the passage, how did the Allies turn the Battle of the Atlantic in their favor?",
    ["By building more battleships than Germany could build",
     "By surrendering the Atlantic Ocean to German submarines",
     "By using sonar to find and sink the U-boats",
     "By refusing to send any ships across the Atlantic Ocean"],
    {"A": "Battleships did not hunt submarines; sonar and escorts did the work.",
     "B": "Surrendering the Atlantic would have starved Britain, not saved it.",
     "D": "Refusing to sail would have cut Britain off from food and war goods."},
    {"A": "Battleships did not hunt submarines; sonar and escorts did.",
     "B": "Surrendering the Atlantic would have starved Britain.",
     "C": "The passage says sonar helped the Allies find and sink the submarines.",
     "D": "Refusing to sail would have cut Britain off from supplies."},
    ("1. The passage says U-boats hunted Allied supply ships in the Atlantic.\n"
     "2. It then says new technology, including sonar, helped the Allies find and sink them.\n"
     "3. Background from the books: by 1943, the Allies were winning the Battle of the Atlantic.\n"
     "4. Technology changed the hunt: the hunters became the hunted.\n"
     "Remember: a new detection tool can flip a battle, so name the tool and what it found."),
    "atlantic", ["2.A"], ["WOR"], "causation"))

# ============================================================ SAQ 0229 (slot 1, secondary text)
def saq_part(letter, prompt, model, criterion, not_earned):
    return {"part": letter, "points": 1, "prompt": prompt,
            "modelAnswer": model,
            "scoring": [{"points": 1, "criterion": criterion,
                         "notEarned": not_earned}]}

def saq(num, slot, stim, source, source_note, parts, skills, themes, reasoning,
        primary_sources=None):
    return {
        "id": f"apush-saq-{num:04d}",
        "type": "saq",
        "unit": 7,
        "topics": ["7.13"],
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

write(saq(229, 1,
    {"kind": "text",
     "text": ("Secondary text: Historians describe the Battle of Midway in June 1942 as the turning "
              "point of the Pacific war. Japan lost four aircraft carriers and more than 200 planes, "
              "while the United States lost one carrier. From Midway on, Japan fought on the defensive, "
              "unable to replace its heavy losses, while American factories built new ships faster than "
              "Japan could sink them."),
     "source_note": "Original secondary text summarizing 5 Steps Chapter 24 and Barron's Chapter 9 on the Battle of Midway."},
    "original; stimulus is original secondary text grounded in Barron's Chapter 9 and 5 Steps Chapter 24",
    None,
    [saq_part("a",
              "Identify ONE way the Battle of Midway changed the course of the Pacific war.",
              "After Midway, Japan fought on the defensive for the rest of the war. The loss of four carriers and more than 200 planes took away the offensive power Japan had used since Pearl Harbor.",
              "Names a change Midway caused, such as Japan shifting to the defensive or losing the initiative.",
              "Naming a fact about the battle, such as its date, with no change it caused."),
     saq_part("b",
              "Explain ONE reason the United States was able to replace its losses after Midway while Japan could not.",
              "American industry was far larger than Japan's, and the United States was already building ships at a pace Japan could not match. The books call the United States the 'arsenal of democracy,' and its factories turned out new carriers and planes through the rest of the war.",
              "Explains a reason for the American advantage in replacing losses, such as industrial size or shipbuilding output.",
              "Stating that the United States built ships, with no reason it could do so while Japan could not."),
     saq_part("c",
              "Explain ONE other turning point in World War II besides Midway.",
              "The D-Day landings of June 6, 1944, opened the second front in Western Europe that Stalin had long demanded. The landings forced Germany to fight in the west while Soviet armies pressed from the east, and Paris was liberated within two months.",
              "Explains a turning point other than Midway, such as D-Day, the Battle of the Bulge, or the atomic bombings, with a consequence.",
              "Naming another battle with no explanation of why it was a turning point.")],
    ["2.B", "3.B"], ["WOR"], "causation"))

# ============================================================ SAQ 0230 (slot 2, primary text)
# REWRITE of staged survivor 5s24-ch24-saq-01 (fivesteps-2024/ch24-saq.json).
# The survivor used a paraphrase of Truman's August 6, 1945 announcement as its
# stimulus, with parts A/B on military contributions and part C on the home front.
# Rewritten here: stimulus kept as a Truman-announcement paraphrase but reworded
# against Barron's Ch 9 / 5 Steps Ch 24; all three parts are now 7.13 military
# (identify the event; one reason for using the bomb; one critic's argument).
# The survivor's home-front part C (7.12) was dropped, not carried over.
write(saq(230, 2,
    {"kind": "text",
     "text": ("Paraphrase: On August 6, 1945, President Harry Truman announced that an American plane "
              "had dropped a single atomic bomb on Hiroshima, a weapon with explosive force equal to more "
              "than 20,000 tons of TNT. He said the bomb would shorten the agony of war."),
     "source_note": "Paraphrase of President Harry S. Truman's announcement of the atomic bombing of Hiroshima, August 6, 1945. Rewritten from staged survivor 5s24-ch24-saq-01."},
    "original; stimulus paraphrased from President Truman's August 6, 1945 announcement; rewritten from staged survivor 5s24-ch24-saq-01",
    None,
    [saq_part("a",
              "Identify the event Truman announced.",
              "Truman announced that the United States had dropped an atomic bomb on the Japanese city of Hiroshima. It was the first atomic bomb ever used in war, dropped by an American plane on August 6, 1945.",
              "Names the atomic bombing of Hiroshima on August 6, 1945.",
              "Naming a different event, such as the attack on Pearl Harbor or the surrender of Germany."),
     saq_part("b",
              "Explain ONE reason American planners gave for using the atomic bomb.",
              "Planners said the bomb would end the war quickly and save the lives an invasion of Japan would have cost. Estimates of American casualties in an invasion ran into the hundreds of thousands, and the bloody fights for Iwo Jima and Okinawa showed how fiercely Japan would defend its home islands.",
              "Explains a reason planners gave, such as ending the war quickly or avoiding the casualties of an invasion.",
              "Stating that the bomb was used, with no reason planners gave for using it."),
     saq_part("c",
              "Explain ONE argument critics later made against the decision to drop the atomic bombs.",
              "Critics argue that Japan was already beaten and close to surrender, so the bombs were unnecessary. They also argue that it was wrong to target cities full of civilians, and that the decision opened the atomic age.",
              "Explains a critic's argument, such as Japan being close to surrender or the targeting of civilians.",
              "Restating the planners' case for the bombs, with no critic's argument.")],
    ["2.B", "3.B"], ["WOR", "PCE"], "causation",
    primary_sources=["President Harry S. Truman's announcement of the atomic bombing of Hiroshima, August 6, 1945"]))

# ============================================================ DBQ 0082
def rubric_point(points, skill, criterion, not_earned):
    return {"points": points, "skill": skill, "criterion": criterion,
            "notEarned": not_earned}

dbq = {
    "id": "apush-dbq-0082",
    "type": "dbq",
    "unit": 7,
    "topics": ["7.13"],
    "lesson": "apush-u7-l5",
    "status": "draft",
    "pool": "practice",
    "difficulty": 4,
    "skills": ["6.A", "6.B"],
    "themes": ["WOR", "PCE"],
    "reasoning": "causation",
    "grounding": {"books": BOOKS, "primary_sources": [
        "Agreement reached by President Roosevelt and Prime Minister Churchill at the Washington conference, December 1941-January 1942",
        "General Dwight D. Eisenhower's Order of the Day, June 6, 1944",
        "President Harry S. Truman's announcement of the atomic bombing of Hiroshima, August 6, 1945",
    ]},
    "stimulus_set": None,
    "source": ("original; documents drawn from paraphrases of public-domain federal documents and "
               "commanders' orders, book-grounded battle figures, and a description of a wartime photograph"),
    "prompt": "Evaluate the extent to which American military strategy contributed to the Allied victory in World War II between 1941 and 1945.",
    "documents": [
        {"n": 1, "kind": "text", "date": "1941", "title": "The Europe-first decision",
         "source": "Paraphrase of the agreement reached by President Roosevelt and Prime Minister Churchill at the Washington conference, December 1941-January 1942.",
         "text": "Paraphrase: The United States and Britain agreed that Germany would be defeated first, even though Japan had attacked the United States directly. Germany, with its armies and industry in Europe, was judged the greater danger to Britain and the Soviet Union.",
         "sourcing": "An agreement between two allied leaders, made before American troops had fought a major battle. It states a priority, not a report of what happened."},
        {"n": 2, "kind": "table", "date": "1942", "title": "Aircraft carriers lost at Coral Sea and Midway",
         "source": "Table compiled in 1942 from U.S. Navy battle reports.",
         "text": "| Battle | Date | Japanese carriers lost | American carriers lost |\n| Coral Sea | May 1942 | 1 | 1 |\n| Midway | June 1942 | 4 | 1 |",
         "sourcing": "A table of battle losses compiled from navy reports. The numbers show a turning point, not anyone's opinion."},
        {"n": 3, "kind": "text", "date": "1942", "title": "The fight for Guadalcanal",
         "source": "Paraphrase of U.S. Marine Corps accounts of the Guadalcanal campaign, August 1942-February 1943.",
         "text": "Paraphrase: Marines landed on Guadalcanal in August 1942, the first American offensive in the Pacific. Months of jungle fighting followed, and the Japanese fought fiercely for the island before withdrawing in February 1943.",
         "sourcing": "An account written from the Marines' side of the fighting. It describes what the campaign cost, not what it proved."},
        {"n": 4, "kind": "text", "date": "1943", "title": "The landings in Sicily",
         "source": "Paraphrase of Allied reports on the invasion of Sicily, July 1943.",
         "text": "Paraphrase: Allied troops landed in Sicily in July 1943 and took the island within weeks. The landing led the Italian king to dismiss Mussolini, and a new Italian government left the Axis, but German troops kept fighting up the Italian peninsula.",
         "sourcing": "An Allied report on a successful landing. It records both the gain and the limit: Italy left the Axis, but German resistance continued."},
        {"n": 5, "kind": "text", "date": "1944", "title": "Eisenhower's order for D-Day",
         "source": "Paraphrase of General Dwight D. Eisenhower's Order of the Day to the troops, June 6, 1944.",
         "text": "Paraphrase: On June 6, 1944, General Eisenhower told the troops landing in Normandy that they were beginning a great crusade to destroy German tyranny and free the peoples of Europe. He said the eyes of the world were upon them, and the hopes of liberty-loving people everywhere marched with them.",
         "sourcing": "A commander's message to his troops on the morning of the invasion. It was written to inspire, not to report facts."},
        {"n": 6, "kind": "text", "date": "1945", "title": "The cloud over Nagasaki",
         "source": "Description of the photograph of the mushroom cloud over Nagasaki, taken from the air on August 9, 1945.",
         "text": "Description: The photograph shows a huge white mushroom-shaped cloud rising above smaller clouds, with a dark column of smoke beneath it, over the city of Nagasaki, Japan, on August 9, 1945.",
         "sourcing": "A photograph taken by an American airman hours after the second atomic bomb was dropped. It shows the weapon's scale, not its human cost."},
        {"n": 7, "kind": "text", "date": "1945", "title": "The Japanese surrender",
         "source": "Paraphrase of the surrender ceremony aboard the battleship USS Missouri in Tokyo Bay, September 2, 1945.",
         "text": "Paraphrase: On September 2, 1945, Japanese representatives signed the surrender aboard the battleship USS Missouri in Tokyo Bay, in the presence of General Douglas MacArthur and Allied officers. The signing ended World War II.",
         "sourcing": "A formal ceremony staged for the world to see. It marks the end of the war, not the fighting that led to it."},
    ],
    "rubric": [
        rubric_point(1, "6.A",
            "Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which American military strategy contributed to the Allied victory between 1941 and 1945, with a clear line of reasoning.",
            "Restating the prompt with no claim about the extent does not earn the point."),
        rubric_point(1, "4.B",
            "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as the attack on Pearl Harbor, the Europe-first decision, or the Soviet Union carrying most of the fighting against Germany before 1944.",
            "A sentence of background with no link to the argument, or background from a later century, does not earn the point."),
        rubric_point(1, "6.B",
            "Evidence from documents (first point): earns the point for describing specific and relevant evidence from at least three documents to support an argument.",
            "Naming documents without describing their content does not earn the point."),
        rubric_point(1, "6.B",
            "Evidence from documents (second point): earns the point for using the content of at least six documents to support an argument.",
            "Using fewer than six documents, or describing them without tying them to the argument, does not earn the point."),
        rubric_point(1, "6.B",
            "Evidence beyond the documents: earns the point for describing a specific and relevant example beyond the documents, such as the Battle of the Bulge, the island-hopping campaign, the Battle of the Atlantic, or the Manhattan Project.",
            "A vague reference to military strategy with no specific example does not earn the point."),
        rubric_point(1, "3.B",
            "Sourcing: earns the point for explaining the relevance of a document's author, purpose, audience, or historical situation, such as a commander's order written to inspire troops, a photograph that shows scale but not human cost, or an agreement that states a priority rather than a result.",
            "Naming an author without explaining why the authorship matters does not earn the point."),
        rubric_point(1, "6.B",
            "Complexity: earns the point for demonstrating a complex understanding, such as qualifying the claim by theater, showing that strategy mattered more in one theater than the other, or weighing strategy against industrial production and Soviet sacrifice.",
            "A second example with no qualification or weighing does not earn the point."),
    ],
    "modelOutline": (
        "Thesis: American military strategy contributed to the Allied victory to a great extent, because Europe-first set the priorities, Midway and island hopping broke Japanese naval power, and D-Day opened the second front, but strategy alone did not win the war: it worked only with American industrial production and Soviet sacrifice.\n"
        "Context: Japan attacked Pearl Harbor on December 7, 1941, bringing the United States into a two-front war, while the Soviet Union had already been carrying most of the fighting against Germany since June 1941.\n"
        "Evidence: Documents 1 and 5 show the European strategy: the 1941 Europe-first agreement ranked Germany the greater danger, and Eisenhower's D-Day order opened the second front Stalin had demanded.\n"
        "Evidence: Documents 2, 3, and 4 show the Pacific and Mediterranean strategy: the carrier table marks Midway as the turning point, Guadalcanal opened the island campaign, and the Sicily landings broke Italy from the Axis.\n"
        "Evidence: Documents 6 and 7 show the end: the Nagasaki photograph marks the atomic bombings that forced Japan's surrender, signed aboard the Missouri in September 1945.\n"
        "Beyond the documents: the Battle of the Bulge showed German strategy failing in its last gamble, the Battle of the Atlantic kept Britain supplied, and the Manhattan Project built the weapon that ended the Pacific war.\n"
        "Sourcing: the Europe-first agreement states a plan, not a result; Eisenhower's order was written to inspire troops; the photograph shows the bomb's scale, not its human cost.\n"
        "Complexity: Strategy mattered most where it matched resources: in the Pacific, island hopping worked because American shipbuilding replaced losses Japan could not, while in Europe the second front mattered because Soviet armies had already bled Germany for three years."),
    "totalPoints": 7,
}
write(dbq)

# ============================================================ LEQ 0076
# Confined to this topic's content and period (1941-1945 military): strategy
# versus industrial production as causes of Allied victory. No WWI, no
# home-front mobilization, no postwar diplomacy.
leq = {
    "id": "apush-leq-0076",
    "type": "leq",
    "unit": 7,
    "topics": ["7.13"],
    "lesson": "apush-u7-l5",
    "status": "draft",
    "pool": "practice",
    "difficulty": 4,
    "skills": ["6.A", "6.B"],
    "themes": ["WOR", "WXT"],
    "reasoning": "causation",
    "grounding": {"books": BOOKS, "primary_sources": []},
    "stimulus_set": None,
    "stimulus": {"kind": "none", "source_note": "No stimulus; LEQ prompt only."},
    "source": "original; prompt written for this question",
    "prompt": "Evaluate the extent to which American military strategy, rather than American industrial production, contributed to the Allied victory in World War II from 1941 to 1945.",
    "rubric": [
        rubric_point(1, "6.A",
            "Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which American military strategy, rather than industrial production, contributed to the Allied victory from 1941 to 1945, with a clear line of reasoning.",
            "Restating the prompt with no claim about the extent does not earn the point."),
        rubric_point(1, "4.B",
            "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as the attack on Pearl Harbor, the Europe-first decision, or the Soviet Union carrying most of the fighting against Germany before 1944.",
            "A sentence of background with no link to the argument, or background from a later century, does not earn the point."),
        rubric_point(1, "6.B",
            "Evidence (first point): earns the point for describing specific and relevant examples of American military strategy, such as Europe-first, island hopping, the D-Day landings, or the decision to use the atomic bomb.",
            "General statements about strategy, with no specific example, do not earn the point."),
        rubric_point(1, "6.B",
            "Evidence (second point): earns the point for describing specific and relevant examples of industrial production, such as the 'arsenal of democracy' replacing ships lost at Midway, the Manhattan Project, or American submarines cutting Japan off from oil and resources.",
            "Repeating a first-point example, or naming production with no specific detail, does not earn the point."),
        rubric_point(1, "6.B",
            "Analysis and reasoning (causation): earns the point for explaining how strategy and production each caused victory, linking the examples to the outcome rather than listing them.",
            "Listing examples with no explanation of how each caused victory does not earn the point."),
        rubric_point(1, "6.B",
            "Analysis and reasoning (complexity): earns the point for a complex argument, such as qualifying the claim by theater, showing that strategy and production reinforced each other, or weighing both against Soviet sacrifice.",
            "A second example with no qualification or weighing does not earn the point."),
    ],
    "modelOutline": (
        "Thesis: American military strategy contributed to the Allied victory to a great extent, but not alone: strategy chose where and when to fight, while industrial production supplied the ships, planes, and bombs that made the strategy possible, so neither cause wins the argument without the other.\n"
        "Context: Japan attacked Pearl Harbor on December 7, 1941, bringing the United States into a two-front war, while the Soviet Union had already been carrying most of the fighting against Germany since June 1941.\n"
        "Evidence for strategy: Europe-first ranked Germany the greater danger; island hopping seized only the islands that mattered and blockaded the rest; D-Day opened the second front Stalin had demanded; the atomic bombings ended the Pacific war without an invasion.\n"
        "Evidence for production: American factories replaced the carrier lost at Midway and built new ships faster than Japan could sink them; the Manhattan Project built the atomic bomb; American submarines cut Japan off from oil and resources by late 1944.\n"
        "Causation: strategy without production would have been a plan with no ships, and production without strategy would have been ships with no plan; Midway shows both, since code-breaking set the ambush and new carriers replaced the losses.\n"
        "Complexity: The balance differed by theater: in the Pacific, production mattered most, because Japan could not replace its carriers and pilots, while in Europe, strategy mattered most, because D-Day split German armies already bled by Soviet troops."),
    "totalPoints": 6,
}
write(leq)

print("wrote 34 questions: MCQ 2353-2382 (30), SAQ 0229-0230, DBQ 0082, LEQ 0076")
