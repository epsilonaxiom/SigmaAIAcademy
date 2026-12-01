from py_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="py_ai_u5", course=COURSE, unit_no=5, unit="Working with Text and Files", units=UNITS,
 title="Python for AI, Unit 5: Strings, Text Cleaning, Reading Files, CSV, JSON and try/except",
 summary="Learn to handle the raw material of AI in Python: text and files. See how to clean text with string methods, how to split a sentence into words and count them, how to read and write files safely with the with statement, how to load a table from a CSV file, how to save settings as JSON, and how to survive bad data with try and except. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program that turns a file of product reviews into a vocabulary. Every program shown has been run, and its real output is on screen.",
 prev="Python Programming for AI, Unit 4: Functions and Modules", next="Python Programming for AI, Unit 6: NumPy: Fast Math with Arrays",
 tags="python for AI, python strings, string methods, python split, python join, text cleaning, tokens, python read file, python write file, with open, python csv, python json, try except, word count, learn python, Sigma AI Academy",
 hashtags="#Python #AI #LearnPython",
 thumb=("PYTHON FOR AI  ·  UNIT 5", "TEXT", "AND FILES", "split, open, csv, json"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Python Programming for AI, Unit 5: Working with Text and Files.",
 "So far, you have typed your data straight into the program. Real A I projects don't work like that. The data arrives as text, inside files: reviews, tables, and settings. In this unit, you'll learn to get it in, clean it up, and save your results.",
 "First, you'll clean text with string methods.",
 "Then you'll split text into words, and join it back together.",
 "You'll read and write files.",
 "You'll load a table from a C S V file.",
 "And you'll save settings as Jay-son, and handle bad data without crashing.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 5: Working with Text and Files",
 topics=["1  Cleaning text with string methods", "2  Splitting and joining", "3  Reading and writing files", "4  CSV files: tables as text", "5  JSON and handling errors"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Cleaning Text with String Methods", "making messy text consistent",
 ["Lesson 1. Cleaning text with string methods.", "Text written by people is messy: extra spaces, mixed capitals, stray punctuation. Before a model can learn from it, we have to make it consistent."], "Lesson 1: Cleaning text with string methods")
code("strip, lower and upper", ["A string has many built-in methods. You call them with a dot, just like the list methods in Unit 3.",
 "Here is a messy string, with spaces at both ends, and mixed capitals.",
 "Strip removes the spaces from both ends.",
 "Lower turns every letter into lower case. Notice that the spaces are still there, because we called lower on the original.",
 "And we can chain the two: strip first, then lower. Methods are applied from left to right."],
 ['s = "  Great Movie  "', "print(s.strip())", "print(s.lower())", "print(s.strip().lower())", "print(s.upper())"], ["Great Movie", "  great movie  ", "great movie", "  GREAT MOVIE  "],
 [None, {"hl": [0]}, {"hl": [1], "out": 1, "note": "strip: no spaces at the ends"}, {"hl": [2], "out": 2, "note": "lower: every letter in lower case"}, {"hl": [3, 4], "out": 4, "note": "Chaining: left to right"}], ch="strip, lower, upper", csc=0.6)
code("A string never changes", ["Here is something that surprises many beginners.",
 "We call upper on the name, and then print the name.",
 "It is still in lower case. A string method never changes the string. It builds a new string, and hands it back.",
 "So if you want to keep the result, you must store it: name equals name dot upper.",
 "Now the variable holds the new string. Lists can be changed in place. Strings cannot."],
 ['name = "ada"', "name.upper()", "print(name)", "name = name.upper()", "print(name)"], ["ada", "ADA"],
 [None, {"hl": [1, 2]}, {"hl": [2], "out": 1, "note": "The method returned a new string, and we lost it"}, {"hl": [3], "note": "Store the result"}, {"hl": [4], "out": 2, "note": "Strings are immutable"}], ch="Strings never change", csc=0.62)
code("replace, count and in", ["Three more tools for looking inside text.",
 "Replace swaps every copy of one piece of text for another.",
 "Count tells you how many times a piece of text appears.",
 "The word in asks a yes or no question: is this piece of text somewhere inside? Here it is true.",
 "And starts with checks the beginning of the string. There is an ends with, too, which is handy for file names."],
 ['t = "good data, good model"', 'print(t.replace("good", "great"))', 'print(t.count("good"))', 'print("data" in t)', 'print(t.startswith("good"))'], ["great data, great model", "2", "True", "True"],
 [None, {"hl": [1], "out": 1}, {"hl": [2], "out": 2}, {"hl": [3], "out": 3, "note": "in: is it somewhere inside?"}, {"hl": [4], "out": 4, "note": "Also: endswith"}], ch="replace, count, in", csc=0.56, stack=True, maxh=5.0, y=-0.5)
add("bullets", ["Why does cleaning matter so much in A I?",
 "To a person, these three are the same word. To a computer, they are three different strings.",
 "A model that counts words would count them separately, and learn less from each.",
 "Cleaning makes equal things look equal, so the model sees the real pattern.",
 "There is a saying in machine learning: garbage in, garbage out. Much of an engineer's time goes into cleaning data."],
 ch="Why AI needs clean text", head="Why AI needs clean text",
 items=['"Great", "great" and " great " are three different strings', "Counted separately, each one teaches the model less", "Cleaning makes equal things look equal", "Garbage in, garbage out"])
code("Checking what a string contains", ["Some methods answer a question about the whole string.",
 "Is digit is true when every character is a digit. So forty-two passes.",
 "But four point two does not, because the dot is not a digit. This check is useful before you convert text to a number.",
 "Ends with tells us that this file is a picture.",
 "And len still works: it counts every character, including spaces."],
 ['print("42".isdigit())', 'print("4.2".isdigit())', 'print("cat.jpg".endswith(".jpg"))', 'print(len("deep learning"))'], ["True", "False", "True", "13"],
 [None, {"hl": [0], "out": 1}, {"hl": [1], "out": 2, "note": "The dot is not a digit"}, {"hl": [2], "out": 3}, {"hl": [3], "out": 4, "note": "Spaces count as characters"}], ch="isdigit and endswith", csc=0.6)
worked(1, "tidy a list of labels", "Four people typed the labels for four photos,\neach in a different style.", 'labels = [" Cat", "DOG ", "cat", " Dog"]',
 ["Let's work through an example. Four people typed the labels for four photos, and each used a different style.", "We'll clean the labels, and then count how many photos show a cat."])
code("The program", ["Here is the program.",
 "The messy labels: extra spaces, and mixed capitals.",
 "A list comprehension cleans every label: strip, then lower.",
 "We print the clean list.",
 "And we count the cats. The list method count finds two."],
 ['labels = [" Cat", "DOG ", "cat", " Dog"]', "clean = [x.strip().lower() for x in labels]", "print(clean)", 'print(clean.count("cat"))'], ["['cat', 'dog', 'cat', 'dog']", "2"],
 [None, {"hl": [0]}, {"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}], ch="The program", csc=0.58)
add("table", ["Let's trace the comprehension, one label at a time.",
 "The first label loses its leading space, and becomes lower case: cat.",
 "The second loses its trailing space, and all of its capitals: dog.",
 "The third was already clean. The methods do no harm.",
 "And the fourth becomes dog. Two different words remain, instead of four."],
 ch="Step by step", head="Step by step: the trace table", cols=["x", "x.strip()", ".lower()"], widths=[3.4, 3.4, 3.4],
 rows=[['" Cat"', '"Cat"', '"cat"'], ['"DOG "', '"DOG"', '"dog"'], ['"cat"', '"cat"', '"cat"'], ['" Dog"', '"Dog"', '"dog"']])
tips(["Result: two cats and two dogs", "Tip: clean text the same way every time, in one function", "Tip: lower case first, then compare"],
 ["The result: two cats, and two dogs.",
  "A tip. Clean your text the same way every time. The best place for that is one small function, like the ones you wrote in Unit 4.",
  "Another tip. When you compare two pieces of text, turn both into lower case first."])
mistakes(["Calling a method and not storing the result", "Comparing text without cleaning it: \"Cat\" == \"cat\" is False", "Using strip to remove spaces in the middle: it only trims the ends"],
 ["Three mistakes to avoid.", "First, calling a method and not storing the result. The string itself never changes.",
  "Second, comparing text without cleaning it. Capital C cat does not equal lower case cat.",
  "Third, expecting strip to remove spaces in the middle. It only trims the two ends."])
practice("What does this program print?",
 "deep_learning   (trim the ends, lower the case, then swap the space)",
 ["Your turn.", "Three methods are chained on one string. What does the program print?", "Pause and think.",
  "It prints deep, underscore, learning.", "Strip trims the ends, lower removes the capitals, and replace swaps the space in the middle for an underscore."], a_at=3,
 qcode=['s = "  Deep Learning  "', 'print(s.strip().lower().replace(" ", "_"))'])

# ---------------- Lesson 2
section(2, "Splitting and Joining", "from a sentence to a list of words, and back",
 ["Lesson 2. Splitting and joining.", "A model cannot read a sentence in one piece. The first step is always to break the text into smaller parts. In Python, that is the job of split."], "Lesson 2: Splitting and joining")
code("split: from a string to a list", ["Split cuts a string into a list of smaller strings.",
 "With empty brackets, it cuts at every space.",
 "So this sentence becomes a list of six words.",
 "Because it is a list, everything from Unit 3 works on it: len, indexing, loops.",
 "You can also choose where to cut. Here we split at every comma. You'll need that for tables, in Lesson 4."],
 ['s = "the cat sat on the mat"', "words = s.split()", "print(words)", "print(len(words), words[1])", 'print("a,b,c".split(","))'], ["['the', 'cat', 'sat', 'on', 'the', 'mat']", "6 cat", "['a', 'b', 'c']"],
 [None, {"hl": [1], "note": "No argument: cut at the spaces"}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2, "note": "It is an ordinary list"}, {"hl": [4], "out": 3, "note": "Cut at a character of your choice"}], ch="split", csc=0.58, stack=True)
code("join: from a list to a string", ["Join does the opposite: it glues a list of strings into one string.",
 "It looks a little backwards. The glue comes first, then dot join, then the list.",
 "With a space as the glue, we get a sentence.",
 "With a dash, we get dashes between the words.",
 "And with a comma, we get one line of a table. So split and join are a pair: one takes text apart, the other puts it together."],
 ['words = ["AI", "is", "fun"]', 'print(" ".join(words))', 'print("-".join(words))', 'print(",".join(words))'], ["AI is fun", "AI-is-fun", "AI,is,fun"],
 [None, {"hl": [1], "note": "glue.join(list)"}, {"hl": [1], "out": 1}, {"hl": [2], "out": 2}, {"hl": [3], "out": 3, "note": "split takes apart; join puts together"}], ch="join", csc=0.62)
add("flow", ["Here is the path that text follows before it reaches a model.",
 "We start with raw text, exactly as a person wrote it.",
 "We make it lower case.",
 "We remove the punctuation.",
 "And we split it into pieces. Those pieces are called tokens. When you hear that a language model reads a certain number of tokens, this is the idea: small pieces of text. Real tokenisers are cleverer than split, but the first step looks just like this."],
 ch="From text to tokens", head="From text to tokens", steps=["Raw text", "Lower case", "Remove\npunctuation", "Split into\ntokens"], note="A token is one small piece of text")
code("Removing punctuation", ["Let's build that path.",
 "Here is a short review, with an exclamation mark, a comma, and a full stop.",
 "A string can be looped over, one character at a time. So we loop over the three punctuation marks.",
 "For each one, we replace it with nothing: an empty string. And we store the result back in text.",
 "The punctuation is gone.",
 "Now lower and split give us four clean tokens."],
 ['text = "Wow! Great, great film."', 'for ch in "!,.":', '    text = text.replace(ch, "")', "print(text)", "print(text.lower().split())"], ["Wow Great great film", "['wow', 'great', 'great', 'film']"],
 [None, {"hl": [0]}, {"hl": [1], "note": "A loop over three characters"}, {"hl": [2], "note": "Replace with an empty string"}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}], ch="Removing punctuation", csc=0.6)
code("Counting words", ["Once we have tokens, we can count them. This is the counting pattern from Unit 3.",
 "We start with an empty dictionary.",
 "For each word, get looks up its count so far, or zero if the word is new. Then we add one.",
 "The result maps every word to the number of times it appeared.",
 "A table like this is the simplest way to turn text into numbers. Early spam filters were built on exactly this."],
 ['words = ["great", "film", "great", "cast"]', "counts = {}", "for w in words:", "    counts[w] = counts.get(w, 0) + 1", "print(counts)"], ["{'great': 2, 'film': 1, 'cast': 1}"],
 [None, {"hl": [1]}, {"hl": [2, 3], "note": "get(w, 0): the count so far, or 0"}, {"hl": [4], "out": 1}, {"hl": [4], "out": 1, "note": "Text has become numbers"}], ch="Counting words", csc=0.6, stack=True)
worked(2, "the most common word", "Which word appears most often\nin a sentence?", '"the cat and the dog and the bird"',
 ["Let's work through an example. We want to find the word that appears most often in a sentence.", "We'll split the sentence, count the words, and then ask for the word with the largest count."])
code("The program", ["Here is the program.",
 "We split the sentence into words.",
 "We count them, with the dictionary pattern.",
 "Now a new trick. Max normally returns the largest item. With key equals counts dot get, it compares the words by their counts instead, and returns the word whose count is largest.",
 "The most common word is the, and it appears three times."],
 ['text = "the cat and the dog and the bird"', "counts = {}", "for w in text.split():", "    counts[w] = counts.get(w, 0) + 1", "best = max(counts, key=counts.get)", "print(best, counts[best])"], ["the 3"],
 [None, {"hl": [0, 2]}, {"hl": [1, 2, 3]}, {"hl": [4], "note": "key=counts.get: compare by the counts"}, {"hl": [5], "out": 1}], ch="The program", csc=0.6)
add("table", ["Let's trace the counting.",
 "The first word is the. It is new, so its count becomes one.",
 "Cat and and are new as well.",
 "Then the appears again, and its count rises to two.",
 "By the end of the sentence, the has three, and has two, and the three animals have one each.",
 "So max, comparing by count, returns the."],
 ch="Step by step", head="Step by step: the counts grow", cols=["Word read", "counts afterwards"], widths=[2.6, 9.4],
 rows=[["the", "{'the': 1}"], ["cat, and", "{'the': 1, 'cat': 1, 'and': 1}"], ["the", "{'the': 2, 'cat': 1, 'and': 1}"], ["dog and the bird", "{'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'bird': 1}"]])
tips(["Result: the, 3 times", "Tip: split() with no argument also handles double spaces", "Tip: words like \"the\" and \"and\" say little; they are often removed"],
 ["The result: the, three times.",
  "A tip. Split with empty brackets is forgiving. It treats two or three spaces in a row as a single gap.",
  "Another tip. The most common words, such as the and and, say little about the meaning. Text projects often remove them before counting."])
mistakes(["Writing list.join(\" \") instead of \" \".join(list)", "Joining a list that contains numbers: join needs strings", "Counting before cleaning: \"Great\" and \"great!\" are counted apart"],
 ["Three mistakes to avoid.", "First, writing join the wrong way round. The glue comes first.",
  "Second, joining a list that contains numbers. Join only accepts strings.",
  "Third, counting before cleaning. Then great with a capital, and great with an exclamation mark, are counted as different words."])
practice("What does this program print?",
 "6 to-be   (six words; the first two joined with a dash)",
 ["Your turn.", "A sentence is split, and then two of its words are joined with a dash. What does the program print?", "Pause and think.",
  "It prints six, and then to, dash, be.", "The sentence has six words. The slice takes the first two, and join puts a dash between them."], a_at=3,
 qcode=['words = "to be or not to be".split()', 'print(len(words), "-".join(words[:2]))'])

# ---------------- Lesson 3
section(3, "Reading and Writing Files", "data that outlives the program",
 ["Lesson 3. Reading and writing files.", "A variable lives only while the program runs. A file stays on the disk. Datasets, trained models and results are all kept in files."], "Lesson 3: Reading and writing files")
code("Writing a file", ["Let's write a small text file.",
 "The function open takes the file name, and a mode. The letter w means write. Open hands back a file object, which we name f.",
 "The word with starts a block. Inside it, the file is open. When the block ends, Python closes the file for you, even if something goes wrong.",
 "Write puts a string into the file. Unlike print, it does not add a new line, so we end each string with backslash n, the new line character.",
 "After the block, the file is closed and safely on the disk."],
 ['with open("notes.txt", "w") as f:', '    f.write("first line\\n")', '    f.write("second line\\n")', 'print("saved")'], ["saved"],
 [None, {"hl": [0], "note": 'open(name, "w"):  w means write'}, {"hl": [0], "note": "with: the file is closed automatically"}, {"hl": [1, 2], "note": "\\n is the new line character"}, {"hl": [3], "out": 1}], ch="Writing a file", csc=0.6)
code("Reading a whole file", ["Now let's read it back.",
 "This time we give open only the name. Without a mode, a file is opened for reading.",
 "Read returns the entire file as one string.",
 "Its length is twenty-three. Each new line character counts as one character.",
 "If we split the text at the new lines, we get our two lines back, plus an empty string after the last new line. You'll see how to avoid that in a moment."],
 ['with open("notes.txt") as f:', "    text = f.read()", "print(len(text))", 'print(text.split("\\n"))'], ["23", "['first line', 'second line', '']"],
 [None, {"hl": [0], "note": "No mode: open for reading"}, {"hl": [1], "note": "read(): the whole file as one string"}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}], ch="Reading a whole file", csc=0.6, stack=True)
code("Reading line by line", ["The most common way to read a file is one line at a time.",
 "A file object can be used in a for loop. Each turn of the loop gives us the next line.",
 "Every line still ends with its new line character, so we strip it off.",
 "Then we can work with the clean line. Here we print it in capitals.",
 "This way of reading uses very little memory, because only one line is held at a time. That matters when a dataset has millions of lines."],
 ['with open("notes.txt") as f:', "    for line in f:", "        line = line.strip()", "        print(line.upper())"], ["FIRST LINE", "SECOND LINE"],
 [None, {"hl": [1], "note": "One line per turn of the loop"}, {"hl": [2], "note": "strip removes the \\n"}, {"hl": [3], "out": 2}, {"hl": [3], "out": 2, "note": "Only one line in memory at a time"}], ch="Reading line by line", csc=0.6)
add("table", ["The mode decides what you may do with the file.",
 "R means read. It is the default, and the file must already exist.",
 "W means write. Be careful: it creates the file, and if the file already exists, it erases everything inside first.",
 "A means append. It keeps the old contents, and adds new text at the end. That is the right choice for a log."],
 ch="File modes", head="File modes", cols=["Mode", "Meaning", "If the file exists"], widths=[1.8, 4.2, 6.0],
 rows=[['"r"', "Read (the default)", "It is read"], ['"w"', "Write", "Its old contents are erased"], ['"a"', "Append", "New text is added at the end"]])
code("Appending to a file", ["Let's try append.",
 "We open our notes with the mode a, and write a third line.",
 "Then we open the file again, for reading. Read lines returns a list with one string for each line.",
 "There are three now. The first two were kept."],
 ['with open("notes.txt", "a") as f:', '    f.write("third line\\n")', 'with open("notes.txt") as f:', "    lines = f.readlines()", "print(len(lines), lines[2].strip())"], ["3 third line"],
 [None, {"hl": [0, 1], "note": '"a": add at the end'}, {"hl": [2, 3], "note": "readlines(): a list of lines"}, {"hl": [4], "out": 1}], ch="Appending", csc=0.6)
code("A file that is not there", ["What if the file does not exist?",
 "We try to open a file that was never created.",
 "Python stops with a file not found error, and tells us the name it looked for. The usual causes are a spelling mistake, or a file that sits in a different folder. In Lesson 5, you'll learn to handle this without a crash."],
 ['f = open("results.txt")'], ["FileNotFoundError: [Errno 2] No such file or directory: 'results.txt'"],
 [None, {"hl": [0]}, {"hl": [0], "out": 1, "note": "Check the spelling, and the folder"}], ch="FileNotFoundError", err=True, csc=0.62, stack=True)
worked(3, "a training log", "During training, the loss is saved\nto a file after every epoch.", "Write three losses to log.txt,\nthen read the file and find the lowest.",
 ["Let's work through an example. While a model trains, programs usually save the loss to a log file after every epoch.", "We'll write three losses to a file, then read the file back, and find the lowest."])
code("The program", ["Here is the program.",
 "The first block opens the log for writing. For each loss, it writes one line, with the epoch number and the loss.",
 "The second block reads the file, line by line.",
 "Each line is split into words. The loss is the last word, so we convert it to a float, and collect it.",
 "The lowest loss is zero point three."],
 ["losses = [0.9, 0.5, 0.3]", 'with open("log.txt", "w") as f:', "    for i, loss in enumerate(losses):", '        f.write(f"epoch {i + 1} loss {loss}\\n")', "values = []", 'with open("log.txt") as f:', "    for line in f:", "        values.append(float(line.split()[3]))", "print(values, min(values))"], ["[0.9, 0.5, 0.3] 0.3"],
 [None, {"hl": [1, 2, 3]}, {"hl": [5, 6]}, {"hl": [7], "note": "Text from a file must be converted"}, {"hl": [8], "out": 1}], ch="The program", csc=0.52, stack=True, maxh=5.0, y=-0.5)
add("table", ["Let's trace the reading loop.",
 "The first line is epoch one, loss zero point nine. Split gives four words.",
 "The word at index three is the text zero point nine. Float turns it into a number.",
 "The second and third lines work the same way.",
 "Everything that comes out of a text file is a string. Numbers must be converted before you can calculate with them."],
 ch="Step by step", head="Step by step: the reading loop", cols=["line", "line.split()[3]", "float(...)"], widths=[5.0, 3.6, 3.0],
 rows=[['"epoch 1 loss 0.9\\n"', '"0.9"', "0.9"], ['"epoch 2 loss 0.5\\n"', '"0.5"', "0.5"], ['"epoch 3 loss 0.3\\n"', '"0.3"', "0.3"]])
tips(["Result: the lowest loss is 0.3", "Tip: always open files with the with statement", "Tip: in Colab, the Files panel on the left shows the files you create"],
 ["The result: the lowest loss is zero point three.",
  "A tip. Always open files with the with statement. Then you can never forget to close one.",
  "Another tip. In Google Colab, click the folder icon on the left. The files your program creates appear there, and you can open them."])
mistakes(["Opening an important file with \"w\": it is erased at once", "Forgetting \\n when writing: everything lands on one line", "Forgetting to convert: \"0.9\" + \"0.5\" is \"0.90.5\""],
 ["Three mistakes to avoid.", "First, opening an important file with the mode w. Its contents are erased at once.",
  "Second, forgetting the new line character when writing. Everything lands on one long line.",
  "Third, forgetting to convert. Adding two pieces of text glues them together, instead of adding the numbers."])
practice("What does this program print?",
 "two   (the second \"w\" erased the first line)",
 ["Your turn.", "A file is opened for writing twice, and then read. What does the program print?", "Pause and think.",
  "It prints two.", "The second open, with the mode w, erased the file before writing. To keep both lines, the second open would need the mode a."], a_at=3,
 qcode=['with open("a.txt", "w") as f:', '    f.write("one\\n")', 'with open("a.txt", "w") as f:', '    f.write("two\\n")', 'with open("a.txt") as f:', "    print(f.read().strip())"])

# ---------------- Lesson 4
section(4, "CSV Files: Tables as Text", "the most common format for datasets",
 ["Lesson 4. C S V files: tables as text.", "Most datasets are tables: rows of examples, and columns of features. The simplest way to store a table is a C S V file. The letters stand for comma separated values."], "Lesson 4: CSV files")
code("What a CSV file looks like", ["Here is a small C S V file. It is plain text. You could type it in any editor.",
 "The first line is the header. It names the columns: name, hours studied, and whether the student passed.",
 "Every other line is one row of the table: one student.",
 "Inside a line, commas separate the values. So this file is a table with three columns and three rows. A spreadsheet can save any sheet in this format."],
 ["name,hours,passed", "Ada,9,yes", "Bo,4,no", "Cy,7,yes"], [],
 [None, {"hl": [0], "note": "The header: the column names"}, {"hl": [1, 2, 3], "note": "One row on each line"}, {"hl": [1, 2, 3], "note": "Commas separate the values"}], ch="What a CSV looks like", run=False, csc=0.7)
code("Creating the file", ["So that you can follow along, let's create that file from Python.",
 "We put the four lines in a list.",
 "We join them with the new line character, and write the result. This is join from Lesson 2, doing real work.",
 "The file students dot C S V now exists."],
 ['rows = ["name,hours,passed", "Ada,9,yes",', '        "Bo,4,no", "Cy,7,yes"]', 'with open("students.csv", "w") as f:', '    f.write("\\n".join(rows))', 'print("saved", len(rows), "lines")'], ["saved 4 lines"],
 [None, {"hl": [0, 1]}, {"hl": [2, 3], "note": "Join the lines with \\n"}, {"hl": [4], "out": 1}], ch="Creating the file", csc=0.58)
code("Reading a CSV by hand", ["You already know enough to read this file yourself.",
 "We read the whole file, and split it into lines.",
 "The first line is the header. Splitting it at the commas gives the column names.",
 "For every other line, we split at the commas again, and unpack the three values into three names.",
 "Hours arrives as text, so we convert it with int before adding.",
 "The three students studied twenty hours in total."],
 ['with open("students.csv") as f:', '    lines = f.read().split("\\n")', 'print(lines[0].split(","))', "total = 0", "for line in lines[1:]:", '    name, hours, passed = line.split(",")', "    total += int(hours)", "print(total)"], ["['name', 'hours', 'passed']", "20"],
 [None, {"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [4, 5], "note": "Skip the header; unpack each row"}, {"hl": [6], "note": "int(hours): text to number"}, {"hl": [7], "out": 2}], ch="Reading a CSV by hand", csc=0.54, stack=True, maxh=5.0, y=-0.5)
code("The csv module", ["Python's standard library has a module that does this for you.",
 "We import C S V, and open the file as usual.",
 "Dict reader reads the header for us. Then, for every row, it gives us a dictionary: the column names are the keys.",
 "So we can ask for a value by the name of its column, instead of by its position. That is much easier to read, and it still works if someone reorders the columns."],
 ["import csv", 'with open("students.csv") as f:', "    for row in csv.DictReader(f):", '        print(row["name"], row["hours"])'], ["Ada 9", "Bo 4", "Cy 7"],
 [None, {"hl": [0, 1]}, {"hl": [2], "note": "Each row is a dictionary"}, {"hl": [3], "out": 3, "note": "Ask by column name"}], ch="The csv module", csc=0.6)
add("bullets", ["Why use the module, when split works?",
 "Real data is untidy. A value can contain a comma of its own, such as a review that says: great, but slow. Such values are wrapped in quotes, and a simple split would cut them in two.",
 "The C S V module understands quotes.",
 "It reads the header for you.",
 "And in Unit 7, you'll meet pandas, which loads a whole C S V file in a single line. Under the hood, it follows the same rules."],
 ch="Why use the csv module", head="Why use the csv module?",
 items=['A value may contain a comma: "great, but slow"', "The module understands quoted values", "It reads the header for you", "pandas (Unit 7) loads a CSV in one line"])
code("Writing a CSV file", ["The module writes tables, too.",
 "We open a file for writing. The extra argument, new line equals an empty string, is recommended whenever you write with this module.",
 "A writer object turns each list into one line of the file.",
 "Write row takes a list. Numbers are converted to text for us.",
 "When we read the file back, there is our table: a header, and two rows."],
 ["import csv", 'with open("results.csv", "w", newline="") as f:', "    w = csv.writer(f)", '    w.writerow(["model", "accuracy"])', '    w.writerow(["tree", 0.91])', '    w.writerow(["forest", 0.94])', 'with open("results.csv") as f:', "    print(f.read().strip())"], ["model,accuracy", "tree,0.91", "forest,0.94"],
 [None, {"hl": [1], "note": 'newline="": recommended for csv files'}, {"hl": [2]}, {"hl": [3, 4, 5], "note": "One list becomes one line"}, {"hl": [6, 7], "out": 3}], ch="Writing a CSV file", csc=0.54, stack=True, maxh=5.0, y=-0.5)
worked(4, "who passed, and for how long?", "From students.csv, count who passed,\nand find their mean study time.", "Use csv.DictReader and one loop.",
 ["Let's work through an example. From our students file, we want to count the students who passed, and find their mean study time.", "This is a typical first look at a dataset: filter the rows, then summarise."])
code("The program", ["Here is the program.",
 "Two running totals start at zero.",
 "We loop over the rows, as dictionaries.",
 "If the passed column says yes, we add the hours, converted to a number, and we count the student.",
 "Two students passed, and their mean study time is eight hours."],
 ["import csv", "total, count = 0, 0", 'with open("students.csv") as f:', "    for row in csv.DictReader(f):", '        if row["passed"] == "yes":', '            total += int(row["hours"])', "            count += 1", 'print(count, "passed")', 'print("mean hours:", total / count)'], ["2 passed", "mean hours: 8.0"],
 [None, {"hl": [1]}, {"hl": [2, 3]}, {"hl": [4, 5, 6]}, {"hl": [7, 8], "out": 2}], ch="The program", csc=0.54, side=True, maxh=5.0)
add("table", ["Let's trace the loop, row by row.",
 "Ada passed. Total becomes nine, and count becomes one.",
 "Bo did not pass, so nothing changes.",
 "Cy passed. Total becomes sixteen, and count becomes two.",
 "Sixteen divided by two is eight."],
 ch="Step by step", head="Step by step: the trace table", cols=["row[\"name\"]", "row[\"passed\"]", "total", "count"], widths=[3.2, 3.4, 2.2, 2.2],
 rows=[["Ada", "yes", "9", "1"], ["Bo", "no", "9", "1"], ["Cy", "yes", "16", "2"]])
tips(["Result: 2 passed, mean 8.0 hours", "Tip: look at the first few lines of a file before writing code", "Tip: use DictReader, and refer to columns by name"],
 ["The result: two students passed, with a mean of eight hours.",
  "A tip. Before you write any code, look at the first few lines of the file. Check the header, and check what the values look like.",
  "Another tip. Use dict reader, and refer to the columns by name. Your code will explain itself."])
mistakes(["Treating the header as a row of data", "Doing math on text: every value from a CSV is a string", "Comparing with the wrong text: \"Yes\" is not \"yes\""],
 ["Three mistakes to avoid.", "First, treating the header as a row of data.",
  "Second, doing math on text. Every value that comes from a C S V file is a string, until you convert it.",
  "Third, comparing with the wrong text. Yes with a capital is not the same as yes. Clean the value first, as in Lesson 1."])
practice("What does this program print?",
 "66   (both parts are strings, so + glues them together)",
 ["Your turn.", "One line of a C S V file is split at the commas. Then one part is added to itself. What does the program print?", "Pause and think.",
  "It prints sixty-six.", "The part is the text six, not the number. Adding two strings glues them together. To get twelve, convert with int first."], a_at=3,
 qcode=['line = "Dee,6,yes"', 'parts = line.split(",")', "print(parts[1] + parts[1])"])

# ---------------- Lesson 5
section(5, "JSON and Handling Errors", "saving structure, and surviving bad data",
 ["Lesson 5. Jay-son, and handling errors.", "A C S V file is perfect for a table. But some data is not a table: the settings of a model, for example. For that, there is Jay-son. And because real data always contains surprises, we'll finish with a way to survive them."], "Lesson 5: JSON and handling errors")
code("JSON: a dictionary as text", ["Jay-son is a text format that looks almost exactly like a Python dictionary.",
 "Here are the settings of a model, in a dictionary.",
 "The module is called Jay-son. Its function dumps, with an s for string, turns the dictionary into one string.",
 "The text looks like the dictionary. Jay-son always uses double quotes.",
 "Loads goes the other way: from a string back to a dictionary. And the numbers are real numbers again, so depth plus one is four. No converting by hand."],
 ["import json", 'config = {"model": "tree", "depth": 3, "lr": 0.01}', "text = json.dumps(config)", "print(text)", "back = json.loads(text)", 'print(back["depth"] + 1)'], ['{"model": "tree", "depth": 3, "lr": 0.01}', "4"],
 [None, {"hl": [1]}, {"hl": [2], "note": "dumps: dictionary to string"}, {"hl": [3], "out": 1}, {"hl": [4, 5], "out": 2, "note": "loads: string to dictionary"}], ch="JSON", csc=0.56, stack=True)
code("Saving and loading JSON files", ["Usually we send Jay-son straight to a file.",
 "Dump, without the s, writes the dictionary into an open file.",
 "Load reads a file, and rebuilds the dictionary.",
 "What comes back is equal to what we saved: strings, numbers and all.",
 "This is how experiments are recorded. You save the settings next to the results, so that you can repeat the run later."],
 ["import json", 'config = {"model": "tree", "depth": 3}', 'with open("config.json", "w") as f:', "    json.dump(config, f)", 'with open("config.json") as f:', "    loaded = json.load(f)", "print(loaded)", "print(loaded == config)"], ["{'model': 'tree', 'depth': 3}", "True"],
 [None, {"hl": [2, 3], "note": "dump: dictionary to file"}, {"hl": [4, 5], "note": "load: file to dictionary"}, {"hl": [6, 7], "out": 2}, {"hl": [6, 7], "out": 2, "note": "Save the settings next to the results"}], ch="JSON files", csc=0.58, stack=True, maxh=5.0, y=-0.5)
add("compare", ["So when do you use which format?",
 "Use C S V for a table.",
 "Every row has the same columns.",
 "Datasets are usually shared this way.",
 "Use Jay-son for data with structure: dictionaries, with lists inside them.",
 "Settings and results are saved this way.",
 "And when your program talks to an A I service over the internet, such as a language model, the question and the answer both travel as Jay-son."],
 ch="CSV or JSON", head="CSV or JSON?",
 left=dict(title="CSV", items=["A table", "Every row has the same columns", "Datasets"]),
 right=dict(title="JSON", items=["Dictionaries and lists, nested", "Settings and results", "Messages to and from AI services"]))
code("try and except", ["Now, bad data. Suppose a file of scores contains a value that is not a number.",
 "Float cannot convert the text n slash a. Normally, that is a value error, and the program stops.",
 "So we put the risky line inside a try block.",
 "If it works, the except block is skipped.",
 "If it fails with a value error, Python jumps to the except block, instead of crashing. Here we report the bad value, and the loop carries on.",
 "One value was skipped. The other two were kept."],
 ["values = []", 'for text in ["0.9", "n/a", "0.7"]:', "    try:", "        values.append(float(text))", "    except ValueError:", '        print("skipped", text)', "print(values)"], ["skipped n/a", "[0.9, 0.7]"],
 [None, {"hl": [1], "note": 'float("n/a") would stop the program'}, {"hl": [2, 3], "note": "try: the risky line"}, {"hl": [2, 3]}, {"hl": [4, 5], "out": 1, "note": "except: what to do if it fails"}, {"hl": [6], "out": 2}], ch="try and except", csc=0.58, side=True, maxh=5.0)
code("Handling a missing file", ["The same idea handles a missing file.",
 "We try to load the settings from a file.",
 "The file does not exist, so open raises a file not found error.",
 "The except block catches it. We fall back on default settings, and say so.",
 "The program continues, with the defaults. The first time a program runs, there is often nothing saved yet. This pattern covers that case."],
 ["import json", "try:", '    with open("settings.json") as f:', "        settings = json.load(f)", "except FileNotFoundError:", '    settings = {"lr": 0.01}', '    print("no file: using defaults")', "print(settings)"], ["no file: using defaults", "{'lr': 0.01}"],
 [None, {"hl": [1, 2, 3]}, {"hl": [2], "note": "This line fails"}, {"hl": [4, 5, 6], "out": 1}, {"hl": [7], "out": 2}], ch="Handling a missing file", csc=0.58, stack=True, maxh=5.0, y=-0.5)
add("bullets", ["A few rules for using try well.",
 "Use it around things you do not control: files, input typed by a user, and data from the internet.",
 "Always name the error you expect, such as value error. A bare except hides every mistake, including your own typing errors.",
 "Keep the try block small, around the one risky line.",
 "And never fail silently. Print or count what went wrong, so that you know how much data you lost."],
 ch="Using try well", head="Using try well",
 items=["Use it around files, user input and outside data", "Name the error: except ValueError", "Keep the try block small", "Report or count what was skipped"])
worked(5, "a loader that survives bad lines", "A file of scores contains one line\nthat is not a number.", "Write load_numbers(path): return the good values,\nand how many lines were bad.",
 ["Let's work through an example. A file of scores contains one line that is not a number.", "We'll write a function that loads the good values, and also reports how many lines were bad."])
code("The program", ["Here is the program.",
 "First, we create the test file: three lines, and the middle one says oops.",
 "The function starts with an empty list, and a counter for bad lines.",
 "It reads the file line by line. Each conversion is tried.",
 "If a line is not a number, the counter goes up, and the loop moves on.",
 "The function returns both results. Two good values, and one bad line."],
 ['with open("scores.txt", "w") as f:', '    f.write("0.8\\noops\\n0.6\\n")', "def load_numbers(path):", "    values, bad = [], 0", "    with open(path) as f:", "        for line in f:", "            try:", "                values.append(float(line))", "            except ValueError:", "                bad += 1", "    return values, bad", 'print(load_numbers("scores.txt"))'], ["([0.8, 0.6], 1)"],
 [None, {"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4, 5, 6, 7]}, {"hl": [8, 9]}, {"hl": [10, 11], "out": 1}], ch="The program", csc=0.48, side=True, maxh=5.0)
add("table", ["Let's trace the three lines.",
 "The first line is zero point eight, followed by a new line. Float ignores the spaces and new lines around a number, so the conversion works.",
 "The second line is oops. Float fails, the except block runs, and bad becomes one.",
 "The third line converts, and joins the list."],
 ch="Step by step", head="Step by step: the trace table", cols=["line", "float(line)", "values", "bad"], widths=[2.6, 3.4, 3.4, 1.6],
 rows=[['"0.8\\n"', "0.8", "[0.8]", "0"], ['"oops\\n"', "ValueError", "[0.8]", "1"], ['"0.6\\n"', "0.6", "[0.8, 0.6]", "1"]])
tips(["Result: ([0.8, 0.6], 1)", "Tip: a loader should report how much it skipped", "Tip: if many lines are bad, stop and look at the file"],
 ["The result: two good values, and one bad line.",
  "A tip. A loader should always report how much it skipped. One bad line in a thousand is normal.",
  "Another tip. If many lines are bad, don't hide it. Stop, open the file, and look. The format is probably not what you assumed."])
mistakes(["A bare except: it hides every error, even your own typos", "Wrapping the whole program in one try block", "Skipping bad data silently, with no count"],
 ["Three mistakes to avoid.", "First, a bare except, with no error name. It hides every error, even your own typing mistakes.",
  "Second, wrapping the whole program in one try block. You'll never know which line failed.",
  "Third, skipping bad data silently. Your model ends up trained on less data than you think."])
practice("What does this program print?",
 "bad, then done   (int fails, so \"ok\" is never printed)",
 ["Your turn.", "Int is asked to convert a piece of text that ends with a letter. What does the program print?", "Pause and think.",
  "It prints bad, and then done.", "Int fails, so Python jumps straight to the except block, and the line that prints okay is skipped. After the except block, the program carries on as normal."], a_at=3,
 qcode=["try:", '    n = int("12a")', '    print("ok")', "except ValueError:", '    print("bad")', 'print("done")'])

# ---------------- Capstone
add("section", ["Now let's put Unit 5 together with one complete program.", "It uses everything from this unit: string methods, split, a C S V file, a dictionary of counts, and a Jay-son file."],
 ch="Putting Unit 5 together: a vocabulary from reviews", tag="Putting Unit 5 together", color="#ffd166", title="A Vocabulary from Reviews", sub="one complete program, from raw file to saved result")
add("flow", ["Here is the problem. A shop has collected product reviews in a C S V file. Each row has the text of a review, and a label: positive or negative.",
 "Before any model can learn from these reviews, we need a vocabulary: the list of different words, and how often each one appears. Almost every text project starts this way.",
 "We'll plan it in four steps. Create the file.",
 "Write a function that cleans one review, and splits it into words.",
 "Read the file, and count every word.",
 "And save a summary as Jay-son."],
 ch="The problem", head="The problem: from reviews to a vocabulary", steps=["1. The file:\nreviews.csv", "2. clean:\ntext to words", "3. Read and\ncount", "4. Save the\nsummary"], note="Raw text in a file  →  word counts in a JSON file", at=[2, 3, 4, 5, 5])
code("Step 1: the data file", ["Step one. So that the program is complete, we create the file ourselves.",
 "A header, and four reviews. Look at how messy they are: capitals, exclamation marks, full stops, a question mark.",
 "We join the lines, and write them to reviews dot C S V."],
 ['rows = ["text,label",', '        "Great phone great screen!,pos",', '        "Bad battery. Bad sound.,neg",', '        "GREAT battery,pos",', '        "bad screen?,neg"]', 'with open("reviews.csv", "w") as f:', '    f.write("\\n".join(rows))'], [],
 [None, {"hl": [0, 1, 2, 3, 4], "note": "Messy text, as people write it"}, {"hl": [5, 6]}], ch="Step 1: the data file", csc=0.56)
code("Step 2: cleaning one review", ["Step two. A function called clean, built from Lessons 1 and 2.",
 "It turns the text into lower case.",
 "It removes four punctuation marks, one at a time.",
 "And it returns the words, as a list. One job, in one place, used for every review."],
 ["def clean(text):", "    text = text.lower()", '    for ch in "!.,?":', '        text = text.replace(ch, "")', "    return text.split()"], [],
 [None, {"hl": [1]}, {"hl": [2, 3]}, {"hl": [4], "note": "Text in, list of tokens out"}], ch="Step 2: clean", run=False, csc=0.6)
code("Step 3: reading and counting", ["Step three. Read and count.",
 "We open the file, and let dict reader give us each row as a dictionary.",
 "We clean the text column of the row, which gives a list of words.",
 "And each word is counted, with the dictionary pattern. Two loops, one inside the other: over the rows, and over the words of each row."],
 ["counts = {}", 'with open("reviews.csv") as f:', "    for row in csv.DictReader(f):", '        for word in clean(row["text"]):', "            counts[word] = counts.get(word, 0) + 1"], [],
 [None, {"hl": [1, 2]}, {"hl": [3], "note": "clean returns the words of one review"}, {"hl": [4]}], ch="Step 3: read and count", run=False, csc=0.56)
code("Step 4: saving a summary", ["Step four. Summarise, and save.",
 "Sorted, with key equals counts dot get, orders the words by their counts. With reverse equals true, the most common come first.",
 "The summary is a dictionary: the number of different words, and the top two.",
 "And Jay-son dump writes it to a file, ready for the next program to load."],
 ["best = sorted(counts, key=counts.get, reverse=True)", 'summary = {"words": len(counts), "top": best[:2]}', 'with open("vocab.json", "w") as f:', "    json.dump(summary, f)", "print(len(counts), best[:2])"], [],
 [None, {"hl": [0], "note": "Order the words by their counts"}, {"hl": [1]}, {"hl": [2, 3]}], ch="Step 4: save the summary", run=False, csc=0.54)
code("The complete program, running", ["Here is the complete program, and a real run. It reads the file from step one.",
 "The four reviews contain six different words. Thanks to the cleaning, great was counted three times, whether it was written with capitals or not.",
 "The top two are great, and bad. Even this tiny table says something: great belongs to the positive reviews, and bad to the negative ones. That is the kind of pattern a model learns.",
 "Sixteen lines. A raw file went in, and a clean, saved result came out."],
 ["import csv, json", "def clean(text):", "    text = text.lower()", '    for ch in "!.,?":', '        text = text.replace(ch, "")', "    return text.split()", "counts = {}", 'with open("reviews.csv") as f:', "    for row in csv.DictReader(f):", '        for word in clean(row["text"]):', "            counts[word] = counts.get(word, 0) + 1", "best = sorted(counts, key=counts.get, reverse=True)", 'summary = {"words": len(counts), "top": best[:2]}', 'with open("vocab.json", "w") as f:', "    json.dump(summary, f)", "print(len(counts), best[:2])"],
 ["6 ['great', 'bad']"],
 [None, {"hl": [6, 7, 8, 9, 10], "out": 1}, {"hl": [11, 12], "out": 1}, {"hl": []}], ch="The complete program", csc=0.42, side=True, y=-0.62, maxh=5.35)
add("bullets", ["Compare this with real A I work.",
 "A language model begins the same way. A tokeniser cuts the text into tokens, and a vocabulary gives every token a number.",
 "Datasets arrive as C S V and Jay-son files, often with millions of rows.",
 "Cleaning functions, like ours, are run on every row before training.",
 "And the settings of every experiment are saved to a file. The scale is larger, but the steps are the ones you just wrote."],
 ch="The same pattern in real AI work", head="The same pattern in real AI work",
 items=["Tokeniser + vocabulary: the first step of a language model", "Datasets arrive as CSV and JSON files", "A cleaning function runs on every row", "Settings and results are saved to files"])
add("table", ["Here are the key terms from this unit.",
 "A string method builds a new string from an old one.",
 "A token is one small piece of text.",
 "The with statement opens a file, and closes it for you.",
 "A C S V file stores a table, one row per line.",
 "Jay-son stores dictionaries and lists as text.",
 "And try and except let a program survive an error."],
 ch="Key terms from Unit 5", head="Key terms from Unit 5", cols=["Term", "Meaning"], widths=[3.8, 8.4],
 rows=[["String method", "Returns a new string: lower, strip, replace"], ["Token", "One piece of text, such as a word"], ["with open(...)", "Opens a file and closes it automatically"], ["CSV", "A table as text: commas between values"], ["JSON", "Dictionaries and lists as text"], ["try / except", "Run risky code; handle the error"]])
add("bullets", ["Here is Unit 5 in four lines.",
 "String methods clean text, and they always return a new string.",
 "Split turns text into a list, and join turns a list into text.",
 "With open reads and writes files. C S V holds tables, and Jay-son holds settings.",
 "And try and except keep your program alive when the data is bad."],
 ch="Unit 5 in four lines", head="Unit 5 in four lines",
 items=["String methods clean text, and return a new string", "split: text to list;  join: list to text", "with open(...) for files; CSV for tables; JSON for settings", "try / except: survive bad data"])
practice("A fifth review is added to the file:  GREAT!!!,pos\nWhat does the program print now?",
 "6 ['great', 'bad']\nThe same line: great now has 4, but no new word appeared.",
 ["One last question for you.", "A fifth review is added to the file. It is the single word great, in capitals, with three exclamation marks. What does the program print now?",
  "Pause and think.", "It prints exactly the same line.", "Clean turns the new review into the word great, which we already had. Its count rises to four, but the number of different words is still six, and the top two do not change. Without the cleaning, we would have gained a seventh word."], a_at=3)
add("outro", ["That's Unit 5. You can now bring real data into Python, clean it, and save what you find.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next up is Unit 6: Num pie, fast math with arrays."], next="Unit 6: NumPy: Fast Math with Arrays")

if __name__ == "__main__":
    import os, tempfile
    os.chdir(tempfile.mkdtemp())
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
