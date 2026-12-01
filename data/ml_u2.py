import numpy as _np
from ml_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="ml_u2", course=COURSE, unit_no=2, unit="Linear Regression", units=UNITS,
 title="Machine Learning Foundations, Unit 2: Linear Regression (Best-Fit Line, MSE, R², scikit-learn)",
 summary="Linear regression is the first real model in machine learning, and the foundation for many others. Learn how a straight line becomes a model with a weight and a bias, how residuals and the mean squared error measure how well it fits, how the best line is found with the least squares formulas and with gradient descent, how the same idea extends to many features and what each coefficient means, and how R-squared and a baseline tell you whether the model is any good on new data. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete scikit-learn program that predicts the progression of a disease from real patient data, compares the model with a baseline, and reads its coefficients. Every program shown has been run, and its real output is on screen.",
 prev="Machine Learning Foundations, Unit 1: How Machines Learn from Data", next="Machine Learning Foundations, Unit 3: Classification and Logistic Regression",
 tags="linear regression, machine learning foundations, linear regression explained, best fit line, least squares, mean squared error, RMSE, MAE, residuals, R squared, multiple linear regression, regression coefficients, scikit-learn LinearRegression, gradient descent, machine learning for beginners, Sigma AI Academy",
 hashtags="#MachineLearning #LinearRegression #AI",
 thumb=("ML FOUNDATIONS  ·  UNIT 2", "LINEAR", "REGRESSION", "best line, MSE, R-squared"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
LIN = ["from sklearn.linear_model import (", "    LinearRegression)"]
D6 = ["import numpy as np", "x = np.array([50, 60, 80, 100, 120, 150])", "y = np.array([150, 190, 230, 300, 330, 420])"]
XS = [50, 60, 80, 100, 120, 150]; YS = [150, 190, 230, 300, 330, 420]
PTS = [dict(p=[a, b]) for a, b in zip(XS, YS)]
_x = _np.array(XS); _y = _np.array(YS); _c = 25.3 - _y
BOWL = "%.1f*x**2 + %.1f*x + %.1f" % (_np.mean(_x ** 2), 2 * _np.mean(_x * _c), _np.mean(_c ** 2))
H8 = ["X = np.array([[50, 30], [60, 5], [80, 20],", "              [100, 12], [120, 25], [150, 8],", "              [70, 40], [90, 2]])", "y = np.array([140, 200, 225, 300,", "              320, 430, 180, 290])"]
CAP1 = ["import numpy as np", "from sklearn.datasets import load_diabetes", "from sklearn.model_selection import (", "    train_test_split)", "data = load_diabetes()", "X, y = data.data, data.target", "X_tr, X_te, y_tr, y_te = train_test_split(", "    X, y, test_size=0.2, random_state=1)", "print(X.shape, len(X_tr), len(X_te))", "print(y[:4])", "print(y.mean().round(1))"]
CAP2 = ["from sklearn.dummy import DummyRegressor"] + LIN + ["def rmse(model):", "    err = y_te - model.predict(X_te)", "    return np.sqrt(np.mean(err ** 2)).round(1)", "base = DummyRegressor().fit(X_tr, y_tr)", "model = LinearRegression().fit(X_tr, y_tr)", "print(\"baseline\", rmse(base))", "print(\"model\", rmse(model))", "print(round(model.score(X_tr, y_tr), 3))", "print(round(model.score(X_te, y_te), 3))"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Machine Learning Foundations, Unit 2: linear regression.",
 "Linear regression predicts a number, by drawing the best straight line through the data. It is the oldest model in machine learning, and still one of the most used. It is also the ideal place to see every part of the workflow in action, because nothing is hidden. You can check every number by hand.",
 "First, the line as a model.",
 "Then how to measure how well a line fits.",
 "You'll find the best line, in two different ways.",
 "You'll extend it from one feature to many.",
 "And you'll judge it, with a score called R squared.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 2: Linear Regression",
 topics=["1  A line as a model", "2  Measuring the fit", "3  Finding the best line", "4  Many features", "5  How good is the model?"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "A Line as a Model", "prediction = weight × feature + bias",
 ["Lesson 1. A line as a model.", "In Unit 1, regression meant predicting a number. The simplest way to do that is with a straight line."], "Lesson 1: A line as a model")
plot("Six houses", ["Here are six houses. The horizontal axis is the size, in square metres. The vertical axis is the price, in thousands.",
 "The points climb from left to right. Bigger houses cost more, and the pattern is close to a straight line.",
 "So let's draw a line through them. This one starts at forty, and rises by two and a half for every square metre.",
 "Now the line can answer questions. A house of ninety square metres is not in the data. Go up from ninety to the line, and read the price: two hundred and sixty-five. That is a prediction."],
 xr=[0, 160, 20], yr=[0, 450, 50], xl=6.6, yl=4.6, xlabel="size (m²)", ylabel="price",
 curves=[dict(f="2.5*x+40", col=4)],
 points=PTS + [dict(p=[90, 265], label="265", dir="UL", col=2)], show0=dict(points=[0, 1, 2, 3, 4, 5]),
 segs=[dict(a=[90, 0], b=[90, 265], col=2)],
 steps=[None, None, {"curves": [0]}, {"segs": [0], "points": [6], "note": "Size 90: about 265"}])
add("big", ["In Math for A I, you wrote a line as w x plus b. In machine learning, we read it like this.",
 "The prediction is the weight, times the feature, plus the bias.",
 "The weight, w, is the slope. Here it is two point five: each extra square metre adds two and a half thousand to the predicted price. The bias, b, is where the line starts, at a size of zero. Together, w and b are the parameters. Training means choosing them."],
 ch="Weight and bias", head="The model: weight and bias", text="prediction  =  w × feature  +  b", sub="w = 2.5: each extra m² adds 2.5 to the price.   b = 40", sc=0.9)
add("bullets", ["Why start with a line?",
 "It is simple. Two numbers describe the whole model.",
 "It is readable. The weight tells you, in plain words, how the feature affects the prediction. Few models are this easy to explain.",
 "It is fast, even on millions of rows.",
 "And it is a building block. The neuron from Math for A I is a linear model, followed by an activation. Understand the line, and you understand the core of a neural network."],
 ch="Why a line?", head="Why start with a line?",
 items=["Simple: two parameters", "Readable: the weight has a meaning", "Fast, even on huge data", "The building block of a neuron"])
worked(1, "predict with a line", "Six houses, with their sizes and prices.\nThe model:  price = 2.5 × size + 40\nPredict each price.\nHow far off is each prediction?", "prediction first, then the error",
 ["Let's work through an example. We have the six houses, and the line: price equals two point five times the size, plus forty.",
  "We'll predict each price, and see how far off each prediction is."])
add("table", ["Step by step.",
 "The first house has a size of fifty. Two point five times fifty is a hundred and twenty-five. Plus forty: a hundred and sixty-five. Its real price is a hundred and fifty. So the model is fifteen too high.",
 "The second house: two point five times sixty, plus forty, is a hundred and ninety. Exactly right.",
 "For the house of a hundred square metres, the model says two hundred and ninety, and the real price is three hundred. Ten too low.",
 "The difference, real price minus prediction, is called the residual. A negative residual means the model guessed too high. A positive one means too low."],
 ch="Step by step", head="Step by step: predictions and residuals", cols=["Size", "2.5 × size + 40", "Real price", "Residual"], widths=[2.2, 4.0, 3.0, 2.8],
 rows=[["50", "165", "150", "-15"], ["60", "190", "190", "0"], ["80", "240", "230", "-10"], ["100", "290", "300", "10"], ["120", "340", "330", "-10"], ["150", "415", "420", "5"]])
code("The program", ["Here is the program.",
 "x holds the sizes, and y holds the prices.",
 "The weight and the bias.",
 "One line of Num pie predicts all six prices at once.",
 "The predictions run from a hundred and sixty-five to four hundred and fifteen.",
 "And the residuals: minus fifteen, zero, minus ten, ten, minus ten, and five."],
 D6 + ["w, b = 2.5, 40", "pred = w * x + b", "print(pred)", "print(y - pred)"], ["[165. 190. 240. 290. 340. 415.]", "[-15.   0. -10.  10. -10.   5.]"],
 [None, {"hl": [1, 2]}, {"hl": [3]}, {"hl": [4]}, {"hl": [5], "out": 1}, {"hl": [6], "out": 2, "note": "Residual = real - predicted"}], ch="The program")
tips(["Result: residuals -15, 0, -10, 10, -10, 5", "Tip: residual = real value - prediction", "Tip: say the weight in words, with its units"],
 ["The result: the residuals are minus fifteen, zero, minus ten, ten, minus ten, and five.",
  "A tip. The residual is the real value minus the prediction. Keep that order, and the signs will make sense.",
  "Another tip. Say the weight in words, with its units. Two and a half thousand per square metre. If the sentence sounds wrong, something is wrong."])
mistakes(["Mixing up the weight and the bias", "Predicting far outside the range of the data", "Reading the bias as a real price for a size of 0"],
 ["Three mistakes to avoid.", "First, mixing up the weight and the bias. The weight multiplies. The bias is added.",
  "Second, predicting far outside the range of the data. This line was fitted to houses from fifty to a hundred and fifty square metres. It knows nothing about a castle.",
  "Third, reading the bias as the real price of a house with zero size. It is only where the line starts."])
practice("A model for taxi fares:\nfare = 1.5 × distance (km) + 3\nWhat fare does it predict for 10 km?\nThe real fare was 20. What is the residual?",
 "Prediction: 1.5 × 10 + 3 = 18\nResidual: 20 - 18 = 2",
 ["Your turn.", "A model for taxi fares says: the fare is one point five times the distance in kilometres, plus three. What fare does it predict for ten kilometres? And the real fare was twenty. What is the residual?", "Pause and think.",
  "The prediction is eighteen, and the residual is two.", "One point five times ten is fifteen, plus three is eighteen. The real fare, twenty, minus the prediction, eighteen, is plus two. The model guessed a little too low."], a_at=3)

# ---------------- Lesson 2
section(2, "Measuring the Fit", "residuals and the mean squared error",
 ["Lesson 2. Measuring the fit.", "Many different lines pass near those six points. To choose between them, we need one number that says how well a line fits."], "Lesson 2: Measuring the fit")
plot("Residuals, in a picture", ["Here are the six houses again, with a new line. This one is too flat, so its misses are easy to see.",
 "Each dashed segment runs straight up or down, from a point to the line. Its length is the size of the residual for that house.",
 "A good line keeps all of these segments short. So we need a way to combine six residuals into one score."],
 xr=[40, 160, 20], yr=[100, 450, 50], xl=6.6, yl=4.6, xlabel="size (m²)", ylabel="price",
 curves=[dict(f="1.5*x+130", col=4)], points=PTS, show0=dict(points=[0, 1, 2, 3, 4, 5], curves=[0]),
 segs=[dict(a=[a, b], b=[a, 1.5 * a + 130], col=2) for a, b in zip(XS, YS)],
 steps=[None, {"segs": [0, 1, 2, 3, 4, 5], "note": "Residuals"}, {"note": "Keep them all short"}])
add("flow", ["Could we simply add up the residuals? No. Negative and positive ones would cancel, and a terrible line could score zero. You met the same problem with the standard deviation, and the fix is the same.",
 "Compute the residual for every example.",
 "Square each one. Now they are all positive, and large misses count much more than small ones.",
 "Take the mean of the squares. That is the mean squared error, or M S E. This is the loss that linear regression minimises.",
 "And for a number in the original units, take the square root. That is the root mean squared error, R M S E. Roughly: the size of a typical miss."],
 ch="The mean squared error", head="The mean squared error", steps=["1. Residuals", "2. Square\neach one", "3. Mean:\nMSE", "4. Root:\nRMSE"], note="RMSE: the size of a typical miss", at=[1, 2, 3, 4, 4])
add("table", ["There are three common error scores for regression.",
 "The M S E is the mean of the squared residuals. It is what the model minimises, but its units are squared, so it is hard to read.",
 "The R M S E is its square root. It is in the units of the label. Here, thousands.",
 "The M A E, the mean absolute error, is the mean of the residuals with their signs removed. It is also in the units of the label, and it is less sensitive to a few large misses.",
 "For all three, smaller is better, and zero is perfect."],
 ch="Three error scores", head="Three error scores", cols=["Score", "How to compute it", "Units"], widths=[2.6, 6.2, 3.4],
 rows=[["MSE", "Mean of the squared residuals", "Squared"], ["RMSE", "Square root of the MSE", "Same as the label"], ["MAE", "Mean of the absolute residuals", "Same as the label"]])
worked(2, "which line fits better?", "Line A:  price = 2.5 × size + 40\nLine B:  price = 3 × size\nCompute the MSE of each line\non the six houses.", "square the residuals, take the mean",
 ["Let's work through an example. We have two candidate lines. Line A is the one we know. Line B says: the price is three times the size, with no bias.",
  "We'll compute the mean squared error of each one, on the six houses."])
add("table", ["Step by step. Line A first.",
 "Its residuals are minus fifteen, zero, minus ten, ten, minus ten, and five.",
 "Squared: two hundred and twenty-five, zero, a hundred, a hundred, a hundred, and twenty-five. They add up to five hundred and fifty.",
 "Divided by six, the M S E of line A is ninety-one point seven. Its square root is nine point six. So line A is typically off by about ten thousand.",
 "Line B has two residuals of minus thirty, on the largest houses. Squared, each one is nine hundred. Its M S E is three hundred and thirty-three.",
 "Line A has the lower error, so line A fits better."],
 ch="Step by step", head="Step by step: square, then average", cols=["Line", "Squared residuals", "Sum", "MSE"], widths=[1.6, 6.0, 2.0, 2.4],
 rows=[["A", "225   0   100   100   100   25", "550", "91.7"], ["B", "0   100   100   0   900   900", "2000", "333.3"]])
code("The program", ["Here is the program.",
 "This function takes a weight and a bias. It computes the six predictions, the six residuals, squares them, and returns the mean.",
 "Line A scores ninety-one point seven. Line B scores three hundred and thirty-three point three.",
 "And the square root for line A is nine point six: the R M S E, in thousands."],
 D6 + ["def mse(w, b):", "    return np.mean((y - (w * x + b)) ** 2)", "print(round(mse(2.5, 40), 1))", "print(round(mse(3.0, 0), 1))", "print(round(np.sqrt(mse(2.5, 40)), 1))"], ["91.7", "333.3", "9.6"],
 [None, {"hl": [3, 4], "note": "MSE of the line  w x + b"}, {"hl": [5, 6], "out": 2, "note": "A: 91.7.   B: 333.3"}, {"hl": [7], "out": 3, "note": "RMSE of line A"}], ch="The program")
tips(["Result: MSE 91.7 for line A, 333.3 for line B", "Tip: report the RMSE. It is in the label's units", "Tip: one big miss can dominate the MSE"],
 ["The result: an M S E of ninety-one point seven for line A, and three hundred and thirty-three point three for line B.",
  "A tip. Report the R M S E to people. It is in the units of the label.",
  "Another tip. Because of the squaring, one big miss can dominate the M S E. Look at the largest residuals before you trust the score."])
mistakes(["Adding residuals without squaring: they cancel", "Comparing an MSE with an RMSE", "Comparing errors across different datasets"],
 ["Three mistakes to avoid.", "First, adding the residuals without squaring them. They cancel.",
  "Second, comparing an M S E with an R M S E. One is the square of the other.",
  "Third, comparing errors across different datasets. An error of ten is small for house prices in thousands, and huge for a temperature."])
practice("A model makes three predictions.\nIts residuals are:  2,  -4,  4\nWhat are the MSE and the RMSE?",
 "MSE = (4 + 16 + 16) / 3 = 12\nRMSE = √12 ≈ 3.5",
 ["Your turn.", "A model makes three predictions. Its residuals are two, minus four, and four. What are the M S E and the R M S E?", "Pause and think.",
  "The M S E is twelve, and the R M S E is about three point five.", "The squares are four, sixteen, and sixteen. They add up to thirty-six. Divided by three, that is twelve. And the square root of twelve is about three point five."], a_at=3)

# ---------------- Lesson 3
section(3, "Finding the Best Line", "least squares, and gradient descent",
 ["Lesson 3. Finding the best line.", "Line A beat line B. But is there a line that beats line A? Training means finding the one line with the lowest mean squared error."], "Lesson 3: Finding the best line")
plot("The error is a bowl", ["Here is the M S E on the six houses, as we change the weight. The bias is held fixed.",
 "It is a bowl, like the loss curves in Math for A I. With a weight of two, the line is too flat, and the error is large.",
 "With a weight of three point two, the line is too steep. The error is large again.",
 "The best weight sits at the bottom of the bowl: about two point six. Training is the search for that point. And for a linear model, the bowl has exactly one bottom, so the search cannot get stuck."],
 xr=[1.8, 3.4, 0.2], yr=[0, 4000, 1000], xl=6.6, yl=4.4, xlabel="weight w", ylabel="MSE",
 curves=[dict(f=BOWL, col=1, dom=[1.99, 3.22])],
 points=[dict(p=[2.0, 9900 * 4 + 2 * float(_np.mean(_x * _c)) * 2 + float(_np.mean(_c ** 2))], label="too flat", dir="R", col=4), dict(p=[3.2, 9900 * 10.24 + 2 * float(_np.mean(_x * _c)) * 3.2 + float(_np.mean(_c ** 2))], label="too steep", dir="L", col=4), dict(p=[2.62, 63], col=2)],
 steps=[{"curves": [0]}, {"points": [0]}, {"points": [1]}, {"points": [2], "note": "Best: w = 2.62"}])
add("table", ["There are two ways to reach the bottom.",
 "The first is a formula. For a straight line, calculus gives the exact answer in one step. It is called least squares, because it gives the smallest sum of squared residuals.",
 "The second is gradient descent, from Math for A I. Start anywhere, and walk downhill, a small step at a time.",
 "For linear regression, both arrive at the same line. Scikit learn uses the exact method. Gradient descent matters because it also works for models that have no formula, such as neural networks."],
 ch="Two ways to the bottom", head="Two ways to the bottom of the bowl", cols=["", "Least squares", "Gradient descent"], widths=[2.8, 4.6, 4.8],
 rows=[["How", "One exact formula", "Many small steps downhill"], ["Works for", "Linear models", "Almost any model"], ["Result here", "The best line", "The same line"]])
add("big", ["Here are the least squares formulas for one feature. They use ideas from the statistics unit.",
 "For the weight: take each point's distance from the mean of x, times its distance from the mean of y. Add those products up. Then divide by the sum of the squared distances in x.",
 "For the bias: the mean of y, minus the weight times the mean of x. That makes the line pass exactly through the point of averages."],
 ch="The formulas", head="Least squares: the formulas", text="w  =  Σ (x - x̄)(y - ȳ)  /  Σ (x - x̄)²\nb  =  ȳ  -  w × x̄", sub="x̄, ȳ: the means of x and y", sc=0.85)
worked(3, "fit a line by hand", "Four data points:\nx = 1, 2, 3, 4   and   y = 3, 5, 6, 10\nFind the best line,  y = w x + b,\nwith the least squares formulas.", "distances from the means, products, divide",
 ["Let's work through an example, small enough to do by hand. There are four points. x is one, two, three, four. y is three, five, six, ten.",
  "We'll find the best line with the least squares formulas."])
add("table", ["Step by step. The mean of x is two point five, and the mean of y is six.",
 "Subtract the means. For x, the distances are minus one point five, minus zero point five, zero point five, and one point five. For y: minus three, minus one, zero, and four.",
 "Multiply each pair: four point five, zero point five, zero, and six. They add up to eleven.",
 "Square the distances in x: two point two five, zero point two five, zero point two five, and two point two five. They add up to five.",
 "The weight is eleven divided by five: two point two.",
 "And the bias is six, minus two point two times two point five. That is zero point five. The best line is y equals two point two x, plus zero point five."],
 ch="Step by step", head="Step by step: least squares by hand", cols=["x - x̄", "y - ȳ", "Product", "(x - x̄)²"], widths=[2.8, 2.8, 3.0, 3.0],
 rows=[["-1.5", "-3", "4.5", "2.25"], ["-0.5", "-1", "0.5", "0.25"], ["0.5", "0", "0", "0.25"], ["1.5", "4", "6", "2.25"], ["Sum", "", "11", "5"]])
code("The program", ["Here is the same calculation in Num pie.",
 "The distances from the two means.",
 "The weight: the sum of the products, divided by the sum of the squares.",
 "The bias, from the two means.",
 "Two point two, and zero point five. The same as by hand."],
 ["import numpy as np", "x = np.array([1, 2, 3, 4])", "y = np.array([3, 5, 6, 10])", "dx = x - x.mean()", "dy = y - y.mean()", "w = (dx * dy).sum() / (dx ** 2).sum()", "b = y.mean() - w * x.mean()", "print(w, b)"], ["2.2 0.5"],
 [None, {"hl": [3, 4]}, {"hl": [5], "note": "w = 11 / 5"}, {"hl": [6], "note": "b = 6 - 2.2 × 2.5"}, {"hl": [7], "out": 1}], ch="The program")
code("The same, in scikit-learn", ["In practice, scikit learn does this for you. Let's fit the six houses.",
 "The model is called linear regression. One detail: scikit learn expects the features as a table, with one column per feature. Reshape turns our list of sizes into a table with one column.",
 "Fit finds the best weight and bias.",
 "The weight is stored in coef, with an underscore at the end. It is two point six two. The bias is stored in intercept: twenty-five point three. So the best line is a little steeper than our line A, and starts lower.",
 "And predict gives the price of a ninety square metre house: two hundred and sixty-one point three."],
 D6 + LIN + ["X = x.reshape(-1, 1)", "model = LinearRegression().fit(X, y)", "print(model.coef_.round(2))", "print(round(model.intercept_, 1))", "print(model.predict([[90]]).round(1))"], ["[2.62]", "25.3", "[261.3]"],
 [None, {"hl": [3, 4, 5]}, {"hl": [6]}, {"hl": [7, 8], "out": 2, "note": "w = 2.62,  b = 25.3"}, {"hl": [9], "out": 3, "note": "Size 90: 261.3"}], ch="In scikit-learn", **SIDE)
tips(["Result: y = 2.2x + 0.5.  Houses: 2.62 and 25.3", "Tip: the best line passes through (x̄, ȳ)", "Tip: X must be a table: rows and columns"],
 ["The result: by hand, the line is y equals two point two x plus zero point five. For the houses, the weight is two point six two, and the bias is twenty-five point three.",
  "A tip. The best line always passes through the point of averages. That is a quick check.",
  "Another tip. In scikit learn, X must be a table, with rows and columns, even when there is only one feature."])
mistakes(["Passing a flat list as X: reshape it to one column", "Forgetting to subtract the means in the formulas", "Thinking gradient descent finds a different line"],
 ["Three mistakes to avoid.", "First, passing a flat list as X. Reshape it into one column.",
  "Second, forgetting to subtract the means in the formulas.",
  "Third, thinking that gradient descent finds a different line. For linear regression, it reaches the same one."])
practice("Three points:  (1, 2),  (2, 4),  (3, 6)\nWhat are the best weight and bias?\nWhat is the MSE of that line?",
 "w = 2,  b = 0:   y = 2x\nThe line passes through all three points: MSE = 0",
 ["Your turn.", "There are three points: one, two. Two, four. And three, six. What are the best weight and bias? And what is the M S E of that line?", "Pause and think.",
  "The weight is two, and the bias is zero. The M S E is zero.", "Every y is exactly twice its x. So the line y equals two x passes through all three points. Every residual is zero, and no line can do better than that."], a_at=3)

# ---------------- Lesson 4
section(4, "Many Features", "one weight per feature",
 ["Lesson 4. Many features.", "A price depends on more than the size. Linear regression handles extra features without any new ideas."], "Lesson 4: Many features")
add("big", ["With several features, each one gets its own weight.",
 "The prediction is the first weight times the first feature, plus the second weight times the second feature, and so on, plus one bias.",
 "That is a weighted sum: the dot product from Math for A I. With two features, the model is no longer a line, but a flat plane. With more, we can't draw it. The arithmetic stays the same."],
 ch="One weight per feature", head="One weight per feature", text="prediction  =  w₁ x₁  +  w₂ x₂  +  ...  +  b", sub="a dot product, plus a bias", sc=0.9)
add("bullets", ["The weights are now called coefficients, and reading them takes a little care.",
 "A coefficient says how much the prediction changes when its feature goes up by one, while all the other features stay the same.",
 "Its sign gives the direction. A negative coefficient means: more of this feature lowers the prediction.",
 "Its size depends on the units of the feature. A coefficient for a size in square metres cannot be compared with one for an age in years. To compare them, standardise the features first.",
 "And when two features move together, such as size and number of rooms, the model can split the credit between them in strange ways. Read coefficients as hints, not as proof."],
 ch="Reading coefficients", head="Reading the coefficients",
 items=["Effect of +1, with the other features fixed", "Sign: the direction of the effect", "Size: depends on the feature's units", "Correlated features share the credit"])
worked(4, "two features: size and age", "Eight houses: size, age and price.\nFit a linear model with both features.\nWhat does each coefficient mean?\nPredict a 100 m² house that is 10 years old.", "fit, read the coefficients, predict",
 ["Let's work through an example. We have eight houses, with two features: the size, and the age in years.",
  "We'll fit a linear model, read each coefficient, and predict the price of a house of a hundred square metres that is ten years old."])
code("The program", ["Here is the program. With eight points and two features, we let scikit learn find the weights.",
 "Each row of X is one house: its size, and its age.",
 "y holds the eight prices.",
 "Fit, exactly as before.",
 "There are two coefficients. Two point five five for the size, and minus one point five six for the age. The bias is fifty-eight point seven.",
 "And the prediction for our house is two hundred and ninety-eight point two."],
 ["import numpy as np"] + LIN + H8 + ["model = LinearRegression().fit(X, y)", "print(model.coef_.round(2))", "print(round(model.intercept_, 1))", "print(model.predict([[100, 10]]).round(1))"], ["[ 2.55 -1.56]", "58.7", "[298.2]"],
 [None, {"hl": [3, 4, 5]}, {"hl": [6, 7]}, {"hl": [8]}, {"hl": [9, 10], "out": 2}, {"hl": [11], "out": 3}], ch="The program", **SIDE)
add("table", ["Step by step. Let's read that output.",
 "The coefficient for the size is two point five five. Each extra square metre adds about two and a half thousand, for houses of the same age.",
 "The coefficient for the age is minus one point five six. Each extra year takes off about one and a half thousand, for houses of the same size.",
 "Now the prediction, by hand. Two point five five times a hundred is two hundred and fifty-five.",
 "Minus one point five six times ten is minus fifteen point six.",
 "Add the bias, fifty-eight point seven. The total is about two hundred and ninety-eight. The program printed two ninety-eight point two, because it keeps more decimals."],
 ch="Step by step", head="Step by step: the prediction by hand", cols=["Part", "Calculation", "Result"], widths=[3.4, 5.4, 3.4],
 rows=[["Size", "2.55 × 100", "255"], ["Age", "-1.56 × 10", "-15.6"], ["Bias", "58.7", "58.7"], ["Prediction", "255 - 15.6 + 58.7", "≈ 298"]])
tips(["Result: price = 2.55 × size - 1.56 × age + 58.7", "Tip: always add 'with the other features fixed'", "Tip: standardise first to compare coefficients"],
 ["The result: the price is two point five five times the size, minus one point five six times the age, plus fifty-eight point seven.",
  "A tip. When you explain a coefficient, always add: with the other features fixed.",
  "Another tip. To compare the importance of features, standardise them first. Then every coefficient is measured per standard deviation."])
mistakes(["Comparing coefficients across different units", "Reading a coefficient as cause and effect", "Giving predict a flat list: it needs a table"],
 ["Three mistakes to avoid.", "First, comparing the coefficients of features in different units.",
  "Second, reading a coefficient as cause and effect. It is a pattern in the data. Remember: correlation is not causation.",
  "Third, giving predict a flat list. It needs a table: a list of rows, even for one house."])
practice("A model:  salary = 2 × years + 5 × degree + 30\n(in thousands;  degree is 1 or 0)\nPredict the salary for 10 years, with a degree.\nWhat does the 5 mean?",
 "2 × 10 + 5 × 1 + 30 = 55\nA degree adds 5, for the same years of experience.",
 ["Your turn.", "A model says: the salary, in thousands, is two times the years of experience, plus five times degree, plus thirty. Degree is one or zero. Predict the salary for ten years of experience, with a degree. And what does the five mean?", "Pause and think.",
  "Fifty-five thousand. And the five is the effect of a degree.", "Twenty, plus five, plus thirty, is fifty-five. The coefficient five says that, for the same years of experience, a degree goes with five thousand more."], a_at=3)

# ---------------- Lesson 5
section(5, "How Good Is the Model?", "R squared, and the baseline",
 ["Lesson 5. How good is the model?", "An R M S E of nine point six. Is that good? Unit 1 taught you the right question: compared to what?"], "Lesson 5: How good is the model?")
add("bullets", ["For regression, the baseline is: always predict the mean of the labels.",
 "The baseline has an error too. Its mean squared error is simply the variance of the labels, from the statistics unit.",
 "A score called R squared compares the model's error with the baseline's error.",
 "It is one, minus the model's sum of squared errors, divided by the baseline's sum of squared errors.",
 "You can read it as: the fraction of the variation in the label that the model explains."],
 ch="Compared to the mean", head="Compared to what? The mean",
 items=["Baseline: always predict the mean", "Its error: the variance of the labels", "R²  =  1  -  model error / baseline error", "The share of the variation explained"])
add("table", ["Here is how to read R squared.",
 "One means every prediction is exact. The model's error is zero.",
 "Zero means the model is no better than always predicting the mean. It has learned nothing useful.",
 "A value in between, say zero point seven, means the model removes seventy percent of the baseline's squared error.",
 "And yes, it can be negative: the model is worse than the mean. On a test set, that happens more often than you'd think. In scikit learn, the score method of every regression model returns R squared."],
 ch="Reading R squared", head="Reading R²", cols=["R²", "Meaning"], widths=[3.0, 9.2],
 rows=[["1", "Perfect predictions"], ["0.7", "Removes 70% of the baseline's error"], ["0", "No better than predicting the mean"], ["Below 0", "Worse than predicting the mean"]])
worked(5, "compute R squared", "Four real values:   10, 20, 30, 40\nFour predictions:   12, 18, 33, 37\nCompute R².", "model error, baseline error, 1 minus the ratio",
 ["Let's work through an example. The four real values are ten, twenty, thirty, and forty. A model predicted twelve, eighteen, thirty-three, and thirty-seven.",
  "We'll compute R squared."])
add("table", ["Step by step.",
 "The model's residuals are minus two, two, minus three, and three. Their squares are four, four, nine, and nine. They add up to twenty-six.",
 "The baseline predicts the mean, twenty-five, every time. Its residuals are minus fifteen, minus five, five, and fifteen. Their squares add up to five hundred.",
 "The ratio is twenty-six over five hundred: zero point zero five two.",
 "One minus that is zero point nine four eight. The model explains about ninety-five percent of the variation."],
 ch="Step by step", head="Step by step: model against the mean", cols=["Quantity", "Squares", "Sum"], widths=[4.0, 5.4, 2.8],
 rows=[["Model error", "4   4   9   9", "26"], ["Baseline error", "225   25   25   225", "500"], ["Ratio", "26 / 500", "0.052"], ["R²", "1 - 0.052", "0.948"]])
code("The program", ["Here is the program.",
 "The real values, and the predictions.",
 "The model's sum of squared errors.",
 "The baseline's sum of squared errors: the distances from the mean, squared and added.",
 "Twenty-six, and five hundred. And R squared is zero point nine four eight."],
 ["import numpy as np", "y = np.array([10, 20, 30, 40])", "pred = np.array([12, 18, 33, 37])", "sse = ((y - pred) ** 2).sum()", "sst = ((y - y.mean()) ** 2).sum()", "print(sse, sst)", "print(1 - sse / sst)"], ["26 500.0", "0.948"],
 [None, {"hl": [1, 2]}, {"hl": [3], "note": "The model's squared error"}, {"hl": [4], "note": "The baseline's squared error"}, {"hl": [5, 6], "out": 2, "note": "R² = 0.948"}], ch="The program")
tips(["Result: R² = 0.948", "Tip: report R² and the RMSE together", "Tip: measure both on the test set"],
 ["The result: R squared is zero point nine four eight.",
  "A tip. Report R squared and the R M S E together. One says how much better than the baseline. The other says how large a typical miss is.",
  "Another tip. Measure both on the test set. On the training set, R squared is always flattering."])
mistakes(["Trusting R² measured on the training data", "Thinking a high R² means the model is correct", "Calling a negative R² impossible"],
 ["Three mistakes to avoid.", "First, trusting an R squared measured on the training data.",
  "Second, thinking that a high R squared means the model is correct. A straight line can score well on data that is clearly curved. Plot the residuals.",
  "Third, calling a negative R squared impossible. It means the model is worse than the mean."])
practice("On a test set, the baseline's squared error is 1,000.\nModel A's squared error is 250.\nModel B's squared error is 1,200.\nWhat is R² for each model?",
 "A:  1 - 250 / 1000 = 0.75\nB:  1 - 1200 / 1000 = -0.2   (worse than the mean)",
 ["Your turn.", "On a test set, the baseline's squared error is one thousand. Model A's squared error is two hundred and fifty. Model B's is one thousand two hundred. What is R squared for each model?", "Pause and think.",
  "Zero point seven five for model A, and minus zero point two for model B.", "Model A removes three quarters of the baseline's error. Model B makes larger errors than simply predicting the mean. So its R squared is negative, and it should be thrown away."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 2 together with one complete program.", "It predicts how a disease will progress, from real patient data, and follows the workflow from Unit 1."],
 ch="Putting Unit 2 together: predict disease progression", tag="Putting Unit 2 together", color="#ffd166", title="Predict Disease Progression", sub="real data, a baseline, and an honest score")
add("flow", ["Here is the problem. Scikit learn includes data on four hundred and forty-two diabetes patients. For each one, there are ten features: age, sex, body mass index, blood pressure, and six blood measurements. The label is a number that measures how far the disease has progressed, one year later.",
 "Step one. Load the data, and split it. Lesson 1 of the last unit.",
 "Step two. Fit a baseline that always predicts the mean, and a linear regression with all ten features. Lessons 3 and 4.",
 "Step three. Compare their errors on the test set, with the R M S E and R squared. Lessons 2 and 5.",
 "Step four. Look at some predictions, and read the largest coefficients."],
 ch="The plan", head="The plan: 442 patients, 10 features", steps=["1. Load\nand split", "2. Baseline\nand model", "3. RMSE\nand R²", "4. Predictions,\ncoefficients"], note="Label: disease progression after one year", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: data", ["Part one: the data.",
 "Load it, and take X and y.",
 "Hold out twenty percent as the test set. We are not going to tune any settings, so this time we don't need a validation set.",
 "There are four hundred and forty-two patients and ten features. Three hundred and fifty-three patients are for training, and eighty-nine for testing.",
 "The first four labels are a hundred and fifty-one, seventy-five, a hundred and forty-one, and two hundred and six. The mean of all the labels is a hundred and fifty-two."],
 CAP1, ["(442, 10) 353 89", "[151.  75. 141. 206.]", "152.1"],
 [None, {"hl": [4, 5]}, {"hl": [6, 7]}, {"hl": [8], "out": 1}, {"hl": [9, 10], "out": 3}], ch="Part 1: data", **SIDE)
code("The complete program, part 2: fit and score", ["Part two: fit, and score.",
 "This small function computes the R M S E of any model on the test set.",
 "The baseline is scikit learn's dummy regressor. It always predicts the mean of the training labels. The model is a linear regression.",
 "The baseline is typically off by seventy-three point three. The model is typically off by fifty-four point seven. So the ten features cut the typical error by a quarter.",
 "On the training set, R squared is zero point five three.",
 "On the test set, it is zero point four four. That is the honest number. The model explains a little under half of the variation between patients."],
 CAP2, ["baseline 73.3", "model 54.7", "0.533", "0.438"],
 [None, {"hl": [3, 4, 5]}, {"hl": [6, 7]}, {"hl": [8, 9], "out": 2}, {"hl": [10], "out": 3}, {"hl": [11], "out": 4}], ch="Part 2: fit and score", pre=CAP1[:-3], **SIDE)
code("The complete program, part 3: look inside", ["Part three: look inside the model.",
 "For the first three test patients, it predicts a hundred and nineteen, a hundred and eleven, and a hundred and eighty-five.",
 "The real values were seventy-eight, a hundred and fifty-two, and two hundred. The predictions go in the right direction, and they are off by forty, forty, and fifteen. That is what an R M S E of fifty-five looks like.",
 "Then the three coefficients that are largest in size. In this dataset, the features were standardised in advance, so we may compare them.",
 "They are s five and s one, two of the blood measurements, and b m i, the body mass index. A higher body mass index goes with faster progression. Notice that s one is negative and s five is positive. Those two blood measurements are correlated, so the model splits the credit between them. Read them with care."],
 ["print(model.predict(X_te[:3]).round())", "print(y_te[:3])", "top = np.argsort(-np.abs(model.coef_))[:3]", "for i in top:", "    print(data.feature_names[i],", "          model.coef_[i].round())"],
 ["[119. 111. 185.]", "[ 78. 152. 200.]", "s5 665.0", "s1 -581.0", "bmi 529.0"],
 [None, {"hl": [0], "out": 1}, {"hl": [1], "out": 2}, {"hl": [2, 3, 4, 5]}, {"hl": [4, 5], "out": 5}], ch="Part 3: look inside", pre=CAP1[:-3] + CAP2[:-4], **SIDE)
add("bullets", ["What did we learn from this model?",
 "It beats the baseline clearly: a typical error of fifty-five, against seventy-three.",
 "But an R squared of zero point four four says that more than half of the variation is still unexplained. Predicting a disease a year ahead is hard, and ten measurements don't tell the whole story.",
 "That is a real result, and an honest one. Not every problem has a ninety-nine percent answer.",
 "And the model is readable. A doctor can look at the coefficients, and see what it relies on. That is the great strength of linear regression."],
 ch="What we learned", head="What we learned from the model",
 items=["RMSE 54.7, against a baseline of 73.3", "R² 0.44 on the test set: under half explained", "An honest, modest result", "Readable: the coefficients can be checked"])
add("table", ["Here are the key terms from this unit.",
 "Linear regression predicts a number with a weighted sum of the features, plus a bias.",
 "A residual is the real value minus the prediction.",
 "The M S E is the mean of the squared residuals, and the R M S E is its square root.",
 "Least squares is the method that finds the line with the smallest squared error.",
 "A coefficient is the weight of one feature.",
 "And R squared compares the model with always predicting the mean."],
 ch="Key terms from Unit 2", head="Key terms from Unit 2", cols=["Term", "Meaning"], widths=[3.8, 8.4],
 rows=[["Linear regression", "Weighted sum of the features, plus a bias"], ["Residual", "Real value - prediction"], ["MSE, RMSE", "Mean squared error; its square root"], ["Least squares", "Finds the smallest squared error"], ["Coefficient", "The weight of one feature"], ["R²", "1 - model error / baseline error"]])
add("bullets", ["Here is Unit 2 in four lines.",
 "The model is a weighted sum: w times x, plus b.",
 "The loss is the mean squared error.",
 "The best weights come from least squares, or from gradient descent.",
 "And the model is judged on a test set, with the R M S E and R squared."],
 ch="Unit 2 in four lines", head="Unit 2 in four lines",
 items=["Model:  w · x + b", "Loss: mean squared error", "Fit: least squares, or gradient descent", "Judge: RMSE and R², on the test set"])
practice("A model predicts exam scores.\nOn the test set:  RMSE = 8 points,  R² = 0.60\nThe baseline's RMSE is 12.6 points.\nDescribe the model in one sentence.",
 "Typically off by 8 points, not 12.6,\nand it explains 60% of the variation in scores.",
 ["One last question for you.", "A model predicts exam scores. On the test set, its R M S E is eight points, and its R squared is zero point six. The baseline's R M S E is twelve point six. Describe the model in one sentence.",
  "Pause and think.", "It is typically off by eight points, where the baseline is off by twelve point six, and it explains sixty percent of the variation in scores.", "That one sentence has everything: the size of a typical miss, the comparison with the baseline, and the share explained. It is how a careful engineer reports a regression model."], a_at=3)
add("outro", ["That's Unit 2 of Machine Learning Foundations. You can fit a line, measure it, and say honestly how good it is.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, in Unit 3, we move from predicting numbers to predicting categories, with logistic regression."], next="Next: Unit 3, Classification and Logistic Regression")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
