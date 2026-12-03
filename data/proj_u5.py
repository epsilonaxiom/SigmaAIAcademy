from proj_common import COURSE, UNITS, helpers, verify, csv_writer, student_rows
META = dict(
 slug="proj_u5", course=COURSE, unit_no=5, unit="Predicting Exam Scores", units=UNITS,
 title="Predict Exam Scores with Python (Linear Regression Project) | AI Projects for Beginners Unit 5",
 summary="Build an exam score predictor: a program that takes a student's study hours, sleep and missed classes, and predicts their score with an honest range. You check the data first and catch a typo that would have wrecked the model, fit a straight line with linear regression, and measure it with the mean absolute error against a simple baseline. Then you add more features, read what each number in the model means, and teach the program to refuse questions about students unlike anyone in its data. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program you can run yourself. Every program shown has been run, and the output on screen is its real output. The students in this dataset are made up for the course.",
 prev="AI Projects for Beginners, Unit 4: A Review Mood Detector", next="AI Projects for Beginners, Unit 6: A Homework Help Chatbot",
 tags="AI project for beginners, linear regression python, predict exam scores, regression project, mean absolute error, scikit-learn linear regression, data cleaning, outliers, extrapolation, python AI project, machine learning project, Sigma AI Academy",
 hashtags="#AIProjects #Python #LinearRegression",
 thumb=("AI PROJECTS  ·  UNIT 5", "PREDICT MY", "EXAM SCORE", "linear regression in Python"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); _code(*a, **k)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)

FILES = [csv_writer("students.csv", ["hours", "sleep", "missed", "score"], student_rows())]
IMP = ["import pandas as pd"]
LOAD = ['df = pd.read_csv("students.csv")']
ML = ["import sklearn.linear_model as lm", "import sklearn.model_selection as ms", "import sklearn.metrics as sm"]
CLEAN = ["d = df[df.hours <= 20]"]
SPLIT = ["tr, te = ms.train_test_split(", "    d, test_size=0.25, random_state=0)"]
XS = ['X = ["hours", "sleep", "missed"]']
FIT3 = ["model = lm.LinearRegression()", "model.fit(tr[X], tr.score)"]
ERR = ["guess = model.predict(te[X])", "err = sm.mean_absolute_error(te.score, guess)", "err = round(err)"]
PRED = ['NO = "can\'t say: no student studied that much"', "def predict(h, s, m):", "    if h > d.hours.max():", "        return NO", "    row = pd.DataFrame([[h, s, m]], columns=X)", "    p = int(round(model.predict(row)[0]))", '    return f"{p} (likely {p-err} to {p+err})"']
BASE = FILES + IMP + LOAD + ML + CLEAN
FINAL = BASE + SPLIT + XS + FIT3 + ERR + PRED
PTS = [(r[0], r[3]) for r in student_rows()[:32] if r[0] <= 20]

# ---------------- Hook
code("What you'll build", ["A student studies six hours a week, sleeps eight hours a night, and missed one class. Our program predicts sixty-five out of a hundred, most likely between sixty and seventy.",
 "Now a student who claims to study thirty hours a week. The first version of this program happily predicted a hundred and sixty-nine out of a hundred.",
 "The finished one refuses to guess, because nobody in its data studied anywhere near that much.",
 "In this video you'll build it, and you'll also catch a single typo in the data that would have made the whole model almost useless."],
 ["print(predict(6, 8, 1))", "print(predict(30, 8, 0))"],
 ["65 (likely 60 to 70)", "can't say: no student studied that much"], [{"hl": [0], "out": 1}, {"hl": [1]}, {"out": 2}, {}],
 ch="What you'll build", pre=FINAL, csc=0.75)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is AI Projects for Beginners, Unit 5: predicting exam scores.",
 "First, you'll plan the project, and check the data before you trust it.",
 "Then you'll draw the best straight line through the data, with linear regression.",
 "Next, you'll measure how far off the predictions are, and compare them with a simple guess.",
 "Then you'll add more information about each student, and read what the model learned.",
 "And finally, you'll teach the program its own limits, so it knows when not to answer.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 5: Predicting Exam Scores",
 topics=["1  Plan and check the data", "2  A line through the points", "3  How far off?", "4  More features", "5  Know the limits"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "Plan and Check the Data", "look before you train",
 ["Lesson 1. Plan, and check the data.", "Every project so far predicted a label, like spam or happy. This time we predict a number, and that's called regression."], "Lesson 1: Plan and check the data")
add("table", ["Here's the plan, in our five steps.",
 "The goal: predict a student's exam score out of a hundred, from a few facts about their habits, and give an honest range rather than one exact number.",
 "The data: a hundred and fifty students, with hours of study a week, hours of sleep a night, classes missed, and the score. These students are made up for this course, but they behave like real ones.",
 "The model: linear regression, which fits a straight line, and is easy to read.",
 "And the test: the average size of the error on students the model has never seen, compared with simply guessing the average score."],
 ch="The plan", head="The plan for our score predictor", cols=["Step", "Our choice"], widths=[2.6, 9.6],
 rows=[["Goal", "Habits in, score out of 100, with a range"], ["Data", "150 students: hours, sleep, missed, score"], ["Model", "Linear regression"], ["Test", "Average error on new students vs a guess"]])
code("Load and summarise", ["We load the students with pandas, and print the first three rows. The first student studied two point one hours a week, slept seven point six hours, missed seven classes, and scored thirty.",
 "Then describe gives a quick summary of every column. Here we keep only two rows of it: the mean, and the maximum.",
 "And look at the maximum for hours: seventy hours of study a week. That's ten hours every single day, on top of school. Something is wrong."],
 IMP + LOAD + ["print(df.head(3))", "s = df.describe().round(1)", 'print(s.loc[["mean", "max"]])'],
 ["   hours  sleep  missed  score", "0    2.1    7.6       7     30", "1    6.2    6.7       2     58", "2    2.1    5.9       0     43",
  "      hours  sleep  missed  score", "mean    6.0    7.2     2.3   59.0", "max    70.0    9.5    12.0   94.0"],
 [{"hl": [0, 1, 2], "out": 4}, {"hl": [3, 4], "out": 7}, {}], ch="Load and summarise", pre=FILES, csc=0.62)
code("Find the culprit", ["Let's find the row. We select every student with more than twenty hours a week.",
 "There's exactly one: row thirty-seven, seventy hours, with a score of seventy-one. Checking the original survey shows that the student wrote seven, and someone typed an extra zero.",
 "So we keep every row with twenty hours or less, and we're left with a hundred and forty-nine students. From now on, d is our clean data."],
 IMP + LOAD + ["print(df[df.hours > 20])"] + CLEAN + ["print(len(d))"],
 ["    hours  sleep  missed  score", "37   70.0    7.4       1     71", "149"],
 [{"hl": [2]}, {"out": 2}, {"hl": [3, 4], "out": 3}], ch="Find the culprit", pre=FILES)
worked(1, "spot the problem", "A summary of sleep, in hours a night:\nmin 4.5   mean 7.2   max 72.0\nWhat's wrong, and what's the\nmost likely cause?", "compare each number with real life",
 ["Let's work through an example. Here's another summary, this time for sleep, from a different survey.",
  "The minimum is four point five hours, the mean is seven point two, and the maximum is seventy-two."])
add("table", ["Step by step.",
 "First, the minimum: four and a half hours of sleep a night is short, but real. Some students do sleep that little.",
 "Next, the mean: seven point two hours is completely normal.",
 "Then the maximum: seventy-two hours a night is impossible, because a night has at most twenty-four hours.",
 "The most likely cause is a typing mistake, like seven point two with the point left out. So find that row, check it, and fix it or remove it before you train anything."],
 ch="Step by step", head="Step by step: is each number possible?", cols=["Number", "Value", "Possible?"], widths=[3.0, 3.4, 5.4],
 rows=[["min", "4.5", "yes, short but real"], ["mean", "7.2", "yes, normal"], ["max", "72.0", "no: a night has 24 hours"]])
tips(["Result: 72 is a typo, probably 7.2", "Tip: always look at min and max", "Tip: check before you delete"],
 ["The result: seventy-two is almost certainly a typo for seven point two.",
  "A tip: always look at the minimum and the maximum of every column before you train. Most typos hide at the extremes.",
  "And check a strange value before you delete it. Sometimes a surprising number is real, and it's the most interesting row in the data."])
practice("A column of exam scores, out of\n100, has a minimum of -5. Is that\nan error? What should you do?",
 "Yes: a score can't be below 0.\nFind the row, check the original,\nthen fix it or remove it.",
 ["Your turn now.", "A column of exam scores, out of a hundred, has a minimum of minus five. Is that an error, and what should you do?", "Pause the video, and think about it for a moment.",
  "Yes, it's an error, because a score can't be below zero.", "Find the row, check the original record, and then fix it or remove it."], a_at=3)

# ---------------- Lesson 2
section(2, "A Line Through the Points", "linear regression",
 ["Lesson 2. A line through the points.", "Let's start with the simplest possible model: one input, the hours of study, and a straight line."], "Lesson 2: A line through the points")
plot("Hours and scores", ["Here are some of our students. Each dot is one student, with their study hours along the bottom, and their exam score up the side.",
 "The dots clearly go up from left to right: more study, higher scores. But they're scattered, because study isn't the only thing that matters.",
 "Linear regression finds the one straight line that sits as close as possible to all the dots. Close means that the squared vertical gaps between the dots and the line are as small as possible.",
 "That line is our first model. To predict a score, find the hours along the bottom, go up to the line, and read off the score."],
 xr=[0, 12, 2], yr=[20, 100, 20], xlabel="hours", ylabel="score", x=-1.6, xl=8.6,
 points=[{"p": [h, s], "col": 1} for h, s in PTS], curves=[{"f": "35.2 + 4.24 * x", "col": 2, "label": "best line"}],
 steps=[{"points": list(range(len(PTS)))}, {"note": "More study, higher score"}, {"curves": [0]}, {"note": "Predict: go up to the line"}], lx=4.9)
code("Fit the line", ["In scikit-learn, it's two lines. We make a linear regression model, and fit it on the hours column, with the score as the answer.",
 "The model learns two numbers. The slope is four point two four: each extra hour of study a week adds about four points.",
 "And the intercept is thirty-five point two. That's the predicted score for a student who doesn't study at all.",
 "And here's what the typo would have done: with the seventy-hour row left in, the slope drops to just one point oh seven. A single wrong number made study look four times less useful."],
 ML[:1] + ['line = lm.LinearRegression()', 'line.fit(d[["hours"]], d.score)', "print(line.coef_.round(2))", "print(round(line.intercept_, 1))", "bad = lm.LinearRegression()", 'bad.fit(df[["hours"]], df.score)', "print(bad.coef_.round(2))"],
 ["[4.24]", "35.2", "[1.07]"], [{"hl": [1, 2]}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}, {"hl": [5, 6, 7], "out": 3}], ch="Fit the line", pre=BASE)
worked(2, "read the line", "score = 35.2 + 4.24 x hours\nPredict the score for 0, 5\nand 10 hours a week.", "multiply, then add",
 ["Let's work through an example. The line is a formula: score equals thirty-five point two, plus four point two four times the hours.",
  "Let's use it to predict scores for zero, five, and ten hours of study a week."])
add("table", ["Step by step.",
 "Zero hours: four point two four times zero is zero, so the prediction is just the intercept, thirty-five point two.",
 "Five hours: four point two four times five is twenty-one point two. Add thirty-five point two, and we get fifty-six point four.",
 "Ten hours: four point two four times ten is forty-two point four. Add thirty-five point two, and we get seventy-seven point six.",
 "Notice that every five extra hours adds the same amount, twenty-one point two points. That's what makes it a straight line."],
 ch="Step by step", head="Step by step: using the line", cols=["Hours", "4.24 x hours", "+ 35.2"], widths=[3.0, 4.2, 4.2],
 rows=[["0", "0.0", "35.2"], ["5", "21.2", "56.4"], ["10", "42.4", "77.6"]])
tips(["Result: 35.2, 56.4 and 77.6", "Tip: the slope is the effect of one unit", "Tip: a line can't see curves"],
 ["The result: thirty-five point two, fifty-six point four, and seventy-seven point six.",
  "A tip: the slope tells you the effect of one more unit of the input, here one more hour a week. It's the most useful number in the model.",
  "And remember that a straight line can't bend. If the real pattern curves, for example if extra study stops helping after a while, the line will miss it."])
practice("With the same line, a student\nscores 77.6. How many hours a\nweek does the line suggest?",
 "77.6 - 35.2 = 42.4,\nthen 42.4 / 4.24 = 10 hours.",
 ["Your turn now.", "With the same line, a student scores seventy-seven point six. How many hours a week of study does the line suggest?", "Pause the video, and work it out.",
  "Subtract the intercept: seventy-seven point six minus thirty-five point two is forty-two point four.", "Then divide by the slope: forty-two point four divided by four point two four is ten hours."], a_at=3)

# ---------------- Lesson 3
section(3, "How Far Off?", "the mean absolute error",
 ["Lesson 3. How far off?", "For a number, right or wrong doesn't work. Nobody predicts sixty-three exactly. So we measure how far off we are."], "Lesson 3: How far off?")
add("bullets", ["The mean absolute error, or MAE, is the simplest way to measure that. For each test student, take the gap between the true score and the predicted score.",
 "Ignore the sign, so that being five too high and five too low both count as five.",
 "Then take the average of all the gaps. That's the MAE, and it's measured in exam points, which makes it easy to explain.",
 "And always compare it with a baseline. Our baseline simply predicts the average training score for every student. A useful model must beat it clearly."],
 ch="The mean absolute error", head="The mean absolute error (MAE)",
 items=["Gap = true score - predicted score", "Ignore the sign", "Average the gaps: error in points", "Compare with a baseline guess"])
code("Test the line", ["We split the clean students into training and test sets, three quarters and one quarter, and fit the line on the training students only.",
 "On the test students, the line is off by seven point one points on average.",
 "And the baseline, which always predicts the training average of fifty-eight, is off by eleven point nine. So hours alone already cut the error by about forty percent."],
 SPLIT + ["line = lm.LinearRegression()", 'line.fit(tr[["hours"]], tr.score)', 'guess = line.predict(te[["hours"]])', "e = sm.mean_absolute_error(te.score, guess)", "print(round(e, 1))",
  "avg = [tr.score.mean()] * len(te)", "e = sm.mean_absolute_error(te.score, avg)", "print(round(e, 1))"],
 ["7.1", "11.9"], [{"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6], "out": 1}, {"hl": [7, 8, 9], "out": 2}], ch="Test the line", pre=BASE, csc=0.62)
worked(3, "MAE by hand", "Three test students:\ntrue 60, predicted 55\ntrue 72, predicted 75\ntrue 48, predicted 56\nWhat's the MAE?", "gaps, drop the signs, average",
 ["Let's work through an example. Here are three test students, each with their true score and the model's prediction.",
  "Let's work out the mean absolute error by hand."])
add("table", ["Step by step.",
 "Student one: the true score is sixty, and the prediction is fifty-five. The gap is five.",
 "Student two: seventy-two against seventy-five. The gap is minus three, but we drop the sign, so it's three.",
 "Student three: forty-eight against fifty-six. The gap is eight.",
 "Add the gaps: five, plus three, plus eight, makes sixteen. Divide by three, and the MAE is about five point three points."],
 ch="Step by step", head="Step by step: the mean absolute error", cols=["True", "Predicted", "Gap (no sign)"], widths=[3.2, 3.6, 4.4],
 rows=[["60", "55", "5"], ["72", "75", "3"], ["48", "56", "8"], ["", "Average", "16 / 3 = 5.3"]])
tips(["Result: MAE = 5.3 points", "Tip: MAE is in the units you predict", "Tip: always beat a baseline"],
 ["The result: an MAE of five point three points.",
  "A tip: the MAE is in the same units as what you predict, here exam points. That makes it easy to explain to a teacher or a student.",
  "And always compare it with a simple baseline. An error of seven points means nothing until you know that guessing the average gives twelve."])
practice("A model has an MAE of 12.1 points.\nGuessing the average gives 11.9.\nIs the model useful?",
 "No. It's slightly worse than\nguessing the average for\neveryone.",
 ["Your turn now.", "A model has an MAE of twelve point one points, and guessing the average gives eleven point nine. Is the model useful?", "Pause the video, and think about it for a moment.",
  "No, it isn't.", "It's actually slightly worse than simply guessing the average score for everyone."], a_at=3)

# ---------------- Lesson 4
section(4, "More Features", "sleep and missed classes",
 ["Lesson 4. More features.", "Study hours aren't the whole story. Let's give the model two more facts about each student."], "Lesson 4: More features")
code("Three features", ["The change is tiny. Instead of one column, we pass a list of three: hours, sleep, and missed classes.",
 "On the same test students, the error drops from seven point one to four point eight points. The extra facts really help.",
 "And to be sure that this isn't a lucky split, we cross-validate, like in Unit 4. The five folds give errors between four point six and five point six, about five on average."],
 XS + FIT3 + ["guess = model.predict(te[X])", "e = sm.mean_absolute_error(te.score, guess)", "print(round(e, 1))", "s = ms.cross_val_score(lm.LinearRegression(),", '        d[X], d.score, cv=5,', '        scoring="neg_mean_absolute_error")', "print((-s).round(1), round(-s.mean(), 1))"],
 ["4.8", "[4.8 4.9 5.6 4.9 4.6] 5.0"], [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5], "out": 1}, {"hl": [6, 7, 8, 9], "out": 2}], ch="Three features", pre=BASE + SPLIT, csc=0.62)
code("What it learned", ["Now the model has one number for each feature. Let's print them next to their names.",
 "Hours: four point two six. Each extra hour of study a week adds about four points, just like before.",
 "Sleep: two point four seven. Each extra hour of sleep a night adds about two and a half points.",
 "Missed: minus one point eight two. Each missed class costs almost two points. And the intercept is twenty-one point five."],
 ["for name, w in zip(X, model.coef_):", "    print(name, round(w, 2))", "print(round(model.intercept_, 1))"],
 ["hours 4.26", "sleep 2.47", "missed -1.82", "21.5"], [{"hl": [0, 1]}, {"out": 1}, {"out": 2}, {"hl": [2], "out": 4}], ch="What it learned", pre=BASE + SPLIT + XS + FIT3)
worked(4, "use the formula", "score = 21.5 + 4.26 x hours\n       + 2.47 x sleep\n       - 1.82 x missed\nStudent: 6 hours, 8 sleep, 1 missed", "one term at a time",
 ["Let's work through an example. With three features, the model is still just a formula, with one term for each feature.",
  "Let's predict the score of the student from the start of the video: six hours of study, eight hours of sleep, and one missed class."])
add("table", ["Step by step.",
 "Start with the intercept, twenty-one point five.",
 "Hours: four point two six times six is twenty-five point five six. Sleep: two point four seven times eight is nineteen point seven six.",
 "Missed: minus one point eight two times one is minus one point eight two.",
 "Add it all up: twenty-one point five, plus twenty-five point five six, plus nineteen point seven six, minus one point eight two, makes sixty-five. That's exactly what our program said."],
 ch="Step by step", head="Step by step: one term at a time", cols=["Term", "Calculation", "Value"], widths=[3.0, 5.0, 3.4],
 rows=[["Intercept", "", "21.50"], ["Hours", "4.26 x 6", "25.56"], ["Sleep", "2.47 x 8", "19.76"], ["Missed", "-1.82 x 1", "-1.82"], ["Total", "", "65.00"]])
tips(["Result: 65 points", "Tip: weights show the size of each effect", "Tip: a weight is not a cause"],
 ["The result: sixty-five points.",
  "A tip: the weights tell you how big each effect is, in the units of each feature. One hour of study is worth more than one hour of sleep here, but you can study only so many hours.",
  "And a weight shows a pattern, not a cause. Students who miss classes score lower, but the model can't tell you whether missing classes is the reason."])
practice("Same formula. Student B: 6 hours,\n8 sleep, but 5 missed classes.\nHow much lower than 65?",
 "4 more missed classes:\n4 x 1.82 = 7.28 points lower,\nabout 57.7.",
 ["Your turn now.", "Same formula. Student B also studies six hours and sleeps eight, but missed five classes. How much lower is their predicted score than sixty-five?", "Pause the video, and work it out.",
  "That's four more missed classes, and four times one point eight two is seven point two eight points.", "So student B's predicted score is about fifty-seven point seven."], a_at=3)

# ---------------- Lesson 5
section(5, "Know the Limits", "ranges, and when not to answer",
 ["Lesson 5. Know the limits.", "A good predictor says how sure it is, and it refuses questions it can't answer."], "Lesson 5: Know the limits")
code("Beyond the data", ["Let's ask the model about a student who studies thirty hours a week, sleeps eight hours, and never misses a class.",
 "It predicts a hundred and sixty-nine point two, on a test that's out of a hundred.",
 "The model isn't broken. It just follows its straight line far beyond any student it has seen. The most anyone studied in our data was twelve hours. Predicting outside the range of your data is called extrapolation, and it's rarely safe."],
 ["row = pd.DataFrame([[30, 8, 0]], columns=X)", "print(model.predict(row).round(1))", "print(d.hours.max())"],
 ["[169.2]", "12.0"], [{"hl": [0]}, {"hl": [1], "out": 1}, {"hl": [2], "out": 2}], ch="Beyond the data", pre=BASE + SPLIT + XS + FIT3)
code("An honest answer", ["So our final predict function does two extra things. First, if the hours are more than anyone in the data studied, it refuses to answer.",
 "Second, instead of one exact number, it gives a range of plus or minus the test error. We round the MAE of four point eight to five points.",
 "So for six hours, eight hours of sleep and one missed class, it says sixty-five, likely sixty to seventy.",
 "And for thirty hours, it says that it can't say, because no student studied that much. Both answers are honest."],
 ERR + PRED + ["print(predict(6, 8, 1))", "print(predict(30, 8, 0))"],
 ["65 (likely 60 to 70)", "can't say: no student studied that much"],
 [{"hl": [3, 5, 6]}, {"hl": [0, 1, 2, 9]}, {"hl": [10], "out": 1}, {"hl": [11], "out": 2}], ch="An honest answer", pre=BASE + SPLIT + XS + FIT3, csc=0.6)
worked(5, "safe or not?", "Our data: hours 0 to 12,\nsleep 4.5 to 9.5, missed 0 to 12.\nWhich questions are safe?\nA: 8, 7, 2   B: 3, 3, 0   C: 11, 9, 10", "check every feature against its range",
 ["Let's work through an example. Here are the ranges of all three features in our data.",
  "We have three new students, A, B and C. Let's decide which predictions we can trust."])
add("table", ["Step by step.",
 "Student A: eight hours, seven hours of sleep, two missed classes. Every value is well inside the data, so the prediction is safe.",
 "Student B: three hours, but only three hours of sleep a night. That's below the smallest value in our data, four point five, so the prediction isn't safe.",
 "Student C: eleven hours, nine hours of sleep, and ten missed classes. Each value is inside its range, so it's mostly safe. But very few students study a lot and also miss ten classes, so be careful.",
 "So A is safe, B is not, and C is allowed, but with less confidence. Our program only checks hours, so a better version would check all three."],
 ch="Step by step", head="Step by step: inside the data?", cols=["Student", "Values", "Verdict"], widths=[2.4, 3.6, 6.0],
 rows=[["A", "8, 7, 2", "safe: all inside"], ["B", "3, 3, 0", "not safe: sleep below 4.5"], ["C", "11, 9, 10", "inside, but a rare mix"]])
tips(["Result: A safe, B not, C careful", "Tip: check every input's range", "Tip: give a range, not one number"],
 ["The result: A is safe, B isn't, and C needs care.",
  "A tip: check the range of every input, not just one. Each feature can push the model outside what it knows.",
  "And give a range, not a single number. Sixty-five, likely sixty to seventy, is far more honest than sixty-five point zero."])
mistakes(["Training before checking the data", "Judging a regression without a baseline", "Trusting predictions outside the data", "Reading weights as causes"],
 ["Before we put it all together, here are four common mistakes to avoid.",
  "Training before checking the data. One typo cut our slope from four point two to one point one.",
  "Judging a regression model without a baseline, so that you don't know whether the error is good or bad.",
  "Trusting predictions far outside the data, like a hundred and sixty-nine out of a hundred.",
  "And reading the weights as causes. They show patterns in the data, and that's all."])
practice("Your model's MAE is 5. A teacher\nasks: \"Will this student get\nexactly 72?\" What do you say?",
 "No one can promise that. The\nprediction is 72, but 67 to 77\nis a fair range.",
 ["Your turn now.", "Your model's MAE is five. A teacher asks: will this student get exactly seventy-two? What do you say?", "Pause the video, and think about it for a moment.",
  "Nobody can promise an exact score.", "The prediction is seventy-two, but anywhere from sixty-seven to seventy-seven is a fair range."], a_at=3)

# ---------------- Putting it together
add("section", ["Now let's put everything together into one complete program: your exam score predictor, from start to finish.",
 "It loads and cleans the data, trains and tests the model, and then answers questions that you type in."],
 ch="Putting it all together: the complete program", tag="Putting it all together", color="#ffd166", title="A Score Predictor, Start to Finish", sub="check, train, test, answer")
add("flow", ["The program has four parts.",
 "Part one loads the students, and removes the typo.",
 "Part two splits the data, and trains the model on three features.",
 "Part three measures the test error, and uses it for the range.",
 "And part four is the tool: a predict function, and a loop that asks for each student's habits."],
 ch="The plan", head="The plan", steps=["1 Load, clean", "2 Train", "3 Test", "4 Answer"], note="One program, from a CSV file to a working tool", at=[1, 2, 3, 4, 4])
code("Parts 1 to 3", ["Parts one to three. We load the students, keep the rows with twenty hours or less, split them, and train on the three features.",
 "Then we measure the test error, round it, and print it: five points. That's the size of the range our tool will give."],
 IMP + LOAD + ML + CLEAN + SPLIT + XS + FIT3 + ERR + ['print("error:", err)'],
 ["error: 5"], [{"hl": list(range(0, 11))}, {"hl": [11, 12, 13, 14], "out": 1}], ch="Parts 1 to 3", pre=FILES, maxh=6.3, y=-0.65, csc=0.55)
LOOP = PRED + ["while True:", '    h = input("Hours a week (blank = stop): ")', '    if h == "":', "        break", '    s = float(input("Sleep a night: "))', '    m = int(input("Classes missed: "))', "    print(predict(float(h), s, m))"]
code("Part 4: use it", ["Part four. The predict function from Lesson 5, and a loop that asks for the three habits, until you leave the hours blank.",
 "Let's try a student who studies nine hours, sleeps seven and a half, and missed two classes. The prediction is seventy-five, likely seventy to eighty.",
 "Now a student with two hours, six hours of sleep, and six missed classes: thirty-four, likely twenty-nine to thirty-nine. That's a student who could use some help.",
 "And a blank line ends the program. That's a complete score predictor, which is honest about its errors and its limits."],
 LOOP, ["Hours a week (blank = stop): 9", "Sleep a night: 7.5", "Classes missed: 2", "75 (likely 70 to 80)",
        "Hours a week (blank = stop): 2", "Sleep a night: 6", "Classes missed: 6", "34 (likely 29 to 39)", "Hours a week (blank = stop): "],
 [{"hl": list(range(0, 14))}, {"out": 4}, {"out": 8}, {"out": 9}], ch="Part 4: use it", pre=FINAL[:-len(PRED)],
 stdin=["9", "7.5", "2", "2", "6", "6", ""], maxh=6.3, y=-0.65, csc=0.55)
add("table", ["Let's collect the whole unit in one table.",
 "The data: a hundred and fifty students, with one typo found and removed.",
 "The model: linear regression on hours, sleep and missed classes.",
 "The test: a mean absolute error of four point eight points, against eleven point nine for guessing the average.",
 "And use: a prediction with a range of plus or minus five, and a refusal for students outside the data."],
 ch="The unit in one table", head="The unit in one table", cols=["Step", "What we did"], widths=[2.6, 9.6],
 rows=[["Data", "150 students, one typo removed: 149"], ["Model", "Linear regression: hours, sleep, missed"], ["Test", "MAE 4.8 points vs 11.9 for the average"], ["Use", "Score +/- 5, refuses outside the data"]])
add("outro", ["That's Unit 5 of AI Projects for Beginners. You've built a score predictor that checks its data, measures its error, and knows its limits.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next time, you'll build a homework help chatbot, which finds the best answer to a question from a set of notes."], next="Unit 6: A Homework Help Chatbot")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
