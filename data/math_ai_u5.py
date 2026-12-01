from math_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="math_ai_u5", course=COURSE, unit_no=5, unit="Gradients and Gradient Descent", units=UNITS,
 title="Math for AI, Unit 5: Gradients and Gradient Descent (Partial Derivatives, Learning Rate, Batches)",
 summary="Gradient descent is the algorithm that trains almost every AI model. Learn what a partial derivative is, how the partial derivatives of a function form its gradient, why the gradient points uphill and its opposite points downhill, how gradient descent turns that into a training loop, how the learning rate makes it crawl, converge or blow up, how to compute the gradient of a loss for a model with a weight and a bias, and why real training uses mini-batches and epochs. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete Python program that fits a line to data by gradient descent. Every program shown has been run, and its real output is on screen.",
 prev="Math for AI, Unit 4: Derivatives and Slopes", next="Math for AI, Unit 6: Probability",
 tags="math for AI, gradient descent explained, gradient, partial derivatives, learning rate, mini-batch gradient descent, stochastic gradient descent, epoch, batch size, loss function, mean squared error, linear regression from scratch, training a model, math for machine learning, Sigma AI Academy",
 hashtags="#MathForAI #GradientDescent #AI",
 thumb=("MATH FOR AI  ·  UNIT 5", "GRADIENT", "DESCENT", "how every AI model learns"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)
BOWL = ["import numpy as np", "def f(p):", "    return p[0] ** 2 + 4 * p[1] ** 2", "def grad(p):", "    return np.array([2 * p[0], 8 * p[1]])"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Math for A I, Unit 5: gradients and gradient descent.",
 "In Unit 4, a model with a single weight followed the slope of its loss, and found the right answer. But a real model has millions of weights, and a slope is just one number. We need a slope with one entry for every weight. That object is called the gradient, and following it downhill is how almost every A I model in the world is trained.",
 "First, you'll take derivatives of functions with several inputs.",
 "Then you'll collect those derivatives into a vector: the gradient.",
 "You'll turn it into an algorithm, gradient descent, and see what the learning rate does.",
 "You'll compute the gradient of a loss, for a model with a weight and a bias.",
 "And you'll see why real training uses small batches of data.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 5: Gradients and Gradient Descent",
 topics=["1  Partial derivatives", "2  The gradient", "3  Gradient descent", "4  The gradient of a loss", "5  Batches and epochs"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Partial Derivatives", "one input at a time",
 ["Lesson 1. Partial derivatives.", "A loss depends on many weights at once. So we need derivatives of functions with more than one input."], "Lesson 1: Partial derivatives")
add("bullets", ["Here is a function with two inputs: f of x and y equals x squared, plus three x y.",
 "Its value depends on both inputs. At x equals one and y equals two, it is one, plus six: seven.",
 "Now there are two questions to ask. If x changes a little, while y stays fixed, how much does f change?",
 "And if y changes a little, while x stays fixed, how much does f change?",
 "Each answer is called a partial derivative. There is one for each input."],
 ch="A function of two inputs", head="A function of two inputs",
 items=["f(x, y) = x² + 3xy.     f(1, 2) = 1 + 6 = 7", "Change x a little, hold y fixed", "Change y a little, hold x fixed", "Two inputs: two partial derivatives"])
add("table", ["The rule is simple: treat every other input as if it were a plain number, and use the rules from Unit 4.",
 "For the partial derivative with respect to x, y is a constant. x squared gives two x. And three x y gives three y, just as three x times five would give fifteen.",
 "For the partial derivative with respect to y, x is a constant. x squared has no y in it, so it gives zero. And three x y gives three x.",
 "At the point one, two, the first is two plus six: eight. The second is three.",
 "The curly d is the symbol for a partial derivative. Read it as: the partial of f with respect to x."],
 ch="Hold the others fixed", head="Hold the other input fixed", cols=["Derivative", "Treat as constant", "Result", "At (1, 2)"], widths=[2.8, 3.4, 3.2, 2.4],
 rows=[["∂f/∂x", "y", "2x + 3y", "8"], ["∂f/∂y", "x", "3x", "3"]])
code("Checking with tiny steps", ["We can check both with tiny steps, exactly as in Unit 4.",
 "Here is the function.",
 "For the partial with respect to x, nudge only x, and leave y at two. The result is eight.",
 "For the partial with respect to y, nudge only y, and leave x at one. The result is three.",
 "Both match the rules. A partial derivative is an ordinary derivative, with the other inputs frozen."],
 ["def f(x, y):", "    return x ** 2 + 3 * x * y", "", "h = 0.0001", "dx = (f(1 + h, 2) - f(1, 2)) / h", "dy = (f(1, 2 + h) - f(1, 2)) / h", "print(round(dx, 2), round(dy, 2))"], ["8.0 3.0"],
 [None, {"hl": [0, 1]}, {"hl": [4], "note": "Nudge x only"}, {"hl": [5], "note": "Nudge y only"}, {"hl": [6], "out": 1, "note": "∂f/∂x = 8,  ∂f/∂y = 3"}], ch="In Python")
add("bullets", ["Why does A I care?",
 "The loss of a model is a function of all its weights. A small network has thousands of inputs to its loss. A large language model has billions.",
 "Each weight has its own partial derivative: how the loss changes when that one weight moves, and all the others stay still.",
 "A positive partial says: lower this weight. A negative one says: raise it. A large one says: this weight matters a lot right now.",
 "So the partial derivatives are a set of instructions, one for each weight."],
 ch="Why AI cares", head="One partial derivative for each weight",
 items=["The loss is a function of every weight", "∂L/∂w: move one weight, freeze the rest", "Positive: lower it.  Negative: raise it", "A set of instructions, one per weight"])
worked(1, "two partial derivatives", "f(x, y) = x²y\nFind ∂f/∂x and ∂f/∂y.\nEvaluate both at the point (3, 2).", "freeze one input, then the other",
 ["Let's work through an example. The function is x squared, times y.",
  "We'll find both partial derivatives, and evaluate them at the point three, two."])
add("table", ["Take the inputs one at a time.",
 "With respect to x, y is a constant multiplier. x squared gives two x, so the result is two x y. At three, two, that is twelve.",
 "With respect to y, x squared is the constant multiplier. The derivative of y is one, so the result is x squared. At three, two, that is nine.",
 "So near this point, a small change in x moves f twelve times as much. A small change in y moves it nine times as much."],
 ch="Step by step", head="Step by step: one input at a time", cols=["Derivative", "Constant", "Formula", "At (3, 2)"], widths=[2.8, 2.8, 3.2, 3.0],
 rows=[["∂f/∂x", "y", "2xy", "2 × 3 × 2 = 12"], ["∂f/∂y", "x²", "x²", "3² = 9"]])
code("The program", ["Here is a check in Python.",
 "The function, and its value at three, two: eighteen.",
 "A tiny step in x, for the first partial derivative.",
 "And a tiny step in y, for the second. Twelve, and nine. Both match."],
 ["def f(x, y):", "    return x ** 2 * y", "", "h = 0.0001", "print(f(3, 2))", "dx = (f(3 + h, 2) - f(3, 2)) / h", "dy = (f(3, 2 + h) - f(3, 2)) / h", "print(round(dx, 2), round(dy, 2))"], ["18", "12.0 9.0"],
 [None, {"hl": [0, 1, 4], "out": 1}, {"hl": [5], "note": "∂f/∂x: nudge x"}, {"hl": [6, 7], "out": 2, "note": "∂f/∂x = 12,  ∂f/∂y = 9"}], ch="The program")
tips(["Result: ∂f/∂x = 2xy = 12, and ∂f/∂y = x² = 9", "Tip: cover the other letters with your hand: they are numbers", "Tip: a term without the variable gives 0"],
 ["The result: the partial with respect to x is two x y, which is twelve. The partial with respect to y is x squared, which is nine.",
  "A tip. Imagine covering the other letters with your hand. They are just numbers.",
  "Another tip. A term that does not contain the variable gives zero."])
mistakes(["Differentiating every letter at once", "Dropping a constant multiplier, such as the y in x²y", "Giving one answer: there is one per input"],
 ["Three mistakes to avoid.", "First, differentiating every letter at once. Only one input moves at a time.",
  "Second, dropping a constant multiplier. In x squared y, the y stays when you differentiate with respect to x.",
  "Third, giving a single answer. A function of two inputs has two partial derivatives."])
practice("f(x, y) = 5x + y²\nWhat are ∂f/∂x and ∂f/∂y\nat the point (1, 3)?",
 "∂f/∂x = 5   and   ∂f/∂y = 2y = 6",
 ["Your turn.", "f of x and y is five x, plus y squared. What are the two partial derivatives, at the point one, three?", "Pause and think.",
  "Five, and six.", "With respect to x, five x gives five, and y squared gives zero. With respect to y, y squared gives two y, which is six."], a_at=3)

# ---------------- Lesson 2
section(2, "The Gradient", "all the partial derivatives, in one vector",
 ["Lesson 2. The gradient.", "Put the partial derivatives side by side, and something useful appears: a direction."], "Lesson 2: The gradient")
add("big", ["The gradient of a function is the vector of all its partial derivatives.",
 "It is written with an upside-down triangle, called nabla. For a function of x and y, it has two entries: the partial with respect to x, and the partial with respect to y.",
 "For a loss with a million weights, the gradient has a million entries. It always has the same shape as the weights themselves."],
 ch="The definition", head="The gradient", text="∇f  =  [ ∂f/∂x ,  ∂f/∂y ]", sub="One entry for each input. The same shape as the inputs.", sc=1.0)
plot("The gradient points uphill", ["Take the function x squared plus y squared. It is a bowl, with its lowest point at the origin. Its gradient is two x, two y. We'll draw each gradient as an arrow, at half of its length.",
 "At the point two, one, the gradient is four, two. The arrow points right and up: directly away from the bottom of the bowl.",
 "At minus one, two, it points left and up. Again, away from the bottom.",
 "At minus two, minus two, it points down and to the left. And at one, minus one, the arrow is shorter, because the bowl is less steep close to the bottom.",
 "Everywhere, the gradient points in the direction of steepest climb. So the opposite direction is the steepest way down."],
 xr=[-5, 5, 1], yr=[-5, 5, 1], xl=5.6, yl=5.6, xlabel="x", ylabel="y",
 points=[dict(p=[0, 0], label="minimum", dir="UL", col=1)],
 vecs=[dict(a=[2, 1], b=[4, 2], label="at (2, 1)", dir="U", col=2), dict(a=[-1, 2], b=[-2, 4], label="at (-1, 2)", dir="L", col=2), dict(a=[-2, -2], b=[-4, -4], label="at (-2, -2)", dir="R", col=2), dict(a=[1, -1], b=[2, -2], label="at (1, -1)", dir="R", col=4)], show0=dict(points=[0]),
 steps=[None, {"vecs": [0]}, {"vecs": [1]}, {"vecs": [2, 3]}, {"note": "∇f points uphill"}])
code("A gradient in NumPy", ["In Num pie, a gradient is just an array.",
 "The point is three, four.",
 "For x squared plus y squared, the gradient is two times the point: six, eight.",
 "Its length, from Unit 2, is ten. The length of the gradient tells you how steep the surface is at that point.",
 "At the bottom of the bowl, the gradient is zero, zero. Flat in every direction."],
 ["import numpy as np", "p = np.array([3.0, 4.0])", "grad = 2 * p", "print(grad, np.linalg.norm(grad))", "print(2 * np.array([0.0, 0.0]))"], ["[6. 8.] 10.0", "[0. 0.]"],
 [None, {"hl": [1]}, {"hl": [2, 3], "out": 1, "note": "∇f = [2x, 2y]"}, {"hl": [3], "out": 1, "note": "Length = steepness"}, {"hl": [4], "out": 2, "note": "At the minimum: all zeros"}], ch="In NumPy")
add("bullets", ["Here is what the gradient gives a model.",
 "A direction. Minus the gradient is the direction in which the loss falls fastest.",
 "A size. A long gradient means a steep slope, and a lot to gain. A short one means the surface is nearly flat.",
 "And a stopping signal. When the gradient is close to zero, there is nowhere better nearby.",
 "The model never sees the whole landscape. With millions of weights, nobody could draw it. The gradient is a local compass, and it is enough."],
 ch="What the gradient tells a model", head="What the gradient tells a model",
 items=["Direction: minus the gradient is steepest descent", "Size: long means steep, short means flat", "Nearly zero: nothing better nearby", "A local compass, for a landscape nobody can see"])
worked(2, "one step downhill", "f(x, y) = x² + 4y²\nFind the gradient at the point (2, 1).\nTake one step against it, with a rate of 0.1.\nDid f go down?", "new point = point - 0.1 × gradient",
 ["Let's work through an example. The function is x squared, plus four y squared. It is a bowl that is much steeper in the y direction.",
  "We'll find the gradient at the point two, one, take one step against it with a learning rate of zero point one, and check that the function went down."])
add("table", ["Step by step.",
 "The partial with respect to x is two x: four. The partial with respect to y is eight y: eight. So the gradient is four, eight.",
 "Multiply by the learning rate: zero point four, zero point eight.",
 "Subtract that from the point. Two minus zero point four is one point six. One minus zero point eight is zero point two.",
 "At the old point, f was four plus four: eight. At the new point, it is two point five six, plus zero point one six: two point seven two. One step cut the value by two thirds."],
 ch="Step by step", head="Step by step: against the gradient", cols=["Quantity", "Calculation", "Result"], widths=[3.6, 5.0, 3.0],
 rows=[["Gradient", "[2x, 8y] at (2, 1)", "[4, 8]"], ["0.1 × gradient", "0.1 × [4, 8]", "[0.4, 0.8]"], ["New point", "[2, 1] - [0.4, 0.8]", "[1.6, 0.2]"], ["f before, after", "4 + 4,   2.56 + 0.16", "8,   2.72"]])
code("The program", ["Here is the same step in Num pie.",
 "f takes a point, as an array. grad returns the two partial derivatives.",
 "At two, one, the value is eight, and the gradient is four, eight.",
 "One line takes the step: the point, minus the rate, times the gradient. Both entries are updated at once.",
 "The new point is one point six, zero point two, and the value there is two point seven two."],
 ["import numpy as np", "def f(p):", "    return p[0] ** 2 + 4 * p[1] ** 2", "def grad(p):", "    return np.array([2 * p[0], 8 * p[1]])", "", "p = np.array([2.0, 1.0])", "print(f(p), grad(p))", "q = p - 0.1 * grad(p)", "print(q, round(f(q), 2))"], ["8.0 [4. 8.]", "[1.6 0.2] 2.72"],
 [None, {"hl": [1, 2, 3, 4]}, {"hl": [6, 7], "out": 1}, {"hl": [8], "note": "point - rate × gradient"}, {"hl": [9], "out": 2}], ch="The program", side=True)
tips(["Result: the gradient is [4, 8]; the step lands on [1.6, 0.2]; f falls from 8 to 2.72", "Tip: the update is vector arithmetic from Unit 2", "Tip: always check that the value went down"],
 ["The result: the gradient is four, eight. The step lands on one point six, zero point two. And f falls from eight to two point seven two.",
  "A tip. The update is plain vector arithmetic from Unit 2: scale a vector, then subtract it.",
  "Another tip. Always check that the value went down. If it went up, the step was too long."])
mistakes(["Moving along the gradient instead of against it", "Updating one entry and forgetting the others", "Confusing the gradient, a vector, with the value f, a number"],
 ["Three mistakes to avoid.", "First, moving along the gradient instead of against it. That climbs.",
  "Second, updating one entry and forgetting the others. Every input moves in the same step.",
  "Third, confusing the gradient with the value of the function. The gradient is a vector. The value is a single number."])
practice("f(x, y) = x² + y²\nWhat is the gradient at (1, -3)?\nWhich way is downhill?",
 "∇f = [2, -6]\nDownhill is the opposite:  [-2, 6]",
 ["Your turn.", "f is x squared plus y squared. What is the gradient at the point one, minus three? And which way is downhill?", "Pause and think.",
  "The gradient is two, minus six. Downhill is minus two, six.", "The gradient is two x, two y. Downhill is its opposite: a little to the left, and a lot upward, back toward the origin."], a_at=3)

# ---------------- Lesson 3
section(3, "Gradient Descent", "repeat the step, many times",
 ["Lesson 3. Gradient descent.", "One step downhill is useful. A thousand steps train a model."], "Lesson 3: Gradient descent")
add("flow", ["Gradient descent is a loop with three parts.",
 "Start somewhere. Usually, with random weights.",
 "Compute the gradient of the loss at the current weights.",
 "Take a small step against it.",
 "Then go back and do it again, until the loss stops falling. That is the whole algorithm."],
 ch="The algorithm", head="Gradient descent: the loop", steps=["Start with\nsome weights", "Compute the\ngradient", "Step:\nw - rate × ∇L"], note="Repeat until the loss stops falling", at=[1, 2, 3, 4])
code("Gradient descent in NumPy", ["Here it is in Num pie, on the bowl from Lesson 2.",
 "f and grad are the same as before. We start at the point two, one.",
 "Inside the loop, there is one line of real work: the point, minus the rate, times the gradient.",
 "Each line of output shows the step, the point, and the value of f.",
 "The value falls at every step: two point seven, one point six, one point zero, and on toward zero. Notice that y collapses almost at once, while x shrinks slowly. The steep direction is fixed first."],
 ["# f and grad: as in Lesson 2", "p = np.array([2.0, 1.0])", "for step in range(1, 6):", "    p = p - 0.1 * grad(p)", "    print(step, np.round(p, 3), round(f(p), 3))"], ["1 [1.6 0.2] 2.72", "2 [1.28 0.04] 1.645", "3 [1.024 0.008] 1.049", "4 [0.819 0.002] 0.671", "5 [0.655 0.   ] 0.429"],
 [None, {"hl": [0, 1]}, {"hl": [3], "note": "The whole algorithm"}, {"hl": [4], "out": 2}, {"hl": [4], "out": 5, "note": "f falls at every step"}], ch="In NumPy", pre=BOWL)
plot("The path downhill", ["Here is that path, seen from above. The minimum is at the origin.",
 "We start at two, one.",
 "The first step is long, and mostly downward, because the gradient is large in the y direction.",
 "The second step finishes the job in y.",
 "After that, the path creeps along the x axis toward the minimum, with shorter and shorter steps, as the gradient fades."],
 xr=[0, 2.5, 0.5], yr=[-0.5, 1.5, 0.5], xl=6.6, yl=4.6, xlabel="x", ylabel="y",
 points=[dict(p=[0, 0], label="minimum", dir="UR", col=1), dict(p=[2, 1], label="start", dir="R")],
 vecs=[dict(a=[2, 1], b=[1.6, 0.2], label="step 1", dir="R", mid=True, col=2), dict(a=[1.6, 0.2], b=[1.28, 0.04], label="2", dir="U", mid=True, col=2), dict(a=[1.28, 0.04], b=[1.024, 0.008], label="3", dir="U", mid=True, col=2), dict(a=[1.024, 0.008], b=[0.819, 0.002], label="4", dir="U", mid=True, col=2)], show0=dict(points=[0]),
 steps=[None, {"points": [1]}, {"vecs": [0]}, {"vecs": [1]}, {"vecs": [2, 3], "note": "Shorter steps"}])
add("bullets", ["Three things to know about gradient descent.",
 "It is greedy. It only ever looks at the slope where it stands, and takes the locally best step.",
 "It finds a minimum, but not always the lowest one. On a bumpy surface, it can settle in a nearby dip. In practice, for large networks, those dips are usually good enough.",
 "And everything depends on the learning rate. That one number decides whether training crawls, converges, or explodes.",
 "Let's see that with an example."],
 ch="Three things to know", head="Three things to know",
 items=["Greedy: it follows the local slope", "It finds a minimum, not always the lowest", "The learning rate decides everything", "Too small, just right, or too large"])
worked(3, "three learning rates", "Run gradient descent on  f = x² + 4y²\nfrom the point (2, 1), for 10 steps.\nTry the learning rates 0.01, 0.1 and 0.3.\nWhich one works?", "compare the final value of f",
 ["Let's work through an example. We run gradient descent on the same bowl, from the same starting point, for ten steps.",
  "We do it three times, with three learning rates: zero point zero one, zero point one, and zero point three. Then we compare where each one ends up."])
code("The program", ["Here is the program.",
 "The outer loop tries each learning rate.",
 "For each one, we go back to the start, and take ten steps.",
 "Then we print the rate, and the final value of f.",
 "With zero point zero one, f only fell from eight to three point four. With zero point one, it reached zero point zero five. And with zero point three, it is over three thousand. Training blew up."],
 ["# f and grad: as in Lesson 2", "for lr in [0.01, 0.1, 0.3]:", "    p = np.array([2.0, 1.0])", "    for step in range(10):", "        p = p - lr * grad(p)", "    print(lr, round(f(p), 3))"], ["0.01 3.425", "0.1 0.046", "0.3 3346.73"],
 [None, {"hl": [1]}, {"hl": [2, 3, 4], "note": "10 steps from the same start"}, {"hl": [5]}, {"hl": [5], "out": 3, "note": "Slow.  Good.  Exploded"}], ch="The program", pre=BOWL)
add("table", ["Why did the largest rate explode? Follow y for the first few steps.",
 "The y part of the gradient is eight y. So each step replaces y by y, minus the rate times eight y.",
 "With a rate of zero point one, that multiplies y by zero point two. One, then zero point two, then zero point zero four. It shrinks.",
 "With a rate of zero point three, it multiplies y by minus one point four. One, then minus one point four, then one point nine six. Each step jumps across the valley, and lands higher than before.",
 "And with zero point zero one, y is multiplied by zero point nine two. It shrinks, but very slowly."],
 ch="Step by step", head="Step by step: what happens to y", cols=["Rate", "Each step multiplies y by", "y after 0, 1, 2 steps"], widths=[2.4, 4.8, 4.8],
 rows=[["0.01", "1 - 0.08 = 0.92", "1,  0.92,  0.85"], ["0.1", "1 - 0.8 = 0.2", "1,  0.2,  0.04"], ["0.3", "1 - 2.4 = -1.4", "1,  -1.4,  1.96"]])
tips(["Result: 0.01 is too slow, 0.1 works, 0.3 explodes", "Tip: print the loss as you train. It must fall", "Tip: if the loss grows or turns into nan, divide the rate by 10"],
 ["The result: zero point zero one is too slow, zero point one works, and zero point three explodes.",
  "A tip. Print the loss as you train. It must fall.",
  "Another tip. If the loss grows, or turns into n a n, which means not a number, divide the learning rate by ten and try again."])
mistakes(["Picking the largest rate to go faster", "Stopping after a few steps with a tiny rate", "Blaming the model when the rate is the problem"],
 ["Three mistakes to avoid.", "First, picking the largest rate you can, to go faster. Past a certain point, it does not go faster. It diverges.",
  "Second, stopping after a few steps with a tiny rate, and concluding that the model can't learn.",
  "Third, blaming the model, or the data, when the learning rate is the problem. Check it first."])
practice("You train a model and print the loss:\n2.1,  2.6,  4.9,  17.3, ...\nWhat is wrong, and what do you change?",
 "The loss is rising: the learning rate is too large.\nMake it smaller, for example 10 times smaller.",
 ["Your turn.", "You train a model, and print the loss at each step: two point one, two point six, four point nine, seventeen point three. What is wrong, and what do you change?", "Pause and think.",
  "The learning rate is too large. Make it smaller.", "A loss that rises faster and faster means each step overshoots the valley. A rate ten times smaller is the usual first try."], a_at=3)

# ---------------- Lesson 4
section(4, "The Gradient of a Loss", "a weight and a bias",
 ["Lesson 4. The gradient of a loss.", "So far, the gradient came from a simple formula. Now we compute it for a real model, from data."], "Lesson 4: The gradient of a loss")
add("bullets", ["Our model is a line: the prediction is w times x, plus b. It has two parameters, a weight and a bias.",
 "For each example, the error is the prediction minus the target.",
 "The loss is the mean squared error: square each error, and take the average.",
 "The loss is a function of w and b. So its gradient has two entries: the partial with respect to w, and the partial with respect to b.",
 "To find them, we use the chain rule from Unit 4."],
 ch="The model and its loss", head="The model and its loss",
 items=["Model:  prediction = w·x + b", "Error = prediction - target", "Loss L = mean of error²", "Gradient:  [ ∂L/∂w ,  ∂L/∂b ]"])
add("table", ["Here is the chain, for one example.",
 "The loss is the error squared. Its derivative with respect to the error is two times the error.",
 "The error is w x plus b, minus y. If w moves, the error changes x times as much. So the partial with respect to w is two, times the error, times x.",
 "If b moves, the error changes by exactly the same amount. So the partial with respect to b is two times the error.",
 "For the whole dataset, take the mean over all the examples. Those two formulas are the gradient."],
 ch="The two partial derivatives", head="The two partial derivatives", cols=["Derivative", "Chain", "Result"], widths=[3.2, 4.4, 4.6],
 rows=[["d loss / d error", "loss = error²", "2 × error"], ["∂L/∂w", "2 × error × x", "mean(2 · error · x)"], ["∂L/∂b", "2 × error × 1", "mean(2 · error)"]])
add("bullets", ["Read those two formulas in plain words.",
 "The gradient for the weight is the average of error times input. If the errors are large exactly where the inputs are large, the weight is to blame, and it gets a big correction.",
 "The gradient for the bias is the average error. If the predictions are too low across the board, the bias goes up.",
 "Both are averages over the data. So the data decides the gradient.",
 "Every layer of every neural network follows the same pattern: the error coming back, times the input that went in."],
 ch="In plain words", head="The gradient, in plain words",
 items=["Weight: the average of error × input", "Bias: the average error", "The data decides the gradient", "In every layer: error coming back × input going in"])
worked(4, "the gradient from data", "Data:  x = 1, 2, 3   and   y = 3, 5, 7\nModel:  w·x + b,  starting at  w = 0,  b = 0\nFind the gradient, and take one step\nwith a learning rate of 0.05.", "errors first, then the two averages",
 ["Let's work through an example. We have three data points. When x is one, two, three, y is three, five, seven. The model starts with a weight of zero and a bias of zero.",
  "We'll compute the gradient of the loss from the data, and take one step with a learning rate of zero point zero five."])
add("table", ["Start with the errors. With w and b at zero, every prediction is zero.",
 "So the errors are minus three, minus five, and minus seven.",
 "For the weight, we need two times the error, times x: minus six, minus twenty, and minus forty-two. Their mean is minus twenty-two point six seven.",
 "For the bias, we need two times the error: minus six, minus ten, and minus fourteen. Their mean is minus ten.",
 "Both partial derivatives are negative. So both parameters should go up."],
 ch="Step by step", head="Step by step: the gradient at w = 0, b = 0", cols=["x", "y", "Error", "2 · error · x", "2 · error"], widths=[1.6, 1.6, 2.4, 3.2, 3.0],
 rows=[["1", "3", "-3", "-6", "-6"], ["2", "5", "-5", "-20", "-10"], ["3", "7", "-7", "-42", "-14"], ["Mean", "—", "—", "-22.67", "-10"]])
code("The program", ["Here is the program.",
 "The data, and the starting parameters.",
 "The errors: minus three, minus five, minus seven.",
 "The two partial derivatives, each in one line of Num pie: minus twenty-two point six seven, and minus ten.",
 "And the update. The weight rises to one point one three, and the bias to zero point five. The loss falls from about twenty-eight to five and a half, in one step."],
 ["import numpy as np", "X = np.array([1, 2, 3])", "Y = np.array([3, 5, 7])", "w, b = 0.0, 0.0", "error = w * X + b - Y", "dw = np.mean(2 * error * X)", "db = np.mean(2 * error)", "print(error)", "print(round(dw, 2), round(db, 2))", "w, b = w - 0.05 * dw, b - 0.05 * db", "print(round(w, 3), round(b, 3))"], ["[-3. -5. -7.]", "-22.67 -10.0", "1.133 0.5"],
 [None, {"hl": [1, 2, 3]}, {"hl": [4, 7], "out": 1}, {"hl": [5, 6, 8], "out": 2, "note": "The gradient: [∂L/∂w, ∂L/∂b]"}, {"hl": [9, 10], "out": 3, "note": "One step against it"}], ch="The program", side=True)
tips(["Result: gradient [-22.67, -10]; new w = 1.133, new b = 0.5", "Tip: compute the errors once, and reuse them", "Tip: negative partial: the parameter goes up"],
 ["The result: the gradient is minus twenty-two point six seven, minus ten. After one step, w is one point one three three, and b is zero point five.",
  "A tip. Compute the errors once, and reuse them for both partial derivatives.",
  "Another tip. A negative partial derivative means the parameter goes up. A positive one means it goes down."])
mistakes(["Forgetting the × x in the weight's gradient", "Using target minus prediction: that flips every sign", "Updating w first, then using the new w to compute db"],
 ["Three mistakes to avoid.", "First, forgetting to multiply by x in the weight's gradient. Without it, you have the bias's gradient.",
  "Second, defining the error as target minus prediction. That flips every sign, and the model walks uphill.",
  "Third, updating w first, and then using the new w to compute the gradient for b. Compute the whole gradient first, then update everything together."])
practice("One example:  x = 2,  y = 10.\nModel:  w·x + b,  with  w = 1,  b = 0.\nWhat are ∂L/∂w and ∂L/∂b?",
 "∂L/∂w = -32   and   ∂L/∂b = -16\nerror = 2 - 10 = -8\n2 × (-8) × 2 = -32,   2 × (-8) = -16",
 ["Your turn.", "There is one example: x is two, and y is ten. The model has w equal to one, and b equal to zero. What are the two partial derivatives of the loss?", "Pause and think.",
  "Minus thirty-two, and minus sixteen.", "The prediction is two, so the error is minus eight. Two times the error is minus sixteen. Times x, that is minus thirty-two."], a_at=3)

# ---------------- Lesson 5
section(5, "Batches and Epochs", "how real training is organised",
 ["Lesson 5. Batches and epochs.", "There is one practical problem left. Real datasets are huge."], "Lesson 5: Batches and epochs")
add("bullets", ["The gradient is an average over the data. With a million examples, one exact gradient means running the model a million times, for a single step.",
 "The fix is to estimate. Take a small random sample of the data, called a mini-batch, and average over that.",
 "The estimate is a little noisy, but it points in roughly the right direction, and it is hundreds of times cheaper.",
 "So in the time of one exact step, the model takes hundreds of slightly noisy ones. That wins, by a wide margin.",
 "This is called stochastic gradient descent, or S G D. Stochastic means random."],
 ch="Why mini-batches", head="Why mini-batches",
 items=["Exact gradient: every example, for one step", "Mini-batch: a small random sample", "A noisy estimate, but far cheaper", "Stochastic gradient descent (SGD)"])
add("table", ["Three words describe how training is organised.",
 "The batch size is the number of examples used for one step. Common values are thirty-two, sixty-four, or a few hundred.",
 "A step, or iteration, is one update of the weights, from one mini-batch.",
 "An epoch is one full pass through the dataset. With a thousand examples and a batch size of one hundred, one epoch is ten steps.",
 "Before each epoch, the data is shuffled, so that the batches are different every time."],
 ch="Three words", head="Batch size, step, epoch", cols=["Word", "Meaning", "Example"], widths=[2.8, 5.4, 4.0],
 rows=[["Batch size", "Examples used for one step", "100"], ["Step", "One update of the weights", "one mini-batch"], ["Epoch", "One full pass over the data", "1000 / 100 = 10 steps"], ["Shuffle", "New batches every epoch", "before each epoch"]])
add("flow", ["Here is the full training loop that every deep learning library runs.",
 "Shuffle the data, and cut it into mini-batches.",
 "For each batch, run the model forward, and measure the loss.",
 "Compute the gradient, by backpropagation.",
 "Update the weights. Then take the next batch. When the batches run out, an epoch is over, and you shuffle and start again."],
 ch="The training loop", head="The training loop", steps=["Shuffle,\nmake batches", "Forward pass,\nloss", "Gradient\n(backprop)", "Update\nthe weights"], note="One pass over all the batches = one epoch", at=[1, 2, 3, 4, 4])
worked(5, "gradients from mini-batches", "Six examples:  x = 1 to 6,  and  y = 2x.\nModel:  w·x,  starting at  w = 0.\nCompute the gradient on batches of 2.\nCompare with the full gradient.", "one gradient per batch",
 ["Let's work through an example. There are six examples: x goes from one to six, and y is always two x. The model is w times x, starting at zero.",
  "We'll compute the gradient on three mini-batches of two examples, and compare each one with the gradient from the full dataset."])
code("The program", ["Here is the program.",
 "The data. To keep the trace easy to follow, we take the batches in order, without shuffling.",
 "The loop steps through the data, two examples at a time. The slice picks out one batch.",
 "For each batch, it prints the inputs, and the gradient computed from those two examples alone.",
 "The last line prints the gradient from all six examples.",
 "Minus ten, minus fifty, minus one hundred and twenty-two, against a true value of about minus sixty-one. The three estimates disagree on the size. But they all agree on the sign: raise the weight."],
 ["import numpy as np", "X = np.array([1, 2, 3, 4, 5, 6])", "Y = 2 * X", "w = 0.0", "for i in range(0, 6, 2):", "    xb, yb = X[i:i + 2], Y[i:i + 2]", "    g = np.mean(2 * (w * xb - yb) * xb)", "    print(xb, round(g, 2))", "full = np.mean(2 * (w * X - Y) * X)", "print(round(full, 2))"], ["[1 2] -10.0", "[3 4] -50.0", "[5 6] -122.0", "-60.67"],
 [None, {"hl": [1, 2, 3]}, {"hl": [4, 5], "note": "One batch of 2"}, {"hl": [6, 7], "out": 3}, {"hl": [8, 9], "out": 4, "note": "The full gradient"}, {"hl": [], "out": 4, "note": "Different sizes, same direction"}], ch="The program", side=True)
add("table", ["Let's trace the first batch.",
 "The inputs are one and two, and the targets are two and four. With w at zero, the errors are minus two and minus four.",
 "Two times the error, times x, gives minus four, and minus sixteen.",
 "Their mean is minus ten.",
 "The other batches hold larger inputs, so their gradients are larger. That is why shuffling matters: a random batch looks more like the whole dataset than a sorted one does."],
 ch="Step by step", head="Step by step: the first batch", cols=["x", "y", "Error", "2 · error · x"], widths=[2.4, 2.4, 3.0, 4.0],
 rows=[["1", "2", "-2", "-4"], ["2", "4", "-4", "-16"], ["Mean", "—", "—", "-10"], ["All 6", "—", "—", "-60.67"]])
tips(["Result: batch gradients -10, -50, -122; full gradient -60.67", "Tip: bigger batches give steadier gradients, but cost more", "Tip: shuffle before every epoch"],
 ["The result: the batch gradients are minus ten, minus fifty, and minus one hundred and twenty-two. The full gradient is minus sixty point six seven.",
  "A tip. Bigger batches give steadier gradients, but each step costs more. Batch size is a trade-off.",
  "Another tip. Shuffle the data before every epoch. Sorted data gives misleading batches, as you just saw."])
mistakes(["Confusing a step with an epoch", "Never shuffling the data", "Expecting the loss to fall smoothly with mini-batches"],
 ["Three mistakes to avoid.", "First, confusing a step with an epoch. One epoch contains many steps.",
  "Second, never shuffling the data.",
  "Third, expecting the loss to fall smoothly. With mini-batches, it wobbles from step to step. What matters is the trend."])
practice("A dataset has 50,000 examples.\nThe batch size is 100.\nHow many steps are in one epoch?\nHow many in 20 epochs?",
 "500 steps per epoch.   10,000 steps in 20 epochs.\n50,000 / 100 = 500,   and   500 × 20 = 10,000",
 ["Your turn.", "A dataset has fifty thousand examples, and the batch size is one hundred. How many steps are in one epoch? And how many in twenty epochs?", "Pause and think.",
  "Five hundred steps per epoch, and ten thousand steps in twenty epochs.", "Fifty thousand divided by one hundred is five hundred. Times twenty epochs, that is ten thousand updates of the weights."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 5 together with one complete program.", "It fits a line to real-looking data, with gradient descent, from scratch. This is linear regression, the first model of machine learning."],
 ch="Putting Unit 5 together: fit a line by gradient descent", tag="Putting Unit 5 together", color="#ffd166", title="Fit a Line by Gradient Descent", sub="linear regression, from scratch")
add("flow", ["Here is the problem. Five students studied for one, two, three, four, and five hours. Their test scores were fifty-five, sixty-one, sixty-four, seventy, and seventy-five. We want a line that predicts the score from the hours.",
 "The model is w times hours, plus b. We must find the best w and b.",
 "The plan has four steps. Store the data, and start with w and b at zero.",
 "Compute the errors, and the gradient.",
 "Update w and b together.",
 "And repeat, two thousand times, checking the loss along the way."],
 ch="The problem", head="The problem: predict the score", steps=["1. Data,\nw = 0, b = 0", "2. Errors and\ngradient", "3. Update\nw and b", "4. Repeat\n2000 times"], note="Model:  score = w × hours + b", at=[2, 3, 4, 5, 5])
code("Step 1: the data and the start", ["Step one. The data, and the starting point.",
 "X holds the hours, and Y holds the scores.",
 "The weight and the bias both start at zero. The model predicts a score of zero for everyone."],
 ["X = np.array([1, 2, 3, 4, 5])", "Y = np.array([55, 61, 64, 70, 75])", "w, b = 0.0, 0.0"], [],
 [None, {"hl": [0, 1], "note": "Hours and scores"}, {"hl": [2], "note": "Start: w = 0, b = 0"}], ch="Step 1: the data", run=False)
code("Step 2: the gradient", ["Step two. The gradient.",
 "The errors, for all five students at once.",
 "The partial derivative for the weight: the mean of two times the error, times x.",
 "And for the bias: the mean of two times the error. These are the formulas from Lesson 4."],
 ["error = w * X + b - Y", "dw = np.mean(2 * error * X)", "db = np.mean(2 * error)"], [],
 [None, {"hl": [0], "note": "prediction - target"}, {"hl": [1], "note": "∂L/∂w"}, {"hl": [2], "note": "∂L/∂b"}], ch="Step 2: the gradient", run=False)
code("Step 3: the update", ["Step three. The update.",
 "Each parameter moves against its own partial derivative, with a learning rate of zero point zero five.",
 "Both gradients were computed before either parameter changed. That order matters."],
 ["w, b = w - 0.05 * dw, b - 0.05 * db"], [],
 [None, {"hl": [0], "note": "parameter - rate × its partial"}, {"hl": [0], "note": "Gradient first, then update both"}], ch="Step 3: the update", run=False)
code("The complete program, running", ["Here is the complete program, and a real run. Each line shows the step, w, b, and the loss.",
 "At the start, the loss was over four thousand. After one step, it is four hundred and ninety-four.",
 "After ten steps, two hundred and sixty-eight. After a hundred, about thirteen. The weight and the bias are still trading places: w is coming down, while b climbs.",
 "After two thousand steps, w is four point nine, b is fifty point three, and the loss has settled at zero point three eight. It is not zero, because real data never sits exactly on a line.",
 "The last two lines are a check. Num pie's own line-fitting function gives exactly the same answer: four point nine, and fifty point three. And for a student who studies six hours, the model predicts seventy-nine point seven."],
 ["import numpy as np", "X = np.array([1, 2, 3, 4, 5])", "Y = np.array([55, 61, 64, 70, 75])", "w, b = 0.0, 0.0", "for step in range(1, 2001):", "    error = w * X + b - Y", "    dw = np.mean(2 * error * X)", "    db = np.mean(2 * error)", "    w, b = w - 0.05 * dw, b - 0.05 * db", "    if step in (1, 10, 100, 2000):", "        loss = np.mean((w * X + b - Y) ** 2)", "        print(step, np.round([w, b, loss], 2))", "print(np.round(np.polyfit(X, Y, 1), 2))", "print(round(w * 6 + b, 1))"],
 ["1 [ 20.48   6.5  494.5 ]", "10 [ 15.52  11.97 267.8 ]", "100 [ 7.19 42.04 12.81]", "2000 [ 4.9  50.3   0.38]", "[ 4.9 50.3]", "79.7"],
 [None, {"hl": [5, 6, 7, 8], "out": 1}, {"hl": [9, 10, 11], "out": 3}, {"hl": [9, 10, 11], "out": 4}, {"hl": [12, 13], "out": 6}], ch="The complete program", side=True, maxh=5.8, y=-0.6, csc=0.75)
plot("The line the model found", ["Here are the five students, and the line the model learned.",
 "The points are the data: hours on the horizontal axis, scores on the vertical one.",
 "After a hundred steps, the line was still too steep, and started too low.",
 "After two thousand steps, it runs right through the points: four point nine times the hours, plus fifty point three.",
 "In words: a student who doesn't study scores about fifty, and each hour of study adds about five points. Gradient descent found that, from nothing but the errors."],
 xr=[0, 6, 1], yr=[40, 85, 5], xl=6.2, yl=5.0, xlabel="hours", ylabel="score",
 curves=[dict(f="7.19*x+42.04", label="after 100 steps", col=4), dict(f="4.9*x+50.3", label="after 2000 steps", col=1)],
 points=[dict(p=[1, 55], label="55", dir="UL"), dict(p=[2, 61], label="61", dir="UL"), dict(p=[3, 64], label="64", dir="DR"), dict(p=[4, 70], label="70", dir="DR"), dict(p=[5, 75], label="75", dir="DR")],
 steps=[None, {"points": [0, 1, 2, 3, 4]}, {"curves": [0]}, {"curves": [1]}, {"note": "4.9 × hours + 50.3"}], ch="The fitted line")
add("bullets", ["This is how the idea scales up.",
 "Replace the line with a neural network, and the two parameters with billions. The loop is the same: forward pass, loss, gradient, update.",
 "The gradient comes from backpropagation, which is the chain rule from Unit 4.",
 "The data arrives in mini-batches, for many epochs.",
 "And in practice, people use improved versions of the update, with names like momentum and Adam. They smooth the steps, and adapt the learning rate for each weight. But underneath, it is still gradient descent."],
 ch="Gradient descent in modern AI", head="Gradient descent in modern AI",
 items=["The same loop, with billions of parameters", "Gradient: from backpropagation", "Data: mini-batches, for many epochs", "Momentum, Adam: gradient descent, improved"])
add("table", ["Here are the key terms from this unit.",
 "A partial derivative is a derivative with respect to one input, with the others held fixed.",
 "The gradient is the vector of all the partial derivatives. It points uphill.",
 "Gradient descent repeats a small step against the gradient.",
 "The learning rate sets the size of that step.",
 "A mini-batch is a small sample of the data, used for one step.",
 "And an epoch is one full pass over the data."],
 ch="Key terms from Unit 5", head="Key terms from Unit 5", cols=["Term", "Meaning"], widths=[3.6, 8.6],
 rows=[["Partial derivative", "One input moves, the others stay fixed"], ["Gradient, ∇f", "The vector of partial derivatives"], ["Gradient descent", "Repeat:  w - rate × gradient"], ["Learning rate", "The size of each step"], ["Mini-batch", "A small sample, used for one step"], ["Epoch", "One full pass over the data"]])
add("bullets", ["Here is Unit 5 in four lines.",
 "A partial derivative moves one input, and freezes the rest.",
 "The gradient collects them into a vector that points uphill.",
 "Gradient descent steps against the gradient, again and again, with a well-chosen learning rate.",
 "And real training does it on mini-batches, for many epochs."],
 ch="Unit 5 in four lines", head="Unit 5 in four lines",
 items=["Partial derivative: one input moves", "Gradient: all the partials. It points uphill", "Gradient descent:  w - rate × gradient, repeated", "In practice: mini-batches and epochs"])
practice("A model has the weights  w = [1.0, -2.0].\nThe gradient of its loss is  [0.5, -1.0].\nThe learning rate is 0.2.\nWhat are the new weights?",
 "[0.9, -1.8]\n0.2 × [0.5, -1.0] = [0.1, -0.2]\n[1.0, -2.0] - [0.1, -0.2] = [0.9, -1.8]",
 ["One last question for you.", "A model has the weights one, and minus two. The gradient of its loss is zero point five, and minus one. The learning rate is zero point two. What are the new weights?",
  "Pause and think.", "Zero point nine, and minus one point eight.", "The step is zero point one, and minus zero point two. Subtract it from the weights. Careful with the second entry: minus two, minus minus zero point two, is minus one point eight."], a_at=3)
add("outro", ["That's Unit 5 of Math for A I. You've seen the algorithm that trains almost every model, and you've run it yourself.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, in Unit 6, we turn to uncertainty, with probability."], next="Next: Unit 6, Probability")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
