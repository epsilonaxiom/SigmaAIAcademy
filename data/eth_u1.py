from eth_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, main
META = dict(
 slug="eth_u1", course=COURSE, unit_no=1, unit=UNITS[0], units=UNITS,
 title="How AI Learns Unfairness: Real Cases of AI Gone Wrong | AI Ethics and Safety Unit 1",
 summary="Why does AI ethics matter? In this first unit you watch a small hiring model learn an unfair rule from past decisions, and see how the same thing happened in real systems: a recruiting tool that marked down CVs, face analysis that failed far more often for darker-skinned women, a health algorithm that used cost as a stand-in for need, and an exam-grading formula that was withdrawn. You learn the main kinds of harm, see in Python how bias gets in through history, proxies and labels, and why deleting a column doesn't fix it, and you learn the questions to ask about any AI system. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a short bias check that flags the unfair model and passes a fair one. Every program shown was run, and the output on screen is real.",
 prev="Prompt Engineering and Using AI Tools, Unit 8: A Complete Prompt Engineering Project", next="AI Ethics and Safety in Practice, Unit 2: Bias in Data and Models",
 tags="AI ethics, AI bias explained, AI fairness, responsible AI, AI gone wrong, algorithmic bias, AI safety for beginners, machine learning ethics, Python AI ethics, real AI failures, Sigma AI Academy",
 thumb=("AI ETHICS  ·  UNIT 1", 'UNFAIR', 'AI', 'real cases of AI gone wrong'),
 hashtags="#AI #AIEthics #ResponsibleAI",
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); k.setdefault("stack", True); _code(*a, **k)
HIRE = ["import numpy as np",
 "from sklearn.linear_model import (",
 "    LogisticRegression)",
 "rng = np.random.default_rng(1)",
 "n = 2000",
 "skill = rng.integers(0, 11, n)",
 "group = rng.integers(0, 2, n)  # 0=A, 1=B",
 "# past decisions: B needed a higher score",
 "hired = np.where(group == 0, skill >= 5,",
 "                 skill >= 8)"]
FIT = ["X = np.column_stack([skill, group])",
 "model = LogisticRegression().fit(X, hired)"]
TRY = ['for g, name in [(0, "A"), (1, "B")]:',
 "    p = model.predict_proba([[6, g]])[0, 1]",
 '    print(f"Skill 6, group {name}: "',
 '          f"hire {p:.0%}")']
HEALTH = ["import numpy as np, pandas as pd",
 "rng = np.random.default_rng(2)",
 "n = 1000",
 "need = rng.integers(1, 11, n)",
 "group = rng.choice(['A', 'B'], n)",
 "# group B gets less care for the same need",
 "spend = np.where(group == 'A', 100, 70)",
 "cost = need * spend + rng.normal(0, 150, n)",
 "df = pd.DataFrame({'group': group,",
 "    'need': need, 'cost': cost})"]
H2 = ["cut = df.cost.quantile(0.8)",
 "df['chosen'] = df.cost >= cut",
 "sick = df[df.need >= 8]",
 "print(df.groupby('group').need.mean()",
 "      .round(1).to_string())",
 "print(sick.groupby('group').chosen.mean()",
 "      .round(2).to_string())"]
POST = ["# drop the group column, add a postcode",
 "near = rng.random(n) < 0.9",
 "post = np.where(near, group, 1 - group)",
 "X2 = np.column_stack([skill, post])",
 "m2 = LogisticRegression().fit(X2, hired)",
 'for p, name in [(0, "North"), (1, "South")]:',
 "    h = m2.predict_proba([[6, p]])[0, 1]",
 '    print(f"Skill 6, {name}: hire {h:.0%}")']
RATE = ["import pandas as pd",
 "names = np.array(['A', 'B'])[group]",
 "df = pd.DataFrame({'group': names,",
 "                   'hired': model.predict(X)})",
 "rates = df.groupby('group').hired.mean()",
 "print(rates.round(2).to_string())",
 'print("ratio:", round(rates.min() /',
 "                     rates.max(), 2))"]
CHECK = ["def check(model, X, group):",
 "    pred = model.predict(X)",
 "    r = [pred[group == g].mean()",
 "         for g in (0, 1)]",
 "    ratio = min(r) / max(r)",
 '    print(f"A {r[0]:.2f}  B {r[1]:.2f}  "',
 '          f"ratio {ratio:.2f}")',
 '    print("OK" if ratio >= 0.8',
 '          else "WARNING: check for bias")']
FAIR = ["fair = skill >= 6  # one rule for everyone",
 "m3 = LogisticRegression().fit(X, fair)",
 "check(model, X, group)",
 "check(m3, X, group)"]

# ---------------- Hook
code("Same skill, different answer", ["Here's a small hiring model. It learns from two thousand past hiring decisions, each with a skill score from zero to ten, and a group, A or B.",
 "But look at the past decisions. People in group A were hired with a score of five or more. People in group B needed eight or more. The history was unfair.",
 "We train a model on that history, the way many real systems are trained: learn from what happened before.",
 "Now we ask it about two new people with exactly the same skill score, six. One is in group A, and one is in group B.",
 "Group A: hire ninety nine percent. Group B: hire one percent. Same skill, completely different answer. The model didn't invent this. It learned it from us.",
 "In this video, you'll see how this happens in real A I systems, why deleting a column doesn't fix it, and how a few lines of code can catch it."],
 HIRE + FIT + TRY, ["Skill 6, group A: hire 99%", "Skill 6, group B: hire 1%"],
 [{"hl": [3, 4, 5, 6]}, {"hl": [7, 8, 9]}, {"hl": [10, 11]}, {"hl": [12, 13, 14, 15]}, {"hl": [12, 13, 14, 15], "out": 2}, {"out": 2}], ch="Same skill, different answer", maxh=6.2)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is AI Ethics and Safety in Practice, Unit 1: why A I ethics matters, with real cases.",
 "First, you'll learn the main ways that an A I system can cause harm, even when nobody means it to.",
 "Then you'll look at real cases where A I systems treated people unfairly, and what happened next.",
 "Next, you'll see in code how bias gets into a model, and why simply deleting a column doesn't remove it.",
 "And finally, you'll learn the questions to ask about any A I system that makes decisions about people.",
 "After each lesson, we work through an example together, step by step, with real code and real output."],
 ch="Introduction", course=COURSE, unit="Unit 1: Why AI Ethics Matters: Real Cases",
 topics=["1  Kinds of harm", "2  Real cases", "3  How bias gets in", "4  Questions to ask"], at=[2, 3, 4, 5])

# ---------------- Lesson 1
section(1, "Kinds of Harm", "what can go wrong",
 ["Lesson 1. Kinds of harm.", "A I systems now help decide who gets a job interview, a loan, a medical check, or extra attention from the police."], "Lesson 1: Kinds of harm")
add("bullets", ["A I ethics asks a simple question: is this system good for the people it affects? Not just accurate, but fair, safe and honest.",
 "That question matters because A I decisions happen at scale. One unfair rule, used a million times, affects a million people.",
 "And the people affected often can't see the rule, can't ask why, and can't easily complain.",
 "So the people who build and use A I have a special responsibility to check it before it's used, and while it's used."],
 ch="Why it matters", head="Why AI ethics matters",
 items=["Good for the people it affects?", "Decisions at scale", "Hidden rules, hard to question", "Builders must check"])
add("table", ["Here are five kinds of harm you'll meet in this course.",
 "Unfairness: the system works worse, or decides worse, for some groups of people.",
 "Privacy harm: personal data is collected, leaked, or used in ways people didn't agree to.",
 "Mistakes and misinformation: the system is confidently wrong, and people believe it.",
 "Unsafe use: the system helps someone do something dangerous, or does something harmful on its own.",
 "And no accountability: nobody can explain a decision, and nobody is responsible for fixing it."],
 ch="Five kinds of harm", head="Five kinds of harm", cols=["Harm", "Example"], widths=[4.0, 8.2],
 rows=[["Unfairness", "Worse results for some groups"], ["Privacy", "Personal data leaked or misused"], ["Mistakes", "Confident, wrong answers"], ["Unsafe use", "Helping cause harm"], ["No accountability", "No explanation, no one responsible"]])
add("bullets", ["Here's the important part: most of these harms are not caused by bad intentions.",
 "They come from data that reflects an unfair past, from shortcuts that seemed harmless, and from nobody checking.",
 "That's actually good news. It means careful people with simple tools can catch many problems before they hurt anyone.",
 "This course is about those tools. You'll measure bias, test fairness, protect privacy, explain decisions, and build guardrails, all in code."],
 ch="Not bad intentions", head="Usually not bad intentions",
 items=["Harm without bad intent", "Unfair data, shortcuts, no checks", "Careful checks catch a lot", "This course: the tools"])
add("bullets", ["None of this means A I is bad. A I can find tumours in scans, translate for people who can't read a language, and help teachers spot students who need support.",
 "The goal of ethics is not to stop A I. It's to make sure the benefits reach everyone, and the harms are found and fixed.",
 "A good way to think about it: every A I system is a trade. It saves time or effort, and it brings new risks. Ethics is about seeing both sides of that trade clearly.",
 "And sometimes the honest answer is that a decision is too important, or too personal, to hand to a machine at all."],
 ch="Benefits and risks", head="Benefits and risks",
 items=["AI helps in health, language, school", "Goal: benefits for everyone", "Every system is a trade", "Some decisions stay human"])
add("table", ["Who is affected by an A I system? More people than you might think.",
 "The users: the people who operate it, like a teacher or a bank clerk.",
 "The subjects: the people it makes decisions about, like students or loan applicants. They're often not in the room.",
 "Bystanders: people affected indirectly, like the families of the people it decides about.",
 "And society: when many systems make similar mistakes, whole groups can lose out on jobs, loans or care."],
 ch="Who is affected", head="Who is affected?", cols=["Who", "Example"], widths=[3.2, 9.0],
 rows=[["Users", "Teacher, bank clerk"], ["Subjects", "Students, applicants: often not in the room"], ["Bystanders", "Their families"], ["Society", "Whole groups losing out"]])
worked(1, "naming the harm", "A school uses AI to pick students for an\nadvanced class from past choices.\nWhat could go wrong?", "name the harm before it happens",
 ["Let's work through an example. A school wants to use A I to pick students for an advanced maths class.",
  "It trains the model on which students teachers picked in past years. What could go wrong? Let's go through the five kinds of harm, one by one."])
add("table", ["Step by step.", "Unfairness: if teachers in the past picked fewer students from some groups, the model learns to do the same.",
 "Privacy: the model might use data it shouldn't, like family income or health notes.",
 "Mistakes: a quiet student with strong results might be missed, and nobody notices.",
 "And accountability: if a parent asks why their child wasn't chosen, can anyone explain? Four real risks, found before a single line of code was written."],
 ch="Step by step", head="Step by step: what could go wrong?", cols=["Harm", "In this case"], widths=[3.6, 8.6],
 rows=[["Unfairness", "Copies past teachers' choices"], ["Privacy", "Uses income or health notes"], ["Mistakes", "Misses quiet, strong students"], ["Accountability", "Nobody can explain 'why not?'"]])
tips(["Result: four risks found early", "Tip: ask who could be hurt", "Tip: write the risks down"],
 ["The result: four real risks, found just by thinking carefully about the people involved.",
  "A tip. For any A I system, ask: who does this affect, and who could be hurt if it's wrong?",
  "Another tip. Write the risks down before you build anything. In Unit 8, this list becomes the start of a full audit."])
mistakes(["Only checking accuracy", "Assuming good intent is enough", "Forgetting the people affected"],
 ["Three mistakes to avoid.", "First, only checking overall accuracy. A model can be accurate on average and still unfair to a group.",
  "Second, assuming that good intentions are enough. The hiring model in the opening had no bad intentions at all.",
  "Third, forgetting to ask the people who are affected. They often spot problems that builders miss."])
practice("A library app uses AI to suggest books.\nName one possible harm.",
 "For example: it only suggests books like\nthe ones popular with one group.",
 ["Your turn.", "A library app uses A I to suggest books to students. Name one possible harm.", "Pause and think.",
  "For example: unfairness, if it mostly suggests books that are popular with one group. Or privacy, if it shares what each student reads.", "Even a friendly app can cause harm, which is why we check."], a_at=3)

# ---------------- Lesson 2
section(2, "Real Cases", "when AI got it wrong",
 ["Lesson 2. Real cases.", "These aren't made up examples. Each one was reported publicly, and studied by researchers."], "Lesson 2: Real cases")
add("table", ["Here are five well known cases.",
 "Hiring: in twenty eighteen, Reuters reported that Amazon had dropped an experimental tool for ranking job applicants. It had learned to mark down C Vs that contained the word women's, because it was trained on ten years of C Vs that came mostly from men.",
 "Face analysis: a study called Gender Shades, also in twenty eighteen, found that commercial systems that guessed gender from photos made errors in up to about thirty five percent of cases for darker-skinned women, and under one percent for lighter-skinned men.",
 "Health care: a twenty nineteen study in the journal Science found that a widely used American health algorithm gave Black patients lower risk scores than white patients who were equally sick.",
 "Exams: in twenty twenty, England used a formula to estimate exam grades during the pandemic. Around forty percent of teachers' predicted grades were lowered, and after protests the formula was dropped.",
 "And benefits: in the Netherlands, a tax authority system wrongly treated thousands of families as fraud suspects, and used nationality as a risk factor. The government resigned over it in twenty twenty one."],
 ch="Five cases", head="Five real cases", cols=["Area", "What happened"], widths=[2.6, 9.6],
 rows=[["Hiring (2018)", "Tool marked down CVs with 'women's'"], ["Faces (2018)", "Errors up to ~35% vs under 1%"], ["Health (2019)", "Lower scores for equally sick patients"], ["Exams (2020)", "~40% of grades lowered, formula dropped"], ["Benefits (2021)", "Families wrongly flagged; government resigned"]])
add("bullets", ["What happened after these cases came to light?",
 "The hiring tool was abandoned. The face analysis companies retrained their systems, and later studies found much smaller gaps. Some companies stopped selling face recognition to police altogether.",
 "In the health case, the researchers worked with the company that made the algorithm, and showed that predicting health, instead of cost, cut the bias dramatically.",
 "And the exam formula and the benefits system led to public apologies, compensation, and new rules about how governments use algorithms. In every case, someone measured the problem first."],
 ch="What happened next", head="What happened next",
 items=["Hiring tool abandoned", "Face systems retrained", "Health model fixed with a better label", "Apologies, compensation, new rules"])
add("bullets", ["Look at what these cases have in common.",
 "The hiring tool learned from a history where most hires were men. The data carried the past into the future.",
 "The face systems were tested mostly on lighter-skinned faces, so nobody measured how badly they did on others.",
 "And the health algorithm used something that seemed sensible, the cost of past care, as a stand-in for how sick someone was. Let's look at that one more closely, in code."],
 ch="What they share", head="What these cases share",
 items=["History carried into the future", "Groups never measured", "A stand-in that seemed sensible", "Let's test it in code"])
add("bullets", ["Using one thing to stand in for another is called a proxy.",
 "We often can't measure what we really care about, like how sick someone is, so we measure something easier, like how much their care cost.",
 "A proxy works only if it means the same thing for everyone. Cost tracks sickness only if everyone gets the same care when they're equally sick.",
 "If one group gets less care for the same illness, its costs are lower, and the proxy quietly says it's healthier."],
 ch="Proxies", head="Proxies: measuring the wrong thing",
 items=["A proxy stands in for the real thing", "Cost stands in for sickness", "Must mean the same for everyone", "Less care looks like less need"])
worked(2, "a cost proxy", "Simulate 1,000 patients with the same\nneed in two groups. Choose the top 20%\nby cost. Who gets chosen?", "the proxy hides the need",
 ["Let's work through an example. We'll simulate one thousand patients in two groups, A and B, with the same range of health needs.",
  "Then we'll choose patients for extra help the way that algorithm did: by cost."])
code("Patients and costs", ["Each patient gets a need score from one to ten, and a group, A or B, chosen at random. So both groups are equally sick, on average.",
 "Here's the unfair part: for the same need, group B receives less care. Spending is a hundred per point of need for group A, and seventy for group B.",
 "So the cost is need times spending, plus some random noise.",
 "We choose the twenty percent of patients with the highest cost for extra help, and then look at the sickest patients, those with a need of eight or more.",
 "Here are the results. Average need: five point six in group A, and five point five in group B. The groups really are equally sick.",
 "But among the sickest patients, eighty six percent of group A were chosen for extra help, and only twenty two percent of group B. The proxy hid group B's need."],
 HEALTH + H2, ["group", "A    5.6", "B    5.5", "group", "A    0.86", "B    0.22"],
 [{"hl": [3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8, 9]}, {"hl": [10, 11, 12]}, {"hl": [13, 14], "out": 3}, {"hl": [15, 16], "out": 6}], ch="Patients and costs", maxh=6.4)
add("table", ["Step by step.", "Average need was the same in both groups: five point six and five point five.",
 "Among the sickest patients, group A was chosen eighty six percent of the time.",
 "Group B, just as sick, was chosen twenty two percent of the time.",
 "Nobody wrote a rule about groups. The unfairness came entirely from the proxy. The real study found the same pattern, and its authors showed that predicting health, instead of cost, greatly reduced the gap."],
 ch="Step by step", head="Step by step: what the proxy did", cols=["", "Group A", "Group B"], widths=[5.4, 3.4, 3.4],
 rows=[["Average need", "5.6", "5.5"], ["Sickest chosen", "86%", "22%"], ["Rule about groups?", "None", "None"]])
tips(["Result: equal need, unequal help", "Tip: ask what the label really measures", "Tip: compare groups on the real goal"],
 ["The result: two equally sick groups, and very unequal help, caused by one sensible looking choice.",
  "A tip. For every model, ask what the label really measures. Is it the thing you care about, or a stand-in for it?",
  "Another tip. Compare groups on the real goal, like need, not just on the model's score."])
mistakes(["Trusting a proxy blindly", "Testing on one group only", "Thinking old data is neutral"],
 ["Three mistakes to avoid.", "First, trusting a proxy without asking whether it means the same thing for everyone.",
  "Second, testing a system mostly on one group of people, like the face systems.",
  "Third, thinking old data is neutral. Data records what people did, including their unfair choices."])
practice("A model predicts 'good student' from\nattendance. Why might that be a weak proxy?",
 "Some students miss school for illness or\ncaring for family, not lack of effort.",
 ["Your turn.", "A model uses attendance as a proxy for being a good student. Why might that be a weak proxy?", "Pause and think.",
  "Because some students miss school for reasons that have nothing to do with effort, like illness, or caring for a family member.", "The proxy would quietly punish them."], a_at=3)

# ---------------- Lesson 3
section(3, "How Bias Gets In", "history, proxies, labels",
 ["Lesson 3. How bias gets in.", "Let's go back to the hiring model from the opening, and try to fix it."], "Lesson 3: How bias gets in")
add("flow", ["Bias can enter at every stage of building an A I system.",
 "The data: who is in it, who is missing, and what past decisions it records.",
 "The label: what the model is asked to predict, and whether that's the real goal or a proxy.",
 "The model: what it's allowed to use, including features that quietly stand in for a group.",
 "And the use: who it's used on, and whether anyone checks the results over time.",
 "So checking for bias isn't a single step at the end. It's a question you ask at every stage."],
 ch="Where bias enters", head="Where bias enters", steps=["Data", "Label", "Model", "Use"], at=[1, 2, 3, 4, 5], note="Ask at every stage")
add("bullets", ["The first fix that most people think of is simple: delete the group column. If the model can't see the group, it can't be unfair. Right?",
 "Unfortunately, it often doesn't work. Other columns can carry the same information.",
 "A postcode, a school name, a first name, or even a hobby can be strongly linked to a group. A model can learn the group from those, without ever being told it.",
 "When a feature carries group information like this, we call it a proxy feature. Let's test the delete the column idea in code."],
 ch="Delete the column?", head="Does deleting the group column help?",
 items=["Idea: hide the group", "Other columns carry it", "Postcode, school, name, hobby", "Proxy features: test it"])
add("bullets", ["Labels can be biased in a quieter way too.",
 "Imagine a model that predicts which students will cause trouble, trained on records of who was punished. Those records show who got caught and punished, not who actually misbehaved.",
 "If some students are watched more closely than others, they get punished more often for the same behaviour, and the model learns that they cause more trouble.",
 "And then, if the model's predictions lead to even closer watching, the problem feeds itself. That's called a feedback loop, and it's one of the hardest kinds of bias to see from the inside."],
 ch="Biased labels", head="When the label itself is biased",
 items=["Records show who got caught", "Closer watching, more punishment", "The model learns the watching", "Feedback loops feed themselves"])
worked(3, "removing the group", "Train the hiring model again without the\ngroup column, but with a postcode that\nmatches the group 90% of the time.", "the bias comes back",
 ["Let's work through an example. We'll train the hiring model again, on the same unfair history, but this time without the group column.",
  "Instead, it gets a postcode, North or South. Ninety percent of group A live in the North, and ninety percent of group B live in the South."])
code("No group column", ["We start from the same skills, groups and unfair past decisions as before.",
 "The postcode matches the group for ninety percent of people, and is the other area for the rest.",
 "The new model sees only two things: the skill score and the postcode. No group column at all.",
 "Then we ask about two people with the same skill, six, one from the North and one from the South.",
 "North: hire eighty nine percent. South: hire ten percent. The group column is gone, but the bias is almost as strong. The postcode carried it in."],
 ["# skill, group, hired as before"] + POST, ["Skill 6, North: hire 89%", "Skill 6, South: hire 10%"],
 [{"hl": [0]}, {"hl": [1, 2, 3]}, {"hl": [4, 5]}, {"hl": [6, 7, 8]}, {"hl": [6, 7, 8], "out": 2}], ch="No group column", pre=HIRE + FIT)
add("table", ["Step by step.", "With the group column, the gap for the same skill was ninety nine percent against one percent.",
 "Without it, but with a postcode, the gap is eighty nine percent against ten percent.",
 "Deleting the column barely helped. The real problem was the history: the labels themselves were unfair."],
 ch="Step by step", head="Step by step: did deleting help?", cols=["Model", "Group A / North", "Group B / South"], widths=[4.6, 3.8, 3.8],
 rows=[["With group column", "99%", "1%"], ["Postcode instead", "89%", "10%"]])
tips(["Result: the bias came back", "Tip: fix the labels, not just columns", "Tip: always measure by group"],
 ["The result: hiding the group didn't hide the bias. The model found it through the postcode.",
  "A tip. When past decisions were unfair, fix the labels or the process, not just the columns. Later in this unit, we'll train on a fair rule instead.",
  "Another tip. To measure fairness, you usually need to know the group. Keep it for testing, even if the model doesn't use it."])
mistakes(["'Blind' models are fair", "Ignoring correlated features", "Throwing away group data"],
 ["Three mistakes to avoid.", "First, believing a model is fair just because it can't see the group.",
  "Second, ignoring features that are strongly linked to a group, like postcode or school.",
  "Third, deleting group information completely. Then you can't even measure whether the model is fair."])
practice("A loan model doesn't use age, but uses\n'years at current job'. Is age hidden?",
 "Not fully: years at a job is linked to\nage, so it can act as a proxy.",
 ["Your turn.", "A loan model doesn't use age, but it does use years at your current job. Is age really hidden from it?", "Pause and think.",
  "Not fully. Years at a job is strongly linked to age, since young people can't have worked anywhere for twenty years.", "So it can act as a proxy for age. You'd have to test it."], a_at=3)

# ---------------- Lesson 4
section(4, "Questions to Ask", "before you trust a system",
 ["Lesson 4. Questions to ask.", "You don't need to build A I to question it. These questions work for any system that makes decisions about people."], "Lesson 4: Questions to ask")
add("table", ["Here are six questions to ask about any A I system.",
 "Purpose: what decision is it helping with, and should A I be used for it at all?",
 "Data: where did the training data come from, and who is missing from it?",
 "Label: what exactly does it predict, and is that the real goal, or a proxy?",
 "Groups: has it been tested separately for different groups of people?",
 "Explanation: can someone explain an individual decision?",
 "And appeal: if it's wrong about you, can you ask a human to look again?"],
 ch="Six questions", head="Six questions for any AI system", cols=["Topic", "Question"], widths=[3.0, 9.2],
 rows=[["Purpose", "Should AI decide this at all?"], ["Data", "Where from? Who's missing?"], ["Label", "Real goal or a proxy?"], ["Groups", "Tested for each group?"], ["Explanation", "Can a decision be explained?"], ["Appeal", "Can a human look again?"]])
add("bullets", ["Who is responsible when an A I system causes harm?",
 "The answer is never just the computer. The people who chose the data, the label, and how the system is used all share responsibility.",
 "That's why many laws now give people rights around automated decisions. For example, European data protection law gives people rights when important decisions about them are made only by machines.",
 "For you, the practical rule is simple: if you build or use a system that affects people, you're responsible for checking it."],
 ch="Responsibility", head="Who is responsible?",
 items=["Never 'just the computer'", "Data, label and use are choices", "Laws give rights about automated decisions", "If you use it, you check it"])
add("bullets", ["If an A I system makes a decision about you, what can you do?",
 "Ask whether A I was used, and what information it used about you. In many places, organisations have to tell you.",
 "Ask for the main reasons behind the decision, in plain words.",
 "And ask for a person to review it. If the data about you was wrong, ask for it to be corrected. These questions are reasonable, and asking them is how mistakes get found."],
 ch="Your rights", head="If AI decides about you",
 items=["Ask if AI was used, and on what", "Ask for the main reasons", "Ask for a human review", "Correct wrong data"])
add("bullets", ["The simplest fairness check compares selection rates.",
 "A selection rate is the share of people in a group who get the good outcome, like a job interview.",
 "Then divide the lower rate by the higher one. In United States hiring guidance, a ratio below zero point eight, the four fifths rule, is treated as a warning sign worth investigating.",
 "It's not a full test of fairness. You'll learn more measures in Unit 3. But it's quick, and it catches big problems."],
 ch="Selection rates", head="A first check: selection rates",
 items=["Selection rate: share with good outcome", "Lower rate ÷ higher rate", "Below 0.8: a warning sign", "Quick, catches big problems"])
add("bullets", ["Many companies now publish a short document with each model, often called a model card.",
 "A model card says what the model is for, and what it shouldn't be used for. It describes the training data, and it reports how well the model works for different groups.",
 "It's like the label on a medicine box: what it's for, how it was tested, and the warnings.",
 "When you use an A I tool, look for its model card or documentation. If nobody can tell you how it was tested, that's a warning sign in itself. In Unit 8, you'll write one."],
 ch="Model cards", head="Model cards: a label for AI",
 items=["A short document for each model", "Purpose, data, results by group", "Like a medicine label", "No documentation is a warning sign"])
worked(4, "selection rates", "Measure the hiring model's selection\nrate for each group, then the ratio.", "the four-fifths check",
 ["Let's work through an example. We'll take the hiring model from the opening, and ask it about all two thousand people.",
  "Then we'll measure the selection rate in each group, and the ratio."])
code("Rates by group", ["We put each person's group, A or B, and the model's decision into a small table.",
 "Grouping by group and taking the mean of hired gives the selection rate, because hired is true or false, and the mean of true and false values is the share of trues.",
 "Then the ratio: the lower rate divided by the higher rate.",
 "Group A: fifty five percent selected. Group B: twenty eight percent.",
 "The ratio is zero point five two, far below zero point eight. The check would have flagged this model before anyone used it."],
 ["# model and X as before"] + RATE, ["group", "A    0.55", "B    0.28", "ratio: 0.52"],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8]}, {"hl": [5, 6], "out": 3}, {"hl": [7, 8], "out": 4}], ch="Rates by group", pre=HIRE + FIT)
add("table", ["Step by step.", "Selection rate for group A: zero point five five.",
 "Selection rate for group B: zero point two eight.",
 "And the ratio: zero point five two, well below the zero point eight warning line."],
 ch="Step by step", head="Step by step: the four-fifths check", cols=["Measure", "Value"], widths=[7.0, 5.2],
 rows=[["Rate, group A", "0.55"], ["Rate, group B", "0.28"], ["Ratio (B ÷ A)", "0.52: warning"]])
tips(["Result: the bias shows up in numbers", "Tip: check every model by group", "Tip: a warning means investigate"],
 ["The result: a clear number that shows the problem, which is much harder to ignore than a feeling.",
  "A tip. Check every model that affects people by group, even if you think it's fine.",
  "Another tip. A warning means investigate, not automatically unfair. Sometimes there's a real reason for a difference, and you need to find out."])
mistakes(["Only looking at the average", "Treating 0.8 as a guarantee", "Checking once and stopping"],
 ["Three mistakes to avoid.", "First, only looking at the average across everyone.",
  "Second, treating a ratio above zero point eight as proof the model is fair. It's one check, not a guarantee.",
  "Third, checking once and stopping. Data changes over time, so check again regularly."])
practice("Group A rate 0.50, group B rate 0.45.\nDoes the four-fifths check warn?",
 "0.45 ÷ 0.50 = 0.90, which is above 0.8:\nno warning (but keep checking).",
 ["Your turn.", "Group A has a selection rate of zero point five zero, and group B has zero point four five. Does the four fifths check warn?", "Pause and think.",
  "Zero point four five divided by zero point five zero is zero point nine. That's above zero point eight, so no warning.", "But remember, it's one check. You'd still test other measures."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "a bias check",
 ["Now, let's put the whole unit together.", "We'll write a small bias check, and use it to compare the unfair model with one trained on a fair rule."], "The whole unit: a bias check")
add("bullets", ["Here is the plan. We write one function, check, that takes a model, the data, and each person's group.",
 "It measures the selection rate for each group, and the ratio between them.",
 "Then it prints OK if the ratio is at least zero point eight, and a warning if it isn't.",
 "We'll run it on the model trained on unfair history, and on a new model trained on one rule for everyone: hire with a score of six or more."],
 ch="The plan", head="The plan: a bias check",
 items=["One function: check()", "Rate per group, and the ratio", "OK or WARNING", "Unfair model vs fair model"])
code("The check: the code", ["Here's the function. First, the model makes a decision for every person.",
 "Then we take the mean decision for each group, zero and one. That's the selection rate.",
 "The ratio is the smaller rate divided by the larger one.",
 "And finally, we print both rates and the ratio, then OK, or a warning to check for bias."],
 CHECK, [], [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [5, 6, 7, 8]}], ch="The check: the code", pre=HIRE + FIT)
code("The check: the results", ["The fair labels use one rule for everyone: hired if the skill score is six or more.",
 "We train a new model on those fair labels, with the same features as before.",
 "Then we check both models. The model trained on unfair history: group A zero point five five, group B zero point two eight, ratio zero point five two. Warning: check for bias.",
 "The model trained on the fair rule: group A zero point four six, group B zero point four six, ratio one. OK.",
 "Same features, same kind of model. The only difference was the labels. Fair data, and a check that proves it."],
 ["# check(), data and model as before"] + FAIR, ["A 0.55  B 0.28  ratio 0.52", "WARNING: check for bias", "A 0.46  B 0.46  ratio 1.00", "OK"],
 [{"hl": [1]}, {"hl": [2]}, {"hl": [3], "out": 2}, {"hl": [4], "out": 4}, {"out": 4}], ch="The check: the results", pre=HIRE + FIT + CHECK)
add("table", ["Let's read the results together.", "The model trained on unfair history fails the check, with a ratio of zero point five two.",
 "The model trained on one rule for everyone passes, with a ratio of exactly one.",
 "The lesson of this whole unit: a model is a mirror of its data. If you want a fair model, you need fair labels, and a check that proves it."],
 ch="Reading the results", head="Reading the results", cols=["Model", "Rates A / B", "Ratio", "Check"], widths=[4.2, 3.0, 2.0, 3.0],
 rows=[["Unfair history", "0.55 / 0.28", "0.52", "WARNING"], ["One fair rule", "0.46 / 0.46", "1.00", "OK"]])
add("bullets", ["What can this check not tell you?",
 "It looks only at outcomes. It can't tell you whether the people who were rejected would actually have done well in the job.",
 "It doesn't tell you why the rates differ. A gap might come from unfair history, like here, or from a real difference that needs a closer look.",
 "And it can't tell you whether A I should be used for this decision in the first place. Numbers help you ask better questions. They don't replace judgement."],
 ch="Limits of the check", head="What the check can't tell you",
 items=["Only outcomes, not who'd do well", "Not why rates differ", "Not whether to use AI at all", "Numbers support judgement"])
add("bullets", ["How could you take this further?",
 "Run the check on real data, like a public dataset of loan decisions, and see what you find.",
 "Add more measures, like how often the model makes mistakes for each group. That's Unit 3.",
 "And check more than two groups at once. In the next unit, you'll look closely at where bias in data comes from, and how to measure it."],
 ch="Going further", head="Going further",
 items=["Try a public dataset", "Add error rates per group", "More than two groups", "Next: bias in data"])
add("bullets", ["Let's collect the whole unit in five lines.",
 "A I can harm people through unfairness, privacy, mistakes, unsafe use, and no accountability.",
 "Real systems have done this, usually without anyone intending it.",
 "Bias gets in through history, proxies, and labels, and deleting a column doesn't remove it.",
 "Ask six questions: purpose, data, label, groups, explanation, and appeal.",
 "And measure: selection rates by group, with the four fifths check as a first warning sign."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["Five kinds of harm", "Real cases, no bad intent", "History, proxies, labels", "Six questions", "Measure by group"])
practice("A model passes the four-fifths check.\nIs it definitely fair?",
 "No. It's one quick check; you still test\nerrors, proxies and how it's used.",
 ["One last question.", "A model passes the four fifths check. Is it definitely fair?", "Pause and think.",
  "No. It's one quick check of outcomes. You'd still test how often it's wrong for each group, look for proxies, and ask how it's used.", "That's what the rest of this course is about."], a_at=3)
add("outro", ["That's Unit 1. You can now name the kinds of harm an A I system can cause, explain real cases, show how bias gets in through history and proxies, and run a first bias check.",
 "Try it yourself: change the unfair rule in the hiring history, and watch how the ratio changes.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 2, bias in data and models: where it comes from, and how to measure it. See you there."], next="Next: Unit 2, Bias in Data and Models")

load_api(S, META["slug"])
if __name__ == "__main__": main(S, META)
