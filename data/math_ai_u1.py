from math_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="math_ai_u1", course=COURSE, unit_no=1, unit="Numbers, Functions and Graphs", units=UNITS,
 title="Math for AI, Unit 1: Numbers, Functions and Graphs (Sigma Notation, Lines, Sigmoid, ReLU)",
 summary="Start the math behind artificial intelligence from the very beginning. Learn to read the notation used in every AI paper and course: variables, subscripts and the sigma sign for sums. See what a function is and why every AI model is one, how a straight line y = wx + b is described by a weight and a bias, how squares, exponentials and logarithms behave, and how the two most famous activation functions, ReLU and sigmoid, turn a line into a neuron. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete Python program that measures which of two models fits real data best. Every program shown has been run, and its real output is on screen.",
 prev="Python Programming for AI, Unit 8: Your First Machine Learning Model", next="Math for AI, Unit 2: Vectors",
 tags="math for AI, math for machine learning, AI math for beginners, sigma notation, summation, functions, linear function, slope and intercept, weight and bias, exponential function, logarithm, sigmoid, ReLU, activation function, mean squared error, loss function, Sigma AI Academy",
 hashtags="#MathForAI #MachineLearning #AI",
 thumb=("MATH FOR AI  ·  UNIT 1", "FUNCTIONS", "& GRAPHS", "lines, curves, sigmoid, ReLU"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Math for A I, Unit 1: numbers, functions, and graphs.",
 "Every A I model, from a spam filter to a chatbot, is built from math. The good news is that you need only a few ideas, and we'll build them one at a time, from the very beginning. In this course, we explain each idea in plain words, draw it, and then check it with a few lines of Python.",
 "First, you'll learn to read the notation.",
 "Then you'll meet the most important idea in this course: the function.",
 "You'll draw functions as graphs, starting with the straight line.",
 "You'll meet three curves that appear everywhere.",
 "And you'll see the functions that sit inside every neural network.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 1: Numbers, Functions and Graphs",
 topics=["1  Numbers and notation", "2  Functions", "3  Graphs and straight lines", "4  Squares, exponentials, logarithms", "5  The functions inside AI"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Numbers and Notation", "how to read the math of AI",
 ["Lesson 1. Numbers, and notation.", "Math has its own way of writing things. Once you can read it, the formulas in A I stop looking frightening."], "Lesson 1: Numbers and notation")
add("bullets", ["Let's start with a simple fact. A computer can only calculate with numbers.",
 "So before a model can learn anything, everything is turned into numbers. A picture becomes the brightness of each pixel. A sentence becomes a list of token numbers.",
 "Whole numbers, called integers, are used for counting: three cats, or token number five hundred.",
 "Real numbers, the ones with a decimal point, are used for measuring: a height, a price, a probability.",
 "And very small or very large numbers are written with a power of ten. One e minus three means zero point zero zero one. You'll see this in every A I project."],
 ch="Everything becomes numbers", head="Everything becomes numbers",
 items=["Pictures, text and sound are turned into numbers", "Integers count:  3,  500,  -2", "Real numbers measure:  1.75,  0.9,  -3.2", "1e-3 means 0.001;  2e6 means 2,000,000"])
add("table", ["Here is the notation you need, in five rows.",
 "A letter, like x, is a variable: a name for a number we don't want to fix yet.",
 "When we have several values, we number them with small subscripts. x one, x two, x three.",
 "The letter n usually says how many values there are.",
 "The large Greek letter sigma means: add them all up.",
 "And two letters written side by side are multiplied. w x means w times x."],
 ch="Reading the notation", head="Reading the notation", cols=["You see", "It means"], widths=[3.6, 8.6],
 rows=[["x", "A variable: a name for a number"], ["x₁, x₂, x₃", "Subscripts: the first, second and third value"], ["n", "How many values there are"], ["Σ xᵢ", "Sigma: add up all the values"], ["wx", "w times x (the sign is left out)"]])
add("big", ["Look closely at the sigma sign, because it appears in almost every formula in A I.",
 "Sigma x i means: let i count from one up to n, take each x i, and add them together. For three values, it is simply x one, plus x two, plus x three.",
 "If you program, you already know this idea. Sigma is a loop that adds."],
 ch="The sigma sign", head="The sigma sign", text="Σ xᵢ  =  x₁ + x₂ + x₃", sub="i counts from 1 to n. Sigma is a loop that adds.", sc=1.1)
code("Sigma is a loop", ["Let's check that in Python.",
 "Here are three values in a list.",
 "A loop visits each one, and adds it to a total. That is exactly what sigma says.",
 "The sum is ten. Python also has it built in: the sum function gives the same answer.",
 "And the sum, divided by how many values there are, is the mean, or average: three point three three. In math, that is written as one over n, times sigma x i."],
 ["x = [2, 5, 3]", "total = 0", "for value in x:", "    total = total + value", "print(total, sum(x))", "print(round(sum(x) / len(x), 2))"], ["10 10", "3.33"],
 [None, {"hl": [0]}, {"hl": [1, 2, 3], "note": "Σ xᵢ: add each value to a total"}, {"hl": [4], "out": 1}, {"hl": [5], "out": 2, "note": "The mean: (1/n) Σ xᵢ"}], ch="Sigma in Python")
worked(1, "a weighted sum", "Homework 80, quiz 70, exam 90.\nThe weights are 0.2, 0.3 and 0.5.\nFind the final grade:  Σ wᵢxᵢ", "multiply each pair, then add",
 ["Let's work through an example. A student scored eighty on homework, seventy on a quiz, and ninety on the exam. The exam counts the most: the weights are zero point two, zero point three, and zero point five.",
  "The final grade is sigma, w i times x i. Multiply each score by its weight, then add. This weighted sum is the single most common calculation in A I."])
code("The program", ["Here is the program.",
 "The scores go in a list called x, and the weights in a list called w.",
 "The loop lets i count through the positions. Each time, it multiplies one weight by one score, and adds the result to the total.",
 "The final grade is eighty-two.",
 "Num pie can do the whole weighted sum in one call, named dot. We'll meet it properly in Unit 2. The answer is the same."],
 ["import numpy as np", "x = [80, 70, 90]", "w = [0.2, 0.3, 0.5]", "total = 0", "for i in range(3):", "    total = total + w[i] * x[i]", "print(round(total, 1))", "print(round(np.dot(w, x), 1))"], ["82.0", "82.0"],
 [None, {"hl": [1, 2]}, {"hl": [3, 4, 5], "note": "Σ wᵢxᵢ: multiply, then add"}, {"hl": [6], "out": 1}, {"hl": [7], "out": 2, "note": "np.dot: the weighted sum in one call"}], ch="The program")
add("table", ["Let's trace it, step by step.",
 "The first pair: zero point two times eighty is sixteen. The total is sixteen.",
 "The second pair: zero point three times seventy is twenty-one. The total is thirty-seven.",
 "The third pair: zero point five times ninety is forty-five. The total is eighty-two."],
 ch="Step by step", head="Step by step: Σ wᵢxᵢ", cols=["i", "wᵢ", "xᵢ", "wᵢxᵢ", "Total"], widths=[1.6, 2.2, 2.2, 2.6, 2.6],
 rows=[["1", "0.2", "80", "16", "16"], ["2", "0.3", "70", "21", "37"], ["3", "0.5", "90", "45", "82"]])
tips(["Result: the final grade is 82", "Tip: read Σ as \"for each i, add\"", "Tip: a large weight means that value matters more"],
 ["The result: the final grade is eighty-two.",
  "A tip. When you see sigma, read it as: for each i, add.",
  "Another tip. A large weight means that value matters more. A neural network is made of millions of weights like these, and training is the search for good ones."])
mistakes(["Reading x₂ (the second value) as x² (x squared)", "Adding first, then multiplying", "Counting from 1 in Python: lists start at 0"],
 ["Three mistakes to avoid.", "First, reading x two, the second value, as x squared. A subscript is only a label.",
  "Second, adding the scores first, and then multiplying. Each value must meet its own weight.",
  "Third, a detail for programmers. Math usually counts from one, but Python lists start at zero. x one in the formula is x zero in the code."])
practice("x = [4, 1, 3]   and   w = [2, 0, 1]\nWhat is  Σ wᵢxᵢ ?",
 "11   (2×4 + 0×1 + 1×3 = 8 + 0 + 3)",
 ["Your turn.", "The values are four, one, and three. The weights are two, zero, and one. What is sigma, w i times x i?", "Pause and think.",
  "Eleven.", "Two times four is eight. Zero times one is zero, so that value is ignored completely. And one times three is three. Eight, plus zero, plus three."], a_at=3)

# ---------------- Lesson 2
section(2, "Functions", "a rule that turns an input into an output",
 ["Lesson 2. Functions.", "If you remember only one idea from this course, make it this one. A function is a rule that takes an input, and gives back an output."], "Lesson 2: Functions")
add("flow", ["Think of a function as a machine.",
 "A number goes in. We call it the input, and we usually name it x.",
 "The machine applies its rule. Here, the rule is: double the number, and add one.",
 "And a number comes out: the output. Put in three, and you get seven.",
 "The same input always gives the same output. That is what makes it a function."],
 ch="A function is a machine", head="A function is a machine", steps=["Input\nx = 3", "Rule\ndouble, add 1", "Output\n7"], note="The same input always gives the same output", at=[1, 2, 3, 4])
add("bullets", ["Here is how mathematicians write that machine.",
 "f of x equals two x plus one. The letter f is the name of the function, and x stands for the input.",
 "f of three means: replace every x with three. Two times three, plus one, is seven.",
 "Be careful with the brackets. f of x does not mean f times x. It means the function f, applied to x.",
 "The output is often called y. So you'll also see this function written as y equals two x plus one."],
 ch="Reading f(x)", head="Reading f(x)",
 items=["f(x) = 2x + 1      f is the name, x is the input", "f(3) = 2×3 + 1 = 7      replace x with 3", "f(x) is \"f applied to x\", not f times x", "The output is often called y:   y = 2x + 1"])
code("A function in Python", ["A function in Python is the same idea, with the same name.",
 "Def creates the function. The input is x, and return gives back the output.",
 "f of three is seven, as before.",
 "A loop gives a table of values: for each input, the output. Zero gives one. One gives three. Two gives five. Each time x grows by one, the output grows by two. Remember that. It will become the slope."],
 ["def f(x):", "    return 2 * x + 1", "print(f(3))", "for x in [0, 1, 2]:", "    print(x, f(x))"], ["7", "0 1", "1 3", "2 5"],
 [None, {"hl": [0, 1], "note": "f(x) = 2x + 1"}, {"hl": [2], "out": 1}, {"hl": [3, 4], "out": 4, "note": "A table of values"}], ch="A function in Python")
code("More than one input", ["A function can take more than one input.",
 "This one takes two: the hours a student studied, and the hours they slept. It multiplies each by a weight, and adds the results. You've seen that before: it is a weighted sum.",
 "For five hours of study and seven of sleep, the output is fifty-four.",
 "In math, we write f of x one, x two. Real models take thousands of inputs, but the idea does not change."],
 ["def score(hours, sleep):", "    return 8 * hours + 2 * sleep", "print(score(5, 7))"], ["54"],
 [None, {"hl": [0, 1], "note": "f(x₁, x₂) = 8x₁ + 2x₂"}, {"hl": [2], "out": 1}, {"hl": [0, 1], "note": "Two inputs, one output"}], ch="More than one input")
add("bullets", ["Now the big idea. Every A I model is a function.",
 "A spam filter takes an email, and gives back one number: the probability that it is spam.",
 "An image classifier takes the pixels of a photo, and gives back a label, such as cat.",
 "A language model takes the text so far, and gives back a probability for every possible next token.",
 "They are huge functions, with billions of steps inside. But each one is still a rule, from an input to an output."],
 ch="A model is a function", head="Every AI model is a function",
 items=["Spam filter:  email  →  probability of spam", "Image classifier:  pixels  →  label", "Language model:  text so far  →  next token", "Huge, but still a rule from input to output"])
add("compare", ["One more piece of vocabulary. Look at f of x equals w x plus b. It contains two kinds of letters.",
 "x is the input.",
 "It changes every time we use the function.",
 "It comes from the data.",
 "w and b are parameters.",
 "They are numbers inside the rule, and they stay fixed while we use it.",
 "Training a model means finding good values for the parameters."],
 ch="Inputs and parameters", head="f(x) = wx + b: inputs and parameters",
 left=dict(title="The input: x", items=["Goes into the function", "Changes at every use", "Comes from the data"]),
 right=dict(title="The parameters: w, b", items=["Live inside the rule", "Fixed while we use it", "Found by training"]))
worked(2, "a taxi fare", "A taxi costs 3 dollars to start,\nplus 2 dollars for each kilometre.\nWrite the function. What does 5 km cost?\nHow far can you go for 19 dollars?", "from words to f(x)",
 ["Let's work through an example. A taxi costs three dollars to start, plus two dollars for each kilometre.",
  "We'll write this as a function, find the cost of five kilometres, and then go backwards: how far can you go for nineteen dollars?"])
code("The program", ["Here is the program.",
 "The input is the distance. The rule: two dollars for each kilometre, plus three. So f of x equals two x plus three.",
 "Five kilometres cost thirteen dollars.",
 "To go backwards, we try each distance in turn, and print the one that costs nineteen. It is eight kilometres.",
 "By hand, you undo the rule in reverse order. Nineteen minus three is sixteen, and sixteen divided by two is eight."],
 ["def fare(km):", "    return 2 * km + 3", "print(fare(5))", "for km in range(20):", "    if fare(km) == 19:", "        print(km)"], ["13", "8"],
 [None, {"hl": [0, 1], "note": "f(x) = 2x + 3"}, {"hl": [2], "out": 1}, {"hl": [3, 4, 5], "out": 2, "note": "Which input gives 19?"}, {"hl": [1], "note": "Undo it: (19 - 3) / 2 = 8"}], ch="The program")
add("table", ["Let's trace a few inputs.",
 "Zero kilometres: two times zero is zero, plus three. You pay three dollars just for getting in.",
 "Five kilometres: ten, plus three, is thirteen.",
 "Eight kilometres: sixteen, plus three, is nineteen. That is the distance we were looking for.",
 "And ten kilometres cost twenty-three."],
 ch="Step by step", head="Step by step: f(x) = 2x + 3", cols=["x (km)", "2x", "2x + 3", "Fare"], widths=[2.6, 2.6, 3.0, 3.0],
 rows=[["0", "0", "0 + 3", "3"], ["5", "10", "10 + 3", "13"], ["8", "16", "16 + 3", "19"], ["10", "20", "20 + 3", "23"]])
tips(["Result: f(x) = 2x + 3;  5 km costs 13;  19 dollars buys 8 km", "Tip: \"for each\" becomes multiplication", "Tip: a fixed starting amount becomes the number added"],
 ["The result: the function is two x plus three. Five kilometres cost thirteen dollars, and nineteen dollars buy eight kilometres.",
  "A tip. In a word problem, for each becomes a multiplication.",
  "Another tip. A fixed starting amount becomes the number that is added at the end."])
mistakes(["Reading f(x) as f times x", "Adding before multiplying:  2 × (5 + 3) is not 2 × 5 + 3", "Thinking one input can give two outputs"],
 ["Three mistakes to avoid.", "First, reading f of x as f times x.",
  "Second, adding before multiplying. Multiplication comes first, unless brackets say otherwise.",
  "Third, thinking one input can give two different outputs. A function always gives exactly one answer for each input."])
practice("g(x) = 10 - 3x\nWhat is g(4)?",
 "-2   (10 - 3×4 = 10 - 12)",
 ["Your turn.", "g of x equals ten, minus three x. What is g of four?", "Pause and think.",
  "Minus two.", "Replace x with four. Three times four is twelve, and ten minus twelve is minus two. An output can be negative, and that is perfectly fine."], a_at=3)

# ---------------- Lesson 3
section(3, "Graphs and Straight Lines", "a picture of a function",
 ["Lesson 3. Graphs, and straight lines.", "A table shows a few values of a function. A graph shows all of them at once, as a picture."], "Lesson 3: Graphs and straight lines")
plot("From a table to a graph", ["To draw a graph, we need two axes. The horizontal axis is for the input, x. The vertical axis is for the output, y.",
 "Take our function, two x plus one. When x is zero, y is one. That gives a point: zero across, one up.",
 "When x is one, y is three.",
 "When x is two, y is five. And when x is three, y is seven.",
 "Now join the points, and include every value in between. The graph of this function is a straight line."],
 xr=[0, 4, 1], yr=[0, 8, 1], xlabel="x", ylabel="y", curves=[dict(f="2*x+1", label="y = 2x + 1", dom=[0, 3.5])],
 points=[dict(p=[0, 1], label="(0, 1)", dir="R"), dict(p=[1, 3], label="(1, 3)", dir="R"), dict(p=[2, 5], label="(2, 5)", dir="R"), dict(p=[3, 7], label="(3, 7)", dir="R")],
 steps=[None, {"points": [0], "note": "x = 0 gives y = 1"}, {"points": [1], "note": "x = 1 gives y = 3"}, {"points": [2, 3], "note": "One point for each row of the table"}, {"curves": [0], "note": "Every input at once: a straight line"}])
plot("Slope and intercept", ["Two numbers describe a straight line completely.",
 "The first is the intercept: the height where the line crosses the vertical axis. Here it is one. It is the output when the input is zero.",
 "The second is the slope: how steep the line is. Start anywhere on the line, and take one step to the right.",
 "The line rises by two. So the slope is two. Rise, divided by run.",
 "Look back at the formula. y equals two x plus one. The slope is the number in front of x, and the intercept is the number added."],
 xr=[0, 4, 1], yr=[0, 8, 1], xlabel="x", ylabel="y", curves=[dict(f="2*x+1", label="y = 2x + 1", dom=[0, 3.5])],
 points=[dict(p=[0, 1], label="intercept 1", dir="R")], segs=[dict(a=[1, 3], b=[2, 3], col=2), dict(a=[2, 3], b=[2, 5], col=4)], show0=dict(curves=[0]),
 steps=[None, {"points": [0], "note": "Intercept: where the line crosses the y axis"}, {"segs": [0], "note": "Run: 1 step to the right"}, {"segs": [1], "note": "Rise: 2 up.  Slope = rise / run = 2"}, {"note": "y = 2x + 1: slope 2, intercept 1"}])
plot("Changing the slope", ["Let's keep the intercept at one, and change the slope.",
 "With a slope of two, the line climbs quickly.",
 "With a slope of one half, it climbs slowly. The output reacts only a little when the input changes.",
 "With a slope of minus one, the line goes down. When the input grows, the output shrinks.",
 "So the slope tells you how strongly, and in which direction, the output reacts to the input."],
 xr=[-1, 4, 1], yr=[-3, 9, 2], yticks=[-3, -1, 1, 3, 5, 7, 9], xlabel="x", ylabel="y",
 curves=[dict(f="2*x+1", label="y = 2x + 1"), dict(f="0.5*x+1", label="y = 0.5x + 1"), dict(f="-x+1", label="y = -x + 1", col=4)],
 steps=[None, {"curves": [0]}, {"curves": [1]}, {"curves": [2]}, {"note": "Slope: how strongly the output reacts"}])
add("bullets", ["In A I, the same line gets new names.",
 "We write it as y equals w x plus b.",
 "w is the slope, and it is called the weight. It says how much the input matters.",
 "b is the intercept, and it is called the bias. It is the output when the input is zero.",
 "A function of this shape is called linear, and it is the simplest model there is. In Unit 8 of the Python course, linear regression found exactly these two numbers."],
 ch="Weight and bias", head="The line in AI: weight and bias",
 items=["y = wx + b", "w: the weight (the slope)", "b: the bias (the intercept)", "A linear function: the simplest model"])
code("One line, many inputs", ["Here is the line as code, with Num pie.",
 "The weight is two, and the bias is one.",
 "The inputs are in an array: zero, one, two, three.",
 "One expression computes w x plus b for every input at once: one, three, five, seven. A model's prediction for a whole table of data is written exactly like this."],
 ["import numpy as np", "w, b = 2, 1", "x = np.array([0, 1, 2, 3])", "print(w * x + b)"], ["[1 3 5 7]"],
 [None, {"hl": [1], "note": "The parameters"}, {"hl": [2], "note": "The inputs"}, {"hl": [3], "out": 1, "note": "y = wx + b for every input"}], ch="A line in NumPy")
worked(3, "the line through two points", "A plant is 5 cm tall on day 2,\nand 11 cm tall on day 5.\nFind the line, and predict day 10.", "slope first, then the intercept",
 ["Let's work through an example. A plant is five centimetres tall on day two, and eleven centimetres tall on day five.",
  "If it keeps growing at the same rate, how tall will it be on day ten? We'll find the line through the two points: the slope first, then the intercept."])
code("The program", ["Here is the program.",
 "The two points: day two, five centimetres, and day five, eleven centimetres.",
 "The slope is the rise divided by the run: the change in height, divided by the change in days.",
 "For the intercept, we use one of the points. The height, minus the slope times the day.",
 "The weight is two, and the bias is one. So the line is y equals two x plus one: two centimetres a day, starting from one.",
 "And on day ten, the prediction is twenty-one centimetres."],
 ["x1, y1 = 2, 5", "x2, y2 = 5, 11", "w = (y2 - y1) / (x2 - x1)", "b = y1 - w * x1", "print(w, b)", "print(w * 10 + b)"], ["2.0 1.0", "21.0"],
 [None, {"hl": [0, 1]}, {"hl": [2], "note": "Slope = rise / run"}, {"hl": [3], "note": "Intercept: from one of the points"}, {"hl": [4], "out": 1, "note": "y = 2x + 1"}, {"hl": [5], "out": 2}], ch="The program")
add("table", ["Let's trace the calculation.",
 "The rise: eleven minus five is six centimetres.",
 "The run: five minus two is three days.",
 "The slope: six divided by three is two centimetres a day.",
 "The intercept: on day two the plant was five centimetres tall. Two days of growth is four centimetres, so it started at one.",
 "And the prediction for day ten: two times ten, plus one, is twenty-one."],
 ch="Step by step", head="Step by step: the line through two points", cols=["Step", "Calculation", "Result"], widths=[3.4, 5.4, 3.0],
 rows=[["Rise", "11 - 5", "6 cm"], ["Run", "5 - 2", "3 days"], ["Slope w", "6 / 3", "2"], ["Intercept b", "5 - 2×2", "1"], ["Day 10", "2×10 + 1", "21 cm"]])
tips(["Result: y = 2x + 1, and 21 cm on day 10", "Tip: slope = change in y, divided by change in x", "Tip: check the line with the second point: 2×5 + 1 = 11"],
 ["The result: the line is y equals two x plus one, and the plant should be twenty-one centimetres tall on day ten.",
  "A tip. The slope is always the change in y, divided by the change in x.",
  "Another tip. Check your line with the second point. Two times five, plus one, is eleven. It fits."])
mistakes(["Dividing run by rise", "Subtracting the points in a different order, top and bottom", "Forgetting the intercept"],
 ["Three mistakes to avoid.", "First, dividing the run by the rise. The change in y goes on top.",
  "Second, subtracting the points in one order on top, and the other order below. That flips the sign of the slope.",
  "Third, forgetting the intercept. Without it, the line is forced through zero."])
practice("A line passes through (1, 4) and (3, 10).\nWhat are its slope and its intercept?",
 "Slope 3, intercept 1:   y = 3x + 1\n(10 - 4) / (3 - 1) = 3,   and   4 - 3×1 = 1",
 ["Your turn.", "A line passes through the points one, four, and three, ten. What are its slope, and its intercept?", "Pause and think.",
  "The slope is three, and the intercept is one.", "The rise is six, and the run is two, so the slope is three. Then four, minus three times one, leaves one. The line is y equals three x plus one."], a_at=3)

# ---------------- Lesson 4
section(4, "Squares, Exponentials, Logarithms", "three curves you will meet everywhere",
 ["Lesson 4. Squares, exponentials, and logarithms.", "A straight line changes by the same amount at every step. Most interesting things don't. So we need curves, and three of them appear all over A I."], "Lesson 4: Squares, exponentials, logarithms")
plot("The square: y = x²", ["The first curve is the square. x squared means x times x.",
 "Two squared is four. Three squared is nine.",
 "A negative number, squared, becomes positive. Minus two, times minus two, is also four. So the curve is the same on both sides.",
 "Its lowest point is at zero, and it rises faster and faster as you move away.",
 "This is why A I uses squares to measure errors. A square is never negative, and a large error is punished much more than a small one. We'll use exactly that at the end of this video."],
 xr=[-3, 3, 1], yr=[0, 9, 1], xlabel="x", ylabel="y", curves=[dict(f="x**2", label="y = x²")],
 points=[dict(p=[2, 4], label="(2, 4)", dir="R"), dict(p=[3, 9], label="(3, 9)", dir="L"), dict(p=[-2, 4], label="(-2, 4)", dir="L"), dict(p=[0, 0], label="lowest point", dir="UR")], show0=dict(curves=[0]),
 steps=[None, {"points": [0, 1]}, {"points": [2], "note": "Negative inputs give positive outputs"}, {"points": [3], "note": "The lowest point is at x = 0"}, {"note": "Squares measure errors: never negative"}])
plot("The exponential: y = 2ˣ", ["The second curve is the exponential. Here, x moves up into the power: two to the power x.",
 "Compare it with the line, two x. Each step to the right adds two.",
 "For the exponential, each step to the right multiplies by two. Two, four, eight, sixteen, thirty-two.",
 "At first the two look similar. Then the exponential leaves the line far behind. By x equals six, it has reached sixty-four, and the line only twelve.",
 "Anything that doubles again and again grows like this: computing power, the size of A I models, and the spread of a virus."],
 xr=[0, 6, 1], yr=[0, 64, 8], xlabel="x", ylabel="y", curves=[dict(f="2*x", label="y = 2x  (a line)"), dict(f="2**x", label="y = 2ˣ  (exponential)", col=4)],
 points=[dict(p=[6, 64], label="64", dir="L"), dict(p=[6, 12], label="12", dir="U")],
 steps=[None, {"curves": [0], "note": "The line: add 2 at each step"}, {"curves": [1], "note": "The exponential: multiply by 2 at each step"}, {"points": [0, 1]}, {"note": "Repeated doubling"}])
add("table", ["Numbers make the difference clear. Here are a line, a square, and an exponential, side by side.",
 "At x equals one, they are almost the same.",
 "At five, the exponential is already ahead.",
 "At ten, it has passed one thousand.",
 "And at twenty, it has passed one million, while the line has only reached forty. An exponential always wins in the end."],
 ch="Line, square, exponential", head="Line, square, exponential", cols=["x", "2x", "x²", "2ˣ"], widths=[2.4, 2.8, 2.8, 4.2],
 rows=[["1", "2", "1", "2"], ["5", "10", "25", "32"], ["10", "20", "100", "1,024"], ["20", "40", "400", "1,048,576"]])
plot("The logarithm: y = log(x)", ["The third curve is the logarithm, or log for short. It is the exponential, backwards.",
 "The exponential asks: two to the power three is what? The log asks the opposite: two to which power gives eight? The answer is three.",
 "In A I, the usual base is not two, but a special number called e, about two point seven two. The log of e is one, and the log of one is zero.",
 "Look at the shape. A log grows, but more and more slowly. It squeezes huge numbers into small ones.",
 "And below one, the log is negative. A I uses logs all the time to work with probabilities, which are tiny numbers between zero and one."],
 xr=[0, 8, 1], yr=[-3, 3, 1], xlabel="x", ylabel="y", curves=[dict(f="np.log(x)", label="y = log(x)", dom=[0.05, 8], col=2)],
 points=[dict(p=[1, 0], label="log(1) = 0", dir="DR"), dict(p=[2.718, 1], label="log(e) = 1", dir="UL")], show0=dict(curves=[0]),
 steps=[None, {"note": "log undoes the exponential"}, {"points": [0, 1], "note": "e is about 2.72"}, {"note": "Grows more and more slowly"}, {"note": "Below 1, the log is negative"}])
code("Three curves in NumPy", ["Here are all three in Num pie.",
 "Two stars mean to the power of. So x star star two squares each value: one, four, nine.",
 "And two star star x is the exponential: two, four, eight.",
 "The function exp is e to the power x. This is the exponential you'll see most often.",
 "And log undoes it. The log of e to the x gives back x: one, two, three."],
 ["import numpy as np", "x = np.array([1, 2, 3])", "print(x ** 2)", "print(2 ** x)", "print(np.round(np.exp(x), 2))", "print(np.log(np.exp(x)))"], ["[1 4 9]", "[2 4 8]", "[ 2.72  7.39 20.09]", "[1. 2. 3.]"],
 [None, {"hl": [2], "out": 1, "note": "x ** 2: the square"}, {"hl": [3], "out": 2, "note": "2 ** x: the exponential"}, {"hl": [4], "out": 3, "note": "np.exp(x): e to the power x"}, {"hl": [5], "out": 4, "note": "np.log undoes np.exp"}], ch="Curves in NumPy")
worked(4, "doubling every day", "A video has 100 views,\nand the number doubles every day.\nHow many views after 10 days?\nWhen does it pass 1 million?", "an exponential, forwards and backwards",
 ["Let's work through an example. A video has one hundred views, and the number doubles every day.",
  "How many views does it have after ten days? And on which day does it pass one million? The first question needs an exponential. The second needs a logarithm."])
code("The program", ["Here is the program.",
 "After d days, the views have doubled d times. So the function is one hundred, times two to the power d.",
 "After ten days: one hundred and two thousand, four hundred views.",
 "For the second question, we need two to the power d to reach ten thousand, because one hundred times ten thousand is one million. Which power is that? That is a logarithm. Log two of ten thousand is thirteen point two nine.",
 "Days are whole numbers, so we round up. On day fourteen, the video passes one million."],
 ["import math", "def views(d):", "    return 100 * 2 ** d", "print(views(10))", "print(round(math.log2(1_000_000 / 100), 2))", "print(views(13), views(14))"], ["102400", "13.29", "819200 1638400"],
 [None, {"hl": [1, 2], "note": "f(d) = 100 × 2ᵈ"}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2, "note": "2 to which power gives 10,000?"}, {"hl": [5], "out": 3, "note": "Day 14 is the first above 1 million"}], ch="The program")
add("table", ["Let's trace the days.",
 "On day zero, there are one hundred views.",
 "On day one, two hundred. On day two, four hundred. So far, nothing special.",
 "By day ten, one hundred and two thousand.",
 "On day thirteen, eight hundred and nineteen thousand. Still below one million.",
 "And on day fourteen, more than one point six million. Most of the growth arrives in the last few steps. That is typical of an exponential."],
 ch="Step by step", head="Step by step: 100 × 2ᵈ", cols=["Day d", "2ᵈ", "Views"], widths=[3.0, 4.0, 4.4],
 rows=[["0", "1", "100"], ["1, 2", "2, 4", "200, 400"], ["10", "1,024", "102,400"], ["13", "8,192", "819,200"], ["14", "16,384", "1,638,400"]])
tips(["Result: 102,400 views on day 10; 1 million passed on day 14", "Tip: \"doubles\" or \"grows by 10%\" means an exponential", "Tip: to find the power, use a logarithm"],
 ["The result: one hundred and two thousand, four hundred views on day ten, and one million is passed on day fourteen.",
  "A tip. Words such as doubles, or grows by ten percent, are the signs of an exponential.",
  "Another tip. When the unknown is the power, the tool is a logarithm."])
mistakes(["Confusing x² with 2ˣ", "Writing 2 ^ x in Python: the power sign is **", "Taking the log of zero or of a negative number"],
 ["Three mistakes to avoid.", "First, confusing x squared with two to the power x. They look alike on paper, and behave completely differently.",
  "Second, writing the power with a little hat sign in Python. That sign does something else. The power sign is two stars.",
  "Third, taking the log of zero, or of a negative number. It does not exist, and your program will complain."])
practice("What is log₂(8)?\nAnd what is log₂(1)?",
 "3 and 0\n2³ = 8,   and   2⁰ = 1",
 ["Your turn.", "What is log two of eight? And what is log two of one?", "Pause and think.",
  "Three, and zero.", "Two to the power three is eight, so the log is three. And any number to the power zero is one, so the log of one is always zero."], a_at=3)

# ---------------- Lesson 5
section(5, "The Functions Inside AI", "ReLU, sigmoid, and chains of functions",
 ["Lesson 5. The functions inside A I.", "You now know lines and curves. A neural network is built by joining the two: a line, followed by a simple curve, repeated many times."], "Lesson 5: The functions inside AI")
add("bullets", ["Why does a network need curves at all?",
 "Because a line, followed by another line, is still just a line. You could stack a thousand of them, and gain nothing.",
 "So after each line, a network applies a small curved function, called an activation function.",
 "That bend is what lets a network learn complicated patterns, such as a face, or the meaning of a sentence.",
 "There are two activation functions that everyone should know: Ray-loo, and sigmoid."],
 ch="Why networks need curves", head="Why networks need curves",
 items=["A line after a line is still a line", "An activation function adds a bend", "Bends let a network learn complex patterns", "The two most famous: ReLU and sigmoid"])
plot("ReLU: keep the positive part", ["Ray-loo is the simplest curve you can imagine.",
 "If the input is negative, the output is zero.",
 "If the input is positive, the output is the input itself, unchanged.",
 "As a formula: the larger of zero and x. Two straight pieces, with one bend at zero.",
 "It is very fast to compute, and it works surprisingly well. Most modern networks, including language models, use Ray-loo or a close relative."],
 xr=[-4, 4, 1], yr=[-1, 4, 1], xlabel="x", ylabel="y", curves=[dict(f="max(0, x)", label="y = max(0, x)", col=2)],
 points=[dict(p=[-3, 0], label="relu(-3) = 0", dir="U"), dict(p=[3, 3], label="relu(3) = 3", dir="L")], show0=dict(curves=[0]),
 steps=[None, {"points": [0], "note": "Negative input: the output is 0"}, {"points": [1], "note": "Positive input: unchanged"}, {"note": "relu(x) = max(0, x)"}, {"note": "Fast, simple, used everywhere"}])
plot("Sigmoid: squeeze into 0 to 1", ["The sigmoid is a smooth curve in the shape of an S.",
 "Its formula uses the exponential from Lesson 4: one, divided by one plus e to the minus x.",
 "For a large negative input, the output is close to zero. For a large positive input, it is close to one.",
 "And at zero, it is exactly one half.",
 "So the sigmoid takes any number at all, and squeezes it between zero and one. That is perfect for a probability. When a model says, ninety percent spam, a sigmoid produced that number."],
 xr=[-6, 6, 2], yr=[0, 1, 0.25], xlabel="x", ylabel="y", curves=[dict(f="1/(1+np.exp(-x))", label="y = 1 / (1 + e⁻ˣ)", col=3)],
 points=[dict(p=[0, 0.5], label="(0, 0.5)", dir="R"), dict(p=[-6, 0.0025], label="near 0", dir="UR"), dict(p=[6, 0.9975], label="near 1", dir="DL")], show0=dict(curves=[0]),
 steps=[None, {"note": "sigmoid(x) = 1 / (1 + e⁻ˣ)"}, {"points": [1, 2]}, {"points": [0], "note": "sigmoid(0) = 0.5"}, {"note": "Any number becomes a probability"}])
code("ReLU and sigmoid in NumPy", ["Each one takes a single line of Num pie.",
 "Ray-loo is the maximum of zero and z.",
 "The sigmoid is one, divided by one plus exp of minus z.",
 "Let's try three inputs: minus two, zero, and two.",
 "Ray-loo gives zero, zero, and two. The negative input is cut off.",
 "The sigmoid gives zero point one two, zero point five, and zero point eight eight. All three lie between zero and one."],
 ["import numpy as np", "def relu(z):", "    return np.maximum(0, z)", "def sigmoid(z):", "    return 1 / (1 + np.exp(-z))", "z = np.array([-2.0, 0.0, 2.0])", "print(relu(z))", "print(np.round(sigmoid(z), 2))"], ["[0. 0. 2.]", "[0.12 0.5  0.88]"],
 [None, {"hl": [1, 2], "note": "relu(z) = max(0, z)"}, {"hl": [3, 4], "note": "sigmoid(z) = 1 / (1 + e⁻ᶻ)"}, {"hl": [5]}, {"hl": [6], "out": 1}, {"hl": [7], "out": 2, "note": "Always between 0 and 1"}], ch="ReLU and sigmoid in NumPy")
add("flow", ["Now we can build a neuron, the building block of every neural network. It is two functions in a row.",
 "An input, x, goes in.",
 "The first function is a line. It computes z equals w x plus b.",
 "The second function is an activation. It takes z, and gives the final output, which we call a.",
 "The output of one function becomes the input of the next. This is called composition, and a deep network is simply a very long chain of it."],
 ch="A neuron: two functions in a row", head="A neuron: two functions in a row", steps=["Input\nx", "A line\nz = wx + b", "A curve\na = sigmoid(z)"], note="Composition: a = sigmoid(wx + b)", at=[1, 2, 3, 4])
worked(5, "one neuron, by hand", "A neuron has w = 0.8 and b = -4.\nIt predicts whether a student passes.\nA student studied 6 hours.\nWhat does the neuron say?", "the line first, then the sigmoid",
 ["Let's work through an example. A neuron has a weight of zero point eight, and a bias of minus four. Its job is to predict whether a student passes an exam, from the hours they studied.",
  "A student studied six hours. What does the neuron say? We'll compute the line first, and then the sigmoid."])
code("The program", ["Here is the program.",
 "The two parameters: the weight, and the bias.",
 "The neuron computes the line, z, and then passes z through the sigmoid.",
 "For six hours, the output is zero point six nine. The neuron gives this student a sixty-nine percent chance of passing.",
 "Now let's try other students. Each row shows the hours, the value of z, and the output. Two hours give only eight percent. Five hours give exactly fifty. And eight hours give ninety-two percent."],
 ["import math", "w, b = 0.8, -4", "def neuron(x):", "    z = w * x + b", "    return 1 / (1 + math.exp(-z))", "print(round(neuron(6), 2))", "for h in [2, 5, 8]:", "    z = round(w * h + b, 1)", "    print(h, z, round(neuron(h), 2))"], ["0.69", "2 -2.4 0.08", "5 0.0 0.5", "8 2.4 0.92"],
 [None, {"hl": [1], "note": "The parameters"}, {"hl": [2, 3, 4], "note": "A line, then the sigmoid"}, {"hl": [5], "out": 1, "note": "A 69% chance of passing"}, {"hl": [6, 7, 8], "out": 4, "note": "hours, z, output"}], ch="The program")
add("table", ["Let's trace the student who studied six hours.",
 "The line: zero point eight times six is four point eight. Add the bias, minus four, and z is zero point eight.",
 "The sigmoid needs e to the power minus zero point eight, which is about zero point four five.",
 "One plus that is one point four five.",
 "And one divided by one point four five is zero point six nine."],
 ch="Step by step", head="Step by step: the neuron for x = 6", cols=["Step", "Calculation", "Result"], widths=[3.6, 5.4, 2.8],
 rows=[["The line: z", "0.8 × 6 - 4", "0.8"], ["e to the -z", "e⁻⁰·⁸", "0.45"], ["Add 1", "1 + 0.45", "1.45"], ["Divide: a", "1 / 1.45", "0.69"]])
tips(["Result: the neuron says 0.69, a 69% chance of passing", "Tip: z = 0 is the tipping point: the sigmoid gives 0.5", "Tip: work from the inside out: the line first"],
 ["The result: the neuron says zero point six nine. A sixty-nine percent chance of passing.",
  "A tip. z equals zero is the tipping point, where the sigmoid gives exactly one half. Here, that happens at five hours.",
  "Another tip. With a chain of functions, always work from the inside out. The line first, then the activation."])
mistakes(["Applying the activation before the line", "Forgetting the minus sign in e⁻ᶻ", "Reading a sigmoid output as a yes or no, not a probability"],
 ["Three mistakes to avoid.", "First, applying the activation before the line. The order of a composition matters.",
  "Second, forgetting the minus sign in the sigmoid. Without it, the curve is flipped.",
  "Third, reading the output as a plain yes or no. Zero point six nine is a probability, and it carries useful doubt."])
practice("A neuron has w = 2, b = -6, and uses ReLU.\nWhat is its output for x = 2?  And for x = 5?",
 "0 and 4\nx = 2:  z = -2,  relu(-2) = 0\nx = 5:  z = 4,   relu(4) = 4",
 ["Your turn.", "A neuron has a weight of two, a bias of minus six, and it uses Ray-loo. What is its output for x equals two? And for x equals five?", "Pause and think.",
  "Zero, and four.", "For x equals two, the line gives four minus six, which is minus two, and Ray-loo turns that into zero. For x equals five, the line gives ten minus six, which is four, and Ray-loo leaves it unchanged."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 1 together with one complete program.", "It uses notation, functions, a straight line, and a square, to answer a question at the heart of machine learning: which model fits the data best?"],
 ch="Putting Unit 1 together: which line fits best?", tag="Putting Unit 1 together", color="#ffd166", title="Which Line Fits Best?", sub="measuring a model with a function")
add("flow", ["Here is the problem. Five students studied for one, two, three, four, and five hours. Their exam scores were fifty-five, sixty, seventy, seventy-six, and eighty-six.",
 "Two people each suggest a line to predict the score from the hours. Model A says eight x plus forty-five. Model B says ten x plus forty. Which is better?",
 "The plan has four steps. Store the data.",
 "Write the model as a function.",
 "Write a second function that measures how wrong a model is.",
 "And compare the two models, then use the better one."],
 ch="The problem", head="The problem: which line fits best?", steps=["1. Data:\nx and y", "2. The model:\nwx + b", "3. The error:\none number", "4. Compare,\nthen predict"], note="Model A: 8x + 45      Model B: 10x + 40", at=[2, 3, 4, 5, 5])
code("Step 1: the data", ["Step one. The data.",
 "x holds the hours studied, and y holds the real scores. Five students, so n is five."],
 ["import numpy as np", "x = np.array([1, 2, 3, 4, 5])", "y = np.array([55, 60, 70, 76, 86])"], [],
 [None, {"hl": [1, 2], "note": "x: the inputs.  y: the real outputs"}], ch="Step 1: the data", run=False)
code("Step 2: the model", ["Step two. The model.",
 "It is our straight line: w x plus b. The weight and the bias are passed in, so the same function can play Model A, or Model B."],
 ["def predict(x, w, b):", "    return w * x + b"], [],
 [None, {"hl": [0, 1], "note": "f(x) = wx + b"}], ch="Step 2: the model", run=False)
code("Step 3: the error", ["Step three. A function that measures the error.",
 "For each student, the error is the real score, minus the predicted score.",
 "We square each error, so that all of them are positive, and large mistakes count more. Then we take the mean.",
 "This is called the mean squared error. In notation: one over n, times sigma, of the errors squared. It turns a whole model into one number. The smaller, the better."],
 ["def mse(w, b):", "    errors = y - predict(x, w, b)", "    return (errors ** 2).mean()"], [],
 [None, {"hl": [1], "note": "error = real - predicted"}, {"hl": [2], "note": "Square, then take the mean"}, {"hl": [0, 1, 2], "note": "MSE = (1/n) Σ (yᵢ - f(xᵢ))²"}], ch="Step 3: the error", run=False)
code("Step 4: compare, then predict", ["Step four. Compare.",
 "We print the error of Model A, and the error of Model B.",
 "And we ask the better model for a new prediction: a student who studies six hours."],
 ['print("A:", mse(8, 45))', 'print("B:", mse(10, 40))', "print(predict(6, 8, 45))"], [],
 [None, {"hl": [0, 1], "note": "One number for each model"}, {"hl": [2], "note": "A prediction for 6 hours"}], ch="Step 4: compare", run=False)
code("The complete program, running", ["Here is the complete program, and a real run.",
 "Model A has a mean squared error of one point six. Its predictions are off by only a point or two.",
 "Model B has an error of eleven point four. That is seven times worse.",
 "So Model A wins, and for six hours of study, it predicts a score of ninety-three.",
 "Notice what just happened. We did not argue about which line looks better. We wrote a function that gives each model a number, and the numbers decided."],
 ["import numpy as np", "x = np.array([1, 2, 3, 4, 5])", "y = np.array([55, 60, 70, 76, 86])", "def predict(x, w, b):", "    return w * x + b", "def mse(w, b):", "    errors = y - predict(x, w, b)", "    return (errors ** 2).mean()", 'print("A:", mse(8, 45))', 'print("B:", mse(10, 40))', "print(predict(6, 8, 45))"],
 ["A: 1.6", "B: 11.4", "93"],
 [None, {"hl": [8], "out": 1}, {"hl": [9], "out": 2}, {"hl": [10], "out": 3}, {"hl": []}], ch="The complete program", side=True, maxh=5.3, y=-0.6)
plot("The two models, as a graph", ["Here is the same result as a picture.",
 "The dots are the five students.",
 "Model A passes close to every dot.",
 "Model B starts too low, and ends too high. Its line is too steep.",
 "The mean squared error measures exactly what your eyes see: how far the dots are from the line."],
 xr=[0, 6, 1], yr=[40, 100, 10], xlabel="hours", ylabel="score",
 curves=[dict(f="8*x+45", label="A:  y = 8x + 45\nerror 1.6", col=2), dict(f="10*x+40", label="B:  y = 10x + 40\nerror 11.4", col=4)],
 points=[dict(p=[1, 55]), dict(p=[2, 60]), dict(p=[3, 70]), dict(p=[4, 76]), dict(p=[5, 86])],
 steps=[None, {"points": [0, 1, 2, 3, 4]}, {"curves": [0]}, {"curves": [1]}, {"note": "The error: how far the dots are from the line"}], ch="The two models as a graph")
add("bullets", ["This small program contains the whole idea of machine learning.",
 "A model is a function with parameters. Ours had two. A large language model has billions.",
 "A second function, called the loss, measures how wrong the model is. The mean squared error is one of the most common.",
 "Training means searching for the parameters that make the loss as small as possible.",
 "We tried only two lines. How do you search among all possible lines, quickly? That needs slopes of curves, called derivatives, and a method called gradient descent. They are Units 4 and 5 of this course."],
 ch="The same idea in modern AI", head="The same idea in modern AI",
 items=["A model: a function with parameters", "A loss: a function that measures the error", "Training: find the parameters with the smallest loss", "How? Derivatives and gradient descent (Units 4, 5)"])
add("table", ["Here are the key terms from this unit.",
 "Sigma means: add up all the values.",
 "A function is a rule, from an input to an output.",
 "A parameter is a number inside the rule, such as a weight or a bias.",
 "The slope says how strongly the output reacts to the input.",
 "An activation function is a simple curve, such as Ray-loo or sigmoid.",
 "And the loss is one number that says how wrong a model is."],
 ch="Key terms from Unit 1", head="Key terms from Unit 1", cols=["Term", "Meaning"], widths=[3.4, 8.8],
 rows=[["Sigma, Σ", "Add up all the values"], ["Function", "A rule from an input to an output"], ["Parameter", "A number inside the rule: a weight or a bias"], ["Slope", "How strongly the output reacts to the input"], ["Activation", "A simple curve: ReLU, sigmoid"], ["Loss", "One number: how wrong the model is"]])
add("bullets", ["Here is Unit 1 in four lines.",
 "Sigma is a loop that adds, and the weighted sum is everywhere.",
 "A model is a function, and y equals w x plus b is the simplest one.",
 "Squares, exponentials and logs are the curves to know. Ray-loo and sigmoid turn a line into a neuron.",
 "And a loss function turns the question, how good is this model, into a single number."],
 ch="Unit 1 in four lines", head="Unit 1 in four lines",
 items=["Σ is a loop that adds;  Σ wᵢxᵢ is everywhere", "A model is a function;  y = wx + b is the simplest", "Curves: x², eˣ, log;  activations: ReLU, sigmoid", "A loss function: one number for a whole model"])
practice("Model C is  f(x) = 8x + 46.\nIts errors on the five students are  1, -2, 0, -2, 0.\nWhat is its mean squared error? Does it beat Model A (1.6)?",
 "1.8, so no.\n(1 + 4 + 0 + 4 + 0) / 5 = 9 / 5 = 1.8\nModel A, with 1.6, is still the best.",
 ["One last question for you.", "Model C is eight x plus forty-six. Its errors on the five students are one, minus two, zero, minus two, and zero. What is its mean squared error? And does it beat Model A, which scored one point six?",
  "Pause and think.", "One point eight. So no.", "Square each error: one, four, zero, four, zero. The sum is nine, and nine divided by five is one point eight. That is close, but Model A is still the best of the three."], a_at=3)
add("outro", ["That's Unit 1 of Math for A I. You can now read the notation, and you know what a model really is: a function.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, in Unit 2, we meet vectors: the lists of numbers that carry all the data in A I."], next="Next: Unit 2, Vectors")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "plot": assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
