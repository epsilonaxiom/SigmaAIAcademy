from math_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="math_ai_u3", course=COURSE, unit_no=3, unit="Matrices", units=UNITS,
 title="Math for AI, Unit 3: Matrices (Shapes, Transpose, Matrix Multiplication, Neural Network Layers)",
 summary="Matrices are the tables of numbers that hold the data and the weights of every AI model. Learn what a matrix is and how to read its shape, how to add, scale and transpose matrices, how a matrix multiplies a vector and why that is exactly one layer of a neural network, how two matrices multiply and the shape rule that decides when they can, and how a matrix moves, turns and stretches points. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete Python program: a two-layer neural network that makes predictions for a whole class at once. Every program shown has been run, and its real output is on screen.",
 prev="Math for AI, Unit 2: Vectors", next="Math for AI, Unit 4: Derivatives and Slopes",
 tags="math for AI, matrices for machine learning, linear algebra for AI, matrix shape, transpose, matrix multiplication, matrix times vector, neural network layer, forward pass, weights matrix, NumPy matrix, linear transformation, identity matrix, math for machine learning, Sigma AI Academy",
 hashtags="#MathForAI #LinearAlgebra #AI",
 thumb=("MATH FOR AI  ·  UNIT 3", "MATRICES", "IN AI", "shapes, multiplication, layers"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)
def matrix(head, say, ch=None, **k): add("matrix", say, ch=ch or head, head=head, **k)
XS = [[5, 7, 1], [2, 6, 3], [8, 8, 0], [4, 5, 2]]
LAYER = ["import numpy as np", "W = np.array([[0.6, 0.2, -1.0], [0.1, 0.5, 0.0]])", "b = np.array([-3, -4])"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Math for A I, Unit 3: matrices.",
 "In Unit 2, a vector held one example, and a single neuron was one dot product. But a real model looks at thousands of examples, with thousands of neurons. Doing that one dot product at a time would be hopeless. A matrix lets us do all of them in a single step, and that single step is what the chips inside A I data centres are built for.",
 "First, you'll see what a matrix is, and how to read its shape.",
 "Then you'll add, scale, and flip matrices.",
 "You'll multiply a matrix by a vector, which is one layer of a network.",
 "You'll multiply two matrices, and learn the rule of shapes.",
 "And you'll see a matrix as something that moves points around.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 3: Matrices",
 topics=["1  What a matrix is", "2  Add, scale, transpose", "3  A matrix times a vector", "4  A matrix times a matrix", "5  Matrices move points"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "What a Matrix Is", "a table of numbers, with a shape",
 ["Lesson 1. What a matrix is.", "A vector is a list of numbers. A matrix is a table of numbers, with rows and columns."], "Lesson 1: What a matrix is")
matrix("A matrix is a table of numbers", ["Here are four students. For each one we know the hours studied, the hours slept, and the classes missed.",
 "Each row is one student. The first row is a vector you know from Unit 2: five, seven, one.",
 "Each column is one feature. The first column holds the hours studied, for all four students.",
 "The shape of a matrix is its number of rows, then its number of columns. This one is four by three. Rows always come first.",
 "And one entry is named by its row and its column. Row three, column two, is eight. In notation, that is x, with the subscripts three, two."],
 items=[dict(rows=XS, label="X   (4 × 3)")],
 steps=[None, {"rows": [[0, 0]], "note": "One row: one student"}, {"cols": [[0, 0]], "note": "One column: one feature"}, {"note": "Shape: 4 rows × 3 columns. Rows first"}, {"hl": [[0, 2, 1]], "note": "x₃₂ = 8:  row 3, column 2"}])
code("A matrix in NumPy", ["In Num pie, a matrix is an array with two dimensions: a list of rows.",
 "Shape gives four, three. Four rows, three columns.",
 "Two numbers in the brackets pick one entry: the row, then the column. Python counts from zero, so row two, column one, is the eight.",
 "One number alone picks a whole row: the first student.",
 "And a colon means all the rows. So this picks a whole column: the hours studied by everyone."],
 ["import numpy as np", "X = np.array([[5, 7, 1], [2, 6, 3],", "              [8, 8, 0], [4, 5, 2]])", "print(X.shape)", "print(X[2, 1])", "print(X[0])", "print(X[:, 0])"], ["(4, 3)", "8", "[5 7 1]", "[5 2 8 4]"],
 [None, {"hl": [3], "out": 1, "note": "(rows, columns)"}, {"hl": [4], "out": 2, "note": "X[row, column]"}, {"hl": [5], "out": 3, "note": "One row"}, {"hl": [6], "out": 4, "note": "One column"}], ch="A matrix in NumPy")
add("bullets", ["Matrices are everywhere in A I. Here are the three you will meet most often.",
 "A dataset is a matrix. Each row is an example, and each column is a feature. That is the capital X from the Python course.",
 "A grey picture is a matrix. Each entry is the brightness of one pixel, in its place.",
 "And the weights of a layer of neurons form a matrix. Each row holds the weights of one neuron. We'll build that in Lesson 3.",
 "By tradition, a matrix gets a capital letter, and a vector gets a small one. X for the data, W for the weights."],
 ch="Three matrices in AI", head="Three matrices you will meet in AI",
 items=["A dataset: rows are examples, columns are features", "A picture: one entry per pixel", "The weights of a layer: one row per neuron", "Capital letters for matrices:  X,  W"])
worked(1, "a picture as a matrix", "A grey picture has 3 rows of 4 pixels.\nFind its shape, the pixel in row 1, column 3,\nand the average brightness.", "shape, one entry, all entries",
 ["Let's work through an example. A tiny grey picture has three rows of four pixels. The top half is black on the left, and white on the right. The bottom row is dark grey.",
  "We'll find its shape, look up one pixel, and compute the average brightness of the whole picture."])
code("The program", ["Here is the program.",
 "The picture, as a matrix. Zero is black, and two hundred and fifty-five is white.",
 "The shape is three, four, and size counts all the entries: twelve pixels.",
 "The pixel in the first row and the third column is white. In Python, that is row zero, column two.",
 "And mean, without an axis, averages every entry in the matrix: one hundred and fifteen. A fairly dark picture."],
 ["import numpy as np", "img = np.array([[0, 0, 255, 255],", "                [0, 0, 255, 255],", "                [90, 90, 90, 90]])", "print(img.shape, img.size)", "print(img[0, 2])", "print(img.mean())"], ["(3, 4) 12", "255", "115.0"],
 [None, {"hl": [1, 2, 3], "note": "3 rows of 4 pixels"}, {"hl": [4], "out": 1, "note": "3 × 4 = 12 entries"}, {"hl": [5], "out": 2, "note": "Row 1, column 3 is img[0, 2]"}, {"hl": [6], "out": 3, "note": "The mean of all 12 entries"}], ch="The program")
add("table", ["Let's trace the average.",
 "The first row holds two black pixels and two white ones. Its sum is five hundred and ten.",
 "The second row is the same.",
 "The third row holds four pixels of ninety: three hundred and sixty.",
 "Together that is one thousand three hundred and eighty. Divided by twelve pixels, the average is one hundred and fifteen."],
 ch="Step by step", head="Step by step: the average brightness", cols=["Row", "Pixels", "Sum"], widths=[3.0, 5.6, 3.4],
 rows=[["1", "0, 0, 255, 255", "510"], ["2", "0, 0, 255, 255", "510"], ["3", "90, 90, 90, 90", "360"], ["All", "12 pixels", "1380 / 12 = 115"]])
tips(["Result: shape (3, 4); the pixel is 255; the mean is 115", "Tip: rows first, then columns. Always", "Tip: check the shape of every matrix you create"],
 ["The result: the shape is three by four, the pixel is two hundred and fifty-five, and the mean is one hundred and fifteen.",
  "A tip. Rows first, then columns. Always. For the shape, and for an entry.",
  "Another tip. Check the shape of every matrix you create. Most bugs in A I code are shapes that don't fit, and printing the shape finds them in seconds."])
mistakes(["Swapping rows and columns", "Counting from 1 in Python: X[1, 1] is row 2, column 2", "Rows of different lengths: that is not a matrix"],
 ["Three mistakes to avoid.", "First, swapping rows and columns. A four by three matrix and a three by four matrix are different things.",
  "Second, counting from one in Python. In math, the top left entry is one, one. In code, it is zero, zero.",
  "Third, rows of different lengths. Every row of a matrix must have the same number of entries."])
practice("A matrix has 5 rows and 2 columns.\nHow many numbers does it hold?\nWhat does NumPy print for its shape?",
 "10 numbers.   The shape is (5, 2)",
 ["Your turn.", "A matrix has five rows and two columns. How many numbers does it hold? And what does Num pie print for its shape?", "Pause and think.",
  "Ten numbers, and the shape is five, two.", "Five rows of two entries make ten. And the shape lists the rows first."], a_at=3)

# ---------------- Lesson 2
section(2, "Add, Scale, Transpose", "three simple operations",
 ["Lesson 2. Add, scale, and transpose.", "The first two work exactly as they did for vectors. The third one is new."], "Lesson 2: Add, scale, transpose")
matrix("Adding two matrices", ["To add two matrices, add the entries that sit in the same place.",
 "One plus ten is eleven.",
 "Two plus twenty is twenty-two.",
 "And the same for the second row: thirty-three, and forty-four.",
 "So the two matrices must have the same shape. Scaling is just as simple: a scalar multiplies every entry."],
 items=[dict(rows=[[1, 2], [3, 4]], label="A"), "+", dict(rows=[[10, 20], [30, 40]], label="B"), "=", dict(rows=[[11, 22], [33, 44]], label="A + B", hide=True)],
 steps=[None, {"hl": [[0, 0, 0], [1, 0, 0]], "show": [[2, 0, 0]]}, {"hl": [[0, 0, 1], [1, 0, 1]], "show": [[2, 0, 1]]}, {"rows": [[0, 1], [1, 1]], "show": [[2, 1, 0], [2, 1, 1]]}, {"note": "Same place, same shape"}])
matrix("The transpose", ["The transpose flips a matrix over, so that its rows become its columns.",
 "The first row of A is one, two, three. It becomes the first column of the transpose.",
 "The second row, four, five, six, becomes the second column.",
 "The shape flips too. A is two by three, so its transpose is three by two.",
 "The transpose is written with a small T. It looks like a detail, but you'll use it constantly, to make the shapes of two matrices fit together."],
 items=[dict(rows=[[1, 2, 3], [4, 5, 6]], label="A   (2 × 3)"), "→", dict(rows=[[1, 4], [2, 5], [3, 6]], label="Aᵀ   (3 × 2)", hide=True)],
 steps=[None, {"rows": [[0, 0]], "show": [[1, 0, 0], [1, 1, 0], [1, 2, 0]], "note": "Row 1 becomes column 1"}, {"rows": [[0, 1]], "show": [[1, 0, 1], [1, 1, 1], [1, 2, 1]], "note": "Row 2 becomes column 2"}, {"note": "2 × 3 becomes 3 × 2"}, {"note": "Aᵀ: rows and columns swapped"}])
code("Add, scale, transpose in NumPy", ["Here are all three in Num pie.",
 "A plus B adds entry by entry. To keep the output short, we print just the first row: eleven, twenty-two.",
 "Two times A doubles every entry. Its first row is two, four.",
 "And A dot T is the transpose. Printed in full, the rows one, two and three, four have become the columns."],
 ["import numpy as np", "A = np.array([[1, 2], [3, 4]])", "B = np.array([[10, 20], [30, 40]])", "print((A + B)[0])", "print((2 * A)[0])", "print(A.T)"], ["[11 22]", "[2 4]", "[[1 3]", " [2 4]]"],
 [None, {"hl": [3], "out": 1, "note": "A + B: entry by entry"}, {"hl": [4], "out": 2, "note": "2A: every entry doubled"}, {"hl": [5], "out": 4, "note": "A.T: the transpose"}], ch="In NumPy")
add("bullets", ["Where does A I use these?",
 "Training changes the weights a little at every step. The weights are a matrix, W, and the changes form a matrix of the same shape.",
 "The update is the one you met in Unit 2, now on a whole table: scale the changes by the learning rate, and subtract them from W.",
 "Pictures are edited in the same way. Scaling a picture's matrix makes it brighter or darker.",
 "And the transpose is the standard tool for lining up rows with columns, as you'll see in Lesson 4."],
 ch="Where AI uses them", head="Where AI uses them",
 items=["Weights: a matrix W;  changes: the same shape", "Update:  W - (learning rate) × changes", "Scale a picture: brighter or darker", "Transpose: make shapes fit"])
worked(2, "editing a picture", "A picture is the matrix\n[[100, 200], [50, 150]].\nMake it half as bright.\nThen make its negative: 255 - each pixel.", "scale, then subtract",
 ["Let's work through an example. A tiny picture is a two by two matrix of brightness values.",
  "First we'll make it half as bright. Then we'll make its negative, where dark becomes light, by taking two hundred and fifty-five minus each pixel."])
code("The program", ["Here is the program.",
 "The picture.",
 "Zero point five times the picture halves every pixel: fifty, one hundred, twenty-five, seventy-five.",
 "And two hundred and fifty-five minus the picture gives the negative. Num pie treats the single number as if it filled a whole matrix. The brightest pixel, two hundred, becomes the darkest, fifty-five."],
 ["import numpy as np", "img = np.array([[100, 200], [50, 150]])", "print(0.5 * img)", "print(255 - img)"], ["[[ 50. 100.]", " [ 25.  75.]]", "[[155  55]", " [205 105]]"],
 [None, {"hl": [1]}, {"hl": [2], "out": 2, "note": "Scale: half as bright"}, {"hl": [3], "out": 4, "note": "255 - each pixel: the negative"}], ch="The program")
add("table", ["Let's trace all four pixels.",
 "One hundred becomes fifty when halved, and one hundred and fifty-five in the negative.",
 "Two hundred becomes one hundred, and fifty-five.",
 "Fifty becomes twenty-five, and two hundred and five.",
 "And one hundred and fifty becomes seventy-five, and one hundred and five. Each entry is handled on its own, and stays in its place."],
 ch="Step by step", head="Step by step: every pixel", cols=["Pixel", "Half as bright", "Negative"], widths=[3.4, 4.2, 4.2],
 rows=[["100", "50", "255 - 100 = 155"], ["200", "100", "255 - 200 = 55"], ["50", "25", "255 - 50 = 205"], ["150", "75", "255 - 150 = 105"]])
tips(["Result: [[50, 100], [25, 75]]  and  [[155, 55], [205, 105]]", "Tip: add and scale never move an entry", "Tip: only the transpose changes the shape"],
 ["The result: the darker picture, and its negative.",
  "A tip. Adding and scaling never move an entry. They only change its value.",
  "Another tip. Of the three operations, only the transpose changes the shape."])
mistakes(["Adding matrices with different shapes", "Transposing when you meant to scale, or the reverse", "Forgetting that the transpose swaps the shape"],
 ["Three mistakes to avoid.", "First, adding matrices with different shapes.",
  "Second, mixing up the operations. Scaling changes the values. Transposing moves them.",
  "Third, forgetting that the transpose swaps the shape. A matrix with two rows and five columns comes back with five rows and two columns."])
practice("A = [[1, 2], [3, 4]]\nWhat is  3A - Aᵀ ?",
 "[[2, 3], [7, 8]]\n3A = [[3, 6], [9, 12]]   and   Aᵀ = [[1, 3], [2, 4]]",
 ["Your turn.", "A is the matrix with the rows one, two, and three, four. What is three A, minus the transpose of A?", "Pause and think.",
  "The rows are two, three, and seven, eight.", "Three A has the rows three, six, and nine, twelve. The transpose has the rows one, three, and two, four. Subtract entry by entry."], a_at=3)

# ---------------- Lesson 3
section(3, "A Matrix Times a Vector", "many dot products at once",
 ["Lesson 3. A matrix times a vector.", "This is where matrices start to earn their place. One multiplication does the work of a whole row of neurons."], "Lesson 3: A matrix times a vector")
matrix("One dot product for each row", ["To multiply a matrix by a vector, take the dot product of each row with the vector.",
 "The first row is one, two, zero. Its dot product with two, one, three is two, plus two, plus zero: four.",
 "The second row is zero, one, three. Its dot product with the vector is zero, plus one, plus nine: ten.",
 "So the answer is a vector with one entry for each row of the matrix: four, ten.",
 "Notice the shapes. The matrix has three columns, and the vector has three entries. Those two numbers must match, because every row needs a partner for each of its entries."],
 items=[dict(rows=[[1, 2, 0], [0, 1, 3]], label="W   (2 × 3)"), "·", dict(rows=[[2], [1], [3]], label="x   (3)"), "=", dict(rows=[[4], [10]], label="Wx   (2)", hide=True)],
 steps=[None, {"rows": [[0, 0]], "cols": [[1, 0]], "show": [[2, 0, 0]], "note": "1×2 + 2×1 + 0×3 = 4"}, {"rows": [[0, 1]], "cols": [[1, 0]], "show": [[2, 1, 0]], "note": "0×2 + 1×1 + 3×3 = 10"}, {"note": "One entry for each row"}, {"note": "Columns of W = entries of x"}])
code("A matrix times a vector in NumPy", ["In Num pie, it is the same at sign as the dot product.",
 "W is two by three, and x has three entries.",
 "W at x gives four, ten.",
 "Print the three shapes, and you can read the rule: two by three, times three, gives two. The threes meet in the middle, and disappear."],
 ["import numpy as np", "W = np.array([[1, 2, 0], [0, 1, 3]])", "x = np.array([2, 1, 3])", "print(W @ x)", "print(W.shape, x.shape, (W @ x).shape)"], ["[ 4 10]", "(2, 3) (3,) (2,)"],
 [None, {"hl": [1, 2]}, {"hl": [3], "out": 1, "note": "One dot product per row"}, {"hl": [4], "out": 2, "note": "(2 × 3) times (3) gives (2)"}], ch="In NumPy")
add("bullets", ["Now connect this to Unit 2. One neuron computes the dot product of its weights with the input, and adds a bias.",
 "A layer is several neurons that all look at the same input. Put each neuron's weights in a row, and you get a matrix, W.",
 "W times x computes every neuron's dot product at once. Add the vector of biases, b, and you have the whole layer.",
 "A layer with two neurons and three inputs has a weight matrix of two by three. Neurons by inputs.",
 "This short formula, W x plus b, is the most repeated line in all of deep learning."],
 ch="A layer is a matrix", head="A layer of neurons is  Wx + b",
 items=["One neuron:  w · x + b", "A layer: one row of W for each neuron", "All the neurons at once:  z = Wx + b", "The shape of W:  neurons × inputs"])
add("flow", ["Here is a complete layer, as a picture.",
 "The input is a vector, x. Here, it has three numbers.",
 "The layer multiplies by its weight matrix, and adds its biases.",
 "It passes each result through an activation function, such as the sigmoid from Unit 1.",
 "And out comes a new vector, with one number for each neuron. Three numbers went in. Two came out. The next layer takes those two as its input."],
 ch="One layer, start to finish", head="One layer, start to finish", steps=["Input x\n3 numbers", "z = Wx + b\nW is 2 × 3", "Activation\na = sigmoid(z)", "Output a\n2 numbers"], note="A layer turns one vector into another", at=[1, 2, 3, 4, 4])
worked(3, "a layer with two neurons", "x = [5, 7, 1]   (study, sleep, missed)\nNeuron 1:  w = [0.6, 0.2, -1.0],  b = -3\nNeuron 2:  w = [0.1, 0.5, 0.0],  b = -4\nFind the output of the layer.", "z = Wx + b, then the sigmoid",
 ["Let's work through an example. Our student from Unit 2 studied five hours, slept seven, and missed one class.",
  "This time, two neurons look at the student. The first is the neuron you already know. The second cares mostly about sleep. We'll compute the whole layer at once."])
code("The program", ["Here is the program.",
 "W has one row for each neuron, and b has one bias for each neuron.",
 "One line computes z for both neurons: zero point four, and zero.",
 "And one more line applies the sigmoid to both: zero point six, and zero point five. The first value matches what we found in Unit 2, when this neuron worked alone."],
 ["import numpy as np", "x = np.array([5, 7, 1])", "W = np.array([[0.6, 0.2, -1.0], [0.1, 0.5, 0.0]])", "b = np.array([-3, -4])", "z = W @ x + b", "print(np.round(z, 1))", "print(np.round(1 / (1 + np.exp(-z)), 2))"], ["[0.4 0. ]", "[0.6 0.5]"],
 [None, {"hl": [2, 3], "note": "One row of W per neuron"}, {"hl": [4, 5], "out": 1, "note": "z = Wx + b"}, {"hl": [6], "out": 2, "note": "The sigmoid of each entry"}], ch="The program")
add("table", ["Let's trace both neurons.",
 "Neuron one: three, plus one point four, minus one, gives three point four. Add the bias, minus three, and z is zero point four. The sigmoid gives zero point six.",
 "Neuron two: zero point five, plus three point five, plus zero, gives four. Add the bias, minus four, and z is exactly zero. The sigmoid of zero is one half."],
 ch="Step by step", head="Step by step: two neurons", cols=["Neuron", "Row of W · x", "+ bias", "sigmoid"], widths=[2.2, 5.0, 2.6, 2.2],
 rows=[["1", "3.0 + 1.4 - 1.0 = 3.4", "3.4 - 3 = 0.4", "0.6"], ["2", "0.5 + 3.5 + 0.0 = 4.0", "4.0 - 4 = 0.0", "0.5"]])
tips(["Result: the layer outputs [0.6, 0.5]", "Tip: the output has one entry per row of W", "Tip: before multiplying, compare the columns of W with the length of x"],
 ["The result: the layer outputs the vector zero point six, zero point five.",
  "A tip. The output always has one entry for each row of W. That is, one for each neuron.",
  "Another tip. Before you multiply, compare the number of columns of W with the length of x. If they differ, stop."])
mistakes(["Using a matrix whose columns don't match the vector", "Multiplying each column, not each row, by the vector", "Forgetting the bias"],
 ["Three mistakes to avoid.", "First, using a matrix whose number of columns doesn't match the vector.",
  "Second, taking the dot product with each column. It is each row that meets the vector.",
  "Third, forgetting the bias. It is added after the multiplication, one bias for each neuron."])
practice("W = [[1, 0], [2, 3]]   and   x = [4, 5]\nWhat is  Wx ?",
 "[4, 23]\nRow 1:  1×4 + 0×5 = 4\nRow 2:  2×4 + 3×5 = 23",
 ["Your turn.", "W has the rows one, zero, and two, three. x is the vector four, five. What is W times x?", "Pause and think.",
  "Four, twenty-three.", "The first row gives four plus zero. The second row gives eight plus fifteen."], a_at=3)

# ---------------- Lesson 4
section(4, "A Matrix Times a Matrix", "rows meet columns",
 ["Lesson 4. A matrix times a matrix.", "This is the operation that A I chips spend their lives doing. It has one rule, applied again and again."], "Lesson 4: A matrix times a matrix")
matrix("Rows meet columns", ["The rule: each entry of the result is the dot product of a row of the first matrix, with a column of the second.",
 "Top left: row one of A, with column one of B. One times five, plus two times seven. Nineteen.",
 "Top right: row one, with column two. Six, plus sixteen. Twenty-two.",
 "Bottom left: row two, with column one. Fifteen, plus twenty-eight. Forty-three.",
 "And bottom right: row two, with column two. Eighteen, plus thirty-two. Fifty. The position of the answer tells you which row, and which column, to use."],
 items=[dict(rows=[[1, 2], [3, 4]], label="A"), "·", dict(rows=[[5, 6], [7, 8]], label="B"), "=", dict(rows=[[19, 22], [43, 50]], label="AB", hide=True)],
 steps=[None, {"rows": [[0, 0]], "cols": [[1, 0]], "show": [[2, 0, 0]], "note": "1×5 + 2×7 = 19"}, {"rows": [[0, 0]], "cols": [[1, 1]], "show": [[2, 0, 1]], "note": "1×6 + 2×8 = 22"}, {"rows": [[0, 1]], "cols": [[1, 0]], "show": [[2, 1, 0]], "note": "3×5 + 4×7 = 43"}, {"rows": [[0, 1]], "cols": [[1, 1]], "show": [[2, 1, 1]], "note": "3×6 + 4×8 = 50"}])
add("big", ["Because rows meet columns, the shapes must fit.",
 "A row of the first matrix must be as long as a column of the second. In other words, the columns of the first must equal the rows of the second. Write the two shapes next to each other: the inner numbers must match.",
 "And the outer numbers give the shape of the result. A two by three matrix, times a three by four matrix, gives a two by four matrix."],
 ch="The rule of shapes", head="The rule of shapes", text="(m × n) · (n × p)   →   (m × p)", sub="The inner numbers must match. The outer numbers give the result.", sc=1.0)
code("Matrix multiplication in NumPy", ["In Num pie, it is the at sign once more.",
 "A at B gives the matrix we just computed by hand.",
 "Now a surprise. B at A gives a different answer. With matrices, the order matters. That is very unlike ordinary numbers, where three times four equals four times three.",
 "And the shape rule in action. A matrix of two by three, times one of three by four, has the shape two by four."],
 ["import numpy as np", "A = np.array([[1, 2], [3, 4]])", "B = np.array([[5, 6], [7, 8]])", "print(A @ B)", "print(B @ A)", "C, D = np.ones((2, 3)), np.ones((3, 4))", "print((C @ D).shape)"], ["[[19 22]", " [43 50]]", "[[23 34]", " [31 46]]", "(2, 4)"],
 [None, {"hl": [3], "out": 2, "note": "A @ B"}, {"hl": [4], "out": 4, "note": "B @ A is different: order matters"}, {"hl": [5, 6], "out": 5, "note": "(2 × 3) · (3 × 4) → (2 × 4)"}], ch="In NumPy", stack=True)
add("bullets", ["Why does A I need this?",
 "In Lesson 3, one layer handled one student. But a model never looks at one example at a time. It takes a batch: many examples, stacked as the rows of a matrix, X.",
 "Multiply X by the transpose of W, and every example meets every neuron, in one operation.",
 "Graphics chips, called G P Us, can do billions of these small multiplications side by side. That is why they power modern A I.",
 "When you read that training a model took weeks on thousands of chips, nearly all of that time was matrix multiplication."],
 ch="Why AI needs it", head="Why AI needs it: a whole batch at once",
 items=["A batch: many examples as the rows of X", "X · Wᵀ: every example meets every neuron", "GPUs do these multiplications side by side", "Training time is mostly matrix multiplication"])
worked(4, "a whole class at once", "Four students are the rows of X  (4 × 3).\nThe layer has 2 neurons: W is 2 × 3.\nCompute  Z = X · Wᵀ + b  for everyone.\nWhat is the shape of Z?", "check the shapes, then multiply",
 ["Let's work through an example. The four students from Lesson 1 are the rows of X, which is four by three. The layer from Lesson 3 has two neurons, so W is two by three.",
  "We want z for every student and every neuron. Before computing anything, we'll check the shapes."])
code("The program", ["Here is the program. The layer, W and b, is the same as before.",
 "X is four by three. W is two by three, so its transpose is three by two. The inner numbers match: three, and three.",
 "One line computes everything.",
 "The result has four rows and two columns: one row for each student, one column for each neuron.",
 "And here it is. The first row, zero point four and zero, is the student we computed by hand in Lesson 3. The other three came for free."],
 ["# W (2 × 3) and b: as before", "X = np.array([[5, 7, 1], [2, 6, 3],", "              [8, 8, 0], [4, 5, 2]])", "print(X.shape, W.T.shape)", "Z = X @ W.T + b", "print(Z.shape)", "print(np.round(Z, 1))"], ["(4, 3) (3, 2)", "(4, 2)", "[[ 0.4  0. ]", " [-3.6 -0.8]", " [ 3.4  0.8]", " [-1.6 -1.1]]"],
 [None, {"hl": [1, 2, 3], "out": 1, "note": "(4 × 3) · (3 × 2): the 3s match"}, {"hl": [4], "note": "Z = X · Wᵀ + b"}, {"hl": [5], "out": 2, "note": "Students × neurons"}, {"hl": [6], "out": 6}], ch="The program", pre=LAYER, side=True)
add("table", ["Let's trace the shapes, because the shapes are the whole trick.",
 "X is four by three: students by features.",
 "W is two by three: neurons by features. Its transpose is three by two.",
 "X times W transposed: four by three, times three by two. The threes match, and the result is four by two.",
 "Adding b keeps that shape. Num pie adds the two biases to every row."],
 ch="Step by step", head="Step by step: follow the shapes", cols=["Object", "Shape", "Meaning"], widths=[3.4, 3.4, 5.2],
 rows=[["X", "4 × 3", "students × features"], ["W,  Wᵀ", "2 × 3,  3 × 2", "neurons × features, flipped"], ["X · Wᵀ", "(4 × 3) · (3 × 2)", "4 × 2"], ["Z = X · Wᵀ + b", "4 × 2", "students × neurons"]])
tips(["Result: Z is 4 × 2, one row per student", "Tip: write the shapes side by side; the inner numbers must match", "Tip: if they don't match, a transpose is often the fix"],
 ["The result: Z is four by two. One row for each student, one column for each neuron.",
  "A tip. Write the two shapes side by side. The inner numbers must match.",
  "Another tip. If they don't match, a transpose is often the fix. But make sure it means what you intend."])
mistakes(["Entry by entry is A * B, not A @ B", "Assuming AB equals BA", "Multiplying shapes whose inner numbers differ"],
 ["Three mistakes to avoid.", "First, multiplying entry by entry. In Num pie, the star does that. Matrix multiplication is the at sign.",
  "Second, assuming that A B equals B A. Usually, it does not.",
  "Third, multiplying shapes whose inner numbers differ. Num pie will stop with an error, and the error message shows the two shapes. Read it."])
practice("A is 3 × 5, and B is 5 × 2.\nWhat is the shape of AB?\nCan you compute BA?",
 "AB is 3 × 2.\nBA is not possible:  (5 × 2) · (3 × 5),  2 ≠ 3",
 ["Your turn.", "A is three by five, and B is five by two. What is the shape of A B? And can you compute B A?", "Pause and think.",
  "A B is three by two. And B A is not possible.", "For A B, the inner numbers are five and five, so it works, and the outer numbers give three by two. For B A, the inner numbers are two and three. They don't match."], a_at=3)

# ---------------- Lesson 5
section(5, "Matrices Move Points", "stretch, turn, flip",
 ["Lesson 5. Matrices move points.", "So far, a matrix has been a table. Here is a second way to see it, and it explains what a neural network really does."], "Lesson 5: Matrices move points")
plot("A matrix is a transformation", ["Multiply a vector by a matrix, and you get a new vector. So a matrix is a machine that moves points. Take v, the vector two, one.",
 "This matrix has twos on its diagonal. It doubles both entries, and v moves to four, two. It stretches.",
 "This one sends v to minus one, two. Same length, but turned by a quarter of a circle. It rotates.",
 "And this one changes the sign of the second entry, so v moves to two, minus one. It flips, like a mirror.",
 "Every matrix does some mix of stretching, turning, and flipping. And it does the same thing to every point at once."],
 xr=[-2, 5, 1], yr=[-2, 3, 1], xl=7.7, yl=5.5, xlabel="x₁", ylabel="x₂",
 vecs=[dict(b=[2, 1], label="v = [2, 1]", dir="DR"), dict(b=[4, 2], label="stretch: [4, 2]", dir="U", col=1), dict(b=[-1, 2], label="turn: [-1, 2]", dir="U", col=2), dict(b=[2, -1], label="flip: [2, -1]", dir="D", col=4)], show0=dict(vecs=[0]),
 steps=[None, {"vecs": [1], "note": "[[2, 0], [0, 2]]: stretch"}, {"vecs": [2], "note": "[[0, -1], [1, 0]]: a quarter turn"}, {"vecs": [3], "note": "[[1, 0], [0, -1]]: flip"}, {"note": "A matrix moves every point"}])
matrix("The identity matrix", ["One matrix is special, because it does nothing at all.",
 "It has ones on the diagonal, and zeros everywhere else. It is called the identity matrix, and written with a capital I.",
 "Multiply it by any vector, and the vector comes back unchanged. The first row picks out the first entry, and the second row picks out the second.",
 "The identity is to matrices what the number one is to multiplication. It is the starting point from which every other transformation departs."],
 items=[dict(rows=[[1, 0], [0, 1]], label="I"), "·", dict(rows=[[2], [1]], label="v"), "=", dict(rows=[[2], [1]], label="v, unchanged", hide=True)],
 steps=[None, {"hl": [[0, 0, 0], [0, 1, 1]], "note": "1s on the diagonal, 0s elsewhere"}, {"showall": [2], "note": "I · v = v"}, {"note": "The matrix that changes nothing"}])
code("Transformations in NumPy", ["Let's check these in Num pie.",
 "R is the quarter turn, and S is the stretch.",
 "R at v gives minus one, two. S at v gives four, two. Just like the picture.",
 "The function eye builds an identity matrix, and it returns v unchanged.",
 "Now the important one. S at R is a single matrix that turns, and then stretches. Two transformations, multiplied into one."],
 ["import numpy as np", "v = np.array([2, 1])", "R = np.array([[0, -1], [1, 0]])", "S = np.array([[2, 0], [0, 2]])", "print(R @ v, S @ v)", "print(np.eye(2) @ v)", "print((S @ R) @ v)"], ["[-1  2] [4 2]", "[2. 1.]", "[-2  4]"],
 [None, {"hl": [2, 3], "note": "R: turn.  S: stretch"}, {"hl": [4], "out": 1}, {"hl": [5], "out": 2, "note": "np.eye(2): the identity"}, {"hl": [6], "out": 3, "note": "S @ R: turn, then stretch"}], ch="In NumPy")
add("bullets", ["This is the best way to picture a neural network.",
 "The data starts as a cloud of points. Each layer multiplies by a matrix, which stretches and turns the whole cloud.",
 "It adds a bias, which shifts the cloud.",
 "And it applies an activation function, which bends it. That bend is what a matrix alone can never do.",
 "Layer after layer, the cloud is reshaped, until the points of different classes lie far apart, and a simple line can separate cats from dogs."],
 ch="What a network does", head="A network reshapes the data, layer by layer",
 items=["Multiply by W: stretch and turn the cloud of points", "Add b: shift it", "Activation: bend it", "Repeat, until the classes are easy to separate"])
worked(5, "turn, then stretch", "Take the point [3, 1].\nTurn it:  R = [[0, -1], [1, 0]]\nThen stretch it:  S = [[2, 0], [0, 1]]\nFind one matrix that does both.", "two steps, then one",
 ["Let's work through an example. We take the point three, one. First, we turn it by a quarter of a circle, with the matrix R. Then we stretch it sideways, with the matrix S, which doubles only the first entry.",
  "We'll do it in two steps. Then we'll find a single matrix that does both at once."])
code("The program", ["Here is the program.",
 "The point, and the two matrices.",
 "Step one: R at p turns the point to minus one, three.",
 "Step two: S doubles the first entry. The point lands on minus two, three.",
 "Now the shortcut. M is S at R. Applied to p, it gives minus two, three directly. Notice the order: the matrix that acts first stands on the right, next to the vector."],
 ["import numpy as np", "p = np.array([3, 1])", "R = np.array([[0, -1], [1, 0]])", "S = np.array([[2, 0], [0, 1]])", "q = R @ p", "print(q, S @ q)", "M = S @ R", "print(M[0], M[1], M @ p)"], ["[-1  3] [-2  3]", "[ 0 -2] [1 0] [-2  3]"],
 [None, {"hl": [1, 2, 3]}, {"hl": [4, 5], "out": 1, "note": "Turn: [-1, 3]"}, {"hl": [5], "out": 1, "note": "Then stretch: [-2, 3]"}, {"hl": [6, 7], "out": 2, "note": "M = S @ R does both"}], ch="The program")
plot("Step by step: the point moves", ["Let's follow the point on a graph.",
 "It starts at three, one.",
 "The quarter turn carries it to minus one, three.",
 "The sideways stretch doubles the first entry, and it lands on minus two, three.",
 "The single matrix M takes it there in one move. In a network, each layer is one such move."],
 xr=[-5, 4, 1], yr=[0, 4, 1], xl=7.7, yl=4.4, xlabel="x₁", ylabel="x₂",
 vecs=[dict(b=[3, 1], label="p = [3, 1]", dir="U"), dict(b=[-1, 3], label="Rp = [-1, 3]", dir="U", col=1), dict(b=[-2, 3], label="SRp = [-2, 3]", dir="L", col=2)],
 steps=[None, {"vecs": [0]}, {"vecs": [1], "note": "Turn"}, {"vecs": [2], "note": "Then stretch sideways"}, {"note": "M = S · R: one move"}], ch="Step by step")
tips(["Result: the point lands on [-2, 3];  M = [[0, -2], [1, 0]]", "Tip: the matrix that acts first stands nearest the vector", "Tip: several layers of matrices, with no activation, collapse into one"],
 ["The result: the point lands on minus two, three, and the single matrix M has the rows zero, minus two, and one, zero.",
  "A tip. The matrix that acts first stands nearest to the vector. Read a product from right to left.",
  "Another tip, and a deep one. Several matrices in a row can always be multiplied into one. So a network needs activation functions between its layers. Without them, a hundred layers would be no better than one."])
mistakes(["Applying the matrices in the wrong order", "Expecting S @ R to equal R @ S", "Thinking a matrix can bend space: it cannot"],
 ["Three mistakes to avoid.", "First, applying the matrices in the wrong order.",
  "Second, expecting S at R to equal R at S. Stretching and then turning is not the same as turning and then stretching.",
  "Third, thinking a matrix can bend space. It can't. Straight lines stay straight. Only an activation function bends."])
practice("What does the matrix [[0, 1], [1, 0]]\ndo to the vector [5, 2]?",
 "It gives [2, 5]: it swaps the two entries.\nRow 1:  0×5 + 1×2 = 2.   Row 2:  1×5 + 0×2 = 5.",
 ["Your turn.", "What does the matrix with the rows zero, one, and one, zero, do to the vector five, two?", "Pause and think.",
  "It gives two, five. It swaps the two entries.", "The first row picks out the second entry, and the second row picks out the first. On a graph, that is a flip across the diagonal."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 3 together with one complete program.", "It is a small neural network with two layers, written with nothing but matrices. It makes predictions for four students in one pass."],
 ch="Putting Unit 3 together: a two-layer network", tag="Putting Unit 3 together", color="#ffd166", title="A Two-Layer Neural Network", sub="a whole class, in one pass")
add("flow", ["Here is the problem. For four students, we know the hours studied and the hours slept. A small network, whose weights have already been trained, will give each one a probability of passing.",
 "The network has two layers. The first has three neurons, with Ray-loo. The second has one neuron, with a sigmoid. Running the data through it is called the forward pass.",
 "The plan has four steps. Put the students in a matrix, X.",
 "Write down the weights and biases of both layers.",
 "Compute the first layer, for everyone.",
 "And compute the second layer, to get the probabilities."],
 ch="The problem", head="The problem: a forward pass", steps=["1. The data:\nX is 4 × 2", "2. Weights:\nW1, b1, W2, b2", "3. Layer 1:\nReLU", "4. Layer 2:\nsigmoid"], note="2 inputs  →  3 neurons  →  1 output", at=[2, 3, 4, 5, 5])
code("Step 1: the data", ["Step one. The data.",
 "Four students, two features each. X is four by two."],
 ["X = np.array([[5, 7], [2, 6], [8, 8], [4, 5]])"], [],
 [None, {"hl": [0], "note": "X: 4 students × 2 features"}], ch="Step 1: the data", run=False)
code("Step 2: the weights", ["Step two. The weights.",
 "Layer one has three neurons and two inputs, so W one is three by two, with three biases. The first neuron watches the hours of study. The second watches the sleep. The third fires when a student sleeps much more than they study.",
 "Layer two has one neuron, which reads the three outputs of layer one. So W two is one by three, with one bias."],
 ["W1 = np.array([[0.5, 0.0], [0.0, 0.5],", "               [-0.5, 0.5]])", "b1 = np.array([-2, -3, 0])", "W2 = np.array([[2.0, 1.0, -1.0]])", "b2 = np.array([-1])"], [],
 [None, {"hl": [0, 1, 2], "note": "Layer 1: W1 is 3 × 2 (neurons × inputs)"}, {"hl": [3, 4], "note": "Layer 2: W2 is 1 × 3"}], ch="Step 2: the weights", run=False)
code("Step 3: the first layer", ["Step three. The first layer.",
 "X times W one transposed, plus b one. Four by two, times two by three, gives four by three: three values for each student.",
 "Then Ray-loo turns every negative value into zero. We call the result H, for hidden layer."],
 ["H = np.maximum(0, X @ W1.T + b1)", "print(H)"], [],
 [None, {"hl": [0], "note": "(4 × 2) · (2 × 3) → (4 × 3)"}, {"hl": [0, 1], "note": "ReLU: max(0, z)"}], ch="Step 3: the first layer", run=False)
code("Step 4: the second layer", ["Step four. The second layer.",
 "H times W two transposed, plus b two. Four by three, times three by one, gives four by one: a single value for each student.",
 "And the sigmoid turns that value into a probability."],
 ["P = 1 / (1 + np.exp(-(H @ W2.T + b2)))", "print(np.round(P, 2))"], [],
 [None, {"hl": [0], "note": "(4 × 3) · (3 × 1) → (4 × 1)"}, {"hl": [0, 1], "note": "sigmoid: a probability"}], ch="Step 4: the second layer", run=False)
code("The complete program, running", ["Here is the complete program, and a real run.",
 "First, the hidden layer, H. One row for each student, one column for each neuron. Look at the second student, who studied two hours and slept six. The first two neurons stay silent, and the third fires strongly.",
 "Then the probabilities. The first student gets zero point three eight. The second, only zero point zero five. The third, who studied eight hours, gets zero point nine eight. And the fourth, zero point one eight.",
 "Count what the program did. Two matrix multiplications, two additions, and two activation functions. That is a complete neural network.",
 "The largest models in the world run the same few lines, with far bigger matrices, and many more layers."],
 ["import numpy as np", "X = np.array([[5, 7], [2, 6], [8, 8], [4, 5]])", "W1 = np.array([[0.5, 0.0], [0.0, 0.5],", "               [-0.5, 0.5]])", "b1 = np.array([-2, -3, 0])", "W2 = np.array([[2.0, 1.0, -1.0]])", "b2 = np.array([-1])", "H = np.maximum(0, X @ W1.T + b1)", "print(H)", "P = 1 / (1 + np.exp(-(H @ W2.T + b2)))", "print(np.round(P, 2))"],
 ["[[0.5 0.5 1. ]", " [0.  0.  2. ]", " [2.  1.  0. ]", " [0.  0.  0.5]]", "[[0.38]", " [0.05]", " [0.98]", " [0.18]]"],
 [None, {"hl": [7, 8], "out": 4}, {"hl": [9, 10], "out": 8}, {"hl": [7, 9]}, {"hl": []}], ch="The complete program", side=True, maxh=5.6, y=-0.6, csc=0.75)
add("bullets", ["This is how the idea scales up.",
 "A model's knowledge lives in its weight matrices. A large language model has hundreds of them, holding billions of numbers.",
 "Answering a question means one forward pass: the input goes through every layer, one matrix multiplication after another.",
 "Training means adjusting every entry of every matrix, a little at a time, until the outputs are right.",
 "How does the model know which way to adjust each number? That is the question of the next two units: derivatives, and gradient descent."],
 ch="Matrices in modern AI", head="Matrices in modern AI",
 items=["A model's knowledge: its weight matrices", "An answer: one forward pass through the layers", "Training: adjust every entry, a little at a time", "Which way? Derivatives and gradients (Units 4, 5)"])
add("table", ["Here are the key terms from this unit.",
 "A matrix is a table of numbers, and its shape is rows by columns.",
 "The transpose swaps rows and columns.",
 "Matrix multiplication takes the dot product of each row with each column.",
 "The identity matrix changes nothing.",
 "A layer computes W x plus b, followed by an activation.",
 "And a forward pass sends the data through all the layers."],
 ch="Key terms from Unit 3", head="Key terms from Unit 3", cols=["Term", "Meaning"], widths=[3.6, 8.6],
 rows=[["Matrix, shape", "A table of numbers;  rows × columns"], ["Transpose, Aᵀ", "Rows and columns swapped"], ["Matrix product", "Each row · each column"], ["Identity, I", "The matrix that changes nothing"], ["Layer", "Wx + b, then an activation"], ["Forward pass", "The data goes through all the layers"]])
add("bullets", ["Here is Unit 3 in four lines.",
 "A matrix is a table: rows by columns. Data, pictures and weights are all matrices.",
 "Add and scale work entry by entry. The transpose swaps rows and columns.",
 "To multiply, rows meet columns, and the inner numbers of the shapes must match.",
 "And a layer of a network is one matrix multiplication, a bias, and an activation."],
 ch="Unit 3 in four lines", head="Unit 3 in four lines",
 items=["A matrix: rows × columns.  Data, pictures, weights", "Add and scale: entry by entry.  Transpose: swap", "Multiply: rows meet columns; inner numbers match", "A layer:  Wx + b,  then an activation"])
practice("A network takes 10 inputs.\nLayer 1 has 6 neurons, and layer 2 has 3 neurons.\nWhat are the shapes of W1 and W2?",
 "W1 is 6 × 10, and W2 is 3 × 6.\nThe shape is always  neurons × inputs,\nand layer 2 takes the 6 outputs of layer 1.",
 ["One last question for you.", "A network takes ten inputs. Layer one has six neurons, and layer two has three neurons. What are the shapes of W one, and W two?",
  "Pause and think.", "W one is six by ten, and W two is three by six.", "The shape of a weight matrix is always neurons by inputs. Layer one has six neurons and ten inputs. Layer two has three neurons, and its inputs are the six outputs of layer one."], a_at=3)
add("outro", ["That's Unit 3 of Math for A I. You've built a neural network out of matrices, and you know what every line does.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, in Unit 4, we ask how a model improves. The answer starts with slopes, and derivatives."], next="Next: Unit 4, Derivatives and Slopes")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
