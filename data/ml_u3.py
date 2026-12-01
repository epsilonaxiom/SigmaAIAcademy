from ml_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="ml_u3", course=COURSE, unit_no=3, unit="Classification and Logistic Regression", units=UNITS,
 title="Machine Learning Foundations, Unit 3: Classification and Logistic Regression (Sigmoid, Log Loss)",
 summary="Logistic regression is the standard first model for classification: predicting a category instead of a number. Learn why a straight line is the wrong tool for a yes-or-no question, how the sigmoid function turns a weighted sum into a probability, how a threshold and a decision boundary turn that probability into a decision, how the log loss punishes confident mistakes and how gradient descent minimises it, how to use LogisticRegression and predict_proba in scikit-learn, and how softmax extends the idea to three or more classes. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete scikit-learn program that classifies tumours from real medical data, compares the model with a baseline, and shows how moving the threshold trades missed cases for false alarms. Every program shown has been run, and its real output is on screen.",
 prev="Machine Learning Foundations, Unit 2: Linear Regression", next="Machine Learning Foundations, Unit 4: Evaluating Models",
 tags="logistic regression, classification, machine learning foundations, logistic regression explained, sigmoid function, decision boundary, threshold, log loss, cross entropy, predict_proba, softmax, multiclass classification, scikit-learn LogisticRegression, gradient descent, machine learning for beginners, Sigma AI Academy",
 hashtags="#MachineLearning #LogisticRegression #AI",
 thumb=("ML FOUNDATIONS  ·  UNIT 3", "LOGISTIC", "REGRESSION", "sigmoid, log loss, softmax"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
LOGI = ["from sklearn.linear_model import (", "    LogisticRegression)"]
HRS = ["import numpy as np", "x = np.array([1, 2, 3, 4, 5, 6, 7, 8])", "y = np.array([0, 0, 0, 1, 0, 1, 1, 1])"]
HX = [1, 2, 3, 4, 5, 6, 7, 8]; HY = [0, 0, 0, 1, 0, 1, 1, 1]
PTS = [dict(p=[a, b]) for a, b in zip(HX, HY)]
SIG = ["def sigmoid(z):", "    return 1 / (1 + np.exp(-z))"]
CAP1 = ["import numpy as np", "from sklearn.datasets import (", "    load_breast_cancer)", "from sklearn.model_selection import (", "    train_test_split)", "X, y = load_breast_cancer(return_X_y=True)", "X_tr, X_te, y_tr, y_te = train_test_split(", "    X, y, test_size=0.2, random_state=1,", "    stratify=y)", "print(X.shape, len(X_tr), len(X_te))", "print(np.bincount(y_te))"]
CAP2 = ["from sklearn.dummy import DummyClassifier", "from sklearn.pipeline import make_pipeline", "from sklearn.preprocessing import (", "    StandardScaler)"] + LOGI + ["base = DummyClassifier().fit(X_tr, y_tr)", "model = make_pipeline(StandardScaler(),", "    LogisticRegression()).fit(X_tr, y_tr)", "print(round(base.score(X_te, y_te), 3))", "print(round(model.score(X_tr, y_tr), 3))", "print(round(model.score(X_te, y_te), 3))"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Machine Learning Foundations, Unit 3: classification and logistic regression.",
 "In Unit 2, the model predicted a number. Now it has to predict a category: spam or not spam, pass or fail, healthy or ill. The standard first model for that job is logistic regression. Despite its name, it is a classifier, and it is one small step away from the linear model you already know.",
 "First, how to turn a number into a probability.",
 "Then how a probability becomes a decision.",
 "You'll meet the loss that trains a classifier.",
 "You'll use logistic regression in scikit learn.",
 "And you'll extend it to more than two classes.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 3: Classification and Logistic Regression",
 topics=["1  From a number to a probability", "2  Thresholds and boundaries", "3  The log loss", "4  Logistic regression in scikit-learn", "5  More than two classes"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "From a Number to a Probability", "the sigmoid function",
 ["Lesson 1. From a number to a probability.", "A classifier answers a yes or no question. Let's see why a straight line can't do that, and what can."], "Lesson 1: From a number to a probability")
plot("Eight students", ["Here are eight students. The horizontal axis is the number of hours they studied. The vertical axis is the result: one for pass, zero for fail.",
 "The labels are only ever zero or one. Students who studied more mostly passed, but not always: one student passed after four hours, and one failed after five.",
 "Let's try linear regression anyway. The best line climbs through the points.",
 "And there is the problem. For twelve hours of study, the line predicts one point seven five. For one hour, it predicts less than zero. Those are not sensible answers to a yes or no question."],
 xr=[0, 12, 2], yr=[-0.5, 2, 0.5], xl=6.6, yl=4.4, xlabel="hours", ylabel="pass",
 curves=[dict(f="0.166*x-0.246", col=4)],
 points=PTS + [dict(p=[12, 1.75], label="1.75 ?", dir="L", col=2)], show0=dict(points=[0, 1, 2, 3, 4, 5, 6, 7]),
 steps=[None, None, {"curves": [0]}, {"points": [8], "note": "Not a probability"}])
add("bullets", ["What we want instead is a probability.",
 "A number between zero and one.",
 "Close to one means: almost certainly a pass.",
 "Close to zero means: almost certainly a fail.",
 "And one half means: the model can't tell. So we keep the weighted sum from linear regression, and pass it through a function that squeezes any number into that range."],
 ch="What we want", head="What we want: a probability",
 items=["A number between 0 and 1", "Near 1: almost certainly yes", "Near 0: almost certainly no", "0.5: the model can't tell"])
plot("The sigmoid function", ["That function is the sigmoid. You met it in Math for A I, as the activation of a neuron.",
 "Its formula is one, divided by one plus e to the minus z. The input, z, can be any number.",
 "At z equals zero, the output is exactly one half.",
 "For a large positive z, such as four, the output is close to one: zero point nine eight.",
 "For a large negative z, such as minus four, it is close to zero: zero point zero two. The curve never leaves the range from zero to one."],
 xr=[-6, 6, 2], yr=[0, 1, 0.25], xl=6.6, yl=4.2, xlabel="z", ylabel="sigmoid(z)",
 curves=[dict(f="1/(1+np.exp(-x))", col=1)],
 points=[dict(p=[0, 0.5], label="0.5", dir="UL", col=2), dict(p=[4, 0.982], label="0.98", dir="D", col=2), dict(p=[-4, 0.018], label="0.02", dir="U", col=2)],
 steps=[{"curves": [0]}, {"note": "1 / (1 + e^(-z))"}, {"points": [0]}, {"points": [1]}, {"points": [2]}])
add("flow", ["So logistic regression works in two steps.",
 "Start with the features.",
 "Compute the weighted sum, z: the weights times the features, plus the bias. Exactly as in linear regression. This number is called the score, or the logit.",
 "Pass z through the sigmoid.",
 "The result is the probability of the positive class. Here, the probability of a pass."],
 ch="Two steps", head="Logistic regression in two steps", steps=["Features\nx", "Score\nz = w · x + b", "Sigmoid", "Probability\nof class 1"], note="A linear model, followed by a sigmoid", at=[1, 2, 3, 4, 4])
worked(1, "from hours to a probability", "A model for passing an exam:\nz = 1.2 × hours - 5.4\nFind the probability of passing\nafter 2, 4, 5 and 7 hours of study.", "the score first, then the sigmoid",
 ["Let's work through an example. A model for passing an exam has a weight of one point two, and a bias of minus five point four.",
  "We'll find the probability of passing after two, four, five, and seven hours of study."])
add("table", ["Step by step.",
 "Two hours. The score is one point two times two, minus five point four: minus three. The sigmoid of minus three is zero point zero five. A five percent chance.",
 "Four hours. The score is minus zero point six, and the probability is zero point three five.",
 "Five hours. The score is plus zero point six. The probability is zero point six five. Notice the symmetry: opposite scores give probabilities that add up to one.",
 "Seven hours. The score is three, and the probability is zero point nine five."],
 ch="Step by step", head="Step by step: score, then sigmoid", cols=["Hours", "z = 1.2 × hours - 5.4", "Probability"], widths=[2.6, 5.6, 3.6],
 rows=[["2", "-3", "0.05"], ["4", "-0.6", "0.35"], ["5", "0.6", "0.65"], ["7", "3", "0.95"]])
code("The program", ["Here is the program.",
 "The sigmoid function, in one line of Num pie.",
 "The four numbers of hours.",
 "The scores: the weight times the hours, plus the bias.",
 "Minus three, minus zero point six, zero point six, and three.",
 "And the probabilities: five percent, thirty-five percent, sixty-five percent, and ninety-five percent."],
 ["import numpy as np"] + SIG + ["hours = np.array([2, 4, 5, 7])", "z = 1.2 * hours - 5.4", "print(z.round(1))", "print(sigmoid(z).round(2))"], ["[-3.  -0.6  0.6  3. ]", "[0.05 0.35 0.65 0.95]"],
 [None, {"hl": [1, 2]}, {"hl": [3]}, {"hl": [4]}, {"hl": [5], "out": 1}, {"hl": [6], "out": 2, "note": "Probabilities of passing"}], ch="The program")
tips(["Result: 0.05, 0.35, 0.65, 0.95", "Tip: z = 0 always gives 0.5", "Tip: positive score, above 0.5. Negative, below"],
 ["The result: the probabilities are zero point zero five, zero point three five, zero point six five, and zero point nine five.",
  "A tip. A score of zero always gives a probability of one half.",
  "Another tip. A positive score gives more than one half. A negative score gives less. You can tell the side without a calculator."])
mistakes(["Using linear regression for a yes or no label", "Reading the score z as a probability", "Thinking logistic regression predicts a number"],
 ["Three mistakes to avoid.", "First, using linear regression for a yes or no label. Its outputs escape the range from zero to one.",
  "Second, reading the score, z, as a probability. It only becomes one after the sigmoid.",
  "Third, being fooled by the name. Logistic regression is a classifier."])
practice("The same model:  z = 1.2 × hours - 5.4\nA student studies for 4.5 hours.\nWhat is the score?\nWhat is the probability of passing?",
 "z = 1.2 × 4.5 - 5.4 = 0\nsigmoid(0) = 0.5:  a coin flip",
 ["Your turn.", "With the same model, a student studies for four and a half hours. What is the score? And what is the probability of passing?", "Pause and think.",
  "The score is zero, and the probability is one half.", "One point two times four point five is five point four. Minus five point four leaves zero. And the sigmoid of zero is exactly one half. At four and a half hours, this model can't tell."], a_at=3)

# ---------------- Lesson 2
section(2, "Thresholds and Boundaries", "from a probability to a decision",
 ["Lesson 2. Thresholds and boundaries.", "A probability is useful, but in the end the model has to choose a class."], "Lesson 2: Thresholds and boundaries")
add("bullets", ["To decide, we pick a threshold.",
 "The usual choice is one half. If the probability is one half or more, predict class one. Otherwise, predict class zero.",
 "A probability of one half is the same as a score of zero. So the rule is also: predict class one when the score is positive.",
 "The place where the score is exactly zero is called the decision boundary. On one side the model says yes. On the other, it says no.",
 "And the threshold is your choice. One half is only the default. We'll move it in the capstone."],
 ch="The threshold", head="From a probability to a decision",
 items=["Threshold 0.5:  p ≥ 0.5  means class 1", "Same rule:  score z ≥ 0", "Decision boundary: where z = 0", "The threshold is your choice"])
plot("The boundary, with one feature", ["Here are the eight students again, with the sigmoid curve of a trained model.",
 "The curve crosses one half at four and a half hours. That is the decision boundary.",
 "To the right of it, the model predicts a pass. To the left, a fail.",
 "Look at the two students near the boundary. The one who passed after four hours is on the fail side, and the one who failed after five hours is on the pass side. The model gets six out of eight right. With this data, no boundary could do better, and that is fine. Real data overlaps."],
 xr=[0, 9, 1], yr=[0, 1, 0.25], xl=6.6, yl=4.2, xlabel="hours", ylabel="P(pass)",
 curves=[dict(f="1/(1+np.exp(-(0.87*x-3.91)))", col=1)], points=PTS, show0=dict(points=[0, 1, 2, 3, 4, 5, 6, 7], curves=[0]),
 segs=[dict(a=[4.5, 0], b=[4.5, 1], col=2)],
 steps=[None, {"segs": [0], "note": "Boundary: 4.5 hours"}, {"note": "Right: pass.   Left: fail"}, {"note": "6 of 8 correct"}])
add("big", ["With two features, the boundary becomes a line.",
 "The score is the first weight times the first feature, plus the second weight times the second feature, plus the bias. Setting it to zero gives the equation of a straight line.",
 "That is why logistic regression is called a linear classifier. It separates the classes with a straight line, or with a flat plane when there are more features. If the classes can only be separated by a curve, it will struggle, and later units give you models that can bend."],
 ch="A linear classifier", head="Two features: the boundary is a line", text="w₁ x₁  +  w₂ x₂  +  b  =  0", sub="one side: class 1.   The other side: class 0", sc=0.9)
worked(2, "classify two students", "A model with two features:\nz = 1.3 × hours + 0.3 × sleep - 7.3\nStudent A: 5 hours of study, 5 of sleep.\nStudent B: 3 hours of study, 8 of sleep.\nPass or fail?", "score, probability, decision",
 ["Let's work through an example. This model uses two features: hours of study, and hours of sleep. The weights are one point three and zero point three, and the bias is minus seven point three.",
  "Student A studied for five hours and slept for five. Student B studied for three hours and slept for eight. We'll decide: pass, or fail."])
add("table", ["Step by step.",
 "Student A. One point three times five is six point five. Zero point three times five is one point five. Together, eight. Minus seven point three leaves a score of zero point seven.",
 "The score is positive, so the answer is already known: pass. The sigmoid gives the probability: zero point six seven.",
 "Student B. One point three times three is three point nine. Zero point three times eight is two point four. Together, six point three. Minus seven point three is minus one.",
 "The score is negative: fail. The probability of passing is zero point two seven. Extra sleep helps a little, but in this model, study time counts four times as much."],
 ch="Step by step", head="Step by step: score, probability, decision", cols=["Student", "Score z", "Probability", "Decision"], widths=[2.4, 4.4, 2.8, 2.6],
 rows=[["A", "6.5 + 1.5 - 7.3 = 0.7", "0.67", "Pass"], ["B", "3.9 + 2.4 - 7.3 = -1.0", "0.27", "Fail"]])
code("The program", ["Here is the program.",
 "Each row of X is one student: hours of study, and hours of sleep.",
 "The weights, and the bias.",
 "The scores are a dot product, plus the bias: zero point seven, and minus one.",
 "The probabilities: zero point six seven, and zero point two seven.",
 "And the decision. Comparing with one half gives true for student A, and false for student B."],
 ["import numpy as np", "X = np.array([[5, 5], [3, 8]])", "w = np.array([1.3, 0.3])", "b = -7.3", "z = X @ w + b", "p = 1 / (1 + np.exp(-z))", "print(z.round(1))", "print(p.round(2))", "print(p >= 0.5)"], ["[ 0.7 -1. ]", "[0.67 0.27]", "[ True False]"],
 [None, {"hl": [1]}, {"hl": [2, 3]}, {"hl": [4, 6], "out": 1}, {"hl": [5, 7], "out": 2}, {"hl": [8], "out": 3, "note": "A passes.  B fails"}], ch="The program")
tips(["Result: A passes (0.67).  B fails (0.27)", "Tip: the sign of the score gives the class", "Tip: probabilities near 0.5 are uncertain cases"],
 ["The result: student A passes, with a probability of zero point six seven. Student B fails, with zero point two seven.",
  "A tip. With a threshold of one half, the sign of the score gives the class. You only need the sigmoid for the probability.",
  "Another tip. Probabilities near one half mark the uncertain cases. They are worth a second look."])
mistakes(["Treating 0.5 as the only possible threshold", "Expecting a straight boundary to fit curved data", "Throwing the probability away after deciding"],
 ["Three mistakes to avoid.", "First, treating one half as the only possible threshold.",
  "Second, expecting a straight boundary to fit data that needs a curve.",
  "Third, throwing the probability away after deciding. Zero point five one and zero point nine nine are both a yes, but they are not the same answer."])
practice("A spam filter:  z = 2 × links + 1 × caps - 3\nAn email has 1 link and 0 words in capitals.\nWith a threshold of 0.5:\nspam or not spam?",
 "z = 2 + 0 - 3 = -1:  negative\nBelow 0.5 (about 0.27):  not spam",
 ["Your turn.", "A spam filter computes a score: two times the number of links, plus one times the number of words in capitals, minus three. An email has one link, and no words in capitals. With a threshold of one half: spam, or not spam?", "Pause and think.",
  "Not spam.", "The score is two, plus zero, minus three: minus one. It is negative, so the probability is below one half. In fact, it is about zero point two seven. The email is let through."], a_at=3)

# ---------------- Lesson 3
section(3, "The Log Loss", "how a classifier is trained",
 ["Lesson 3. The log loss.", "To train the model, we need a loss: one number that says how wrong its probabilities are."], "Lesson 3: The log loss")
add("bullets", ["Why not use the mean squared error again?",
 "Because a classifier can be confidently wrong, and that deserves a heavy penalty.",
 "Suppose the true answer is yes. A model that says ninety percent did well.",
 "A model that says fifty percent was unsure. A small penalty is fair.",
 "A model that says one percent was almost certain of the wrong answer. The squared error barely notices the difference. The log loss makes that mistake very expensive."],
 ch="Confident mistakes", head="A good loss punishes confident mistakes",
 items=["The true answer is yes", "Model says 0.90: good", "Model says 0.50: unsure", "Model says 0.01: confidently wrong"])
plot("The loss for one example", ["Here is the log loss for one example. The horizontal axis is the probability that the model gave to the correct class.",
 "The loss is minus the natural logarithm of that probability. You met logarithms in Math for A I.",
 "If the model gave the correct class a probability of zero point nine, the loss is small: about zero point one.",
 "At one half, the loss is zero point six nine.",
 "And as the probability of the correct class approaches zero, the loss shoots up without limit. At zero point zero five, it is already three."],
 xr=[0, 1, 0.25], yr=[0, 4, 1], xl=6.6, yl=4.2, xlabel="p of the correct class", ylabel="loss",
 curves=[dict(f="-np.log(x)", col=1, dom=[0.019, 1])],
 points=[dict(p=[0.9, 0.105], label="0.11", dir="U", col=2), dict(p=[0.5, 0.693], label="0.69", dir="UR", col=2), dict(p=[0.05, 3.0], label="3.0", dir="R", col=4)],
 steps=[{"curves": [0]}, {"note": "loss = -log(p)"}, {"points": [0]}, {"points": [1]}, {"points": [2]}])
add("big", ["For the whole dataset, we average.",
 "For each example, take the probability that the model gave to the correct class. If the label is one, that is p. If the label is zero, it is one minus p.",
 "Take minus the logarithm, and average over all the examples. This is the log loss. It is also called the cross entropy, and it is the same loss that trains neural network classifiers."],
 ch="The log loss", head="The log loss", text="loss  =  mean of  -log(p)", sub="p: the probability given to the correct class.   Label 0: use 1 - p", sc=0.85)
add("flow", ["Training works exactly as it did in Math for A I.",
 "Start with weights of zero.",
 "Compute the probabilities, with the sigmoid.",
 "Compute the gradient of the log loss. It has a beautifully simple form: the mean of the error, p minus y, times the feature.",
 "Take a small step downhill, and repeat. Unlike linear regression, there is no exact formula here. Gradient descent, or a close relative of it, is the only way. The good news: this loss is also a bowl, with a single bottom."],
 ch="Training", head="Training: gradient descent on the log loss", steps=["Start:\nw = 0, b = 0", "Probabilities\np = sigmoid(z)", "Gradient:\n(p - y) × x", "Step downhill,\nrepeat"], note="No formula this time: only steps", at=[1, 2, 3, 4, 4])
worked(3, "compute the log loss", "Four examples.  Labels:   1,  0,  1,  0\nThe model's probabilities of class 1:\n0.9,  0.2,  0.6,  0.7\nCompute the log loss.", "probability of the correct class, -log, mean",
 ["Let's work through an example. There are four examples, with labels one, zero, one, zero. The model gives them probabilities of zero point nine, zero point two, zero point six, and zero point seven.",
  "We'll compute the log loss."])
add("table", ["Step by step.",
 "The first label is one, and the model said zero point nine. The probability of the correct class is zero point nine. Minus its logarithm is zero point one one.",
 "The second label is zero, and the model said zero point two. So the probability of the correct class is one minus zero point two: zero point eight. The loss is zero point two two.",
 "The third label is one, and the model said zero point six. The loss is zero point five one.",
 "The fourth label is zero, but the model said zero point seven. The correct class only got zero point three. The loss is one point two: more than the other three together.",
 "The mean of the four is zero point five one."],
 ch="Step by step", head="Step by step: the log loss", cols=["Label", "Model's p", "p of correct class", "-log"], widths=[2.0, 2.8, 4.4, 2.6],
 rows=[["1", "0.9", "0.9", "0.105"], ["0", "0.2", "0.8", "0.223"], ["1", "0.6", "0.6", "0.511"], ["0", "0.7", "0.3", "1.204"], ["", "", "Mean", "0.511"]])
code("The program", ["Here is the program.",
 "The labels, and the model's probabilities.",
 "Np where picks p when the label is one, and one minus p when it is zero. That is the probability of the correct class.",
 "Minus the logarithm, for each example.",
 "Zero point one zero five, zero point two two three, zero point five one one, and one point two zero four.",
 "And the mean: zero point five one one."],
 ["import numpy as np", "y = np.array([1, 0, 1, 0])", "p = np.array([0.9, 0.2, 0.6, 0.7])", "right = np.where(y == 1, p, 1 - p)", "loss = -np.log(right)", "print(loss.round(3))", "print(loss.mean().round(3))"], ["[0.105 0.223 0.511 1.204]", "0.511"],
 [None, {"hl": [1, 2]}, {"hl": [3], "note": "p of the correct class"}, {"hl": [4]}, {"hl": [5], "out": 1}, {"hl": [6], "out": 2, "note": "Log loss = 0.511"}], ch="The program")
code("Training, in a few lines", ["And here is the training loop, on the eight students.",
 "Start with a weight and a bias of zero.",
 "Compute the probabilities with the sigmoid.",
 "Update the weight and the bias with the gradient: the mean of p minus y, times x, and the mean of p minus y.",
 "After the first step, the loss is zero point six four. After a hundred steps, zero point four eight.",
 "After five thousand steps, the weight is one point two seven, the bias is minus five point seven one, and the loss has settled at zero point three one. That is close to the model from the first worked example."],
 HRS + SIG + ["w, b = 0.0, 0.0", "for i in range(5001):", "    p = sigmoid(w * x + b)", "    w -= 0.1 * np.mean((p - y) * x)", "    b -= 0.1 * np.mean(p - y)", "    if i in (0, 100, 5000):", "        p = sigmoid(w * x + b)", "        r = np.where(y == 1, p, 1 - p)", "        print(i, round(w, 2), round(b, 2),", "              -np.log(r).mean().round(2))"],
 ["0 0.09 0.0 0.64", "100 0.37 -1.21 0.48", "5000 1.27 -5.71 0.31"],
 [None, {"hl": [5]}, {"hl": [6, 7]}, {"hl": [8, 9]}, {"hl": [10, 11, 12, 13, 14], "out": 2}, {"hl": [13, 14], "out": 3}], ch="Training in a few lines", **SIDE)
tips(["Result: log loss = 0.511", "Tip: always guessing 0.5 scores 0.693. Beat that", "Tip: one confident mistake can dominate the loss"],
 ["The result: the log loss is zero point five one one.",
  "A tip. A model that always says one half scores zero point six nine three. A useful model must beat that.",
  "Another tip. One confident mistake can dominate the loss. In this example, a single wrong answer was more than half of the total."])
mistakes(["Using p when the label is 0: use 1 - p", "Predicting exactly 0 or 1: infinite loss", "Comparing the log loss with the accuracy"],
 ["Three mistakes to avoid.", "First, using p for every example, even when the label is zero. For those, use one minus p.",
  "Second, predicting a probability of exactly zero or one. If it is wrong, the loss is infinite.",
  "Third, comparing the log loss with the accuracy. For the loss, lower is better. For accuracy, higher is better. They measure different things."])
practice("The label is 1.\nModel A says 0.8.   Model B says 0.1.\nWhich has the larger loss?\n(-log 0.8 = 0.22,   -log 0.1 = 2.30)",
 "Model B: 2.30 against 0.22\nB was confident, and wrong.",
 ["Your turn.", "The label is one. Model A says zero point eight. Model B says zero point one. Which has the larger loss? The logarithms are given on screen.", "Pause and think.",
  "Model B, by a factor of ten.", "The correct class is one, so we use p directly. Model A's loss is zero point two two. Model B's is two point three. Model B put ninety percent on the wrong answer, and the log loss makes it pay."], a_at=3)

# ---------------- Lesson 4
section(4, "Logistic Regression in scikit-learn", "fit, predict, predict_proba",
 ["Lesson 4. Logistic regression in scikit learn.", "You've seen all the parts. In practice, three lines of scikit learn do the work."], "Lesson 4: Logistic regression in scikit-learn")
add("table", ["A fitted logistic regression gives you four things.",
 "Predict returns the class for each row: zero or one.",
 "Predict proba returns the probabilities, with one column per class. The first column is class zero, and the second is class one. Each row adds up to one.",
 "Score returns the accuracy: the fraction of correct predictions.",
 "And coef and intercept hold the weights and the bias, as in linear regression."],
 ch="Four things", head="What a fitted model gives you", cols=["Call", "Returns"], widths=[4.6, 7.6],
 rows=[["predict(X)", "The class of each row"], ["predict_proba(X)", "Probabilities, one column per class"], ["score(X, y)", "Accuracy"], ["coef_, intercept_", "The weights and the bias"]])
add("bullets", ["Three practical points.",
 "Scale your features. Training uses small steps, and it works best when all the features have similar sizes. A standard scaler in a pipeline takes care of it.",
 "Scikit learn's version holds the weights back a little, to avoid overfitting. That is called regularization, and it is the subject of Unit 5. For now, it explains why its weights are somewhat smaller than the ones from our own loop.",
 "And read each weight as you did in Unit 2. A positive weight pushes the probability up. A negative one pushes it down."],
 ch="Practical points", head="Three practical points",
 items=["Scale the features first", "Weights are held back a little (Unit 5)", "Positive weight: probability goes up"])
worked(4, "fit the eight students", "Eight students: hours, and pass or fail.\nFit a logistic regression.\nWhat is the probability of passing\nafter 3 hours?  After 6 hours?", "fit, predict_proba, predict, score",
 ["Let's work through an example. We have the eight students, with their hours of study and their results.",
  "We'll fit a logistic regression, and ask for the probability of passing after three hours, and after six."])
code("The program", ["Here is the program.",
 "As in Unit 2, reshape turns the list of hours into a table with one column.",
 "Create the model, and fit it.",
 "The weight is zero point eight seven, and the bias is minus three point nine one.",
 "Predict proba, for three hours and for six. Each row has two numbers. For three hours: zero point seven nine for fail, and zero point two one for pass. For six hours, it is the other way round.",
 "Predict gives the classes: zero, then one. And the accuracy on the eight students is zero point seven five: six out of eight."],
 HRS + LOGI + ["X = x.reshape(-1, 1)", "model = LogisticRegression().fit(X, y)", "print(model.coef_.round(2),", "      model.intercept_.round(2))", "new = [[3], [6]]", "print(model.predict_proba(new).round(2))", "print(model.predict(new))", "print(model.score(X, y))"],
 ["[[0.87]] [-3.91]", "[[0.79 0.21]", " [0.21 0.79]]", "[0 1]", "0.75"],
 [None, {"hl": [5]}, {"hl": [6]}, {"hl": [7, 8], "out": 1}, {"hl": [9, 10], "out": 3}, {"hl": [11, 12], "out": 5}], ch="The program", **SIDE)
add("table", ["Step by step. Let's check that output by hand.",
 "For three hours, the score is zero point eight seven times three, minus three point nine one. That is minus one point three.",
 "The sigmoid of minus one point three is zero point two one. That matches the second column.",
 "For six hours, the score is plus one point three one, and the probability is zero point seven nine.",
 "And the boundary is where the score is zero: three point nine one, divided by zero point eight seven. Four and a half hours. That is the curve you saw in lesson 2."],
 ch="Step by step", head="Step by step: checking by hand", cols=["Hours", "Score", "P(pass)", "Class"], widths=[2.4, 5.2, 2.4, 2.2],
 rows=[["3", "0.87 × 3 - 3.91 = -1.30", "0.21", "0"], ["6", "0.87 × 6 - 3.91 = 1.31", "0.79", "1"], ["4.5", "0", "0.50", "Boundary"]])
tips(["Result: P(pass) 0.21 at 3 hours, 0.79 at 6", "Tip: column 1 of predict_proba is class 1", "Tip: put the scaler and the model in a pipeline"],
 ["The result: the probability of passing is zero point two one after three hours, and zero point seven nine after six.",
  "A tip. In predict proba, the columns follow the order of the classes. Column zero is class zero, and column one is class one.",
  "Another tip. Put the scaler and the model in a pipeline, so the scaling is learned from the training data only."])
mistakes(["Reading the wrong column of predict_proba", "Forgetting to scale: slow, poor training", "Judging the model by its training accuracy"],
 ["Three mistakes to avoid.", "First, reading the wrong column of predict proba.",
  "Second, forgetting to scale. Training becomes slow, and scikit learn may warn that it did not converge.",
  "Third, judging the model by its training accuracy. As always, use a test set."])
practice("predict_proba returns, for one email:\n[[0.3  0.7]]\nClass 0 is 'not spam', class 1 is 'spam'.\nWhat does predict return?  How sure is the model?",
 "It returns 1: spam.\nThe model gives spam a 70% probability.",
 ["Your turn.", "For one email, predict proba returns zero point three, and zero point seven. Class zero is not spam, and class one is spam. What does predict return? And how sure is the model?", "Pause and think.",
  "Predict returns one: spam. The model is seventy percent sure.", "The second column belongs to class one. Zero point seven is above the threshold of one half, so the prediction is spam. But thirty percent is a real doubt, and a careful system might treat this email differently from one at ninety-nine percent."], a_at=3)

# ---------------- Lesson 5
section(5, "More Than Two Classes", "one score per class, and softmax",
 ["Lesson 5. More than two classes.", "Many problems have three classes or more: the species of a flower, the digit in an image, the topic of an article."], "Lesson 5: More than two classes")
add("flow", ["The idea extends naturally.",
 "Start with the features.",
 "Compute one score for every class. Each class has its own weights and its own bias.",
 "Pass all the scores through a function called softmax.",
 "The result is one probability per class, and together they add up to one. The prediction is the class with the highest probability."],
 ch="One score per class", head="One score per class", steps=["Features\nx", "One score\nper class", "Softmax", "One probability\nper class"], note="Predict the class with the highest probability", at=[1, 2, 3, 4, 4])
add("big", ["Softmax has two steps.",
 "First, raise e to the power of each score. That makes every number positive, and it stretches the gaps between them.",
 "Then divide each result by their total. Now they add up to one. With only two classes, softmax gives exactly the same answer as the sigmoid. And it is the same function that a large language model uses to choose its next word."],
 ch="Softmax", head="Softmax", text="p of class k  =\ne^(score k)  /  sum of all e^(score)", sub="all positive, and they add up to 1", sc=0.8)
worked(5, "softmax by hand", "A model scores a photo for three classes:\ncat: 2      dog: 1      bird: 0\nTurn the scores into probabilities.", "e to the power, the total, divide",
 ["Let's work through an example. A model scores a photo for three classes. Cat gets two, dog gets one, and bird gets zero.",
  "We'll turn those scores into probabilities."])
add("table", ["Step by step.",
 "e to the power of two is seven point three nine. e to the power of one is two point seven two. And e to the power of zero is one.",
 "The total is eleven point one one.",
 "Divide each by the total. Cat: seven point three nine over eleven point one one, which is zero point six six five.",
 "Dog: zero point two four five. Bird: zero point zero nine.",
 "They add up to one, and the prediction is cat. Notice that a score of zero did not give a probability of zero. Softmax never rules a class out completely."],
 ch="Step by step", head="Step by step: softmax", cols=["Class", "Score", "e^score", "Probability"], widths=[2.8, 2.4, 3.2, 3.6],
 rows=[["Cat", "2", "7.39", "0.665"], ["Dog", "1", "2.72", "0.245"], ["Bird", "0", "1.00", "0.090"], ["Total", "", "11.11", "1"]])
code("The program", ["Here is the program.",
 "The three scores.",
 "e to the power of each score.",
 "Seven point three nine, two point seven two, and one.",
 "Divide by the total: zero point six six five, zero point two four five, and zero point zero nine.",
 "And arg max returns the position of the largest probability: zero, the first class. Cat."],
 ["import numpy as np", "z = np.array([2.0, 1.0, 0.0])", "e = np.exp(z)", "print(e.round(2))", "p = e / e.sum()", "print(p.round(3))", "print(p.argmax())"], ["[7.39 2.72 1.  ]", "[0.665 0.245 0.09 ]", "0"],
 [None, {"hl": [1]}, {"hl": [2]}, {"hl": [3], "out": 1}, {"hl": [4, 5], "out": 2}, {"hl": [6], "out": 3, "note": "Class 0: cat"}], ch="The program")
code("Three classes in scikit-learn", ["In scikit learn, nothing changes. The same model handles three classes by itself. Here is the classic iris data: a hundred and fifty flowers, four measurements each, and three species.",
 "Split the data. Stratify keeps the same share of each species in the training set and the test set.",
 "Fit a logistic regression. Max iter gives the training a few more steps to finish.",
 "For the first two test flowers, predict proba now has three columns. The first flower is species two, with ninety-eight percent. The second is species zero, with ninety-seven percent.",
 "Both are right, and the accuracy on the thirty test flowers is zero point nine six seven: twenty-nine out of thirty."],
 ["from sklearn.datasets import load_iris", "from sklearn.model_selection import (", "    train_test_split)"] + LOGI + ["X, y = load_iris(return_X_y=True)", "X_tr, X_te, y_tr, y_te = train_test_split(", "    X, y, test_size=0.2, random_state=1,", "    stratify=y)", "model = LogisticRegression(max_iter=1000)", "model.fit(X_tr, y_tr)", "print(model.predict_proba(X_te[:2]).round(2))", "print(y_te[:2])", "print(round(model.score(X_te, y_te), 3))"],
 ["[[0.   0.02 0.98]", " [0.97 0.03 0.  ]]", "[2 0]", "0.967"],
 [None, {"hl": [5, 6, 7, 8]}, {"hl": [9, 10]}, {"hl": [11], "out": 2}, {"hl": [12, 13], "out": 4}], ch="Three classes in scikit-learn", **SIDE)
tips(["Result: cat 0.665, dog 0.245, bird 0.090", "Tip: only the gaps between scores matter", "Tip: check that each row adds up to 1"],
 ["The result: cat zero point six six five, dog zero point two four five, and bird zero point zero nine.",
  "A tip. Only the gaps between the scores matter. Add ten to every score, and the probabilities stay the same.",
  "Another tip. Check that each row of probabilities adds up to one."])
mistakes(["Dividing the raw scores by their sum", "Expecting a score of 0 to mean a probability of 0", "Using class numbers as if they had an order"],
 ["Three mistakes to avoid.", "First, dividing the raw scores by their sum. Scores can be negative. Take e to the power first.",
  "Second, expecting a score of zero to mean a probability of zero.",
  "Third, using the class numbers as if they had an order. Species two is not twice species one. They are only names."])
practice("A model gives two classes the same score:\nyes: 3      no: 3\nWhat probabilities does softmax give?",
 "e³ and e³ are equal:\neach class gets 0.5",
 ["Your turn.", "A model gives two classes the same score. Yes gets three, and no gets three. What probabilities does softmax give?", "Pause and think.",
  "One half each.", "e to the power of three is the same for both, so each one is half of the total. Equal scores always give equal probabilities, whatever the scores are. Only the gaps matter."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 3 together with one complete program.", "It decides whether a tumour is malignant or benign, from real medical measurements."],
 ch="Putting Unit 3 together: classify tumours", tag="Putting Unit 3 together", color="#ffd166", title="Classify Tumours", sub="probabilities, a baseline, and the right threshold")
add("flow", ["Here is the problem. You met this dataset in Unit 1: five hundred and sixty-nine tumours, with thirty measurements each. Class zero is malignant, and class one is benign.",
 "Step one. Load the data, and split it.",
 "Step two. Fit a baseline, and a pipeline with a scaler and a logistic regression. Lesson 4.",
 "Step three. Compare their accuracy on the test set.",
 "Step four. Look at the probabilities, and choose the threshold with care. Lessons 1 and 2. In medicine, the two kinds of mistake are not equally serious."],
 ch="The plan", head="The plan: 569 tumours, 30 features", steps=["1. Load\nand split", "2. Baseline\nand model", "3. Accuracy\non the test set", "4. Probabilities,\nthreshold"], note="Class 0: malignant.   Class 1: benign", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: data", ["Part one: the data.",
 "Load the features and the labels.",
 "Hold out twenty percent as the test set, and stratify, so both sets have the same share of each class.",
 "There are five hundred and sixty-nine tumours, with thirty features. Four hundred and fifty-five are for training, and a hundred and fourteen for testing.",
 "Bin count counts each class in the test set: forty-two malignant, and seventy-two benign."],
 CAP1, ["(569, 30) 455 114", "[42 72]"],
 [None, {"hl": [5]}, {"hl": [6, 7, 8]}, {"hl": [9], "out": 1}, {"hl": [10], "out": 2}], ch="Part 1: data", **SIDE)
code("The complete program, part 2: fit and score", ["Part two: fit, and score.",
 "The baseline is the dummy classifier, which always predicts the most common class: benign.",
 "The model is a pipeline: a standard scaler, then a logistic regression.",
 "The baseline is right sixty-three percent of the time.",
 "The model scores zero point nine eight seven on the training set.",
 "And zero point nine nine one on the test set. It gets a hundred and thirteen of the hundred and fourteen tumours right. The two scores are close, so there is no sign of memorising."],
 CAP2, ["0.632", "0.987", "0.991"],
 [None, {"hl": [6]}, {"hl": [7, 8]}, {"hl": [9], "out": 1}, {"hl": [10], "out": 2}, {"hl": [11], "out": 3}], ch="Part 2: fit and score", pre=CAP1[:-2], **SIDE)
code("The complete program, part 3: the threshold", ["Part three: the threshold.",
 "Take column zero of predict proba: the probability that each tumour is malignant.",
 "For the first four test tumours: eight percent, ninety-eight percent, sixteen percent, and zero. The real classes agree: benign, malignant, benign, benign.",
 "Now the loop. For a threshold, flag every tumour whose probability of being malignant reaches it. Then count two kinds of mistake: malignant tumours that were not flagged, and benign tumours that were.",
 "With the usual threshold of one half: one malignant tumour is missed, and there are no false alarms.",
 "With a threshold of zero point one: no malignant tumour is missed, at the price of six false alarms. Six patients get an extra test, and nobody is sent home with a cancer. For this problem, that is the better trade."],
 ["p = model.predict_proba(X_te)[:, 0]", "print(p[:4].round(2))", "print(y_te[:4])", "for t in (0.5, 0.1):", "    flag = p >= t", "    missed = (~flag & (y_te == 0)).sum()", "    alarms = (flag & (y_te == 1)).sum()", "    print(t, missed, alarms)"],
 ["[0.08 0.98 0.16 0.  ]", "[1 0 1 1]", "0.5 1 0", "0.1 0 6"],
 [None, {"hl": [0]}, {"hl": [1, 2], "out": 2}, {"hl": [3, 4, 5, 6, 7]}, {"hl": [7], "out": 3, "note": "0.5: 1 missed, 0 false alarms"}, {"hl": [7], "out": 4, "note": "0.1: 0 missed, 6 false alarms"}], ch="Part 3: the threshold", pre=CAP1[:-2] + CAP2[:-3], **SIDE)
add("bullets", ["What did we learn from this model?",
 "It is far better than the baseline: ninety-nine percent, against sixty-three.",
 "Its probabilities are useful in themselves. Most tumours get a clear answer, and the few in the middle are the ones a doctor should look at first.",
 "The threshold is a decision about costs, not about mathematics. Lowering it caught every malignant tumour, in exchange for a few false alarms.",
 "And accuracy alone hid that choice. In the next unit, you'll learn the scores that reveal it: precision, and recall."],
 ch="What we learned", head="What we learned from the model",
 items=["Accuracy 0.991, against a baseline of 0.632", "Probabilities show which cases are uncertain", "The threshold is a decision about costs", "Accuracy alone hides the trade"])
add("table", ["Here are the key terms from this unit.",
 "Logistic regression is a linear model, followed by a sigmoid.",
 "The sigmoid squeezes any number into the range from zero to one.",
 "The threshold is the probability at which the model says yes.",
 "The decision boundary is where the score is zero.",
 "The log loss is the mean of minus the logarithm of the probability of the correct class.",
 "And softmax turns several scores into probabilities that add up to one."],
 ch="Key terms from Unit 3", head="Key terms from Unit 3", cols=["Term", "Meaning"], widths=[3.8, 8.4],
 rows=[["Logistic regression", "A linear model, then a sigmoid"], ["Sigmoid", "Squeezes any number into 0 to 1"], ["Threshold", "The probability that means yes"], ["Decision boundary", "Where the score is 0"], ["Log loss", "Mean of -log(p of the correct class)"], ["Softmax", "Scores to probabilities that add up to 1"]])
add("bullets", ["Here is Unit 3 in four lines.",
 "The model is the sigmoid of w times x, plus b.",
 "The loss is the log loss, minimised by gradient descent.",
 "The decision compares the probability with a threshold.",
 "And for several classes, softmax replaces the sigmoid."],
 ch="Unit 3 in four lines", head="Unit 3 in four lines",
 items=["Model:  sigmoid(w · x + b)", "Loss: log loss, by gradient descent", "Decision: probability against a threshold", "Many classes: softmax"])
practice("A smoke alarm uses a classifier.\nA missed fire is far worse than a false alarm.\nShould its threshold for 'fire' be\nabove or below 0.5?  Why?",
 "Below 0.5: sound the alarm even when unsure.\nMore false alarms, fewer missed fires.",
 ["One last question for you.", "A smoke alarm uses a classifier. A missed fire is far worse than a false alarm. Should its threshold for fire be above or below one half? And why?",
  "Pause and think.", "Below one half.", "A low threshold makes the alarm sound even when the model is unsure. That means more false alarms, and fewer missed fires. When one mistake costs much more than the other, move the threshold away from the expensive mistake."], a_at=3)
add("outro", ["That's Unit 3 of Machine Learning Foundations. You can turn a score into a probability, a probability into a decision, and choose the threshold on purpose.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, in Unit 4, we look closely at how to evaluate a model: the confusion matrix, precision, recall, and cross validation."], next="Next: Unit 4, Evaluating Models")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
