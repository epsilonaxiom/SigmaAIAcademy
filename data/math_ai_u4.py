from math_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="math_ai_u4", course=COURSE, unit_no=4, unit="Derivatives and Slopes", units=UNITS,
 title="Math for AI, Unit 4: Derivatives and Slopes (Rate of Change, Power Rule, Chain Rule, Lowering Loss)",
 summary="Derivatives are how an AI model knows which way to improve. Learn what a rate of change is, how the slope of a curve at one point becomes the derivative, how to compute a derivative with a tiny step in Python, the power rule and the other rules that give derivatives instantly, how the sign of a slope leads you downhill to the minimum of a loss, and the chain rule, the idea behind backpropagation. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete Python program that trains a model by following the slope of its loss. Every program shown has been run, and its real output is on screen.",
 prev="Math for AI, Unit 3: Matrices", next="Math for AI, Unit 5: Gradients and Gradient Descent",
 tags="math for AI, derivatives for machine learning, calculus for AI, slope of a curve, rate of change, derivative explained, power rule, chain rule, backpropagation, minimize loss, learning rate, numerical derivative, tangent line, math for machine learning, Sigma AI Academy",
 hashtags="#MathForAI #Calculus #AI",
 thumb=("MATH FOR AI  ·  UNIT 4", "DERIVATIVES", "AND SLOPES", "rate of change, chain rule, loss"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Math for A I, Unit 4: derivatives and slopes.",
 "In Unit 3, you built a neural network out of matrices. Its weights were given to you. But where do good weights come from? The model starts with bad ones, and improves them, a little at a time. To do that, it must answer one question, again and again: if I change this weight slightly, does my error go up, or down? The derivative answers that question.",
 "First, you'll measure how fast something changes.",
 "Then you'll find the slope of a curve at a single point. That is the derivative.",
 "You'll learn rules that give derivatives instantly.",
 "You'll use the slope to walk downhill, to the lowest point of a loss.",
 "And you'll meet the chain rule, the idea behind backpropagation.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 4: Derivatives and Slopes",
 topics=["1  Rate of change", "2  The derivative", "3  Rules for derivatives", "4  Walking downhill", "5  The chain rule"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Rate of Change", "how fast does it change?",
 ["Lesson 1. Rate of change.", "Before we can talk about a slope at one point, we need the slope between two points."], "Lesson 1: Rate of change")
plot("The slope of a line", ["In Unit 1, you met the slope of a line. Here is the line y equals two x plus one.",
 "Take two points on it: one, three, and three, seven.",
 "Going from the first to the second, x moves two to the right. That is the run.",
 "And y rises by four. That is the rise.",
 "The slope is the rise divided by the run: four over two, which is two. On a straight line, you get the same slope wherever you measure."],
 xr=[0, 4, 1], yr=[0, 8, 1], xlabel="x", ylabel="y", curves=[dict(f="2*x+1", label="y = 2x + 1", dom=[0, 3.5])],
 points=[dict(p=[1, 3], label="(1, 3)", dir="UL"), dict(p=[3, 7], label="(3, 7)", dir="UL")], segs=[dict(a=[1, 3], b=[3, 3], col=2), dict(a=[3, 3], b=[3, 7], col=4)], show0=dict(curves=[0]),
 steps=[None, {"points": [0, 1]}, {"segs": [0], "note": "run = 2"}, {"segs": [1], "note": "rise = 4"}, {"note": "slope = 4 / 2 = 2"}])
plot("A curve has many slopes", ["A curve is different. Here is y equals x squared.",
 "Between x equals zero and x equals one, y rises from zero to one. The rate of change is one over one: one.",
 "Between x equals one and x equals three, y rises from one to nine. The rate of change is eight over two: four.",
 "So the curve gets steeper as we move right. Each of these numbers is an average rate of change: the slope of the straight line joining two points.",
 "An average is useful, but it hides what happens in between. To train a model, we will need the slope at one exact point."],
 xr=[0, 3, 1], yr=[0, 9, 1], xl=6.0, yl=5.2, xlabel="x", ylabel="y", curves=[dict(f="x**2", label="y = x²"), dict(f="x", label="rate 1", dom=[0, 1.6], col=2), dict(f="4*x-3", label="rate 4", dom=[0.8, 3], col=4)],
 points=[dict(p=[0, 0], label="(0, 0)", dir="UR"), dict(p=[1, 1], label="(1, 1)", dir="DR"), dict(p=[3, 9], label="(3, 9)", dir="L")], show0=dict(curves=[0]),
 steps=[None, {"points": [0, 1], "curves": [1], "note": "(1 - 0) / (1 - 0) = 1"}, {"points": [2], "curves": [2], "note": "(9 - 1) / (3 - 1) = 4"}, {"note": "Average rate of change"}, {"note": "What about one exact point?"}])
code("Rate of change in Python", ["Here is the average rate of change, as a small Python function.",
 "f is the function x squared.",
 "rate takes a function and two inputs, a and b. It returns the change in the output, divided by the change in the input.",
 "From one to three, the rate is four. From zero to one, it is one. The same numbers we read off the graph."],
 ["def f(x):", "    return x ** 2", "", "def rate(f, a, b):", "    return (f(b) - f(a)) / (b - a)", "", "print(rate(f, 1, 3))", "print(rate(f, 0, 1))"], ["4.0", "1.0"],
 [None, {"hl": [0, 1]}, {"hl": [3, 4], "note": "change in output / change in input"}, {"hl": [6, 7], "out": 2}], ch="In Python")
add("bullets", ["Rates of change are everywhere in A I.",
 "During training, we watch how fast the loss falls from one round to the next. A loss that stops falling tells us that training is finished, or stuck.",
 "A model's sensitivity is a rate of change: if the input moves a little, how much does the output move?",
 "And the most important one: if a weight changes a little, how much does the loss change? That rate tells the model how to learn.",
 "The symbol for a change is the Greek letter delta. The rate of change is delta y over delta x."],
 ch="Rates of change in AI", head="Rates of change in AI",
 items=["How fast the loss falls during training", "Sensitivity: output change per input change", "Loss change per weight change: how a model learns", "Notation:  Δy / Δx"])
worked(1, "how fast is the loss falling?", "A model's loss is 2.0 at epoch 10\nand 0.5 at epoch 40.\nWhat is its average rate of change?", "change in loss / change in epochs",
 ["Let's work through an example. A model is training. At epoch ten, its loss is two point zero. At epoch forty, its loss is zero point five.",
  "We'll find the average rate of change of the loss, per epoch."])
code("The program", ["Here is the program.",
 "The two measurements.",
 "The change in the loss is the later value minus the earlier one: minus one point five.",
 "The change in the epochs is thirty.",
 "Divide. The rate is minus zero point zero five per epoch. The minus sign says that the loss is falling."],
 ["loss_a, loss_b = 2.0, 0.5", "epoch_a, epoch_b = 10, 40", "d_loss = loss_b - loss_a", "d_epoch = epoch_b - epoch_a", "print(d_loss, d_epoch)", "print(d_loss / d_epoch)"], ["-1.5 30", "-0.05"],
 [None, {"hl": [0, 1]}, {"hl": [2], "note": "later minus earlier"}, {"hl": [3, 4], "out": 1}, {"hl": [5], "out": 2, "note": "Negative: the loss is falling"}], ch="The program")
add("table", ["Let's trace it.",
 "The change in the loss: zero point five, minus two point zero, is minus one point five.",
 "The change in the epochs: forty minus ten is thirty.",
 "The rate: minus one point five, divided by thirty, is minus zero point zero five.",
 "So on average, each epoch lowered the loss by zero point zero five."],
 ch="Step by step", head="Step by step: the rate of change", cols=["Quantity", "Calculation", "Result"], widths=[3.6, 4.6, 3.0],
 rows=[["Change in loss", "0.5 - 2.0", "-1.5"], ["Change in epochs", "40 - 10", "30"], ["Rate", "-1.5 / 30", "-0.05"], ["Meaning", "per epoch", "falls 0.05"]])
tips(["Result: -0.05 per epoch", "Tip: always later minus earlier, on top and on the bottom", "Tip: read the sign first. Negative means falling"],
 ["The result: the loss changes by minus zero point zero five per epoch.",
  "A tip. Always take later minus earlier, on the top and on the bottom, in the same order.",
  "Another tip. Read the sign first. A negative rate means the quantity is falling. For a loss, that is good news."])
mistakes(["Subtracting in opposite orders on top and bottom", "Dividing the run by the rise", "Treating an average rate as the rate at every point"],
 ["Three mistakes to avoid.", "First, subtracting in opposite orders on the top and on the bottom. That flips the sign.",
  "Second, dividing the run by the rise. The change in the output goes on top.",
  "Third, treating an average rate as the rate at every point. This loss probably fell fast at first, and slowly later."])
practice("f(x) = x²\nWhat is the average rate of change\nbetween x = 2 and x = 4?",
 "6\n(16 - 4) / (4 - 2) = 12 / 2",
 ["Your turn.", "f of x is x squared. What is the average rate of change between x equals two and x equals four?", "Pause and think.",
  "Six.", "The output goes from four to sixteen, a change of twelve. The input changes by two. Twelve over two is six."], a_at=3)

# ---------------- Lesson 2
section(2, "The Derivative", "the slope at one point",
 ["Lesson 2. The derivative.", "This is the central idea of calculus, and it needs only one trick: bring the two points closer together."], "Lesson 2: The derivative")
plot("From two points to one", ["We want the slope of x squared at exactly x equals one.",
 "Start with a second point, far away, at x equals two. The line through both has the slope three.",
 "Move the second point closer, to x equals one point five. The slope becomes two point five.",
 "Keep going. As the second point slides toward the first, the line settles onto one final line, which just touches the curve. It is called the tangent, and here its slope is two.",
 "That limiting slope is the derivative of the function at x equals one."],
 xr=[0, 2.5, 0.5], yr=[0, 5, 1], xl=6.0, yl=5.2, xlabel="x", ylabel="y",
 curves=[dict(f="x**2", label="y = x²", dom=[0, 2.2]), dict(f="3*x-2", label="slope 3", dom=[0.7, 2.2], col=4), dict(f="2.5*x-1.5", label="slope 2.5", dom=[0.6, 2.2], col=2), dict(f="2*x-1", label="tangent: slope 2", dom=[0.5, 2.2], col=1)],
 points=[dict(p=[1, 1], label="(1, 1)", dir="DR"), dict(p=[2, 4], label="x = 2", dir="DR"), dict(p=[1.5, 2.25], label="x = 1.5", dir="UL")], show0=dict(curves=[0], points=[0]),
 steps=[None, {"points": [1], "curves": [1], "note": "Second point at x = 2"}, {"points": [2], "curves": [2], "note": "Closer: x = 1.5"}, {"curves": [3], "note": "The tangent line"}, {"note": "Derivative at x = 1:  2"}])
add("big", ["Here is that idea as a formula.",
 "Take a tiny step, h, away from x. Measure how much the function changed, and divide by h. That is the rate of change over a tiny interval.",
 "The derivative is the value this settles on as h shrinks toward zero. It is written f prime of x, or d y over d x. Both mean the same thing: the slope at x."],
 ch="The definition", head="The derivative, as a formula", text="f′(x)  ≈  ( f(x + h) - f(x) ) / h", sub="for a very small step h.   Also written dy/dx", sc=0.9)
code("A derivative in Python", ["A computer can do exactly this.",
 "f is x squared, as before.",
 "slope takes a tiny step, h, and returns the change in f, divided by h.",
 "Now watch h shrink. With h equal to one, the slope is three. With zero point one, it is two point one. With one thousandth, it is two point zero zero one.",
 "The numbers close in on two. That is the derivative of x squared at x equals one. This method is called a numerical derivative."],
 ["def f(x):", "    return x ** 2", "", "def slope(f, x, h):", "    return (f(x + h) - f(x)) / h", "", "for h in [1, 0.1, 0.001]:", "    print(h, round(slope(f, 1, h), 3))"], ["1 3.0", "0.1 2.1", "0.001 2.001"],
 [None, {"hl": [0, 1]}, {"hl": [3, 4], "note": "A tiny step h"}, {"hl": [6, 7], "out": 3}, {"hl": [6, 7], "out": 3, "note": "Closing in on 2"}], ch="In Python")
add("bullets", ["What does the derivative tell you? Three things.",
 "Its sign tells you the direction. A positive derivative means the function rises as x increases. A negative one means it falls.",
 "Its size tells you the steepness. A derivative of ten is a cliff. A derivative of zero point one is a gentle slope.",
 "And a derivative of zero means the curve is flat at that point. That happens at the bottom of a valley, and at the top of a hill.",
 "For a loss function, that is everything a model needs to know: which way is down, and how steep it is."],
 ch="Reading a derivative", head="Reading a derivative",
 items=["Positive: rising.  Negative: falling", "Large: steep.  Small: gentle", "Zero: flat, as at the bottom of a valley", "For a loss: which way is down, and how steep"])
worked(2, "a derivative by tiny steps", "f(x) = x³\nEstimate the derivative at x = 2,\nusing smaller and smaller steps.", "(f(2 + h) - f(2)) / h",
 ["Let's work through an example. This time the function is x cubed.",
  "We'll estimate its derivative at x equals two, with steps that get smaller and smaller, and see where the numbers settle."])
code("The program", ["Here is the program.",
 "f is x cubed. At x equals two, its value is eight.",
 "The loop tries three step sizes.",
 "For each one, it computes the change in f, divided by the step.",
 "Twelve point six one. Twelve point zero six. Twelve point zero zero one. The derivative is twelve."],
 ["def f(x):", "    return x ** 3", "", "for h in [0.1, 0.01, 0.0001]:", "    d = (f(2 + h) - f(2)) / h", "    print(h, round(d, 3))"], ["0.1 12.61", "0.01 12.06", "0.0001 12.001"],
 [None, {"hl": [0, 1], "note": "f(2) = 8"}, {"hl": [3]}, {"hl": [4], "note": "change in f / step"}, {"hl": [5], "out": 3, "note": "Settling on 12"}], ch="The program")
add("table", ["Let's trace the first step by hand.",
 "With h equal to zero point one, we need f of two point one. That is two point one cubed: nine point two six one.",
 "Subtract f of two, which is eight. The change is one point two six one.",
 "Divide by zero point one. The estimate is twelve point six one.",
 "Smaller steps bring the estimate closer and closer to twelve."],
 ch="Step by step", head="Step by step: h = 0.1", cols=["Step", "Calculation", "Result"], widths=[3.4, 4.8, 3.0],
 rows=[["f(2 + h)", "2.1³", "9.261"], ["Change in f", "9.261 - 8", "1.261"], ["Divide by h", "1.261 / 0.1", "12.61"], ["Smaller h", "0.01,  0.0001", "12.06,  12.001"]])
tips(["Result: the derivative of x³ at x = 2 is 12", "Tip: a numerical derivative works for any function", "Tip: use it to check a derivative you worked out by hand"],
 ["The result: the derivative of x cubed, at x equals two, is twelve.",
  "A tip. A numerical derivative works for any function you can compute, however complicated.",
  "Another tip. Engineers use it to check a derivative they worked out by hand. If the two numbers disagree, there is a bug."])
mistakes(["Using a step that is too large", "Forgetting to divide by h", "Confusing f(x), the height, with f′(x), the slope"],
 ["Three mistakes to avoid.", "First, using a step that is too large. With h equal to one, the estimate would be nineteen.",
  "Second, forgetting to divide by h. The change alone is not a slope.",
  "Third, confusing the value of the function with its derivative. At x equals two, the height is eight, and the slope is twelve."])
practice("f(x) = x²\nUse h = 0.1 to estimate\nthe derivative at x = 3.",
 "6.1\n(3.1² - 3²) / 0.1 = (9.61 - 9) / 0.1",
 ["Your turn.", "f of x is x squared. Use a step of zero point one to estimate the derivative at x equals three.", "Pause and think.",
  "Six point one.", "Three point one squared is nine point six one. Subtract nine, and divide by zero point one. The exact derivative is six."], a_at=3)

# ---------------- Lesson 3
section(3, "Rules for Derivatives", "the slope, without the tiny steps",
 ["Lesson 3. Rules for derivatives.", "Tiny steps always work, but for common functions, a few rules give the exact answer at once."], "Lesson 3: Rules for derivatives")
add("table", ["Let's look for a pattern. Here is x squared, with its slope at several points, found by tiny steps.",
 "At x equals one, the slope is two.",
 "At x equals two, the slope is four.",
 "At x equals three, it is six. And at minus one, it is minus two.",
 "The slope is always twice x. So the derivative of x squared is a new function: two x. One formula gives the slope everywhere."],
 ch="Finding the pattern", head="The slope of x², point by point", cols=["x", "f(x) = x²", "Slope there"], widths=[3.0, 4.0, 4.0],
 rows=[["1", "1", "2"], ["2", "4", "4"], ["3", "9", "6"], ["-1", "1", "-2"], ["any x", "x²", "2x"]])
add("big", ["That pattern is one case of the power rule.",
 "To take the derivative of x to the power n, bring the power down in front, and lower the power by one.",
 "So x squared gives two x. And x cubed gives three x squared. At x equals two, that is three times four: twelve. Exactly what the tiny steps found in Lesson 2."],
 ch="The power rule", head="The power rule", text="xⁿ   →   n · xⁿ⁻¹", sub="x² → 2x          x³ → 3x²          x → 1", sc=1.0)
add("table", ["Here are the rules you'll use most.",
 "A constant, such as five, never changes. Its derivative is zero.",
 "The power rule, which you just saw.",
 "A number multiplying a function stays in front. Three x squared gives three times two x: six x.",
 "And a sum is handled one term at a time.",
 "With these four rules, you can take the derivative of any polynomial."],
 ch="Four rules", head="Four rules for derivatives", cols=["Rule", "Function", "Derivative"], widths=[3.6, 3.8, 3.8],
 rows=[["Constant", "5", "0"], ["Power", "xⁿ", "n · xⁿ⁻¹"], ["Constant multiple", "3x²", "3 · 2x = 6x"], ["Sum", "x² + x³", "2x + 3x²"]])
plot("A function and its derivative", ["Here are a function and its derivative, side by side. The blue curve is x squared.",
 "The orange line is its derivative, two x.",
 "On the left, the curve is falling, and the derivative is negative.",
 "At x equals zero, the curve is flat, and the derivative is zero.",
 "On the right, the curve rises, faster and faster, and the derivative is positive and growing. The derivative describes the shape of the original function."],
 xr=[-2, 2, 1], yr=[-4, 4, 1], xl=6.0, yl=5.4, xlabel="x", ylabel="y",
 curves=[dict(f="x**2", label="f(x) = x²"), dict(f="2*x", label="f′(x) = 2x", col=1)], points=[dict(p=[0, 0], label="flat", dir="DR")], show0=dict(curves=[0]),
 steps=[None, {"curves": [1]}, {"note": "Left: falling, f′ < 0"}, {"points": [0], "note": "x = 0: flat, f′ = 0"}, {"note": "Right: rising, f′ > 0"}])
add("bullets", ["Why do rules matter in A I?",
 "A numerical derivative needs the function to be computed twice for every single weight. A model with a billion weights would need two billion runs, for one step of training.",
 "With rules, the derivative comes from a formula, exactly, and far faster.",
 "Libraries such as Pie torch know the rule for every operation, and apply them for you. That is called automatic differentiation.",
 "You will rarely take a derivative by hand. But knowing the rules lets you understand what the library is doing."],
 ch="Why rules matter", head="Why rules matter in AI",
 items=["Tiny steps: two runs of the model per weight", "Rules: exact, and far faster", "PyTorch applies the rules automatically", "You need to understand them, not do them by hand"])
worked(3, "a derivative by the rules", "f(x) = 3x² - 12x + 5\nFind f′(x), and the slope at x = 1.\nThen check it with a tiny step.", "one term at a time",
 ["Let's work through an example. The function is three x squared, minus twelve x, plus five.",
  "We'll find its derivative with the rules, compute the slope at x equals one, and check the answer with a tiny step."])
add("table", ["Take it one term at a time.",
 "Three x squared: the three stays in front, and x squared gives two x. Six x.",
 "Minus twelve x: the derivative of x is one, so this gives minus twelve.",
 "Plus five: a constant. Zero.",
 "Add them up. The derivative is six x minus twelve. At x equals one, that is minus six."],
 ch="Step by step", head="Step by step: one term at a time", cols=["Term", "Rule", "Derivative"], widths=[3.0, 5.0, 3.2],
 rows=[["3x²", "constant multiple, power", "6x"], ["-12x", "x → 1", "-12"], ["+5", "constant", "0"], ["f′(x)", "sum", "6x - 12"], ["f′(1)", "6 × 1 - 12", "-6"]])
code("The program", ["Here is the check, in Python.",
 "f is the function, and d f is the derivative we just found.",
 "By the rule, the slope at one is minus six.",
 "By a tiny step, it is also minus six. The two methods agree.",
 "One more value. At x equals two, the derivative is zero. The curve is flat there. Remember that point: we'll come back to it."],
 ["def f(x):", "    return 3 * x ** 2 - 12 * x + 5", "def df(x):", "    return 6 * x - 12", "", "h = 0.0001", "tiny = (f(1 + h) - f(1)) / h", "print(df(1))", "print(round(tiny, 2))", "print(df(2))"], ["-6", "-6.0", "0"],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [7], "out": 1, "note": "By the rule"}, {"hl": [5, 6, 8], "out": 2, "note": "By a tiny step: the same"}, {"hl": [9], "out": 3, "note": "Slope 0 at x = 2: flat"}], ch="The program")
tips(["Result: f′(x) = 6x - 12, and f′(1) = -6", "Tip: go term by term; constants vanish", "Tip: check one point with a tiny step"],
 ["The result: the derivative is six x minus twelve, and the slope at x equals one is minus six.",
  "A tip. Go term by term. A constant on its own vanishes.",
  "Another tip. Check one point with a tiny step. It takes two lines of code, and it catches most errors."])
mistakes(["Lowering the power but forgetting to bring it down", "Keeping the constant: the derivative of 5 is 0, not 5", "Writing the derivative of 12x as 12x"],
 ["Three mistakes to avoid.", "First, lowering the power, but forgetting to bring it down in front. x cubed gives three x squared, not x squared.",
  "Second, keeping the constant. The derivative of five is zero.",
  "Third, writing the derivative of twelve x as twelve x. It is just twelve."])
practice("f(x) = x³ + 2x\nWhat is f′(x)?\nWhat is the slope at x = 2?",
 "f′(x) = 3x² + 2\nf′(2) = 3 × 4 + 2 = 14",
 ["Your turn.", "f of x is x cubed, plus two x. What is the derivative? And what is the slope at x equals two?", "Pause and think.",
  "The derivative is three x squared, plus two. At x equals two, the slope is fourteen.", "x cubed gives three x squared, and two x gives two. Then three times four, plus two."], a_at=3)

# ---------------- Lesson 4
section(4, "Walking Downhill", "use the slope to find the minimum",
 ["Lesson 4. Walking downhill.", "Now we put the derivative to work. Training a model means finding the lowest point of its loss."], "Lesson 4: Walking downhill")
plot("The slope points the way", ["Here is a loss curve, shaped like a valley. Its lowest point is at x equals three.",
 "Stand at x equals one. The slope there is negative: the curve falls as you go right. So the bottom is to the right.",
 "Stand at x equals five. The slope there is positive: the curve rises as you go right. So the bottom is to the left.",
 "In both cases, the rule is the same: move against the sign of the slope.",
 "And at the bottom itself, the slope is zero. There is nowhere lower to go."],
 xr=[0, 6, 1], yr=[0, 9, 1], xl=6.4, yl=5.0, xlabel="x", ylabel="loss",
 curves=[dict(f="(x-3)**2", label="loss = (x - 3)²"), dict(f="-4*(x-1)+4", label="slope -4", dom=[0.4, 1.6], col=4), dict(f="4*(x-5)+4", label="slope +4", dom=[4.4, 5.6], col=2)],
 points=[dict(p=[1, 4], label="go right", dir="R"), dict(p=[5, 4], label="go left", dir="L"), dict(p=[3, 0], label="slope 0", dir="U", col=1)], show0=dict(curves=[0]),
 steps=[None, {"points": [0], "curves": [1], "note": "Negative slope: go right"}, {"points": [1], "curves": [2], "note": "Positive slope: go left"}, {"note": "Move against the slope"}, {"points": [2], "note": "At the minimum: slope 0"}])
add("big", ["That rule fits in one line.",
 "Take your current x. Subtract the slope, multiplied by a small number called the learning rate. The result is your new x.",
 "If the slope is negative, subtracting it moves you right. If it is positive, you move left. And a steep slope gives a big step, while a gentle slope, near the bottom, gives a small one."],
 ch="The update rule", head="The update rule", text="new x  =  x - learning rate × f′(x)", sub="Big steps when steep, small steps near the bottom.", sc=0.85)
add("bullets", ["The learning rate controls the size of each step, and it must be chosen with care.",
 "If it is too small, every step is tiny, and training takes forever.",
 "If it is too large, you jump right over the valley, land higher on the other side, and the loss can grow without limit.",
 "A good learning rate moves quickly at first, and settles gently at the bottom.",
 "In real projects, the learning rate is one of the first settings people tune."],
 ch="The learning rate", head="The learning rate",
 items=["Too small: training takes forever", "Too large: you jump over the valley", "Just right: fast at first, gentle at the end", "One of the first settings to tune"])
worked(4, "three steps downhill", "loss(x) = (x - 3)²,  so  f′(x) = 2(x - 3)\nStart at x = 0, with a learning rate of 0.25.\nTake steps downhill. Where do you go?", "new x = x - 0.25 × f′(x)",
 ["Let's work through an example. The loss is x minus three, squared. Its derivative is two times, x minus three.",
  "We start at x equals zero, with a learning rate of zero point two five, and take a few steps downhill."])
code("The program", ["Here is the program.",
 "We start at zero.",
 "Each turn of the loop applies the update rule: x, minus the learning rate, times the slope.",
 "Then it prints the step, the new x, and the loss there.",
 "One point five. Two point two five. Two point six two five. Two point eight one two five. The x climbs toward three, and the loss falls from nine toward zero."],
 ["x = 0.0", "for step in range(1, 5):", "    x = x - 0.25 * 2 * (x - 3)", "    print(step, x, round((x - 3) ** 2, 3))"], ["1 1.5 2.25", "2 2.25 0.562", "3 2.625 0.141", "4 2.8125 0.035"],
 [None, {"hl": [0]}, {"hl": [2], "note": "x - learning rate × slope"}, {"hl": [3], "note": "step, x, loss"}, {"hl": [3], "out": 4, "note": "x → 3,  loss → 0"}], ch="The program")
add("table", ["Let's trace three steps.",
 "At x equals zero, the slope is two times minus three: minus six. The step is zero point two five times minus six: minus one point five. Subtracting it gives one point five.",
 "At one point five, the slope is minus three. The new x is two point two five.",
 "At two point two five, the slope is minus one point five. The new x is two point six two five.",
 "Notice the steps: one point five, then zero point seven five, then zero point three seven five. They shrink as the slope flattens."],
 ch="Step by step", head="Step by step: three updates", cols=["x", "Slope 2(x - 3)", "0.25 × slope", "New x"], widths=[2.2, 3.6, 3.2, 2.6],
 rows=[["0", "-6", "-1.5", "1.5"], ["1.5", "-3", "-0.75", "2.25"], ["2.25", "-1.5", "-0.375", "2.625"]])
plot("The steps on the curve", ["Here are those steps on the loss curve.",
 "We start high on the left, at x equals zero, where the loss is nine.",
 "One step takes us to one point five. The loss drops to two point two five.",
 "The next steps are shorter: two point two five, then two point six two five.",
 "We are closing in on the minimum at three. This procedure has a name: gradient descent. It is the subject of the next unit."],
 xr=[0, 6, 1], yr=[0, 9, 1], xl=6.4, yl=5.0, xlabel="x", ylabel="loss", curves=[dict(f="(x-3)**2", label="loss = (x - 3)²")],
 points=[dict(p=[0, 9], label="start", dir="R"), dict(p=[1.5, 2.25], label="step 1", dir="R", col=2), dict(p=[2.25, 0.5625], label="2", dir="L", col=2), dict(p=[2.625, 0.1406], label="3", dir="UR", col=2)], show0=dict(curves=[0]),
 steps=[None, {"points": [0]}, {"points": [1]}, {"points": [2, 3]}, {"note": "Closing in on x = 3"}], ch="On the curve")
tips(["Result: x goes 0 → 1.5 → 2.25 → 2.625, toward 3", "Tip: subtract the slope; never add it", "Tip: if the loss goes up, lower the learning rate"],
 ["The result: x moves from zero, to one point five, to two point two five, to two point six two five, heading for three.",
  "A tip. Subtract the slope. Adding it would walk you uphill.",
  "Another tip. If the loss goes up from one step to the next, the learning rate is too large. Lower it."])
mistakes(["Adding the slope instead of subtracting it", "Choosing a learning rate that is far too large", "Expecting to land exactly on the minimum"],
 ["Three mistakes to avoid.", "First, adding the slope instead of subtracting it.",
  "Second, choosing a learning rate that is far too large. With a rate of one point five here, x would swing further from three at every step.",
  "Third, expecting to land exactly on the minimum. You get closer and closer, and you stop when it is close enough."])
practice("loss(x) = x²,  so  f′(x) = 2x\nStart at x = 4, with a learning rate of 0.1.\nWhat is x after one step?",
 "3.2\nslope = 2 × 4 = 8\nnew x = 4 - 0.1 × 8 = 4 - 0.8",
 ["Your turn.", "The loss is x squared, so its derivative is two x. Start at x equals four, with a learning rate of zero point one. What is x after one step?", "Pause and think.",
  "Three point two.", "The slope at four is eight. Zero point one times eight is zero point eight. Four minus zero point eight is three point two."], a_at=3)

# ---------------- Lesson 5
section(5, "The Chain Rule", "derivatives through several steps",
 ["Lesson 5. The chain rule.", "A neural network computes its answer in many steps, one after another. The chain rule takes a derivative through all of them."], "Lesson 5: The chain rule")
add("flow", ["Many functions are built as a chain. Take y equals, three x plus one, all squared.",
 "It starts with x.",
 "The first step computes an inner value. Call it u: three x plus one.",
 "The second step squares it: y equals u squared.",
 "The question is: if x changes a little, how much does y change? The change has to travel through u to reach y."],
 ch="A chain of steps", head="A function built as a chain", steps=["x", "u = 3x + 1", "y = u²"], note="How does a change in x reach y?", at=[1, 2, 3, 4])
add("big", ["The chain rule says: multiply the rates.",
 "If x changes by a little, u changes three times as much, because the derivative of three x plus one is three. And when u changes, y changes two u times as much, because the derivative of u squared is two u.",
 "So y changes two u, times three, as fast as x. At x equals one, u is four, and the derivative is two, times four, times three: twenty-four."],
 ch="Multiply the rates", head="The chain rule: multiply the rates", text="dy/dx  =  dy/du  ×  du/dx", sub="y = (3x + 1)²:   2u × 3.   At x = 1:  2 × 4 × 3 = 24", sc=1.0)
code("Checking the chain rule", ["Let's check that with Python.",
 "y is the whole chain: three x plus one, squared.",
 "By the chain rule, at x equals one, the derivative is two times four times three.",
 "And by a tiny step, straight through the whole function.",
 "Twenty-four, and twenty-four point zero. The chain rule is right."],
 ["def y(x):", "    return (3 * x + 1) ** 2", "", "u = 3 * 1 + 1", "chain = 2 * u * 3", "h = 0.0001", "tiny = (y(1 + h) - y(1)) / h", "print(chain, round(tiny, 2))"], ["24 24.0"],
 [None, {"hl": [0, 1]}, {"hl": [3, 4], "note": "dy/du × du/dx = 2u × 3"}, {"hl": [5, 6], "note": "A tiny step through everything"}, {"hl": [7], "out": 1, "note": "They agree"}], ch="In Python")
add("bullets", ["Here is why the chain rule matters so much.",
 "A neural network is a long chain: the input goes through layer one, then layer two, and so on, and finally into the loss.",
 "To improve a weight in an early layer, we need to know how the loss changes when that weight changes. The effect must travel through every later layer.",
 "The chain rule multiplies the rates along the way, starting from the loss and working backward.",
 "That backward sweep is called backpropagation. It is the algorithm that trains every neural network, and it is the chain rule, applied over and over."],
 ch="Backpropagation", head="Backpropagation is the chain rule",
 items=["A network is a long chain of steps", "How does the loss depend on an early weight?", "Multiply the rates, from the loss backward", "That backward sweep is backpropagation"])
worked(5, "the derivative for one weight", "A neuron computes z = w·x + b.\nThe loss is L = (z - y)².\nx = 2,  w = 0.5,  b = 1,  target y = 4.\nFind dL/dw.", "dL/dw = dL/dz × dz/dw",
 ["Let's work through an example: the smallest piece of backpropagation. A neuron computes z equals w times x, plus b. Its loss is z minus the target, squared.",
  "The input is two, the weight is zero point five, the bias is one, and the target is four. We want to know how the loss changes when the weight changes."])
add("flow", ["Lay it out as a chain.",
 "The weight, w, feeds into z.",
 "z equals w times x, plus b. With our numbers, that is zero point five times two, plus one: two.",
 "The loss is z minus y, squared. Two minus four is minus two, and squared, that is four.",
 "So we need two rates: how the loss changes with z, and how z changes with w."],
 ch="The chain", head="The chain: weight → z → loss", steps=["w = 0.5", "z = w·x + b\n= 2", "L = (z - y)²\n= 4"], note="dL/dw = dL/dz × dz/dw", at=[1, 2, 3, 4])
add("table", ["Now work backward.",
 "The loss is z minus y, squared. Its derivative, with respect to z, is two times, z minus y. That is two times minus two: minus four.",
 "z is w times x, plus b. With respect to w, the derivative is just x: two.",
 "Multiply the rates: minus four, times two, is minus eight.",
 "The derivative is negative. So raising the weight lowers the loss. That makes sense: z is two, the target is four, and a larger weight pushes z up."],
 ch="Step by step", head="Step by step: working backward", cols=["Rate", "Formula", "Value"], widths=[3.0, 5.0, 3.2],
 rows=[["dL/dz", "2(z - y) = 2(2 - 4)", "-4"], ["dz/dw", "x", "2"], ["dL/dw", "dL/dz × dz/dw", "-8"], ["Meaning", "negative", "raise w"]])
code("The program", ["Here is the same calculation in Python.",
 "The forward pass: compute z, then the loss. Two, and four.",
 "The backward pass: the two rates, and their product. Minus four, two, and minus eight.",
 "And a check with a tiny step: nudge w, and see how the loss moves. Minus eight.",
 "A forward pass, then a backward pass. Every training step of every neural network has these two halves."],
 ["x, w, b, y = 2, 0.5, 1, 4", "z = w * x + b", "print(z, (z - y) ** 2)", "dL_dz = 2 * (z - y)", "dz_dw = x", "print(dL_dz, dz_dw, dL_dz * dz_dw)", "def loss(w):", "    return (w * x + b - y) ** 2", "h = 0.0001", "print(round((loss(w + h) - loss(w)) / h, 2))"], ["2.0 4.0", "-4.0 2 -8.0", "-8.0"],
 [None, {"hl": [1, 2], "out": 1, "note": "Forward pass"}, {"hl": [3, 4, 5], "out": 2, "note": "Backward pass"}, {"hl": [6, 7, 8, 9], "out": 3, "note": "Tiny-step check"}, {"hl": []}], ch="The program", side=True)
tips(["Result: dL/dw = -8, so raising w lowers the loss", "Tip: draw the chain first, then go backward", "Tip: one rate per arrow; multiply them"],
 ["The result: the derivative of the loss with respect to the weight is minus eight. Raising the weight lowers the loss.",
  "A tip. Draw the chain first. Then work backward from the loss.",
  "Another tip. Each arrow in the chain has one rate. Multiply them all."])
mistakes(["Adding the rates instead of multiplying them", "Forgetting the inner derivative", "Taking dz/dw to be w: it is x"],
 ["Three mistakes to avoid.", "First, adding the rates instead of multiplying them.",
  "Second, forgetting the inner derivative. For three x plus one, squared, the answer is not just two u. The three matters.",
  "Third, taking the derivative of w times x, with respect to w, to be w. It is x: the thing that multiplies the weight."])
practice("y = (2x + 1)²\nUse the chain rule to find dy/dx at x = 1.",
 "12\nu = 2x + 1 = 3\ndy/dx = 2u × 2 = 2 × 3 × 2",
 ["Your turn.", "y equals, two x plus one, squared. Use the chain rule to find the derivative at x equals one.", "Pause and think.",
  "Twelve.", "The inner value u is three. The outer rate is two u: six. The inner rate is two. Six times two is twelve."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 4 together with one complete program.", "It trains a real, if tiny, model. The model starts out knowing nothing, and follows the slope of its loss to the right answer."],
 ch="Putting Unit 4 together: training with a derivative", tag="Putting Unit 4 together", color="#ffd166", title="Train a Model with a Derivative", sub="follow the slope of the loss")
add("flow", ["Here is the problem. We have four examples. When x is one, y is two. When x is two, y is four. And so on. The model is as simple as can be: its prediction is w times x, with a single weight.",
 "You can see that the right weight is two. The model can't. It must find it.",
 "The plan has four steps. Store the data, and start with a weight of zero.",
 "Measure the loss: the mean of the squared errors.",
 "Find the derivative of the loss with respect to w, using the chain rule.",
 "And update the weight, against the slope. Then repeat."],
 ch="The problem", head="The problem: learn the weight", steps=["1. Data,\nw = 0", "2. Loss:\nmean error²", "3. Derivative\ndL/dw", "4. Update w,\nrepeat"], note="Model:  prediction = w · x", at=[2, 3, 4, 5, 5])
code("Step 1: the data and the model", ["Step one. The data, and the model.",
 "X holds the four inputs, and Y the four targets.",
 "The weight starts at zero. With that weight, every prediction is zero, and the model is badly wrong."],
 ["X = np.array([1, 2, 3, 4])", "Y = np.array([2, 4, 6, 8])", "w = 0.0"], [],
 [None, {"hl": [0, 1], "note": "Each y is 2 times x"}, {"hl": [2], "note": "Start: w = 0"}], ch="Step 1: the data", run=False)
code("Step 2: the loss", ["Step two. The loss.",
 "The error is the prediction minus the target, for all four examples at once.",
 "The loss is the mean of the squared errors. At w equals zero, the errors are minus two, minus four, minus six, and minus eight, and the loss is thirty."],
 ["error = w * X - Y", "loss = np.mean(error ** 2)"], [],
 [None, {"hl": [0], "note": "prediction - target"}, {"hl": [1], "note": "Mean squared error. At w = 0: 30"}], ch="Step 2: the loss", run=False)
code("Step 3: the derivative", ["Step three. The derivative.",
 "This is the chain rule from Lesson 5. For one example, the loss is the error squared. Its rate with respect to the error is two times the error. And the rate of the error with respect to w is x.",
 "Multiply them, and take the mean over the four examples. That one number says how the loss changes when w changes."],
 ["grad = np.mean(2 * error * X)"], [],
 [None, {"hl": [0], "note": "Chain rule: 2 × error × x"}, {"hl": [0], "note": "dL/dw, averaged over the examples"}], ch="Step 3: the derivative", run=False)
code("Step 4: the update", ["Step four. The update.",
 "The weight moves against the slope, by the learning rate times the derivative. Here, the learning rate is zero point zero five.",
 "Put steps two to four inside a loop, and the model trains."],
 ["w = w - 0.05 * grad"], [],
 [None, {"hl": [0], "note": "new w = w - learning rate × dL/dw"}, {"hl": [0], "note": "Repeat in a loop"}], ch="Step 4: the update", run=False)
code("The complete program, running", ["Here is the complete program, and a real run. Each line of output shows the step, the weight, and the loss.",
 "After one step, the weight has jumped from zero to one point five, and the loss has fallen from thirty to one point eight seven five.",
 "After two steps, one point eight seven five. After three, one point nine seven.",
 "By step eight, the weight is two, and the loss is zero. The model has found the rule hidden in the data.",
 "And it can now predict for inputs it has never seen: five gives ten, and ten gives twenty."],
 ["import numpy as np", "X = np.array([1, 2, 3, 4])", "Y = np.array([2, 4, 6, 8])", "w = 0.0", "for step in range(1, 9):", "    error = w * X - Y", "    grad = np.mean(2 * error * X)", "    w = w - 0.05 * grad", "    loss = np.mean((w * X - Y) ** 2)", "    if step <= 3 or step == 8:", "        print(step, round(w, 4), round(loss, 4))", "print(np.round(w * np.array([5, 10]), 2))"],
 ["1 1.5 1.875", "2 1.875 0.1172", "3 1.9688 0.0073", "8 2.0 0.0", "[10. 20.]"],
 [None, {"hl": [5, 6, 7], "out": 1}, {"hl": [5, 6, 7], "out": 3}, {"hl": [9, 10], "out": 4}, {"hl": [11], "out": 5}], ch="The complete program", side=True, maxh=5.6, y=-0.6, csc=0.75)
plot("What the model just did", ["Here is the loss, drawn as a function of the weight. It is a valley, with its lowest point at w equals two.",
 "The model started at w equals zero, high up on the left, with a loss of thirty.",
 "The slope there was steep and negative, so the first step was a big one, to one point five.",
 "From there, the slope was gentle, and the steps became small.",
 "The model never saw this picture. It only ever knew the slope under its feet. That was enough."],
 xr=[0, 4, 1], yr=[0, 30, 5], xl=6.0, yl=5.0, xlabel="w", ylabel="loss", curves=[dict(f="7.5*(x-2)**2", label="loss(w)")],
 points=[dict(p=[0, 30], label="start: w = 0", dir="R"), dict(p=[1.5, 1.875], label="step 1", dir="L", col=2), dict(p=[1.875, 0.117], label="2", dir="UR", col=2)], show0=dict(curves=[0]),
 steps=[None, {"points": [0]}, {"points": [1], "note": "Steep slope: a big step"}, {"points": [2], "note": "Gentle slope: small steps"}, {"note": "It only knew the slope"}], ch="The loss valley")
add("bullets", ["This is how the idea scales up.",
 "A real model has millions or billions of weights, not one. Each weight gets its own derivative, telling it which way to move.",
 "The full list of those derivatives is called the gradient. It is a vector, like the ones in Unit 2.",
 "Backpropagation computes the whole gradient in one backward sweep, using the chain rule.",
 "And the update is the same line you just ran, applied to every weight at once. That is the next unit: gradients, and gradient descent."],
 ch="Derivatives in modern AI", head="Derivatives in modern AI",
 items=["One derivative for each weight", "All of them together: the gradient", "Backpropagation computes it with the chain rule", "The same update, for every weight at once"])
add("table", ["Here are the key terms from this unit.",
 "A rate of change is a change in the output, divided by the change in the input.",
 "The derivative is the slope at a single point.",
 "The power rule gives the derivative of a power of x.",
 "The chain rule multiplies the rates along a chain.",
 "The learning rate sets the size of each step.",
 "And backpropagation is the chain rule, applied backward through a network."],
 ch="Key terms from Unit 4", head="Key terms from Unit 4", cols=["Term", "Meaning"], widths=[3.6, 8.6],
 rows=[["Rate of change", "Δy / Δx"], ["Derivative, f′(x)", "The slope at one point"], ["Power rule", "xⁿ → n · xⁿ⁻¹"], ["Chain rule", "dy/dx = dy/du × du/dx"], ["Learning rate", "The size of each step"], ["Backpropagation", "The chain rule, backward through a network"]])
add("bullets", ["Here is Unit 4 in four lines.",
 "The derivative is the slope of a function at one point.",
 "You can estimate it with a tiny step, or get it exactly with rules.",
 "To lower a loss, move against the slope: x, minus the learning rate, times the derivative.",
 "And the chain rule carries derivatives through many steps. That is backpropagation."],
 ch="Unit 4 in four lines", head="Unit 4 in four lines",
 items=["Derivative: the slope at one point", "Estimate with a tiny step, or use the rules", "To lower a loss:  x - learning rate × f′(x)", "Chain rule: multiply the rates. Backpropagation"])
practice("A model's loss has the derivative dL/dw = +3\nat the current weight, w = 1.\nWith a learning rate of 0.1, what is the new w?\nDid the weight go up or down?",
 "0.7.   The weight goes down.\nnew w = 1 - 0.1 × 3 = 0.7\nPositive slope: move left.",
 ["One last question for you.", "A model's loss has a derivative of plus three at the current weight, which is one. With a learning rate of zero point one, what is the new weight? And did the weight go up, or down?",
  "Pause and think.", "Zero point seven. The weight goes down.", "One, minus zero point one times three, is zero point seven. The slope is positive, so the loss rises to the right, and the model steps to the left."], a_at=3)
add("outro", ["That's Unit 4 of Math for A I. You know what a derivative is, and you've used one to train a model.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, in Unit 5, we move from one weight to many, with gradients and gradient descent."], next="Next: Unit 5, Gradients and Gradient Descent")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
