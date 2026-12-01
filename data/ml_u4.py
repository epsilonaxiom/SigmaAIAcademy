from ml_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="ml_u4", course=COURSE, unit_no=4, unit="Evaluating Models", units=UNITS,
 title="Machine Learning Foundations, Unit 4: Evaluating Models (Confusion Matrix, Precision, Recall, ROC)",
 summary="Accuracy is the first score everyone learns, and the first one that misleads. Learn how to evaluate a classifier properly: how the confusion matrix splits predictions into true and false positives and negatives, what precision and recall measure and when each one matters, how the F1 score combines them and how moving the threshold trades one for the other, how the ROC curve and the AUC judge a model across every threshold at once, and how cross-validation gives a score you can trust instead of one lucky split. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete scikit-learn program that finds one digit among handwritten images, where a useless model scores 90 percent accuracy and the right scores reveal the truth. Every program shown has been run, and its real output is on screen.",
 prev="Machine Learning Foundations, Unit 3: Classification and Logistic Regression", next="Machine Learning Foundations, Unit 5: Overfitting and Regularization",
 tags="model evaluation, confusion matrix, precision and recall, F1 score, ROC curve, AUC, cross validation, k-fold cross validation, accuracy, imbalanced data, true positive, false positive, machine learning foundations, scikit-learn metrics, machine learning for beginners, Sigma AI Academy",
 hashtags="#MachineLearning #ModelEvaluation #AI",
 thumb=("ML FOUNDATIONS  ·  UNIT 4", "EVALUATING", "MODELS", "precision, recall, ROC, CV"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
LOGI = ["from sklearn.linear_model import (", "    LogisticRegression)"]
Y10 = ["import numpy as np", "y = np.array([1, 1, 1, 1, 0, 0, 0, 0, 0, 0])"]
S10 = ["s = np.array([0.95, 0.85, 0.6, 0.4, 0.7,", "              0.3, 0.25, 0.2, 0.1, 0.05])"]
PRF = ["from sklearn.metrics import (", "    precision_score, recall_score, f1_score)"]
CAP1 = ["import numpy as np", "from sklearn.datasets import load_digits", "from sklearn.model_selection import (", "    train_test_split, cross_val_score)", "digits = load_digits()", "X = digits.data", "y = (digits.target == 9).astype(int)", "X_tr, X_te, y_tr, y_te = train_test_split(", "    X, y, test_size=0.25, random_state=0,", "    stratify=y)", "print(X.shape, y.sum(), y.mean().round(2))", "print(len(X_tr), len(X_te), y_te.sum())"]
CAP2 = ["from sklearn.dummy import DummyClassifier", "from sklearn.pipeline import make_pipeline", "from sklearn.preprocessing import (", "    StandardScaler)"] + LOGI + ["from sklearn.metrics import confusion_matrix", "base = DummyClassifier().fit(X_tr, y_tr)", "model = make_pipeline(StandardScaler(),", "    LogisticRegression(max_iter=1000))", "model.fit(X_tr, y_tr)", "pred = model.predict(X_te)", "print(round(base.score(X_te, y_te), 3))", "print(round(model.score(X_te, y_te), 3))", "print(confusion_matrix(y_te, pred))"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Machine Learning Foundations, Unit 4: evaluating models.",
 "At the end of Unit 3, one model made two very different kinds of mistake, and accuracy could not tell them apart. In this unit, you'll learn the scores that can. Choosing the right score is one of the most important skills in machine learning, because a model is only ever as good as the way you measure it.",
 "First, the confusion matrix.",
 "Then two scores built from it: precision and recall.",
 "You'll combine them, and trade one for the other.",
 "You'll judge a model across every threshold at once.",
 "And you'll get a score you can trust, with cross validation.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 4: Evaluating Models",
 topics=["1  The confusion matrix", "2  Precision and recall", "3  F1 and the trade-off", "4  The ROC curve and AUC", "5  Cross-validation"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "The Confusion Matrix", "four kinds of prediction",
 ["Lesson 1. The confusion matrix.", "Let's start with the problem. Accuracy can look excellent while the model is useless."], "Lesson 1: The confusion matrix")
add("bullets", ["Imagine a test for a rare disease. Out of a thousand people, ten are ill.",
 "Now take a lazy model that says healthy for everyone.",
 "It is right nine hundred and ninety times out of a thousand. Its accuracy is ninety-nine percent.",
 "And it finds none of the ten people who are ill. It is useless.",
 "When one class is rare, we say the data is imbalanced, and accuracy mostly measures how common the big class is. We need to look at the mistakes one kind at a time."],
 ch="When accuracy misleads", head="When accuracy misleads",
 items=["1,000 people, 10 are ill", "Lazy model: 'healthy' for everyone", "Accuracy: 99%", "Ill people found: 0 of 10"])
add("table", ["Every prediction of a yes or no classifier falls into one of four boxes. The class we are looking for is called positive.",
 "A true positive: the model said yes, and it was right. An ill person, correctly flagged.",
 "A false positive: the model said yes, and it was wrong. A false alarm.",
 "A false negative: the model said no, and it was wrong. A miss. An ill person sent home.",
 "A true negative: the model said no, and it was right.",
 "The word true or false says whether the model was right. The word positive or negative says what the model predicted."],
 ch="Four kinds of prediction", head="Four kinds of prediction", cols=["Name", "Model said", "Reality", "In plain words"], widths=[3.6, 2.6, 2.4, 3.6],
 rows=[["True positive (TP)", "Yes", "Yes", "A hit"], ["False positive (FP)", "Yes", "No", "A false alarm"], ["False negative (FN)", "No", "Yes", "A miss"], ["True negative (TN)", "No", "No", "Correctly ignored"]])
add("table", ["The confusion matrix puts the four counts in a grid.",
 "Each row is a real class. Each column is a predicted class.",
 "The correct predictions sit on the diagonal: the true negatives, and the true positives.",
 "The mistakes sit off the diagonal: the false positives in the top row, and the false negatives in the bottom row. This is the layout that scikit learn uses, with class zero first. One look tells you not only how many mistakes there are, but which kind."],
 ch="The grid", head="The confusion matrix", cols=["", "Predicted: no", "Predicted: yes"], widths=[4.0, 4.0, 4.0],
 rows=[["Really no", "True negatives", "False positives"], ["Really yes", "False negatives", "True positives"]])
worked(1, "ten emails", "Ten emails. 1 means spam.\nReal labels:    1 1 1 1 0 0 0 0 0 0\nPredictions:    1 1 1 0 1 0 0 0 0 0\nBuild the confusion matrix.", "compare each pair, and count",
 ["Let's work through an example. There are ten emails. One means spam. The first four are really spam, and the last six are not.",
  "The model's predictions are on the second line. We'll build the confusion matrix."])
add("table", ["Step by step. Compare the two lines, one email at a time.",
 "The first three emails are spam, and the model said spam. Three true positives.",
 "The fourth email is spam, but the model said not spam. One false negative: a spam email that got through.",
 "The fifth email is not spam, but the model said spam. One false positive: a real email, lost in the spam folder.",
 "The last five are not spam, and the model agreed. Five true negatives.",
 "Eight of the ten are correct, so the accuracy is eighty percent."],
 ch="Step by step", head="Step by step: count the four boxes", cols=["Emails", "Real", "Predicted", "Box", "Count"], widths=[2.4, 2.0, 2.6, 3.4, 1.8],
 rows=[["1 to 3", "Spam", "Spam", "True positive", "3"], ["4", "Spam", "Not spam", "False negative", "1"], ["5", "Not spam", "Spam", "False positive", "1"], ["6 to 10", "Not spam", "Not spam", "True negative", "5"]])
code("The program", ["Here is the program.",
 "y holds the real labels, and p holds the predictions.",
 "Confusion matrix takes the real labels first, then the predictions.",
 "The top row is the emails that are not spam: five correct, and one false positive. The bottom row is the spam: one false negative, and three true positives.",
 "Ravel flattens the grid into four numbers, in this order: true negatives, false positives, false negatives, true positives.",
 "Three, one, one, and five. And the accuracy is zero point eight."],
 Y10 + ["p = np.array([1, 1, 1, 0, 1, 0, 0, 0, 0, 0])", "from sklearn.metrics import confusion_matrix", "cm = confusion_matrix(y, p)", "print(cm)", "tn, fp, fn, tp = cm.ravel()", "print(tp, fp, fn, tn)", "print((tp + tn) / len(y))"], ["[[5 1]", " [1 3]]", "3 1 1 5", "0.8"],
 [None, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5], "out": 2, "note": "Rows: real.   Columns: predicted"}, {"hl": [6]}, {"hl": [7, 8], "out": 4}], ch="The program")
tips(["Result: TP 3,  FP 1,  FN 1,  TN 5", "Tip: rows are reality, columns are predictions", "Tip: the four counts must add up to the total"],
 ["The result: three true positives, one false positive, one false negative, and five true negatives.",
  "A tip. In scikit learn, the rows are reality, and the columns are predictions.",
  "Another tip. Check that the four counts add up to the total number of examples."])
mistakes(["Swapping the arguments: real labels go first", "Mixing up false positives and false negatives", "Trusting accuracy on imbalanced data"],
 ["Three mistakes to avoid.", "First, swapping the arguments. The real labels go first.",
  "Second, mixing up false positives and false negatives. Positive and negative describe the prediction.",
  "Third, trusting accuracy on imbalanced data."])
practice("A fire alarm rings, but there is no fire.\nWhich of the four boxes is this?\n(positive = 'fire')",
 "A false positive:\nit said 'fire', and it was wrong.",
 ["Your turn.", "A fire alarm rings, but there is no fire. Which of the four boxes is this? Positive means fire.", "Pause and think.",
  "A false positive.", "The alarm predicted positive: fire. And it was wrong, so it is false. A false positive is a false alarm. The opposite mistake, a fire with no alarm, would be a false negative."], a_at=3)

# ---------------- Lesson 2
section(2, "Precision and Recall", "two questions about the positives",
 ["Lesson 2. Precision and recall.", "From the four counts, we build two scores. Each one answers a different question."], "Lesson 2: Precision and recall")
add("table", ["Here are the two questions.",
 "Precision asks: when the model says yes, how often is it right? It is the true positives, divided by everything the model flagged.",
 "Recall asks: of all the real positives, how many did the model find? It is the true positives, divided by everything that was really positive.",
 "Precision is hurt by false alarms. Recall is hurt by misses.",
 "Both run from zero to one, and higher is better."],
 ch="Two questions", head="Two questions", cols=["Score", "Question", "Formula"], widths=[2.4, 6.2, 3.6],
 rows=[["Precision", "When it says yes, is it right?", "TP / (TP + FP)"], ["Recall", "Does it find the positives?", "TP / (TP + FN)"]])
add("compare", ["Which one matters more depends on which mistake costs more.",
 "Precision matters when a false alarm is expensive. A spam filter that throws away a real email. A recommendation that annoys the user. A court that convicts an innocent person.",
 "Recall matters when a miss is expensive. A medical test that misses a disease. A fraud detector that lets a theft through. A smoke alarm that stays silent.",
 "Most real problems care about both, and the lazy model from lesson 1 shows why. It never says yes, so it has no false alarms. But its recall is zero."],
 ch="Which one matters?", head="Which one matters?", left=dict(title="Precision first", items=["False alarms are costly", "Spam filter", "Recommendations"]), right=dict(title="Recall first", items=["Misses are costly", "Medical screening", "Fraud, smoke alarms"]))
worked(2, "a screening test", "1,000 people are tested.  50 are ill.\nThe model flags 100 people.\n40 of the flagged people are really ill.\nFind the accuracy, precision and recall.", "the four counts first",
 ["Let's work through an example. A thousand people are tested, and fifty of them are ill. The model flags a hundred people, and forty of those are really ill.",
  "We'll find the accuracy, the precision, and the recall."])
add("table", ["Step by step. First, the four counts.",
 "Forty flagged people are really ill. Those are the true positives.",
 "The other sixty flagged people are healthy. False positives.",
 "Fifty people are ill, and the model found forty. So it missed ten. False negatives.",
 "Everyone else, eight hundred and ninety people, is healthy and was not flagged. True negatives.",
 "Now the scores. The accuracy is forty plus eight hundred and ninety, over a thousand: ninety-three percent. The precision is forty over a hundred: zero point four. The recall is forty over fifty: zero point eight."],
 ch="Step by step", head="Step by step: counts, then scores", cols=["Quantity", "Calculation", "Value"], widths=[3.0, 6.2, 3.0],
 rows=[["TP, FP", "Flagged: 40 ill, 60 healthy", "40, 60"], ["FN, TN", "50 - 40 missed;  the rest", "10, 890"], ["Accuracy", "(40 + 890) / 1000", "0.93"], ["Precision", "40 / (40 + 60)", "0.4"], ["Recall", "40 / (40 + 10)", "0.8"]])
code("The program", ["Here is the program.",
 "The four counts.",
 "The accuracy: the correct predictions, over the total. Zero point nine three.",
 "The precision: true positives, over everything flagged. Zero point four. Six out of ten alarms are false.",
 "The recall: true positives, over everyone who is ill. Zero point eight. The test finds four out of five.",
 "For a first screening test, that is a reasonable trade. Ninety-three percent accuracy told us none of this."],
 ["tp, fp, fn, tn = 40, 60, 10, 890", "print((tp + tn) / 1000)", "print(tp / (tp + fp))", "print(tp / (tp + fn))"], ["0.93", "0.4", "0.8"],
 [None, {"hl": [0]}, {"hl": [1], "out": 1, "note": "Accuracy"}, {"hl": [2], "out": 2, "note": "Precision"}, {"hl": [3], "out": 3, "note": "Recall"}, {"hl": [2, 3], "out": 3}], ch="The program")
code("In scikit-learn", ["Scikit learn computes both scores directly from the labels. Here are the ten emails from lesson 1.",
 "Import precision score, and recall score.",
 "Each takes the real labels first, then the predictions.",
 "Both are zero point seven five. Three of the four emails flagged as spam were really spam. And three of the four real spam emails were found."],
 Y10 + ["p = np.array([1, 1, 1, 0, 1, 0, 0, 0, 0, 0])"] + PRF + ["print(precision_score(y, p))", "print(recall_score(y, p))"], ["0.75", "0.75"],
 [None, {"hl": [3, 4]}, {"hl": [5, 6]}, {"hl": [5, 6], "out": 2, "note": "Precision 3/4.   Recall 3/4"}], ch="In scikit-learn")
tips(["Result: accuracy 0.93,  precision 0.4,  recall 0.8", "Tip: precision looks at the 'yes' column", "Tip: recall looks at the 'really yes' row"],
 ["The result: an accuracy of zero point nine three, a precision of zero point four, and a recall of zero point eight.",
  "A tip. Precision looks down the yes column of the matrix: everything the model flagged.",
  "Another tip. Recall looks along the really yes row: everything it should have found."])
mistakes(["Swapping the two: precision divides by flagged", "Reporting only one of them", "Forgetting which class is 'positive'"],
 ["Three mistakes to avoid.", "First, swapping the two. Precision divides by what was flagged. Recall divides by what was real.",
  "Second, reporting only one of them. Either score is easy to push to one, by ruining the other.",
  "Third, forgetting which class is positive. The scores change completely if you swap the classes."])
practice("A model flags every single email as spam.\nWhat is its recall?\nWhat happens to its precision?",
 "Recall = 1: no spam is missed.\nPrecision is low: only the real share of spam.",
 ["Your turn.", "A model flags every single email as spam. What is its recall? And what happens to its precision?", "Pause and think.",
  "The recall is one, and the precision is low.", "Nothing is missed, so the recall is perfect. But most of the flagged emails are not spam, so the precision falls to the share of spam in the inbox. That is why you always need both numbers."], a_at=3)

# ---------------- Lesson 3
section(3, "F1 and the Trade-Off", "one number, and a dial",
 ["Lesson 3. F one, and the trade-off.", "Two scores are harder to compare than one. And both of them depend on the threshold."], "Lesson 3: F1 and the trade-off")
add("big", ["The F one score combines precision and recall into one number.",
 "It is two times precision times recall, divided by precision plus recall. This is called the harmonic mean.",
 "Unlike an ordinary average, it stays low if either of the two is low. A precision of one with a recall of zero gives an F one of zero, not one half. To get a high F one, the model must do well on both."],
 ch="The F1 score", head="The F1 score", text="F1  =  2 × P × R  /  (P + R)", sub="P: precision.   R: recall.   High only when both are high", sc=0.9)
add("bullets", ["In Unit 3, you saw that the threshold is a dial. Here is what the dial does to these scores.",
 "Lower the threshold, and the model says yes more often. It finds more of the real positives, so the recall goes up.",
 "But it also raises more false alarms, so the precision usually goes down.",
 "Raise the threshold, and the opposite happens: the model only says yes when it is sure. Precision goes up, and recall goes down.",
 "You cannot push both to the top with the dial alone. Only a better model does that."],
 ch="The dial", head="The threshold is a dial",
 items=["Lower threshold: more 'yes'", "Recall goes up, precision goes down", "Higher threshold: fewer 'yes'", "Precision goes up, recall goes down"])
worked(3, "three thresholds", "The same ten emails, now with\nthe model's spam probabilities.\nCompare thresholds of 0.3, 0.5 and 0.8:\nprecision, recall and F1.", "count TP, FP and FN at each threshold",
 ["Let's work through an example. We have the same ten emails, and this time the model's probability of spam for each one.",
  "We'll compare three thresholds: zero point three, zero point five, and zero point eight."])
add("table", ["Here are the probabilities. The four spam emails got zero point nine five, zero point eight five, zero point six, and zero point four.",
 "The six real emails got zero point seven, zero point three, zero point two five, zero point two, zero point one, and zero point zero five.",
 "Notice the overlap. One real email has zero point seven, higher than two of the spam emails. No threshold can separate them perfectly."],
 ch="The probabilities", head="The model's probabilities", cols=["Really", "Probability of spam"], widths=[3.4, 8.8],
 rows=[["Spam (4)", "0.95    0.85    0.60    0.40"], ["Not spam (6)", "0.70    0.30    0.25    0.20    0.10    0.05"]])
add("table", ["Step by step.",
 "With a threshold of zero point three, all four spam emails are flagged, and so are two real ones. Precision: four out of six, zero point six seven. Recall: one. F one: zero point eight.",
 "With zero point five, three spam emails are flagged, and one real one. Precision and recall are both zero point seven five, and so is the F one.",
 "With zero point eight, only the two most obvious spam emails are flagged. Precision is one, with no false alarms. But the recall falls to one half, and the F one to zero point six seven.",
 "By the F one score, the lowest threshold wins here. But if losing a real email is a disaster, you might still choose the highest."],
 ch="Step by step", head="Step by step: three thresholds", cols=["Threshold", "TP", "FP", "FN", "Precision", "Recall", "F1"], widths=[2.4, 1.2, 1.2, 1.2, 2.2, 1.8, 1.6],
 rows=[["0.3", "4", "2", "0", "0.67", "1.0", "0.80"], ["0.5", "3", "1", "1", "0.75", "0.75", "0.75"], ["0.8", "2", "0", "2", "1.0", "0.5", "0.67"]])
code("The program", ["Here is the program.",
 "s holds the ten probabilities.",
 "For each threshold, the predictions are one where the probability reaches it.",
 "Then print the precision, the recall, and the F one.",
 "At zero point three: zero point six seven, one, and zero point eight.",
 "At zero point five: three times zero point seven five. At zero point eight: one, zero point five, and zero point six seven. The same as by hand."],
 Y10 + S10 + PRF + ["for t in (0.3, 0.5, 0.8):", "    p = (s >= t).astype(int)", "    print(t, round(precision_score(y, p), 2),", "          round(recall_score(y, p), 2),", "          round(f1_score(y, p), 2))"],
 ["0.3 0.67 1.0 0.8", "0.5 0.75 0.75 0.75", "0.8 1.0 0.5 0.67"],
 [None, {"hl": [2, 3]}, {"hl": [6, 7]}, {"hl": [8, 9, 10]}, {"hl": [8, 9, 10], "out": 1}, {"hl": [8, 9, 10], "out": 3}], ch="The program", **SIDE)
tips(["Result: F1 is 0.80, 0.75 and 0.67", "Tip: choose the threshold on validation data", "Tip: F1 treats both mistakes as equally bad"],
 ["The result: the F one is zero point eight, zero point seven five, and zero point six seven.",
  "A tip. Choose the threshold on validation data, never on the test set. It is a setting, like any other.",
  "Another tip. F one treats both mistakes as equally bad. If they are not, look at precision and recall separately."])
mistakes(["Averaging precision and recall instead of F1", "Tuning the threshold on the test set", "Expecting the dial to improve both scores"],
 ["Three mistakes to avoid.", "First, taking the ordinary average of precision and recall. It hides a score of zero.",
  "Second, tuning the threshold on the test set.",
  "Third, expecting the dial to improve both scores at once. It moves along a trade-off. It does not remove it."])
practice("A model has precision 0.5 and recall 1.0.\nWhat is its F1 score?",
 "F1 = 2 × 0.5 × 1.0 / (0.5 + 1.0)\n= 1 / 1.5 ≈ 0.67",
 ["Your turn.", "A model has a precision of zero point five, and a recall of one. What is its F one score?", "Pause and think.",
  "About zero point six seven.", "Two times zero point five times one is one. Divided by one point five, that is zero point six seven. The ordinary average would be zero point seven five. The F one is lower, because it is pulled toward the weaker score."], a_at=3)

# ---------------- Lesson 4
section(4, "The ROC Curve and AUC", "every threshold at once",
 ["Lesson 4. The R O C curve, and the A U C.", "Precision, recall and F one all depend on the threshold you picked. Is there a score for the model itself?"], "Lesson 4: The ROC curve and AUC")
add("table", ["The R O C curve uses two rates.",
 "The true positive rate is the share of real positives that the model flags. That is simply the recall.",
 "The false positive rate is the share of real negatives that the model flags by mistake: false positives, divided by all the real negatives.",
 "A perfect model has a true positive rate of one, with a false positive rate of zero. And every threshold gives one pair of rates."],
 ch="Two rates", head="Two rates", cols=["Rate", "Meaning", "Formula"], widths=[3.8, 5.0, 3.4],
 rows=[["True positive rate", "Real positives found", "TP / (TP + FN)"], ["False positive rate", "Real negatives flagged", "FP / (FP + TN)"]])
plot("The ROC curve", ["The R O C curve plots those pairs, for every possible threshold. Here it is for the ten emails.",
 "With a very high threshold, nothing is flagged. Both rates are zero, at the bottom left.",
 "At a threshold of zero point eight, two of the four spam emails are caught, with no false alarms. That is the point at zero, one half.",
 "At zero point three, all four are caught, with two false alarms out of six. Lower the threshold further, and you only add false alarms, until everything is flagged at the top right.",
 "The dashed diagonal is a model that guesses at random. A good curve bends away from it, toward the top left corner."],
 xr=[0, 1, 0.25], yr=[0, 1, 0.25], xl=4.8, yl=4.4, xlabel="false positive rate", ylabel="true positive rate",
 curves=[dict(f="np.interp(x,[0,0.004,0.163,0.170,1],[0,0.5,0.5,1,1])", col=1)],
 points=[dict(p=[0, 0], col=2), dict(p=[0, 0.5], label="t = 0.8", dir="DR", col=2), dict(p=[0.333, 1], label="t = 0.3", dir="D", col=2)],
 segs=[dict(a=[0, 0], b=[1, 1], col=4)],
 steps=[{"curves": [0]}, {"points": [0]}, {"points": [1]}, {"points": [2]}, {"segs": [0], "note": "Dashed: random guessing"}])
add("bullets", ["The A U C is the area under the R O C curve. It sums up the whole curve in one number.",
 "One means a perfect model: some threshold separates the classes completely.",
 "One half means random guessing: the diagonal.",
 "And it has a simple meaning. Pick one real positive and one real negative at random. The A U C is the probability that the model gives the positive the higher score.",
 "So the A U C measures how well the model ranks the examples, whatever threshold you choose later."],
 ch="The AUC", head="AUC: the area under the curve",
 items=["1.0: perfect separation", "0.5: random guessing", "Chance that a positive outranks a negative", "It does not depend on the threshold"])
worked(4, "AUC by counting pairs", "The same ten emails and probabilities.\nSpam:      0.95   0.85   0.60   0.40\nNot spam:  0.70  0.30  0.25  0.20  0.10  0.05\nFind the AUC by counting pairs.", "in how many pairs does the spam score higher?",
 ["Let's work through an example. We have the same ten emails and probabilities.",
  "We'll find the A U C by counting pairs: one spam email, and one real email."])
add("table", ["Step by step. There are four spam emails and six real ones, so there are twenty-four pairs.",
 "The spam email with zero point nine five scores higher than all six real emails. Six wins.",
 "So does the one with zero point eight five. Six more.",
 "The spam email with zero point six beats five of the real emails, but loses to the one with zero point seven. Five wins.",
 "And the one with zero point four also loses to zero point seven, and beats the other five.",
 "That is twenty-two wins out of twenty-four pairs. The A U C is zero point nine one seven."],
 ch="Step by step", head="Step by step: count the winning pairs", cols=["Spam email", "Real emails it outranks", "Wins"], widths=[3.4, 6.2, 2.4],
 rows=[["0.95", "All six", "6"], ["0.85", "All six", "6"], ["0.60", "All but 0.70", "5"], ["0.40", "All but 0.70", "5"], ["Total", "22 of 24 pairs", "0.917"]])
code("The program", ["Here is the program.",
 "Split the scores into the positives, and the negatives.",
 "Compare every positive with every negative, and count the wins. Num pie does all twenty-four comparisons in one line.",
 "Twenty-two wins, out of twenty-four pairs.",
 "That is zero point nine one seven.",
 "And scikit learn's R O C A U C score gives the same number. Notice that it takes the probabilities, not the yes or no predictions."],
 Y10 + S10 + ["from sklearn.metrics import roc_auc_score", "pos, neg = s[y == 1], s[y == 0]", "wins = (pos[:, None] > neg).sum()", "print(wins, len(pos) * len(neg))", "print(round(wins / 24, 3))", "print(round(roc_auc_score(y, s), 3))"], ["22 24", "0.917", "0.917"],
 [None, {"hl": [5]}, {"hl": [6]}, {"hl": [7], "out": 1}, {"hl": [8], "out": 2}, {"hl": [9], "out": 3, "note": "AUC = 0.917"}], ch="The program", **SIDE)
tips(["Result: AUC = 22 / 24 = 0.917", "Tip: give roc_auc_score the probabilities", "Tip: compare models by AUC, then pick a threshold"],
 ["The result: the A U C is twenty-two over twenty-four, zero point nine one seven.",
  "A tip. Give R O C A U C score the probabilities, not the predicted classes.",
  "Another tip. Use the A U C to compare models, before you choose a threshold. Then choose the threshold with precision and recall."])
mistakes(["Passing 0 or 1 predictions to roc_auc_score", "Thinking an AUC of 0.5 is 'half right'", "Trusting the AUC alone on very rare positives"],
 ["Three mistakes to avoid.", "First, passing the zero or one predictions. The curve needs the scores.",
  "Second, thinking that an A U C of one half is half right. It is no better than a coin.",
  "Third, trusting the A U C alone when positives are very rare. A model can rank well, and still raise far more false alarms than hits. Check the precision too."])
practice("A model gives every real positive a higher score\nthan every real negative.\nWhat is its AUC?",
 "AUC = 1.0\nIt wins every pair: perfect ranking.",
 ["Your turn.", "A model gives every real positive a higher score than every real negative. What is its A U C?", "Pause and think.",
  "One.", "The positive wins in every single pair, so the probability is one. Some threshold sits between the two groups, and separates them perfectly."], a_at=3)

# ---------------- Lesson 5
section(5, "Cross-Validation", "a score you can trust",
 ["Lesson 5. Cross validation.", "One last problem. Every score so far came from a single test set, and a single split can be lucky, or unlucky."], "Lesson 5: Cross-validation")
add("flow", ["Cross validation fixes that, by testing on every part of the data in turn. Here it is with five parts, called folds.",
 "Cut the data into five equal folds.",
 "Train on four folds, and test on the fifth.",
 "Repeat five times, so that each fold is the test fold exactly once.",
 "You get five scores. Report their mean, and look at how much they vary."],
 ch="Five folds", head="K-fold cross-validation", steps=["Cut into\n5 folds", "Train on 4,\ntest on 1", "Repeat:\n5 rounds", "5 scores:\nmean, spread"], note="Every example is tested exactly once", at=[1, 2, 3, 4, 4])
add("table", ["Here are the five rounds. In each one, a different fold is held out for testing.",
 "In round one, the model trains on folds two to five, and is tested on fold one.",
 "In round two, fold two is the test fold. And so on.",
 "Each round trains a fresh model, from scratch.",
 "The price is time: five rounds cost five trainings. The reward is a steadier score, and a sense of how much it moves."],
 ch="The five rounds", head="The five rounds", cols=["Round", "Train on folds", "Test on fold"], widths=[2.6, 5.6, 4.0],
 rows=[["1", "2  3  4  5", "1"], ["2", "1  3  4  5", "2"], ["3", "1  2  4  5", "3"], ["4", "1  2  3  5", "4"], ["5", "1  2  3  4", "5"]])
add("bullets", ["Where does cross validation fit in the workflow from Unit 1?",
 "It replaces the validation set. Use it on the training data, to compare models and to tune settings.",
 "It uses the data well. Every example helps to train, and every example helps to test.",
 "The spread of the scores tells you how much to trust a difference between two models.",
 "And the test set stays locked away, for one final check at the end."],
 ch="In the workflow", head="Where it fits in the workflow",
 items=["Replaces the validation set", "Every example trains, and tests", "The spread shows how sure you can be", "The test set stays locked until the end"])
worked(5, "five folds on real data", "The tumour data from Unit 3:  569 examples.\nA pipeline: scaler + logistic regression.\nRun 5-fold cross-validation.\nReport the mean and the spread.", "five scores, their mean, their standard deviation",
 ["Let's work through an example. We'll take the tumour data from Unit 3, and the same pipeline: a scaler, and a logistic regression.",
  "We'll run cross validation with five folds, and report the mean and the spread."])
code("The program", ["Here is the program.",
 "Load the data, and build the pipeline. We don't fit it ourselves.",
 "Cross val score does everything: it cuts the data into five folds, trains five models, and returns the five accuracies. Because the scaler is inside the pipeline, it is refitted on the training folds each time, so nothing leaks from the test fold.",
 "The five scores run from zero point nine seven four to zero point nine nine one.",
 "Their mean is zero point nine eight one, and their standard deviation is zero point zero zero seven."],
 ["from sklearn.datasets import (", "    load_breast_cancer)", "from sklearn.model_selection import (", "    cross_val_score)", "from sklearn.pipeline import make_pipeline", "from sklearn.preprocessing import (", "    StandardScaler)"] + LOGI + ["X, y = load_breast_cancer(return_X_y=True)", "model = make_pipeline(StandardScaler(),", "                      LogisticRegression())", "scores = cross_val_score(model, X, y, cv=5)", "print(scores[:3].round(3))", "print(scores[3:].round(3))", "print(scores.mean().round(3),", "      scores.std().round(3))"],
 ["[0.982 0.982 0.974]", "[0.974 0.991]", "0.981 0.007"],
 [None, {"hl": [9, 10, 11]}, {"hl": [12]}, {"hl": [13, 14], "out": 2}, {"hl": [15, 16], "out": 3}], ch="The program", **SIDE)
add("table", ["Step by step. Let's read those numbers.",
 "The five folds gave zero point nine eight two, twice, zero point nine seven four, twice, and zero point nine nine one.",
 "A single split could have shown you any one of those. The lowest and the highest differ by almost two points, from luck alone.",
 "The mean, zero point nine eight one, is the number to report.",
 "And the standard deviation, zero point zero zero seven, is the warning label. If another model scores zero point nine eight four, that difference is smaller than the spread. It is not a real win."],
 ch="Step by step", head="Step by step: reading the five scores", cols=["Quantity", "Value", "What it tells you"], widths=[3.4, 3.2, 5.6],
 rows=[["Lowest fold", "0.974", "An unlucky split"], ["Highest fold", "0.991", "A lucky split"], ["Mean", "0.981", "The score to report"], ["Std deviation", "0.007", "Smaller gaps are noise"]])
tips(["Result: accuracy 0.981, give or take 0.007", "Tip: 5 or 10 folds are the usual choices", "Tip: keep the scaler inside the pipeline"],
 ["The result: an accuracy of zero point nine eight one, give or take zero point zero zero seven.",
  "A tip. Five or ten folds are the usual choices.",
  "Another tip. Keep the scaler inside the pipeline. Scaling all the data first would let the test folds leak into training."])
mistakes(["Scaling the whole dataset before cross-validating", "Calling a tiny difference between models a win", "Using the test set inside the cross-validation"],
 ["Three mistakes to avoid.", "First, scaling the whole dataset before cross validating.",
  "Second, calling a tiny difference between two models a win, when it is smaller than the spread.",
  "Third, using the test set inside the cross validation. Keep it apart."])
practice("5-fold cross-validation scores:\nModel A:  0.90  0.91  0.89  0.90  0.90\nModel B:  0.99  0.80  0.95  0.82  0.94\nBoth means are 0.90.  Which would you trust?",
 "Model A: the same mean, and far less spread.\nB's score depends heavily on the split.",
 ["Your turn.", "Two models were scored with five fold cross validation. Model A scored between zero point eight nine and zero point nine one on every fold. Model B swung between zero point eight and zero point nine nine. Both means are zero point nine. Which would you trust?", "Pause and think.",
  "Model A.", "The means are the same, but model A is steady, and model B depends heavily on which data it happens to see. On new data, A will probably score close to zero point nine. With B, you can't tell."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 4 together with one complete program.", "It looks for one digit among handwritten images, a problem where accuracy is badly misleading."],
 ch="Putting Unit 4 together: find the nines", tag="Putting Unit 4 together", color="#ffd166", title="Find the Nines", sub="an imbalanced problem, scored honestly")
add("flow", ["Here is the problem. Scikit learn includes one thousand seven hundred and ninety-seven small images of handwritten digits. Each image is eight pixels by eight, so it has sixty-four features. Our question is: is this digit a nine? Only one image in ten is.",
 "Step one. Load the data, build the yes or no label, and split.",
 "Step two. Fit a baseline and a model, compare their accuracy, and print the confusion matrix. Lesson 1.",
 "Step three. Compute the precision, the recall, and the F one. Lessons 2 and 3.",
 "Step four. Compute the A U C, and check the result with cross validation. Lessons 4 and 5."],
 ch="The plan", head="The plan: is this digit a 9?", steps=["1. Load, label\nand split", "2. Accuracy,\nconfusion matrix", "3. Precision,\nrecall, F1", "4. AUC, cross-\nvalidation"], note="1,797 images.   Only 10% are nines", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: data", ["Part one: the data.",
 "Load the digits. X holds the sixty-four pixel values of each image.",
 "The label is one where the digit is a nine, and zero otherwise.",
 "Hold out a quarter of the data as the test set, and stratify, so both sets keep one nine in ten.",
 "There are one thousand seven hundred and ninety-seven images. A hundred and eighty are nines: a share of zero point one.",
 "One thousand three hundred and forty-seven images are for training, and four hundred and fifty for testing. The test set contains forty-five nines."],
 CAP1, ["(1797, 64) 180 0.1", "1347 450 45"],
 [None, {"hl": [4, 5]}, {"hl": [6]}, {"hl": [7, 8, 9]}, {"hl": [10], "out": 1}, {"hl": [11], "out": 2}], ch="Part 1: data", **SIDE)
code("The complete program, part 2: accuracy", ["Part two: accuracy, and the confusion matrix.",
 "The baseline always predicts the most common class: not a nine. The model is a scaler and a logistic regression.",
 "The baseline's accuracy is zero point nine. Ninety percent, without ever finding a single nine. That is the trap from lesson 1.",
 "The model's accuracy is zero point nine eight two. Better, but how much better? Accuracy can't say.",
 "The confusion matrix can. Top row: four hundred and three images correctly ignored, and two false alarms. Bottom row: six nines missed, and thirty-nine found."],
 CAP2, ["0.9", "0.982", "[[403   2]", " [  6  39]]"],
 [None, {"hl": [7, 8, 9, 10]}, {"hl": [12], "out": 1}, {"hl": [13], "out": 2}, {"hl": [14], "out": 4}], ch="Part 2: accuracy", pre=CAP1[:-2], **SIDE)
code("The complete program, part 3: the right scores", ["Part three: the right scores.",
 "The precision is zero point nine five one. When the model says nine, it is right thirty-nine times out of forty-one.",
 "The recall is zero point eight six seven. It finds thirty-nine of the forty-five nines.",
 "The F one is zero point nine zero seven.",
 "For the A U C, we need the probabilities. It is zero point nine nine one. The model ranks nines above other digits almost perfectly, so a lower threshold could recover most of the six misses.",
 "Finally, cross validation on the training set, scored with the F one. The five folds range from zero point eight six to zero point nine six, with a mean of zero point nine one seven. Our test result, zero point nine zero seven, sits right inside that range. It was not a lucky split."],
 ["from sklearn.metrics import (", "    precision_score, recall_score, f1_score,", "    roc_auc_score)", "print(round(precision_score(y_te, pred), 3))", "print(round(recall_score(y_te, pred), 3))", "print(round(f1_score(y_te, pred), 3))", "proba = model.predict_proba(X_te)[:, 1]", "print(round(roc_auc_score(y_te, proba), 3))", "cv = cross_val_score(model, X_tr, y_tr,", "                     cv=5, scoring=\"f1\")", "print(cv.min().round(2), cv.max().round(2))", "print(cv.mean().round(3))"],
 ["0.951", "0.867", "0.907", "0.991", "0.86 0.96", "0.917"],
 [None, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}, {"hl": [5], "out": 3}, {"hl": [6, 7], "out": 4}, {"hl": [8, 9, 10, 11], "out": 6}], ch="Part 3: the right scores", pre=CAP1[:-2] + CAP2[:-3], **SIDE)
add("table", ["Let's put the baseline and the model side by side.",
 "By accuracy, they look close: ninety percent against ninety-eight.",
 "By recall, they are worlds apart. The baseline finds none of the nines. The model finds eighty-seven percent of them.",
 "The baseline has no precision to speak of, because it never says yes. The model's is ninety-five percent.",
 "On imbalanced data, always report precision and recall for the rare class, next to the accuracy."],
 ch="Baseline against model", head="Baseline against model", cols=["Score", "Baseline", "Model"], widths=[4.0, 4.0, 4.0],
 rows=[["Accuracy", "0.900", "0.982"], ["Nines found (recall)", "0 of 45", "39 of 45"], ["Precision", "none: never says yes", "0.951"], ["F1", "0", "0.907"]])
add("table", ["Here are the key terms from this unit.",
 "The confusion matrix counts the four kinds of prediction.",
 "Precision: when the model says yes, how often it is right.",
 "Recall: how many of the real positives it finds.",
 "F one: one number that is high only when both are high.",
 "The A U C: how well the model ranks positives above negatives.",
 "And cross validation: testing on every fold in turn."],
 ch="Key terms from Unit 4", head="Key terms from Unit 4", cols=["Term", "Meaning"], widths=[3.8, 8.4],
 rows=[["Confusion matrix", "Counts of TP, FP, FN and TN"], ["Precision", "TP / (TP + FP): are the alarms right?"], ["Recall", "TP / (TP + FN): are positives found?"], ["F1", "Combines precision and recall"], ["AUC", "Ranking quality, over all thresholds"], ["Cross-validation", "Test on every fold in turn"]])
add("bullets", ["Here is Unit 4 in four lines.",
 "Start with the confusion matrix, not with accuracy.",
 "Choose between precision and recall by asking which mistake costs more.",
 "Compare models with the A U C, then set the threshold.",
 "And trust a cross validated mean over a single split."],
 ch="Unit 4 in four lines", head="Unit 4 in four lines",
 items=["Look at the confusion matrix first", "Precision or recall: which mistake costs more?", "Compare with AUC, then set the threshold", "Trust a cross-validated mean"])
practice("A fraud detector checks 10,000 payments.\n100 are fraud.  It flags 200 payments,\nand 80 of them are really fraud.\nFind the precision and the recall.",
 "Precision = 80 / 200 = 0.4\nRecall = 80 / 100 = 0.8",
 ["One last question for you.", "A fraud detector checks ten thousand payments. A hundred are fraud. It flags two hundred payments, and eighty of them are really fraud. Find the precision and the recall.",
  "Pause and think.", "The precision is zero point four, and the recall is zero point eight.", "Eighty of the two hundred flagged payments are fraud: zero point four. And eighty of the hundred frauds were caught: zero point eight. By the way, the accuracy is ninety-eight point six percent, and a model that flags nothing at all would score ninety-nine. That is exactly why we don't stop at accuracy."], a_at=3)
add("outro", ["That's Unit 4 of Machine Learning Foundations. You can now measure a classifier the way professionals do.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, in Unit 5, we face the central problem of machine learning: overfitting, and how regularization keeps it under control."], next="Next: Unit 5, Overfitting and Regularization")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
