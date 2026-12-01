from dl_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="dl_u8", course=COURSE, unit_no=8, unit="A Complete Deep Learning Project", units=UNITS,
 title="Deep Learning and Neural Networks, Unit 8: A Complete Deep Learning Project in PyTorch",
 summary="Run a deep learning project from start to finish in PyTorch. Set a goal and a way to measure it, split the data into training, validation and test sets, and build a baseline. Write one reusable training function with a best-model checkpoint, then improve step by step: a fully connected network, a convolutional network, and data augmentation that teaches the model to read digits that are not perfectly centered. Finish like a professional: test once, study the mistakes, save the model, load it back and use it. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with the whole project as one complete program. Every program shown has been run, and its real output is on screen.",
 prev="Deep Learning and Neural Networks, Unit 7: Sequences, Embeddings and Attention", next="Large Language Models, Unit 1",
 tags="deep learning project, PyTorch project, end to end deep learning, data augmentation, baseline model, validation set, model checkpoint, CNN PyTorch, error analysis, save and load model PyTorch, state_dict, torch.save, handwritten digits, deep learning course, PyTorch for beginners, Sigma AI Academy",
 hashtags="#DeepLearning #PyTorch #MachineLearning",
 thumb=("DEEP LEARNING  ·  UNIT 8", "A FULL", "PROJECT", "baseline, CNN, augmentation"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
IMP = ["import torch", "import copy", "from torch import nn", "from torch.utils.data import (", "    TensorDataset, DataLoader)", "from sklearn.model_selection import (", "    train_test_split)"]
DIG = ["from sklearn.datasets import load_digits", "d = load_digits()", "X = torch.from_numpy(d.data).float() / 16", "X = X.view(-1, 1, 8, 8)", "y = torch.from_numpy(d.target)"]
SPLIT = ["Xtr, Xte, ytr, yte = train_test_split(", "    X, y, test_size=0.2, random_state=0)", "Xtr, Xva, ytr, yva = train_test_split(", "    Xtr, ytr, test_size=0.25, random_state=0)"]
TOOLS = ["loss_fn = nn.CrossEntropyLoss()", "train_ds = TensorDataset(Xtr, ytr)", "loader = DataLoader(train_ds, batch_size=32,", "                    shuffle=True)"]
EVAL = ["def evaluate(model, X, y):", "    model.eval()", "    with torch.no_grad():", "        out = model(X)", "    loss = round(loss_fn(out, y).item(), 3)", "    hits = (out.argmax(dim=1) == y).float()", "    return loss, round(hits.mean().item(), 3)"]
SHIFT = ["def shift(X):", "    return torch.roll(X, shifts=1, dims=3)"]
REPORT = ["Xvs = shift(Xva)", "def report(model):", "    clean = evaluate(model, Xva, yva)[1]", "    moved = evaluate(model, Xvs, yva)[1]", "    return clean, moved"]
AUG = ["def augment(xb):", "    dy, dx = torch.randint(-1, 2, (2,))", "    return torch.roll(xb, (int(dy), int(dx)),", "                      dims=(2, 3))"]
FIT_A = ["def fit(model):", "    opt = torch.optim.Adam(model.parameters(),", "                           lr=0.01)", "    best, best_state = 9.0, None", "    for epoch in range(30):", "        model.train()", "        for xb, yb in loader:", "            loss = loss_fn(model(xb), yb)", "            opt.zero_grad()", "            loss.backward()", "            opt.step()"]
FITAUG_A = ["def fit(model, aug=False):", "    opt = torch.optim.Adam(model.parameters(),", "                           lr=0.01)", "    best, best_state = 9.0, None", "    for epoch in range(30):", "        model.train()", "        for xb, yb in loader:", "            if aug:", "                xb = augment(xb)", "            loss = loss_fn(model(xb), yb)", "            opt.zero_grad()", "            loss.backward()", "            opt.step()"]
FIT_B = ["        va, acc = evaluate(model, Xva, yva)", "        if va < best:", "            best = va", "            best_state = copy.deepcopy(", "                model.state_dict())", "    model.load_state_dict(best_state)", "    return model"]
LIN = ["def make_linear():", "    return nn.Sequential(", "        nn.Flatten(), nn.Linear(64, 10))"]
MLP = ["def make_mlp():", "    return nn.Sequential(", "        nn.Flatten(),", "        nn.Linear(64, 64), nn.ReLU(),", "        nn.Linear(64, 10))"]
CNN = ["def make_cnn():", "    return nn.Sequential(", "        nn.Conv2d(1, 16, 3, padding=1),", "        nn.ReLU(), nn.MaxPool2d(2),", "        nn.Conv2d(16, 32, 3, padding=1),", "        nn.ReLU(), nn.MaxPool2d(2),", "        nn.Flatten(),", "        nn.Linear(128, 10))"]
DATA = IMP + DIG + SPLIT + TOOLS + EVAL + SHIFT + REPORT
BASE = DATA + FIT_A + FIT_B
BASE2 = DATA + AUG + FITAUG_A + FIT_B
FINAL = ["torch.manual_seed(0)", "model = fit(make_cnn(), aug=True)"]
SAVE = ["torch.save(model.state_dict(),", "           \"digit_reader.pt\")"]
WRONG = ["model.eval()", "with torch.no_grad():", "    pred = model(Xte).argmax(dim=1)", "wrong = (pred != yte).nonzero().flatten()"]
READ = ["def read(image):", "    model.eval()", "    with torch.no_grad():", "        out = model(image.view(1, 1, 8, 8))", "    p = torch.softmax(out, dim=1)", "    digit = p.argmax().item()", "    return digit, round(p.max().item(), 3)"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Deep Learning and Neural Networks, Unit 8: a complete deep learning project.",
 "In seven units, you've collected the tools: tensors, networks, training loops, optimizers, regularization, convolutions, and attention. In this last unit, you'll use them the way a practitioner does: in order, on one problem, from the first question to a saved model. There is very little new code here. What is new is the way of working.",
 "First, the goal, the data, and a way to measure.",
 "Then a training function, and a baseline.",
 "A better model.",
 "Better data, through augmentation.",
 "And finally: test, inspect, save, and use.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 8: A Complete Deep Learning Project",
 topics=["1  Goal, data and measure", "2  A training function and a baseline", "3  A better model", "4  Better data: augmentation", "5  Test, inspect, save, use"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Goal, Data and Measure", "decide what success means before you train",
 ["Lesson 1. Goal, data, and measure.", "A project doesn't begin with a model. It begins with a question: what exactly should this system do, and how will we know that it does?"], "Lesson 1: Goal, data and measure")
add("flow", ["Here is the path of a deep learning project. You'll recognize it from Machine Learning Foundations.",
 "Set a goal, and choose a measure for it.",
 "Split the data, and build a simple baseline.",
 "Improve, one change at a time, judging every change on the validation set.",
 "And finish: test once, look at the mistakes, and save the model. Each lesson of this unit is one stage of this path."],
 ch="The path", head="The path of a project", steps=["Goal and\nmeasure", "Split and\nbaseline", "Improve,\nstep by step", "Test, save,\nuse"], note="One change at a time, judged on validation", at=[1, 2, 3, 4, 4])
add("bullets", ["Our project: a reader for handwritten digits that could be used in the real world.",
 "In Unit 6, we found a weakness. Shift a digit by a single pixel, and our networks fell apart. Real digits are never perfectly centered.",
 "So the goal has two parts. Read centered digits correctly.",
 "And keep reading them when they are shifted by one pixel.",
 "That gives two measures: accuracy on clean images, and accuracy on shifted images. A model has to do well on both."],
 ch="The goal", head="The goal: a digit reader you can rely on",
 items=["Real digits are not perfectly centered", "Part 1: read centered digits", "Part 2: read digits shifted by a pixel", "Two measures: clean and shifted accuracy"])
worked(1, "data, split and measure", "Load the digits as grids, make three sets,\nand write the function that measures\nclean and shifted accuracy.", "train, validation, test; clean and shifted",
 ["Let's work through an example. We'll load the digits as grids, and make three sets: training, validation, and test.",
  "Then we'll write the functions that measure a model, on clean images and on shifted ones."])
code("Three sets of grids", ["Load the digits, scale them, and reshape them into grids with one channel, as in Unit 6.",
 "Set aside twenty percent as the test set. We won't touch it until lesson 5.",
 "Take a quarter of the rest as the validation set.",
 "That leaves one thousand and seventy-seven images for training, three hundred and sixty for validation, and three hundred and sixty for testing."],
 DIG + SPLIT + ["print(len(Xtr), len(Xva), len(Xte))"],
 ["1077 360 360"],
 [{"hl": [0, 1, 2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8]}, {"hl": [9], "out": 1}], ch="Three sets of grids", pre=IMP, maxh=5.9)
code("Look at the data", ["Before you train anything, look at the data. Here, we count how many training images there are of each digit.",
 "Bin count gives one count for each of the ten classes.",
 "The rarest digit has ninety-six images, and the most common has one hundred and seventeen. So the classes are roughly balanced, and plain accuracy is a fair measure.",
 "If one digit were ten times as common as the others, accuracy alone would mislead us, as you saw in Machine Learning Foundations."],
 ["counts = torch.bincount(ytr)", "print(len(counts))", "print(counts.min().item(),", "      counts.max().item())"],
 ["10", "96 117"],
 [None, {"hl": [0, 1], "out": 1}, {"hl": [2, 3], "out": 2}, {"hl": [2, 3], "out": 2}], ch="Look at the data", pre=IMP + DIG + SPLIT)
code("A shifted image", ["The function shift moves every image one pixel to the right, with torch dot roll.",
 "Here are the first three rows of one validation image.",
 "And the same rows after the shift. Every number has moved one place to the right. To us, it is the same digit."],
 SHIFT + ["img = (Xva[0, 0] * 16).int()", "for row in img[:3]:", "    print(row.tolist())", "moved = (shift(Xva)[0, 0] * 16).int()", "for row in moved[:3]:", "    print(row.tolist())"],
 ["[0, 0, 5, 12, 9, 1, 0, 0]", "[0, 0, 14, 14, 13, 13, 0, 0]", "[0, 3, 12, 1, 1, 13, 4, 0]", "[0, 0, 0, 5, 12, 9, 1, 0]", "[0, 0, 0, 14, 14, 13, 13, 0]", "[0, 0, 3, 12, 1, 1, 13, 4]"],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4], "out": 3}, {"hl": [5, 6, 7], "out": 6}], ch="A shifted image", pre=IMP + DIG + SPLIT, maxh=6.3, y=-0.65)
code("The measure", ["Evaluate is the function from Unit 5. It returns the loss and the accuracy of a model on any set.",
 "X v s is the validation set, shifted.",
 "Report returns our two measures: the accuracy on the clean validation images, and on the shifted ones.",
 "Try it on a network that hasn't been trained. Zero point one one seven, and zero point one one four. With ten digits, guessing gives about ten percent. That is the floor. Anything we train has to do far better than this."],
 EVAL + REPORT + ["torch.manual_seed(0)", "print(report(nn.Sequential(", "    nn.Flatten(), nn.Linear(64, 10))))"],
 ["(0.117, 0.114)"],
 [{"hl": [0, 1, 2, 3, 4, 5, 6]}, {"hl": [7]}, {"hl": [8, 9, 10, 11]}, {"hl": [12, 13, 14], "out": 1}], ch="The measure", pre=IMP + DIG + SPLIT + TOOLS + SHIFT, maxh=6.2)
add("table", ["Step by step.",
 "The training set, one thousand and seventy-seven images, is for learning.",
 "The validation set, three hundred and sixty images, is for every decision we make along the way. We measure it clean, and shifted.",
 "The test set, three hundred and sixty images, is for one final measurement."],
 ch="Step by step", head="Step by step: three sets, two measures", cols=["Set", "Images", "Used for"], widths=[3.2, 2.6, 6.4],
 rows=[["Training", "1077", "Learning"], ["Validation", "360", "Decisions: clean and shifted"], ["Test", "360", "One final measurement"]])
tips(["Result: three sets and a two-part measure", "Tip: write the measure before the model", "Tip: measure what users will really meet"],
 ["The result: three sets of data, and a measure with two parts.",
  "A tip. Write the measure before you write the model.",
  "Another tip. Measure what the users of your model will really meet. Here, that includes digits that are off center."])
mistakes(["Starting with the model, not the goal", "Measuring only the easy case", "Peeking at the test set along the way"],
 ["Three mistakes to avoid.", "First, starting with the model instead of the goal.",
  "Second, measuring only the easy case. Clean accuracy alone would have hidden our weakness.",
  "Third, peeking at the test set along the way."])
practice("A model scores 0.98 on clean validation images\nand 0.55 on shifted ones.\nIs it ready for real, hand-written input?",
 "No. Real input is not perfectly centered,\nso the 0.55 is what users would see.",
 ["Your turn.", "A model scores zero point nine eight on clean validation images, and zero point five five on shifted ones. Is it ready for real, handwritten input?", "Pause and think.",
  "No.", "Real input is not perfectly centered. So the fifty-five percent is much closer to what users would see."], a_at=3)

# ---------------- Lesson 2
section(2, "A Training Function and a Baseline", "one function for every model; a number to beat",
 ["Lesson 2. A training function, and a baseline.", "We're going to train several models. So we write the training code once, as a function, and reuse it for every one of them."], "Lesson 2: A training function and a baseline")
add("bullets", ["Our function, fit, combines three things you already know.",
 "The mini batch loop with Adam, from Unit 4.",
 "The validation loss after every epoch, from Unit 5.",
 "And the checkpoint: a copy of the parameters at the best validation loss, which is loaded back at the end.",
 "So whatever model we hand to fit, we get it back at its best epoch."],
 ch="One function", head="One training function: fit",
 items=["Mini-batches and Adam (Unit 4)", "Validation loss every epoch (Unit 5)", "Keep the best checkpoint (Unit 5)", "Returns the model at its best epoch"])
code("fit, part 1: the loop", ["Here is the first half of fit.",
 "Adam, with a learning rate of zero point zero one.",
 "The best validation loss so far, and the best state.",
 "Thirty epochs. In each one, model dot train, and then the five lines on every batch."],
 FIT_A, [],
 [None, {"hl": [1, 2]}, {"hl": [3]}, {"hl": [4, 5, 6, 7, 8, 9, 10]}], ch="fit, part 1: the loop", pre=IMP, maxh=5.9)
code("fit, part 2: the checkpoint", ["And the second half, still inside the loop over the epochs.",
 "After each epoch, measure the validation loss.",
 "If it is a new record, take a deep copy of the parameters.",
 "After the last epoch, load the best parameters back, and return the model."],
 FIT_B, [],
 [None, {"hl": [0]}, {"hl": [1, 2, 3, 4]}, {"hl": [5, 6]}], ch="fit, part 2: the checkpoint", pre=DATA + FIT_A, maxh=5.6)
add("bullets", ["Now, the baseline. A baseline is the simplest model that could reasonably work.",
 "It gives you a number to beat. Without it, you can't tell whether a complicated model is earning its keep.",
 "It also tests your whole pipeline: the data, the loop, and the measure, before anything complicated is involved.",
 "Our baseline is a single linear layer, straight from the pixels to the ten scores. That is logistic regression, from Machine Learning Foundations."],
 ch="The baseline", head="Why start with a baseline?",
 items=["The simplest model that could work", "It gives a number to beat", "It tests the whole pipeline", "Ours: one linear layer"])
worked(2, "baseline and first network", "Train the linear baseline, then a network\nwith one hidden layer of 64 neurons.\nReport clean and shifted accuracy for both.", "fit(model), then report(model)",
 ["Let's work through an example. We'll train the linear baseline, and then a network with one hidden layer of sixty-four neurons.",
  "For both, we'll report the clean and the shifted accuracy on the validation set."])
code("The baseline", ["The baseline: flatten the grid, and one linear layer.",
 "Fix the seed, and fit it.",
 "On clean validation images: zero point nine six seven. A single layer already reads ninety-seven percent of centered digits.",
 "On shifted images: zero point four seven two. Less than half. That is the number to beat."],
 LIN + ["torch.manual_seed(0)", "linear = fit(make_linear())", "print(report(linear))"],
 ["(0.967, 0.472)"],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5], "out": 1}, {"hl": [5], "out": 1}], ch="The baseline", pre=BASE)
code("One hidden layer", ["Now the fully connected network from Unit 4, with one hidden layer.",
 "The same seed, and the same fit.",
 "Clean: zero point nine seven two. Two more images than the baseline.",
 "Shifted: zero point five four two. Better, but still nowhere near usable."],
 MLP + ["torch.manual_seed(0)", "mlp = fit(make_mlp())", "print(report(mlp))"],
 ["(0.972, 0.542)"],
 [{"hl": [0, 1, 2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7], "out": 1}, {"hl": [7], "out": 1}], ch="One hidden layer", pre=BASE)
code("How big are they?", ["Before we compare the two models, let's count their parameters, with the line from Unit 2.",
 "The function size adds up the number of values in every parameter tensor.",
 "The baseline has six hundred and fifty: sixty-four weights and one bias, for each of the ten digits.",
 "The network with a hidden layer has four thousand eight hundred and ten. More than seven times as many."],
 ["def size(model):", "    return sum(p.numel()", "               for p in model.parameters())", "print(size(make_linear()))", "print(size(make_mlp()))"],
 ["650", "4810"],
 [None, {"hl": [0, 1, 2]}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}], ch="How big are they?", pre=IMP + LIN + MLP)
add("table", ["Step by step.",
 "The baseline: six hundred and fifty parameters, ninety-seven percent clean, forty-seven percent shifted.",
 "The network with a hidden layer: four thousand eight hundred and ten parameters, ninety-seven percent clean, fifty-four percent shifted.",
 "Seven times the parameters bought very little. On clean images, the problem is nearly solved by the baseline. The real work is in the second column."],
 ch="Step by step", head="Step by step: the first two models", cols=["Model", "Parameters", "Clean", "Shifted"], widths=[4.4, 2.8, 2.4, 2.4],
 rows=[["Linear baseline", "650", "0.967", "0.472"], ["One hidden layer", "4810", "0.972", "0.542"]])
tips(["Result: a baseline of 0.967 and 0.472", "Tip: write the training code once", "Tip: fix the seed for a fair comparison"],
 ["The result: a baseline of zero point nine six seven clean, and zero point four seven two shifted.",
  "A tip. Write the training code once, as a function, and use it for every model.",
  "Another tip. Fix the seed before each run, so that the comparison is fair."])
mistakes(["Skipping the baseline", "Copying the training loop for each model", "Reporting the last epoch, not the best"],
 ["Three mistakes to avoid.", "First, skipping the baseline. You'd never learn that one layer already scores ninety-seven percent.",
  "Second, copying and pasting the training loop for each model. Sooner or later, the copies differ.",
  "Third, reporting the model from the last epoch, instead of the best one."])
practice("Your large network scores 0.91.\nA one-layer baseline scores 0.90.\nWhat does that tell you?",
 "The large network adds almost nothing.\nLook at the data or the goal, not at more layers.",
 ["Your turn.", "Your large network scores zero point nine one. A one layer baseline scores zero point nine. What does that tell you?", "Pause and think.",
  "The large network adds almost nothing.", "When a simple model does nearly as well, more layers are rarely the answer. Look at the data, or at how the goal is measured."], a_at=3)

# ---------------- Lesson 3
section(3, "A Better Model", "choose the architecture for the data",
 ["Lesson 3. A better model.", "Our data are images, and the weakness is about position. Unit 6 gave us an architecture built for exactly that."], "Lesson 3: A better model")
add("bullets", ["When you improve a model, don't reach for more layers at random. Ask what the model cannot see.",
 "A fully connected network learns every position separately. So a shifted digit is a new digit to it.",
 "A convolutional network uses the same small kernels at every position, and pooling adds some tolerance.",
 "So the architecture itself carries knowledge about images. That is usually worth more than extra size."],
 ch="Which model?", head="Match the architecture to the data",
 items=["Ask what the model cannot see", "Fully connected: positions are separate", "CNN: the same kernels everywhere", "The right design beats extra size"])
worked(3, "a convolutional network", "Build a CNN with two convolution blocks:\n16 and 32 kernels, with padding and pooling.\nFit it, and compare with the first two models.", "conv, ReLU, pool, twice; then Linear",
 ["Let's work through an example. We'll build a convolutional network with two blocks: sixteen kernels, then thirty-two, each with padding and pooling.",
  "Then we'll fit it with the same function, and compare it with the first two models."])
code("The CNN", ["Here is the network.",
 "The first block: sixteen kernels of three by three, with padding of one, so the image stays eight by eight. Then ReLU, and pooling down to four by four.",
 "The second block: thirty-two kernels, ReLU, and pooling down to two by two.",
 "Flatten. Thirty-two channels, times two, times two, is one hundred and twenty-eight values. And the linear layer gives ten scores.",
 "Check the shape with five images: five rows of ten scores."],
 CNN + ["print(make_cnn()(Xva[:5]).shape)"],
 ["torch.Size([5, 10])"],
 [None, {"hl": [2, 3]}, {"hl": [4, 5]}, {"hl": [6, 7]}, {"hl": [8], "out": 1}], ch="The CNN", pre=IMP + DIG + SPLIT, maxh=5.6)
add("table", ["Let's trace one image through the network, as we did in Unit 6.",
 "It goes in as one channel of eight by eight.",
 "The first convolution, with padding, gives sixteen maps of eight by eight. Pooling halves them to four by four.",
 "The second convolution gives thirty-two maps of four by four. Pooling halves them to two by two.",
 "Flatten gives one hundred and twenty-eight values, and the linear layer gives ten scores. In total, the network has six thousand and ninety parameters. That is only a little more than the network with one hidden layer."],
 ch="Trace the shapes", head="Trace the shapes: 6,090 parameters", cols=["Layer", "Output shape"], widths=[6.2, 5.0],
 rows=[["Input", "1 x 8 x 8"], ["Conv 16, ReLU", "16 x 8 x 8"], ["MaxPool", "16 x 4 x 4"], ["Conv 32, ReLU", "32 x 4 x 4"], ["MaxPool", "32 x 2 x 2"], ["Flatten, Linear", "128, then 10"]])
code("Fit the CNN", ["The same seed, and the same fit. Nothing about the training changes.",
 "Clean: zero point nine seven eight. The best so far.",
 "Shifted: zero point six eight one. A clear step up from fifty-four percent, and still not good enough."],
 ["torch.manual_seed(0)", "cnn = fit(make_cnn())", "print(report(cnn))"],
 ["(0.978, 0.681)"],
 [{"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [2], "out": 1}], ch="Fit the CNN", pre=BASE + CNN)
add("table", ["Step by step.",
 "The linear baseline: forty-seven percent on shifted images.",
 "One hidden layer: fifty-four percent.",
 "The convolutional network: sixty-eight percent.",
 "Each model is better than the last. But look at the gap that remains between the two columns: ninety-eight percent, against sixty-eight. The architecture helped. It didn't solve the problem."],
 ch="Step by step", head="Step by step: three models", cols=["Model", "Clean", "Shifted"], widths=[5.6, 3.2, 3.2],
 rows=[["Linear baseline", "0.967", "0.472"], ["One hidden layer", "0.972", "0.542"], ["CNN", "0.978", "0.681"]])
add("bullets", ["Notice what we've been doing with these tables. We are keeping a record of every experiment.",
 "For each run, write down what you changed.",
 "The seed, and the settings, so that you can repeat it.",
 "And every measure, not just the one that improved.",
 "It sounds like bookkeeping. But after ten runs, this record is the only way to know what you've really learned."],
 ch="Keep a record", head="Keep a record of every run",
 items=["What changed in this run", "The seed and the settings", "Every measure, not just the best one", "After ten runs, it is your memory"])
tips(["Result: CNN 0.978 clean, 0.681 shifted", "Tip: change the model, keep the rest fixed", "Tip: watch the measure that is weakest"],
 ["The result: the convolutional network scores zero point nine seven eight clean, and zero point six eight one shifted.",
  "A tip. When you change the model, keep everything else fixed: the data, the seed, the training function.",
  "Another tip. Watch the measure that is weakest. That is where the project is decided."])
mistakes(["Adding layers without a reason", "Changing several things at once", "Stopping when one measure looks good"],
 ["Three mistakes to avoid.", "First, adding layers without a reason.",
  "Second, changing several things at once. You won't know which change helped.",
  "Third, stopping when one of your measures looks good, while the other is still poor."])
practice("The CNN reaches 0.978 clean and 0.681 shifted.\nTraining accuracy on clean images is 1.0.\nWhat has the network never seen?",
 "A shifted digit.\nAll its training images are centered.",
 ["Your turn.", "The convolutional network reaches zero point nine seven eight clean, and zero point six eight one shifted. Its training accuracy on clean images is one point zero. What has the network never seen?", "Pause and think.",
  "A shifted digit.", "Every one of its training images is centered. It can't learn what it is never shown. And that points to the next step."], a_at=3)

# ---------------- Lesson 4
section(4, "Better Data: Augmentation", "show the network what it will meet",
 ["Lesson 4. Better data: augmentation.", "The network fails on shifted digits because it has never seen one. So let's show it some."], "Lesson 4: Better data: augmentation")
add("bullets", ["We don't need to collect new images. We can make them.",
 "Data augmentation means changing the training examples in ways that don't change their label. A digit moved by one pixel is still the same digit.",
 "So in every training step, we shift the batch by a random amount: one pixel up or down, left or right, or not at all.",
 "The network never sees exactly the same picture twice, and it learns that position doesn't matter.",
 "Augmentation is applied to the training data only. The validation and test images are never changed at random."],
 ch="Augmentation", head="Data augmentation",
 items=["Make new examples from the ones you have", "Change the image, not the label", "A random small shift at every step", "Training data only"])
code("augment, and fit with augmentation", ["The function augment takes a batch. It draws two random whole numbers from minus one, zero, and one: a vertical shift, and a horizontal one.",
 "And it rolls the whole batch by those amounts. Dimension two is the height, and dimension three is the width.",
 "In fit, there is one new argument, aug.",
 "And two new lines. When aug is true, each batch is augmented before the model sees it. The rest of fit is unchanged."],
 AUG + FITAUG_A, [],
 [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [11, 12]}], ch="augment, and fit with augmentation", pre=IMP, maxh=6.3, y=-0.65)
worked(4, "the CNN, with augmentation", "Train the same CNN again, with random shifts.\nCompare clean and shifted accuracy\nwith the run without augmentation.", "fit(make_cnn(), aug=True)",
 ["Let's work through an example. We'll train the same convolutional network again, this time with random shifts.",
  "Then we'll compare its clean and shifted accuracy with the run without augmentation."])
code("Fit with augmentation", ["The same seed, the same network, and aug equals true. That is the only change.",
 "Clean: zero point nine seven eight. Exactly as before. The augmentation cost us nothing on centered digits.",
 "Shifted: zero point nine seven two. Up from zero point six eight one. The weakness that every model has shown since Unit 6 is gone."],
 ["torch.manual_seed(0)", "model = fit(make_cnn(), aug=True)", "print(report(model))"],
 ["(0.978, 0.972)"],
 [{"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [2], "out": 1}], ch="Fit with augmentation", pre=BASE2 + CNN)
add("table", ["Step by step, through the whole project so far.",
 "The baseline: forty-seven percent on shifted images.",
 "A hidden layer: fifty-four.",
 "A convolutional network: sixty-eight.",
 "The same network with augmented data: ninety-seven. The biggest gain of the whole project came from the data, not from the model. That is one of the most reliable lessons in deep learning."],
 ch="Step by step", head="Step by step: four steps", cols=["Model", "Clean", "Shifted"], widths=[5.6, 3.2, 3.2],
 rows=[["Linear baseline", "0.967", "0.472"], ["One hidden layer", "0.972", "0.542"], ["CNN", "0.978", "0.681"], ["CNN + augmentation", "0.978", "0.972"]])
add("bullets", ["Shifting is only one kind of augmentation. The right kind depends on your data.",
 "For photos, a mirror image is usually fine. A cat facing left is still a cat.",
 "Small rotations, and small crops, copy the way that people really hold a camera.",
 "Changes in brightness copy different lighting.",
 "The rule is always the same. Ask: would a person still give this example the same label? If yes, it is a candidate. If not, leave it out."],
 ch="Other augmentations", head="Other kinds of augmentation",
 items=["Photos: mirror images", "Small rotations and crops", "Changes in brightness", "The rule: the label must stay the same"])
add("table", ["Not every idea works, and an honest project says so. We tried two more changes on top of the augmented network.",
 "Dropout, from Unit 5, with a rate of zero point three: zero point nine seven eight clean, and zero point nine seven five shifted. That is one more image out of three hundred and sixty. It is not a real gain.",
 "Training for sixty epochs instead of thirty: about the same again.",
 "So we keep the simpler model. When a change doesn't clearly help, leave it out. Every extra part is something to maintain, and to explain."],
 ch="What did not help", head="What did not help", cols=["Extra change", "Clean", "Shifted"], widths=[5.6, 3.2, 3.2],
 rows=[["None (our model)", "0.978", "0.972"], ["Dropout 0.3", "0.978", "0.975"], ["60 epochs", "about the same", "about the same"]])
tips(["Result: 0.978 clean, 0.972 shifted", "Tip: augment with changes you expect to meet", "Tip: never augment validation or test data"],
 ["The result: zero point nine seven eight clean, and zero point nine seven two shifted.",
  "A tip. Augment with the kinds of change you expect to meet in real use.",
  "Another tip. Never augment the validation or the test data at random. They must stay the same from run to run."])
mistakes(["Augmenting in a way that changes the label", "Augmenting the validation set", "Expecting a bigger model to fix missing data"],
 ["Three mistakes to avoid.", "First, augmenting in a way that changes the label. Turn a six upside down, and it becomes a nine.",
  "Second, augmenting the validation set, so that its score changes from run to run.",
  "Third, expecting a bigger model to make up for something the data never shows."])
practice("You train a reader for the digits 0 to 9.\nIs flipping each image upside down\na good augmentation?",
 "No. A flipped 6 looks like a 9:\nthe change must not alter the label.",
 ["Your turn.", "You train a reader for the digits zero to nine. Is flipping each image upside down a good augmentation?", "Pause and think.",
  "No.", "A six, flipped upside down, looks like a nine. An augmentation must never change what the label should be."], a_at=3)

# ---------------- Lesson 5
section(5, "Test, Inspect, Save, Use", "finish the project properly",
 ["Lesson 5. Test, inspect, save, and use.", "We've chosen our model on the validation set. Now it is time to finish the project properly."], "Lesson 5: Test, inspect, save, use")
add("flow", ["Finishing has four steps.",
 "Test once. This is the honest number that you report.",
 "Inspect the mistakes. Numbers tell you how often the model fails. The mistakes tell you how.",
 "Save the trained parameters to a file.",
 "And use the model: load the file in a fresh program, and make predictions with it."],
 ch="Four steps", head="Finishing a project", steps=["Test\nonce", "Inspect the\nmistakes", "Save the\nparameters", "Load\nand use"], note="A model is finished when someone else can use it", at=[1, 2, 3, 4, 4])
worked(5, "finishing the digit reader", "Test the chosen model once, clean and shifted.\nList its mistakes. Save it, load it into\na new network, and read a digit.", "evaluate, inspect, torch.save, load, predict",
 ["Let's work through an example. We'll test the chosen model once, on clean and on shifted test images, and list its mistakes.",
  "Then we'll save it, load it into a brand new network, and use that to read a digit."])
code("Test once", ["Here, for the first time, is the test set.",
 "Clean test images: a loss of zero point zero five nine, and an accuracy of zero point nine eight three.",
 "Shifted test images: an accuracy of zero point nine eight one.",
 "Both are close to the validation scores. That is what an honest process looks like: no surprises at the end."],
 ["print(evaluate(model, Xte, yte))", "print(evaluate(model, shift(Xte), yte))"],
 ["(0.059, 0.983)", "(0.068, 0.981)"],
 [{"hl": [0, 1]}, {"hl": [0], "out": 1}, {"hl": [1], "out": 2}, {"hl": [0, 1], "out": 2}], ch="Test once", pre=BASE2 + CNN + FINAL)
code("Inspect the mistakes", ["Now the mistakes. Get the model's prediction for every test image.",
 "Find the positions where the prediction differs from the label.",
 "There are six.",
 "For each one, make a pair: the true digit, and the predicted digit.",
 "An eight read as a one, twice. A one read as a nine, and as a six. A five read as a nine. A four read as a one.",
 "Half of the mistakes involve the digit one. If we wanted to improve this model further, that is where we would look first."],
 ["model.eval()", "with torch.no_grad():", "    pred = model(Xte).argmax(dim=1)", "wrong = (pred != yte).nonzero().flatten()", "print(len(wrong))", "pairs = [(yte[i].item(), pred[i].item())", "         for i in wrong]", "print(pairs[:3])", "print(pairs[3:])"],
 ["6", "[(8, 1), (5, 9), (8, 1)]", "[(1, 9), (4, 1), (1, 6)]"],
 [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4], "out": 1}, {"hl": [5, 6, 7, 8], "out": 3}, {"hl": [7, 8], "out": 3}, {"hl": [7, 8], "out": 3}], ch="Inspect the mistakes", pre=BASE2 + CNN + FINAL, maxh=5.6)
code("Save, load and use", ["Save the state dict to a file, as in Unit 3.",
 "Now pretend this is a new program. Build a fresh, untrained network of the same shape, and load the saved parameters into it.",
 "The function read takes one image, runs the model, and returns the predicted digit, and its probability.",
 "The first test image: a two, with a probability of one point zero. The true label is two.",
 "And one of the six mistakes: the model says one, with a probability of only zero point five two. It is unsure, and that is useful to know. A low probability is a signal to ask a human."],
 SAVE + ["model = make_cnn()", "model.load_state_dict(", "    torch.load(\"digit_reader.pt\"))"] + READ + ["print(read(Xte[0]), yte[0].item())", "print(read(Xte[wrong[0]]))"],
 ["(2, 1.0) 2", "(1, 0.523)"],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6, 7, 8, 9, 10, 11]}, {"hl": [12], "out": 1}, {"hl": [13], "out": 2}], ch="Save, load and use", pre=BASE2 + CNN + FINAL + WRONG, maxh=6.3, y=-0.65)
code("How sure is the model?", ["Let's look at those probabilities more closely.",
 "For the first three mistakes, print what read returns.",
 "An eight read as a one, with a probability of zero point five two. A five read as a nine, with zero point six two. An eight read as a one, with zero point seven two. Each time the model was wrong, it was also unsure.",
 "Now count the test images where the model is more than ninety percent sure.",
 "Three hundred and twenty-one, out of three hundred and sixty. And how many of the six mistakes are among them? None. So here is a practical design: accept the answers the model is sure about, and send the other thirty-nine images to a person. On this test set, every accepted answer is correct."],
 ["for i in wrong[:3]:", "    print(read(Xte[i]), yte[i].item())", "sure = [read(x)[1] > 0.9 for x in Xte]", "print(sum(sure), len(sure))", "print(sum(s for i, s in enumerate(sure)", "          if i in wrong))"],
 ["(1, 0.523) 8", "(9, 0.62) 5", "(1, 0.718) 8", "321 360", "0"],
 [None, {"hl": [0, 1], "out": 3}, {"hl": [0, 1], "out": 3}, {"hl": [2, 3], "out": 4}, {"hl": [4, 5], "out": 5}], ch="How sure is the model?", pre=BASE2 + CNN + FINAL + WRONG + READ)
add("bullets", ["One more thing belongs with a finished model: a short, honest description of it.",
 "What it does: it reads a single digit from an eight by eight grayscale image.",
 "What it was trained on, and how it scored: about ninety-eight percent, on centered digits and on digits shifted by one pixel.",
 "What it is weak at: the digit one, in half of its mistakes. And we never measured shifts of two pixels or more, so we make no promise about them.",
 "And how to load it. With these notes, someone else can use your model safely, without having to guess."],
 ch="Describe the model", head="Describe the finished model",
 items=["What it does", "The data and the test scores", "Known weak spots and untested cases", "How to load and call it"])
add("table", ["Step by step.",
 "Tested once: ninety-eight percent, on clean and on shifted images.",
 "Inspected: six mistakes, half of them involving the digit one.",
 "Saved to a file, and loaded into a fresh network.",
 "And used: the model returns a digit, and a probability that tells us when it is unsure."],
 ch="Step by step", head="Step by step: finishing", cols=["Step", "What we found"], widths=[3.6, 8.6],
 rows=[["Test", "0.983 clean, 0.981 shifted"], ["Inspect", "6 mistakes; the digit 1 in half"], ["Save and load", "digit_reader.pt"], ["Use", "A digit and its probability"]])
tips(["Result: a tested, saved, working model", "Tip: look at the mistakes, not just the score", "Tip: return a probability with each answer"],
 ["The result: a model that is tested, saved, and working.",
  "A tip. Look at the mistakes, not just at the score.",
  "Another tip. Return a probability with each answer, so that unsure cases can be caught."])
mistakes(["Tuning after seeing the test score", "Saving the model but not how to build it", "Forgetting model.eval() when predicting"],
 ["Three mistakes to avoid.", "First, going back to tune the model after you've seen the test score. Then it is no longer a test.",
  "Second, saving the parameters, but not the code that builds the network. A state dict is useless without its architecture.",
  "Third, forgetting model dot eval when you predict."])
practice("After the test, you notice the digit 1 causes\nhalf the mistakes. You change the model\nand test again on the same test set.\nWhat is the problem?",
 "The test set has now guided a decision.\nIts score is no longer an honest estimate.",
 ["Your turn.", "After the test, you notice that the digit one causes half of the mistakes. You change the model, and test again on the same test set. What is the problem?", "Pause and think.",
  "The test set has now guided a decision.", "Its score is no longer an honest estimate. To keep improving, go back to the validation set, and ideally find a fresh test set for the end."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 8 together.", "Here is the whole project as one program, in four parts. Every line of it comes from this course."],
 ch="Putting it all together: the project in one program", tag="Putting it all together", color="#ffd166", title="The Project in One Program", sub="data, model, training, test, save")
add("flow", ["Here is the plan.",
 "The data: grids, three sets, a loader, and the measures.",
 "The model, and the augmentation.",
 "The training function, with its checkpoint.",
 "And the finish: fit, test, and save."],
 ch="The plan", head="The plan", steps=["1. Data and\nmeasures", "2. Model and\naugmentation", "3. The fit\nfunction", "4. Fit, test,\nsave"], note="The whole course, in one program", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: data", ["Part one: the data.",
 "The digits, as grids. That is Unit 1, and Unit 6.",
 "Training, validation, and test sets. Unit 5.",
 "The loss, from Unit 3. And the Data Loader, from Unit 4.",
 "The functions evaluate and shift are the ones from lesson 1."],
 DIG + SPLIT + TOOLS, [],
 [None, {"hl": [0, 1, 2, 3, 4]}, {"hl": [5, 6, 7, 8]}, {"hl": [9, 10, 11, 12]}, {"hl": [9, 10, 11, 12]}], ch="Part 1: data", pre=IMP, maxh=6.2)
code("The complete program, part 2: model and augmentation", ["Part two: the model, and the augmentation.",
 "The network is built from layers, in a Sequential. Unit 2.",
 "Convolution, ReLU, and pooling, twice. Unit 6.",
 "Flatten, and a linear layer for the ten scores.",
 "And augment: a random shift of one pixel, for each training batch."],
 CNN + AUG, [],
 [None, {"hl": [0, 1]}, {"hl": [2, 3, 4, 5]}, {"hl": [6, 7]}, {"hl": [8, 9, 10, 11]}], ch="Part 2: model and augmentation", pre=IMP, maxh=6.2)
code("The complete program, part 3: the fit function", ["Part three: the fit function.",
 "Adam. Unit 4.",
 "The loop over the epochs and the batches, with the augmentation, and the five lines of Unit 3: forward, loss, zero grad, backward, step.",
 "The validation loss, and the best checkpoint. Unit 5.",
 "Load the best state, and return the model."],
 FITAUG_A + FIT_B, [],
 [None, {"hl": [1, 2]}, {"hl": [4, 5, 6, 7, 8, 9, 10, 11, 12]}, {"hl": [13, 14, 15, 16, 17]}, {"hl": [18, 19]}], ch="Part 3: the fit function", pre=DATA + AUG, maxh=6.4, y=-0.7)
code("The complete program, part 4: fit, test, save", ["Part four: run it.",
 "Fix the seed, and fit the network with augmentation.",
 "The validation report: zero point nine seven eight clean, and zero point nine seven two shifted.",
 "The test, once: zero point nine eight three clean.",
 "And zero point nine eight one shifted.",
 "Save the parameters. The project is done."],
 FINAL + ["print(report(model))", "print(evaluate(model, Xte, yte))", "print(evaluate(model, shift(Xte), yte))"] + SAVE,
 ["(0.978, 0.972)", "(0.059, 0.983)", "(0.068, 0.981)"],
 [None, {"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3}, {"hl": [5, 6], "out": 3}], ch="Part 4: fit, test, save", pre=BASE2 + CNN)
add("table", ["Let's look back at the whole journey.",
 "We began with a baseline that read fewer than half of the shifted digits.",
 "A hidden layer, and then a convolutional network, each helped a little.",
 "Augmentation solved it.",
 "And the final model reads ninety-eight percent of the test digits, centered or not. Notice how the work was divided: one goal, one measure, and one change at a time."],
 ch="The journey", head="The journey", cols=["Step", "Clean", "Shifted"], widths=[5.6, 3.2, 3.2],
 rows=[["Linear baseline", "0.967", "0.472"], ["One hidden layer", "0.972", "0.542"], ["CNN", "0.978", "0.681"], ["CNN + augmentation", "0.978", "0.972"], ["Final test", "0.983", "0.981"]])
add("table", ["Before we close, look at where each piece of this project came from.",
 "Tensors, from Unit 1, hold the images. Layers, from Unit 2, make the network.",
 "The training loop is Unit 3. Mini batches and Adam are Unit 4.",
 "The validation set and the checkpoint are Unit 5. The convolutions are Unit 6.",
 "And Unit 7, attention, is the piece we didn't need here, because our data are images, not sequences. It is the starting point of the next course."],
 ch="Where it all came from", head="Where each piece came from", cols=["Unit", "What it gave this project"], widths=[2.4, 9.8],
 rows=[["1 and 2", "Tensors, layers, Sequential"], ["3 and 4", "The loop, mini-batches, Adam"], ["5", "Validation and checkpoints"], ["6", "Convolution and pooling"], ["7", "Attention: for the next course"]])
add("bullets", ["And here is the whole course, in four lines.",
 "A network is layers of simple functions, with parameters, built from tensors.",
 "Training is a loop: forward, loss, backward, step.",
 "Architecture and data do more than size: convolutions for images, attention for sequences, augmentation and regularization for everything.",
 "And a validation set keeps you honest, from the first experiment to the last."],
 ch="The course in four lines", head="The course in four lines",
 items=["Networks: layers, parameters, tensors", "Training: forward, loss, backward, step", "Architecture and data beat size", "Validation keeps you honest"])
practice("You are given 2,000 small photos of leaves,\nfrom 5 kinds of tree.\nName the first three things you would do.",
 "1. Set a goal and a measure.\n2. Split: training, validation, test.\n3. Train a simple baseline.",
 ["One last question, for the whole course.", "You are given two thousand small photos of leaves, from five kinds of tree. Name the first three things you would do.", "Pause and think.",
  "Set a goal and a measure. Split the data into training, validation, and test sets. And train a simple baseline.", "Only then would you reach for a convolutional network, and for augmentation. You know how to do every one of those steps."], a_at=3)
add("outro", ["That's Unit 8, and that's Deep Learning and Neural Networks. You started with a single tensor, and you finished with a tested, saved model that you built, trained and improved yourself.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next comes a new course: Large Language Models, where the attention you met in Unit 7 grows into the systems that write, translate and answer questions."], next="Next course: Large Language Models")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix", "graph"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
