from math_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="math_ai_u2", course=COURSE, unit_no=2, unit="Vectors", units=UNITS,
 title="Math for AI, Unit 2: Vectors (Length, Distance, Dot Product, Cosine Similarity, Embeddings)",
 summary="Vectors carry all the data in artificial intelligence. Learn what a vector is and how a house, a photo or a word becomes one, how to add and scale vectors, how to measure a vector's length and the distance between two vectors, what the dot product is and why it is the heart of every neuron, and how cosine similarity compares directions, which is the idea behind embeddings and search by meaning. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete Python program: a tiny movie recommender built from vectors. Every program shown has been run, and its real output is on screen.",
 prev="Math for AI, Unit 1: Numbers, Functions and Graphs", next="Math for AI, Unit 3: Matrices",
 tags="math for AI, vectors for machine learning, linear algebra for AI, vector addition, vector length, norm, euclidean distance, dot product, cosine similarity, embeddings, word vectors, NumPy vectors, recommender system, math for machine learning, Sigma AI Academy",
 hashtags="#MathForAI #LinearAlgebra #AI",
 thumb=("MATH FOR AI  ·  UNIT 2", "VECTORS", "IN AI", "dot product, cosine, embeddings"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)
NP = ["import numpy as np"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Math for A I, Unit 2: vectors.",
 "In Unit 1, a model was a function that took a number and gave back a number. But real data is never one number. A house has a size, a number of rooms, and an age. A photo has millions of pixels. So we need a way to handle many numbers as one object. That object is the vector, and it carries all the data in A I.",
 "First, you'll see what a vector is.",
 "Then you'll add vectors, and scale them.",
 "You'll measure their length, and the distance between them.",
 "You'll meet the dot product, the most important operation in A I.",
 "And you'll compare directions, which is how machines compare meanings.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 2: Vectors",
 topics=["1  What a vector is", "2  Adding and scaling", "3  Length and distance", "4  The dot product", "5  Cosine similarity and embeddings"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "What a Vector Is", "a list of numbers that belongs together",
 ["Lesson 1. What a vector is.", "A vector is an ordered list of numbers. That's all. But there are two useful ways to look at it."], "Lesson 1: What a vector is")
add("bullets", ["Here is a house, described for a price model.",
 "It has one hundred and twenty square metres, three rooms, and it is fifteen years old. Written together, in square brackets, those three numbers are a vector.",
 "Each number is called a component, and the order matters. The first is always the size, the second is always the rooms.",
 "The number of components is the dimension. This vector has dimension three.",
 "In notation, a vector gets a bold letter, x, and its components get the subscripts you met in Unit 1: x one, x two, x three."],
 ch="A vector is a list of numbers", head="A vector is a list of numbers",
 items=["A house:  x = [120, 3, 15]", "Components: size, rooms, age. The order matters", "Dimension: how many components (here, 3)", "x = [x₁, x₂, x₃]"])
plot("A vector as a point, and as an arrow", ["The second way to look at a vector is as a picture. That only works in two dimensions, but it builds the right intuition.",
 "Take the vector three, two. Go three to the right, and two up. You arrive at a point.",
 "Or draw an arrow from the origin to that point. The arrow has a length, and it has a direction.",
 "Both pictures are the same vector. The point view is useful when vectors are data. The arrow view is useful when we add them, or compare directions.",
 "With three components, you would need a third axis. With a thousand, nobody can draw it. But the math works in exactly the same way."],
 xr=[0, 5, 1], yr=[0, 4, 1], xl=6.5, yl=5.2, xlabel="x₁", ylabel="x₂",
 points=[dict(p=[3, 2], label="(3, 2)", dir="UR")], vecs=[dict(b=[3, 2], label="v = [3, 2]", dir="DR", mid=True)], segs=[dict(a=[0, 0], b=[3, 0], col=2), dict(a=[3, 0], b=[3, 2], col=2)],
 steps=[None, {"segs": [0, 1], "points": [0], "note": "3 to the right, 2 up: a point"}, {"vecs": [0], "note": "Or an arrow from the origin"}, {"note": "Point: data.  Arrow: length and direction"}, {"note": "More dimensions: the same math"}])
code("A vector in NumPy", ["In Python, a vector is a Num pie array.",
 "Here is our house.",
 "Its shape is three, with a comma. That is Num pie's way of saying: one list, with three components.",
 "Square brackets pick out one component. Remember that Python counts from zero, so position zero is the size, and position two is the age."],
 ["import numpy as np", "house = np.array([120, 3, 15])", "print(house.shape)", "print(house[0], house[2])"], ["(3,)", "120 15"],
 [None, {"hl": [1], "note": "x = [120, 3, 15]"}, {"hl": [2], "out": 1, "note": "Dimension 3"}, {"hl": [3], "out": 2, "note": "x₁ is house[0]"}], ch="A vector in NumPy")
add("bullets", ["In A I, absolutely everything is turned into a vector before a model sees it.",
 "A row of a table is a vector. Each column gives one component.",
 "A picture is a vector: the brightness of every pixel, one after the other.",
 "A sound is a vector of loudness values, thousands for each second.",
 "And a word is a vector too. A language model gives every word a list of hundreds of numbers. We'll come back to that at the end of this unit."],
 ch="Everything is a vector", head="In AI, everything is a vector",
 items=["A row of a table: one component per column", "A picture: the brightness of every pixel", "A sound: thousands of values per second", "A word: hundreds of numbers (an embedding)"])
worked(1, "a picture as a vector", "A tiny picture has 2 rows and 2 columns.\nTurn it into a vector.\nWhat is the dimension for a 28 by 28 picture?", "read the pixels row by row",
 ["Let's work through an example. A tiny grey picture has two rows and two columns of pixels. Each pixel is a brightness, from zero for black, to two hundred and fifty-five for white.",
  "We'll turn the picture into a vector, and then work out the dimension for a picture of twenty-eight by twenty-eight pixels, the size of a famous dataset of handwritten digits."])
code("The program", ["Here is the program.",
 "The picture is a small table: two rows of two pixels.",
 "Flatten reads the table row by row, and lays the values out in one line.",
 "The result is a vector with four components: zero, two hundred and fifty-five, one hundred and twenty-eight, sixty-four.",
 "For a picture of twenty-eight by twenty-eight, the dimension is twenty-eight times twenty-eight: seven hundred and eighty-four."],
 ["import numpy as np", "img = np.array([[0, 255],", "                [128, 64]])", "v = img.flatten()", "print(v, v.shape)", "print(28 * 28)"], ["[  0 255 128  64] (4,)", "784"],
 [None, {"hl": [1, 2], "note": "2 rows, 2 columns"}, {"hl": [3], "note": "flatten: row after row"}, {"hl": [4], "out": 1, "note": "A vector of dimension 4"}, {"hl": [5], "out": 2, "note": "rows × columns"}], ch="The program")
add("table", ["Let's put a few vectors side by side.",
 "A place on a map: two numbers. Dimension two.",
 "Our house: three numbers.",
 "The tiny picture: four pixels.",
 "A handwritten digit: seven hundred and eighty-four pixels.",
 "And a word inside a language model: often a thousand numbers or more. Nobody can picture a thousand dimensions, and nobody needs to. The rules you learn today in two dimensions stay exactly the same."],
 ch="Step by step", head="Step by step: things as vectors", cols=["Thing", "Vector", "Dimension"], widths=[4.2, 5.0, 3.0],
 rows=[["A place on a map", "[x, y]", "2"], ["A house", "[size, rooms, age]", "3"], ["A 2 × 2 picture", "[0, 255, 128, 64]", "4"], ["A 28 × 28 picture", "784 pixel values", "784"], ["A word in a language model", "an embedding", "1,000 or more"]])
tips(["Result: the picture is [0, 255, 128, 64]; 28 × 28 gives 784", "Tip: dimension means \"how many numbers\"", "Tip: every example must use the same order of components"],
 ["The result: the tiny picture is a vector of dimension four, and a picture of twenty-eight by twenty-eight has dimension seven hundred and eighty-four.",
  "A tip. In A I, dimension simply means: how many numbers.",
  "Another tip. Every example must use the same order of components. If size comes first for one house, it comes first for all of them."])
mistakes(["Mixing up the order of the components", "Thinking a vector must be something you can draw", "Confusing the dimension (how many) with the values"],
 ["Three mistakes to avoid.", "First, mixing up the order of the components. To a model, three rooms and three square metres are very different things.",
  "Second, thinking a vector must be something you can draw. Most can't be drawn, and that is fine.",
  "Third, confusing the dimension with the values. The vector one million, two million has large values, but its dimension is only two."])
practice("A colour is stored as three numbers from 0 to 255:\nred, green, blue.\nWhat is the dimension? Write pure red as a vector.",
 "Dimension 3.   Pure red is [255, 0, 0]",
 ["Your turn.", "A colour is stored as three numbers, from zero to two hundred and fifty-five: red, green, and blue. What is the dimension? And how do you write pure red as a vector?", "Pause and think.",
  "The dimension is three, and pure red is two hundred and fifty-five, zero, zero.", "All of the red, none of the green, none of the blue. And the order matters: red must come first."], a_at=3)

# ---------------- Lesson 2
section(2, "Adding and Scaling", "the two basic operations",
 ["Lesson 2. Adding, and scaling.", "There are only two basic things you can do with vectors. You can add two of them, and you can multiply one by a number. Everything else is built from these."], "Lesson 2: Adding and scaling")
plot("Adding two vectors", ["To add two vectors, add them component by component.",
 "Here is a, the vector three, one.",
 "And here is b, the vector one, two. We draw it starting where a ends.",
 "The sum goes from the start to the finish. Three plus one is four. One plus two is three. So a plus b is the vector four, three.",
 "Think of two moves, one after the other. Adding vectors combines them into a single move."],
 xr=[0, 5, 1], yr=[0, 4, 1], xl=6.5, yl=5.2, xlabel="x₁", ylabel="x₂",
 vecs=[dict(b=[3, 1], label="a = [3, 1]", dir="DR", mid=True), dict(a=[3, 1], b=[4, 3], label="b = [1, 2]", dir="R", mid=True, col=1), dict(b=[4, 3], label="a + b = [4, 3]", dir="UL", mid=True, col=2)],
 steps=[None, {"vecs": [0]}, {"vecs": [1], "note": "b starts where a ends"}, {"vecs": [2], "note": "[3 + 1, 1 + 2] = [4, 3]"}, {"note": "Two moves become one"}])
plot("Scaling a vector", ["To scale a vector, multiply every component by the same number. That number is called a scalar.",
 "Here is a, the vector two, one.",
 "Two times a is four, two. The arrow points the same way, and is twice as long.",
 "Minus one times a is minus two, minus one. The same length, in the opposite direction.",
 "So scaling changes the length of a vector, and can flip it around. But it never turns it."],
 xr=[-3, 5, 1], yr=[-2, 3, 1], xl=8.0, yl=5.0, xlabel="x₁", ylabel="x₂",
 vecs=[dict(b=[4, 2], label="2a = [4, 2]", dir="UL", col=1), dict(b=[2, 1], label="a = [2, 1]", dir="DR"), dict(b=[-2, -1], label="-1a = [-2, -1]", dir="D", col=4)],
 steps=[None, {"vecs": [1]}, {"vecs": [0], "note": "2a: twice as long"}, {"vecs": [2], "note": "-1a: flipped around"}, {"note": "Scaling never turns a vector"}])
code("Adding and scaling in NumPy", ["Num pie does both, exactly as you'd write them in math.",
 "Two vectors, a and b.",
 "a plus b: four, three.",
 "Two times a: six, two.",
 "And subtraction works the same way, component by component: two, minus one. The difference between two vectors will be very useful in the next lesson."],
 ["import numpy as np", "a = np.array([3, 1])", "b = np.array([1, 2])", "print(a + b)", "print(2 * a)", "print(a - b)"], ["[4 3]", "[6 2]", "[ 2 -1]"],
 [None, {"hl": [1, 2]}, {"hl": [3], "out": 1, "note": "Add component by component"}, {"hl": [4], "out": 2, "note": "Multiply every component"}, {"hl": [5], "out": 3, "note": "a - b: the difference"}], ch="In NumPy")
add("bullets", ["Why do these two simple operations matter so much in A I?",
 "Because training is made of them. A model's weights form one long vector, with billions of components.",
 "At every training step, the model computes a second vector, that says how each weight should change.",
 "That change is scaled by a small number, called the learning rate, and then added to the weights.",
 "Scale, then add. Repeat that millions of times, and a model has learned. You'll see where the change comes from in Unit 5."],
 ch="Why it matters in AI", head="Why it matters: training is add and scale",
 items=["The weights of a model: one long vector", "Each step computes a vector of changes", "Scale it by a small number: the learning rate", "Add it to the weights, and repeat"])
worked(2, "the average student", "Three students: [2, 8], [4, 6] and [6, 7]\n(hours studied, hours slept).\nFind the average student.", "add the vectors, then scale by 1/3",
 ["Let's work through an example. Three students are described by two numbers each: the hours they studied, and the hours they slept.",
  "We want the average student, as a vector. The recipe uses both operations: add the three vectors, then scale the sum by one third."])
code("The program", ["Here is the program.",
 "The three students are the rows of a table.",
 "We add the three rows. The total is twelve hours of study, and twenty-one hours of sleep.",
 "Dividing by three scales the total by one third. The average student studied four hours, and slept seven.",
 "Num pie can do it in one call. Mean, with axis zero, averages down each column."],
 ["import numpy as np", "X = np.array([[2, 8], [4, 6], [6, 7]])", "total = X[0] + X[1] + X[2]", "print(total)", "print(total / 3)", "print(X.mean(axis=0))"], ["[12 21]", "[4. 7.]", "[4. 7.]"],
 [None, {"hl": [1]}, {"hl": [2, 3], "out": 1, "note": "Add the three vectors"}, {"hl": [4], "out": 2, "note": "Scale by 1/3"}, {"hl": [5], "out": 3, "note": "The mean vector, in one call"}], ch="The program")
add("table", ["Let's trace it.",
 "Start with the first student: two, eight.",
 "Add the second. Two plus four is six. Eight plus six is fourteen.",
 "Add the third. Six plus six is twelve. Fourteen plus seven is twenty-one.",
 "Now scale by one third. Twelve divided by three is four. Twenty-one divided by three is seven."],
 ch="Step by step", head="Step by step: the average vector", cols=["Step", "Hours studied", "Hours slept"], widths=[4.4, 3.8, 3.8],
 rows=[["Student 1", "2", "8"], ["Add student 2", "2 + 4 = 6", "8 + 6 = 14"], ["Add student 3", "6 + 6 = 12", "14 + 7 = 21"], ["Scale by 1/3", "12 / 3 = 4", "21 / 3 = 7"]])
tips(["Result: the average student is [4, 7]", "Tip: each component is handled on its own", "Tip: the average of a group of vectors is its centre"],
 ["The result: the average student is the vector four, seven.",
  "A tip. In addition and scaling, each component is handled on its own. The hours of study never mix with the hours of sleep.",
  "Another tip. The average of a group of vectors is the centre of the group. Many algorithms describe a whole group by this one vector."])
mistakes(["Adding vectors of different dimensions", "Using + on Python lists: it joins them", "Scaling only one of the components"],
 ["Three mistakes to avoid.", "First, adding vectors of different dimensions. It makes no sense, and Num pie will refuse.",
  "Second, a trap for programmers. The plus sign on plain Python lists does not add them. It joins them into one longer list. Use Num pie arrays.",
  "Third, scaling only one of the components. A scalar multiplies all of them."])
practice("a = [1, 4]   and   b = [3, -2]\nWhat is  2a + b ?",
 "[5, 6]\n2a = [2, 8],   then   [2 + 3, 8 - 2] = [5, 6]",
 ["Your turn.", "a is the vector one, four. b is the vector three, minus two. What is two a, plus b?", "Pause and think.",
  "Five, six.", "Scale first: two a is two, eight. Then add b. Two plus three is five, and eight minus two is six."], a_at=3)

# ---------------- Lesson 3
section(3, "Length and Distance", "how big, and how far apart",
 ["Lesson 3. Length, and distance.", "Once data is made of vectors, we can ask a very useful question: how far apart are two of them? Things that are close together are similar."], "Lesson 3: Length and distance")
plot("The length of a vector", ["Start with the length of one vector. Here is three, four.",
 "It goes three to the right.",
 "And four up. Together with the arrow, that makes a triangle with a right angle.",
 "So we can use the rule of Pythagoras. Three squared is nine. Four squared is sixteen. The sum is twenty-five, and the square root of twenty-five is five.",
 "The length of this vector is five. Another name for the length is the norm."],
 xr=[0, 5, 1], yr=[0, 5, 1], xl=5.6, yl=5.2, x=-2.6, xlabel="x₁", ylabel="x₂",
 vecs=[dict(b=[3, 4], label="v = [3, 4]", dir="UL", mid=True)], segs=[dict(a=[0, 0], b=[3, 0], col=2), dict(a=[3, 0], b=[3, 4], col=4)], show0=dict(vecs=[0]),
 steps=[None, {"segs": [0], "note": "3 to the right"}, {"segs": [1], "note": "4 up: a right-angled triangle"}, {"note": "√(3² + 4²) = √25 = 5"}, {"note": "Length (norm): 5"}])
add("big", ["Here is the rule for any dimension.",
 "Square every component, add the squares, and take the square root. The double bars around v mean: the length of v.",
 "With two components, it is Pythagoras. With a thousand, it is the same sum, only longer. And you already know how to read it: a sigma, inside a square root."],
 ch="The length formula", head="The length of a vector", text="‖v‖  =  √( v₁² + v₂² + … + vₙ² )", sub="Square, add, take the square root", sc=1.0)
plot("The distance between two vectors", ["Now the distance between two vectors. Think of them as points.",
 "Here is a, at one, one. And here is b, at four, five.",
 "The step from a to b is the difference, b minus a. Four minus one is three. Five minus one is four.",
 "The distance is simply the length of that difference. We just saw that the length of three, four is five.",
 "So the recipe is: subtract, then measure the length. It works in any dimension."],
 xr=[0, 5, 1], yr=[0, 6, 1], xl=5.0, yl=5.4, x=-2.6, xlabel="x₁", ylabel="x₂",
 points=[dict(p=[1, 1], label="a = (1, 1)", dir="DR"), dict(p=[4, 5], label="b = (4, 5)", dir="UL")], vecs=[dict(a=[1, 1], b=[4, 5], label="b - a = [3, 4]", dir="R", mid=True, col=2)],
 steps=[None, {"points": [0, 1]}, {"vecs": [0], "note": "The difference: b - a = [3, 4]"}, {"note": "Distance = ‖b - a‖ = 5"}, {"note": "Subtract, then measure"}])
code("Length and distance in NumPy", ["In Num pie, the length function is called norm, and it lives in the linear algebra module.",
 "The length of three, four is five.",
 "For the distance, subtract first, and take the norm of the difference. Five again.",
 "It works in three dimensions too. The length of one, two, two is three, because one, plus four, plus four, is nine."],
 ["import numpy as np", "v = np.array([3, 4])", "print(np.linalg.norm(v))", "a, b = np.array([1, 1]), np.array([4, 5])", "print(np.linalg.norm(b - a))", "print(np.linalg.norm(np.array([1, 2, 2])))"], ["5.0", "5.0", "3.0"],
 [None, {"hl": [1, 2], "out": 1, "note": "norm: the length"}, {"hl": [3, 4], "out": 2, "note": "Distance: the norm of b - a"}, {"hl": [5], "out": 3, "note": "√(1 + 4 + 4) = 3"}], ch="In NumPy")
add("bullets", ["Distance is one of the most useful tools in A I.",
 "If two customers have vectors that are close together, they probably like the same things. That is a recommendation.",
 "If a new flower is close to flowers of one species, it is probably that species. That was k nearest neighbours, from the Python course.",
 "If the points form groups, with large gaps between them, a program can find those groups by itself. That is called clustering.",
 "And if one point is far from all the others, something unusual happened. That is how banks spot strange payments."],
 ch="Why distance matters", head="Why distance matters: close means similar",
 items=["Close customers: recommend the same things", "Close to a known class: k-nearest neighbours", "Groups with gaps between them: clustering", "Far from everything: something unusual"])
worked(3, "the nearest song", "Songs as vectors [energy, happiness]:\nA = [1, 6],  B = [5, 4],  C = [7, 1].\nYou like a song at [4, 2].\nWhich song is the nearest?", "one distance for each song",
 ["Let's work through an example. A music app describes each song with two numbers: its energy, and its happiness. It has three songs: A, B, and C.",
  "You've just enjoyed a song at four, two. Which of the three is the nearest? We need one distance for each song."])
code("The program", ["Here is the program.",
 "The three songs are the rows of a table, and q is the song you liked.",
 "Songs minus q subtracts q from every row at once. Then norm, with axis one, measures the length of each row.",
 "The distances are five, two point two four, and three point one six.",
 "Arg min gives the position of the smallest one: position one, which is song B."],
 ["import numpy as np", "songs = np.array([[1, 6], [5, 4], [7, 1]])", "q = np.array([4, 2])", "d = np.linalg.norm(songs - q, axis=1)", "print(np.round(d, 2))", "print(d.argmin())"], ["[5.   2.24 3.16]", "1"],
 [None, {"hl": [1, 2]}, {"hl": [3], "note": "Subtract q from every row, then measure"}, {"hl": [4], "out": 1}, {"hl": [5], "out": 2, "note": "Position 1: song B"}], ch="The program")
add("table", ["Let's trace the three distances.",
 "Song A. The difference is minus three, four. Nine plus sixteen is twenty-five, and the square root is five.",
 "Song B. The difference is one, two. One plus four is five, and the square root is two point two four.",
 "Song C. The difference is three, minus one. Nine plus one is ten, and the square root is three point one six.",
 "The smallest distance belongs to song B."],
 ch="Step by step", head="Step by step: three distances", cols=["Song", "Difference", "Squares, added", "Distance"], widths=[2.6, 3.2, 3.6, 2.8],
 rows=[["A = [1, 6]", "[-3, 4]", "9 + 16 = 25", "5"], ["B = [5, 4]", "[1, 2]", "1 + 4 = 5", "2.24"], ["C = [7, 1]", "[3, -1]", "9 + 1 = 10", "3.16"]])
tips(["Result: song B is the nearest, at a distance of 2.24", "Tip: a minus sign disappears when you square", "Tip: to compare distances, you can skip the square root"],
 ["The result: song B is the nearest, at a distance of two point two four.",
  "A tip. A minus sign in the difference disappears when you square it. So it doesn't matter which vector you subtract from which.",
  "Another tip. If you only want to know which is nearest, you can skip the square root. Five is smaller than ten, and it is smaller than twenty-five, with or without the root."])
mistakes(["Forgetting the square root in the final answer", "Adding the differences without squaring them", "Comparing components measured on very different scales"],
 ["Three mistakes to avoid.", "First, forgetting the square root when the distance itself is asked for.",
  "Second, adding the differences without squaring them. Minus three plus four would give one, as if the songs were almost the same.",
  "Third, comparing components on very different scales. If one is a salary in dollars, and another is an age in years, the salary decides everything. That is why features are scaled first."])
practice("What is the length of the vector [6, 8]?",
 "10\n√(36 + 64) = √100 = 10",
 ["Your turn.", "What is the length of the vector six, eight?", "Pause and think.",
  "Ten.", "Six squared is thirty-six. Eight squared is sixty-four. Together that is one hundred, and the square root of one hundred is ten. It is our three, four, five triangle, scaled by two."], a_at=3)

# ---------------- Lesson 4
section(4, "The Dot Product", "the most important operation in AI",
 ["Lesson 4. The dot product.", "If you counted every calculation inside a running A I model, almost all of them would belong to one operation. This one."], "Lesson 4: The dot product")
add("big", ["The dot product takes two vectors of the same dimension, and gives back a single number.",
 "Multiply the first components together. Multiply the second components together. Carry on to the end, and add up all the products.",
 "You've seen this before. In Unit 1 we called it a weighted sum: sigma, w i times x i. The dot product is the same thing, with a shorter name and a dot for a symbol."],
 ch="The dot product", head="The dot product", text="a · b  =  a₁b₁ + a₂b₂ + … + aₙbₙ", sub="Multiply matching components, then add.  Two vectors in, one number out.", sc=1.0)
code("The dot product in NumPy", ["Let's compute one.",
 "a is one, two, three. b is four, five, six.",
 "By hand: one times four, plus two times five, plus three times six. That is four, plus ten, plus eighteen: thirty-two.",
 "Num pie's dot function gives the same answer.",
 "And there is a shortcut that you'll see in all modern code: the at sign. a at b means the dot product of a and b."],
 ["import numpy as np", "a = np.array([1, 2, 3])", "b = np.array([4, 5, 6])", "print(1 * 4 + 2 * 5 + 3 * 6)", "print(np.dot(a, b))", "print(a @ b)"], ["32", "32", "32"],
 [None, {"hl": [1, 2]}, {"hl": [3], "out": 1, "note": "4 + 10 + 18 = 32"}, {"hl": [4], "out": 2, "note": "np.dot(a, b)"}, {"hl": [5], "out": 3, "note": "a @ b: the same thing"}], ch="In NumPy")
plot("What the dot product tells you", ["The dot product is more than arithmetic. It measures how much two vectors point the same way. Take a, the vector two, one.",
 "Compare it with b, one, two. They point in a similar direction. The dot product is two plus two: four. Positive.",
 "Now c, minus one, two. It stands at a right angle to a. The dot product is minus two plus two: zero.",
 "And d, minus two, minus one, points the opposite way. The dot product is minus four, minus one: minus five. Negative.",
 "So the sign tells a story. Positive: the vectors agree. Zero: they have nothing to do with each other. Negative: they disagree."],
 xr=[-3, 3, 1], yr=[-2, 3, 1], xl=7.2, yl=6.0, xlabel="x₁", ylabel="x₂",
 vecs=[dict(b=[2, 1], label="a = [2, 1]", dir="R"), dict(b=[1, 2], label="b:  a · b = 4", dir="R", col=2), dict(b=[-1, 2], label="c:  a · c = 0", dir="L", col=1), dict(b=[-2, -1], label="d:  a · d = -5", dir="D", col=4)], show0=dict(vecs=[0]),
 steps=[None, {"vecs": [1], "note": "Similar direction: positive"}, {"vecs": [2], "note": "Right angle: zero"}, {"vecs": [3], "note": "Opposite direction: negative"}, {"note": "The sign: agree, unrelated, disagree"}])
add("bullets", ["Now look again at the neuron from Unit 1. With one input, it computed w x plus b.",
 "With many inputs, the inputs form a vector, x. And the neuron has one weight for each input, so the weights form a vector too, w.",
 "The neuron computes the dot product of w and x, and adds the bias.",
 "Read it with the picture in mind. The weights describe a pattern that the neuron is looking for. When the input points the same way as the weights, the dot product is large, and the neuron fires.",
 "A layer of a network is many neurons, so it is many dot products at once. That will be a matrix, in Unit 3."],
 ch="A neuron is a dot product", head="A neuron is a dot product",
 items=["Inputs: a vector x.  Weights: a vector w", "z = w · x + b", "Large when the input matches the weights' pattern", "A layer: many dot products at once (Unit 3)"])
worked(4, "a neuron with three inputs", "x = [5, 7, 1]   (study, sleep, missed classes)\nw = [0.6, 0.2, -1.0]   and   b = -3.\nFind  z = w · x + b,  then the sigmoid.", "a dot product, a bias, an activation",
 ["Let's work through an example. A student studied five hours, slept seven hours, and missed one class. That is the input vector.",
  "The neuron's weights are zero point six, zero point two, and minus one. Missing a class counts against you. The bias is minus three. We'll find z, and then the sigmoid from Unit 1."])
code("The program", ["Here is the program.",
 "The input vector, the weight vector, and the bias.",
 "The dot product of w and x is three point four.",
 "Adding the bias gives z: zero point four.",
 "And the sigmoid of zero point four is zero point six. The neuron gives this student a sixty percent chance of passing."],
 ["import numpy as np", "x = np.array([5, 7, 1])", "w = np.array([0.6, 0.2, -1.0])", "b = -3", "print(round(w @ x, 1))", "z = w @ x + b", "print(round(z, 1))", "print(round(1 / (1 + np.exp(-z)), 2))"], ["3.4", "0.4", "0.6"],
 [None, {"hl": [1, 2, 3]}, {"hl": [4], "out": 1, "note": "w · x"}, {"hl": [5, 6], "out": 2, "note": "z = w · x + b"}, {"hl": [7], "out": 3, "note": "sigmoid(z): a probability"}], ch="The program", side=True)
add("table", ["Let's trace the dot product.",
 "The hours studied: zero point six times five is three.",
 "The hours slept: zero point two times seven is one point four.",
 "The classes missed: minus one times one is minus one. This input pulls the total down.",
 "The sum is three point four. Add the bias, minus three, and z is zero point four."],
 ch="Step by step", head="Step by step: w · x + b", cols=["Input", "wᵢ", "xᵢ", "wᵢxᵢ"], widths=[4.4, 2.4, 2.4, 2.8],
 rows=[["Hours studied", "0.6", "5", "3.0"], ["Hours slept", "0.2", "7", "1.4"], ["Classes missed", "-1.0", "1", "-1.0"], ["Sum, then + b", "—", "—", "3.4 - 3 = 0.4"]])
tips(["Result: z = 0.4, and the neuron says 0.6", "Tip: a negative weight means \"this input counts against\"", "Tip: the size of a weight shows how much its input matters"],
 ["The result: z is zero point four, and the neuron's output is zero point six.",
  "A tip. A negative weight means: this input counts against the result.",
  "Another tip. The size of a weight shows how much its input matters. Here, one missed class costs as much as five hours of sleep can earn."])
mistakes(["Expecting a vector as the answer: a dot product is one number", "Using a * b: that multiplies, but does not add", "Taking the dot product of vectors of different dimensions"],
 ["Three mistakes to avoid.", "First, expecting a vector as the answer. A dot product is always a single number.",
  "Second, writing a star b in Num pie. That multiplies the matching components, but does not add them up. You get a vector, not the dot product.",
  "Third, taking the dot product of vectors with different dimensions. Every component needs a partner."])
practice("a = [2, -1, 3]   and   b = [4, 5, 0]\nWhat is  a · b ?",
 "3\n2×4 + (-1)×5 + 3×0 = 8 - 5 + 0",
 ["Your turn.", "a is two, minus one, three. b is four, five, zero. What is the dot product?", "Pause and think.",
  "Three.", "Two times four is eight. Minus one times five is minus five. And three times zero is zero. Eight, minus five, plus zero."], a_at=3)

# ---------------- Lesson 5
section(5, "Cosine Similarity and Embeddings", "comparing directions, comparing meanings",
 ["Lesson 5. Cosine similarity, and embeddings.", "Distance asks how far apart two vectors are. Sometimes a better question is: do they point the same way?"], "Lesson 5: Cosine similarity and embeddings")
add("bullets", ["Here is why direction can matter more than distance.",
 "Imagine counting words in two articles about football. The first mentions goal four times, and election twice.",
 "The second article is twice as long. It mentions goal eight times, and election four times.",
 "As points, these two vectors are far apart. But they point in exactly the same direction, because the articles are about the same thing, in the same proportions.",
 "So to compare topics, tastes, or meanings, we compare directions, and ignore the lengths."],
 ch="Direction, not length", head="Direction can matter more than length",
 items=["Article 1:  [4, 2]   (goal, election)", "Article 2, twice as long:  [8, 4]", "Far apart, but the same direction", "Compare directions; ignore lengths"])
add("big", ["The tool for that is called cosine similarity.",
 "Take the dot product of the two vectors, and divide it by both of their lengths. Dividing by the lengths removes their effect, so only the direction is left.",
 "The name comes from geometry: the result is the cosine of the angle between the two arrows. But you don't need any trigonometry to use it."],
 ch="Cosine similarity", head="Cosine similarity", text="cos(a, b)  =  a · b / ( ‖a‖ ‖b‖ )", sub="The dot product, divided by both lengths", sc=1.0)
plot("Reading the cosine", ["The result always lies between minus one and one. Let's compare three vectors with a, which is four, two.",
 "b is two, one. Half as long, but in the same direction. The cosine is one, the highest possible value.",
 "c is one, three. It leans the same way, but not exactly. The cosine is zero point seven one.",
 "d is minus one, two. It stands at a right angle to a, and the cosine is zero. The two have nothing in common.",
 "And a vector pointing the opposite way would give minus one. So: one means the same direction, zero means unrelated, and minus one means opposite."],
 xr=[-2, 5, 1], yr=[0, 4, 1], xl=7.7, yl=4.4, xlabel="x₁", ylabel="x₂",
 vecs=[dict(b=[4, 2], label="a = [4, 2]", dir="R"), dict(b=[2, 1], label="b:  cos = 1", dir="DR", col=2), dict(b=[1, 3], label="c:  cos = 0.71", dir="R", col=1), dict(b=[-1, 2], label="d:  cos = 0", dir="U", col=4)], show0=dict(vecs=[0]),
 steps=[None, {"vecs": [1], "note": "Same direction: 1"}, {"vecs": [2], "note": "Similar direction: 0.71"}, {"vecs": [3], "note": "Right angle: 0"}, {"note": "1: same.  0: unrelated.  -1: opposite"}])
code("Cosine similarity in NumPy", ["The function takes one line.",
 "The dot product, divided by the product of the two norms.",
 "Here are the four vectors from the picture.",
 "a and b: one. a and c: zero point seven one. a and d: zero. Exactly what the picture showed."],
 ["import numpy as np", "from numpy.linalg import norm", "def cos(a, b):", "    return a @ b / (norm(a) * norm(b))", "a, b = np.array([4, 2]), np.array([2, 1])", "c, d = np.array([1, 3]), np.array([-1, 2])", "for v in [b, c, d]:", "    print(round(cos(a, v), 2))"], ["1.0", "0.71", "0.0"],
 [None, {"hl": [1, 2, 3], "note": "a · b / (‖a‖ ‖b‖)"}, {"hl": [4, 5]}, {"hl": [6, 7], "out": 3, "note": "Same, similar, unrelated"}], ch="In NumPy")
add("bullets", ["Now the most exciting use of vectors in modern A I: embeddings.",
 "A language model turns every word, sentence, or document into a vector, with hundreds or thousands of components. That vector is called an embedding.",
 "The model learns these vectors during training, so that texts with similar meanings get vectors with similar directions.",
 "To search by meaning, turn the question into a vector, and look for the stored vectors with the highest cosine similarity.",
 "This is how a chatbot finds the right page in a company's documents, even when the question uses completely different words."],
 ch="Embeddings", head="Embeddings: meaning as a direction",
 items=["An embedding: a vector for a word or a text", "Similar meanings get similar directions", "Search: find the highest cosine similarity", "How chatbots find the right documents"])
worked(5, "which words are similar?", "Tiny embeddings with 3 components:\ncat = [0.9, 0.1, 0.3],  dog = [0.8, 0.2, 0.4],\npizza = [0.1, 0.9, 0.2].\nIs cat closer in meaning to dog, or to pizza?", "two cosine similarities",
 ["Let's work through an example. Here are tiny, made-up embeddings for three words: cat, dog, and pizza. Real ones have a thousand components. Ours have three.",
  "Is cat closer in meaning to dog, or to pizza? We'll compute two cosine similarities, and compare them."])
code("The program", ["Here is the program.",
 "The three embeddings.",
 "And the cosine function from before.",
 "Cat and dog: zero point nine eight. Almost the same direction.",
 "Cat and pizza: zero point two seven. Much lower. According to these vectors, a cat is far more like a dog than like a pizza, which sounds right."],
 ["# cos(a, b): as before", "cat = np.array([0.9, 0.1, 0.3])", "dog = np.array([0.8, 0.2, 0.4])", "pizza = np.array([0.1, 0.9, 0.2])", "print(round(cos(cat, dog), 2))", "print(round(cos(cat, pizza), 2))"], ["0.98", "0.27"],
 [None, {"hl": [1, 2, 3]}, {"hl": [0], "note": "cos(a, b) = a · b / (‖a‖ ‖b‖)"}, {"hl": [4], "out": 1, "note": "cat and dog: very similar"}, {"hl": [5], "out": 2, "note": "cat and pizza: not similar"}], ch="The program",
 pre=["import numpy as np", "from numpy.linalg import norm", "def cos(a, b):", "    return a @ b / (norm(a) * norm(b))"])
add("table", ["Let's trace cat and dog.",
 "The dot product: zero point seven two, plus zero point zero two, plus zero point one two. That is zero point eight six.",
 "The length of cat is the square root of zero point nine one: about zero point nine five.",
 "The length of dog is the square root of zero point eight four: about zero point nine two.",
 "And zero point eight six, divided by both lengths, is zero point nine eight."],
 ch="Step by step", head="Step by step: cos(cat, dog)", cols=["Step", "Calculation", "Result"], widths=[3.6, 6.0, 2.4],
 rows=[["Dot product", "0.72 + 0.02 + 0.12", "0.86"], ["Length of cat", "√(0.81 + 0.01 + 0.09)", "0.95"], ["Length of dog", "√(0.64 + 0.04 + 0.16)", "0.92"], ["Cosine", "0.86 / (0.95 × 0.92)", "0.98"]])
tips(["Result: cat and dog 0.98; cat and pizza 0.27", "Tip: cosine similarity ignores the length of the vectors", "Tip: for text, cosine similarity is the usual choice"],
 ["The result: cat and dog score zero point nine eight, and cat and pizza only zero point two seven.",
  "A tip. Cosine similarity ignores the length of the vectors. Only the direction counts.",
  "Another tip. For comparing texts, cosine similarity is the usual choice. For measurements, such as the size of a flower, plain distance often works better."])
mistakes(["Forgetting to divide by the lengths", "Reading 0 as \"opposite\": zero means unrelated", "Using a vector of zeros: its length is 0, and you can't divide"],
 ["Three mistakes to avoid.", "First, forgetting to divide by the lengths. Then a long vector looks similar to everything.",
  "Second, reading zero as opposite. Zero means unrelated. Opposite is minus one.",
  "Third, using a vector made only of zeros. Its length is zero, and you cannot divide by zero."])
practice("What is the cosine similarity of\n[1, 0]  and  [0, 5] ?",
 "0\nThe dot product is 1×0 + 0×5 = 0.\nThe arrows stand at a right angle.",
 ["Your turn.", "What is the cosine similarity of the vectors one, zero, and zero, five?", "Pause and think.",
  "Zero.", "The dot product is one times zero, plus zero times five, which is zero. And zero divided by anything is zero. One arrow points right, the other points straight up."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 2 together with one complete program.", "It is a tiny movie recommender. It uses vectors, the dot product, lengths, and cosine similarity, and it works the same way as the real ones."],
 ch="Putting Unit 2 together: a movie recommender", tag="Putting Unit 2 together", color="#ffd166", title="A Tiny Movie Recommender", sub="which movie matches your taste?")
add("flow", ["Here is the problem. A streaming service describes each movie with three numbers, from zero to ten: how much action it has, how much comedy, and how much romance.",
 "A viewer's taste is a vector of the same kind. Ours likes action a lot, comedy quite a bit, and romance hardly at all: six, four, one. Which of four movies should we recommend?",
 "The plan has four steps. Store the movies, and the taste, as vectors.",
 "Write the cosine similarity function.",
 "Give every movie a score.",
 "And recommend the movie with the highest score."],
 ch="The problem", head="The problem: which movie fits?", steps=["1. Vectors:\nmovies, taste", "2. The cos\nfunction", "3. A score for\neach movie", "4. Pick the\nhighest"], note="Each movie: [action, comedy, romance]", at=[2, 3, 4, 5, 5])
code("Step 1: the vectors", ["Step one. The vectors.",
 "The names of the four movies go in a list.",
 "Their vectors are the rows of a table called M. The first movie is nearly all action. The second is a comedy. The third is a romance. The fourth is action, with some jokes.",
 "And the viewer's taste: six, four, one."],
 ['names = ["Space Battle", "Laugh Factory",', '         "Paris in Spring", "Spy Chase"]', "M = np.array([[9, 1, 0], [1, 9, 2],", "              [0, 3, 9], [8, 3, 1]])", "taste = np.array([6, 4, 1])"], [],
 [None, {"hl": [0, 1]}, {"hl": [2, 3], "note": "One row per movie: [action, comedy, romance]"}, {"hl": [4], "note": "The viewer, as a vector"}], ch="Step 1: the vectors", run=False)
code("Step 2: the cos function", ["Step two. The cosine similarity.",
 "The dot product, divided by both lengths. The same function as in Lesson 5."],
 ["from numpy.linalg import norm", "def cos(a, b):", "    return a @ b / (norm(a) * norm(b))"], [],
 [None, {"hl": [1, 2], "note": "cos(a, b) = a · b / (‖a‖ ‖b‖)"}], ch="Step 2: the cos function", run=False)
code("Step 3: a score for each movie", ["Step three. The scores.",
 "For each row m of the table, we compute the cosine similarity between the taste and that movie. The results go into an array, one score for each movie."],
 ["scores = np.array([cos(taste, m) for m in M])", "print(np.round(scores, 2))"], [],
 [None, {"hl": [0, 1], "note": "One cosine similarity per movie"}], ch="Step 3: the scores", run=False)
code("Step 4: pick the highest", ["Step four. The recommendation.",
 "Arg max gives the position of the highest score, and we use that position to look up the name."],
 ["print(names[scores.argmax()])"], [],
 [None, {"hl": [0], "note": "argmax: the position of the best score"}], ch="Step 4: the best", run=False)
code("The complete program, running", ["Here is the complete program, and a real run.",
 "The four scores. Space Battle: zero point eight eight. Laugh Factory: zero point six five. Paris in Spring: zero point three. And Spy Chase: zero point nine seven.",
 "So the recommendation is Spy Chase.",
 "Look at why. Space Battle has even more action, but almost no comedy. Spy Chase has the same mix as the viewer's taste: mostly action, some comedy, a little romance. Cosine similarity rewards the right proportions, not the largest numbers.",
 "Real recommenders do exactly this, with vectors of hundreds of components that were learned from what millions of people watched."],
 ["import numpy as np", "from numpy.linalg import norm", 'names = ["Space Battle", "Laugh Factory",', '         "Paris in Spring", "Spy Chase"]', "M = np.array([[9, 1, 0], [1, 9, 2],", "              [0, 3, 9], [8, 3, 1]])", "taste = np.array([6, 4, 1])", "def cos(a, b):", "    return a @ b / (norm(a) * norm(b))", "scores = np.array([cos(taste, m) for m in M])", "print(np.round(scores, 2))", "print(names[scores.argmax()])"],
 ["[0.88 0.65 0.3  0.97]", "Spy Chase"],
 [None, {"hl": [10], "out": 1}, {"hl": [11], "out": 2}, {"hl": [4, 5, 6]}, {"hl": []}], ch="The complete program", stack=True, maxh=5.5, y=-0.6)
add("bullets", ["Vectors are everywhere in the A I systems you use.",
 "A recommender compares your taste vector with the vectors of movies, songs, or products.",
 "A search engine that understands meaning compares the embedding of your question with the embeddings of millions of pages. Special databases, called vector databases, are built just for that.",
 "Inside a language model, a step called attention uses dot products to decide which earlier words matter for the next one.",
 "And every single neuron, in every network, computes a dot product. When people say that A I runs on linear algebra, this is what they mean."],
 ch="Vectors in modern AI", head="Vectors in modern AI",
 items=["Recommenders: taste vectors and item vectors", "Search by meaning: embeddings, vector databases", "Attention: dot products between words", "Every neuron: a dot product"])
add("table", ["Here are the key terms from this unit.",
 "A vector is an ordered list of numbers, and its dimension is how many.",
 "A scalar is a single number, used to scale a vector.",
 "The norm is the length of a vector.",
 "The dot product multiplies matching components, and adds them up.",
 "Cosine similarity compares directions, from minus one to one.",
 "And an embedding is a vector that stands for a meaning."],
 ch="Key terms from Unit 2", head="Key terms from Unit 2", cols=["Term", "Meaning"], widths=[3.6, 8.6],
 rows=[["Vector, dimension", "An ordered list of numbers; how many"], ["Scalar", "A single number that scales a vector"], ["Norm, ‖v‖", "The length of a vector"], ["Dot product, a · b", "Multiply matching components, then add"], ["Cosine similarity", "Compares directions: from -1 to 1"], ["Embedding", "A vector that stands for a meaning"]])
add("bullets", ["Here is Unit 2 in four lines.",
 "Data is made of vectors: lists of numbers, with a fixed order.",
 "Add and scale work component by component.",
 "Length is square, add, root. Distance is the length of the difference.",
 "And the dot product powers every neuron, and, divided by the lengths, compares meanings."],
 ch="Unit 2 in four lines", head="Unit 2 in four lines",
 items=["Data is vectors: ordered lists of numbers", "Add and scale: component by component", "Length: √ of the squares.  Distance: ‖b - a‖", "a · b: every neuron;  cosine: compares meanings"])
practice("A new movie, \"Robot Comedy\", is [5, 5, 0].\nThe taste vector is [6, 4, 1].\nWhat is their dot product?",
 "50\n6×5 + 4×5 + 1×0 = 30 + 20 + 0",
 ["One last question for you.", "A new movie, Robot Comedy, has the vector five, five, zero. The taste vector is six, four, one. What is their dot product?",
  "Pause and think.", "Fifty.", "Six times five is thirty. Four times five is twenty. And one times zero is zero. To turn that into a cosine similarity, you would divide by the two lengths, and you'd get zero point nine seven: another very good match."], a_at=3)
add("outro", ["That's Unit 2 of Math for A I. You can now add, scale, measure, and compare vectors.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, in Unit 3, we stack vectors into tables called matrices, and compute a whole layer of a neural network in one step."], next="Next: Unit 3, Matrices")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "plot": assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
