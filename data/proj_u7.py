from proj_common import COURSE, UNITS, helpers, verify, SHAPES_SRC, file_writer, shapes_text, MY_SHAPES
META = dict(
 slug="proj_u7", course=COURSE, unit_no=7, unit="A Shape Sorter with a Neural Network", units=UNITS,
 title="Build a Neural Network in Python (PyTorch Project) | AI Projects for Beginners Unit 7",
 summary="Build a shape sorter: a small neural network in PyTorch that looks at a tiny drawing and says whether it's a circle, a square or a triangle. You generate your own training pictures with code, build a network with two layers, write a training loop and watch the loss fall, and then test it properly, with a confusion matrix and a look at its mistakes. Then you find out why a network that sorts outlines perfectly well calls almost every filled-in square a circle, and you fix it with better training data. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program you can run yourself. Every program shown has been run, and the output on screen is its real output.",
 prev="AI Projects for Beginners, Unit 6: A Homework Help Chatbot", next="AI Projects for Beginners, Unit 8: Your Own AI App, Start to Finish",
 tags="AI project for beginners, neural network python, pytorch project, pytorch for beginners, image classifier, training loop, overfitting, confusion matrix, data augmentation, python AI project, deep learning project, Sigma AI Academy",
 hashtags="#AIProjects #PyTorch #NeuralNetworks",
 thumb=("AI PROJECTS  ·  UNIT 7", "TEACH A", "NETWORK", "a shape sorter in PyTorch"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); _code(*a, **k)

import numpy as _np
_ns = {}; exec(SHAPES_SRC, _ns)
_rng = _np.random.default_rng(5)
_ex = [(_ns["NAMES"][k], _ns["draw"](k, _rng).round(2).tolist()) for k in (0, 1, 2, 0, 1, 2)]
_rngf = _np.random.default_rng(8)
_fill = [(_ns["NAMES"][k], _ns["draw"](k, _rngf, filled=True).round(2).tolist()) for k in (0, 1, 2)]
def _grid(rows): return [[1.0 if c == "#" else 0.0 for c in r] for r in rows]

FILES = [file_writer("shapes.py", SHAPES_SRC), file_writer("mine.txt", shapes_text()), "import sys as _s; _s.path.insert(0, '')"]
IMP = ["import numpy as np", "import torch", "from torch import nn", "from shapes import make_set, NAMES"]
DATA = ["Xn, yn = make_set(1500, seed=1)", "X, y = torch.tensor(Xn), torch.tensor(yn)", "Xt, yt = make_set(500, seed=2)"]
NET = ["torch.manual_seed(0)", "net = nn.Sequential(", "    nn.Linear(144, 32), nn.ReLU(),", "    nn.Linear(32, 3))"]
TRAIN = ["def train(X, y, epochs=15, show=True):", "    torch.manual_seed(0)", "    net = nn.Sequential(", "        nn.Linear(144, 32), nn.ReLU(),", "        nn.Linear(32, 3))",
         "    opt = torch.optim.Adam(net.parameters(),", "                           lr=0.01)", "    loss_fn = nn.CrossEntropyLoss()", "    for epoch in range(epochs):",
         "        order = torch.randperm(len(X))", "        for i in range(0, len(X), 50):", "            b = order[i:i + 50]", "            loss = loss_fn(net(X[b]), y[b])",
         "            opt.zero_grad()", "            loss.backward()", "            opt.step()", "        if show and epoch % 5 == 4:", "            print(epoch + 1, f\"{loss:.3f}\")", "    return net"]
ACC = ["def accuracy(net, X, y):", "    with torch.no_grad():", "        p = net(torch.tensor(X)).argmax(1)", "    return round((p.numpy() == y).mean(), 3)"]
MINE = ["def load_mine():", "    lines = open(\"mine.txt\").read().split()", "    out = []", "    for k in range(0, len(lines), 13):", "        rows = lines[k + 1:k + 13]",
        "        px = [[c == \"#\" for c in r]", "              for r in rows]", "        out.append(np.array(px, \"float32\"))", "    return out"]
GUESS = ["def guess(net, px):", "    with torch.no_grad():", "        x = torch.tensor(px.reshape(1, 144))", "        p = net(x).softmax(1)[0]", "    k = int(p.argmax())", '    return f"{NAMES[k]} ({p[k]:.0%})"']
MIX = ["Fn, fyn = make_set(1500, seed=4, filled=True)", "X2 = torch.tensor(np.concatenate([Xn, Fn]))", "y2 = torch.tensor(np.concatenate([yn, fyn]))"]
BASE = FILES + IMP + DATA
TRAINED = BASE + TRAIN + ["net = train(X, y, show=False)"] + ACC
FINAL = BASE + TRAIN + ACC + MIX + ["net = train(X2, y2, show=False)"] + MINE + GUESS

# ---------------- Hook
code("What you'll build", ["We typed three little drawings, with hashes for ink. A triangle, a filled-in square, and a circle. Our neural network names all three.",
 "Triangle, a hundred percent sure. Square, ninety-nine percent. Circle, a hundred percent.",
 "The first version of this network scored ninety-three percent on its test, and it still called almost every filled-in square a circle. In this video you'll build it in PyTorch, watch it learn, and find out why that happened."],
 ["for px in load_mine():", "    print(guess(net, px))"], ["triangle (100%)", "square (99%)", "circle (100%)"],
 [{"hl": [0, 1]}, {"out": 3}, {}], ch="What you'll build", pre=FINAL, csc=0.75)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is AI Projects for Beginners, Unit 7: a shape sorter with a neural network.",
 "First, you'll plan the project, and make your own training pictures with code.",
 "Then you'll build a small neural network in PyTorch, and see what it does before training.",
 "Next, you'll write a training loop, and watch the network learn.",
 "Then you'll test it properly, and read its mistakes.",
 "And finally, you'll find a kind of drawing that fools it, and fix it with better data.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 7: A Shape Sorter with a Neural Network",
 topics=["1  Plan and make data", "2  The network", "3  Training", "4  Testing", "5  Fixing a blind spot"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "Plan and Make Data", "pictures made by code",
 ["Lesson 1. Plan, and make the data.", "Sometimes you can't find the data you need, so you make it. Here, code will draw thousands of practice shapes for us."], "Lesson 1: Plan and make data")
add("table", ["Here's the plan, in our five steps.",
 "The goal: look at a twelve by twelve pixel drawing, and say whether it's a circle, a square or a triangle.",
 "The data: shapes drawn by a small helper file that we wrote, called shapes dot py. Each shape gets a random size and position, and a little random noise.",
 "The model: a small neural network, built with PyTorch, the library behind many real AI systems.",
 "And the test: five hundred new shapes the network never trained on, and then our own hand-typed drawings."],
 ch="The plan", head="The plan for our shape sorter", cols=["Step", "Our choice"], widths=[2.6, 9.6],
 rows=[["Goal", "12 x 12 drawing in: circle, square or triangle"], ["Data", "Shapes drawn by code: random size and place"], ["Model", "Small neural network in PyTorch"], ["Test", "500 new shapes, then our own drawings"]])
add("pixels", ["Here are six shapes that our helper drew. Each one is twelve pixels wide and twelve pixels tall.",
 "The shapes are outlines, in different sizes and in different places. Some are big and some are small, and some sit in a corner.",
 "And every picture has a little speckle of random noise, like a slightly dirty scanner. That makes the task more realistic, and a bit harder."],
 ch="Six practice shapes", head="Six shapes drawn by code", images=[dict(px=p, label=n) for n, p in _ex],
 vmax=1.0, cell=0.17, gap=0.35, groups=[[0, 1, 2], [3, 4, 5]], at=[0, 1])
code("Make the data", ["Our helper file gives us make set. We ask for fifteen hundred training shapes, using seed one, so we get the same shapes every time.",
 "X n holds the pictures: fifteen hundred rows, each with a hundred and forty-four numbers, because twelve times twelve is a hundred and forty-four. Y n holds the labels: zero for circle, one for square, two for triangle.",
 "We turn them into PyTorch tensors, which are PyTorch's version of arrays. And we make five hundred separate test shapes, with a different seed."],
 IMP + ["Xn, yn = make_set(1500, seed=1)", "print(Xn.shape, yn[:6])", "print(NAMES)", "X, y = torch.tensor(Xn), torch.tensor(yn)", "Xt, yt = make_set(500, seed=2)"],
 ["(1500, 144) [1 1 2 2 0 0]", "['circle', 'square', 'triangle']"],
 [{"hl": [3, 4]}, {"hl": [5, 6], "out": 2}, {"hl": [7, 8]}], ch="Make the data", pre=FILES, csc=0.6)
worked(1, "is made-up data OK?", "Our shapes come from code, not\nfrom people. Name one advantage\nand one risk of training on\ncomputer-made pictures.", "think about what real drawings look like",
 ["Let's work through an example. Our training pictures are made by code, not drawn by people. Is that a good idea?",
  "Let's find one advantage, and one risk."])
add("table", ["Step by step.",
 "The advantage: it's free and unlimited. We can make a million shapes in seconds, and every label is guaranteed to be right.",
 "The risk: the code only draws what we told it to draw. Ours draws thin outlines, with the triangle always pointing up.",
 "Real people draw differently. They fill shapes in, tilt them, and leave gaps. Anything our code never draws, the network never sees.",
 "So made-up data is a great way to start, but you must test on real drawings too. Keep that in mind, because it's exactly what goes wrong in Lesson 5."],
 ch="Step by step", head="Step by step: made-up data", cols=["", "Made-up data"], widths=[2.8, 9.4],
 rows=[["Advantage", "free, unlimited, labels always right"], ["Risk", "only what the code draws: thin outlines, upright"], ["So", "start with it, but test on real drawings"]])
tips(["Result: free data, but limited", "Tip: vary everything you can", "Tip: always test on real examples"],
 ["The result: made-up data is free and unlimited, but limited to what the code draws.",
  "A tip: when you make data, vary everything you can, like size, position, noise and style. Every kind of variety you add is something the network learns to ignore.",
  "And always test on some real examples, made by real people, before you trust the results."])
practice("Your code draws digits for a\ndigit reader, always in the same\nfont. What will happen with real\nhandwriting?",
 "It will likely do badly. It never\nsaw messy, slanted, handwritten\nshapes. Add variety, then test.",
 ["Your turn now.", "Your code draws digits for a digit reader, always in the same computer font. What will happen when people write by hand?", "Pause the video, and think about it for a moment.",
  "It will probably do badly, because it never saw messy, slanted, handwritten digits.", "Add as much variety as you can, and then test on real handwriting."], a_at=3)

# ---------------- Lesson 2
section(2, "The Network", "layers of weighted sums",
 ["Lesson 2. The network.", "Let's build the network, and look at what it does before it has learned anything."], "Lesson 2: The network")
add("flow", ["Our network has three stages.",
 "The input is the hundred and forty-four pixel values of one picture.",
 "The hidden layer has thirty-two neurons. Each one takes a weighted sum of all the pixels, and the ReLU step keeps only the positive results. Each neuron can learn to spot one pattern, like a corner, or a curve.",
 "The output layer combines those thirty-two signals into three scores: one for circle, one for square, and one for triangle. The highest score is the answer.",
 "Training will tune all the weights, so that the right score comes out on top."],
 ch="The network", head="Our network", steps=["144 pixels", "32 hidden\nneurons + ReLU", "3 scores"], note="Training tunes every weight", at=[1, 2, 3, 4])
code("Build it in PyTorch", ["In PyTorch, n n dot Sequential stacks layers in order. A Linear layer from a hundred and forty-four inputs to thirty-two, then ReLU, then a Linear layer from thirty-two to three.",
 "How many numbers does it have to learn? The first layer has a hundred and forty-four times thirty-two weights, plus thirty-two extras called biases. The second layer has thirty-two times three, plus three. That's four thousand, seven hundred and thirty-nine in total.",
 "And before any training, we feed it the first training picture, and turn the three scores into probabilities with softmax. It's about one third each: it has no idea yet. The true answer is square."],
 NET + ["n = sum(p.numel() for p in net.parameters())", "print(n)", "with torch.no_grad():", "    probs = net(X[:1]).softmax(1)", "print(probs.round(decimals=2))", "print(NAMES[y[0]])"],
 ["4739", "tensor([[0.3800, 0.3200, 0.3000]])", "square"], [{"hl": [0, 1, 2, 3]}, {"hl": [4, 5], "out": 1}, {"hl": [6, 7, 8, 9], "out": 3}], ch="Build it in PyTorch", pre=BASE, csc=0.6)
worked(2, "count the weights", "A network for 8 x 8 pictures:\n64 inputs -> 10 hidden -> 4 outputs\nHow many weights and biases\ndoes it have?", "inputs x outputs, plus one bias per output",
 ["Let's work through an example. Counting the numbers a network has to learn is a good way to understand its size.",
  "This network takes sixty-four inputs, has ten hidden neurons, and four outputs."])
add("table", ["Step by step.",
 "Layer one: every one of the sixty-four inputs connects to every one of the ten hidden neurons. That's six hundred and forty weights, plus ten biases, one per neuron, making six hundred and fifty.",
 "Layer two: ten hidden neurons connect to four outputs. That's forty weights, plus four biases, making forty-four.",
 "ReLU has nothing to learn. It just switches off the negative values.",
 "So the total is six hundred and fifty plus forty-four: six hundred and ninety-four numbers to learn."],
 ch="Step by step", head="Step by step: counting parameters", cols=["Layer", "Weights", "Biases", "Total"], widths=[3.0, 3.2, 2.6, 2.6],
 rows=[["64 -> 10", "640", "10", "650"], ["10 -> 4", "40", "4", "44"], ["ReLU", "0", "0", "0"], ["All", "", "", "694"]])
tips(["Result: 694 parameters", "Tip: inputs x outputs + outputs", "Tip: before training, it's guessing"],
 ["The result: six hundred and ninety-four parameters.",
  "A tip: for each Linear layer, the count is inputs times outputs, plus one bias for each output.",
  "And before training, the weights are random, so the network's probabilities are close to equal. It's just guessing."])
practice("Our network: 144 -> 32 -> 3.\nIf we use 64 hidden neurons\ninstead of 32, how many weights\ndoes the first layer have?",
 "144 x 64 = 9,216 weights,\nplus 64 biases: 9,280.",
 ["Your turn now.", "Our network goes from a hundred and forty-four, to thirty-two, to three. If we use sixty-four hidden neurons instead, how many weights does the first layer have?", "Pause the video, and work it out.",
  "A hundred and forty-four times sixty-four is nine thousand, two hundred and sixteen weights.", "Add sixty-four biases, and the first layer has nine thousand, two hundred and eighty numbers to learn."], a_at=3)

# ---------------- Lesson 3
section(3, "Training", "guess, measure, adjust, repeat",
 ["Lesson 3. Training.", "Training is a loop. The network guesses, we measure how wrong it is, and we nudge every weight to make it a little less wrong."], "Lesson 3: Training")
add("flow", ["Each round of the loop has four steps.",
 "First, the network makes guesses for a small batch of fifty pictures.",
 "Next, the loss function measures how wrong those guesses are, as a single number. Lower is better.",
 "Then backward works out, for every weight, which direction would lower the loss.",
 "And the optimizer takes a small step in that direction. One pass through all fifteen hundred pictures is called an epoch."],
 ch="The training loop", head="One round of training", steps=["Guess a\nbatch", "Measure\nthe loss", "Backward", "Step"], note="One pass over all the data = one epoch", at=[1, 2, 3, 4, 4])
code("The training function", ["Here's the whole training function. It builds a fresh network, an Adam optimizer with a learning rate of point zero one, and a cross entropy loss, the usual choice for picking one of several labels.",
 "Each epoch, we shuffle the pictures, and walk through them in batches of fifty. For each batch: guess and measure the loss, clear the old gradients, run backward, and take a step.",
 "And every five epochs, it prints the loss, so that we can watch it learn."],
 TRAIN, [], [{"hl": [0, 1, 2, 3, 4, 5, 6, 7]}, {"hl": list(range(8, 16))}, {"hl": [16, 17]}], ch="The training function", run=False, maxh=6.3, y=-0.65, csc=0.5)
code("Watch it learn", ["Let's train for fifteen epochs.",
 "After five epochs, the loss is point two. After ten, it's point zero two. And after fifteen, it's under point zero one, almost zero.",
 "Then we measure accuracy. On the training pictures, it's a perfect one point zero. On the five hundred test pictures, it's point nine three. That gap is worth a closer look."],
 ["net = train(X, y)", "print(accuracy(net, Xn, yn))", "print(accuracy(net, Xt, yt))"],
 ["5 0.199", "10 0.023", "15 0.007", "1.0", "0.93"], [{"hl": [0]}, {"out": 3}, {"hl": [1, 2], "out": 5}], ch="Watch it learn", pre=BASE + TRAIN + ACC)
worked(3, "read the numbers", "Training accuracy: 1.00\nTest accuracy:     0.93\nTraining loss:     0.007\nWhat do they tell you?", "compare training with test",
 ["Let's work through an example, using the numbers we just got.",
  "The training accuracy is one point zero, the test accuracy is point nine three, and the final loss is point zero zero seven."])
add("table", ["Step by step.",
 "First, the training accuracy of one point zero: the network gets every single training picture right.",
 "Next, the test accuracy of point nine three: on new pictures, it gets about one in fourteen wrong.",
 "The gap between them means the network has partly memorised its training pictures, including their random noise, instead of only learning what circles, squares and triangles look like. That's called overfitting.",
 "The tiny loss confirms it: the network is extremely sure about pictures it has already seen. Ninety-three percent is still good, but the test score is the one that counts."],
 ch="Step by step", head="Step by step: training vs test", cols=["Number", "Value", "Meaning"], widths=[3.4, 2.4, 6.4],
 rows=[["Train accuracy", "1.00", "every training picture right"], ["Test accuracy", "0.93", "about 1 in 14 new ones wrong"], ["Gap", "0.07", "some overfitting"]])
tips(["Result: good, with some overfitting", "Tip: the test score is the real score", "Tip: more varied data reduces overfitting"],
 ["The result: a good network, with some overfitting.",
  "A tip: the test score is the real score. A perfect training score only shows that the network can memorise.",
  "And the best cure for overfitting is usually more, and more varied, training data. Fewer epochs, or a smaller network, can also help."])
practice("A network scores 0.99 on training\ndata and 0.60 on test data.\nWhat's happening?",
 "Strong overfitting. It memorised\nthe training pictures. Get more\nvaried data, or train less.",
 ["Your turn now.", "A network scores point nine nine on training data, and point six on test data. What's happening?", "Pause the video, and think about it for a moment.",
  "It's strong overfitting. The network has memorised the training pictures.", "Get more varied data, use a smaller network, or train for fewer epochs, and test again."], a_at=3)

# ---------------- Lesson 4
section(4, "Testing", "which shapes get mixed up?",
 ["Lesson 4. Testing.", "Ninety-three percent tells us how often the network is wrong. Now let's find out where it goes wrong."], "Lesson 4: Testing")
code("A confusion matrix", ["We get the network's answers for all five hundred test pictures, and build a confusion matrix, like in Unit 1. Rows are the true shapes, and columns are the network's answers.",
 "The diagonal holds the right answers: a hundred and fifty-four circles, a hundred and fifty-three squares, and a hundred and fifty-eight triangles.",
 "The mistakes are spread out. Eight squares were called circles, and eight circles were called triangles. There's no single shape that it can't handle."],
 ["from sklearn.metrics import confusion_matrix", "with torch.no_grad():", "    p = net(torch.tensor(Xt)).argmax(1)", "print(confusion_matrix(yt, p.numpy()))"],
 ["[[154   5   8]", " [  8 153   3]", " [  8   3 158]]"], [{"hl": [0, 1, 2, 3], "out": 3}, {}, {}], ch="A confusion matrix", pre=TRAINED)
code("Where are the mistakes?", ["Let's look at the wrong answers more closely. We collect the sizes of the shapes that were misclassified.",
 "Our helper doesn't save sizes, so we count the ink pixels in each picture instead. More ink usually means a bigger shape.",
 "The wrong answers have seventeen ink pixels on average, and the right ones have twenty-three. So the mistakes lean towards smaller shapes, where a circle, a square and a triangle are only a few pixels apart."],
 ["ink = (Xt > 0.5).sum(1)", "wrong = p.numpy() != yt", "a, b = ink[wrong].mean(), ink[~wrong].mean()", "print(a.round(), b.round())"],
 ["17.0 23.0"], [{"hl": [1]}, {"hl": [0]}, {"hl": [2, 3], "out": 1}], ch="Where are the mistakes?", pre=TRAINED + ["with torch.no_grad():", "    p = net(torch.tensor(Xt)).argmax(1)"])
worked(4, "read a confusion matrix", "         circle square triangle\ncircle     154     5      8\nsquare       8   153      3\ntriangle     8     3    158\nHow many triangles were found?", "read along the triangle row",
 ["Let's work through an example, using our confusion matrix.",
  "Out of all the true triangles, how many did the network find, and what was it most often wrong about?"])
add("table", ["Step by step.",
 "First, read along the triangle row: eight were called circles, three were called squares, and a hundred and fifty-eight were called triangles.",
 "So the total number of true triangles is eight, plus three, plus a hundred and fifty-eight, which is a hundred and sixty-nine.",
 "The network found a hundred and fifty-eight of them. That's about ninety-three percent.",
 "And when it missed a triangle, it most often said circle. Small triangles and small circles can look like the same blob of pixels."],
 ch="Step by step", head="Step by step: the triangle row", cols=["Called", "Count"], widths=[5.0, 4.0],
 rows=[["circle", "8"], ["square", "3"], ["triangle (right)", "158"], ["All true triangles", "169"], ["Found", "158 / 169 = 93%"]])
tips(["Result: 158 of 169, about 93%", "Tip: read each row as one true class", "Tip: look for patterns in mistakes"],
 ["The result: a hundred and fifty-eight of a hundred and sixty-nine triangles, about ninety-three percent.",
  "A tip: read each row of a confusion matrix as one true class, and see where its pictures went.",
  "And look for a pattern in the mistakes, like small shapes. A pattern tells you what kind of data to add."])
practice("Using the same matrix: of the\npictures the network CALLED\ncircles, how many really were?",
 "Circle column: 154 + 8 + 8 = 170.\n154 were real circles: about 91%.",
 ["Your turn now.", "Using the same matrix: of all the pictures that the network called circles, how many really were circles?", "Pause the video, and work it out.",
  "Read down the circle column: a hundred and fifty-four, plus eight, plus eight, is a hundred and seventy.", "A hundred and fifty-four of them were real circles, so that's about ninety-one percent."], a_at=3)

# ---------------- Lesson 5
section(5, "Fixing a Blind Spot", "shapes it has never seen",
 ["Lesson 5. Fixing a blind spot.", "Let's test the network on something new: shapes that are filled in, instead of outlines."], "Lesson 5: Fixing a blind spot")
add("pixels", ["Our helper can also draw filled shapes. Here are three of them: a circle, a square and a triangle, coloured in.",
 "To a person, these are obviously the same shapes as before. But to our network, they're very different pictures. Most of the pixels that used to be empty are now full of ink.",
 "And our network has never seen a single filled shape. Let's find out what it makes of them."],
 ch="Filled shapes", head="Filled-in shapes", images=[dict(px=p, label=n) for n, p in _fill],
 vmax=1.0, cell=0.26, gap=0.8, groups=[[0, 1, 2]], at=[0])
code("Test on filled shapes", ["We make three hundred filled shapes, and measure the accuracy: just point six two. That's a big drop from point nine three.",
 "The confusion matrix shows where. Look at the middle row: of a hundred true squares, the network called eighty-one of them circles. It only got ten right.",
 "A filled square is a big, solid blob of ink, and the network never learned that a blob can have corners. This is a blind spot, caused by the training data, not by the network."],
 ["Xf, yf = make_set(300, seed=3, filled=True)", "print(accuracy(net, Xf, yf))", "with torch.no_grad():", "    p = net(torch.tensor(Xf)).argmax(1)", "print(confusion_matrix(yf, p.numpy()))"],
 ["0.617", "[[100   0   4]", " [ 81  10   9]", " [ 21   0  75]]"], [{"hl": [0, 1], "out": 1}, {"hl": [2, 3, 4], "out": 4}, {}], ch="Test on filled shapes", pre=TRAINED + ["from sklearn.metrics import confusion_matrix"])
code("Fix it with data", ["The fix isn't a bigger network. It's better data. We make fifteen hundred filled shapes, and join them to the fifteen hundred outlines, for three thousand training pictures.",
 "We train a fresh network on the mixture, with exactly the same code.",
 "Now the filled shapes score point nine one, up from point six two. And the outlines still score point nine one, close to before. One network now handles both styles."],
 MIX + ["net2 = train(X2, y2, show=False)", "print(accuracy(net2, Xf, yf))", "print(accuracy(net2, Xt, yt))"],
 ["0.91", "0.91"], [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4, 5], "out": 2}], ch="Fix it with data", pre=TRAINED + ['Xf, yf = make_set(300, seed=3, filled=True)'])
worked(5, "what data would you add?", "A user draws a triangle pointing\ndown. Our code only draws triangles\npointing up. The network says\n\"circle\". What should you do?", "add the missing variety, then retest",
 ["Let's work through an example. Here's another blind spot, found by a user.",
  "Someone draws a triangle pointing down, and the network says circle."])
add("table", ["Step by step.",
 "First, find the cause. Our code only draws triangles pointing up, so an upside-down triangle is something the network has never seen.",
 "Next, add the missing variety. Change the drawing code so that shapes are sometimes flipped or rotated. This trick is called data augmentation.",
 "Then retrain, with exactly the same network and the same training code.",
 "And finally, retest on everything: the old test set, the filled shapes, and the new upside-down triangles, to make sure that nothing else got worse."],
 ch="Step by step", head="Step by step: fixing a blind spot", cols=["Step", "What to do"], widths=[2.8, 9.4],
 rows=[["Cause", "the code never draws downward triangles"], ["Data", "flip and rotate shapes: augmentation"], ["Train", "same network, same code"], ["Retest", "old tests + filled + new triangles"]])
tips(["Result: augment, retrain, retest everything", "Tip: blind spots come from the data", "Tip: keep every old test"],
 ["The result: add flipped and rotated shapes, retrain, and retest everything.",
  "A tip: when a network fails on a whole kind of input, the cause is almost always missing data, not the network itself.",
  "And keep every old test. Each time you fix one problem, check that you haven't created another."])
mistakes(["Trusting the training accuracy", "Testing only on data like the training data", "Making the network bigger to fix a data problem", "Forgetting to retest after a fix"],
 ["Before we put it all together, here are four common mistakes to avoid.",
  "Trusting the training accuracy. Ours was perfect, and it meant very little.",
  "Testing only on data that looks just like the training data, which hides blind spots like filled shapes.",
  "Making the network bigger when the real problem is missing data.",
  "And forgetting to retest everything after a fix."])
practice("After adding filled shapes, the\noutline accuracy dropped from\n0.93 to 0.91. Is the change\nstill worth it?",
 "Yes. Filled shapes went from 0.62\nto 0.91, and outlines dropped only\na little. Overall it's far better.",
 ["Your turn now.", "After adding filled shapes, the accuracy on outlines dropped from point nine three to point nine one. Is the change still worth it?", "Pause the video, and think about it for a moment.",
  "Yes, it is. Filled shapes went from point six two to point nine one, and outlines dropped only slightly.", "Overall, the network is far better, though you could train a little longer to win back those two points."], a_at=3)

# ---------------- Putting it together
add("section", ["Now let's put everything together into one complete program: your shape sorter, from start to finish.",
 "It makes the data, trains the network on both styles of shape, tests it, and then reads your own drawings."],
 ch="Putting it all together: the complete program", tag="Putting it all together", color="#ffd166", title="A Shape Sorter, Start to Finish", sub="data, network, train, use")
add("flow", ["The program has four parts.",
 "Part one makes outlines and filled shapes, for training and for testing.",
 "Part two is the training function, with the network inside it.",
 "Part three trains on the mixture, and prints the test scores.",
 "And part four reads our own typed drawings from a text file, and names each shape."],
 ch="The plan", head="The plan", steps=["1 Data", "2 Network", "3 Train", "4 Use"], note="One program, from code-made pictures to your own drawings", at=[1, 2, 3, 4, 4])
code("Part 1 and 3", ["Parts one and three. The imports, then the data: outlines and filled shapes for training, and both kinds for testing. The train and accuracy functions from earlier sit in between, unchanged.",
 "We train on all three thousand pictures, and print the two test scores: point nine one on outlines, and point nine one on filled shapes."],
 IMP + DATA + MIX + ['Xf, yf = make_set(300, seed=3, filled=True)', "net = train(X2, y2, show=False)", "print(accuracy(net, Xt, yt))", "print(accuracy(net, Xf, yf))"],
 ["0.91", "0.91"], [{"hl": list(range(0, 11))}, {"hl": [11, 12, 13], "out": 2}], ch="Parts 1 and 3", pre=FILES + IMP + TRAIN + ACC, maxh=6.3, y=-0.65, csc=0.55)
code("Part 4: your drawings", ["Part four. Load mine reads our text file: each drawing is a label line, then twelve rows of hashes and dots. And guess turns a drawing into probabilities, and names the most likely shape.",
 "Here are our three drawings again. Triangle, a hundred percent. The filled square, ninety-nine percent, which the first network would almost certainly have called a circle. And the circle, a hundred percent.",
 "That's a complete shape sorter, built and trained by you, and tested on drawings that no code made."],
 MINE + GUESS + ["for px in load_mine():", "    print(guess(net, px))"], ["triangle (100%)", "square (99%)", "circle (100%)"],
 [{"hl": list(range(0, 15))}, {"hl": [15, 16], "out": 3}, {}], ch="Part 4: your drawings", pre=FINAL[:-(len(MINE) + len(GUESS))], maxh=6.3, y=-0.65, csc=0.55)
add("table", ["Let's collect the whole unit in one table.",
 "The data: shapes drawn by code, first outlines only, then outlines and filled shapes.",
 "The model: a neural network with a hundred and forty-four inputs, thirty-two hidden neurons and three outputs, trained with Adam.",
 "The test: point nine three on outlines, but point six two on filled shapes, until we fixed the data. Then point nine one on both.",
 "And use: it reads our own typed drawings, and names all three correctly."],
 ch="The unit in one table", head="The unit in one table", cols=["Step", "What we did"], widths=[2.6, 9.6],
 rows=[["Data", "Code-made shapes: outlines, then + filled"], ["Model", "144 -> 32 -> 3 network, PyTorch"], ["Test", "Filled: 0.62 -> 0.91, outlines 0.91"], ["Use", "Reads our own typed drawings"]])
add("outro", ["That's Unit 7 of AI Projects for Beginners. You've built and trained a neural network, tested it properly, and fixed a blind spot with better data.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next time, in the final unit, you'll plan and build your own AI app, from start to finish."], next="Unit 8: Your Own AI App, Start to Finish")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
