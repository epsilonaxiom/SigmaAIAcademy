from llm_common import COURSE, UNITS, helpers, verify
from llm_u5 import IMP, BATCH, NET, EST, FIT
META = dict(
 slug="llm_u8", course=COURSE, unit_no=8, unit="A Complete Language Model Project", units=UNITS,
 title="Large Language Models, Unit 8: A Complete Language Model Project, Step by Step",
 summary="Build a language model project from start to finish. In this last unit of the course you take a messy raw text of 600 short recipe lines and turn it into a tested, saved model that writes new recipes. Set the goal and the measure before training, clean the text, remove duplicates and split it into training, validation and test lines. Build a counting baseline, then train three GPT models and choose one on the validation set. Work out the best loss any model could reach, choose a temperature with a rule fixed in advance, test once, inspect the mistakes, and wrap the model in a function that checks its own output. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with the whole project as one program. Every program shown has been run, and the output on screen is its real output.",
 prev="Large Language Models, Unit 7: Pretraining, Fine-Tuning and Prompts", next="Building AI Apps and Agents, Unit 1 (the next course)",
 tags="language model project, build a language model, train a GPT from scratch, GPT in PyTorch, text generation project, data cleaning for NLP, train validation test split, baseline model, bigram model, temperature sampling, evaluate a language model, large language models, LLM course, how ChatGPT works, PyTorch, Sigma AI Academy",
 hashtags="#LLM #GPT #PyTorch",
 thumb=("LANGUAGE MODELS  ·  UNIT 8", "FULL", "BUILD", "from raw text to a writer"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
L = lambda s: s.strip("\n").split("\n")

WORLD = L(r'''
how = {"soup": "boil", "stew": "boil",
       "cake": "bake", "bread": "bake",
       "salad": "chill", "jelly": "chill"}
items = {
 "soup": "peas beans onions leeks corn",
 "stew": "beef onions beans herbs leeks",
 "cake": "flour eggs sugar butter milk",
 "bread": "flour water yeast salt seeds",
 "salad": "leaves olives cheese herbs nuts",
 "jelly": "juice sugar water fruit lemon"}
items = {d: s.split()
         for d, s in items.items()}
verbs = ["mix", "use"]
ends = ["slowly", "gently", "well"]
''')
MESSY1 = L(r'''
def messy():
    dish = random.choice(list(how))
    a, b = random.sample(items[dish], 2)
    v = random.choice(verbs)
    e = random.choice(ends)
    s = f"{dish}: {v} {a} and {b}, "
    s += f"{how[dish]} {e}."
    r = random.random()
    if r < 0.2:
        s = s.capitalize()
    elif r < 0.3:
        s = "  " + s + " "
    return s
''')
MESSY2 = L(r'''
random.seed(0)
raw = [messy() for _ in range(600)]
for i in range(0, 600, 25):
    raw.insert(i, "")
raw = "\n".join(raw)
''')
CLEAN_SHOW = L(r'''
lines = [s.strip().lower()
         for s in raw.split("\n")]
lines = [s for s in lines if s]
print(len(lines))
lines = sorted(set(lines))
print(len(lines))
''')
CLEAN = [l for l in CLEAN_SHOW if not l.startswith("print")]
SPLIT = L(r'''
random.seed(1)
random.shuffle(lines)
n = len(lines)
a, b = int(0.8 * n), int(0.9 * n)
parts = lines[:a], lines[a:b], lines[b:]
''')
TOKS = L(r'''
text = "\n".join(lines) + "\n"
chars = sorted(set(text))
V = len(chars)
stoi = {c: i for i, c in enumerate(chars)}
def encode(ls):
    t = "\n".join(ls) + "\n"
    return torch.tensor([stoi[c] for c in t])
train, val, test = [encode(p) for p in parts]
''')
CHECK = L(r'''
def check(s):
    w = s.replace(":", " ").replace(",", " ")
    w = w.replace(".", " ").split()
    if len(w) != 7:
        return "form"
    dish, verb, a, _, b, method, end = w
    form = f"{dish}: {verb} {a} and {b}, "
    form += f"{method} {end}."
    if s != form or dish not in how:
        return "form"
    if verb not in verbs or end not in ends:
        return "form"
    if not {a, b} <= set(items[dish]):
        return "ingredient"
    if a == b:
        return "twice"
    if method != how[dish]:
        return "method"
    return "ok"
''')
BIG = L(r'''
C = torch.ones(V, V)
for x, y in zip(train[:-1], train[1:]):
    C[x, y] += 1
P = C / C.sum(1, keepdim=True)
class Bigram(nn.Module):
    T = 1
    def forward(self, x):
        return P[x].log()
base = Bigram()
''')
WRITE = L(r'''
@torch.no_grad()
def one_line(model, temp=1.0, start=""):
    t = "\n" + start
    while len(t) < 60:
        ids = [stoi[c] for c in t[-model.T:]]
        s = model(torch.tensor([ids]))[0, -1]
        p = F.softmax(s / temp, dim=-1)
        c = chars[torch.multinomial(p, 1)]
        if c == "\n":
            break
        t += c
    return t[1:]
def write(model, n, temp=1.0, start=""):
    return [one_line(model, temp, start)
            for _ in range(n)]
''')
REPORT = L(r'''
seen = set(parts[0])
def report(model, temp=1.0, n=200):
    torch.manual_seed(1)
    out = write(model, n, temp)
    ok = [s for s in out if check(s) == "ok"]
    new = set(ok) - seen
    return len(ok), len(set(ok)), len(new)
''')
LOADM = ["model = GPT(V, 32, 4, 2, 48)", 'model.load_state_dict(torch.load("c48.pt"))']
COOK = L(r'''
def cook(dish, tries=10):
    start = dish + ": "
    for _ in range(tries):
        s = write(chef, 1, 0.8, start)[0]
        if check(s) == "ok":
            return s
    return "no recipe found"
''')
PACK = L(r'''
pack = {"chars": chars,
        "state": model.state_dict()}
torch.save(pack, "chef.pt")
pack = torch.load("chef.pt")
chef = GPT(len(pack["chars"]), 32, 4, 2, 48)
chef.load_state_dict(pack["state"])
''')
RAWTEXT = IMP + WORLD + MESSY1 + MESSY2
D0 = RAWTEXT + CLEAN + SPLIT + TOKS
D1 = D0 + BATCH + NET + EST + FIT + CHECK
D2 = D1 + BIG + WRITE + REPORT
D3 = D2 + LOADM

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Large Language Models, Unit 8: a complete language model project.",
 "This is the last unit of the course. You already have every piece: tokens, the transformer, training, sampling. Now you'll put them together, in the order a real project follows, from a messy raw text to a tested model that writes.",
 "First, the goal, the data and the measure.",
 "Then a baseline.",
 "Then the model.",
 "Choosing how it writes.",
 "And finally: test, inspect and use.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 8: A Complete Language Model Project",
 topics=["1  Goal, data and measure", "2  A baseline", "3  The model", "4  Choosing how it writes", "5  Test, inspect, use"], at=[3, 4, 5, 6, 7])
add("flow", ["Here is the path of the whole project.",
 "We start with raw text, and we clean and split it.",
 "We build a simple baseline, so that we have a number to beat.",
 "We train the real model, and choose between a few versions.",
 "And we test it once, and put it to use.",
 "Notice how little of this path is about the network itself. Most of a real project is data, measurement and careful choices. That is what this unit is about."],
 ch="The path", head="The path of the project", steps=["Raw text:\nclean, split", "Baseline:\na number to beat", "Model:\ntrain, choose", "Test once,\nthen use"], note="Most of the work is data, measurement and choices", at=[1, 2, 3, 4, 5])

# ---------------- Lesson 1
section(1, "Goal, Data and Measure", "decide what success means before you train",
 ["Lesson 1. Goal, data and measure.", "Before you train anything, decide what you want, look at your data, and decide how you will know that the model is good."], "Lesson 1: Goal, data and measure")
add("bullets", ["Here is our goal. We have a text of short recipe lines, and we want a model that writes new ones.",
 "The lines must be correct. A soup is boiled. It is not baked.",
 "They must be new. A model that only repeats its training text has learned nothing useful.",
 "And they must be varied. One good line, written a thousand times, is not a writer.",
 "Three words, then: correct, new and varied. Each of them will become a number that we can measure."],
 ch="The goal", head="The goal: a model that writes recipe lines",
 items=["Correct: every line follows the rules", "New: lines that are not in the training text", "Varied: many different lines", "Each one will become a number"])
code("The world behind the text", ["A real project starts with a file of text that somebody collected. To keep this course self-contained, a small program will write our raw text instead. Here is the little world it describes. Six dishes, and each one is cooked in one way. Soup and stew are boiled. Cake and bread are baked. Salad and jelly are chilled.",
 "Each dish has five ingredients. Notice that some are shared. Onions go into soup and into stew. Sugar goes into cake and into jelly. So an ingredient alone does not tell you the dish.",
 "This line turns each string into a list of words.",
 "And there are two verbs, and three ways to end a line."],
 WORLD, [],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5, 6, 7, 8, 9]}, {"hl": [10, 11]}, {"hl": [12, 13]}], ch="The world behind the text", pre=IMP, maxh=6.0, y=-0.6)
code("One messy line", ["The function messy writes one raw line. It picks a dish,",
 "two different ingredients of that dish, a verb and an ending.",
 "And it builds the line. For example: soup, mix peas and corn, boil well. The cooking method comes from the dish.",
 "Then it adds the kind of mess that real text has. One line in five starts with a capital letter.",
 "And one in ten has extra spaces around it."],
 MESSY1, [],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8, 9]}, {"hl": [10, 11, 12]}], ch="One messy line", pre=IMP + WORLD, maxh=6.0, y=-0.6)
code("The raw text", ["Now the raw text. Six hundred messy lines,",
 "with an empty line after every twenty-five,",
 "joined into one long string.",
 "It has about twenty-four thousand characters.",
 "Always look at your raw data. Here are the first six lines. An empty line. A normal line. Two lines with capital letters. Another normal line. And the last one has spaces at both ends. From here on, we forget how the text was made. It is simply the file we were given."],
 MESSY2 + ["print(len(raw))", 'for s in raw.split("\\n")[:6]:', "    print(repr(s))"],
 ["24188", "''", "'bread: use salt and flour, bake well.'", "'Cake: mix butter and sugar, bake well.'", "'Stew: mix beef and beans, boil gently.'", "'soup: mix onions and leeks, boil gently.'", "'  salad: use olives and herbs, chill well. '"],
 [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [5], "out": 1}, {"hl": [6, 7], "out": 7}], ch="The raw text", pre=IMP + WORLD + MESSY1, maxh=6.3, y=-0.65)
worked(1, "clean, split and measure", "Clean the raw text, split it into training,\nvalidation and test lines, and write the\nfunction that checks one line.", "strip, lower, set; 80 / 10 / 10; check",
 ["Let's work through an example. We'll clean the raw text, and split it into training, validation and test lines.",
  "And we'll write the function that checks whether one line is correct."])
code("Clean the text", ["Cleaning. Split the raw text into lines. Strip the spaces from each one, and make it lower case.",
 "Drop the empty lines.",
 "Six hundred lines are left.",
 "Now the step that is easy to forget: remove the duplicates. A set keeps each line once.",
 "Four hundred and seven different lines. One hundred and ninety-three were repeats. Why does that matter? Because we are about to split the lines into training and test. If the same line lands in both, the test asks the model about something it has already seen, and the score looks better than it is. That is called leakage."],
 CLEAN_SHOW, ["600", "407"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3], "out": 1}, {"hl": [4]}, {"hl": [5], "out": 2}], ch="Clean the text", pre=RAWTEXT)
code("Split the lines", ["Now the split. Shuffle the lines, with a fixed seed, so that the split is the same every time.",
 "Eighty percent will be for training, ten for validation, and ten for the test.",
 "Cut the list in three.",
 "Three hundred and twenty-five lines for training, forty-one for validation, and forty-one for the test. We split whole lines, not characters, so no line is cut in the middle, and no test line is in the training set."],
 SPLIT + ["print([len(p) for p in parts])"], ["[325, 41, 41]"],
 [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [5], "out": 1}], ch="Split the lines", pre=RAWTEXT + CLEAN)
code("From lines to tokens", ["Tokens. As in Unit 5, one token is one character. The vocabulary is every character that appears in the clean text.",
 "The dictionary s to i gives each character its id.",
 "Encode joins a list of lines, with a new line after each, and returns the ids as a tensor.",
 "We encode the three parts.",
 "Twenty-nine characters in the vocabulary. About thirteen thousand tokens for training, and about sixteen hundred each for validation and test. That is a small text. It will train in half a minute."],
 TOKS + ["print(V, len(train), len(val), len(test))"], ["29 12992 1655 1644"],
 [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4, 5, 6]}, {"hl": [7]}, {"hl": [8], "out": 1}], ch="From lines to tokens", pre=RAWTEXT + CLEAN + SPLIT)
code("The measure: check one line", ["Now the measure. The loss will tell us how well a model predicts. But our goal was correct lines, so we need a function that checks a line. This is where knowledge of the subject goes into the project. Check removes the punctuation, and splits the line into words.",
 "A correct line has exactly seven words.",
 "Give them names. Then rebuild the line from the words. If the result is not identical to the line, or the dish is unknown, the form is wrong.",
 "The verb and the ending must be known as well.",
 "Now the rules. Both ingredients must belong to the dish.",
 "They must be different.",
 "And the method must be the method of the dish.",
 "If all of that holds, the line is O K. Notice that check does not just say yes or no. It names the kind of mistake. That will be very useful at the end."],
 CHECK, [],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6, 7, 8, 9]}, {"hl": [10, 11]}, {"hl": [12, 13]}, {"hl": [14, 15]}, {"hl": [16, 17]}, {"hl": [18]}], ch="The measure: check one line", pre=D0, maxh=6.3, y=-0.65)
code("Try the checker", ["Always test a measure before you trust it. Here are five lines. The first is correct. The second uses peas twice. The third puts milk into a soup. The fourth bakes the soup. And the last is not a recipe line at all.",
 "Check each one.",
 "O K. Twice. Ingredient. Method. Form. Exactly as expected.",
 "And one more test: how many of our clean lines pass?",
 "All four hundred and seven. So the data and the measure agree."],
 ["t = [", ' "soup: mix peas and corn, boil well.",', ' "soup: mix peas and peas, boil well.",', ' "soup: mix peas and milk, boil well.",', ' "soup: mix peas and corn, bake well.",', ' "soup, peas, corn."]', "for s in t:", "    print(check(s))", 'print(sum(check(s) == "ok" for s in lines))'],
 ["ok", "twice", "ingredient", "method", "form", "407"],
 [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [6, 7]}, {"hl": [6, 7], "out": 5}, {"hl": [8]}, {"hl": [8], "out": 6}], ch="Try the checker", pre=D1, maxh=6.3, y=-0.65)
add("table", ["Step by step.",
 "The raw text had six hundred lines, with capitals, spaces and empty lines.",
 "After cleaning and removing duplicates, four hundred and seven different lines.",
 "Split by line: three hundred and twenty-five, forty-one and forty-one.",
 "And two measures: the loss, and the check function for correct lines."],
 ch="Step by step", head="Step by step: data and measure", cols=["Step", "Result"], widths=[7.0, 5.5],
 rows=[["Raw text", "600 messy lines"], ["Clean, no duplicates", "407 lines"], ["Split by line", "325 / 41 / 41"], ["Measures", "loss, and check"]])
tips(["Result: 407 clean lines, split 325 / 41 / 41", "Tip: remove duplicates before you split", "Tip: test your measure on lines you wrote"],
 ["The result: four hundred and seven clean lines, split into three hundred and twenty-five, forty-one and forty-one.",
  "A tip. Remove duplicates before you split. Otherwise the test set leaks into the training set.",
  "Another tip. Test your measure on a few lines that you wrote yourself, right and wrong, before you use it on a model."])
mistakes(["Training before deciding what success is", "Splitting first, removing duplicates later", "Trusting the loss alone"],
 ["Three mistakes to avoid.", "First, training before you have decided what success means.",
  "Second, splitting first, and removing duplicates later. By then, the leak has happened.",
  "Third, trusting the loss alone. A low loss does not guarantee correct lines, as we'll see."])
practice("The same line is in the training set\nand in the test set. What goes wrong?",
 "The test score is too good: the model\nis tested on a line it has memorised.",
 ["Your turn.", "The same line is in the training set and in the test set. What goes wrong?", "Pause and think.",
  "The test score is too good.", "The model is tested on a line that it may simply have memorised. That is leakage."], a_at=3)

# ---------------- Lesson 2
section(2, "A Baseline", "a simple model gives you a number to beat",
 ["Lesson 2. A baseline.", "A baseline is the simplest model that could possibly work. Build it first, and you'll know what your real model is worth."], "Lesson 2: A baseline")
add("bullets", ["Why build a simple model, when we already know how to build a GPT?",
 "Because a number means nothing on its own. Is a loss of zero point three good? Compared with what?",
 "Because it tests the whole pipeline. If the data, the measure or the writing function is broken, you find out in seconds, not after a long training run.",
 "And because sometimes the simple model is good enough, and you are finished.",
 "Our baseline is the bigram model from Unit 1: predict the next character from the current character only, by counting."],
 ch="Why a baseline?", head="Why build a baseline first?",
 items=["A number needs something to compare with", "It tests the whole pipeline, cheaply", "Sometimes simple is good enough", "Ours: the bigram model from Unit 1"])
code("A counting baseline", ["The bigram baseline. C is a table of counts, with one row and one column for every character. We start every count at one, so that no probability is ever zero.",
 "Walk through the training text, and count each pair: this character, then that one.",
 "Divide each row by its sum. Now row x holds the probabilities of the next character, after x.",
 "Here is a neat trick. We wrap the table in a module with the same interface as our GPT. It has a context length, T, of one.",
 "And when it is given ids, it returns scores: the logs of the probabilities. So every function that works with the GPT will work with the baseline too.",
 "Make one, and measure its validation loss with the estimate function from Unit 5.",
 "One point six five six. For comparison, a blind guess among twenty-nine characters would give three point three seven. So counting pairs already helps a lot."],
 BIG + ["print(estimate(base, val))"], ["1.656"],
 [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3]}, {"hl": [4, 5]}, {"hl": [6, 7]}, {"hl": [8, 9]}, {"hl": [9], "out": 1}], ch="A counting baseline", pre=D1)
code("The write function", ["Now the writing. One line writes a single line, with any model, at a given temperature, and with an optional start.",
 "The text begins with the new line character, and then the start. The loop runs until the line is sixty characters long, as a safety limit.",
 "Take the last T characters as the context, and ask the model for the scores of the next character.",
 "Divide by the temperature, apply softmax, and draw one character. That is temperature sampling, from Unit 6.",
 "If the model writes a new line, the line is finished. Otherwise, add the character and go on.",
 "Return the text, without the new line at its start.",
 "And write simply calls one line n times, and returns the list of lines."],
 WRITE, [],
 [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4, 5]}, {"hl": [6, 7]}, {"hl": [8, 9, 10]}, {"hl": [11]}, {"hl": [12, 13, 14]}], ch="The write function", pre=D1 + BIG, maxh=6.0, y=-0.6)
worked(2, "measure the baseline", "Write 200 lines with the baseline.\nHow many are correct, how many are\ndifferent, and how many are new?", "report(base)",
 ["Let's work through an example. We'll write two hundred lines with the baseline.",
  "And we'll count how many are correct, how many are different, and how many are new."])
code("The report function", ["Report turns our three goals into three numbers. Seen is the set of training lines.",
 "The function fixes the seed, so that every model is judged with the same random draws, and writes n lines.",
 "It keeps the lines that pass the check.",
 "New are the correct lines that are not in the training set.",
 "And it returns three numbers: how many lines are correct, how many of those are different from each other, and how many are new.",
 "Now the baseline. Zero, zero, zero. Not a single correct line in two hundred.",
 "Let's look at three of them.",
 "It has learned which letters like to follow each other, and nothing more. So here is our starting point: a loss of one point six five six, and no correct lines."],
 REPORT + ["print(report(base))", "torch.manual_seed(1)", "for s in write(base, 3):", "    print(s[:44])"],
 ["(0, 0, 0)", "jese uge f, f ceamiouserbendsloix s and bean", "cakeeaslly.", "sake we ban boil."],
 [{"hl": [0]}, {"hl": [1, 2, 3]}, {"hl": [4]}, {"hl": [5]}, {"hl": [6]}, {"hl": [7], "out": 1}, {"hl": [8, 9, 10]}, {"hl": [8, 9, 10], "out": 4}], ch="The report function", pre=D1 + BIG + WRITE, maxh=6.3, y=-0.65)
add("table", ["Step by step.",
 "The baseline predicts from one character of context.",
 "Its validation loss is one point six five six.",
 "And none of its two hundred lines is correct. This is the number to beat."],
 ch="Step by step", head="Step by step: the baseline", cols=["Measure", "Bigram baseline"], widths=[7.0, 5.0],
 rows=[["Context", "1 character"], ["Validation loss", "1.656"], ["Correct lines, of 200", "0"]])
tips(["Result: loss 1.656, and 0 correct lines of 200", "Tip: give every model the same interface", "Tip: fix the seed when you compare models"],
 ["The result: a loss of one point six five six, and zero correct lines out of two hundred.",
  "A tip. Give every model the same interface. Then one write function and one report function serve them all.",
  "Another tip. Fix the seed when you compare models. Then a difference in the numbers comes from the models, and not from luck."])
mistakes(["Skipping the baseline", "Judging a writer by a single line", "A different measure for every model"],
 ["Three mistakes to avoid.", "First, skipping the baseline. Without it, you can't tell whether your model is good, or whether the task is just easy.",
  "Second, judging a writer by a single line. Write hundreds, and count.",
  "Third, using a different measure for every model. Then nothing can be compared."])
practice("The baseline's loss is 1.656. A blind\nguess gives 3.37. Why is the baseline\nbetter, with zero correct lines?",
 "It knows which letter tends to follow\nwhich. A whole line needs far more.",
 ["Your turn.", "The baseline's loss is one point six five six, and a blind guess gives three point three seven. Why is the baseline so much better, when it writes zero correct lines?", "Pause and think.",
  "It knows which letter tends to follow which, and that makes each single guess better.", "But a correct line needs dozens of good choices in a row, and a memory of the dish. One character of context is not enough for that."], a_at=3)

# ---------------- Lesson 3
section(3, "The Model", "train a few versions, and choose on the validation set",
 ["Lesson 3. The model.", "Now we bring in the GPT. We'll train three versions, change one thing at a time, and choose with the validation set."], "Lesson 3: The model")
add("bullets", ["The model is the GPT from Unit 5, with the same classes and the same fit function. Nothing in that code has to change, and that is the point of writing general code.",
 "What we can choose is its shape. First, the context length: how many characters the model can look back.",
 "Second, the width: the size of each vector inside the model.",
 "We'll change one thing at a time. If you change two things at once, and the result improves, you don't know which of them helped.",
 "And every version is judged on the validation set, never on the test set. The test set stays locked away until the very end."],
 ch="The plan", head="The plan for the model",
 items=["The GPT and fit function from Unit 5", "Choice 1: the context length", "Choice 2: the width", "Change one thing at a time", "Judge on validation, never on test"])
code("A short context", ["Our first GPT has a context of sixteen characters. Width thirty-two, four heads, two blocks.",
 "Train it for two thousand five hundred steps, without printing the progress.",
 "Its validation loss is zero point three five three. The baseline had one point six five six. That is a huge step.",
 "And the report.",
 "Eighty-three correct lines out of two hundred. Far better than zero, but more than half of the lines are still wrong.",
 "Let's see why.",
 "Look at the first line. It is broken, and the jelly is baked. And the second: salad, mix butter and juice. Butter belongs to a cake, and juice to a jelly. By the time the model chooses the ingredients and the method, the dish is more than sixteen characters back. It can no longer see what it is cooking."],
 ["torch.manual_seed(0)", "small = GPT(V, 32, 4, 2, 16)", "fit(small, 2500, show=False)", "print(estimate(small, val))", "print(report(small))", "torch.manual_seed(1)", "for s in write(small, 3):", "    print(s)"],
 ["0.353", "(83, 68, 34)", "jelly: use lemon and sugar, s, bake gently.", "salad: mix butter and juice, chill gently.", "soup: mix corn and onions, boil gently."],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3], "out": 1}, {"hl": [4]}, {"hl": [4], "out": 2}, {"hl": [5, 6, 7]}, {"hl": [5, 6, 7], "out": 5}], ch="A short context", pre=D2, maxh=6.3, y=-0.65)
worked(3, "a longer context", "The longest line has 43 characters.\nTrain the same GPT with a context of 48,\nand compare it with the first one.", "GPT(V, 32, 4, 2, 48)",
 ["Let's work through an example. The longest line in our text has forty-three characters.",
  "So we'll train the same GPT with a context of forty-eight, which covers a whole line, and compare."])
code("A context of 48", ["The same model, with one change: the context is forty-eight.",
 "Train it, and this time watch the progress. The columns are the step, the training loss and the validation loss.",
 "Both losses fall together, down to zero point two three one and zero point two three four. They are almost equal, so the model is not overfitting.",
 "The report.",
 "One hundred and sixty correct lines out of two hundred. One hundred and thirty-seven of them are different, and fifty-eight are new. One change, and the number of correct lines has almost doubled.",
 "Save the weights, so that we don't have to train this model again."],
 ["torch.manual_seed(0)", "model = GPT(V, 32, 4, 2, 48)", "fit(model, 2500)", "print(report(model))", 'torch.save(model.state_dict(), "c48.pt")'],
 ["0 3.394 3.375", "500 0.294 0.297", "1000 0.246 0.245", "1500 0.243 0.25", "2000 0.234 0.235", "2500 0.231 0.234", "(160, 137, 58)"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [2], "out": 6}, {"hl": [3]}, {"hl": [3], "out": 7}, {"hl": [4], "out": 7}], ch="A context of 48", pre=D2, maxh=6.3, y=-0.65)
code("A wider model", ["Can we do better with a bigger model? Change one thing again: the width goes from thirty-two to sixty-four. That gives the model almost four times as many weights.",
 "Train it in the same way.",
 "Look at the last line. The training loss is lower than before. But the validation loss is not. It stopped falling after step fifteen hundred, and then went up a little. The model has started to memorise the training lines. That is overfitting.",
 "The report.",
 "It does write a few more correct lines. But fewer of them are different, and fewer are new."],
 ["torch.manual_seed(0)", "wide = GPT(V, 64, 4, 2, 48)", "fit(wide, 2500)", "print(report(wide))"],
 ["0 3.229 3.236", "500 0.245 0.243", "1000 0.231 0.24", "1500 0.226 0.229", "2000 0.219 0.231", "2500 0.217 0.237", "(170, 129, 52)"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [2], "out": 6}, {"hl": [3]}, {"hl": [3], "out": 7}], ch="A wider model", pre=D2)
add("table", ["Keep a record of every model you train. Here is ours.",
 "The baseline: a loss of one point six five six, and no correct lines.",
 "The GPT with a context of sixteen: zero point three five three, and eighty-three correct lines.",
 "With a context of forty-eight: zero point two three four, and one hundred and sixty.",
 "And the wide model: zero point two three seven, and one hundred and seventy, with almost four times the weights."],
 ch="Keep a record", head="Keep a record", cols=["Model", "Weights", "Val loss", "Correct"], widths=[4.6, 2.8, 2.6, 2.6],
 rows=[["Bigram baseline", "841", "1.656", "0"], ["GPT, context 16", "27,677", "0.353", "83"], ["GPT, context 48", "28,701", "0.234", "160"], ["GPT, wide", "106,525", "0.237", "170"]])
add("bullets", ["Which model do we keep? We choose the GPT with a context of forty-eight and a width of thirty-two.",
 "It has the lowest validation loss.",
 "The wide model writes a few more correct lines at this temperature, but it has begun to overfit, and it produces fewer new lines. And we'll deal with correctness in the next lesson, in a much cheaper way.",
 "When two models are this close, take the smaller one. It is faster, cheaper, and has less room to memorise.",
 "Notice that the longer context mattered far more than the extra weights. The right shape for the data beats sheer size."],
 ch="Which model?", head="Which model do we keep?",
 items=["Chosen: context 48, width 32", "Lowest validation loss", "The wide model has begun to overfit", "When it is close, take the smaller model", "The right shape beats sheer size"])
code("How low can the loss go?", ["Our loss is zero point two three four. Is that good? Here, for once, we can work out the best possible loss. Count the correct lines that exist. Six dishes. Twenty ordered pairs of ingredients for each. Two verbs. Three endings.",
 "And the average length of a line, with its new line character.",
 "Seven hundred and twenty possible lines, of forty characters on average.",
 "Even a perfect model can't know which of the seven hundred and twenty lines comes next. The loss for that choice is the log of seven hundred and twenty. Spread it over the characters of a line.",
 "Zero point one six four. No model can do better on this text, because part of the text is truly random. So the loss never reaches zero. We went from one point six five six to zero point two three four, and the floor is at zero point one six four. Most of the distance is covered."],
 ["import math", "ways = 6 * 20 * 2 * 3", "per_line = len(text) / len(lines)", "print(ways, round(per_line, 1))", "floor = math.log(ways) / per_line", "print(round(floor, 3))"],
 ["720 40.0", "0.164"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3], "out": 1}, {"hl": [4]}, {"hl": [5], "out": 2}], ch="How low can the loss go?", pre=D0)
tips(["Result: context 48 chosen, val loss 0.234", "Tip: change one thing at a time", "Tip: a loss has a floor. It is not zero"],
 ["The result: we keep the GPT with a context of forty-eight, with a validation loss of zero point two three four.",
  "A tip. Change one thing at a time, and write down every result.",
  "Another tip. Remember that a language model's loss has a floor, and the floor is not zero. Text is partly unpredictable."])
mistakes(["Choosing the model on the test set", "Assuming that bigger is better", "Changing two things at once"],
 ["Three mistakes to avoid.", "First, choosing the model on the test set. Then the test is no longer a fair test.",
  "Second, assuming that a bigger model is a better one. On small data, it mostly memorises more.",
  "Third, changing two things at once, and not knowing which one helped."])
practice("Training loss keeps falling, but the\nvalidation loss starts to rise.\nWhat is happening?",
 "Overfitting: the model is memorising\nthe training text.",
 ["Your turn.", "The training loss keeps falling, but the validation loss starts to rise. What is happening?", "Pause and think.",
  "Overfitting.", "The model is memorising the training text, instead of learning its rules."], a_at=3)

# ---------------- Lesson 4
section(4, "Choosing How It Writes", "pick the decoding with a rule, not by eye",
 ["Lesson 4. Choosing how it writes.", "The model is trained. But how it writes still depends on the decoding. That is a choice too, and we'll make it with numbers."], "Lesson 4: Choosing how it writes")
add("bullets", ["In Unit 6, you saw that the temperature changes the writing. A low temperature is safe and repetitive. A high temperature is varied, and makes more mistakes.",
 "So which one do we use? We don't choose by reading a few lines and going with a feeling.",
 "We write the rule down first. At least ninety percent of the lines must be correct.",
 "And among the settings that pass, we take the one with the most different lines.",
 "Fixing the rule before you look at the numbers keeps you honest. Otherwise, it is tempting to pick the rule that makes your favourite look best."],
 ch="A rule first", head="Write the rule down first",
 items=["Temperature trades safety for variety", "Don't choose by reading a few lines", "Rule: at least 90% correct lines", "Then: the most different lines", "Fix the rule before you look"])
worked(4, "choose the temperature", "Try four temperatures on the chosen model.\nApply the rule: at least 90% correct,\nthen the most different lines.", "report(model, temp)",
 ["Let's work through an example. We'll try four temperatures on the chosen model.",
  "And we'll apply the rule: at least ninety percent correct, and then the most different lines."])
code("Four temperatures", ["One loop. For each temperature, print the report: correct lines, different lines and new lines, out of two hundred.",
 "At a temperature of one: one hundred and sixty correct. That is eighty percent, so it fails the rule.",
 "At zero point eight: one hundred and eighty correct, which is exactly ninety percent. One hundred and thirty-eight different lines, and sixty new ones.",
 "At zero point five: one hundred and ninety-five correct, but only one hundred and twenty-one different.",
 "And at zero point two: almost every line is correct, but only thirty-two are different. The model keeps writing its favourite lines."],
 ["for temp in (1.0, 0.8, 0.5, 0.2):", "    print(temp, report(model, temp))"],
 ["1.0 (160, 137, 58)", "0.8 (180, 138, 60)", "0.5 (195, 121, 54)", "0.2 (198, 32, 10)"],
 [{"hl": [0, 1]}, {"hl": [1], "out": 1}, {"hl": [1], "out": 2}, {"hl": [1], "out": 3}, {"hl": [1], "out": 4}], ch="Four temperatures", pre=D3)
add("table", ["Step by step.",
 "A temperature of one fails the rule, with eighty percent correct.",
 "Zero point eight passes, with the most different lines.",
 "Zero point five passes, with fewer different lines.",
 "And zero point two passes, but with very little variety. So the rule picks zero point eight."],
 ch="Step by step", head="Step by step: the temperature", cols=["Temp", "Correct", "Different", "Passes?"], widths=[2.4, 3.0, 3.2, 3.6],
 rows=[["1.0", "160", "137", "No: 80%"], ["0.8", "180", "138", "Yes, chosen"], ["0.5", "195", "121", "Yes"], ["0.2", "198", "32", "Yes"]])
tips(["Result: temperature 0.8", "Tip: decoding is part of the model you ship", "Tip: measure variety as well as correctness"],
 ["The result: a temperature of zero point eight.",
  "A tip. The decoding is part of the model that you ship. Choose it as carefully as the weights, and write it down.",
  "Another tip. Measure variety as well as correctness. On correctness alone, the lowest temperature always wins, and you get a model that repeats itself."])
mistakes(["Choosing a temperature by reading five lines", "Choosing the rule after seeing the numbers", "Tuning the temperature on the test set"],
 ["Three mistakes to avoid.", "First, choosing a temperature by reading five lines.",
  "Second, choosing the rule after you have seen the numbers.",
  "Third, tuning the temperature on the test set. The temperature is a choice, like the context length. It belongs to validation."])
practice("If the rule only asked for the most\ncorrect lines, which temperature would\nwin, and what would be wrong with it?",
 "0.2 would win: 198 correct, but only\n32 different lines. It repeats itself.",
 ["Your turn.", "If the rule only asked for the most correct lines, which temperature would win, and what would be wrong with it?", "Pause and think.",
  "Zero point two would win, with one hundred and ninety-eight correct lines.", "But only thirty-two of them are different. The model would repeat itself."], a_at=3)

# ---------------- Lesson 5
section(5, "Test, Inspect, Use", "finish the project properly",
 ["Lesson 5. Test, inspect, use.", "The model is chosen, and so is the decoding. Now we finish the project properly."], "Lesson 5: Test, inspect, use")
add("flow", ["Four steps finish a project.",
 "Test once. All the choices are made, so the test set can finally be opened.",
 "Inspect the mistakes. A score tells you how often the model is wrong. Only the mistakes tell you why.",
 "Save the model, with everything that is needed to load it again.",
 "And use it: wrap it in a function that does a real job."],
 ch="Four steps", head="Four steps to finish", steps=["Test\nonce", "Inspect the\nmistakes", "Save\nand load", "Use"], note="The test comes after every choice has been made", at=[1, 2, 3, 4, 4])
worked(5, "finish the recipe writer", "Test the chosen model once. Sort its\nmistakes by kind. Save it, load it,\nand write a recipe for every dish.", "estimate, check, Counter, torch.save, cook",
 ["Let's work through an example. We'll test the chosen model once, and sort its mistakes by kind.",
  "Then we'll save it, load it, and write a recipe for every dish."])
code("Test once", ["The test. First the loss, on validation and on test.",
 "Zero point two three four, and zero point two four eight. The test loss is a little higher, which is normal, because we chose the model on the validation set.",
 "Now a harder test. Take each of the forty-one test lines, which the model has never seen.",
 "Cut it after the ingredients, and let the model finish it, with a very low temperature. It has to add the right method for the dish.",
 "Count the correct results.",
 "Forty-one out of forty-one.",
 "Here is the last prompt, and what the model added. On lines it never saw, it reads the dish at the start and cooks it the right way. It has learned the rule, not the lines."],
 ["print(estimate(model, val))", "print(estimate(model, test))", "torch.manual_seed(2)", "hits = 0", "for s in parts[2]:", '    cut = s.index(",") + 2', "    out = write(model, 1, 0.1, s[:cut])[0]", '    hits += check(out) == "ok"', "print(hits, len(parts[2]))", "print(s[:cut])", "print(out)"],
 ["0.234", "0.248", "41 41", "bread: use yeast and water, ", "bread: use yeast and water, bake slowly."],
 [{"hl": [0, 1]}, {"hl": [0, 1], "out": 2}, {"hl": [2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8]}, {"hl": [8], "out": 3}, {"hl": [9, 10], "out": 5}], ch="Test once", pre=D3, maxh=6.3, y=-0.65)
code("Sort the mistakes", ["Now, inspect. Write one thousand lines at our temperature.",
 "Check every one, and count the kinds of result. Counter is from Python's standard library.",
 "Print them, the most common first.",
 "Eight hundred and seventy-two lines are O K. And look at the mistakes. The most common one, by far, is twice: the same ingredient, used two times. The method is wrong in a single line out of a thousand."],
 ["from collections import Counter", "torch.manual_seed(2)", "out = write(model, 1000, 0.8)", "kinds = Counter(check(s) for s in out)", "for kind, count in kinds.most_common():", "    print(kind, count)"],
 ["ok 872", "twice 69", "form 34", "ingredient 24", "method 1"],
 [{"hl": [1, 2]}, {"hl": [0, 3]}, {"hl": [4, 5]}, {"hl": [4, 5], "out": 5}], ch="Sort the mistakes", pre=D3)
code("Look at the mistakes", ["Numbers are not enough. Read some of the mistakes. For three kinds, print the first example.",
 "Twice: the same ingredient on both sides of the word and.",
 "Ingredient: one that belongs to another dish.",
 "And form: a line that is broken. This one starts in the middle."],
 ['for kind in ("twice", "ingredient", "form"):', "    bad = [s for s in out if check(s) == kind]", "    print(kind)", '    print(" ", bad[0])'],
 ["twice", "  salad: mix cheese and cheese, chill gently.", "ingredient", "  salad: use cheese and juice, chill slowly.", "form", "  s, boil slowly."],
 [{"hl": [0, 1, 2, 3]}, {"hl": [2, 3], "out": 2}, {"hl": [2, 3], "out": 4}, {"hl": [2, 3], "out": 6}], ch="Look at the mistakes", pre=D3 + ["torch.manual_seed(2)", "out = write(model, 1000, 0.8)"], maxh=6.3, y=-0.65)
add("bullets", ["What do the mistakes tell us?",
 "The method is almost never wrong. The rule that links the dish to the method is learned, even though the two are thirty characters apart. That is attention at work.",
 "The weak spot is the repeated ingredient. To avoid it, the model must notice what it has just written, and then avoid it. Nothing in the training text ever shows it a wrong line, so it has to work this out from what is missing.",
 "Now we know where to work: more data, longer training, or a slightly lower temperature.",
 "Or the cheapest fix of all. We already have a function that recognises a bad line. So let the program check each line, and write another one when the check fails."],
 ch="What the mistakes tell us", head="What the mistakes tell us",
 items=["The method is almost never wrong", "Weak spot: the same ingredient twice", "Options: more data, more training", "Cheapest: check the output, and retry"])
code("Save and load", ["Save the model. The weights alone are not enough. To use the model later, we also need the vocabulary, so we pack both into one dictionary,",
 "and save it.",
 "Now pretend that this is a new program, on another day. Load the package.",
 "Build a network of the right shape. The vocabulary size comes from the package.",
 "Load the weights into it.",
 "And check that it is the same model.",
 "A test loss of zero point two four eight, as before. Always run this check. A model that can't be loaded correctly is not finished."],
 PACK + ["print(estimate(chef, test))"], ["0.248"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [4]}, {"hl": [5]}, {"hl": [6]}, {"hl": [6], "out": 1}], ch="Save and load", pre=D3)
code("Use it: cook", ["Finally, the function that a user would call. Cook takes the name of a dish. The prompt is the dish and a colon.",
 "It asks the model for one line that begins with the prompt, at our chosen temperature.",
 "If the line passes the check, it is returned.",
 "If not, the function tries again, up to ten times. This is the check and retry idea. Real systems do the same thing: they don't trust a model's output blindly, they validate it.",
 "One recipe for each of the six dishes.",
 "Six lines, and every one of them is correct. The prompt chooses the dish, the model writes, and the check guarantees the result."],
 COOK + ["torch.manual_seed(3)", "for dish in how:", "    print(cook(dish))"],
 ["soup: use peas and leeks, boil slowly.", "stew: mix onions and leeks, boil slowly.", "cake: use milk and eggs, bake slowly.", "bread: use yeast and seeds, bake gently.", "salad: mix cheese and nuts, chill slowly.", "jelly: mix juice and fruit, chill gently."],
 [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4, 5]}, {"hl": [2, 6]}, {"hl": [7, 8, 9]}, {"hl": [7, 8, 9], "out": 6}], ch="Use it: cook", pre=D3 + PACK, maxh=6.3, y=-0.65)
add("bullets", ["One step is left: describe the model. Anyone who uses it should know these things.",
 "What it is: a character-level GPT, with twenty-eight thousand seven hundred and one weights, and a context of forty-eight.",
 "What it was trained on: three hundred and twenty-five recipe lines.",
 "How good it is: a test loss of zero point two four eight, and eighty-seven percent correct lines at a temperature of zero point eight.",
 "And its limits. It knows six dishes, and only this one form of sentence. It sometimes repeats an ingredient, so its output should be checked. An honest list of limits is part of a finished model."],
 ch="Describe the model", head="Describe the model",
 items=["What: character GPT, 28,701 weights", "Data: 325 recipe lines", "Quality: test loss 0.248, 87% correct", "Limits: six dishes, may repeat an ingredient"])
add("table", ["Step by step.",
 "The test loss is zero point two four eight, close to the validation loss.",
 "On test lines it never saw, the model added the right method forty-one times out of forty-one.",
 "Of one thousand written lines, eight hundred and seventy-two are correct, and the main mistake is a repeated ingredient.",
 "And with check and retry, every line that the cook function returned was correct."],
 ch="Step by step", head="Step by step: finishing", cols=["Step", "Result"], widths=[6.4, 6.0],
 rows=[["Test loss", "0.248"], ["Finish unseen lines", "41 of 41"], ["1000 lines written", "872 ok, 69 twice"], ["cook, with check", "6 of 6 correct"]])
tips(["Result: test loss 0.248, 41 of 41, 87% correct", "Tip: sort mistakes by kind, then read them", "Tip: save the vocabulary with the weights"],
 ["The result: a test loss of zero point two four eight, forty-one out of forty-one, and eighty-seven percent correct lines.",
  "A tip. Sort the mistakes by kind, and then read some of each kind.",
  "Another tip. Save the vocabulary with the weights. Without it, the weights are just numbers."])
mistakes(["Testing again after every change", "Reporting a score, and no mistakes", "Trusting a model's output without a check"],
 ["Three mistakes to avoid.", "First, testing again after every change. Then you are tuning on the test set.",
  "Second, reporting a score, without ever looking at the mistakes.",
  "Third, trusting a model's output without a check, when a check is possible."])
practice("Why is 'check and retry' cheaper than\ntraining a better model?",
 "No new data and no training: only a\nfew more lines are written.",
 ["Your turn.", "Why is check and retry cheaper than training a better model?", "Pause and think.",
  "It needs no new data and no training.", "The program only writes a few more lines, and keeps the ones that pass."], a_at=3)

# ---------------- Capstone
add("section", ["Putting it all together.", "Here is the whole project as one program: from the raw text to a saved model that writes."],
 ch="Putting it all together: the project in one program", tag="Putting it all together", color="#ffd166", title="The Project in One Program", sub="from raw text to a model that writes")
add("flow", ["The program has four parts.",
 "Part one turns the raw text into tokens.",
 "Part two trains the model.",
 "Part three chooses the temperature.",
 "Part four tests, saves and uses the model.",
 "The classes, and the functions fit, estimate, check and write, are the ones you have seen. We won't repeat them."],
 ch="The plan", head="The plan", steps=["1 Text\nto tokens", "2 Train", "3 Choose the\ntemperature", "4 Test, save,\nuse"], note="GPT, fit, estimate, check and write as before", at=[1, 2, 3, 4, 5])
code("Part 1: clean and split", ["Part one. Clean the raw text: strip, lower case, drop empty lines, and remove duplicates.",
 "Then shuffle, and split the lines: eighty, ten, ten."],
 CLEAN + SPLIT, [],
 [{"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6, 7, 8]}], ch="Part 1: clean and split", pre=RAWTEXT)
code("Part 1: tokens", ["Still part one. Build the vocabulary from the text.",
 "And encode the three parts.",
 "Twenty-nine characters, and about thirteen thousand training tokens."],
 TOKS + ["print(V, len(train))"], ["29 12992"],
 [{"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6, 7]}, {"hl": [8], "out": 1}], ch="Part 1: tokens", pre=RAWTEXT + CLEAN + SPLIT)
code("Part 2: train", ["Part two. Fix the seed, and build the GPT that we chose: width thirty-two, four heads, two blocks, and a context of forty-eight.",
 "Train it for two thousand five hundred steps.",
 "And measure the validation loss.",
 "Zero point two three four. The same seed gives the same model as before."],
 ["torch.manual_seed(0)", "model = GPT(V, 32, 4, 2, 48)", "fit(model, 2500, show=False)", "print(estimate(model, val))"],
 ["0.234"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [3], "out": 1}], ch="Part 2: train", pre=D2)
code("Part 3: choose the temperature", ["Part three. Apply our rule in code. Start with no choice.",
 "For each temperature, get the report.",
 "If at least ninety percent of the two hundred lines are correct, and there are more different lines than in the best setting so far, keep this one.",
 "Print the winner.",
 "Zero point eight, with one hundred and thirty-eight different lines. The rule we wrote down is now a few lines of code, and anyone can run it again."],
 ["best, temp = 0, None", "for t in (1.0, 0.8, 0.5, 0.2):", "    ok, different, new = report(model, t)", "    if ok >= 180 and different > best:", "        best, temp = different, t", "print(temp, best)"],
 ["0.8 138"],
 [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5]}, {"hl": [5], "out": 1}], ch="Part 3: choose the temperature", pre=D3)
code("Part 4: test, save, use", ["Part four. Test once.",
 "Zero point two four eight.",
 "Save the weights and the vocabulary together.",
 "And use the model. Ask it for a cake, again and again, until a line passes the check.",
 "Print every attempt, with the result of its check.",
 "The first attempt uses milk twice, and the check says so. The second does the same. The third: cake, mix butter and sugar, bake slowly. O K. From a messy raw text to a tested, saved model that writes, and a program that checks what it has written. That is a complete language model project."],
 ["print(estimate(model, test))", 'pack = {"chars": chars,', '        "state": model.state_dict()}', 'torch.save(pack, "chef.pt")', "torch.manual_seed(4)", 'line = ""', 'while check(line) != "ok":', '    line = write(model, 1, temp, "cake: ")[0]', '    print(line, "|", check(line))'],
 ["0.248", "cake: mix milk and milk, bake well. | twice", "cake: use milk and milk, bake slowly. | twice", "cake: mix butter and sugar, bake slowly. | ok"],
 [{"hl": [0]}, {"hl": [0], "out": 1}, {"hl": [1, 2, 3], "out": 1}, {"hl": [4, 5, 6, 7], "out": 1}, {"hl": [8], "out": 1}, {"hl": [8], "out": 4}], ch="Part 4: test, save, use", pre=D3 + ["temp = 0.8"], maxh=6.3, y=-0.65)
add("table", ["Look at the journey of this project in numbers.",
 "The baseline: a loss of one point six five six, and no correct lines.",
 "The first GPT, with a short context: eighty-three correct lines in two hundred.",
 "A longer context: one hundred and sixty.",
 "The right temperature: one hundred and eighty.",
 "And with a check on the output: every line that is returned is correct. Each step was a small, measured decision."],
 ch="The journey", head="The journey of the project", cols=["Step", "Correct lines"], widths=[7.4, 5.0],
 rows=[["Bigram baseline", "0 of 200"], ["GPT, context 16", "83 of 200"], ["GPT, context 48", "160 of 200"], ["Temperature 0.8", "180 of 200"], ["With check and retry", "all returned lines"]])
add("table", ["And look at where each piece came from.",
 "Counting models and the loss: Units 1 and 2, together with tokens.",
 "A neural model, attention and the transformer block: Units 3 and 4.",
 "The GPT and its training loop: Unit 5.",
 "Sampling and temperature: Unit 6.",
 "And prompts, and adapting a model: Unit 7. Today's cook function is a prompt. You have used the whole course in one project."],
 ch="Where it all came from", head="Where it all came from", cols=["Piece", "Unit"], widths=[8.4, 3.6],
 rows=[["Counting model, loss, tokens", "1 and 2"], ["Neural model, attention, block", "3 and 4"], ["GPT and training loop", "5"], ["Sampling and temperature", "6"], ["Prompts, adapting a model", "7"]])
add("bullets", ["What changes when the model is truly large? Less than you might think.",
 "The tokens. Large models use pieces of words, built with byte pair encoding, as in Unit 2, with a vocabulary of tens of thousands of tokens instead of twenty-nine characters.",
 "The size. Billions of weights, dozens of blocks, and a context of many thousands of tokens.",
 "The data and the computing. A large part of the written internet, and thousands of processors, for weeks.",
 "But the idea is the one you programmed. Predict the next token. Measure the loss. Adjust the weights. Sample from the scores. A large language model is your small GPT, grown very large."],
 ch="At full scale", head="What changes at full scale?",
 items=["Tokens: pieces of words, not characters", "Size: billions of weights, long context", "Data and computing: enormous", "The idea: exactly the same"])
add("bullets", ["Let's collect the whole course in four lines.",
 "A language model predicts the next token, and it learns by lowering the loss of that prediction.",
 "A transformer uses attention, so that every token can look back at the tokens that matter.",
 "Writing is sampling: one token at a time, with choices such as temperature.",
 "And a project is a chain of measured decisions: clean data, a baseline, validation, one test, and an honest look at the mistakes."],
 ch="The course in four lines", head="The course in four lines",
 items=["Predict the next token. Lower the loss", "Attention lets tokens look back", "Writing is sampling, one token at a time", "A project is a chain of measured decisions"])
practice("You want the model to know a seventh\ndish. Which parts of the project must\nyou run again?",
 "All of them: new text, clean, split,\ntrain, choose, test. And update check.",
 ["One last question.", "You want the model to know a seventh dish. Which parts of the project must you run again?", "Pause and think.",
  "All of them. New text, cleaning, the split, training, the choices and the test.", "And the check function must learn the new dish too. That is why it pays to have the whole project in one program."], a_at=3)
add("outro", ["That's Unit 8, and that's Large Language Models. You started by counting pairs of words, and you finished with a transformer that you built, trained, tested and put to work yourself.",
 "If this course helped you, subscribe to Sigma AI Academy.",
 "In the next course, Building A I Apps and Agents, you'll use large models through code, and build programs around them. See you there."], next="Next course: Building AI Apps and Agents")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
