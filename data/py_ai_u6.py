from py_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="py_ai_u6", course=COURSE, unit_no=6, unit="NumPy: Fast Math with Arrays", units=UNITS,
 title="Python for AI, Unit 6: NumPy Arrays, Vectorized Math, Masks, 2-D Arrays and the Dot Product",
 summary="Meet NumPy, the library underneath almost every AI tool in Python. See how to create arrays, how to do math on a whole array without a loop, how to pick out values with slices and boolean masks, how 2-D arrays hold tables and images, how the axis argument works, and how the dot product turns inputs and weights into the output of a neuron. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program that standardises a small dataset and makes predictions with a single artificial neuron. Every program shown has been run, and its real output is on screen.",
 prev="Python Programming for AI, Unit 5: Working with Text and Files", next="Python Programming for AI, Unit 7: Pandas: Exploring Data",
 tags="python for AI, numpy tutorial, numpy arrays, numpy for beginners, vectorization, boolean mask, numpy indexing, 2D arrays, numpy axis, reshape, dot product, numpy random, standardization, artificial neuron, learn python, Sigma AI Academy",
 hashtags="#Python #NumPy #AI",
 thumb=("PYTHON FOR AI  ·  UNIT 6", "NUMPY", "ARRAYS", "fast math, no loops"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
NP = "import numpy as np"
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); _code(*a, **k)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Python Programming for AI, Unit 6: Num pie, fast math with arrays.",
 "A photo is a grid of numbers. A sound is a row of numbers. Inside a language model, every word becomes a row of numbers too. A I is math on huge collections of numbers, and Python lists are too slow for that. Num pie is the library that makes it fast. Pandas, scikit-learn and pie torch are all built on its ideas.",
 "First, you'll create arrays.",
 "Then you'll do math on a whole array at once.",
 "You'll pick out values with slices and masks.",
 "You'll work with tables, as two-dimensional arrays.",
 "And you'll meet statistics, the dot product, and random numbers.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 6: NumPy: Fast Math with Arrays",
 topics=["1  Creating arrays", "2  Math on whole arrays", "3  Indexing, slicing and masks", "4  Two-dimensional arrays", "5  Statistics, the dot product and random numbers"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Creating Arrays", "the data type that AI runs on",
 ["Lesson 1. Creating arrays.", "The heart of Num pie is one new data type: the array. It looks like a list, but it is built for numbers, and for speed."], "Lesson 1: Creating arrays")
add("compare", ["Let's compare a Python list with a Num pie array.",
 "A list can hold anything: numbers, strings, even other lists, all mixed together.",
 "It can grow and shrink.",
 "But math on a list needs a loop, and loops in Python are slow.",
 "An array holds values of one single type, usually numbers.",
 "Its size is fixed when you create it.",
 "In return, math on the whole array happens in one step, and it can be a hundred times faster."],
 ch="Lists and arrays", head="Lists and arrays",
 left=dict(title="Python list", items=["Any mix of types", "Grows and shrinks", "Math needs a loop: slow"]),
 right=dict(title="NumPy array", items=["One type, usually numbers", "Fixed size", "Math on the whole array: fast"]))
code("Your first array", ["Here is your first array.",
 "We import Num pie, and give it the short name n p. Everyone uses this name, so you'll see it in every A I program.",
 "N p dot array turns a list into an array.",
 "When printed, an array has no commas. That is how you can tell it from a list.",
 "Its type is n d array, short for n-dimensional array.",
 "Every array has a shape, and a data type. The shape, three comma, means one row of three values. The d type, int sixty-four, means whole numbers."],
 [NP, "scores = np.array([80, 90, 70])", "print(scores)", "print(type(scores).__name__)", "print(scores.shape, scores.dtype)"], ["[80 90 70]", "ndarray", "(3,) int64"],
 [None, {"hl": [0], "note": "np: the name everyone uses"}, {"hl": [1]}, {"hl": [2], "out": 1, "note": "No commas: it is an array"}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3, "note": "shape: how many   dtype: what kind"}], ch="np.array", csc=0.6)
code("One type for the whole array", ["An array has one type for all of its values.",
 "A list of whole numbers becomes an array of integers.",
 "If even one value has a decimal point, the whole array becomes floats. Look at the output: two, with a dot, and three, with a dot.",
 "You can also ask for a type yourself, with the d type argument. A I models nearly always work with floats."],
 [NP, "a = np.array([1, 2, 3])", "b = np.array([1.5, 2, 3])", "print(a.dtype, b.dtype)", "print(b)", "print(np.array([1, 2, 3], dtype=float))"], ["int64 float64", "[1.5 2.  3. ]", "[1. 2. 3.]"],
 [None, {"hl": [1, 3], "out": 1}, {"hl": [2, 4], "out": 2, "note": "One float makes them all floats"}, {"hl": [5], "out": 3, "note": "dtype=float: choose the type"}], ch="dtype", csc=0.58)
code("Ready-made arrays", ["You don't always start from a list. Num pie can build common arrays for you.",
 "Zeros makes an array filled with zeros. Models often start from arrays like this.",
 "Ones does the same with ones.",
 "A range works like range from Unit 2: start, stop, and step. But it returns an array.",
 "And lin space gives evenly spaced values between two ends. Here, five values from zero to one. It is perfect for the x axis of a graph."],
 [NP, "print(np.zeros(3))", "print(np.ones(4))", "print(np.arange(0, 10, 2))", "print(np.linspace(0, 1, 5))"], ["[0. 0. 0.]", "[1. 1. 1. 1.]", "[0 2 4 6 8]", "[0.   0.25 0.5  0.75 1.  ]"],
 [None, {"hl": [1], "out": 1}, {"hl": [2], "out": 2}, {"hl": [3], "out": 3, "note": "arange: like range, but an array"}, {"hl": [4], "out": 4, "note": "linspace: evenly spaced values"}], ch="zeros, ones, arange, linspace", csc=0.6)
add("bullets", ["Why are arrays so important in A I? Because all data ends up as one.",
 "A grey photo is a grid of brightness values, from zero to two hundred and fifty-five.",
 "A sound is a long row of measurements, thousands for every second.",
 "A table of customers is rows and columns of numbers.",
 "And inside a language model, every token becomes a row of numbers called an embedding. Different data, one data type."],
 ch="Everything is an array", head="In AI, everything becomes an array",
 items=["A photo: a grid of pixel values", "A sound: a long row of samples", "A table: rows and columns", "A word: a row of numbers (an embedding)"])
worked(1, "inspect a row of pixels", "One row of a grey photo holds four pixels.", "pixels = np.array([0, 51, 102, 255])",
 ["Let's work through an example. One row of a grey photo holds four pixels.", "Before we do anything with new data, we inspect it: its shape, its type, and its range."])
code("The program", ["Here is the program.",
 "We create the array of four pixel values.",
 "Shape and d type: four values, whole numbers.",
 "Len and indexing work exactly as they do for a list.",
 "And min and max are methods of the array. The values run from zero to two hundred and fifty-five, the full range of a grey pixel."],
 [NP, "pixels = np.array([0, 51, 102, 255])", "print(pixels.shape, pixels.dtype)", "print(len(pixels), pixels[0], pixels[-1])", "print(pixels.min(), pixels.max())"], ["(4,) int64", "4 0 255", "0 255"],
 [None, {"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3}], ch="The program", csc=0.58)
add("table", ["Let's go through what we asked, and what we learned.",
 "Shape told us there are four values in one row.",
 "D type told us they are integers.",
 "Min and max told us the range. Black is zero, and white is two hundred and fifty-five."],
 ch="Step by step", head="Step by step: three questions", cols=["We asked", "Answer", "Meaning"], widths=[3.4, 2.6, 6.0],
 rows=[["pixels.shape", "(4,)", "Four values, in one row"], ["pixels.dtype", "int64", "Whole numbers"], ["min(), max()", "0, 255", "From black to white"]])
tips(["Result: 4 integers, from 0 to 255", "Tip: print shape and dtype whenever you load new data", "Tip: the comma in (4,) means one dimension"],
 ["The result: four integers, from zero to two hundred and fifty-five.",
  "A tip. Print the shape and the d type whenever you load new data. Most bugs in A I code are shape bugs.",
  "Another tip. The comma in the shape, four comma, tells you the array has one dimension. In Lesson 4, shapes get a second number."])
mistakes(["Forgetting the square brackets: np.array(1, 2, 3)", "Mixing numbers and text: everything becomes text", "Expecting append: an array has a fixed size"],
 ["Three mistakes to avoid.", "First, forgetting the square brackets. N p dot array takes one list, not separate numbers.",
  "Second, mixing numbers and text in one array. Num pie turns everything into text, and the math stops working.",
  "Third, expecting an append method. An array has a fixed size. Collect values in a list first, and convert at the end."])
practice("What does this program print?",
 "(3,) float64   (three values; zeros makes floats)",
 ["Your turn.", "Two ready-made arrays are created. What does the program print?", "Pause and think.",
  "It prints the shape, three comma, and then float sixty-four.", "A range of three gives zero, one, two: three values. And zeros always makes floats, unless you ask for another type."], a_at=3,
 qcode=[NP, "print(np.arange(3).shape, np.zeros(2).dtype)"])

# ---------------- Lesson 2
section(2, "Math on Whole Arrays", "no loops needed",
 ["Lesson 2. Math on whole arrays.", "This is the reason Num pie exists. You write the math once, and it is applied to every value."], "Lesson 2: Math on whole arrays")
code("A list and an array, times two", ["Let's multiply a list by two, and then an array by two.",
 "For a list, times two means repeat. We get the three prices twice. That is not what we wanted.",
 "Now we turn the list into an array.",
 "For an array, times two means: multiply every value by two.",
 "The same goes for every operator. Plus five adds five to each value. Divided by ten divides each value. One number is stretched across the whole array. Num pie calls this broadcasting."],
 [NP, "prices = [10, 20, 30]", "print(prices * 2)", "arr = np.array(prices)", "print(arr * 2)", "print(arr + 5, arr / 10)"], ["[10, 20, 30, 10, 20, 30]", "[20 40 60]", "[15 25 35] [1. 2. 3.]"],
 [None, {"hl": [2], "out": 1, "note": "A list is repeated"}, {"hl": [3]}, {"hl": [4], "out": 2, "note": "An array is multiplied"}, {"hl": [5], "out": 3, "note": "Broadcasting: one number, every value"}], ch="Array times a number", csc=0.6)
code("Two arrays, value by value", ["You can also combine two arrays of the same shape.",
 "Plus adds them value by value: the first with the first, the second with the second, and so on.",
 "Times multiplies them value by value.",
 "Division works the same way, and always gives floats.",
 "And two stars square every value. To do this with lists, you would need a loop, or a comprehension. Here there is none. This style is called vectorised code."],
 [NP, "a = np.array([1, 2, 3])", "b = np.array([10, 20, 30])", "print(a + b)", "print(a * b)", "print(b / a)", "print(a ** 2)"], ["[11 22 33]", "[10 40 90]", "[10. 10. 10.]", "[1 4 9]"],
 [None, {"hl": [3], "out": 1, "note": "Value by value"}, {"hl": [4], "out": 2}, {"hl": [5], "out": 3}, {"hl": [6], "out": 4, "note": "Vectorised: no loop in sight"}], ch="Array with array", csc=0.6)
code("Math functions for arrays", ["In Unit 4, you used the math module. Its functions take one number at a time.",
 "Num pie has its own versions, which take a whole array. N p dot square root returns all three roots at once.",
 "N p dot exp raises e to each power. You'll need it for the sigmoid function, at the end of this unit.",
 "And n p dot round tidies an array for printing. Here it rounds three logarithms to two decimal places."],
 [NP, "x = np.array([1.0, 4.0, 9.0])", "print(np.sqrt(x))", "print(np.exp(np.array([0, 1])))", "print(np.round(np.log(x), 2))"], ["[1. 2. 3.]", "[1.         2.71828183]", "[0.   1.39 2.2 ]"],
 [None, {"hl": [2], "out": 1, "note": "np.sqrt: every value at once"}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3, "note": "np.round: tidy output"}], ch="np.sqrt, np.exp, np.round", csc=0.6)
code("Comparing a whole array", ["Comparisons are vectorised too.",
 "Asking whether the scores are greater than zero point five gives an array of true and false, one answer for each score.",
 "Now a neat trick. True counts as one, and false as zero. So the sum of the answers counts how many were true.",
 "And the mean of the answers is the fraction that were true. That is how accuracy is calculated in real code: the mean of an array of true and false."],
 [NP, "scores = np.array([0.9, 0.3, 0.6, 0.2])", "print(scores > 0.5)", "print((scores > 0.5).sum())", "print((scores > 0.5).mean())"], ["[ True False  True False]", "2", "0.5"],
 [None, {"hl": [2], "out": 1, "note": "One answer for each value"}, {"hl": [3], "out": 2, "note": "sum: how many are True"}, {"hl": [4], "out": 3, "note": "mean: the fraction that are True"}], ch="Comparisons", csc=0.6)
add("bullets", ["So why write vectorised code?",
 "It is fast. The loop still happens, but inside Num pie, in compiled code, not in Python. For a million values, the difference can be a factor of fifty or more.",
 "It is short. One line replaces a loop of three or four.",
 "It reads like the math in a textbook.",
 "There is one rule to remember. The shapes must fit: two arrays of the same shape, or an array and a single number."],
 ch="Why vectorise", head="Why write vectorised code?",
 items=["Fast: the loop runs in compiled code", "Short: one line instead of a loop", "It reads like the math", "The shapes must fit"])
worked(2, "scale a row of pixels", "Models work best with small numbers.\nBring the pixels into the range 0 to 1.", "pixels = np.array([0, 51, 102, 255])",
 ["Let's work through an example. Models work best with small numbers, so pixel values are usually brought into the range from zero to one.", "In Unit 4, you wrote a function with a comprehension for this. Watch how Num pie does it."])
code("The program", ["Here is the program.",
 "The same four pixels.",
 "One line does the scaling: the whole array, divided by two hundred and fifty-five.",
 "The values now run from zero to one.",
 "And one more question: how many pixels are brighter than half? Just one."],
 [NP, "pixels = np.array([0, 51, 102, 255])", "scaled = pixels / 255", "print(scaled)", "print(scaled.min(), scaled.max())", "print((scaled > 0.5).sum())"], ["[0.  0.2 0.4 1. ]", "0.0 1.0", "1"],
 [None, {"hl": [1]}, {"hl": [2], "note": "The whole array, in one step"}, {"hl": [3, 4], "out": 2}, {"hl": [5], "out": 3}], ch="The program", csc=0.6)
add("table", ["Let's trace what happened to each pixel.",
 "Zero divided by two hundred and fifty-five is zero.",
 "Fifty-one becomes zero point two, and one hundred and two becomes zero point four.",
 "Two hundred and fifty-five becomes one, and it is the only value above one half."],
 ch="Step by step", head="Step by step: the trace table", cols=["pixel", "pixel / 255", "> 0.5"], widths=[3.0, 3.6, 3.0],
 rows=[["0", "0.0", "False"], ["51", "0.2", "False"], ["102", "0.4", "False"], ["255", "1.0", "True"]])
tips(["Result: [0.  0.2 0.4 1. ]", "Tip: if you are writing a loop over an array, look for a vectorised way", "Tip: division always gives floats"],
 ["The result: zero, zero point two, zero point four, and one.",
  "A tip. If you find yourself writing a for loop over an array, stop, and look for a vectorised way. There almost always is one.",
  "Another tip. Division always gives floats, even when the array held integers."])
mistakes(["Using math.sqrt on an array instead of np.sqrt", "Combining arrays of different lengths: a shape error", "Expecting list behaviour: array * 2 does not repeat"],
 ["Three mistakes to avoid.", "First, using the math module on an array. Use the n p version of the function instead.",
  "Second, combining two arrays of different lengths. Num pie stops with an error about shapes.",
  "Third, expecting list behaviour. An array times two is multiplied, not repeated."])
practice("What does this program print?",
 "[1, 2, 3, 1, 2, 3] [2 4 6]   (a list repeats; an array multiplies)",
 ["Your turn.", "The same list is multiplied by two, first as a list, and then as an array. What does the program print?", "Pause and think.",
  "First the list, repeated: one, two, three, one, two, three. Then the array: two, four, six.", "A list is repeated, and an array is multiplied. The commas in the output tell you which is which."], a_at=3,
 qcode=[NP, "a = [1, 2, 3]", "print(a * 2, np.array(a) * 2)"])

# ---------------- Lesson 3
section(3, "Indexing, Slicing and Masks", "picking out the values you need",
 ["Lesson 3. Indexing, slicing, and masks.", "Data work is mostly selection: the first hundred rows, the scores above a threshold, the readings that are not broken. Num pie makes all of that short."], "Lesson 3: Indexing, slicing and masks")
code("Indexes and slices", ["Indexing and slicing work just as they do for lists.",
 "Index zero is the first value, and minus one is the last.",
 "A slice takes a run of values. One colon three starts at index one, and stops before index three.",
 "Leave out the start, or the end, and the slice runs from the beginning, or to the end.",
 "And unlike a string, an array can be changed in place. Here we replace the first value."],
 [NP, "loss = np.array([0.9, 0.7, 0.5, 0.4, 0.35])", "print(loss[0], loss[-1])", "print(loss[1:3])", "print(loss[:2], loss[3:])", "loss[0] = 1.0", "print(loss)"], ["0.9 0.35", "[0.7 0.5]", "[0.9 0.7] [0.4  0.35]", "[1.   0.7  0.5  0.4  0.35]"],
 [None, {"hl": [2], "out": 1}, {"hl": [3], "out": 2, "note": "Start at 1, stop before 3"}, {"hl": [4], "out": 3}, {"hl": [5, 6], "out": 4, "note": "Arrays can be changed in place"}], ch="Indexes and slices", csc=0.58)
code("Boolean masks", ["Now the most useful selection tool in Num pie: the mask.",
 "We compare the ages with eighteen. As you saw in Lesson 2, that gives an array of true and false. We call it a mask.",
 "Here is the mask: one answer for each age.",
 "Put the mask inside the square brackets, and you get only the values where the mask is true. Three adults.",
 "Usually the comparison is written directly inside the brackets. Read it as: ages, where ages is less than eighteen."],
 [NP, "ages = np.array([15, 32, 8, 41, 19])", "mask = ages >= 18", "print(mask)", "print(ages[mask])", "print(ages[ages < 18])"], ["[False  True False  True  True]", "[32 41 19]", "[15  8]"],
 [None, {"hl": [2], "note": "A mask: True or False for each value"}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2, "note": "Keep the values where the mask is True"}, {"hl": [5], "out": 3, "note": "ages, where ages < 18"}], ch="Boolean masks", csc=0.6)
code("Changing values with a mask", ["A mask can also choose which values to change.",
 "This line says: wherever the data is negative, set it to zero.",
 "The two negative values are replaced, and the others are untouched. This exact operation has a name in neural networks: it is called rel you, and it is used millions of times in every modern model.",
 "N p dot where builds a new array from a condition: one where the value is greater than five, and zero everywhere else. That is how scores become labels."],
 [NP, "data = np.array([4, -1, 7, -3])", "data[data < 0] = 0", "print(data)", "print(np.where(data > 5, 1, 0))"], ["[4 0 7 0]", "[0 0 1 0]"],
 [None, {"hl": [2], "note": "Where data is negative, set it to 0"}, {"hl": [3], "out": 1, "note": "This is ReLU, from neural networks"}, {"hl": [4], "out": 2, "note": "np.where(condition, if true, if false)"}], ch="Masks that change values", csc=0.6)
code("Copies", ["One warning, which you met with lists in Unit 3.",
 "B equals a does not copy the array. Both names point to the same array.",
 "C is a real copy, made with the copy method.",
 "We change b.",
 "A has changed as well, because a and b are the same array. Only c kept the original values. Slices behave the same way: a slice of an array shares its data. When you need an independent array, call copy."],
 [NP, "a = np.array([1, 2, 3])", "b = a", "c = a.copy()", "b[0] = 99", "print(a, c)"], ["[99  2  3] [1 2 3]"],
 [None, {"hl": [2], "note": "Two names, one array"}, {"hl": [3], "note": "A real copy"}, {"hl": [4]}, {"hl": [5], "out": 1, "note": "Use .copy() for an independent array"}], ch="Copies", csc=0.62)
worked(3, "remove broken sensor readings", "A sensor writes -99 when it fails.\nFind the mean of the good readings.", "temps = np.array([21.0, 22.0, -99.0, 23.0, -99.0])",
 ["Let's work through an example. A temperature sensor writes minus ninety-nine whenever it fails.", "We want the mean temperature, using only the good readings, and we want to know how many were bad."])
code("The program", ["Here is the program.",
 "Five readings, and two of them are the failure code.",
 "A mask keeps the readings that are not equal to minus ninety-nine.",
 "Three good readings remain.",
 "The difference in length tells us that two were bad.",
 "And the mean of the good readings is twenty-two degrees. With the bad values left in, the mean would have been below zero."],
 [NP, "temps = np.array([21.0, 22.0, -99.0, 23.0, -99.0])", "good = temps[temps != -99.0]", "print(good)", 'print(len(temps) - len(good), "bad readings")', "print(good.mean())"], ["[21. 22. 23.]", "2 bad readings", "22.0"],
 [None, {"hl": [1]}, {"hl": [2], "note": "Keep what is not -99"}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}, {"hl": [5], "out": 3}], ch="The program", csc=0.56)
add("table", ["Let's trace the mask.",
 "Twenty-one is not the failure code, so the mask is true, and the value is kept.",
 "Twenty-two is kept as well.",
 "Minus ninety-nine equals the failure code. The mask is false, and the value is dropped.",
 "Twenty-three is kept, and the last reading is dropped."],
 ch="Step by step", head="Step by step: the mask", cols=["temps", "temps != -99.0", "Kept?"], widths=[3.0, 4.2, 3.0],
 rows=[["21.0", "True", "yes"], ["22.0", "True", "yes"], ["-99.0", "False", "no"], ["23.0", "True", "yes"], ["-99.0", "False", "no"]])
tips(["Result: 2 bad readings; mean 22.0", "Tip: read data[mask] as \"data where the mask is True\"", "Tip: count what a mask removes, as you did with try in Unit 5"],
 ["The result: two bad readings, and a mean of twenty-two.",
  "A tip. Read data, square brackets, mask, as: data, where the mask is true.",
  "Another tip. Always count what a mask removes, just as you counted skipped lines in Unit 5."])
mistakes(["A mask from a different array with a different length", "Forgetting .copy() and changing the original by accident", "Writing and / or between masks: use & and | with brackets"],
 ["Three mistakes to avoid.", "First, using a mask that was built from an array of a different length.",
  "Second, forgetting copy, and changing the original data by accident.",
  "Third, joining two masks with the words and, or or. For arrays, use the symbols ampersand and bar, and put each comparison in brackets."])
practice("What does this program print?",
 "[6 8]   (double every value, then keep where a > 2)",
 ["Your turn.", "An array is doubled, and then a mask is applied. What does the program print?", "Pause and think.",
  "It prints six and eight.", "A times two is two, four, six, eight. The mask, a greater than two, is true for the last two positions. So the last two values are kept."], a_at=3,
 qcode=[NP, "a = np.array([1, 2, 3, 4])", "print((a * 2)[a > 2])"])

# ---------------- Lesson 4
section(4, "Two-Dimensional Arrays", "tables and images",
 ["Lesson 4. Two-dimensional arrays.", "Real datasets are tables: one row for each example, and one column for each feature. In Num pie, a table is an array with two dimensions."], "Lesson 4: Two-dimensional arrays")
code("Rows and columns", ["To make a two-dimensional array, we give n p dot array a list of lists. Each inner list is one row.",
 "This array has two rows, and three columns.",
 "When printed, it is laid out as a grid.",
 "The shape now has two numbers: rows first, then columns. N dim is the number of dimensions, and size is the total number of values."],
 [NP, "m = np.array([[1, 2, 3],", "              [4, 5, 6]])", "print(m)", "print(m.shape, m.ndim, m.size)"], ["[[1 2 3]", " [4 5 6]]", "(2, 3) 2 6"],
 [None, {"hl": [1, 2], "note": "Each inner list is one row"}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3, "note": "shape: (rows, columns)"}], ch="Rows and columns", csc=0.62)
add("table", ["In A I code, the shape tells you what the data is.",
 "A shape of one hundred by three is a table: one hundred examples, with three features each.",
 "Twenty-eight by twenty-eight is a small grey image: a grid of pixels.",
 "A colour image has a third dimension, of size three, for red, green and blue.",
 "And a batch of thirty-two colour images has four dimensions. You'll meet arrays like that in the deep learning course. The rules of this lesson still apply."],
 ch="What shapes mean", head="Reading a shape", cols=["Shape", "What it is"], widths=[4.2, 7.8],
 rows=[["(100, 3)", "A table: 100 examples, 3 features"], ["(28, 28)", "A grey image: 28 by 28 pixels"], ["(28, 28, 3)", "A colour image: red, green, blue"], ["(32, 28, 28, 3)", "A batch of 32 colour images"]])
code("Indexing in two dimensions", ["To pick a value, give two indexes, separated by a comma: row, then column.",
 "Row zero, column two, is three.",
 "One index alone gives a whole row.",
 "A colon means all. So colon, comma, zero, means all rows, column zero: the first column.",
 "And slices work in both directions. All rows, columns one onwards, gives a smaller table."],
 [NP, "m = np.array([[1, 2, 3],", "              [4, 5, 6]])", "print(m[0, 2])", "print(m[1])", "print(m[:, 0])", "print(m[:, 1:])"], ["3", "[4 5 6]", "[1 4]", "[[2 3]", " [5 6]]"],
 [None, {"hl": [3], "out": 1, "note": "m[row, column]"}, {"hl": [4], "out": 2, "note": "One index: a whole row"}, {"hl": [5], "out": 3, "note": "A colon means: all rows"}, {"hl": [6], "out": 5}], ch="Indexing in 2-D", csc=0.6)
code("The axis argument", ["Sum, mean, min and max can work on the whole table, or along one direction. You choose with the axis argument.",
 "With no axis, sum adds everything: twenty-one.",
 "Axis zero runs down the rows. So sum, axis zero, adds each column, and gives one total per column.",
 "Axis one runs across the columns. Sum, axis one, gives one total per row.",
 "The same goes for mean. Mean, axis zero, is the mean of each column. In a dataset, that is the mean of each feature."],
 [NP, "m = np.array([[1, 2, 3],", "              [4, 5, 6]])", "print(m.sum())", "print(m.sum(axis=0))", "print(m.sum(axis=1))", "print(m.mean(axis=0))"], ["21", "[5 7 9]", "[ 6 15]", "[2.5 3.5 4.5]"],
 [None, {"hl": [3], "out": 1}, {"hl": [4], "out": 2, "note": "axis=0: one result per column"}, {"hl": [5], "out": 3, "note": "axis=1: one result per row"}, {"hl": [6], "out": 4, "note": "The mean of each feature"}], ch="axis", csc=0.6)
code("reshape", ["Reshape rearranges the same values into a new shape.",
 "A range of six gives a row of six values.",
 "Reshape, two, three, lays them out as two rows of three. The values fill the first row, then the second.",
 "The new shape must hold exactly the same number of values. Three by two works, because three times two is six.",
 "And dot capital T is the transpose: rows become columns. A two by three table becomes three by two."],
 [NP, "a = np.arange(6)", "print(a)", "print(a.reshape(2, 3))", "print(a.reshape(3, 2).shape)", "print(a.reshape(2, 3).T.shape)"], ["[0 1 2 3 4 5]", "[[0 1 2]", " [3 4 5]]", "(3, 2)", "(3, 2)"],
 [None, {"hl": [1, 2], "out": 1}, {"hl": [3], "out": 3, "note": "Same values, new shape"}, {"hl": [4], "out": 4, "note": "3 x 2 = 6: it fits"}, {"hl": [5], "out": 5, "note": ".T: rows become columns"}], ch="reshape", csc=0.6)
worked(4, "a table of marks", "Three students took three tests.\nFind the mean of each student, and of each test.", "Rows are students. Columns are tests.",
 ["Let's work through an example. Three students took three tests. Each row holds the marks of one student, and each column holds one test.", "We want the mean mark of each student, and the mean mark of each test."])
code("The program", ["Here is the program.",
 "The table: three rows, and three columns.",
 "Mean, axis one, works across each row. That gives one mean per student: eighty, seventy, and ninety.",
 "Mean, axis zero, works down each column. One mean per test: seventy, eighty, and ninety. The tests got easier.",
 "And max, axis zero, is the best mark on each test."],
 [NP, "marks = np.array([[70, 80, 90],", "                  [50, 60, 100],", "                  [90, 100, 80]])", "print(marks.mean(axis=1))", "print(marks.mean(axis=0))", "print(marks.max(axis=0))"], ["[80. 70. 90.]", "[70. 80. 90.]", "[ 90 100 100]"],
 [None, {"hl": [1, 2, 3]}, {"hl": [4], "out": 1, "note": "axis=1: across each row"}, {"hl": [5], "out": 2, "note": "axis=0: down each column"}, {"hl": [6], "out": 3}], ch="The program", csc=0.6)
add("table", ["Let's check the numbers.",
 "For the first student, seventy plus eighty plus ninety is two hundred and forty. Divided by three, that is eighty.",
 "The second student: two hundred and ten, divided by three, is seventy.",
 "The third: two hundred and seventy, divided by three, is ninety.",
 "For the columns, we add downwards instead. The first test: seventy, fifty and ninety, which also has a mean of seventy."],
 ch="Step by step", head="Step by step: mean(axis=1)", cols=["Row", "Sum", "Mean"], widths=[4.4, 3.0, 3.0],
 rows=[["[70, 80, 90]", "240", "80.0"], ["[50, 60, 100]", "210", "70.0"], ["[90, 100, 80]", "270", "90.0"]])
tips(["Result: students 80, 70, 90; tests 70, 80, 90", "Tip: axis=0 gives one result per column", "Tip: check the shape of the result: it tells you what you got"],
 ["The result: the students average eighty, seventy and ninety, and the tests average seventy, eighty and ninety.",
  "A tip. Axis zero gives one result per column. If you remember only one thing about axes, remember that.",
  "Another tip. Check the shape of the result. Three results from a table with three columns: you summarised the columns."])
mistakes(["Writing m[0][2] works, but m[0, 2] is the NumPy way", "Mixing up axis=0 and axis=1", "Reshaping to a shape with a different number of values"],
 ["Three mistakes to avoid.", "First, using two pairs of brackets. It works, but one pair with a comma is the Num pie way, and it is needed for columns.",
  "Second, mixing up axis zero and axis one. Check the shape of what comes back.",
  "Third, reshaping to a shape that holds a different number of values. Six values cannot become four by two."])
practice("What does this program print?",
 "[3 5 7]   (the rows are [0 1 2] and [3 4 5]; add each column)",
 ["Your turn.", "Six values are reshaped into two rows, and summed along axis zero. What does the program print?", "Pause and think.",
  "It prints three, five, seven.", "The two rows are zero, one, two, and three, four, five. Axis zero gives one result per column: zero plus three, one plus four, and two plus five."], a_at=3,
 qcode=[NP, "m = np.arange(6).reshape(2, 3)", "print(m.sum(axis=0))"])

# ---------------- Lesson 5
section(5, "Statistics, the Dot Product and Random Numbers", "the three tools every model uses",
 ["Lesson 5. Statistics, the dot product, and random numbers.", "These three tools appear in every machine learning model. After this lesson, you'll be able to build a small model yourself."], "Lesson 5: Statistics, dot product, random")
code("Describing data", ["Num pie can summarise an array in one call.",
 "Mean is the average. S t d is the standard deviation: a measure of how spread out the values are. Here the mean is five, and a typical value lies about two away from it.",
 "Min, max and sum you already know.",
 "Arg max is different. It does not return the largest value. It returns the index where the largest value is. Nine sits at index seven."],
 [NP, "x = np.array([2, 4, 4, 4, 5, 5, 7, 9])", "print(x.mean(), x.std())", "print(x.min(), x.max(), x.sum())", "print(x.argmax(), x.argmin())"], ["5.0 2.0", "2 9 40", "7 0"],
 [None, {"hl": [2], "out": 1, "note": "std: how spread out the values are"}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3, "note": "argmax: WHERE the largest value is"}], ch="mean, std, argmax", csc=0.6)
code("argmax: from scores to an answer", ["Here is why arg max matters.",
 "An image model looks at a photo, and returns three probabilities: one for cat, one for dog, and one for bird.",
 "Arg max finds the position of the largest probability: index one.",
 "And index one, in the list of names, is dog. Every classifier you have ever used ends with this step."],
 [NP, "probs = np.array([0.1, 0.7, 0.2])", 'names = ["cat", "dog", "bird"]', "best = probs.argmax()", "print(best, names[best])"], ["1 dog"],
 [None, {"hl": [1, 2]}, {"hl": [3], "note": "The index of the largest probability"}, {"hl": [4], "out": 1}], ch="argmax in a classifier", csc=0.6)
code("The dot product: one neuron", ["Now the most important calculation in all of A I: the dot product.",
 "We have three inputs, and three weights. A weight says how much its input matters.",
 "First, we multiply each input by its weight.",
 "Then we add up the results. That total is the dot product.",
 "N p dot dot does both steps in one call.",
 "Add one more number, called the bias, and you have computed an artificial neuron. A large neural network repeats this calculation billions of times."],
 [NP, "inputs = np.array([1.0, 2.0, 3.0])", "weights = np.array([0.5, -1.0, 2.0])", "print(inputs * weights)", "print((inputs * weights).sum())", "print(np.dot(inputs, weights))", "print(np.dot(inputs, weights) + 0.5)"], ["[ 0.5 -2.   6. ]", "4.5", "4.5", "5.0"],
 [None, {"hl": [1, 2]}, {"hl": [3], "out": 1, "note": "Multiply value by value"}, {"hl": [4], "out": 2, "note": "Then add up"}, {"hl": [5], "out": 3, "note": "np.dot: both steps at once"}, {"hl": [6], "out": 4, "note": "inputs · weights + bias = one neuron"}], ch="The dot product", csc=0.56)
code("Many examples at once", ["The dot product also works on a whole table.",
 "Here are three examples, with two features each. And one set of two weights.",
 "The at sign is the matrix multiplication operator. It takes the dot product of every row with the weights.",
 "Three rows, three results. Row one: one times ten, plus two times one, is twelve. So a model can score a whole dataset in a single line."],
 [NP, "m = np.array([[1, 2], [3, 4], [5, 6]])", "w = np.array([10, 1])", "print(m @ w)"], ["[12 34 56]"],
 [None, {"hl": [1, 2]}, {"hl": [3], "note": "@: the dot product of every row with w"}, {"hl": [3], "out": 1, "note": "1*10 + 2*1 = 12"}], ch="The @ operator", csc=0.62)
code("Random numbers", ["Finally, random numbers. Models start with random weights, and data is shuffled at random.",
 "We create a random generator, with a seed. As in Unit 4, the seed makes the results repeatable.",
 "Integers gives random whole numbers. Here, five rolls of a die.",
 "Random gives floats between zero and one.",
 "And normal draws from the bell curve, centred on zero. This is the usual way to choose the starting weights of a network."],
 [NP, "rng = np.random.default_rng(42)", "print(rng.integers(1, 7, size=5))", "print(np.round(rng.random(3), 2))", "print(np.round(rng.normal(0, 1, size=3), 2))"], ["[1 5 4 3 3]", "[0.7  0.09 0.98]", "[ 0.13 -0.32 -0.02]"],
 [None, {"hl": [1], "note": "A generator with a seed: repeatable"}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3, "note": "normal: the bell curve"}], ch="Random numbers", csc=0.58)
worked(5, "standardise a feature", "Features come in very different sizes.\nGive this one a mean of 0 and a spread of 1.", "x = np.array([2.0, 4.0, 6.0, 8.0])",
 ["Let's work through an example. Features come in very different sizes: an age might be forty, and an income forty thousand. Models learn better when every feature is on the same scale.", "The standard fix is to subtract the mean, and divide by the standard deviation. It is called standardising."])
code("The program", ["Here is the program.",
 "Four values.",
 "One vectorised line: subtract the mean from every value, then divide every value by the standard deviation.",
 "The mean was five, and the standard deviation about two point two.",
 "The new values are centred on zero. The smallest is minus one point three four, and the largest is plus one point three four.",
 "And when we check, the new mean is zero, and the new standard deviation is one."],
 [NP, "x = np.array([2.0, 4.0, 6.0, 8.0])", "z = (x - x.mean()) / x.std()", "print(x.mean(), np.round(x.std(), 3))", "print(np.round(z, 2))", "print(np.round(z.mean(), 2), np.round(z.std(), 2))"], ["5.0 2.236", "[-1.34 -0.45  0.45  1.34]", "0.0 1.0"],
 [None, {"hl": [1]}, {"hl": [2], "note": "Subtract the mean, divide by the spread"}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}, {"hl": [5], "out": 3}], ch="The program", csc=0.54, stack=True, maxh=5.0, y=-0.5)
add("table", ["Let's trace each value.",
 "Two minus the mean of five is minus three. Divided by two point two three six, that is minus one point three four.",
 "Four is one below the mean, and becomes minus zero point four five.",
 "Six is one above the mean.",
 "And eight is three above. The new numbers say how far each value is from the average, measured in standard deviations."],
 ch="Step by step", head="Step by step: the trace table", cols=["x", "x - mean", "z = (x - mean) / std"], widths=[2.4, 3.4, 5.0],
 rows=[["2.0", "-3.0", "-1.34"], ["4.0", "-1.0", "-0.45"], ["6.0", "1.0", "0.45"], ["8.0", "3.0", "1.34"]])
tips(["Result: mean 0.0 and standard deviation 1.0", "Tip: standardise each feature before training most models", "Tip: for a table, use axis=0 to standardise every column at once"],
 ["The result: a mean of zero, and a standard deviation of one.",
  "A tip. Standardise each feature before you train most models. It is one of the cheapest ways to get better results.",
  "Another tip. For a table, use axis zero to get the mean and spread of every column, and standardise them all in one line. You'll see that in a moment."])
mistakes(["Confusing max (the value) with argmax (the position)", "A dot product of arrays with different lengths", "Forgetting the seed, then being unable to repeat a result"],
 ["Three mistakes to avoid.", "First, confusing max with arg max. One is the value, and the other is its position.",
  "Second, taking the dot product of two arrays with different lengths. There must be one weight for each input.",
  "Third, forgetting the seed, and then being unable to repeat a result."])
practice("What does this program print?",
 "1 9   (the largest value, 9, sits at index 1)",
 ["Your turn.", "We ask an array for its arg max, and its max. What does the program print?", "Pause and think.",
  "It prints one, and then nine.", "The largest value is nine, so max returns nine. It sits at index one, so arg max returns one."], a_at=3,
 qcode=[NP, "a = np.array([3, 9, 4])", "print(a.argmax(), a.max())"])

# ---------------- Capstone
add("section", ["Now let's put Unit 6 together with one complete program.", "It uses everything from this unit: a two-dimensional array, axes, vectorised math, the dot product, and a mask."],
 ch="Putting Unit 6 together: one artificial neuron", tag="Putting Unit 6 together", color="#ffd166", title="Predicting Who Passes", sub="one artificial neuron, in thirteen lines of NumPy")
add("flow", ["Here is the problem. For four students, we know two things: how many hours they studied, and how many hours they slept. We also know who passed.",
 "We'll build a single artificial neuron that predicts pass or fail from the two features, and we'll measure its accuracy. The weights are given to us. In Unit 8, a model will learn them by itself.",
 "The plan has four steps. Put the data in arrays.",
 "Standardise the two features.",
 "Compute a score, and turn it into a probability.",
 "And turn the probabilities into predictions, and check them."],
 ch="The problem", head="The problem: who will pass?", steps=["1. Data\nin arrays", "2. Standardise\nthe features", "3. Scores and\nprobabilities", "4. Predict\nand check"], note="Features  →  one neuron  →  a prediction for every student", at=[2, 3, 4, 5, 5])
code("Step 1: the data", ["Step one. The data.",
 "Capital X is the table of features: four rows, one for each student, and two columns. Hours studied, and hours slept. A capital letter for a table is a tradition in machine learning.",
 "Small y holds the answers: one for passed, zero for failed."],
 ["X = np.array([[8.0, 7.0], [2.0, 5.0],", "              [6.0, 8.0], [1.0, 4.0]])", "y = np.array([1, 0, 1, 0])"], [],
 [None, {"hl": [0, 1], "note": "X: one row per student, shape (4, 2)"}, {"hl": [2], "note": "y: the true answers"}], ch="Step 1: the data", run=False, csc=0.6)
code("Step 2: standardising the features", ["Step two. Standardise, as in the last worked example, but for both columns at once.",
 "X dot mean, axis zero, gives two numbers: the mean of each column. Subtracting them from X uses broadcasting: the two means are stretched down all four rows.",
 "Dividing by the standard deviation of each column works the same way. Capital Z is the standardised table."],
 ["Z = (X - X.mean(axis=0)) / X.std(axis=0)"], [],
 [None, {"hl": [0], "note": "axis=0: the mean of each column"}, {"hl": [0], "note": "Every column now has mean 0 and spread 1"}], ch="Step 2: standardise", run=False, csc=0.62)
code("Step 3: scores and probabilities", ["Step three. The neuron.",
 "Two weights, one for each feature. Studying counts three times as much as sleeping. And a bias of zero.",
 "Z at w takes the dot product of every row with the weights, and we add the bias. One score for each student.",
 "Then the sigmoid function, from Unit 4, squeezes each score into a probability between zero and one. With n p dot exp, it handles all four scores at once."],
 ["w = np.array([1.5, 0.5])", "b = 0.0", "scores = Z @ w + b", "probs = 1 / (1 + np.exp(-scores))"], [],
 [None, {"hl": [0, 1], "note": "One weight for each feature, and a bias"}, {"hl": [2], "note": "A dot product for every row"}, {"hl": [3], "note": "Sigmoid: a score becomes a probability"}], ch="Step 3: the neuron", run=False, csc=0.6)
code("Step 4: predictions and accuracy", ["Step four. Decide, and check.",
 "Probs greater than zero point five is a mask. As type int turns true and false into one and zero: our predictions.",
 "And for the accuracy, we compare the predictions with the answers, and take the mean. You saw this trick in Lesson 2."],
 ["pred = (probs > 0.5).astype(int)", "print(np.round(probs, 2))", "print(pred)", 'print("accuracy:", (pred == y).mean())'], [],
 [None, {"hl": [0], "note": "True / False becomes 1 / 0"}, {"hl": [3], "note": "The mean of a mask is a fraction"}], ch="Step 4: predict and check", run=False, csc=0.6)
code("The complete program, running", ["Here is the complete program, and a real run.",
 "The four probabilities. The first student, who studied eight hours, gets ninety-one percent. The last, who studied one hour, gets nine percent.",
 "The predictions are one, zero, one, zero.",
 "They match the true answers exactly, so the accuracy is one point zero: one hundred percent.",
 "Thirteen lines, and not a single loop. Standardise, dot product, sigmoid, threshold. That is a real model, and every neural network is built from this same pattern."],
 [NP, "X = np.array([[8.0, 7.0], [2.0, 5.0],", "              [6.0, 8.0], [1.0, 4.0]])", "y = np.array([1, 0, 1, 0])", "Z = (X - X.mean(axis=0)) / X.std(axis=0)", "w = np.array([1.5, 0.5])", "b = 0.0", "scores = Z @ w + b", "probs = 1 / (1 + np.exp(-scores))", "pred = (probs > 0.5).astype(int)", "print(np.round(probs, 2))", "print(pred)", 'print("accuracy:", (pred == y).mean())'],
 ["[0.91 0.18 0.82 0.09]", "[1 0 1 0]", "accuracy: 1.0"],
 [None, {"hl": [8, 10], "out": 1}, {"hl": [9, 11], "out": 2}, {"hl": [12], "out": 3}, {"hl": []}], ch="The complete program", csc=0.6, side=True, y=-0.62, maxh=5.35)
add("bullets", ["Compare this with real A I code.",
 "A layer of a neural network computes exactly this: inputs at weights, plus bias, followed by a function such as sigmoid or rel you.",
 "The inputs are standardised first, just as ours were.",
 "The only real difference is where the weights come from. We were given ours. Training is the process of finding good weights automatically.",
 "And libraries such as pie torch use arrays that look and behave almost exactly like Num pie arrays. They call them tensors. What you learned today carries straight over."],
 ch="The same pattern in real AI code", head="The same pattern in real AI code",
 items=["A network layer: inputs @ weights + bias, then a function", "Inputs are standardised first", "Training finds the weights automatically", "PyTorch tensors behave like NumPy arrays"])
add("table", ["Here are the key terms from this unit.",
 "An array is a grid of values of one type.",
 "The shape is the size of the array along each dimension.",
 "Vectorised code does math on a whole array, without a loop.",
 "A mask is an array of true and false, used to select values.",
 "The axis is the direction along which a calculation runs.",
 "And the dot product multiplies value by value, and adds up."],
 ch="Key terms from Unit 6", head="Key terms from Unit 6", cols=["Term", "Meaning"], widths=[3.4, 8.8],
 rows=[["Array", "A grid of values of one type: np.array([...])"], ["Shape", "The size along each dimension: (rows, columns)"], ["Vectorised", "Math on the whole array, with no loop"], ["Mask", "True / False values that select: a[a > 0]"], ["Axis", "0: one result per column;  1: one per row"], ["Dot product", "Multiply value by value, then add up"]])
add("bullets", ["Here is Unit 6 in four lines.",
 "An array holds numbers of one type, and it has a shape.",
 "Math and comparisons apply to every value at once.",
 "Slices and masks select values, and the axis chooses rows or columns.",
 "And the dot product of inputs and weights, plus a bias, is one neuron."],
 ch="Unit 6 in four lines", head="Unit 6 in four lines",
 items=["An array: numbers of one type, with a shape", "Math and comparisons work on every value at once", "Slices and masks select; axis chooses the direction", "inputs · weights + bias = one neuron"])
practice("Suppose both weights were 0, and the bias too.\nWhat accuracy would the program print, and why?",
 "accuracy: 0.5\nEvery score is 0, so every probability is exactly 0.5.\n0.5 > 0.5 is False, so every prediction is 0: two of four are right.",
 ["One last question for you.", "Suppose both weights were zero, and the bias too. What accuracy would the program print, and why?",
  "Pause and think.", "It would print zero point five.", "With weights of zero, every score is zero, and the sigmoid of zero is exactly one half. One half is not greater than one half, so every prediction is zero. Two of the four students did fail, so half of the predictions are right. A model with no information can only guess."], a_at=3)
add("outro", ["That's Unit 6. You can now think in arrays, and you have built a neuron with your own hands.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next up is Unit 7: pandas, exploring data."], next="Unit 7: Pandas: Exploring Data")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
