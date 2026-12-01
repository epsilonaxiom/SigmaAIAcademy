from py_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="py_ai_u4", course=COURSE, unit_no=4, unit="Functions and Modules", units=UNITS,
 title="Python for AI, Unit 4: Functions, Return Values, Parameters, Scope and Modules for Beginners",
 summary="Learn to package Python code into functions and to use the modules that AI is built on. See how to define and call a function, how return hands a result back, how default values and keyword arguments work, what local variables are, how to import math and random, and how small functions combine into a toolkit. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program that evaluates a spam model at different thresholds. Every program shown has been run, and its real output is on screen.",
 prev="Python Programming for AI, Unit 3: Lists and Dictionaries", next="Python Programming for AI, Unit 5: Working with Text and Files",
 tags="python for AI, python functions, python def, python return, python parameters, default arguments, keyword arguments, python scope, python import, python math module, python random seed, sigmoid function, learn python, Sigma AI Academy",
 hashtags="#Python #AI #LearnPython",
 thumb=("PYTHON FOR AI  ·  UNIT 4", "FUNCTIONS", "AND MODULES", "def, return, import"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Python Programming for AI, Unit 4: Functions and Modules.",
 "You have been using functions since Unit 1: print, len, round and many more. In this unit, you'll write your own. Then you'll borrow thousands of others, by importing modules. This is how every A I library is organised.",
 "First, you'll define and call a function.",
 "Then you'll make a function hand back a result, with return.",
 "You'll look closely at parameters, and at where variables live.",
 "You'll import modules, such as math and random.",
 "And you'll combine small functions into a toolkit.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 4: Functions and Modules",
 topics=["1  Defining and calling functions", "2  Return values", "3  Parameters and scope", "4  Modules and import", "5  Functions that work together"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Defining and Calling Functions", "giving a name to a block of code",
 ["Lesson 1. Defining and calling functions.", "A function is a named block of code. You write it once, and then you can run it as many times as you like, just by using its name."], "Lesson 1: Defining and calling functions")
code("Defining a function", ["Here is how to define a function.",
 "The first line starts with the word def, short for define. Then comes the name, a pair of brackets, and a colon.",
 "The indented lines underneath are the body. Defining a function does not run the body. It only teaches Python the new name.",
 "To run it, we call the function: its name, followed by brackets.",
 "Each call runs the body once. Two calls, two lines of output."],
 ["def greet():", '    print("Hello from a function")', "greet()", "greet()"], ["Hello from a function", "Hello from a function"],
 [None, {"hl": [0], "note": "def  name  brackets  colon"}, {"hl": [1], "note": "The body: it does not run yet"}, {"hl": [2], "out": 1, "note": "A call: the name, then brackets"}, {"hl": [3], "out": 2}], ch="def", csc=0.6)
code("Parameters: giving a function its data", ["Most functions need some data to work on. We pass it in through parameters.",
 "This function has two parameters, name and accuracy. They are listed inside the brackets, and they behave like variables that exist only inside the function.",
 "When we call the function, we give a value for each parameter, in the same order. These values are called arguments.",
 "So the first call prints the cat detector at eighty-seven percent.",
 "And the second call reuses the same code, with different data. That is the whole point of a function."],
 ["def report(name, accuracy):", '    print(f"{name}: {accuracy:.0%}")', 'report("cat detector", 0.87)', 'report("spam filter", 0.93)'], ["cat detector: 87%", "spam filter: 93%"],
 [None, {"hl": [0], "note": "Parameters: name and accuracy"}, {"hl": [2], "note": "Arguments: the values, in the same order"}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2, "note": "Same code, different data"}], ch="Parameters and arguments", csc=0.56)
add("flow", ["Let's slow down, and watch what happens during a call.",
 "Python reaches the call, and works out the value of each argument.",
 "It jumps to the function, and gives those values to the parameters.",
 "It runs the body, from top to bottom.",
 "When the body ends, Python jumps back to the place of the call, and continues from there. The parameters disappear until the next call."],
 ch="What happens during a call", head="What happens during a call", steps=["1. The call:\nevaluate the\narguments", "2. Parameters\nreceive the\nvalues", "3. The body\nruns", "4. Back to\nthe caller"], note="Every call follows these four steps")
add("bullets", ["Why bother with functions? There are four good reasons.",
 "Reuse. Write the code once, and call it from anywhere.",
 "Names. A good name, such as accuracy or normalise, tells the reader what the code does, without reading how.",
 "One place to fix. If there is a mistake, you correct it once, and every call is corrected.",
 "And testing. A small function can be checked on its own. Real A I programs are hundreds of small functions, each doing one job."],
 ch="Why use functions", head="Why use functions?",
 items=["Reuse: write once, call anywhere", "Names: say what the code does", "One place to fix a mistake", "Small pieces are easy to test"])
code("Define before you call", ["One rule about order.",
 "Python runs a file from top to bottom. Here the call comes first.",
 "At that moment, Python has not yet seen the definition, so it stops with a name error.",
 "The fix is to put the definitions at the top of the file, and the calls below them."],
 ["show()", "def show():", '    print("hi")'], ["NameError: name 'show' is not defined"],
 [None, {"hl": [0], "note": "The call comes before the definition"}, {"out": 1}, {"note": "Definitions at the top, calls below"}], ch="Define before you call", err=True, csc=0.6, stack=True)
worked(1, "a function that reports a share", "A function takes a part and a whole,\nand prints the share as a percentage.", "Use it for 174 of 200, and for 45 of 60.",
 ["Let's work through an example. We'll write a function that takes a part and a whole, and prints the share as a percentage.", "Then we'll use it twice: for one hundred and seventy-four of two hundred, and for forty-five of sixty."])
code("The program", ["Here is the program.",
 "The function has two parameters: part and whole.",
 "The body calculates the share, and prints one formatted line.",
 "Then two calls, with two pairs of arguments.",
 "Eighty-seven percent, and seventy-five percent."],
 ["def show_share(part, whole):", "    share = part / whole", '    print(f"{part} of {whole} is {share:.1%}")', "show_share(174, 200)", "show_share(45, 60)"], ["174 of 200 is 87.0%", "45 of 60 is 75.0%"],
 [None, {"hl": [0]}, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [3, 4], "out": 2}], ch="The program", csc=0.6)
add("table", ["Let's trace the two calls.",
 "First call. Part receives one hundred and seventy-four, and whole receives two hundred. The order of the arguments decides which is which.",
 "Share is zero point eight seven, and the line is printed.",
 "Second call. The parameters start fresh. Part is forty-five, and whole is sixty.",
 "Share is zero point seven five."],
 ch="Step by step", head="Step by step: the trace table", cols=["Call", "part", "whole", "share", "Printed"], widths=[3.6, 1.6, 1.8, 1.8, 3.6],
 rows=[["show_share(174, 200)", "174", "200", "0.87", "174 of 200 is 87.0%"], ["show_share(45, 60)", "45", "60", "0.75", "45 of 60 is 75.0%"]])
tips(["Result: 87.0% and 75.0%, from one function", "Tip: name a function with a verb: show_share, load_data, train", "Tip: if you copy and paste code, it probably wants to be a function"],
 ["The result: eighty-seven percent, and seventy-five percent, from one function.",
  "A tip. Name a function with a verb, because a function does something: show share, load data, train.",
  "Another tip. If you find yourself copying and pasting code, it probably wants to be a function."])
mistakes(["Forgetting the brackets in a call: greet does nothing, greet() runs it", "Giving the wrong number of arguments: a TypeError", "Giving the arguments in the wrong order"],
 ["Three mistakes to avoid.", "First, forgetting the brackets in a call. The name alone does nothing.",
  "Second, giving the wrong number of arguments. Python reports a type error.",
  "Third, giving the arguments in the wrong order. Python cannot notice that. You simply get a wrong answer."])
practice("What does this program print?",
 "9, on three separate lines  (the body runs once for each call)",
 ["Your turn.", "A function prints its parameter times three. It is called three times, with the same argument. What does the program print?", "Pause and think.",
  "It prints nine, three times.", "The body runs once for each call."], a_at=3,
 qcode=["def triple(n):", "    print(n * 3)", "for i in range(3):", "    triple(3)"])

# ---------------- Lesson 2
section(2, "Return Values", "getting an answer back",
 ["Lesson 2. Return values.", "So far, our functions have printed their results. But most functions should hand the result back to the code that called them, so that it can be used. That is the job of return."], "Lesson 2: Return values")
code("return", ["Here is a function that returns a value.",
 "The word return sends a value back to the caller, and ends the function.",
 "So the call itself now has a value. Square of four is worth sixteen, and we can store it in a variable.",
 "We print it: sixteen.",
 "And because a call has a value, we can use it inside a larger expression. Nine plus four is thirteen. This is exactly how len and round have behaved all along."],
 ["def square(x):", "    return x * x", "result = square(4)", "print(result)", "print(square(3) + square(2))"], ["16", "13"],
 [None, {"hl": [1], "note": "return sends a value back to the caller"}, {"hl": [2], "note": "The call square(4) is worth 16"}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2, "note": "A call can be part of an expression"}], ch="return", csc=0.58)
code("print is not return", ["Printing and returning are easy to confuse, so let's compare them directly.",
 "The first function prints the sum. The second returns it.",
 "We call the first, and try to store its result. The five appears on the screen, because the function printed it.",
 "We call the second. Nothing is printed, but the value comes back.",
 "Now look at the two variables. y holds five. But x holds None, Python's word for nothing. A function without a return gives back None. Print shows a value to a person. Return gives a value to the program."],
 ["def add_print(a, b):", "    print(a + b)", "def add_return(a, b):", "    return a + b", "x = add_print(2, 3)", "y = add_return(2, 3)", "print(x, y)"], ["5", "None 5"],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4], "out": 1}, {"hl": [5], "note": "Nothing printed: the value comes back"}, {"hl": [6], "out": 2, "note": "print shows a person; return gives the program"}], ch="print is not return", csc=0.54)
code("return ends the function", ["Return also ends the function at once. Nothing after it runs.",
 "This function has two returns. If the score is at least zero point five, the first one runs, and the function is over.",
 "Otherwise, Python carries on to the second return.",
 "So zero point eight gives spam, and zero point two gives okay. We did not need an else, because the first return already left the function."],
 ["def label(score):", "    if score >= 0.5:", '        return "spam"', '    return "ok"', "print(label(0.8))", "print(label(0.2))"], ["spam", "ok"],
 [None, {"hl": [1, 2], "note": "return leaves the function immediately"}, {"hl": [3]}, {"hl": [4, 5], "out": 2}], ch="return ends the function", csc=0.58)
code("Returning two values", ["A function can return more than one value. Separate them with a comma.",
 "This function returns the smallest and the largest value of a list.",
 "Python packs the two values into a tuple, which you met in Unit 3. And we unpack it straight away into two variables.",
 "Low is zero point four, and high is zero point nine. You will see this pattern constantly in A I libraries: a function that returns the training data and the test data together, for example."],
 ["def min_max(values):", "    return min(values), max(values)", "low, high = min_max([0.9, 0.4, 0.7])", "print(low, high)"], ["0.4 0.9"],
 [None, {"hl": [1], "note": "Two values, separated by a comma"}, {"hl": [2], "note": "Unpack the tuple into two names"}, {"hl": [3], "out": 1}], ch="Returning two values", csc=0.62, stack=True)
worked(2, "the mean of a list", "Write a function mean(values) that returns\nthe average of a list of numbers.", "Use it on [80, 90, 70] and on [1, 2].",
 ["Let's work through an example. We'll write a function called mean, that returns the average of a list of numbers.", "Then we'll use it on two lists."])
code("The program", ["Here is the program.",
 "The function takes one parameter, a list.",
 "Inside, we use the accumulator pattern to add up the values.",
 "Then we return the total divided by the number of values.",
 "The calls sit inside print, so the returned values are printed: eighty point zero, and one point five."],
 ["def mean(values):", "    total = 0", "    for v in values:", "        total += v", "    return total / len(values)", "print(mean([80, 90, 70]))", "print(mean([1, 2]))"], ["80.0", "1.5"],
 [None, {"hl": [0]}, {"hl": [1, 2, 3]}, {"hl": [4]}, {"hl": [5, 6], "out": 2}], ch="The program", csc=0.56)
add("table", ["Let's trace the first call.",
 "The parameter, values, receives the list eighty, ninety, seventy.",
 "The loop runs three times. The total goes to eighty, one hundred and seventy, and two hundred and forty.",
 "The length is three.",
 "So the function returns two hundred and forty divided by three: eighty point zero. That value replaces the call, and print shows it."],
 ch="Step by step", head="Step by step: mean([80, 90, 70])", cols=["Step", "What happens", "Value"], widths=[3.0, 6.0, 3.4],
 rows=[["Parameter", "values receives the list", "[80, 90, 70]"], ["Loop", "total: 80, 170, 240", "240"], ["len(values)", "three items", "3"], ["return", "240 / 3", "80.0"], ["print", "shows the returned value", "80.0"]])
tips(["Result: 80.0 and 1.5", "Tip: return the answer, and let the caller decide whether to print it", "Tip: a function that returns can be reused inside other calculations"],
 ["The result: eighty point zero, and one point five.",
  "A tip. Return the answer, and let the caller decide what to do with it: print it, store it, or pass it on.",
  "Another tip. A function that returns its result can be reused inside other calculations. A function that only prints cannot."])
mistakes(["Printing inside the function and then using its result: you get None", "Writing code after return, in the same block: it never runs", "Forgetting to use the returned value: mean(scores) alone does nothing visible"],
 ["Three mistakes to avoid.", "First, printing inside the function, and then trying to use its result. You get None.",
  "Second, writing code after return, in the same block. It never runs.",
  "Third, calling a function and ignoring what it returns. The answer is calculated, and thrown away."])
practice("What does this program print?",
 "7      (half(10) returns 5.0, and int(5.0) + 2 is 7)",
 ["Your turn.", "The function half returns its argument divided by two. What does this program print?", "Pause and think.",
  "Half of ten returns five point zero.", "int turns that into five, and five plus two is seven."], a_at=3,
 qcode=["def half(n):", "    return n / 2", "x = int(half(10)) + 2", "print(x)"])

# ---------------- Lesson 3
section(3, "Parameters and Scope", "flexible functions, and where variables live",
 ["Lesson 3. Parameters and scope.", "Real functions often have many settings. Python has two features that keep such functions easy to call: default values, and keyword arguments."], "Lesson 3: Parameters and scope")
code("Default values and keyword arguments", ["Here is a function with a default value.",
 "The parameter l r, for learning rate, is given a value in the definition. That makes it optional.",
 "If we call the function with only the epochs, the learning rate takes its default.",
 "If we pass a second argument, it replaces the default.",
 "We can also name the arguments in the call. These are keyword arguments. With names, the order no longer matters, and the call explains itself."],
 ["def train(epochs, lr=0.01):", '    print(f"epochs={epochs}, lr={lr}")', "train(10)", "train(10, 0.1)", "train(lr=0.5, epochs=3)"], ["epochs=10, lr=0.01", "epochs=10, lr=0.1", "epochs=3, lr=0.5"],
 [None, {"hl": [0], "note": "lr=0.01 is a default value: lr is optional"}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3, "note": "Keyword arguments: named, in any order"}], ch="Defaults and keyword arguments", csc=0.64)
add("bullets", ["You have already met keyword arguments. Remember sort, with reverse equals True?",
 "A I libraries use them everywhere. A single function for training a model can have twenty settings.",
 "Each has a sensible default, so a beginner can ignore most of them.",
 "And you change one by naming it. That is why A I code is full of lines such as: test size equals zero point two.",
 "When you read such a call, each name tells you what the value means."],
 ch="Keyword arguments in AI libraries", head="Keyword arguments in AI libraries",
 items=["scores.sort(reverse=True): you have used one already", "Library functions have many settings", "Each setting has a sensible default", "Change one by naming it: test_size=0.2"])
code("Local variables", ["Next: where do variables live?",
 "A variable created inside a function is local. It exists only while the function is running.",
 "The function works, and returns ten.",
 "But outside the function, the name result does not exist. Python gives a name error.",
 "This is a good thing. It means a function cannot accidentally damage the variables of the rest of the program. The region where a name can be used is called its scope."],
 ["def double(x):", "    result = x * 2", "    return result", "print(double(5))", "print(result)"], ["10", "NameError: name 'result' is not defined"],
 [None, {"hl": [1], "note": "result is local: it lives inside the function"}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}, {"note": "Scope: the region where a name can be used"}], ch="Local variables and scope", err=True, csc=0.56, stack=True)
code("Reading a global variable", ["The other direction is allowed. A function can read a variable that was created outside it. Such a variable is called global.",
 "Here the function uses rate, which is defined at the top of the file.",
 "It works: ten times zero point five is five point zero.",
 "But be careful with this. The result of the function now depends on something that is not visible in the call. It is clearer to pass the rate in as a parameter."],
 ["rate = 0.5", "def scale(x):", "    return x * rate", "print(scale(10))"], ["5.0"],
 [None, {"hl": [0, 2], "note": "rate is global: defined outside the function"}, {"hl": [3], "out": 1}, {"note": "Clearer: pass rate in as a parameter"}], ch="Global variables", csc=0.6)
code("Docstrings", ["One more habit of good programmers.",
 "The first line of a function body can be a string in triple quotation marks. It is called a docstring, and it describes what the function does.",
 "It does not change how the function runs.",
 "But tools can read it. Every function in every A I library has a docstring, and that is where the help text in your editor comes from."],
 ["def accuracy(correct, total):", '    """Return the fraction of correct answers."""', "    return correct / total", "print(accuracy(45, 50))", "print(accuracy.__doc__)"], ["0.9", "Return the fraction of correct answers."],
 [None, {"hl": [1], "note": "A docstring: what the function does"}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2, "note": "Editors and help() show this text"}], ch="Docstrings", csc=0.5, stack=True)
worked(3, "a learning rate schedule", "Training starts with a large learning rate\nand shrinks it in every epoch.", "Write lr_at(epoch) so that the rate starts at 0.1\nand halves in each epoch. Both numbers can be changed.",
 ["Let's work through an example. Training often starts with a large learning rate, and shrinks it in every epoch.", "We'll write a function, l r at, so that the rate starts at zero point one, and halves in each epoch. Both numbers should be changeable."])
code("The program", ["Here is the program.",
 "The epoch is required. The start value and the decay have defaults.",
 "The rate is the start value, times the decay to the power of the epoch.",
 "At epoch zero, we get the start value: zero point one. At epoch two, it has halved twice.",
 "And in the last call, we change the start value by name, and keep the default decay."],
 ["def lr_at(epoch, start=0.1, decay=0.5):", "    return start * decay ** epoch", "print(lr_at(0))", "print(lr_at(2))", "print(lr_at(1, start=1.0))"], ["0.1", "0.025", "0.5"],
 [None, {"hl": [0]}, {"hl": [1]}, {"hl": [2, 3], "out": 2}, {"hl": [4], "out": 3}], ch="The program", csc=0.64)
add("table", ["Let's trace the three calls.",
 "First call. Epoch is zero, and both defaults are used. Anything to the power zero is one, so the result is zero point one.",
 "Second call. Epoch is two. Zero point five squared is zero point two five, and zero point one times that is zero point zero two five.",
 "Third call. Start is one point zero, given by name. The decay keeps its default.",
 "One point zero, times zero point five to the power one, is zero point five."],
 ch="Step by step", head="Step by step: the trace table", cols=["Call", "epoch", "start", "decay", "Returns"], widths=[4.4, 1.6, 1.6, 1.6, 2.4],
 rows=[["lr_at(0)", "0", "0.1", "0.5", "0.1"], ["lr_at(2)", "2", "0.1", "0.5", "0.025"], ["lr_at(1, start=1.0)", "1", "1.0", "0.5", "0.5"]])
tips(["Result: 0.1, 0.025 and 0.5", "Tip: put required parameters first, then the ones with defaults", "Tip: use keyword arguments when a call has several numbers"],
 ["The result: zero point one, zero point zero two five, and zero point five.",
  "A tip. Put the required parameters first, and the ones with defaults after them. Python insists on this order.",
  "Another tip. When a call contains several numbers, name them. It prevents mix-ups."])
mistakes(["Putting a parameter without a default after one with a default", "Using a local variable outside its function", "Relying on global variables instead of parameters"],
 ["Three mistakes to avoid.", "First, putting a parameter without a default after one that has a default. That is a syntax error.",
  "Second, trying to use a local variable outside its function.",
  "Third, relying on global variables, when a parameter would be clearer."])
practice("What does this program print?",
 "8 32      (size keeps its default in the first call, and is replaced in the second)",
 ["Your turn.", "The function batches has a default for its second parameter. What does this program print?", "Pause and think.",
  "In the first call, size keeps its default, thirty-two. Two hundred and fifty-six, floor divided by thirty-two, is eight.", "In the second call, size is eight, so the answer is thirty-two."], a_at=3,
 qcode=["def batches(n, size=32):", "    return n // size", "print(batches(256), batches(256, size=8))"])

# ---------------- Lesson 4
section(4, "Modules and import", "using code that others have written",
 ["Lesson 4. Modules and import.", "A module is a file of ready-made functions. Python comes with hundreds of them, and the A I world has built thousands more. The word import brings one into your program."], "Lesson 4: Modules and import")
code("The math module", ["Let's import the math module, which comes with Python.",
 "After the import, we reach its contents with a dot: the module name, a dot, and the function name.",
 "The square root of sixteen is four point zero.",
 "The module also holds constants, such as pi.",
 "And it has the exponential function, and the natural logarithm. You will meet both again and again in machine learning."],
 ["import math", "print(math.sqrt(16))", "print(math.pi)", "print(math.exp(0))", "print(math.log(1))"], ["4.0", "3.141592653589793", "1.0", "0.0"],
 [{"hl": [0]}, {"note": "module . function"}, {"hl": [1], "out": 1}, {"hl": [2], "out": 2}, {"hl": [3, 4], "out": 4, "note": "exp and log: the workhorses of machine learning"}], ch="import math", csc=0.58)
code("A real AI function: the sigmoid", ["With math and def together, we can write a function that sits inside real neural networks. It is called the sigmoid.",
 "The formula is one, divided by one plus e to the power minus x.",
 "It takes any number, and squeezes it into the range between zero and one. That makes it perfect for turning a raw score into a probability.",
 "An input of zero gives exactly zero point five.",
 "A positive input gives more than a half: about zero point eight eight.",
 "And a negative input gives less than a half: about zero point one two."],
 ["import math", "def sigmoid(x):", "    return 1 / (1 + math.exp(-x))", "print(sigmoid(0))", "print(round(sigmoid(2), 3))", "print(round(sigmoid(-2), 3))"], ["0.5", "0.881", "0.119"],
 [None, {"hl": [2], "note": "1 / (1 + e^-x)"}, {"note": "Any number in, a value between 0 and 1 out"}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}, {"hl": [5], "out": 3}], ch="The sigmoid function", csc=0.56)
code("The random module, and seeds", ["A I depends on randomness: to shuffle data, to pick samples, and to set the starting weights of a network. The random module provides it.",
 "Rand int gives a random whole number between two limits.",
 "Choice picks one item from a list.",
 "And shuffle rearranges a list in place.",
 "But look at the second line. A seed fixes the starting point of the random numbers. With the same seed, the program gives the same results every time. That is how researchers make their experiments repeatable."],
 ["import random", "random.seed(42)", "print(random.randint(1, 6))", 'print(random.choice(["cat", "dog", "bird"]))', "data = [1, 2, 3, 4, 5]", "random.shuffle(data)", "print(data)"], ["6", "cat", "[2, 4, 5, 3, 1]"],
 [None, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4, 5, 6], "out": 3}, {"hl": [1], "note": "A seed makes the random results repeatable"}], ch="random and seeds", csc=0.62)
add("table", ["There are three ways to write an import.",
 "Import the whole module, and use its name as a prefix. This is the clearest.",
 "From the module, import particular names. Then you use them without a prefix.",
 "Or import the module under a shorter name, with the word as.",
 "You will see that last form at the top of almost every A I program: import num pie as n p, and import pandas as p d."],
 ch="Three ways to import", head="Three ways to import", cols=["You write", "Then you call"], widths=[6.4, 5.8], last_hl=False,
 rows=[["import math", "math.sqrt(16)"], ["from math import sqrt, pi", "sqrt(16)"], ["import statistics as st", "st.mean([80, 90, 70])"], ["import numpy as np   (Unit 6)", "np.array([1, 2, 3])"]])
code("from and as", ["Here are the other two forms, running.",
 "From math, we import two names. Now square root and pi work without a prefix.",
 "And we import the statistics module under the short name s t.",
 "It already contains a mean function. So the function we wrote in Lesson 2 exists in a module. That is typical: before writing a tool, check whether Python already has it."],
 ["from math import sqrt, pi", "import statistics as st", "print(sqrt(25))", "print(round(pi, 2))", "print(st.mean([80, 90, 70]))"], ["5.0", "3.14", "80"],
 [None, {"hl": [0, 2, 3], "out": 2, "note": "No prefix needed"}, {"hl": [1], "note": "as gives the module a short name"}, {"hl": [4], "out": 3, "note": "Check the standard library before writing your own"}], ch="from ... import, and as", csc=0.56)
add("compare", ["Modules come from two places.",
 "The standard library is installed together with Python.",
 "Math, random and statistics are part of it.",
 "You can import them at once, anywhere.",
 "Third-party libraries are written by other people, and installed separately, with a tool called pip.",
 "Num pie, pandas, scikit-learn and pie torch are all third-party.",
 "In Google Colab, they are already installed, so the import simply works. We start on them in Unit 6."],
 ch="Where modules come from", head="Where modules come from",
 left=dict(title="Standard library", items=["Installed with Python", "math, random, statistics", "Import and use at once"]),
 right=dict(title="Third-party libraries", items=["Installed separately with pip", "NumPy, pandas, scikit-learn", "Already installed in Colab"]))
worked(4, "the distance between two points", "A model turns each item into a point.\nSimilar items are close together.", "Write distance(a, b), and measure\n[0, 0] to [3, 4], and [1, 1] to [2, 2].",
 ["Let's work through an example. An A I model often turns each item into a point: a list of numbers. Similar items end up close together.", "We'll write a function that measures the distance between two points, and use it twice."])
code("The program", ["Here is the program.",
 "We import math, for the square root.",
 "The function takes two points. Each is a list with an x value, at index zero, and a y value, at index one.",
 "We take the difference in x, and the difference in y. Then Pythagoras: the square root of the sum of the squares.",
 "The first distance is five point zero. The second is about one point four one four."],
 ["import math", "def distance(a, b):", "    dx = a[0] - b[0]", "    dy = a[1] - b[1]", "    return math.sqrt(dx ** 2 + dy ** 2)", "print(distance([0, 0], [3, 4]))", "print(round(distance([1, 1], [2, 2]), 3))"], ["5.0", "1.414"],
 [None, {"hl": [0]}, {"hl": [1]}, {"hl": [2, 3, 4], "note": "Pythagoras: sqrt(dx² + dy²)"}, {"hl": [5, 6], "out": 2}], ch="The program", csc=0.6)
add("table", ["Let's trace the first call.",
 "a is zero, zero, and b is three, four.",
 "d x is zero minus three: minus three.",
 "d y is zero minus four: minus four.",
 "The squares are nine and sixteen. Squaring removes the minus signs. Their sum is twenty-five.",
 "And the square root of twenty-five is five point zero."],
 ch="Step by step", head="Step by step: distance([0, 0], [3, 4])", cols=["Line", "Calculation", "Value"], widths=[5.0, 4.4, 2.6],
 rows=[["dx = a[0] - b[0]", "0 - 3", "-3"], ["dy = a[1] - b[1]", "0 - 4", "-4"], ["dx ** 2 + dy ** 2", "9 + 16", "25"], ["math.sqrt(25)", "", "5.0"]])
tips(["Result: 5.0 and 1.414", "Tip: put all imports at the top of the file", "Tip: this distance is how AI finds similar items"],
 ["The result: five point zero, and about one point four one four.",
  "A tip. Put all your imports at the top of the file, so a reader sees at once what the program depends on.",
  "Another tip. This distance is how recommendation systems and search engines find similar items: the smaller the distance, the more alike."])
mistakes(["Forgetting the import: a NameError", "Forgetting the prefix: sqrt(16) after 'import math'", "Naming your own file math.py or random.py: it hides the real module"],
 ["Three mistakes to avoid.", "First, forgetting the import. Python reports a name error.",
  "Second, forgetting the prefix. After a plain import, you must write math dot s q r t.",
  "Third, naming your own file math dot p y, or random dot p y. Python would import your file, instead of the real module."])
practice("What does this program print?",
 "10.0      (the square root of 64 is 8.0, and 8.0 + 2 is 10.0)",
 ["Your turn.", "This program imports the square root function under a different name. What does it print?", "Pause and think.",
  "The square root of sixty-four is eight point zero.", "Adding two gives ten point zero. It is a float, because the square root is a float."], a_at=3,
 qcode=["from math import sqrt as root", "print(root(64) + 2)"])

# ---------------- Lesson 5
section(5, "Functions That Work Together", "building a toolkit",
 ["Lesson 5. Functions that work together.", "The real power of functions appears when small ones are combined. Each does one simple job, and together they solve a large problem."], "Lesson 5: Functions that work together")
code("Functions calling functions", ["A function can call other functions.",
 "Here are two small tools. Mean returns the average of a list. Spread returns the gap between the largest and the smallest value.",
 "The third function, summary, calls both, and builds a sentence from their answers.",
 "One call to summary sets off the other two. The mean is eighty point zero, and the spread is twenty.",
 "Notice how readable summary is. You understand it without knowing how the mean is calculated."],
 ["def mean(values):", "    return sum(values) / len(values)", "def spread(values):", "    return max(values) - min(values)", "def summary(values):", '    return f"mean {mean(values)}, spread {spread(values)}"', "print(summary([80, 90, 70]))"], ["mean 80.0, spread 20"],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4, 5], "note": "summary calls mean and spread"}, {"hl": [6], "out": 1}, {"note": "Small functions make the big one readable"}], ch="Functions calling functions", csc=0.56, stack=True)
code("A function can change a list", ["Here is something to watch for when you pass a list to a function.",
 "This function appends to the list that it receives.",
 "After the call, our own list has changed. The parameter was a second name for the same list, exactly as you saw in Unit 3.",
 "The safer style is to build a new list, and return it. A plus sign joins two lists into a new one.",
 "This version leaves the original untouched. When you write a function, decide which of the two you mean, and say so in the docstring."],
 ["def add_bonus(scores):", "    scores.append(100)", "marks = [80, 90]", "add_bonus(marks)", "print(marks)", "def with_bonus(scores):", "    return scores + [100]", "print(with_bonus(marks), marks)"], ["[80, 90, 100]", "[80, 90, 100, 100] [80, 90, 100]"],
 [None, {"hl": [0, 1]}, {"hl": [2, 3, 4], "out": 1, "note": "The caller's list was changed"}, {"hl": [5, 6], "note": "list + list makes a new list"}, {"hl": [7], "out": 2, "note": "marks itself is unchanged by with_bonus"}], ch="Functions and lists", csc=0.6, stack=True)
code("Reading a traceback", ["When an error happens inside a function, Python prints a longer message, called a traceback. It looks alarming, but it is a map.",
 "Here we ask for the mean of an empty list.",
 "Read the traceback from the bottom. The last line names the error: division by zero. The length of an empty list is zero.",
 "The lines above show the route. The error happened on line two, inside mean, which was called from line three.",
 "So a traceback tells you what went wrong, where, and how the program got there."],
 ["def mean(values):", "    return sum(values) / len(values)", "print(mean([]))"], ["Traceback (most recent call last):", "  line 3, in <module>", "  line 2, in mean", "ZeroDivisionError: division by zero"],
 [None, {"hl": [2]}, {"out": 4, "note": "Read from the bottom: the last line names the error"}, {"hl": [1, 2], "note": "The route: line 3 called mean; line 2 failed"}, None], ch="Reading a traceback", run=False, csc=0.56, stack=True)
code("Guarding against bad input", ["Now that we know the cause, we can make the function safer.",
 "At the top, we check for the problem case. If the list is empty, we return zero point zero straight away.",
 "Otherwise, the normal calculation runs.",
 "The empty list no longer crashes, and an ordinary list works as before. A check at the top of a function like this is called a guard."],
 ["def mean(values):", "    if len(values) == 0:", "        return 0.0", "    return sum(values) / len(values)", "print(mean([]))", "print(mean([4, 6]))"], ["0.0", "5.0"],
 [None, {"hl": [1, 2], "note": "A guard: handle the problem case first"}, {"hl": [3]}, {"hl": [4, 5], "out": 2}], ch="Guards", csc=0.56)
worked(5, "prepare pixel data", "pixels = [0, 51, 255]", "scale(values): bring the pixels into the range 0 to 1\ndescribe(values): report the smallest and largest",
 ["Let's work through an example. We have three pixel values, between zero and two hundred and fifty-five.", "We'll write one function to scale them into the range zero to one, and another to report the smallest and the largest value."])
code("The program", ["Here is the program.",
 "Scale uses a list comprehension to divide every value by the top value, which defaults to two hundred and fifty-five. It returns a new list.",
 "Describe returns a short piece of text.",
 "Then we chain them. The output of scale becomes the input of describe.",
 "The scaled list is zero, zero point two, and one. Its minimum is zero point zero, and its maximum is one point zero."],
 ["def scale(values, top=255):", "    return [v / top for v in values]", "def describe(values):", '    return f"min {min(values)}, max {max(values)}"', "pixels = [0, 51, 255]", "scaled = scale(pixels)", "print(scaled)", "print(describe(scaled))"], ["[0.0, 0.2, 1.0]", "min 0.0, max 1.0"],
 [None, {"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [5, 7], "note": "The output of one is the input of the next"}, {"hl": [6, 7], "out": 2}], ch="The program", csc=0.58)
add("table", ["Let's trace it.",
 "Scale receives the pixels. Top takes its default, two hundred and fifty-five.",
 "The comprehension divides each value: zero, zero point two, and one point zero. This new list is returned, and stored in scaled.",
 "The original pixels are not changed.",
 "Describe receives the scaled list, and returns the text."],
 ch="Step by step", head="Step by step: the trace table", cols=["Step", "Input", "Returns"], widths=[3.4, 4.2, 4.8],
 rows=[["scale(pixels)", "[0, 51, 255], top=255", "[0.0, 0.2, 1.0]"], ["pixels afterwards", "", "[0, 51, 255] (unchanged)"], ["describe(scaled)", "[0.0, 0.2, 1.0]", '"min 0.0, max 1.0"']])
tips(["Result: [0.0, 0.2, 1.0], min 0.0, max 1.0", "Tip: one function, one job", "Tip: data in through parameters, results out through return"],
 ["The result: the scaled list, with a minimum of zero point zero, and a maximum of one point zero.",
  "A tip. One function, one job. If you need the word and to describe a function, split it in two.",
  "Another tip. Data goes in through the parameters, and results come out through return. Functions written this way snap together like building blocks."])
mistakes(["Writing one huge function that does everything", "Changing a list argument without meaning to", "Ignoring the traceback instead of reading it from the bottom"],
 ["Three mistakes to avoid.", "First, writing one huge function that does everything.",
  "Second, changing a list argument without meaning to.",
  "Third, ignoring the traceback. Read it from the bottom, and it will usually tell you exactly what to fix."])
practice("What does this program print?",
 "16      (inc(3) returns 4, and sq(4) returns 16)",
 ["Your turn.", "Two small functions are chained. One adds one, and the other squares. What does this program print?", "Pause and think.",
  "Python works from the inside out. inc of three returns four.", "Then s q of four returns sixteen."], a_at=3,
 qcode=["def inc(n):", "    return n + 1", "def sq(n):", "    return n * n", "print(sq(inc(3)))"])

# ---------------- Capstone
add("section", ["Now let's put Unit 4 together with one complete program.", "It uses everything from this unit: functions with parameters, return values, a default value, and functions that work together."],
 ch="Putting Unit 4 together: evaluate a spam model", tag="Putting Unit 4 together", color="#ffd166", title="Evaluating a Spam Model", sub="one complete program built from small functions")
add("flow", ["Here is the problem. A spam model gives every email a score between zero and one. To make a decision, we choose a threshold: scores at or above it are called spam.",
 "But which threshold is best? We have five emails, with their scores, and their true labels. We want to measure the accuracy at two different thresholds.",
 "We'll plan it in four steps. A function that turns one score into a label.",
 "A function that measures accuracy.",
 "Then the data. And a loop that tries each threshold."],
 ch="The problem", head="The problem: which threshold is best?", steps=["1. predict:\nscore to label", "2. accuracy:\ncompare two\nlists", "3. The data", "4. Try each\nthreshold"], note="Scores and true labels  →  accuracy at each threshold")
code("Step 1: from a score to a label", ["Step one. The function predict, in the style of Lesson 2.",
 "It takes a score, and a threshold with a default of zero point five.",
 "If the score reaches the threshold, it returns spam, and the function ends.",
 "Otherwise, it returns okay."],
 ["def predict(score, threshold=0.5):", "    if score >= threshold:", '        return "spam"', '    return "ok"'], [],
 [None, {"hl": [0], "note": "threshold has a default value"}, {"hl": [1, 2]}, {"hl": [3]}], ch="Step 1: predict", run=False, csc=0.58)
code("Step 2: measuring accuracy", ["Step two. The function accuracy. You wrote this loop in Unit 3. Now it gets a name.",
 "It takes two lists: the predictions, and the true answers.",
 "It counts the positions where the two agree.",
 "And it returns the fraction that were correct. From now on, any program can measure accuracy in one line."],
 ["def accuracy(predictions, answers):", "    correct = 0", "    for i in range(len(answers)):", "        if predictions[i] == answers[i]:", "            correct += 1", "    return correct / len(answers)"], [],
 [None, {"hl": [0]}, {"hl": [1, 2, 3, 4]}, {"hl": [5]}], ch="Step 2: accuracy", run=False, csc=0.52)
code("Steps 3 and 4: the data and the loop", ["Steps three and four.",
 "The data: five scores, and the five true labels.",
 "The loop tries two thresholds: zero point five, and zero point six.",
 "For each one, a list comprehension calls predict on every score, passing the threshold along.",
 "Then accuracy compares those labels with the answers, and an f string prints the result."],
 ["scores = [0.9, 0.3, 0.6, 0.2, 0.55]", 'answers = ["spam", "ok", "spam", "ok", "ok"]', "for t in [0.5, 0.6]:", "    labels = [predict(s, t) for s in scores]", "    acc = accuracy(labels, answers)", '    print(f"threshold {t}: {acc:.0%}")'], [],
 [None, {"hl": [0, 1]}, {"hl": [2]}, {"hl": [3], "note": "predict is called once for every score"}, {"hl": [4, 5]}], ch="Steps 3 and 4: data and loop", run=False, csc=0.54)
code("The complete program, running", ["Here is the complete program, and a real run.",
 "At a threshold of zero point five, the accuracy is eighty percent. The last email scores zero point five five, so it is called spam, but it is not.",
 "At zero point six, that email falls below the threshold. Every label is now correct: one hundred percent.",
 "Sixteen lines, two functions, and a real experiment: you changed a setting, and measured the effect. That is what machine learning engineers do all day."],
 ["def predict(score, threshold=0.5):", "    if score >= threshold:", '        return "spam"', '    return "ok"', "def accuracy(predictions, answers):", "    correct = 0", "    for i in range(len(answers)):", "        if predictions[i] == answers[i]:", "            correct += 1", "    return correct / len(answers)", "scores = [0.9, 0.3, 0.6, 0.2, 0.55]", 'answers = ["spam", "ok", "spam", "ok", "ok"]', "for t in [0.5, 0.6]:", "    labels = [predict(s, t) for s in scores]", "    acc = accuracy(labels, answers)", '    print(f"threshold {t}: {acc:.0%}")'],
 ["threshold 0.5: 80%", "threshold 0.6: 100%"],
 [None, {"hl": [12, 13, 14, 15], "out": 1}, {"hl": [12, 13, 14, 15], "out": 2}, {"hl": []}], ch="The complete program", csc=0.42, side=True, y=-0.62, maxh=5.35)
add("bullets", ["Compare this with real A I code.",
 "Libraries such as scikit-learn give you these tools ready-made. There is a function called accuracy score, which does what ours does.",
 "Models have a predict function, just like ours.",
 "And settings such as the threshold are passed as keyword arguments, with defaults.",
 "So when you reach those libraries, in the last units of this course, nothing will be mysterious. They are functions, written by people, in the same Python you now know."],
 ch="The same pattern in real AI code", head="The same pattern in real AI code",
 items=["accuracy_score(answers, predictions) in scikit-learn", "model.predict(data): the same idea as ours", "Settings are keyword arguments with defaults", "Libraries are functions, written in Python"])
add("table", ["Here are the key terms from this unit.",
 "A function is a named block of code.",
 "A parameter is a name in the definition. An argument is the value given in the call.",
 "Return sends a value back to the caller.",
 "Scope is the region where a name can be used.",
 "And a module is a file of ready-made functions, brought in with import."],
 ch="Key terms from Unit 4", head="Key terms from Unit 4", cols=["Term", "Meaning"], widths=[3.8, 8.4],
 rows=[["Function", "A named block of code: def name(...):"], ["Parameter / argument", "The name in the definition / the value in the call"], ["return", "Sends a value back and ends the function"], ["Default value", "Makes a parameter optional: lr=0.01"], ["Scope", "Where a name can be used; local or global"], ["Module", "A file of functions, used with import"]])
add("bullets", ["Here is Unit 4 in four lines.",
 "Def creates a function, and brackets call it.",
 "Parameters carry data in, and return carries the result out.",
 "Defaults and keyword arguments make calls flexible, and local variables keep functions independent.",
 "And import gives you the work of thousands of other programmers."],
 ch="Unit 4 in four lines", head="Unit 4 in four lines",
 items=["def creates a function; name() calls it", "Parameters carry data in; return carries the result out", "Defaults and keywords make calls flexible; locals stay inside", "import brings in ready-made modules"])
practice("Add a threshold of 0.95 to the list in the program.\nWhat accuracy does it print for that threshold, and why?",
 "threshold 0.95: 60%\nNothing reaches 0.95, so every email is labelled ok: 3 of the 5 answers are ok.",
 ["One last question for you.", "Add a threshold of zero point nine five to the list in the program. What accuracy does it print for that threshold, and why?",
  "Pause and think.", "It prints sixty percent.", "No score reaches zero point nine five, so every email is labelled okay. Three of the five true answers are okay, and three out of five is sixty percent. A threshold that is too strict misses all the spam."], a_at=3)
add("outro", ["That's Unit 4. You can now build your own tools, and borrow everyone else's.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next up is Unit 5: working with text and files."], next="Unit 5: Working with Text and Files")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
