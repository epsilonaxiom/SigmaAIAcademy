from proj_common import COURSE, UNITS, helpers, verify, csv_writer, review_rows
META = dict(
 slug="proj_u4", course=COURSE, unit_no=4, unit="A Review Mood Detector", units=UNITS,
 title="Build a Review Mood Detector in Python (Sentiment Analysis) | AI Projects for Beginners Unit 4",
 summary="Build a review mood detector: a program that reads a product review and tells you whether the writer was happy or unhappy, how sure it is, and which words gave it away. You weight words with TF-IDF, train a logistic regression model, and find out why one test split can't be trusted on a small dataset, so you measure with cross-validation instead. Then you look inside the model, discover that it reads 'not great' as praise, fix it by joining 'not' to the next word, and add an honest 'not sure' answer for mixed reviews. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program you can run yourself. Every program shown has been run, and the output on screen is its real output.",
 prev="AI Projects for Beginners, Unit 3: A Movie Recommender", next="AI Projects for Beginners, Unit 5: Predicting Exam Scores",
 tags="AI project for beginners, sentiment analysis python, review classifier, TF-IDF, logistic regression, cross validation, negation handling, scikit-learn pipeline, text classification, python AI project, machine learning project, Sigma AI Academy",
 hashtags="#AIProjects #Python #SentimentAnalysis",
 thumb=("AI PROJECTS  ·  UNIT 4", "HAPPY OR", "UNHAPPY?", "a review mood detector"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); _code(*a, **k)

FILES = [csv_writer("reviews.csv", ["text", "mood"], review_rows())]
IMP = ["import re", "import numpy as np", "import pandas as pd"]
LOAD = ['df = pd.read_csv("reviews.csv")']
ML = ["import sklearn.feature_extraction.text as fe", "import sklearn.linear_model as lm", "import sklearn.model_selection as ms", "from sklearn.pipeline import make_pipeline"]
PIPE = ["pipe = make_pipeline(fe.TfidfVectorizer(),", "    lm.LogisticRegression(C=10))"]
MARK = ["def mark(text):", "    text = text.lower()", '    return re.sub(r"\\b(not|no|never) (\\w+)",', '                  r"not_\\2", text)']
PIPE2 = ["pipe = make_pipeline(", "    fe.TfidfVectorizer(preprocessor=mark),", "    lm.LogisticRegression(C=10))"]
MOOD = ["def mood(text):", "    p = pipe.predict_proba([text])[0].max()", "    if p < 0.75:", '        return f"not sure ({p:.0%})"', "    label = pipe.predict([text])[0]", '    return f"{label} ({p:.0%})"']
FIT = ["pipe.fit(df.text, df.mood)"]
BASE = FILES + IMP + LOAD + ML
FINAL = BASE + MARK + PIPE2 + FIT + MOOD

# ---------------- Hook
code("What you'll build", ["Three short reviews. Not good, it broke: unhappy, and the program is ninety-one percent sure.",
 "Great sound and easy to use: happy, ninety-six percent sure.",
 "And good, but the battery dies quickly. The program says: not sure. That's a mixed review, and admitting it is exactly the right answer.",
 "In this video you'll build this mood detector. And you'll find out why the first version read not great as a compliment, and the one-line fix for it."],
 ['print(mood("Not good, it broke"))', 'print(mood("Great sound and easy to use"))', 'mixed = "Good, but the battery dies quickly"', 'print(mood(mixed))'],
 ["unhappy (91%)", "happy (96%)", "not sure (73%)"], [{"hl": [0], "out": 1}, {"hl": [1], "out": 2}, {"hl": [2, 3], "out": 3}, {}],
 ch="What you'll build", pre=FINAL, csc=0.62)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is AI Projects for Beginners, Unit 4: a review mood detector.",
 "First, you'll plan the project, and load a set of real-looking product reviews.",
 "Then you'll weight words with TF-IDF, so that common words count for less.",
 "Next, you'll train a model, and measure it properly with cross-validation.",
 "Then you'll look inside the model, and find the words that give the mood away.",
 "And finally, you'll fix how it reads the word not, and teach it to say not sure.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 4: A Review Mood Detector",
 topics=["1  Plan and data", "2  Weighting words", "3  Train and cross-validate", "4  Inside the model", "5  Not, and not sure"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "Plan and Data", "reviews with a mood",
 ["Lesson 1. Plan and data.", "Shops get thousands of reviews every day, and nobody can read them all, so a mood detector is a genuinely useful tool."], "Lesson 1: Plan and data")
add("table", ["Here's the plan, in our five steps.",
 "The goal: read one review, and say whether the writer was happy or unhappy, with how sure the program is. If it isn't sure enough, it should say so.",
 "The data: one hundred and seventy short product reviews that we wrote for this course, eighty-five happy and eighty-five unhappy.",
 "The model: TF-IDF word weights, and logistic regression, which can also tell us which words mattered.",
 "And the test: cross-validation, which we'll meet in Lesson 3. We want about nine in ten reviews right."],
 ch="The plan", head="The plan for our mood detector", cols=["Step", "Our choice"], widths=[2.6, 9.6],
 rows=[["Goal", "Review in: happy, unhappy, or not sure"], ["Data", "170 short reviews: 85 happy, 85 unhappy"], ["Model", "TF-IDF + logistic regression"], ["Test", "Cross-validation, aim for 9 in 10"]])
add("compare", ["Here are a few of the reviews, so you can see what the model will learn from.",
 "The happy ones are full of words like great, good, love, easy and recommend.",
 "The unhappy ones use words like broke, poor, cheap and waste.",
 "And some reviews on both sides contain the word not, like not bad, or not worth the money. Those will turn out to be the hardest ones."],
 ch="A look at the data", head="Happy, and unhappy",
 left=dict(title="happy", items=["Great headphones, clear sound", "Easy to use and works great", "Not bad at all, it works well"], color="#06d6a0"),
 right=dict(title="unhappy", items=["The case cracked on the first day", "Poor value for money", "Not worth the money, really poor"], color="#ef476f"))
code("Load the reviews", ["The reviews are in a CSV file with two columns: the text, and the mood. We read it with pandas, as usual.",
 "One hundred and seventy reviews, eighty-five of each mood, so the data is balanced.",
 "And here are the first three rows, with the start of each review."],
 IMP[2:] + LOAD + ["counts = df.mood.value_counts().to_dict()", "print(len(df), counts)", "for i in range(3):", '    print(df.mood[i], "|", df.text[i][:28])'],
 ["170 {'unhappy': 85, 'happy': 85}", "unhappy | Broke at once, hard to set u", "happy | Great product, very happy", "unhappy | Really poor quality for the "],
 [{"hl": [0, 1]}, {"hl": [2, 3], "out": 1}, {"hl": [4, 5], "out": 4}], ch="Load the reviews", pre=FILES)
worked(1, "where reviews come from", "You want reviews for school\nheadphones. Name two ways to get\nlabelled data, and one risk of each.", "every data source has a catch",
 ["Let's work through an example. In a real project, you rarely write the data yourself, so where else could it come from?",
  "Let's find two ways to get labelled reviews, and the risk that comes with each one."])
add("table", ["Step by step.",
 "Way one: use the star ratings that shoppers already gave. Four or five stars means happy, and one or two means unhappy. That's free labelling.",
 "The risk: stars and words don't always agree. Someone might write a glowing review and give three stars, so some labels will be noisy.",
 "Way two: label reviews by hand, with friends or classmates. That's careful, but slow.",
 "The risk: people disagree about mixed reviews, so you should write down simple rules for labelling, and check how often two people give the same label."],
 ch="Step by step", head="Step by step: two data sources", cols=["Source", "How", "Risk"], widths=[2.8, 4.8, 4.6],
 rows=[["Star ratings", "4 to 5 = happy, 1 to 2 = unhappy", "stars and words disagree"], ["Hand labels", "friends label each review", "slow; people disagree"]])
tips(["Result: star ratings or hand labels", "Tip: leave out 3-star reviews at first", "Tip: write labelling rules down"],
 ["The result: star ratings are fast but noisy, and hand labels are careful but slow.",
  "A tip: when you use star ratings, leave out the three-star reviews at first. They're the most mixed, and they make the labels much less clear.",
  "And whenever people label by hand, write the rules down, so that everybody labels in the same way."])
practice("A review says \"Love the colour,\nbut it broke in a week.\" and has\n3 stars. Happy or unhappy?",
 "It's mixed. Leave it out of the\ntraining data, or add a third\nlabel: mixed.",
 ["Your turn now.", "A review says: love the colour, but it broke in a week, and it has three stars. Is it happy or unhappy?", "Pause the video, and think about it for a moment.",
  "It's honestly both. It's a mixed review, so forcing it into one label would confuse the model.", "Leave it out of the training data, or add a third label for mixed reviews."], a_at=3)

# ---------------- Lesson 2
section(2, "Weighting Words", "TF-IDF: rare words count for more",
 ["Lesson 2. Weighting words.", "In Unit 1 we counted words. This time, we'll also ask how useful each word is."], "Lesson 2: Weighting words")
add("bullets", ["Plain counts treat every word the same. But a word that appears in almost every review, like the or and, tells us very little about the mood.",
 "TF-IDF fixes that. TF stands for term frequency, which is how often the word appears in this review. That part is just the count.",
 "IDF stands for inverse document frequency. It's high for words that appear in only a few reviews, and low for words that appear in most of them.",
 "Each word's weight is the two multiplied together, so rare, specific words like cracked count for more than everyday words like it."],
 ch="TF-IDF", head="TF-IDF in plain words",
 items=["Common words tell us little", "TF: how often the word is in this review", "IDF: high for rare words, low for common ones", "Weight = TF x IDF"])
code("TF-IDF on four reviews", ["Let's see TF-IDF on four tiny reviews: good pens, good lamp, bad lamp and good bag.",
 "IDF gives one number per word. Good appears in three of the four reviews, so it gets the lowest IDF, one point two two. Bad, bag and pens appear only once, so they get the highest, one point nine two.",
 "And here's the table of weights for each review. In good pens, the word pens gets point eight four, but good gets only point five four, because good is everywhere.",
 "Each row is also scaled, so that reviews of different lengths can be compared fairly."],
 ["import sklearn.feature_extraction.text as fe", 'docs = ["good pens", "good lamp",', '        "bad lamp", "good bag"]', "v = fe.TfidfVectorizer()", "A = v.fit_transform(docs)", "print(list(v.get_feature_names_out()))", "print(v.idf_.round(2))", "print(A.toarray().round(2))"],
 ["['bad', 'bag', 'good', 'lamp', 'pens']", "[1.92 1.92 1.22 1.51 1.92]", "[[0.   0.   0.54 0.   0.84]", " [0.   0.   0.63 0.78 0.  ]", " [0.79 0.   0.   0.62 0.  ]", " [0.   0.84 0.54 0.   0.  ]]"],
 [{"hl": [1, 2]}, {"hl": [3, 4, 5, 6], "out": 2}, {"hl": [7], "out": 6}, {}], ch="TF-IDF on four reviews")
worked(2, "which word counts most?", "Out of 1,000 reviews:\n\"the\" appears in 950\n\"great\" appears in 200\n\"cracked\" appears in 5\nRank them by IDF.", "fewer reviews means a higher IDF",
 ["Let's work through an example. We don't need the exact formula to reason about IDF, only the idea behind it.",
  "Out of a thousand reviews, the appears in nine hundred and fifty, great in two hundred, and cracked in only five."])
add("table", ["Step by step.",
 "The word the is in nearly every review. Knowing that a review contains the tells us almost nothing, so its IDF is the lowest.",
 "Great appears in one review in five. It's common, but it still points strongly towards one mood, so its IDF is in the middle.",
 "Cracked appears in only five reviews. When it appears, it's a strong clue, so its IDF is the highest.",
 "So the ranking is cracked, then great, then the. But remember that IDF only measures rarity. Deciding whether a word means happy or unhappy is the model's job."],
 ch="Step by step", head="Step by step: ranking by IDF", cols=["Word", "In how many reviews", "IDF"], widths=[3.0, 5.4, 3.4],
 rows=[["the", "950 of 1,000", "lowest"], ["great", "200 of 1,000", "middle"], ["cracked", "5 of 1,000", "highest"]])
tips(["Result: cracked, great, the", "Tip: IDF measures rarity, not mood", "Tip: fit TF-IDF on training data only"],
 ["The result: cracked first, then great, and the last.",
  "A tip: IDF measures how rare a word is, not whether it's positive or negative. The model learns the mood of each word from the labels.",
  "And just like the word counter in Unit 1, the TF-IDF vectorizer must be fitted on the training data only."])
practice("A word appears in EVERY review.\nWhat happens to its IDF, and why\nis that sensible?",
 "Its IDF is the lowest possible.\nA word that is everywhere can't\ntell reviews apart.",
 ["Your turn now.", "A word appears in every single review. What happens to its IDF, and why is that sensible?", "Pause the video, and think about it for a moment.",
  "Its IDF is the lowest possible value.", "That's sensible, because a word that's in every review can't help to tell happy reviews from unhappy ones."], a_at=3)

# ---------------- Lesson 3
section(3, "Train and Cross-Validate", "one split can fool you",
 ["Lesson 3. Train, and cross-validate.", "With a small dataset, the way you split it can change your score a lot. Let's see how much."], "Lesson 3: Train and cross-validate")
code("A pipeline", ["First, a pipeline. Make pipeline glues the TF-IDF vectorizer and the model together into one object.",
 "When we call fit on the pipeline, it fits the vectorizer and then the model. And when we call predict, it transforms the text and then predicts, in one step.",
 "The model is logistic regression. C equals ten tells it to follow the training data fairly closely, which suits short reviews.",
 "Pipelines also make the next step safe, because the vectorizer is always refitted on the training part only."],
 ML + PIPE, [], [{"hl": [3, 4]}, {"hl": [4]}, {"hl": [5]}, {}], ch="A pipeline", run=False)
code("Five different splits", ["Now let's split the data five times, each time with a different random state, train, and score on the hidden quarter.",
 "The scores are point eight six, point nine eight, point eight one, point nine one and point nine one.",
 "The same model, and the same data. The only thing that changed is which forty-three reviews were hidden. With one unlucky split, you'd report eighty-one percent, and with a lucky one, ninety-eight."],
 ["for rs in range(5):", "    tr, te = ms.train_test_split(df,", "        test_size=0.25, random_state=rs,", "        stratify=df.mood)", "    pipe.fit(tr.text, tr.mood)", "    acc = pipe.score(te.text, te.mood)", "    print(rs, round(acc, 2))"],
 ["0 0.86", "1 0.98", "2 0.81", "3 0.91", "4 0.91"], [{"hl": [0, 1, 2, 3, 4, 5, 6]}, {"out": 5}, {}], ch="Five different splits", pre=BASE + PIPE)
add("flow", ["Cross-validation fixes this by using every review for testing, exactly once.",
 "First, cut the data into five equal parts, called folds.",
 "Then train on four folds, and test on the fifth.",
 "Repeat that five times, so that each fold gets one turn as the test set.",
 "And the final score is the average of the five results. It's much steadier than any single split."],
 ch="Cross-validation", head="Five-fold cross-validation", steps=["Cut into\n5 folds", "Train on 4,\ntest on 1", "Repeat 5\ntimes"], note="Report the average of the five scores", at=[1, 2, 3, 4])
code("Cross-validate", ["Scikit-learn does all of that in one line. Cross val score takes the pipeline, the texts, the labels, and the number of folds.",
 "Here are the five fold scores, between point eight eight and point nine four.",
 "And their average is point nine one. That's the number we report: about nine reviews in ten are read correctly, which meets the target in our plan."],
 ["s = ms.cross_val_score(pipe, df.text,", "                       df.mood, cv=5)", "print(s.round(2), round(s.mean(), 3))"],
 ["[0.91 0.94 0.88 0.91 0.88] 0.906"], [{"hl": [0, 1]}, {"hl": [2], "out": 1}, {}], ch="Cross-validate", pre=BASE + PIPE)
worked(3, "average the folds", "Five fold scores:\n0.80, 0.90, 0.85, 0.95, 0.90\nWhat is the cross-validation\nscore, and how much does it vary?", "average them, and look at the spread",
 ["Let's work through an example. Here are the scores of another model on five folds.",
  "Let's work out its cross-validation score, and how much it varies."])
add("table", ["Step by step.",
 "First, add the five scores: point eight, plus point nine, plus point eight five, plus point nine five, plus point nine, makes four point four.",
 "Divide by five, and the average is point eight eight. That's the cross-validation score.",
 "Next, the spread: the lowest fold is point eight, and the highest is point nine five, a difference of fifteen points.",
 "So any single split could have reported anything from eighty to ninety-five percent. The average of eighty-eight is a much more honest number."],
 ch="Step by step", head="Step by step: the cross-validation score", cols=["Step", "Calculation", "Result"], widths=[3.0, 6.2, 2.8],
 rows=[["Add", "0.80 + 0.90 + 0.85 + 0.95 + 0.90", "4.40"], ["Average", "4.40 / 5", "0.88"], ["Spread", "0.95 - 0.80", "0.15"]])
tips(["Result: 0.88, with a spread of 0.15", "Tip: small data needs cross-validation", "Tip: report the spread too"],
 ["The result is a cross-validation score of point eight eight, with a spread of point one five.",
  "A tip: the smaller your dataset, the more you need cross-validation. With millions of examples, one split is usually fine.",
  "And report the spread as well as the average. A big spread tells your reader that the score isn't very certain."])
practice("Model A: one split, 97%.\nModel B: 5-fold cross-validation,\n91% on average. Which result do\nyou trust more?",
 "Model B's. Five tests averaged\nbeat one test that may have been\nlucky. Cross-validate A too.",
 ["Your turn now.", "Model A scored ninety-seven percent on one split. Model B scored ninety-one percent on average, with five-fold cross-validation. Which result do you trust more?", "Pause the video, and think about it for a moment.",
  "Model B's result. An average of five tests is more trustworthy than one test that may have been lucky.", "To compare them fairly, cross-validate Model A in the same way."], a_at=3)

# ---------------- Lesson 4
section(4, "Inside the Model", "which words give the mood away?",
 ["Lesson 4. Inside the model.", "Logistic regression gives every word one weight, so we can read exactly what it learned."], "Lesson 4: Inside the model")
code("The strongest words", ["We fit the pipeline on all the reviews, and take out its two parts: the vectorizer, and the model.",
 "Coef holds one weight per word. A negative weight pushes towards happy, and a positive weight pushes towards unhappy, because unhappy is the second label.",
 "The five happiest words are great, good, happy, works and well.",
 "And the five unhappiest are poor, hard, bad, unhappy and broke. That's very sensible, and nobody gave the model a list of words."],
 FIT + ["vec, model = pipe[0], pipe[1]", "words = vec.get_feature_names_out()", "w = model.coef_[0]", "order = np.argsort(w)", 'print("happy:", *words[order[:5]])', 'print("unhappy:", *words[order[-5:]][::-1])'],
 ["happy: good great happy works well", "unhappy: poor hard bad unhappy broke"],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5], "out": 1}, {"hl": [6], "out": 2}], ch="The strongest words", pre=BASE + PIPE, csc=0.55)
code("Where it goes wrong", ["Now let's test some reviews with the word not. Not great should be unhappy.",
 "But the model says happy, eighty-six percent sure. It sees the word great, which is very happy, and the word not hardly matters to it.",
 "And not bad, I like it, should be happy. The model says unhappy, eighty-eight percent sure, because bad is one of its unhappiest words.",
 "The problem is that each word is judged on its own. The model has no idea that not flips the meaning of the next word."],
 ['for t in ["Not great", "Not bad, I like it"]:', "    p = pipe.predict_proba([t])[0].max()", "    print(t, *pipe.predict([t]), round(p, 2))"],
 ["Not great happy 0.86", "Not bad, I like it unhappy 0.88"], [{"hl": [0, 1, 2]}, {"out": 1}, {"out": 2}, {}], ch="Where it goes wrong", pre=BASE + PIPE + FIT)
worked(4, "add up the evidence", "Simplified word weights\n(minus = happy, plus = unhappy):\nnot +0.4   bad +3.2   like -0.3\nScore for \"not bad, I like it\"?", "add the weights; positive means unhappy",
 ["Let's work through an example. A simplified version of the model adds up the weights of the words in a review.",
  "Here are three made-up weights: not is plus point four, bad is plus three point two, and like is minus point three."])
add("table", ["Step by step.",
 "First, list the words that the model knows: not, bad, and like. The words I and it are ignored.",
 "Next, add their weights: point four, plus three point two, minus point three, which is three point three.",
 "The total is positive, so the model leans strongly towards unhappy.",
 "But a person reads not bad as mildly happy. The word bad dominates the sum, and the not in front of it can't flip it. That's exactly the mistake we saw."],
 ch="Step by step", head="Step by step: adding the evidence", cols=["Word", "Weight", "Running total"], widths=[3.4, 3.4, 3.4],
 rows=[["not", "+0.4", "+0.4"], ["bad", "+3.2", "+3.6"], ["like", "-0.3", "+3.3"], ["Verdict", "", "unhappy (wrong)"]])
tips(["Result: +3.3, so unhappy, which is wrong", "Tip: read the weights of a linear model", "Tip: look for words that flip meaning"],
 ["The result is plus three point three, so the model says unhappy, which is wrong.",
  "A tip: whenever you use a linear model like logistic regression, read its weights. They show you exactly what it learned, including its mistakes.",
  "And look out for words that flip the meaning of other words, like not, never and no. A word-by-word model can't handle them without help."])
practice("Using the same weights, plus\ngreat -3.5, what does the model\nsay about \"not great\"?",
 "+0.4 - 3.5 = -3.1, so happy.\nWrong again: \"not\" can't flip\nthe word after it.",
 ["Your turn now.", "Using the same weights, plus great at minus three point five, what does the model say about not great?", "Pause the video, and work it out.",
  "Point four minus three point five is minus three point one, so it says happy.", "Wrong again, because the word not can't flip the meaning of the word that comes after it."], a_at=3)

# ---------------- Lesson 5
section(5, "Not, and Not Sure", "fix the reading, then be honest",
 ["Lesson 5. Not, and not sure.", "Two small changes will make our detector both more accurate and more honest."], "Lesson 5: Not, and not sure")
code("Join not to the next word", ["The fix for not is a classic trick: glue the word not onto the next word, so that not bad becomes a single new word, not underscore bad.",
 "The mark function lowercases the text, and then uses a regular expression. It finds not, no or never, followed by a word, and replaces both with not, an underscore, and that word.",
 "Now not bad and bad are completely different words to the model, and it can learn that not bad is happy.",
 "We pass mark to the vectorizer as its preprocessor, so that every review is marked before its words are counted."],
 MARK + PIPE2 + ['print(mark("Not bad, I like it"))'], ["not_bad, i like it"],
 [{"hl": [0, 1, 2, 3]}, {"hl": [2, 3]}, {"hl": [7], "out": 1}, {"hl": [4, 5, 6]}], ch="Join not to the next word", pre=BASE)
code("Did it help?", ["Let's cross-validate the new pipeline, with exactly the same five folds as before.",
 "The average goes up from point nine one to point nine two.",
 "And the two reviews that fooled us before: not great is now unhappy, at seventy-seven percent, and not bad, I like it, is now happy, at fifty-eight percent. That's correct, though not very sure, and that leads us to the last idea."],
 ["s = ms.cross_val_score(pipe, df.text,", "                       df.mood, cv=5)", "print(round(s.mean(), 3))"] + FIT + ['for t in ["Not great", "Not bad, I like it"]:', "    p = pipe.predict_proba([t])[0].max()", "    print(t, *pipe.predict([t]), round(p, 2))"],
 ["0.924", "Not great unhappy 0.77", "Not bad, I like it happy 0.58"], [{"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [3, 4, 5, 6], "out": 3}], ch="Did it help?", pre=BASE + MARK + PIPE2)
code("An honest not sure", ["Our mood function answers not sure whenever the model is less than seventy-five percent sure, instead of guessing.",
 "It arrived on Tuesday says nothing about the mood, and the program says not sure, at seventy-one percent.",
 "I like it is happy, but like hardly appears in our data, so the model is unsure. That's a sign that we need more reviews with that word.",
 "And never again is unhappy, though only sixty-one percent sure, so it also gets a not sure. A shop could send all the not sure reviews to a person, and let the program handle the rest."],
 MOOD + ['for t in ["It arrived on Tuesday",', '          "I like it", "Never again"]:', '    print(t, "|", mood(t))'],
 ["It arrived on Tuesday | not sure (71%)", "I like it | not sure (54%)", "Never again | not sure (61%)"],
 [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [6, 7, 8], "out": 1}, {"out": 2}, {"out": 3}], ch="An honest not sure", pre=BASE + MARK + PIPE2 + FIT)
worked(5, "choose a threshold", "Out of 100 new reviews:\nthreshold 0.75: 85 answered, 3 wrong\nthreshold 0.90: 60 answered, 1 wrong\nThe rest go to a person. Which\nthreshold for a busy shop?", "a higher threshold means fewer mistakes, but more work for people",
 ["Let's work through an example. Where should the not sure line go? It's a trade-off, so let's look at the numbers.",
  "With a threshold of point seven five, the program answers eighty-five reviews and gets three wrong. With point nine, it answers sixty and gets one wrong."])
add("table", ["Step by step.",
 "With point seven five, fifteen reviews go to a person, and three of the program's answers are wrong.",
 "With point nine, forty reviews go to a person, and only one answer is wrong.",
 "So the higher threshold saves two mistakes, but costs twenty-five more reviews of human reading.",
 "For a busy shop, point seven five is the better deal. For something serious, like spotting reviews that report a safety problem, you'd choose point nine, or even higher."],
 ch="Step by step", head="Step by step: the trade-off", cols=["Threshold", "To a person", "Wrong answers"], widths=[3.6, 4.0, 4.0],
 rows=[["0.75", "15 reviews", "3"], ["0.90", "40 reviews", "1"], ["Difference", "25 more to read", "2 fewer mistakes"]])
tips(["Result: 0.75 for a busy shop", "Tip: not sure is a useful answer", "Tip: pick the threshold for the job"],
 ["The result: point seven five, for a busy shop.",
  "A tip: not sure is a useful answer. A program that knows when it doesn't know is much easier to trust.",
  "And choose the threshold for the job. The more a mistake costs, the higher the threshold should be."])
mistakes(["Trusting one lucky split", "Ignoring words like not", "Forcing an answer on every review", "Never reading the model's weights"],
 ["Before we put it all together, here are four common mistakes to avoid.",
  "Trusting one lucky split on a small dataset, instead of cross-validating.",
  "Ignoring words like not, never and no, which flip the meaning of the next word.",
  "Forcing an answer on every review, even when the model is barely better than a coin toss.",
  "And never reading the model's weights, which is the easiest way to find out what it really learned."])
practice("After marking, \"not working\" becomes\none word, not_working. But the data\nhas only one review with it. What\nshould you do?",
 "Add more reviews that use it.\nNew joined words need their\nown examples to learn from.",
 ["Your turn now.", "After marking, not working becomes one word, not underscore working. But the data has only one review that contains it. What should you do?", "Pause the video, and think about it for a moment.",
  "Add more reviews that use it.", "Every new joined word is brand new to the model, so it needs its own examples to learn from."], a_at=3)

# ---------------- Putting it together
add("section", ["Now let's put everything together into one complete program: your review mood detector, from start to finish.",
 "It loads the reviews, cross-validates the model, shows the words it learned, and then answers any review that you type in."],
 ch="Putting it all together: the complete program", tag="Putting it all together", color="#ffd166", title="A Mood Detector, Start to Finish", sub="data, model, check, use")
add("flow", ["The program has four parts.",
 "Part one loads the reviews.",
 "Part two builds the pipeline, with marking for not.",
 "Part three cross-validates it, and prints the strongest words.",
 "And part four is the tool: a mood function, and a loop that answers whatever you type."],
 ch="The plan", head="The plan", steps=["1 Load", "2 Pipeline", "3 Check", "4 Use"], note="One program, from a CSV file to a working tool", at=[1, 2, 3, 4, 4])
CHECK3 = ["s = ms.cross_val_score(pipe, df.text,", "                       df.mood, cv=5)", "print(round(s.mean(), 3))"] + FIT + ["vec, model = pipe[0], pipe[1]", "words = vec.get_feature_names_out()", "order = np.argsort(model.coef_[0])", "print(list(words[order[:4]]))", "print(list(words[order[-4:]][::-1]))"]
code("Parts 1 to 3", ["Parts one to three. We load the reviews, build the pipeline with the mark function, and cross-validate it: point nine two four.",
 "Then we fit on all the reviews, and print the four happiest and the four unhappiest words. Not bad isn't on either list, but bad is still one of the unhappiest words, as it should be."],
 IMP + LOAD + ML + MARK + PIPE2 + CHECK3,
 ["0.924", "['great', 'good', 'happy', 'easy']", "['poor', 'bad', 'hard', 'unhappy']"],
 [{"hl": list(range(0, 18)), "out": 1}, {"hl": list(range(18, 24)), "out": 3}], ch="Parts 1 to 3", pre=FILES, maxh=6.3, y=-0.65, csc=0.42)
LOOP = MOOD + ["while True:", '    text = input("Review: ")', '    if text == "":', "        break", "    print(mood(text))"]
code("Part 4: use it", ["Part four. The mood function, and a loop that keeps asking for reviews until you enter an empty line.",
 "Let's type three. Not worth it, it broke: unhappy, eighty-five percent sure, helped by the joined word not underscore worth.",
 "Really good value, I love it: happy, and ninety-eight percent sure.",
 "And an empty line ends the program. That's a complete mood detector, and it even knows when to say not sure."],
 LOOP, ["Review: Not worth it, it broke", "unhappy (85%)", "Review: Really good value, I love it", "happy (98%)", "Review: "],
 [{"hl": list(range(0, 11))}, {"out": 2}, {"out": 4}, {"out": 5}], ch="Part 4: use it", pre=FINAL,
 stdin=["Not worth it, it broke", "Really good value, I love it", ""], maxh=6.3, y=-0.65)
add("table", ["Let's collect the whole unit in one table.",
 "The data: one hundred and seventy short reviews, half happy and half unhappy.",
 "The model: TF-IDF word weights and logistic regression, glued together in a pipeline.",
 "The test: five-fold cross-validation, point nine one at first, and point nine two after marking not.",
 "And use: a mood function that says happy, unhappy, or not sure, with a threshold of seventy-five percent."],
 ch="The unit in one table", head="The unit in one table", cols=["Step", "What we did"], widths=[2.6, 9.6],
 rows=[["Data", "170 reviews, 85 happy, 85 unhappy"], ["Model", "TF-IDF + logistic regression pipeline"], ["Test", "5-fold CV: 0.906, then 0.924 with not_"], ["Use", "happy, unhappy, or not sure below 75%"]])
add("outro", ["That's Unit 4 of AI Projects for Beginners. You've built a review mood detector, measured it honestly, fixed how it reads not, and taught it to say not sure.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next time, you'll predict exam scores from study habits, and your model will answer with a number instead of a label."], next="Unit 5: Predicting Exam Scores")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
