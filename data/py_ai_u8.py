from py_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="py_ai_u8", course=COURSE, unit_no=8, unit="Your First Machine Learning Model", units=UNITS,
 title="Python for AI, Unit 8: Your First Machine Learning Model with scikit-learn (fit, predict, score)",
 summary="Train your first machine learning models with scikit-learn. See how a model learns from examples with fit and makes predictions with predict, why data is split into a training set and a test set, how k-nearest neighbours, decision trees, logistic regression and linear regression all share one interface, why features are scaled, and how to judge a model honestly with accuracy, a confusion matrix and a check for overfitting. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program that trains and tests a model on real medical data. Every program shown has been run, and its real output is on screen.",
 prev="Python Programming for AI, Unit 7: Pandas: Exploring Data", next="Math for AI, Unit 1",
 tags="python for AI, machine learning for beginners, scikit-learn tutorial, sklearn, first machine learning model, fit predict, train test split, k nearest neighbors, decision tree, logistic regression, linear regression, StandardScaler, pipeline, confusion matrix, overfitting, Sigma AI Academy",
 hashtags="#Python #MachineLearning #AI",
 thumb=("PYTHON FOR AI  ·  UNIT 8", "FIRST ML", "MODEL", "fit, predict, score"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); _code(*a, **k)
STU = ["import numpy as np", "X = np.array([[8, 7], [2, 5], [6, 8],", "              [3, 4], [7, 6], [4, 6]])", "y = np.array([1, 0, 1, 0, 1, 0])"]
IMP = ["import numpy as np", "from sklearn.datasets import load_iris, load_wine, load_breast_cancer", "from sklearn.model_selection import train_test_split", "from sklearn.neighbors import KNeighborsClassifier",
       "from sklearn.tree import DecisionTreeClassifier, export_text", "from sklearn.linear_model import LogisticRegression, LinearRegression", "from sklearn.preprocessing import StandardScaler", "from sklearn.pipeline import make_pipeline", "from sklearn.metrics import confusion_matrix"]
IRIS = IMP + ["X, y = load_iris(return_X_y=True)", "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=7)"]
KNN3 = IRIS + ["model = KNeighborsClassifier(n_neighbors=3)", "model.fit(X_train, y_train)"]
WINE = IMP + ["X, y = load_wine(return_X_y=True)", "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)"]
WPIPE = WINE + ["model = make_pipeline(StandardScaler(), KNeighborsClassifier())", "model.fit(X_train, y_train)"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Python Programming for AI, Unit 8: your first machine learning model.",
 "Everything in this course has led here. You can write Python, you can do math on arrays, and you can clean a table of data. Now you'll hand that data to a model, and watch it learn. We'll use scikit-learn, the most widely used machine learning library in Python.",
 "First, you'll train a model, and ask it for predictions.",
 "Then you'll learn to test a model fairly.",
 "You'll meet four kinds of model that all work the same way.",
 "You'll prepare features with scaling.",
 "And you'll judge a model honestly.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 8: Your First Machine Learning Model",
 topics=["1  fit and predict", "2  Training data and test data", "3  Four models, one interface", "4  Scaling the features", "5  Judging a model honestly"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "fit and predict", "a model learns from examples",
 ["Lesson 1. Fit, and predict.", "A normal program follows rules that a programmer wrote. A machine learning model finds the rules by itself, from examples."], "Lesson 1: fit and predict")
add("compare", ["Let's compare the two ways of working.",
 "In a normal program, you write the rules. If the hours are greater than five, print pass.",
 "You need to know the rules in advance.",
 "And when the world changes, you rewrite them.",
 "In machine learning, you give examples: the features, and the right answers.",
 "The model finds the pattern that connects them.",
 "And when the world changes, you train it again on new examples."],
 ch="Rules and examples", head="Rules, or examples?",
 left=dict(title="A normal program", items=["You write the rules", "You must know them in advance", "Change means rewriting"]),
 right=dict(title="A machine learning model", items=["You give examples and answers", "The model finds the pattern", "Change means training again"]))
code("The examples", ["Here are our examples. They are the students from Units 6 and 7.",
 "Capital X is the table of features: one row for each student, with the hours studied, and the hours slept.",
 "Small y holds the answers, also called the labels: one for passed, zero for failed.",
 "Six examples, with two features each, and six labels. This pair, X and y, is what every model in scikit-learn expects."],
 STU + ["print(X.shape, y.shape)"], ["(6, 2) (6,)"],
 [None, {"hl": [1, 2], "note": "X: the features"}, {"hl": [3], "note": "y: the labels"}, {"hl": [4], "out": 1, "note": "One row of X for each label in y"}], ch="X and y", csc=0.6)
code("Create, fit, predict", ["Training a model takes three steps, and they are the same for every model in scikit-learn.",
 "Step one: create the model. This one is called k nearest neighbours. We'll see how it thinks in a moment.",
 "Step two: fit. We give the model the features and the labels, and it learns from them.",
 "Step three: predict. We ask about a new student, who studied five hours and slept seven. The model answers one: this student will pass.",
 "Predict takes a table, so we can ask about several students at once. The first will pass, and the second will not."],
 ["# X, y: the six students", "from sklearn.neighbors import KNeighborsClassifier", "model = KNeighborsClassifier(n_neighbors=3)", "model.fit(X, y)", "print(model.predict([[5, 7]]))", "print(model.predict([[7, 7], [1, 6]]))"], ["[1]", "[1 0]"],
 [None, {"hl": [1, 2], "note": "1. Create the model"}, {"hl": [3], "note": "2. fit: learn from the examples"}, {"hl": [4], "out": 1, "note": "3. predict: answer for new data"}, {"hl": [5], "out": 2}], ch="Create, fit, predict", csc=0.6, pre=STU)
add("flow", ["Remember this pattern. You'll use it for the rest of your life in machine learning.",
 "Create a model.",
 "Fit it to examples: features, and labels.",
 "And predict, for data the model has never seen.",
 "Everything else in this unit is about doing these three steps well."],
 ch="The pattern", head="The scikit-learn pattern", steps=["1. Create\nthe model", "2. Fit\n.fit(X, y)", "3. Predict\n.predict(new)"], note="The same three steps for every model", at=[1, 2, 3, 4])
add("bullets", ["How does k nearest neighbours decide? It is the simplest idea in machine learning.",
 "To fit, it just stores the examples.",
 "To predict for a new point, it measures the distance to every stored example.",
 "It picks the k closest. We chose three.",
 "And those neighbours vote. If most of them passed, the answer is pass. Similar students get similar results."],
 ch="How k nearest neighbours works", head="How k-nearest neighbours decides",
 items=["fit: store the examples", "Measure the distance to every example", "Pick the k closest (here, 3)", "The neighbours vote"])
worked(1, "be the model", "A new student studied 5 hours and slept 7.\nFind the 3 nearest neighbours, and let them vote.", "the same calculation, by hand, in NumPy",
 ["Let's work through an example. We'll be the model. A new student studied five hours, and slept seven.", "We'll calculate what k nearest neighbours calculates, with the Num pie tools from Unit 6, and check that we get the same answer."])
code("The program", ["Here is the program.",
 "The new student, as an array.",
 "The distance to each of the six students. We subtract, square, add along each row, and take the square root. It is the straight-line distance on a graph.",
 "Arg sort gives the positions from the smallest distance to the largest. We keep the first three: students two, five, and four.",
 "Their labels are one, zero, and one.",
 "The mean is zero point six seven. Two of three neighbours passed, so the vote is pass. The same answer as the model."],
 ["# X, y: the six students", "new = np.array([5, 7])", "dist = np.sqrt(((X - new) ** 2).sum(axis=1))", "print(np.round(dist, 2))", "nearest = dist.argsort()[:3]", "print(nearest, y[nearest])", "print(round(y[nearest].mean(), 2))"],
 ["[3.   3.61 1.41 3.61 2.24 1.41]", "[2 5 4] [1 0 1]", "0.67"],
 [None, {"hl": [1]}, {"hl": [2, 3], "out": 1, "note": "The distance to every student"}, {"hl": [4], "note": "The three smallest distances"}, {"hl": [5], "out": 2}, {"hl": [6], "out": 3, "note": "2 of 3 passed: predict 1"}], ch="The program", csc=0.6, pre=STU)
add("table", ["Let's trace the distances.",
 "The first student, eight and seven, is three hours of study away.",
 "The third, six and eight, is one step in each direction: a distance of one point four one. That is a neighbour.",
 "The fifth, seven and six, is two point two four away. Also a neighbour.",
 "And the sixth, four and six, is as close as the third. The three nearest are found: two passed, and one failed."],
 ch="Step by step", head="Step by step: the three nearest", cols=["Student", "Distance", "Passed", "Neighbour?"], widths=[2.8, 2.8, 2.4, 3.0],
 rows=[["0: [8, 7]", "3.0", "1", "no"], ["2: [6, 8]", "1.41", "1", "yes"], ["4: [7, 6]", "2.24", "1", "yes"], ["5: [4, 6]", "1.41", "0", "yes"]])
tips(["Result: 2 of 3 neighbours passed, so predict 1", "Tip: every model follows create, fit, predict", "Tip: predict expects a table, even for one example: [[5, 7]]"],
 ["The result: two of the three neighbours passed, so the prediction is one.",
  "A tip. Every model in scikit-learn follows the same pattern: create, fit, predict.",
  "Another tip. Predict expects a table, even for a single example. That is why there are two pairs of square brackets."])
mistakes(["Calling predict before fit", "Passing one example as [5, 7] instead of [[5, 7]]", "A different number of rows in X and y"],
 ["Three mistakes to avoid.", "First, calling predict before fit. The model has learned nothing yet, and scikit-learn stops with an error.",
  "Second, passing one example with a single pair of brackets.",
  "Third, giving X and y a different number of rows. Every example needs exactly one label."])
practice("With n_neighbors=1, what does the model predict\nfor a student who studied 3 hours and slept 4?",
 "[0]   (the nearest neighbour is the student [3, 4], who failed)",
 ["Your turn.", "Suppose we set the number of neighbours to one. What does the model predict for a student who studied three hours, and slept four?", "Pause and think.",
  "It predicts zero.", "Three and four is one of the six stored students. So the nearest neighbour is that student, at a distance of zero, and that student failed."], a_at=3)

# ---------------- Lesson 2
section(2, "Training Data and Test Data", "how to test a model fairly",
 ["Lesson 2. Training data, and test data.", "A model that gives answers is not enough. We need to know how often the answers are right. And there is one fair way to find out."], "Lesson 2: Training and test data")
add("bullets", ["Imagine a teacher who gives an exam with exactly the same questions as the homework.",
 "A student could score one hundred percent by memorising the answers, without understanding anything.",
 "A model can do the same. It can memorise its training examples.",
 "So we hold some examples back. The model never sees them during training.",
 "Afterwards, we test the model on those unseen examples. This score tells us how the model will do in the real world."],
 ch="Why we hold data back", head="Why we hold data back",
 items=["An exam with the homework questions measures memory", "A model can memorise its examples", "Hold some examples back: the test set", "The score on unseen data is the honest one"])
code("A real dataset: iris flowers", ["Six students are too few to hold any back. So let's load a real dataset, one of the most famous in machine learning. It comes with scikit-learn.",
 "It describes iris flowers. X has one hundred and fifty rows, one for each flower, and four features: the length and width of two kinds of petal, in centimetres.",
 "There are three species, so the labels are zero, one, and two. This is a classification problem with three classes.",
 "Here is the first flower: four measurements, and its label, zero, which means setosa."],
 ["from sklearn.datasets import load_iris", "data = load_iris()", "X, y = data.data, data.target", "print(X.shape, y.shape)", 'print(", ".join(data.target_names))', "print(X[0], y[0])"],
 ["(150, 4) (150,)", "setosa, versicolor, virginica", "[5.1 3.5 1.4 0.2] 0"],
 [None, {"hl": [0, 1, 2, 3], "out": 1, "note": "150 flowers, 4 measurements each"}, {"hl": [4], "out": 2, "note": "Three classes: labels 0, 1, 2"}, {"hl": [5], "out": 3}], ch="The iris dataset", csc=0.6)
code("train_test_split", ["Scikit-learn has a function that makes the split.",
 "Train test split shuffles the rows, and cuts both X and y in two. Test size zero point two keeps twenty percent for the test.",
 "It returns four arrays, always in this order: X train, X test, y train, y test.",
 "One hundred and twenty flowers for training, and thirty for the test. The random state is a seed, as in Unit 6: with the same number, you get the same split every time."],
 ["from sklearn.datasets import load_iris", "from sklearn.model_selection import train_test_split", "X, y = load_iris(return_X_y=True)", "X_train, X_test, y_train, y_test = train_test_split(", "    X, y, test_size=0.2, random_state=7)", "print(X_train.shape, X_test.shape)"],
 ["(120, 4) (30, 4)"],
 [None, {"hl": [3, 4], "note": "test_size=0.2: keep 20% for the test"}, {"hl": [3], "note": "Four results, always in this order"}, {"hl": [5], "out": 1, "note": "random_state: the same split every time"}], ch="train_test_split", csc=0.56)
code("Fit on one part, score on the other", ["Now the fair test.",
 "We create the model, as before.",
 "We fit it on the training data only.",
 "And score gives the accuracy on the test data: the fraction of the thirty unseen flowers that the model labels correctly. Zero point nine. Ninety percent, on flowers it has never seen."],
 ["# iris, split as before", "from sklearn.neighbors import KNeighborsClassifier", "model = KNeighborsClassifier(n_neighbors=3)", "model.fit(X_train, y_train)", "print(model.score(X_test, y_test))"], ["0.9"],
 [None, {"hl": [1, 2]}, {"hl": [3], "note": "fit: the training data only"}, {"hl": [4], "out": 1, "note": "score: accuracy on unseen data"}], ch="fit and score", csc=0.6, pre=IRIS)
worked(2, "where was the model wrong?", "The model scored 0.9 on 30 test flowers.\nHow many did it get wrong, and which?", "compare the predictions with the answers",
 ["Let's work through an example. The model scored zero point nine on thirty test flowers.", "A score is only a summary. Let's look at the predictions themselves, and find the mistakes."])
code("The program", ["Here is the program.",
 "We ask for a prediction for every test flower.",
 "The first ten predictions.",
 "And the first ten true labels. Compare them. They agree everywhere except in the fifth position: the model said one, and the truth is two.",
 "Comparing the two arrays gives a mask, and its sum counts the correct answers: twenty-seven of thirty. Twenty-seven divided by thirty is zero point nine."],
 ["# model: fitted as before", "pred = model.predict(X_test)", "print(pred[:10])", "print(y_test[:10])", 'print((pred == y_test).sum(), "of", len(y_test))'],
 ["[2 1 0 1 1 0 1 1 0 1]", "[2 1 0 1 2 0 1 1 0 1]", "27 of 30"],
 [None, {"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2, "note": "Position 4: predicted 1, truth 2"}, {"hl": [4], "out": 3, "note": "27 / 30 = 0.9"}], ch="The program", csc=0.6, pre=KNN3)
add("table", ["Let's trace the first five test flowers.",
 "The first is predicted as class two, and it is class two. Correct.",
 "The next three are correct as well.",
 "The fifth is a virginica, class two, but the model called it versicolor, class one. Those two species look alike, so this is an understandable mistake."],
 ch="Step by step", head="Step by step: prediction against truth", cols=["Test flower", "Predicted", "True label", "Correct?"], widths=[3.0, 2.6, 2.8, 2.6],
 rows=[["0", "2", "2", "yes"], ["1", "1", "1", "yes"], ["2", "0", "0", "yes"], ["3", "1", "1", "yes"], ["4", "1", "2", "no"]])
tips(["Result: 27 of 30 correct; 3 mistakes", "Tip: fit on the training data, score on the test data", "Tip: look at the mistakes, not only at the score"],
 ["The result: twenty-seven of thirty correct, and three mistakes.",
  "A tip. Fit on the training data, and score on the test data. Never the other way round.",
  "Another tip. Look at the mistakes themselves, not only at the score. They show you what the model finds hard."])
mistakes(["Scoring on the data the model was trained on", "Mixing up the order of the four results", "Leaving out random_state, then getting a new score every run"],
 ["Three mistakes to avoid.", "First, scoring on the data the model was trained on. The score looks wonderful, and means very little.",
  "Second, mixing up the order of the four results of the split.",
  "Third, leaving out the random state. You get a different split, and a different score, on every run."])
practice("The iris data has 150 rows.\nWith test_size=0.4, what are the shapes of X_train and X_test?",
 "(90, 4) (60, 4)   (40% of 150 is 60; the other 90 are for training)",
 ["Your turn.", "The iris data has one hundred and fifty rows, and four features. With a test size of zero point four, what are the shapes of X train and X test?", "Pause and think.",
  "Ninety comma four, and sixty comma four.", "Forty percent of one hundred and fifty is sixty flowers for the test. The other ninety are for training. The number of features stays four."], a_at=3)

# ---------------- Lesson 3
section(3, "Four Models, One Interface", "different ideas, the same three steps",
 ["Lesson 3. Four models, one interface.", "K nearest neighbours is one idea among many. The good news: in scikit-learn, every model is used in exactly the same way."], "Lesson 3: Four models, one interface")
add("bullets", ["Here are three models for classification, and how each one thinks.",
 "K nearest neighbours looks for the most similar examples, and lets them vote.",
 "A decision tree learns a series of yes or no questions, like a flow chart.",
 "Logistic regression learns one weight for each feature, adds everything up, and applies the sigmoid. It is the neuron you built by hand in Unit 6. This time, the model finds the weights.",
 "Three very different ideas. But for all three: create, fit, predict."],
 ch="Three ways to classify", head="Three ways to classify",
 items=["k-nearest neighbours: similar examples vote", "Decision tree: a series of yes / no questions", "Logistic regression: weights, a sum, a sigmoid", "All three: create, fit, predict"])
code("Three models in one loop", ["Because the interface is the same, we can try several models with one loop.",
 "A list of three models.",
 "For each one, we fit on the training data, and score on the test data. Type, with dunder name, gives the name of the model.",
 "On this split, the first two score zero point nine, and logistic regression scores zero point eight seven. That is a difference of one flower, so here they are equally good. On other data, one model can be far ahead. That is why you try several."],
 ["# iris, split as before", "models = [KNeighborsClassifier(n_neighbors=3),", "          DecisionTreeClassifier(random_state=0),", "          LogisticRegression(max_iter=1000)]", "for m in models:", "    m.fit(X_train, y_train)", "    acc = m.score(X_test, y_test)", "    print(type(m).__name__, round(acc, 2))"],
 ["KNeighborsClassifier 0.9", "DecisionTreeClassifier 0.9", "LogisticRegression 0.87"],
 [None, {"hl": [1, 2, 3], "note": "Three models in a list"}, {"hl": [4, 5, 6, 7], "out": 3, "note": "The same two calls for each"}, {"hl": [7], "out": 3, "note": "Try several: the best one depends on the data"}], ch="Comparing models", csc=0.58, pre=IRIS)
code("A model you can read", ["A decision tree has a special advantage: you can read what it learned.",
 "We limit the tree to a depth of two questions, and fit it.",
 "Export text prints the rules. Is the petal width at most zero point eight centimetres? Then it is class zero, setosa.",
 "If not, a second question, again about the petal width, separates class one from class two. Nobody wrote these rules. The model found them in the data."],
 ["# iris, split as before", "names = load_iris().feature_names", "tree = DecisionTreeClassifier(max_depth=2, random_state=0)", "tree.fit(X_train, y_train)", "print(export_text(tree, feature_names=names))"],
 ["|--- petal width (cm) <= 0.80", "|   |--- class: 0", "|--- petal width (cm) >  0.80", "|   |--- petal width (cm) <= 1.70", "|   |   |--- class: 1", "|   |--- petal width (cm) >  1.70", "|   |   |--- class: 2"],
 [None, {"hl": [2, 3], "note": "max_depth=2: at most two questions"}, {"hl": [4], "out": 2, "note": "Question 1: is the petal narrow?"}, {"hl": [4], "out": 7, "note": "Rules found by the model, not written by us"}], ch="A decision tree", csc=0.56, pre=IRIS)
add("compare", ["So far, every answer was a class. But some questions ask for a number.",
 "Classification predicts a category.",
 "Pass or fail, spam or not spam, the species of a flower.",
 "The score is the accuracy: the fraction of correct answers.",
 "Regression predicts a number.",
 "A price, a temperature, the minutes until a delivery arrives.",
 "The score measures how close the predictions are. One means a perfect fit."],
 ch="Classification and regression", head="Classification and regression",
 left=dict(title="Classification", items=["Predicts a category", "Pass or fail; a species", "Score: accuracy"]),
 right=dict(title="Regression", items=["Predicts a number", "A price; a temperature", "Score: closeness of fit"]))
code("Regression: predicting a number", ["Here is the simplest regression model: linear regression. It fits a straight line through the data.",
 "Five flats. The feature is the size in square metres, and the answer is the price, in thousands.",
 "Create and fit, in one line. The steps are the same as before.",
 "The model learned two numbers. The coefficient, two point five: each extra square metre adds two and a half thousand. And the intercept, twenty-five: where the line starts.",
 "Predict, for a flat of ninety square metres: two hundred and fifty thousand. No flat of that size was in the data. The model read it off its line."],
 ["import numpy as np", "from sklearn.linear_model import LinearRegression", "size = np.array([[50], [70], [80], [100], [120]])", "price = np.array([160, 180, 240, 260, 335])", "model = LinearRegression().fit(size, price)", "print(model.coef_.round(2), round(model.intercept_, 1))", "print(model.predict([[90]]).round(1))"],
 ["[2.5] 25.0", "[250.]"],
 [None, {"hl": [2, 3], "note": "One feature: the size"}, {"hl": [4]}, {"hl": [5], "out": 1, "note": "price = 2.5 * size + 25"}, {"hl": [6], "out": 2}], ch="Linear regression", csc=0.58)
worked(3, "check the model's arithmetic", "The model learned: price = 2.5 * size + 25.\nPredict the price of two flats by hand.", "60 and 110 square metres",
 ["Let's work through an example. The model learned a line: the price is two point five times the size, plus twenty-five.", "We'll predict the price of two new flats by hand, and compare with the model."])
code("The program", ["Here is the program.",
 "We read the two learned numbers from the model. The trailing underscore is the scikit-learn sign for something the model learned during fit.",
 "Two new sizes: sixty, and one hundred and ten.",
 "By hand: the slope times each size, plus the intercept. One hundred and seventy-five, and three hundred.",
 "And the model's own predictions are exactly the same. Predict is doing nothing more than this multiplication and addition."],
 ["# model: the fitted line", "a, b = model.coef_[0], model.intercept_", "new = np.array([[60], [110]])", "print((a * new[:, 0] + b).round(1))", "print(model.predict(new).round(1))"],
 ["[175. 300.]", "[175. 300.]"],
 [None, {"hl": [1], "note": "coef_, intercept_: learned during fit"}, {"hl": [2]}, {"hl": [3], "out": 1, "note": "By hand"}, {"hl": [4], "out": 2, "note": "By the model: the same"}], ch="The program", csc=0.6,
 pre=["import numpy as np", "from sklearn.linear_model import LinearRegression", "size = np.array([[50], [70], [80], [100], [120]])", "price = np.array([160, 180, 240, 260, 335])", "model = LinearRegression().fit(size, price)"])
add("table", ["Let's trace the arithmetic.",
 "For sixty square metres: two point five times sixty is one hundred and fifty. Plus twenty-five is one hundred and seventy-five.",
 "For one hundred and ten: two point five times one hundred and ten is two hundred and seventy-five. Plus twenty-five is three hundred."],
 ch="Step by step", head="Step by step: the trace table", cols=["size", "2.5 * size", "+ 25", "predict"], widths=[2.4, 3.2, 2.6, 2.8],
 rows=[["60", "150.0", "175.0", "175.0"], ["110", "275.0", "300.0", "300.0"]])
tips(["Result: 175 and 300, by hand and by the model", "Tip: a name ending in _ was learned during fit", "Tip: start with a simple model you can understand"],
 ["The result: one hundred and seventy-five, and three hundred, by hand and by the model.",
  "A tip. A name that ends in an underscore, like coef, holds something the model learned during fit.",
  "Another tip. Start with a simple model that you can understand. Use a complicated one only if it is clearly better."])
mistakes(["Using a classifier to predict a number, or the reverse", "Passing a 1-D array of features: X must be a table", "Trusting a line far outside the data it was fitted on"],
 ["Three mistakes to avoid.", "First, using a classifier to predict a number, or a regression model to predict a category.",
  "Second, passing the features as a one-dimensional array. X must be a table, even with a single column.",
  "Third, trusting the line far outside the data. Our flats were between fifty and one hundred and twenty square metres. The model knows nothing about a castle."])
practice("What does this line print?\n(the model learned price = 2.5 * size + 25)",
 "[275.]   (2.5 * 100 + 25)",
 ["Your turn.", "The same model predicts the price of a flat of one hundred square metres. What does this line print?", "Pause and think.",
  "It prints two hundred and seventy-five, inside square brackets.", "Two point five times one hundred is two hundred and fifty, plus twenty-five. The brackets are there because predict always returns an array."], a_at=3,
 qcode=["print(model.predict([[100]]).round(1))"])

# ---------------- Lesson 4
section(4, "Scaling the Features", "a small step with a big effect",
 ["Lesson 4. Scaling the features.", "In Unit 6, you standardised features by hand. Here is why it matters, and how scikit-learn does it for you."], "Lesson 4: Scaling the features")
code("Features on different scales", ["Let's load another real dataset: one hundred and seventy-eight wines, each described by thirteen chemical measurements. The task is to say which of three grape varieties the wine was made from.",
 "We print the smallest and the largest value of two features: the first, and the last.",
 "The first feature, alcohol, runs from about eleven to about fifteen.",
 "The last feature runs from two hundred and seventy-eight to one thousand six hundred and eighty. Its numbers are a hundred times bigger."],
 ["from sklearn.datasets import load_wine", "X, y = load_wine(return_X_y=True)", "print(X.shape)", "print(X.min(axis=0)[[0, 12]])", "print(X.max(axis=0)[[0, 12]])"],
 ["(178, 13)", "[ 11.03 278.  ]", "[  14.83 1680.  ]"],
 [None, {"hl": [0, 1, 2], "out": 1, "note": "178 wines, 13 features"}, {"hl": [3, 4], "out": 3, "note": "Feature 0: from 11 to 15"}, {"hl": [3, 4], "out": 3, "note": "Feature 12: from 278 to 1680"}], ch="Different scales", csc=0.6)
add("bullets", ["Why is that a problem? Think about how k nearest neighbours measures distance.",
 "It adds up the differences in every feature.",
 "A difference of two hundred in the big feature swamps a difference of two in alcohol, even if alcohol matters more.",
 "So the model listens almost only to the features with the biggest numbers.",
 "The fix is the one from Unit 6: standardise. Give every feature a mean of zero, and a spread of one, so they all get an equal voice."],
 ch="Why scale matters", head="Why the scale matters",
 items=["Distance adds up the differences in every feature", "Big numbers swamp small ones", "The model hears only the loudest features", "Standardise: mean 0 and spread 1 for every feature"])
code("Without scaling", ["First, the model without any scaling, as a baseline.",
 "We split the wines: eighty percent for training, twenty for the test.",
 "K nearest neighbours, fitted on the raw features.",
 "The accuracy on the test wines is zero point seven two."],
 ["from sklearn.datasets import load_wine", "from sklearn.model_selection import train_test_split", "from sklearn.neighbors import KNeighborsClassifier", "X, y = load_wine(return_X_y=True)", "X_train, X_test, y_train, y_test = train_test_split(", "    X, y, test_size=0.2, random_state=42)", "model = KNeighborsClassifier().fit(X_train, y_train)", "print(round(model.score(X_test, y_test), 2))"], ["0.72"],
 [None, {"hl": [4, 5]}, {"hl": [6], "note": "Raw features"}, {"hl": [7], "out": 1, "note": "The baseline: 0.72"}], ch="A baseline", csc=0.54)
code("StandardScaler", ["Now with scaling. The standard scaler works like a model: it has a fit step.",
 "Fit calculates the mean and the spread of every feature, from the training data only.",
 "Transform then applies them. We transform the training data, and the test data, with the same numbers.",
 "The same model, fitted on the scaled features.",
 "The accuracy jumps to zero point nine four. Nothing changed but the scale."],
 ["# wine, split as before", "from sklearn.preprocessing import StandardScaler", "scaler = StandardScaler().fit(X_train)", "Z_train = scaler.transform(X_train)", "Z_test = scaler.transform(X_test)", "model = KNeighborsClassifier().fit(Z_train, y_train)", "print(round(model.score(Z_test, y_test), 2))"], ["0.94"],
 [None, {"hl": [1, 2], "note": "fit: learn the means, from the training data"}, {"hl": [3, 4], "note": "transform: apply them to both parts"}, {"hl": [5]}, {"hl": [6], "out": 1, "note": "From 0.72 to 0.94"}], ch="StandardScaler", csc=0.58, pre=WINE)
code("A pipeline: scaler and model together", ["Scaling by hand has a risk: forgetting to transform new data in the same way. A pipeline removes that risk.",
 "Make pipeline joins the scaler and the model into one object.",
 "You use it like any model. Fit scales the training data, and then trains.",
 "And score, or predict, scales the new data automatically, before the model sees it. The result is the same zero point nine four, with less code and no way to forget a step."],
 ["# wine, split as before", "from sklearn.pipeline import make_pipeline", "model = make_pipeline(StandardScaler(),", "                      KNeighborsClassifier())", "model.fit(X_train, y_train)", "print(round(model.score(X_test, y_test), 2))"], ["0.94"],
 [None, {"hl": [1, 2, 3], "note": "Two steps, one object"}, {"hl": [4], "note": "fit: scale, then train"}, {"hl": [5], "out": 1, "note": "score: scale, then predict"}], ch="make_pipeline", csc=0.6, pre=WINE)
worked(4, "what did scaling buy us?", "36 test wines.\nHow many more does the scaled model get right?", "plain against scaled, on the same split",
 ["Let's work through an example. There are thirty-six wines in the test set.", "We'll run the plain model and the scaled model on the same split, and count how many wines each one gets right."])
code("The program", ["Here is the program.",
 "The plain model.",
 "The pipeline, with scaling.",
 "For each of them, we fit, predict, and count the correct answers.",
 "The plain model gets twenty-six right. The scaled model gets thirty-four. Eight more wines, from one extra step."],
 ["# wine, split as before", "plain = KNeighborsClassifier()", "scaled = make_pipeline(StandardScaler(),", "                       KNeighborsClassifier())", "for m in [plain, scaled]:", "    pred = m.fit(X_train, y_train).predict(X_test)", '    print((pred == y_test).sum(), "of", len(y_test))'],
 ["26 of 36", "34 of 36"],
 [None, {"hl": [1]}, {"hl": [2, 3]}, {"hl": [4, 5, 6], "out": 1}, {"hl": [6], "out": 2, "note": "8 more wines correct"}], ch="The program", csc=0.56, pre=WINE)
add("table", ["Here are the two models, side by side.",
 "Without scaling: twenty-six of thirty-six, an accuracy of zero point seven two.",
 "With scaling: thirty-four of thirty-six, an accuracy of zero point nine four. The same algorithm, the same data, the same split."],
 ch="Step by step", head="Step by step: plain against scaled", cols=["Model", "Correct", "Accuracy"], widths=[5.4, 3.0, 2.8],
 rows=[["KNN on raw features", "26 of 36", "0.72"], ["Scaler + KNN (pipeline)", "34 of 36", "0.94"]])
tips(["Result: 8 more wines correct with scaling", "Tip: scale for models that use distances or weights", "Tip: put the scaler and the model in one pipeline"],
 ["The result: eight more wines correct with scaling.",
  "A tip. Scale the features for models that use distances or weights, such as k nearest neighbours, logistic regression, and neural networks. Decision trees do not need it.",
  "Another tip. Put the scaler and the model in one pipeline. Then the same steps always run in the same order."])
mistakes(["Fitting the scaler on all the data, test set included", "Scaling the training data but not the new data", "Comparing models on different splits"],
 ["Three mistakes to avoid.", "First, fitting the scaler on all the data, test set included. Information from the test leaks into the training, and the score is no longer honest.",
  "Second, scaling the training data, but not the new data you predict for.",
  "Third, comparing models on different splits. Keep the same random state, so the comparison is fair."])
practice("Which data should the scaler be fitted on?\n(a) all the data   (b) the training data   (c) the test data",
 "(b) the training data\nThe test data must stay unseen, so it is only transformed.",
 ["Your turn.", "Which data should the scaler be fitted on? All the data, the training data only, or the test data?", "Pause and think.",
  "The training data only.", "The test data plays the part of the future. Nothing about it may be used during training, not even its mean. It is only transformed."], a_at=3)

# ---------------- Lesson 5
section(5, "Judging a Model Honestly", "one number is never the whole story",
 ["Lesson 5. Judging a model honestly.", "A high score feels good. This lesson is about asking whether you can believe it, and what it hides."], "Lesson 5: Judging a model honestly")
code("Overfitting", ["Here is a decision tree with no limit on its depth, trained on the wine data.",
 "We fit it on the training wines.",
 "Its accuracy on the training data is one point zero. Every single training wine is labelled correctly.",
 "On the test data, it is zero point nine four. The model is not as good as its training score suggests. It has memorised the training examples, including their accidents. This is called overfitting, and the gap between the two scores is how you spot it."],
 ["# wine, split as before", "tree = DecisionTreeClassifier(random_state=0)", "tree.fit(X_train, y_train)", "print(tree.score(X_train, y_train))", "print(round(tree.score(X_test, y_test), 2))"], ["1.0", "0.94"],
 [None, {"hl": [1, 2]}, {"hl": [3], "out": 1, "note": "Training data: perfect"}, {"hl": [4], "out": 2, "note": "Test data: lower. The gap is overfitting"}], ch="Overfitting", csc=0.6, pre=WINE)
add("bullets", ["Overfitting is the central problem of machine learning, so let's be clear about it.",
 "An overfitted model has learned its training examples by heart, instead of the general pattern.",
 "The sign is a training score far above the test score.",
 "The cures: a simpler model, such as a tree with a limited depth. Or more training data.",
 "And the rule that protects you: the test score is the only one you report."],
 ch="Overfitting explained", head="Overfitting: memorising instead of learning",
 items=["The model learns the examples by heart", "Sign: training score far above the test score", "Cures: a simpler model, or more data", "Report the test score, never the training score"])
code("The confusion matrix", ["Accuracy tells you how many answers were wrong. The confusion matrix tells you which.",
 "We take the scaled pipeline from Lesson 4, and predict for the test wines.",
 "Each row is a true class, and each column is a predicted class. So the diagonal holds the correct answers: fourteen, twelve, and eight.",
 "Everything off the diagonal is a mistake. Look at the middle row. Of the fourteen wines of class one, one was mistaken for class zero, and one for class two. Classes zero and two were never missed."],
 ["# model: the scaled pipeline from Lesson 4", "from sklearn.metrics import confusion_matrix", "pred = model.predict(X_test)", "print(confusion_matrix(y_test, pred))"], ["[[14  0  0]", " [ 1 12  1]", " [ 0  0  8]]"],
 [None, {"hl": [1, 2, 3]}, {"hl": [3], "out": 3, "note": "Rows: the truth.  Columns: the prediction"}, {"hl": [3], "out": 3, "note": "Middle row: two wines of class 1 were missed"}], ch="Confusion matrix", csc=0.6, pre=WPIPE)
code("How sure is the model?", ["A prediction is a single answer. But most models can also tell you how sure they are.",
 "Predict proba returns one row for each example, with a probability for every class. We ask about three test wines.",
 "For the first wine, the model gives a probability of one to class zero. All five neighbours agreed.",
 "For the second, zero point eight for class one. And for the third, only zero point six for class zero. The neighbours disagreed. In a real application, a doubtful case like that could be sent to a human expert."],
 ["# model: the scaled pipeline from Lesson 4", "some = X_test[[0, 8, 27]]", "print(model.predict(some))", "print(model.predict_proba(some).round(1))"], ["[0 1 0]", "[[1.  0.  0. ]", " [0.2 0.8 0. ]", " [0.6 0.4 0. ]]"],
 [None, {"hl": [1, 2, 3], "out": 1}, {"hl": [3], "out": 2, "note": "All five neighbours agree"}, {"hl": [3], "out": 4, "note": "0.6: the model is not sure"}], ch="predict_proba", csc=0.6, pre=WPIPE)
worked(5, "read a confusion matrix", "From the matrix alone, find the accuracy,\nand how many class-1 wines were found.", "the diagonal, and one row",
 ["Let's work through an example. We'll take the confusion matrix, and get two numbers from it: the overall accuracy, and how many of the class one wines the model found.", "The matrix is a Num pie array, so the tools from Unit 6 do the work."])
code("The program", ["Here is the program.",
 "We store the matrix in c m.",
 "Trace adds up the diagonal: the correct answers. Sum adds up everything. Thirty-four of thirty-six.",
 "Their ratio is the accuracy: zero point nine four, the same number that score gave us.",
 "And for class one, we take the diagonal value of row one, and the total of row one: twelve of fourteen were found."],
 ["# model: the scaled pipeline from Lesson 4", "cm = confusion_matrix(y_test, model.predict(X_test))", 'print(cm.trace(), "of", cm.sum())', "print(round(cm.trace() / cm.sum(), 2))", 'print(cm[1, 1], "of", cm[1].sum())'],
 ["34 of 36", "0.94", "12 of 14"],
 [None, {"hl": [1]}, {"hl": [2], "out": 1, "note": "trace: the sum of the diagonal"}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3, "note": "Row 1: the wines that truly are class 1"}], ch="The program", csc=0.58, pre=WPIPE)
add("table", ["Let's read the matrix row by row.",
 "Class zero: fourteen wines, and all fourteen found.",
 "Class one: fourteen wines, and twelve found. Two were missed.",
 "Class two: eight wines, and all eight found.",
 "In total, thirty-four of thirty-six. The model's only weakness is class one."],
 ch="Step by step", head="Step by step: row by row", cols=["True class", "Wines", "Found", "Missed"], widths=[3.0, 2.6, 2.6, 2.6],
 rows=[["0", "14", "14", "0"], ["1", "14", "12", "2"], ["2", "8", "8", "0"], ["All", "36", "34", "2"]])
tips(["Result: accuracy 0.94; 12 of 14 for class 1", "Tip: compare the training score with the test score", "Tip: ask which mistakes matter most for your problem"],
 ["The result: an accuracy of zero point nine four, and twelve of fourteen for class one.",
  "A tip. Always compare the training score with the test score. A large gap means overfitting.",
  "Another tip. Ask which mistakes matter most for your problem. Missing an illness is much worse than a false alarm, and accuracy treats them as equal."])
mistakes(["Reporting the training score", "Trusting accuracy alone when one class is rare", "Tuning the model again and again on the same test set"],
 ["Three mistakes to avoid.", "First, reporting the training score.",
  "Second, trusting accuracy alone when one class is rare.",
  "Third, tuning the model again and again on the same test set. Little by little, you fit the model to the test, and the score stops being honest."])
practice("The test set has 14, 14 and 8 wines of classes 0, 1 and 2.\nA lazy model always answers 0. What is its accuracy?",
 "0.39   (14 of 36 correct)\nAny real model must beat this baseline.",
 ["Your turn.", "The test set has fourteen wines of class zero, fourteen of class one, and eight of class two. A lazy model always answers zero. What is its accuracy?", "Pause and think.",
  "Zero point three nine.", "It is right for the fourteen wines of class zero, and wrong for all the others. Fourteen of thirty-six. This is called a baseline. A model is only worth something if it clearly beats it."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 8, and the whole course, together with one complete program.", "It uses pandas for the data, and scikit-learn for the split, the scaling, the model, and the honest test."],
 ch="Putting Unit 8 together: a model for medical data", tag="Putting Unit 8 together", color="#ffd166", title="A Model for Medical Data", sub="real measurements, an honest test")
add("flow", ["Here is the problem. Doctors took a sample from a breast tumour, and measured thirty properties of its cells. For five hundred and sixty-nine patients, we also know the diagnosis: malignant, or benign.",
 "Can a model learn to tell the two apart? This is a real dataset from a hospital, and it comes with scikit-learn.",
 "The plan has four steps. Load the data, and separate the features from the labels.",
 "Split it into a training set and a test set.",
 "Build a pipeline with a scaler and a model, and fit it.",
 "And test it honestly, looking at the kinds of mistakes."],
 ch="The problem", head="The problem: malignant or benign?", steps=["1. Load:\nX and y", "2. Split:\ntrain and test", "3. Pipeline:\nscale, then fit", "4. Test, and read\nthe mistakes"], note="569 patients  →  a model  →  an honest score", at=[2, 3, 4, 5, 5])
code("Step 1: load, X and y", ["Step one. Load the data.",
 "With as frame equals true, scikit-learn gives us a pandas data frame: five hundred and sixty-nine rows.",
 "The features are every column except the target. That is the drop method from Unit 7.",
 "And y is the target column: zero for malignant, one for benign."],
 ["df = load_breast_cancer(as_frame=True).frame", 'X = df.drop(columns=["target"])', 'y = df["target"]'], [],
 [None, {"hl": [0], "note": "A DataFrame: 569 rows, 31 columns"}, {"hl": [1], "note": "X: the 30 measurements"}, {"hl": [2], "note": "y: 0 = malignant, 1 = benign"}], ch="Step 1: load", run=False, csc=0.62)
code("Step 2: split", ["Step two. Split.",
 "Twenty percent of the patients are set aside for the test. The model will not see them until the very end."],
 ["X_train, X_test, y_train, y_test = train_test_split(", "    X, y, test_size=0.2, random_state=42)"], [],
 [None, {"hl": [0, 1], "note": "455 patients to learn from, 114 to test on"}], ch="Step 2: split", run=False, csc=0.6)
code("Step 3: the pipeline", ["Step three. The pipeline.",
 "A standard scaler, followed by logistic regression: the neuron from Unit 6, with thirty weights, one for each measurement.",
 "Fit scales the training data, and finds the weights."],
 ["model = make_pipeline(StandardScaler(),", "                      LogisticRegression())", "model.fit(X_train, y_train)"], [],
 [None, {"hl": [0, 1], "note": "Scale, then one neuron with 30 weights"}, {"hl": [2], "note": "fit: the model finds the weights"}], ch="Step 3: pipeline", run=False, csc=0.62)
code("Step 4: the honest test", ["Step four. The test.",
 "We print the training score and the test score, side by side, to check for overfitting.",
 "And the confusion matrix, to see what kind of mistakes the model makes."],
 ["print(round(model.score(X_train, y_train), 2),", "      round(model.score(X_test, y_test), 2))", "print(confusion_matrix(y_test, model.predict(X_test)))"], [],
 [None, {"hl": [0, 1], "note": "Training score, then test score"}, {"hl": [2], "note": "Which mistakes?"}], ch="Step 4: test", run=False, csc=0.6)
code("The complete program, running", ["Here is the complete program, and a real run.",
 "The scores: zero point nine nine on the training data, and zero point nine seven on the test data. The two are close, so the model is not overfitting. It is right for ninety-seven of every hundred patients it has never seen.",
 "Now the confusion matrix. The first row is the forty-three patients whose tumour was malignant. The model found forty-one, and missed two.",
 "The second row is the seventy-one benign cases. Seventy were recognised, and one was a false alarm.",
 "Three mistakes in one hundred and fourteen. But they are not equal. The two missed tumours are the dangerous ones, and that is exactly why you read the matrix, and not only the score. A model like this can support a doctor. It cannot replace one."],
 ["from sklearn.datasets import load_breast_cancer", "from sklearn.model_selection import train_test_split", "from sklearn.preprocessing import StandardScaler", "from sklearn.pipeline import make_pipeline", "from sklearn.linear_model import LogisticRegression", "from sklearn.metrics import confusion_matrix",
  "df = load_breast_cancer(as_frame=True).frame", 'X = df.drop(columns=["target"])', 'y = df["target"]', "X_train, X_test, y_train, y_test = train_test_split(", "    X, y, test_size=0.2, random_state=42)",
  "model = make_pipeline(StandardScaler(),", "                      LogisticRegression())", "model.fit(X_train, y_train)", "print(round(model.score(X_train, y_train), 2),", "      round(model.score(X_test, y_test), 2))", "print(confusion_matrix(y_test, model.predict(X_test)))"],
 ["0.99 0.97", "[[41  2]", " [ 1 70]]"],
 [None, {"hl": [14, 15], "out": 1}, {"hl": [16], "out": 3}, {"hl": [16], "out": 3}, {"hl": []}], ch="The complete program", csc=0.6, stack=True, y=-0.6, maxh=5.5)
add("bullets", ["Compare this with the A I systems in the news.",
 "They follow the same recipe. Examples go in, a model is fitted, and it is tested on data it has never seen.",
 "A neural network is many of our neurons, in layers. Its fit step is called training, and it can take weeks on thousands of machines.",
 "A language model predicts too. Its classes are the possible next tokens, and predict proba gives a probability for each one.",
 "And the honest test matters more than ever. Every serious A I result is a score on held-out data."],
 ch="The same recipe in modern AI", head="The same recipe in modern AI",
 items=["Examples in, fit, test on unseen data", "A neural network: many neurons, a long fit", "A language model predicts the next token", "Every serious result is a score on held-out data"])
add("table", ["Here are the key terms from this unit.",
 "Features are the inputs, and labels are the right answers.",
 "Fit is the step where the model learns from examples.",
 "The test set is data held back to measure the model fairly.",
 "Accuracy is the fraction of correct predictions.",
 "Overfitting is memorising the training data.",
 "And a pipeline joins the preparation and the model into one object."],
 ch="Key terms from Unit 8", head="Key terms from Unit 8", cols=["Term", "Meaning"], widths=[3.4, 8.8],
 rows=[["Features, labels", "X: the inputs.  y: the right answers"], ["fit", "The model learns from examples"], ["Test set", "Data held back for a fair measurement"], ["Accuracy", "The fraction of correct predictions"], ["Overfitting", "Memorising: training score far above test score"], ["Pipeline", "Preparation and model in one object"]])
add("bullets", ["Here is Unit 8 in four lines.",
 "Every model follows three steps: create, fit, predict.",
 "Split the data, fit on the training part, and score on the test part.",
 "Scale the features, and keep the scaler and the model in a pipeline.",
 "And judge honestly: test score, training score, and the confusion matrix."],
 ch="Unit 8 in four lines", head="Unit 8 in four lines",
 items=["Create, fit, predict", "Fit on the training data; score on the test data", "Scale the features, inside a pipeline", "Test score, training score, confusion matrix"])
practice("The test set has 43 malignant and 71 benign cases.\nA model that always answers \"benign\": what is its accuracy,\nand how many tumours does it find?",
 "0.62, and none.\n71 of 114 answers are right, but all 43 tumours are missed.\nAccuracy alone can hide a useless model.",
 ["One last question for you.", "The test set has forty-three malignant cases, and seventy-one benign. Take a model that always answers benign. What is its accuracy, and how many tumours does it find?",
  "Pause and think.", "Its accuracy is zero point six two, and it finds none.", "Seventy-one of one hundred and fourteen answers are right, which sounds acceptable. But every one of the forty-three tumours is missed. That is why our model's zero point nine seven, with forty-one of forty-three found, is a real result, and why accuracy alone is never enough."], a_at=3)
add("outro", ["That's Unit 8, and the end of Python Programming for A I. You started with print, and you finish with a tested machine learning model. Well done.",
 "If this course helped, subscribe to Sigma AI Academy.",
 "Next comes a new course: Math for A I, the ideas behind the models."], next="Next course: Math for AI")

if __name__ == "__main__":
    import warnings; warnings.simplefilter("ignore")
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
