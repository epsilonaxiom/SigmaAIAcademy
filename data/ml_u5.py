import numpy as _np
from ml_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="ml_u5", course=COURSE, unit_no=5, unit="Overfitting and Regularization", units=UNITS,
 title="Machine Learning Foundations, Unit 5: Overfitting and Regularization (Ridge, Lasso, Bias-Variance)",
 summary="Overfitting is the central problem of machine learning: a model that memorises its training data and fails on anything new. Learn how to recognise underfitting and overfitting from the training and test errors, what bias and variance mean and how model complexity trades one for the other, how ridge regression shrinks the weights with an L2 penalty, how lasso regression sets weights to exactly zero and selects features, and how to choose the regularization strength with cross-validation and a grid search. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete scikit-learn program that gives a model 65 features, watches it overfit real medical data, and repairs it with a tuned lasso. Every program shown has been run, and its real output is on screen.",
 prev="Machine Learning Foundations, Unit 4: Evaluating Models", next="Machine Learning Foundations, Unit 6: Decision Trees and Random Forests",
 tags="overfitting, underfitting, regularization, ridge regression, lasso regression, L1 and L2 regularization, bias variance tradeoff, model complexity, polynomial features, GridSearchCV, hyperparameter tuning, feature selection, machine learning foundations, scikit-learn, machine learning for beginners, Sigma AI Academy",
 hashtags="#MachineLearning #Overfitting #AI",
 thumb=("ML FOUNDATIONS  ·  UNIT 5", "OVERFITTING", "AND THE CURE", "ridge, lasso, grid search"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
DATA = ["import numpy as np", "rng = np.random.default_rng(2)", "x = np.linspace(0, 1, 10)", "noise = rng.normal(0, 0.3, 10)", "y = np.sin(2 * np.pi * x) + noise", "x_te = np.linspace(0.05, 0.95, 10)", "y_te = (np.sin(2 * np.pi * x_te)", "        + rng.normal(0, 0.3, 10))"]
FIT = ["from sklearn.pipeline import make_pipeline", "from sklearn.preprocessing import (", "    PolynomialFeatures)", "from sklearn.linear_model import (", "    LinearRegression, Ridge)", "def mse(m, a, b):", "    e = m.predict(a[:, None]) - b", "    return round(float(np.mean(e ** 2)), 3)"]
DIAB = ["from sklearn.datasets import load_diabetes", "from sklearn.model_selection import (", "    train_test_split, GridSearchCV)", "data = load_diabetes()", "X_tr, X_te, y_tr, y_te = train_test_split(", "    data.data, data.target, test_size=0.25,", "    random_state=0)"]
CAP1 = DIAB + ["from sklearn.linear_model import (", "    LinearRegression, Lasso)", "plain = LinearRegression().fit(X_tr, y_tr)", "print(len(X_tr), len(X_te))", "print(round(plain.score(X_tr, y_tr), 3))", "print(round(plain.score(X_te, y_te), 3))"]
CAP2 = ["from sklearn.pipeline import make_pipeline", "from sklearn.preprocessing import (", "    PolynomialFeatures, StandardScaler)", "def build(model):", "    poly = PolynomialFeatures(", "        2, include_bias=False)", "    return make_pipeline(", "        poly, StandardScaler(), model)", "big = build(LinearRegression())", "big.fit(X_tr, y_tr)", "print(big[0].n_output_features_)", "print(round(big.score(X_tr, y_tr), 3))", "print(round(big.score(X_te, y_te), 3))"]
# the same data, for the plots
_rng = _np.random.default_rng(2); _x = _np.linspace(0, 1, 10); _y = _np.sin(2 * _np.pi * _x) + _rng.normal(0, 0.3, 10)
PTS = [dict(p=[round(float(a), 3), round(float(b), 3)]) for a, b in zip(_x, _y)]
def _poly(d): return "np.polyval(%r, x)" % [float(c) for c in _np.polyfit(_x, _y, d)]
P1, P3, P9 = _poly(1), _poly(3), _poly(9)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Machine Learning Foundations, Unit 5: overfitting and regularization.",
 "Since Unit 1, you've kept a test set apart, because a model can memorise its training data. In this unit, we look at that danger directly. It is called overfitting, and it is the central problem of machine learning. Then you'll learn the standard cure: regularization.",
 "First, what underfitting and overfitting look like.",
 "Then the ideas behind them: bias and variance.",
 "You'll shrink the weights, with ridge regression.",
 "You'll remove features altogether, with the lasso.",
 "And you'll choose the right strength, with a grid search.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 5: Overfitting and Regularization",
 topics=["1  Underfitting and overfitting", "2  Bias and variance", "3  Ridge regression", "4  The lasso", "5  Choosing the strength"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Underfitting and Overfitting", "too simple, too complex, just right",
 ["Lesson 1. Underfitting and overfitting.", "Let's fit three models to the same ten points, and see what can go wrong."], "Lesson 1: Underfitting and overfitting")
plot("Three models, ten points", ["Here are ten data points. They follow a smooth wave, with some random noise added. The noise is important. Real data always has some.",
 "The first model is a straight line. It misses the wave completely. It is too simple for this data. That is underfitting.",
 "The second model is a curve with a few bends: a polynomial of degree three. It follows the wave, and ignores the small wiggles. That is a good fit.",
 "The third model is a polynomial of degree nine. It has enough freedom to pass almost exactly through all ten points, so it swings wildly in between. It has learned the noise. That is overfitting."],
 xr=[0, 1, 0.2], yr=[-4, 2, 1], xl=6.8, yl=4.6, xlabel="x", ylabel="y",
 curves=[dict(f=P1, col=4, label="degree 1"), dict(f=P3, col=2, label="degree 3"), dict(f=P9, col=1, dom=[0.0, 1.0], label="degree 9")],
 points=PTS, show0=dict(points=list(range(10))),
 steps=[None, {"curves": [0], "note": "Underfitting"}, {"curves": [1], "note": "A good fit"}, {"curves": [2], "note": "Overfitting"}])
add("table", ["You can't always draw a picture. With many features, you diagnose the problem from two numbers: the error on the training set, and the error on the test set.",
 "An underfitting model is poor on both. It has not even learned the training data.",
 "A well fitted model is good on both, and the two errors are close.",
 "An overfitting model is excellent on the training set, and much worse on the test set. That gap is the signature of overfitting."],
 ch="Two numbers", head="Diagnosis: two numbers", cols=["", "Training error", "Test error"], widths=[3.6, 4.2, 4.4],
 rows=[["Underfitting", "High", "High"], ["Good fit", "Low", "Low, and close"], ["Overfitting", "Very low", "Much higher"]])
add("bullets", ["Why does overfitting happen?",
 "The model has too much freedom for the amount of data: too many parameters, or too many features.",
 "The data is noisy, and a flexible model can't tell the pattern from the noise.",
 "Or there is too little data. Ten points can't pin down ten parameters.",
 "So there are three kinds of cure. Get more data. Use a simpler model. Or keep the flexible model, and restrain it. The third one is regularization."],
 ch="Why it happens", head="Why overfitting happens",
 items=["Too much freedom: many parameters", "Noise that looks like a pattern", "Too little data", "Cures: more data, simpler model, restraint"])
worked(1, "three polynomials", "Ten noisy training points on a wave,\nand ten fresh test points.\nFit polynomials of degree 1, 3 and 9.\nCompare the training and test errors.", "mean squared error, on both sets",
 ["Let's work through an example. We'll create ten noisy training points on a wave, and ten fresh test points from the same wave.",
  "Then we'll fit polynomials of degree one, three, and nine, and compare their errors."])
code("The data", ["First, the data.",
 "A random generator with a fixed seed, so the numbers are the same on every run.",
 "Ten values of x, evenly spaced from zero to one.",
 "y is a sine wave, plus random noise with a standard deviation of zero point three.",
 "The test set is built the same way, at ten different places.",
 "Here are the first five training values. A clean wave would start at zero and rise smoothly. These jump around."],
 DATA + ["print(y[:5].round(2))"], ["[0.06 0.49 0.86 0.13 0.88]"],
 [None, {"hl": [1]}, {"hl": [2]}, {"hl": [3, 4]}, {"hl": [5, 6, 7]}, {"hl": [8], "out": 1}], ch="The data")
code("The three fits", ["Now the three models.",
 "Polynomial features turns x into its powers: x, x squared, x cubed, and so on, up to the degree. A linear regression on those powers is a polynomial.",
 "This helper returns the mean squared error of a model on a set.",
 "For each degree, build the pipeline, fit it on the training points, and print both errors.",
 "Degree one: zero point two two on the training set, and zero point two on the test set. Both are high. Underfitting.",
 "Degree three: zero point zero nine, and zero point zero four. Both are low. And degree nine: zero point zero one on the training set, the best of all, but zero point four one on the test set. Thirty times worse. Overfitting."],
 FIT + ["for d in (1, 3, 9):", "    m = make_pipeline(PolynomialFeatures(d),", "                      LinearRegression())", "    m.fit(x[:, None], y)", "    print(d, mse(m, x, y), mse(m, x_te, y_te))"],
 ["1 0.22 0.199", "3 0.086 0.044", "9 0.013 0.411"],
 [None, {"hl": [1, 2]}, {"hl": [5, 6, 7]}, {"hl": [8, 9, 10, 11, 12]}, {"hl": [12], "out": 1}, {"hl": [12], "out": 3}], ch="The three fits", pre=DATA, **SIDE)
add("table", ["Step by step. Let's read the three rows.",
 "Degree one: both errors are about zero point two. The model is equally bad everywhere.",
 "Degree three: both errors are small. The test error is even a little lower than the training error, by luck.",
 "Degree nine: the training error is the lowest, and the test error is the highest.",
 "If you had only looked at the training error, you would have picked the worst model. That is why the test set exists."],
 ch="Step by step", head="Step by step: reading the errors", cols=["Degree", "Training MSE", "Test MSE", "Verdict"], widths=[2.2, 3.2, 2.8, 4.0],
 rows=[["1", "0.220", "0.199", "Underfitting"], ["3", "0.086", "0.044", "Good fit"], ["9", "0.013", "0.411", "Overfitting"]])
tips(["Result: degree 3 wins, with a test MSE of 0.044", "Tip: always compare training and test scores", "Tip: a large gap means overfitting"],
 ["The result: degree three wins, with a test error of zero point zero four four.",
  "A tip. Always print the training score next to the test score.",
  "Another tip. A large gap between them means overfitting. Two poor scores mean underfitting."])
mistakes(["Choosing the model with the best training score", "Thinking a more complex model is always better", "Blaming the algorithm when the data is too small"],
 ["Three mistakes to avoid.", "First, choosing the model with the best training score.",
  "Second, thinking that a more complex model is always better.",
  "Third, blaming the algorithm when there is simply too little data."])
practice("Model A:  training accuracy 0.99,  test 0.71\nModel B:  training accuracy 0.74,  test 0.72\nWhat is each model's problem?",
 "A: overfitting (a big gap).\nB: underfitting (both are mediocre).",
 ["Your turn.", "Model A has a training accuracy of zero point nine nine, and a test accuracy of zero point seven one. Model B has zero point seven four, and zero point seven two. What is each model's problem?", "Pause and think.",
  "Model A is overfitting, and model B is probably underfitting.", "Model A has a huge gap: it memorised the training set. Model B has no gap, but both scores are mediocre. It may be too simple, so a more flexible model is worth trying."], a_at=3)

# ---------------- Lesson 2
section(2, "Bias and Variance", "two sources of error",
 ["Lesson 2. Bias and variance.", "Underfitting and overfitting have precise names, and they pull in opposite directions."], "Lesson 2: Bias and variance")
add("compare", ["A model's error on new data comes from two sources.",
 "Bias is error from wrong assumptions. A straight line assumes the world is straight.",
 "A model with high bias misses the pattern, however much data it gets. That is underfitting.",
 "Its answers are consistent, and consistently wrong.",
 "Variance is error from sensitivity to the training set. A degree nine polynomial changes shape completely if you move one point.",
 "A model with high variance fits whatever it is given, including the noise. That is overfitting.",
 "Train it on a different sample, and you get a very different model."],
 ch="Two sources of error", head="Two sources of error", left=dict(title="Bias", items=["Wrong assumptions", "Misses the pattern: underfitting", "Stable, but wrong"]), right=dict(title="Variance", items=["Sensitive to the training set", "Learns the noise: overfitting", "Changes with every sample"]))
plot("The complexity curve", ["Here is the picture to remember. The horizontal axis is the complexity of the model. The vertical axis is the error.",
 "The training error only goes down. A more complex model can always fit its own training data better.",
 "The test error goes down at first, as the model becomes able to capture the pattern. That is the bias falling.",
 "Then it turns, and goes back up, as the model starts to fit the noise. That is the variance rising.",
 "The best model sits at the bottom of the test curve. Not too simple, not too complex. Finding that point is the bias variance trade-off."],
 xr=[1, 10, 1], yr=[0, 1, 0.25], xl=6.6, yl=4.2, xlabel="model complexity", ylabel="error",
 curves=[dict(f="0.9*np.exp(-0.5*x)+0.03", col=2, label="training"), dict(f="0.9*np.exp(-0.5*x)+0.06+0.0015*x**2.5", col=1, label="test")],
 points=[dict(p=[4.0, 0.9 * 2.718281828 ** -2.0 + 0.06 + 0.0015 * 32], label="best", dir="U", col=4)],
 steps=[None, {"curves": [0]}, {"curves": [1]}, {"note": "The test curve turns"}, {"points": [0]}])
add("table", ["Each kind of problem has its own cures.",
 "For high bias, give the model more power: a more flexible model, more features, or less regularization.",
 "For high variance, restrain it: more training data, fewer features, a simpler model, or more regularization.",
 "Notice that more data helps with variance, but not with bias. A straight line stays straight, however many points you give it."],
 ch="Cures", head="Each problem has its own cures", cols=["Problem", "What helps"], widths=[3.8, 8.4],
 rows=[["High bias (underfitting)", "More flexible model, more features"], ["High variance (overfitting)", "More data, fewer features, regularization"]])
worked(2, "find the best degree", "The same wave data.\nFit every degree from 1 to 9.\nWhere does the test error turn?", "a table of training and test errors",
 ["Let's work through an example. We'll take the same wave data, and fit every degree from one to nine.",
  "We're looking for the place where the test error turns."])
code("The program", ["Here is the program. The data and the helper are the same as before.",
 "Loop over the degrees from one to nine.",
 "Fit each polynomial, and print the degree, the training error, and the test error.",
 "Look down the middle column first. The training error falls, from zero point two two to about zero point zero one.",
 "Now the last column. The test error falls to zero point zero four four at degree three, stays near there for a while, and then jumps to zero point four five five at degree eight."],
 ["for d in range(1, 10):", "    m = make_pipeline(PolynomialFeatures(d),", "                      LinearRegression())", "    m.fit(x[:, None], y)", "    print(d, mse(m, x, y), mse(m, x_te, y_te))"],
 ["1 0.22 0.199", "2 0.217 0.202", "3 0.086 0.044", "4 0.081 0.045", "5 0.077 0.048", "6 0.06 0.054", "7 0.06 0.053", "8 0.009 0.455", "9 0.013 0.411"],
 [None, {"hl": [0]}, {"hl": [1, 2, 3, 4]}, {"hl": [4], "out": 9}, {"hl": [4], "out": 9, "note": "Best test error: degree 3"}], ch="The program", pre=DATA + FIT, **SIDE)
add("table", ["Step by step. Three zones appear.",
 "Degrees one and two: both errors are high. High bias.",
 "Degrees three to seven: the test error is low and flat, around zero point zero five. Any of these is acceptable, and the simplest one, degree three, is the safest choice.",
 "Degrees eight and nine: the training error drops again, and the test error explodes. High variance.",
 "This is the complexity curve from a moment ago, in real numbers."],
 ch="Step by step", head="Step by step: three zones", cols=["Degrees", "Training MSE", "Test MSE", "Zone"], widths=[2.4, 3.4, 3.2, 3.2],
 rows=[["1 to 2", "about 0.22", "about 0.20", "High bias"], ["3 to 7", "0.09 to 0.06", "about 0.05", "Good"], ["8 to 9", "about 0.01", "above 0.4", "High variance"]])
tips(["Result: degree 3 is the simplest good model", "Tip: when several models tie, pick the simplest", "Tip: choose on validation data, not the test set"],
 ["The result: degree three is the simplest good model.",
  "A tip. When several models tie, pick the simplest. It is the least likely to surprise you.",
  "Another tip. In a real project, make this choice with validation data or cross validation, and keep the test set for the end."])
mistakes(["Expecting more data to fix a simple model", "Adding complexity because the training error fell", "Choosing the degree on the test set"],
 ["Three mistakes to avoid.", "First, expecting more data to fix a model that is too simple.",
  "Second, adding complexity just because the training error fell. It always does.",
  "Third, choosing the degree on the test set, and then reporting that same test score. It is no longer an honest one."])
practice("You double the training data.\nThe model's test error does not improve at all,\nand its training error is just as high.\nBias or variance?  What would you try?",
 "High bias: more data can't fix it.\nTry a more flexible model, or better features.",
 ["Your turn.", "You double the training data. The model's test error does not improve at all, and its training error is just as high. Is the problem bias, or variance? And what would you try?", "Pause and think.",
  "It is bias.", "Both errors are high, and more data did not help. The model is too simple to capture the pattern. Try a more flexible model, or add more informative features."], a_at=3)

# ---------------- Lesson 3
section(3, "Ridge Regression", "shrink the weights",
 ["Lesson 3. Ridge regression.", "What if you want to keep a flexible model, but stop it from going wild? You change what it is rewarded for."], "Lesson 3: Ridge regression")
add("bullets", ["Look inside the degree nine polynomial from lesson 1.",
 "Its largest weight is about forty thousand. Huge positive and negative weights cancel each other, to bend the curve through every point.",
 "The good model, degree three, has weights around twenty.",
 "That is a general pattern. Overfitting models tend to have very large weights.",
 "So here is the idea of regularization: add a penalty for large weights to the loss. The model must now justify every large weight with a real improvement in the fit."],
 ch="Large weights", head="Overfitting shows up as large weights",
 items=["Degree 9: largest weight about 40,000", "Degree 3: largest weight about 20", "Wild curves need huge weights", "Idea: make large weights cost something"])
add("big", ["Ridge regression adds one term to the loss from Unit 2.",
 "The loss is the mean squared error, plus alpha, times the sum of the squared weights.",
 "Alpha is the strength of the penalty, and you choose it. With alpha at zero, this is ordinary linear regression. As alpha grows, the weights are pulled toward zero, and the model becomes smoother. This penalty on the squares is also called L two regularization, and in neural networks, weight decay."],
 ch="The ridge loss", head="Ridge: a penalty on the weights", text="loss  =  MSE  +  α × (sum of weights²)", sub="α = 0: plain regression.   Larger α: smaller weights", sc=0.85)
add("table", ["Alpha is a dial between the two failures from lesson 1.",
 "Too small, and the penalty does nothing. The model still overfits.",
 "Too large, and the weights are crushed toward zero. The model can't follow the data any more, and it underfits.",
 "In between, there is a value that keeps the useful flexibility, and removes the wild swings. Alpha is a setting you choose, not something the model learns. Such settings are called hyperparameters."],
 ch="The dial", head="Alpha is a dial", cols=["Alpha", "Weights", "Result"], widths=[3.0, 4.4, 4.8],
 rows=[["Too small", "Still huge", "Overfitting"], ["About right", "Moderate", "Good fit"], ["Too large", "Near zero", "Underfitting"]])
worked(3, "ridge by hand", "Three points:  (1, 2),  (2, 4),  (3, 7)\nA model with no bias:  y = w x\nRidge gives:  w = Σxy / (Σx² + α)\nFind w for α = 0, 1 and 14.", "the two sums first, then divide",
 ["Let's work through an example, small enough to do by hand. There are three points, and a model with one weight and no bias.",
  "For this model, ridge has a simple formula: the sum of x times y, divided by the sum of x squared plus alpha. We'll find the weight for three values of alpha."])
add("table", ["Step by step. First, the two sums.",
 "x times y: one times two, two times four, and three times seven. Two, eight, and twenty-one. The total is thirty-one.",
 "x squared: one, four, and nine. The total is fourteen.",
 "With alpha at zero, the weight is thirty-one over fourteen: two point two one. That is ordinary least squares.",
 "With alpha at one, the weight is thirty-one over fifteen: two point zero seven. A little smaller.",
 "With alpha at fourteen, the weight is thirty-one over twenty-eight: one point one one. The penalty has cut it in half."],
 ch="Step by step", head="Step by step: ridge by hand", cols=["Alpha", "Calculation", "Weight"], widths=[2.6, 5.8, 3.8],
 rows=[["0", "31 / (14 + 0)", "2.214"], ["1", "31 / (14 + 1)", "2.067"], ["14", "31 / (14 + 14)", "1.107"]])
code("The program", ["Here is the program.",
 "The three points.",
 "For each alpha, the formula: the sum of x times y, over the sum of x squared plus alpha.",
 "Two point two one four, two point zero six seven, and one point one zero seven. The same as by hand. A larger alpha always gives a smaller weight."],
 ["import numpy as np", "x = np.array([1, 2, 3])", "y = np.array([2, 4, 7])", "for a in (0, 1, 14):", "    w = (x * y).sum() / ((x ** 2).sum() + a)", "    print(a, round(w, 3))"], ["0 2.214", "1 2.067", "14 1.107"],
 [None, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5], "out": 3, "note": "More alpha, smaller weight"}], ch="The program")
code("Ridge rescues degree 9", ["Now the real test. Let's go back to the wave data, keep the wild degree nine polynomial, and replace linear regression with ridge.",
 "Three values of alpha: tiny, small, and large.",
 "Everything else is unchanged.",
 "With a tiny alpha of zero point zero zero zero one, the test error is zero point zero four five. Without the penalty, it was zero point four one. The degree nine model is now as good as degree three.",
 "With alpha at zero point zero one, the test error rises to zero point zero eight. And with alpha at one, both errors are above zero point two. Too much penalty, and we are back to underfitting."],
 ["for a in (0.0001, 0.01, 1):", "    m = make_pipeline(PolynomialFeatures(9),", "                      Ridge(alpha=a))", "    m.fit(x[:, None], y)", "    print(a, mse(m, x, y), mse(m, x_te, y_te))"],
 ["0.0001 0.071 0.045", "0.01 0.107 0.079", "1 0.214 0.249"],
 [None, {"hl": [0]}, {"hl": [1, 2, 3, 4]}, {"hl": [4], "out": 1, "note": "Test MSE 0.045: was 0.411"}, {"hl": [4], "out": 3, "note": "Alpha = 1: underfitting"}], ch="Ridge rescues degree 9", pre=DATA + FIT)
tips(["Result: w = 2.214, 2.067 and 1.107", "Tip: scale the features before regularizing", "Tip: try alphas in powers of ten"],
 ["The result: the weights are two point two one four, two point zero six seven, and one point one zero seven. And on the wave, ridge cut the test error of degree nine from zero point four one to zero point zero four five.",
  "A tip. Scale the features before you regularize. The penalty treats all weights alike, so the features must be on the same scale.",
  "Another tip. Try alphas in powers of ten: zero point zero one, zero point one, one, ten. The useful range is wide."])
mistakes(["Regularizing features that are on different scales", "Using one alpha for every dataset", "Expecting ridge to set weights to exactly zero"],
 ["Three mistakes to avoid.", "First, regularizing features that are on different scales.",
  "Second, using the same alpha for every dataset. The right value depends on the data.",
  "Third, expecting ridge to set weights to exactly zero. It shrinks them, but it keeps them all."])
practice("Same three points:  Σxy = 31,  Σx² = 14\nWhat weight does ridge give for α = 17?\nIs it larger or smaller than for α = 1?",
 "w = 31 / (14 + 17) = 31 / 31 = 1\nSmaller: more penalty, smaller weight.",
 ["Your turn.", "With the same three points, the sum of x times y is thirty-one, and the sum of x squared is fourteen. What weight does ridge give for an alpha of seventeen? And is it larger or smaller than for an alpha of one?", "Pause and think.",
  "The weight is exactly one, and it is smaller.", "Fourteen plus seventeen is thirty-one, and thirty-one over thirty-one is one. With alpha at one, the weight was two point zero seven. More penalty always means a smaller weight."], a_at=3)

# ---------------- Lesson 4
section(4, "The Lasso", "set weights to zero",
 ["Lesson 4. The lasso.", "Ridge keeps every feature, with a smaller weight. A close relative goes further, and throws features away."], "Lesson 4: The lasso")
add("big", ["The lasso changes one detail of the penalty.",
 "Instead of the squares of the weights, it adds up their absolute values. This is called L one regularization.",
 "That small change has a large effect. With the lasso, weights don't just shrink. Many of them become exactly zero. A weight of zero means the feature is ignored, so the lasso selects features for you."],
 ch="The lasso loss", head="Lasso: a penalty on absolute values", text="loss  =  MSE  +  α × (sum of |weights|)", sub="many weights become exactly 0", sc=0.85)
add("compare", ["Here is how the two compare.",
 "Ridge shrinks all the weights smoothly, and keeps every feature.",
 "It works well when many features each carry a little information.",
 "And it handles correlated features gracefully, by sharing the weight between them.",
 "The lasso drives some weights to exactly zero.",
 "It works well when only a few features really matter.",
 "And it gives a smaller model, which is easier to explain. When two features are correlated, it tends to keep one, and drop the other."],
 ch="Ridge or lasso?", head="Ridge or lasso?", left=dict(title="Ridge (L2)", items=["Shrinks every weight", "Many small effects", "Shares among correlated features"]), right=dict(title="Lasso (L1)", items=["Sets weights to exactly 0", "A few strong features", "A smaller, simpler model"]))
worked(4, "which features survive?", "The diabetes data from Unit 2:  10 features.\nFit a lasso with α = 0.1, 0.5 and 1.\nHow many features does each keep?\nHow good is each model on the test set?", "count the non-zero weights",
 ["Let's work through an example. We'll take the diabetes data from Unit 2, with its ten features.",
  "We'll fit a lasso with three values of alpha, count how many features each one keeps, and score it on the test set."])
code("The program", ["Here is the program.",
 "Load the data, and hold out a quarter for testing.",
 "For each alpha, fit a lasso.",
 "Count the weights that are not zero. Those are the features the model kept.",
 "With alpha at zero point one, seven features survive, and the test R squared is zero point three five five. With zero point five, only four survive. With alpha at one, just two, and the score falls to zero point two seven eight.",
 "Finally, which four did the middle model keep? b m i, the body mass index. b p, the blood pressure. And two blood measurements, s three and s five."],
 ["import numpy as np"] + DIAB[:1] + ["from sklearn.model_selection import (", "    train_test_split)", "from sklearn.linear_model import Lasso"] + DIAB[3:] + ["for a in (0.1, 0.5, 1):", "    m = Lasso(alpha=a).fit(X_tr, y_tr)", "    kept = (m.coef_ != 0).sum()", "    r2 = round(m.score(X_te, y_te), 3)", "    print(a, kept, r2)", "m = Lasso(alpha=0.5).fit(X_tr, y_tr)", "names = np.array(data.feature_names)", "print(*names[m.coef_ != 0])"],
 ["0.1 7 0.355", "0.5 4 0.329", "1 2 0.278", "bmi bp s3 s5"],
 [None, {"hl": [5, 6, 7, 8]}, {"hl": [9, 10]}, {"hl": [11]}, {"hl": [12, 13], "out": 3}, {"hl": [14, 15, 16], "out": 4}], ch="The program", **SIDE)
add("table", ["Step by step. Let's read the three rows.",
 "With alpha at zero point one, the lasso drops three of the ten features, and scores zero point three five five. Plain linear regression, with all ten, scores zero point three five nine on this split. Almost the same, with fewer features.",
 "With alpha at zero point five, it keeps four features, and loses only a little: zero point three two nine.",
 "With alpha at one, only the body mass index and one blood measurement remain. The model is now too simple, and the score drops.",
 "So the lasso gives you a choice: a slightly better score, or a much simpler model. Four measurements instead of ten is a real saving, if each one costs a test."],
 ch="Step by step", head="Step by step: fewer features, similar score", cols=["Alpha", "Features kept", "Test R²"], widths=[3.4, 4.6, 4.2],
 rows=[["0 (plain)", "10", "0.359"], ["0.1", "7", "0.355"], ["0.5", "4", "0.329"], ["1", "2", "0.278"]])
tips(["Result: 7, 4 and 2 features are kept", "Tip: suspect useless features? Use the lasso", "Tip: unsure? Cross-validate both"],
 ["The result: seven, four, and two features. And four features still score zero point three two nine.",
  "A tip. Use the lasso when you suspect that many features are useless.",
  "Another tip. If you are unsure, try both ridge and lasso, and compare them by cross validation."])
mistakes(["Reading a dropped feature as 'has no effect'", "Comparing lasso alphas with ridge alphas", "Forgetting to scale before the lasso"],
 ["Three mistakes to avoid.", "First, reading a dropped feature as having no effect. It may simply be correlated with one that was kept.",
  "Second, comparing lasso alphas with ridge alphas. The two penalties are on different scales.",
  "Third, forgetting to scale the features before the lasso."])
practice("A dataset has 500 features.\nYou believe only about 10 of them matter.\nRidge or lasso?  Why?",
 "Lasso: it sets the useless weights to exactly 0\nand leaves a small model you can read.",
 ["Your turn.", "A dataset has five hundred features. You believe that only about ten of them matter. Ridge, or lasso? And why?", "Pause and think.",
  "The lasso.", "It sets the weights of useless features to exactly zero, and leaves you a small model with the features that count. Ridge would keep all five hundred, each with a small weight."], a_at=3)

# ---------------- Lesson 5
section(5, "Choosing the Strength", "a grid search with cross-validation",
 ["Lesson 5. Choosing the strength.", "Every example so far depended on alpha. So how do you choose it? Not by hand, and not on the test set."], "Lesson 5: Choosing the strength")
add("flow", ["The standard method is a grid search, with the cross validation from Unit 4.",
 "List the values to try. This list is called the grid.",
 "For each value, run cross validation on the training data.",
 "Keep the value with the best average score.",
 "Then train one final model with that value, on all the training data, and test it once."],
 ch="Grid search", head="Grid search with cross-validation", steps=["1. A grid\nof values", "2. Cross-validate\neach one", "3. Keep\nthe best", "4. Refit, and\ntest once"], note="The test set is never used to choose", at=[1, 2, 3, 4, 4])
add("table", ["Scikit learn does all of this with one class: grid search C V.",
 "You give it a model, a grid of values, and the number of folds.",
 "After fit, best params holds the winning value, and best score holds its cross validated score.",
 "And the object itself behaves like the final, refitted model. You can call predict and score on it directly."],
 ch="GridSearchCV", head="GridSearchCV", cols=["Part", "What it is"], widths=[4.4, 7.8],
 rows=[["GridSearchCV(model, grid, cv=5)", "The search"], ["best_params_", "The winning values"], ["best_score_", "Their cross-validated score"], ["score(X_te, y_te)", "The refitted model, on the test set"]])
worked(5, "tune a ridge model", "The diabetes data, with a ridge regression.\nTry α = 0.001, 0.01, 0.1, 1 and 10,\nwith 5-fold cross-validation.\nWhich α wins?  How does it do on the test set?", "search on the training set, test once",
 ["Let's work through an example. We'll tune a ridge regression on the diabetes data.",
  "We'll try five values of alpha, with five fold cross validation, and then score the winner on the test set."])
code("The program", ["Here is the program.",
 "The grid is a dictionary: the name of the setting, and the values to try.",
 "Create the search, with five folds, and fit it on the training set only. That trains twenty-five models, plus one final refit.",
 "The winner is alpha equals zero point one.",
 "Here are the average scores of the five values. They rise gently to zero point five one eight at zero point one, then fall quickly: zero point four two six at one, and zero point one three eight at ten.",
 "And the final model scores zero point three six nine on the test set."],
 DIAB + ["from sklearn.linear_model import Ridge", "grid = {\"alpha\": [0.001, 0.01, 0.1, 1, 10]}", "search = GridSearchCV(Ridge(), grid, cv=5)", "search.fit(X_tr, y_tr)", "print(search.best_params_)", "res = search.cv_results_[\"mean_test_score\"]", "print(res[:3].round(3))", "print(res[3:].round(3))", "print(round(search.score(X_te, y_te), 3))"],
 ["{'alpha': 0.1}", "[0.513 0.515 0.518]", "[0.426 0.138]", "0.369"],
 [None, {"hl": [8]}, {"hl": [9, 10]}, {"hl": [11], "out": 1}, {"hl": [12, 13, 14], "out": 3}, {"hl": [15], "out": 4}], ch="The program", **SIDE)
add("table", ["Step by step. Let's read the five scores.",
 "At alpha zero point zero zero one, and zero point zero one, the penalty is too weak to matter. The score is about zero point five one.",
 "At zero point one, it peaks at zero point five one eight.",
 "At one, the model is already underfitting: zero point four two six. At ten, it has almost given up: zero point one three eight.",
 "On the test set, the tuned ridge scores zero point three six nine, a little better than the plain model's zero point three five nine. With only ten features, there was not much overfitting to remove. The capstone gives regularization a harder job."],
 ch="Step by step", head="Step by step: the five scores", cols=["Alpha", "Cross-validated R²", "Reading"], widths=[2.6, 4.6, 5.0],
 rows=[["0.001", "0.513", "Penalty too weak"], ["0.01", "0.515", "Slightly better"], ["0.1", "0.518", "The best"], ["1", "0.426", "Underfitting"], ["10", "0.138", "Weights crushed"]])
tips(["Result: α = 0.1,  test R² = 0.369", "Tip: if the winner is at the edge, widen the grid", "Tip: fit the search on the training set only"],
 ["The result: alpha is zero point one, and the test R squared is zero point three six nine.",
  "A tip. If the winning value is at the edge of your grid, widen the grid. The true best may lie beyond it.",
  "Another tip. Fit the search on the training set only."])
mistakes(["Choosing alpha by its score on the test set", "A grid that is too narrow: 0.1, 0.2, 0.3", "Reporting best_score_ as the final result"],
 ["Three mistakes to avoid.", "First, choosing alpha by its score on the test set.",
  "Second, a grid that is too narrow. Zero point one, zero point two, zero point three explores almost nothing.",
  "Third, reporting best score as the final result. It was used to choose, so it is a little optimistic. Report the test score."])
practice("A grid search tries α = 1, 10 and 100.\nThe cross-validated scores are:\n0.61,  0.68,  0.74\nWhat should you do next?",
 "The best is at the edge (100).\nWiden the grid: try 1,000 and 10,000.",
 ["Your turn.", "A grid search tries alphas of one, ten, and a hundred. The cross validated scores are zero point six one, zero point six eight, and zero point seven four. What should you do next?", "Pause and think.",
  "Widen the grid.", "The score is still rising at the largest value. The best alpha may be a thousand, or more. Add larger values, and search again."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 5 together with one complete program.", "We'll make a model overfit on purpose, and then repair it."],
 ch="Putting Unit 5 together: tame 65 features", tag="Putting Unit 5 together", color="#ffd166", title="Tame 65 Features", sub="overfit on purpose, then repair it")
add("flow", ["Here is the plan. We use the diabetes data again: ten features, and a disease score to predict.",
 "Step one. Fit a plain linear regression, as a reference.",
 "Step two. Give the model far more freedom. Add the square of every feature, and the product of every pair. Ten features become sixty-five. Then watch what happens to the two scores. Lesson 1.",
 "Step three. Put a lasso on those sixty-five features, and tune alpha with a grid search. Lessons 4 and 5.",
 "Step four. Compare the three models on the test set."],
 ch="The plan", head="The plan: from 10 features to 65", steps=["1. Plain\nmodel", "2. 65 features:\noverfit", "3. Lasso +\ngrid search", "4. Compare\non the test set"], note="Squares and products: 10 features become 65", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: reference", ["Part one: the reference model.",
 "Load the data and split it, as in the worked examples.",
 "Fit a plain linear regression on the ten features.",
 "There are three hundred and thirty-one training patients, and a hundred and eleven test patients.",
 "The R squared is zero point five five five on the training set, and zero point three five nine on the test set. Remember that test score."],
 CAP1, ["331 111", "0.555", "0.359"],
 [None, {"hl": [3, 4, 5, 6]}, {"hl": [9]}, {"hl": [10], "out": 1}, {"hl": [11, 12], "out": 3}], ch="Part 1: reference", **SIDE)
code("The complete program, part 2: overfit", ["Part two: overfit on purpose.",
 "This helper builds a pipeline around any model. Polynomial features of degree two adds the squares and the products. Then a standard scaler, because we are going to regularize.",
 "First, with a plain linear regression on top.",
 "The model now has sixty-five features.",
 "Its training score went up, to zero point six four seven.",
 "And its test score went down, to zero point two four four. More freedom, a better fit to the training set, and a worse model. That is overfitting, in two numbers."],
 CAP2, ["65", "0.647", "0.244"],
 [None, {"hl": [3, 4, 5, 6, 7]}, {"hl": [8, 9]}, {"hl": [10], "out": 1}, {"hl": [11], "out": 2}, {"hl": [12], "out": 3}], ch="Part 2: overfit", pre=CAP1[:-3], **SIDE)
code("The complete program, part 3: repair", ["Part three: the repair.",
 "The same sixty-five features, with a lasso on top. In a pipeline, the name of a setting is the name of the step, two underscores, and the setting.",
 "Search five values of alpha, with five fold cross validation, on the training set.",
 "The winner is alpha equals three.",
 "The training score is zero point five eight one, and the test score is zero point three four eight. The gap has shrunk, and the test score has recovered from zero point two four four.",
 "And the lasso kept only nineteen of the sixty-five features."],
 ["grid = {\"lasso__alpha\": [0.1, 0.3, 1, 3, 10]}", "search = GridSearchCV(", "    build(Lasso(max_iter=50000)), grid, cv=5)", "search.fit(X_tr, y_tr)", "print(search.best_params_[\"lasso__alpha\"])", "print(round(search.score(X_tr, y_tr), 3))", "print(round(search.score(X_te, y_te), 3))", "best = search.best_estimator_[-1]", "print((best.coef_ != 0).sum())"],
 ["3", "0.581", "0.348", "19"],
 [None, {"hl": [0]}, {"hl": [1, 2, 3]}, {"hl": [4], "out": 1}, {"hl": [5, 6], "out": 3}, {"hl": [7, 8], "out": 4}], ch="Part 3: repair", pre=CAP1[:-3] + CAP2[:-3], **SIDE)
add("table", ["Here are the three models, side by side.",
 "The plain model: ten features, and a test score of zero point three five nine.",
 "The model with sixty-five features and no restraint: the best training score, and by far the worst test score.",
 "The tuned lasso: its test score is back to zero point three four eight, using nineteen features.",
 "And here is the honest conclusion. Regularization repaired the overfitting, but the extra features did not beat the simple model. On this dataset, there was nothing more to find. Knowing when extra complexity doesn't pay is part of the skill."],
 ch="Three models", head="Three models, side by side", cols=["Model", "Features", "Train R²", "Test R²"], widths=[4.4, 2.4, 2.6, 2.6],
 rows=[["Plain linear", "10", "0.555", "0.359"], ["65, no penalty", "65", "0.647", "0.244"], ["65 + tuned lasso", "19 kept", "0.581", "0.348"]])
add("table", ["Here are the key terms from this unit.",
 "Overfitting: learning the noise. A low training error, and a high test error.",
 "Underfitting: a model too simple to learn the pattern.",
 "Bias and variance: the two sources of error behind them.",
 "Regularization: a penalty on large weights.",
 "Ridge shrinks the weights. The lasso sets some to zero.",
 "And a grid search chooses the strength, by cross validation."],
 ch="Key terms from Unit 5", head="Key terms from Unit 5", cols=["Term", "Meaning"], widths=[3.8, 8.4],
 rows=[["Overfitting", "Low training error, high test error"], ["Underfitting", "Too simple: both errors are high"], ["Bias, variance", "Wrong assumptions; sensitivity to the sample"], ["Regularization", "A penalty on large weights"], ["Ridge, lasso", "Shrink weights; set some to zero"], ["Grid search", "Choose settings by cross-validation"]])
add("bullets", ["Here is Unit 5 in four lines.",
 "Compare the training score and the test score. A gap means overfitting.",
 "Complexity trades bias for variance.",
 "Ridge and lasso restrain a flexible model.",
 "And alpha is chosen by cross validation, never on the test set."],
 ch="Unit 5 in four lines", head="Unit 5 in four lines",
 items=["A train-test gap means overfitting", "Complexity trades bias for variance", "Ridge shrinks, lasso selects", "Choose alpha by cross-validation"])
practice("A model has 2,000 features and 300 examples.\nTraining R² = 0.98,   test R² = 0.35\nName the problem, and two things to try.",
 "Overfitting: far more features than examples.\nTry a lasso tuned by grid search, or more data.",
 ["One last question for you.", "A model has two thousand features, and three hundred examples. Its training R squared is zero point nine eight, and its test R squared is zero point three five. Name the problem, and two things to try.",
  "Pause and think.", "It is overfitting.", "The gap is enormous, and there are far more features than examples. Try a lasso, with alpha tuned by a grid search, to cut the features down. And if you can, collect more data. Both attack the variance."], a_at=3)
add("outro", ["That's Unit 5 of Machine Learning Foundations. You can spot overfitting, explain it, and bring it under control.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, in Unit 6, we leave straight lines behind, with decision trees and random forests."], next="Next: Unit 6, Decision Trees and Random Forests")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
