from proj_common import COURSE, UNITS, helpers, verify, csv_writer, student_rows, notes_rows
META = dict(
 slug="proj_u8", course=COURSE, unit_no=8, unit="Your Own AI App, Start to Finish", units=UNITS,
 title="Build Your Own AI App in Python, Start to Finish | AI Projects for Beginners Unit 8",
 summary="Turn AI models into a real app. You plan an app with a simple checklist, train your models once and save them to files, and build a menu-driven Study Buddy app that predicts exam scores and answers homework questions, using the models from Units 5 and 6. Then you handle bad input without crashing, write automatic tests that catch a real bug, and make the app learn from its users by logging the questions it couldn't answer. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with the complete app running from start to finish. Every program shown has been run, and the output on screen is its real output.",
 prev="AI Projects for Beginners, Unit 7: A Shape Sorter with a Neural Network", next="Prompt Engineering and Using AI Tools (next course)",
 tags="AI project for beginners, build an AI app python, python app project, joblib save model, deploy machine learning model, testing python code, assert, input validation, AI app tutorial, python AI project, Sigma AI Academy",
 hashtags="#AIProjects #Python #BuildAnApp",
 thumb=("AI PROJECTS  ·  UNIT 8", "BUILD YOUR", "OWN AI APP", "start to finish in Python"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); _code(*a, **k)

FILES = [csv_writer("students.csv", ["hours", "sleep", "missed", "score"], student_rows()),
         csv_writer("notes.csv", ["question", "answer", "extra"], notes_rows())]
TR_IMP = ["import joblib", "import pandas as pd", "import sklearn.linear_model as lm", "import sklearn.feature_extraction.text as fe"]
TR_SCORE = ['df = pd.read_csv("students.csv")', "d = df[df.hours <= 20]", 'X = ["hours", "sleep", "missed"]', "model = lm.LinearRegression()", "model.fit(d[X], d.score)",
            'pack = {"model": model, "err": 5,', '        "max_hours": d.hours.max()}', 'joblib.dump(pack, "scores.joblib")']
TR_HELP = ['notes = pd.read_csv("notes.csv").fillna("")', 'SKIP = ("what is the a an how do does did i "', '    "to of in and why can you my me it "', '    "for are be this that on who when where "', '    "we was").split()',
           'text = (notes.question + " " + notes.answer', '        + " " + notes.extra)', "vec = fe.TfidfVectorizer(stop_words=SKIP)", "M = vec.fit_transform(text)",
           'pack = {"vec": vec, "M": M,', '        "answers": list(notes.answer)}', 'joblib.dump(pack, "helper.joblib")']
TRAIN_ALL = TR_IMP + TR_SCORE + TR_HELP
APP_IMP = ["import joblib", "import textwrap as tw", "import pandas as pd", "import sklearn.metrics.pairwise as pw", 'sp = joblib.load("scores.joblib")', 'hp = joblib.load("helper.joblib")']
SCORE_OLD = ['X = ["hours", "sleep", "missed"]', "def predict_score(h, s, m):", '    if h > sp["max_hours"]:', '        return "can\'t say: outside my data"', "    row = pd.DataFrame([[h, s, m]], columns=X)",
             '    p = round(sp["model"].predict(row)[0])', '    e = sp["err"]', '    return f"{p} (likely {p-e} to {p+e})"']
SCORE = [l if "if h >" not in l else '    if not 0 <= h <= sp["max_hours"]:' for l in SCORE_OLD]
ASK = ["def log(q):", '    with open("unanswered.txt", "a") as f:', '        f.write(q + "\\n")', "def ask(q):", '    v = hp["vec"].transform([q])', '    s = pw.cosine_similarity(v, hp["M"])[0]',
       "    best = s.argmax()", "    if s[best] < 0.15:", "        log(q)", '        return "Sorry, no notes on that."', '    return tw.fill(hp["answers"][best], 40)']
NUMS = ["def numbers():", "    h = float(input(\"Study hours a week: \"))", "    s = float(input(\"Sleep hours a night: \"))", "    m = int(input(\"Classes missed: \"))", "    return h, s, m"]
MENU = ["while True:", '    c = input("1 score, 2 help, q quit: ")', '    if c == "q":', "        break", '    elif c == "1":', "        try:", "            print(predict_score(*numbers()))",
        "        except ValueError:", '            print("Please type numbers only.")', '    elif c == "2":', '        print(ask(input("Question: ")))', "    else:", '        print("Please type 1, 2 or q.")']
APP = APP_IMP + SCORE + ASK + NUMS
PRE_APP = FILES + TRAIN_ALL

# ---------------- Hook
code("What you'll build", ["This is Study Buddy, a complete app that we'll build in this video. We pick option one, and type a student's habits: six hours of study, eight hours of sleep, one missed class. It predicts sixty-five, likely sixty to seventy.",
 "Then option two, and a question: why is it hot in summer? It answers from the class notes.",
 "And when we type letters instead of numbers, it doesn't crash. It asks politely for numbers. In this final unit, you'll put the models from Units 5 and 6 into one app, test it, and make it learn from its users."],
 ["# python study_buddy.py"],
 ["1 score, 2 help, q quit: 1", "Study hours a week: 6", "Sleep hours a night: 8", "Classes missed: 1", "65 (likely 60 to 70)",
  "1 score, 2 help, q quit: 2", "Question: why is it hot in summer", "The Earth is tilted, so each half gets", "more direct sunlight for part of the", "year.",
  "1 score, 2 help, q quit: 1", "Study hours a week: six", "Please type numbers only.", "1 score, 2 help, q quit: q"],
 [{"out": 5}, {"out": 10}, {"out": 14}], ch="What you'll build", pre=PRE_APP + APP + MENU, stdin=["1", "6", "8", "1", "2", "why is it hot in summer", "1", "six", "q"], csc=0.55, maxh=6.0, y=-0.6)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is AI Projects for Beginners, Unit 8, the final unit: your own AI app, start to finish.",
 "First, you'll plan an app, and choose a project that's the right size.",
 "Then you'll train your models once, and save them to files.",
 "Next, you'll build the app around them, and make it handle bad input.",
 "Then you'll write automatic tests, and catch a real bug.",
 "And finally, you'll make the app learn from the questions people actually ask.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 8: Your Own AI App, Start to Finish",
 topics=["1  Plan your app", "2  Train once, save", "3  Build the app", "4  Test the app", "5  Learn from users"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "Plan Your App", "pick the right size of project",
 ["Lesson 1. Plan your app.", "A model on its own isn't something people can use. An app wraps it in a way that anyone can run, without reading the code."], "Lesson 1: Plan your app")
add("table", ["Every project in this course followed the same five steps. An app adds one more question: who will use it, and how?",
 "Here's the plan for our app, called Study Buddy. The goal: help a student plan their week. It predicts an exam score from study habits, and it answers homework questions from class notes.",
 "The data and the models come from Units 5 and 6: the students file, with linear regression, and the notes file, with TF-IDF.",
 "The users: students at a computer, typing into a simple text menu.",
 "And the test: automatic checks that every feature still works after every change."],
 ch="The plan", head="The plan for Study Buddy", cols=["Step", "Our choice"], widths=[2.6, 9.6],
 rows=[["Goal", "Predict a score; answer homework questions"], ["Models", "Unit 5 regression + Unit 6 help bot"], ["Users", "Students, using a text menu"], ["Test", "Automatic checks after every change"]])
add("bullets", ["Before you start your own app, check your idea against four questions.",
 "Is it small? Can you build a first version in a weekend? A tiny app that works beats a huge app that never finishes.",
 "Do you have data? Can you collect, write, or generate at least a hundred labelled examples?",
 "Can you measure it? Do you know what a good score would be, and what simple baseline it has to beat? And will someone use it? Even one real user teaches you more than any test."],
 ch="A good first project", head="Four questions for your idea",
 items=["Is it small?", "Do you have data?", "Can you measure it?", "Will someone use it?"])
worked(1, "rate three ideas", "A: an app that writes any essay\nB: an app that sorts your photos\n   into pets / people / food\nC: an app that predicts tomorrow's\n   stock prices", "use the four questions",
 ["Let's work through an example. Here are three app ideas from students.",
  "Let's rate each one with our four questions: small, data, measurable, and useful."])
add("table", ["Step by step.",
 "Idea A, an app that writes any essay: it's not small at all, it needs huge amounts of text, and a good essay is hard to measure. It fails three of the four questions.",
 "Idea B, a photo sorter for pets, people and food: it's small, you already have photos to label, accuracy is easy to measure, and you'd use it yourself. It passes all four.",
 "Idea C, predicting tomorrow's stock prices: there's plenty of data, but prices are mostly unpredictable from past prices, so even experts can't beat simple baselines reliably.",
 "So idea B is the one to build. It's the same kind of project as our shape sorter in Unit 7."],
 ch="Step by step", head="Step by step: rating ideas", cols=["Idea", "Small", "Data", "Measurable", "Verdict"], widths=[2.2, 2.0, 2.0, 2.6, 3.4],
 rows=[["A: essays", "no", "huge", "hard", "too big"], ["B: photos", "yes", "yes", "yes", "build it"], ["C: stocks", "yes", "yes", "rarely works", "avoid"]])
tips(["Result: build idea B", "Tip: start with the smallest useful version", "Tip: reuse what you've built"],
 ["The result: build idea B, the photo sorter.",
  "A tip: start with the smallest version that's still useful. You can always add features once the first version works.",
  "And reuse what you've already built. Study Buddy is mostly code from Units 5 and 6, put together in a new way."])
practice("Idea D: an app that tells you\nwhich of your 200 saved recipes\nfits the food in your fridge.\nRate it with the four questions.",
 "Small: yes. Data: your 200\nrecipes. Measurable: yes, does it\nsuggest one you'd cook? Useful: yes.",
 ["Your turn now.", "Idea D: an app that tells you which of your two hundred saved recipes fits the food in your fridge. Rate it with the four questions.", "Pause the video, and think about it for a moment.",
  "It's small, and the data is your own two hundred recipes.", "You can measure whether it suggests a recipe you'd really cook, and you'd use it every week. It's a great first project, a lot like our help bot."], a_at=3)

# ---------------- Lesson 2
section(2, "Train Once, Save", "models in files",
 ["Lesson 2. Train once, and save.", "Until now, every program trained its model from scratch each time it ran. A real app trains once, saves the model, and then just loads it."], "Lesson 2: Train once, save")
add("compare", ["So we split the work into two programs.",
 "The training program loads the data, trains the models, checks them, and saves them to files. You run it only when the data changes.",
 "The app loads the saved models, and answers users. It starts quickly, and it doesn't need the training data at all.",
 "This is how real AI apps work. The model is trained once, often on a powerful computer, and the saved file is copied to wherever the app runs."],
 ch="Two programs", head="Two programs",
 left=dict(title="train_models.py", items=["Loads the data", "Trains and checks", "Saves model files"], color="#a78bfa"),
 right=dict(title="study_buddy.py", items=["Loads model files", "Answers users", "Starts quickly"], color="#06d6a0"))
code("Train and save", ["Here's the training program. First, the score model from Unit 5: load the students, remove the typo, and fit the linear regression on the three features.",
 "Then we save it with joblib, a library that saves Python objects to files. We save a small dictionary, called a pack: the model, the error of five points that we measured in Unit 5, and the highest number of study hours in the data.",
 "Then the help bot from Unit 6: the notes, the skip words, the joined text, and the TF-IDF vectorizer.",
 "And we save its pack too: the vectorizer, the matrix of note weights, and the list of answers. Two files, and the training is done."],
 TRAIN_ALL, [], [{"hl": [0, 1, 2, 3, 4, 5, 6, 7, 8]}, {"hl": [9, 10, 11]}, {"hl": list(range(12, 21))}, {"hl": [21, 22, 23]}], ch="Train and save", run=False, maxh=6.3, y=-0.65, csc=0.48)
code("Load and use", ["And here's the start of the app. It loads both packs with joblib dot load. No CSV files, and no training.",
 "We can look inside a pack. The score pack holds the model, the error, and the max hours, twelve point zero.",
 "And the model works straight away. Its three weights, for hours, sleep and missed classes, are exactly the ones we trained."],
 APP_IMP + ["print(list(sp))", 'print(sp["max_hours"])', 'print(sp["model"].coef_.round(2))'],
 ["['model', 'err', 'max_hours']", "12.0", "[ 4.21  2.37 -1.84]"], [{"hl": [0, 4, 5]}, {"hl": [6, 7], "out": 2}, {"hl": [8], "out": 3}], ch="Load and use", pre=PRE_APP, csc=0.62)
worked(2, "why save the model?", "Training takes 2 seconds.\nThe app runs 500 times a day.\nTraining each time vs once:\nhow much time is wasted a day?", "multiply, then compare",
 ["Let's work through an example. Our models train quickly, but small costs add up when an app is used a lot.",
  "Suppose training takes two seconds, and the app is started five hundred times a day."])
add("table", ["Step by step.",
 "Training every time: five hundred starts, times two seconds, is a thousand seconds a day. That's almost seventeen minutes of waiting, spread across your users.",
 "Training once and saving: two seconds, once, plus a tiny load time on each start.",
 "And the gap grows with the model. Our shape sorter took about a minute to train. Big language models take months, so nobody could ever retrain them on every start.",
 "So: train once, save, and load. It's faster, and every user gets exactly the same, tested model."],
 ch="Step by step", head="Step by step: train every time, or once?", cols=["Approach", "Time per day", "Same model for all?"], widths=[3.8, 4.0, 4.2],
 rows=[["Train every start", "500 x 2 s = 1,000 s", "not always"], ["Train once, load", "2 s + tiny loads", "yes, always"]])
tips(["Result: about 17 minutes a day saved", "Tip: save what the app needs, together", "Tip: retrain when the data changes"],
 ["The result: about seventeen minutes of waiting saved every day.",
  "A tip: save everything the app needs together, like the model, its measured error and its limits, so that they can never get out of step.",
  "And retrain only when the data changes, then run your tests before you replace the saved file."])
practice("Your saved model file is from\nlast month. You've since added\n100 new students to the data.\nWhat should you do?",
 "Rerun the training program,\nrecheck the error, run the tests,\nthen replace the saved file.",
 ["Your turn now.", "Your saved model file is from last month. Since then, you've added a hundred new students to the data. What should you do?", "Pause the video, and think about it for a moment.",
  "Rerun the training program, and check that the error is still as good, or better.", "Then run your tests, and only then replace the saved file that the app loads."], a_at=3)

# ---------------- Lesson 3
section(3, "Build the App", "functions, a menu, and bad input",
 ["Lesson 3. Build the app.", "The app is a few small functions, and a menu loop that calls them."], "Lesson 3: Build the app")
code("Two features", ["The first feature, predict score, is our function from Unit 5, now reading the model, the error and the limit from the saved pack.",
 "The second, ask, is the help bot from Unit 6. One new line: when it has no notes on a question, it calls log, which writes the question into a file called unanswered dot text. We'll use that file in Lesson 5.",
 "Each feature is a function with one job. That makes the app easy to read, and easy to test."],
 SCORE_OLD + ASK, [], [{"hl": list(range(0, 8))}, {"hl": list(range(8, 19))}, {}], ch="Two features", run=False, maxh=6.3, y=-0.65, csc=0.5)
code("The menu", ["The numbers function asks for the three habits. Float and int turn the typed text into numbers.",
 "The menu loop shows three choices, one, two or q, and calls the matching function. Anything else gets a polite reminder.",
 "And this try and except block is what stops the crash. If someone types six in letters, float raises a value error. Instead of crashing, we catch it, print a message, and show the menu again."],
 NUMS + MENU, [], [{"hl": [0, 1, 2, 3, 4]}, {"hl": [5, 6, 7, 8, 9, 14, 15, 16, 17]}, {"hl": [10, 11, 12, 13]}], ch="The menu", run=False, maxh=6.3, y=-0.65, csc=0.5)
worked(3, "trace the menu", "The user types, in order:\n\"3\", then \"1\", \"7\", \"abc\",\nthen \"q\".\nWhat does the app print?", "follow the loop one input at a time",
 ["Let's work through an example. Tracing a loop by hand is the best way to be sure what it does.",
  "The user types three, then one, then seven, then a b c, and then q."])
add("table", ["Step by step.",
 "Input three: it isn't one, two or q, so the else branch prints: please type one, two or q.",
 "Input one: the app calls numbers, which asks for hours of study. The user types seven, which works. Then it asks for sleep, and the user types a b c.",
 "Float can't turn a b c into a number, so it raises a value error. The except block prints: please type numbers only. And the loop shows the menu again.",
 "Input q: the loop breaks, and the app ends. No crash at any point."],
 ch="Step by step", head="Step by step: tracing the menu", cols=["Input", "What happens", "Printed"], widths=[1.8, 5.4, 4.8],
 rows=[["3", "else branch", "Please type 1, 2 or q."], ["1, 7", "numbers(): hours = 7.0", "Hours of sleep a night:"], ["abc", "ValueError, caught", "Please type numbers only."], ["q", "break", "(app ends)"]])
tips(["Result: three messages, no crash", "Tip: never trust typed input", "Tip: one function, one job"],
 ["The result: three messages, and no crash.",
  "A tip: never trust typed input. People make typos, press enter by accident, and type words where you expect numbers.",
  "And give each function one job. Small functions are easy to check, and easy to reuse in your next app."])
practice("What happens if the user just\npresses Enter at \"Question:\"\nin option 2?",
 "ask(\"\") scores 0 against every\nnote, so it logs \"\" and replies\n\"Sorry, no notes on that.\"",
 ["Your turn now.", "What happens if the user just presses enter at the question prompt, in option two?", "Pause the video, and think about it for a moment.",
  "Ask gets an empty question, which scores zero against every note.", "So it logs an empty line, and replies: sorry, no notes on that. It doesn't crash, but an improvement would be to skip logging empty questions."], a_at=3)

# ---------------- Lesson 4
section(4, "Test the App", "checks that run themselves",
 ["Lesson 4. Test the app.", "Every time you change an app, something else might break. Automatic tests check everything in a second."], "Lesson 4: Test the app")
add("bullets", ["A test is a tiny piece of code that checks one thing, using assert.",
 "Assert takes a condition. If it's true, nothing happens. If it's false, the program stops with an assertion error, so you know at once.",
 "Good tests check normal cases, like a typical student, and edge cases, like zero hours, or a question with no notes.",
 "And you run every test after every change, before anyone else uses the new version."],
 ch="What a test is", head="Automatic tests with assert",
 items=["One small check per test", "assert: silent if true, stops if false", "Test normal and edge cases", "Run all tests after every change"])
code("A first set of tests", ["Here are four tests. A typical student gets a prediction that starts with sixty-five. Thirty hours gets a refusal.",
 "Photosynthesis gets an answer that mentions glucose. And a question about the moon gets the no-notes message.",
 "All four pass, so the last line prints: four tests passed. But we haven't tested everything yet."],
 ['assert predict_score(6, 8, 1).startswith("65")', 'assert "can\'t say" in predict_score(30, 8, 0)', 'assert "glucose" in ask("photosynthesis")', 'assert ask("how big is the moon") == \\', '    "Sorry, no notes on that."', 'print("4 tests passed")'],
 ["4 tests passed"], [{"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [5], "out": 1}], ch="A first set of tests", pre=PRE_APP + APP_IMP + SCORE_OLD + ASK)
code("A test that fails", ["Let's add an edge case. What if someone types minus three hours? A good app should refuse, because nobody studies a negative number of hours.",
 "The test fails. Our app predicted twenty-seven, likely twenty-two to thirty-two, for minus three hours. Our check only looked at the top of the range, not the bottom.",
 "That's a real bug, found in seconds. Imagine a user typing minus three by accident, and being told to expect twenty-seven."],
 ["r = predict_score(-3, 8, 1)", "print(r)", 'assert "can\'t say" in r, "negative hours!"'],
 ["27 (likely 22 to 32)", "AssertionError: negative hours!"], [{"hl": [0, 2]}, {"hl": [1], "out": 1}, {"out": 2}], ch="A test that fails", pre=PRE_APP + APP_IMP + SCORE_OLD, err=True)
code("Fix it, and retest", ["The fix is one line. Instead of checking only that the hours aren't too high, we check that they're between zero and the maximum in our data.",
 "Now we run the score tests again: the two old ones, and the new one for negative hours.",
 "All three pass. The bug is fixed, and the old tests prove that we didn't break anything else. In a real project, you'd run the help bot tests too."],
 SCORE + ['assert predict_score(6, 8, 1).startswith("65")', 'assert "can\'t say" in predict_score(30, 8, 0)', 'assert "can\'t say" in predict_score(-3, 8, 1)', 'print("3 score tests passed")'],
 ["3 score tests passed"], [{"hl": [2]}, {"hl": [8, 9, 10]}, {"hl": [11], "out": 1}], ch="Fix it, and retest", pre=PRE_APP + APP, csc=0.55, maxh=6.0, y=-0.6)
worked(4, "find the edge cases", "Function: predict_score(h, s, m)\nNormal test: (6, 8, 1)\nList three edge cases worth\ntesting.", "think about extremes and impossible values",
 ["Let's work through an example. Edge cases are the inputs at the extremes, or the impossible ones, where bugs love to hide.",
  "Let's list three edge cases for predict score."])
add("table", ["Step by step.",
 "Edge case one: zero hours of study. That's the lowest possible real value, so the app should give a prediction, not refuse.",
 "Edge case two: negative hours, like minus three. That's impossible, so the app should refuse. This is the one that caught our bug.",
 "Edge case three: hours far above the data, like thirty. The app should refuse, because it would be extrapolating.",
 "You could also test negative sleep, or a huge number of missed classes. Each edge case is one more line of assert."],
 ch="Step by step", head="Step by step: edge cases", cols=["Input", "Why test it", "Expected"], widths=[2.8, 5.0, 4.2],
 rows=[["(0, 8, 1)", "lowest real value", "a prediction"], ["(-3, 8, 1)", "impossible", "refuse"], ["(30, 8, 0)", "beyond the data", "refuse"]])
tips(["Result: 0 hours, -3 hours, 30 hours", "Tip: test the edges, not just the middle", "Tip: keep every test forever"],
 ["The result: zero hours, minus three hours, and thirty hours.",
  "A tip: test the edges, not just the middle. A typical student almost always works. The extremes are where bugs hide.",
  "And keep every test forever. A bug that was fixed once can come back, and an old test will catch it."])
practice("Write an assert that checks ask()\nfinds the apostrophe note for\n\"where do apostrophes go\".",
 "assert \"ownership\" in\n    ask(\"where do apostrophes go\")",
 ["Your turn now.", "Write an assert that checks that ask finds the apostrophe note, for the question: where do apostrophes go.", "Pause the video, and think about it for a moment.",
  "Check for a word that only appears in that note's answer, like ownership.", "So: assert ownership in ask where do apostrophes go. If the bot ever picks the wrong note, this test will fail."], a_at=3)

# ---------------- Lesson 5
section(5, "Learn from Users", "the questions it couldn't answer",
 ["Lesson 5. Learn from users.", "Your users will ask things you never thought of. A good app keeps a record, so you can improve it."], "Lesson 5: Learn from users")
code("Read the log", ["Imagine a week of students using Study Buddy. Every question without a note was written to unanswered dot text. Here we simulate a few of those questions: three about fractions, two about volume, and one about Cleopatra.",
 "Then we read the log, and count how often each question was asked, with a Counter from the collections module.",
 "The top of the list: what is a fraction, asked three times, and volume of a cube, twice. Those are the notes to write first."],
 ['week = (["what is a fraction"] * 3', '        + ["volume of a cube"] * 2', '        + ["who was cleopatra"])', "for q in week:", "    ask(q)",
  "from collections import Counter", 'log_lines = open("unanswered.txt").read()', "counts = Counter(log_lines.splitlines())", "for q, n in counts.most_common():", "    print(n, q)"],
 ["3 what is a fraction", "2 volume of a cube", "1 who was cleopatra"], [{"hl": [0, 1, 2, 3, 4]}, {"hl": [5, 6, 7]}, {"hl": [8, 9], "out": 3}], ch="Read the log", pre=PRE_APP + APP + ["import os", "os.path.exists('unanswered.txt') and os.remove('unanswered.txt')"], csc=0.6)
add("flow", ["This gives us an improvement loop that you can keep running for as long as people use the app.",
 "First, people use the app, and the questions it can't answer are logged.",
 "Next, you read the log, and write new notes for the most common questions.",
 "Then you rerun the training program, and run all the tests.",
 "And you ship the new version, so the next week's log is shorter. Real AI products improve in exactly this way."],
 ch="The improvement loop", head="The improvement loop", steps=["Use and\nlog", "Write\nnew notes", "Retrain\nand test", "Ship"], note="Repeat every week", at=[1, 2, 3, 4, 4])
worked(5, "what to fix first", "A week's log of unanswered questions:\n\"what is a fraction\"  x 9\n\"who was cleopatra\"   x 1\n\"what is an adjective\" x 6\n\"football scores\"     x 4\nWhat would you do?", "fix what helps most people first",
 ["Let's work through an example. Here's a bigger week's log, with four different questions.",
  "You have time to write two new notes this week. Which ones, and what about the rest?"])
add("table", ["Step by step.",
 "First, sort by count. What is a fraction was asked nine times, what is an adjective six times, football scores four times, and who was Cleopatra once.",
 "Write notes for the top two, fractions and adjectives. They're homework topics, and together they cover fifteen of the twenty questions.",
 "Football scores was asked four times, but it isn't homework. The right answer is still no notes, so you don't add it.",
 "And Cleopatra was asked only once, so it can wait for next week. That's how you spend a little time where it helps the most people."],
 ch="Step by step", head="Step by step: what to fix first", cols=["Question", "Count", "Action"], widths=[4.6, 2.0, 5.4],
 rows=[["what is a fraction", "9", "write a note now"], ["what is an adjective", "6", "write a note now"], ["football scores", "4", "not homework: leave"], ["who was cleopatra", "1", "maybe next week"]])
tips(["Result: add fractions and adjectives", "Tip: let users tell you what's missing", "Tip: not every gap should be filled"],
 ["The result: add notes on fractions and adjectives.",
  "A tip: let your users tell you what's missing. The log shows real needs, which are often not the ones you expected.",
  "And not every gap should be filled. An app with a clear purpose is better than one that tries to answer everything badly."])
mistakes(["Retraining every time the app starts", "Letting bad input crash the app", "Changing code without running the tests", "Ignoring what users actually ask"],
 ["Before we put it all together, here are four common mistakes to avoid.",
  "Retraining every time the app starts, instead of training once and saving.",
  "Letting bad input crash the app, instead of catching it and asking again.",
  "Changing the code without running the tests, which is how old bugs come back.",
  "And ignoring what users actually ask. The log is the best guide to your next version."])
practice("You add a note on fractions and\nretrain. What must you check\nbefore shipping the new version?",
 "Run all the tests, old and new,\nand check that \"what is a\nfraction\" now gets the new note.",
 ["Your turn now.", "You add a note on fractions, and retrain. What must you check before shipping the new version?", "Pause the video, and think about it for a moment.",
  "Run all the old tests, to make sure nothing broke.", "And add a new test, checking that what is a fraction now finds the new note."], a_at=3)

# ---------------- Putting it together
add("section", ["Now let's put everything together, and run the complete app from start to finish.",
 "The training program has already saved the two model files, so the app just loads them, and starts."],
 ch="Putting it all together: the complete app", tag="Putting it all together", color="#ffd166", title="Study Buddy, Start to Finish", sub="plan, train, build, test, learn")
add("flow", ["The finished project has four parts.",
 "The training program, which trains both models and saves them.",
 "The app, with its two features and its menu.",
 "The tests, which check every feature and every edge case.",
 "And the log, which tells you what to improve next."],
 ch="The plan", head="The finished project", steps=["Train\nand save", "App", "Tests", "Log"], note="Each part is a few lines you already know", at=[1, 2, 3, 4, 4])
code("The app, part 1", ["Here's the top of the finished app: the imports, loading the two saved packs, and the fixed predict score function, which refuses hours outside zero to twelve.",
 "Then the log and ask functions, from the help bot. Together, that's every feature of the app."],
 APP_IMP + SCORE + ASK, [], [{"hl": list(range(0, 14))}, {"hl": list(range(14, 25))}], ch="The app, part 1", run=False, maxh=6.3, y=-0.65, csc=0.42)
code("Run the app", ["And here's a full session. Option one, with nine hours of study, seven and a half hours of sleep, and two missed classes: seventy-four, likely sixty-nine to seventy-nine.",
 "Option two: how do I add fractions? Give them a common denominator, then add the numerators.",
 "Then option two again, with a question it can't answer, so it's logged for next week. And q ends the session.",
 "That's Study Buddy: two models, trained once, wrapped in an app that handles bad input, passes its tests, and learns from its users."],
 ["# python study_buddy.py"],
 ["1 score, 2 help, q quit: 1", "Study hours a week: 9", "Sleep hours a night: 7.5", "Classes missed: 2", "74 (likely 69 to 79)", "1 score, 2 help, q quit: 2", "Question: how do i add fractions",
  "Give them a common denominator, then add", "the numerators.", "1 score, 2 help, q quit: 2", "Question: who invented football", "Sorry, no notes on that.", "1 score, 2 help, q quit: q"],
 [{"out": 5}, {"out": 9}, {"out": 13}, {}], ch="Run the app", pre=PRE_APP + APP + MENU, stdin=["1", "9", "7.5", "2", "2", "how do i add fractions", "2", "who invented football", "q"], csc=0.55, maxh=6.3, y=-0.65)
add("table", ["Let's look back at the whole course, one project per unit.",
 "In Units 1 to 4, you built a spam detector, a digit reader, a movie recommender and a review mood detector. Each one taught you to read mistakes, and to test honestly.",
 "In Units 5 to 7, you predicted exam scores, built a homework help chatbot, and trained a neural network.",
 "And in this unit, you turned two of them into a real app, with saved models, tests and a feedback log. You now know the full life of an AI project."],
 ch="The whole course", head="AI Projects for Beginners", cols=["Units", "What you built"], widths=[2.4, 9.8],
 rows=[["1 - 4", "Spam, digits, movies, review moods"], ["5 - 7", "Exam scores, help bot, neural network"], ["8", "Study Buddy: a tested, saved, learning app"]])
add("outro", ["That's the end of AI Projects for Beginners. You've built eight real AI projects, and turned them into an app that people can use. Now go and build your own.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, in our new course, Prompt Engineering and Using AI Tools, you'll learn to get the best results from the AI tools you use every day."], next="Prompt Engineering and Using AI Tools")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
