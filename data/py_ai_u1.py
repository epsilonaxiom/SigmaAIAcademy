from py_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="py_ai_u1", course=COURSE, unit_no=1, unit="Getting Started with Python", units=UNITS,
 title="Python for AI, Unit 1: Variables, Data Types, Math, Strings and Input for Beginners",
 summary="Start programming in Python, the language of artificial intelligence. Learn why Python is used for AI and how to run your first program, how variables and data types work, how to do arithmetic, how to build and format text with f-strings, and how to read input and convert between types. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program that scores an AI model. Every program shown has been run, and its real output is on screen. No experience needed.",
 prev="This is the first unit of the course", next="Python Programming for AI, Unit 2: Decisions and Loops",
 tags="python for AI, python for beginners, learn python, python tutorial, python variables, python data types, python f-strings, python input, python programming for machine learning, Sigma AI Academy",
 hashtags="#Python #AI #LearnPython",
 thumb=("PYTHON FOR AI  ·  UNIT 1", "GETTING", "STARTED", "variables, types, math, strings"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Python Programming for AI, Unit 1: Getting Started with Python.",
 "Almost all modern A I is built with Python. In this course, you'll learn it from zero, with every example pointed towards A I.",
 "First, you'll see why Python is used for A I, and you'll run your first program.",
 "Then you'll learn how variables store data, and what data types are.",
 "You'll do arithmetic, the foundation of every A I calculation.",
 "You'll build and format text with strings.",
 "And you'll read input from a user, and convert between types.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 1: Getting Started with Python",
 topics=["1  Your first program", "2  Variables and data types", "3  Arithmetic", "4  Strings and f-strings", "5  Input and type conversion"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Your First Program", "why Python, and how to run it",
 ["Lesson 1. Your first program.", "A program is a list of instructions for a computer, written in a programming language. Ours is Python."], "Lesson 1: Your first program")
add("bullets", ["Why Python for A I? There are three reasons.",
 "It is readable. Python code looks close to plain English, so you can focus on the idea, not on punctuation.",
 "It has the libraries. Tools such as num pie, pandas, scikit-learn and pie torch contain ready-made A I building blocks. You'll meet the first three later in this course.",
 "And it is what everyone uses. Researchers, companies and courses all share code in Python.",
 "So learning Python opens the door to all of it."],
 ch="Why Python for AI", head="Why Python for AI?",
 items=["Readable: close to plain English", "Libraries: NumPy, pandas, scikit-learn, PyTorch", "Shared: the common language of AI", "Free, and runs on any computer"])
add("table", ["Where do you write and run Python? You have three easy choices.",
 "Google Colab. It runs in your web browser, it is free, and there is nothing to install. It is the quickest way to start, and it is what many A I researchers use.",
 "Python installed on your own computer, from python dot org, with an editor such as V S Code.",
 "Or the interactive prompt, where you type one line, and see the result at once.",
 "Every example in this course works in all three."],
 ch="Where to run Python", head="Where to write and run Python", cols=["Option", "Good for"], widths=[4.4, 8.0], last_hl=False,
 rows=[["Google Colab (in a browser)", "Starting quickly: free, nothing to install"], ["Python + an editor (VS Code)", "Larger projects on your own computer"], ["The interactive prompt", "Trying one line at a time"]])
code("Your first program", ["Here is a complete Python program. It has one line.",
 "The word print is a function: a named action that Python already knows how to do.",
 "Inside the brackets, we give it the thing to print. Text goes inside quotation marks.",
 "When we run the program, the text appears as output, without the quotation marks."],
 ['print("Hello, AI!")'], ["Hello, AI!"],
 [None, {"hl": [0], "note": "print is a function: a named action"}, {"note": "Text goes inside quotation marks"}, {"out": 1, "note": "The output has no quotation marks"}], ch="print()", csc=0.62)
code("Several lines, and comments", ["A program usually has many lines. Python runs them in order, from top to bottom.",
 "A line that starts with a hash sign is a comment. Python ignores it. Comments are notes for people.",
 "This print shows text.",
 "This print shows a number. Numbers do not need quotation marks.",
 "And this one prints two things, separated by a comma. Python puts a space between them."],
 ["# my first AI report", 'print("Model: cat detector")', "print(2025)", 'print("Photos checked:", 200)'], ["Model: cat detector", "2025", "Photos checked: 200"],
 [None, {"hl": [0], "note": "A comment: ignored by Python"}, {"hl": [1], "out": 1}, {"hl": [2], "out": 2, "note": "Numbers need no quotation marks"}, {"hl": [3], "out": 3, "note": "A comma prints both, with a space between"}], ch="Comments and several prints")
code("When something goes wrong", ["Everyone makes mistakes when typing code. Python tells you about them with an error message.",
 "Here the closing quotation mark is missing.",
 "Python stops, and reports a syntax error: the code breaks the grammar rules of the language.",
 "Read the message. It names the line, and usually points to the place. Then fix that line, and run again. Errors are normal. Reading them calmly is a skill you'll build."],
 ['print("Hello, AI!)'], ["SyntaxError: unterminated string literal"],
 [None, {"hl": [0], "note": "The closing quotation mark is missing"}, {"out": 1}, {"note": "Read the message, fix the line, run again"}], ch="Error messages", run=False, csc=0.62)
worked(1, "predict the output", "What does this program print?", "We will read it line by line, exactly as Python does.",
 ["Let's work through an example. What does this program print?", "We'll read it line by line, exactly as Python does."])
code("Step by step: read it like Python", ["Here is the program. It has five lines.",
 "Line one is a comment. Python skips it.",
 "Line two prints the text, Training started.",
 "Line three prints two things: the text, Epoch, and the number one.",
 "Line four starts with a hash sign, so it is a comment too. It is not run, even though it looks like code.",
 "Line five prints, Done. So the output has three lines."],
 ["# training log", 'print("Training started")', 'print("Epoch", 1)', '# print("Epoch", 2)', 'print("Done")'], ["Training started", "Epoch 1", "Done"],
 [None, {"hl": [0], "note": "Comment: skipped"}, {"hl": [1], "out": 1}, {"hl": [2], "out": 2}, {"hl": [3], "note": "Still a comment: not run"}, {"hl": [4], "out": 3, "note": "Three lines of output"}], ch="Step by step")
tips(["Result: three lines. 'Epoch 2' is never printed", "Tip: Python runs top to bottom, one line at a time", "Tip: put # in front of a line to switch it off while testing"],
 ["The result: three lines of output. Epoch two is never printed.",
  "A tip. Python runs from top to bottom, one line at a time.",
  "Another tip. Putting a hash sign in front of a line switches it off. Programmers do this all the time while testing. It is called commenting out."])
mistakes(["Forgetting a quotation mark or a bracket", "Writing Print with a capital P: Python is case-sensitive", "Expecting a comment to run"],
 ["Three mistakes to avoid.", "First, forgetting a closing quotation mark or bracket.",
  "Second, writing print with a capital P. Python is case-sensitive, so capital and small letters are different.",
  "Third, expecting a comment to run."])
practice('What does this print?\nprint("Accuracy:", 95)',
 "Accuracy: 95",
 ["Your turn.", "What does this line print?", "Pause and think.",
  "It prints the text, Accuracy, a space, and then ninety-five.", "The comma separates the two items, and print adds the space."], a_at=3)

# ---------------- Lesson 2
section(2, "Variables and Data Types", "giving names to data",
 ["Lesson 2. Variables and data types.", "A variable is a name that refers to a value. It lets a program remember things."], "Lesson 2: Variables and data types")
code("Creating variables", ["We create a variable with an equals sign. This is called assignment.",
 "This line creates a variable named epochs, and stores the number ten in it. Read it as: epochs gets ten.",
 "This line stores a number with a decimal point.",
 "And this one stores some text.",
 "Now we can use the names instead of the values. Print shows what each variable holds."],
 ["epochs = 10", "learning_rate = 0.01", 'model_name = "cat detector"', "print(model_name, epochs, learning_rate)"], ["cat detector 10 0.01"],
 [{"note": "name = value"}, {"hl": [0], "note": "Read it as: 'epochs gets 10'"}, {"hl": [1]}, {"hl": [2]}, {"hl": [3], "out": 1, "note": "The names stand for their values"}], ch="Creating variables")
add("table", ["Every value in Python has a type. Four types cover most of what you need at first.",
 "An integer, written int, is a whole number. Ten epochs. Two hundred photos.",
 "A float is a number with a decimal point. A learning rate of zero point zero one. An accuracy of zero point nine five.",
 "A string, written s t r, is text, inside quotation marks.",
 "And a boolean, written bool, is one of two values: True or False. Note the capital letters."],
 ch="Four basic types", head="Four basic data types", cols=["Type", "What it holds", "Examples"], widths=[2.4, 5.0, 5.0], last_hl=False,
 rows=[["int", "Whole numbers", "10    200    -3"], ["float", "Numbers with a decimal point", "0.01    0.95    3.0"], ["str", "Text, in quotation marks", '"cat"    "Hello"'], ["bool", "True or False", "True    False"]])
code("Asking for the type", ["You can ask Python for the type of any value, with the type function.",
 "The type of ten is int.",
 "The type of zero point nine five is float.",
 "The type of the text, cat, is s t r.",
 "And the type of True is bool. Why does the type matter? Because it decides what you can do with a value. You can divide two numbers, but not two words."],
 ["print(type(10))", "print(type(0.95))", 'print(type("cat"))', "print(type(True))"], ["<class 'int'>", "<class 'float'>", "<class 'str'>", "<class 'bool'>"],
 [None, {"hl": [0], "out": 1}, {"hl": [1], "out": 2}, {"hl": [2], "out": 3}, {"hl": [3], "out": 4, "note": "The type decides what you can do with a value"}], ch="type()")
code("Variables can change", ["A variable can be given a new value. That is why it is called a variable.",
 "Here, correct starts at zero.",
 "This line replaces the zero with forty-five. The old value is gone.",
 "This line is important. Python works out the right-hand side first: forty-five plus one. Then it stores the result, forty-six, back in the same variable.",
 "So the program prints forty-six. The equals sign does not mean, is equal to. It means, store this value under this name."],
 ["correct = 0", "correct = 45", "correct = correct + 1", "print(correct)"], ["46"],
 [None, {"hl": [0]}, {"hl": [1], "note": "The old value is replaced"}, {"hl": [2], "note": "Right-hand side first: 45 + 1, then store"}, {"hl": [3], "out": 1, "note": "= means 'store', not 'is equal to'"}], ch="Updating a variable")
add("compare", ["Good names make a program easy to read. Python has a few rules, and a few customs.",
 "The rules. A name can contain letters, digits and underscores.",
 "It cannot start with a digit, and it cannot contain spaces.",
 "And capital letters matter: score and Score are two different names.",
 "The customs. Use small letters, with underscores between words. This is called snake case.",
 "Choose names that say what the value means: learning underscore rate, not l r.",
 "A reader should understand a line without hunting for what x stands for."],
 ch="Naming variables", head="Naming variables",
 left=dict(title="Rules", items=["Letters, digits and underscores only", "No spaces; cannot start with a digit", "Case-sensitive: score is not Score"]),
 right=dict(title="Customs", items=["snake_case: small letters, underscores", "Meaningful: learning_rate, not lr", "The name should explain the value"]))
worked(2, "trace the variables", "What are the values of a and b at the end?", "We will track each variable in a trace table,\nupdating it after every line.",
 ["Let's work through an example. What are the values of a and b at the end of this program?", "We'll track each variable in a trace table, updating it after every line."])
code("The program", ["Here is the program. Read it once before we trace it.",
 "It has four assignments, and one print."],
 ["a = 5", "b = a", "a = a + 10", "b = b * 2", "print(a, b)"], [], [None, None], ch="The program to trace", csc=0.6, run=False)
add("table", ["Now the trace table. One row for each line.",
 "Line one. a gets five. b does not exist yet.",
 "Line two. b gets the current value of a, which is five. b now holds its own copy of that five.",
 "Line three. a gets five plus ten, which is fifteen. b does not change. It is still five.",
 "Line four. b gets five times two, which is ten.",
 "So the program prints fifteen and ten."],
 ch="Step by step", head="Step by step: the trace table", cols=["Line", "a", "b"], widths=[5.0, 2.6, 2.6],
 rows=[["a = 5", "5", "-"], ["b = a", "5", "5"], ["a = a + 10", "15", "5"], ["b = b * 2", "15", "10"], ["print(a, b)", "15", "10"]])
tips(["Result: a is 15, b is 10", "Tip: b = a copies the value at that moment; later changes to a do not reach b", "Tip: a trace table is the best tool for finding mistakes"],
 ["The result: a is fifteen, and b is ten.",
  "A tip. The line, b equals a, takes the value of a at that moment. Changing a later does not change b.",
  "Another tip. When a program surprises you, draw a trace table. It is the best tool there is for finding mistakes."])
mistakes(["Reading = as 'is equal to'", "Using a variable before giving it a value", "Putting quotation marks around a variable name"],
 ["Three mistakes to avoid.", "First, reading the equals sign as, is equal to.",
  "Second, using a variable before giving it a value. Python reports a name error.",
  "Third, putting quotation marks around a variable name. Then Python sees text, not a variable."])
practice("x = 3\ny = x + 4\nx = 10\nWhat are x and y at the end?",
 "x is 10.   y is 7  (it used the old value of x, which was 3).",
 ["Your turn.", "x gets three. y gets x plus four. Then x gets ten. What are x and y at the end?", "Pause and trace it.",
  "x is ten.", "y is seven. It was calculated when x was still three, and it does not change afterwards."], a_at=3)

# ---------------- Lesson 3
section(3, "Arithmetic", "the foundation of every AI calculation",
 ["Lesson 3. Arithmetic.", "Underneath, A I is arithmetic: millions of additions and multiplications. Python makes arithmetic simple."], "Lesson 3: Arithmetic")
add("table", ["Python has seven arithmetic operators.",
 "Plus, minus, and a star for multiplication.",
 "A single slash for division. The result of a division is always a float.",
 "A double slash for floor division. It divides, and drops the fraction.",
 "A percent sign for the remainder. Seventeen divided by five is three, remainder two.",
 "And a double star for powers. Two to the power ten is one thousand and twenty-four."],
 ch="Seven operators", head="Seven arithmetic operators", cols=["Operator", "Meaning", "Example", "Result"], widths=[2.4, 4.2, 3.0, 2.6], last_hl=False,
 rows=[["+   -   *", "Add, subtract, multiply", "3 * 4", "12"], ["/", "Divide (always a float)", "17 / 5", "3.4"], ["//", "Floor division", "17 // 5", "3"], ["%", "Remainder", "17 % 5", "2"], ["**", "Power", "2 ** 10", "1024"]])
code("Operators in action", ["Let's run them.",
 "Seventeen divided by five gives three point four.",
 "Even ten divided by two gives five point zero: a float, not an integer.",
 "Floor division gives three, and the remainder is two. Together they say: seventeen is three fives, with two left over.",
 "And two to the power ten is one thousand and twenty-four."],
 ["print(17 / 5)", "print(10 / 2)", "print(17 // 5, 17 % 5)", "print(2 ** 10)"], ["3.4", "5.0", "3 2", "1024"],
 [None, {"hl": [0], "out": 1}, {"hl": [1], "out": 2, "note": "/ always gives a float"}, {"hl": [2], "out": 3, "note": "17 = 3 fives, remainder 2"}, {"hl": [3], "out": 4}], ch="Operators in action")
code("Order of operations", ["Python follows the same order of operations as mathematics.",
 "Powers first, then multiplication and division, then addition and subtraction. So two plus three times four is two plus twelve: fourteen.",
 "Brackets change the order. Now the addition happens first: five times four is twenty.",
 "This matters all the time. To average two scores, you need brackets. Without them, only the second score would be divided.",
 "When in doubt, add brackets. They cost nothing, and they make your meaning clear."],
 ["print(2 + 3 * 4)", "print((2 + 3) * 4)", "print((80 + 90) / 2)", "print(80 + 90 / 2)"], ["14", "20", "85.0", "125.0"],
 [None, {"hl": [0], "out": 1, "note": "Multiplication before addition"}, {"hl": [1], "out": 2, "note": "Brackets first"}, {"hl": [2, 3], "out": 4, "note": "An average needs brackets"}, {"note": "When in doubt, add brackets"}], ch="Order of operations")
code("Shortcuts, and rounding", ["Two more tools.",
 "Adding to a variable is so common that Python has a shortcut. Plus equals means: add this to the variable. Total becomes one hundred and fifty.",
 "The same shortcut works with the other operators. Times equals doubles it, to three hundred.",
 "Next, a surprise. Zero point one plus zero point two does not print exactly zero point three. Computers store floats in binary, and some decimals cannot be stored exactly.",
 "The tiny error is normal. To show a tidy number, use the round function. Here we round to two decimal places."],
 ["total = 100", "total += 50", "total *= 2", "print(total)", "print(0.1 + 0.2)", "print(round(0.1 + 0.2, 2))"], ["300", "0.30000000000000004", "0.3"],
 [None, {"hl": [1], "note": "total += 50 means total = total + 50"}, {"hl": [2, 3], "out": 1}, {"hl": [4], "out": 2, "note": "Floats are stored in binary: tiny errors are normal"}, {"hl": [5], "out": 3, "note": "round(value, decimal places)"}], ch="+= and round()")
worked(3, "the accuracy of a model", "A model checks 200 photos and gets 174 right.", "Calculate its accuracy as a percentage,\nand the number it got wrong.",
 ["Let's work through an example. A model checks two hundred photos, and gets one hundred and seventy-four right.", "Let's calculate its accuracy as a percentage, and the number it got wrong."])
code("The program", ["Here is the program.",
 "First we store the two numbers we were given, in well-named variables.",
 "The number wrong is the total minus the number correct.",
 "Accuracy is correct divided by total, times one hundred.",
 "Then we print both results."],
 ["total = 200", "correct = 174", "wrong = total - correct", "accuracy = correct / total * 100", 'print("Wrong:", wrong)', 'print("Accuracy:", accuracy, "%")'], ["Wrong: 26", "Accuracy: 87.0 %"],
 [None, {"hl": [0, 1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [4, 5], "out": 2}], ch="The program")
add("table", ["Let's trace it.",
 "After the first two lines, total is two hundred, and correct is one hundred and seventy-four.",
 "Wrong is two hundred minus one hundred and seventy-four: twenty-six. An int.",
 "For accuracy, Python works from left to right. One hundred and seventy-four divided by two hundred is zero point eight seven. Times one hundred is eighty-seven point zero. A float, because division was involved.",
 "So the model is eighty-seven percent accurate."],
 ch="Step by step", head="Step by step: the trace table", cols=["Line", "Calculation", "Value"], widths=[5.4, 4.2, 2.6],
 rows=[["total = 200,  correct = 174", "", "200,  174"], ["wrong = total - correct", "200 - 174", "26"], ["accuracy = correct / total * 100", "0.87 * 100", "87.0"], ["Result", "", "87% accurate"]])
tips(["Result: 26 wrong, 87.0% accurate", "Tip: * and / have equal priority and run left to right", "Tip: store inputs in variables, so the program works for any numbers"],
 ["The result: twenty-six wrong, and eighty-seven percent accurate.",
  "A tip. Multiplication and division have equal priority, and run from left to right.",
  "Another tip. Because the inputs are stored in variables, you can change two numbers at the top, and the whole program still works."])
mistakes(["Using ^ for powers: in Python it is **", "Forgetting brackets in an average", "Expecting / to give a whole number"],
 ["Three mistakes to avoid.", "First, using the caret symbol for powers. In Python, a power is two stars.",
  "Second, forgetting the brackets in an average.",
  "Third, expecting a single slash to give a whole number. It always gives a float."])
practice("A dataset has 1,000 images. Each batch holds 32 images.\nWhich expressions give the number of full batches, and the images left over?",
 "1000 // 32  gives 31 full batches.     1000 % 32  gives 8 left over.",
 ["Your turn.", "A dataset has one thousand images. Each batch holds thirty-two images. Which expressions give the number of full batches, and the number of images left over?", "Pause and think.",
  "One thousand, floor divided by thirty-two, gives thirty-one full batches.", "And one thousand, remainder thirty-two, gives eight images left over."], a_at=3)

# ---------------- Lesson 4
section(4, "Strings and f-Strings", "working with text",
 ["Lesson 4. Strings and f strings.", "A string is a piece of text. Language models work on strings all day, so they matter a great deal in A I."], "Lesson 4: Strings and f-strings")
code("Creating and joining strings", ["A string goes inside quotation marks. Single or double marks both work, as long as they match.",
 "The plus sign joins two strings end to end. Notice that we have to add the space ourselves.",
 "The star repeats a string. Ha, times three.",
 "And the len function gives the length: the number of characters, counting spaces. Machine learning has sixteen."],
 ['first = "machine"', "second = 'learning'", 'topic = first + " " + second', "print(topic)", 'print("ha" * 3)', "print(len(topic))"], ["machine learning", "hahaha", "16"],
 [{"hl": [0, 1], "note": "Single or double quotation marks"}, {"hl": [2, 3], "out": 1, "note": "+ joins strings; add the space yourself"}, {"hl": [4], "out": 2}, {"hl": [5], "out": 3, "note": "len counts every character, including the space"}], ch="Creating and joining strings")
code("Positions inside a string", ["Each character in a string has a position, called an index. And here is the famous catch: Python counts from zero.",
 "So index zero is the first character, P.",
 "Index one is the second character, y.",
 "A negative index counts from the end. Minus one is the last character, n.",
 "And a slice takes a range of characters. Zero colon two means: from index zero, up to but not including index two. That gives P y."],
 ['word = "Python"', "print(word[0])", "print(word[1])", "print(word[-1])", "print(word[0:2])"], ["P", "y", "n", "Py"],
 [{"hl": [0], "note": "P=0  y=1  t=2  h=3  o=4  n=5"}, {"hl": [1], "out": 1}, {"hl": [2], "out": 2}, {"hl": [3], "out": 3, "note": "-1 is the last character"}, {"hl": [4], "out": 4, "note": "[0:2] stops before index 2"}], ch="Indexing and slicing", csc=0.56)
code("String methods", ["Strings come with built-in tools, called methods. You call a method with a dot after the string.",
 "Lower makes every letter small. Upper makes every letter a capital.",
 "Strip removes spaces from both ends.",
 "Replace swaps one piece of text for another.",
 "These are exactly the steps used to clean text before giving it to a language model. One thing to remember: a method returns a new string. The original is not changed."],
 ['review = "  Great MOVIE  "', "print(review.lower())", "print(review.strip())", "clean = review.strip().lower()", "print(clean)", 'print(clean.replace("great", "bad"))'], ["  great movie  ", "Great MOVIE", "great movie", "bad movie"],
 [{"hl": [0], "note": "Methods are called with a dot"}, {"hl": [1], "out": 1}, {"hl": [2], "out": 2, "note": "strip removes spaces at both ends"}, {"hl": [3, 4, 5], "out": 4}, {"note": "A method returns a new string; the original is unchanged"}], ch="String methods")
code("f-strings: values inside text", ["The best way to mix text and values is an f string.",
 "Put the letter f before the opening quotation mark. Then put any variable inside curly brackets. Python replaces it with its value.",
 "You can also put a calculation inside the brackets.",
 "And you can control the format. A colon, a point, two and the letter f mean: show two decimal places.",
 "A point, one and a percent sign mean: show as a percentage, with one decimal place. Python multiplies by one hundred for you."],
 ['name = "cat detector"', "acc = 0.87356", 'print(f"Model: {name}")', 'print(f"Errors: {200 - 174}")', 'print(f"Accuracy: {acc:.2f}")', 'print(f"Accuracy: {acc:.1%}")'], ["Model: cat detector", "Errors: 26", "Accuracy: 0.87", "Accuracy: 87.4%"],
 [None, {"hl": [2], "out": 1, "note": "f before the quote; variables in { }"}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3, "note": ":.2f = two decimal places"}, {"hl": [5], "out": 4, "note": ":.1% = a percentage with one decimal place"}], ch="f-strings")
worked(4, "clean a review", 'A user typed:   "   I LOVED this Film!  "', "Prepare it for a sentiment model: remove the outer spaces,\nmake it lower case, and report its length before and after.",
 ["Let's work through an example. A user typed a review with extra spaces and mixed capitals.", "Let's prepare it for a sentiment model. We'll remove the outer spaces, make it lower case, and report its length before and after."])
code("The program", ["Here is the program.",
 "We store the raw text.",
 "We clean it in one line: strip first, then lower.",
 "And we print the cleaned text, and both lengths, with f strings."],
 ['raw = "   I LOVED this Film!  "', "clean = raw.strip().lower()", 'print(f"Clean: {clean}")', 'print(f"Length: {len(raw)} -> {len(clean)}")'], ["Clean: i loved this film!", "Length: 23 -> 18"],
 [None, {"hl": [0]}, {"hl": [1]}, {"hl": [2, 3], "out": 2}], ch="The program")
add("table", ["Let's trace it.",
 "The raw text has three spaces at the start, and two at the end. Its length is twenty-three.",
 "Strip removes those five spaces. The spaces between the words stay.",
 "Lower turns every capital into a small letter. The exclamation mark is not a letter, so it is unchanged.",
 "The cleaned text has eighteen characters. Twenty-three minus five."],
 ch="Step by step", head="Step by step: the trace table", cols=["Step", "Value", "Length"], widths=[3.4, 6.4, 2.2],
 rows=[["raw", '"   I LOVED this Film!  "', "23"], ["raw.strip()", '"I LOVED this Film!"', "18"], [".lower()", '"i loved this film!"', "18"], ["Change", "5 outer spaces removed", "23 -> 18"]])
tips(["Result: 'i loved this film!', length 23 -> 18", "Tip: methods can be chained, and run left to right", "Tip: strip only removes spaces at the ends, never in the middle"],
 ["The result: the cleaned review, and a length that drops from twenty-three to eighteen.",
  "A tip. Methods can be chained, one after another. They run from left to right.",
  "Another tip. Strip only removes spaces at the ends, never in the middle."])
mistakes(["Counting positions from 1: the first index is 0", "Forgetting the f in front of an f-string", "Expecting a method to change the original string"],
 ["Three mistakes to avoid.", "First, counting positions from one. The first index is zero.",
  "Second, forgetting the letter f. Without it, the curly brackets are printed as they are.",
  "Third, expecting a method to change the original string. You must store the result."])
practice('word = "neural"\nWhat are  word[0],  word[-1]  and  len(word) ?',
 'word[0] is "n".    word[-1] is "l".    len(word) is 6.',
 ["Your turn.", "The variable word holds the text, neural. What are word index zero, word index minus one, and the length of word?", "Pause and think.",
  "Index zero is n. Index minus one is l.", "And the length is six."], a_at=3)

# ---------------- Lesson 5
section(5, "Input and Type Conversion", "talking to the user",
 ["Lesson 5. Input and type conversion.", "So far, our programs only speak. With the input function, they can also listen."], "Lesson 5: Input and type conversion")
code("Reading input", ["The input function shows a message, waits for the user to type something, and gives back what they typed.",
 "We store the answer in a variable.",
 "Here the user types, Maya, and presses Enter.",
 "And the program greets her by name."],
 ['name = input("Your name: ")', 'print(f"Hello, {name}!")'], ["Your name: Maya", "Hello, Maya!"],
 [None, {"hl": [0]}, {"out": 1, "note": "The user types: Maya"}, {"hl": [1], "out": 2}], ch="input()", stdin=["Maya"], csc=0.6)
code("The catch: input is always a string", ["Here is the catch. Input always gives back a string, even if the user types digits.",
 "The user types two hundred. But the variable holds the text, two zero zero, not the number.",
 "The type function confirms it: s t r.",
 "So when we multiply by two, Python repeats the text. We get two hundred, two hundred. That is not what we wanted."],
 ['photos = input("Photos: ")', "print(type(photos))", "print(photos * 2)"], ["Photos: 200", "<class 'str'>", "200200"],
 [None, {"hl": [0], "out": 1, "note": "The user types: 200"}, {"hl": [1], "out": 2}, {"hl": [2], "out": 3, "note": "Text times 2 repeats the text"}], ch="Input gives a string", stdin=["200"], csc=0.6)
add("table", ["The solution is to convert the value to the type we need. Python has a function for each type.",
 "int turns a value into a whole number.",
 "float turns it into a number with a decimal point.",
 "s t r turns a number into text.",
 "Changing a value from one type to another is called type conversion, or casting."],
 ch="Conversion functions", head="Type conversion functions", cols=["Function", "Converts to", "Example", "Result"], widths=[2.6, 3.4, 3.6, 2.6], last_hl=False,
 rows=[["int()", "A whole number", 'int("200")', "200"], ["float()", "A decimal number", 'float("0.01")', "0.01"], ["str()", "Text", "str(95)", '"95"'], ["int()", "Drops the fraction", "int(3.99)", "3"]])
code("Converting input", ["Now we fix the program.",
 "We wrap the input in int. The text, two hundred, becomes the number two hundred.",
 "For a decimal number, we wrap the input in float.",
 "Now the arithmetic works. Two hundred times zero point five is one hundred point zero."],
 ['photos = int(input("Photos: "))', 'share = float(input("Share to test: "))', "print(photos * share)"], ["Photos: 200", "Share to test: 0.5", "100.0"],
 [None, {"hl": [0], "out": 1, "note": 'int("200") gives the number 200'}, {"hl": [1], "out": 2}, {"hl": [2], "out": 3}], ch="Converting input", stdin=["200", "0.5"], csc=0.56)
code("When conversion fails", ["What if the user types something that is not a number?",
 "Here the user types the word, many.",
 "Python cannot turn that into an integer, so it stops with a value error. In Unit 2, you'll learn how to check input before using it.",
 "One more detail. Converting a float with int does not round. It simply drops the fraction. Three point nine nine becomes three."],
 ['photos = int(input("Photos: "))'], ["Photos: many", "ValueError: invalid literal for int() with base 10: 'many'"],
 [None, {"hl": [0], "out": 1, "note": "The user types: many"}, {"out": 2}, {"note": "int(3.99) gives 3: it drops the fraction, it does not round"}], ch="When conversion fails", stdin=["many"], err=True, csc=0.5, stack=True)
worked(5, "split a dataset", "Ask the user for the number of images,\nand the percentage to keep for testing.", "Print how many images go to testing,\nand how many are left for training.",
 ["Let's work through an example. We'll ask the user for the number of images, and the percentage to keep for testing.", "Then we'll print how many images go to testing, and how many are left for training."])
code("The program", ["Here is the program.",
 "We read the number of images as an int, and the percentage as a float.",
 "The test count is the total, times the percentage, divided by one hundred. We wrap it in int, because we cannot have part of an image.",
 "The training count is whatever is left.",
 "With five hundred images and twenty percent, we get one hundred for testing, and four hundred for training."],
 ['images = int(input("Images: "))', 'percent = float(input("Test %: "))', "test = int(images * percent / 100)", "train = images - test", 'print(f"Test: {test}  Train: {train}")'], ["Images: 500", "Test %: 20", "Test: 100  Train: 400"],
 [None, {"hl": [0, 1], "out": 2}, {"hl": [2], "note": "int(...) because we need a whole number of images"}, {"hl": [3]}, {"hl": [4], "out": 3}], ch="The program", stdin=["500", "20"], csc=0.5)
add("table", ["Let's trace it, and watch the types.",
 "The first input gives the text, five hundred. int makes it the number five hundred.",
 "The second gives the text, twenty. float makes it twenty point zero.",
 "Five hundred times twenty point zero, divided by one hundred, is one hundred point zero: a float. int turns it into one hundred.",
 "And train is five hundred minus one hundred: four hundred."],
 ch="Step by step", head="Step by step: values and types", cols=["Variable", "Calculation", "Value", "Type"], widths=[2.6, 5.0, 2.4, 2.2],
 rows=[["images", 'int("500")', "500", "int"], ["percent", 'float("20")', "20.0", "float"], ["test", "int(500 * 20.0 / 100)", "100", "int"], ["train", "500 - 100", "400", "int"]])
tips(["Result: Test: 100  Train: 400", "Tip: convert input at once, on the same line", "Tip: use int for counts and float for measurements"],
 ["The result: one hundred images for testing, and four hundred for training.",
  "A tip. Convert input at once, on the same line where you read it.",
  "Another tip. Use int for things you count, and float for things you measure."])
mistakes(["Doing arithmetic on input without converting it", "Using int() on text such as '0.5': use float()", "Thinking int() rounds: it drops the fraction"],
 ["Three mistakes to avoid.", "First, doing arithmetic on input without converting it.",
  "Second, using int on text such as zero point five. That gives a value error. Use float.",
  "Third, thinking that int rounds. It drops the fraction."])
practice('age = input("Age: ")      The user types 15.\nWhat does  print(age + 1)  do?  How do you fix it?',
 'It gives a TypeError: age is the text "15".\nFix:  age = int(input("Age: "))',
 ["Your turn.", "We read an age with input, and the user types fifteen. What does print, age plus one, do? And how do you fix it?", "Pause and think.",
  "It gives a type error, because age is text, and Python cannot add a number to text.", "The fix is to wrap the input in int."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 1 together with one complete program.", "It uses everything from this unit: print, variables, types, arithmetic, strings and input."],
 ch="Putting Unit 1 together: a model report card", tag="Putting Unit 1 together", color="#ffd166", title="A Model Report Card", sub="one complete program that scores an AI model")
add("flow", ["Here is the problem. A team has tested an image model. We want a program that asks for the model's name, the number of test images, and the number it got right.",
 "It then prints a tidy report: the name in capitals, the number wrong, the accuracy, and the error rate.",
 "We'll plan it in four steps. Read the inputs.",
 "Calculate the results.",
 "Format the text. And print the report."],
 ch="The problem", head="The problem: a report card for a model", steps=["1. Read\nthe inputs", "2. Calculate", "3. Format\nthe text", "4. Print\nthe report"], note="Name, images tested, images correct  →  a tidy report")
code("Step 1: read the inputs", ["Step one. Read the inputs, from Lesson 5.",
 "The name stays a string. We strip it, in case the user typed extra spaces.",
 "The two counts are whole numbers, so we convert them with int, on the same line.",
 "Three well-named variables now hold everything the program needs."],
 ['name = input("Model name: ").strip()', 'total = int(input("Images tested: "))', 'correct = int(input("Images correct: "))'], [],
 [None, {"hl": [0], "note": "Text: strip the extra spaces"}, {"hl": [1, 2], "note": "Counts: convert with int()"}, None], ch="Step 1: read the inputs", run=False, csc=0.52)
code("Step 2: calculate", ["Step two. Calculate, from Lesson 3.",
 "The number wrong is the total minus the number correct.",
 "Accuracy is the fraction correct. We keep it as a fraction, between zero and one, and let the f string turn it into a percentage later.",
 "The error rate is one minus the accuracy."],
 ["wrong = total - correct", "accuracy = correct / total", "error_rate = 1 - accuracy"], [],
 [None, {"hl": [0]}, {"hl": [1], "note": "A fraction between 0 and 1"}, {"hl": [2]}], ch="Step 2: calculate", run=False, csc=0.56)
code("Steps 3 and 4: format and print", ["Steps three and four. Format and print, from Lessons 1 and 4.",
 "A line of equals signs makes a border. We build it by repeating a string thirty times.",
 "The title uses the upper method, to put the name in capitals.",
 "Then one f string for each result.",
 "The percent format shows accuracy and error rate with one decimal place."],
 ['line = "=" * 30', "print(line)", 'print(f"REPORT: {name.upper()}")', "print(line)", 'print(f"Tested:     {total}")', 'print(f"Wrong:      {wrong}")', 'print(f"Accuracy:   {accuracy:.1%}")', 'print(f"Error rate: {error_rate:.1%}")'], [],
 [None, {"hl": [0, 1], "note": '"=" * 30 repeats the character 30 times'}, {"hl": [2]}, {"hl": [4, 5]}, {"hl": [6, 7], "note": ":.1% shows a fraction as a percentage"}], ch="Steps 3 and 4: format and print", run=False, csc=0.5)
code("The complete program, running", ["Here is the complete program, and a real run.",
 "The user enters the name, cat detector, then two hundred images tested, and one hundred and seventy-four correct.",
 "The program prints the report: twenty-six wrong, eighty-seven percent accuracy, and a thirteen percent error rate.",
 "Thirteen lines of Python, and you can read every one of them."],
 ['name = input("Model name: ").strip()', 'total = int(input("Images tested: "))', 'correct = int(input("Images correct: "))', "wrong = total - correct", "accuracy = correct / total", "error_rate = 1 - accuracy", 'line = "=" * 30', "print(line)", 'print(f"REPORT: {name.upper()}")', "print(line)", 'print(f"Tested:     {total}")', 'print(f"Wrong:      {wrong}")', 'print(f"Accuracy:   {accuracy:.1%}")', 'print(f"Error rate: {error_rate:.1%}")'],
 ["Model name: cat detector", "Images tested: 200", "Images correct: 174", "==============================", "REPORT: CAT DETECTOR", "==============================", "Tested:     200", "Wrong:      26", "Accuracy:   87.0%", "Error rate: 13.0%"],
 [None, {"hl": [0, 1, 2], "out": 3}, {"hl": [7, 8, 9, 10, 11, 12, 13], "out": 10}, {"hl": []}], ch="The complete program", stdin=["cat detector", "200", "174"], csc=0.4, side=True, y=-0.45)
add("table", ["Here are the key terms from this unit.",
 "A variable is a name that refers to a value.",
 "A data type is the kind of value: int, float, string or bool.",
 "An operator is a symbol that calculates, such as plus or star.",
 "An f string puts values inside text.",
 "And type conversion changes a value from one type to another, with int, float or s t r."],
 ch="Key terms from Unit 1", head="Key terms from Unit 1", cols=["Term", "Meaning"], widths=[3.4, 8.8],
 rows=[["Variable", "A name that refers to a value"], ["Data type", "The kind of value: int, float, str, bool"], ["Operator", "A symbol that calculates:  +  -  *  /  //  %  **"], ["String method", "A built-in tool: .lower()  .strip()  .replace()"], ["f-string", "Text with values inside { }"], ["Type conversion", "int()  float()  str()"]])
add("bullets", ["Here is Unit 1 in four lines.",
 "Python runs a program from top to bottom, and print shows results.",
 "Variables store values, and every value has a type.",
 "Operators calculate, and f strings format the answers.",
 "Input always gives a string, so convert it before doing arithmetic."],
 ch="Unit 1 in four lines", head="Unit 1 in four lines",
 items=["Python runs top to bottom; print shows results", "Variables store values; every value has a type", "Operators calculate; f-strings format", "input() gives a string: convert before arithmetic"])
practice("Change the report so that it also prints the accuracy\nas a fraction with three decimal places. Which line do you add?",
 'print(f"Fraction:   {accuracy:.3f}")        It prints:  Fraction:   0.870',
 ["One last question for you.", "Change the report so that it also prints the accuracy as a fraction, with three decimal places. Which line do you add?",
  "Pause and think.", "Add one more print, with an f string, and the format, point three f.", "It prints zero point eight seven zero."], a_at=3)
add("outro", ["That's Unit 1. You can now write, run and read real Python programs.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next up is Unit 2: decisions and loops."], next="Unit 2: Decisions and Loops")

def ins(after_head, kind, say, ch, **k):
    i = next(j for j, x in enumerate(S) if x.get("head") == after_head)
    S.insert(i + 1, dict(kind=kind, say=say, ch=ch, **k))

ins("Where to write and run Python", "flow", ["What actually happens when you run a program?",
 "You write the code as plain text, in a file whose name ends in dot p y, or in a cell of a notebook.",
 "A program called the Python interpreter reads your code, one line at a time.",
 "It translates each line into instructions the computer can carry out, and runs them straight away.",
 "Any output appears on the screen. If a line contains a mistake, the interpreter stops at that line, and tells you why.",
 "Because each line runs as soon as it is read, you can test small pieces of code quickly. That is one reason Python is so popular for experiments."],
 "How Python runs your code", head="How Python runs your code", steps=["You write\ncode (.py)", "The interpreter\nreads a line", "It runs\nthat line", "Output\nappears"], note="One line at a time, from top to bottom")
ins("Shortcuts, and rounding", "code", ["A I uses very large and very small numbers, and Python has two ways to write them clearly.",
 "You may put underscores inside a number, to group the digits. Python ignores them. This is one million.",
 "For very small numbers, use scientific notation. One e minus three means one times ten to the power minus three: zero point zero zero one. Learning rates are almost always written this way.",
 "And one e six means one times ten to the power six. Notice that the result is a float.",
 "A large language model has billions of parameters, and learning rates are tiny fractions. So you will see both notations all the time."],
 "Large and small numbers", head="Writing large and small numbers", code=["parameters = 1_000_000", "print(parameters)", "learning_rate = 1e-3", "print(learning_rate)", "print(1e6)", "print(parameters * 7_000)"], out=["1000000", "0.001", "1000000.0", "7000000000"],
 steps=[None, {"hl": [0, 1], "out": 1, "note": "Underscores group digits; Python ignores them"}, {"hl": [2, 3], "out": 2, "note": "1e-3 means 1 × 10⁻³ = 0.001"}, {"hl": [4], "out": 3, "note": "Scientific notation always gives a float"}, {"hl": [5], "out": 4}])
ins("String methods", "code", ["Some characters cannot be typed directly inside a string. For those, we use a backslash. It is called an escape character.",
 "Backslash n means: start a new line. So one print can produce two lines of output.",
 "Backslash t inserts a tab, which is handy for lining up columns.",
 "And to put a quotation mark inside a string, either use the other kind of quotation mark around it, or put a backslash in front.",
 "You will see backslash n constantly in A I, because that is how the line breaks in a text file appear to a program."],
 "Special characters", head="Special characters: \\n and \\t", code=['print("Epoch 1\\nEpoch 2")', 'print("loss:\\t0.42")', "print('She said \"hi\"')", 'print("She said \\"hi\\"")'], out=["Epoch 1", "Epoch 2", "loss:\t0.42".expandtabs(8), 'She said "hi"', 'She said "hi"'],
 steps=[None, {"hl": [0], "out": 2, "note": "\\n starts a new line"}, {"hl": [1], "out": 3, "note": "\\t inserts a tab"}, {"hl": [2, 3], "out": 5, "note": "Two ways to put quotation marks inside a string"}, None], expand=True)
ins("The complete program, running", "bullets", ["Before we finish, look at what this small program has in common with real A I code.",
 "Every training script reads its settings first: the name of the model, the size of the data, the learning rate.",
 "It stores them in clearly named variables.",
 "It calculates measurements such as accuracy and error rate, using exactly the formulas you just wrote.",
 "And it prints a formatted report, so that a person can judge the result. The scale is different, but the pattern is the same."],
 "The same pattern in real AI code", head="The same pattern in real AI code",
 items=["Read the settings: model, data size, learning rate", "Store them in clearly named variables", "Calculate metrics: accuracy, error rate", "Print a formatted report for a person to read"])

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
