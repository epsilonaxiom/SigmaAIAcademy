from ml_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="ml_u1", course=COURSE, unit_no=1, unit="How Machines Learn from Data", units=UNITS,
 title="Machine Learning Foundations, Unit 1: How Machines Learn from Data (Features, Labels, Test Sets)",
 summary="Start the Machine Learning Foundations course here. Learn the three kinds of machine learning and the difference between classification and regression, how a table of data becomes features and labels, why every model must be judged on a test set it has never seen, how a simple baseline tells you whether a score is actually good, and the workflow that every machine learning project follows, including the validation set used to make choices. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete scikit-learn program that runs the whole workflow on real medical data: split, baseline, compare three models, choose one, and test it once. Every program shown has been run, and its real output is on screen.",
 prev="Math for AI, Unit 8: The Math Inside a Neural Network", next="Machine Learning Foundations, Unit 2: Linear Regression",
 tags="machine learning foundations, machine learning course, machine learning for beginners, supervised learning, unsupervised learning, classification vs regression, features and labels, train test split, validation set, baseline model, overfitting, data leakage, scikit-learn tutorial, machine learning workflow, Sigma AI Academy",
 hashtags="#MachineLearning #AI #ScikitLearn",
 thumb=("ML FOUNDATIONS  ·  UNIT 1", "HOW MACHINES", "LEARN", "features, labels, test sets"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
SPLIT3 = ["X_rest, X_te, y_rest, y_te = train_test_split(", "    X, y, test_size=0.2, random_state=%d,", "    stratify=y)", "X_tr, X_va, y_tr, y_va = train_test_split(", "    X_rest, y_rest, test_size=0.25,", "    random_state=%d, stratify=y_rest)"]
def split3(rs): return [l % rs if "%d" in l else l for l in SPLIT3]
TTS = ["from sklearn.model_selection import (", "    train_test_split)"]
KNN = ["from sklearn.neighbors import (", "    KNeighborsClassifier)"]
WINE3 = ["from sklearn.datasets import load_wine"] + TTS + ["X, y = load_wine(return_X_y=True)"] + split3(0) + ["print(len(X_tr), len(X_va), len(X_te))"]
CAP1 = ["from sklearn.datasets import load_breast_cancer"] + TTS + ["X, y = load_breast_cancer(return_X_y=True)"] + split3(1) + ["print(X.shape)", "print(len(X_tr), len(X_va), len(X_te))"]
CAP2 = ["from sklearn.dummy import DummyClassifier", "from sklearn.tree import DecisionTreeClassifier"] + KNN + ["from sklearn.preprocessing import (", "    StandardScaler)", "from sklearn.pipeline import make_pipeline", "models = {", "  \"baseline\": DummyClassifier(", "    strategy=\"most_frequent\"),", "  \"tree\": DecisionTreeClassifier(", "    max_depth=3, random_state=0),", "  \"knn\": KNeighborsClassifier(),", "  \"scaled knn\": make_pipeline(", "    StandardScaler(), KNeighborsClassifier()),", "}"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Machine Learning Foundations, Unit 1: how machines learn from data.",
 "In the last two courses, you learned Python, and the math inside the models. Now we put them to work. This course is about the craft of machine learning: taking real data, training a model on it, and knowing, honestly, how good that model is.",
 "First, the three kinds of machine learning.",
 "Then how a table of data becomes features and labels.",
 "You'll see why a model must be tested on data it has never seen.",
 "You'll learn to ask the most useful question in the field: compared to what?",
 "And you'll meet the workflow that every project follows.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 1: How Machines Learn from Data",
 topics=["1  Three kinds of learning", "2  Features and labels", "3  Training and test sets", "4  Baselines", "5  The workflow"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Three Kinds of Learning", "supervised, unsupervised, reinforcement",
 ["Lesson 1. Three kinds of learning.", "Machine learning means: a program improves at a task by studying examples, without being given the rules. What changes is the kind of examples it gets."], "Lesson 1: Three kinds of learning")
add("table", ["There are three main kinds.",
 "In supervised learning, every example comes with the correct answer. An email, and whether it was spam. The model learns to produce the answer for new examples. This is by far the most common kind, and it is the heart of this course.",
 "In unsupervised learning, there are no answers. The model looks for structure by itself, such as groups of similar customers.",
 "In reinforcement learning, a program acts, and receives rewards or penalties. It learns by trial and error. That is how programs learn to play games, and how robots learn to walk."],
 ch="The three kinds", head="Three kinds of machine learning", cols=["Kind", "It learns from", "Example"], widths=[3.2, 4.6, 4.4],
 rows=[["Supervised", "Examples with answers", "Spam or not spam"], ["Unsupervised", "Examples only", "Grouping customers"], ["Reinforcement", "Rewards for actions", "Playing a game"]])
add("table", ["Supervised learning itself comes in two flavours. The difference is the type of answer.",
 "In classification, the answer is a category. Spam or not spam. Cat, dog, or bird. The possible answers are called classes.",
 "In regression, the answer is a number. The price of a house. Tomorrow's temperature.",
 "Ask yourself: is the answer one of a few named choices, or a quantity on a scale? That one question decides which models and which scores you'll use."],
 ch="Classification and regression", head="Supervised learning: two flavours", cols=["", "Classification", "Regression"], widths=[3.0, 4.6, 4.6],
 rows=[["The answer is", "A category", "A number"], ["Examples", "Spam? Which animal?", "Price, temperature"], ["Typical score", "Accuracy", "Average error"]])
add("bullets", ["Some vocabulary we'll use all the time.",
 "A model is a function with parameters, as you saw in Math for A I. It turns an input into a prediction.",
 "Training, or fitting, means finding the parameters that make the predictions match the known answers.",
 "A prediction is the model's answer for an input. Often, an input it has never seen.",
 "In scikit learn, those two ideas are two methods: fit, and predict. Every model in the library has them."],
 ch="Model, training, prediction", head="Model, training, prediction",
 items=["Model: a function with parameters", "Training (fitting): find good parameters", "Prediction: the model's answer for an input", "scikit-learn:  model.fit(...)   model.predict(...)"])
worked(1, "which kind of learning?", "Five tasks. For each one, decide:\nsupervised, unsupervised, or reinforcement?\nIf supervised: classification or regression?", "do we have answers? what type are they?",
 ["Let's work through an example. Here are five tasks.",
  "For each one, we'll decide which kind of learning it is. And if it is supervised: classification, or regression."])
add("table", ["Step by step. Ask two questions. Do we have the correct answers? And what type are they?",
 "Predict the price of a used car, from past sales. We have the answers, the sale prices, and they are numbers. Supervised, regression.",
 "Decide whether a scan shows a tumour, from scans that doctors have labelled. Answers, and they are categories. Supervised, classification.",
 "Sort news articles into topics, when nobody has labelled them. No answers. Unsupervised.",
 "Teach a program to win at chess by playing against itself. It gets a reward for winning. Reinforcement.",
 "Predict how many bikes a city will rent tomorrow. The answer is a count, which is a number. Supervised, regression."],
 ch="Step by step", head="Step by step: two questions", cols=["Task", "Answers?", "Kind"], widths=[5.0, 3.0, 4.2],
 rows=[["Used car price", "Yes: numbers", "Regression"], ["Tumour or not", "Yes: categories", "Classification"], ["Group news articles", "No", "Unsupervised"], ["Win at chess", "Rewards", "Reinforcement"], ["Bikes rented tomorrow", "Yes: numbers", "Regression"]])
code("The program", ["Here is a small program that shows supervised and unsupervised learning on the same data.",
 "There are six points. Three sit near the bottom left, and three near the top right.",
 "For supervised learning, we also have y: the answer for each point. Zero, or one.",
 "A nearest neighbours model is trained on the points and their answers. Asked about two new points, it predicts zero for the first, and one for the second. Correct.",
 "For unsupervised learning, k means gets only the points. No answers. We ask it for two groups.",
 "It finds the same two groups. But look: it calls them one and zero, the other way round. Without answers, a model can find the groups. It cannot know what they are called."],
 ["import numpy as np"] + KNN + ["from sklearn.cluster import KMeans", "X = np.array([[1, 1], [1, 2], [2, 1],", "              [8, 8], [8, 9], [9, 8]])", "y = np.array([0, 0, 0, 1, 1, 1])", "model = KNeighborsClassifier(n_neighbors=3)", "model.fit(X, y)", "print(model.predict([[2, 2], [9, 9]]))", "groups = KMeans(n_clusters=2, n_init=10,", "                random_state=0).fit(X)", "print(groups.labels_)"], ["[0 1]", "[1 1 1 0 0 0]"],
 [None, {"hl": [4, 5]}, {"hl": [6]}, {"hl": [7, 8, 9], "out": 1}, {"hl": [10, 11]}, {"hl": [12], "out": 2}], ch="The program", **SIDE)
tips(["Result: 2 regression, 1 classification, 1 unsupervised, 1 reinforcement", "Tip: a count or an amount is a number: regression", "Tip: no labels? Ask whether you could collect some"],
 ["The result: two regression tasks, one classification, one unsupervised, and one reinforcement.",
  "A tip. A count, or an amount, is a number. So it is regression.",
  "Another tip. If you have no labels, ask whether you could collect some. A few hundred labelled examples often turn a hard unsupervised problem into an easy supervised one."])
mistakes(["Calling every prediction task classification", "Using class numbers 0, 1, 2 as if they were quantities", "Expecting clustering to name its groups"],
 ["Three mistakes to avoid.", "First, calling every prediction task classification. If the answer is a number, it is regression.",
  "Second, treating class numbers as quantities. Class two is not twice class one. The numbers are only names.",
  "Third, expecting a clustering model to name its groups. It only finds them."])
practice("A streaming service wants to predict\nhow many minutes a user will watch tonight,\nfrom their viewing history.\nWhich kind of learning is this?",
 "Supervised learning: regression.\nPast evenings give the answers, and they are numbers.",
 ["Your turn.", "A streaming service wants to predict how many minutes a user will watch tonight, from their viewing history. Which kind of learning is this?", "Pause and think.",
  "Supervised learning, and regression.", "Past evenings provide the correct answers, so it is supervised. And minutes are a number, so it is regression. If the question were: will they watch anything at all, yes or no, it would be classification."], a_at=3)

# ---------------- Lesson 2
section(2, "Features and Labels", "turning a table into X and y",
 ["Lesson 2. Features and labels.", "A supervised model needs its data in one particular shape. Getting it into that shape is the first job in every project."], "Lesson 2: Features and labels")
add("table", ["Here is a tiny dataset: four houses.",
 "Each row is one example. One house.",
 "The columns we use to make the prediction are called features. Here, the size, and the city.",
 "The column we want to predict is called the label, or the target. Here, the price.",
 "By convention, the features are stored in a table called capital X, and the labels in a list called small y. X has one row per example, and one column per feature. That is a matrix, from Math for A I. And y is a vector."],
 ch="Rows, features, labels", head="Rows are examples. Columns are features", cols=["Size (m²)", "City", "Price"], widths=[3.4, 3.4, 3.4],
 rows=[["50", "Leeds", "150"], ["80", "York", "260"], ["65", "Leeds", "190"], ["120", "York", "400"]])
code("A real dataset", ["Let's look at a real dataset that ships with scikit learn. It describes wines from three different growers.",
 "The features have a hundred and seventy-eight rows, and thirteen columns. So, a hundred and seventy-eight wines, with thirteen measurements each. And there is one label per wine.",
 "The first three features are the alcohol content, the malic acid, and the ash.",
 "The first wine has an alcohol content of fourteen point two three. Its label is zero: it comes from grower number zero."],
 ["from sklearn.datasets import load_wine", "data = load_wine()", "print(data.data.shape, data.target.shape)", "print(data.feature_names[:3])", "print(data.data[0][:3], data.target[0])"], ["(178, 13) (178,)", "['alcohol', 'malic_acid', 'ash']", "[14.23  1.71  2.43] 0"],
 [None, {"hl": [2], "out": 1, "note": "X: 178 rows, 13 columns"}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3, "note": "One wine, and its label"}], ch="A real dataset")
add("bullets", ["Models do arithmetic. So every feature must be a number.",
 "Numbers stay as they are: a size, an age, a temperature.",
 "A yes or no feature becomes one or zero.",
 "A category, such as a city, is harder. We must not write Leeds as one and York as two. The model would think York is twice Leeds.",
 "The fix is to give each category its own column, holding a one or a zero. One column for Leeds, one for York. This is called one-hot encoding."],
 ch="Features must be numbers", head="Features must be numbers",
 items=["Numbers: keep them", "Yes / no: 1 or 0", "Categories: never 1, 2, 3", "One column per category: one-hot encoding"])
add("bullets", ["Choosing features takes judgement. Three rules help.",
 "A feature must be related to the label. The colour of the front door says little about the price.",
 "A feature must be available at the moment of prediction. To predict a price before the sale, you cannot use the tax paid on the sale.",
 "And a feature must not contain the answer. If one column is the price in another currency, the model will look brilliant, and be useless. This is called leakage, and it is the most common way that machine learning projects fool themselves."],
 ch="Choosing features", head="Choosing features: three rules",
 items=["Related to the label", "Known at prediction time", "Must not contain the answer: leakage"])
worked(2, "from a table to X and y", "Four houses:  size, city, price.\nBuild the feature table X and the labels y,\nready for a model.\nPrice is the label.", "numbers stay, categories become columns",
 ["Let's work through an example. We have the four houses, with their size, city, and price.",
  "We'll build X and y, ready for a model. The price is the label."])
add("table", ["Step by step.",
 "The price is the label, so it goes into y, and it leaves the table.",
 "The size is already a number. It stays.",
 "The city is a category with two values. It becomes two columns: city Leeds, and city York. The first house is in Leeds, so it gets a one and a zero.",
 "So X has four rows and three columns, and every entry is a number. And y has four prices."],
 ch="Step by step", head="Step by step: the feature table X", cols=["size", "city_Leeds", "city_York", "y: price"], widths=[2.6, 3.2, 3.2, 3.0],
 rows=[["50", "1", "0", "150"], ["80", "0", "1", "260"], ["65", "1", "0", "190"], ["120", "0", "1", "400"]])
code("The program", ["Here is the program, using pandas, from the Python course.",
 "The table is a data frame with three columns.",
 "The function get dummies does the one-hot encoding. We give it the two feature columns, and it replaces the city with one column per city.",
 "The label is the price column.",
 "Here is X: the size, then city Leeds, and city York, in ones and zeros.",
 "Its shape is four by three. And y holds the four prices."],
 ["import pandas as pd", "df = pd.DataFrame({", "  \"size\": [50, 80, 65, 120],", "  \"city\": [\"Leeds\", \"York\", \"Leeds\", \"York\"],", "  \"price\": [150, 260, 190, 400]})", "X = pd.get_dummies(df[[\"size\", \"city\"]],", "                   dtype=int)", "y = df[\"price\"]", "print(X.values)", "print(X.shape)", "print(y.values)"], ["[[ 50   1   0]", " [ 80   0   1]", " [ 65   1   0]", " [120   0   1]]", "(4, 3)", "[150 260 190 400]"],
 [None, {"hl": [1, 2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7]}, {"hl": [8], "out": 4}, {"hl": [9, 10], "out": 6}], ch="The program", **SIDE)
tips(["Result: X is 4 × 3, all numbers.  y has 4 prices", "Tip: check X.shape and y.shape before training", "Tip: write down what one row means"],
 ["The result: X has four rows and three columns, all numbers, and y has four prices.",
  "A tip. Print the shape of X, and the shape of y, before you train anything. The number of rows must match.",
  "Another tip. Write down what one row means. One house? One sale? One visit? Many bugs come from not being sure."])
mistakes(["Leaving the label inside X", "Numbering categories 1, 2, 3", "Using a feature you won't have at prediction time"],
 ["Three mistakes to avoid.", "First, leaving the label inside X. The model will simply copy it.",
  "Second, numbering categories one, two, three.",
  "Third, using a feature that you won't have at prediction time."])
practice("A dataset of 500 patients has columns:\nage, blood pressure, smoker (yes / no), diagnosis.\nWe predict the diagnosis.\nWhat is the shape of X?  And of y?",
 "X: 500 rows, 3 columns.   y: 500 labels\nsmoker becomes 1 or 0.",
 ["Your turn.", "A dataset of five hundred patients has four columns: age, blood pressure, smoker, yes or no, and diagnosis. We predict the diagnosis. What is the shape of X? And of y?", "Pause and think.",
  "X has five hundred rows and three columns. y has five hundred labels.", "The diagnosis is the label, so three feature columns remain. Smoker is a yes or no feature, so it becomes a single column of ones and zeros."], a_at=3)

# ---------------- Lesson 3
section(3, "Training and Test Sets", "judge a model on data it has never seen",
 ["Lesson 3. Training and test sets.", "Here is the most important idea in this course. A model is not judged by how well it handles the data it learned from."], "Lesson 3: Training and test sets")
add("bullets", ["Think of a student preparing for an exam.",
 "A student who memorises last year's answers will score a hundred percent on last year's paper.",
 "But the real exam has new questions. Only a student who understood the subject will do well.",
 "A model is the same. We don't care how it does on examples it has already seen. We care how it does on new ones. That ability is called generalisation.",
 "So we hide part of the data from the model during training, and use it as the exam."],
 ch="Memorising is not learning", head="Memorising is not learning",
 items=["Old exam, memorised: 100%", "New questions: a different story", "The goal: generalise to new examples", "So: hide some data, and test on it"])
add("flow", ["Here is how it works.",
 "Start with all the labelled data.",
 "Split it at random into two parts. The larger part, usually seventy-five or eighty percent, is the training set. The rest is the test set.",
 "Train the model on the training set only.",
 "Then ask it to predict the test set, and compare with the true labels. That score is an honest estimate of how the model will do on new data."],
 ch="Split, train, test", head="Split, train, test", steps=["All the\nlabelled data", "Split at random\n75% / 25%", "Train on the\ntraining set", "Score on the\ntest set"], note="The test set is never used for training", at=[1, 2, 3, 4, 4])
add("table", ["In scikit learn, the function train test split does the cutting. It has three settings worth knowing.",
 "Test size is the fraction to hold out. Zero point two five means a quarter.",
 "Random state fixes the shuffle, so that you get the same split every time you run the program. Without it, your results change on every run.",
 "Stratify keeps the mix of classes the same in both parts. If thirty percent of the wines come from grower one, then so do thirty percent of the training set, and thirty percent of the test set."],
 ch="train_test_split", head="train_test_split: three settings", cols=["Setting", "What it does"], widths=[4.2, 8.0],
 rows=[["test_size=0.25", "Hold out a quarter for testing"], ["random_state=0", "The same shuffle on every run"], ["stratify=y", "The same class mix in both parts"]])
worked(3, "is the model as good as it looks?", "178 wines, 3 growers.\nA nearest-neighbour model\nmemorises its training data.\nCompare its accuracy on the training set\nand on the test set.", "split first, then score both",
 ["Let's work through an example, with the wine data. We'll use a model that memorises: for a new wine, it finds the single most similar wine in its training set, and copies its label.",
  "We'll compare its accuracy on the training set, and on the test set."])
add("table", ["Step by step.",
 "A quarter of a hundred and seventy-eight is forty-five wines for the test set. That leaves a hundred and thirty-three for training.",
 "On the training set, the model is perfect. Of course it is. Each wine's most similar wine is itself.",
 "On the test set, it gets thirty-two out of forty-five. Seventy-one percent.",
 "The gap between the two scores is twenty-nine points. The training score told us nothing. Only the test score is an estimate of real performance."],
 ch="Step by step", head="Step by step: two very different scores", cols=["Quantity", "Calculation", "Result"], widths=[4.2, 4.6, 3.4],
 rows=[["Test set", "25% of 178", "45 wines"], ["Training set", "178 - 45", "133 wines"], ["Training accuracy", "133 / 133", "1.0"], ["Test accuracy", "32 / 45", "0.711"]])
code("The program", ["Here is the program.",
 "Load the wine data, as X and y.",
 "Split it. A quarter goes to the test set, with a fixed random state, and stratified by the label. The function returns four pieces: the training features, the test features, the training labels, and the test labels.",
 "The model is fitted on the training pieces only.",
 "The shapes confirm the split: a hundred and thirty-three wines, and forty-five.",
 "The training accuracy is one. The test accuracy is zero point seven one one."],
 ["from sklearn.datasets import load_wine"] + TTS + KNN + ["X, y = load_wine(return_X_y=True)", "X_tr, X_te, y_tr, y_te = train_test_split(", "    X, y, test_size=0.25, random_state=0,", "    stratify=y)", "model = KNeighborsClassifier(n_neighbors=1)", "model.fit(X_tr, y_tr)", "print(X_tr.shape, X_te.shape)", "print(model.score(X_tr, y_tr))", "print(round(model.score(X_te, y_te), 3))"], ["(133, 13) (45, 13)", "1.0", "0.711"],
 [None, {"hl": [5]}, {"hl": [6, 7, 8]}, {"hl": [9, 10]}, {"hl": [11], "out": 1}, {"hl": [12, 13], "out": 3}], ch="The program", **SIDE)
tips(["Result: 1.0 on training data, 0.711 on test data", "Tip: always report the test score", "Tip: a big gap between the two means memorising"],
 ["The result: an accuracy of one on the training data, and zero point seven one one on the test data.",
  "A tip. Always report the test score. A training score on its own means nothing.",
  "Another tip. A big gap between the two scores means the model is memorising. The name for that is overfitting, and Unit 5 is all about it."])
mistakes(["Scoring the model on its own training data", "Splitting without shuffling: sorted data splits badly", "Forgetting random_state, so results keep changing"],
 ["Three mistakes to avoid.", "First, scoring a model on its own training data.",
  "Second, splitting without shuffling. If the data is sorted by label, the test set may contain a single class. Train test split shuffles for you.",
  "Third, forgetting the random state, so that your results change every time."])
practice("You have 1,000 labelled examples\nand hold out 20% for testing.\nHow many examples are in each part?\nA model scores 99% on training, 70% on test. Good?",
 "800 for training, 200 for testing.\nNo: it memorises. Expect about 70% on new data.",
 ["Your turn.", "You have one thousand labelled examples, and you hold out twenty percent for testing. How many examples are in each part? And a model scores ninety-nine percent on the training set, and seventy on the test set. Is it a good model?", "Pause and think.",
  "Eight hundred for training, and two hundred for testing. And no.", "The model has memorised its training data. On new data, expect about seventy percent. The ninety-nine is not real."], a_at=3)

# ---------------- Lesson 4
section(4, "Baselines", "compared to what?",
 ["Lesson 4. Baselines.", "Your model scores ninety percent on the test set. Is that good? You cannot know, until you ask: compared to what?"], "Lesson 4: Baselines")
add("big", ["A baseline is the simplest possible way to make a prediction, without learning anything from the features.",
 "For classification, the usual baseline is: always predict the most common class.",
 "For regression, it is: always predict the mean of the training labels. You met both ideas in the statistics unit of Math for A I. A model has only learned something if it beats its baseline."],
 ch="What a baseline is", head="A baseline: the simplest possible predictor", text="Classification: always the most common class\nRegression: always the mean", sub="A model must beat its baseline", sc=0.8)
code("95% accurate, and useless", ["Here is why this matters. Imagine a thousand bank transactions, where about five percent are fraud.",
 "In this simulated data, forty-five of the thousand are fraud.",
 "Now take a so-called model that always answers: not fraud. It is right nine hundred and fifty-five times. Its accuracy is ninety-five and a half percent.",
 "And it has never caught a single fraud. When one class is rare, a high accuracy can mean nothing at all. The baseline exposes it."],
 ["import numpy as np", "rng = np.random.default_rng(0)", "y = (rng.random(1000) < 0.05).astype(int)", "print(y.sum())", "print(np.mean(y == 0))"], ["45", "0.955"],
 [None, {"hl": [2, 3], "out": 1, "note": "45 frauds in 1,000"}, {"hl": [4], "out": 2, "note": "Always 'not fraud': 95.5%"}, {"hl": [4], "out": 2}], ch="95% accurate, and useless")
add("bullets", ["So make this a habit.",
 "Before you train any model, compute the baseline score. It takes one line.",
 "Then report your model's score next to it. Ninety percent against a baseline of fifty is impressive. Ninety against a baseline of eighty-nine is almost nothing.",
 "A simple model can be a baseline too. If a huge neural network barely beats a small decision tree, the tree is probably the better choice.",
 "And if your model scores below the baseline, you have a bug. That is useful to know."],
 ch="The baseline habit", head="The baseline habit",
 items=["Compute the baseline first", "Report both: model and baseline", "A simple model is also a baseline", "Below the baseline? Look for a bug"])
worked(4, "does the model beat the baseline?", "569 tumour samples: 357 benign, 212 malignant.\nA model scores 0.916 on a test set of 143.\nIs that good?\nCompare it with the baseline.", "baseline = always the most common class",
 ["Let's work through an example, with real medical data that ships with scikit learn. There are five hundred and sixty-nine tumour samples. Three hundred and fifty-seven are benign, and two hundred and twelve are malignant.",
  "A model scores zero point nine one six on a test set of a hundred and forty-three samples. Is that good? We'll compare it with the baseline."])
add("table", ["Step by step.",
 "The most common class is benign. So the baseline always answers benign.",
 "The test set holds ninety benign samples, and fifty-three malignant ones. The baseline is right on the ninety. Ninety out of a hundred and forty-three is zero point six two nine.",
 "The model is right on a hundred and thirty-one. That is zero point nine one six.",
 "So the model beats the baseline by twenty-nine points. It has clearly learned something real from the features. Now we can call it good."],
 ch="Step by step", head="Step by step: model against baseline", cols=["Predictor", "Correct, out of 143", "Accuracy"], widths=[4.8, 4.4, 3.0],
 rows=[["Baseline: always benign", "90", "0.629"], ["Nearest neighbours", "131", "0.916"], ["Improvement", "41 more", "+0.287"]])
code("The program", ["Here is the program.",
 "The data, split as in Lesson 3.",
 "Scikit learn has a ready-made baseline, called the dummy classifier. With the strategy most frequent, it always predicts the most common class of the training set.",
 "The real model is a nearest neighbours model, with its default settings.",
 "The baseline scores zero point six two nine. The model scores zero point nine one six."],
 ["from sklearn.datasets import load_breast_cancer"] + TTS + ["from sklearn.dummy import DummyClassifier"] + KNN + ["X, y = load_breast_cancer(return_X_y=True)", "X_tr, X_te, y_tr, y_te = train_test_split(", "    X, y, test_size=0.25, random_state=0,", "    stratify=y)", "base = DummyClassifier(", "    strategy=\"most_frequent\").fit(X_tr, y_tr)", "model = KNeighborsClassifier().fit(X_tr, y_tr)", "print(round(base.score(X_te, y_te), 3))", "print(round(model.score(X_te, y_te), 3))"], ["0.629", "0.916"],
 [None, {"hl": [6, 7, 8, 9]}, {"hl": [3, 10, 11]}, {"hl": [12]}, {"hl": [13, 14], "out": 2}], ch="The program", **SIDE)
tips(["Result: baseline 0.629, model 0.916", "Tip: fit the baseline on the training set, like any model", "Tip: with rare classes, accuracy is not enough"],
 ["The result: the baseline scores zero point six two nine, and the model zero point nine one six.",
  "A tip. Fit the baseline on the training set, and score it on the test set, exactly like a real model.",
  "Another tip. When one class is rare, accuracy is not enough. Unit 4 gives you better scores for that case."])
mistakes(["Reporting a score with nothing to compare it to", "Being impressed by high accuracy on rare-class data", "Skipping the baseline because it seems too simple"],
 ["Three mistakes to avoid.", "First, reporting a score with nothing to compare it to.",
  "Second, being impressed by a high accuracy when one class is rare.",
  "Third, skipping the baseline because it seems too simple. That is exactly why it is useful."])
practice("In a dataset of 200 emails, 150 are not spam.\nWhat accuracy does the baseline get?\nA model scores 78%. Is it impressive?",
 "Baseline: 150 / 200 = 75%\n78% is only 3 points better: not impressive.",
 ["Your turn.", "In a dataset of two hundred emails, a hundred and fifty are not spam. What accuracy does the baseline get? And a model scores seventy-eight percent. Is it impressive?", "Pause and think.",
  "The baseline gets seventy-five percent. So no, not really.", "Always answering not spam is right a hundred and fifty times out of two hundred. The model is only three points better than doing nothing clever at all."], a_at=3)

# ---------------- Lesson 5
section(5, "The Workflow", "the steps every project follows",
 ["Lesson 5. The workflow.", "You now have all the pieces. Let's put them in order, and add the last one."], "Lesson 5: The workflow")
add("flow", ["Every supervised learning project follows the same five steps.",
 "One. Define the question, and build X and y. That was Lessons 1 and 2.",
 "Two. Split the data, before you look at anything else. Lesson 3.",
 "Three. Compute a baseline. Lesson 4.",
 "Four. Train models, and choose the best one.",
 "Five. Test the chosen model, once, on the test set. That number is what you report."],
 ch="Five steps", head="The machine learning workflow", steps=["1. Question,\nX and y", "2. Split", "3. Baseline", "4. Train\nand choose", "5. Test\nonce"], note="The order matters", at=[1, 2, 3, 4, 5, 5])
add("bullets", ["Step four hides a trap. Most models have settings that you must choose. For a nearest neighbours model: how many neighbours, k? These settings are called hyperparameters.",
 "The natural idea is to try several values, and keep the one with the best test score.",
 "But then the test set has helped to build the model. You picked the setting that happens to suit those particular examples. The test score is no longer an honest exam. It is too optimistic.",
 "The test set must stay locked away until the very end.",
 "So we need a third set of data, for making choices."],
 ch="A trap in step 4", head="A trap: choosing with the test set",
 items=["Models have settings: hyperparameters", "Tempting: pick the best test score", "Then the test score is too optimistic", "We need a third set, for choosing"])
add("table", ["That third set is called the validation set. So the data is split three ways.",
 "The training set is for fitting the model. It is the largest part, often sixty percent.",
 "The validation set is for making choices: which model, and which settings. You may use it as often as you like.",
 "The test set is for the final score. You use it once, at the very end, after every choice has been made.",
 "Think of it as homework, practice exams, and the real exam."],
 ch="Three sets", head="Three sets, three jobs", cols=["Set", "Used for", "How often"], widths=[3.2, 5.6, 3.4],
 rows=[["Training (60%)", "Fitting the model", "Every fit"], ["Validation (20%)", "Choosing models and settings", "As needed"], ["Test (20%)", "The final, honest score", "Once"]])
worked(5, "choose k, the honest way", "178 wines. A nearest-neighbours model,\nwith the features standardised first.\nWhich k is best:  1, 3, 5, 9, or 15?\nThen report an honest final score.", "choose on validation, report on test",
 ["Let's work through an example, with the wine data. We'll use a nearest neighbours model, with the features standardised first. You saw in Math for A I why that matters.",
  "Which number of neighbours is best: one, three, five, nine, or fifteen? We'll choose it the honest way, and then report a final score."])
code("Split three ways", ["First, the three-way split. Train test split only cuts in two, so we call it twice.",
 "The first call sets aside twenty percent as the test set. We will not touch it again until the end.",
 "The second call cuts the rest into training and validation. A quarter of the remaining eighty percent is twenty percent of the whole.",
 "That gives a hundred and six wines for training, thirty-six for validation, and thirty-six for testing."],
 WINE3, ["106 36 36"],
 [None, {"hl": [4, 5, 6], "note": "20% for the test set"}, {"hl": [7, 8, 9], "note": "Then 25% of the rest"}, {"hl": [10], "out": 1, "note": "Train 106, validation 36, test 36"}], ch="Split three ways", **SIDE)
add("table", ["Step by step. For each value of k, we train on the training set, and score on the validation set.",
 "One neighbour: zero point nine four four. Three neighbours: the same.",
 "Five neighbours: zero point nine seven two. That is thirty-five out of thirty-six.",
 "Nine and fifteen fall back to zero point nine four four.",
 "So we choose five. Only now do we open the test set: the model with five neighbours scores zero point nine seven two there as well. That is the number we report."],
 ch="Step by step", head="Step by step: choose on validation", cols=["k", "Validation accuracy", "Decision"], widths=[2.4, 5.0, 4.4],
 rows=[["1", "0.944", "—"], ["3", "0.944", "—"], ["5", "0.972", "Chosen"], ["9", "0.944", "—"], ["15", "0.944", "—"], ["5", "Test: 0.972", "Reported"]])
code("The program", ["Here is the program. It continues from the three-way split.",
 "A pipeline, from the Python course, chains the scaler and the model, so that the scaling is learned from the training set only.",
 "The loop builds one pipeline for each value of k, fits it on the training set, and prints its validation score.",
 "Five neighbours is best, with zero point nine seven two.",
 "Finally, the chosen model is scored on the test set. Once.",
 "Zero point nine seven two. Because the test set played no part in any choice, we can trust that number."],
 KNN + ["from sklearn.preprocessing import (", "    StandardScaler)", "from sklearn.pipeline import make_pipeline", "for k in [1, 3, 5, 9, 15]:", "    model = make_pipeline(StandardScaler(),", "        KNeighborsClassifier(n_neighbors=k))", "    model.fit(X_tr, y_tr)", "    print(k, round(model.score(X_va, y_va), 3))", "model = make_pipeline(StandardScaler(),", "    KNeighborsClassifier(n_neighbors=5))", "model.fit(X_tr, y_tr)", "print(round(model.score(X_te, y_te), 3))"], ["1 0.944", "3 0.944", "5 0.972", "9 0.944", "15 0.944", "0.972"],
 [None, {"hl": [2, 3, 4]}, {"hl": [5, 6, 7, 8, 9]}, {"hl": [9], "out": 5}, {"hl": [10, 11, 12, 13]}, {"hl": [13], "out": 6}], ch="The program", pre=WINE3[:-1], **SIDE)
tips(["Result: k = 5.  Validation 0.972, test 0.972", "Tip: choose on validation, report on test", "Tip: with 36 examples, one mistake is 3 points"],
 ["The result: five neighbours, with zero point nine seven two on validation, and zero point nine seven two on the test set.",
  "A tip. Choose on the validation set. Report on the test set.",
  "Another tip. With thirty-six examples, a single mistake moves the score by almost three points. The differences here are small, so don't read too much into them. That is the standard error, from Math for A I."])
mistakes(["Choosing settings with the test set", "Testing again and again until the score looks good", "Scaling with statistics from the whole dataset"],
 ["Three mistakes to avoid.", "First, choosing settings with the test set.",
  "Second, testing again and again, until the score looks good. Each look turns the test set into one more validation set.",
  "Third, scaling with statistics computed on the whole dataset. Information from the test set leaks into training. A pipeline prevents it."])
practice("You try 50 different settings and keep\nthe one with the best validation score: 94%.\nWill the test score be exactly 94%?\nHigher or lower, most likely?",
 "Probably a little lower.\nThe best of 50 was partly lucky on the validation set.",
 ["Your turn.", "You try fifty different settings, and keep the one with the best validation score: ninety-four percent. Will the test score be exactly ninety-four? Higher, or lower, most likely?", "Pause and think.",
  "Probably a little lower.", "The best of fifty attempts was partly good, and partly lucky on those particular validation examples. The luck does not carry over to the test set. That is exactly why the test set exists."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 1 together with one complete program.", "It runs the whole workflow on the tumour data: split, baseline, compare models, choose one, and test it once."],
 ch="Putting Unit 1 together: the whole workflow", tag="Putting Unit 1 together", color="#ffd166", title="The Whole Workflow, on Real Data", sub="split, baseline, compare, choose, test once")
add("flow", ["Here is the problem. We have five hundred and sixty-nine tumour samples, with thirty measurements each, and a label: malignant, or benign. We want a model that predicts the label, and an honest estimate of its accuracy.",
 "Step one. The data is already in the form of X and y. We split it three ways.",
 "Step two. We define a baseline, and three candidate models.",
 "Step three. We fit each one on the training set, and compare them on the validation set.",
 "Step four. We take the winner, and score it on the test set. Once."],
 ch="The plan", head="The plan: an honest model for tumour data", steps=["1. Split\nthree ways", "2. Baseline and\n3 candidates", "3. Compare on\nvalidation", "4. Test the\nwinner once"], note="569 samples, 30 features, 2 classes", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: split", ["Part one of the program: the data, and the split.",
 "The data loads as X and y.",
 "Twenty percent is set aside as the test set.",
 "The rest is cut into training and validation.",
 "X has five hundred and sixty-nine rows and thirty columns. The three sets hold three hundred and forty-one, a hundred and fourteen, and a hundred and fourteen samples."],
 CAP1, ["(569, 30)", "341 114 114"],
 [None, {"hl": [3]}, {"hl": [4, 5, 6], "note": "Test set: locked away"}, {"hl": [7, 8, 9]}, {"hl": [10, 11], "out": 2, "note": "Train 341, validation 114, test 114"}], ch="Part 1: split", **SIDE)
code("The complete program, part 2: candidates", ["Part two: the candidates. They go into a dictionary, so that we can loop over them by name.",
 "The baseline always predicts the most common class.",
 "The tree is a decision tree, limited to three levels of questions. You met it in the Python course, and Unit 6 of this course explains it fully.",
 "Then two nearest neighbours models. One uses the raw features. The other standardises them first, inside a pipeline.",
 "Nothing is trained yet. These are four untrained models, waiting for data."],
 CAP2, [],
 [None, {"hl": [8, 9]}, {"hl": [10, 11]}, {"hl": [12, 13, 14]}, {"hl": [7, 15]}], ch="Part 2: candidates", pre=CAP1[:-2], **SIDE)
code("The complete program, part 3: choose, then test", ["Part three: compare, choose, and test.",
 "The loop fits each candidate on the training set, and scores it on the validation set. It remembers the best one.",
 "The baseline scores zero point six two three. That is the number to beat.",
 "The tree scores zero point nine three. The plain nearest neighbours model, zero point nine three nine. And with scaling: zero point nine eight two. Scaling the features was worth four points, for free.",
 "So the program chooses the scaled nearest neighbours model.",
 "And only then, the test set. Zero point nine six five. A little below the validation score, as you would expect from the winner of a contest. That is our honest estimate: on new samples, this model should be right about ninety-six or ninety-seven times in a hundred."],
 ["best, best_score = None, 0", "for name, model in models.items():", "    model.fit(X_tr, y_tr)", "    score = model.score(X_va, y_va)", "    print(name, round(score, 3))", "    if score > best_score:", "        best, best_score = name, score", "print(\"chosen:\", best)", "final = models[best].score(X_te, y_te)", "print(\"test:\", round(final, 3))"],
 ["baseline 0.623", "tree 0.93", "knn 0.939", "scaled knn 0.982", "chosen: scaled knn", "test: 0.965"],
 [None, {"hl": [1, 2, 3, 4, 5, 6]}, {"hl": [4], "out": 1}, {"hl": [4], "out": 4}, {"hl": [7], "out": 5}, {"hl": [8, 9], "out": 6}], ch="Part 3: choose, then test", pre=CAP1[:-2] + CAP2, **SIDE)
add("bullets", ["Look at what the workflow gave us.",
 "The baseline told us that sixty-two percent is worth nothing on this data.",
 "The validation set let us compare three models, and pick one, without touching the test set.",
 "The test set gave one honest number, zero point nine six five, used once.",
 "And a warning. For a medical model, accuracy is not the whole story. Missing a malignant tumour is far worse than a false alarm. Measuring that difference is the subject of Unit 4."],
 ch="What the workflow gave us", head="What the workflow gave us",
 items=["Baseline 0.623: the number to beat", "Validation: compare and choose freely", "Test 0.965: one honest number", "Next question: which mistakes matter most?"])
add("table", ["Here are the key terms from this unit.",
 "Supervised learning means learning from examples with answers.",
 "Features are the inputs, X. The label is the answer, y.",
 "The training set is for fitting, the validation set is for choosing, and the test set is for the final score.",
 "A baseline is the simplest predictor, and the number to beat.",
 "Generalisation means doing well on new data.",
 "And leakage means information about the answer, or about the test set, slipping into training."],
 ch="Key terms from Unit 1", head="Key terms from Unit 1", cols=["Term", "Meaning"], widths=[4.6, 7.6],
 rows=[["Supervised learning", "Learning from examples with answers"], ["Features X, label y", "The inputs; the answer to predict"], ["Train, validation, test", "Fit; choose; final score, once"], ["Baseline", "The simplest predictor: beat it"], ["Generalisation", "Doing well on new data"], ["Leakage", "The answer slipping into training"]])
add("bullets", ["Here is Unit 1 in four lines.",
 "Supervised learning needs features, X, and labels, y.",
 "Split the data before anything else, and never train on the test set.",
 "Always compare with a baseline.",
 "And choose on validation, then test once."],
 ch="Unit 1 in four lines", head="Unit 1 in four lines",
 items=["Features X, labels y", "Split first. Never train on the test set", "Compare with a baseline", "Choose on validation. Test once"])
practice("A colleague says:  'I tried 20 models and\nkept the one with the best test score: 97%.\nSo my model is 97% accurate.'\nWhat is wrong?  How would you fix it?",
 "The test set was used to choose: 97% is optimistic.\nChoose on a validation set. Test once.",
 ["One last question for you.", "A colleague says: I tried twenty models, and kept the one with the best test score, ninety-seven percent. So my model is ninety-seven percent accurate. What is wrong? And how would you fix it?",
  "Pause and think.", "The test set was used to choose the model, so ninety-seven percent is too optimistic.", "The fix is a validation set. Compare the twenty models there, pick one, and only then score it on a test set that has never been used. That final number is the one to report."], a_at=3)
add("outro", ["That's Unit 1 of Machine Learning Foundations. You know what a model learns from, and how to judge it honestly.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, in Unit 2, we build our first real model from the ground up: linear regression."], next="Next: Unit 2, Linear Regression")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
