from py_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="py_ai_u3", course=COURSE, unit_no=3, unit="Lists and Dictionaries", units=UNITS,
 title="Python for AI, Unit 3: Lists, Dictionaries, Loops over Data and Word Counts for Beginners",
 summary="Learn the two data structures that hold almost all data in Python AI code. See how lists store values in order, how to index, slice, change, sort and loop over them, how list comprehensions build new lists, how dictionaries look values up by key, and how to count with a dictionary. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program that turns text into numbers, the first step of every language model. Every program shown has been run, and its real output is on screen.",
 prev="Python Programming for AI, Unit 2: Decisions and Loops", next="Python Programming for AI, Unit 4: Functions and Modules",
 tags="python for AI, python lists, python dictionaries, python list comprehension, python enumerate, python append, python for beginners, word count python, vocabulary, tokenizer, learn python, Sigma AI Academy",
 hashtags="#Python #AI #LearnPython",
 thumb=("PYTHON FOR AI  ·  UNIT 3", "LISTS AND", "DICTIONARIES", "index, append, keys, counting"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Python Programming for AI, Unit 3: Lists and Dictionaries.",
 "So far, each variable has held one value. But A I works on data: thousands of scores, labels and words. In this unit, you'll learn the two structures that hold them.",
 "First, lists: many values, kept in order.",
 "Then the tools that change, measure and sort a list.",
 "You'll loop over lists, and build new lists from old ones.",
 "You'll meet dictionaries, which look a value up by its name.",
 "And you'll loop over dictionaries, and use them to count.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 3: Lists and Dictionaries",
 topics=["1  Lists", "2  Changing and measuring lists", "3  Looping over lists", "4  Dictionaries", "5  Looping and counting with dictionaries"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Lists", "many values, kept in order",
 ["Lesson 1. Lists.", "A list is a single variable that holds many values, in a fixed order. A dataset, a set of predictions, the losses from a training run: in Python, each of these starts life as a list."], "Lesson 1: Lists")
code("Creating a list", ["We write a list with square brackets, and commas between the items.",
 "This list holds three scores.",
 "This one holds three strings. A list can hold values of any type.",
 "Printing a list shows all of it, brackets included.",
 "The len function gives the number of items. Labels has three.",
 "And a pair of empty brackets makes an empty list, with a length of zero. That is how most lists begin."],
 ["scores = [0.72, 0.85, 0.91]", 'labels = ["cat", "dog", "bird"]', "print(scores)", "print(len(labels))", "empty = []", "print(len(empty))"], ["[0.72, 0.85, 0.91]", "3", "0"],
 [{"note": "Square brackets, commas between the items"}, {"hl": [0]}, {"hl": [1], "note": "A list can hold any type"}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4, 5], "out": 3, "note": "[] is an empty list"}], ch="Creating a list")
code("Indexing and slicing", ["You reach the items of a list exactly as you reached the characters of a string in Unit 1. Each item has an index, and the first index is zero.",
 "Index zero is the first item: cat.",
 "Index minus one is the last item: fish.",
 "A slice gives a new, smaller list. One colon three means: from index one, up to but not including index three. Dog and bird.",
 "Leave out the start, and the slice begins at the beginning. Colon two gives the first two items."],
 ['labels = ["cat", "dog", "bird", "fish"]', "print(labels[0])", "print(labels[-1])", "print(labels[1:3])", "print(labels[:2])"], ["cat", "fish", "['dog', 'bird']", "['cat', 'dog']"],
 [{"hl": [0], "note": "cat=0   dog=1   bird=2   fish=3"}, {"hl": [1], "out": 1}, {"hl": [2], "out": 2, "note": "-1 is the last item"}, {"hl": [3], "out": 3, "note": "[1:3] stops before index 3"}, {"hl": [4], "out": 4, "note": "[:2] means the first two items"}], ch="Indexing and slicing", csc=0.66)
code("Lists can change", ["Here is the big difference between a list and a string. A list can be changed after it is created.",
 "We assign to an index, and the item at that position is replaced. The first score is now zero point eight.",
 "The list is still the same list. Only one item is different.",
 "Try the same thing with a string, and Python refuses, with a type error. Strings cannot be changed in place. The technical words are mutable, for lists, and immutable, for strings."],
 ["scores = [0.72, 0.85, 0.91]", "scores[0] = 0.8", "print(scores)", 'word = "cat"', 'word[0] = "b"'], ["[0.8, 0.85, 0.91]", "TypeError: 'str' object does not support item assignment"],
 [None, {"hl": [1], "note": "Assign to an index to replace an item"}, {"hl": [2], "out": 1}, {"hl": [3, 4], "out": 2, "note": "Lists are mutable; strings are immutable"}], ch="Lists can change", err=True, csc=0.5, stack=True)
code("An index that does not exist", ["What if you ask for an index that is not there?",
 "This list has three items, so its indexes are zero, one and two.",
 "Asking for index three gives an index error: list index out of range.",
 "Remember this message. You will see it often, and the cause is nearly always the same: the last index is the length minus one."],
 ['labels = ["cat", "dog", "bird"]', "print(labels[3])"], ["IndexError: list index out of range"],
 [None, {"hl": [0], "note": "Three items: indexes 0, 1, 2"}, {"hl": [1], "out": 1}, {"note": "The last index is  len(labels) - 1"}], ch="IndexError", err=True, csc=0.56, stack=True)
worked(1, "read a training history", "losses = [0.9, 0.7, 0.6, 0.5, 0.45]", "Find the first loss, the latest loss, the three most\nrecent losses, and the total improvement.",
 ["Let's work through an example. A training run recorded five losses, one for each epoch.", "Let's find the first loss, the latest loss, the three most recent losses, and the total improvement."])
code("The program", ["Here is the program.",
 "The first loss is at index zero.",
 "The latest is at index minus one. That works however long the list is.",
 "The three most recent are a slice. Minus three colon means: start three from the end, and go to the end.",
 "The improvement is first minus latest. We round it, to keep the float tidy."],
 ["losses = [0.9, 0.7, 0.6, 0.5, 0.45]", "first = losses[0]", "latest = losses[-1]", "recent = losses[-3:]", "print(first, latest)", "print(recent)", "print(round(first - latest, 2))"], ["0.9 0.45", "[0.6, 0.5, 0.45]", "0.45"],
 [None, {"hl": [1]}, {"hl": [2], "note": "-1 works for a list of any length"}, {"hl": [3], "note": "[-3:] from three before the end, to the end"}, {"hl": [4, 5, 6], "out": 3}], ch="The program", csc=0.64)
add("table", ["Let's trace it, with the indexes written out.",
 "The list has five items, with indexes zero to four. Counting from the end, they are minus five to minus one.",
 "Index zero is zero point nine.",
 "Index minus one is zero point four five.",
 "The slice from minus three takes the items at indexes two, three and four.",
 "And zero point nine minus zero point four five is zero point four five."],
 ch="Step by step", head="Step by step: indexes from both ends", cols=["Expression", "Indexes used", "Value"], widths=[3.6, 4.0, 4.6],
 rows=[["losses", "0  1  2  3  4", "0.9  0.7  0.6  0.5  0.45"], ["losses[0]", "0", "0.9"], ["losses[-1]", "4", "0.45"], ["losses[-3:]", "2, 3, 4", "[0.6, 0.5, 0.45]"], ["first - latest", "", "0.45"]])
tips(["Result: 0.9, 0.45, [0.6, 0.5, 0.45], improvement 0.45", "Tip: use [-1] for the latest item; no need to know the length", "Tip: a slice always gives a list, even if it holds one item"],
 ["The result: a first loss of zero point nine, a latest loss of zero point four five, and an improvement of zero point four five.",
  "A tip. Use index minus one for the latest item. You do not need to know the length.",
  "Another tip. A slice always gives a list, even when it contains only one item."])
mistakes(["Using labels[len(labels)]: the last index is the length minus 1", "Using round brackets: labels(0) is a function call, not an index", "Forgetting that a slice stops before its end index"],
 ["Three mistakes to avoid.", "First, using the length as an index. The last index is the length minus one.",
  "Second, using round brackets instead of square ones. Python then thinks you are calling a function.",
  "Third, forgetting that a slice stops before its end index."])
practice("What do the three print lines show?",
 "8        [16, 32]        256",
 ["Your turn.", "A list holds five batch sizes. What do these three print lines show?", "Pause and think.",
  "Index zero is eight. The slice one colon three gives sixteen and thirty-two.", "And index minus one is two hundred and fifty-six."], a_at=3,
 qcode=["sizes = [8, 16, 32, 64, 256]", "print(sizes[0])", "print(sizes[1:3])", "print(sizes[-1])"])

# ---------------- Lesson 2
section(2, "Changing and Measuring Lists", "methods and built-in functions",
 ["Lesson 2. Changing and measuring lists.", "Lists come with methods that add and remove items, and Python has functions that measure a whole list in one step."], "Lesson 2: Changing and measuring lists")
code("append: add to the end", ["The method you will use most is append. It adds one item to the end of a list.",
 "We start with an empty list.",
 "Each append adds one loss. The list grows: one item, then two, then three.",
 "Printing shows all three, in the order they were added.",
 "This is how results are collected in A I code. Start with an empty list, and append one result in every round of a loop."],
 ["losses = []", "losses.append(0.9)", "losses.append(0.7)", "losses.append(0.6)", "print(losses)", "print(len(losses))"], ["[0.9, 0.7, 0.6]", "3"],
 [None, {"hl": [0]}, {"hl": [1, 2, 3], "note": "Each append adds one item at the end"}, {"hl": [4, 5], "out": 2}, {"note": "Empty list + append in a loop = collected results"}], ch="append")
code("insert, remove and pop", ["Three more methods change a list.",
 "Insert puts an item at a chosen index. Here, ant goes to index zero, and everything else moves along.",
 "Remove deletes the first item that equals the value you give. Dog is gone.",
 "Pop removes the last item, and hands it back to you, so that you can store it.",
 "The list now holds ant and cat, and the variable last holds bird."],
 ['labels = ["cat", "dog", "bird"]', 'labels.insert(0, "ant")', 'labels.remove("dog")', "last = labels.pop()", "print(labels)", "print(last)"], ["['ant', 'cat']", "bird"],
 [None, {"hl": [1], "note": "['ant', 'cat', 'dog', 'bird']"}, {"hl": [2], "note": "['ant', 'cat', 'bird']"}, {"hl": [3], "note": "pop removes the last item and returns it"}, {"hl": [4, 5], "out": 2}], ch="insert, remove, pop", csc=0.54)
code("Measuring a list", ["Now the functions that measure a whole list.",
 "Sum adds up all the numbers.",
 "Min and max give the smallest and the largest.",
 "There is no average function built in, but you already know how to make one: the sum divided by the length.",
 "And the word in asks whether a value is in the list. All of these are loops that Python runs for you."],
 ["scores = [72, 85, 91, 64]", "print(sum(scores))", "print(min(scores), max(scores))", "print(sum(scores) / len(scores))", "print(85 in scores)"], ["312", "64 91", "78.0", "True"],
 [None, {"hl": [1], "out": 1}, {"hl": [2], "out": 2}, {"hl": [3], "out": 3, "note": "average = sum / length"}, {"hl": [4], "out": 4, "note": "in: is the value in the list?"}], ch="sum, min, max, in", csc=0.54)
code("Sorting", ["There are two ways to sort, and the difference matters.",
 "The function sorted gives back a new, sorted list.",
 "The original list is untouched.",
 "The method sort changes the list itself, and gives nothing back. With reverse equals True, it sorts from largest to smallest.",
 "So use sorted when you still need the original order, and sort when you do not."],
 ["scores = [72, 85, 91, 64]", "print(sorted(scores))", "print(scores)", "scores.sort(reverse=True)", "print(scores)"], ["[64, 72, 85, 91]", "[72, 85, 91, 64]", "[91, 85, 72, 64]"],
 [None, {"hl": [1], "out": 1, "note": "sorted(list) returns a new list"}, {"hl": [2], "out": 2, "note": "The original is unchanged"}, {"hl": [3, 4], "out": 3, "note": "list.sort() changes the list itself"}, None], ch="sorted() and sort()", csc=0.56)
code("Two names, one list", ["Here is a surprise that catches every beginner.",
 "This line does not copy the list. It gives the same list a second name.",
 "So when we append through b, the list called a changes too. There is only one list.",
 "To get a real, separate copy, use the copy method.",
 "Now appending to c leaves a alone. Keep this in mind whenever you pass data around: a second name is not a second list."],
 ["a = [1, 2, 3]", "b = a", "b.append(4)", "print(a)", "c = a.copy()", "c.append(5)", "print(a)"], ["[1, 2, 3, 4]", "[1, 2, 3, 4]"],
 [None, {"hl": [1], "note": "b is a second name for the same list"}, {"hl": [2, 3], "out": 1}, {"hl": [4], "note": "copy() makes a separate list"}, {"hl": [5, 6], "out": 2, "note": "a is unchanged this time"}], ch="Names and copies", csc=0.58)
worked(2, "record a training run", "A loss starts at 1.0 and halves in each of 4 epochs.", "Store the loss after every epoch in a list.\nThen print the list, and its smallest value.",
 ["Let's work through an example. A loss starts at one point zero, and halves in each of four epochs.", "We'll store the loss after every epoch in a list. Then we'll print the list, and its smallest value."])
code("The program", ["Here is the program.",
 "We create an empty list before the loop, and set the starting loss.",
 "The loop runs four times.",
 "Each round halves the loss, and appends the new value to the list.",
 "After the loop, we print the history, and its minimum."],
 ["losses = []", "loss = 1.0", "for epoch in range(4):", "    loss = loss / 2", "    losses.append(loss)", "print(losses)", "print(min(losses))"], ["[0.5, 0.25, 0.125, 0.0625]", "0.0625"],
 [None, {"hl": [0, 1]}, {"hl": [2]}, {"hl": [3, 4]}, {"hl": [5, 6], "out": 2}], ch="The program", csc=0.66)
add("table", ["Let's trace the loop. One row for each round.",
 "Round one. The loss becomes zero point five, and the list has one item.",
 "Round two. Zero point two five is appended.",
 "Round three. Zero point one two five.",
 "Round four. Zero point zero six two five. The list now has four items, and the smallest is the last one."],
 ch="Step by step", head="Step by step: the trace table", cols=["Round", "loss", "losses after append"], widths=[2.2, 2.6, 7.4],
 rows=[["1", "0.5", "[0.5]"], ["2", "0.25", "[0.5, 0.25]"], ["3", "0.125", "[0.5, 0.25, 0.125]"], ["4", "0.0625", "[0.5, 0.25, 0.125, 0.0625]"]])
tips(["Result: four losses, with a minimum of 0.0625", "Tip: create the empty list before the loop, not inside it", "Tip: a list of losses is exactly what a training chart is drawn from"],
 ["The result: a list of four losses, with a minimum of zero point zero six two five.",
  "A tip. Create the empty list before the loop. Inside the loop, it would be emptied in every round.",
  "Another tip. A list like this is exactly what a training chart is drawn from."])
mistakes(["Writing  losses = losses.append(x) : append returns nothing", "Writing  scores = scores.sort() : sort returns nothing too", "Expecting  b = a  to make a copy"],
 ["Three mistakes to avoid.", "First, storing the result of append. Append changes the list, and returns nothing, so your list is replaced by the empty value, None.",
  "Second, the same mistake with sort.",
  "Third, expecting b equals a to make a copy."])
practice("What does this program print?",
 "[5, 4, 2]      (1 is removed, the appended 3 is popped, and the rest is sorted in reverse)",
 ["Your turn.", "We append, remove, and then sort in reverse. What does this program print?", "Pause and trace it.",
  "After append, the list is four, one, five, two, three. Removing one, and popping the last item, leaves four, five, two.", "Sorted in reverse, that is five, four, two."], a_at=3,
 qcode=["nums = [4, 1, 5, 2]", "nums.append(3)", "nums.remove(1)", "nums.pop()", "nums.sort(reverse=True)", "print(nums)"])

# ---------------- Lesson 3
section(3, "Looping over Lists", "doing something with every item",
 ["Lesson 3. Looping over lists.", "A list and a for loop belong together. The loop visits every item, and you decide what to do with it."], "Lesson 3: Looping over lists")
code("for each item in a list", ["In Unit 2, a for loop visited the numbers of a range, or the characters of a string. It visits the items of a list in just the same way.",
 "Read it as: for each label, in labels.",
 "The body runs once for each item, and the variable label holds that item.",
 "So we get each label in capitals, in order.",
 "Notice the names. The list has a plural name, and the loop variable has the singular. It makes the code read like a sentence."],
 ['labels = ["cat", "dog", "bird"]', "for label in labels:", "    print(label.upper())"], ["CAT", "DOG", "BIRD"],
 [None, {"hl": [1], "note": "for each label in labels"}, {"hl": [2]}, {"hl": [2], "out": 3}, {"note": "Plural name for the list, singular for the item"}], ch="for item in list", csc=0.6)
code("enumerate: the index and the item", ["Sometimes you need the position as well as the item. The function enumerate gives you both.",
 "The loop now has two variables. The first receives the index, and the second receives the item.",
 "So each round prints a number and a label, starting from zero.",
 "In A I, this is how you report which example went wrong: example number seven was a dog, but the model said cat."],
 ['labels = ["cat", "dog", "bird"]', "for i, label in enumerate(labels):", "    print(i, label)"], ["0 cat", "1 dog", "2 bird"],
 [None, {"hl": [1], "note": "Two variables: the index, then the item"}, {"hl": [2], "out": 3}, None], ch="enumerate", csc=0.58)
code("Building a new list: filtering", ["Very often, a loop builds a new list from an old one. First, filtering: keeping only some of the items.",
 "We start with an empty list called passed.",
 "The loop looks at each score.",
 "If the score is at least zero point six, we append it to the new list.",
 "Two of the four scores pass. It is the accumulator pattern from Unit 2, with a list in place of a total."],
 ["scores = [0.92, 0.41, 0.77, 0.58]", "passed = []", "for s in scores:", "    if s >= 0.6:", "        passed.append(s)", "print(passed)"], ["[0.92, 0.77]"],
 [None, {"hl": [1]}, {"hl": [2]}, {"hl": [3, 4], "note": "Keep it only if it passes the test"}, {"hl": [5], "out": 1, "note": "Empty list + loop + if + append"}], ch="Filtering a list", csc=0.56)
code("List comprehensions", ["This pattern is so common that Python has a short form for it, called a list comprehension. It builds a list in one line.",
 "Read it from the middle. For each p in pixels, calculate p divided by two hundred and fifty-five. Collect the results in a new list.",
 "Images store brightness as numbers from zero to two hundred and fifty-five. Dividing by two hundred and fifty-five scales them to between zero and one, which is what neural networks prefer.",
 "A comprehension can also filter, with an if at the end. This keeps only the pixels brighter than one hundred.",
 "You will see comprehensions everywhere in A I code. For now, it is enough to be able to read them."],
 ["pixels = [0, 51, 102, 255]", "scaled = [p / 255 for p in pixels]", "print(scaled)", "bright = [p for p in pixels if p > 100]", "print(bright)"], ["[0.0, 0.2, 0.4, 1.0]", "[102, 255]"],
 [None, {"hl": [1], "note": "[ expression  for item in list ]"}, {"hl": [2], "out": 1, "note": "Pixels scaled from 0-255 to 0-1"}, {"hl": [3, 4], "out": 2, "note": "[ item  for item in list  if condition ]"}, None], ch="List comprehensions", csc=0.56)
code("split: from text to a list", ["One string method gives you a list, and A I uses it all the time.",
 "Split cuts a string into words, wherever there is a space, and returns them as a list.",
 "The sentence becomes a list of three strings.",
 "And now everything you know about lists works on text. We can count the words, or take the last one. Cutting text into pieces is the first thing every language model does."],
 ['sentence = "the cat sat"', "words = sentence.split()", "print(words)", "print(len(words), words[-1])"], ["['the', 'cat', 'sat']", "3 sat"],
 [None, {"hl": [1], "note": "split() cuts the string at the spaces"}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2, "note": "Text is now a list: count it, index it, loop over it"}], ch="split()", csc=0.58)
worked(3, "score a classifier", "A classifier made four predictions.\nWe also have the four correct answers.", "How many predictions are correct, and what is the accuracy?",
 ["Let's work through an example. A classifier made four predictions, and we have the four correct answers.", "How many predictions are correct, and what is the accuracy?"])
code("The program", ["Here is the program.",
 "We have two lists of the same length, so we need to look at the same position in both. For that, we loop over the indexes: range of the length.",
 "When the prediction and the answer at index i are equal, we count one more.",
 "Then we print the count, and the accuracy as a percentage."],
 ['predictions = ["cat", "dog", "cat", "bird"]', 'answers = ["cat", "dog", "dog", "bird"]', "correct = 0", "for i in range(len(answers)):", "    if predictions[i] == answers[i]:", "        correct += 1", 'print(f"{correct} of {len(answers)}: {correct / len(answers):.0%}")'], ["3 of 4: 75%"],
 [None, {"hl": [3], "note": "range(len(answers)) gives the indexes 0, 1, 2, 3"}, {"hl": [4, 5]}, {"hl": [6], "out": 1}], ch="The program", csc=0.44, stack=True)
add("table", ["Let's trace it. One row for each index.",
 "Index zero. Cat and cat. Equal, so correct becomes one.",
 "Index one. Dog and dog. Correct becomes two.",
 "Index two. The model said cat, but the answer is dog. Not equal, so the count stays at two.",
 "Index three. Bird and bird. Correct becomes three.",
 "Three out of four is seventy-five percent."],
 ch="Step by step", head="Step by step: the trace table", cols=["i", "predictions[i]", "answers[i]", "Equal?", "correct"], widths=[1.4, 3.2, 3.0, 2.2, 2.2],
 rows=[["0", "cat", "cat", "True", "1"], ["1", "dog", "dog", "True", "2"], ["2", "cat", "dog", "False", "2"], ["3", "bird", "bird", "True", "3"], ["", "Accuracy", "", "3 / 4", "75%"]])
tips(["Result: 3 of 4 correct, an accuracy of 75%", "Tip: loop over items when you have one list; over indexes when you have two", "Tip: this loop is how accuracy is really measured"],
 ["The result: three of four correct, an accuracy of seventy-five percent.",
  "A tip. Loop over the items when you have one list. Loop over the indexes when you need the same position in two lists.",
  "Another tip. This small loop is how accuracy is really measured: compare each prediction with its answer, and count."])
mistakes(["Adding or removing items from a list while looping over it", "Writing  for i in len(scores) : you need range(len(scores))", "Mixing up the index i with the item scores[i]"],
 ["Three mistakes to avoid.", "First, adding or removing items from a list while you are looping over it. Build a new list instead.",
  "Second, looping over the length itself. A number is not a sequence. You need range of the length.",
  "Third, mixing up the index with the item at that index."])
practice("What does this program print?",
 "[20, 40]      (each number is doubled, and only results above 15 are kept)",
 ["Your turn.", "This loop doubles each number, and keeps the result only if it is above fifteen. What does it print?", "Pause and trace it.",
  "Five doubles to ten, which is not kept. Ten doubles to twenty, and twenty doubles to forty.", "So it prints a list containing twenty and forty."], a_at=3,
 qcode=["nums = [5, 10, 20]", "big = []", "for n in nums:", "    if n * 2 > 15:", "        big.append(n * 2)", "print(big)"])

# ---------------- Lesson 4
section(4, "Dictionaries", "looking a value up by its name",
 ["Lesson 4. Dictionaries.", "A list finds a value by its position. A dictionary finds a value by a name, called a key. It works like a real dictionary: you look up a word, and you get its meaning."], "Lesson 4: Dictionaries")
code("Creating a dictionary", ["We write a dictionary with curly brackets. Each entry is a pair: a key, a colon, and a value.",
 "This dictionary describes a model. It has three keys: name, layers and accuracy. It is common to write one pair on each line.",
 "To get a value, we put its key in square brackets. The name is cat detector.",
 "The accuracy is zero point eight seven.",
 "And the length is the number of pairs: three."],
 ["model = {", '    "name": "cat detector",', '    "layers": 12,', '    "accuracy": 0.87,', "}", 'print(model["name"])', 'print(model["accuracy"])', "print(len(model))"], ["cat detector", "0.87", "3"],
 [{"note": "{ key: value,  key: value }"}, {"hl": [1, 2, 3]}, {"hl": [5], "out": 1, "note": "Look a value up with its key"}, {"hl": [6], "out": 2}, {"hl": [7], "out": 3}], ch="Creating a dictionary", csc=0.54)
add("compare", ["So when do you use which?",
 "Use a list for a sequence of similar things, where the order matters.",
 "You reach an item by its position, a number.",
 "Scores, losses, words in a sentence.",
 "Use a dictionary for named pieces of information.",
 "You reach a value by its key, usually a string.",
 "The settings of a model, the count for each word, the name for each class number."],
 ch="List or dictionary?", head="List or dictionary?",
 left=dict(title="List  [ ]", items=["A sequence of similar items", "Reached by position: scores[0]", "Scores, losses, words"]),
 right=dict(title="Dictionary  { }", items=["Named pieces of information", 'Reached by key: model["name"]', "Settings, counts, lookups"]))
code("Adding and changing entries", ["A dictionary can change, just as a list can.",
 "Assign to a key that does not exist yet, and a new pair is added.",
 "Assign to a key that does exist, and its value is replaced. Each key can appear only once.",
 "Printing shows all the pairs. The model now has three keys, and sixteen layers."],
 ['model = {"name": "cat detector", "layers": 12}', 'model["accuracy"] = 0.87', 'model["layers"] = 16', "print(model)"], ["{'name': 'cat detector', 'layers': 16, 'accuracy': 0.87}"],
 [None, {"hl": [1], "note": "A new key: the pair is added"}, {"hl": [2], "note": "An existing key: the value is replaced"}, {"hl": [3], "out": 1}], ch="Adding and changing entries", csc=0.5, stack=True)
code("When a key is missing", ["What happens when you ask for a key that is not there?",
 "First, you can check. The word in asks whether a key is in the dictionary. Cat is. Bird is not.",
 "The get method looks a key up safely. If the key is missing, it gives back the special value None, instead of an error.",
 "You can also give get a second value, to use as the default.",
 "But square brackets with a missing key stop the program, with a key error."],
 ['ids = {"cat": 0, "dog": 1}', 'print("cat" in ids, "bird" in ids)', 'print(ids.get("bird"))', 'print(ids.get("bird", -1))', 'print(ids["bird"])'], ["True False", "None", "-1", "KeyError: 'bird'"],
 [None, {"hl": [1], "out": 1, "note": "in checks the keys"}, {"hl": [2], "out": 2, "note": "get: no error when the key is missing"}, {"hl": [3], "out": 3, "note": "get(key, default)"}, {"hl": [4], "out": 4}], ch="Missing keys and get()", err=True, csc=0.64)
worked(4, "from class numbers to names", "Model outputs:  [2, 0, 1, 0]", "0 means cat, 1 means dog, 2 means bird.\nConvert the outputs into a list of names.",
 ["Let's work through an example. A classifier does not output words. It outputs class numbers: here, two, zero, one, zero.", "Zero means cat, one means dog, and two means bird. Let's convert the outputs into a list of names."])
code("The program", ["Here is the program.",
 "The dictionary holds the lookup. Notice that the keys are numbers this time. Keys do not have to be strings.",
 "We start an empty list for the names.",
 "For each number in the outputs, we look up its name, and append it.",
 "The result is bird, cat, dog, cat."],
 ['names = {0: "cat", 1: "dog", 2: "bird"}', "outputs = [2, 0, 1, 0]", "labels = []", "for n in outputs:", "    labels.append(names[n])", "print(labels)"], ["['bird', 'cat', 'dog', 'cat']"],
 [None, {"hl": [0], "note": "Keys can be numbers too"}, {"hl": [2]}, {"hl": [3, 4]}, {"hl": [5], "out": 1}], ch="The program", csc=0.5, stack=True)
add("table", ["Let's trace the loop.",
 "The first output is two. Names of two is bird.",
 "The second is zero. That is cat.",
 "The third is one: dog.",
 "And the fourth is zero again: cat. The same key can be looked up as often as you like."],
 ch="Step by step", head="Step by step: the trace table", cols=["n", "names[n]", "labels after append"], widths=[1.8, 3.0, 7.4],
 rows=[["2", "bird", "['bird']"], ["0", "cat", "['bird', 'cat']"], ["1", "dog", "['bird', 'cat', 'dog']"], ["0", "cat", "['bird', 'cat', 'dog', 'cat']"]])
tips(["Result: ['bird', 'cat', 'dog', 'cat']", "Tip: a dictionary replaces a long if / elif chain", "Tip: every classifier ships with a lookup like this one"],
 ["The result: bird, cat, dog, cat.",
  "A tip. A dictionary can replace a long if, el if chain. One lookup instead of many comparisons.",
  "Another tip. Every real classifier comes with a lookup like this, from class numbers to names."])
mistakes(['Asking for a missing key with [ ]: use in or get() first', 'Forgetting the quotation marks: model[name] looks for a variable called name', "Expecting two entries with the same key: the second replaces the first"],
 ["Three mistakes to avoid.", "First, asking for a missing key with square brackets. Check with in, or use get.",
  "Second, forgetting the quotation marks around a string key. Python then looks for a variable with that name.",
  "Third, expecting two entries with the same key. The second replaces the first."])
practice("What does this program print?",
 "3 64      (epochs is added, and batch is replaced)",
 ["Your turn.", "We create a dictionary of settings, and then assign to two keys. What does the program print?", "Pause and think.",
  "The key epochs is new, so a pair is added. The dictionary now has three pairs.", "The key batch exists, so its value is replaced by sixty-four."], a_at=3,
 qcode=['config = {"batch": 32, "lr": 0.01}', 'config["epochs"] = 10', 'config["batch"] = 64', 'print(len(config), config["batch"])'])

# ---------------- Lesson 5
section(5, "Looping and Counting with Dictionaries", "from raw data to a summary",
 ["Lesson 5. Looping and counting with dictionaries.", "Dictionaries are the natural tool for summarising data: how many of each label, how often each word appears."], "Lesson 5: Looping and counting with dictionaries")
code("Looping over a dictionary", ["A for loop over a dictionary visits its keys, in the order they were added.",
 "So this loop prints cat, dog and bird.",
 "To get the key and the value together, loop over the items method. It gives a pair in each round, so the loop has two variables, just as with enumerate.",
 "Now each round has the label, and its score."],
 ['scores = {"cat": 0.9, "dog": 0.7, "bird": 0.8}', "for label in scores:", "    print(label)", "for label, score in scores.items():", "    print(label, score)"], ["cat", "dog", "bird", "cat 0.9", "dog 0.7", "bird 0.8"],
 [None, {"hl": [1, 2], "out": 3, "note": "A plain loop visits the keys"}, {"hl": [3], "note": ".items() gives the key and the value"}, {"hl": [4], "out": 6}], ch="Looping over a dictionary", csc=0.62)
code("Counting with a dictionary", ["Here is one of the most useful patterns in all of data work: counting how often each value appears.",
 "We start with an empty dictionary.",
 "For each label, we look up its current count. If the label is not there yet, get gives zero.",
 "Then we add one, and store the new count under that label.",
 "The first cat gives zero plus one. The next cat finds one, and makes it two. In the end, we have three cats, and two dogs."],
 ['labels = ["cat", "dog", "cat", "cat", "dog"]', "counts = {}", "for label in labels:", "    counts[label] = counts.get(label, 0) + 1", "print(counts)"], ["{'cat': 3, 'dog': 2}"],
 [None, {"hl": [1]}, {"hl": [2, 3], "note": "get(label, 0): the count so far, or 0"}, {"hl": [3], "note": "Add one, and store it back"}, {"hl": [4], "out": 1}], ch="Counting with a dictionary", csc=0.5)
code("The key with the largest value", ["Once you have counts, the next question is usually: which is the most common?",
 "We use the best so far pattern from Unit 2.",
 "The loop visits each label, with its count.",
 "If this count beats the best count so far, we remember the label, and the count.",
 "Bird wins, with five."],
 ['counts = {"cat": 3, "dog": 2, "bird": 5}', 'best = ""', "best_count = 0", "for label, n in counts.items():", "    if n > best_count:", "        best = label", "        best_count = n", "print(best, best_count)"], ["bird 5"],
 [None, {"hl": [1, 2], "note": "Best so far: nothing yet"}, {"hl": [3]}, {"hl": [4, 5, 6]}, {"hl": [7], "out": 1}], ch="The most common value", csc=0.6)
code("A list of dictionaries", ["Finally, the two structures work together. A dataset is very often a list of dictionaries: one dictionary for each example.",
 "Here are three film reviews. Each one has a text, and a label: positive or negative.",
 "The length of the list is the number of examples.",
 "To reach one value, use two sets of brackets. First the index of the example, then the key.",
 "And a loop with an if selects the rows we want. Here, the texts of the positive reviews."],
 ["data = [", '    {"text": "great film", "label": "pos"},', '    {"text": "bad plot", "label": "neg"},', '    {"text": "loved it", "label": "pos"},', "]", "print(len(data))", 'print(data[1]["text"])', "for row in data:", '    if row["label"] == "pos":', '        print(row["text"])'], ["3", "bad plot", "great film", "loved it"],
 [None, {"hl": [1, 2, 3], "note": "One dictionary for each example"}, {"hl": [5], "out": 1}, {"hl": [6], "out": 2, "note": "data[1] is a row; then [\"text\"] picks a value"}, {"hl": [7, 8, 9], "out": 4}], ch="A list of dictionaries", csc=0.46)
worked(5, "count the words", '"the cat saw the dog and the bird"', 'How many times does "the" appear,\nand how many different words are there?',
 ["Let's work through an example. Here is a sentence: the cat saw the dog and the bird.", "How many times does the word, the, appear? And how many different words are there?"])
code("The program", ["Here is the program.",
 "Split turns the sentence into a list of words, and the loop visits each one.",
 "For each word, we take its count so far, or zero, and add one.",
 "The count for the word, the, answers the first question.",
 "And the length of the dictionary is the number of different words, because each key appears only once."],
 ['sentence = "the cat saw the dog and the bird"', "counts = {}", "for word in sentence.split():", "    counts[word] = counts.get(word, 0) + 1", 'print(counts["the"])', "print(len(counts))"], ["3", "6"],
 [None, {"hl": [2]}, {"hl": [3]}, {"hl": [4], "out": 1}, {"hl": [5], "out": 2, "note": "Each key appears once: len counts the different words"}], ch="The program", csc=0.5)
add("table", ["Let's trace the first five words.",
 "The. It is not in the dictionary, so get gives zero. Its count becomes one.",
 "Cat. New as well. One.",
 "Saw. One.",
 "The, again. This time get finds one, so the count becomes two.",
 "Dog. One. The loop carries on like this to the end. The third, the, takes that count to three, and the dictionary finishes with six keys."],
 ch="Step by step", head="Step by step: the first five words", cols=["word", "get(word, 0)", "New count", "Keys so far"], widths=[2.2, 3.2, 2.8, 2.8],
 rows=[["the", "0", "1", "1"], ["cat", "0", "1", "2"], ["saw", "0", "1", "3"], ["the", "1", "2", "3"], ["dog", "0", "1", "4"]])
tips(['Result: "the" appears 3 times; there are 6 different words', "Tip: counts[x] = counts.get(x, 0) + 1 is worth learning by heart", "Tip: the keys of a count dictionary are the vocabulary"],
 ["The result: the word, the, appears three times, and there are six different words.",
  "A tip. The counting line is worth learning by heart. You will write it again and again.",
  "Another tip. The keys of this dictionary are the vocabulary of the text: every different word that it contains."])
mistakes(["Writing counts[word] += 1 for a word that is not there yet: a KeyError", "Creating the empty dictionary inside the loop", "Looping over a dictionary and expecting the values: you get the keys"],
 ["Three mistakes to avoid.", "First, adding one to a count that does not exist yet. That gives a key error. Use get, with a default of zero.",
  "Second, creating the empty dictionary inside the loop.",
  "Third, looping over a dictionary, and expecting the values. A plain loop gives the keys."])
practice("What does this program print?",
 "{'b': 1, 'a': 3, 'n': 2}",
 ["Your turn.", "A string is a sequence of characters, so this loop counts the letters of the word banana. What does it print?", "Pause and trace it.",
  "The letter b appears once, a three times, and n twice.", "The keys appear in the order they were first seen: b, then a, then n."], a_at=3,
 qcode=["counts = {}", 'for ch in "banana":', "    counts[ch] = counts.get(ch, 0) + 1", "print(counts)"])

# ---------------- Capstone
add("section", ["Now let's put Unit 3 together with one complete program.", "It uses everything from this unit: lists, loops over lists, dictionaries, counting, and split."],
 ch="Putting Unit 3 together: text into numbers", tag="Putting Unit 3 together", color="#ffd166", title="Turning Text into Numbers", sub="one complete program that builds a vocabulary")
add("flow", ["Here is the problem. A language model cannot read words. It can only work with numbers. So before any training, every word has to be replaced by a number.",
 "We have three short film reviews. We want to count the words, build the vocabulary, give each word an i d number, and then use those numbers to encode a new sentence.",
 "We'll plan it in four steps. Count the words.",
 "Build the vocabulary. Give each word an i d.",
 "And encode a sentence."],
 ch="The problem", head="The problem: text into numbers", steps=["1. Count\nthe words", "2. Build the\nvocabulary", "3. Give each\nword an id", "4. Encode a\nsentence"], note="Three reviews  →  a vocabulary  →  a sentence as numbers")
code("Step 1: count the words", ["Step one. Count the words, from Lesson 5.",
 "The reviews are a list of strings.",
 "We need two loops, one inside the other. The outer loop visits each review.",
 "The inner loop visits each word of that review. We make the review lower case first, so that Good with a capital, and good without, count as the same word.",
 "And inside, the counting line."],
 ['reviews = ["good film", "bad film", "Good fun good cast"]', "counts = {}", "for review in reviews:", "    for word in review.lower().split():", "        counts[word] = counts.get(word, 0) + 1"], [],
 [None, {"hl": [0]}, {"hl": [2], "note": "Outer loop: each review"}, {"hl": [3], "note": "Inner loop: each word, in lower case"}, {"hl": [4]}], ch="Step 1: count the words", run=False, csc=0.46)
code("Steps 2 and 3: vocabulary and ids", ["Steps two and three.",
 "The vocabulary is the list of different words. Sorted, given a dictionary, returns its keys in alphabetical order.",
 "Next, a second dictionary, to hold the i d of each word.",
 "Enumerate gives each word its position in the vocabulary, and we store that position as the i d. The first word gets zero, the next gets one, and so on."],
 ["vocab = sorted(counts)", "ids = {}", "for i, word in enumerate(vocab):", "    ids[word] = i"], [],
 [None, {"hl": [0], "note": "sorted(dictionary) gives a sorted list of its keys"}, {"hl": [1]}, {"hl": [2, 3], "note": "The position in the vocabulary becomes the id"}], ch="Steps 2 and 3: vocabulary and ids", run=False, csc=0.56)
code("Step 4: encode a sentence", ["Step four. Encode a sentence, with the pattern from Lesson 4.",
 "We start an empty list.",
 "For each word of the sentence, we look up its i d, and append it.",
 "The sentence has become a list of numbers. That list is what a model actually receives."],
 ["encoded = []", 'for word in "good fun".split():', "    encoded.append(ids[word])", 'print("Encoded:", encoded)'], [],
 [None, {"hl": [0]}, {"hl": [1, 2]}, {"hl": [3]}], ch="Step 4: encode a sentence", run=False, csc=0.56)
code("The complete program, running", ["Here is the complete program, and a real run.",
 "The vocabulary has five words. In alphabetical order, they are bad, cast, film, fun and good. So bad has the i d zero, and good has the i d four.",
 "Good was counted three times, even though one of them was written with a capital letter.",
 "And the sentence, good fun, is encoded as four, three: the i d of good, then the i d of fun.",
 "Fourteen lines of Python, and you have built a small version of the tool at the front of every language model."],
 ['reviews = ["good film", "bad film", "Good fun good cast"]', "counts = {}", "for review in reviews:", "    for word in review.lower().split():", "        counts[word] = counts.get(word, 0) + 1", "vocab = sorted(counts)", "ids = {}", "for i, word in enumerate(vocab):", "    ids[word] = i", 'print(len(vocab), "words")', 'print("good:", counts["good"])', "encoded = []", 'for word in "good fun".split():', "    encoded.append(ids[word])", 'print("Encoded:", encoded)'],
 ["5 words", "good: 3", "Encoded: [4, 3]"],
 [None, {"hl": [5, 9], "out": 1}, {"hl": [10], "out": 2}, {"hl": [11, 12, 13, 14], "out": 3}, {"hl": []}], ch="The complete program", csc=0.42, side=True, y=-0.62, maxh=5.35)
add("bullets", ["Compare this with a real language model.",
 "A real model also has a vocabulary, but with tens of thousands of entries.",
 "Its entries are tokens, which are often pieces of words, as you saw in our Intro to A I course.",
 "It keeps the same kind of dictionary, from each token to its i d number.",
 "And every prompt you type is encoded into a list of numbers before the model sees it. The scale is different. The idea is exactly the one you just programmed."],
 ch="The same pattern in real AI code", head="The same pattern in real AI code",
 items=["A vocabulary of tens of thousands of tokens", "Tokens are often pieces of words", "A dictionary from each token to its id", "Every prompt becomes a list of numbers"])
add("table", ["Here are the key terms from this unit.",
 "A list is an ordered collection of items, reached by index.",
 "A dictionary is a collection of key and value pairs, reached by key.",
 "A method such as append changes a list.",
 "A list comprehension builds a list in one line.",
 "And a vocabulary is the set of different words in a text."],
 ch="Key terms from Unit 3", head="Key terms from Unit 3", cols=["Term", "Meaning"], widths=[3.6, 8.6],
 rows=[["List", "Ordered items in [ ], reached by index"], ["Dictionary", "Key: value pairs in { }, reached by key"], ["append / pop", "Add to the end / remove from the end"], ["enumerate / items", "Loop with an index / with key and value"], ["List comprehension", "[expression for item in list]"], ["Vocabulary", "The different words in a text"]])
add("bullets", ["Here is Unit 3 in four lines.",
 "A list keeps items in order. You index it, slice it, change it, and append to it.",
 "A for loop visits every item, and can build a new list.",
 "A dictionary looks a value up by its key.",
 "And the counting pattern turns raw data into a summary."],
 ch="Unit 3 in four lines", head="Unit 3 in four lines",
 items=["A list keeps items in order: index, slice, change, append", "A for loop visits every item and can build a new list", "A dictionary looks a value up by its key", "counts[x] = counts.get(x, 0) + 1 summarises data"])
practice('The program encodes "good fun".\nWhat happens if we encode "good story" instead?\nHow could you handle it?',
 'A KeyError: "story" is not in the vocabulary.\nUse  ids.get(word, -1)  to give unknown words the id -1.',
 ["One last question for you.", "The program encodes, good fun. What happens if we try to encode, good story, instead? And how could you handle it?",
  "Pause and think.", "It stops with a key error, because the word story is not in the vocabulary.", "One answer is to use get, with a default such as minus one. Real models do something similar: they keep a special token for unknown words."], a_at=3)
add("outro", ["That's Unit 3. You can now store, search and summarise data.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next up is Unit 4: functions and modules."], next="Unit 4: Functions and Modules")

def ins(after_head, kind, say, ch, **k):
    i = next(j for j, x in enumerate(S) if x.get("head") == after_head)
    S.insert(i + 1, dict(kind=kind, say=say, ch=ch, **k))

ins("An index that does not exist", "compare", ["Lists and strings have a lot in common, so let's put them side by side.",
 "Both are sequences. Both are indexed from zero, and both can be sliced.",
 "The len function, the word in, and a for loop work on both.",
 "So everything you learned about strings in Unit 1 carries over.",
 "But there are two differences. A string holds only characters, while a list can hold values of any type.",
 "And a list can be changed in place, while a string cannot.",
 "That is why data that grows or changes, such as a history of losses, always lives in a list."],
 "Strings and lists compared", head="Strings and lists compared",
 left=dict(title="The same", items=["Indexed from 0, and sliceable", "len(), in and for all work", "Negative indexes count from the end"]),
 right=dict(title="Different", items=["A list holds any type of value", "A list can be changed in place", "A string cannot: it is immutable"]))
ins("Two names, one list", "code", ["A list can even hold other lists. This is how a table of numbers, or an image, is stored.",
 "Here is a tiny image, three pixels by three. Each inner list is one row of pixels.",
 "The length of the outer list is the number of rows: three.",
 "One index gives a whole row.",
 "And two indexes, one after the other, give a single pixel. First the row, then the position in that row. Row zero, position one, is two hundred and fifty-five.",
 "In Unit 6, you will meet num pie arrays, which store grids like this far more efficiently. But the idea of rows inside a list starts here."],
 "Lists inside lists", head="Lists inside lists", code=["image = [", "    [0, 255, 0],", "    [255, 255, 255],", "    [0, 255, 0],", "]", "print(len(image))", "print(image[1])", "print(image[0][1])"], out=["3", "[255, 255, 255]", "255"],
 steps=[None, {"hl": [1, 2, 3], "note": "Each inner list is one row"}, {"hl": [5], "out": 1}, {"hl": [6], "out": 2, "note": "One index: a whole row"}, {"hl": [7], "out": 3, "note": "Two indexes: [row][position]"}, None], csc=0.56)
ins("Lists inside lists", "code", ["Python has one more sequence, which you will see in every A I library: the tuple.",
 "A tuple is written with round brackets. It works like a list that cannot be changed.",
 "It is used for small, fixed groups of values that belong together, such as the shape of an image: twenty-eight pixels by twenty-eight.",
 "You index a tuple just like a list.",
 "And you can unpack it: one line gives each value its own name. You have already used this idea, in a for loop with two variables."],
 "Tuples", head="Tuples: fixed groups of values", code=["shape = (28, 28)", "print(shape[0])", "height, width = shape", "print(height * width)"], out=["28", "784"],
 steps=[None, {"hl": [0], "note": "Round brackets: a tuple cannot be changed"}, {"hl": [0], "note": "The shape of an image: 28 by 28 pixels"}, {"hl": [1], "out": 1}, {"hl": [2, 3], "out": 2, "note": "Unpacking: one name for each value"}], csc=0.6)
ins("When a key is missing", "code", ["A few more tools complete the picture.",
 "The keys method gives all the keys, and the values method gives all the values. Wrapping them in list turns them into ordinary lists.",
 "So you can take the values of a dictionary, and use sum, min or max on them.",
 "And the word del removes a pair completely. Here the learning rate is deleted, and two pairs remain."],
 "keys, values and del", head="keys, values and del", code=['config = {"batch": 32, "lr": 0.01, "epochs": 10}', "print(list(config.keys()))", "print(list(config.values()))", "print(max(config.values()))", 'del config["lr"]', "print(config)"], out=["['batch', 'lr', 'epochs']", "[32, 0.01, 10]", "32", "{'batch': 32, 'epochs': 10}"],
 steps=[None, {"hl": [1, 2], "out": 2, "note": "list(...) turns them into ordinary lists"}, {"hl": [3], "out": 3}, {"hl": [4, 5], "out": 4, "note": "del removes a key and its value"}], csc=0.6)

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
