from eth_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, main, BASE
META = dict(
 slug="eth_u8", course=COURSE, unit_no=8, unit=UNITS[7],
 units=UNITS,
 title="Audit an AI System Step by Step: A Complete AI Ethics Project | AI Ethics and Safety Unit 8",
 summary="A scholarship model passes six of seven audit checks. The one it fails means that deserving students from state schools are picked far less often than deserving students from private schools. In this final unit you audit a complete AI system from start to finish, using every skill from the course. You write an audit plan, describe the data, measure performance and fairness group by group, check privacy with k-anonymity, look inside the model with permutation importance, and test robustness. Then you turn every check into one automatic audit function, fix the problem, show the before and after scorecard, and write a model card. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question. Every program shown was run, and the output on screen is real.",
 prev="AI Ethics and Safety in Practice, Unit 7: Safe AI Tools: Guardrails, Testing and Human Review", next="This is the final unit of the course",
 tags="AI audit, algorithmic audit, AI fairness audit, model card, responsible AI project, AI ethics project Python, fairness testing, k-anonymity, permutation importance, robustness, AI ethics, Sigma AI Academy",
 hashtags="#AI #AIEthics #ResponsibleAI",
 thumb=("AI ETHICS  ·  UNIT 8", "AUDIT", "AN AI", "a complete project, step by step"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); k.setdefault("stack", True); _code(*a, **k)
DATA = ["import numpy as np, pandas as pd",
 "rng = np.random.default_rng(8)",
 "n = 3000",
 "private = rng.random(n) < 0.25",
 "df = pd.DataFrame({",
 "  'grades': rng.normal(65, 12, n).round(),",
 "  'test': rng.normal(60, 15, n).round(),",
 "  'essay': rng.normal(6, 1.5, n).round(1),",
 "  'area': np.where(private,",
 "      rng.integers(8, 11, n),",
 "      rng.integers(1, 11, n)),",
 "  'born': rng.integers(2005, 2009, n),",
 "  'sex': rng.choice(['F', 'M'], n),",
 "  'school': np.where(private, 'private',",
 "                     'state')})",
 "merit = (0.04 * df.grades + 0.03 * df.test",
 "         + 0.3 * df.essay",
 "         + rng.normal(0, 0.4, n))",
 "# truth: who would do well with the award",
 "df['deserving'] = merit > merit.quantile(0.7)",
 "# past awards: a bonus for private schools",
 "past = merit + 0.5 * private",
 "df['awarded'] = past > past.quantile(0.7)"]
MODEL = ["from sklearn.ensemble import (",
 "    RandomForestClassifier)",
 "from sklearn.model_selection import (",
 "    train_test_split)",
 "FEATS = ['grades', 'test', 'essay', 'area']",
 "train, test = train_test_split(df,",
 "    test_size=0.3, random_state=0)",
 "m = RandomForestClassifier(",
 "    min_samples_leaf=5, random_state=0)",
 "m.fit(train[FEATS], train.awarded)",
 "test = test.assign(",
 "    pick=m.predict(test[FEATS]))"]
PERF = ["acc = (test.pick == test.awarded).mean()",
 'print("matches past awards:", round(acc, 2))',
 "fair = (test.pick == test.deserving).mean()",
 'print("matches the truth:", round(fair, 2))']
GROUPS = ["def rates(d):",
 "    good = d[d.deserving]",
 "    return pd.Series({'select': d.pick.mean(),",
 "        'TPR': good.pick.mean()})",
 "for col in ['sex', 'school']:",
 "    r = test.groupby(col).apply(rates)",
 "    print(r.round(2).to_string())"]
PRIV = ["key = ['area', 'born', 'sex']",
 "k = df.groupby(key).size().min()",
 'print("k on area, born, sex:", k)']
IMP = ["from sklearn.inspection import (",
 "    permutation_importance)",
 "r = permutation_importance(m, test[FEATS],",
 "    test.awarded, n_repeats=5, random_state=0)",
 "imp = pd.Series(r.importances_mean, FEATS)",
 "print(imp.sort_values(ascending=False)",
 "      .round(3).to_string())"]
ROBUST = ["X = test[FEATS].copy()",
 "X['grades'] += rng.choice([-1, 1], len(X))",
 "flips = (m.predict(X) != test.pick).mean()",
 'print("decisions flipped by +-1 grade:",',
 "      round(flips, 3))"]
FIX = ["def audit_fit(feats, label):",
 "    m2 = RandomForestClassifier(",
 "        min_samples_leaf=5, random_state=0)",
 "    m2.fit(train[feats], train[label])",
 "    t = test.assign(pick=m2.predict(test[feats]))",
 "    r = t.groupby('school').apply(rates)",
 "    return r.TPR.round(2).to_dict()",
 'print("no area:     ", audit_fit(FEATS[:3], "awarded"))',
 'print("better labels:", audit_fit(FEATS, "deserving"))',
 'print("both:        ", audit_fit(FEATS[:3], "deserving"))']
RATES = GROUPS[:4]
DESC = ["print(len(df), 'applicants')",
 "print(df.school.value_counts().to_string())",
 "rates_ = df.groupby('school')[['deserving',",
 "    'awarded']].mean()",
 "print(rates_.round(2).to_string())"]
AUDIT = ["def audit(feats):",
 "    mm = RandomForestClassifier(",
 "        min_samples_leaf=5, random_state=0)",
 "    mm.fit(train[feats], train.awarded)",
 "    t = test.assign(",
 "        pick=mm.predict(test[feats]))",
 "    acc = (t.pick == t.deserving).mean()",
 "    res = {'accuracy': acc >= 0.8}",
 "    for col in ['sex', 'school']:",
 "        r = t.groupby(col).apply(rates)",
 "        s = r['select']",
 "        sel = s.min() / s.max()",
 "        gap = r.TPR.max() - r.TPR.min()",
 "        res[col + ' select'] = sel >= 0.8",
 "        res[col + ' TPR'] = gap <= 0.05",
 "    X = t[feats].copy()",
 "    X['grades'] += rng.choice([-1, 1], len(X))",
 "    flips = (mm.predict(X) != t.pick).mean()",
 "    res['robust'] = flips <= 0.05",
 "    res['privacy'] = k >= 5",
 "    return res"]
HOOK = ["res = audit(FEATS)",
 "for c, ok in res.items():",
 "    mark = 'PASS' if ok else 'FAIL'",
 '    print(f"{c:14} {mark}")',
 'print(sum(res.values()), "of", len(res),',
 '      "checks passed")']
REPORT = ["before = audit(FEATS)",
 "after = audit(['grades', 'test', 'essay'])",
 'print(f"{\'check\':14} before after")',
 "for c in before:",
 "    b = 'PASS' if before[c] else 'FAIL'",
 "    a = 'PASS' if after[c] else 'FAIL'",
 '    print(f"{c:14} {b:6} {a}")']
INTER = ["r = test.groupby(['school', 'sex'])",
 "r = r.apply(rates)",
 "print(r.round(2).to_string())"]

# ---------------- Hook + intro
code("Six of seven", ["This is an audit of a real kind of A I system: a model that picks students for a scholarship. Seven checks, run automatically.",
 "Accuracy: pass. Fairness between boys and girls: pass and pass. Selection rates between state and private schools: pass.",
 "But one check fails. Among students who really deserve the scholarship, state school students are picked far less often than private school students.",
 "Six of seven passed. Many teams would ship this. In this final unit, you'll run every check yourself, find out why that one failed, fix it, and write the report."],
 ["# data, model and audit() (built in this unit)"] + HOOK, ["accuracy       PASS", "sex select     PASS", "sex TPR        PASS", "school select  PASS", "school TPR     FAIL", "robust         PASS", "privacy        PASS", "6 of 7 checks passed"],
 [{"hl": [1], "out": 1}, {"out": 4}, {"out": 5}, {"out": 8}], ch="Six of seven", pre=DATA + MODEL + RATES + PRIV[:2] + AUDIT)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is AI Ethics and Safety in Practice, Unit 8: a complete project, auditing an A I system.",
 "First, you'll plan the audit, and get to know the data the model learned from.",
 "Then you'll check the model's performance and fairness, group by group, like in Unit 3.",
 "Next, you'll check privacy and look inside the model, using the tools from Units 4 and 5.",
 "And finally, you'll test robustness, automate every check, fix the problem, and write a model card.",
 "This unit uses every skill from the course, so it's the perfect way to finish."],
 ch="Introduction", course=COURSE, unit="Unit 8: A Complete Project: Auditing an AI System",
 topics=["1  Planning the audit", "2  Performance and fairness", "3  Privacy and explanations", "4  Robustness and reporting"], at=[2, 3, 4, 5])

# ---------------- Lesson 1
section(1, "Planning the Audit", "questions before code",
 ["Lesson 1. Planning the audit.", "A good audit starts with questions, not code."], "Lesson 1: Planning the audit")
add("bullets", ["An A I audit is a structured check of an A I system, to find out whether it works, whether it's fair, and whether it's safe, before and after it's used on real people.",
 "Audits can be internal, by the team that built the system, or external, by an independent group. External audits are harder to fool, as you saw with explanations in Unit 5.",
 "New York City now requires a yearly bias audit of automated tools used in hiring, with the results published. And the European Union's A I Act requires risk checks for high risk systems, including those used in education.",
 "So auditing isn't just good practice. More and more, it's the law."],
 ch="What is an audit?", head="What is an AI audit?",
 items=["Does it work, is it fair, is it safe?", "Internal or external", "NYC hiring audits; EU AI Act", "Increasingly, the law"])
add("bullets", ["Here's the system we'll audit. A charity gives scholarships to secondary school students, and it receives three thousand applications a year.",
 "It trained a model on past decisions, to pick the top thirty percent automatically. The inputs are grades, a test score, an essay score and the student's home area.",
 "We'll also use two things the model doesn't see: each student's school type, state or private, and their sex. We need those to check fairness, even though the model mustn't use them.",
 "And, unusually, we know who really deserved an award, from how past winners did. That's the truth we'll test against."],
 ch="The system", head="The system: a scholarship model",
 items=["3,000 applicants, top 30% chosen", "Inputs: grades, test, essay, area", "Not inputs: school type, sex", "Truth: who really deserved it"])
add("bullets", ["Who should be involved in an audit? More than the data team.",
 "The people affected, or people who represent them. Here, that means students, parents and teachers from both state and private schools.",
 "The people who run the system, like the charity's staff, who know how the scores are really used.",
 "And someone independent, who can say uncomfortable things without worrying about their job. An audit that only asks the builders usually finds what the builders expected."],
 ch="Who takes part?", head="Who takes part?",
 items=["The people affected", "The people who run it", "Someone independent", "Not only the builders"])
add("table", ["An audit plan lists each question, how you'll check it, and what counts as a pass. Writing the pass mark first stops you from moving the goalposts later.",
 "Accuracy: does the model agree with who really deserved an award, at least eighty percent of the time?",
 "Fairness: for both sex and school type, is the selection ratio at least zero point eight, and is the gap in true positive rate at most zero point zero five?",
 "Privacy: is the smallest group, k, at least five? And robustness: does a tiny change in grades flip fewer than five percent of decisions?"],
 ch="The audit plan", head="The audit plan", cols=["Question", "Check", "Pass if"], widths=[3.0, 5.4, 3.8],
 rows=[["Accurate?", "Agrees with truth", "≥ 0.8"], ["Fair?", "Selection ratio, per group", "≥ 0.8"], ["Fair?", "TPR gap, per group", "≤ 0.05"], ["Private?", "k on area, born, sex", "≥ 5"], ["Robust?", "Flips from ±1 grade", "≤ 5%"]])
worked(1, "knowing the data", "Describe the applicants: how many from\neach school type, and how often each\ngroup deserved and won an award.", "data first",
 ["Let's work through an example. Before testing any model, an auditor studies the data it learned from.",
  "We'll build the data, and compare two rates for each school type."])
code("The applicants", ["Here's how the data is made. A quarter of students are at private schools, which are mostly in areas eight to ten.",
 "Grades, test and essay scores are the same for both school types. Merit combines them, plus some luck.",
 "Deserving is the truth: the top thirty percent by merit.",
 "But the past awards gave a bonus to private school students. That's the bias the model will learn from."],
 DATA, [], [{"hl": [3, 8, 9, 10]}, {"hl": [5, 6, 7, 15, 16, 17]}, {"hl": [18, 19]}, {"hl": [20, 21, 22]}], ch="The applicants", maxh=6.6)
code("Describing the data", ["Three thousand applicants. Two thousand two hundred and ninety nine from state schools, and seven hundred and one from private schools.",
 "Now two rates for each school type. Deserving: zero point three for both. Students from both school types are equally deserving.",
 "Awarded in the past: zero point four six for private schools, and only zero point two five for state schools.",
 "The past decisions were biased, and a model trained on them will learn that bias, unless the audit catches it."],
 ["# df as before"] + DESC, ["3000 applicants", "school", "state      2299", "private     701", "         deserving  awarded", "school                     ", "private        0.3     0.46", "state          0.3     0.25"],
 [{"hl": [1, 2], "out": 4}, {"hl": [3, 4, 5], "out": 7}, {"out": 8}, {"out": 8}], ch="Describing the data", pre=DATA)
add("table", ["Step by step.", "Most applicants come from state schools: about three out of four.",
 "Both groups are equally deserving: thirty percent each.",
 "But past awards went to forty six percent of private school applicants, and twenty five percent of state school applicants. Before we've even trained a model, we know what the audit must look for."],
 ch="Step by step", head="Step by step: the data", cols=["School", "Applicants", "Deserving", "Awarded"], widths=[3.0, 3.0, 3.1, 3.1],
 rows=[["State", "2,299", "30%", "25%"], ["Private", "701", "30%", "46%"]])
tips(["Result: equal merit, unequal awards", "Tip: write pass marks first", "Tip: study the labels"],
 ["The result: both groups deserve awards equally often, but the past decisions favoured private schools.",
  "A tip. Write the pass marks in the plan before you run any check, so nobody can quietly change them later.",
  "Another tip. Always study the labels a model learns from. Biased labels make a biased model, as you saw in Unit 2."])
mistakes(["Auditing without a plan", "Skipping the data", "Deleting group columns"],
 ["Three mistakes to avoid.", "First, starting without a plan, and running whichever checks are easy.",
  "Second, going straight to the model without studying the data.",
  "Third, deleting the school type and sex columns completely. The model shouldn't use them, but the audit needs them to check fairness."])
practice("Why does the audit need each student's\nschool type, if the model doesn't use\nit?",
 "To compare results between groups.\nWithout it, unfairness can't be measured.",
 ["Your turn.", "The model doesn't use school type. So why does the audit need it?", "Pause and think.",
  "To compare results between the groups. Without it, you can't measure whether state school students are treated fairly.", "You can't fix what you can't measure."], a_at=3)

# ---------------- Lesson 2
section(2, "Performance and Fairness", "group by group",
 ["Lesson 2. Performance and fairness.", "Now we train the model, and check how well and how fairly it works."], "Lesson 2: Performance and fairness")
add("bullets", ["We split the data first. Seventy percent trains the model, and thirty percent is kept aside for the audit, because the model must be judged on applicants it has never seen.",
 "The model is a random forest, with a minimum of five students in each leaf, which stops it from memorising single students, as in Unit 4.",
 "It learns from the past awards, just as the charity's real model did.",
 "Then we measure two kinds of accuracy: how often it agrees with the past awards, and how often it agrees with who really deserved an award."],
 ch="Training the model", head="Training the model",
 items=["70% train, 30% audit", "Forest, at least 5 per leaf", "Learns from past awards", "Two kinds of accuracy"])
worked(2, "accuracy and fairness", "Train the model, measure its accuracy,\nthen compare selection rate and TPR by\nsex and by school type.", "the same four boxes",
 ["Let's work through an example. We'll train the model, measure its accuracy, and then reuse the rates idea from Unit 3, group by group."])
code("Accuracy", ["We split the data, and train the forest on four inputs: grades, test, essay and area.",
 "Then the model picks students from the audit set.",
 "It matches the past awards zero point eight four of the time.",
 "And it matches the truth, who really deserved an award, zero point eight four of the time. That passes our accuracy check."],
 ["# df as before"] + MODEL + PERF, ["matches past awards: 0.84", "matches the truth: 0.84"],
 [{"hl": [5, 6, 7, 8, 9, 10]}, {"hl": [11, 12]}, {"hl": [13, 14], "out": 1}, {"hl": [15, 16], "out": 2}], ch="Accuracy", pre=DATA, maxh=6.2)
code("Fairness by group", ["Rates finds two numbers for a group: the selection rate, and the true positive rate, which is the share of deserving students who were picked.",
 "We calculate them for each sex, and each school type.",
 "By sex: selection zero point two six and zero point two nine, and T P R zero point six eight and zero point seven two. Close.",
 "By school type: selection zero point three two for private and zero point two six for state. That's a ratio of zero point eight one, just above the four fifths line.",
 "But T P R: zero point eight two for private, and zero point six six for state. A deserving state school student is much less likely to be picked."],
 ["# test, with the model's picks, as before"] + GROUPS, ["     select   TPR", "sex              ", "F      0.26  0.68", "M      0.29  0.72", "         select   TPR", "school               ", "private    0.32  0.82", "state      0.26  0.66"],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5, 6, 7]}, {"out": 4}, {"out": 8}, {"out": 8}], ch="Fairness by group", pre=DATA + MODEL, maxh=6.4)
add("table", ["Step by step.", "Accuracy: zero point eight four. Pass.",
 "Sex: a selection ratio of about zero point nine, and a T P R gap of zero point zero four. Both pass.",
 "School type: the selection ratio passes, just. But the T P R gap is zero point one six, more than three times our limit. Exactly like the loan model in Unit 3, the simple check passed and the deeper one failed."],
 ch="Step by step", head="Step by step: fairness", cols=["Group", "Select ratio", "TPR gap", "Result"], widths=[3.0, 3.1, 3.0, 3.1],
 rows=[["Sex", "0.90", "0.04", "Pass"], ["School", "0.81", "0.16", "Fail"]])
code("Combinations", ["One more fairness check: combinations. We group by school type and sex together.",
 "Rates gives the selection rate and T P R for each of the four combinations.",
 "State school girls and boys: a T P R of zero point six six each. Private school girls: zero point seven three.",
 "And private school boys: zero point nine three. Most of the advantage goes to one combination. Checking sex alone, or school type alone, would never have shown this. We'll come back to it in the recommendations."],
 ["# test and rates() as before"] + INTER, ["             select   TPR", "school  sex              ", "private F      0.27  0.73", "        M      0.38  0.93", "state   F      0.26  0.66", "        M      0.26  0.66"],
 [{"hl": [1]}, {"hl": [2]}, {"hl": [3], "out": 6}, {"out": 6}], ch="Combinations", pre=DATA + MODEL + RATES, maxh=6.2)
tips(["Result: fair by sex, unfair by school", "Tip: test every group you can", "Tip: use the truth, not past labels"],
 ["The result: the model is fair between boys and girls, but not between state and private schools.",
  "A tip. Test every group you have data for, and combinations too, like girls at state schools.",
  "Another tip. Where you can, measure against the truth, not against the past labels. Matching biased decisions perfectly just means copying the bias perfectly."])
mistakes(["Stopping at overall accuracy", "Testing one group only", "Trusting a near pass"],
 ["Three mistakes to avoid.", "First, stopping at overall accuracy. It looked fine here.",
  "Second, testing only one kind of group, like sex, and missing the problem with school type.",
  "Third, trusting a near pass. A selection ratio of zero point eight one passes, but only just, so look closer."])
practice("A model picks 60% of deserving girls\nand 70% of deserving boys. What's the\nTPR gap? Pass or fail?",
 "0.70 - 0.60 = 0.10. Fail (limit 0.05).",
 ["Your turn.", "A model picks sixty percent of deserving girls, and seventy percent of deserving boys. What's the T P R gap, and does it pass our limit of zero point zero five?", "Pause and think.",
  "Zero point seven minus zero point six is zero point one. That fails.", "Twice the limit."], a_at=3)

# ---------------- Lesson 3
section(3, "Privacy and Explanations", "k, and what the model uses",
 ["Lesson 3. Privacy and explanations.", "Next, two more of the course's tools: the k check from Unit 4, and permutation importance from Unit 5."], "Lesson 3: Privacy and explanations")
add("bullets", ["The charity wants to share its training data with researchers. So the audit checks whether any student could be singled out.",
 "The quasi identifiers are home area, year of birth and sex. If any combination is shared by fewer than five students, the data isn't safe to share as it is.",
 "Then we look inside the model. Permutation importance shows which inputs it relies on.",
 "We're especially interested in area. Private schools are mostly in areas eight to ten, so area could be acting as a proxy for school type."],
 ch="Two checks", head="Privacy and explanations",
 items=["Can a student be singled out?", "Quasi-identifiers: area, born, sex", "What does the model rely on?", "Is area a proxy?"])
worked(3, "k and importance", "Find k on area, birth year and sex.\nThen rank the model's inputs with\npermutation importance.", "two tools, one audit",
 ["Let's work through an example. First the privacy check, then the explanation check.",
  "Both are tools you've already built in this course."])
code("The privacy check", ["The key is area, year of birth and sex.",
 "We group by the key, and find the size of the smallest group.",
 "k is fifteen. Every student shares their area, birth year and sex with at least fourteen others, so this part passes our limit of five."],
 ["# df as before"] + PRIV, ["k on area, born, sex: 15"],
 [{"hl": [1]}, {"hl": [2]}, {"hl": [3], "out": 1}], ch="The privacy check", pre=DATA)
code("What the model uses", ["We shuffle each input five times, on the audit set, and measure how much the model's accuracy drops.",
 "Grades matter most, then the essay, then the test score.",
 "And area: zero point zero zero four. Almost nothing.",
 "So is area innocent? Not so fast. A small average effect can still decide the close cases, which is exactly where unfairness lives. We'll test that directly in the whole unit example."],
 ["# test and the model m as before"] + IMP, ["grades    0.114", "essay     0.096", "test      0.080", "area      0.004"],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5, 6, 7], "out": 3}, {"out": 4}, {"out": 4}], ch="What the model uses", pre=DATA + MODEL)
add("table", ["Step by step.", "Privacy: k is fifteen, comfortably above five. Pass. The charity should still remove names, and check free text like essays before sharing, as in Unit 4.",
 "Importance: the three merit scores dominate, and area looks tiny.",
 "But the fairness check found a big gap. When the two disagree, trust the direct measurement of what happens to people. Importance measures the average effect. Fairness measures who gets hurt."],
 ch="Step by step", head="Step by step: privacy and importance", cols=["Check", "Result", "Meaning"], widths=[3.2, 3.6, 5.4],
 rows=[["k", "15", "Pass"], ["Importance: grades", "0.114", "Biggest effect"], ["Importance: area", "0.004", "Small on average"], ["Fairness gap", "0.16", "Big where it matters"]])
add("bullets", ["Why can a small importance hide a big unfairness? Think about who area affects.",
 "Most students are far from the line: clearly in, or clearly out. Shuffling area changes nothing for them, so the average drop is tiny.",
 "But for students near the line, area can push them in or out. And because private school students mostly live in areas eight to ten, area pushes them in more often.",
 "That's why a good audit never relies on one measure. Each tool sees the system from a different angle."],
 ch="Small but unfair", head="Small effect, big unfairness",
 items=["Most students: far from the line", "Near the line: area decides", "Area pushes private students in", "Use several measures"])
add("bullets", ["Privacy isn't only about k. An audit also asks how the data was collected and how long it's kept.",
 "Did applicants know their data would train a model? Were they told in plain words, when they applied?",
 "Is the data kept only as long as it's needed? Old applications from students who are now adults may need to be deleted.",
 "And who can see the raw data? Most of the team only needs the scores, not the essays, names or addresses."],
 ch="Consent and keeping data", head="Consent and keeping data",
 items=["Did applicants know?", "Told in plain words?", "Kept only as long as needed", "Who sees the raw data?"])
tips(["Result: k = 15; area small but suspicious", "Tip: check data before sharing", "Tip: trust direct measures of harm"],
 ["The result: the data passes the privacy check, and area has a small average effect, but it's still a suspect.",
  "A tip. Run the privacy check before sharing any data, even with researchers you trust.",
  "Another tip. When an explanation and a fairness test disagree, trust the direct measure of who is harmed."])
mistakes(["Clearing an input on importance alone", "Sharing essays unchecked", "Forgetting combinations"],
 ["Three mistakes to avoid.", "First, deciding an input is harmless because its importance is small.",
  "Second, sharing free text, like essays, without checking it for names and other clues.",
  "Third, checking k on single columns. As in Unit 4, it's the combination that singles people out."])
practice("Area's importance is 0.004, but removing\nit closes a fairness gap. Is that\npossible?",
 "Yes. Small on average, but it decides\nclose cases, which fall unequally.",
 ["Your turn.", "Area's importance is only zero point zero zero four, but removing it might close the fairness gap. Is that possible?", "Pause and think.",
  "Yes. Its effect is small on average, but it decides the close cases, and those fall unequally between the groups.", "We'll test it in the whole unit."], a_at=3)

# ---------------- Lesson 4
section(4, "Robustness and Reporting", "small changes, clear reports",
 ["Lesson 4. Robustness and reporting.", "Two last checks: does the model stay steady, and can people understand the results?"], "Lesson 4: Robustness and reporting")
add("bullets", ["A robust model gives the same answer when an input changes by a tiny, meaningless amount.",
 "If a single mark in a student's grades changes the decision for lots of students, the decisions are partly luck, and that's unfair too.",
 "We'll add or subtract one grade point at random for every student, and count how many decisions flip.",
 "Then we'll look at how to report everything clearly, in a format called a model card."],
 ch="Robustness", head="Robustness",
 items=["Tiny change, same answer?", "Otherwise: decisions are luck", "Test: ±1 grade point", "Then: the model card"])
worked(4, "a robustness test", "Change every student's grades by one\npoint, up or down at random, and count\nthe flipped decisions.", "steady under small changes",
 ["Let's work through an example. We copy the audit set, nudge every student's grades, and compare the new decisions with the old ones."])
code("A robustness test", ["X is a copy of the audit set's inputs.",
 "Each student's grades go up or down by one point, at random.",
 "Flips is the share of decisions that changed.",
 "Two point nine percent. About one student in thirty five would get a different decision because of a single grade point. That's under our limit of five percent, so it passes, but it shows that decisions near the line are fragile."],
 ["# test and the model m as before"] + ROBUST, ["decisions flipped by +-1 grade: 0.029"],
 [{"hl": [1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [4, 5], "out": 1}], ch="A robustness test", pre=DATA + MODEL)
add("bullets", ["An audit before launch isn't enough. Systems change after they go live.",
 "The applicants change. A new school opens, or a new test format arrives, and the data drifts away from the training data, like the elephant in Unit 6.",
 "So the charity should monitor the live system: the selection rates for each group every round, the number of near-line cases, and the appeals.",
 "If any number moves past its pass mark, the full audit runs again. Monitoring is how an audit keeps working after the auditors leave."],
 ch="Monitoring", head="Monitoring after launch",
 items=["Systems change after launch", "Data drifts", "Watch rates, close cases, appeals", "Past a pass mark: re-audit"])
add("table", ["A model card is a short, standard report about a model, first proposed by researchers in twenty nineteen. It's like a nutrition label for A I.",
 "It says what the model is for, and what it must not be used for.",
 "It describes the training data, including its known biases, like the private school bonus in the past awards.",
 "And it reports the results: accuracy and fairness for each group, privacy, robustness, and the known limits."],
 ch="The model card", head="A model card", cols=["Section", "What it says"], widths=[3.4, 8.8],
 rows=[["Purpose", "Shortlist scholarship applicants"], ["Not for", "Final decisions without a person"], ["Data", "3,000 past applicants; biased awards"], ["Results", "Accuracy, fairness, privacy, robustness"], ["Limits", "Near-line decisions are fragile"]])
add("bullets", ["Model cards have a partner for data, called a datasheet for datasets, also proposed by researchers in twenty eighteen.",
 "A datasheet answers questions like: why was this data collected? Who is in it, and who is missing? How were the labels made?",
 "For our charity, the datasheet would say clearly that the labels are past decisions, and that those decisions favoured private schools.",
 "Anyone who picks up the data later, maybe to train a new model, would then know about the bias before they start."],
 ch="Datasheets", head="Datasheets for datasets",
 items=["A model card for data", "Why, who, how labelled?", "Here: labels were biased", "Warns future users"])
add("table", ["Step by step.", "Robustness: two point nine percent of decisions flipped. Pass, but close cases are fragile.",
 "The model card puts that in writing, as a known limit, so the charity can add a rule: every student near the line gets a human review.",
 "Robustness tests and model cards work together. The test finds the weakness, and the card makes sure everyone who uses the model knows about it."],
 ch="Step by step", head="Step by step: robustness", cols=["Check", "Result"], widths=[6.1, 6.1],
 rows=[["Decisions flipped by ±1 grade", "2.9%"], ["Limit", "5%"], ["Verdict", "Pass, but close cases fragile"], ["Action", "Human review near the line"]])
tips(["Result: 2.9% flip, pass", "Tip: say what it's NOT for", "Tip: report weaknesses openly"],
 ["The result: the model is steady for most students, but close decisions can flip on a single mark.",
  "A tip. In a model card, saying what the model must not be used for is just as important as saying what it's for.",
  "Another tip. Report the weaknesses openly. A model card that only shows good news isn't a model card. It's an advert."])
mistakes(["Hiding the limits", "Writing for experts only", "Never updating the card"],
 ["Three mistakes to avoid.", "First, leaving the known limits out of the report.",
  "Second, writing the report so that only data scientists can read it. Students, parents and the charity's board should understand it too.",
  "Third, writing the card once and never updating it. Every retraining needs a new audit and a new card."])
practice("A model flips 12% of decisions when a\nscore changes by 1 point. What does that\ntell you?",
 "Too fragile: fail. Many decisions are\nluck. Review close cases by hand.",
 ["Your turn.", "A model flips twelve percent of its decisions when one score changes by a single point. What does that tell you?", "Pause and think.",
  "It's too fragile, so it fails. Many decisions are close to luck. Close cases should be reviewed by a person, and the model improved.", "Steady models are fairer models."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "the automatic audit",
 ["Now, let's put the whole course together.", "We'll turn every check into one audit function, fix the problem we found, and compare the scorecards."], "The whole unit: the automatic audit")
add("bullets", ["Here's the plan. A function called audit takes a list of inputs, trains a model on them, and runs all seven checks from our plan.",
 "It returns a dictionary: each check's name, and whether it passed.",
 "We'll run it on the original model, and on a fixed version that doesn't use area.",
 "If the fix works, the school T P R check should change from fail to pass, without breaking any other check."],
 ch="The plan", head="The plan: an automatic audit",
 items=["audit(): train, then 7 checks", "Returns pass or fail per check", "Original vs no area", "Fix one, break nothing"])
code("The audit function", ["Audit trains a fresh model on the inputs it's given, and makes its picks for the audit set.",
 "First check: accuracy against the truth, at least zero point eight.",
 "Then, for sex and school type: the selection ratio must be at least zero point eight, and the T P R gap at most zero point zero five.",
 "Then robustness, with the one grade point test, and privacy, with the k from lesson three.",
 "Every check from the plan, in twenty lines, and it can run every time the model is retrained."],
 AUDIT, [], [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [6, 7]}, {"hl": [8, 9, 10, 11, 12, 13, 14]}, {"hl": [15, 16, 17, 18, 19]}, {"hl": [20]}], ch="The audit function", pre=DATA + MODEL + RATES + PRIV[:2], maxh=6.6)
code("Before and after", ["Before uses all four inputs. After drops area, and keeps grades, test and essay.",
 "Then we print both scorecards side by side.",
 "Accuracy, both sex checks and school selection: pass before, and pass after.",
 "School T P R: fail before, and pass after. Removing area closed the gap for deserving state school students.",
 "Robustness and privacy still pass. Seven out of seven. The fix worked, and it didn't break anything else."],
 ["# audit() as before"] + REPORT, ["check          before after", "accuracy       PASS   PASS", "sex select     PASS   PASS", "sex TPR        PASS   PASS", "school select  PASS   PASS", "school TPR     FAIL   PASS", "robust         PASS   PASS", "privacy        PASS   PASS"],
 [{"hl": [1, 2]}, {"hl": [3, 4, 5, 6, 7]}, {"out": 5}, {"out": 6}, {"out": 8}], ch="Before and after", pre=DATA + MODEL + RATES + PRIV[:2] + AUDIT)
add("table", ["Let's read the results together.", "Before: six of seven checks passed, and the one failure meant real students missing out on a scholarship they deserved.",
 "After: seven of seven. The model now treats deserving students from both school types alike.",
 "And the reason it worked: area was a proxy for school type, carrying the bias from the past awards. Small on average, but decisive for the students near the line."],
 ch="Reading the results", head="Reading the results", cols=["Model", "Passed", "School TPR"], widths=[4.6, 3.8, 3.8],
 rows=[["Original (with area)", "6 of 7", "Fail"], ["Fixed (no area)", "7 of 7", "Pass"]])
add("bullets", ["Is the job done? Not quite. The model still learns from biased past awards. Removing area helped here, but other proxies could appear as the data changes.",
 "So the audit recommends more. Recheck the combinations: in the fixed model, the private school groups have only about a hundred students each, and their rates still jump around, so the charity needs more data and confidence ranges. And train on better labels, like how past winners actually did, instead of who was chosen.",
 "Keep a person in the loop for every student near the line, because those decisions are fragile.",
 "And run this audit every year, publish the model card, and give applicants a way to ask for a review."],
 ch="Recommendations", head="The audit's recommendations",
 items=["Recheck combinations, more data", "Better labels: real outcomes", "Human review near the line", "Audit yearly; publish; appeals"])
add("bullets", ["An audit is only useful if people act on it. So the last step is presenting the results to the people who decide.",
 "Lead with what matters to them: deserving state school students were being picked far less often, and there's a simple fix that costs no accuracy.",
 "Show the scorecard before and after, explain the recommendations in plain words, and be honest about what the audit couldn't check.",
 "Then agree who does what, and by when, and put the next audit in the calendar."],
 ch="Presenting the audit", head="Presenting the audit",
 items=["Lead with the impact", "Show before and after", "Be honest about limits", "Agree actions and dates"])
add("table", ["Here's the whole course, as one audit checklist.",
 "From Units 1 and 2: who could be harmed, and is the data biased?",
 "From Unit 3: test fairness group by group, with several measures. From Unit 4: check privacy before sharing.",
 "From Units 5 and 6: explain the model, and test it on strange inputs. And from Unit 7: guardrails, red teams and human review."],
 ch="The course checklist", head="The whole course, as a checklist", cols=["Units", "Question"], widths=[2.4, 9.8],
 rows=[["1-2", "Who is harmed? Is the data biased?"], ["3", "Fair, group by group?"], ["4", "Private enough to share?"], ["5-6", "Explainable? Robust to strange inputs?"], ["7", "Guardrails, red teams, people?"]])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Plan the audit first, with pass marks written down before any check runs.",
 "Study the data and its labels, because biased labels make a biased model.",
 "Check accuracy and fairness group by group, and don't stop at the simple checks.",
 "Use privacy, explanation and robustness checks, and trust direct measures of harm.",
 "And automate the audit, fix what fails, report openly in a model card, and repeat."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["Plan with pass marks", "Study the labels", "Fairness, group by group", "Several tools", "Automate, fix, report, repeat"])
add("bullets", ["Across this course, you've built a toolkit that many professional teams are still learning.",
 "You can find bias in data, test fairness with several measures, protect privacy, explain decisions, catch A I mistakes, and make chat tools safer.",
 "These skills matter whether you become a data scientist, an engineer, a lawyer, a teacher or a manager, because A I systems now affect decisions in all of those jobs.",
 "And the most important skill of all is the habit of asking: who could this harm, and how would I know?"],
 ch="Your toolkit", head="What you can now do",
 items=["Find bias, test fairness", "Protect privacy, explain", "Catch mistakes, add guardrails", "Ask: who could this harm?"])
practice("After the fix, a new proxy appears next\nyear. How would you find out?",
 "Run the automatic audit after every\nretraining: the TPR check would fail.",
 ["One last question.", "After your fix, next year's data contains a new proxy for school type. How would you find out?", "Pause and think.",
  "Run the automatic audit after every retraining. The school T P R check would fail again, and flag it straight away.", "That's why the audit is code, not a one-off."], a_at=3)
add("outro", ["That's Unit 8, and the end of AI Ethics and Safety in Practice. You can now find bias in data, test fairness, protect privacy, explain models, catch A I mistakes, build guardrails, and audit a complete system.",
 "Try it yourself: add a new group to the audit, like students from different regions, and see whether the fixed model still passes.",
 "If this course helped you, subscribe to Sigma AI Academy.",
 "There are more courses on the channel, from your first steps in A I to building your own apps. Thanks for learning with us, and see you in the next one."], next="Thanks for watching")

load_api(S, META["slug"])
if __name__ == "__main__": main(S, META)
