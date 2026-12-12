#!/usr/bin/env python3
"""Write APUSH Unit 4 Topic 4.12 (African Americans in the Early Republic):
30 MCQ + 2 SAQ + 1 DBQ + 1 LEQ. All draft status. Stimuli verified against
published texts and the U.S. Census (see source_note fields).
Run: python3 tools/write_u4t412.py  (from build/passmaster/)
"""
import json, os, re, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QDIR = os.path.join(ROOT, "questions")
POOL = "/home/hatch/workspace/apush/assets/images"

G_A = {"book": "barrons-2027", "chapter": "Chapter 6",
       "section": "Topic 4.12 African Americans in the Early Republic, A. Slave Rebellions"}
G_B = {"book": "barrons-2027", "chapter": "Chapter 6",
       "section": "Topic 4.12 African Americans in the Early Republic, B. The Cultures of African-American Communities"}
G_5S = {"book": "5steps-2024", "chapter": "Chapter 13", "section": "An Age of Reform"}
G_PR = {"book": "princeton-25e", "chapter": "Chapter 8", "section": "The Abolition Movement"}
G_PR2 = {"book": "princeton-25e", "chapter": "Chapter 8", "section": "Religious and Social Movements"}

# --- verified stimuli -------------------------------------------------------
S_WALKER = ('"Let no man of us budge one step, and let slave-holders come to beat us from '
 'our country. America is more our country, than it is the whites\u2014we have enriched '
 'it with our blood and tears." \u2014 David Walker, Appeal to the Coloured Citizens '
 'of the World, September 28, 1829')
S_REBELLIONS = ('Gabriel: In 1800, Gabriel, an enslaved blacksmith in Richmond, Virginia, '
 'planned a rising with as many as a thousand men, hoping to win freedom and a republican '
 'government. A heavy rainstorm delayed the march, two enslaved men warned their owners, '
 'and the militia stopped the rising before it began. Gabriel and 26 others were hanged.\n\n'
 'Denmark Vesey: In 1822, Denmark Vesey, a free Black carpenter in Charleston, South '
 'Carolina, and a leader in the city\u2019s Black Methodist church, was tried for plotting a '
 'rising. He and others were hanged. The main evidence against him came from testimony in '
 'court by accused men facing punishment themselves, so historians still argue about '
 'whether a plot existed at all.')
S_TURNER = ('"And about this time I had a vision\u2014and I saw white spirits and black spirits '
 'engaged in battle, and the sun was darkened\u2014the thunder rolled in the heavens, and '
 'blood flowed in streams\u2014and I heard a voice saying, \u201cSuch is your luck, such you '
 'are called to see, and let it come rough or smooth, you must surely bear it.\u201d" '
 '\u2014 Nat Turner, speaking to Thomas R. Gray, The Confessions of Nat Turner, 1831.\n\n'
 'After the rising was put down, Virginia\u2019s legislature debated ending slavery but '
 'passed no law, and Southern states tightened the laws governing enslaved people.')
S_CENSUS = ('Black population of the United States, counted by the federal census:\n\n'
 '| Year | Enslaved people | Free Black people |\n| --- | --- | --- |\n| 1790 | 697,681 | 59,527 |\n| 1800 | 893,602 | 108,435 |\n| 1820 | 1,538,022 | 233,634 |\n| 1840 | 2,487,355 | 386,293 |\n\n'
 'Congress banned the importation of enslaved people from abroad, effective '
 'January 1, 1808.')
S_INSTITUTIONS = ('The church: In 1816, Richard Allen and other Black Methodist ministers in '
 'Philadelphia formed the African Methodist Episcopal Church, the first independent Black '
 'denomination in the United States. Allen, who had bought his own freedom from slavery, '
 'became its first bishop. Black Methodists had left white-led churches after Black '
 'worshippers were pulled from their knees at prayer.\n\n'
 'The speaker: "Tell us no more of southern slavery; for with few exceptions, although I '
 'may be very erroneous in my opinion, yet I consider our condition but little better than '
 'that." \u2014 Maria W. Stewart, speaking at Franklin Hall, Boston, September 21, 1832.\n\n'
 'The school: In 1833, Prudence Crandall, a white Quaker teacher, opened a school for '
 'Black girls in Canterbury, Connecticut. Townspeople attacked the school and forced it to '
 'close in 1834.\n\n'
 'The stories and songs: Enslaved people told Br\u2019er Rabbit stories, in which the weak '
 'rabbit outwits the strong, and made music on fiddles and banjos built from gourds and '
 'horsehair, mixing African and Southern traditions.')
S_JOURNAL = ('"We wish to plead our own cause. Too long have others spoken for us. Too long '
 'has the publick been deceived by misrepresentations, in things which concern us dearly." '
 '\u2014 Freedom\u2019s Journal, first issue, March 16, 1827.\n\n'
 'The paper was founded in New York City by John Brown Russwurm and Samuel Cornish, the '
 'first newspaper owned and run by Black Americans.')
S_CIVIC = ('Free Black men organized to defend their rights. In September 1830, delegates '
 'from several Northern states met at Mother Bethel Church in Philadelphia, chose Richard '
 'Allen as president, and formed a society to improve the condition of free people of color '
 'and plan a settlement in Canada.\n\n'
 'At the same time, Northern states were narrowing Black '
 'men\u2019s rights: New York\u2019s 1821 constitution dropped the property test for white '
 'voters but kept a $250 property requirement for Black voters, and Pennsylvania\u2019s 1838 '
 'constitution limited the vote to white men. New York had ended slavery only gradually, '
 'with final emancipation in 1827.')
S_DOUGLASS_IMG = ('This daguerreotype portrait of Frederick Douglass, made by Samuel J. Miller '
 'in 1847\u20131852, shows Douglass from the chest up, dressed as a respectable gentleman in '
 'a dark coat, white shirt, and bow tie, staring straight at the viewer with a stern '
 'expression.\n\n'
 '"You have seen how a man was made a slave; you shall see how a slave was made a man." '
 '\u2014 Frederick Douglass, Narrative of the Life of Frederick Douglass, 1845, on his fight '
 'with the overseer Edward Covey in August 1833.')
S_1840S = ('"Brethren, arise, arise! Strike for your lives and liberties. Now is the day and '
 'the hour. . . . Rather die freemen than live to be slaves. Remember that you are FOUR '
 'MILLIONS!" \u2014 Henry Highland Garnet, "An Address to the Slaves of the United States," '
 'National Negro Convention, Buffalo, New York, August 1843.\n\n'
 '"Right is of no Sex\u2014Truth is of no Color\u2014God is the Father of us all, and we are '
 'all brethren." \u2014 Motto of The North Star, Frederick Douglass\u2019s newspaper, first '
 'issue, December 3, 1847.\n\n'
 'The convention refused to endorse Garnet\u2019s address, by a single vote, and Douglass '
 'spoke against it.')

FIG_DOUGLASS = {"id": "fig-apush-mcq-1130", "file": "u4/frederick-douglass-miller-1847-52.jpg",
 "source_url": "https://commons.wikimedia.org/wiki/File:Frederick_Douglass_by_Samuel_J_Miller,_1847-52.jpg",
 "license": "Public domain",
 "caption": "Frederick Douglass, daguerreotype by Samuel J. Miller, 1847-1852.",
 "alt": "A daguerreotype portrait of Frederick Douglass from the chest up, wearing a dark coat, white shirt, and bow tie, staring straight at the viewer"}

def mcq(num, pool, diff, key, skills, themes, reasoning, books, prim, stim_kind,
        stim_text, stim_note, set_id, source, stem, opts, rats, general, figures=None):
    options = []
    for k, text, misc in opts:
        o = {"key": k, "text": text}
        if misc:
            o["misconception"] = misc
        options.append(o)
    q = {"id": f"apush-mcq-{num}", "type": "mcq", "unit": 4, "topics": ["4.12"],
         "lesson": "apush-u4-l5", "status": "draft", "pool": pool, "difficulty": diff,
         "answerKey": key, "skills": skills, "themes": themes, "reasoning": reasoning,
         "grounding": {"books": books, "primary_sources": prim},
         "stimulus": {"kind": stim_kind, "text": stim_text, "source_note": stim_note},
         "stimulus_set": set_id, "source": source, "stem": stem,
         "options": options, "rationales": dict(rats, general=general)}
    if figures:
        if figures: q["figures"] = figures
    return q

TEST_MCQ = {1109, 1114, 1119, 1124, 1129}
def pool_of(n):
    return "test" if n in TEST_MCQ else "practice"

QUESTIONS = []
def add(q):
    QUESTIONS.append(q)

# --- Set A: walker-appeal-29 (1106-1109) --------------------------------------
NOTE_WALKER = ("Verbatim public-domain quotation from David Walker, Appeal to the "
 "Coloured Citizens of the World (Boston, September 28, 1829). Wording checked against "
 "the Documenting the American South electronic edition.")
add(mcq(1106, pool_of(1106), 3, "C", ["3.A", "2.A"], ["SOC", "PCE"], "causation",
 [G_A, G_B, G_PR], ["David Walker, Appeal to the Coloured Citizens of the World, 1829"],
 "text", S_WALKER, NOTE_WALKER, "walker-appeal-29",
 "original; stimulus is a verbatim public-domain quotation from David Walker (1829)",
 "Walker calls America \u201cmore our country\u201d than the whites\u2019. That claim rests mainly on which of the following?",
 [("A", "The Constitution had already granted Black Americans full citizenship",
   "Walker argues Black Americans have earned a claim to the country, not that the law already gives it to them."),
  ("B", "Black Americans should leave the United States for Africa",
   "Walker says the opposite: let no man of us budge one step."),
  ("C", "Black labor built American wealth, giving Black Americans a claim to it", None),
  ("D", "White Americans had invited Black workers to share the country equally",
   "Walker speaks of slaveholders beating Black people from their homes, not of an invitation.")],
 {"A": "Walker never says the Constitution granted Black Americans citizenship. He argues they have earned a claim to the country.",
  "B": "Walker says the opposite: \u201cLet no man of us budge one step.\u201d Leaving for Africa is the plan he rejects.",
  "C": "Walker says Black Americans enriched America with their blood and tears. That labor is his proof that the country belongs to them too.",
  "D": "Nothing in the passage shows white Americans inviting Black workers to share the country. Walker speaks of beatings and driving out."},
 "1. Find Walker\u2019s proof. He does not point to a law. He points to blood and tears, the labor that enriched America.\n"
 "2. Ask what the proof is meant to win. Walker wants Black Americans to stay and claim the country as their own.\n"
 "3. Rule out leaving. \u201cLet no man of us budge one step\u201d rejects the colonization plan outright.\n"
 "Background: Walker published the Appeal in Boston in 1829, and Southern states soon banned it.\n"
 "Remember: when a writer says \u201cwe built this,\u201d ask what right the building is meant to prove."))
add(mcq(1107, pool_of(1107), 3, "B", ["3.D", "1.B"], ["SOC", "MIG"], "comparison",
 [G_A, G_B, G_PR], ["David Walker, Appeal to the Coloured Citizens of the World, 1829"],
 "text", S_WALKER, NOTE_WALKER, "walker-appeal-29",
 "original; stimulus is a verbatim public-domain quotation from David Walker (1829)",
 "Walker\u2019s position differs most directly from the American Colonization Society\u2019s plan in that Walker",
 [("A", "wanted slavery to end only after slave owners were paid",
   "Walker calls for resistance now, not for a paid and gradual end."),
  ("B", "insisted Black Americans should stay and claim rights in the United States", None),
  ("C", "believed Black and white Americans could never live in the same country",
   "That belief belonged to colonization supporters, not to Walker."),
  ("D", "asked white abolitionists to speak for enslaved people",
   "Walker speaks to Black readers himself and calls them to act.")],
 {"A": "Walker does not ask owners to wait for payment. He calls on Black Americans to resist and to stay.",
  "B": "The Colonization Society wanted free Black Americans sent to Africa. Walker answers: do not budge one step.",
  "C": "Walker argues America is more Black Americans\u2019 country than the whites\u2019. He claims a shared country, not a separate one.",
  "D": "Walker writes to his brethren, not to white abolitionists. He wants Black readers to speak and act for themselves."},
 "1. Name the Colonization Society\u2019s plan. It sent free Black Americans to Africa.\n"
 "2. Name Walker\u2019s answer. Do not budge one step; America is more our country than the whites\u2019.\n"
 "3. Name the split. Both sides opposed slavery, but they differed over staying versus leaving.\n"
 "Background: The Colonization Society was founded in 1817, and about 12,000 Black Americans went to Liberia by the Civil War.\n"
 "Remember: two plans can agree that slavery is wrong and still differ over where free people belong."))
add(mcq(1108, pool_of(1108), 4, "D", ["2.B", "5.B"], ["SOC", "PCE"], "causation",
 [G_A, G_B, G_PR], ["David Walker, Appeal to the Coloured Citizens of the World, 1829"],
 "text", S_WALKER, NOTE_WALKER, "walker-appeal-29",
 "original; stimulus is a verbatim public-domain quotation from David Walker (1829)",
 "Southern legislatures declared Walker\u2019s pamphlet seditious and punished anyone caught distributing it. That reaction best shows that Southern leaders",
 [("A", "agreed with Walker\u2019s reading of the Declaration of Independence",
   "Leaders who agreed would not ban the pamphlet and punish its readers."),
  ("B", "believed most enslaved people could not read",
   "If they thought no enslaved person could read, a ban on distribution would be pointless."),
  ("C", "thought the pamphlet would persuade Northern whites to free the slaves",
   "Walker addressed Black readers, and the laws punished distribution in the South."),
  ("D", "feared Black readers in the South would hear Walker\u2019s call to resist", None)],
 {"A": "Banning a pamphlet is not agreement. Southern legislatures called the Appeal seditious and punished its distributors.",
  "B": "The ban itself shows the fear: the words could reach readers and move them. A book no one can read needs no ban.",
  "C": "Walker wrote to his brethren, Black Americans, not to Northern whites. The laws aimed at readers in the South.",
  "D": "Walker called on Black Americans to resist, and his pamphlet reached the South. The laws aimed to stop that call from spreading."},
 "1. Ask who the laws targeted. They punished distributing the pamphlet in the South.\n"
 "2. Ask why a pamphlet needs a law. Its words could move readers to resist.\n"
 "3. Name the fear. Southern leaders feared Walker\u2019s call reaching enslaved and free Black readers.\n"
 "Background: Walker, a free Black Bostonian, published the Appeal in 1829, and Southern states soon banned it.\n"
 "Remember: a law banning a book tells you whose ears its words were thought to reach."))
add(mcq(1109, pool_of(1109), 4, "A", ["2.A", "3.A"], ["SOC", "ARC"], "causation",
 [G_A, G_B, G_PR], ["David Walker, Appeal to the Coloured Citizens of the World, 1829"],
 "text", S_WALKER, NOTE_WALKER, "walker-appeal-29",
 "original; stimulus is a verbatim public-domain quotation from David Walker (1829)",
 "Walker addresses his Appeal to \u201cmy brethren,\u201d his fellow Black Americans, rather than to white slaveholders. That choice of audience best shows that Walker",
 [("A", "wanted Black readers to wake up and act for themselves", None),
  ("B", "believed white slaveholders would free their slaves if asked politely",
   "Walker speaks of slaveholders beating Black people from their country, not of polite requests."),
  ("C", "wrote only for readers who already agreed with him",
   "Walker says he wants to awaken slumbering brethren, people not yet acting."),
  ("D", "thought the Declaration of Independence applied only to Black Americans",
   "Walker quotes the Declaration to hold white Americans to their own words.")],
 {"A": "Walker calls his readers brethren and fellow citizens, and he wants to wake them to inquiry and action. Change starts with them.",
  "B": "Nothing in the passage asks slaveholders politely for anything. Walker warns them and calls on Black readers to stand firm.",
  "C": "Walker calls his brethren slumbering. He writes to wake people up, not only to cheer those already awake.",
  "D": "Walker quotes \u201call men are created equal\u201d against white Americans. He claims the Declaration\u2019s promise, he does not limit it."},
 "1. Note who Walker speaks to. He calls his readers brethren and fellow citizens.\n"
 "2. Note what he asks of them. He wants to awaken a spirit of inquiry in them, not to persuade slaveholders.\n"
 "3. Name the strategy. Change starts with Black readers acting for themselves.\n"
 "Background: Walker was a free Black man in Boston who sold clothing and worked in reform causes.\n"
 "Remember: always ask who a writer is talking to before asking what the writer wants."))

# --- Set B: rebellions-1800-22 (1110-1112) -------------------------------------
NOTE_REB = ("Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.12 A. Slave "
 "Rebellions, including the sourcing box on the Denmark Vesey conspiracy.")
add(mcq(1110, pool_of(1110), 3, "B", ["3.C", "1.B"], ["SOC", "PCE"], "comparison",
 [G_A, G_5S], [], "text", S_REBELLIONS, NOTE_REB, "rebellions-1800-22",
 "original; stimulus paraphrased from Barron's Premium 2027, Chapter 6, Topic 4.12 A",
 "What do Gabriel\u2019s plan and Vesey\u2019s alleged plot have in common?",
 [("A", "Both succeeded in freeing the enslaved people who joined them",
   "Both plans were stopped, and both men were hanged."),
  ("B", "Both were organized plans by Black men in Southern cities", None),
  ("C", "Both were led by enslaved preachers acting on religious visions",
   "That describes Turner, not Gabriel the blacksmith or Vesey the carpenter."),
  ("D", "Both won support from poor white neighbors who joined the rising",
   "Gabriel hoped to include poor whites, but the plan was stopped before any rising.")],
 {"A": "Neither plan succeeded. Gabriel\u2019s rising was stopped before it began, and Vesey was tried and hanged.",
  "B": "Gabriel organized in Richmond and Vesey was accused of organizing in Charleston. Both ended on the gallows.",
  "C": "Gabriel was a blacksmith and Vesey a carpenter. The preacher with visions was Nat Turner, a different man.",
  "D": "Gabriel hoped poor whites would join, but no rising happened for them to join. The plan was stopped first."},
 "1. Compare the two men. Gabriel was an enslaved blacksmith in Richmond; Vesey a free carpenter in Charleston.\n"
 "2. Compare the outcomes. Both plans were stopped, and both men were hanged with others.\n"
 "3. Note what differs. One was enslaved and one free, but both organized in cities.\n"
 "Background: Gabriel planned his rising in 1800; Vesey was tried in 1822.\n"
 "Remember: when two cases are set side by side, first list what matches, then what differs."))
add(mcq(1111, pool_of(1111), 4, "C", ["2.C", "3.B"], ["ARC", "SOC"], "causation",
 [G_A], [], "text", S_REBELLIONS, NOTE_REB, "rebellions-1800-22",
 "original; stimulus paraphrased from Barron's Premium 2027, Chapter 6, Topic 4.12 A",
 "A historian using the court records of Vesey\u2019s trial as evidence about what Vesey planned should be most careful about which of the following?",
 [("A", "The records were written in Charleston, where the trial took place",
   "Place alone does not make a record unreliable."),
  ("B", "The records survive only in copies made after the Civil War",
   "No such gap is shown; the problem is who spoke and why."),
  ("C", "The testimony came from accused men who may have pleased their prosecutors", None),
  ("D", "The records describe a plot that no historian has ever questioned",
   "Historians still argue about whether a plot existed at all.")],
 {"A": "A record made in Charleston can still be trusted. The worry is not the city, it is the witnesses.",
  "B": "Nothing says the records are late copies. The worry is the testimony itself, given by men facing punishment.",
  "C": "The main evidence is testimony by accused men who might have said what prosecutors wanted to hear to spare themselves.",
  "D": "The plot is questioned. Historians still argue about whether Vesey planned a rising at all."},
 "1. Ask who made the record. The main evidence is testimony by accused men facing punishment.\n"
 "2. Ask what those men stood to gain. Saying what prosecutors wanted could spare them.\n"
 "3. Name the limit. The record shows what the court heard, not certainly what Vesey planned.\n"
 "Background: Historians such as Michael P. Johnson have argued the trial record was shaped by officials.\n"
 "Remember: ask who spoke, and what speaking cost them, before trusting a record."))
add(mcq(1112, pool_of(1112), 4, "A", ["5.B", "1.B"], ["PCE", "SOC"], "causation",
 [G_A, G_5S], [], "text", S_REBELLIONS, NOTE_REB, "rebellions-1800-22",
 "original; stimulus paraphrased from Barron's Premium 2027, Chapter 6, Topic 4.12 A",
 "Gabriel\u2019s plan drew on the republican ideas debated by Virginia Democratic-Republicans in the 1790s. That connection best shows that",
 [("A", "enslaved people followed American political debates and used them to claim freedom", None),
  ("B", "Virginia\u2019s Democratic-Republicans had planned the rising with Gabriel",
   "Gabriel adopted their ideas; no partnership with them is shown."),
  ("C", "Gabriel hoped the federal government would send troops to free him",
   "Gabriel planned his own rising, not a rescue by federal troops."),
  ("D", "most Virginia planters supported Gabriel\u2019s republican ideas",
   "The militia stopped him and planters hanged him.")],
 {"A": "Gabriel heard republican talk in Richmond and framed his rising as a republican revolution. He turned American ideas against slavery.",
  "B": "No partnership is shown. Gabriel adopted the ideas of Virginia Democratic-Republicans; they did not plan with him.",
  "C": "Gabriel recruited a thousand men for his own rising. He did not wait for federal troops.",
  "D": "Planters did not support him. The militia stopped the rising, and Gabriel was hanged."},
 "1. Note where Gabriel worked. As a hired-out blacksmith in Richmond he met artisans and heard political talk.\n"
 "2. Note what he took from it. He framed his rising as a republican revolution, not only as revenge.\n"
 "3. Name the point. Enslaved people were not cut off from American ideas; they turned those ideas against slavery.\n"
 "Background: Gabriel was trained as a blacksmith and frequently hired out to Richmond employers.\n"
 "Remember: ideas travel through work and talk, and people shut out of power can still pick them up."))

# --- Set C: turner-confession-31 (1113-1115) -----------------------------------
NOTE_TURNER = ("Verbatim public-domain quotation from Nat Turner, speaking to Thomas R. "
 "Gray, The Confessions of Nat Turner (Baltimore, 1831). Wording checked against the "
 "Documenting the American South electronic edition. Aftermath paraphrased from "
 "Barron's Premium 2027, Chapter 6, Topic 4.12 A, and Princeton Review, Chapter 8.")
add(mcq(1113, pool_of(1113), 3, "D", ["3.A", "2.A"], ["ARC", "SOC"], "causation",
 [G_A, G_PR], ["Nat Turner, The Confessions of Nat Turner, 1831"],
 "text", S_TURNER, NOTE_TURNER, "turner-confession-31",
 "original; stimulus is a verbatim public-domain quotation from Nat Turner (1831)",
 "In the passage, Turner presents his rebellion mainly as",
 [("A", "a plan to seize land for Black farmers",
   "No land plan appears; Turner speaks of spirits and a calling."),
  ("B", "revenge against one cruel overseer",
   "Turner speaks of a divine calling, not of a single overseer."),
  ("C", "an escape to the North for himself and his family",
   "Turner stayed to fight; he did not run away."),
  ("D", "a mission God had called him to carry out", None)],
 {"A": "Turner never mentions seizing land. He speaks of a vision, spirits, and a voice giving him a task.",
  "B": "No single overseer is named. Turner describes a calling from God, not a personal revenge.",
  "C": "Turner did not flee north. He gathered followers and rose in Southampton County.",
  "D": "Turner says a voice told him what he was called to see and bear. He understood the rising as obedience to God."},
 "1. Listen to Turner\u2019s words. He speaks of visions, spirits, and a voice giving him a task.\n"
 "2. Note what is missing. He never mentions land, wages, or escape.\n"
 "3. Name the frame. Turner understood the rising as obedience to God.\n"
 "Background: Turner, an enslaved preacher in Southampton County, Virginia, led the rising in August 1831.\n"
 "Remember: when a writer tells you why he acted, start with his own reason before adding yours."))
add(mcq(1114, pool_of(1114), 4, "B", ["4.B", "5.B"], ["PCE", "SOC"], "causation",
 [G_A, G_PR], ["Nat Turner, The Confessions of Nat Turner, 1831"],
 "text", S_TURNER, NOTE_TURNER, "turner-confession-31",
 "original; stimulus is a verbatim public-domain quotation from Nat Turner (1831)",
 "After Turner\u2019s rebellion, Virginia debated ending slavery but passed no law, and Southern states tightened their laws. That sequence best shows that the rebellion",
 [("A", "convinced Southern leaders that slavery was morally wrong",
   "They tightened slavery instead of ending it."),
  ("B", "frightened white Southerners into defending slavery more harshly rather than ending it", None),
  ("C", "proved that enslaved people accepted slavery peacefully",
   "The rising proves the opposite."),
  ("D", "ended the debate over slavery in the South for a generation",
   "The debate happened because of the rising, and tighter laws kept the question alive.")],
 {"A": "If leaders were convinced slavery was wrong, they would have ended it. Instead they tightened the laws.",
  "B": "Virginia debated ending slavery, chose not to, and Southern states made the laws stricter. Fear produced harsher control.",
  "C": "A rising that killed slaveholders does not show acceptance. It shows resistance.",
  "D": "The debate did not end. Virginia held it, and the stricter laws that followed kept slavery at the center of Southern politics."},
 "1. Follow the order. A rising, then a debate, then stricter laws.\n"
 "2. Ask what the debate\u2019s failure means. Virginia considered ending slavery and chose not to.\n"
 "3. Name the result. Fear produced harsher control, not freedom.\n"
 "Background: Turner led the rising in Southampton County in August 1831, and it was put down by state and federal troops.\n"
 "Remember: a debate that ends in stricter laws is an answer, too, and a harsh one."))
add(mcq(1115, pool_of(1115), 2, "C", ["1.B", "3.A"], ["ARC", "SOC"], "causation",
 [G_A, G_PR], ["Nat Turner, The Confessions of Nat Turner, 1831"],
 "text", S_TURNER, NOTE_TURNER, "turner-confession-31",
 "original; stimulus is a verbatim public-domain quotation from Nat Turner (1831)",
 "Turner\u2019s vision of white and black spirits in battle shows that his rebellion was driven mainly by",
 [("A", "a promise of payment from Northern abolitionists",
   "No payment or Northern help appears in the passage."),
  ("B", "anger at a single slaveholder who had cheated him",
   "Turner speaks of spirits and a calling, not of one master."),
  ("C", "religious conviction that God chose him for a purpose", None),
  ("D", "a plan to win support from the Virginia legislature",
   "Turner acted against the state, not through it.")],
 {"A": "The passage never mentions Northern abolitionists or payment. Turner speaks of a vision and a voice.",
  "B": "No single master is named. Turner says he was ordained for a great purpose in the hands of the Almighty.",
  "C": "Turner prayed daily, saw spirits in battle, and heard a voice give him his task. Faith drove him.",
  "D": "Turner did not appeal to the legislature. He rose against the order the legislature defended."},
 "1. Read the vision. Spirits battle, the sun darkens, blood flows, and a voice gives Turner a task.\n"
 "2. Connect it to his life. Turner prayed daily and believed he was ordained for a great purpose.\n"
 "3. Name the driver. Faith, not pay or politics, moved him.\n"
 "Background: Turner was an enslaved preacher in Southampton County, Virginia.\n"
 "Remember: a vision in a source is evidence about belief, so ask what the believer did next."))

# --- Set D: census-table (1116-1119) ------------------------------------------
NOTE_CENSUS = ("Data table from the United States federal census, 1790-1840: free and "
 "enslaved Black population. Totals checked against the Census Bureau's Negro Population "
 "1790-1915 and Gannett, Statistics of the Negroes in the United States (1894).")
add(mcq(1116, pool_of(1116), 2, "A", ["3.B", "1.A"], ["SOC", "MIG"], "continuity-change",
 [G_A, G_B], [], "table", S_CENSUS, NOTE_CENSUS, "census-table",
 "original; data table from the United States federal census, 1790-1840",
 "According to the table, the free Black population between 1790 and 1840",
 [("A", "grew in every census shown, from about 60,000 to about 386,000", None),
  ("B", "fell as Northern states tightened their voting laws",
   "The table shows growth in every row, not a fall."),
  ("C", "remained smaller than the enslaved population in the North alone",
   "The table gives national totals, not a Northern split."),
  ("D", "passed the enslaved population by 1820",
   "In 1820 the enslaved numbered over 1.5 million and the free about 234,000.")],
 {"A": "Read the free column top to bottom: 59,527, then 108,435, then 233,634, then 386,293. It rises every time.",
  "B": "Voting laws tightened in the North, but the free population still grew in every census the table shows.",
  "C": "The table counts the whole United States. It never splits either group by region.",
  "D": "In 1820 the enslaved still outnumbered the free by more than six to one. The free never passed them."},
 "1. Read the free column top to bottom. It rises at every census shown.\n"
 "2. Compare the first and last counts. About 60,000 in 1790 becomes about 386,000 in 1840.\n"
 "3. Note the scale. The growth is real, but free people stayed a minority of Black Americans.\n"
 "Background: The census counted free and enslaved Black people separately every ten years.\n"
 "Remember: read a table down each column before comparing across columns."))
add(mcq(1117, pool_of(1117), 4, "D", ["5.A", "4.B"], ["WXT", "SOC"], "causation",
 [G_A, G_B, G_5S], [], "table", S_CENSUS, NOTE_CENSUS, "census-table",
 "original; data table from the United States federal census, 1790-1840",
 "The enslaved population kept growing after Congress banned importation in 1808. What best explains that growth?",
 [("A", "Large numbers of enslaved people kept arriving from Africa after 1808",
   "Importation was banned; smuggling was small beside the growth shown."),
  ("B", "Northern states freed their slaves and sent them south",
   "Northern emancipation freed people in the North; it did not grow the enslaved South."),
  ("C", "The census stopped counting enslaved children after 1808",
   "Children born to enslaved mothers were counted as enslaved."),
  ("D", "Children born into slavery, and the domestic trade moving enslaved people south", None)],
 {"A": "The ban closed the legal trade from Africa. The growth after 1808 came from inside the country, not from new arrivals.",
  "B": "Northern states freed enslaved people slowly, and those people stayed free in the North. They were not sent south as slaves.",
  "C": "The census counted enslaved children. Children born to enslaved mothers were born enslaved.",
  "D": "Enslaved families grew by birth, and traders moved enslaved people from the Upper South to the cotton South."},
 "1. Rule out imports. Congress banned importation from abroad, effective 1808.\n"
 "2. Ask where growth could come from inside the country. Children born to enslaved mothers were born enslaved.\n"
 "3. Ask why the South needed more workers. Cotton growers bought enslaved people and moved them south.\n"
 "Background: Historians estimate about one million enslaved people were moved south in the domestic trade between 1808 and 1865.\n"
 "Remember: when a door closes, ask which other doors stayed open."))
add(mcq(1118, pool_of(1118), 4, "B", ["3.B", "5.A"], ["SOC", "WXT"], "comparison",
 [G_A, G_B], [], "table", S_CENSUS, NOTE_CENSUS, "census-table",
 "original; data table from the United States federal census, 1790-1840",
 "Comparing the two columns, which of the following is best supported by the table?",
 [("A", "Free Black people had finally outnumbered enslaved people by the time of the 1840 census",
   "In 1840 the enslaved numbered about 2.5 million and the free about 386,000."),
  ("B", "Free numbers grew faster, but the enslaved still outnumbered them six to one in 1840", None),
  ("C", "The free Black population grew only in the North",
   "The table gives national totals only; it shows no regional split."),
  ("D", "Both groups stopped growing after the importation ban of 1808",
   "Both columns keep rising after 1808.")],
 {"A": "The free never outnumbered the enslaved. In 1840 the enslaved were about 2.5 million and the free about 386,000.",
  "B": "The free grew more than sixfold and the enslaved more than threefold, yet the enslaved still outnumbered the free by more than six to one.",
  "C": "The table counts the whole country. It cannot show where the free population grew.",
  "D": "Neither group stopped growing. Both columns rise at every census after 1808."},
 "1. Compare growth in proportion. The free rose more than sixfold; the enslaved more than threefold.\n"
 "2. Compare size in 1840. About 2.5 million enslaved people against about 386,000 free, more than six to one.\n"
 "3. Hold both facts together. Faster growth did not mean larger numbers.\n"
 "Background: Free Black people were about 8 percent of Black Americans in 1790 and about 13 percent in 1840.\n"
 "Remember: faster growth and bigger numbers are two different claims; check each one."))
add(mcq(1119, pool_of(1119), 3, "C", ["3.D", "1.B"], ["SOC", "WXT"], "continuity-change",
 [G_A, G_B], [], "table", S_CENSUS, NOTE_CENSUS, "census-table",
 "original; data table from the United States federal census, 1790-1840",
 "A historian claims the census proves slavery was dying out by 1840. The table best answers that claim with which of the following?",
 [("A", "The free Black population grew faster than the enslaved population",
   "True, but it does not answer the claim: enslaved numbers still grew hugely."),
  ("B", "Congress banned the importation of enslaved people in 1808",
   "The ban is real, but the table shows growth continued anyway."),
  ("C", "The enslaved population more than tripled between 1790 and 1840", None),
  ("D", "New York ended slavery gradually, with final emancipation in 1827",
   "One state\u2019s law does not answer a national claim.")],
 {"A": "Faster free growth is true, but it leaves the claim standing: the enslaved population still grew by millions.",
  "B": "The 1808 ban closed imports, yet the enslaved column keeps rising. The ban does not show slavery dying.",
  "C": "The enslaved rose from 697,681 in 1790 to 2,487,355 in 1840, more than triple. A dying institution does not triple.",
  "D": "New York\u2019s gradual emancipation is one state\u2019s story. The table counts the whole country."},
 "1. Test the claim against the enslaved column. It rises in every census shown.\n"
 "2. Measure the rise. About 698,000 in 1790 becomes about 2,487,000 in 1840, more than triple.\n"
 "3. Name the answer. A dying institution does not more than triple.\n"
 "Background: The census counted enslaved people every ten years from 1790.\n"
 "Remember: test a claim about dying out against the numbers, not against the hopes."))

# --- Set E: institutions-voices-1830s (1120-1123) -----------------------------
NOTE_INST = ("Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.12 B, with the "
 "Stewart quotation verbatim from her September 21, 1832 address at Franklin Hall, "
 "Boston, and the Crandall facts checked against the Oxford African American Studies "
 "Center chronology.")
add(mcq(1120, pool_of(1120), 2, "D", ["1.A", "1.B"], ["SOC", "ARC"], "continuity-change",
 [G_B, G_PR2], ["Richard Allen, founder of the African Methodist Episcopal Church, 1816"],
 "text", S_INSTITUTIONS, NOTE_INST, "institutions-voices-1830s",
 "original; stimulus paraphrased from Barron's Premium 2027, Chapter 6, Topic 4.12 B",
 "The founding of the African Methodist Episcopal Church in 1816 best shows that free Black Americans",
 [("A", "rejected Christianity and returned to African religions",
   "They kept the Methodist faith and built a Methodist church."),
  ("B", "waited for white churches to grant them equal seats",
   "They left and built their own church."),
  ("C", "moved to Africa to build churches in Liberia",
   "The church was founded in Philadelphia."),
  ("D", "built their own institutions instead of accepting second-class treatment", None)],
 {"A": "Allen and his people stayed Methodist. They built a Methodist denomination of their own, they did not leave the faith.",
  "B": "They did not wait. After being pulled from prayer in a white-led church, they formed a church of their own.",
  "C": "The AME Church began in Philadelphia, Pennsylvania, not in Liberia.",
  "D": "Black Methodists formed their own denomination, with Allen as its first bishop, instead of accepting a second-class place."},
 "1. Ask what Allen did. He gathered Black Methodist churches into a denomination of their own.\n"
 "2. Ask why. Black worshippers had been pulled from their knees at prayer in a white-led church.\n"
 "3. Name the move. Independence, not waiting.\n"
 "Background: Allen bought his own freedom and became the church\u2019s first bishop.\n"
 "Remember: when people build their own institution, ask what the old one denied them."))
add(mcq(1121, pool_of(1121), 3, "A", ["3.A", "2.B"], ["SOC", "PCE"], "comparison",
 [G_B, G_PR], ["Maria W. Stewart, address at Franklin Hall, Boston, September 21, 1832"],
 "text", S_INSTITUTIONS, NOTE_INST, "institutions-voices-1830s",
 "original; Stewart quotation is verbatim public-domain text (1832)",
 "Stewart\u2019s main point in the passage is that",
 [("A", "free Black Northerners still lived under oppression as harsh as slavery", None),
  ("B", "Southern slavery was milder than the prejudice Black Northerners faced",
   "She says the Northern condition is little better, not that Southern slavery is mild."),
  ("C", "Black women should leave public speaking to men",
   "Stewart herself is speaking publicly to a mixed audience."),
  ("D", "the North had already given Black Americans full equality",
   "The passage complains of the opposite.")],
 {"A": "Stewart says: tell us no more of Southern slavery, for our condition is little better. Free life in the North still meant oppression.",
  "B": "Stewart never calls Southern slavery mild. She says the free North is little better, which still leaves slavery terrible.",
  "C": "Stewart is herself a woman speaking in public. Her point is that Black women must speak, not stay silent.",
  "D": "Stewart complains that free Black people lack equality in the North. She does not say they already have it."},
 "1. Hear Stewart\u2019s comparison. She says: tell us no more of Southern slavery, our condition is little better.\n"
 "2. Ask who \u201cour\u201d is. Free Black people in the North, listening in Boston.\n"
 "3. Name the point. Freedom in the North did not mean equality.\n"
 "Background: Stewart lectured in Boston in 1832, one of the first American women to speak publicly to a mixed audience.\n"
 "Remember: \u201clittle better than\u201d is a comparison, so find both sides of it."))
add(mcq(1122, pool_of(1122), 4, "B", ["5.B", "3.D"], ["SOC", "ARC"], "comparison",
 [G_B, G_PR], ["Maria W. Stewart, address at Franklin Hall, Boston, September 21, 1832"],
 "text", S_INSTITUTIONS, NOTE_INST, "institutions-voices-1830s",
 "original; stimulus paraphrased from Barron's Premium 2027, Chapter 6, Topic 4.12 B",
 "Crandall\u2019s school and Stewart\u2019s lectures together best show that in the 1830s",
 [("A", "white Northerners generally welcomed Black education and Black public speech in the 1830s",
   "Townspeople attacked the school, and Stewart faced ridicule."),
  ("B", "education and public speech were contested paths to equality in the 1830s", None),
  ("C", "Black girls in Connecticut could attend any school they chose",
   "Crandall\u2019s school was attacked and closed."),
  ("D", "the federal government ran schools for free Black children",
   "No federal role is shown anywhere in the passage.")],
 {"A": "Welcome is the wrong word. A mob attacked Crandall\u2019s school, and Stewart was ridiculed for speaking.",
  "B": "Stewart claimed a public voice and Crandall opened a school for Black girls. Both efforts met open attack from white neighbors.",
  "C": "Black girls could not attend any school they chose. The one school built for them was attacked until it closed.",
  "D": "The federal government runs no school in this passage. Crandall\u2019s school was a private effort."},
 "1. Put the two cases together. A Black woman speaks in public; a white teacher opens a school for Black girls.\n"
 "2. Note the response to each. Stewart faced ridicule; townspeople attacked Crandall\u2019s school until it closed.\n"
 "3. Name the pattern. Claiming education and a public voice met open resistance.\n"
 "Background: Stewart gave her farewell address in 1833; Crandall\u2019s school closed in 1834.\n"
 "Remember: when two different efforts meet the same attack, the attack is the pattern."))
add(mcq(1123, pool_of(1123), 3, "C", ["1.B", "3.A"], ["ARC", "SOC"], "continuity-change",
 [G_B], [], "text", S_INSTITUTIONS, NOTE_INST, "institutions-voices-1830s",
 "original; stimulus paraphrased from Barron's Premium 2027, Chapter 6, Topic 4.12 B",
 "Br\u2019er Rabbit stories and homemade music best illustrate which form of resistance to slavery?",
 [("A", "Armed rebellion against slaveholders",
   "Stories and songs are not an armed rising."),
  ("B", "Petitions to state legislatures for gradual emancipation",
   "No petition is described in the passage."),
  ("C", "Cultural resistance that sustained dignity without open rebellion", None),
  ("D", "Escape to the North through organized networks",
   "No escape is described in the passage.")],
 {"A": "Br\u2019er Rabbit stories and banjo music carry no weapons. They work in another way.",
  "B": "The passage describes stories and songs, not petitions to a legislature.",
  "C": "The weak rabbit outwits the strong, and homemade music mixes African and Southern traditions. Both keep dignity and community alive.",
  "D": "No escape or network appears here. The resistance in the passage stays on the plantation, in story and song."},
 "1. Ask what the stories do. The weak rabbit outwits the strong.\n"
 "2. Ask what the music does. Homemade fiddles and banjos mix African and Southern traditions and give relief from hard labor.\n"
 "3. Name the form. Culture that keeps dignity alive when open rebellion means death.\n"
 "Background: Enslaved people knew outright rebellion would almost certainly end in failure and death.\n"
 "Remember: resistance is not only rising; it is also everything that keeps a people themselves."))

# --- Set F: freedoms-journal-27 (1124-1126) -----------------------------------
NOTE_JOURNAL = ("Verbatim public-domain quotation from Freedom's Journal, first issue, "
 "March 16, 1827. Wording checked against the Library of Congress exhibition text and "
 "the Gilder Lehrman transcription of \u201cTo Our Patrons.\u201d")
add(mcq(1124, pool_of(1124), 3, "A", ["2.A", "3.A"], ["SOC", "ARC"], "causation",
 [G_B, G_PR], ["Freedom's Journal, \u201cTo Our Patrons,\u201d March 16, 1827"],
 "text", S_JOURNAL, NOTE_JOURNAL, "freedoms-journal-27",
 "original; stimulus is a verbatim public-domain quotation from Freedom's Journal (1827)",
 "The editors\u2019 complaint that \u201cothers\u201d have spoken for Black Americans shows the paper was founded mainly to",
 [("A", "let Black Americans speak for themselves instead of white writers", None),
  ("B", "print news only about Africa and the Caribbean islands",
   "The paper covered American news, schools, jobs, and more."),
  ("C", "persuade Congress to fund colonization in Liberia",
   "The editors opposed being spoken for; colonization is not the paper\u2019s cause."),
  ("D", "replace the Liberator as the leading abolitionist paper",
   "Freedom\u2019s Journal came in 1827, four years before the Liberator.")],
 {"A": "The editors say others have spoken for Black Americans and deceived the public. Their answer is a paper of their own.",
  "B": "The paper covered American life as well as Africa and Haiti. It was not limited to foreign news.",
  "C": "Nothing here asks Congress to fund colonization. The paper\u2019s cause is Black self-expression, not emigration.",
  "D": "The Liberator began in 1831, after Freedom\u2019s Journal. The Journal did not replace a paper that did not yet exist."},
 "1. Find the complaint. Others have spoken for Black Americans, and the public has been deceived by misrepresentations.\n"
 "2. Find the answer. \u201cWe wish to plead our own cause.\u201d\n"
 "3. Name the purpose. A Black-owned paper so Black writers control the story.\n"
 "Background: Russwurm and Cornish founded the paper in New York City in 1827.\n"
 "Remember: when editors say \u201cothers spoke for us,\u201d ask who gets the pen next."))
add(mcq(1125, pool_of(1125), 2, "D", ["1.A", "3.A"], ["SOC", "WXT"], "continuity-change",
 [G_B, G_PR], ["Freedom's Journal, \u201cTo Our Patrons,\u201d March 16, 1827"],
 "text", S_JOURNAL, NOTE_JOURNAL, "freedoms-journal-27",
 "original; stimulus is a verbatim public-domain quotation from Freedom's Journal (1827)",
 "Freedom\u2019s Journal is best remembered as",
 [("A", "the first newspaper published in New York City",
   "Many papers came before it in New York."),
  ("B", "a paper funded by the American Colonization Society",
   "It was Black-owned and independent."),
  ("C", "the newspaper of the 1830 National Negro Convention",
   "The paper began in 1827, three years before the convention."),
  ("D", "the first newspaper owned and run by Black Americans", None)],
 {"A": "New York City had newspapers long before 1827. What was new was who owned this one.",
  "B": "Russwurm and Cornish founded the paper themselves. No colonization money stands behind it.",
  "C": "The paper began in 1827. The first National Negro Convention met in 1830, three years later.",
  "D": "No newspaper before it was owned and run by Black Americans. That is what made the Journal a first."},
 "1. Read the fact. Russwurm and Cornish founded it in New York City in 1827.\n"
 "2. Ask what was new. No newspaper before it was owned and run by Black Americans.\n"
 "3. Keep the date straight. It came before the 1830 convention and before Garrison\u2019s Liberator.\n"
 "Background: The paper reached readers in eleven states and in Haiti, Europe, and Canada.\n"
 "Remember: \u201cfirst\u201d claims need a date, so check what came before."))
add(mcq(1126, pool_of(1126), 4, "B", ["3.D", "5.B"], ["SOC", "PCE"], "causation",
 [G_B, G_PR], ["Freedom's Journal, \u201cTo Our Patrons,\u201d March 16, 1827"],
 "text", S_JOURNAL, NOTE_JOURNAL, "freedoms-journal-27",
 "original; stimulus is a verbatim public-domain quotation from Freedom's Journal (1827)",
 "Why would a Black-owned newspaper matter to the antislavery cause in the 1820s?",
 [("A", "It let white editors explain slavery to Black readers",
   "The point is Black editors speaking, not white editors explaining."),
  ("B", "It gave Black writers a platform to answer attacks and organize readers", None),
  ("C", "It proved that most white Americans in the North already opposed slavery",
   "Abolitionism was a minority view among Northern whites."),
  ("D", "It ended the domestic slave trade within a year",
   "The trade grew for decades after 1827.")],
 {"A": "The Journal reversed the usual direction. Black editors spoke; white readers listened.",
  "B": "The paper answered attacks on Black people and carried debate, news, and notices to readers in many states.",
  "C": "Most Northern whites did not oppose slavery in the 1820s. The paper argued against a majority, it did not reflect one.",
  "D": "The domestic slave trade kept growing long after 1827. No newspaper ended it in a year."},
 "1. Ask what the paper changed. Before 1827, Black voices rarely appeared in print except when accused of crimes.\n"
 "2. Ask what it carried. News, debates, school and job notices, and answers to attacks on Black people.\n"
 "3. Name the power. A press of their own let Black writers argue and organize.\n"
 "Background: The paper reached readers in eleven states and in Haiti, Europe, and Canada.\n"
 "Remember: a newspaper is not only news; it is a meeting place in print."))

# --- Set G: civic-life-north (1127-1129) --------------------------------------
NOTE_CIVIC = ("Paraphrase of the first National Negro Convention, September 1830, "
 "from John W. Cromwell, The Early Negro Convention Movement, and of the voting "
 "restrictions in the New York constitution of 1821 and the Pennsylvania constitution "
 "of 1838.")
add(mcq(1127, pool_of(1127), 3, "C", ["1.A", "5.A"], ["PCE", "SOC"], "causation",
 [G_B, G_PR], [], "text", S_CIVIC, NOTE_CIVIC, "civic-life-north",
 "original; stimulus paraphrased from Cromwell, The Early Negro Convention Movement",
 "The 1830 convention best shows that free Black leaders",
 [("A", "accepted colonization to Liberia as their best hope",
   "They planned a settlement in Canada and opposed colonization."),
  ("B", "refused to meet together until slavery ended",
   "They met in 1830 while slavery stood."),
  ("C", "organized nationally to defend their interests and plan their future", None),
  ("D", "asked white abolitionists to choose their leaders for them",
   "They chose Richard Allen themselves.")],
 {"A": "The convention planned a settlement in Canada, not in Liberia. Its leaders opposed colonization.",
  "B": "The delegates met in 1830, with slavery still standing. They did not wait for it to end first.",
  "C": "Delegates from several Northern states met, chose Allen as president, and formed a society to improve their condition.",
  "D": "The delegates chose their own president, Richard Allen. No white abolitionist chose for them."},
 "1. Note the meeting. Delegates from several Northern states gathered at Mother Bethel in Philadelphia.\n"
 "2. Note what they did. They chose Allen president and formed a society to improve their condition and plan a Canadian settlement.\n"
 "3. Name the move. National organizing by Black leaders themselves.\n"
 "Background: Richard Allen founded the AME Church and hosted the convention at Mother Bethel.\n"
 "Remember: a convention is a people deciding together; ask what they decided."))
add(mcq(1128, pool_of(1128), 3, "A", ["4.B", "5.B"], ["PCE", "SOC"], "continuity-change",
 [G_B, G_PR], [], "text", S_CIVIC, NOTE_CIVIC, "civic-life-north",
 "original; stimulus paraphrased from Cromwell, The Early Negro Convention Movement",
 "The voting rules described in the passage best show what about the expansion of democracy in the 1820s and 1830s?",
 [("A", "It expanded for white men while narrowing for Black men", None),
  ("B", "It gave Black men the vote on the same terms as white men",
   "A $250 requirement applied to Black men only, and Pennsylvania barred them."),
  ("C", "It ended property tests for all voters by 1838",
   "The $250 test stayed for Black voters in New York."),
  ("D", "It left voting rules unchanged from the founding era",
   "New York dropped the test for whites and kept one for Blacks; Pennsylvania changed its constitution.")],
 {"A": "New York dropped the property test for white men but kept a $250 one for Black men, and Pennsylvania barred Black men outright.",
  "B": "The terms were not the same. Black men in New York needed $250 in property; white men did not.",
  "C": "Property tests did not end for everyone. The $250 requirement for Black voters in New York stayed in place.",
  "D": "The rules changed. New York rewrote its constitution in 1821 and Pennsylvania rewrote its own in 1838."},
 "1. Compare the two rules in New York. White men lost the property test; Black men kept a $250 one.\n"
 "2. Add Pennsylvania. Its 1838 constitution limited the vote to white men.\n"
 "3. Name the pattern. Democracy widened for one group and narrowed for another.\n"
 "Background: By 1860, free Black men could vote on equal terms in only five New England states.\n"
 "Remember: ask who gains and who loses before calling an age democratic."))
add(mcq(1129, pool_of(1129), 4, "D", ["6.A", "5.B"], ["SOC", "PCE"], "continuity-change",
 [G_B, G_PR], [], "text", S_CIVIC, NOTE_CIVIC, "civic-life-north",
 "original; stimulus paraphrased from Cromwell, The Early Negro Convention Movement",
 "Which claim about free Black life in the North is best supported by the passage as a whole?",
 [("A", "Free Black people faced no legal limits anywhere in the North",
   "Voting limits and slow emancipation are both shown."),
  ("B", "Free Black people generally chose to emigrate to Canada",
   "They debated a settlement; most stayed."),
  ("C", "Northern states freed enslaved people at once after independence",
   "New York freed them only gradually, finally in 1827."),
  ("D", "Free Black people built national organizations even as states stripped their rights", None)],
 {"A": "Legal limits fill the passage: a $250 voting test in New York, a white-only vote in Pennsylvania, slow emancipation.",
  "B": "The convention planned a settlement, but planning is not moving. Most free Black Northerners stayed where they were.",
  "C": "New York took until 1827 to end slavery, and New Jersey took longer still. Emancipation in the North was gradual.",
  "D": "Delegates built a national society in 1830 while states narrowed the vote. Organizing grew as rights shrank."},
 "1. Gather both halves of the passage. Conventions and societies on one side; voting limits and slow emancipation on the other.\n"
 "2. Ask what they add up to. Organization grew while rights shrank.\n"
 "3. Name the claim. Freedom did not mean equality, and Black leaders answered with organizing.\n"
 "Background: The 1830 convention met at Mother Bethel, the church Allen had built.\n"
 "Remember: when a passage shows action and attack together, the claim must hold both."))

# --- Set H: douglass-portrait (1130-1132) --------------------------------------
NOTE_DOUG = ("Portrait viewed before writing: Samuel J. Miller, daguerreotype of "
 "Frederick Douglass, 1847-1852, Art Institute of Chicago. Quotation verbatim from "
 "Frederick Douglass, Narrative of the Life of Frederick Douglass, 1845.")
add(mcq(1130, pool_of(1130), 4, "B", ["2.A", "3.D"], ["ARC", "SOC"], "causation",
 [G_B, G_PR], ["Frederick Douglass, Narrative of the Life of Frederick Douglass, 1845"],
 "image", S_DOUGLASS_IMG, NOTE_DOUG, "douglass-portrait",
 "original; stimulus image from the shared pool, Miller daguerreotype of Douglass, 1847-1852, public domain",
 "The portrait shows Douglass dressed as a respectable gentleman and staring straight at the viewer. What does that presentation most directly do?",
 [("A", "It proves Douglass had never been enslaved",
   "Douglass escaped slavery in 1838; the portrait came later."),
  ("B", "It answers racist caricatures with a dignified, commanding Black man", None),
  ("C", "It shows Douglass was a wealthy plantation owner in Maryland",
   "Douglass was born enslaved and became an abolitionist, not a planter."),
  ("D", "It hides Douglass\u2019s work as an abolitionist speaker",
   "The stern, direct portrait advertises the speaker; it does not hide him.")],
 {"A": "The portrait cannot prove that. Douglass was born enslaved in Maryland and escaped in 1838.",
  "B": "Racist pictures showed Black people as servile or comic. Douglass answers with a dignified portrait, staring straight out.",
  "C": "Douglass owned no plantation. He was born enslaved and became a speaker and writer against slavery.",
  "D": "Nothing is hidden. A stern man in formal dress, staring at the viewer, is a speaker presenting himself to the public."},
 "1. Read the image. Dark coat, white shirt, bow tie, eyes straight at the viewer.\n"
 "2. Ask what it argues against. Racist pictures showed Black people as servile or comic.\n"
 "3. Name the move. Douglass used his own portrait to claim dignity in public.\n"
 "Background: Douglass sat for over 160 portraits, more than Abraham Lincoln, and he managed his image with care.\n"
 "Remember: a portrait is an argument; ask what it argues against.",
 [dict(FIG_DOUGLASS)]))
add(mcq(1131, pool_of(1131), 2, "C", ["3.A", "1.B"], ["ARC", "SOC"], "causation",
 [G_B, G_PR], ["Frederick Douglass, Narrative of the Life of Frederick Douglass, 1845"],
 "image", S_DOUGLASS_IMG, NOTE_DOUG, "douglass-portrait",
 "original; stimulus image from the shared pool, Miller daguerreotype of Douglass, 1847-1852, public domain",
 "In the Covey passage, \u201chow a slave was made a man\u201d refers to Douglass",
 [("A", "learning to read in secret as a boy",
   "That is the reading story; this passage is about the fight with Covey."),
  ("B", "buying his freedom from Thomas Auld",
   "Douglass escaped in 1838; his freedom was bought later by English friends."),
  ("C", "resisting Covey\u2019s beating and refusing to be broken", None),
  ("D", "leaving Maryland for New York in 1838",
   "The fight happened in August 1833, five years before the escape.")],
 {"A": "Reading matters in the Narrative, but this passage is about Covey. The manhood here comes from the fight.",
  "B": "Douglass did not buy his freedom from Auld. He escaped in 1838, and English friends later bought his freedom.",
  "C": "Covey made a man into a slave by breaking him. Douglass fought him for two hours and was never whipped again.",
  "D": "The escape came in 1838. The fight with Covey came first, in August 1833."},
 "1. Follow the sentence. Covey made a man into a slave by breaking him; Douglass reverses it.\n"
 "2. Find the turning point. Douglass fights Covey for two hours and is never whipped again.\n"
 "3. Name the meaning. Manhood means refusing to be broken.\n"
 "Background: Douglass was sixteen when Thomas Auld rented him out to Covey, a man known as a slave-breaker.\n"
 "Remember: when a writer flips a sentence, follow the flip.",
 [dict(FIG_DOUGLASS, id="fig-apush-mcq-1131")]))
add(mcq(1132, pool_of(1132), 4, "A", ["5.B", "2.B"], ["ARC", "SOC"], "comparison",
 [G_B, G_PR], ["Frederick Douglass, Narrative of the Life of Frederick Douglass, 1845"],
 "image", S_DOUGLASS_IMG, NOTE_DOUG, "douglass-portrait",
 "original; stimulus image from the shared pool, Miller daguerreotype of Douglass, 1847-1852, public domain",
 "The portrait and the Covey passage together best show Douglass\u2019s strategy of",
 [("A", "proving Black manhood both by living it and by showing it", None),
  ("B", "asking white abolitionists to describe slavery for him in print",
   "Douglass told his own story in his own words and image."),
  ("C", "keeping his past as an enslaved man a secret",
   "The Narrative told his past openly; the portrait advertised the man."),
  ("D", "urging enslaved people to wait patiently for gradual emancipation",
   "Douglass resisted Covey and demanded freedom; he did not counsel waiting.")],
 {"A": "The fight proves his manhood in life, and the portrait shows it to the public. Douglass lived the proof, then displayed it.",
  "B": "Douglass did not ask others to speak for him. He wrote the Narrative and sat for the portrait himself.",
  "C": "Nothing is secret. The Narrative tells his enslavement openly, and the portrait puts his face before the public.",
  "D": "Douglass did not counsel waiting. He fought Covey, escaped in 1838, and demanded freedom now."},
 "1. Take the passage. Douglass proves his manhood by fighting Covey and refusing to be broken.\n"
 "2. Take the portrait. Douglass shows that manhood to the public, dressed as a gentleman and staring straight out.\n"
 "3. Name the strategy. Live the proof, then show it.\n"
 "Background: Douglass escaped slavery in 1838 and published the Narrative in 1845.\n"
 "Remember: a life and a portrait can make the same argument in two forms.",
 [dict(FIG_DOUGLASS, id="fig-apush-mcq-1132")]))

# --- Set I: black-voice-1840s (1133-1135) --------------------------------------
NOTE_1840S = ("Verbatim public-domain quotations: Henry Highland Garnet, \u201cAn Address to "
 "the Slaves of the United States,\u201d National Negro Convention, Buffalo, August 1843; "
 "motto of The North Star, first issue, December 3, 1847. Wording checked against "
 "BlackPast and the Library of Congress.")
add(mcq(1133, pool_of(1133), 2, "D", ["1.A", "3.C"], ["SOC", "PCE"], "comparison",
 [G_B, G_PR], ["Henry Highland Garnet, \u201cAn Address to the Slaves of the United States,\u201d 1843"],
 "text", S_1840S, NOTE_1840S, "black-voice-1840s",
 "original; stimuli are verbatim public-domain quotations from Garnet (1843) and The North Star (1847)",
 "Garnet\u2019s call differs from Garrison\u2019s moral suasion mainly in that Garnet",
 [("A", "asked slaveholders to free their slaves gradually",
   "Garnet demands rising now, not gradual freeing."),
  ("B", "refused to speak to enslaved people directly",
   "The address speaks directly to the slaves."),
  ("C", "believed the Constitution protected slavery and must be condemned",
   "That is Garrison\u2019s view; Garnet disagreed with Garrison on the Constitution."),
  ("D", "urged enslaved people themselves to rise and resist", None)],
 {"A": "Garnet does not ask for gradual freeing. He says: arise, strike for your lives and liberties, now is the day.",
  "B": "Garnet speaks straight to the slaves: brethren, arise. He does not speak past them.",
  "C": "Condemning the Constitution as proslavery was Garrison\u2019s position. Garnet disagreed with Garrison on that point.",
  "D": "Garrison appealed to white consciences. Garnet called on enslaved people themselves to rise and resist."},
 "1. Hear Garnet\u2019s words. Arise, arise, and strike for your lives and liberties.\n"
 "2. Compare with moral suasion. Garrison appealed to the conscience of white Americans; Garnet appealed to enslaved people to act.\n"
 "3. Name the difference. Who acts, and how.\n"
 "Background: Garnet gave the address at the National Negro Convention in Buffalo in August 1843.\n"
 "Remember: when two reformers differ, ask who each one asks to act."))
add(mcq(1134, pool_of(1134), 3, "B", ["3.A", "1.B"], ["SOC", "PCE"], "comparison",
 [G_B, G_PR], ["The North Star, first issue, December 3, 1847"],
 "text", S_1840S, NOTE_1840S, "black-voice-1840s",
 "original; stimuli are verbatim public-domain quotations from Garnet (1843) and The North Star (1847)",
 "The North Star\u2019s motto best shows that Douglass\u2019s paper stood for",
 [("A", "colonization of free Black Americans in Liberia",
   "Douglass opposed colonization."),
  ("B", "equal rights for all people, regardless of sex or color", None),
  ("C", "the right of states to decide slavery for themselves",
   "The motto claims universal right and truth, not states\u2019 rights."),
  ("D", "an end to all newspapers run by white abolitionists",
   "Douglass broke with Garrison\u2019s paper but did not seek to end white papers.")],
 {"A": "Douglass opposed colonization. The motto claims rights for people where they are, not in Liberia.",
  "B": "Right is of no sex, truth is of no color, and God is the father of us all. One standard of rights for everyone.",
  "C": "The motto says nothing about states deciding slavery. It claims rights that belong to all people.",
  "D": "Douglass founded his own paper after breaking with Garrison, but he never sought to end white abolitionist papers."},
 "1. Read the motto word by word. Right is of no sex; truth is of no color; God is the father of us all.\n"
 "2. Ask what it rules out. No right depends on being male or white.\n"
 "3. Name the stand. One standard of rights for everyone.\n"
 "Background: Douglass founded the North Star in Rochester, New York, in December 1847.\n"
 "Remember: a motto is a promise in one line; test it against what the paper did."))
add(mcq(1135, pool_of(1135), 4, "C", ["3.D", "6.C"], ["PCE", "SOC"], "causation",
 [G_B, G_PR], ["Henry Highland Garnet, \u201cAn Address to the Slaves of the United States,\u201d 1843"],
 "text", S_1840S, NOTE_1840S, "black-voice-1840s",
 "original; stimuli are verbatim public-domain quotations from Garnet (1843) and The North Star (1847)",
 "The convention refused to endorse Garnet\u2019s address by a single vote, with Douglass speaking against it. That rejection best shows that Black abolitionists",
 [("A", "agreed that slavery should continue",
   "All sides at the convention opposed slavery; they differed on tactics."),
  ("B", "were divided over whether Black people should leave America",
   "The vote was about Garnet\u2019s call to rise, not about emigration."),
  ("C", "disagreed about tactics while sharing the goal of ending slavery", None),
  ("D", "followed Garrison\u2019s leadership without question",
   "Douglass had broken with Garrison and founded his own paper.")],
 {"A": "No one at the convention defended slavery. The argument was over how to end it, not whether to end it.",
  "B": "Emigration was not on the ballot. The vote decided whether to endorse Garnet\u2019s call for enslaved people to rise.",
  "C": "Garnet urged rising; Douglass spoke against endorsing it. One goal, two tactics, decided by a single vote.",
  "D": "Douglass did not follow Garrison without question. He had broken with him and founded the North Star."},
 "1. Note what the vote decided. It refused to endorse a call to rise, by one vote.\n"
 "2. Note who opposed it. Douglass, a leading Black abolitionist, spoke against it.\n"
 "3. Name the lesson. One movement can hold one goal and argue hard over how to reach it.\n"
 "Background: The 1843 convention met in Buffalo, and Garnet\u2019s address failed endorsement by a single vote.\n"
 "Remember: a close vote is evidence of a real argument, not of a broken movement."))

# --- SAQ ----------------------------------------------------------------------
def saq(num, slot, diff, skills, themes, reasoning, books, prim, stim_kind, stim_text,
        stim_note, source, parts):
    q = {"id": f"apush-saq-{num:04d}", "type": "saq", "unit": 4, "topics": ["4.12"],
         "lesson": "apush-u4-l5", "status": "draft", "pool": "practice", "difficulty": diff,
         "skills": skills, "themes": themes, "reasoning": reasoning,
         "grounding": {"books": books, "primary_sources": prim},
         "saq_slot": slot, "totalPoints": 3,
         "stimulus": {"kind": stim_kind, "text": stim_text, "source_note": stim_note},
         "stimulus_set": None, "source": source, "parts": parts}
    return q

def part(letter, prompt, model, criterion, not_earned):
    return {"part": letter, "points": 1, "prompt": prompt, "modelAnswer": model,
            "scoring": [{"points": 1, "criterion": criterion, "notEarned": not_earned}]}

S_SAQ1 = ("In the early republic, the market for cotton drove the growth of slavery. "
 "Enslaved and free Black Americans answered that growth in many ways. Some plotted "
 "rebellions, like Gabriel in 1800 and Nat Turner in 1831. Some built churches and "
 "newspapers of their own, like the African Methodist Episcopal Church, founded in 1816, "
 "and Freedom\u2019s Journal, founded in 1827. Some spoke and wrote against slavery, like "
 "David Walker and Frederick Douglass. Their answers did not end slavery, but they kept "
 "alive the claim that Black Americans were citizens with rights.")
add(saq(127, 1, 3, ["3.A", "4.A"], ["SOC", "WXT"], "causation",
 [G_A, G_B, G_5S], [],
 "text", S_SAQ1,
 "Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.12 A and B.",
 "original; stimulus paraphrased from Barron's Premium 2027, Chapter 6, Topic 4.12",
 [part("a", "Briefly identify ONE response to the growth of slavery described in the passage.",
   "The passage describes enslaved people plotting rebellions, such as Gabriel\u2019s rising in 1800 and Nat Turner\u2019s in 1831. It also describes free Black Americans building their own churches and newspapers.",
   "Earns the point for naming one response the passage describes, such as a rebellion, a church, a newspaper, or antislavery speaking and writing.",
   "Naming a response the passage does not describe does not earn the point."),
  part("b", "Briefly explain ONE reason slavery grew as the passage describes.",
   "Slavery grew because the market for cotton grew, and cotton farming needed enslaved labor. As planters opened new cotton land in the South, they bought more enslaved workers to farm it.",
   "Earns the point for explaining one cause of slavery\u2019s growth, such as the cotton market or the demand for enslaved labor on new cotton land.",
   "Restating that slavery grew, without giving a cause, does not earn the point."),
  part("c", "Briefly explain ONE limitation of the passage as evidence about Black responses to slavery.",
   "The passage lists many responses together, but it does not show which ones mattered most or how many people took part in each. It also says nothing about white opposition, such as the laws passed after Turner\u2019s rebellion.",
   "Earns the point for explaining one limit, such as the passage grouping many responses without weighing them, or its silence about white opposition.",
   "Saying the passage is incomplete without naming what it leaves out does not earn the point.")]))

S_SAQ2 = ("\"We, (coloured people of these United States,) are the most degraded, wretched, "
 "and abject set of beings that ever lived since the world began. . . . My object is, if "
 "possible, to awaken in the breasts of my afflicted, degraded and slumbering brethren, a "
 "spirit of inquiry and investigation respecting our miseries and wretchedness in this "
 "Republican Land of Liberty.\" \u2014 David Walker, Appeal to the Coloured Citizens of the "
 "World, September 28, 1829")
add(saq(128, 2, 3, ["3.A", "2.B"], ["SOC", "PCE"], "causation",
 [G_A, G_B, G_PR], ["David Walker, Appeal to the Coloured Citizens of the World, 1829"],
 "text", S_SAQ2,
 "Verbatim public-domain quotation from David Walker, Appeal to the Coloured Citizens "
 "of the World (Boston, September 28, 1829). Wording checked against the Documenting "
 "the American South electronic edition.",
 "original; stimulus is a verbatim public-domain quotation from David Walker (1829)",
 [part("a", "Briefly identify ONE claim Walker makes about the condition of Black Americans.",
   "Walker claims Black Americans are the most degraded, wretched, and abject people who ever lived. He says they suffer miseries and wretchedness in a land that calls itself free.",
   "Earns the point for naming one claim in the passage, such as the degraded condition of Black Americans or their suffering in a land of liberty.",
   "Naming a claim Walker does not make in the passage does not earn the point."),
  part("b", "Briefly explain how Walker\u2019s aim differs from the colonization plan.",
   "Walker wants to awaken his Black readers to investigate their own condition and claim their rights at home. Colonization instead asked free Black Americans to leave the United States for Africa.",
   "Earns the point for explaining one difference, such as Walker seeking change at home while colonization sought removal to Africa.",
   "Describing colonization without contrasting it with Walker\u2019s aim does not earn the point."),
  part("c", "Briefly explain ONE limitation of the passage as evidence about Black opinion in 1829.",
   "Walker was one activist writing to persuade, so his pamphlet shows his own argument, not what most Black Americans believed. Southern states also banned the pamphlet, so its reach in the South was limited.",
   "Earns the point for explaining one limit, such as Walker speaking for himself rather than for all Black Americans, or the pamphlet\u2019s banned reach.",
   "Saying the passage is one-sided without naming the limit does not earn the point.")]))

# --- DBQ ----------------------------------------------------------------------
DBQ_DOCS = [
 {"n": 1, "kind": "text", "date": "1800", "title": "Gabriel\u2019s rising",
  "source": "Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.12 A. Slave Rebellions: Gabriel\u2019s Rebellion.",
  "sourcing": "A course-book account of a planned rising by an enslaved Richmond blacksmith, written long after the event.",
  "text": "In 1800, Gabriel, an enslaved blacksmith in Richmond, Virginia, planned a rising with as many as a thousand men, hoping to win freedom and a republican government. A heavy rainstorm delayed the march, two enslaved men warned their owners, and the militia stopped the rising before it began. Gabriel and 26 others were hanged."},
 {"n": 2, "kind": "text", "date": "1816", "title": "A church of their own",
  "source": "Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.12 B. The Cultures of African-American Communities: the African Methodist Episcopal Church.",
  "sourcing": "A course-book account of free Black Philadelphians founding their own denomination.",
  "text": "In 1816, Richard Allen and other Black Methodist ministers in Philadelphia formed the African Methodist Episcopal Church, the first independent Black denomination in the United States. Allen, who had bought his own freedom from slavery, became its first bishop. Black Methodists had left white-led churches after Black worshippers were pulled from their knees at prayer."},
 {"n": 3, "kind": "text", "date": "1827", "title": "Pleading their own cause",
  "source": "Freedom's Journal, first issue, March 16, 1827. Public domain.",
  "sourcing": "The first issue of the first Black-owned newspaper, written by its own editors to their readers.",
  "text": "\"We wish to plead our own cause. Too long have others spoken for us. Too long has the publick been deceived by misrepresentations, in things which concern us dearly.\""},
 {"n": 4, "kind": "text", "date": "1829", "title": "Walker\u2019s Appeal",
  "source": "David Walker, Appeal to the Coloured Citizens of the World (Boston, September 28, 1829). Public domain.",
  "sourcing": "A free Black Bostonian writing to his fellow Black Americans, urging them to stay and resist.",
  "text": "\"Let no man of us budge one step, and let slave-holders come to beat us from our country. America is more our country, than it is the whites\u2014we have enriched it with our blood and tears.\""},
 {"n": 5, "kind": "text", "date": "1831", "title": "Turner\u2019s vision",
  "source": "Nat Turner, speaking to Thomas R. Gray, The Confessions of Nat Turner (Baltimore, 1831). Public domain.",
  "sourcing": "Turner\u2019s words as recorded by the white lawyer who questioned him in jail; Gray shaped the published text.",
  "text": "\"And about this time I had a vision\u2014and I saw white spirits and black spirits engaged in battle, and the sun was darkened\u2014the thunder rolled in the heavens, and blood flowed in streams\u2014and I heard a voice saying, \u201cSuch is your luck, such you are called to see, and let it come rough or smooth, you must surely bear it.\u201d\""},
 {"n": 6, "kind": "text", "date": "1843", "title": "Garnet\u2019s call",
  "source": "Henry Highland Garnet, \u201cAn Address to the Slaves of the United States,\u201d National Negro Convention, Buffalo, New York, August 1843. Public domain.",
  "sourcing": "A Black minister addressing enslaved people through a convention that refused to endorse his call.",
  "text": "\"Brethren, arise, arise! Strike for your lives and liberties. Now is the day and the hour. . . . Rather die freemen than live to be slaves. Remember that you are FOUR MILLIONS!\""},
 {"n": 7, "kind": "image", "date": "1847-1852", "title": "Douglass, as he wished to be seen",
  "source": "Samuel J. Miller, daguerreotype portrait of Frederick Douglass, 1847-1852. Public domain; image from the shared image pool.",
  "sourcing": "A portrait Douglass sat for deliberately, showing how the most photographed Black American of the century presented himself.",
  "figure": "u4/frederick-douglass-miller-1847-52.jpg",
  "text": "The portrait shows Frederick Douglass from the chest up, dressed as a respectable gentleman in a dark coat, white shirt, and bow tie, staring straight at the viewer with a stern expression."},
]
DBQ_RUBRIC = [
 {"points": 1, "skill": "6.A",
  "criterion": "Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which African Americans shaped the struggle against slavery, with a clear line of reasoning.",
  "notEarned": "Restating the prompt with no claim about the extent of Black shaping does not earn the point."},
 {"points": 1, "skill": "4.B",
  "criterion": "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as the growth of slavery with the cotton market, the Second Great Awakening, or the rise of white abolitionism.",
  "notEarned": "A sentence of background with no link to the argument does not earn the point."},
 {"points": 1, "skill": "6.B",
  "criterion": "Evidence from documents (first point): earns the point for describing the content of at least three documents relevant to the argument.",
  "notEarned": "Quoting documents without describing what they show does not earn the point."},
 {"points": 1, "skill": "6.B",
  "criterion": "Evidence from documents (second point): earns the point for using the content of at least six documents to support the argument.",
  "notEarned": "Using fewer than six documents, or using six without tying them to the argument, does not earn the point."},
 {"points": 1, "skill": "6.B",
  "criterion": "Evidence beyond the documents: earns the point for describing a specific relevant example not in the documents, such as the 1830 National Negro Convention, Maria Stewart\u2019s lectures, or the domestic slave trade.",
  "notEarned": "A vague reference to outside knowledge with no specific example does not earn the point."},
 {"points": 1, "skill": "3.B",
  "criterion": "Sourcing: earns the point for explaining how the audience, purpose, historical situation, or point of view of at least two documents shapes the argument.",
  "notEarned": "Naming a document\u2019s author without explaining how it shapes the argument does not earn the point."},
 {"points": 1, "skill": "6.D",
  "criterion": "Complexity: earns the point for a complex argument, such as qualifying the thesis by showing where Black action changed the struggle and where slavery\u2019s power limited it, or who acted and who was left out.",
  "notEarned": "A second example with no qualification or weighing does not earn the point."},
]
DBQ_OUTLINE = ("Thesis: African Americans shaped the struggle against slavery to a great extent "
 "between 1800 and 1848, leading it from inside slavery and from free Black communities, yet "
 "they did not end slavery, and their struggle met violent answers at every turn.\n"
 "Context: The cotton market drove the dramatic growth of slavery, while the Second Great "
 "Awakening and white abolitionism gave the struggle new language.\n"
 "Evidence for shaping: Gabriel and Turner rose against slavery; Allen built a church of his "
 "own; Russwurm and Cornish founded a Black press; Walker called Black Americans to resist "
 "at home; Garnet called the enslaved to rise; Douglass presented himself as a free man.\n"
 "Evidence for limits: Gabriel\u2019s rising was stopped and Turner\u2019s put down, both ending "
 "in hangings; Southern states tightened their laws; Garnet\u2019s own convention refused his call.\n"
 "Complexity: Black Americans shaped the struggle by acting as well as by arguing, and the "
 "harshest answers to their actions prove how much those actions were feared.")
QUESTIONS.append({
 "id": "apush-dbq-0033", "type": "dbq", "unit": 4, "topics": ["4.12"],
 "lesson": "apush-u4-l5", "status": "draft", "pool": "practice", "difficulty": 4,
 "skills": ["6.A", "6.B"], "themes": ["SOC", "ARC"], "reasoning": "continuity-change",
 "grounding": {"books": [G_A, G_B, G_5S, G_PR],
  "primary_sources": ["David Walker, Appeal to the Coloured Citizens of the World, 1829",
   "Nat Turner, The Confessions of Nat Turner, 1831",
   "Freedom's Journal, \u201cTo Our Patrons,\u201d March 16, 1827",
   "Henry Highland Garnet, \u201cAn Address to the Slaves of the United States,\u201d 1843",
   "Frederick Douglass, Narrative of the Life of Frederick Douglass, 1845"]},
 "stimulus": {"kind": "mixed", "source_note": "Seven documents, 1800-1852. See documents."},
 "stimulus_set": None,
 "source": "original; documents are public-domain primary sources or paraphrases of them (see each document's sourcing note)",
 "prompt": "Evaluate the extent to which African Americans shaped the struggle against slavery in the United States in the period 1800\u20131848.",
 "documents": DBQ_DOCS, "rubric": DBQ_RUBRIC, "modelOutline": DBQ_OUTLINE,
 "totalPoints": 7})

# --- LEQ ----------------------------------------------------------------------
LEQ_RUBRIC = [
 {"points": 1, "skill": "6.A",
  "criterion": "Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which Black resistance changed American slavery, with a clear line of reasoning.",
  "notEarned": "Restating the prompt with no claim about the extent of change does not earn the point."},
 {"points": 1, "skill": "4.B",
  "criterion": "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as the growth of slavery with the cotton market, the Second Great Awakening, or the rise of white abolitionism.",
  "notEarned": "A sentence of background with no link to the argument, or background from a later century, does not earn the point."},
 {"points": 1, "skill": "6.B",
  "criterion": "Evidence (first point): earns the point for describing specific and relevant examples of Black resistance changing slavery, such as Gabriel\u2019s rising, Turner\u2019s rebellion, or Walker\u2019s Appeal.",
  "notEarned": "General statements about resistance with no specific example do not earn the point."},
 {"points": 1, "skill": "6.B",
  "criterion": "Evidence (second point): earns the point for describing specific and relevant examples of the limits of that change, such as the hangings after Gabriel and Turner, the tighter slave laws, or the small share of enslaved people freed.",
  "notEarned": "Repeating an example of resistance, or naming a limit with no specific detail, does not earn the point."},
 {"points": 1, "skill": "6.B",
  "criterion": "Analysis and reasoning (causation): earns the point for explaining how Black resistance caused changes in slavery, linking examples to the thesis rather than listing them.",
  "notEarned": "Listing examples of resistance with no explanation of how they caused change does not earn the point."},
 {"points": 1, "skill": "6.B",
  "criterion": "Analysis and reasoning (complexity): earns the point for a complex argument, such as qualifying the thesis by showing which parts of slavery resistance changed and which it left standing, or who it freed and who it passed by.",
  "notEarned": "A second example with no qualification or weighing does not earn the point."},
]
LEQ_OUTLINE = ("Thesis: Resistance by enslaved and free African Americans changed American slavery "
 "to a considerable extent between 1800 and 1848, forcing the nation to defend slavery more "
 "openly and harshly, yet it did not end slavery, which grew larger and richer across the period.\n"
 "Context: The cotton market drove the dramatic growth of slavery, the Second Great Awakening "
 "gave reformers a perfectionist faith, and white abolitionism grew beside Black action.\n"
 "Evidence for change: Gabriel\u2019s rising and Turner\u2019s rebellion forced Virginia to debate "
 "ending slavery; Walker\u2019s Appeal and Garnet\u2019s address carried resistance into print; Allen\u2019s "
 "church, Freedom\u2019s Journal, and the 1830 convention built free Black institutions that spoke for themselves.\n"
 "Evidence for limits: both risings ended in hangings, Southern states tightened their laws, "
 "Northern states narrowed the Black vote, and the enslaved population more than tripled.\n"
 "Complexity: Resistance changed slavery most by changing its defense: after Turner, slavery was "
 "no longer a quiet inheritance but an institution its defenders had to guard with law and force.")
QUESTIONS.append({
 "id": "apush-leq-0044", "type": "leq", "unit": 4, "topics": ["4.12"],
 "lesson": "apush-u4-l5", "status": "draft", "pool": "practice", "difficulty": 4,
 "skills": ["6.A", "6.B"], "themes": ["SOC", "PCE"], "reasoning": "causation",
 "grounding": {"books": [G_A, G_B, G_5S, G_PR],
  "primary_sources": ["David Walker, Appeal to the Coloured Citizens of the World, 1829",
   "Nat Turner, The Confessions of Nat Turner, 1831",
   "Henry Highland Garnet, \u201cAn Address to the Slaves of the United States,\u201d 1843",
   "Frederick Douglass, Narrative of the Life of Frederick Douglass, 1845"]},
 "stimulus": {"kind": "none", "source_note": "No stimulus; LEQ prompt only."},
 "stimulus_set": None,
 "source": "original; prompt written for this question",
 "prompt": "Evaluate the extent to which resistance by enslaved and free African Americans changed American slavery in the period 1800\u20131848.",
 "rubric": LEQ_RUBRIC, "modelOutline": LEQ_OUTLINE, "totalPoints": 6})

# --- self-checks (not the validator; the coordinator runs that) ---------------
BANNED = [r"\btrap\b", r"\btraps\b", r"trick question", r"\bgotcha\b", r"fall for",
          r"designed to catch", r"don't be fooled", r"watch out for", r"don't fall for"]
def wc(s):
    return len(str(s).split())
def check_blocks(s, where, errs):
    for i, blk in enumerate(re.split(r"\n\s*\n|\n", str(s))):
        if wc(blk) > 90:
            errs.append(f"{where}: block {i} is {wc(blk)} words (max 90)")
def sent_count(s):
    return len([x for x in re.split(r"[.!?]\s+", str(s).strip()) if x.strip()])

def run_checks():
    errs, warns = [], []
    new_ids = {q["id"] for q in QUESTIONS}
    stems = {}
    for f in sorted(os.listdir(QDIR)):
        if not f.endswith(".json"):
            continue
        q = json.load(open(os.path.join(QDIR, f), encoding="utf-8"))
        if q.get("id") in new_ids:
            continue
        s = (q.get("stem") or q.get("prompt") or "").strip().lower()
        if s:
            stems.setdefault(s, []).append(q.get("id"))
    mcqs = [q for q in QUESTIONS if q["type"] == "mcq"]
    for q in QUESTIONS:
        w = q["id"]
        if q["type"] == "mcq":
            g = q["rationales"]["general"]
            gw = wc(g)
            if not (60 <= gw <= 120):
                errs.append(f"{w}: general {gw} words (must be 60-120)")
            if "Remember:" not in g:
                errs.append(f"{w}: general lacks Remember:")
            qw = wc(q["stem"]) + sum(wc(o["text"]) for o in q["options"]) + wc(q["stimulus"].get("text", ""))
            if gw > qw:
                errs.append(f"{w}: general {gw}w longer than question {qw}w")
            check_blocks(q["stem"], f"{w} stem", errs)
            check_blocks(q["stimulus"].get("text", ""), f"{w} stimulus", errs)
            check_blocks(g, f"{w} general", errs)
            for o in q["options"]:
                check_blocks(o["text"], f"{w} option {o['key']}", errs)
                for txt, wh in ((o["text"], "option"), (o.get("misconception", ""), "misconception")):
                    for pat in BANNED:
                        if re.search(pat, txt, re.I):
                            errs.append(f"{w}: banned phrase in {wh} {o['key']}: {pat}")
            for k in ("A", "B", "C", "D"):
                r = q["rationales"][k]
                if len(r.strip()) < 25:
                    errs.append(f"{w}: rationale {k} too short")
                if len([l for l in r.split("\n") if l.strip()]) > 2:
                    errs.append(f"{w}: rationale {k} over 2 lines")
                check_blocks(r, f"{w} rationale {k}", errs)
                for pat in BANNED:
                    if re.search(pat, r, re.I):
                        errs.append(f"{w}: banned phrase in rationale {k}")
            for pat in BANNED:
                if re.search(pat, q["stem"], re.I) or re.search(pat, g, re.I):
                    errs.append(f"{w}: banned phrase in stem/general: {pat}")
            key = q["answerKey"]
            klen = wc([o for o in q["options"] if o["key"] == key][0]["text"])
            dmax = max(wc(o["text"]) for o in q["options"] if o["key"] != key)
            if klen - dmax > 1:
                errs.append(f"{w}: key longest by {klen - dmax} words ({klen} vs {dmax})")
            kn = q["rationales"][key]
            if not (1 <= sent_count(kn) <= 3):
                errs.append(f"{w}: key note is {sent_count(kn)} sentences (want 1-3)")
            s = q["stem"].strip().lower()
            if s in stems:
                errs.append(f"{w}: stem duplicates existing {stems[s]}")
            if "!" in q["stem"] or "!" in g:
                errs.append(f"{w}: exclamation mark in stem/general")
            for fig in q.get("figures", []):
                if not os.path.isfile(os.path.join(POOL, fig["file"])):
                    errs.append(f"{w}: figure file missing: {fig['file']}")
                if wc(fig["caption"]) > 35:
                    errs.append(f"{w}: figure caption over 35 words")
                if len(fig["alt"]) < 20:
                    errs.append(f"{w}: figure alt too short")
        elif q["type"] == "saq":
            for p in q["parts"]:
                n = sent_count(p["modelAnswer"])
                if not (2 <= n <= 4):
                    errs.append(f"{w} part {p['part']}: modelAnswer {n} sentences (want 2-4)")
                check_blocks(p["modelAnswer"], f"{w} part {p['part']} modelAnswer", errs)
        elif q["type"] in ("dbq", "leq"):
            tot = sum(r["points"] for r in q["rubric"])
            want = 7 if q["type"] == "dbq" else 6
            if tot != want:
                errs.append(f"{w}: rubric sums to {tot}, want {want}")
            check_blocks(q["modelOutline"], f"{w} modelOutline", errs)
            check_blocks(q["prompt"], f"{w} prompt", errs)
            s = q["prompt"].strip().lower()
            if s in stems:
                errs.append(f"{w}: prompt duplicates existing {stems[s]}")
            if q["type"] == "dbq":
                if len(q["documents"]) != 7:
                    errs.append(f"{w}: {len(q['documents'])} documents, want 7")
                for d in q["documents"]:
                    if d.get("figure") and not os.path.isfile(os.path.join(POOL, d["figure"])):
                        errs.append(f"{w}: doc figure missing: {d['figure']}")
    keys = Counter(q["answerKey"] for q in mcqs)
    for pos in "ABCD":
        if not (0.10 <= keys[pos] / len(mcqs) <= 0.40):
            errs.append(f"key distribution {pos}: {keys[pos]}/{len(mcqs)}")
    diffs = Counter(q["difficulty"] for q in mcqs)
    tests = sorted(q["id"] for q in mcqs if q["pool"] == "test")
    print(f"MCQ: {len(mcqs)} test={tests} keys={dict(keys)} difficulty={dict(sorted(diffs.items()))}")
    print(f"SAQ: {sum(1 for q in QUESTIONS if q['type']=='saq')} "
          f"DBQ: {sum(1 for q in QUESTIONS if q['type']=='dbq')} "
          f"LEQ: {sum(1 for q in QUESTIONS if q['type']=='leq')}")
    sets = Counter(q["stimulus_set"] for q in mcqs)
    print(f"sets: {dict(sets)}")
    for e in errs:
        print("CHECK-FAIL:", e)
    for w_ in warns:
        print("CHECK-WARN:", w_)
    print(f"self-checks: {len(errs)} errors")
    return len(errs)

def main():
    nerr = run_checks()
    if nerr:
        print("NOT WRITING: fix self-check failures first.")
        sys.exit(1)
    for q in QUESTIONS:
        path = os.path.join(QDIR, q["id"] + ".json")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(q, fh, indent=1, ensure_ascii=False)
            fh.write("\n")
    print(f"wrote {len(QUESTIONS)} files to {QDIR}")

if __name__ == "__main__":
    main()
