from eth_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, main
META = dict(
 slug="eth_u2", course=COURSE, unit_no=2, unit=UNITS[1], units=UNITS,
 title="98% Accurate and Still Biased: Where AI Bias Comes From | AI Ethics and Safety Unit 2",
 summary="How can a model be 98% accurate and still fail half the time for some people? In this unit you build a small medical-style model that works perfectly for the group it saw most and no better than a coin flip for a group that made up only 5% of its data. You learn the main sources of bias: who is in the data, averages that hide groups, measurement and label bias, and stereotypes in text, and you measure each one in Python. Then you try three fixes, more weight for the smaller group, giving the model the information it was missing, and testing every group separately. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a data report that flags the biased model and passes the fixed one. Every program shown was run, and the output on screen is real.",
 prev="AI Ethics and Safety in Practice, Unit 1: Why AI Ethics Matters: Real Cases", next="AI Ethics and Safety in Practice, Unit 3: Fairness: Testing a Model on Different Groups",
 tags="AI bias, where does AI bias come from, biased data, sampling bias, representation bias, measurement bias, AI accuracy by group, machine learning bias Python, AI ethics, responsible AI, Sigma AI Academy",
 thumb=("AI ETHICS  ·  UNIT 2", 'BIASED', 'DATA', 'where AI bias comes from'),
 hashtags="#AI #AIBias #AIEthics",
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); k.setdefault("stack", True); _code(*a, **k)
DATA = ["import numpy as np",
 "from sklearn.tree import (",
 "    DecisionTreeClassifier)",
 "def make(rng, nA, nB):",
 "    # one reading per person; healthy range",
 "    # is different for group B",
 "    xa = rng.normal(0, 1, nA)",
 "    xb = rng.normal(2.5, 1, nB)",
 "    x = np.r_[xa, xb].reshape(-1, 1)",
 "    g = np.r_[np.zeros(nA, int),",
 "              np.ones(nB, int)]",
 "    y = np.where(g == 0, x[:, 0] > 0,",
 "                 x[:, 0] > 2.5)",
 "    return x, y, g",
 "X, y, g = make(np.random.default_rng(3),",
 "               1900, 100)",
 "Xt, yt, gt = make(np.random.default_rng(9),",
 "                  1900, 100)"]
HOOK = ["m = DecisionTreeClassifier(max_depth=3,",
 "        random_state=0).fit(X, y)",
 "ok = m.predict(Xt) == yt",
 'print(f"Overall:  {ok.mean():.0%}")',
 'print(f"Group A:  {ok[gt == 0].mean():.0%}")',
 'print(f"Group B:  {ok[gt == 1].mean():.0%}")']
COUNT = ["import pandas as pd",
 "s = pd.Series(np.where(g == 0, 'A', 'B'))",
 "print(s.value_counts().to_string())",
 "print(s.value_counts(normalize=True)",
 "       .round(2).to_string())"]
TEXT = ['text = """he is an engineer . she is a nurse .',
 "he is a doctor . she is a teacher .",
 "he is an engineer . he is a pilot .",
 "she is a nurse . he is a doctor .",
 "she is a teacher . he is an engineer .",
 'she is a doctor . he is a nurse ."""',
 "from collections import Counter",
 "pairs = Counter()",
 'for s in text.replace("\\n", " ").split("."):',
 "    w = s.split()",
 "    if w: pairs[(w[-1], w[0])] += 1",
 'for job in ["engineer", "doctor", "nurse"]:',
 '    print(f"{job:9}he {pairs[(job, \'he\')]}"',
 '          f"  she {pairs[(job, \'she\')]}")']
FIX = ["XB = np.c_[X, g]; XtB = np.c_[Xt, gt]",
 "w = np.where(g == 1, 19.0, 1.0)",
 "def score(m, Xt):",
 "    ok = m.predict(Xt) == yt",
 "    return (f\"A {ok[gt == 0].mean():.0%}  \"",
 "            f\"B {ok[gt == 1].mean():.0%}\")",
 "T = lambda: DecisionTreeClassifier(",
 "    max_depth=3, random_state=0)",
 'print("plain     ", score(T().fit(X, y), Xt))',
 'print("weighted  ", score(T().fit(X, y,',
 "      sample_weight=w), Xt))",
 'print("with group", score(T().fit(XB, y),',
 "      XtB))"]
REPORT = ["def report(m, Xt, yt, gt):",
 "    pred = m.predict(Xt)",
 "    for k, name in [(0, 'A'), (1, 'B')]:",
 "        s = gt == k",
 "        acc = (pred[s] == yt[s]).mean()",
 '        print(f"{name}: n={s.sum():4}  "',
 '              f"acc={acc:.2f}"',
 '              + ("  <- CHECK" if acc < 0.9',
 '                 else ""))']
RUN = ["Xe, ye, ge = make(np.random.default_rng(7),",
 "                  1000, 1000)",
 "plain = T().fit(X, y)",
 "fixed = T().fit(XB, y)",
 'print("Plain model:")',
 "report(plain, Xe, ye, ge)",
 'print("With group info:")',
 "report(fixed, np.c_[Xe, ge], ye, ge)"]

# ---------------- Hook
code("98% accurate", ["Here's a model that reads one medical measurement, and decides whether a person needs a follow up check.",
 "It learned from two thousand patients. One thousand nine hundred were in group A. Only one hundred were in group B, and for group B, the healthy range of this measurement is a bit different.",
 "We test it on new patients, mixed the same way. Overall accuracy: ninety eight percent. That sounds excellent.",
 "But split the result by group. Group A: one hundred percent. Group B: fifty three percent. For group B, the model is barely better than flipping a coin.",
 "In this video, you'll learn where bias like this comes from, how to measure it, and three ways to fix it."],
 ["# 2,000 patients: 1,900 in group A,", "# only 100 in group B (as before)"] + HOOK, ["Overall:  98%", "Group A:  100%", "Group B:  53%"],
 [{"hl": [2, 3]}, {"hl": [0, 1]}, {"hl": [4, 5], "out": 1}, {"hl": [6, 7], "out": 3}, {"out": 3}], ch="98% accurate", pre=DATA)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is AI Ethics and Safety in Practice, Unit 2: bias in data and models.",
 "First, you'll check who is actually in a dataset, and who is missing from it.",
 "Then you'll see how a good overall average can hide a group that the model fails.",
 "Next, you'll look at bias in measurements, in labels, and in the text that language models learn from.",
 "And finally, you'll try three different ways to fix a biased model, and compare the results.",
 "After each lesson, we work through an example together, step by step, with real code and real output."],
 ch="Introduction", course=COURSE, unit="Unit 2: Bias in Data and Models",
 topics=["1  Who is in the data?", "2  Hidden by averages", "3  Measurements and text", "4  Fixing it"], at=[2, 3, 4, 5])

# ---------------- Lesson 1
section(1, "Who Is in the Data?", "representation",
 ["Lesson 1. Who is in the data?", "A model can only learn about the people its data contains."], "Lesson 1: Who is in the data?")
add("bullets", ["In Unit 1, the bias came from unfair past decisions. In this unit, the past decisions are fine. The problem is something else: who is in the data at all.",
 "When one group makes up most of the data, a model learns that group's patterns well, and other groups' patterns badly, or not at all.",
 "This is called representation bias, or sampling bias. It's one of the most common kinds of bias in A I.",
 "Remember the face analysis case from Unit 1: those systems were trained and tested mostly on lighter-skinned faces."],
 ch="Representation", head="Representation bias",
 items=["Past decisions fine, data unbalanced", "Majority patterns learned well", "Representation or sampling bias", "The face analysis case"])
add("table", ["Representation bias shows up everywhere. Here are some examples.",
 "Speech recognition trained mostly on a few accents understands other accents less well.",
 "Skin condition apps trained mostly on photos of light skin miss signs on darker skin.",
 "Medical studies that include mostly men can give doses or warning signs that don't fit women as well.",
 "And a self-driving car tested mostly in sunny weather may struggle in snow. The pattern is always the same: the model is weakest exactly where its data is thinnest."],
 ch="Examples", head="Where representation bias shows up", cols=["System", "Thin data", "Result"], widths=[3.6, 4.2, 4.4],
 rows=[["Speech", "Few accents", "Misses other accents"], ["Skin apps", "Mostly light skin", "Misses signs on dark skin"], ["Medicine", "Mostly men", "Fits women less well"], ["Self-driving", "Sunny roads", "Struggles in snow"]])
add("bullets", ["Sometimes a group isn't just rare in the data. It's missing completely.",
 "Imagine a city that finds potholes using a phone app that drivers turn on. Neighbourhoods where fewer people own smartphones, or cars, send in fewer reports.",
 "So the data says those roads are fine, and repair crews go elsewhere. This really happened in early tests of such apps, and cities had to adjust for it.",
 "The lesson: the data shows who reported, not where the problem is. Always ask how the data was collected, and who that method might miss."],
 ch="Missing completely", head="When a group is missing completely",
 items=["Some groups never appear", "Pothole apps need phones and cars", "Data shows who reported", "Ask how data was collected"])
code("The patients", ["Here's how the patient data is made. Each person has one measurement. For group A, values centre on zero. For group B, they centre on two and a half.",
 "Each group's rule for needing a check uses its own healthy range: above zero for group A, and above two and a half for group B.",
 "The training data has one thousand nine hundred people from group A, and just one hundred from group B. The test data is mixed the same way.",
 "This is a made up example, so that we know the truth exactly. But real measurements, like blood test results and body sizes, really do have different normal ranges for different groups of people."],
 DATA, [], [{"hl": [3, 4, 5, 6, 7]}, {"hl": [11, 12]}, {"hl": [14, 15, 16, 17]}, {}], ch="The patients", maxh=6.4)
add("bullets", ["How much data does a group need? There's no single number, but there are good rules of thumb.",
 "Enough examples that the model can learn the group's own patterns, not just the majority's. A few dozen is rarely enough. Hundreds or thousands is better.",
 "Enough examples in the test set to measure the group's results reliably. Results from a handful of people can jump around by chance.",
 "And when collecting more data, collect it ethically: ask permission, explain what it's for, and don't pressure people into sharing. Fixing bias is never a reason to ignore privacy."],
 ch="How much is enough?", head="How much data does a group need?",
 items=["Enough to learn its own patterns", "Enough to test it reliably", "Hundreds, not a handful", "Collect with permission"])
worked(1, "counting the groups", "Count how many people from each group\nare in the training data, as numbers\nand as shares.", "look before you train",
 ["Let's work through an example. Before training any model, we'll simply count who is in the training data.",
  "It sounds too simple to matter. It's the most important check in this whole unit."])
code("Counting", ["We turn the group numbers into letters, A and B, in a pandas series.",
 "Value counts gives the number of people in each group.",
 "And with normalize set to true, it gives the share of each group instead.",
 "Group A: one thousand nine hundred people, ninety five percent. Group B: one hundred people, five percent. That's a warning sign, before any model exists."],
 ["# X, y, g as before"] + COUNT, ["A    1900", "B     100", "A    0.95", "B    0.05"],
 [{"hl": [1, 2]}, {"hl": [3], "out": 2}, {"hl": [4, 5]}, {"hl": [4, 5], "out": 4}], ch="Counting", pre=DATA)
add("table", ["Step by step.", "Group A: one thousand nine hundred people.",
 "Group B: one hundred people.",
 "That's ninety five percent against five percent. Whenever a group is this small, test that group's results separately, before you trust the model for them."],
 ch="Step by step", head="Step by step: who is in the data?", cols=["Group", "People", "Share"], widths=[4.0, 4.1, 4.1],
 rows=[["A", "1,900", "95%"], ["B", "100", "5%"]])
tips(["Result: group B is only 5%", "Tip: count before you train", "Tip: compare to the real population"],
 ["The result: a clear warning, before we've trained anything.",
  "A tip. Count every group you care about before training. It takes one line of code.",
  "Another tip. Compare the shares with the real population the model will be used on. If group B is twenty percent of real patients but five percent of the data, the data is unbalanced."])
mistakes(["Not knowing who's in the data", "Assuming big data means fair data", "Only counting the obvious groups"],
 ["Three mistakes to avoid.", "First, training a model without ever checking who is in the data.",
  "Second, assuming that a huge dataset is automatically fair. A million rows can still leave a group out.",
  "Third, only counting the obvious groups. Age, region, language, and disability can matter too."])
practice("A homework helper is trained on essays\nfrom 3 large city schools. Who might\nit serve worse?",
 "Students from rural or small schools,\nwith different topics or writing styles.",
 ["Your turn.", "A homework helper is trained on essays from three large city schools. Who might it serve worse?", "Pause and think.",
  "Students from rural or small schools, or from other regions, whose topics, examples or writing styles look different from the training essays.", "The model is weakest where its data is thinnest."], a_at=3)

# ---------------- Lesson 2
section(2, "Hidden by Averages", "accuracy by group",
 ["Lesson 2. Hidden by averages.", "One number for everyone can hide a group that's being failed."], "Lesson 2: Hidden by averages")
add("bullets", ["Overall accuracy is an average over everyone in the test set.",
 "When ninety five percent of the test set is group A, the average is almost entirely about group A.",
 "So a model can be perfect on group A, useless on group B, and still score ninety eight percent overall.",
 "The fix is simple, and it's a habit you should never skip: always report results for each group separately."],
 ch="Averages", head="How an average hides a group",
 items=["Accuracy is an average", "95% of the test is group A", "Perfect on A, useless on B: 98%", "Report every group separately"])
add("bullets", ["Let's do the arithmetic, so it's clear where ninety eight percent comes from.",
 "Group A is one thousand nine hundred people, and the model gets all of them right.",
 "Group B is one hundred people, and the model gets about fifty three of them right.",
 "That's one thousand nine hundred and fifty three correct out of two thousand. Ninety eight percent. Group B's failure barely moves the total, because there are so few of them."],
 ch="The arithmetic", head="Where 98% comes from",
 items=["Group A: 1,900 people, all right", "Group B: 100 people, ~53 right", "1,953 of 2,000 = 98%", "B's failure barely moves it"])
add("table", ["Accuracy is only one way to be wrong. For a medical check, there are two different kinds of mistake.",
 "A missed case: the person needs a check, and the model says they don't. That can be dangerous.",
 "A false alarm: the person is fine, and the model sends them for a check anyway. That's worrying and costly, but less dangerous.",
 "So it's not enough to know a group's accuracy. You need to know which kind of mistake each group gets. In Unit 3, we'll measure both, group by group."],
 ch="Two kinds of mistake", head="Two kinds of mistake", cols=["Mistake", "What happens", "Cost"], widths=[3.4, 5.4, 3.4],
 rows=[["Missed case", "Needs a check, told no", "Can be dangerous"], ["False alarm", "Fine, sent anyway", "Worry and cost"]])
worked(2, "accuracy by group", "Train the model on the unbalanced data,\nthen measure accuracy overall and for\neach group.", "split the score",
 ["Let's work through an example. We'll train the model and look at its score in the usual way, and then split that score by group.",
  "This is the same code as the opening. Now let's read it line by line."])
code("Splitting the score", ["We train a small decision tree on the training data. It sees only the measurement, not the group.",
 "Then we compare its predictions on the test data with the true answers. OK is true where it got the answer right.",
 "The mean of OK is the accuracy: ninety eight percent overall.",
 "Then the same mean, but only where the group is A, and only where the group is B. One hundred percent for group A, and fifty three percent for group B."],
 ["# X, y, g, Xt, yt, gt as before"] + HOOK, ["Overall:  98%", "Group A:  100%", "Group B:  53%"],
 [{"hl": [1, 2]}, {"hl": [3]}, {"hl": [4], "out": 1}, {"hl": [5, 6], "out": 3}], ch="Splitting the score", pre=DATA)
add("table", ["Step by step.", "Overall: ninety eight percent.", "Group A: one hundred percent.",
 "Group B: fifty three percent. The model learned group A's healthy range, and applies it to everyone. For group B, that's wrong about half the time."],
 ch="Step by step", head="Step by step: one score, split", cols=["Who", "Accuracy"], widths=[6.1, 6.1],
 rows=[["Everyone", "98%"], ["Group A", "100%"], ["Group B", "53%"]])
tips(["Result: the average hid the failure", "Tip: one row per group", "Tip: look at the smallest group first"],
 ["The result: a model that looked excellent, failing one group in two.",
  "A tip. Whenever you report a model's score, add one row per group. It's a few more lines of code.",
  "Another tip. Look at the smallest group first. That's where problems hide."])
mistakes(["Reporting one number", "Testing on data like the training data only", "Ignoring tiny groups"],
 ["Three mistakes to avoid.", "First, reporting only one overall number.",
  "Second, testing only on data that's unbalanced in the same way as the training data. Build a test set with enough people from every group.",
  "Third, ignoring tiny groups because they hardly change the total. To the people in them, the model is wrong half the time."])
practice("A model is 95% accurate. Group C is 2%\nof the test set. How bad could it be for C?",
 "Very bad: even 0% on group C would only\nlower the total by about 2 points.",
 ["Your turn.", "A model is ninety five percent accurate, and group C is two percent of the test set. How bad could it be for group C?", "Pause and think.",
  "It could be terrible. Even if the model got every single person in group C wrong, the total would drop by only about two percentage points.", "So the overall number tells you almost nothing about group C."], a_at=3)

# ---------------- Lesson 3
section(3, "Measurements and Text", "bias before the model",
 ["Lesson 3. Measurements and text.", "Sometimes the bias is in the numbers and words themselves, before any model sees them."], "Lesson 3: Measurements and text")
add("bullets", ["Measurement bias happens when a tool measures some people less accurately than others.",
 "A real example: pulse oximeters, the small clips that measure oxygen in your blood through your finger. A twenty twenty study in the New England Journal of Medicine found that dangerously low oxygen was missed nearly three times as often in Black patients as in white patients.",
 "The light-based sensor reads differently through darker skin. Any A I trained on those readings inherits the error.",
 "So before trusting data, ask: was every group measured with the same accuracy?"],
 ch="Measurement bias", head="Measurement bias",
 items=["Tools measure some people worse", "Pulse oximeters: low oxygen missed", "AI inherits the error", "Same accuracy for every group?"])
add("bullets", ["Label bias happens when the answers in the data are less reliable for some groups.",
 "Remember Unit 1: records of who was punished show who got caught, not who misbehaved.",
 "Or a medical label like diagnosed with a condition. If some groups see doctors less often, they're diagnosed less often, even when they're just as ill.",
 "So the label says healthy, when the truth is undiagnosed. A model trained on it learns that those groups are healthier than they are."],
 ch="Label bias", head="Label bias",
 items=["Answers less reliable for some", "Caught is not the same as did it", "Undiagnosed looks healthy", "The model learns the gap"])
add("bullets", ["Language models learn from huge amounts of text written by people, and that text contains our stereotypes.",
 "A famous twenty sixteen study found that word embeddings, the number codes for words that A I systems use, linked man to computer programmer the way they linked woman to homemaker.",
 "The model didn't decide that. It learned it from how often words appeared together in the text.",
 "Let's see how that happens, with a tiny text and a few lines of code."],
 ch="Bias in text", head="Bias in text",
 items=["Language models learn from our text", "Embeddings linked jobs to gender", "Learned from word patterns", "Let's count it ourselves"])
add("table", ["Let's put the kinds of bias from Units 1 and 2 side by side.",
 "Historical bias: the past decisions in the data were unfair, like the hiring history in Unit 1.",
 "Representation bias: some groups are missing or rare in the data, like group B in this unit's opening.",
 "Measurement bias: a tool measures some people less accurately, like the pulse oximeters.",
 "And label bias: the answers are less reliable for some groups, like caught instead of did it. One dataset can have several of these at once."],
 ch="Kinds of bias", head="Kinds of bias, side by side", cols=["Kind", "Where it comes from"], widths=[3.8, 8.4],
 rows=[["Historical", "Unfair past decisions"], ["Representation", "Groups missing or rare"], ["Measurement", "Tools less accurate for some"], ["Label", "Answers less reliable for some"]])
worked(3, "counting words", "Count which pronoun, he or she, appears\nwith each job in a short text written\nthe way a lot of older text is.", "patterns become predictions",
 ["Let's work through an example. Here's a tiny made up text, with eleven short sentences like he is an engineer, and she is a nurse.",
  "We'll count how often each job appears with he, and with she."])
code("Jobs and pronouns", ["Here's the text. Each sentence names a person by he or she, and a job.",
 "We split the text into sentences at each full stop. The first word is the pronoun, and the last word is the job.",
 "A counter adds one for each job and pronoun pair.",
 "Engineer: he three times, she never. Doctor: he twice, she once. Nurse: he once, she twice.",
 "A model trained on this text would learn that engineers are probably he, and nurses are probably she. Not because it's true, but because that's what the text said most often."],
 TEXT, ["engineer he 3  she 0", "doctor   he 2  she 1", "nurse    he 1  she 2"],
 [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [8, 9, 10]}, {"hl": [6, 7, 10]}, {"hl": [11, 12, 13], "out": 3}, {"out": 3}], ch="Jobs and pronouns", maxh=6.4)
add("table", ["Step by step.", "Engineer appeared with he three times, and with she zero times.",
 "Doctor: he twice, she once.", "Nurse: he once, she twice.",
 "The counts are the whole story. Real language models count patterns like these across billions of sentences, so the stereotypes in the text become patterns in the model."],
 ch="Step by step", head="Step by step: what the text teaches", cols=["Job", "with he", "with she"], widths=[4.4, 3.9, 3.9],
 rows=[["Engineer", "3", "0"], ["Doctor", "2", "1"], ["Nurse", "1", "2"]])
add("bullets", ["Can stereotypes in text be reduced? Yes, partly, and modern A I companies work hard on it.",
 "They filter and balance training text, and then train models further on examples of fair, careful answers.",
 "They test models with sets of prompts that differ only in a name or a pronoun, and measure whether the answers change.",
 "No method removes bias completely, which is why testing never stops. You'll use the swapped-word test yourself in the next unit."],
 ch="Reducing it", head="Reducing bias in language models",
 items=["Filter and balance text", "Train on fair examples", "Swap names and pronouns, compare", "Testing never stops"])
tips(["Result: text patterns become model patterns", "Tip: test models with swapped words", "Tip: ask who was measured how"],
 ["The result: a model learns whatever patterns its text contains, fair or not.",
  "A tip. To test a language tool, swap one word, like he for she, or one name for another, and compare the replies. You'll do this in Unit 3.",
  "Another tip. For any dataset, ask who measured what, with which tools, and whether that worked equally well for everyone."])
mistakes(["Trusting sensor data blindly", "Treating labels as truth", "Assuming text is neutral"],
 ["Three mistakes to avoid.", "First, trusting sensor data without asking whether it works equally well for everyone.",
  "Second, treating labels as the truth. A label is a record of what someone decided or measured.",
  "Third, assuming text from the internet is neutral. It reflects the people who wrote it."])
practice("A model learns 'good employee' from\nmanager ratings. What bias could be in\nthe labels?",
 "The managers' own biases: some groups may\nget lower ratings for the same work.",
 ["Your turn.", "A model learns who is a good employee from managers' ratings. What bias could be hiding in the labels?", "Pause and think.",
  "The managers' own biases. If some groups get lower ratings for the same work, the model learns those lower ratings as truth.", "That's label bias."], a_at=3)

# ---------------- Lesson 4
section(4, "Fixing It", "three ways to reduce bias",
 ["Lesson 4. Fixing it.", "Let's go back to the patients, and try three different fixes."], "Lesson 4: Fixing it")
add("table", ["Here are three common fixes for representation bias.",
 "More data: collect more examples from the smaller group. This is usually the best fix, when it's possible.",
 "Reweighting: tell the model that each example from the smaller group counts more. Here, each group B patient counts nineteen times, so both groups count equally.",
 "Better information: give the model what it was missing. Here, the healthy range depends on the group, so the model needs to know the group, just as a doctor would."],
 ch="Three fixes", head="Three fixes", cols=["Fix", "How"], widths=[3.6, 8.6],
 rows=[["More data", "Collect more from the small group"], ["Reweighting", "Small group's examples count more"], ["Better information", "Give the model what it needs"]])
add("bullets", ["Wait. In Unit 1, we said the group can be the problem. Now we're giving it to the model as the fix?",
 "Both are true, and the difference matters. In hiring, the group shouldn't affect whether someone can do the job, so using it is unfair, and often illegal.",
 "In medicine, the group can genuinely change what's normal, like reference ranges for some blood tests. Ignoring it can be the unfair choice.",
 "So the question is never just is the group used? It's: is it used for a real reason, and does it make the results better for everyone? You find out by testing."],
 ch="Using the group?", head="When is using the group fair?",
 items=["Unit 1 vs Unit 2", "Hiring: group shouldn't matter", "Medicine: normal ranges can differ", "Real reason? Better for all? Test"])
add("table", ["Fixes can be applied at three different points.",
 "Before training: fix the data. Collect more examples, correct wrong labels, or remove a biased measurement.",
 "During training: change how the model learns, for example with weights, or with rules that limit how differently it can treat groups.",
 "After training: change how the results are used, for example with a human review for borderline cases, or separate thresholds that are checked and justified."],
 ch="When to fix", head="Before, during, or after training", cols=["When", "Example fixes"], widths=[3.6, 8.6],
 rows=[["Before", "More data, fix labels"], ["During", "Weights, fairness limits"], ["After", "Human review, checked thresholds"]])
worked(4, "three models", "Train the plain model, a reweighted\nmodel, and a model that knows the group.\nCompare accuracy for A and B.", "which fix works best?",
 ["Let's work through an example. We'll train three versions of the model, and compare each one's accuracy for group A and group B.",
  "We can't collect new data in this example, so we'll test the other two fixes against the plain model."])
code("Three fixes", ["First, the setup. XB adds the group as a second column. And w gives each group B patient a weight of nineteen, and each group A patient a weight of one.",
 "Score tests a model and returns its accuracy for each group.",
 "T makes a fresh decision tree each time, so every model starts from scratch.",
 "Then three models. Plain: group A one hundred percent, group B fifty three percent.",
 "Weighted: group A drops to eighty five percent, and group B rises to ninety one percent. Fairer, but the model is now worse for group A.",
 "With the group: group A one hundred percent, and group B ninety nine percent. The model finally has what it needs to learn both healthy ranges."],
 FIX, ["plain      A 100%  B 53%", "weighted   A 85%  B 91%", "with group A 100%  B 99%"],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4, 5]}, {"hl": [6, 7]}, {"hl": [8], "out": 1}, {"hl": [9, 10], "out": 2}, {"hl": [11, 12], "out": 3}], ch="Three fixes", pre=DATA, maxh=6.4)
add("table", ["Step by step.", "Plain: perfect for A, a coin flip for B.",
 "Weighted: better for B, but now worse for A. Reweighting moved the error around, instead of removing it.",
 "With the group: excellent for both. Here, the real fix was giving the model the information it was missing, not hiding it."],
 ch="Step by step", head="Step by step: three fixes compared", cols=["Model", "Group A", "Group B"], widths=[5.0, 3.6, 3.6],
 rows=[["Plain", "100%", "53%"], ["Weighted", "85%", "91%"], ["With group", "100%", "99%"]])
add("bullets", ["Notice something about the fixes: improving group B with reweighting cost group A some accuracy.",
 "That's common. Fairness fixes often involve trade-offs, and the right balance isn't a purely technical question.",
 "It depends on the stakes. A missed medical case is worse than a wasted check, so you might accept more false alarms to miss fewer real cases.",
 "These choices should be made openly, by people who understand both the numbers and the people affected, and written down so others can question them."],
 ch="Trade-offs", head="Fairness involves trade-offs",
 items=["Helping B cost A some accuracy", "Not purely technical", "Depends on the stakes", "Decide openly, write it down"])
tips(["Result: the right fix depends on the cause", "Tip: understand the cause first", "Tip: test every fix by group"],
 ["The result: three fixes, three very different outcomes. The best one matched the real cause of the problem.",
  "A tip. Before fixing bias, find its cause. Missing data, unfair labels, and missing information each need a different fix.",
  "Another tip. Test every fix by group, every time. A fix that helps one group can quietly hurt another."])
mistakes(["One fix for every problem", "Fixing without re-testing", "Forgetting the law and context"],
 ["Three mistakes to avoid.", "First, using the same fix for every problem. Reweighting can't add information that isn't there.",
  "Second, applying a fix and not testing again by group.",
  "Third, forgetting the context. Using a group can be right in medicine and wrong, or illegal, in hiring or lending."])
practice("Reweighting raised group B to 91% but\ndropped A to 85%. Is that a good result?",
 "Better than before for B, but not ideal:\nlook for the cause and a fix for both.",
 ["Your turn.", "Reweighting raised group B to ninety one percent, but dropped group A to eighty five percent. Is that a good result?", "Pause and think.",
  "It's fairer than the plain model, but it's not ideal. The error moved from one group to another. Better to find the real cause, and a fix that works for both.", "Here, that was the missing information."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "a data report",
 ["Now, let's put the whole unit together.", "We'll write a report that tests any model on every group, and flags the ones it fails."], "The whole unit: a data report")
add("bullets", ["Here's the plan. We write a function called report.",
 "For each group, it prints how many people are in the test data, and the model's accuracy for that group.",
 "If the accuracy for a group is below ninety percent, it adds a flag: check.",
 "And this time, we test on a new, balanced test set: one thousand people from each group. Then we run the report on the plain model, and on the model that knows the group."],
 ch="The plan", head="The plan: a data report",
 items=["One function: report()", "Count and accuracy per group", "Below 90%: flag it", "A balanced test set"])
code("The report: the code", ["Here's the function. First, the model predicts for every person in the test data.",
 "Then, for each group, s marks the people in that group, and the accuracy is the share of them the model got right.",
 "The report prints the group, its size, and the accuracy, and adds an arrow and the word check when the accuracy is below ninety percent."],
 REPORT, [], [{"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6, 7, 8]}], ch="The report: the code", pre=DATA + FIX[:8])
code("The report: the results", ["We make a new balanced test set, with one thousand people in each group, using a different random seed.",
 "We train the plain model, and the model that knows the group.",
 "The plain model: group A, accuracy one point zero. Group B, accuracy zero point four eight, flagged check. On a balanced test, the problem can't hide.",
 "With group information: group A one point zero, and group B zero point nine nine. No flags. The report shows the problem, and proves the fix."],
 ["# report() and T() as before"] + RUN, ["Plain model:", "A: n=1000  acc=1.00", "B: n=1000  acc=0.48  <- CHECK", "With group info:", "A: n=1000  acc=1.00", "B: n=1000  acc=0.99"],
 [{"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6], "out": 3}, {"hl": [7, 8], "out": 6}], ch="The report: the results", pre=DATA + FIX[:8] + REPORT)
add("table", ["Let's read the results together.", "The plain model is perfect for group A, and fails more than half of group B, so the report flags it.",
 "The model with group information scores one point zero and zero point nine nine, with no flags.",
 "Notice that the balanced test set made the problem impossible to miss. With one thousand people in group B, a fifty percent failure rate shows up immediately."],
 ch="Reading the results", head="Reading the results", cols=["Model", "Group A", "Group B", "Flag"], widths=[4.0, 2.6, 2.6, 3.0],
 rows=[["Plain", "1.00", "0.48", "CHECK"], ["With group info", "1.00", "0.99", "none"]])
add("bullets", ["Why does a balanced test set matter so much?",
 "With only one hundred people from group B, the test result for group B is based on very few examples, so it can jump around by chance.",
 "With one thousand from each group, every group's result is based on plenty of examples, so you can trust the comparison.",
 "If you can't collect a big test set for a small group, at least say how many people its result is based on. A result from twenty people is a hint, not a proof."],
 ch="Balanced tests", head="Why a balanced test set?",
 items=["Small groups give shaky results", "Plenty of examples per group", "Then you can compare fairly", "Always report the size"])
add("bullets", ["A model that's fair today can become unfair later.",
 "The people using a service change. A new hospital joins, with patients from different backgrounds. Or a sensor is replaced with a different model.",
 "When the data a model sees drifts away from the data it learned from, its results can drift too, and often for one group first.",
 "So run reports like this one regularly, not just once before launch. A dashboard that shows each group's results every month is a simple, powerful safety net."],
 ch="Keep checking", head="Fair today, unfair tomorrow?",
 items=["Users and tools change", "Data drifts from training data", "Results drift, often for one group", "Report every month"])
add("bullets", ["How could you take this further?",
 "Add the size warning: flag any group with fewer than one hundred people in the test set.",
 "Report more than accuracy, like how often each group is wrongly told it's healthy.",
 "And run the report on more than two groups. In the next unit, you'll learn the main ways to define fairness, and test a model against each of them."],
 ch="Going further", head="Going further",
 items=["Flag small test groups", "Missed cases per group", "More than two groups", "Next: defining fairness"])
add("bullets", ["Who should see a report like this?",
 "The people building the model, so they can fix problems early.",
 "The people deciding whether to use it, like a hospital board, so they know its limits before they say yes.",
 "And, where possible, the public, especially the groups the model affects. Publishing results by group builds trust, and invites others to spot what you missed."],
 ch="Who sees it", head="Who should see the report?",
 items=["The builders", "The people deciding to use it", "The groups it affects", "Openness builds trust"])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Count who is in the data before you train, and compare with the real population.",
 "An overall score can hide a failing group, so always report every group separately.",
 "Measurements, labels and text can all carry bias before any model sees them.",
 "Match the fix to the cause: more data, reweighting, or better information.",
 "And test on a balanced test set, so no group's problems can hide."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["Count the groups", "Report every group", "Measurements, labels, text", "Match fix to cause", "Balanced test sets"])
practice("Your model scores 99% overall on a test\nset with 3 people from group D. What\ndo you do?",
 "Get more group D test data; 3 people\ncan't tell you how well it works for D.",
 ["One last question.", "Your model scores ninety nine percent overall, but the test set has only three people from group D. What do you do?", "Pause and think.",
  "Collect more test data from group D. Three people can't tell you how well the model works for that group, whatever the overall score says.", "Then run the report again."], a_at=3)
add("outro", ["That's Unit 2. You can now count who is in a dataset, split a score by group, spot measurement, label and text bias, and choose a fix that matches the cause.",
 "Try it yourself: change the group B training size from one hundred to one thousand, and watch the plain model's score for group B.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 3, fairness: the main ways to define it, and how to test a model against each one. See you there."], next="Next: Unit 3, Fairness: Testing a Model on Different Groups")

load_api(S, META["slug"])
if __name__ == "__main__": main(S, META)
