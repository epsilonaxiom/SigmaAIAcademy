from eth_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, main, BASE
META = dict(
 slug="eth_u4", course=COURSE, unit_no=4, unit=UNITS[3],
 units=UNITS,
 title="Is Your Data Really Anonymous? Privacy and k-Anonymity | AI Ethics and Safety Unit 4",
 summary="Removing names doesn't make data anonymous. In this unit you take a medical dataset with no names in it and find a patient's illness in one line of Python, by joining it to a public list. You learn the difference between direct identifiers and quasi-identifiers, measure how many people are unique, and fix it with generalisation and k-anonymity. You scrub names, dates, phone numbers and emails out of free text with regular expressions, see how a model can remember the people it was trained on, and publish counts safely with differential privacy. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a complete privacy pipeline that generalises, checks k, tests a linking attack and publishes noisy counts. Every program shown was run, and the output on screen is real.",
 prev="AI Ethics and Safety in Practice, Unit 3: Fairness: Testing a Model on Different Groups", next="AI Ethics and Safety in Practice, Unit 5: Explainability: Why Did the Model Decide That?",
 tags="data privacy, anonymisation, k-anonymity, differential privacy, re-identification, personal data, GDPR, redact PII Python, membership inference, AI ethics, responsible AI, Sigma AI Academy",
 thumb=("AI ETHICS  ·  UNIT 4", 'NOT', 'ANONYMOUS', 'privacy and personal data'),
 hashtags="#AI #DataPrivacy #AIEthics",
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); k.setdefault("stack", True); _code(*a, **k)
PEOPLE = ["import numpy as np, pandas as pd",
 "rng = np.random.default_rng(4)",
 "n = 1000",
 "df = pd.DataFrame({",
 "  'postcode': rng.choice([f'AB{i}' for i in",
 "                         range(1, 21)], n),",
 "  'born': rng.integers(1950, 2006, n),",
 "  'sex': rng.choice(['F', 'M'], n),",
 "  'illness': rng.choice(['asthma', 'flu',",
 "             'diabetes', 'none'], n)})"]
HOOK = ["# a public list: name, postcode, born, sex",
 "voters = pd.DataFrame({'name': ['Ana Diaz'],",
 "    'postcode': [df.postcode[7]],",
 "    'born': [df.born[7]], 'sex': [df.sex[7]]})",
 "match = voters.merge(df, on=['postcode',",
 "                     'born', 'sex'])",
 "print(match.to_string(index=False))"]
UNIQ = ["key = ['postcode', 'born', 'sex']",
 "size = df.groupby(key).postcode.transform(",
 "    'size')",
 'print("unique people:", (size == 1).mean())',
 'print("smallest group (k):", size.min())']
GEN = ["g = df.copy()",
 "g['born'] = g.born // 10 * 10   # decade",
 "area = g.postcode.str[2:].astype(int)",
 "g['postcode'] = 'R' + (area // 6).astype(str)",
 "size = g.groupby(key).postcode.transform(",
 "    'size')",
 'print("unique people:", (size == 1).mean())',
 'print("smallest group (k):", size.min())',
 "print(g.head(3).to_string(index=False))"]
REDACT = ["import re, textwrap",
 'note = ("Ana Diaz (born 03/02/1987) called "',
 '  "from 07700 900456 about her asthma. "',
 '  "Email: ana.diaz@example.com")',
 "rules = [(r'\\S+@\\S+\\.\\w+', 'EMAIL'),",
 "         (r'\\d{2}/\\d{2}/\\d{4}', 'DATE'),",
 "         (r'\\d[\\d ]{8,}\\d', 'PHONE'),",
 "         (r'Ana Diaz', 'PATIENT')]",
 "for pat, tag in rules:",
 "    note = re.sub(pat, tag, note)",
 "print(textwrap.fill(note, 40))"]
MEM = ["from sklearn.tree import (",
 "    DecisionTreeClassifier)",
 "X = rng.normal(0, 1, (400, 5))",
 "y = rng.integers(0, 2, 400)",
 "inside, outside = X[:200], X[200:]",
 "m = DecisionTreeClassifier(random_state=0)",
 "m.fit(inside, y[:200])",
 "for name, part, lab in [",
 "        ('in training', inside, y[:200]),",
 "        ('never seen ', outside, y[200:])]:",
 "    acc = (m.predict(part) == lab).mean()",
 '    print(f"{name}: right {acc:.0%}")']
DP = ["def noisy_count(true, eps):",
 "    noise = rng.laplace(0, 1 / eps)",
 "    return round(true + noise)",
 "true = (df.illness == 'diabetes').sum()",
 'print("true count:", true)',
 "for eps in [0.5, 0.1]:",
 "    print(f\"eps {eps}:\", [noisy_count(",
 "        true, eps) for _ in range(5)])"]
PREP = ["def generalise(df):",
 "    g = df.copy()",
 "    g['born'] = g.born // 10 * 10",
 "    area = g.postcode.str[2:].astype(int)",
 "    g['postcode'] = ('R' +",
 "        (area // 6).astype(str))",
 "    return g",
 "def k_check(g, k_min=5):",
 "    k = g.groupby(key).size().min()",
 '    print("k =", k, "OK" if k >= k_min',
 '          else "TOO SMALL")']
ATTACK = ["safe = generalise(df)",
 "k_check(safe)",
 "v = generalise(voters)",
 "match = v.merge(safe, on=key)",
 'print("matches for Ana:", len(match))',
 "print(match.illness.value_counts()",
 "      .to_string())"]
DPDEF = None
PUB = ["for ill, c in safe.illness.value_counts(",
 "        ).items():",
 '    print(f"{ill:9} {noisy_count(c, 0.5)}")']
SHOW = ["print(df.head(3).to_string(index=False))"]
DPDEF = DP[:3]
KEY = UNIQ[:1]

# ---------------- Hook + intro
code("No names, still found", ["Here's a hospital dataset of a thousand patients. There are no names in it, just a postcode, a year of birth, sex and an illness. It looks anonymous.",
 "And here's a public list, like a voter list, with a name, a postcode, a year of birth and sex. Anyone can get lists like this.",
 "Now we join the two lists on those three columns. That's one line of pandas.",
 "One match. Ana Diaz, postcode A B two, born in nineteen sixty seven, female. And now we know her illness: diabetes.",
 "Removing names didn't protect her. In this video, you'll learn why, how to measure the risk, and how to really protect people's data."],
 ["# 1,000 patients: no names (as before)"] + HOOK, ["    name postcode  born sex  illness", "Ana Diaz      AB2  1967   F diabetes"],
 [{}, {"hl": [1, 2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7], "out": 2}, {"out": 2}], ch="No names, still found", pre=PEOPLE)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is AI Ethics and Safety in Practice, Unit 4: privacy, personal data and anonymising.",
 "First, you'll learn what counts as personal data, and measure how many people in a dataset can be singled out.",
 "Then you'll make the data safer by blurring the details, and check it with a measure called k anonymity.",
 "Next, you'll scrub names, dates, phone numbers and emails out of free text.",
 "And finally, you'll see how a model can remember the people it was trained on, and how adding noise protects them.",
 "After each lesson, we work through an example together, step by step, with real code and real output."],
 ch="Introduction", course=COURSE, unit="Unit 4: Privacy: Personal Data and Anonymising",
 topics=["1  Personal data", "2  Blurring the details", "3  Scrubbing text", "4  Models remember"], at=[2, 3, 4, 5])

# ---------------- Lesson 1
section(1, "Personal Data", "who can be singled out?",
 ["Lesson 1. Personal data.", "Before you can protect personal data, you need to know what counts as personal, and it's more than names."], "Lesson 1: Personal data")
add("bullets", ["Personal data is any information about a person who can be identified, either directly or indirectly.",
 "Directly means the data names them, with a name, an email address, a phone number or an I D number.",
 "Indirectly means that the data can be combined with other information to point to one person. That's what happened to Ana.",
 "Some personal data is extra sensitive, like health, religion, sexuality and biometric data such as faces and fingerprints. Laws like the European G D P R protect it more strictly."],
 ch="What is personal data?", head="What is personal data?",
 items=["Any data about an identifiable person", "Directly: name, email, phone, ID", "Indirectly: by combining data", "Health and biometrics: extra sensitive"])
add("table", ["There are two kinds of identifier to look for.",
 "Direct identifiers point to one person on their own. Names, emails, phone numbers and passport numbers.",
 "Quasi identifiers are harmless on their own, but together they can point to one person. Postcode, date of birth, sex and job are common examples.",
 "And then there's the sensitive value: the thing someone might want to find out, like an illness or a salary. Removing direct identifiers is easy. The quasi identifiers are where the danger hides."],
 ch="Two kinds of identifier", head="Two kinds of identifier", cols=["Kind", "Examples", "Risk"], widths=[3.4, 5.2, 3.6],
 rows=[["Direct", "Name, email, phone", "Names a person"], ["Quasi", "Postcode, birth, sex", "Combined, can name"], ["Sensitive", "Illness, salary", "What attackers want"]])
add("bullets", ["This isn't just theory. In the late nineteen nineties, a researcher named Latanya Sweeney showed that most people in the United States can be identified by just three things: their zip code, date of birth and sex.",
 "To prove it, she found the medical records of the governor of Massachusetts in a dataset that had been released without names, by matching it to a voter list. Exactly what our code did.",
 "In two thousand six, a search company released millions of search queries with the user names replaced by numbers. Reporters still identified one user from her searches alone.",
 "And in two thousand eight, researchers matched anonymous movie ratings from a public competition to people's public reviews online."],
 ch="Real cases", head="Real re-identification cases",
 items=["1990s: medical records + voter list", "2006: search logs, user found", "2008: movie ratings matched", "Removing names wasn't enough"])
add("bullets", ["Many countries have privacy laws. Here are a few ideas that most of them share, using the European G D P R as the example.",
 "You need a lawful reason to use personal data, like the person's agreement, a contract, or a legal duty. And you should use it only for the purpose you collected it for.",
 "People have rights over their data. They can ask to see what you hold about them, correct it, and in many cases ask you to delete it.",
 "And data that has truly been anonymised is no longer personal data. That's why getting anonymising right matters so much, and why the rest of this unit is about doing it properly."],
 ch="The law in brief", head="Privacy law in brief",
 items=["A lawful reason, one purpose", "People can see, fix, delete", "Truly anonymous: not personal", "So anonymise properly"])
worked(1, "who is unique?", "Measure how many patients are the only\nperson with their postcode, year of\nbirth and sex.", "unique means findable",
 ["Let's work through an example. We'll take the patient data, and count how many people are unique on the three quasi identifiers.",
  "If someone is the only person with their combination, anyone who knows those three facts about them can find their row."])
code("The patients", ["Here's the data. A thousand patients, with twenty postcode areas, years of birth from nineteen fifty to two thousand and five, sex and an illness.",
 "Here are the first three rows. A patient in A B fifteen, born in nineteen fifty seven, female, with diabetes.",
 "There's no name, no address and no phone number. Most people would call this anonymous."],
 PEOPLE + SHOW, ["postcode  born sex  illness", "    AB15  1957   F diabetes", "    AB19  1982   M     none", "    AB18  1971   M   asthma"],
 [{"hl": [1, 2, 3, 4, 5, 6, 7, 8, 9]}, {"hl": [10], "out": 4}, {"out": 4}], ch="The patients")
code("Who is unique?", ["The key is the three quasi identifiers: postcode, born and sex.",
 "We group the rows by the key, and for every row, transform gives the size of its group: how many people share that combination.",
 "A group of size one means that person is unique. Sixty three percent of the patients are unique.",
 "The smallest group has a size of one. That smallest size has a name: k. Here, k is one, which is the worst possible value."],
 ["# df: 1,000 patients (as before)"] + UNIQ, ["unique people: 0.631", "smallest group (k): 1"],
 [{"hl": [1]}, {"hl": [2, 3]}, {"hl": [4], "out": 1}, {"hl": [5], "out": 2}], ch="Who is unique?", pre=PEOPLE)
add("table", ["Step by step.", "The three quasi identifiers together make the key.",
 "Grouping by the key shows how many people share each combination.",
 "Sixty three percent of people are alone in their group. If you know their postcode, year of birth and sex, you can find their illness.",
 "And k, the size of the smallest group, is one. We'll use k as our main privacy measure in the next lesson."],
 ch="Step by step", head="Step by step: who is unique?", cols=["Step", "Result"], widths=[5.2, 7.0],
 rows=[["Key", "postcode, born, sex"], ["Group sizes", "From groupby + transform"], ["Unique people", "63%"], ["Smallest group, k", "1"]])
tips(["Result: 63% can be singled out", "Tip: measure uniqueness first", "Tip: think like an attacker"],
 ["The result: almost two thirds of these patients can be found, with no names in the data at all.",
  "A tip. Before you share any dataset, measure how many people are unique on the columns someone could know.",
  "Another tip. Think like an attacker. What other lists exist that share columns with yours? Voter lists, social media profiles, and company records all count."])
mistakes(["Thinking no names means anonymous", "Checking columns one at a time", "Forgetting outside data"],
 ["Three mistakes to avoid.", "First, thinking that a dataset with no names is anonymous. As you've seen, it often isn't.",
  "Second, checking columns one at a time. Postcode alone is shared by many people. It's the combination that singles people out.",
  "Third, forgetting outside data. The risk depends on what else an attacker can join your data to."])
practice("In a class of 30, three students are\nborn in March. Two are girls. Is the\nboy born in March unique?",
 "Yes. Month + sex puts him in a group\nof size 1, so k = 1.",
 ["Your turn.", "In a class of thirty, three students were born in March, and two of them are girls. Is the boy born in March unique, on birth month and sex?", "Pause and think.",
  "Yes. Birth month and sex together put him in a group of size one, so k is one.", "Anyone who knows those two facts can find his row."], a_at=3)

# ---------------- Lesson 2
section(2, "Blurring the Details", "k-anonymity",
 ["Lesson 2. Blurring the details.", "We can't just delete the quasi identifiers, because researchers need them. But we can make them less exact."], "Lesson 2: Blurring the details")
add("bullets", ["A dataset is k anonymous if every person shares their quasi identifiers with at least k minus one other people. In other words, the smallest group has at least k people.",
 "So with k equal to five, anyone you try to find is hidden among at least five people. You can't tell which row is theirs.",
 "Common choices are five or ten, but it depends on how sensitive the data is, and how many people might try to attack it.",
 "There are two main ways to raise k. You can generalise, which means making values less exact, or you can suppress, which means removing the rarest rows."],
 ch="k-anonymity", head="k-anonymity",
 items=["Smallest group has k people", "k = 5: hidden among five", "Typical k: 5 or 10", "Generalise or suppress"])
add("table", ["Here's what generalising looks like.",
 "A full date of birth becomes a year, and a year becomes a decade. Nineteen sixty seven becomes the nineteen sixties.",
 "A full postcode becomes a region, made of several postcode areas.",
 "An exact age becomes a range, and an exact salary becomes a band. Each step loses some detail, but hides people in bigger groups."],
 ch="Generalising", head="Generalising values", cols=["Exact", "Less exact"], widths=[6.1, 6.1],
 rows=[["Born 1967", "1960s"], ["Postcode AB2", "Region R0 (AB1 to AB5)"], ["Age 34", "30 to 39"], ["Salary 41,250", "40,000 to 50,000"]])
worked(2, "blurring the data", "Turn years into decades and postcodes\ninto regions. Measure uniqueness and k\nagain.", "less detail, more safety",
 ["Let's work through an example. We'll generalise two of the three quasi identifiers, and measure again.",
  "We want the share of unique people to fall, and k to rise to at least five."])
code("Blur and measure", ["We copy the data, so the original stays unchanged. Then each year of birth becomes its decade. Floor division by ten, times ten, turns nineteen sixty seven into nineteen sixty.",
 "Next, the postcode. We take the number after A B, and use floor division by six, so every few areas become one region, like R zero, R one or R two.",
 "Then we measure exactly as before. Unique people: zero. Nobody is alone any more.",
 "And the smallest group, k, is now eight. Every patient is hidden among at least eight people.",
 "Here are the first three rows now. Region R two, the nineteen fifties, female, diabetes. Still useful for research, much harder to point at one person."],
 ["# df and key as before"] + GEN, ["unique people: 0.0", "smallest group (k): 8", "postcode  born sex  illness", "      R2  1950   F diabetes", "      R3  1980   M     none", "      R3  1970   M   asthma"],
 [{"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6, 7], "out": 1}, {"hl": [8], "out": 2}, {"hl": [9], "out": 6}], ch="Blur and measure", pre=PEOPLE + KEY)
add("table", ["Step by step.", "Before: sixty three percent of people unique, and k equal to one.",
 "After blurring years into decades and postcodes into regions: nobody unique, and k equal to eight.",
 "The cost: researchers can no longer see exact years or postcode areas. Every privacy step trades some usefulness for safety, so blur only as much as you need."],
 ch="Step by step", head="Step by step: blurring", cols=["Version", "Unique", "k"], widths=[6.2, 3.0, 3.0],
 rows=[["Exact years and postcodes", "63%", "1"], ["Decades and regions", "0%", "8"]])
add("bullets", ["k anonymity has a weak spot. What if everyone in a group has the same illness?",
 "Then an attacker doesn't need to know which row is yours. If all eight people in your group have diabetes, they know you have diabetes.",
 "So a good check also looks at the sensitive value inside each group. It should be varied. This idea is called l diversity.",
 "In our data, the illnesses are mixed inside every group. You'll check that with a real attack in the whole unit example."],
 ch="A weak spot", head="The weak spot of k-anonymity",
 items=["Same illness for the whole group?", "Then the group reveals it", "Check variety inside groups", "We'll test it later"])
tips(["Result: unique 63% → 0%, k 1 → 8", "Tip: blur only what you need", "Tip: check the sensitive value too"],
 ["The result: two small changes took us from sixty three percent unique to nobody unique, and from k equal one to k equal eight.",
  "A tip. Blur only as much as you need to reach your target k. Every extra step throws away information.",
  "Another tip. Always check the variety of the sensitive value inside each group, not just the group sizes."])
mistakes(["Blurring one column only", "Using k without the sensitive check", "Releasing several versions"],
 ["Three mistakes to avoid.", "First, blurring only one column. The combination matters, so check k after every change.",
  "Second, trusting k alone. A big group with only one illness still leaks that illness.",
  "Third, releasing several differently blurred versions of the same data. An attacker can combine them to undo the blurring."])
practice("A group has k = 6, and all 6 people\nearn 'over 100,000'. Is their salary\nprotected?",
 "No. Everyone in the group shares it,\nso being in the group reveals it.",
 ["Your turn.", "A group has k equal to six, and all six people have a salary band of over one hundred thousand. Is their salary protected?", "Pause and think.",
  "No. Everyone in the group shares that band, so just being in the group reveals it.", "Big groups need varied sensitive values too."], a_at=3)

# ---------------- Lesson 3
section(3, "Scrubbing Text", "redacting free text",
 ["Lesson 3. Scrubbing text.", "Tables aren't the only problem. Notes, emails, chat logs and support tickets are full of personal data."], "Lesson 3: Scrubbing text")
add("bullets", ["A lot of A I is trained on text, and a lot of text is about people. Doctors' notes, customer emails, and messages to chat tools.",
 "Personal details hide in that text in many forms. Names, dates of birth, phone numbers, email addresses, home addresses and account numbers.",
 "Redacting means finding those details and replacing them with a label, like the word EMAIL or PHONE.",
 "The simplest tool is a regular expression: a pattern that matches text with a certain shape, like anything with an at sign in the middle."],
 ch="Personal data in text", head="Personal data in text",
 items=["AI is trained on text about people", "Names, dates, phones, emails", "Redact: replace with a label", "Tool: regular expressions"])
add("table", ["Here are the patterns we'll use.",
 "An email: some characters, an at sign, more characters, a dot, and a word.",
 "A date: two digits, a slash, two digits, a slash, and four digits.",
 "A phone number: a digit, then at least eight digits or spaces, and a final digit. And a name: here, the exact name we know is in the note. Finding names in general needs a smarter tool, which we'll come back to."],
 ch="The patterns", head="Patterns for personal data", cols=["Detail", "Pattern idea"], widths=[3.4, 8.8],
 rows=[["Email", "chars @ chars . word"], ["Date", "dd/dd/dddd"], ["Phone", "digit, 8+ digits or spaces, digit"], ["Name", "a known name (or a name finder)"]])
worked(3, "redacting a note", "Replace the email, date, phone number\nand name in a patient's call note with\nlabels.", "find, then replace",
 ["Let's work through an example. A call note from a clinic has four personal details in it.",
  "We'll write one rule for each, and replace each detail with a label."])
code("Redact a note", ["Here's the note. Ana Diaz, her date of birth, her phone number, her illness, and her email address.",
 "Each rule is a pair: a pattern and a label. The first finds email addresses. The second finds dates.",
 "The third finds phone numbers. The fourth finds the patient's name.",
 "For each rule, re dot sub finds every match and swaps it for the label. Then textwrap prints the note on short lines.",
 "The result: PATIENT, born DATE, called from PHONE about her asthma. Email: EMAIL. The note still makes sense, but the person is hidden."],
 REDACT, ["PATIENT (born DATE) called from PHONE", "about her asthma. Email: EMAIL"],
 [{"hl": [1, 2, 3]}, {"hl": [4, 5]}, {"hl": [6, 7]}, {"hl": [8, 9]}, {"hl": [10], "out": 2}], ch="Redact a note")
add("table", ["Step by step.", "The email rule replaced ana dot diaz at example dot com with EMAIL.",
 "The date rule replaced the date of birth, and the phone rule replaced the phone number.",
 "And the name rule replaced Ana Diaz with PATIENT. Notice the order: emails go first, because an email address can contain a name, and we want the whole address replaced as one piece."],
 ch="Step by step", head="Step by step: redacting", cols=["Rule", "Found", "Became"], widths=[2.6, 5.4, 4.2],
 rows=[["Email", "ana.diaz@example.com", "EMAIL"], ["Date", "03/02/1987", "DATE"], ["Phone", "07700 900456", "PHONE"], ["Name", "Ana Diaz", "PATIENT"]])
add("bullets", ["Patterns work well for things with a fixed shape, like emails and phone numbers. Names are much harder.",
 "Real tools use a model trained to spot names, places and organisations in text. This is called named entity recognition, and libraries like spa C y and Microsoft Presidio include it.",
 "Even then, nothing is perfect. A note might say her son, the head teacher at the village school, which points to one person without naming anyone.",
 "So treat redaction as one layer of protection, not the whole answer. Test it on real examples, and have a person check a sample."],
 ch="Beyond patterns", head="Beyond patterns",
 items=["Patterns: good for fixed shapes", "Names: use entity recognition", "Clues can still identify people", "Test, and check a sample"])
add("bullets", ["Here's a privacy habit for everyone, not just programmers: think before you paste.",
 "When you paste a customer email, a medical letter or a class list into an A I chat tool, that text leaves your computer and goes to the company that runs the tool.",
 "Depending on the settings and the plan, it may be stored, reviewed, or used to improve future models. Check the tool's data settings, and your school's or company's rules, before you share anything about other people.",
 "And the simplest protection is the one from this lesson. Redact first, then paste. The tool can still help with PATIENT and EMAIL in the text."],
 ch="Think before you paste", head="Think before you paste",
 items=["Pasted text leaves your computer", "It may be stored or reviewed", "Check settings and rules", "Redact first, then paste"])
tips(["Result: four details, four labels", "Tip: most specific rule first", "Tip: test on messy real text"],
 ["The result: all four personal details were replaced, and the note is still useful.",
  "A tip. Run the most specific rules first, like emails, so a later rule doesn't break them into pieces.",
  "Another tip. Test your rules on messy real text, with phone numbers written in different ways, and dates with dashes and dots."])
mistakes(["Trusting patterns for names", "Missing other formats", "Forgetting indirect clues"],
 ["Three mistakes to avoid.", "First, trusting simple patterns to find names. Names don't have a fixed shape.",
  "Second, writing a pattern for one format only. A date written with dashes would get straight past our date rule.",
  "Third, forgetting indirect clues, like a job title, a rare illness, or a small town. They can identify a person without a name."])
practice("Our date rule is dd/dd/dddd. What\nhappens to 'born 3-2-1987'?",
 "It isn't matched, so the date stays\nin the text. Add rules for more formats.",
 ["Your turn.", "Our date rule looks for two digits, a slash, two digits, a slash, and four digits. What happens to a note that says born three, dash, two, dash, nineteen eighty seven?", "Pause and think.",
  "It isn't matched, so the date of birth stays in the text.", "Add rules for more formats, and test them."], a_at=3)

# ---------------- Lesson 4
section(4, "Models Remember", "memorising and noise",
 ["Lesson 4. Models remember.", "Even if you never share the data, a model trained on it can leak it."], "Lesson 4: Models remember")
add("bullets", ["A model learns from its training data, and sometimes it learns too much: it memorises particular examples.",
 "In twenty twenty one, researchers showed that a large language model could be made to repeat pieces of its training text word for word, including real names, phone numbers and email addresses.",
 "There's a quieter leak too, called membership inference. An attacker checks whether a model is unusually confident about a person's record. If it is, that person was probably in the training data.",
 "And sometimes just being in the data is sensitive. If the model was trained on patients at a cancer clinic, being in the training data tells you something about that person's health."],
 ch="How models leak", head="How models leak data",
 items=["Models can memorise examples", "Text models repeated real details", "Membership inference", "Being in the data can be sensitive"])
worked(4, "a model that remembers", "Train a tree on random data. Compare\nhow often it's right on its training\nrows and on new rows.", "remembering isn't learning",
 ["Let's work through an example. We'll train a decision tree on data that has no real pattern at all: the labels are random.",
  "Anything the model gets right on its training rows, it must have memorised."])
code("A model that remembers", ["Four hundred rows of random numbers, with random labels, zero or one. There's nothing to learn here.",
 "The first two hundred rows go in to training. The other two hundred are never seen by the model.",
 "We train a decision tree with no limits on its depth.",
 "Then we check how often it's right on each part.",
 "On its training rows: right one hundred percent of the time. On rows it has never seen: fifty five percent, which is close to a coin toss.",
 "The model didn't learn a pattern, because there wasn't one. It memorised every training row. So if a model is always right about you, you were probably in its training data."],
 ["# rng as before"] + MEM, ["in training: right 100%", "never seen : right 55%"],
 [{"hl": [3, 4]}, {"hl": [5]}, {"hl": [6, 7]}, {"hl": [8, 9, 10, 11]}, {"hl": [11, 12], "out": 2}, {"out": 2}], ch="A model that remembers", pre=PEOPLE)
add("table", ["Step by step.", "There was no real pattern, so a fair score on new rows is about fifty percent.",
 "On its training rows, the tree was right every time. That gap, one hundred percent against fifty five, is memorising.",
 "That gap is exactly what membership inference uses. Limiting the tree's depth, using more data, and the noise idea in the next slides all shrink it."],
 ch="Step by step", head="Step by step: memorising", cols=["Rows", "Right", "Means"], widths=[3.6, 2.6, 6.0],
 rows=[["Training", "100%", "Memorised every row"], ["Never seen", "55%", "About a coin toss"], ["The gap", "45 points", "A privacy leak"]])
add("bullets", ["So how do we share facts about a group without revealing anyone in it? One answer is differential privacy.",
 "The idea is to add a small amount of random noise to every answer, so that the result is almost the same whether or not any one person is in the data.",
 "The amount of noise is set by a number called epsilon. A smaller epsilon means more noise and more privacy. A bigger epsilon means less noise and more accuracy.",
 "This is used for real. The United States census in twenty twenty used differential privacy, and big tech companies use it to collect usage statistics from phones."],
 ch="Differential privacy", head="Differential privacy",
 items=["Add noise to every answer", "Any one person barely matters", "Epsilon: small = more private", "Used by the 2020 US census"])
code("Noisy counts", ["Here's a noisy count. We take the true count, and add random noise from a Laplace distribution. Its size is one divided by epsilon.",
 "The true number of patients with diabetes is two hundred and thirty nine.",
 "With epsilon zero point five, five noisy answers: two forty, two thirty nine, two forty, two thirty eight and two thirty nine. Very close to the truth.",
 "With epsilon zero point one, much more noise: two fifty six, two sixty four, two oh nine, two thirty two and two thirty eight. More private, less accurate.",
 "Either way, adding or removing one patient changes the count by just one, which is lost in the noise. Nobody can tell from the answer whether Ana is in the data."],
 ["# df and rng as before"] + DP, ["true count: 239", "eps 0.5: [240, 239, 240, 238, 239]", "eps 0.1: [256, 264, 209, 232, 238]"],
 [{"hl": [1, 2, 3]}, {"hl": [4, 5], "out": 1}, {"hl": [6, 7, 8], "out": 2}, {"out": 3}, {"out": 3}], ch="Noisy counts", pre=PEOPLE)
tips(["Result: 100% vs 55% = memorised", "Tip: test seen vs unseen", "Tip: pick epsilon on purpose"],
 ["The result: a model with nothing to learn was right on every training row. That gap is a privacy leak.",
  "A tip. Always compare a model's results on training data and on new data. A big gap means memorising, which is bad for accuracy and for privacy.",
  "Another tip. With differential privacy, choose epsilon on purpose, and write down why. It's a trade between privacy and accuracy."])
mistakes(["Thinking models are safe to share", "Ignoring the train-test gap", "Answering every query exactly"],
 ["Three mistakes to avoid.", "First, assuming a trained model is safe to share because it isn't the data. It can still leak the data.",
  "Second, ignoring a big gap between training and test accuracy.",
  "Third, answering every question about a dataset exactly. Enough exact answers, like counts of small groups, can reveal one person."])
practice("Count A: 50 with diabetes. Count B,\nwithout Ana: 49. What did you learn?",
 "Ana has diabetes. Noise on both counts\nwould hide that difference.",
 ["Your turn.", "You ask for the number of patients with diabetes, and get fifty. Then you ask again, for everyone except Ana, and get forty nine. What did you learn?", "Pause and think.",
  "Ana has diabetes. The difference between two exact counts revealed her.", "With noise on both counts, that difference of one would be hidden."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "a privacy pipeline",
 ["Now, let's put the whole unit together.", "We'll build a privacy pipeline for the patient data, attack it, and publish safe counts."], "The whole unit: a privacy pipeline")
add("bullets", ["Here's the plan. A function called generalise blurs the years into decades and the postcodes into regions.",
 "A function called k check finds the smallest group, and says whether it's at least five.",
 "Then we attack our own data. We blur Ana's row from the voter list the same way, and try to join it again.",
 "And finally, we publish the count of each illness with differential privacy, instead of releasing the rows at all."],
 ch="The plan", head="The plan: a privacy pipeline",
 items=["generalise(): decades and regions", "k_check(): smallest group ≥ 5?", "Attack our own data", "Publish noisy counts"])
code("The pipeline: the code", ["Here's generalise. It copies the data, turns years into decades, and turns postcodes into regions, exactly as in lesson 2.",
 "And here's k check. Group by the key, take the size of each group, and find the smallest.",
 "If the smallest group has at least k min people, it prints OK. Otherwise, too small."],
 PREP, [], [{"hl": [0, 1, 2, 3, 4, 5, 6]}, {"hl": [7, 8]}, {"hl": [9, 10]}], ch="The pipeline: the code", pre=PEOPLE + KEY)
code("The pipeline: attack it", ["First, we make the safe version, and check it. k equals eight. OK.",
 "Now the attack. We blur Ana's row from the voter list in the same way, and join it to the safe data.",
 "This time, twenty two people match, not one.",
 "And their illnesses are mixed: seven with flu, six with asthma, six with none, and three with diabetes. The attacker's best guess, flu, would be wrong. Ana is hidden in the crowd."],
 ["# df, voters, generalise, k_check as before"] + ATTACK, ["k = 8 OK", "matches for Ana: 22", "illness", "flu         7", "asthma      6", "none        6", "diabetes    3"],
 [{"hl": [1, 2], "out": 1}, {"hl": [3, 4]}, {"hl": [5], "out": 2}, {"hl": [6, 7], "out": 7}], ch="The pipeline: attack it", pre=PEOPLE + HOOK[:-1] + KEY + PREP)
code("The pipeline: publish", ["Many users don't need the rows at all. A researcher who only wants to know how common each illness is can get noisy counts instead.",
 "For each illness, we publish its count with noise, using epsilon zero point five.",
 "Flu: two seventy two. None: two sixty three. Diabetes: two forty. Asthma: two twenty six.",
 "The true counts are two seventy one, two sixty three, two thirty nine and two twenty seven. Each is off by one at most, which is plenty accurate for research, and safe for every patient."],
 ["# safe and noisy_count() as before"] + PUB, ["flu       272", "none      263", "diabetes  240", "asthma    226"],
 [{}, {"hl": [1, 2, 3]}, {"out": 4}, {"out": 4}], ch="The pipeline: publish", pre=PEOPLE + HOOK[:-1] + KEY + DPDEF + PREP + ATTACK[:1])
add("table", ["Let's read the results together.", "The raw data: k equals one, and the join found Ana and her illness.",
 "The blurred data: k equals eight, the join found twenty two people with mixed illnesses, and Ana was hidden.",
 "And the noisy counts: no rows at all, and each count within one of the truth. Each step gave away less, and still answered the real question."],
 ch="Reading the results", head="Reading the results", cols=["Release", "k", "Attack result"], widths=[3.6, 1.8, 6.8],
 rows=[["Raw rows", "1", "Ana found, illness known"], ["Blurred rows", "8", "22 matches, mixed illnesses"], ["Noisy counts", "-", "No rows, counts within 1"]])
add("bullets", ["Technical tools are only half of privacy. The other half is about people and rules.",
 "Collect only the data you need. Data you never collected can never leak. This is called data minimisation.",
 "Tell people what you collect and why, and ask for their agreement where the law needs it. Keep data only as long as you need it, and then delete it.",
 "And limit who can see the raw data. Most of the people on a project only need the blurred version, or the counts."],
 ch="Beyond code", head="Privacy beyond code",
 items=["Collect only what you need", "Be open, get agreement", "Delete when done", "Limit who sees raw data"])
add("bullets", ["How could you take this further?",
 "Add an l diversity check to k check, so it also flags any group where everyone has the same illness.",
 "Run the redaction rules on a whole folder of notes, and have a person check a random sample of the results.",
 "And try different values of epsilon for the counts, and plot how the error grows as epsilon shrinks."],
 ch="Going further", head="Going further",
 items=["Add an l-diversity check", "Redact a folder, check a sample", "Plot error against epsilon", "Next: explainability"])
add("table", ["Here's a checklist for any dataset about people.",
 "Find the direct identifiers and remove them, including in free text.",
 "Find the quasi identifiers, measure uniqueness and k, and blur until k reaches your target.",
 "Check variety in the sensitive values inside each group.",
 "And ask whether you need to share rows at all. If counts or averages will do, publish them with noise."],
 ch="A checklist", head="A privacy checklist", cols=["Step", "Question"], widths=[2.4, 9.8],
 rows=[["1", "Direct identifiers removed, in text too?"], ["2", "k measured, and high enough?"], ["3", "Sensitive values varied in groups?"], ["4", "Could noisy counts do instead?"]])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Removing names isn't anonymising. Quasi identifiers like postcode, birth year and sex can single people out.",
 "Measure the risk with uniqueness and k, and raise k by blurring the details.",
 "Scrub personal details from text with patterns and entity recognition, and check the results.",
 "Models can memorise their training data, so compare training and test results.",
 "And when you only need numbers, publish them with differential privacy."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["No names ≠ anonymous", "Measure k, then blur", "Scrub text, then check", "Models can memorise", "Noisy counts"])
practice("You must share a patient table with a\nresearcher. What do you do first?",
 "Remove direct identifiers, then measure\nk on the quasi-identifiers and blur.",
 ["One last question.", "You've been asked to share a patient table with a researcher. What do you do first?", "Pause and think.",
  "Remove the direct identifiers, then measure k on the quasi identifiers, and blur until it's high enough. And ask whether counts would do instead.", "Share as little as the question needs."], a_at=3)
add("outro", ["That's Unit 4. You can now find quasi identifiers, measure k, blur data to protect people, scrub text, spot a model that memorises, and publish noisy counts.",
 "Try it yourself: blur the postcodes less, and watch k fall.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 5, explainability: how to find out why a model made its decision. See you there."], next="Next: Unit 5, Explainability: Why Did the Model Decide That?")

load_api(S, META["slug"])
if __name__ == "__main__": main(S, META)
