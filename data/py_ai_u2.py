from py_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="py_ai_u2", course=COURSE, unit_no=2, unit="Decisions and Loops", units=UNITS,
 title="Python for AI, Unit 2: If Statements, While Loops, For Loops and Range for Beginners",
 summary="Teach your Python programs to decide and to repeat, the two ideas behind every AI training loop. Learn comparisons and the logic words and, or and not, how if, elif and else choose a path, how while loops repeat until a condition changes, how for loops and range count, and how break and continue control a loop. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program: a training loop with early stopping. Every program shown has been run, and its real output is on screen.",
 prev="Python Programming for AI, Unit 1: Getting Started with Python", next="Python Programming for AI, Unit 3: Lists and Dictionaries",
 tags="python for AI, python for beginners, python if statement, python elif, python while loop, python for loop, python range, python break continue, training loop, early stopping, learn python, Sigma AI Academy",
 hashtags="#Python #AI #LearnPython",
 thumb=("PYTHON FOR AI  ·  UNIT 2", "DECISIONS", "AND LOOPS", "if, elif, while, for, range"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Python Programming for AI, Unit 2: Decisions and Loops.",
 "In Unit 1, every program ran straight from top to bottom. In this unit, your programs learn to choose, and to repeat. Those two ideas are the heart of every A I training loop.",
 "First, you'll compare values, and combine the results with and, or and not.",
 "Then you'll choose a path with if, el if and else.",
 "You'll repeat code with a while loop.",
 "You'll count with a for loop, and the range function.",
 "And you'll control a loop with break and continue.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 2: Decisions and Loops",
 topics=["1  Comparisons and logic", "2  if, elif and else", "3  while loops", "4  for loops and range", "5  break, continue and loop patterns"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Comparisons and Logic", "questions with a True or False answer",
 ["Lesson 1. Comparisons and logic.", "Before a program can decide anything, it has to ask a question. In Python, a question is a comparison, and its answer is a boolean: True or False."], "Lesson 1: Comparisons and logic")
add("table", ["Python has six comparison operators.",
 "A double equals sign asks: are these two values equal?",
 "An exclamation mark and an equals sign ask the opposite: are they not equal?",
 "Then the four you know from mathematics: less than, greater than,",
 "less than or equal to, and greater than or equal to. The equals sign always comes second.",
 "Every one of them gives back True or False."],
 ch="Six comparison operators", head="Six comparison operators", cols=["Operator", "Question", "Example", "Result"], widths=[2.4, 4.6, 3.0, 2.2], last_hl=False,
 rows=[["==", "Equal to?", "5 == 5", "True"], ["!=", "Not equal to?", "5 != 5", "False"], ["<    >", "Less than?  Greater than?", "3 < 5", "True"], ["<=", "Less than or equal to?", "5 <= 5", "True"], [">=", "Greater than or equal to?", "3 >= 5", "False"]])
code("Comparisons in action", ["Let's run some. A model has an accuracy of zero point eight seven.",
 "Is it greater than zero point eight? True.",
 "Is it equal to zero point nine? False.",
 "Is it not equal to zero point nine? True.",
 "A comparison gives a value, so we can store it in a variable. The variable passed now holds True.",
 "Be careful with one thing. A single equals sign stores a value. A double equals sign asks a question. Mixing them up is the most common mistake in this unit."],
 ["accuracy = 0.87", "print(accuracy > 0.8)", "print(accuracy == 0.9)", "print(accuracy != 0.9)", "passed = accuracy >= 0.8", "print(passed)"], ["True", "False", "True", "True"],
 [{"hl": [0]}, {"hl": [1], "out": 1}, {"hl": [2], "out": 2}, {"hl": [3], "out": 3}, {"hl": [4, 5], "out": 4, "note": "A comparison gives a value you can store"}, {"note": "=  stores a value        ==  asks a question"}], ch="Comparisons in action")
add("table", ["Often, one question is not enough. Three logic words combine booleans.",
 "And is True only when both sides are True.",
 "Or is True when at least one side is True.",
 "And not flips a value: not True is False.",
 "They read almost like English. Is the accuracy high, and the loss low?"],
 ch="and, or, not", head="Three logic words", cols=["Word", "True when...", "Example", "Result"], widths=[2.0, 4.6, 4.2, 2.0], last_hl=False,
 rows=[["and", "both sides are True", "True and False", "False"], ["or", "at least one side is True", "True or False", "True"], ["not", "the value is False", "not True", "False"]])
code("Combining conditions", ["Here is a model with an accuracy of zero point eight seven, and a loss of zero point four.",
 "Is the accuracy above zero point eight, and the loss below zero point five? Both are true, so the answer is True.",
 "Is the accuracy above zero point nine, or the loss below zero point five? The first part is false, but the second is true. With or, one is enough. True.",
 "And not flips the answer. The accuracy is above zero point eight, so not gives False.",
 "Python also lets you chain comparisons, as in mathematics. This asks whether the loss lies between zero and one."],
 ["accuracy = 0.87", "loss = 0.4", "print(accuracy > 0.8 and loss < 0.5)", "print(accuracy > 0.9 or loss < 0.5)", "print(not accuracy > 0.8)", "print(0 < loss < 1)"], ["True", "True", "False", "True"],
 [{"hl": [0, 1]}, {"hl": [2], "out": 1, "note": "True and True gives True"}, {"hl": [3], "out": 2, "note": "False or True gives True"}, {"hl": [4], "out": 3, "note": "not True gives False"}, {"hl": [5], "out": 4, "note": "A chain: 0 < loss and loss < 1"}], ch="Combining conditions")
code("Comparing text", ["Comparisons work on strings too, and A I programs compare labels all the time.",
 "Is the label equal to cat? False. Capital letters matter, and this label starts with a capital C.",
 "So we make it lower case first. Now the comparison is True.",
 "The word in asks whether one string appears inside another. The letters a t are inside cat, so this is True.",
 "And not in asks the opposite."],
 ['label = "Cat"', 'print(label == "cat")', 'print(label.lower() == "cat")', 'print("at" in label)', 'print("dog" not in label)'], ["False", "True", "True", "True"],
 [None, {"hl": [1], "out": 1, "note": '"Cat" and "cat" are different strings'}, {"hl": [2], "out": 2, "note": "Lower the text before comparing"}, {"hl": [3], "out": 3, "note": "in: is it inside?"}, {"hl": [4], "out": 4}], ch="Comparing text")
worked(1, "is the model ready?", "accuracy = 0.92,  loss = 0.3,  epochs = 4", "ready = accuracy >= 0.9 and loss < 0.5 and not epochs < 5\nIs ready True or False?",
 ["Let's work through an example. A model has an accuracy of zero point nine two, a loss of zero point three, and it has trained for four epochs.",
  "The rule says: ready, if the accuracy is at least zero point nine, and the loss is below zero point five, and the number of epochs is not below five. Is ready True or False?"])
add("table", ["We evaluate it one piece at a time.",
 "Zero point nine two is at least zero point nine. True.",
 "Zero point three is below zero point five. True.",
 "Four is below five. That is True, and then not flips it to False.",
 "So we have True and True and False. With and, a single False is enough to make everything False.",
 "The model is not ready. It needs at least one more epoch."],
 ch="Step by step", head="Step by step: one piece at a time", cols=["Piece", "Values", "Result"], widths=[4.6, 4.4, 2.6],
 rows=[["accuracy >= 0.9", "0.92 >= 0.9", "True"], ["loss < 0.5", "0.3 < 0.5", "True"], ["not epochs < 5", "not (4 < 5)", "False"], ["True and True and False", "", "False"], ["ready", "", "False"]])
tips(["Result: ready is False", "Tip: comparisons happen first, then not, then and, then or", "Tip: with and, one False settles it; with or, one True settles it"],
 ["The result: ready is False.",
  "A tip. Python does the comparisons first, then not, then and, and finally or. When you are unsure, use brackets.",
  "Another tip. With and, one False settles the answer. With or, one True settles it."])
mistakes(["Writing = when you mean ==", "Writing  x > 0 and < 10 : each side needs a full comparison", 'Comparing text without thinking about capitals: "Cat" != "cat"'],
 ["Three mistakes to avoid.", "First, writing a single equals sign when you mean a double one.",
  "Second, leaving half a comparison after and. Each side needs a complete comparison.",
  "Third, comparing text without thinking about capital letters."])
practice("What do the two print lines show?",
 "True   (the second part is true, and or needs only one)\nFalse  (and needs both)",
 ["Your turn.", "The loss is zero point two five, and epochs is twelve. What do these two lines print?", "Pause and think.",
  "The first prints True. The loss is not below zero point two, but epochs is above ten, and or needs only one.", "The second prints False, because and needs both."], a_at=3, qcode=["loss = 0.25", "epochs = 12", "print(loss < 0.2 or epochs > 10)", "print(loss < 0.2 and epochs > 10)"])

# ---------------- Lesson 2
section(2, "if, elif and else", "choosing a path",
 ["Lesson 2. If, el if and else.", "Now we use those True and False answers to choose which lines of a program run."], "Lesson 2: if, elif and else")
code("The if statement", ["Here is an if statement.",
 "It starts with the word if, then a condition, then a colon.",
 "The lines underneath are indented: they start with four spaces. Those lines are the body of the if. They run only when the condition is True.",
 "Here the accuracy is zero point eight seven, the condition is True, so both indented lines run.",
 "The last line is not indented. It is not part of the if, so it always runs.",
 "In Python, indentation is not decoration. It is how you tell Python which lines belong together."],
 ["accuracy = 0.87", "if accuracy >= 0.8:", '    print("Good model")', '    print("Ready to use")', 'print("Done")'], ["Good model", "Ready to use", "Done"],
 [None, {"hl": [1], "note": "if  condition  colon"}, {"hl": [2, 3], "note": "The body: indented by four spaces"}, {"hl": [2, 3], "out": 2}, {"hl": [4], "out": 3, "note": "Not indented: always runs"}, {"note": "Indentation tells Python which lines belong together"}], ch="The if statement", csc=0.58)
code("if and else: two paths", ["Often we want one thing when the condition is True, and another when it is False. For that, we add else.",
 "A classifier is forty-two percent confident that a photo shows a cat.",
 "Is that at least zero point five? No. So the body of the if is skipped,",
 "and the body of the else runs instead. The program prints, not a cat.",
 "Exactly one of the two bodies runs. Never both, and never neither. This is how a model's number becomes a decision."],
 ["confidence = 0.42", "if confidence >= 0.5:", '    print("cat")', "else:", '    print("not a cat")'], ["not a cat"],
 [None, {"hl": [0]}, {"hl": [1, 2], "note": "0.42 >= 0.5 is False: skipped"}, {"hl": [3, 4], "out": 1}, {"note": "Exactly one of the two bodies runs"}], ch="if and else", csc=0.58)
code("elif: more than two paths", ["For more than two paths, we use else if. Python shortens it to e l i f, and we say el if.",
 "Python checks the conditions in order, from the top.",
 "Is the score at least zero point nine? No. Move on.",
 "Is it at least zero point seven? Yes. So grade becomes good.",
 "And now Python skips everything else in the chain. The remaining conditions are not even checked.",
 "The else at the end is the safety net. It runs only when nothing above it was True."],
 ["score = 0.73", "if score >= 0.9:", '    grade = "excellent"', "elif score >= 0.7:", '    grade = "good"', "elif score >= 0.5:", '    grade = "weak"', "else:", '    grade = "failing"', "print(grade)"], ["good"],
 [None, {"note": "Conditions are checked in order, from the top"}, {"hl": [1, 2], "note": "0.73 >= 0.9 is False"}, {"hl": [3, 4], "note": "0.73 >= 0.7 is True"}, {"hl": [9], "out": 1, "note": "The first True branch wins; the rest are skipped"}, {"hl": [7, 8], "note": "else: only when nothing above was True"}], ch="elif", csc=0.52)
code("Indentation errors", ["Because indentation has meaning, Python is strict about it.",
 "Here the print is not indented, so the if has no body.",
 "Python stops with an indentation error. It expected an indented block.",
 "The fix is simple: indent the body by four spaces. Most editors do this for you when you press Enter after a colon."],
 ["if accuracy >= 0.8:", 'print("Good model")'], ["IndentationError: expected an indented block"],
 [None, {"hl": [1], "note": "The body is not indented"}, {"out": 1}, {"note": "Fix: indent the body by four spaces"}], ch="Indentation errors", run=False, csc=0.58, stack=True)
code("Checking input before using it", ["In Unit 1, a program crashed when the user typed a word instead of a number. Now we can prevent that.",
 "We read the text, but we do not convert it yet.",
 "The string method is digit gives True when every character is a digit.",
 "If it is True, converting is safe, and we do the arithmetic.",
 "Otherwise, we print a friendly message. Here the user typed the word many, so the else runs, and nothing crashes."],
 ['text = input("Photos: ")', "if text.isdigit():", "    photos = int(text)", "    print(photos * 2)", "else:", '    print("Please type a whole number")'], ["Photos: many", "Please type a whole number"],
 [None, {"hl": [0], "out": 1}, {"hl": [1], "note": '"many".isdigit() is False'}, {"hl": [2, 3], "note": "Only runs when the text is all digits"}, {"hl": [4, 5], "out": 2}], ch="Checking input", stdin=["many"], csc=0.62)
worked(2, "a spam filter decides", "A spam model gives an email a spam score of 0.65.", "0.9 or more: block it.     0.6 or more: send it to review.\nOtherwise: deliver it.     What happens to this email?",
 ["Let's work through an example. A spam model gives an email a spam score of zero point six five.",
  "The rules are: zero point nine or more, block it. Zero point six or more, send it to review. Otherwise, deliver it. What happens to this email?"])
code("The program", ["Here is the program.",
 "Three paths, so we need if, el if and else.",
 "We test the highest threshold first.",
 "Then the lower one.",
 "And else catches everything that is left."],
 ["score = 0.65", "if score >= 0.9:", '    action = "block"', "elif score >= 0.6:", '    action = "review"', "else:", '    action = "deliver"', 'print(f"Action: {action}")'], ["Action: review"],
 [None, {"note": "Three paths: if, elif, else"}, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6], "out": 1}], ch="The program", csc=0.54)
add("table", ["Let's trace it.",
 "First condition. Zero point six five is not at least zero point nine. False, so its body is skipped.",
 "Second condition. Zero point six five is at least zero point six. True. Action becomes review.",
 "The else is skipped, because a branch has already run.",
 "The program prints, Action: review."],
 ch="Step by step", head="Step by step: which branch runs?", cols=["Line", "Check", "Result"], widths=[4.4, 4.0, 3.8],
 rows=[["if score >= 0.9", "0.65 >= 0.9", "False: skip"], ["elif score >= 0.6", "0.65 >= 0.6", "True: action = review"], ["else", "not checked", "skipped"], ["print", "", "Action: review"]])
tips(["Result: the email is sent to review", "Tip: order matters: test the strictest condition first", "Tip: finish a chain with else, so that every case is handled"],
 ["The result: the email is sent to review.",
  "A tip. Order matters. If we tested zero point six first, a score of zero point nine five would be sent to review, and never blocked. Test the strictest condition first.",
  "Another tip. Finish a chain with else, so that every possible case is handled."])
mistakes(["Forgetting the colon at the end of the if line", "Mixing up the indentation of the body", "Using several separate ifs when you need one if / elif chain"],
 ["Three mistakes to avoid.", "First, forgetting the colon at the end of the if line.",
  "Second, indenting the lines of a body by different amounts.",
  "Third, using several separate ifs, when you need one chain. Separate ifs are all checked, so more than one body can run."])
practice("What does this program print?",
 "focused      (0.2 is not above 1, and not above 0.5, so the else runs)",
 ["Your turn.", "A language model has a setting called temperature. Here it is zero point two. What does this program print?", "Pause and trace it.",
  "It prints, focused.", "Zero point two is not above one, and not above zero point five, so the else runs."], a_at=3, qcode=["temperature = 0.2", "if temperature > 1:", '    print("creative")', "elif temperature > 0.5:", '    print("balanced")', "else:", '    print("focused")'])

# ---------------- Lesson 3
section(3, "while Loops", "repeating until something changes",
 ["Lesson 3. While loops.", "A model does not learn in one step. It repeats the same steps thousands of times. Repeating is what loops are for."], "Lesson 3: while loops")
code("Repeating with while", ["A while loop looks like an if statement, but the body runs again and again, for as long as the condition is True.",
 "We start a counter at one.",
 "Is epoch less than or equal to three? Yes. So the body runs: it prints Epoch one, and adds one to the counter.",
 "Then Python goes back up, and checks the condition again. Epoch is two. Still true. Then three. Still true.",
 "Now epoch is four. The condition is False, so the loop ends, and the program continues with the next line."],
 ["epoch = 1", "while epoch <= 3:", '    print("Epoch", epoch)', "    epoch += 1", 'print("Training finished")'], ["Epoch 1", "Epoch 2", "Epoch 3", "Training finished"],
 [None, {"hl": [0]}, {"hl": [1, 2, 3], "out": 1, "note": "1 <= 3 is True: run the body"}, {"hl": [1, 2, 3], "out": 3, "note": "Back to the top: check again"}, {"hl": [4], "out": 4, "note": "4 <= 3 is False: the loop ends"}], ch="Repeating with while", csc=0.58)
add("flow", ["Every while loop follows the same cycle.",
 "Check the condition.",
 "If it is True, run the body.",
 "Then go back, and check again.",
 "When the condition is False, leave the loop. Notice that the condition is only checked at the top, before each round. One round of a loop is called an iteration."],
 ch="How a while loop runs", head="How a while loop runs", steps=["1. Check the\ncondition", "2. True?\nRun the body", "3. Go back\nto step 1", "False?\nLeave the loop"], note="One round of the loop is called an iteration")
code("A loop that does not know when it will stop", ["While loops are perfect when you do not know in advance how many rounds you need.",
 "Here a loss starts at one point six. Imagine that each training step cuts it in half.",
 "We keep going while the loss is still above zero point one.",
 "Each round halves the loss, and counts one more step.",
 "The loss goes to zero point eight, zero point four, zero point two, and zero point one. Zero point one is not above zero point one, so the loop stops. It took four steps."],
 ["loss = 1.6", "steps = 0", "while loss > 0.1:", "    loss = loss / 2", "    steps += 1", "print(steps, loss)"], ["4 0.1"],
 [None, {"hl": [0, 1]}, {"hl": [2], "note": "Keep going while the loss is too high"}, {"hl": [3, 4]}, {"hl": [5], "out": 1, "note": "1.6 → 0.8 → 0.4 → 0.2 → 0.1"}], ch="Loop until a target", csc=0.58)
code("The infinite loop", ["Here is the classic while loop mistake.",
 "This looks like our first loop, but the line that adds one to epoch is missing.",
 "So epoch stays at one. The condition is always True, and the loop never ends. It prints Epoch one forever.",
 "This is called an infinite loop. To stop it, press Control and C, or the stop button in your notebook. Then ask: which line in the body is supposed to make the condition False?"],
 ["epoch = 1", "while epoch <= 3:", '    print("Epoch", epoch)'], ["Epoch 1", "Epoch 1", "Epoch 1", "... and so on, forever"],
 [None, {"hl": [2], "note": "Nothing in the body changes epoch"}, {"hl": [1], "out": 4, "note": "1 <= 3 is always True"}, {"note": "Stop it with Ctrl + C, then fix the body"}], ch="Infinite loops", run=False, csc=0.58)
code("Asking until the answer is valid", ["A while loop can also keep asking, until the user gives a usable answer.",
 "We read some text.",
 "While it is not all digits, we explain the problem, and ask again.",
 "The loop can only end when the text is all digits. So after the loop, converting is safe.",
 "Here the user first types the word ten, and then the number ten."],
 ['text = input("Epochs: ")', "while not text.isdigit():", '    print("Whole numbers only")', '    text = input("Epochs: ")', "epochs = int(text)", 'print("Training for", epochs, "epochs")'], ["Epochs: ten", "Whole numbers only", "Epochs: 10", "Training for 10 epochs"],
 [None, {"hl": [0], "out": 1}, {"hl": [1, 2, 3], "out": 3, "note": "Repeat while the text is not all digits"}, {"hl": [4], "note": "After the loop, the text must be valid"}, {"hl": [5], "out": 4}], ch="Asking until valid", stdin=["ten", "10"], csc=0.62)
worked(3, "how many epochs?", "A model starts at 50% accuracy.\nEach epoch of training adds 12 percentage points.", "How many epochs does it need to reach at least 90%?",
 ["Let's work through an example. A model starts at fifty percent accuracy. Each epoch of training adds twelve percentage points.", "How many epochs does it need to reach at least ninety percent?"])
code("The program", ["Here is the program.",
 "Accuracy starts at fifty, and epochs at zero.",
 "The loop continues while the accuracy is below ninety.",
 "Each round adds twelve to the accuracy, and one to the count of epochs.",
 "At the end, we print both."],
 ["accuracy = 50", "epochs = 0", "while accuracy < 90:", "    accuracy += 12", "    epochs += 1", 'print(f"{epochs} epochs, {accuracy}%")'], ["4 epochs, 98%"],
 [None, {"hl": [0, 1]}, {"hl": [2]}, {"hl": [3, 4]}, {"hl": [5], "out": 1}], ch="The program", csc=0.64)
add("table", ["Let's trace it, one row for each check of the condition.",
 "Fifty is below ninety. True. Accuracy becomes sixty-two, and epochs becomes one.",
 "Sixty-two is below ninety. Accuracy becomes seventy-four. Two epochs.",
 "Seventy-four is below ninety. Accuracy becomes eighty-six. Three epochs.",
 "Eighty-six is still below ninety, so the loop runs once more. Accuracy becomes ninety-eight. Four epochs.",
 "Ninety-eight is not below ninety. The loop ends."],
 ch="Step by step", head="Step by step: the trace table", cols=["Check", "True?", "accuracy after", "epochs after"], widths=[3.2, 2.2, 3.4, 3.2],
 rows=[["50 < 90", "True", "62", "1"], ["62 < 90", "True", "74", "2"], ["74 < 90", "True", "86", "3"], ["86 < 90", "True", "98", "4"], ["98 < 90", "False", "98", "4"]])
tips(["Result: 4 epochs, finishing at 98%", "Tip: the loop can overshoot; the condition is only checked at the top", "Tip: trace a loop with one row per check of the condition"],
 ["The result: four epochs, finishing at ninety-eight percent.",
  "A tip. The loop overshoots the target. The condition is only checked at the top of each round, not in the middle.",
  "Another tip. To trace a loop, write one row for each check of the condition."])
mistakes(["Forgetting to change the variable in the condition: an infinite loop", "Using < when you need <= : the loop stops one round early", "Forgetting to give the counter a starting value"],
 ["Three mistakes to avoid.", "First, forgetting to change the variable that the condition tests. That gives an infinite loop.",
  "Second, using less than when you need less than or equal to. The loop then stops one round early. This is called an off by one error.",
  "Third, forgetting to give the counter a starting value before the loop."])
practice("What does this program print?",
 "4      (n goes 20 → 10 → 5 → 2 → 1, so the body runs four times)",
 ["Your turn.", "n starts at twenty. While n is greater than one, we floor divide it by two, and count. What is printed?", "Pause and trace it.",
  "It prints four.", "n goes from twenty, to ten, to five, to two, to one. So the body runs four times."], a_at=3, qcode=["n = 20", "count = 0", "while n > 1:", "    n = n // 2", "    count += 1", "print(count)"])

# ---------------- Lesson 4
section(4, "for Loops and range", "repeating a known number of times",
 ["Lesson 4. For loops and range.", "When you know how many times to repeat, or you want to visit every item in a sequence, a for loop is shorter and safer than a while loop."], "Lesson 4: for loops and range")
code("The for loop", ["Here is a for loop.",
 "Read it as: for each value of i, in range three, run the body.",
 "Range three produces the numbers zero, one and two. Three numbers, starting from zero, and stopping before three.",
 "The body runs once for each number. The variable i takes each value in turn.",
 "There is no counter to update, and no condition to get wrong. The loop ends by itself when the numbers run out."],
 ["for i in range(3):", '    print("Step", i)', 'print("Done")'], ["Step 0", "Step 1", "Step 2", "Done"],
 [None, {"hl": [0], "note": "for  variable  in  sequence  colon"}, {"hl": [0], "note": "range(3) gives 0, 1, 2"}, {"hl": [1], "out": 3}, {"hl": [2], "out": 4, "note": "No counter to update: it ends by itself"}], ch="The for loop", csc=0.6)
add("table", ["The range function has three forms.",
 "With one number, it counts from zero, up to but not including that number.",
 "With two numbers, it starts at the first, and stops before the second. So range one, six gives one to five.",
 "A third number is the step. This counts in twos.",
 "And a negative step counts down.",
 "The rule to remember: the stop value is never included. It is the same rule as slicing a string."],
 ch="Three forms of range", head="Three forms of range", cols=["Call", "Meaning", "Numbers produced"], widths=[3.4, 4.6, 4.4], last_hl=False,
 rows=[["range(5)", "0 up to, not including, 5", "0  1  2  3  4"], ["range(1, 6)", "start at 1, stop before 6", "1  2  3  4  5"], ["range(0, 10, 2)", "step of 2", "0  2  4  6  8"], ["range(5, 0, -1)", "count down", "5  4  3  2  1"]])
code("Adding up in a loop", ["The most useful loop pattern of all is the accumulator: a variable that collects a result, one round at a time.",
 "We create the total before the loop, and start it at zero.",
 "The loop visits the numbers one to five.",
 "Each round adds the current number to the total. One, three, six, ten, fifteen.",
 "After the loop, the total holds the sum. A I code uses this pattern constantly: to add up the errors of a model, to count correct answers, or to average a loss."],
 ["total = 0", "for n in range(1, 6):", "    total += n", "print(total)"], ["15"],
 [None, {"hl": [0], "note": "Start the total at zero, before the loop"}, {"hl": [1], "note": "n is 1, 2, 3, 4, 5"}, {"hl": [2], "note": "total: 1, 3, 6, 10, 15"}, {"hl": [3], "out": 1, "note": "The accumulator pattern"}], ch="The accumulator pattern", csc=0.6)
code("Looping over a string", ["A for loop can visit the items of any sequence, not only numbers. A string is a sequence of characters.",
 "So this loop prints each letter of A I on its own line.",
 "Now combine a loop with an if. We want to count the letter a in the word banana.",
 "The loop looks at each character. When it is an a, we add one to the count.",
 "The answer is three. A loop with an if inside is how programs search, count and filter. Language models read text in a similar way: one piece at a time."],
 ['for letter in "AI":', "    print(letter)", "count = 0", 'for ch in "banana":', '    if ch == "a":', "        count += 1", "print(count)"], ["A", "I", "3"],
 [None, {"hl": [0, 1], "out": 2}, {"hl": [2, 3]}, {"hl": [4, 5], "note": "An if inside a loop: indent twice"}, {"hl": [6], "out": 3, "note": "Loop + if: search, count, filter"}], ch="Looping over a string", csc=0.56)
add("compare", ["So which loop should you use?",
 "Use a for loop when you know the number of rounds,",
 "or when you want to visit every item of a sequence.",
 "It cannot run forever by accident.",
 "Use a while loop when you do not know the number of rounds,",
 "and you want to continue until something happens: a target is reached, or the user gives a valid answer.",
 "In practice, most loops in A I code are for loops."],
 ch="for or while?", head="for or while?",
 left=dict(title="for", items=["A known number of rounds", "Every item of a sequence", "Ends by itself"]),
 right=dict(title="while", items=["An unknown number of rounds", "Until a condition changes", "You must make it end"]))
worked(4, "the average of three scores", "Ask the user for three test scores, one at a time.", "Print their total and their average.",
 ["Let's work through an example. We'll ask the user for three test scores, one at a time.", "Then we'll print their total, and their average."])
code("The program", ["Here is the program.",
 "The total starts at zero.",
 "The loop runs three times. Each time, it reads one score, converts it to an int, and adds it to the total.",
 "Notice the f string in the prompt. i starts at zero, so we show i plus one.",
 "After the loop, the average is the total divided by three.",
 "With scores of eighty, ninety and seventy, the total is two hundred and forty, and the average is eighty point zero."],
 ["total = 0", "for i in range(3):", '    score = int(input(f"Score {i + 1}: "))', "    total += score", "average = total / 3", 'print(f"Total {total}, average {average}")'], ["Score 1: 80", "Score 2: 90", "Score 3: 70", "Total 240, average 80.0"],
 [None, {"hl": [0]}, {"hl": [1, 2, 3]}, {"hl": [2], "note": "i is 0, 1, 2, so we show i + 1"}, {"hl": [4]}, {"hl": [5], "out": 4}], ch="The program", stdin=["80", "90", "70"], csc=0.62)
add("table", ["Let's trace the loop. One row for each round.",
 "Round one. i is zero. The score is eighty. The total becomes eighty.",
 "Round two. i is one. The score is ninety. The total becomes one hundred and seventy.",
 "Round three. i is two. The score is seventy. The total becomes two hundred and forty.",
 "Range three has no more numbers, so the loop ends. Two hundred and forty divided by three is eighty point zero."],
 ch="Step by step", head="Step by step: the trace table", cols=["Round", "i", "score", "total"], widths=[3.4, 2.4, 3.0, 3.0],
 rows=[["1", "0", "80", "80"], ["2", "1", "90", "170"], ["3", "2", "70", "240"], ["After the loop", "", "average", "80.0"]])
tips(["Result: Total 240, average 80.0", "Tip: create the total before the loop, not inside it", "Tip: lines after the loop must not be indented"],
 ["The result: a total of two hundred and forty, and an average of eighty point zero.",
  "A tip. Create the total before the loop. If you set it to zero inside the loop, it is wiped clean in every round.",
  "Another tip. The average is calculated once, after the loop, so that line is not indented."])
mistakes(["Expecting range(5) to include 5", "Resetting the total inside the loop", "Indenting the final print, so that it runs in every round"],
 ["Three mistakes to avoid.", "First, expecting range five to include five. It stops at four.",
  "Second, resetting the total inside the loop.",
  "Third, indenting the final print by accident. Then it runs in every round."])
practice("What does this program print?",
 "30      (the numbers are 2, 4, 6, 8, 10)",
 ["Your turn.", "This loop uses range two, eleven, two. What does the program print?", "Pause and think.",
  "The numbers are two, four, six, eight and ten. Eleven is the stop value, so ten is included.", "Their sum is thirty."], a_at=3, qcode=["total = 0", "for n in range(2, 11, 2):", "    total += n", "print(total)"])

# ---------------- Lesson 5
section(5, "break, continue and Loop Patterns", "taking control of a loop",
 ["Lesson 5. Break, continue, and loop patterns.", "Sometimes you want to leave a loop early, or skip one round. Python has a word for each."], "Lesson 5: break, continue and loop patterns")
code("break: leave the loop early", ["The word break ends a loop immediately.",
 "This loop is allowed to run for up to ten epochs.",
 "In each one, we calculate a loss. Here it is simply one divided by the epoch number, so it shrinks over time.",
 "As soon as the loss falls below zero point three, we print a message, and break.",
 "That happens at epoch four, where the loss is zero point two five. Epochs five to ten never run. In machine learning, this idea is called early stopping."],
 ["for epoch in range(1, 11):", "    loss = 1 / epoch", "    if loss < 0.3:", '        print("Stopping at epoch", epoch)', "        break", 'print("Loss:", loss)'], ["Stopping at epoch 4", "Loss: 0.25"],
 [None, {"hl": [0], "note": "Up to 10 epochs"}, {"hl": [1], "note": "loss: 1.0, 0.5, 0.33, 0.25, ..."}, {"hl": [2, 3, 4], "out": 1}, {"hl": [5], "out": 2, "note": "break jumps to the first line after the loop"}], ch="break", csc=0.64)
code("continue: skip one round", ["The word continue does something gentler. It skips the rest of the current round, and moves on to the next one.",
 "This loop visits the numbers one to five.",
 "When the number is even, that is, when the remainder after dividing by two is zero, we continue. The print is skipped for that round.",
 "So only the odd numbers are printed: one, three and five.",
 "Continue is useful for skipping bad data: an empty line, or a missing value."],
 ["for n in range(1, 6):", "    if n % 2 == 0:", "        continue", "    print(n)"], ["1", "3", "5"],
 [None, {"hl": [0]}, {"hl": [1, 2], "note": "Even number: skip to the next round"}, {"hl": [3], "out": 3}, {"note": "continue skips one round; break ends the whole loop"}], ch="continue", csc=0.6)
code("A loop inside a loop", ["A loop can contain another loop. This is called nesting.",
 "The outer loop counts epochs: one and two.",
 "For each epoch, the inner loop runs completely: batch one, two and three.",
 "So the print runs two times three: six times.",
 "This is the real shape of a training loop. For every epoch, the model works through every batch of data."],
 ["for epoch in range(1, 3):", "    for batch in range(1, 4):", '        print(f"epoch {epoch}, batch {batch}")'], ["epoch 1, batch 1", "epoch 1, batch 2", "epoch 1, batch 3", "epoch 2, batch 1", "epoch 2, batch 2", "epoch 2, batch 3"],
 [None, {"hl": [0], "note": "Outer loop: epochs 1, 2"}, {"hl": [1], "out": 3, "note": "Inner loop: runs fully for each epoch"}, {"hl": [2], "out": 6, "note": "2 × 3 = 6 prints"}, {"note": "For every epoch, every batch"}], ch="Nested loops", csc=0.62)
code("Remembering the best so far", ["One more pattern: finding the best value seen so far.",
 "We start with a best score of zero.",
 "For each epoch, we get an accuracy. Here a made-up formula gives scores that rise, and then fall.",
 "If this accuracy beats the best so far, we store it, and we remember which epoch it came from.",
 "The scores are forty-two, seventy-two, ninety, ninety-six, and ninety. So the best is ninety-six, at epoch four. Real training code does exactly this, to keep the best version of a model."],
 ["best = 0", "best_epoch = 0", "for epoch in range(1, 6):", "    acc = epoch * (8 - epoch) * 6", "    if acc > best:", "        best = acc", "        best_epoch = epoch", "print(best, best_epoch)"], ["96 4"],
 [None, {"hl": [0, 1]}, {"hl": [2, 3], "note": "acc: 42, 72, 90, 96, 90"}, {"hl": [4, 5, 6], "note": "A new best: store it, and where it happened"}, {"hl": [7], "out": 1}], ch="Best so far", csc=0.52)
worked(5, "early stopping", "A loss starts at 0.9 and falls by 0.2 in every epoch.", "Training may run for up to 8 epochs,\nbut it stops as soon as the loss is below 0.2.\nAt which epoch does it stop?",
 ["Let's work through an example. A loss starts at zero point nine, and falls by zero point two in every epoch.", "Training may run for up to eight epochs, but it stops as soon as the loss is below zero point two. At which epoch does it stop?"])
code("The program", ["Here is the program.",
 "The for loop allows up to eight epochs.",
 "Each epoch subtracts zero point two from the loss. We round to one decimal place, to keep the floats tidy.",
 "If the loss is below zero point two, we break.",
 "After the loop, we print the epoch and the loss."],
 ["loss = 0.9", "for epoch in range(1, 9):", "    loss = round(loss - 0.2, 1)", "    if loss < 0.2:", "        break", "print(epoch, loss)"], ["4 0.1"],
 [None, {"hl": [1]}, {"hl": [2]}, {"hl": [3, 4]}, {"hl": [5], "out": 1}], ch="The program", csc=0.56)
add("table", ["Let's trace it.",
 "Epoch one. The loss becomes zero point seven. Is that below zero point two? No.",
 "Epoch two. Zero point five. No.",
 "Epoch three. Zero point three. No.",
 "Epoch four. Zero point one. Yes. Break.",
 "The loop ends at once. The variable epoch keeps its last value, four, so the program prints four, and zero point one."],
 ch="Step by step", head="Step by step: the trace table", cols=["epoch", "loss", "loss < 0.2 ?", "Action"], widths=[2.4, 2.4, 3.4, 3.8],
 rows=[["1", "0.7", "False", "next round"], ["2", "0.5", "False", "next round"], ["3", "0.3", "False", "next round"], ["4", "0.1", "True", "break"], ["After the loop", "0.1", "", "prints 4 0.1"]])
tips(["Result: training stops at epoch 4, with a loss of 0.1", "Tip: after a break, the loop variable keeps its last value", "Tip: a for loop with a break gives you a limit and an early exit"],
 ["The result: training stops at epoch four, with a loss of zero point one.",
  "A tip. After a break, the loop variable keeps its last value. That is how we know where the loop stopped.",
  "Another tip. A for loop with a break gives you both a safety limit, and an early exit."])
mistakes(["Confusing break (end the loop) with continue (skip one round)", "Putting break outside the if, so the loop ends in round one", "Forgetting that break only leaves the innermost loop"],
 ["Three mistakes to avoid.", "First, confusing break with continue. Break ends the loop. Continue skips one round.",
  "Second, putting break outside the if. Then the loop always ends in its first round.",
  "Third, forgetting that inside nested loops, break only leaves the innermost loop."])
practice("Which numbers does this program print?",
 "1  2  4  5      (3 is skipped, and the loop ends when n reaches 6)",
 ["Your turn.", "This loop skips with continue when n is three, and breaks when n is six. Which numbers are printed?", "Pause and trace it.",
  "It prints one, two, four and five.", "Three is skipped, and the loop ends completely when n reaches six."], a_at=3, qcode=["for n in range(1, 10):", "    if n == 3:", "        continue", "    if n == 6:", "        break", "    print(n)"])

# ---------------- Capstone
add("section", ["Now let's put Unit 2 together with one complete program.", "It uses everything from this unit: comparisons, if, el if and else, a for loop with range, and break."],
 ch="Putting Unit 2 together: a training loop", tag="Putting Unit 2 together", color="#ffd166", title="A Training Loop", sub="one complete program with early stopping")
add("flow", ["Here is the problem. We want to simulate the training of a model. The user chooses a target loss, and a maximum number of epochs.",
 "In every epoch, the loss shrinks by thirty percent. The program prints a log line for each epoch, with a label: high, medium or low.",
 "It stops as soon as the target is reached, or when the epochs run out.",
 "We'll plan it in four steps. Read the settings. Loop over the epochs.",
 "Label and print each one. And stop early when the target is reached."],
 ch="The problem", head="The problem: simulate a training run", steps=["1. Read the\nsettings", "2. Loop over\nthe epochs", "3. Label and\nprint", "4. Stop early\nat the target"], note="Target loss and maximum epochs  →  a training log")
code("Steps 1 and 2: settings and the loop", ["Steps one and two.",
 "We read the target as a float, and the maximum number of epochs as an int, exactly as in Unit 1.",
 "The loss starts at two point zero.",
 "The for loop counts the epochs. We want them numbered from one, so the range runs from one, to the maximum plus one. Remember: the stop value is not included.",
 "Inside the loop, the first job is to update the loss. Multiplying by zero point seven removes thirty percent."],
 ['target = float(input("Target loss: "))', 'max_epochs = int(input("Max epochs: "))', "loss = 2.0", "for epoch in range(1, max_epochs + 1):", "    loss = loss * 0.7"], [],
 [None, {"hl": [0, 1]}, {"hl": [2]}, {"hl": [3], "note": "range(1, max_epochs + 1): epochs 1 to max_epochs"}, {"hl": [4], "note": "× 0.7 removes 30%"}], ch="Steps 1 and 2: settings and the loop", run=False, csc=0.5)
code("Step 3: label and print", ["Step three happens inside the loop, so every line here is indented once.",
 "An if, el if, else chain chooses the label. Above one is high.",
 "Above zero point five is medium.",
 "Anything else is low.",
 "Then one f string prints the log line: the epoch, the loss with three decimal places, and the label."],
 ["    if loss > 1:", '        level = "high"', "    elif loss > 0.5:", '        level = "medium"', "    else:", '        level = "low"', '    print(f"Epoch {epoch}: {loss:.3f} ({level})")'], [],
 [None, {"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4, 5]}, {"hl": [6], "note": ":.3f shows three decimal places"}], ch="Step 3: label and print", run=False, csc=0.5)
code("Step 4: stop early", ["Step four is still inside the loop.",
 "If the loss is less than or equal to the target, we break. That is early stopping.",
 "The last line is not indented, so it runs once, after the loop.",
 "It reports how many epochs were used. This works whether the loop ended by a break, or simply ran out of epochs."],
 ["    if loss <= target:", "        break", 'print(f"Finished after {epoch} epochs")'], [],
 [None, {"hl": [0, 1], "note": "Early stopping"}, {"hl": [2], "note": "Not indented: runs once, after the loop"}, None], ch="Step 4: stop early", run=False, csc=0.56)
code("The complete program, running", ["Here is the complete program, and a real run.",
 "The user asks for a target loss of zero point five, and at most ten epochs.",
 "The loss falls to one point four, which is high. Then zero point nine eight, and zero point six eight six, both medium.",
 "At epoch four, it reaches zero point four eight. That is low, and it is below the target, so the loop breaks.",
 "Epochs five to ten never run. Fifteen lines of Python, and you have written the skeleton of a real training loop."],
 ['target = float(input("Target loss: "))', 'max_epochs = int(input("Max epochs: "))', "loss = 2.0", "for epoch in range(1, max_epochs + 1):", "    loss = loss * 0.7", "    if loss > 1:", '        level = "high"', "    elif loss > 0.5:", '        level = "medium"', "    else:", '        level = "low"', '    print(f"Epoch {epoch}: {loss:.3f} ({level})")', "    if loss <= target:", "        break", 'print(f"Finished after {epoch} epochs")'],
 ["Target loss: 0.5", "Max epochs: 10", "Epoch 1: 1.400 (high)", "Epoch 2: 0.980 (medium)", "Epoch 3: 0.686 (medium)", "Epoch 4: 0.480 (low)", "Finished after 4 epochs"],
 [None, {"hl": [0, 1], "out": 2}, {"hl": [4, 5, 6, 7, 8, 9, 10, 11], "out": 5}, {"hl": [12, 13], "out": 6}, {"hl": [14], "out": 7}], ch="The complete program", stdin=["0.5", "10"], csc=0.42, side=True, y=-0.62, maxh=5.35)
add("bullets", ["Compare this with real training code.",
 "A real program also loops over epochs, with a for loop and range.",
 "In each epoch, it measures the loss. The difference is that a real loss comes from testing the model on data, not from a formula.",
 "It prints a log line, so that a person can watch the progress.",
 "And it stops early when the result is good enough, or when it stops improving. You will write that real loop in the last unit of this course."],
 ch="The same pattern in real AI code", head="The same pattern in real AI code",
 items=["for epoch in range(...): the outer loop", "Measure the loss in every epoch", "Print a log line to watch progress", "Stop early when the result is good enough"])
add("table", ["Here are the key terms from this unit.",
 "A condition is an expression that is True or False.",
 "An if statement runs a block of code only when its condition is True.",
 "A loop repeats a block of code. One round is an iteration.",
 "Range produces a sequence of numbers for a for loop.",
 "And break ends a loop, while continue skips to the next round."],
 ch="Key terms from Unit 2", head="Key terms from Unit 2", cols=["Term", "Meaning"], widths=[3.4, 8.8],
 rows=[["Condition", "An expression that is True or False"], ["if / elif / else", "Choose one block of code to run"], ["while loop", "Repeats while a condition is True"], ["for loop", "Repeats once for each item of a sequence"], ["range()", "Produces numbers; the stop value is not included"], ["break / continue", "End the loop / skip to the next round"]])
add("bullets", ["Here is Unit 2 in four lines.",
 "Comparisons give True or False, and the words and, or and not combine them.",
 "If, el if and else choose one path. Indentation shows which lines belong to it.",
 "A while loop repeats until a condition changes. A for loop repeats over a range or a sequence.",
 "And break and continue give you control inside a loop."],
 ch="Unit 2 in four lines", head="Unit 2 in four lines",
 items=["Comparisons give True or False; and, or, not combine them", "if / elif / else choose a path; indentation marks the body", "while repeats until a condition changes; for repeats over a sequence", "break ends a loop; continue skips one round"])
practice("Run the training program with a target of 0.1 and a maximum of 5 epochs.\nWhat is the last line of output, and why?",
 "Finished after 5 epochs\nThe loss only falls to 0.336, so break never runs: the loop uses up its range.",
 ["One last question for you.", "Run the training program with a target of zero point one, and a maximum of five epochs. What is the last line of output, and why?",
  "Pause and think.", "It prints, Finished after five epochs.", "After five epochs, the loss has only fallen to about zero point three four. The target is never reached, so break never runs, and the loop simply uses up its range."], a_at=3)
add("outro", ["That's Unit 2. Your programs can now decide, and repeat.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next up is Unit 3: lists and dictionaries."], next="Unit 3: Lists and Dictionaries")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
