#!/usr/bin/env python3
"""Write APUSH Unit 4 Topic 4.11 (An Age of Reform): 32 MCQ + 3 SAQ + 2 DBQ + 1 LEQ.
All draft status. Stimuli verified against published texts (see source_note fields).
Run: python3 tools/write_u4t411.py  (from build/passmaster/)
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QDIR = os.path.join(ROOT, "questions")
POOL = "/home/hatch/workspace/apush/assets/images"

G_A = {"book": "barrons-2027", "chapter": "Chapter 6",
       "section": "Topic 4.11 An Age of Reform, A. Reform Movements in the Antebellum Period"}
G_B = {"book": "barrons-2027", "chapter": "Chapter 6",
       "section": "Topic 4.11 An Age of Reform, B. Debating the Future of Slavery in America"}
G_C = {"book": "barrons-2027", "chapter": "Chapter 6",
       "section": "Topic 4.11 An Age of Reform, C. Growing Tensions over Slavery"}
G_D = {"book": "barrons-2027", "chapter": "Chapter 6",
       "section": "Topic 4.11 An Age of Reform, D. The Women's Rights Movement"}
G_5S = {"book": "5steps-2024", "chapter": "Chapter 13", "section": "An Age of Reform"}
G_PR = {"book": "princeton-25e", "chapter": "Chapter 8", "section": "Religious and Social Movements"}
G_PRAB = {"book": "princeton-25e", "chapter": "Chapter 8", "section": "The Abolition Movement"}

# --- verified stimuli -------------------------------------------------------
S_LOWELL = ('"From whence originated the idea, that it was derogatory to a lady\'s dignity, '
 'or a blot upon the female character, to labor? . . . Homer tells us of princesses who used '
 'to draw water from the springs, and wash with their own hands the finest of the linen of '
 'their respective families. The famous Lucretia used to spin in the midst of her attendants. '
 '. . . To be able to earn one\'s own living by laboring with the hands, should be reckoned '
 'among female accomplishments." — "Dignity of Labor," Lowell Offering, 1842')
S_GARRISON = ('"On this subject, I do not wish to think, or speak, or write, with moderation. '
 '. . . I am in earnest—I will not equivocate—I will not excuse—I will not retreat a single '
 'inch—AND I WILL BE HEARD." — William Lloyd Garrison, "To the Public," The Liberator, '
 'January 1, 1831')
S_TEMPERANCE = ('Alcohol use in the United States, in gallons of absolute alcohol per person '
 'aged 15 and older:\n\n| Year | Gallons per person |\n| --- | --- |\n| 1790 | 5.8 |\n'
 '| 1830 | 7.1 |\n| 1840–1860 | about 3.5 |\n\nThe American Temperance Society, founded in 1826, '
 'claimed 1.5 million members by 1835.')
S_DIX = ('"I come to present the strong claims of suffering humanity. . . . I proceed, '
 'Gentlemen, briefly to call your attention to the present state of Insane Persons confined '
 'within this Commonwealth, in cages, closets, cellars, stalls, pens! Chained, naked, beaten '
 'with rods, and lashed into obedience!" — Dorothea Dix, Memorial to the Legislature of '
 'Massachusetts, 1843')
S_SENECA = ('"We hold these truths to be self-evident: that all men and women are created '
 'equal; that they are endowed by their Creator with certain inalienable rights; that among '
 'these are life, liberty, and the pursuit of happiness. . . . He has never permitted her to '
 'exercise her inalienable right to the elective franchise." — Declaration of Sentiments, '
 'Seneca Falls, New York, 1848')
S_DOUGLASS = ('"The more I read, the more I was led to abhor and detest my enslavers. I could '
 'regard them in no other light than a band of successful robbers, who had left their homes, '
 'and gone to Africa, and stolen us from our homes, and in a strange land reduced us to '
 'slavery." — Frederick Douglass, Narrative of the Life of Frederick Douglass, 1845')
S_GRIMKE = ('"But I ask no favors for my sex. I surrender not our claim to equality. All I ask '
 'of our brethren is, that they will take their feet from off our necks, and permit us to '
 'stand upright on that ground which God designed us to occupy." — Sarah Grimké, Letters on '
 'the Equality of the Sexes, 1838')
S_MANN = ('"Education, then, beyond all other devices of human origin, is the great equalizer '
 'of the conditions of men, — the balance-wheel of the social machinery. . . . It does better '
 'than to disarm the poor of their hostility towards the rich: it prevents being poor." — '
 'Horace Mann, Twelfth Annual Report to the Massachusetts Board of Education, 1848')
S_COLON = ('In 1817, the American Colonization Society was founded to send free African '
 'Americans to Africa. Its supporters bought land in West Africa and founded the colony of '
 'Liberia. Between 1820 and the Civil War, about 12,000 African Americans went to Liberia. '
 'Most African Americans, free or enslaved, showed very little interest in leaving the '
 'United States to live in Africa.')
S_LOWELL_VIEW = ('This view of Lowell, Massachusetts, published between 1840 and 1860, shows a '
 'row of large brick textile mills along the Merrimack River, with church steeples and houses '
 'behind them and farm fields in the foreground. Church steeples rise behind the mills, and small '
 'houses line the streets between them.')

FIG_OFFERING = {"id": "fig-apush-mcq-1076", "file": "u4/5s24-ch13-mcq-04.png",
 "source_url": "https://upload.wikimedia.org/wikipedia/commons/2/28/1845_Lowell_Offering_cover.png",
 "license": "Public domain",
 "caption": "Cover of the Lowell Offering, August 1845, a magazine written by factory girls.",
 "alt": "The cover of the August 1845 Lowell Offering, titled in large letters, with a factory girl standing before a mill building"}
FIG_ROLL = {"id": "fig-apush-mcq-1088", "file": "u4/barrons-2027-pt1-50.jpg",
 "source_url": "https://upload.wikimedia.org/wikipedia/commons/2/2f/Declaration_sentiments_foote_lrg.jpg",
 "license": "Public domain",
 "caption": "Roll of Honor listing the signatures to the Declaration of Sentiments, Seneca Falls, 1848.",
 "alt": "A printed Roll of Honor listing the signatures to the Declaration of Sentiments from the first Woman's Rights Convention at Seneca Falls, July 19-20, 1848, headed Ladies"}
FIG_LOWELL_VIEW = {"file": "u4/barrons-2027-ch06-02.jpg",
 "source_url": "https://upload.wikimedia.org/wikipedia/commons/c/cf/View_of_Lowell%2C_Massachusetts_at_the_confluence_of_the_Merrimack_and_Concord_rivers%2C_with_a_row_of_textile_mills_or_factories_mainly_along_the_Merrimack_River_LCCN94515606.jpg",
 "license": "Public domain",
 "caption": "View of Lowell, Massachusetts, with its textile mills along the Merrimack River, 1840-1860.",
 "alt": "A view of Lowell, Massachusetts, showing a row of large brick textile mills along the Merrimack River with the town behind them"}

def mcq(num, pool, diff, key, skills, themes, reasoning, books, prim, stim_kind,
        stim_text, stim_note, set_id, source, stem, opts, rats, general, figures=None):
    """opts: list of (key, text, misconception-or-None). rats: dict A-D."""
    options = []
    for k, text, misc in opts:
        o = {"key": k, "text": text}
        if misc:
            o["misconception"] = misc
        options.append(o)
    q = {"id": f"apush-mcq-{num}", "type": "mcq", "unit": 4, "topics": ["4.11"],
         "lesson": "apush-u4-l5", "status": "draft", "pool": pool, "difficulty": diff,
         "answerKey": key, "skills": skills, "themes": themes, "reasoning": reasoning,
         "grounding": {"books": books, "primary_sources": prim},
         "stimulus": {"kind": stim_kind, "text": stim_text, "source_note": stim_note},
         "stimulus_set": set_id, "source": source, "stem": stem,
         "options": options, "rationales": dict(rats, general=general)}
    if figures:
        if figures: q["figures"] = figures
    return q

TEST_MCQ = {1077, 1082, 1087, 1092, 1097, 1102}
def pool_of(n):
    return "test" if n in TEST_MCQ else "practice"

QUESTIONS = []
def add(q):
    QUESTIONS.append(q)

# --- Set 1: lowell-offering-42 ----------------------------------------------
NOTE_LOWELL = ("Verbatim public-domain quotation from \"Dignity of Labor,\" Lowell Offering, "
 "1842. Wording checked against the published text as reprinted in Mind Amongst the Spindles "
 "(1845) and the staged survivor barrons-2027-ch06-01; ellipses mark omissions.")
add(mcq(1074, pool_of(1074), 2, "B", ["3.A", "2.A"], ["SOC", "WXT"], "comparison",
 [G_A, G_5S], ["\"Dignity of Labor,\" Lowell Offering, 1842"], "text", S_LOWELL,
 NOTE_LOWELL, "lowell-offering-42",
 "original; stimulus is a verbatim public-domain quotation from the Lowell Offering (1842)",
 "The writer lists princesses, Lucretia, and the wife of Ulysses mainly to show that",
 [("A", "royal women in ancient times were forced to do manual labor",
   "The essay never says these women were forced; it says they chose useful work."),
  ("B", "manual labor was once honorable, even for women of the highest rank", None),
  ("C", "ancient women earned wages for spinning and weaving",
   "The passage is about honor, not pay; no wages are mentioned for these women."),
  ("D", "mill work required the classical learning of Homer and Lucretia",
   "The classical names are examples, not a job requirement for mill work.")],
 {"A": "Nothing in the passage says these women were forced to labor. The writer presents their work as willing and honorable.",
  "B": "The writer reaches back to princesses and Lucretia to prove her point: women of the first rank once did useful work with their hands, so mill work cannot be shameful.",
  "C": "The passage never mentions wages for Homer's princesses or for Lucretia. Its argument is about dignity, not about pay.",
  "D": "The writer quotes Homer as an example, not as a textbook. Mill work asked for hands at a loom, not a classical education."},
 "1. Ask what the list is doing. The writer names princesses, Lucretia, and the wife of Ulysses, all women of high rank.\n"
 "2. Watch what they do. Each one draws water, spins, or weaves with her own hands.\n"
 "3. Connect the list to the question. If the highest women once labored, then labor cannot be a blot on a woman's character.\n"
 "Background: The essay appeared in the Lowell Offering, a magazine written by the young women working in Lowell's textile mills.\n"
 "Remember: when a writer lists famous examples, ask what rule the examples are meant to prove."))
add(mcq(1075, pool_of(1075), 3, "D", ["3.D", "1.B"], ["SOC", "WXT"], "causation",
 [G_A, G_5S], ["\"Dignity of Labor,\" Lowell Offering, 1842"], "text", S_LOWELL,
 NOTE_LOWELL, "lowell-offering-42",
 "original; stimulus is a verbatim public-domain quotation from the Lowell Offering (1842)",
 "The essay's defense of working women grew most directly out of which of the following developments?",
 [("A", "The religious revivals of the Second Great Awakening",
   "Revivals fed reform, but this essay answers a stigma about wage work, not a sermon."),
  ("B", "The expansion of voting rights to propertyless white men",
   "Voting rights grew in this era, but the essay is about women's labor, not the ballot."),
  ("C", "The growth of cotton plantations in the South",
   "Southern cotton fed the mills, but the essay defends the women who worked in them."),
  ("D", "Young farm women taking wage work in textile mills", None)],
 {"A": "The Awakening inspired many reformers, but the essay's subject is the respectability of mill work, which came from the new experience of wage labor.",
  "B": "Wider voting rights changed politics for white men. The essay defends women who earned wages, a different development.",
  "C": "Cotton from Southern plantations supplied Lowell's mills, but the essay is about the women tending the looms, not about where the cotton grew.",
  "D": "Thousands of farm daughters went to Lowell to earn cash wages, and neighbors called their work degrading. The essay answers that charge directly."},
 "1. Name the charge. Neighbors said it was derogatory to a lady's dignity to labor for a living.\n"
 "2. Ask who faced it. The charge fell on young farm women who had left home to earn wages in the mills.\n"
 "3. Read the essay as an answer. Its roll call of laboring princesses defends exactly those women.\n"
 "Background: The first Lowell mill opened in 1823, and by the 1840s the mills employed thousands of young women.\n"
 "Remember: an essay that defends a group usually answers a charge that group was actually facing."))
add(mcq(1076, pool_of(1076), 4, "A", ["2.A", "3.A"], ["SOC", "ARC"], "continuity-change",
 [G_A, G_5S], ["\"Dignity of Labor,\" Lowell Offering, 1842"], "mixed",
 S_LOWELL + "\n\nThe cover of the August 1845 Lowell Offering is shown below.",
 NOTE_LOWELL + " Cover image viewed before writing: Lowell Offering, August 1845, public domain.",
 "lowell-offering-42",
 "original; stimulus is a verbatim public-domain quotation from the Lowell Offering (1842), with its cover",
 "The August 1845 cover of the Lowell Offering calls it \"a repository of original articles, written by factory girls.\" Taken with the essay, the magazine best illustrates which of the following?",
 [("A", "Mill women used print to defend their respectability and claim a voice", None),
  ("B", "Mill owners published the magazine to recruit new workers to Lowell",
   "The cover says the articles were written by factory girls, not by the owners."),
  ("C", "Outside reformers used the magazine to expose dangerous mill conditions",
   "The essay defends mill work as honorable; it does not expose dangers."),
  ("D", "Transcendentalist writers in Concord celebrated factory life as a spiritual ideal",
   "The writers were mill workers, not the Concord circle around Emerson.")],
 {"A": "The cover announces that factory girls wrote the pieces themselves, and the essay inside defends their labor as honorable. Print gave them a voice of their own.",
  "B": "Nothing on the cover speaks for the owners. The magazine's claim is the opposite: the writers are the factory girls.",
  "C": "An exposé would list injuries and abuses. This essay argues that mill work is respectable, which is a defense, not an exposé.",
  "D": "Emerson and Thoreau wrote about self-trust and nature, not about mill work. The Offering's writers were the workers themselves."},
 "1. Read the cover line. The articles were written by factory girls, not about them.\n"
 "2. Add the essay. It argues that earning a living by hand is an accomplishment, not a disgrace.\n"
 "3. Put the two together. The magazine let mill women answer their critics in their own words.\n"
 "Background: The Lowell Offering began in 1840, written by the mill women in their spare hours.\n"
 "Remember: when workers publish their own magazine, ask what charge they are answering.",
 figures=[dict(FIG_OFFERING)]))

# --- Set 2: garrison-liberator-31 --------------------------------------------
NOTE_GARRISON = ("Verbatim public-domain quotation from William Lloyd Garrison, \"To the Public,\" "
 "The Liberator, January 1, 1831. Wording checked against the first-edition text as reprinted "
 "by Britannica and the LibreTexts edition; ellipses mark omissions.")
add(mcq(1077, pool_of(1077), 3, "C", ["1.B", "3.A"], ["SOC", "PCE"], "causation",
 [G_B, G_5S, G_PRAB], ["William Lloyd Garrison, \"To the Public,\" The Liberator, 1831"],
 "text", S_GARRISON, NOTE_GARRISON, "garrison-liberator-31",
 "original; stimulus is a verbatim public-domain quotation from Garrison, The Liberator (1831)",
 "Garrison's refusal to use \"moderation\" best illustrates which of the following positions?",
 [("A", "Gradual emancipation, ending slavery over time",
   "Gradualism is the moderate path; Garrison rejects moderation outright."),
  ("B", "Colonization of free African Americans in Liberia",
   "Colonization sends people away; Garrison demands freedom here, now."),
  ("C", "Immediate and uncompensated emancipation", None),
  ("D", "Leaving slavery to be decided by each state",
   "Leaving it to the states is a compromise; Garrison demands a national end to slavery.")],
 {"A": "Gradual emancipation would free slaves slowly, over generations. Garrison says he will not retreat a single inch, which is the opposite of gradual.",
  "B": "Colonization would send free Black people to Africa. Garrison's editorial demands freedom in America, not removal.",
  "C": "Garrison refuses moderation and vows to be heard. He wants slavery ended at once, with no payment to owners and equal rights for the freed.",
  "D": "Letting each state decide would leave slavery standing in the South. Garrison calls the whole nation to end it."},
 "1. Hear the vow. Garrison will not think, speak, or write with moderation about slavery.\n"
 "2. Name what no moderation means. He will not accept delay, payment to owners, or removal to Africa.\n"
 "3. Match the demand. Ending slavery at once, unpaid, is immediate emancipation.\n"
 "Background: Garrison began publishing the Liberator in Boston on January 1, 1831.\n"
 "Remember: when a reformer refuses moderation, ask which compromise he is refusing."))
add(mcq(1078, pool_of(1078), 3, "A", ["3.D", "6.B"], ["ARC", "SOC"], "causation",
 [G_B, G_PR, G_PRAB], ["William Lloyd Garrison, \"To the Public,\" The Liberator, 1831"],
 "text", S_GARRISON, NOTE_GARRISON, "garrison-liberator-31",
 "original; stimulus is a verbatim public-domain quotation from Garrison, The Liberator (1831)",
 "The passage most directly reflects the influence of which of the following on the abolition movement?",
 [("A", "The Second Great Awakening's belief that people could perfect society", None),
  ("B", "The Market Revolution's demand for Southern cotton and new markets",
   "Cotton made slavery profitable; it pushed against abolition, not for it."),
  ("C", "Jacksonian support for states' rights over federal power",
   "States' rights shielded slavery; Garrison appeals to a national moral duty."),
  ("D", "The Missouri Compromise's line at 36°30′",
   "The compromise drew a line for slavery's spread; it did not inspire Garrison's moral urgency.")],
 {"A": "The Awakening taught that sinners could choose conversion and society could be perfected. Garrison's moral urgency carries that perfectionist faith into antislavery.",
  "B": "The cotton boom made slavery richer and harder to end. It explains why slavery grew, not why Garrison attacked it.",
  "C": "Jackson's states' rights politics left slavery to the states. Garrison demands the nation end slavery, whatever the states say.",
  "D": "The Missouri Compromise of 1820 settled where slavery could spread. It was a political bargain, not the source of Garrison's moral fire."},
 "1. Find the engine. Garrison speaks like a preacher: slavery is a sin, and the nation must repent now.\n"
 "2. Trace the engine. The Awakening taught that people could choose good and perfect society.\n"
 "3. Rule out the rivals. Cotton, states' rights, and compromise all slowed abolition, not sped it.\n"
 "Background: Revival preaching in the 1820s and 1830s turned converts into reformers against drink, slavery, and vice.\n"
 "Remember: a moral crusade usually has a religious root — find the belief behind the demand."))
add(mcq(1079, pool_of(1079), 4, "D", ["3.B", "1.A"], ["PCE", "SOC"], "comparison",
 [G_B, G_C, G_PRAB], ["William Lloyd Garrison, \"To the Public,\" The Liberator, 1831"],
 "text", S_GARRISON, NOTE_GARRISON, "garrison-liberator-31",
 "original; stimulus is a verbatim public-domain quotation from Garrison, The Liberator (1831)",
 "In 1831, a reader would have found Garrison's position most different from which earlier approach to ending slavery?",
 [("A", "Quaker opposition to slavery on moral grounds",
   "Quakers also called slavery wrong; they differed on tactics, not on the goal."),
  ("B", "Free Black abolitionism, such as David Walker's Appeal",
   "Walker also demanded an end to slavery now; Garrison learned from Black abolitionists."),
  ("C", "Southern calls to defend slavery as a positive good",
   "That defends slavery; it is not an approach to ending it."),
  ("D", "Gradual emancipation paired with colonization in Africa", None)],
 {"A": "Quakers had opposed slavery for decades on moral grounds. Garrison shared their moral view and differed mainly in his louder, public tactics.",
  "B": "Walker's Appeal of 1829 urged Black people to resist slavery. Garrison was inspired by Walker, so the two stood close together.",
  "C": "Defending slavery as a positive good is the opposite of ending it. The question asks about approaches to ending slavery.",
  "D": "Before Garrison, most white antislavery groups favored freeing slaves slowly and sending freed people to Africa. Garrison broke with both ideas at once."},
 "1. List the old plan. Gradualists would free slaves slowly and colonize the freed in Africa.\n"
 "2. List Garrison's plan. He demands freedom at once, with no payment and equal rights in America.\n"
 "3. Compare the two. Every part of Garrison's demand breaks the old plan.\n"
 "Background: The American Colonization Society, founded in 1817, sent about 12,000 African Americans to Liberia before the Civil War.\n"
 "Remember: to see what is new, name the old plan first, then watch each part change."))

# --- Set 3: temperance-numbers ------------------------------------------------
NOTE_TEMP = ("Table figures from W. J. Rorabaugh's research on American alcohol consumption, "
 "as reported by the National Archives ('Spirited Republic'): 5.8 gallons in 1790, 7.1 in "
 "1830, about 3.5 by 1840-1860, per person aged 15 and older. Membership figure from Barron's "
 "Premium 2027, Chapter 6, Topic 4.11, A.")
add(mcq(1080, pool_of(1080), 2, "B", ["1.A", "4.A"], ["SOC", "WXT"], "continuity-change",
 [G_A, G_5S], [], "table", S_TEMPERANCE, NOTE_TEMP, "temperance-numbers",
 "original; stimulus table drawn from Rorabaugh / National Archives figures and Barron's",
 "The table best supports which of the following conclusions?",
 [("A", "Alcohol use rose steadily from 1790 to 1860",
   "The table shows a peak in 1830 and a fall after, not a steady rise."),
  ("B", "Alcohol use peaked around 1830 and then fell sharply", None),
  ("C", "Americans drank the least alcohol in 1830",
   "1830 is the highest number in the table, not the lowest."),
  ("D", "Alcohol use stayed about the same across the period",
   "The numbers move from 5.8 to 7.1 to about 3.5, which is a large change.")],
 {"A": "The numbers rise from 1790 to 1830, then fall to about 3.5. A steady rise would keep climbing.",
  "B": "The table climbs to 7.1 gallons in 1830, the highest figure, then drops to about 3.5. That is a peak followed by a sharp fall.",
  "C": "In 1830 the figure is 7.1 gallons, the highest in the table. The lowest comes later, after the temperance campaigns.",
  "D": "The figures change by nearly half, from 7.1 down to about 3.5. That is a large change, not a flat line."},
 "1. Read the rows in order. The figure rises from 5.8 in 1790 to 7.1 in 1830.\n"
 "2. Read the last row. By 1840-1860 it has fallen to about 3.5 gallons.\n"
 "3. Name the shape. A rise to a peak, then a sharp fall.\n"
 "Background: The temperance movement, the largest reform movement of the first half of the nineteenth century, campaigned against drinking in these decades.\n"
 "Remember: a table tells its story in order — read the rows one by one before judging the whole."))
add(mcq(1081, pool_of(1081), 3, "C", ["3.A", "1.B"], ["SOC", "ARC"], "causation",
 [G_A, G_PR], [], "table", S_TEMPERANCE, NOTE_TEMP, "temperance-numbers",
 "original; stimulus table drawn from Rorabaugh / National Archives figures and Barron's",
 "Which of the following best explains why the temperance movement drew its largest following in the 1830s?",
 [("A", "The Eighteenth Amendment had just banned alcohol nationwide",
   "National prohibition came in 1919, almost a century later."),
  ("B", "Most Americans had already stopped drinking entirely by 1830",
   "The table shows drinking at its peak in 1830, not its end."),
  ("C", "Drinking peaked, and its costs fell hardest on women and families", None),
  ("D", "The movement was led mainly by German and Irish Catholic immigrants",
   "German and Irish Catholic immigrants mostly opposed temperance, not led it.")],
 {"A": "The Eighteenth Amendment was ratified in 1919. The temperance movement of the 1830s was a century earlier.",
  "B": "The table shows 1830 as the peak of drinking, with 7.1 gallons per person. Americans had not stopped drinking; they were drinking more than ever.",
  "C": "Drinking peaked in 1830, and women saw the cost at home: wages spent in taverns and drunken abuse. That is why women filled the movement's ranks.",
  "D": "Catholic immigrants from Germany and Ireland generally opposed temperance. The movement was led by Protestant women of the middle and upper classes."},
 "1. Check the date. The movement grew when drinking stood at its peak, 7.1 gallons in 1830.\n"
 "2. Ask who paid. Women watched husbands spend pay in taverns and come home drunk.\n"
 "3. Match the followers. The people hurt most became the movement's largest following.\n"
 "Background: By 1830 the average man drank almost ten gallons of hard liquor a year, plus about thirty gallons of beer, wine, and cider.\n"
 "Remember: a reform movement grows where the pain is felt — find who pays the cost."))
add(mcq(1082, pool_of(1082), 4, "A", ["3.C", "6.B"], ["SOC", "PCE"], "causation",
 [G_A, G_5S], [], "table", S_TEMPERANCE, NOTE_TEMP, "temperance-numbers",
 "original; stimulus table drawn from Rorabaugh / National Archives figures and Barron's",
 "The movement's success in cutting drinking by about half in the decade after 1830 best illustrates which broader pattern of antebellum reform?",
 [("A", "Reformers using voluntary pledges and moral persuasion to change private behavior", None),
  ("B", "Congress passing a federal ban on the sale of alcohol",
   "No federal ban existed until 1919; the 1830s campaigns worked by persuasion."),
  ("C", "State governments refusing to act against drinking",
   "States did act: Maine went dry in 1851 and twelve other states followed."),
  ("D", "Temperance as a movement centered in the slave South",
   "Temperance was strongest in the North; the South's reform energy went elsewhere.")],
 {"A": "Temperance activists asked drinkers to sign pledges to abstain, and the American Temperance Society grew to 1.5 million members by 1835. Persuasion, not law, cut drinking first.",
  "B": "Congress passed no alcohol ban in the 1830s. National prohibition waited until the Eighteenth Amendment in 1919.",
  "C": "States did act against drinking. Maine banned the sale of alcohol in 1851, and twelve other states followed it.",
  "D": "Temperance was a Northern movement, rooted in Protestant churches. The slave South was not its center."},
 "1. Look at the result. Drinking fell by about half in the decade after 1830.\n"
 "2. Ask what did it. The fall came before any prohibition law, while pledges and societies spread.\n"
 "3. Name the pattern. Reformers changed private habits by persuasion first, and laws followed later.\n"
 "Background: Maine became a dry state in 1851, followed by twelve other states in the 1850s.\n"
 "Remember: in antebellum reform, the pledge often came before the law — check which came first."))

# --- Set 4: dix-memorial-43 ---------------------------------------------------
NOTE_DIX = ("Verbatim public-domain quotation from Dorothea Dix, Memorial to the Legislature of "
 "Massachusetts (Boston: Munroe & Francis, 1843). Wording checked against the full text at the "
 "Disability History Museum and the American Journal of Public Health reprint; ellipses mark "
 "omissions.")
add(mcq(1083, pool_of(1083), 2, "D", ["1.A", "3.A"], ["SOC", "PCE"], "causation",
 [G_A, G_5S], ["Dorothea Dix, Memorial to the Legislature of Massachusetts, 1843"],
 "text", S_DIX, NOTE_DIX, "dix-memorial-43",
 "original; stimulus is a verbatim public-domain quotation from Dix, Memorial (1843)",
 "Dix's memorial asks the Massachusetts legislature to do which of the following?",
 [("A", "Execute people with mental illness as criminals",
   "Dix wants these people treated as patients, not punished as criminals."),
  ("B", "Send people with mental illness back to their families",
   "Many had no family able to care for them; Dix asks the state to build asylums."),
  ("C", "Close all asylums in Massachusetts",
   "Dix wants more asylums built, not fewer."),
  ("D", "Build separate, humane asylums for people with mental illness", None)],
 {"A": "Dix calls the confined 'suffering humanity' and asks for relief, not punishment. Execution is the opposite of her plea.",
  "B": "Dix's cases show people locked in almshouses and jails, not cared for at home. Her answer is state asylums, not family care.",
  "C": "Dix's memorial led to the expansion of the Worcester asylum. She wanted the state to build asylums, not close them.",
  "D": "Dix shows the insane kept in cages and stalls, then asks the legislature to give them proper asylums. Her plea is for humane, separate care."},
 "1. Hear the plea. Dix calls herself the advocate of helpless, forgotten people.\n"
 "2. See the evidence. She lists cages, closets, cellars, stalls, and pens.\n"
 "3. Name the ask. She wants the state to build asylums where these people are treated as patients.\n"
 "Background: Dix visited jails and almshouses across Massachusetts in 1840 and 1841 before writing the memorial.\n"
 "Remember: a reformer's evidence points at her remedy — the horror she lists is the thing her remedy replaces."))
add(mcq(1084, pool_of(1084), 3, "B", ["2.B", "3.A"], ["SOC", "ARC"], "comparison",
 [G_A, G_PR], ["Dorothea Dix, Memorial to the Legislature of Massachusetts, 1843"],
 "text", S_DIX, NOTE_DIX, "dix-memorial-43",
 "original; stimulus is a verbatim public-domain quotation from Dix, Memorial (1843)",
 "Dix's list of \"cages, closets, cellars, stalls, pens\" is meant to show that people with mental illness were",
 [("A", "kept in crowded but comfortable hospitals with good care",
   "Cages and stalls are not hospital rooms; the list shows neglect, not comfort."),
  ("B", "treated like criminals or animals, not like patients", None),
  ("C", "given more care and comfort than other prisoners",
   "Dix shows them chained and beaten, which is worse care, not better."),
  ("D", "housed mainly in private homes with their families",
   "The list names jails and almshouses, public places, not private homes.")],
 {"A": "A cage or a stall is not a hospital room. Dix lists them to show confinement without care.",
  "B": "Cages, stalls, and pens hold animals; chains and rods punish criminals. Dix's list says the insane were treated as both, never as patients.",
  "C": "Dix describes people chained, naked, and beaten with rods. That is harsher treatment than ordinary prisoners received, not better.",
  "D": "Dix found these people in jails and almshouses, not in private homes. Her memorial is addressed to the legislature because the state held them."},
 "1. Picture each word. A cage holds an animal, a stall holds livestock, a cellar stores goods.\n"
 "2. Add the treatment. The confined were chained, naked, and beaten with rods.\n"
 "3. Name the point. Dix proves that Massachusetts treated sick people as beasts and criminals.\n"
 "Background: In early America, people with mental illness were often jailed as common criminals.\n"
 "Remember: a list of places can be an argument — ask what kind of place each word names."))
add(mcq(1085, pool_of(1085), 4, "C", ["2.A", "6.A"], ["PCE", "SOC"], "causation",
 [G_A, G_5S, G_PR], ["Dorothea Dix, Memorial to the Legislature of Massachusetts, 1843"],
 "text", S_DIX, NOTE_DIX, "dix-memorial-43",
 "original; stimulus is a verbatim public-domain quotation from Dix, Memorial (1843)",
 "Dix's memorial best illustrates which feature of antebellum reform?",
 [("A", "Reformers seeking a federal constitutional amendment from Congress",
   "Dix petitioned a state legislature, not Congress, and asked for no amendment."),
  ("B", "Reform led by the Democratic Party and its leaders",
   "Democrats were skeptical of expanded government; reform drew more Whig support."),
  ("C", "Women using investigation and petitions to move state governments", None),
  ("D", "Reformers rejecting government action entirely",
   "Dix asks the government to build asylums; she wants more state action, not less.")],
 {"A": "Dix's memorial went to the Massachusetts legislature and asked it to expand the Worcester asylum. No constitutional amendment was involved.",
  "B": "Democrats tended to oppose the expanded government reformers called for. Reform energy ran more through Whigs and voluntary societies.",
  "C": "Dix, a woman with no office, investigated jails herself and petitioned the legislature. Her memorial moved Massachusetts to expand its asylum.",
  "D": "Dix's whole plea asks the state to act and spend. Rejecting government action is the opposite of her memorial."},
 "1. Note who speaks. Dix is a woman with no office, addressing the legislature as a petitioner.\n"
 "2. Note how she speaks. She brings facts from her own visits to jails and almshouses.\n"
 "3. Note the result. Her petition moved the state to expand the Worcester asylum.\n"
 "Background: Women, barred from voting and office, used moral reform societies and petitions to enter public life.\n"
 "Remember: when a reformer has no vote, watch for the petition — it is her way into government."))

# --- Set 5: seneca-sentiments-48 ---------------------------------------------
NOTE_SENECA = ("Verbatim public-domain quotation from the Declaration of Sentiments, Seneca Falls, "
 "New York, 1848. Wording checked against the Wikisource text and the National Park Service "
 "transcript of the Report of the Woman's Rights Convention; ellipses mark omissions.")
add(mcq(1086, pool_of(1086), 3, "A", ["3.A", "1.B"], ["PCE", "SOC"], "comparison",
 [G_D, G_5S], ["Declaration of Sentiments, Seneca Falls, 1848"],
 "text", S_SENECA, NOTE_SENECA, "seneca-sentiments-48",
 "original; stimulus is a verbatim public-domain quotation from the Declaration of Sentiments (1848)",
 "The Declaration's opening line adapts which of the following documents?",
 [("A", "The Declaration of Independence", None),
  ("B", "The preamble to the Constitution",
   "The preamble begins 'We the People'; the Sentiments copies the Declaration's opening, not the preamble's."),
  ("C", "The Bill of Rights",
   "The Bill of Rights lists amendments; the Sentiments copies the Declaration's 'self-evident' truths."),
  ("D", "Common Sense",
   "Paine's pamphlet argues for independence; the Sentiments borrows the Declaration's exact structure.")],
 {"A": "The Sentiments opens 'When, in the course of human events' and declares all men and women created equal, echoing the Declaration of 1776 almost word for word.",
  "B": "The Constitution's preamble opens 'We the People of the United States.' The Sentiments follows the Declaration, not the preamble.",
  "C": "The Bill of Rights is a list of amendments to the Constitution. The Sentiments borrows the Declaration's opening truths, not the amendments.",
  "D": "Common Sense is Paine's argument for independence. The Sentiments borrows the Declaration's language and its list of grievances."},
 "1. Match the opening. 'When, in the course of human events' is the Declaration of Independence, nearly word for word.\n"
 "2. Match the claim. 'All men and women are created equal' rewrites Jefferson's 'all men are created equal.'\n"
 "3. See the move. The writers claim the founders' promise for women too.\n"
 "Background: Elizabeth Cady Stanton drafted the Declaration of Sentiments for the Seneca Falls Convention of July 1848.\n"
 "Remember: when a document echoes a famous text, ask whose promise it is claiming."))
add(mcq(1087, pool_of(1087), 3, "D", ["1.A", "3.A"], ["SOC", "PCE"], "causation",
 [G_D, G_PR], ["Declaration of Sentiments, Seneca Falls, 1848"],
 "text", S_SENECA, NOTE_SENECA, "seneca-sentiments-48",
 "original; stimulus is a verbatim public-domain quotation from the Declaration of Sentiments (1848)",
 "The grievance about the \"elective franchise\" shows the convention demanding which of the following?",
 [("A", "Women's right to own textile mills",
   "The franchise is the vote, not property in mills."),
  ("B", "Women's right to preach in churches",
   "Preaching is a pulpit question; the franchise is the ballot box."),
  ("C", "Women's right to serve in the military",
   "The elective franchise means voting, not military service."),
  ("D", "Women's right to vote", None)],
 {"A": "The elective franchise is the right to vote in elections. Owning a mill is a property question, not the franchise.",
  "B": "Women preaching was debated in churches, but the franchise names the vote, not the pulpit.",
  "C": "Military service is not the elective franchise. The phrase means the right to choose representatives by voting.",
  "D": "'He has never permitted her to exercise her inalienable right to the elective franchise' means men denied women the vote, and the convention demanded it."},
 "1. Translate the phrase. The elective franchise is the right to vote for representatives.\n"
 "2. Read the grievance. 'He has never permitted her to exercise' it — men kept the vote from women.\n"
 "3. Name the demand. The convention claims the vote as an inalienable right.\n"
 "Background: The Seneca Falls Convention of 1848 was the first public meeting called to raise the issue of women's suffrage.\n"
 "Remember: translate the old phrase first — 'franchise' means the vote, and the grievance tells you who was denied it."))
add(mcq(1088, pool_of(1088), 4, "B", ["2.B", "4.A"], ["SOC", "ARC"], "continuity-change",
 [G_D, G_PR], ["Declaration of Sentiments, Seneca Falls, 1848"],
 "mixed", S_SENECA + "\n\nThe \"Roll of Honor\" listing the signatures to the Declaration of Sentiments is shown below.",
 NOTE_SENECA + " Roll of Honor image viewed before writing: printed 1848, Library of Congress, public domain.",
 "seneca-sentiments-48",
 "original; stimulus is a verbatim public-domain quotation from the Declaration of Sentiments (1848), with its Roll of Honor",
 "The \"Roll of Honor\" shown here lists the signatures to the Declaration of Sentiments. The roll best supports which of the following claims about the convention?",
 [("A", "The declaration was signed only by the men at the convention",
   "The visible list is headed 'LADIES' and names Lucretia Mott and Elizabeth Cady Stanton."),
  ("B", "Women who signed put their names publicly to equal rights", None),
  ("C", "The declaration was signed in secret to avoid newspaper publicity",
   "A printed roll of honor publishes the names; secrecy would hide them."),
  ("D", "The declaration was signed by members of Congress in Washington",
   "The signers were reformers from New York, not congressmen.")],
 {"A": "The image shows a list headed 'LADIES,' beginning with Lucretia Mott. Women signed first and in large numbers.",
  "B": "The roll prints the signers' names under the convention's title, with Mott and Stanton at the top. Signing publicly meant owning the demand for equal rights.",
  "C": "A 'Roll of Honor' is printed to be seen. The names were published, not hidden.",
  "D": "The signers were women and men of the reform networks around Seneca Falls, not members of Congress."},
 "1. Read the heading. This is a roll of honor, a published list of signatures.\n"
 "2. Read the names. Lucretia Mott and Elizabeth Cady Stanton head the ladies' list.\n"
 "3. Ask what signing meant. In 1848, putting your name to women's equality was a public act.\n"
 "Background: One hundred women and men signed the Declaration of Sentiments at Seneca Falls.\n"
 "Remember: a signature list is evidence of courage — ask what the signers risked by signing.",
 figures=[dict(FIG_ROLL)]))

# --- Set 6: douglass-reading-45 ----------------------------------------------
NOTE_DOUGLASS = ("Verbatim public-domain quotation from Frederick Douglass, Narrative of the Life "
 "of Frederick Douglass (Boston: Anti-Slavery Office, 1845), Chapter VII. Wording checked "
 "against the Project Gutenberg text and the UNC Documenting the American South edition.")
add(mcq(1089, pool_of(1089), 2, "C", ["1.A", "2.B"], ["SOC", "ARC"], "causation",
 [G_B, G_5S, G_PRAB], ["Frederick Douglass, Narrative of the Life of Frederick Douglass, 1845"],
 "text", S_DOUGLASS, NOTE_DOUGLASS, "douglass-reading-45",
 "original; stimulus is a verbatim public-domain quotation from Douglass, Narrative (1845)",
 "According to Douglass, learning to read led him to",
 [("A", "accept slavery as a natural and unchangeable condition",
   "Reading made Douglass hate slavery more, not accept it."),
  ("B", "forgive his enslavers for their cruelty toward him",
   "Douglass calls them robbers and loathes them; forgiveness is nowhere in the passage."),
  ("C", "see his enslavers as robbers and hate slavery more", None),
  ("D", "forget the African home he had been stolen from",
   "Douglass remembers the theft from Africa; reading sharpened the memory, not erased it.")],
 {"A": "Douglass says reading brought 'another even more painful' difficulty. It deepened his hatred of slavery, not his acceptance of it.",
  "B": "Douglass says he loathed his enslavers as the meanest and most wicked of men. That is the opposite of forgiveness.",
  "C": "Douglass writes that the more he read, the more he was led to abhor his enslavers, seeing them as robbers who stole his people from Africa.",
  "D": "Douglass remembers the stealing from Africa in detail. Reading gave him words for the crime; it did not make him forget it."},
 "1. Follow the chain. Reading gave Douglass words to meet the arguments for slavery.\n"
 "2. Watch the cost. The same reading made him abhor his enslavers more, not less.\n"
 "3. Name the result. Knowledge turned a slave's suffering into a clear charge: robbery.\n"
 "Background: Douglass learned to read in Baltimore, where his enslaver warned that learning would unfit a slave for slavery.\n"
 "Remember: in a slave narrative, reading is never neutral — ask what the reader does with it."))
add(mcq(1090, pool_of(1090), 4, "A", ["3.D", "1.B"], ["SOC", "WXT"], "causation",
 [G_B, G_PRAB], ["Frederick Douglass, Narrative of the Life of Frederick Douglass, 1845"],
 "text", S_DOUGLASS, NOTE_DOUGLASS, "douglass-reading-45",
 "original; stimulus is a verbatim public-domain quotation from Douglass, Narrative (1845)",
 "The passage best illustrates which of the following?",
 [("A", "Enslaved people resisted by seeking knowledge their enslavers denied them", None),
  ("B", "Enslavers encouraged enslaved people to read and write freely",
   "Douglass's enslaver warned that learning would spoil a slave; reading was forbidden, not encouraged."),
  ("C", "Douglass learned to read in a Massachusetts public school",
   "Douglass learned in secret, trading bread for lessons; no public school taught him."),
  ("D", "Reading was common among enslaved people across the South",
   "Teaching enslaved people to read was banned in many Southern states; Douglass's learning was exceptional.")],
 {"A": "Douglass learned to read in secret, against his enslaver's orders, and used reading to argue against slavery. Knowledge itself was his resistance.",
  "B": "Master Hugh warned that learning would forever unfit a slave for slavery. Enslavers feared literacy, they did not encourage it.",
  "C": "No school taught Douglass. He learned from white playmates and from books he read in secret, trading food for lessons.",
  "D": "Southern states banned teaching enslaved people to read. Douglass's literacy was rare and dangerous, not common."},
 "1. Ask how Douglass learned. He learned in secret, against his enslaver's direct warning.\n"
 "2. Ask what reading did. It gave him arguments against slavery and a hatred of it.\n"
 "3. Name the pattern. Seeking forbidden knowledge was itself a form of resistance.\n"
 "Background: In many Southern states it was illegal to teach an enslaved person to read or write.\n"
 "Remember: when something is forbidden to a group, learning it anyway is resistance — ask who forbade it and why."))
add(mcq(1091, pool_of(1091), 4, "D", ["3.B", "6.B"], ["SOC", "PCE"], "comparison",
 [G_B, G_PRAB], ["Frederick Douglass, Narrative of the Life of Frederick Douglass, 1845"],
 "text", S_DOUGLASS, NOTE_DOUGLASS, "douglass-reading-45",
 "original; stimulus is a verbatim public-domain quotation from Douglass, Narrative (1845)",
 "Douglass's account most directly challenges which of the following ideas?",
 [("A", "That slavery was unprofitable for enslavers",
   "Douglass never discusses profits; his charge is moral, not economic."),
  ("B", "That the North opposed slavery",
   "Douglass says nothing about Northern opinion in this passage."),
  ("C", "That literacy was illegal in every state",
   "Teaching slaves to read was banned in many Southern states, not in every state."),
  ("D", "That enslaved people were content with slavery", None)],
 {"A": "Douglass's passage says nothing about whether slavery paid. His argument is that slavery is robbery, not that it loses money.",
  "B": "The passage is about Douglass's own mind, not about Northern politics. It neither supports nor challenges claims about the North.",
  "C": "Bans on teaching enslaved people to read existed in many Southern states, but not in every state. Douglass's account does not turn on that claim.",
  "D": "Douglass describes torment, anguish, and a wish for death rather than slavery. A contented slave would not write this passage."},
 "1. Read Douglass's feelings. Reading tormented his soul to unutterable anguish.\n"
 "2. Ask what idea that feeling breaks. A person content with slavery does not wish himself dead.\n"
 "3. Rule out the rest. Profits, Northern opinion, and the reach of literacy laws are not in the passage.\n"
 "Background: Douglass published his Narrative in 1845, seven years after escaping slavery in Maryland.\n"
 "Remember: a first-person account is strongest against claims about how people felt — test the feeling first."))
add(mcq(1092, pool_of(1092), 4, "B", ["2.A", "6.A"], ["ARC", "SOC"], "causation",
 [G_B, G_5S, G_PRAB], ["Frederick Douglass, Narrative of the Life of Frederick Douglass, 1845"],
 "text", S_DOUGLASS, NOTE_DOUGLASS, "douglass-reading-45",
 "original; stimulus is a verbatim public-domain quotation from Douglass, Narrative (1845)",
 "The passage's publication in 1845 mattered to abolitionism mainly because",
 [("A", "it proved the Liberator's editors wrong about slavery's nature",
   "Douglass and Garrison were allies; the Narrative supported the Liberator, not refuted it."),
  ("B", "a formerly enslaved man's testimony gave evidence no white writer could", None),
  ("C", "it called for the colonization of freed people in Liberia",
   "Douglass opposed colonization; he demanded rights in America, not removal."),
  ("D", "it defended gradual emancipation over immediate abolition",
   "Douglass demanded freedom now; his life story argues for immediatism, not delay.")],
 {"A": "Douglass spoke at abolitionist meetings and wrote for the movement. His Narrative strengthened Garrison's paper, it did not prove it wrong.",
  "B": "A white writer could argue against slavery, but only a formerly enslaved person could testify from inside it. Douglass's own story was evidence of a new kind.",
  "C": "Douglass called colonization a plan that accommodated slavery. His book argues for freedom and equality in the United States.",
  "D": "Douglass escaped slavery and demanded its immediate end. Nothing in the Narrative asks the nation to wait."},
 "1. Ask who is speaking. A man who lived slavery writes his own life, in his own words.\n"
 "2. Ask what only he can give. No white abolitionist could testify from inside the slave's experience.\n"
 "3. Name the value. His testimony turned argument into evidence.\n"
 "Background: Douglass escaped from slavery in 1838 and became the most famous Black abolitionist speaker in America.\n"
 "Remember: testimony beats argument when the question is what something felt like — ask who lived it."))

# --- Set 7: grimke-equality-38 ------------------------------------------------
NOTE_GRIMKE = ("Verbatim public-domain quotation from Sarah Grimké, Letters on the Equality of "
 "the Sexes (Boston: Isaac Knapp, 1838), Letter II, written July 1837. Wording checked against "
 "the Project Gutenberg edition. Note: the passage is Sarah Grimké's, not her sister Angelina's.")
add(mcq(1093, pool_of(1093), 3, "C", ["1.B", "2.A"], ["SOC", "PCE"], "causation",
 [G_D, G_PR], ["Sarah Grimké, Letters on the Equality of the Sexes, 1838"],
 "text", S_GRIMKE, NOTE_GRIMKE, "grimke-equality-38",
 "original; stimulus is a verbatim public-domain quotation from Sarah Grimké, Letters (1838)",
 "Grimké's central demand is that",
 [("A", "women be given favors and protection by men",
   "Grimké says plainly, 'I ask no favors for my sex.'"),
  ("B", "women withdraw from public life and speaking",
   "Grimké writes and speaks in public; she demands a public voice, not silence."),
  ("C", "men stop standing in the way of women's equality", None),
  ("D", "women be given the vote immediately at Seneca Falls",
   "The vote comes later; this letter demands equality in general, not the ballot in particular.")],
 {"A": "Grimké opens with 'I ask no favors for my sex.' Favors are exactly what she refuses.",
  "B": "Grimké's letters were published in newspapers and read across the country. She claims public life for women, not withdrawal from it.",
  "C": "Grimké asks only that men take their feet from off women's necks and let women stand upright. Her demand is that men stop blocking equality.",
  "D": "The letter claims equality, not the ballot box in particular. The vote becomes the movement's central demand at Seneca Falls, ten years later."},
 "1. Read the first sentence. Grimké asks no favors and surrenders no claim to equality.\n"
 "2. Read the image. Men stand with their feet on women's necks, holding them down.\n"
 "3. Name the demand. She asks men to step off, not to hand women a gift.\n"
 "Background: Sarah Grimké wrote these letters in 1837 after ministers condemned women speaking in public.\n"
 "Remember: 'take your feet off our necks' is a demand to stop blocking, not a plea for a favor — read the verb."))
add(mcq(1094, pool_of(1094), 4, "A", ["3.D", "6.B"], ["SOC", "ARC"], "comparison",
 [G_D, G_PR, G_PRAB], ["Sarah Grimké, Letters on the Equality of the Sexes, 1838"],
 "text", S_GRIMKE, NOTE_GRIMKE, "grimke-equality-38",
 "original; stimulus is a verbatim public-domain quotation from Sarah Grimké, Letters (1838)",
 "The letter best illustrates the connection between which two movements?",
 [("A", "Abolitionism and women's rights", None),
  ("B", "Temperance and nativism",
   "Temperance fought drink and nativism fought immigrants; neither appears in this letter."),
  ("C", "Public education and prison reform",
   "Mann and Dix led those reforms; Grimké writes about slavery and sex, not schools or prisons."),
  ("D", "The labor movement and the Whig Party",
   "Labor organizing and Whig politics are absent from a letter about equality.")],
 {"A": "The Grimké sisters came to women's rights through abolitionism: barred from speaking against slavery, they claimed equality for women too. One fight grew from the other.",
  "B": "Neither drink nor immigration appears in the letter. Temperance and nativism are different reforms with different enemies.",
  "C": "Schools and prisons belonged to Mann's and Dix's reforms. Grimké's letter is about slavery's lessons for women's equality.",
  "D": "The letter never mentions wages, unions, or the Whig Party. Its two movements are abolition and women's rights."},
 "1. Ask where Grimké started. She began as an abolitionist, speaking against slavery.\n"
 "2. Ask what stopped her. Ministers and mobs said women must not speak in public.\n"
 "3. See the link. Fighting slavery taught her to fight for women's equality too.\n"
 "Background: The Grimké sisters, daughters of a South Carolina slaveholder, became Quakers and abolitionists in the 1830s.\n"
 "Remember: movements often nest — when a reformer is blocked in one cause, watch for the second cause it creates."))
add(mcq(1095, pool_of(1095), 4, "D", ["2.B", "1.A"], ["SOC", "PCE"], "continuity-change",
 [G_D, G_PR], ["Sarah Grimké, Letters on the Equality of the Sexes, 1838"],
 "text", S_GRIMKE, NOTE_GRIMKE, "grimke-equality-38",
 "original; stimulus is a verbatim public-domain quotation from Sarah Grimké, Letters (1838)",
 "Why would Grimké's letter have struck readers in 1838 as especially powerful?",
 [("A", "She was a formerly enslaved person writing about slavery herself",
   "Grimké was white, the daughter of a slaveholder; she was never enslaved."),
  ("B", "She was a Catholic nun writing about the church's teachings",
   "Grimké was a Quaker convert, not a nun, and the letter is about equality, not the church."),
  ("C", "She was a Massachusetts legislator writing a new law",
   "Women could not serve in legislatures in 1838; Grimké wrote letters, not laws."),
  ("D", "She was raised in a slaveholding family and knew slavery firsthand", None)],
 {"A": "Sarah Grimké was born white into a wealthy Charleston slaveholding family. She witnessed slavery as an owner, not as an enslaved person.",
  "B": "The Grimkés converted to Quakerism, not Catholicism. The letter claims equality, not church reform.",
  "C": "No woman served in a state legislature in 1838. Grimké's power came from her pen and her witness, not from office.",
  "D": "Grimké grew up in a slaveholder's house in Charleston and saw slavery's cruelties daily. Her testimony carried the weight of an insider."},
 "1. Ask who writes. A daughter of a Charleston slaveholder, writing against slavery and for women.\n"
 "2. Ask what she saw. She grew up watching slavery's cruelties in her own home.\n"
 "3. Name the power. An insider who breaks with her own class is hard to dismiss.\n"
 "Background: Angelina Grimké, Sarah's younger sister, became the more famous speaker; Sarah became the more systematic writer.\n"
 "Remember: a witness from inside the system hits harder than one from outside — ask where the writer stood."))

# --- Set 8: mann-equalizer-48 -------------------------------------------------
NOTE_MANN = ("Verbatim public-domain quotation from Horace Mann, Twelfth Annual Report of the "
 "Secretary of the Massachusetts Board of Education (1848). Wording checked against the report "
 "text as reprinted in Life and Works of Horace Mann, vol. III (1868), p. 669, and the ETSU "
 "faculty transcription; ellipses mark omissions.")
add(mcq(1096, pool_of(1096), 3, "B", ["1.B", "3.A"], ["SOC", "PCE"], "causation",
 [G_A, G_5S, G_PR], ["Horace Mann, Twelfth Annual Report, 1848"],
 "text", S_MANN, NOTE_MANN, "mann-equalizer-48",
 "original; stimulus is a verbatim public-domain quotation from Mann, Twelfth Annual Report (1848)",
 "Mann calls education the \"balance-wheel of the social machinery\" mainly to argue that public schools can",
 [("A", "teach factory skills and nothing else",
   "Mann wants citizens, not just workers; his schools teach reading, morals, and civic duty."),
  ("B", "level class differences and keep a republic healthy", None),
  ("C", "replace private schools entirely",
   "Mann campaigned for free public schools; he never called for abolishing private ones."),
  ("D", "educate only the children of the wealthy",
   "Mann's schools are for all children; educating only the wealthy is the European system he rejects.")],
 {"A": "Mann's schools teach reading, writing, and citizenship, not factory skills alone. His goal is republican citizens, not just trained hands.",
  "B": "A balance-wheel steadies a machine. Mann says universal education steadies society by giving poor children the means to resist the rich.",
  "C": "Mann built the public system up; he never proposed closing private schools. The choice was public schools for all, not schools for none.",
  "D": "Educating only the wealthy is the European theory Mann attacks. His Massachusetts theory gives every child an equal chance."},
 "1. Picture the machine. A balance-wheel keeps a machine running true instead of shaking apart.\n"
 "2. Apply it to society. Without schools, wealth and poverty pull the republic apart.\n"
 "3. Name Mann's claim. Universal education steadies the republic by lifting the poor.\n"
 "Background: Mann served as secretary of the Massachusetts Board of Education in the 1840s and campaigned for free common schools.\n"
 "Remember: a metaphor is an argument — ask what the machine is and what steadies it."))
add(mcq(1097, pool_of(1097), 3, "C", ["1.A", "6.B"], ["SOC", "NAT"], "comparison",
 [G_A, G_PR], ["Horace Mann, Twelfth Annual Report, 1848"],
 "text", S_MANN, NOTE_MANN, "mann-equalizer-48",
 "original; stimulus is a verbatim public-domain quotation from Mann, Twelfth Annual Report (1848)",
 "Mann's report best reflects which of the following reform goals?",
 [("A", "Religious instruction in every public school",
   "Mann's schools taught morals, but his report argues for education as an equalizer, not for sectarian teaching."),
  ("B", "Schools run directly by the federal government",
   "Mann worked for Massachusetts; his schools were state and local, not federal."),
  ("C", "Free public schools open to all children", None),
  ("D", "Ending all private schools in Massachusetts",
   "Mann built public schools; ending private schools was never his goal.")],
 {"A": "Mann's report is about education lifting the poor, not about teaching one church's doctrine. Catholic families already feared Protestant teaching in the schools.",
  "B": "Mann was a Massachusetts state official. The common-school movement worked through states, not through Washington.",
  "C": "Mann's 'great equalizer' is universal education: free common schools where every child, rich or poor, gets an equal chance.",
  "D": "Mann never proposed closing private schools. His campaign added free public schools alongside them."},
 "1. Find the promise. Education prevents being poor by giving each person independence and means.\n"
 "2. Ask who gets it. Mann's equalizer works only if schooling is universal and complete.\n"
 "3. Name the goal. Free public schools, open to every child.\n"
 "Background: Mann lengthened the school year and founded the first school for teacher training.\n"
 "Remember: 'universal' is the key word — an equalizer that leaves children out equalizes nothing."))
add(mcq(1098, pool_of(1098), 4, "A", ["3.B", "4.A"], ["SOC", "ARC"], "continuity-change",
 [G_A, G_PR], ["Horace Mann, Twelfth Annual Report, 1848"],
 "text", S_MANN, NOTE_MANN, "mann-equalizer-48",
 "original; stimulus is a verbatim public-domain quotation from Mann, Twelfth Annual Report (1848)",
 "Which of the following criticisms of Mann's common schools is best supported by the books?",
 [("A", "Catholic families feared Protestant teaching in the schools", None),
  ("B", "Whigs opposed all public spending on schools",
   "Whigs favored an active government and public improvements, including schools."),
  ("C", "Mann wanted schools to teach only religion",
   "Mann's schools taught reading, writing, arithmetic, and morals — not religion alone."),
  ("D", "Southern planters funded the Massachusetts schools",
   "Massachusetts paid for its own schools; Southern planters had no part in funding them.")],
 {"A": "The books record that Catholic families worried public-school instruction would include Protestant indoctrination. The fear was real and widely shared.",
  "B": "Whigs backed an active government that built schools, canals, and banks. Opposing school spending was the Democrats' line, not the Whigs'.",
  "C": "Mann's common schools taught the three Rs, history, and morals. Religion alone was never the curriculum.",
  "D": "Massachusetts taxpayers funded the common schools. Southern planters neither paid for them nor supported them."},
 "1. Ask who objected. The books name Catholic families, not Whigs or planters.\n"
 "2. Ask what they feared. A public school teaching Protestant morals would indoctrinate their children.\n"
 "3. See the limit. Even a reform for all children met resistance from families it meant to include.\n"
 "Background: Critics also said moral education belonged to parents, not to the government.\n"
 "Remember: a reform's critics tell you its limits — ask who felt left out and why."))

# --- Set 9: colonization-liberia ----------------------------------------------
NOTE_COLON = ("Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.11, B. Debating the "
 "Future of Slavery in America: the American Colonization Society. Original synthesis, not a "
 "quotation.")
add(mcq(1099, pool_of(1099), 2, "D", ["1.A", "3.A"], ["MIG", "PCE"], "causation",
 [G_B, G_5S], [], "text", S_COLON, NOTE_COLON, "colonization-liberia",
 "original; stimulus paraphrased from Barron's Premium 2027, Chapter 6, Topic 4.11, B",
 "The American Colonization Society's goal was to",
 [("A", "free all enslaved people immediately",
   "Immediate freedom was Garrison's demand; colonization sent free people away instead."),
  ("B", "ban slavery in the western territories",
   "Banning slavery's spread was the free-soil goal, not the Colonization Society's."),
  ("C", "bring Africans to America as workers",
   "Colonization moved people the other way: from America to Africa."),
  ("D", "send free African Americans to Africa", None)],
 {"A": "The Society did not free slaves. It arranged passage to Africa for people already free, and for some freed on condition they leave.",
  "B": "The Society said nothing about the territories. Its plan was removal to Africa, not a ban on slavery's spread.",
  "C": "Colonization sent African Americans out of the United States to Liberia, not into America as workers.",
  "D": "Founded in 1817, the Society bought land in West Africa and founded Liberia, where it settled free African Americans."},
 "1. Read the name. Colonization means founding a colony, not freeing slaves.\n"
 "2. Read the destination. The colony was Liberia, in West Africa.\n"
 "3. Name the plan. Free Black Americans would leave the United States and settle there.\n"
 "Background: About 12,000 African Americans went to Liberia between 1820 and the Civil War.\n"
 "Remember: the name of a society is often its plan — colonization means a colony, somewhere else."))
add(mcq(1100, pool_of(1100), 3, "B", ["3.A", "1.B"], ["MIG", "SOC"], "causation",
 [G_B, G_PRAB], [], "text", S_COLON, NOTE_COLON, "colonization-liberia",
 "original; stimulus paraphrased from Barron's Premium 2027, Chapter 6, Topic 4.11, B",
 "Why did most African Americans show little interest in colonization?",
 [("A", "Liberia refused to admit any more settlers",
   "Liberia was founded to receive them; about 12,000 did go."),
  ("B", "They called the United States home and wanted rights here", None),
  ("C", "The Society never bought any land in Africa",
   "The Society bought land and founded Liberia; the colony was real."),
  ("D", "Garrison forced them to stay in America against their will",
   "Garrison argued against colonization, but he forced no one; Black Americans chose for themselves.")],
 {"A": "Liberia admitted the settlers the Society sent. About 12,000 went, which proves the door was open.",
  "B": "Most Black Americans were born in the United States and called it home. They wanted equal rights where they lived, not a new country.",
  "C": "The Society purchased land in West Africa and founded Liberia in the 1820s. The colony existed and received settlers.",
  "D": "Garrison denounced colonization as racist, but he had no power to force anyone to stay. Black Americans rejected the plan themselves."},
 "1. Count the takers. Only about 12,000 went to Liberia in forty years.\n"
 "2. Ask why so few. Free Black Americans called the United States their country.\n"
 "3. Name the answer. They wanted rights at home, not exile abroad.\n"
 "Background: Frederick Douglass called colonization a plan that accommodated slavery instead of ending it.\n"
 "Remember: a plan's failure is evidence — ask who refused it and what they wanted instead."))
add(mcq(1101, pool_of(1101), 4, "C", ["3.B", "6.B"], ["PCE", "SOC"], "comparison",
 [G_B, G_PRAB], [], "text", S_COLON, NOTE_COLON, "colonization-liberia",
 "original; stimulus paraphrased from Barron's Premium 2027, Chapter 6, Topic 4.11, B",
 "The colonization movement is best understood as a plan that",
 [("A", "all abolitionists supported together as one movement",
   "Garrison and Douglass denounced colonization; abolitionists split over it."),
  ("B", "had no support from any Southern whites at all",
   "Some Southern whites backed it to remove the free Black population."),
  ("C", "drew both antislavery sympathizers and white supremacists for different reasons", None),
  ("D", "was a program run by the federal government",
   "The Society was a private organization; Washington did not run it.")],
 {"A": "Garrison called colonization racist and immoral, and Douglass attacked it too. Abolitionists divided sharply over the plan.",
  "B": "Some Southern whites supported colonization because it would rid the South of free Black people. The plan had Southern backers.",
  "C": "Some founders sympathized with Black Americans and hoped Liberia offered escape from racism; others saw Black people as inferior and wanted them gone. One plan, two motives.",
  "D": "The American Colonization Society was a private society, not a government bureau. Its money and ships were privately raised."},
 "1. List the supporters. Quakers and sympathizers stood beside slaveholders who wanted free Black people gone.\n"
 "2. Ask why each joined. One side hoped for refuge, the other for removal.\n"
 "3. Name the pattern. A single plan can carry opposite motives.\n"
 "Background: About 7,000 of the settlers were enslaved people freed on condition that they leave the United States.\n"
 "Remember: when strange allies share a plan, ask each side what it wants — the plan may mean two things at once."))
add(mcq(1102, pool_of(1102), 4, "A", ["3.C", "1.B"], ["PCE", "SOC"], "comparison",
 [G_B, G_C, G_PRAB], [], "text", S_COLON, NOTE_COLON, "colonization-liberia",
 "original; stimulus paraphrased from Barron's Premium 2027, Chapter 6, Topic 4.11, B",
 "Garrison's break with colonization best illustrates which difference within antislavery thought?",
 [("A", "Equality in America versus removal to Africa", None),
  ("B", "Gradual change spread over several generations",
   "Gradual change is the opposite of immediatism; immediatists demanded freedom now."),
  ("C", "Immediate emancipation for all enslaved people",
   "Colonizationists favored slow emancipation and removal, not freedom now."),
  ("D", "Agreement that the Constitution protected slavery",
   "They split on the Constitution: Garrison condemned it, the Liberty Party called it antislavery.")],
 {"A": "Garrison demanded immediate freedom and equal rights in America. Colonizationists assumed Black and white people could not live as equals here, so the freed must leave.",
  "B": "Immediatism means freedom now, not over generations. Gradual change was the older position Garrison rejected.",
  "C": "Colonization went with gradual emancipation: free slowly, then send the freed away. Immediate emancipation was Garrison's position, not theirs.",
  "D": "The two sides disagreed sharply about the Constitution. Garrison said it protected slavery; the Liberty Party said it was antislavery."},
 "1. Name Garrison's demand. Freedom at once, no payment, and equal rights in America.\n"
 "2. Name the colonizationist assumption. Black and white people could not live as equals in the United States.\n"
 "3. See the split. One side trusts equality here; the other gives up on it.\n"
 "Background: The Liberty Party, formed in 1840, argued the Constitution was an antislavery document; Garrison said it protected slavery.\n"
 "Remember: antislavery was never one idea — ask each side where it thinks freed people belong."))

# --- Set 10: lowell-mills-view -------------------------------------------------
NOTE_VIEW = ("View of Lowell, Massachusetts, 1840-1860, Library of Congress (LCCN94515606), "
 "public domain. Image viewed before writing.")
def view_fig(num):
    f = dict(FIG_LOWELL_VIEW)
    f["id"] = f"fig-apush-mcq-{num}"
    return f
add(mcq(1103, pool_of(1103), 2, "B", ["1.A", "4.A"], ["WXT", "GEO"], "causation",
 [G_A, G_5S], [], "image", S_LOWELL_VIEW, NOTE_VIEW, "lowell-mills-view",
 "original; stimulus image from the shared pool, View of Lowell, 1840-1860, public domain",
 "The view of Lowell shows that the town was built around",
 [("A", "a busy seaport harbor with ships",
   "The water in the view is a river with mills, not a harbor with ships."),
  ("B", "large textile mills powered by the river", None),
  ("C", "gold mines in the hills behind the town",
   "No mines appear in the view, and Lowell grew on textiles, not gold."),
  ("D", "a grand state capitol building",
   "The large buildings are mills, and Lowell was never a state capital.")],
 {"A": "The river carries mill power, not ocean trade. Lowell's water is the Merrimack, and its buildings are factories.",
  "B": "A row of large brick mills lines the Merrimack River, with the town behind them. The mills are the town's center.",
  "C": "Lowell has no gold mines. Its wealth came from cotton cloth, made in mills powered by falling water.",
  "D": "Boston, not Lowell, held the Massachusetts capitol. The big buildings in the view are textile mills."},
 "1. Find the biggest buildings. A row of large brick mills runs along the river.\n"
 "2. Find the power. The mills stand on the Merrimack, whose falling water drove their looms.\n"
 "3. Name the town. Lowell was a factory town, built around its mills.\n"
 "Background: The first Lowell mill opened in 1823.\n"
 "Remember: in a town view, the biggest buildings tell you what the town does — find them first.",
 figures=[view_fig(1103)]))
add(mcq(1104, pool_of(1104), 3, "D", ["3.A", "1.B"], ["WXT", "SOC"], "continuity-change",
 [G_A, G_5S], [], "image", S_LOWELL_VIEW, NOTE_VIEW, "lowell-mills-view",
 "original; stimulus image from the shared pool, View of Lowell, 1840-1860, public domain",
 "The mills in the image best illustrate which change of the Market Revolution?",
 [("A", "Farming replaced factory work across New England",
   "The image shows factories rising, not farms replacing them."),
  ("B", "Trade with Europe came to a sudden end",
   "Lowell sold cloth in American markets and bought Southern cotton; trade continued."),
  ("C", "Slavery expanded across New England towns",
   "Slavery had been outlawed in New England; Lowell's workers were free wage laborers."),
  ("D", "Production moved from homes into factories using wage labor", None)],
 {"A": "The mills are the change, not farming. Workers left farms to tend power looms in factories.",
  "B": "Lowell's cloth competed in American markets, and its cotton came from the South. Trade did not end; it grew.",
  "C": "Massachusetts had ended slavery in the 1780s. Lowell's mill workers were young farm women earning wages.",
  "D": "Before the mills, cloth was made at home. The image shows production gathered into huge factories, run by wage workers."},
 "1. Compare the old way. Cloth was once woven at home, by hand, for family use.\n"
 "2. Look at the new way. The image shows rows of mills, each holding hundreds of looms.\n"
 "3. Name the workers. Young women earned cash wages tending the machines.\n"
 "Background: The Lowell system hired farm daughters, housed them in company boardinghouses, and paid them wages.\n"
 "Remember: a factory in a picture is a before-and-after — ask what the work looked like before the building.",
 figures=[view_fig(1104)]))
add(mcq(1105, pool_of(1105), 4, "C", ["2.A", "3.D"], ["WXT", "GEO"], "continuity-change",
 [G_A, G_5S], [], "image", S_LOWELL_VIEW, NOTE_VIEW, "lowell-mills-view",
 "original; stimulus image from the shared pool, View of Lowell, 1840-1860, public domain",
 "The view shows mills, churches, and houses standing together in one planned town. That layout best supports which of the following claims about Lowell's founders?",
 [("A", "They built the mills far from the workers' homes",
   "Houses stand beside the mills in the view, not far away."),
  ("B", "They let the town grow up without any planning",
   "The mills, housing, and churches stand in one orderly plan, not a random sprawl."),
  ("C", "They planned Lowell as one factory community", None),
  ("D", "They built Lowell a full century before the mills",
   "The town grew with the mills after 1823; it did not predate them by a century.")],
 {"A": "The view shows houses and churches close behind the mills. Workers lived beside their work, not far from it.",
  "B": "The neat rows of mills, the bridge, and the town behind them show a company-planned town, not an accident.",
  "C": "Lowell's mill companies planned the town as a whole: mills on the river, boardinghouses nearby, and churches for the workers. The view shows that plan.",
  "D": "Lowell was founded as a mill town in the 1820s. The first mill opened in 1823, so no century gap exists."},
 "1. Read the layout. Mills line the river, houses and church steeples rise just behind them.\n"
 "2. Ask who arranged it. The mill companies planned the town as a whole, not lot by lot.\n"
 "3. Name the idea. Lowell was a factory community, where work, home, and church stood together.\n"
 "Background: The Merrimack Manufacturing Company was incorporated in 1822, and its first mill opened in 1823.\n"
 "Remember: a town's layout is a plan you can read — ask who drew it and what life it was meant to shape.",
 figures=[view_fig(1105)]))

# --- SAQ ----------------------------------------------------------------------
def saq(num, slot, pool, skills, themes, reasoning, books, prim, stim_kind, stim_text,
        stim_note, source, parts, figures=None):
    q = {"id": f"apush-saq-{num:04d}", "type": "saq", "unit": 4, "topics": ["4.11"],
         "lesson": "apush-u4-l5", "status": "draft", "pool": pool, "difficulty": 3,
         "skills": skills, "themes": themes, "reasoning": reasoning,
         "grounding": {"books": books, "primary_sources": prim},
         "saq_slot": slot, "totalPoints": 3,
         "stimulus": {"kind": stim_kind, "text": stim_text, "source_note": stim_note},
         "stimulus_set": None, "source": source, "parts": parts}
    if figures:
        if figures: q["figures"] = figures
    return q

def part(letter, prompt, model, criterion, not_earned):
    return {"part": letter, "points": 1, "prompt": prompt, "modelAnswer": model,
            "scoring": [{"points": 1, "criterion": criterion, "notEarned": not_earned}]}

add(saq(124, 1, "practice", ["1.B", "3.A"], ["SOC", "ARC"], "causation", [G_A, G_5S], [],
 "text",
 "In the first half of the nineteenth century, reform movements grew in importance. "
 "The largest was the temperance movement, which sought to limit or ban alcohol. The American "
 "Temperance Society, founded in 1826, claimed 1.5 million members by 1835, and drinking per "
 "person fell by about half between 1830 and 1840. Reformers also built new institutions, "
 "including asylums for people with mental illness and free public schools. The reform impulse "
 "came partly from the Second Great Awakening, whose perfectionism taught that people could "
 "improve themselves and then improve society.",
 "Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.11, A. Reform Movements in the "
 "Antebellum Period. Original synthesis, not a quotation.",
 "original; stimulus as described in the stimulus source note",
 [part("a", "Briefly identify ONE reform movement described in the passage.",
   "The passage describes the temperance movement, which sought to limit or ban alcohol. The American Temperance Society, founded in 1826, led that movement.",
   "Earns the point for naming one movement from the passage, such as temperance, the asylum movement, or public-school reform.",
   "Naming a reform movement not described in the passage does not earn the point."),
  part("b", "Briefly explain ONE reason the temperance movement attracted a large following.",
   "Temperance attracted women because heavy drinking cost families dearly: men spent their pay in taverns and came home drunk, sometimes abusing their wives and children. The movement promised to protect the home from that harm.",
   "Earns the point for explaining one reason for the following, such as the harm drinking did to women and families, the peak in alcohol use around 1830, or the moral energy of the Second Great Awakening.",
   "Restating that temperance was popular without giving a reason does not earn the point."),
  part("c", "Briefly explain ONE limitation of the passage as evidence about reform in the antebellum period.",
   "The passage describes Northern, mostly Protestant reform movements such as temperance, asylums, and public schools. It says nothing about Southern resistance to reform, or about Black reformers such as Frederick Douglass, who fought slavery rather than drink.",
   "Earns the point for explaining one limit, such as the focus on Northern Protestant reformers, the absence of Southern resistance, or the absence of Black reformers and the abolition movement.",
   "Saying the passage is incomplete without naming what it leaves out does not earn the point.")]))

add(saq(125, 2, "practice", ["1.B", "2.B"], ["SOC", "PCE"], "causation", [G_D, G_PR],
 ["Sarah Grimké, Letters on the Equality of the Sexes, 1838"], "text", S_GRIMKE,
 NOTE_GRIMKE,
 "original; stimulus is a verbatim public-domain quotation from Sarah Grimké, Letters (1838)",
 [part("a", "Briefly identify ONE claim Grimké makes about women's equality.",
   "Grimké claims that women are equal to men and asks only that men stop holding them down. She says men should take their feet from off women's necks and let women stand upright.",
   "Earns the point for naming one claim from the letter, such as women's equality, the refusal of favors, or men standing in the way of women.",
   "Naming a claim Grimké does not make, such as a demand for the vote, does not earn the point."),
  part("b", "Briefly explain ONE way Grimké's abolitionist background shaped her argument for women's equality.",
   "Grimké came to women's rights through abolitionism: she and her sister spoke against slavery and were condemned for speaking in public. That experience taught her that the fight against slavery and the fight for women's equality were the same fight.",
   "Earns the point for explaining one link, such as the sisters being silenced as abolitionist speakers, their firsthand knowledge of slavery, or their Quaker belief in equality.",
   "Restating that Grimké was an abolitionist without linking it to her argument does not earn the point."),
  part("c", "Briefly explain ONE limitation of the letter as evidence about women's views in the 1830s.",
   "Grimké writes as a committed reformer to a fellow abolitionist, so her letter shows what reformers believed, not what most American women thought. Most women in the 1830s did not speak in public or demand equality.",
   "Earns the point for explaining one limit, such as the reformer audience, the focus on one educated white woman's views, or the absence of most women's voices.",
   "Saying the letter is one person's view without explaining why that limits it does not earn the point.")]))

FIG_ROLL_SAQ = dict(FIG_ROLL)
FIG_ROLL_SAQ["id"] = "fig-apush-saq-0126"
add(saq(126, 3, "test", ["3.A", "4.A"], ["SOC", "PCE"], "continuity-change", [G_D, G_PR],
 ["Declaration of Sentiments, Seneca Falls, 1848"], "image",
 "This \"Roll of Honor\" lists the signatures to the \"Declaration of Sentiments\" set forth by "
 "the first Woman's Rights Convention, held at Seneca Falls, New York, July 19–20, 1848. The "
 "visible list is headed \"LADIES\" and begins with Lucretia Mott, Harriet Cady Eaton, Margaret "
 "Pryor, and Elizabeth Cady Stanton.",
 "Roll of Honor, 1848, Library of Congress, public domain. Image viewed before writing.",
 "original; stimulus image from the shared pool, Roll of Honor, 1848, public domain",
 [part("a", "Briefly identify ONE feature shown in the image.",
   "The image shows a printed list of signatures headed \"LADIES,\" beginning with Lucretia Mott and Elizabeth Cady Stanton. It records the names of the women who signed the Declaration of Sentiments at Seneca Falls.",
   "Earns the point for naming one visible feature, such as the \"LADIES\" heading, the names of Mott or Stanton, or the convention's title and dates.",
   "Naming a feature that does not appear in the image does not earn the point."),
  part("b", "Briefly explain what the image shows about how the women's rights movement began.",
   "The image shows that the movement began with women putting their names publicly to a written demand for equal rights. Signing a roll of honor meant owning the demand in public, not whispering it in private.",
   "Earns the point for explaining one thing the image shows, such as the public signing, the leading role of abolitionist women, or the movement's roots in upstate New York reform networks.",
   "Describing the image without explaining what it shows about the movement does not earn the point."),
  part("c", "Briefly explain ONE limitation of the image as evidence about the women's rights movement.",
   "The image lists names but not arguments, so it cannot show what the signers believed beyond signing. It also shows only the people who attended one convention in upstate New York, not women elsewhere.",
   "Earns the point for explaining one limit, such as the absence of arguments, the small and local group of signers, or the absence of enslaved women and most working women.",
   "Saying the image is incomplete without naming what it leaves out does not earn the point.")],
 figures=[FIG_ROLL_SAQ]))

# --- DBQ / LEQ -----------------------------------------------------------------
def rubric_dbq(prompt_topic):
    return [
     {"points": 1, "skill": "6.A",
      "criterion": f"Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which {prompt_topic}, with a clear line of reasoning.",
      "notEarned": "Restating the prompt with no claim about the extent of change does not earn the point."},
     {"points": 1, "skill": "4.B",
      "criterion": "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as the Second Great Awakening, the market revolution, or the expansion of white male democracy.",
      "notEarned": "A sentence of background with no link to the argument does not earn the point."},
     {"points": 1, "skill": "6.B",
      "criterion": "Evidence from documents (first point): earns the point for describing the content of at least three documents relevant to the argument.",
      "notEarned": "Quoting documents without describing what they show does not earn the point."},
     {"points": 1, "skill": "6.B",
      "criterion": "Evidence from documents (second point): earns the point for using the content of at least six documents to support the argument.",
      "notEarned": "Using fewer than six documents, or using six without tying them to the argument, does not earn the point."},
     {"points": 1, "skill": "6.B",
      "criterion": "Evidence beyond the documents: earns the point for describing a specific relevant example not in the documents, such as the Female Moral Reform Society, the Liberty Party, the gag rule, or the Lovejoy murder.",
      "notEarned": "A vague reference to outside knowledge with no specific example does not earn the point."},
     {"points": 1, "skill": "3.B",
      "criterion": "Sourcing: earns the point for explaining how the audience, purpose, historical situation, or point of view of at least two documents shapes the argument.",
      "notEarned": "Naming a document's author without explaining how it shapes the argument does not earn the point."},
     {"points": 1, "skill": "6.D",
      "criterion": "Complexity: earns the point for a complex argument, such as qualifying the thesis by showing where reform changed society and where its reach stopped, or who it included and left out.",
      "notEarned": "A second example with no qualification or weighing does not earn the point."}]

def dbq(num, books, prim, prompt, docs, outline):
    return {"id": f"apush-dbq-{num:04d}", "type": "dbq", "unit": 4, "topics": ["4.11"],
     "lesson": "apush-u4-l5", "status": "draft", "pool": "practice", "difficulty": 4,
     "skills": ["6.A", "6.B"], "themes": ["SOC", "ARC"], "reasoning": "continuity-change",
     "grounding": {"books": books, "primary_sources": prim},
     "stimulus": {"kind": "mixed", "source_note": f"Seven documents, {min(d['date'] for d in docs)}-{max(d['date'] for d in docs)}. See documents."},
     "stimulus_set": None,
     "source": "original; documents are public-domain primary sources or paraphrases of them (see each document's sourcing note)",
     "prompt": prompt, "documents": docs, "rubric": rubric_dbq(
        "reform movements changed American society" if num == 31 else
        "the abolition movement transformed the debate over slavery"),
     "modelOutline": outline, "totalPoints": 7}

def doc(n, kind, date, title, source, sourcing, text):
    return {"n": n, "kind": kind, "date": date, "title": title, "source": source,
            "sourcing": sourcing, "text": text}

add(dbq(31, [G_A, G_B, G_D, G_5S],
 ["Lyman Beecher, Six Sermons on Intemperance, 1827",
  "William Lloyd Garrison, \"To the Public,\" The Liberator, 1831",
  "Dorothea Dix, Memorial to the Legislature of Massachusetts, 1843",
  "Frederick Douglass, Narrative of the Life of Frederick Douglass, 1845",
  "Declaration of Sentiments, Seneca Falls, 1848"],
 "Evaluate the extent to which reform movements changed American society in the period 1820–1860.",
 [doc(1, "text", "1827", "Beecher preaches temperance",
   "Paraphrase of Lyman Beecher, Six Sermons on the Nature, Occasions, Signs, Evils, and Remedy of Intemperance (1827). Public domain.",
   "A leading Congregational minister preaches against drink as a national sin.",
   "Beecher called intemperance the sin of the land, destroying health, families, and souls. He urged Americans to abstain from distilled spirits entirely, arguing that no one could drink moderately once the habit had taken hold."),
  doc(2, "text", "1831", "Garrison's vow",
   "William Lloyd Garrison, \"To the Public,\" The Liberator, January 1, 1831. Public domain.",
   "An abolitionist editor announces his paper's uncompromising program.",
   "\"On this subject, I do not wish to think, or speak, or write, with moderation. . . . I am in earnest—I will not equivocate—I will not excuse—I will not retreat a single inch—AND I WILL BE HEARD.\""),
  doc(3, "text", "1842", "A mill girl defends her labor",
   "\"Dignity of Labor,\" Lowell Offering, 1842. Public domain.",
   "A factory worker answers the charge that wage labor disgraces a woman.",
   "\"From whence originated the idea, that it was derogatory to a lady's dignity, or a blot upon the female character, to labor? . . . To be able to earn one's own living by laboring with the hands, should be reckoned among female accomplishments.\""),
  doc(4, "text", "1843", "Dix's memorial",
   "Dorothea Dix, Memorial to the Legislature of Massachusetts, 1843. Public domain.",
   "A reformer reports what she saw in the state's jails and almshouses.",
   "\"I proceed, Gentlemen, briefly to call your attention to the present state of Insane Persons confined within this Commonwealth, in cages, closets, cellars, stalls, pens! Chained, naked, beaten with rods, and lashed into obedience!\""),
  doc(5, "text", "1845", "Douglass on reading",
   "Frederick Douglass, Narrative of the Life of Frederick Douglass, 1845. Public domain.",
   "A formerly enslaved man explains what literacy did to him.",
   "\"The more I read, the more I was led to abhor and detest my enslavers. I could regard them in no other light than a band of successful robbers, who had left their homes, and gone to Africa, and stolen us from our homes, and in a strange land reduced us to slavery.\""),
  doc(6, "text", "1848", "Seneca Falls declares equality",
   "Declaration of Sentiments, Seneca Falls, New York, 1848. Public domain.",
   "A women's rights convention rewrites the Declaration of Independence for women.",
   "\"We hold these truths to be self-evident: that all men and women are created equal; that they are endowed by their Creator with certain inalienable rights; that among these are life, liberty, and the pursuit of happiness. . . . He has never permitted her to exercise her inalienable right to the elective franchise.\""),
  doc(7, "table", "1860", "Temperance in numbers",
   "Figures from W. J. Rorabaugh's research on American alcohol consumption and the American Temperance Society, as reported by the National Archives.",
   "A later table shows what the temperance campaigns achieved.",
   "| Year | Gallons of absolute alcohol per person aged 15 and older |\n| --- | --- |\n| 1830 | 7.1 |\n| 1840–1860 | about 3.5 |\n\nThe American Temperance Society, founded in 1826, claimed 1.5 million members by 1835.")],
 "Thesis: Reform movements changed American society to a considerable extent between 1820 and 1860, remaking how Americans drank, learned, and treated the vulnerable, yet their deepest change was the public voice they gave to women and Black Americans, while slavery itself survived them.\n"
 "Context: The Second Great Awakening taught that people could perfect themselves and society, and the market revolution was remaking work, towns, and daily life at the same time.\n"
 "Evidence for change: Temperance cut drinking by about half; Dix's memorial won asylums; Mann's common schools spread; mill women defended their labor in print; Seneca Falls claimed equality for women.\n"
 "Evidence for limits: Garrison's paper reached a minority, most white Northerners were not abolitionists, and slavery grew richer on cotton even as reformers attacked it.\n"
 "Complexity: Reform changed society most where it gave excluded people a voice of their own, and least where it faced an institution, slavery, that the economy rewarded."))

add(dbq(32, [G_B, G_C, G_D, G_PRAB],
 ["David Walker, Appeal to the Coloured Citizens of the World, 1829",
  "William Lloyd Garrison, \"To the Public,\" The Liberator, 1831",
  "Sarah Grimké, Letters on the Equality of the Sexes, 1838"],
 "Evaluate the extent to which the abolition movement transformed the debate over slavery in the United States in the period 1817–1860.",
 [doc(1, "text", "1817", "A society for colonization",
   "Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.11, B. Debating the Future of Slavery in America: the American Colonization Society.",
   "A new society proposes sending free Black Americans to Africa.",
   "In 1817, the American Colonization Society was founded to transport free African Americans to Africa. Its founders disagreed about why: some hoped to free Black people from American racism, while others wanted to rid the country of free Black people altogether."),
  doc(2, "text", "1829", "Walker's Appeal",
   "Paraphrase of David Walker, Appeal to the Coloured Citizens of the World (Boston, 1829). Public domain.",
   "A free Black Bostonian calls on Black Americans to resist slavery.",
   "Walker, a free Black man in Boston, urged enslaved people to resist their enslavement and free Black people to fight for abolition. His pamphlet reached the South and alarmed slaveholders, who saw it as a call to rebellion."),
  doc(3, "text", "1831", "Garrison's vow",
   "William Lloyd Garrison, \"To the Public,\" The Liberator, January 1, 1831. Public domain.",
   "An abolitionist editor promises uncompromising language.",
   "\"I will be as harsh as truth, and as uncompromising as justice. On this subject, I do not wish to think, or speak, or write, with moderation.\""),
  doc(4, "text", "1836", "The gag rule",
   "Paraphrase of the House of Representatives' gag rule (1836–1844), as described in Princeton Review AP U.S. History, Chapter 8.",
   "Congress votes to stop hearing antislavery petitions.",
   "In 1836, the House of Representatives adopted a rule that automatically tabled every antislavery petition without discussion. The rule, which lasted until 1844, kept Congress from debating slavery or passing any new antislavery legislation."),
  doc(5, "text", "1837", "The Lovejoy murder",
   "Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.11, C. Growing Tensions over Slavery: the Lovejoy incident.",
   "A mob kills an abolitionist editor in Illinois.",
   "In 1837, a proslavery mob in Alton, Illinois, killed the abolitionist newspaper publisher Elijah Lovejoy. Mobs had destroyed his printing press three times before they killed him."),
  doc(6, "text", "1838", "Grimké on equality",
   "Sarah Grimké, Letters on the Equality of the Sexes, 1838. Public domain.",
   "An abolitionist argues that women's equality follows from antislavery.",
   "\"But I ask no favors for my sex. I surrender not our claim to equality. All I ask of our brethren is, that they will take their feet from off our necks, and permit us to stand upright on that ground which God designed us to occupy.\""),
  doc(7, "text", "1840", "The Liberty Party",
   "Paraphrase of Barron's Premium 2027, Chapter 6, Topic 4.11, C. Growing Tensions over Slavery: abolitionism and electoral politics.",
   "Abolitionists form a political party.",
   "In 1840, a group of abolitionists formed the Liberty Party, which held that the Constitution was essentially an antislavery document. The party hoped to influence public opinion through elections, while Garrison rejected electoral politics altogether.")],
 "Thesis: The abolition movement transformed the debate over slavery to a great extent between 1817 and 1860, turning a quiet question of gradual emancipation into a loud moral and political fight, yet it did not end slavery, and its opponents answered with censorship and violence.\n"
 "Context: The Second Great Awakening gave reformers a perfectionist faith, while the cotton boom made slavery richer and more entrenched in the South.\n"
 "Evidence for transformation: Walker's Appeal and Garrison's Liberator made immediatism public; the Liberty Party carried abolition into elections; Grimké carried it into women's rights.\n"
 "Evidence for limits: Congress gagged the debate from 1836 to 1844, Southern states banned abolitionist papers, and a mob killed Lovejoy in 1837.\n"
 "Complexity: Abolitionism transformed the debate by forcing the nation to argue about slavery in moral terms, even as its enemies proved the debate itself had become dangerous."))

add({"id": "apush-leq-0043", "type": "leq", "unit": 4, "topics": ["4.11"],
 "lesson": "apush-u4-l5", "status": "draft", "pool": "practice", "difficulty": 4,
 "skills": ["6.A", "6.B"], "themes": ["SOC", "PCE"], "reasoning": "causation",
 "grounding": {"books": [G_A, G_B, G_D, G_5S, G_PR],
  "primary_sources": ["William Lloyd Garrison, \"To the Public,\" The Liberator, 1831",
   "Declaration of Sentiments, Seneca Falls, 1848",
   "Frederick Douglass, Narrative of the Life of Frederick Douglass, 1845"]},
 "stimulus": {"kind": "none", "source_note": "No stimulus; LEQ prompt only."},
 "stimulus_set": None, "source": "original; prompt written for this question",
 "prompt": "Evaluate the extent to which reform movements in the period 1800–1848 challenged existing social hierarchies.",
 "rubric": [
  {"points": 1, "skill": "6.A",
   "criterion": "Thesis: earns the point for a historically defensible claim that answers the prompt, stating the extent to which reform movements challenged existing social hierarchies, with a clear line of reasoning.",
   "notEarned": "Restating the prompt with no claim about the extent of the challenge does not earn the point."},
  {"points": 1, "skill": "4.B",
   "criterion": "Contextualization: earns the point for describing a broader historical context relevant to the prompt, such as the Second Great Awakening, the market revolution, or the expansion of white male democracy.",
   "notEarned": "A sentence of background with no link to the argument, or background from a later century, does not earn the point."},
  {"points": 1, "skill": "6.B",
   "criterion": "Evidence (first point): earns the point for describing specific and relevant examples of reform movements challenging hierarchies, such as Garrison's immediatism, Douglass's Narrative, or the Seneca Falls Declaration of Sentiments.",
   "notEarned": "General statements about challenge with no specific example do not earn the point."},
  {"points": 1, "skill": "6.B",
   "criterion": "Evidence (second point): earns the point for describing specific and relevant examples of the limits of that challenge, such as the gag rule, the Lovejoy murder, or the small share of Americans who backed abolition.",
   "notEarned": "Repeating an example of challenge, or naming a limit with no specific detail, does not earn the point."},
  {"points": 1, "skill": "6.B",
   "criterion": "Analysis and reasoning (causation): earns the point for explaining how reform ideas caused challenges to hierarchy, linking examples to the thesis rather than listing them.",
   "notEarned": "Listing examples of challenge with no explanation of how reform caused them does not earn the point."},
  {"points": 1, "skill": "6.B",
   "criterion": "Analysis and reasoning (complexity): earns the point for a complex argument, such as qualifying the thesis by showing which hierarchies reform challenged and which it left standing, or who it freed and who it passed by.",
   "notEarned": "A second example with no qualification or weighing does not earn the point."}],
 "modelOutline": "Thesis: Reform movements challenged existing social hierarchies to a considerable extent between 1800 and 1848, giving women, free Black Americans, and the poor a public voice against the hierarchies of sex, race, and class, yet the hierarchies themselves, above all slavery, survived the challenge.\n"
 "Context: The Second Great Awakening taught that people could perfect themselves and society, the market revolution was remaking work and wealth, and white men were voting in numbers the founders never imagined.\n"
 "Evidence for challenge: Garrison demanded immediate emancipation and equal rights; Douglass testified from inside slavery; the Grimké sisters claimed equality for women; Seneca Falls declared all men and women created equal.\n"
 "Evidence for limits: Congress gagged antislavery petitions from 1836 to 1844, a mob killed Lovejoy in 1837, and abolitionists remained a minority among Northern whites.\n"
 "Complexity: Reform challenged hierarchy by changing who could speak: the deepest challenge was not a law but a new voice, and the hierarchies that survived did so by silencing those voices.",
 "totalPoints": 6})

# --- emit + self-checks (NOT the validator) ------------------------------------
BANNED = [r"\btrap\b", r"trick question", r"\bgotcha\b", r"fall for", r"designed to catch",
          r"don't be fooled", r"watch out for"]
problems = []
def chk(cond, msg):
    if not cond:
        problems.append(msg)

for q in QUESTIONS:
    path = os.path.join(QDIR, q["id"] + ".json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(q, f, indent=1, ensure_ascii=False)
        f.write("\n")

mcqs = [q for q in QUESTIONS if q["type"] == "mcq"]
from collections import Counter
print(f"wrote {len(QUESTIONS)} files: {len(mcqs)} MCQ, "
      f"{sum(1 for q in QUESTIONS if q['type']=='saq')} SAQ, "
      f"{sum(1 for q in QUESTIONS if q['type']=='dbq')} DBQ, "
      f"{sum(1 for q in QUESTIONS if q['type']=='leq')} LEQ")
print("difficulty:", dict(Counter(q["difficulty"] for q in mcqs)))
print("keys:", dict(Counter(q["answerKey"] for q in mcqs)))
print("test MCQ:", sorted(n for n in TEST_MCQ))
print("pools:", dict(Counter(q["pool"] for q in QUESTIONS)))

for q in mcqs:
    g = q["rationales"]["general"]
    gw = len(g.split())
    chk(60 <= gw <= 120, f"{q['id']}: general {gw}w")
    chk("Remember:" in g, f"{q['id']}: no Remember line")
    for i, blk in enumerate(re.split(r"\n\s*\n|\n", g)):
        chk(len(blk.split()) <= 90, f"{q['id']}: general block {i} {len(blk.split())}w")
    qw = len(q["stem"].split()) + sum(len(o["text"].split()) for o in q["options"]) \
        + len((q["stimulus"].get("text") or "").split())
    chk(gw < qw, f"{q['id']}: general {gw}w NOT shorter than question {qw}w")
    opts = {o["key"]: o for o in q["options"]}
    key_len = len(opts[q["answerKey"]]["text"].split())
    max_dist = max(len(opts[k]["text"].split()) for k in "ABCD" if k != q["answerKey"])
    chk(not (key_len > max_dist + 1), f"{q['id']}: key longest by {key_len - max_dist}w")
    chk("misconception" not in opts[q["answerKey"]], f"{q['id']}: key has misconception")
    for k in "ABCD":
        if k != q["answerKey"]:
            chk(len(opts[k].get("misconception", "")) >= 10, f"{q['id']}: distractor {k} misconception short")
        r = q["rationales"][k]
        chk(len(r) >= 25, f"{q['id']}: rationale {k} short")
        chk(len([l for l in r.split("\n") if l.strip()]) <= 2, f"{q['id']}: rationale {k} >2 lines")
    for txt, where in [(q["stem"], "stem"), (g, "general")] + \
            [(o["text"], f"opt {o['key']}") for o in q["options"]] + \
            [(q["rationales"][k], f"rat {k}") for k in "ABCD"] + \
            [(o.get("misconception", ""), f"misc {o['key']}") for o in q["options"]]:
        for pat in BANNED:
            chk(not re.search(pat, txt, re.I), f"{q['id']} {where}: banned {pat!r}")
    for fig in q.get("figures", []):
        chk(os.path.isfile(os.path.join(POOL, fig["file"])), f"{q['id']}: figure missing {fig['file']}")
        chk(len(fig["alt"]) >= 20, f"{q['id']}: alt short")
        chk(len(fig["caption"].split()) <= 35, f"{q['id']}: caption >35w")

sets = Counter(q["stimulus_set"] for q in mcqs)
for s, n in sets.items():
    chk(2 <= n <= 5, f"set {s}: {n} questions")
print("sets:", dict(sets))

for q in QUESTIONS:
    if q["type"] == "saq":
        chk(q["totalPoints"] == 3 and len(q["parts"]) == 3, f"{q['id']}: SAQ shape")
        for p in q["parts"]:
            ns = len([x for x in re.split(r"[.!?]\s+", p["modelAnswer"].strip()) if x.strip()])
            chk(2 <= ns <= 4, f"{q['id']} part {p['part']}: modelAnswer {ns} sentences")
            chk(len(p["modelAnswer"].split()) <= 90, f"{q['id']} part {p['part']}: modelAnswer >90w")
    if q["type"] in ("dbq", "leq"):
        want = 7 if q["type"] == "dbq" else 6
        chk(sum(r["points"] for r in q["rubric"]) == want, f"{q['id']}: rubric sums wrong")
        chk(len(q["modelOutline"]) >= 30, f"{q['id']}: modelOutline short")
        for i, blk in enumerate(re.split(r"\n\s*\n|\n", q["modelOutline"])):
            chk(len(blk.split()) <= 90, f"{q['id']}: outline block {i} {len(blk.split())}w")
    if q["type"] == "dbq":
        chk(len(q["documents"]) == 7, f"{q['id']}: not 7 docs")
        chk(q["totalPoints"] == 7, f"{q['id']}: totalPoints != 7")
        for d in q["documents"]:
            chk(len(d.get("sourcing", "")) >= 10, f"{q['id']} doc {d['n']}: sourcing short")
stems = Counter((q.get("stem") or q.get("prompt", "")).strip().lower() for q in QUESTIONS if (q.get("stem") or q.get("prompt", "")).strip())
for s, n in stems.items():
    chk(n == 1, f"duplicate stem: {s[:60]!r}")

if problems:
    print(f"\n{len(problems)} SELF-CHECK PROBLEMS:")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("self-checks: all pass")
