#!/usr/bin/env python3
"""Write APUSH Unit 6 Topic 6.10 questions (28 MCQ 1864-1891, SAQ 0189-0190, DBQ 0064).
All status draft. Stimuli first, then stems/options with key locked, then explanations.
Run: python3 write_u6t610.py  (writes questions/*.json, runs self-checks, prints report)
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QDIR = os.path.join(ROOT, "questions")
POOL = os.path.expanduser("~/workspace/apush/assets/images")

BARRONS = {"book": "barrons-2027", "chapter": "Chapter 8",
           "section": "Topic 6.10 Development of the Middle Class"}
BARRONS_RISE = {"book": "barrons-2027", "chapter": "Chapter 8",
                "section": "The Rise of the Middle Class"}
BARRONS_LEISURE = {"book": "barrons-2027", "chapter": "Chapter 8",
                   "section": "The Commercialization of Leisure"}
FIVE_AFFL = {"book": "5steps-2024", "chapter": "Chapter 18",
             "section": "Uneven Affluence"}
FIVE_CITY = {"book": "5steps-2024", "chapter": "Chapter 18",
             "section": "The Rise of the Modern American City"}
FIVE_CRIT = {"book": "5steps-2024", "chapter": "Chapter 18",
             "section": "Social Criticism in the Gilded Age"}
PRIN_CITY = {"book": "princeton-25e", "chapter": "Chapter 10",
             "section": "Factories and City Life"}
PRIN_GOSPEL = {"book": "princeton-25e", "chapter": "Chapter 10",
               "section": "Industrialization, Corporate Consolidation, and the Gospel of Wealth"}

def books(*bs):
    return {"books": list(bs)}

def fig(qid, file, source_url, caption, alt, license="Public domain"):
    return {"id": f"fig-apush-mcq-{qid}", "file": file, "source_url": source_url,
            "license": license, "caption": caption, "alt": alt}

def mcq(qid, pool, diff, key, set_id, stim, stem, opts, rats, general,
        skills, themes, reasoning, ground, prim=None, figs=None, lesson="apush-u6-l4"):
    options = []
    for letter, text, misc in opts:
        o = {"key": letter, "text": text}
        if letter != key:
            o["misconception"] = misc
        options.append(o)
    r = dict(rats)
    r["general"] = general
    g = {"books": ground}
    if prim:
        g["primary_sources"] = prim
    q = {"id": f"apush-mcq-{qid}", "lesson": lesson, "type": "mcq", "pool": pool,
         "unit": 6, "topics": ["6.10"], "skills": skills, "themes": themes,
         "reasoning": reasoning, "difficulty": diff,
         "source": "original; stimulus verified against its source (see source_note)",
         "grounding": g, "status": "draft", "stimulus_set": set_id,
         "stimulus": stim, "stem": stem, "options": options,
         "answerKey": key, "rationales": r}
    if figs:
        q["figures"] = figs
    return q

# ---------------------------------------------------------------- stimuli
STIM_A = {
 "kind": "text",
 "text": ("Original secondary passage, written for this question from the grounding books:\n\n"
  "The spread of the corporate model led to a managerial revolution. Large businesses needed a host of managers, clerical workers, salespeople, and accountants. The new urban economy also needed support services such as health care, education, and legal services.\n\n"
  "White-collar employees saw their wages rise faster than those of working-class men and women, and their average workday was shorter than that of laborers and factory workers. Women filled many of the lower-level white-collar jobs as more office workers were hired. Secretarial work had been seen as men's work before the Civil War, but as the typewriter came into use, literate women learned to type and were hired to perform office duties. Women were also hired as schoolteachers, a growing field in the late 1800s."),
 "source_note": "Original secondary passage, written for this question from Barron's Premium 2027 Chapter 8 (Topic 6.10, The Rise of the Middle Class), 5 Steps to a 5, 2024, Chapter 18 (Uneven Affluence), and Princeton Review, Chapter 10 (Factories and City Life)."}
STIM_TYPEWRITER = {
 "kind": "image",
 "text": "The image shows a Remington Standard typewriter of 1890: a heavy black machine with round keys arranged in rows, a roller at the top for holding paper, and a ruler marked with numbers across the middle. A small plate above the roller reads, in part, \u201cKeep machine free from dust.\u201d",
 "source_note": "Remington Standard typewriter, 1890. Public domain image from Wikimedia Commons; viewed by the writer."}
STIM_LEH = {
 "kind": "image",
 "text": "The image is a newspaper advertisement headed \u201cWE HAVE,\u201d from H. Leh and Company of Allentown, Pennsylvania, 1890. It lists pairs of ladies' and misses' shoes for sale at reduced prices, giving the old price and the new price for each lot, such as \u201c$4.50 now $2.95.\u201d Near the bottom it says, \u201cPlease look for stamp on bottom \u2014 Leh's Genuine Hand Sewed.\u201d Below the shoe list, under the heading \u201cIN RUBBER FOOTWEAR,\u201d the firm says it carries \u201cevery style that the market affords.\u201d The firm calls itself \u201cDealers in Dry Goods and Manufacturers of Boots and Shoes,\u201d at 626, 628 and 630 Hamilton Street, Allentown, Pa.",
 "source_note": "Newspaper advertisement for H. Leh and Company department store, Allentown, Pennsylvania, 1890. Public domain image from Wikimedia Commons; viewed by the writer, prices and wording read from the image."}
STIM_MACY = {
 "kind": "image",
 "text": "The image is a floor plan of the first floor of Macy's Department Store in New York, as built 1901\u20131902. It shows one very large open floor crossed by a grid of columns, with a grand staircase at its center, entrances on Broadway and 35th Street, and small rooms for stairs and lifts along the edges. The plan is labeled \u201cFIRST FLOOR.\u201d",
 "source_note": "Floor plan of the first floor of Macy's Department Store, New York, as built 1901-1902. Public domain image from Wikimedia Commons; viewed by the writer."}
STIM_WARD = {
 "kind": "image",
 "text": "The image is a hand-colored stereoscopic card, one of a \u201cTravelers Series\u201d published by Montgomery Ward and Company of Chicago. It shows the firm's large Chicago building twice, side by side: a tall tower rising over a many-windowed block with an arched ground floor. Printed beneath the two views is the caption \u201cClass A, No. 12. The Establishment of Montgomery Ward and Co., One of the Sights of the City, Chicago, Ill., U. S. A.\u201d",
 "source_note": "Stereoscopic view of the Montgomery Ward and Company establishment, Chicago, from the Robert N. Dennis collection of stereoscopic views. Public domain image from Wikimedia Commons; viewed by the writer."}
STIM_STREETCAR = {
 "kind": "image",
 "text": "The image is a hand-colored postcard of Canal Street, New Orleans, copyrighted 1907 by the Detroit Publishing Company. It shows a wide city street with several sets of streetcar tracks running down its middle and two electric streetcars carrying passengers. Tall commercial buildings line both sides of the street, and a horse-drawn carriage stands at the right edge.",
 "source_note": "Electric streetcars on Canal Street, New Orleans, 1907 postcard view (Detroit Publishing Company). Public domain image from Wikimedia Commons; viewed by the writer."}
STIM_CARNEGIE = {
 "kind": "text",
 "text": ("\u201cThe problem of our age is the proper administration of wealth, so that the ties of brotherhood may still bind together the rich and poor in harmonious relationship.... The contrast between the palace of the millionaire and the cottage of the laborer with us to-day measures the change which has come with civilization. This change, however, is not to be deplored, but welcomed as highly beneficial.\u201d\n\n"
  "\u201cThe best means of benefiting the community is to place within its reach the ladders upon which the aspiring can rise \u2014 free libraries, parks, and means of recreation, by which men are helped in body and mind.... Thus is the problem of rich and poor to be solved. The laws of accumulation will be left free, the laws of distribution free. Individualism will continue, but the millionaire will be but a trustee for the poor.... Of such as these the public verdict will then be: \u2018The man who dies thus rich dies disgraced.\u2019\u201d\n\n"
  "(Andrew Carnegie, \u201cWealth,\u201d North American Review, June 1889)"),
 "source_note": "Andrew Carnegie, \u201cWealth,\u201d North American Review, June 1889. Public domain; wording checked against the 1889 issue (archive.org scan) and the Norton Voices of Freedom reprint."}
STIM_RIIS = {
 "kind": "text",
 "text": ("\u201cLong ago it was said that \u201cone half of the world does not know how the other half lives.\u201d That was true then. It did not know because it did not care. The half that was on top cared little for the struggles, and less for the fate of those who were underneath, so long as it was able to hold them there and keep its own seat.\u201d\n\n"
  "\u201cTo-day three-fourths of its people live in the tenements, and the nineteenth century drift of the population to the cities is sending ever-increasing multitudes to crowd them. The fifteen thousand tenant houses that were the despair of the sanitarian in the past generation have swelled into thirty-seven thousand, and more than twelve hundred thousand persons call them home.\u201d\n\n"
  "(Jacob A. Riis, How the Other Half Lives, 1890, Introduction)"),
 "source_note": "Jacob A. Riis, How the Other Half Lives (Charles Scribner's Sons, 1890), Introduction. Public domain; wording checked against the Project Gutenberg text."}
STIM_CONEY = {
 "kind": "image",
 "text": "The image is a chromolithograph trade card titled \u201cScene at Coney Island,\u201d published by Lindner, Eddy and Clauss of New York. In the foreground, boys in suits and caps dig in the sand with spades and pails. Behind them, a sailboat and a large paddle steamer cross the water, and a crowded beach stretches toward a long row of amusement buildings, a tall tower, and an elephant-shaped hotel. Small numbers mark the boys' outfits, showing the card also advertised children's clothing.",
 "source_note": "Chromolithograph trade card, \u201cScene at Coney Island,\u201d Lindner, Eddy and Clauss, New York, ca. 1885-1896 (the elephant-shaped hotel at right stood 1885-1896). Public domain, Missouri Historical Society via DPLA/Wikimedia Commons; viewed by the writer."}

FIG_TYPEWRITER = lambda qid: [fig(qid, "u6/original-u6-midclass-02.png",
  "https://upload.wikimedia.org/wikipedia/commons/9/9d/Remington_Standard_Typewriter_1890.png",
  "Remington Standard typewriter, 1890",
  "Engraving of a Remington Standard typewriter with round keys in rows, a paper roller at the top, and a numbered ruler across the middle")]
FIG_LEH = lambda qid: [fig(qid, "u6/original-u6-midclass-03.jpg",
  "https://upload.wikimedia.org/wikipedia/commons/d/df/1890_-_H_Leh_%26_Company_Newspaper_Ad_Allentown_PA.jpg",
  "Newspaper advertisement for H. Leh and Company, Allentown, Pennsylvania, 1890",
  "Newspaper advertisement headed WE HAVE listing pairs of ladies' and misses' shoes with old and reduced prices, signed H. Leh and Company of Allentown, Pennsylvania")]
FIG_MACY = lambda qid: [fig(qid, "u6/original-u6-midclass-04.png",
  "https://upload.wikimedia.org/wikipedia/commons/1/14/Macy_first_floor.png",
  "Floor plan of the first floor of Macy's Department Store, New York, as built 1901-1902",
  "Floor plan of one large open store floor crossed by a grid of columns, with a grand staircase at the center and entrances marked on Broadway and 35th Street")]
FIG_WARD = lambda qid: [fig(qid, "u6/original-u6-midclass-05.jpg",
  "https://upload.wikimedia.org/wikipedia/commons/d/df/The_establilshment_of_the_Montgomery_Ward_%26_Co.%2C_one_of_the_sights_of_the_city%2C_Chicago%2C_Ill.%2C_U.S.A%2C_from_Robert_N._Dennis_collection_of_stereoscopic_views.jpg",
  "Stereoscopic card showing the Montgomery Ward and Company building, Chicago",
  "Hand-colored stereoscopic card showing the tall tower and many-windowed Montgomery Ward building in Chicago twice, side by side")]
FIG_STREETCAR = lambda qid: [fig(qid, "u6/original-u6-midclass-06.jpg",
  "https://upload.wikimedia.org/wikipedia/commons/3/34/CanalMagazineStreetcarsPub1907.jpg",
  "Electric streetcars on Canal Street, New Orleans, 1907 postcard",
  "Hand-colored postcard of a wide city street with streetcar tracks and two electric streetcars, tall commercial buildings on both sides, and a horse-drawn carriage at the right")]
FIG_CONEY = lambda qid: [fig(qid, "u6/u6-coney-island-scene.jpg",
  "https://upload.wikimedia.org/wikipedia/commons/b/b8/Scene_at_Coney_Island_-_DPLA_-_7037785ea62fdba714a144b9b402a640.jpg",
  "Chromolithograph trade card, \u201cScene at Coney Island,\u201d Lindner, Eddy and Clauss, ca. 1885-1896",
  "Color print of boys in suits digging in the sand at Coney Island, with a sailboat and paddle steamer on the water and a crowded beach, amusement buildings, a tall tower, and an elephant-shaped hotel in the distance")]

QUESTIONS = []

# ---------------------------------------------------------------- set A: white-collar rise (1864-1867)
QUESTIONS.append(mcq(1864, "practice", 2, "B", "white-collar-rise", STIM_A,
 "According to the passage, the new white-collar jobs existed mainly because large businesses needed what?",
 [("A", "more factory workers to run the new machines",
   "The passage says businesses needed office workers, not more factory hands."),
  ("B", "managers, clerks, salespeople, and accountants to run their operations", None),
  ("C", "government clerks to enforce the new civil service rules",
   "The passage says nothing about government hiring; the jobs came from business growth."),
  ("D", "teachers to staff the new public high schools",
   "Teaching is named as a separate growing field for women, not as the reason firms hired office workers.")],
 {"A": "The passage names office jobs, not factory jobs. Large firms needed people to handle paperwork and coordination.",
  "B": "The passage says the corporate model required \u201ca host of managers, clerical workers, salespeople, and accountants.\u201d That is the reason the jobs existed.",
  "C": "Civil service reform is not in the passage. The hiring came from businesses, not from government rules.",
  "D": "Teaching grew too, but the passage gives it as a separate field for women, not as the reason firms hired clerks."},
 "Read the passage for the cause it names, not for a cause you supply.\n1. The passage ties the new jobs to the corporate model and the managerial revolution.\n2. It lists the jobs: managers, clerical workers, salespeople, and accountants.\n3. It adds support services such as health care, education, and legal services.\n4. The cause is the size and complexity of big business, not government or factories.\nRemember: when a passage names a cause, use its cause, not a plausible one from outside it.",
 ["2.A"], ["SOC", "WXT"], "causation", [BARRONS_RISE, FIVE_AFFL, PRIN_CITY]))

QUESTIONS.append(mcq(1865, "practice", 3, "C", "white-collar-rise", STIM_A,
 "According to the passage, how did the typewriter change who worked in offices?",
 [("A", "It ended office work, since machines did the writing",
   "Machines created office jobs; they did not end them."),
  ("B", "It kept secretarial work as men's work, as before the Civil War",
   "The passage says the opposite: typing opened office work to women."),
  ("C", "It let literate women learn to type and be hired for office duties", None),
  ("D", "It required every office worker to hold a college degree",
   "The passage mentions no degree; it says literate women learned to type.")],
 {"A": "The passage describes new office jobs growing, not disappearing. The typewriter made more office work, not less.",
  "B": "Before the Civil War, secretarial work was seen as men's work. The passage says the typewriter changed that.",
  "C": "The passage says that as the typewriter came into use, literate women learned to type and were hired to perform office duties.",
  "D": "No degree is mentioned in the passage. Literacy and typing skill, not a college degree, opened the jobs."},
 "Follow the change the passage describes, step by step.\n1. Before the Civil War, secretarial work was seen as men's work.\n2. The typewriter came into use in offices.\n3. Literate women learned to type and were hired for office duties.\n4. Women also entered teaching, another growing field.\nRemember: a new machine can change who does a job by changing the skill the job needs.",
 ["2.A", "3.A"], ["SOC", "WXT"], "causation", [BARRONS_RISE, FIVE_AFFL, PRIN_CITY]))

QUESTIONS.append(mcq(1866, "practice", 3, "A", "white-collar-rise", STIM_A,
 "According to the passage, how did white-collar work compare with factory work in the Gilded Age?",
 [("A", "White-collar wages rose faster, and the workday was shorter", None),
  ("B", "White-collar wages rose more slowly, and the workday was longer",
   "The passage says the opposite on both points."),
  ("C", "White-collar and factory workers earned the same wages for the same hours",
   "The passage draws a clear contrast in wages and hours."),
  ("D", "White-collar workers labored longer hours for lower pay than factory workers",
   "The passage says white-collar wages rose faster and the workday was shorter.")],
 {"A": "The passage states both parts directly: white-collar wages rose faster than working-class wages, and the white-collar workday was shorter.",
  "B": "This reverses the passage. Read the comparison sentence again and match each side to its group.",
  "C": "The passage contrasts the two groups; it does not say they were equal.",
  "D": "This reverses the passage on both wages and hours."},
 "Match each side of the comparison to the right group.\n1. Find the sentence that compares white-collar employees with working-class men and women.\n2. On wages: white-collar wages rose faster.\n3. On hours: the white-collar workday was shorter.\n4. Put the two halves together before you choose.\nRemember: a comparison question is answered by the sentence that makes the comparison.",
 ["3.C"], ["SOC", "WXT"], "comparison", [BARRONS_RISE, FIVE_AFFL, PRIN_CITY]))

QUESTIONS.append(mcq(1867, "practice", 4, "D", "white-collar-rise", STIM_A,
 "The passage names health care, education, and legal services alongside managers and clerks. Taken together, what does that list best show about the new middle class?",
 [("A", "It did only manual work, like factory laborers",
   "The passage lists non-manual jobs; that is the point of white-collar work."),
  ("B", "It grew because the federal government hired millions of new clerks to staff its offices",
   "The passage credits business growth, not government hiring."),
  ("C", "It was made up only of the very rich",
   "The passage describes salaried employees, not owners of great fortunes."),
  ("D", "It included both business office workers and the professionals who served a city economy", None)],
 {"A": "Managers, clerks, and lawyers do non-manual work. Manual labor is what the passage contrasts them with.",
  "B": "Government hiring is nowhere in the passage. The growth came from corporations and the city economy.",
  "C": "The very rich owned the corporations. The passage is about the employees beneath them.",
  "D": "The list mixes two groups: office workers inside businesses, and doctors, teachers, and lawyers serving the city. Both belonged to the same expanding middle class."},
 "Read the list as a whole, not job by job.\n1. The first group works inside businesses: managers, clerks, salespeople, accountants.\n2. The second group serves the city: health care, education, legal services.\n3. Background from the books: the books count both groups in the same expanding middle class.\n4. So the list shows a class wider than the office alone.\nRemember: a list that mixes two kinds of work is pointing at a class, not a single job.",
 ["5.A"], ["SOC", "WXT"], "causation", [BARRONS_RISE, FIVE_AFFL, PRIN_CITY]))

# ---------------------------------------------------------------- set B: typewriter (1868-1870)
QUESTIONS.append(mcq(1868, "test", 2, "C", "u6-610-remington-typewriter", STIM_TYPEWRITER,
 "What does the image show?",
 [("A", "A steam locomotive used to haul freight",
   "The image shows a small office machine, not a locomotive."),
  ("B", "A large printing press used to print newspapers in a city shop",
   "A press prints whole pages; this machine has keys for typing letters."),
  ("C", "A typewriter, with round keys, a paper roller, and a numbered ruler", None),
  ("D", "A telegraph key used to send messages by wire",
   "A telegraph key is a single lever; this machine has rows of letter keys.")],
 {"A": "Nothing in the image runs on rails or hauls freight. Look at the keys and the paper roller.",
  "B": "A printing press is far larger and has no letter keys. The rows of round keys mark this as a typewriter.",
  "C": "The round keys in rows, the roller at the top for paper, and the numbered ruler across the middle are the parts of a typewriter.",
  "D": "A telegraph key sends dots and dashes with one lever. This machine types letters with many keys."},
 "Name what you can see before you reason about it.\n1. Look at the front: rows of round keys marked with letters.\n2. Look at the top: a roller that holds paper.\n3. Look at the middle: a ruler marked with numbers.\n4. Keys plus a paper roller make a typewriter, not a press or a telegraph.\nRemember: identify the object from its visible parts, then ask what it was used for.",
 ["1.A"], ["WXT", "SOC"], "causation", [BARRONS_RISE, FIVE_AFFL, PRIN_CITY],
 prim=["Remington Standard typewriter, 1890"], figs=FIG_TYPEWRITER(1868)))

QUESTIONS.append(mcq(1869, "practice", 3, "B", "u6-610-remington-typewriter", STIM_TYPEWRITER,
 "The spread of machines like the one shown helped change the makeup of the office workforce because",
 [("A", "typewriters eliminated the need for office workers entirely, so offices needed no workers at all",
   "Typewriters created office jobs; they did not end them."),
  ("B", "employers hired large numbers of women as typists and stenographers as typewriters and telephones multiplied", None),
  ("C", "only men were permitted to operate typewriters in American offices",
   "Women became the typical typists; the work was not restricted to men."),
  ("D", "typewriters required every manager to write out all correspondence by hand",
   "Typewriters replaced handwriting; they did not require more of it.")],
 {"A": "A machine that types letters needs someone to type. The workforce grew, it did not vanish.",
  "B": "Typing was new work that employers filled largely with women, who learned to type and took stenography jobs as the machines spread.",
  "C": "The new typing jobs went largely to women, not only to men.",
  "D": "The point of the machine was to replace handwriting with typed pages."},
 "Connect the machine to the workers it needed.\n1. The image shows a machine for typing letters quickly.\n2. Fast typing created new office jobs: typist and stenographer.\n3. Background from the books: as typewriters and telephones multiplied, women entered office work in large numbers.\n4. So the machine changed who worked in offices, not just how fast they worked.\nRemember: a new tool changes a workforce when it creates jobs that new workers can fill.",
 ["2.A", "3.A"], ["SOC", "WXT"], "causation", [BARRONS_RISE, FIVE_AFFL, PRIN_CITY],
 prim=["Remington Standard typewriter, 1890"], figs=FIG_TYPEWRITER(1869)))

QUESTIONS.append(mcq(1870, "practice", 4, "D", "u6-610-remington-typewriter", STIM_TYPEWRITER,
 "A historian wants to use this image as evidence about women's work in Gilded Age offices. What is the strongest limitation of the image as evidence for that question?",
 [("A", "It shows a machine, so it cannot show anything about office work",
   "A machine can show what office work used; the limit is narrower than that."),
  ("B", "It was printed in 1890, long before women worked in offices in the United States",
   "Women were already entering office work by 1890; the date is not the problem."),
  ("C", "It proves that every office in America used the very same machine",
   "One image proves nothing about every office; that overreads the evidence."),
  ("D", "It shows the machine alone, with no operator, so it cannot show who used it", None)],
 {"A": "The machine is real evidence about office tools. The gap is about the worker, not the tool.",
  "B": "By 1890 women were already being hired as typists. The date fits the question; the missing operator is the problem.",
  "C": "No single image proves a claim about every office. But the question asks for the strongest limit, and the missing worker is stronger.",
  "D": "The image shows the machine and no one using it. It cannot tell you who typed, for what pay, or for how many hours."},
 "Ask what the image shows and what it leaves out.\n1. The image shows the machine in detail: keys, roller, ruler.\n2. It shows no operator, no office, and no working conditions.\n3. A claim about women's work needs evidence about the women, not only the tool.\n4. So the image alone cannot carry that claim.\nRemember: a source's limit is what it does not show, not what it shows.",
 ["3.B"], ["SOC", "WXT"], "causation", [BARRONS_RISE, FIVE_AFFL, PRIN_CITY],
 prim=["Remington Standard typewriter, 1890"], figs=FIG_TYPEWRITER(1870)))

# ---------------------------------------------------------------- set C: Leh ad (1871-1873)
QUESTIONS.append(mcq(1871, "practice", 2, "A", "leh-ad-1890", STIM_LEH,
 "According to the advertisement, what is H. Leh and Company offering for sale?",
 [("A", "Pairs of ladies' and misses' shoes at reduced prices", None),
  ("B", "New houses in a suburban development outside Allentown",
   "The ad sells shoes, not houses."),
  ("C", "Shares of stock in the Leh company",
   "No stock is offered; the ad lists shoes for sale."),
  ("D", "Railroad tickets to New York City",
   "No tickets are offered; the ad lists shoes for sale.")],
 {"A": "The ad lists lot after lot of ladies' and misses' shoes, each with a former price and a reduced price.",
  "B": "Houses appear nowhere in the ad. The goods are shoes.",
  "C": "Stock appears nowhere in the ad. The goods are shoes.",
  "D": "Tickets appear nowhere in the ad. The goods are shoes."},
 "Read what the ad actually lists.\n1. The heading is \u201cWE HAVE,\u201d followed by a shoe sale.\n2. Each lot names a kind of shoe and two prices, old and new.\n3. The firm signs itself as dealers in dry goods and makers of boots and shoes.\n4. The goods on offer are shoes at reduced prices.\nRemember: answer from the list in front of you, not from what a store might sell.",
 ["1.A"], ["WXT", "SOC"], "causation", [BARRONS, FIVE_AFFL, PRIN_CITY],
 prim=["H. Leh and Company newspaper advertisement, Allentown, Pennsylvania, 1890"],
 figs=FIG_LEH(1871)))

QUESTIONS.append(mcq(1872, "practice", 4, "C", "leh-ad-1890", STIM_LEH,
 "The advertisement lists old prices beside new prices, names the firm's brand stamp, and invites customers to \u201ccome and look through before your size is sold out.\u201d Taken together, these features best illustrate which change in American retailing?",
 [("A", "Shops stopped advertising and sold only by word of mouth",
   "The ad itself is advertising; shops advertised more, not less."),
  ("B", "Customers returned to haggling over every price",
   "Printed prices replaced haggling; the ad lists fixed sale prices."),
  ("C", "Retailing aimed at strangers, using printed prices, brands, and advertising", None),
  ("D", "The government set all retail prices by law",
   "No law is mentioned; the prices are the store's own.")],
 {"A": "This advertisement is printed in a newspaper to reach strangers. Advertising grew, it did not stop.",
  "B": "The ad prints the price for each lot. A shopper reads it instead of bargaining over it.",
  "C": "Printed prices, a brand stamp, and a newspaper invitation all speak to customers the store does not know personally. That is mass retailing.",
  "D": "The prices are set by the store and printed in its own ad. No government price-setting is shown."},
 "Put the ad's features together instead of reading one alone.\n1. Printed old and new prices tell strangers what things cost without bargaining.\n2. The brand stamp, \u201cLeh's Genuine Hand Sewed,\u201d marks the firm's goods as its own.\n3. The newspaper invitation calls in customers the store has never met.\n4. Background from the books: department stores built consumer culture on fixed prices, advertising, and brand names.\nRemember: when several features all speak to strangers, the change is the size of the market.",
 ["5.A"], ["WXT", "SOC"], "causation", [BARRONS, FIVE_AFFL, PRIN_CITY],
 prim=["H. Leh and Company newspaper advertisement, Allentown, Pennsylvania, 1890"],
 figs=FIG_LEH(1872)))

QUESTIONS.append(mcq(1873, "test", 4, "B", "leh-ad-1890", STIM_LEH,
 "A historian finds this advertisement and wants to know whether most middle-class families in 1890 could afford the shoes it lists. What is the strongest reason the advertisement alone cannot answer that question?",
 [("A", "It was printed in a newspaper, and newspapers cannot be used as evidence",
   "Newspapers are usable evidence; the problem is what this ad does and does not say."),
  ("B", "It shows what the store wanted customers to see, not what families earned", None),
  ("C", "It lists too many kinds of shoes to read",
   "The list is readable; the missing facts are wages and household budgets."),
  ("D", "It names the store's street address, which proves the shoes were expensive",
   "An address proves where the store stood, not what shoppers could afford.")],
 {"A": "Newspaper advertisements are good evidence about selling. They are weak evidence about buyers' incomes.",
  "B": "An ad is written to sell: it shows prices and bargains, not family earnings, savings, or spending. Affordability needs those facts.",
  "C": "The list can be read lot by lot. Length is not the limit; the missing income facts are.",
  "D": "A street address tells you the store's place, not the price of its shoes relative to a family's pay."},
 "Ask what the source was made to do.\n1. The ad was made to bring shoppers into the store.\n2. It therefore shows prices, bargains, and the firm's name.\n3. It shows nothing about what families earned or what else they had to buy.\n4. Affordability is a claim about buyers, and this source only speaks for the seller.\nRemember: a source answers the questions it was made to answer, not the ones you bring to it.",
 ["3.B"], ["WXT", "SOC"], "causation", [BARRONS, FIVE_AFFL, PRIN_CITY],
 prim=["H. Leh and Company newspaper advertisement, Allentown, Pennsylvania, 1890"],
 figs=FIG_LEH(1873)))

# ---------------------------------------------------------------- set D: Macy floor plan (1874-1876)
QUESTIONS.append(mcq(1874, "practice", 3, "D", "macy-floor-plan", STIM_MACY,
 "What does the floor plan show about the inside of the store?",
 [("A", "Small separate rooms, each selling one kind of good behind a counter",
   "The plan shows one open floor, not small separate rooms."),
  ("B", "A factory floor filled with machines for making goods",
   "No machines are shown; the plan is of a store floor, not a factory."),
  ("C", "A warehouse with no space for customers",
   "The open floor and grand staircase are built for customers to walk through."),
  ("D", "One very large open floor with a grand staircase at its center", None)],
 {"A": "The plan shows a single large space crossed by columns, not a set of small rooms.",
  "B": "The plan is labeled as a store floor. Its open space is for display and shoppers, not machines.",
  "C": "The staircase and the entrances show customers moving through the space. It is a selling floor.",
  "D": "The plan shows one big open floor with a grid of columns and a grand staircase at its center."},
 "Read the plan like a map of the room.\n1. The outline is one large rectangle, not many small rooms.\n2. Dots in a grid mark columns holding up the open floor.\n3. A grand staircase stands at the center, with entrances on two sides.\n4. Open space plus a central staircase means a floor built for shoppers to move through.\nRemember: a plan shows shape first; read the shape before you judge what it was for.",
 ["1.B"], ["WXT", "SOC"], "causation", [BARRONS, FIVE_AFFL, PRIN_CITY],
 prim=["Floor plan of the first floor of Macy's Department Store, New York, as built 1901-1902"],
 figs=FIG_MACY(1874)))

QUESTIONS.append(mcq(1875, "practice", 3, "A", "macy-floor-plan", STIM_MACY,
 "As a piece of historical evidence, the floor plan best supports which conclusion about department stores?",
 [("A", "They were large, carefully organized stores built to display many goods under one roof", None),
  ("B", "Most Americans did their shopping in department stores by 1902",
   "The plan shows one store, not where most Americans shopped."),
  ("C", "They caused every small-town general store to close",
   "The plan shows one building; it says nothing about small-town shops."),
  ("D", "They sold a larger volume of goods than any other retailer in the country",
   "The plan shows size and layout, not sales totals.")],
 {"A": "A whole city block of open selling floor, planned around columns, stairs, and entrances, is a retail business organized on a large scale.",
  "B": "One store's plan cannot show what most Americans did. Most still shopped in small stores or by mail.",
  "C": "Small shops survived alongside department stores. The plan says nothing about them closing.",
  "D": "Sales totals are numbers, and the plan gives none. Size of floor is not a sales figure."},
 "Ask what a plan can prove and what it cannot.\n1. The plan proves the store was large: a full open floor with stairs and lifts.\n2. It proves the space was planned: columns, entrances, and a central staircase.\n3. It proves nothing about shoppers nationwide or about sales totals.\n4. So the sound conclusion is about the store's scale and organization.\nRemember: a plan proves shape and size; it does not prove popularity or profit.",
 ["5.A"], ["WXT", "SOC"], "causation", [BARRONS, FIVE_AFFL, PRIN_CITY],
 prim=["Floor plan of the first floor of Macy's Department Store, New York, as built 1901-1902"],
 figs=FIG_MACY(1875)))

QUESTIONS.append(mcq(1876, "practice", 4, "C", "macy-floor-plan", STIM_MACY,
 "The plan is dated 1901\u20131902, a few years after Period 6 ends in 1898. What does that date mean for a historian using the plan as evidence about Gilded Age department stores?",
 [("A", "It proves the store did not exist before 1901",
   "Macy's existed long before 1901; this plan is of its new building."),
  ("B", "It makes the plan useless for any question at all about the 1890s",
   "A later plan can still show the form the store had reached; useless is too strong."),
  ("C", "It shows the store's form at 1901, not proof of the 1890s store", None),
  ("D", "It proves department stores caused the growth of the middle class",
   "A floor plan cannot prove a cause of class growth.")],
 {"A": "The date is the date of this building, not the founding of the firm. Macy's sold goods decades earlier.",
  "B": "A source slightly later than a period can still show a form that grew in that period. The limit is narrower than useless.",
  "C": "The plan shows the large open selling floor the department store had become by 1901. To claim the 1890s store looked the same, a historian needs evidence from the 1890s.",
  "D": "A plan shows a building, not a cause. Class growth needs other evidence."},
 "Use the date to set the source's reach.\n1. The plan dates to 1901-1902, just after the period ends.\n2. It therefore shows the department-store form at the turn of the century.\n3. Background from the books: that form grew in the 1870s to 1890s, but the plan alone cannot date it.\n4. So the plan supports claims about the form, not claims about the 1890s store itself.\nRemember: a source proves its own time first; earlier times need earlier evidence.",
 ["3.B", "4.A"], ["WXT", "SOC"], "continuity-change", [BARRONS, FIVE_AFFL, PRIN_CITY],
 prim=["Floor plan of the first floor of Macy's Department Store, New York, as built 1901-1902"],
 figs=FIG_MACY(1876)))

# ---------------------------------------------------------------- set E: Montgomery Ward (1877-1879)
QUESTIONS.append(mcq(1877, "practice", 3, "B", "u6-610-montgomery-ward", STIM_WARD,
 "Firms like Montgomery Ward built their business on mail-order catalogs. The stereoscopic card shows the firm's huge Chicago building. Taken together, the card and the catalog business best illustrate which development?",
 [("A", "Wealthy shoppers visiting marble halls in person",
   "Catalog customers ordered from far away; they did not visit in person."),
  ("B", "A national market in which rural customers ordered goods by mail", None),
  ("C", "Factory owners buying heavy machinery by mail",
   "Catalogs sold household goods to families, not heavy machinery to factories."),
  ("D", "Immigrants arriving at Ellis Island buying passage tickets to Chicago",
   "The card shows a Chicago retail firm, not a ticket office.")],
 {"A": "Mail order served people who could not visit the store. The building's size shows the scale of the business, not its visitors.",
  "B": "A huge Chicago building plus catalog sales means one firm reaching customers across the country by mail, rail, and post.",
  "C": "Heavy machinery was not the catalog trade. Catalogs sold goods for homes and farms.",
  "D": "Ellis Island and passage tickets have nothing to do with this Chicago firm."},
 "Put the building and the business together.\n1. The card shows a very large Chicago building, a firm of national scale.\n2. The firm's business was mail-order catalogs.\n3. Background from the books: catalogs let families far from city stores order goods by mail.\n4. Together they show one national market, not a neighborhood shop.\nRemember: when a local building serves a national business, the development is the market's size.",
 ["2.B"], ["WXT", "GEO"], "causation", [BARRONS, FIVE_AFFL, PRIN_CITY],
 prim=["Montgomery Ward and Company stereoscopic card, Chicago"],
 figs=FIG_WARD(1877)))

QUESTIONS.append(mcq(1878, "test", 2, "D", "u6-610-montgomery-ward", STIM_WARD,
 "What does the caption printed beneath the two views call the Montgomery Ward building?",
 [("A", "The tallest building in the world",
   "The caption says nothing about height records."),
  ("B", "A factory for making steel rails",
   "The caption calls it an establishment and a sight, not a factory."),
  ("C", "The home of the Chicago city government",
   "The caption names Montgomery Ward and Company, not the city government."),
  ("D", "One of the sights of the city", None)],
 {"A": "Tallest in the world appears nowhere in the caption. Read the printed words.",
  "B": "The caption says \u201cThe Establishment of Montgomery Ward and Co.\u201d It does not call it a factory.",
  "C": "The caption names the firm, not the city government.",
  "D": "The caption reads: \u201cThe Establishment of Montgomery Ward and Co., One of the Sights of the City, Chicago, Ill., U. S. A.\u201d"},
 "Quote the caption, not your guess about it.\n1. Find the printed caption beneath the two views.\n2. It names the firm: Montgomery Ward and Co.\n3. It then calls the building one of the sights of the city.\n4. That phrase is the answer, word for word.\nRemember: when a question asks what a caption says, the caption itself is the evidence.",
 ["1.A"], ["WXT", "GEO"], "causation", [BARRONS, FIVE_AFFL, PRIN_CITY],
 prim=["Montgomery Ward and Company stereoscopic card, Chicago"],
 figs=FIG_WARD(1878)))

QUESTIONS.append(mcq(1879, "practice", 4, "A", "u6-610-montgomery-ward", STIM_WARD,
 "The card was published by Montgomery Ward itself to show off its building. What does that purpose mean for a historian using the card as evidence?",
 [("A", "It is advertising, so it shows the scale the firm wanted seen", None),
  ("B", "It proves the building was the largest in Chicago",
   "An ad claims importance; it does not prove a size ranking."),
  ("C", "It proves most Americans shopped by mail-order catalog",
   "One firm's ad cannot prove what most Americans did."),
  ("D", "It shows the firm sold only to customers in Chicago and nowhere else",
   "A mail-order firm sold across the country, not only in Chicago.")],
 {"A": "The firm published the card to impress buyers. It shows the image the firm chose, so it proves the firm's ambitions, not a measured ranking.",
  "B": "Largest in Chicago would need a comparison with other buildings. An ad's boast is not that comparison.",
  "C": "Most Americans still shopped in stores or grew and made much at home. One ad cannot carry that claim.",
  "D": "The catalog business reached far beyond Chicago; that was its point."},
 "Ask who made the source and why.\n1. The publisher is printed on the card: Montgomery Ward and Company.\n2. A firm publishes a card of its own building to impress customers.\n3. So the card shows the scale the firm wanted seen, in its best light.\n4. It is evidence about the firm's ambitions, not a neutral measure of its rank.\nRemember: a source made to sell shows the seller's chosen picture, not the whole truth.",
 ["3.B"], ["WXT", "GEO"], "causation", [BARRONS, FIVE_AFFL, PRIN_CITY],
 prim=["Montgomery Ward and Company stereoscopic card, Chicago"],
 figs=FIG_WARD(1879)))

# ---------------------------------------------------------------- set F: streetcars (1880-1882)
QUESTIONS.append(mcq(1880, "practice", 4, "C", "canal-streetcars", STIM_STREETCAR,
 "Which chain of effects best explains how electric streetcars changed where the middle class lived?",
 [("A", "Streetcars replaced railroads, so factories moved into city centers",
   "Streetcars carried city passengers; they did not replace railroads or move factories."),
  ("B", "Streetcars ended all walking, so families never left their neighborhoods",
   "People kept walking; streetcars added a longer trip, they did not end walking."),
  ("C", "Streetcars made travel from outlying areas practical, so families could live farther out", None),
  ("D", "Streetcars carried freight across the country, so farmers shipped wheat by streetcar",
   "Streetcars carried city passengers, not cross-country freight.")],
 {"A": "Railroads kept carrying freight and long-distance passengers. Streetcars served the city itself.",
  "B": "Walking continued. The change was that a family could live farther away and still get to work.",
  "C": "Cheap daily rides let families live beyond walking distance of downtown, buy homes there, and commute. Those outlying homes were the early suburbs.",
  "D": "Wheat traveled by railroad, not by streetcar. Streetcars moved people within the city."},
 "Follow the chain one link at a time.\n1. Electric streetcars made fast, cheap rides across the city possible.\n2. A worker could then live farther from the workplace and still arrive each day.\n3. Background from the books: families moved to early suburbs, separating home from workplace.\n4. Homeownership in those suburbs became the middle class's defining aspiration.\nRemember: a chain answer must hold at every link, not only at the end.",
 ["2.A", "5.A"], ["GEO", "SOC"], "causation", [BARRONS, FIVE_CITY, PRIN_CITY],
 prim=["Electric streetcars on Canal Street, New Orleans, Detroit Publishing Company postcard, 1907"],
 figs=FIG_STREETCAR(1880)))

QUESTIONS.append(mcq(1881, "practice", 2, "B", "canal-streetcars", STIM_STREETCAR,
 "What does the postcard show in the middle of Canal Street?",
 [("A", "A railroad train carrying passengers between cities",
   "The vehicles run on street tracks in the city, not on a railroad between cities."),
  ("B", "Streetcar tracks with electric streetcars carrying passengers", None),
  ("C", "A parade of soldiers marching to war",
   "No soldiers or parade appear in the postcard."),
  ("D", "A farmers' market with stalls selling produce",
   "No market stalls appear; the street is filled with tracks and cars.")],
 {"A": "Intercity trains do not run down a city street with stops. These are streetcars.",
  "B": "Several sets of tracks run down the middle of the street, and two electric streetcars carry passengers on them.",
  "C": "The people in the street are passengers and pedestrians, not a marching parade.",
  "D": "The street holds tracks and streetcars, not market stalls."},
 "Look at the middle of the street first.\n1. Tracks run down the center of the street in several sets.\n2. Two electric streetcars stand on those tracks.\n3. Tall commercial buildings line both sides.\n4. Tracks plus streetcars in a city street are the picture's main subject.\nRemember: describe the center of the image before you describe its edges.",
 ["1.A"], ["GEO", "SOC"], "causation", [BARRONS, FIVE_CITY, PRIN_CITY],
 prim=["Electric streetcars on Canal Street, New Orleans, Detroit Publishing Company postcard, 1907"],
 figs=FIG_STREETCAR(1881)))

QUESTIONS.append(mcq(1882, "practice", 4, "D", "canal-streetcars", STIM_STREETCAR,
 "The postcard is copyrighted 1907, nearly a decade after Period 6 ends. A historian using it as evidence about streetcars in the 1890s should keep in mind that",
 [("A", "electric streetcars did not exist before 1907",
   "Electric streetcars spread in the 1880s and 1890s, before this postcard."),
  ("B", "the postcard proves that suburbs did not exist anywhere at all in the 1890s",
   "A 1907 street scene proves nothing about whether suburbs existed earlier."),
  ("C", "no one rode streetcars in the 1890s",
   "Streetcars carried city passengers through the 1890s."),
  ("D", "it shows 1890s streetcars, but its 1907 date cannot prove an 1890 street", None)],
 {"A": "The first successful electric street railway opened in Richmond in 1888. The cars predate the postcard by years.",
  "B": "Streetcar suburbs grew in the 1880s and 1890s. A later postcard cannot disprove them.",
  "C": "City passengers rode streetcars all through the 1890s.",
  "D": "The cars in the picture are the same kind that spread in the 1880s and 1890s, but a 1907 view cannot by itself prove an 1890 street scene."},
 "Use the date to set the source's reach.\n1. The postcard is copyrighted 1907, after the period ends.\n2. Background from the books: electric streetcars spread in the 1880s and 1890s, so the cars themselves fit the period.\n3. But the street scene is from 1907, not 1890.\n4. So the card shows the technology, not a dated picture of an 1890 street.\nRemember: a source proves its own time first; earlier times need earlier evidence.",
 ["3.B", "4.A"], ["GEO", "SOC"], "continuity-change", [BARRONS, FIVE_CITY, PRIN_CITY],
 prim=["Electric streetcars on Canal Street, New Orleans, Detroit Publishing Company postcard, 1907"],
 figs=FIG_STREETCAR(1882)))

# ---------------------------------------------------------------- set G: Carnegie (1883-1886)
QUESTIONS.append(mcq(1883, "test", 4, "A", "carnegie-wealth", STIM_CARNEGIE,
 "Carnegie welcomes the contrast between \u201cthe palace of the millionaire and the cottage of the laborer\u201d as \u201chighly beneficial.\u201d Social Darwinism defended inequality as natural. These two ideas could coexist in Gilded Age thought because",
 [("A", "both accepted great fortunes and differed only on what the wealthy owed", None),
  ("B", "both demanded the immediate breakup of all large corporations",
   "Neither idea sought to break up corporations."),
  ("C", "both were invented by labor unions",
   "Both came from defenders of the industrial order, not from unions."),
  ("D", "both argued that wealth should be distributed equally by the government to all",
   "Neither called for government redistribution of wealth.")],
 {"A": "Carnegie welcomes great fortunes and adds a duty to give; Social Darwinism calls the same fortunes natural. Both start by accepting the fortunes.",
  "B": "Carnegie defends free accumulation. Social Darwinism defends competition. Neither wants corporations broken up.",
  "C": "Carnegie was a steel maker, and Social Darwinism came from defenders of business, not from labor unions.",
  "D": "Carnegie leaves the laws of accumulation and distribution free. Neither idea hands wealth to the government."},
 "Find what the two ideas share before you list how they differ.\n1. Carnegie welcomes the millionaire's palace as highly beneficial.\n2. Background from the books: Social Darwinism called inequality natural, the survival of the fittest in business.\n3. Both therefore treat great fortunes as legitimate.\n4. They differ only on the next step: Carnegie adds a duty to give back.\nRemember: two ideas can coexist when they share a premise and differ on a conclusion.",
 ["3.C"], ["SOC", "ARC"], "comparison", [BARRONS, FIVE_CRIT, PRIN_GOSPEL],
 prim=["Andrew Carnegie, \u201cWealth,\u201d North American Review, June 1889"]))

QUESTIONS.append(mcq(1884, "practice", 3, "C", "carnegie-wealth", STIM_CARNEGIE,
 "According to Carnegie, what is the best use of surplus wealth?",
 [("A", "Hoarding it until death so it can be left as an inheritance",
   "The passage praises the rich man who gives during his life, not one who waits until death."),
  ("B", "Spending it on larger palaces for the rich",
   "Palaces are the contrast Carnegie starts from, not the use he praises."),
  ("C", "Placing libraries, parks, and means of recreation within reach of the public", None),
  ("D", "Giving it to the government to spend",
   "Carnegie wants the millionaire himself to administer wealth, not the government.")],
 {"A": "Carnegie says the rich man should attend to wealth during his life. Waiting until death is the use he rates lowest.",
  "B": "The palace is the starting picture of inequality. The praised use is giving to the public.",
  "C": "Carnegie names the best means directly: free libraries, parks, and means of recreation, the ladders upon which the aspiring can rise.",
  "D": "Carnegie leaves the laws of distribution free and makes the millionaire a trustee for the poor. The government is not the giver."},
 "Match the question to the sentence that answers it.\n1. Find the sentence that begins \u201cThe best means of benefiting the community...\u201d\n2. It names libraries, parks, and means of recreation.\n3. Those are the ladders upon which the aspiring can rise.\n4. That is the use Carnegie calls best.\nRemember: when a passage names the best means, quote its list, not your own.",
 ["2.A"], ["SOC", "ARC"], "causation", [BARRONS, FIVE_CRIT, PRIN_GOSPEL],
 prim=["Andrew Carnegie, \u201cWealth,\u201d North American Review, June 1889"]))

QUESTIONS.append(mcq(1885, "practice", 4, "B", "carnegie-wealth", STIM_CARNEGIE,
 "Carnegie's idea appealed to many middle-class Americans because it",
 [("A", "called for the government to seize all private fortunes at once",
   "Carnegie defended private fortunes; he did not call for seizure."),
  ("B", "seemed to reconcile great wealth with moral duty, without changing the system", None),
  ("C", "argued that poverty was proof of moral superiority",
   "Carnegie did not glorify poverty; he addressed the duties of the rich."),
  ("D", "demanded that workers overthrow their employers",
   "The essay urged giving, not revolution.")],
 {"A": "Carnegie leaves the laws of accumulation free. Seizure is the opposite of his argument.",
  "B": "The essay lets readers admire success and still demand duty: the rich keep their fortunes but must give back through libraries and parks. The system itself stays unchanged.",
  "C": "Poverty is not praised anywhere in the passage. The subject is the duty of the rich.",
  "D": "Nothing in the essay calls workers to overthrow anyone. It calls the rich to give."},
 "Ask what the idea lets its reader keep and what it asks them to add.\n1. Carnegie keeps the system: accumulation and distribution stay free.\n2. He adds a duty: the millionaire is a trustee for the poor.\n3. Background from the books: the middle class valued respectability and moral reform, and liked a duty that cost the system nothing.\n4. So the idea reconciles wealth with morality without changing the economy.\nRemember: an idea appeals when it answers a worry without taking away what the reader values.",
 ["5.B"], ["SOC", "ARC"], "causation", [BARRONS, FIVE_CRIT, PRIN_GOSPEL],
 prim=["Andrew Carnegie, \u201cWealth,\u201d North American Review, June 1889"]))

QUESTIONS.append(mcq(1886, "practice", 4, "D", "carnegie-wealth", STIM_CARNEGIE,
 "Carnegie writes that \u201cthe man who dies thus rich dies disgraced.\u201d What does that line best show about his argument?",
 [("A", "He believed all rich men were criminals",
   "Carnegie was himself rich and defended fortunes; he did not call the rich criminals."),
  ("B", "He wanted the rich to give up all their money at once, immediately",
   "He asks the rich to administer wealth wisely, not to give up everything at once."),
  ("C", "He believed the poor should seize the wealth of the rich",
   "Seizure is nowhere in the essay; the giving is done by the rich themselves."),
  ("D", "He believed the rich had a duty to administer wealth for the public good", None)],
 {"A": "Carnegie welcomes great fortunes. Disgrace falls on the man who keeps his fortune to the end, not on every rich man.",
  "B": "The essay asks for wise administration during life, not instant surrender of everything.",
  "C": "The poor seize nothing in Carnegie's picture. The millionaire gives as a trustee.",
  "D": "Dying rich is a disgrace because the rich man failed in his duty: to administer his wealth for the public good while he lived."},
 "Read the line with the sentence before it.\n1. The verdict falls on the man who dies rich, keeping his fortune to the end.\n2. The essay's answer is administration during life, not after death.\n3. The millionaire is a trustee for the poor, holding wealth for the community.\n4. So the line states a duty, not a crime.\nRemember: a verdict on one kind of rich man is a claim about duty, not about all rich men.",
 ["3.A"], ["SOC", "ARC"], "causation", [BARRONS, FIVE_CRIT, PRIN_GOSPEL],
 prim=["Andrew Carnegie, \u201cWealth,\u201d North American Review, June 1889"]))

# ---------------------------------------------------------------- set H: Riis (1887-1889)
QUESTIONS.append(mcq(1887, "practice", 3, "A", "u6-610-riis-tenements", STIM_RIIS,
 "According to Riis, how had New York's tenement population changed?",
 [("A", "Tenant houses had swelled from fifteen thousand to thirty-seven thousand, housing over twelve hundred thousand", None),
  ("B", "Tenements had disappeared as the city built suburbs",
   "Riis says tenements grew, not that they disappeared."),
  ("C", "Three-fourths of New Yorkers had moved out of the tenements and into the suburbs",
   "Riis says three-fourths live in the tenements, not that they moved out."),
  ("D", "The tenement population had fallen to half a million souls",
   "The passage gives more than twelve hundred thousand, not half a million.")],
 {"A": "Riis gives both numbers: fifteen thousand tenant houses had become thirty-seven thousand, and more than twelve hundred thousand persons called them home.",
  "B": "The passage describes growth and crowding, not disappearance.",
  "C": "Three-fourths of the people live in the tenements. That is the opposite of moving out.",
  "D": "Twelve hundred thousand is the figure Riis gives. Half a million is far smaller."},
 "Take the numbers from the passage, not from memory.\n1. Find the sentence about tenant houses swelling in number.\n2. It gives fifteen thousand growing into thirty-seven thousand.\n3. It then gives the people: more than twelve hundred thousand.\n4. Growth in houses and growth in people is the change.\nRemember: when a passage gives numbers, the answer is those numbers.",
 ["1.A"], ["SOC", "MIG"], "continuity-change", [BARRONS, FIVE_CITY, PRIN_CITY],
 prim=["Jacob A. Riis, How the Other Half Lives (1890)"]))

QUESTIONS.append(mcq(1888, "test", 2, "C", "u6-610-riis-tenements", STIM_RIIS,
 "According to Riis, why did one half of the world not know how the other half lived?",
 [("A", "The poor hid their lives from everyone",
   "Riis says the half on top did not care, not that the poor hid."),
  ("B", "No one had ever written about the tenements before",
   "Riis does not claim he was the first to write; he claims the rich did not care."),
  ("C", "It did not know because it did not care", None),
  ("D", "The rich had never visited New York",
   "Riis writes about New Yorkers; visiting is not his point.")],
 {"A": "Hiding is not in the passage. The cause Riis names is indifference.",
  "B": "Riis says nothing about being first. His claim is about caring, not about writing.",
  "C": "Riis writes it plainly: \u201cIt did not know because it did not care.\u201d",
  "D": "The half on top lived in the same city. The problem was caring, not visiting."},
 "Quote the sentence that answers the question.\n1. Find the sentence that begins \u201cLong ago it was said...\u201d\n2. Riis agrees it was true, then gives the reason.\n3. The reason is one clause: it did not know because it did not care.\n4. That clause is the answer.\nRemember: when a passage states its reason in one clause, that clause is the answer.",
 ["1.A"], ["SOC", "MIG"], "causation", [BARRONS, FIVE_CITY, PRIN_CITY],
 prim=["Jacob A. Riis, How the Other Half Lives (1890)"]))

QUESTIONS.append(mcq(1889, "practice", 4, "B", "u6-610-riis-tenements", STIM_RIIS,
 "Riis wrote for a middle-class audience that could vote, give money, and press for laws. His opening lines best show that his purpose was to",
 [("A", "prove that tenement life was comfortable and healthy for families",
   "Riis describes crowding and suffering, not comfort."),
  ("B", "make comfortable readers feel responsible for conditions they had ignored", None),
  ("C", "advertise tenement apartments to wealthy buyers",
   "Riis exposes tenements; he does not advertise them."),
  ("D", "defend tenement landlords against their critics",
   "Riis was a reformer who exposed landlords; he did not defend them.")],
 {"A": "The passage calls the tenements crowded and the story dark. Comfort is the opposite of Riis's picture.",
  "B": "Riis tells the comfortable half that it did not know because it did not care, and that the half underneath suffered. The charge is meant to move readers to act.",
  "C": "No advertisement is in the passage. Riis writes to expose, not to sell.",
  "D": "Riis blames the community that gave the poor no other choice. Landlords are part of that blame, not its defense."},
 "Ask whom the passage addresses and what it asks of them.\n1. The passage speaks to the half on top, the comfortable readers.\n2. It charges them: they did not know because they did not care.\n3. It then shows the crowding those readers had ignored.\n4. The charge plus the evidence is a call to take responsibility and support reform.\nRemember: a passage that accuses its reader is asking the reader to act.",
 ["3.B", "6.A"], ["SOC", "PCE"], "causation", [BARRONS, FIVE_CITY, PRIN_CITY],
 prim=["Jacob A. Riis, How the Other Half Lives (1890)"]))

# ---------------------------------------------------------------- set I: Coney Island (1890-1891)
QUESTIONS.append(mcq(1890, "practice", 3, "D", "coney-island", STIM_CONEY,
 "The trade card shows crowds at the beach, a paddle steamer, amusement buildings, and an elephant-shaped hotel. What does the scene best illustrate about leisure in the Gilded Age?",
 [("A", "Leisure stayed a free, community-run affair in small towns everywhere",
   "The card shows a city amusement resort, not a small-town fair."),
  ("B", "Only the very rich could afford any leisure time",
   "The beach is crowded with ordinary people, not only the rich."),
  ("C", "Amusement parks were built by the federal government",
   "No government building is shown; the resort was a private business."),
  ("D", "Leisure had become a commercial business, with crowds paying for amusements", None)],
 {"A": "Town fairs and dances were the old pattern. Coney Island is the new one: a for-profit resort in the city.",
  "B": "The crowd on the beach is large and mixed. Commercial leisure reached far beyond the rich.",
  "C": "The buildings are private amusement businesses, not government projects.",
  "D": "A crowded beach, a steamer bringing visitors, and rows of amusement buildings show leisure sold as a business."},
 "Read the scene as a business, not only as a beach.\n1. The beach is crowded, and a steamer brings still more visitors.\n2. Behind the beach stand amusement buildings, a tower, and a hotel.\n3. Background from the books: for-profit ventures in the city replaced community fairs, and Coney Island was the most successful.\n4. Crowds plus amusements plus a hotel mean leisure sold for money.\nRemember: when crowds gather around buildings built to entertain them, leisure is a business.",
 ["2.A"], ["SOC", "ARC"], "continuity-change", [BARRONS_LEISURE, FIVE_AFFL, PRIN_CITY],
 prim=["Scene at Coney Island chromolithograph trade card, Lindner, Eddy and Clauss, ca. 1885-1896"],
 figs=FIG_CONEY(1890)))

QUESTIONS.append(mcq(1891, "practice", 3, "A", "coney-island", STIM_CONEY,
 "The small numbers on the boys' outfits show the card also advertised children's clothing. What does that detail best show about the card as evidence?",
 [("A", "Made to sell, it shows the leisure buyers were meant to picture", None),
  ("B", "It proves every boy at Coney Island wore the very same suit",
   "Numbered outfits in an ad do not prove what every boy wore."),
  ("C", "It proves the beach was empty on most days",
   "The card shows a crowded beach, not an empty one."),
  ("D", "It shows the card was drawn by the boys themselves",
   "The card was published by a New York firm, not drawn by children.")],
 {"A": "A trade card is advertising. Its sunny beach scene is the picture the firm chose to sell clothes, so it shows the leisure buyers were meant to imagine.",
  "B": "An ad shows its own goods. It cannot prove what other boys wore.",
  "C": "The beach in the picture is crowded. Empty is the opposite of what is shown.",
  "D": "The publisher's name is printed on the card: Lindner, Eddy and Clauss of New York."},
 "Ask what the card was made to do.\n1. The numbers mark outfits for sale, so the card is an advertisement.\n2. Advertisements show their subject in its best light.\n3. The cheerful crowd and bright beach are the leisure the firm wanted buyers to picture.\n4. So the card is evidence about how leisure was sold, not a neutral count of a day at the beach.\nRemember: a source made to sell shows the seller's chosen picture, not the whole truth.",
 ["3.B"], ["SOC", "ARC"], "causation", [BARRONS_LEISURE, FIVE_AFFL, PRIN_CITY],
 prim=["Scene at Coney Island chromolithograph trade card, Lindner, Eddy and Clauss, ca. 1885-1896"],
 figs=FIG_CONEY(1891)))

# ---------------------------------------------------------------- SAQ 0189 (slot 1, secondary text)
SAQ189 = {
 "id": "apush-saq-0189", "lesson": "apush-u6-l4", "type": "saq", "pool": "practice",
 "unit": 6, "topics": ["6.10"], "skills": ["2.A", "3.A"], "themes": ["SOC", "WXT"],
 "reasoning": "causation", "difficulty": 3,
 "source": "original; stimulus written from the grounding books (see source_note)",
 "grounding": {"books": [BARRONS_RISE, FIVE_AFFL, PRIN_CITY]},
 "status": "draft", "stimulus_set": None,
 "stimulus": {
  "kind": "text",
  "text": ("Original secondary passage, written for this question from the grounding books:\n\n"
   "In the last decades of the nineteenth century, a class of white-collar employees became essential to industrial capitalism. Their wages rose faster than those of working-class men and women, and their workday was shorter. Women filled many lower-level white-collar jobs, learning to type as the typewriter came into use, and women were also hired as schoolteachers in growing numbers.\n\n"
   "On the eve of the Civil War there were only 100 public high schools in the United States; by 1900 there were about 6,000. The growth of the middle class went hand in hand with the commercialization of leisure: town fairs and dances gave way to for-profit ventures in the city, and Brooklyn's Coney Island, with its boardwalk, vaudeville theaters, and attractions, became the most successful large-scale amusement park."),
  "source_note": "Original secondary passage, written for this question from Barron's Premium 2027 Chapter 8 (Topic 6.10, The Rise of the Middle Class, The Commercialization of Leisure) and 5 Steps to a 5, 2024, Chapter 18 (Uneven Affluence). High-school figures: Barron's Chapter 8 (100 in 1860, about 6,000 by 1900), corroborated by the United States Bureau of Education, Statistics of Public High Schools 1919-1920, Table 1 (2,526 reporting in 1890; 6,005 in 1900)."},
 "saq_slot": 1, "totalPoints": 3,
 "parts": [
  {"part": "a", "points": 1,
   "prompt": "Identify one way the growth of corporations changed the American workforce in the Gilded Age.",
   "modelAnswer": "Corporations needed managers, clerks, salespeople, and accountants to run their operations, creating a white-collar workforce that worked with paper rather than tools. These office workers earned salaries and worked shorter days than factory laborers.",
   "scoring": [{"points": 1,
     "criterion": "Earns the point for identifying one corporate-driven workforce change, such as the creation of white-collar office jobs or the hiring of managers, clerks, and accountants.",
     "notEarned": "Naming industrialization in general without stating a workforce change does not earn the point."}]},
  {"part": "b", "points": 1,
   "prompt": "Explain how the expansion of public high schools was connected to the growth of the middle class.",
   "modelAnswer": "The new offices and schools needed literate workers, and high schools supplied them: graduates became clerks, typists, and teachers. In turn, middle-class families sent their children to high school in larger numbers, so schooling and the middle class grew together.",
   "scoring": [{"points": 1,
     "criterion": "Earns the point for explaining one link between high schools and the middle class, such as schools supplying literate office workers or middle-class families using high schools for their children.",
     "notEarned": "Stating only that high schools grew, without linking that growth to the middle class, does not earn the point."}]},
  {"part": "c", "points": 1,
   "prompt": "Evaluate the extent to which the commercialization of leisure changed American life in the Gilded Age.",
   "modelAnswer": "It changed leisure a great deal for city dwellers: for-profit parks, vaudeville, and circuses replaced community fairs and gave the middle class new ways to spend free time and money. But the change was limited, because leisure still depended on income and free time, which factory workers had far less of, and rural Americans saw little of it.",
   "scoring": [{"points": 1,
     "criterion": "Earns the point for a judgment about the extent of change that weighs both the spread of commercial leisure and a limit on it, such as workers' lack of time and money or the limited reach beyond cities.",
     "notEarned": "Describing Coney Island without judging how far the change reached does not earn the point."}]},
 ]}

# ---------------------------------------------------------------- SAQ 0190 (slot 2, primary text)
SAQ190 = {
 "id": "apush-saq-0190", "lesson": "apush-u6-l4", "type": "saq", "pool": "practice",
 "unit": 6, "topics": ["6.10"], "skills": ["3.B", "2.A"], "themes": ["SOC", "PCE"],
 "reasoning": "causation", "difficulty": 3,
 "source": "original; stimulus is a verbatim public-domain primary source (see source_note)",
 "grounding": {"books": [BARRONS, FIVE_CITY, PRIN_CITY],
               "primary_sources": ["Jacob A. Riis, How the Other Half Lives (1890)"]},
 "status": "draft", "stimulus_set": None,
 "stimulus": {
  "kind": "text",
  "text": ("\u201cWhat are you going to do about it? is the question of to-day. It was asked once of our city in taunting defiance by a band of political cutthroats, the legitimate outgrowth of life on the tenement-house level. Law and order found the answer then and prevailed.\u201d\n\n"
   "\u201cThe story is dark enough, drawn from the plain public records, to send a chill to any heart. If it shall appear that the sufferings and the sins of the \u201cother half,\u201d and the evil they breed, are but as a just punishment upon the community that gave it no other choice, it will be because that is the truth.\u201d\n\n"
   "(Jacob A. Riis, How the Other Half Lives, 1890, Introduction)"),
  "source_note": "Jacob A. Riis, How the Other Half Lives (Charles Scribner's Sons, 1890), Introduction. Public domain; wording checked against the Project Gutenberg text."},
 "saq_slot": 2, "totalPoints": 3,
 "parts": [
  {"part": "a", "points": 1,
   "prompt": "Identify the question Riis says faces the city in the passage.",
   "modelAnswer": "The question is what the city will do about the tenements. Riis quotes it directly in the passage, and he notes that law and order found the answer once before.",
   "scoring": [{"points": 1,
     "criterion": "Earns the point for identifying the question Riis names, \u201cWhat are you going to do about it?\u201d, as the question facing the city about tenement conditions.",
     "notEarned": "Quoting the passage without naming the question it poses does not earn the point."}]},
  {"part": "b", "points": 1,
   "prompt": "Explain why Riis believed the sufferings of the \u201cother half\u201d were the community's fault.",
   "modelAnswer": "Riis argues that the community gave tenement dwellers no other choice of housing, so their sufferings and the evils that grew from them were a just punishment upon that community. The blame falls on the city that allowed the tenements, not only on the people who lived in them.",
   "scoring": [{"points": 1,
     "criterion": "Earns the point for explaining Riis's reasoning, such as the community giving the poor no other choice of housing and therefore bearing the blame for the suffering that followed.",
     "notEarned": "Saying only that tenement life was hard, without explaining why Riis blamed the community, does not earn the point."}]},
  {"part": "c", "points": 1,
   "prompt": "Evaluate the extent to which Riis's book changed how middle-class Americans viewed the poor.",
   "modelAnswer": "It changed views a great deal among reform-minded readers: his photographs and reporting made slum conditions visible and fed settlement houses, charity work, and later housing reform. But the change was limited, because many readers still blamed the poor themselves, and the first strong tenement law came only in 1901, more than a decade after his book.",
   "scoring": [{"points": 1,
     "criterion": "Earns the point for a judgment about the extent of change that weighs both the book's effect on reform-minded readers and a limit on it, such as continued blame of the poor or the slow arrival of tenement law.",
     "notEarned": "Saying only that the book was popular, without judging how far views changed, does not earn the point."}]},
 ]}

# ---------------------------------------------------------------- DBQ 0064
DBQ64 = {
 "id": "apush-dbq-0064", "lesson": "apush-u6-l4", "type": "dbq", "pool": "practice",
 "unit": 6, "topics": ["6.10"], "skills": ["6.A", "6.B"], "themes": ["SOC", "WXT"],
 "reasoning": "continuity-change", "difficulty": 4,
 "source": "original; documents are public-domain primary sources or data from the United States Census Bureau (see each document's sourcing note)",
 "grounding": {"books": [BARRONS, FIVE_AFFL, PRIN_CITY],
  "primary_sources": [
   "Andrew Carnegie, \u201cWealth,\u201d North American Review, June 1889",
   "Jacob A. Riis, How the Other Half Lives (1890)",
   "H. Leh and Company newspaper advertisement, Allentown, Pennsylvania, 1890",
   "Remington Standard typewriter, 1890",
   "United States Census Bureau, urban population figures, 1870-1890",
   "Scene at Coney Island chromolithograph trade card, Lindner, Eddy and Clauss, ca. 1885-1896",
   "Charlotte Perkins Gilman, Women and Economics (1898)"]},
 "status": "draft", "stimulus_set": None,
 "prompt": "Evaluate the extent to which the growth of the middle class changed American society in the period 1865\u20131898.",
 "documents": [
  {"n": 1, "kind": "text", "date": "1889",
   "title": "Carnegie on the Administration of Wealth",
   "source": "Andrew Carnegie, \u201cWealth,\u201d North American Review, June 1889. Public domain.",
   "sourcing": "A steel maker writing for a magazine read by the educated middle class, arguing that the rich should give during their lives.",
   "text": "\u201cThere are but three modes in which surplus wealth can be disposed of. It can be left to the families of the decedents; or it can be bequeathed for public purposes; or, finally, it can be administered during their lives by its possessors....\n\nThis policy would work powerfully to induce the rich man to attend to the administration of wealth during his life, which is the end that society should always have in view, as being that by far most fruitful for the people.\u201d"},
  {"n": 2, "kind": "text", "date": "1890",
   "title": "Riis on the Tenements",
   "source": "Jacob A. Riis, How the Other Half Lives (Charles Scribner's Sons, 1890), Introduction. Public domain.",
   "sourcing": "A Danish immigrant and police reporter writing to show comfortable readers the slum conditions they ignored.",
   "text": "\u201cIn New York ... the boundary line of the Other Half lies through the tenements. ... To-day three-fourths of its people live in the tenements, and the nineteenth century drift of the population to the cities is sending ever-increasing multitudes to crowd them.\u201d"},
  {"n": 3, "kind": "image", "date": "1890",
   "title": "Department-Store Advertisement",
   "source": "Newspaper advertisement for H. Leh and Company, Allentown, Pennsylvania, 1890. Public domain; image from the shared image pool.",
   "sourcing": "A store's own advertisement, made to bring shoppers in; it shows what the store wanted customers to see.",
   "figure": "u6/original-u6-midclass-03.jpg"},
  {"n": 4, "kind": "image", "date": "1890",
   "title": "The Office Typewriter",
   "source": "Remington Standard typewriter, 1890. Public domain; image from the shared image pool.",
   "sourcing": "An engraving of the machine that created typing jobs; it shows the tool, not the worker who used it.",
   "figure": "u6/original-u6-midclass-02.png"},
  {"n": 5, "kind": "table", "date": "1870-1890",
   "title": "The Urban Share of the Population Grows",
   "source": "United States Census Bureau, urban population as a percentage of total population (places of 2,500 or more).",
   "sourcing": "Census figures showing the cities growing faster than the country as a whole through the period.",
   "text": "| Year | Share of Americans living in urban places |\n| 1870 | 25.7% |\n| 1880 | 28.2% |\n| 1890 | 35.1% |"},
  {"n": 6, "kind": "image", "date": "1885-1896",
   "title": "A Day at Coney Island",
   "source": "Chromolithograph trade card, \u201cScene at Coney Island,\u201d Lindner, Eddy and Clauss, New York, ca. 1885-1896. Public domain; image from the shared image pool.",
   "sourcing": "A trade card made to sell children's clothing; its cheerful beach scene is the leisure the firm wanted buyers to picture.",
   "figure": "u6/u6-coney-island-scene.jpg"},
  {"n": 7, "kind": "text", "date": "1898",
   "title": "Gilman on Women's Work",
   "source": "Charlotte Perkins Gilman, Women and Economics (1898), Chapters 8 and 10. Public domain.",
   "sourcing": "A reform writer arguing that women's lives should reach beyond the home, at a time when women were entering offices and schools.",
   "text": "\u201cThere is no female mind. The brain is not an organ of sex. As well speak of a female liver.\u201d\n\n\u201cOnly as we live, think, feel, and work outside the home, do we become humanly developed, civilized, socialized.\u201d"},
 ],
 "rubric": [
  {"points": 1, "skill": "6.A",
   "criterion": "Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which the growth of the middle class changed American society between 1865 and 1898, with a clear line of reasoning.",
   "notEarned": "Restating the prompt with no claim about the extent of change does not earn the point."},
  {"points": 1, "skill": "4.B",
   "criterion": "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as industrialization creating corporations and cities, the growth of urban population, or the older middle class of the early nineteenth century.",
   "notEarned": "A sentence of background with no link to the argument does not earn the point."},
  {"points": 1, "skill": "6.B",
   "criterion": "Evidence from documents (first point): earns the point for describing specific and relevant evidence from at least three documents to support an argument about the middle class and American society.",
   "notEarned": "Using fewer than three documents, or quoting documents without describing what they show, does not earn the point."},
  {"points": 1, "skill": "6.B",
   "criterion": "Evidence from documents (second point): earns the point for using the content of at least six documents to support an argument, with the evidence accurately described and tied to the claim.",
   "notEarned": "Using fewer than six documents, or listing documents without connecting them to the argument, does not earn the point."},
  {"points": 1, "skill": "6.B",
   "criterion": "Evidence beyond the documents: earns the point for describing a specific and relevant example beyond the documents, such as Hull House (1889), the expansion of public high schools from 100 in 1860 to about 6,000 by 1900, or electric streetcars and streetcar suburbs.",
   "notEarned": "A general statement with no specific example beyond the documents does not earn the point."},
  {"points": 1, "skill": "3.B",
   "criterion": "Sourcing: earns the point for explaining the relevance of a document's author, purpose, audience, or historical situation to the argument, for at least two documents.",
   "notEarned": "Identifying an author without explaining why it matters, or sourcing only one document, does not earn the point."},
  {"points": 1, "skill": "6.B",
   "criterion": "Complexity: earns the point for demonstrating a complex understanding, such as qualifying the extent of change, showing that the middle class both benefited from industrialization and criticized its harms, or explaining why the same growth produced different results for men and women, or for the middle class and the poor.",
   "notEarned": "A second example with no qualification or weighing does not earn the point."},
 ],
 "modelOutline": (
  "Thesis: Between 1865 and 1898 the growth of the middle class changed American society a great deal, creating new work, new shopping, new suburbs, and new reform energy, though the change reached the cities far more than the countryside and left the poor behind.\n"
  "Context: Industrialization built giant corporations and crowded cities, while the urban share of the population rose from about a quarter in 1870 to over a third in 1890, and the old middle class of small shopkeepers and farmers gave way to salaried office workers.\n"
  "Evidence: Documents 1 and 7 show the ideas that came with the new class, Carnegie's duty of giving and Gilman's claim for women's work outside the home.\n"
  "Evidence continued: Documents 3 and 4 show its daily life, advertised prices and brand names in a department-store ad and the typewriter that filled offices with women typists. Document 5 measures the city growth behind it all, and Document 6 shows its leisure, a crowded commercial beach. Document 2 shows its other side, the tenements the middle class looked down on and then tried to reform.\n"
  "Beyond the documents: Hull House opened in Chicago in 1889, public high schools grew from 100 in 1860 to about 6,000 by 1900, and electric streetcars let families buy homes in early suburbs.\n"
  "Sourcing: Carnegie writes as a rich man defending his own class to magazine readers, while Riis writes as a reporter accusing comfortable readers of not caring; the Leh ad and the Coney Island card were both made to sell, so they show the shopping and leisure firms wanted buyers to picture.\n"
  "Complexity: The change was real but uneven. The middle class bought the new economy's goods and took its salaries, yet its reformers attacked the slums and the abuses the same economy produced, so one class both carried industrialization forward and tried to fix it."),
 "totalPoints": 7}

# ---------------------------------------------------------------- write + self-checks
BANNED = [r"\btrap\b", r"trick question", r"\bgotcha\b", r"fall for",
          r"designed to catch", r"don't be fooled", r"watch out for"]
def words(s):
    return len(str(s).split())

def check_all(qs):
    errs, warns = [], []
    from collections import Counter, defaultdict
    keys = Counter(); diffs = Counter()
    sets = defaultdict(list); stim_texts = {}
    for q in qs:
        qid = q["id"]
        for pat in BANNED:
            blob = json.dumps(q)
            if re.search(pat, blob, re.I):
                errs.append(f"{qid}: banned phrase {pat!r}")
        if q["type"] == "mcq":
            keys[q["answerKey"]] += 1
            diffs[q["difficulty"]] += 1
            sets[q["stimulus_set"]].append(qid)
            st = q["stimulus"].get("text", "")
            if q["stimulus_set"] in stim_texts and stim_texts[q["stimulus_set"]] != st:
                errs.append(f"{qid}: stimulus text differs within set {q['stimulus_set']}")
            stim_texts[q["stimulus_set"]] = st
            opts = q["options"]
            kw = words([o["text"] for o in opts if o["key"] == q["answerKey"]][0])
            longest_other = max(words(o["text"]) for o in opts if o["key"] != q["answerKey"])
            if kw > longest_other + 1:
                errs.append(f"{qid}: key option {kw}w vs longest distractor {longest_other}w (sole longest by >1)")
            g = q["rationales"]["general"]
            gw = words(g)
            if not (60 <= gw <= 120):
                errs.append(f"{qid}: general {gw}w (want 60-120)")
            if "Remember:" not in g:
                errs.append(f"{qid}: general lacks Remember:")
            qw = words(q["stem"]) + sum(words(o["text"]) for o in opts) + words(st)
            if gw >= qw:
                errs.append(f"{qid}: general {gw}w >= question {qw}w")
            for letter in "ABCD":
                r = q["rationales"][letter]
                lines = [l for l in r.split("\n") if l.strip()]
                if len(lines) > 2:
                    errs.append(f"{qid}: rationale {letter} {len(lines)} lines")
                if len(r.strip()) < 25:
                    errs.append(f"{qid}: rationale {letter} too short")
                # key rationale 1-3 sentences (strip quoted blocks first)
                if letter == q["answerKey"]:
                    bare = re.sub(r"\u201c.*?\u201d", "", r)
                    ns = len([x for x in re.split(r"[.!?]\s+", bare.strip()) if x.strip()])
                    if not (1 <= ns <= 3):
                        errs.append(f"{qid}: key rationale {ns} sentences (want 1-3)")
            for o in opts:
                if o["key"] == q["answerKey"]:
                    if "misconception" in o:
                        errs.append(f"{qid}: key carries misconception")
                elif len(o.get("misconception", "")) < 10:
                    errs.append(f"{qid}: distractor {o['key']} misconception short")
            for f in q.get("figures", []):
                p = os.path.join(POOL, f["file"])
                if not os.path.isfile(p):
                    errs.append(f"{qid}: figure missing {f['file']}")
                if len(f["alt"]) < 20:
                    errs.append(f"{qid}: alt too short")
                if len(f["caption"].split()) > 35:
                    errs.append(f"{qid}: caption over 35 words")
            for blk in [q["stem"]] + [o["text"] for o in opts]:
                if words(blk) > 90:
                    errs.append(f"{qid}: block over 90w")
            for blk in g.split("\n"):
                if words(blk) > 90:
                    errs.append(f"{qid}: general line over 90w")
        elif q["type"] == "saq":
            for p in q["parts"]:
                bare = re.sub(r"\u201c.*?\u201d", "", p["modelAnswer"])
                ns = len([x for x in re.split(r"[.!?]\s+", bare.strip()) if x.strip()])
                if not (2 <= ns <= 4):
                    errs.append(f"{qid} part {p['part']}: modelAnswer {ns} sentences (want 2-4)")
                if words(p["modelAnswer"]) > 90:
                    errs.append(f"{qid} part {p['part']}: modelAnswer over 90w")
        elif q["type"] == "dbq":
            if len(q["documents"]) != 7:
                errs.append(f"{qid}: {len(q['documents'])} documents")
            if sum(r["points"] for r in q["rubric"]) != 7:
                errs.append(f"{qid}: rubric sums to {sum(r['points'] for r in q['rubric'])}")
            if q["totalPoints"] != 7:
                errs.append(f"{qid}: totalPoints != 7")
            for d in q["documents"]:
                if d.get("figure"):
                    if not os.path.isfile(os.path.join(POOL, d["figure"])):
                        errs.append(f"{qid} doc {d['n']}: figure missing {d['figure']}")
                for blk in (d.get("text") or "").split("\n\n"):
                    if words(blk) > 90 and d["kind"] == "text":
                        pass  # quoted source text is exempt
            for blk in q["modelOutline"].split("\n"):
                if words(blk) > 90:
                    errs.append(f"{qid}: modelOutline paragraph over 90w: {blk[:60]!r}")
    for s, ids in sets.items():
        if not (2 <= len(ids) <= 5):
            errs.append(f"set {s}: {len(ids)} questions (want 2-5)")
    print("key distribution:", dict(keys), "| difficulty:", dict(diffs))
    print("sets:", {s: len(v) for s, v in sets.items()})
    for w in warns:
        print("WARN:", w)
    for e in errs:
        print("ERROR:", e)
    return errs

def main():
    allq = QUESTIONS + [SAQ189, SAQ190, DBQ64]
    errs = check_all(allq)
    if errs:
        print(f"SELF-CHECK FAILED: {len(errs)} errors; files NOT written")
        return 1
    for q in allq:
        path = os.path.join(QDIR, q["id"] + ".json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(q, f, indent=1, ensure_ascii=False)
            f.write("\n")
        print("wrote", path)
    print(f"OK: {len(allq)} files written (28 MCQ, 2 SAQ, 1 DBQ)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
