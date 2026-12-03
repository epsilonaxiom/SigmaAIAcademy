from proj_common import COURSE, UNITS, helpers, verify, _G1, _G2, drawings_file
import numpy as _np
META = dict(
 slug="proj_u2", course=COURSE, unit_no=2, unit="A Handwritten Digit Reader", units=UNITS,
 title="Handwritten Digit Reader in Python, Tested on Your Own Drawings | AI Projects for Beginners Unit 2",
 summary="Build an AI that reads handwritten digits, then test it on digits you draw yourself. You explore a real dataset of 1,797 handwritten digits, train a k-nearest neighbours model with scikit-learn, compare it with two other models, and read its mistakes. Then comes the real-world twist: a model that scores 99% on its test set reads only 4 of our own 7 drawings. You find out why, by comparing pixels, and fix it by making your input look like the training data. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program you can run yourself. Every program shown has been run, and the output on screen is its real output.",
 prev="AI Projects for Beginners, Unit 1: Your First AI Project: A Spam Detector", next="AI Projects for Beginners, Unit 3: A Movie Recommender",
 tags="AI project for beginners, handwritten digit recognition python, digit recognizer, k nearest neighbors, scikit-learn digits dataset, image classification for beginners, confusion matrix, data shift, machine learning project, python AI project, Sigma AI Academy",
 hashtags="#AIProjects #Python #MachineLearning",
 thumb=("AI PROJECTS  ·  UNIT 2", "READ MY", "DIGITS", "test it on your own drawings"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); _code(*a, **k)

FILES = [drawings_file("first.txt", _G1), drawings_file("second.txt", _G2)]
IMP = ["import numpy as np", "from sklearn.datasets import load_digits"]
LOAD = ["d = load_digits()", "X, y = d.data, d.target"]
SPLIT = ["import sklearn.model_selection as ms", "Xtr, Xte, ytr, yte = ms.train_test_split(", "    X, y, test_size=0.25, random_state=0,", "    stratify=y)"]
KNN = ["from sklearn.neighbors import KNeighborsClassifier", "knn = KNeighborsClassifier(n_neighbors=3)", "knn.fit(Xtr, ytr)"]
KNN_S = ["import sklearn.neighbors as nb", "knn = nb.KNeighborsClassifier(n_neighbors=3)", "knn.fit(Xtr, ytr)"]
PIX = ["def to_pixels(rows):", '    a = [[16.0 if ch == "#" else 0.0', "          for ch in r] for r in rows]", "    return np.array(a)"]
LOADD = ["def load_drawings(name):", "    out = []", '    for b in open(name).read().split("\\n\\n"):', '        lines = b.split("\\n")', "        out.append((int(lines[0]), lines[1:]))", "    return out"]
SOFT = ["def soften(a):", "    p = np.pad(a, 1)", "    nb = (p[:-2, 1:-1] + p[2:, 1:-1]", "          + p[1:-1, :-2] + p[1:-1, 2:]) / 4", "    return np.maximum(a, nb * 0.75).round()"]
READ = ["def read(rows):", "    a = soften(to_pixels(rows))", "    return knn.predict(a.reshape(1, 64))[0]"]
BASE = FILES + IMP + LOAD + SPLIT + KNN_S

# pictures for the pixel slides, from the real data and our drawings
from sklearn.datasets import load_digits as _ld
from sklearn.model_selection import train_test_split as _tts
_d = _ld(); _Xtr, _Xte, _ytr, _yte = _tts(_d.data, _d.target, test_size=0.25, random_state=0, stratify=_d.target)
def _px(v): return [[float(x) for x in row] for row in _np.array(v, dtype=float).reshape(8, 8)]
def _draw(rows): return _np.array([[16.0 if c == "#" else 0.0 for c in r] for r in rows])
def _soft(a):
    p = _np.pad(a, 1); nb = (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]) / 4
    return _np.maximum(a, nb * 0.75).round()
_real = [_px(_d.images[k]) for k in range(10)]
_real3 = _px(_Xtr[1]); _ours3 = _px(_draw(_G1[3])); _new3 = _px(_soft(_draw(_G2[3])))

# ---------------- Hook
code("What you'll build", ["This is a three that we drew ourselves, with hashes for ink and dots for paper. We hand it to our program, and it answers three.",
 "Here's the surprising part. The first version of this program scored ninety-nine percent on its test set, but it got three of our seven drawings wrong.",
 "In this video you'll build a handwritten digit reader, and you'll test it the way real AI projects need to be tested, on new data from the real world. And you'll find out the two small changes that took it from four out of seven to seven out of seven."],
 ['three = [".#####..",', '         ".....##.",', '         ".....##.",', '         "..####..",', '         ".....##.",', '         ".....##.",', '         ".....##.",', '         ".#####.."]', "print(read(three))"],
 ["3"], [{"hl": list(range(8)), "out": 1}, {}, {}], ch="What you'll build", pre=BASE + PIX + SOFT + READ, csc=0.62)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is AI Projects for Beginners, Unit 2: a handwritten digit reader.",
 "First, you'll look closely at the data, and see how a picture becomes sixty-four numbers.",
 "Then you'll train your first image model, called k nearest neighbours.",
 "Next, you'll compare three models, and read the mistakes they make.",
 "Then you'll test the reader on digits that you draw yourself.",
 "And finally, you'll make your drawings match the training data, and watch the score go up.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 2: A Handwritten Digit Reader",
 topics=["1  Pictures as numbers", "2  k nearest neighbours", "3  Compare models", "4  Test on your own digits", "5  Match the training data"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "Pictures as Numbers", "the plan, and a real dataset",
 ["Lesson 1. Pictures as numbers.", "Let's start, as always, with the plan, and then look closely at the data."], "Lesson 1: Pictures as numbers")
add("table", ["Here's the plan, using our five steps from Unit 1.",
 "The goal: given a small picture of one handwritten digit, say which digit it is, from zero to nine.",
 "The data: a real dataset that comes with scikit-learn, with one thousand, seven hundred and ninety-seven handwritten digits, already labelled.",
 "The model: k nearest neighbours, which is one of the simplest models there is, and we'll compare it with two others.",
 "And the test: a quarter of the digits are hidden, and then, just as important, digits that we draw ourselves."],
 ch="The plan", head="The plan for our digit reader", cols=["Step", "Our choice"], widths=[2.6, 9.6],
 rows=[["Goal", "A picture of one digit in: 0 to 9 out"], ["Data", "1,797 labelled digits from scikit-learn"], ["Model", "k nearest neighbours, plus two others"], ["Test", "Hidden 25%, then our own drawings"]])
add("pixels", ["Here are the first ten digits in the dataset, from zero to nine.",
 "Each one is tiny: just eight pixels wide and eight pixels tall. They were scanned from forms that real people filled in by hand, and then shrunk down.",
 "Every pixel has a brightness from zero, which is black paper, to sixteen, which is full ink. The grey pixels in between are the soft edges of each pen stroke."],
 ch="The digits", head="Ten real handwritten digits", images=[dict(px=p, label=str(k)) for k, p in enumerate(_real)],
 vmax=16, cell=0.2, gap=0.3, groups=[list(range(10))], at=[0])
code("Load the data", ["Loading the digits takes one line. X holds the pictures, and y holds the labels.",
 "X has one thousand, seven hundred and ninety-seven rows, one for each digit, and sixty-four columns. Each eight by eight picture has been flattened into a single row of sixty-four numbers.",
 "The labels of the first ten digits are zero to nine, just like the pictures we saw.",
 "And the brightest pixel value is sixteen."],
 IMP + LOAD + ["print(X.shape)", "print(y[:10])", "print(X.max())"],
 ["(1797, 64)", "[0 1 2 3 4 5 6 7 8 9]", "16.0"], [{"hl": [2, 3]}, {"hl": [4], "out": 1}, {"hl": [5], "out": 2}, {"hl": [6], "out": 3}], ch="Load the data")
worked(1, "flatten a picture", "A 3 x 3 picture:\n0  16  0\n0  16  0\n0  16  0\nWhat row of numbers does it become?", "read the rows left to right, top to bottom",
 ["Let's work through an example. Flattening sounds technical, but it's simple, so let's do it by hand with a tiny picture.",
  "This picture is three pixels by three, with a vertical line of ink down the middle. It looks like a one."])
add("table", ["Step by step.",
 "Read the top row from left to right: zero, sixteen, zero.",
 "Then the middle row: zero, sixteen, zero.",
 "Then the bottom row: zero, sixteen, zero.",
 "Put them one after another, and you get one row of nine numbers. An eight by eight picture becomes sixty-four numbers in exactly the same way."],
 ch="Step by step", head="Step by step: flattening", cols=["Step", "Numbers"], widths=[3.0, 9.2],
 rows=[["Top row", "0, 16, 0"], ["Middle row", "0, 16, 0"], ["Bottom row", "0, 16, 0"], ["Flattened", "[0, 16, 0, 0, 16, 0, 0, 16, 0]"]])
tips(["Result: 9 numbers, every third one is 16", "Tip: rows first, then columns", "Tip: reshape(8, 8) turns it back"],
 ["The result is nine numbers, where every third number, starting from the second, is sixteen.",
  "A tip: the order is always row by row. The model doesn't know where the rows end, it just sees sixty-four numbers, but the order must be the same for every picture.",
  "And reshape eight, eight turns a row of sixty-four numbers back into a picture, whenever you want to look at it."])
practice("In an 8 x 8 picture, which position\nin the flat row of 64 holds the\npixel in row 2, column 5?\n(count rows and columns from 0)",
 "2 x 8 + 5 = 21: skip two full\nrows of 8, then 5 more.",
 ["Your turn now.", "In an eight by eight picture, which position in the flat row holds the pixel in row two, column five? Count the rows and columns from zero.", "Pause the video, and work it out.",
  "Position twenty-one. You skip two full rows of eight, which is sixteen, and then five more.", "That's the rule: position equals row times eight, plus column."], a_at=3)

# ---------------- Lesson 2
section(2, "k Nearest Neighbours", "find the most similar examples",
 ["Lesson 2. k nearest neighbours.", "This is a model you could explain to a friend in one sentence, and it works remarkably well on pictures."], "Lesson 2: k nearest neighbours")
add("bullets", ["Here's that one sentence: to read a new digit, find the training digits that look most like it, and let them vote.",
 "Looks like is measured as a distance between two rows of sixty-four numbers. If the pixels are nearly the same, the distance is small.",
 "The k is how many neighbours get a vote. With k equal to three, the three closest training digits vote, and the most common label wins.",
 "There's no real training step. The model simply remembers every training digit, and does all of its work when you ask it a question."],
 ch="How it works", head="k nearest neighbours in one sentence",
 items=["Find the most similar training digits", "Similar means a small distance between pixels", "k = 3: the three closest vote", "Training just means remembering"])
code("Split and train", ["As always, we hide a quarter of the data first. Stratify keeps the same share of every digit in both parts.",
 "That gives one thousand, three hundred and forty-seven training digits, and four hundred and fifty test digits.",
 "Then we create the model with three neighbours, and fit it, which simply stores the training digits.",
 "And we score it on the hidden test digits. Ninety-eight point seven percent, right out of the box."],
 SPLIT + ["print(len(Xtr), len(Xte))"] + KNN_S + ["print(round(knn.score(Xte, yte), 3))"],
 ["1347 450", "0.987"], [{"hl": [0, 1, 2, 3]}, {"hl": [4], "out": 1}, {"hl": [5, 6, 7]}, {"hl": [8], "out": 2}], ch="Split and train", pre=IMP + LOAD)
code("Try different k", ["How many neighbours should vote? Let's try five values of k, and score each one.",
 "One neighbour gives ninety-eight point two percent, and three gives ninety-eight point seven, the best of the five.",
 "With more neighbours, the score slowly drops, because faraway digits start to join the vote. Choosing a setting like k this way is called tuning.",
 "Strictly speaking, choosing k with the test set makes the test a little too hopeful. In Unit 8 we'll do it the proper way, with a separate validation set."],
 ["for k in [1, 3, 5, 9, 15]:", "    m = nb.KNeighborsClassifier(n_neighbors=k)", "    m.fit(Xtr, ytr)", "    print(k, round(m.score(Xte, yte), 3))"],
 ["1 0.982", "3 0.987", "5 0.98", "9 0.973", "15 0.98"], [{"hl": [0]}, {"hl": [1, 2, 3], "out": 2}, {"out": 5}, {}], ch="Try different k", pre=IMP + LOAD + SPLIT + ["import sklearn.neighbors as nb"])
worked(2, "vote with k = 3", "A new digit's 5 nearest training digits:\n1st: 7 (distance 12)    2nd: 1 (distance 14)\n3rd: 7 (distance 15)    4th: 1 (distance 16)\n5th: 1 (distance 17)\nWhat does k = 3 say? And k = 5?", "only the k closest get a vote",
 ["Let's work through an example. We have a new digit, and here are its five nearest training digits, from closest to farthest.",
  "What does the model answer with k equal to three, and with k equal to five?"])
add("table", ["Step by step.",
 "With k equal to three, only the three closest vote. They are seven, one and seven.",
 "Seven gets two votes and one gets one vote, so the answer is seven.",
 "With k equal to five, all five vote: seven, one, seven, one, one. Now one gets three votes, and seven gets two.",
 "So the answer changes to one. The value of k really matters, especially for digits that sit between two classes."],
 ch="Step by step", head="Step by step: counting votes", cols=["k", "Voters", "Votes", "Answer"], widths=[1.4, 4.6, 3.8, 2.0],
 rows=[["3", "7, 1, 7", "7: two, 1: one", "7"], ["5", "7, 1, 7, 1, 1", "1: three, 7: two", "1"]])
tips(["Result: k = 3 says 7, k = 5 says 1", "Tip: odd k avoids many ties", "Tip: try a few values of k"],
 ["The result: with three neighbours the answer is seven, and with five it's one.",
  "A tip: an odd value of k avoids many ties when two classes are fighting. With ten digits ties can still happen, and scikit-learn then picks the first one.",
  "And always try a few values of k, rather than trusting the default."])
practice("k = 1. The nearest training digit\nhas a wrong label: it's a 4 that\nsomeone labelled 9. What happens to\nnew 4s that look just like it?",
 "They get read as 9. With k = 1,\none bad label decides alone.\nA bigger k outvotes it.",
 ["Your turn now.", "With k equal to one, the nearest training digit has a wrong label. It's a four that someone labelled nine. What happens to new fours that look just like it?", "Pause the video, and think about it for a moment.",
  "They get read as nine. With only one neighbour, one bad label decides alone.", "With three or five neighbours, the other votes can outvote it, which is one reason a slightly bigger k is safer."], a_at=3)

# ---------------- Lesson 3
section(3, "Compare Models", "and read the mistakes",
 ["Lesson 3. Compare models.", "A good project never stops at the first model that works. You compare it with others, on the same test, in the same way."], "Lesson 3: Compare models")
code("Three models", ["Let's train three different models on the same training digits, and score them on the same test digits.",
 "k nearest neighbours, logistic regression, which draws straight boundaries between the classes, and a decision tree, which asks one yes or no question about a pixel at a time.",
 "Nearest neighbours wins with ninety-eight point seven. Logistic regression gets ninety-five point eight, and the single decision tree only eighty-five point six. On small pictures, comparing pixels directly works very well."],
 ["import sklearn.linear_model as lm", "import sklearn.tree as tr", "lr = lm.LogisticRegression(max_iter=5000)", "dt = tr.DecisionTreeClassifier(random_state=0)", "models = [nb.KNeighborsClassifier(3), lr, dt]", "for m in models:", "    m.fit(Xtr, ytr)", "    print(type(m).__name__[:18],", "          round(m.score(Xte, yte), 3))"],
 ["KNeighborsClassifi 0.987", "LogisticRegression 0.958", "DecisionTreeClassi 0.856"], [{"hl": [5, 6, 7, 8]}, {"hl": [2, 3, 4]}, {"out": 3}], ch="Three models", pre=IMP + LOAD + SPLIT + ["import sklearn.neighbors as nb"])
add("table", ["Here are the three results side by side, with what each model does.",
 "Nearest neighbours compares the whole picture with remembered digits. It's the best here, but it gets slower as the dataset grows, because it compares with every stored digit.",
 "Logistic regression learns one weight for every pixel and every digit. It's fast to use, and close behind.",
 "And the decision tree asks questions about single pixels. One tree is easy to read, but it's the weakest here. In the machine learning course, we saw how a whole forest of trees fixes that."],
 ch="Side by side", head="Three models, one test", cols=["Model", "How it decides", "Test score"], widths=[3.6, 6.2, 2.4],
 rows=[["k nearest neighbours", "votes of the most similar digits", "98.7%"], ["Logistic regression", "a weight per pixel, per digit", "95.8%"], ["Decision tree", "yes or no questions about pixels", "85.6%"]])
code("Which digits fail?", ["Now let's read the mistakes of our best model. We predict every test digit, and count where the prediction is wrong.",
 "Six mistakes, out of four hundred and fifty.",
 "And here they are, as true digit, then prediction. Nines read as threes twice, eights read as threes and ones, a four read as nine, and a three read as seven.",
 "These are digits with similar shapes. A nine and a three share the curved right side, and an eight with a thin left loop looks a lot like a three."],
 ["pred = knn.predict(Xte)", "print((pred != yte).sum())", "for t, p in zip(yte, pred):", "    if t != p:", '        print(t, "read as", p)'],
 ["6", "9 read as 3", "4 read as 9", "8 read as 3", "8 read as 1", "3 read as 7", "9 read as 3"], [{"hl": [0]}, {"hl": [1], "out": 1}, {"hl": [2, 3, 4], "out": 7}, {}], ch="Which digits fail?", pre=BASE)
worked(3, "choose a model", "Model A: 99% right, 2 seconds per digit\nModel B: 96% right, 0.001 seconds\nYour app reads a whole page of\n500 digits at once. Which do you pick?", "the best model depends on the job, not only the score",
 ["Let's work through an example. Real projects rarely pick a model on score alone.",
  "Here are two models, and an app that must read a whole page of five hundred digits at once."])
add("table", ["Step by step.",
 "First, the time. Model A takes two seconds per digit, so a page takes a thousand seconds, which is more than sixteen minutes.",
 "Model B takes a thousandth of a second per digit, so the whole page takes half a second.",
 "Next, the mistakes. Model A gets about five digits wrong per page, and Model B about twenty.",
 "So for an app where someone is waiting, Model B is the better choice, perhaps with a person checking the digits that it isn't sure about. For a slow overnight job, Model A could win."],
 ch="Step by step", head="Step by step: score and speed", cols=["", "Model A", "Model B"], widths=[4.0, 4.0, 4.0],
 rows=[["Time per page", "1,000 s (16+ min)", "0.5 s"], ["Wrong per page", "about 5", "about 20"], ["Best for", "slow overnight jobs", "apps people wait for"]])
tips(["Result: B for a waiting user, A overnight", "Tip: compare models on the same test", "Tip: speed and cost are part of the score"],
 ["The result is Model B, for an app where people are waiting, and Model A for slow jobs that run overnight.",
  "A tip: always compare models on exactly the same test set, or the comparison means nothing.",
  "And remember that speed and cost are part of the score. A model that's too slow to use is never really the best model."])
practice("Model C scores 100% on the test\nset, but the test set had only\n10 digits. Is it better than our\nkNN at 98.7% on 450 digits?",
 "We can't tell. 10 digits is far\ntoo few: one lucky guess is\n10%. Test both on the same 450.",
 ["Your turn now.", "Model C scores a hundred percent, but its test set had only ten digits. Is it better than our nearest neighbours model, at ninety-eight point seven percent on four hundred and fifty digits?", "Pause the video, and think about it for a moment.",
  "We can't tell. Ten digits is far too few, because one lucky guess is worth ten percent.", "To compare them fairly, test both models on the same four hundred and fifty digits."], a_at=3)

# ---------------- Lesson 4
section(4, "Test on Your Own Digits", "the real world is different",
 ["Lesson 4. Test on your own digits.", "Ninety-eight point seven percent sounds finished. But the real test of a project is whether it works on the data that real users will give it."], "Lesson 4: Test on your own digits")
add("bullets", ["So we drew our own digits, the way a user might type them into a program.",
 "Each drawing is eight rows of eight characters. A hash sign is ink, and a dot is empty paper.",
 "We drew seven digits: zero, one, two, three, four, seven and nine. They're saved in a file called first dot text, with the label on the line above each drawing.",
 "Our program needs two small helpers. One turns a drawing into sixty-four pixel values, and the other reads the drawings from the file."],
 ch="Our own drawings", head="Drawing digits with text",
 items=["8 rows of 8 characters", "# is ink (16), . is paper (0)", "Seven drawings in first.txt", "Two helpers: to_pixels and load_drawings"])
code("Two helpers", ["The first helper, to pixels, turns every hash into sixteen, and every other character into zero.",
 "The second helper splits the file at the blank lines, so each block holds one label and eight rows.",
 "It returns a list of pairs: the label, and the rows of the drawing."],
 PIX + LOADD, [], [{"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6, 7]}, {"hl": [8, 9]}], ch="Two helpers", run=False)
code("The first test", ["Now the moment of truth. For each drawing, we turn it into pixels, flatten it into one row, and ask the model.",
 "Zero, one and two are right. But our three is read as a five, our four as a nine, and our nine as a five.",
 "And seven is right. That's four out of seven, which is only fifty-seven percent, from a model that scored ninety-nine percent on its test set."],
 ['for lab, rows in load_drawings("first.txt"):', "    a = to_pixels(rows).reshape(1, 64)", '    print(lab, "read as", knn.predict(a)[0])'],
 ["0 read as 0", "1 read as 1", "2 read as 2", "3 read as 5", "4 read as 9", "7 read as 7", "9 read as 5"], [{"hl": [0, 1, 2]}, {"out": 5}, {"out": 7}], ch="The first test", pre=BASE + PIX + LOADD)
add("pixels", ["Why did that happen? Let's put our three next to a real three from the training data.",
 "Our three fills the whole width of the picture, from edge to edge, and every pixel is either full ink or empty.",
 "The real three sits in the middle six columns, it's narrower, and its edges are soft, with grey values in between.",
 "To a model that measures pixel distances, those are very different pictures. Our test set came from the same forms as the training data, but our drawings didn't. This problem has a name, data shift, and it's one of the most common reasons real AI projects fail."],
 ch="Ours and theirs", head="Our 3, and a real 3", images=[dict(px=_ours3, label="our 3"), dict(px=_real3, label="a real 3")],
 vmax=16, cell=0.42, gap=1.4, groups=[[0], [1]], at=[1, 2], note="Data shift: real input that doesn't look like the training data", note_at=3)
worked(4, "spot the data shift", "A cat-or-dog model was trained on\nbright daytime photos. Users send\nphotos taken at night. Its accuracy\ndrops from 95% to 60%. Why?", "compare what it learned from with what it gets",
 ["Let's work through an example. Data shift happens everywhere, not just with digits.",
  "A cat or dog model was trained on bright daytime photos, and it's now being used on photos taken at night."])
add("table", ["Step by step.",
 "First, what did it learn from? Bright, colourful photos, taken in daylight.",
 "Next, what does it get now? Dark, grainy photos, with very little colour.",
 "What's different? The brightness, the colours and the noise. So the pixel patterns that the model learned don't appear in the new photos.",
 "And the fix is the same as for our digits: either collect training photos taken at night, or prepare the new photos so that they look more like the training ones."],
 ch="Step by step", head="Step by step: finding the shift", cols=["Question", "Answer"], widths=[3.6, 8.6],
 rows=[["Trained on", "bright daytime photos"], ["Used on", "dark, grainy night photos"], ["Difference", "brightness, colour, noise"], ["Fix", "night training photos, or prepare the input"]])
tips(["Result: the input changed, not the model", "Tip: always test on real user data", "Tip: compare inputs side by side"],
 ["The result: nothing changed in the model. The input changed, and the model had never seen anything like it.",
  "A tip: always test your project on real data from real users, and not only on a test set that came from the same place as the training data.",
  "And when the results surprise you, put a real input next to a training example, side by side. The difference is often easy to see."])
practice("A voice app was trained on adults\nspeaking slowly in a quiet room.\nName one kind of user it might\nstruggle with, and why.",
 "Children, fast talkers, or noisy\nplaces: their audio doesn't look\nlike the training data.",
 ["Your turn now.", "A voice app was trained on adults, speaking slowly, in a quiet room. Name one kind of user it might struggle with, and say why.", "Pause the video, and think about it for a moment.",
  "Children, people who talk fast, or anyone in a noisy place, like a busy street.", "Their audio doesn't look like the training data, which is data shift again."], a_at=3)

# ---------------- Lesson 5
section(5, "Match the Training Data", "two small fixes",
 ["Lesson 5. Match the training data.", "We can't change the dataset of handwritten forms, but we can change how we prepare our own input, so that it looks more like it."], "Lesson 5: Match the training data")
code("Fix 1: draw narrower", ["The first fix is to draw like the training data. We redrew all seven digits so that they sit in the middle six columns, with paper on both sides. They're saved in second dot text.",
 "We run exactly the same test as before.",
 "Now the three, four and nine are all read correctly. But the new zero is read as a nine. That's six out of seven, so it's better, but not finished yet."],
 ['for lab, rows in load_drawings("second.txt"):', "    a = to_pixels(rows).reshape(1, 64)", '    print(lab, "read as", knn.predict(a)[0])'],
 ["0 read as 9", "1 read as 1", "2 read as 2", "3 read as 3", "4 read as 4", "7 read as 7", "9 read as 9"], [{"hl": [0]}, {"hl": [1, 2]}, {"out": 7}], ch="Fix 1: draw narrower", pre=BASE + PIX + LOADD)
code("Fix 2: soften the edges", ["The second fix is to soften the edges, because real pen strokes fade out at the sides.",
 "For every pixel, we take the average of its four neighbours: above, below, left and right. Padding adds a border of zeros, so the edge pixels have neighbours too.",
 "Then each pixel keeps whichever is bigger: its own value, or three quarters of that neighbour average. Ink stays at sixteen, and the paper next to the ink turns grey.",
 "And read puts it all together: it turns the drawing into pixels, softens them, and asks the model."],
 SOFT + READ, [], [{"hl": [0]}, {"hl": [1, 2, 3]}, {"hl": [4]}, {"hl": [5, 6, 7]}], ch="Fix 2: soften the edges", run=False)
code("The second test", ["Now we test the second drawings again, this time through the read function, which softens them first.",
 "All seven are right: zero, one, two, three, four, seven and nine.",
 "From four out of seven to seven out of seven, without changing the model at all. We only made our input look like the data that the model learned from."],
 ['for lab, rows in load_drawings("second.txt"):', '    print(lab, "read as", read(rows))'],
 ["0 read as 0", "1 read as 1", "2 read as 2", "3 read as 3", "4 read as 4", "7 read as 7", "9 read as 9"], [{"hl": [0, 1]}, {"out": 7}, {}], ch="The second test", pre=BASE + PIX + LOADD + SOFT + READ)
add("pixels", ["Here's the three again, before and after our two fixes.",
 "On the left is our first drawing, wide and sharp. In the middle is a real three. And on the right is our new three, narrow, and with soft grey edges.",
 "Now it looks like it belongs in the dataset, and the model reads it without any trouble."],
 ch="Before and after", head="Our first 3, a real 3, our new 3", images=[dict(px=_ours3, label="first try"), dict(px=_real3, label="a real 3"), dict(px=_new3, label="after the fixes")],
 vmax=16, cell=0.36, gap=0.9, groups=[[0, 1, 2]], at=[1])
worked(5, "soften one pixel", "A paper pixel (value 0) has neighbours:\nabove 16, below 0, left 16, right 0.\nWhat value does soften() give it?", "average the four neighbours, take three quarters, keep the bigger",
 ["Let's work through an example. We'll do the soften function's job by hand, for one paper pixel that sits next to the ink.",
  "Its neighbour above is ink, the one below is paper, the one on the left is ink, and the one on the right is paper."])
add("table", ["Step by step.",
 "First, average the four neighbours: sixteen plus zero plus sixteen plus zero is thirty-two, and divided by four that's eight.",
 "Next, take three quarters of that: three quarters of eight is six.",
 "Then keep the bigger of the pixel's own value, zero, and six. That's six.",
 "So this paper pixel becomes a soft grey six. A pixel that is already ink stays at sixteen, because sixteen is always the bigger value."],
 ch="Step by step", head="Step by step: one softened pixel", cols=["Step", "Calculation", "Result"], widths=[3.2, 6.2, 2.4],
 rows=[["Average", "(16 + 0 + 16 + 0) / 4", "8"], ["Three quarters", "8 x 0.75", "6"], ["Keep bigger", "max(0, 6)", "6"]])
tips(["Result: the paper pixel becomes 6", "Tip: prepare inputs the same way every time", "Tip: fix the input before the model"],
 ["The result is six, a soft grey pixel next to the ink.",
  "A tip: prepare every input in exactly the same way, inside one function like read, so that nobody can forget a step.",
  "And when real inputs don't look like the training data, try fixing the input before you reach for a bigger model. It's often the cheapest fix there is."])
mistakes(["Trusting the test score alone", "Testing on too few examples", "Changing the model to fix bad input", "Preparing inputs differently each time"],
 ["Before we put it all together, here are four common mistakes to avoid.",
  "Trusting the test score alone. Ninety-nine percent on the test set meant only fifty-seven percent on our own drawings.",
  "Testing on too few examples. Seven drawings were enough to spot the problem, but for a real project, you'd want hundreds.",
  "Changing the model, when the real problem is the input.",
  "And preparing the inputs differently each time, instead of using one function for every input."])
practice("Your digit reader works on drawings,\nbut fails on photos of digits written\non lined paper. Suggest one fix for\nthe input, and one for the data.",
 "Input: remove the lines and crop\nto the digit. Data: add labelled\nphotos of lined paper to training.",
 ["Your turn now.", "Your digit reader works on drawings, but it fails on photos of digits written on lined paper. Suggest one fix for the input, and one for the data.", "Pause the video, and think about it for a moment.",
  "For the input, remove the lines and crop the photo to the digit, before it goes to the model.", "And for the data, add labelled photos of digits on lined paper to the training set, so the model learns that look too."], a_at=3)

# ---------------- Putting it together
add("section", ["Now let's put everything together into one complete program: your digit reader, from start to finish.",
 "It loads the digits, trains the model, tests it, and then reads every drawing in a file."],
 ch="Putting it all together: the complete program", tag="Putting it all together", color="#ffd166", title="A Digit Reader, Start to Finish", sub="data, model, test, real drawings")
add("flow", ["The program has four parts.",
 "Part one loads and splits the digits.",
 "Part two trains nearest neighbours, and tests it on the hidden digits.",
 "Part three is the input preparation: pixels, and soft edges.",
 "And part four reads your own drawings, and counts how many are right."],
 ch="The plan", head="The plan", steps=["1 Load and\nsplit", "2 Train and\ntest", "3 Prepare\ninput", "4 Read your\ndrawings"], note="One program, from a dataset to your own drawings", at=[1, 2, 3, 4, 4])
code("Parts 1 and 2", ["Parts one and two. We load the digits, split off a quarter for testing, and train nearest neighbours with three votes.",
 "Then we test it once, on the hidden digits: ninety-eight point seven percent."],
 IMP + LOAD + SPLIT + KNN_S + ["print(round(knn.score(Xte, yte), 3))"], ["0.987"],
 [{"hl": list(range(0, 11))}, {"hl": [11], "out": 1}], ch="Parts 1 and 2", maxh=6.3, y=-0.65)
code("Parts 3 and 4", ["Parts three and four. The input preparation, with to pixels and soften, and the read function.",
 "Then we read every drawing in the file, print each answer, and count the correct ones.",
 "Seven out of seven. That's a complete digit reader, tested on the hidden test set, and on digits that we drew ourselves."],
 PIX + SOFT + READ + LOADD + ["ok = 0", 'for lab, rows in load_drawings("second.txt"):', "    got = read(rows)", "    ok += got == lab", '    print(lab, "->", got)', 'print(ok, "of 7 right")'],
 ["0 -> 0", "1 -> 1", "2 -> 2", "3 -> 3", "4 -> 4", "7 -> 7", "9 -> 9", "7 of 7 right"],
 [{"hl": list(range(0, 12))}, {"hl": list(range(18, 24)), "out": 7}, {"out": 8}], ch="Parts 3 and 4", pre=BASE, maxh=6.3, y=-0.65, csc=0.46)
add("table", ["Let's collect the whole unit in one table.",
 "The data: one thousand, seven hundred and ninety-seven real handwritten digits, each one sixty-four numbers.",
 "The model: k nearest neighbours with three votes, which beat logistic regression and a decision tree.",
 "The first real test: ninety-eight point seven percent on hidden digits, but only four of our seven drawings.",
 "And the fix: draw in the middle six columns, and soften the edges, which made it seven out of seven."],
 ch="The unit in one table", head="The unit in one table", cols=["Step", "What we did"], widths=[2.8, 9.4],
 rows=[["Data", "1,797 digits, 64 pixels each"], ["Model", "kNN, k = 3 (vs. 95.8% and 85.6%)"], ["Test", "98.7% hidden, 4 of 7 own drawings"], ["Fix", "narrower + soft edges: 7 of 7"]])
add("outro", ["That's Unit 2 of AI Projects for Beginners. You've built a digit reader, tested it on your own drawings, and fixed a real data shift problem.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next time, you'll build a movie recommender, which suggests films that someone is likely to enjoy, using only a table of ratings."], next="Unit 3: A Movie Recommender")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
