from eth_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, main, BASE
META = dict(
 slug="eth_u5", course=COURSE, unit_no=5, unit=UNITS[4],
 units=UNITS,
 title="Why Did the AI Say No? Explainable AI in Python | AI Ethics and Safety Unit 5",
 summary="A loan model refuses Sam, and nobody at the bank can say why. In this unit you learn how to open up a model's decisions. You compare a glass-box decision tree you can read with a black-box random forest, measure which inputs matter most with permutation importance, and explain one person's decision with what-if tests and the smallest change that would flip it. Then you build plain-language reason codes from a logistic regression, the kind of explanation lenders are required to give, and use them to catch a model that refuses people because of where they live. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with an explanation report that compares models, writes reason letters, flags a proxy and tests a fix. Every program shown was run, and the output on screen is real.",
 prev="AI Ethics and Safety in Practice, Unit 4: Privacy: Personal Data and Anonymising", next="AI Ethics and Safety in Practice, Unit 6: AI Mistakes, Hallucinations and Misinformation",
 tags="explainable AI, XAI, feature importance, permutation importance, counterfactual explanation, reason codes, interpretable machine learning, logistic regression, decision tree, AI ethics, responsible AI, Sigma AI Academy",
 thumb=("AI ETHICS  ·  UNIT 5", 'WHY DID', 'AI SAY NO?', 'explainable AI'),
 hashtags="#AI #ExplainableAI #AIEthics",
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); k.setdefault("stack", True); _code(*a, **k)
APPS = ["import numpy as np, pandas as pd",
 "rng = np.random.default_rng(5)",
 "n = 2000",
 "df = pd.DataFrame({",
 "  'income': rng.normal(40, 12, n).round(),",
 "  'debt': rng.normal(15, 8, n).clip(0)",
 "          .round(),",
 "  'years_job': rng.integers(0, 20, n),",
 "  'area': rng.integers(1, 9, n)})",
 "# the past decisions the model learns from",
 "z = (0.08 * df.income - 0.15 * df.debt",
 "     + 0.1 * df.years_job",
 "     - 0.4 * (df.area > 6)",
 "     - 1.3 + rng.normal(0, 0.8, n))",
 "df['approved'] = z > 0",
 "X = df.drop(columns='approved')",
 "y = df.approved"]
FIT = ["from sklearn.ensemble import (",
 "    RandomForestClassifier)",
 "m = RandomForestClassifier(random_state=0)",
 "m.fit(X, y)"]
SAM = ["sam = pd.DataFrame([{'income': 38, 'debt': 22,",
 "    'years_job': 2, 'area': 7}])"]
HOOK = ['print("approve Sam?", m.predict(sam)[0])',
 'print("chance:", m.predict_proba(sam)[0, 1])']
TREE = ["from sklearn.tree import (",
 "    DecisionTreeClassifier, export_text)",
 "t = DecisionTreeClassifier(max_depth=2,",
 "                           random_state=0)",
 "t.fit(X, y)",
 'print("accuracy:", round(t.score(X, y), 2))',
 "print(export_text(t, feature_names=list(X)))"]
ACC = ['print("forest accuracy:",',
 "      round(m.score(X, y), 2))"]
PERM = ["from sklearn.inspection import (",
 "    permutation_importance)",
 "r = permutation_importance(m, X, y,",
 "        n_repeats=5, random_state=0)",
 "imp = pd.Series(r.importances_mean, list(X))",
 "print(imp.sort_values(ascending=False)",
 "      .round(3).to_string())"]
AREA = ["rate = df.groupby(df.area > 6).approved.mean()",
 'print("approval rate by area:")',
 "print(rate.round(2).to_string())"]
WHATIF = ["for col, new in [('debt', 12), ('income', 50),",
 "        ('years_job', 6), ('area', 3)]:",
 "    alt = sam.assign(**{col: new})",
 "    p = m.predict_proba(alt)[0, 1]",
 '    print(f"{col:9} -> {new:2}: {p:.2f}")']
CF = ["def smallest_change(person, col, step):",
 "    alt = person.copy()",
 "    for i in range(1, 40):",
 "        alt[col] = person[col] + i * step",
 "        if m.predict(alt)[0]:",
 "            return alt[col].iloc[0]",
 "    return None",
 'print("debt down to:",',
 '      smallest_change(sam, "debt", -1))',
 'print("income up to:",',
 '      smallest_change(sam, "income", 1))']
LOCAL = ["med = X.median()",
 "base = m.predict_proba(sam)[0, 1]",
 'print(f"Sam: {base:.2f}")',
 "for col in X:",
 "    alt = sam.assign(**{col: med[col]})",
 "    p = m.predict_proba(alt)[0, 1]",
 '    print(f"typical {col:9}: {p - base:+.2f}")']
LOGI = ["from sklearn.linear_model import (",
 "    LogisticRegression)",
 "lr = LogisticRegression(max_iter=1000)",
 "lr.fit(X, y)",
 "w = pd.Series(lr.coef_[0], list(X))",
 "print(w.round(2).to_string())"]
REASON = ["def reasons(person, top=2):",
 "    pts = w * (person.iloc[0] - med)",
 "    pts = pts[pts < -0.3].sort_values()",
 "    return list(pts.index[:top])"]
LETTER = ["why = {'debt': 'high debt',",
 "       'income': 'low income',",
 "       'years_job': 'short time in job',",
 "       'area': 'WHERE YOU LIVE'}",
 "people = pd.DataFrame([",
 "  [38, 22, 2, 7], [25, 10, 1, 2],",
 "  [40, 16, 7, 8]], columns=list(X),",
 "  index=['Sam', 'Lee', 'Kim'])",
 "for name in people.index:",
 "    p = people.loc[[name]]",
 "    if not lr.predict(p)[0]:",
 "        rs = reasons(p)",
 '        print(name, "refused:",',
 '              "; ".join(why[c] for c in rs))',
 "        if 'area' in rs:",
 '            print("  CHECK: uses area")']
MED = ["med = X.median()"]
SPLIT = ["from sklearn.model_selection import (",
 "    train_test_split)",
 "Xa, Xb, ya, yb = train_test_split(X, y,",
 "    test_size=0.3, random_state=0)",
 "for name, mod in [('forest', m),",
 "                  ('logistic', lr)]:",
 "    mod.fit(Xa, ya)",
 '    print(f"{name:8} test accuracy:",',
 "          round(mod.score(Xb, yb), 2))"]
DROP = ["X2 = X.drop(columns='area')",
 "lr2 = LogisticRegression(max_iter=1000)",
 "lr2.fit(X2, y)",
 "kim = people.loc[['Kim']]",
 'print("Kim, old model:", lr.predict(kim)[0])',
 'kim2 = kim.drop(columns="area")',
 'print("Kim, no area:  ", lr2.predict(kim2)[0])']
SHOW = ["print(df.head(3).to_string(index=False))"]
SAMR = ['print("Sam:", reasons(sam))']

# ---------------- Hook + intro
code("Refused, but why?", ["Sam applies for a loan. Income thirty eight thousand, debts of twenty two thousand, two years in the job, and living in area seven.",
 "The bank's model is a random forest, trained on two thousand past decisions. It says no. Sam's chance of approval is just zero point zero one.",
 "Sam asks the obvious question: why? And nobody at the bank can answer. The forest is a hundred trees, with thousands of rules between them.",
 "By the end of this video, you'll be able to answer Sam. You'll find which inputs the model relies on, what Sam could change, and whether the model is using something it shouldn't."],
 ["# 2,000 past decisions; forest model m"] + SAM + HOOK, ["approve Sam? False", "chance: 0.01"],
 [{"hl": [1, 2]}, {"hl": [3, 4], "out": 2}, {"out": 2}, {"out": 2}], ch="Refused, but why?", pre=APPS + FIT)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is AI Ethics and Safety in Practice, Unit 5: explainability, why did the model decide that?",
 "First, you'll compare a model you can read, a small decision tree, with a black box, a random forest.",
 "Then you'll measure which inputs a model relies on most, across all its decisions.",
 "Next, you'll explain one person's decision with what if tests, and find the smallest change that would flip it.",
 "And finally, you'll turn a model's working into plain reasons that a person can understand and act on.",
 "After each lesson, we work through an example together, step by step, with real code and real output."],
 ch="Introduction", course=COURSE, unit="Unit 5: Explainability: Why Did the Model Decide That?",
 topics=["1  Glass box or black box", "2  What matters most?", "3  Why this decision?", "4  Reasons people can use"], at=[2, 3, 4, 5])

# ---------------- Lesson 1
section(1, "Glass Box or Black Box", "models you can read",
 ["Lesson 1. Glass box or black box.", "Some models can be read like a set of rules. Others can't, and that changes how you explain them."], "Lesson 1: Glass box or black box")
add("bullets", ["Why do explanations matter? First, for the people affected. Someone refused a loan, a job or a benefit deserves to know why, and what they could do about it.",
 "Second, for the people building the model. An explanation can show that a model is relying on something wrong, like a proxy for a protected group.",
 "Third, for trust. Doctors, judges and bank staff shouldn't follow a score they can't question.",
 "And fourth, the law. In the United States, lenders must give specific reasons when they refuse credit. In Europe, the G D P R gives people the right to meaningful information about automated decisions."],
 ch="Why explain?", head="Why explanations matter",
 items=["The person affected", "Catching wrong reasons", "Trust and challenge", "The law requires it"])
add("table", ["Models sit on a range, from glass box to black box.",
 "A glass box model can be read directly. A small decision tree is a set of if then rules. A linear or logistic regression is one weight for each input.",
 "A black box model is too big to read. A random forest has hundreds of trees. A neural network has millions of weights.",
 "Black boxes are often a little more accurate, but not always. And when they are, we need extra tools to explain them, which is what lessons two and three are about."],
 ch="Glass box, black box", head="Glass box or black box?", cols=["Model", "Kind", "How to read it"], widths=[3.8, 2.8, 5.6],
 rows=[["Small tree", "Glass", "If-then rules"], ["Logistic regression", "Glass", "One weight per input"], ["Random forest", "Black", "Hundreds of trees"], ["Neural network", "Black", "Millions of weights"]])
add("bullets", ["Here's a real example of why reading a model matters. In the nineteen nineties, researchers built models to predict which pneumonia patients were at low risk of dying, so they could be sent home.",
 "A readable rule model learned something shocking: patients with asthma were at lower risk.",
 "That was true in the data, but only because asthma patients were sent straight to intensive care, and the extra care saved them.",
 "A black box would have learned the same pattern, silently. Because the rule could be read, doctors caught it before it sent asthma patients home."],
 ch="The asthma rule", head="A real case: the asthma rule",
 items=["Model: who is safe to send home?", "Learned: asthma = lower risk", "Because asthma meant intensive care", "Readable, so it was caught"])
worked(1, "a tree you can read", "Train a decision tree with only two\nlevels on the loan data, print its rules,\nand compare its accuracy.", "small enough to read",
 ["Let's work through an example. We'll look at the loan data, then train a tiny decision tree that we can read from top to bottom.",
  "Then we'll compare it with the random forest."])
code("The loan data", ["Here's the data: two thousand past applicants. Income and debt, in thousands, years in the job, and an area number from one to eight.",
 "Approved is the past decision. It came from the applicant's finances, plus a penalty for living in areas seven or eight. Keep that penalty in mind. It's the kind of unfairness explanations can catch.",
 "Here are the first three rows. The third applicant, with a low debt and fourteen years in the job, was approved."],
 APPS + SHOW, [" income  debt  years_job  area  approved", "   30.0  23.0          3     2     False", "   24.0  11.0          5     1     False", "   37.0   1.0         14     3      True"],
 [{"hl": [3, 4, 5, 6, 7, 8]}, {"hl": [9, 10, 11, 12, 13, 14]}, {"hl": [17], "out": 4}], ch="The loan data", maxh=6.2)
code("A tree you can read", ["We train a decision tree with a maximum depth of two. That means at most two questions before a decision.",
 "Its accuracy on this data is zero point seven seven.",
 "And here are its rules. First: is the debt nineteen and a half thousand or less?",
 "If so, it checks income. Above thirty two and a half thousand, approve. If the debt is higher, the income needs to be above forty three and a half thousand. Anyone can read that, and check it."],
 ["# df, X, y as before"] + TREE, ["accuracy: 0.77", "|--- debt <= 19.50", "|   |--- income <= 32.50", "|   |   |--- class: False", "|   |--- income >  32.50", "|   |   |--- class: True", "|--- debt >  19.50", "|   |--- income <= 43.50", "|   |   |--- class: False", "|   |--- income >  43.50", "|   |   |--- class: True"],
 [{"hl": [3, 4, 5]}, {"hl": [6], "out": 1}, {"hl": [7], "out": 2}, {"out": 11}], ch="A tree you can read", pre=APPS, maxh=6.4)
add("table", ["Step by step.", "The tiny tree asks only about debt and income, and gets seventy seven percent right.",
 "The forest, measured on the same data it learned from, gets every single case right. But that's partly memorising, as you saw in Unit 4. We'll measure both fairly, on new data, in the whole unit example.",
 "The trade is clear. The tree is easy to explain but misses things. The forest catches more, but nobody can read it."],
 ch="Step by step", head="Step by step: tree vs forest", cols=["Model", "Accuracy", "Readable?"], widths=[4.4, 3.9, 3.9],
 rows=[["Tree, depth 2", "0.77", "Yes, 4 rules"], ["Forest, 100 trees", "1.0 (on its own data)", "No"]])
tips(["Result: 4 readable rules, 77% right", "Tip: try a glass box first", "Tip: read the rules for surprises"],
 ["The result: four rules that anyone can check, and they get seventy seven percent of the decisions right.",
  "A tip. Always try a glass box model first. If it's nearly as accurate as a black box, the glass box is usually the better choice for decisions about people.",
  "Another tip. Read the rules and look for surprises, like the asthma rule. A surprise is either a discovery or a bug."])
mistakes(["Assuming black box is always better", "Scoring on training data", "Never reading the model"],
 ["Three mistakes to avoid.", "First, assuming a black box is always more accurate. Often the difference is tiny.",
  "Second, comparing models on the data they learned from. Always use new data, or the model that memorises best wins.",
  "Third, never looking inside a model at all. Even with a black box, you can and should explain it."])
practice("A tree rule says: 'debt <= 19.5 and\nincome > 32.5: approve'. Debt 18,\nincome 30. What happens?",
 "Refused. The debt is low enough, but\nthe income is not above 32.5.",
 ["Your turn.", "A tree rule says: if debt is nineteen and a half or less, and income is above thirty two and a half, approve. An applicant has a debt of eighteen and an income of thirty. What happens?", "Pause and think.",
  "Refused. The debt is low enough, but the income isn't above thirty two and a half.", "With a glass box, you can explain that in one sentence."], a_at=3)

# ---------------- Lesson 2
section(2, "What Matters Most?", "permutation importance",
 ["Lesson 2. What matters most?", "Even if we can't read a black box, we can measure which inputs it depends on."], "Lesson 2: What matters most?")
add("bullets", ["Here's a clever trick called permutation importance. Take one column, like debt, and shuffle it, so every applicant gets someone else's debt.",
 "Then measure the model's accuracy again. If accuracy drops a lot, the model was relying on that column. If it barely changes, the column didn't matter much.",
 "Repeat for each column, a few times each, and you get a ranking of the inputs.",
 "This works for any model, glass or black, because it only needs the model's answers. That's called a model agnostic method."],
 ch="Permutation importance", head="Permutation importance",
 items=["Shuffle one column", "Measure the drop in accuracy", "Repeat for every column", "Works for any model"])
worked(2, "ranking the inputs", "Measure the permutation importance of\nincome, debt, years in the job and area\nfor the forest.", "shuffle and measure",
 ["Let's work through an example. We'll shuffle each of the four columns, five times each, and measure how much the forest's accuracy drops.",
  "Then we'll look closely at one input that shouldn't be there."])
code("What matters most?", ["Scikit learn has permutation importance built in. We pass the model, the data, and the answers.",
 "n repeats is five, so each column is shuffled five times, and the drops are averaged.",
 "We put the average drops in a series, with the column names, and sort them.",
 "Debt matters most: shuffling it drops accuracy by zero point three two. Then income, zero point two six, and years in the job, zero point one seven.",
 "And area: zero point one. Shuffling where people live costs the model ten points of accuracy. The model relies on area."],
 ["# df, X, y, forest m as before"] + PERM, ["debt         0.320", "income       0.259", "years_job    0.168", "area         0.095"],
 [{"hl": [1, 2, 3]}, {"hl": [4]}, {"hl": [5, 6, 7]}, {"out": 3}, {"out": 4}], ch="What matters most?", pre=APPS + FIT)
code("Why does area matter?", ["Let's look at area directly. We group the applicants by whether they live in area seven or eight, and find the approval rate in the past decisions.",
 "Outside areas seven and eight: sixty three percent approved.",
 "Inside them: fifty four percent. The model learned this from the past decisions, and it's repeating it."],
 ["# df as before"] + AREA, ["approval rate by area:", "area", "False    0.63", "True     0.54"],
 [{"hl": [1, 2]}, {"hl": [3], "out": 3}, {"out": 4}], ch="Why does area matter?", pre=APPS)
add("table", ["Step by step.", "Debt, income and years in the job are the top three. That's what a lender would expect.",
 "Area is fourth, but it still matters. And it's a warning sign. As you saw in Unit 2, where people live can be a proxy for ethnicity or income.",
 "The explanation didn't prove the model is unfair, but it told us exactly where to look."],
 ch="Step by step", head="Step by step: importance", cols=["Input", "Drop", "Expected?"], widths=[4.4, 3.4, 4.4],
 rows=[["debt", "0.32", "Yes"], ["income", "0.26", "Yes"], ["years_job", "0.17", "Yes"], ["area", "0.10", "Warning sign"]])
tips(["Result: area costs 10 points", "Tip: question every surprise", "Tip: measure on new data too"],
 ["The result: the model depends mostly on finances, but where people live costs it ten points of accuracy.",
  "A tip. For each input in the ranking, ask: should a fair decision depend on this? If not, investigate.",
  "Another tip. Measure importance on new data as well as training data, so you see what the model uses for real predictions."])
mistakes(["Reading importance as cause", "Missing linked columns", "Trusting one run"],
 ["Three mistakes to avoid.", "First, reading importance as cause. It tells you what the model uses, not what causes people to repay.",
  "Second, missing linked columns. If two columns carry the same information, shuffling one barely matters, because the model still has the other. Both can look unimportant.",
  "Third, trusting a single shuffle. Repeat it several times, and look at the spread."])
practice("Shuffling 'age' drops accuracy from\n0.85 to 0.85. What does that tell you?",
 "The model barely uses age (unless\nanother column carries the same info).",
 ["Your turn.", "You shuffle the age column, and accuracy stays at zero point eight five. What does that tell you?", "Pause and think.",
  "The model barely uses age, unless another column carries the same information, like years since leaving school.", "Importance tells you what the model uses."], a_at=3)

# ---------------- Lesson 3
section(3, "Why This Decision?", "what-if and counterfactuals",
 ["Lesson 3. Why this decision?", "Importance explains the model in general. Now let's explain one decision, for one person: Sam."], "Lesson 3: Why this decision?")
add("bullets", ["A local explanation answers: why did the model decide this for this person?",
 "The simplest method is a what if test. Change one of Sam's inputs, keep the others the same, and see how the model's answer moves.",
 "A counterfactual goes one step further. It asks: what's the smallest change that would flip the decision? For Sam, that's the most useful answer of all, because it says what to do next.",
 "Popular tools like LIME and SHAP build on the same idea, by testing many small changes and adding up the effects."],
 ch="Local explanations", head="Explaining one decision",
 items=["Why this person?", "What-if: change one input", "Counterfactual: smallest flip", "LIME and SHAP: the same idea"])
add("bullets", ["Local explanations work for images too. A saliency map colours in the pixels that changed the model's answer the most.",
 "In a well known study from twenty sixteen, researchers trained a model to tell huskies from wolves. It seemed accurate, until they explained it.",
 "The saliency maps showed the model was looking at the background, not the animal. Most wolf photos had snow in them, so the model had learned: snow means wolf.",
 "An explanation of single decisions caught a shortcut that the accuracy score had hidden. That's the same job explanations do for loans."],
 ch="Explaining images", head="Explaining images",
 items=["Saliency: which pixels mattered", "Huskies vs wolves, 2016", "It was looking at the snow", "Explanations catch shortcuts"])
worked(3, "explaining Sam", "Test four what-ifs for Sam, then find\nthe smallest change in debt or income\nthat gets a yes.", "change one thing at a time",
 ["Let's work through an example. We'll change Sam's inputs one at a time, and watch the chance of approval.",
  "Then we'll search for the smallest change that flips the decision."])
code("What if...?", ["For each pair of a column and a new value, we make a copy of Sam with just that one value changed. Assign with two stars does that.",
 "Then we ask the forest for the chance of approval.",
 "If Sam's debt were twelve thousand instead of twenty two: zero point seven one. That's a yes.",
 "Income of fifty thousand: zero point two. Six years in the job: zero point zero two.",
 "And living in area three instead of seven: zero point zero seven. Debt is the big one for Sam."],
 ["# forest m and sam as before"] + WHATIF, ["debt      -> 12: 0.71", "income    -> 50: 0.20", "years_job ->  6: 0.02", "area      ->  3: 0.07"],
 [{"hl": [1, 2, 3]}, {"hl": [4]}, {"hl": [5], "out": 1}, {"out": 3}, {"out": 4}], ch="What if...?", pre=APPS + FIT + SAM)
code("The smallest change", ["Smallest change takes a person, a column and a step. It changes the column one step at a time, up to thirty nine steps.",
 "As soon as the model says yes, it returns the new value. If nothing works, it returns None.",
 "For Sam's debt, we step down by one thousand at a time. For income, up by one thousand.",
 "The answers: Sam would be approved with debts of thirteen thousand, or with an income of sixty six thousand.",
 "That's an explanation Sam can act on. Paying down nine thousand of debt is a realistic goal. Earning twenty eight thousand more probably isn't."],
 ["# forest m and sam as before"] + CF, ["debt down to: 13", "income up to: 66"],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5, 6, 7]}, {"hl": [8, 9, 10, 11]}, {"out": 2}, {"out": 2}], ch="The smallest change", pre=APPS + FIT + SAM)
add("table", ["Step by step.", "The what if tests showed that debt moves Sam's chance the most, from zero point zero one up to zero point seven one.",
 "The counterfactuals turned that into two clear options: debts down to thirteen thousand, or income up to sixty six thousand.",
 "And notice, moving to area three would only help a little for Sam. But for someone closer to the line, area could decide the result. We'll find that person in the whole unit."],
 ch="Step by step", head="Step by step: explaining Sam", cols=["Change", "Chance of yes"], widths=[6.1, 6.1],
 rows=[["None (Sam now)", "0.01"], ["Debt 22 → 12", "0.71"], ["Income 38 → 50", "0.20"], ["Smallest flip", "Debt 13, or income 66"]])
tips(["Result: debt is Sam's way to a yes", "Tip: only suggest changes people can make", "Tip: check changes together"],
 ["The result: Sam has a clear answer. Pay down nine thousand of debt, and the model would say yes.",
  "A tip. Only suggest changes that people can actually make. Never tell someone to change their age, or where they were born.",
  "Another tip. Real people change several things at once. Test combinations too, like a little less debt and a little more income."])
mistakes(["Changing things people can't change", "Explaining a different model", "Treating it as a promise"],
 ["Three mistakes to avoid.", "First, suggesting changes that are impossible, or unfair to ask for, like moving house.",
  "Second, explaining a different model from the one that made the decision. The explanation must come from the real model.",
  "Third, treating a counterfactual as a promise. If the model is retrained, the line can move."])
practice("Raising Sam's years in the job from 2\nto 6 gives 0.02. Is that a good tip\nfor Sam?",
 "No. It barely moves the chance.\nFocus on debt instead.",
 ["Your turn.", "Raising Sam's years in the job from two to six only moves the chance of approval to zero point zero two. Is waiting four years a good tip for Sam?", "Pause and think.",
  "No. It barely moves the chance, and it takes four years. Focus on debt instead.", "Good explanations point to the change that matters most."], a_at=3)

# ---------------- Lesson 4
section(4, "Reasons People Can Use", "reason codes",
 ["Lesson 4. Reasons people can use.", "An explanation is only useful if the person can understand it, so let's turn numbers into plain words."], "Lesson 4: Reasons people can use")
add("bullets", ["When a lender refuses credit in the United States, it has to send a letter with the main reasons, like your debt is too high compared with your income. These are often called reason codes.",
 "Reason codes need a model whose working can be split up, input by input. A logistic regression is perfect for that.",
 "Each input gets a weight. For one person, the input's effect is the weight times how far the person is from a typical applicant.",
 "The inputs that pull the score down the most become the reasons. Here, typical means the median applicant."],
 ch="Reason codes", head="Reason codes",
 items=["Lenders must give reasons", "Need a model you can split up", "Effect = weight × distance", "Biggest pulls down = reasons"])
add("table", ["Different people need different explanations.",
 "The person affected needs a few plain reasons, and what they could change.",
 "Staff who use the model, like a loan officer, need to know when to trust the score, and when to look closer.",
 "And auditors and regulators need the whole picture: what data the model learned from, which inputs it uses, how it was tested, and how it treats different groups. One explanation rarely fits everyone."],
 ch="Who needs what?", head="Who needs which explanation?", cols=["Who", "Needs"], widths=[3.8, 8.4],
 rows=[["Person affected", "Plain reasons, and what to change"], ["Staff", "When to trust, when to check"], ["Auditor, regulator", "Data, inputs, tests, groups"]])
worked(4, "reasons for Sam", "Fit a logistic regression, read its\nweights, and find the top two reasons\nthat Sam was refused.", "weight times distance",
 ["Let's work through an example. We'll fit a logistic regression on the same data, and read one weight for each input.",
  "Then we'll write a reasons function, and use it on Sam."])
code("The weights", ["We fit a logistic regression on the same four inputs.",
 "Coef gives one weight per input. We put them in a series called w.",
 "Income: plus zero point one seven, so more income helps. Debt: minus zero point three one, so more debt hurts. Years in the job: plus zero point two.",
 "And area: minus zero point one five. The higher the area number, the lower the score. The glass box shows the area penalty openly, right there in the weights."],
 ["# df, X, y as before"] + LOGI, ["income       0.17", "debt        -0.31", "years_job    0.20", "area        -0.15"],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5, 6]}, {"hl": [6], "out": 3}, {"out": 4}], ch="The weights", pre=APPS + MED)
code("Sam's reasons", ["The reasons function multiplies each weight by how far the person is from the median applicant. Those are the points each input adds or removes.",
 "It keeps only inputs that pull the score down by more than zero point three points, sorted from the biggest pull down.",
 "And it returns the top two.",
 "For Sam: debt, and years in the job. Sam's debt of twenty two thousand is well above the typical fifteen, and two years in the job is well below the typical nine."],
 ["# lr, w and med as before"] + REASON + SAMR, ["Sam: ['debt', 'years_job']"],
 [{"hl": [1, 2]}, {"hl": [3]}, {"hl": [4]}, {"hl": [5], "out": 1}], ch="Sam's reasons", pre=APPS + SAM + MED + LOGI[:-1])
add("table", ["Step by step.", "Debt's weight is minus zero point three one, and Sam is seven thousand above the median. That's about minus two points.",
 "Years in the job: plus zero point two, and Sam is seven years below the median. That's about minus one and a half points.",
 "Both pull down by more than zero point three, so they're Sam's two reasons. Area pulls down by less, because seven is only three above the median of four."],
 ch="Step by step", head="Step by step: Sam's reasons", cols=["Input", "Weight × distance", "Points"], widths=[3.4, 5.4, 3.4],
 rows=[["debt", "-0.31 × (22 - 15)", "-2.2"], ["years_job", "0.20 × (2 - 9)", "-1.4"], ["area", "-0.15 × (7 - 4)", "-0.45"], ["income", "0.17 × (38 - 41)", "-0.5"]])
add("bullets", ["Wait. Area and income pull Sam down by zero point four five and zero point five points, so why aren't they reasons?",
 "Because we only return the top two. Real lenders usually give up to four reasons, and a fair report should show any reason that's large, especially a sensitive one.",
 "And there's a bigger question. Should area be in the model at all? An explanation makes that question visible.",
 "Explanations of chat tools are harder. If you ask a chat model why it gave an answer, it writes a reason that sounds right, but that reason may not be how it really decided. So test chat tools by changing their inputs, as you did in Unit 3."],
 ch="Limits of reasons", head="The limits of reasons",
 items=["Top two can hide others", "Show any sensitive reason", "Should area be used at all?", "Chat model reasons may not be real"])
add("bullets", ["One more warning: explanations can be gamed.",
 "In twenty twenty, researchers showed that a model could be built to behave unfairly on real applicants, but behave fairly whenever an explanation tool tested it. The explanation tools reported nothing wrong.",
 "So an explanation is evidence, not proof. Combine it with the fairness tests from Unit 3, run on real decisions, and with audits by people who don't work for the model's builder.",
 "Explanations, fairness tests and audits together are much harder to fool than any one of them alone."],
 ch="Explanations can be gamed", head="Explanations can be gamed",
 items=["Models can fool explainers", "Explanation is evidence, not proof", "Add fairness tests and audits", "Together, hard to fool"])
tips(["Result: Sam's reasons are debt and time in job", "Tip: write reasons people can act on", "Tip: show sensitive reasons always"],
 ["The result: two clear reasons for Sam, debt and time in the job, straight from the model's own weights.",
  "A tip. Write reasons in plain words a person can act on, like your debts are high, not debt coefficient minus two point two.",
  "Another tip. If a sensitive input, like area, ever pulls someone down, show it, and investigate it."])
mistakes(["Reasons from a different model", "Jargon in the letter", "Asking a chatbot to explain itself"],
 ["Three mistakes to avoid.", "First, giving reasons from a simpler model than the one that decided. The reasons must match the real decision.",
  "Second, filling the letter with jargon nobody can understand.",
  "Third, trusting a chat model's description of its own reasoning without testing it."])
practice("Weight for debt is -0.31. Lee's debt\nis 10, the median is 15. Does debt\npull Lee down?",
 "No. -0.31 × (10 - 15) = +1.55.\nLow debt pushes Lee's score up.",
 ["Your turn.", "The weight for debt is minus zero point three one. Lee's debt is ten, and the median is fifteen. Does debt pull Lee's score down?", "Pause and think.",
  "No. Minus zero point three one times minus five is plus one point five five. Lee's low debt pushes the score up.", "Two negatives make a positive."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "an explanation report",
 ["Now, let's put the whole unit together.", "We'll write an explanation report: reason letters for three refused applicants, a check for sensitive reasons, a fix, and a fair comparison of models."], "The whole unit: an explanation report")
add("bullets", ["Here's the plan. A dictionary turns each input into a plain reason, like your debts are high.",
 "For three applicants, Sam, Lee and Kim, we ask the logistic model for a decision, and print the reasons for every refusal.",
 "If area is one of the reasons, we print a check flag, because where someone lives shouldn't decide their loan.",
 "Then we test a fix, by retraining without area, and finally we compare the glass box and the black box fairly, on new data."],
 ch="The plan", head="The plan: an explanation report",
 items=["Plain words for each input", "Letters for three people", "Flag area as a reason", "Fix, then compare fairly"])
code("The report: letters", ["The why dictionary holds a short, plain reason for each input. Area's reason is in capitals, so it stands out.",
 "Three applicants: Sam, Lee and Kim. Kim has a typical income, a debt of sixteen, seven years in the job, and lives in area eight.",
 "For each refused person, we print their reasons in plain words, and a check flag if area is one of them.",
 "Sam: high debt, and short time in the job. Lee: low income, and short time in the job.",
 "And Kim: where you live, and short time in the job. Check: uses area. Kim's finances are close to typical. The area penalty from the past decisions tipped Kim into a no."],
 ["# lr, w, med, reasons() as before"] + LETTER, ["Sam refused: high debt; short time in job", "Lee refused: low income; short time in job", "Kim refused: WHERE YOU LIVE; short time in job", "  CHECK: uses area"],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5, 6, 7, 8, 9]}, {"hl": [10, 11, 12, 13, 14, 15, 16]}, {"out": 2}, {"out": 4}], ch="The report: letters", pre=APPS + MED + LOGI[:-1] + REASON, maxh=6.4)
code("The report: a fix", ["Now a fix. We drop the area column, and train a new logistic regression on the other three inputs.",
 "Then we ask both models about Kim.",
 "The old model: refused. The model without area: approved. The same person, the same finances, a different answer, just because the model stopped looking at where Kim lives.",
 "But be careful. As you saw in Unit 2, dropping a column doesn't always remove its effect, because other columns can carry the same information. So run the fairness checks from Unit 3 on the new model too."],
 ["# people, lr as before"] + DROP, ["Kim, old model: False", "Kim, no area:   True"],
 [{"hl": [1, 2, 3]}, {"hl": [4, 5, 6, 7]}, {"out": 2}, {"out": 2}], ch="The report: a fix", pre=APPS + MED + LOGI[:-1] + LETTER[:8])
code("The report: fair comparison", ["Finally, a fair comparison. We split the data, keeping thirty percent aside as new data that neither model sees in training.",
 "Then we train both models on the training part, and score them on the new part.",
 "The forest: zero point eight two. The logistic regression: zero point eight five.",
 "The glass box is actually more accurate on new data. The forest's perfect score earlier was memorising. Here, there's no reason at all to use the black box."],
 ["# forest m, lr as before"] + SPLIT, ["forest   test accuracy: 0.82", "logistic test accuracy: 0.85"],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5, 6, 7, 8, 9]}, {"out": 2}, {"out": 2}], ch="The report: fair comparison", pre=APPS + FIT + MED + LOGI[:-1])
add("table", ["Let's read the results together.", "The letters gave every refused person clear reasons, in plain words.",
 "The check flag caught Kim, who was refused partly because of where Kim lives. Without area, Kim is approved.",
 "And the fair comparison showed the readable model is the more accurate one. Explaining the model didn't cost anything. It made the system fairer and better."],
 ch="Reading the results", head="Reading the results", cols=["Check", "Result"], widths=[4.6, 7.6],
 rows=[["Letters", "Clear reasons for Sam, Lee and Kim"], ["Area flag", "Kim refused partly for where Kim lives"], ["Fix", "Without area, Kim approved"], ["Fair test", "Glass 0.85 vs black 0.82"]])
add("bullets", ["Explanations also need people and processes, not just code.",
 "Give people a way to challenge a decision, and a human who can look at their case and change the result.",
 "Keep a record of each decision, the model version, and the reasons given, so decisions can be checked later.",
 "And explain the system, not just single decisions. Publish what the model is for, what data it uses, and how it was tested. This is often called a model card, and you'll write one in Unit 8."],
 ch="Beyond code", head="Explanations beyond code",
 items=["A way to challenge", "A human who can change it", "Keep records", "Publish a model card"])
add("bullets", ["How could you take this further?",
 "Add counterfactuals to each letter, like your debt would need to be thirteen thousand or less, as long as the change is one the person can make.",
 "Try the SHAP library on the forest, and compare its explanation of Sam with the one from the logistic model.",
 "And run the Unit 3 fairness report on both models, before and after removing area."],
 ch="Going further", head="Going further",
 items=["Counterfactuals in letters", "Try SHAP on the forest", "Fairness report before and after", "Next: AI mistakes"])
add("table", ["Here's a checklist for explaining any model that makes decisions about people.",
 "Try a glass box first, and compare it with any black box on new data.",
 "Rank the inputs with permutation importance, and question any input that shouldn't matter.",
 "Give each person reasons and, where it's realistic, the smallest change that would help.",
 "And flag sensitive reasons, offer a way to challenge, and keep records."],
 ch="A checklist", head="An explainability checklist", cols=["Step", "Question"], widths=[2.4, 9.8],
 rows=[["1", "Is a glass box good enough?"], ["2", "Which inputs matter, and should they?"], ["3", "Reasons and changes for each person?"], ["4", "Flags, challenges and records?"]])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Explanations help the people affected, catch wrong reasons, build trust, and are often required by law.",
 "Glass box models can be read directly, and are often just as accurate as black boxes.",
 "Permutation importance shows which inputs any model relies on.",
 "What if tests and counterfactuals explain one person's decision, and show what they could change.",
 "And reason codes turn a model's working into plain words, which can reveal unfair reasons, like where someone lives."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["Why explain", "Try a glass box", "Permutation importance", "What-ifs and counterfactuals", "Reason codes"])
practice("A model's top reason for refusing\nsomeone is 'postcode'. What should you\ndo?",
 "Investigate it as a possible proxy,\nrun fairness checks, and fix the model.",
 ["One last question.", "A model's top reason for refusing someone is their postcode. What should you do?", "Pause and think.",
  "Treat it as a warning. Postcode can be a proxy for ethnicity or income. Run the fairness checks, and fix the model before it decides about anyone else.", "Explanations are how you catch it."], a_at=3)
add("outro", ["That's Unit 5. You can now read a glass box model, rank a model's inputs, explain one decision with what ifs and counterfactuals, and write reason codes in plain words.",
 "Try it yourself: give Kim a different area number, and watch the reasons change.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 6, A I mistakes: hallucinations, misinformation, and how to catch them. See you there."], next="Next: Unit 6, AI Mistakes, Hallucinations and Misinformation")

load_api(S, META["slug"])
if __name__ == "__main__": main(S, META)
