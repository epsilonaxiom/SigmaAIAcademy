from dl_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="dl_u4", course=COURSE, unit_no=4, unit="Batches, Optimizers and Learning Rates", units=UNITS,
 title="Deep Learning and Neural Networks, Unit 4: Mini-Batches, DataLoader, Learning Rate, Adam (PyTorch)",
 summary="Make neural network training fast and reliable. Learn how TensorDataset and DataLoader cut a dataset into shuffled mini-batches, how the training loop changes when every epoch contains many small steps, how to choose a batch size, how to recognize a learning rate that is too small, too large or about right, and how momentum and the Adam optimizer speed training up. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program that trains a digit classifier with mini-batches and Adam in 15 passes over the data instead of 500. Every program shown has been run, and its real output is on screen.",
 prev="Deep Learning and Neural Networks, Unit 3: Training a Network", next="Deep Learning and Neural Networks, Unit 5: Regularizing Deep Networks",
 tags="mini-batch gradient descent, PyTorch DataLoader, TensorDataset, batch size, learning rate, how to choose learning rate, SGD with momentum, Adam optimizer, torch.optim.Adam, stochastic gradient descent, epochs and steps, training loop, deep learning course, PyTorch for beginners, Sigma AI Academy",
 hashtags="#DeepLearning #PyTorch #NeuralNetworks",
 thumb=("DEEP LEARNING  ·  UNIT 4", "BATCHES &", "OPTIMIZERS", "DataLoader, learning rate, Adam"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)
IMP = ["import torch", "from torch import nn"]
DIG = ["from sklearn.datasets import load_digits", "d = load_digits()", "X = torch.from_numpy(d.data).float() / 16", "y = torch.from_numpy(d.target)"]
SPLIT = ["from sklearn.model_selection import (", "    train_test_split)", "Xtr, Xte, ytr, yte = train_test_split(", "    X, y, test_size=0.2, random_state=0)"]
ACC = ["def accuracy(model, X, y):", "    with torch.no_grad():", "        guess = model(X).argmax(dim=1)", "    hits = (guess == y).float()", "    return round(hits.mean().item(), 3)"]
NET = ["class DigitNet(nn.Module):", "    def __init__(self):", "        super().__init__()", "        self.layers = nn.Sequential(", "            nn.Linear(64, 32), nn.ReLU(),", "            nn.Linear(32, 16), nn.ReLU(),", "            nn.Linear(16, 10))", "    def forward(self, x):", "        return self.layers(x)"]
LF = ["loss_fn = nn.CrossEntropyLoss()"]
BASE = IMP + DIG + SPLIT + ACC + NET + LF
IMPL = ["from torch.utils.data import (", "    TensorDataset, DataLoader)"]
TDS = ["train_ds = TensorDataset(Xtr, ytr)"]
LD = ["loader = DataLoader(train_ds, batch_size=32,", "                    shuffle=True)"]
SGD1 = ["torch.manual_seed(0)", "model = DigitNet()", "opt = torch.optim.SGD(model.parameters(),", "                      lr=0.1)"]
TRAIN = ["def train(model, opt, loader, epochs):", "    for epoch in range(epochs):", "        total = 0.0", "        for xb, yb in loader:", "            loss = loss_fn(model(xb), yb)", "            opt.zero_grad()", "            loss.backward()", "            opt.step()", "            total += loss.item() * len(yb)", "    return round(total / len(ytr), 3)"]
MAKE = ["def make(name, p):", "    if name == \"sgd\":", "        return torch.optim.SGD(p, lr=0.01)", "    if name == \"momentum\":", "        return torch.optim.SGD(p, lr=0.01,", "                               momentum=0.9)", "    return torch.optim.Adam(p, lr=0.01)"]
ADAM = ["torch.manual_seed(0)", "model = DigitNet()", "opt = torch.optim.Adam(model.parameters(),", "                       lr=0.01)"]
LOOPC = ["for epoch in range(15):", "    total = 0.0", "    for xb, yb in loader:", "        loss = loss_fn(model(xb), yb)", "        opt.zero_grad()", "        loss.backward()", "        opt.step()", "        total += loss.item() * len(yb)"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Deep Learning and Neural Networks, Unit 4: batches, optimizers, and learning rates.",
 "In Unit 3, you trained a network to ninety-seven percent. But it needed five hundred passes over the data, and every step used all the images at once. That works for a small dataset. It can't work for a million images. In this unit, you'll train the way it is really done.",
 "First, cutting the data into mini batches, with a Data Loader.",
 "Then the training loop with batches.",
 "You'll learn how to choose a batch size,",
 "how to choose a learning rate,",
 "and how better optimizers, momentum and Adam, speed everything up.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 4: Batches, Optimizers and Learning Rates",
 topics=["1  Mini-batches and DataLoader", "2  The loop with batches", "3  Choosing a batch size", "4  The learning rate", "5  Momentum and Adam"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Mini-Batches", "TensorDataset and DataLoader",
 ["Lesson 1. Mini batches.", "So far, one step of training has looked at every image. There is a cheaper way to get a gradient that is almost as good."], "Lesson 1: Mini-batches")
add("bullets", ["Think about what a gradient is for. It tells each parameter which way to move.",
 "Computing it on all the data gives the exact direction. But it costs one full pass over the data, for a single small step.",
 "Computing it on a small random sample, say thirty-two images, gives a slightly noisy direction, at a tiny fraction of the cost.",
 "A noisy direction that points roughly the right way is enough, because you'll take many steps, and the noise averages out.",
 "That small random sample is called a mini batch. And gradient descent with mini batches is what the S in S G D stands for: stochastic, meaning random."],
 ch="Why mini-batches", head="Why mini-batches?",
 items=["All the data: exact gradient, very costly", "A small random sample: noisy, but cheap", "Many cheap steps beat one costly step", "Stochastic = based on a random sample"])
add("flow", ["Pie Torch gives you two objects that do the cutting.",
 "A Tensor Dataset ties the inputs and the labels together, so that example number five always comes with label number five.",
 "A Data Loader takes that dataset, shuffles it, and hands it out in batches of the size you ask for.",
 "You then write a for loop over the loader. Each trip around the loop gives you one batch of inputs, and the matching batch of labels."],
 ch="Two objects", head="From tensors to batches", steps=["Xtr, ytr", "TensorDataset", "DataLoader", "for xb, yb\nin loader"], note="Each trip gives one batch of inputs and labels", at=[1, 1, 2, 3, 3])
add("table", ["The Data Loader has two settings that matter now.",
 "Batch size: how many examples go into each batch.",
 "Shuffle equals true: put the examples in a new random order at the start of every epoch. Use it for training data, so that the network never sees the same batches twice.",
 "For test data, you don't need to shuffle. The order doesn't change an accuracy.",
 "And one detail: if the batch size doesn't divide the number of examples, the last batch is simply smaller."],
 ch="DataLoader settings", head="DataLoader(dataset, batch_size, shuffle)", cols=["Setting", "Meaning"], widths=[4.2, 8.0],
 rows=[["batch_size=32", "32 examples per batch"], ["shuffle=True", "New random order every epoch"], ["len(loader)", "Number of batches per epoch"], ["Last batch", "May be smaller"]])
worked(1, "batches of digits", "Put the 1,437 training digits in a\nTensorDataset and a DataLoader\nwith batches of 32.\nHow many batches?  What is in one?", "TensorDataset, DataLoader",
 ["Let's work through an example. We'll put the one thousand four hundred and thirty-seven training digits from Unit 3 into a Tensor Dataset, and a Data Loader with batches of thirty-two.",
  "How many batches are there? And what is inside one of them?"])
code("The dataset", ["First, the dataset. The digits are loaded and split exactly as in Unit 3.",
 "Import the two classes from torch dot utils dot data.",
 "Build the Tensor Dataset from the training inputs and the training labels.",
 "Its length is one thousand four hundred and thirty-seven.",
 "Indexing it gives one pair: an image and its label.",
 "The image has sixty-four values, and the label is a six."],
 IMPL + TDS + ["print(len(train_ds))", "image, label = train_ds[0]", "print(image.shape, label)"],
 ["1437", "torch.Size([64]) tensor(6)"],
 [None, {"hl": [0, 1]}, {"hl": [2]}, {"hl": [3], "out": 1}, {"hl": [4]}, {"hl": [5], "out": 2}], ch="The dataset", pre=BASE)
code("The loader", ["Now the loader.",
 "Batches of thirty-two, shuffled. The seed makes the shuffle repeatable.",
 "The length of the loader is forty-five. That is the number of batches in one epoch.",
 "Take the first batch. Next of iter is the way to pull a single item out of anything you can loop over.",
 "The inputs have the shape thirty-two, sixty-four, and the labels thirty-two.",
 "The first eight labels are six, eight, zero, seven, three, nine, two, one. A random mixture, thanks to the shuffle.",
 "And here are the batch sizes over a whole epoch: thirty-two, thirty-two, thirty-two, and so on. The last one has twenty-nine. Together: one thousand four hundred and thirty-seven. Every image, exactly once."],
 ["torch.manual_seed(0)"] + LD + ["print(len(loader))", "xb, yb = next(iter(loader))", "print(xb.shape, yb.shape)", "print(yb[:8])", "sizes = [len(yb) for xb, yb in loader]", "print(sizes[:3], sizes[-1], sum(sizes))"],
 ["45", "torch.Size([32, 64]) torch.Size([32])", "tensor([6, 8, 0, 7, 3, 9, 2, 1])", "[32, 32, 32] 29 1437"],
 [None, {"hl": [0, 1, 2]}, {"hl": [3], "out": 1}, {"hl": [4]}, {"hl": [5], "out": 2}, {"hl": [6], "out": 3}, {"hl": [7, 8], "out": 4}], ch="The loader", pre=BASE + IMPL + TDS, maxh=5.6)
add("table", ["Step by step. Where does forty-five come from?",
 "One thousand four hundred and thirty-seven, divided by thirty-two, is forty-four, with a remainder.",
 "Forty-four full batches hold one thousand four hundred and eight images.",
 "Twenty-nine images are left over. They form the last, smaller batch.",
 "So one epoch is forty-five batches. In Unit 3, one epoch was one step. Now, one epoch is forty-five steps."],
 ch="Step by step", head="Step by step: 45 batches", cols=["Quantity", "Working", "Value"], widths=[4.4, 4.6, 3.2],
 rows=[["Full batches", "1,437 // 32", "44"], ["Images in them", "44 x 32", "1,408"], ["Left over", "1,437 - 1,408", "29"], ["Batches per epoch", "44 + 1", "45"]])
tips(["Result: 45 batches; the last one has 29 images", "Tip: shuffle=True for the training loader", "Tip: check one batch's shapes before training"],
 ["The result: forty-five batches, and the last one has twenty-nine images.",
  "A tip. Use shuffle equals true for the training loader.",
  "Another tip. Before you train, pull out one batch, and check its shapes."])
mistakes(["Separate loaders for inputs and labels", "Forgetting shuffle=True for training", "Assuming every batch has the full size"],
 ["Three mistakes to avoid.", "First, making one loader for the inputs and another for the labels. Their shuffles would differ, and every image would get the wrong label. The Tensor Dataset keeps them together.",
  "Second, forgetting to shuffle the training data.",
  "Third, assuming that every batch has the full size. The last one is often smaller, so use the length of the batch, not the number thirty-two."])
practice("1,000 examples,  batch_size = 64.\nHow many batches per epoch?\nHow big is the last one?",
 "15 full batches (960) + 1 batch of 40:\n16 batches.",
 ["Your turn.", "A dataset has one thousand examples, and the batch size is sixty-four. How many batches are there per epoch? And how big is the last one?", "Pause and think.",
  "Sixteen batches, and the last one has forty examples.", "Fifteen full batches hold nine hundred and sixty examples. The forty that are left form batch number sixteen."], a_at=3)

# ---------------- Lesson 2
section(2, "The Loop with Batches", "many small steps per epoch",
 ["Lesson 2. The loop with batches.", "The five lines of the training step stay exactly the same. They simply move one level deeper."], "Lesson 2: The loop with batches")
add("flow", ["The training loop now has two levels.",
 "The outer loop counts epochs: full passes over the training data.",
 "The inner loop walks through the batches of the loader.",
 "And inside it, the five familiar lines: forward, loss, zero grad, backward, step. The only change is that they use the batch, x b and y b, instead of the whole training set.",
 "So the parameters are updated after every batch. With forty-five batches, one epoch now improves the network forty-five times."],
 ch="Two levels", head="A loop inside a loop", steps=["for epoch\nin range(n)", "for xb, yb\nin loader", "the five\nlines"], note="One update per batch: 45 per epoch", at=[1, 2, 3, 3])
add("bullets", ["One thing needs more care than before: reporting the loss.",
 "The loss of a single batch is noisy. One batch happens to be easy, the next one hard, so the number jumps up and down.",
 "What you want to print is the average loss over the whole epoch.",
 "So add up the loss of each batch, multiplied by the number of examples in that batch, and divide by the number of training examples at the end.",
 "Multiplying by the batch length gives the smaller last batch its correct, smaller weight."],
 ch="Reporting the loss", head="Reporting the loss of an epoch",
 items=["One batch's loss is noisy", "Report the average over the epoch", "total += loss.item() * len(yb)", "At the end: total / number of examples"])
worked(2, "mini-batches against full batch", "Train DigitNet for 10 epochs, lr = 0.1:\n(a) with mini-batches of 32\n(b) with all 1,437 images at once\nCompare the loss and the test accuracy.", "same epochs, same learning rate",
 ["Let's work through an example. We'll train Digit Net for ten epochs, with a learning rate of zero point one, in two ways.",
  "First with mini batches of thirty-two. Then with all the images at once, as in Unit 3. Same number of epochs, same learning rate."])
code("Training with mini-batches", ["Here is the mini batch version.",
 "The model and the optimizer, as before.",
 "The outer loop: ten epochs. At the start of each, the total is set to zero.",
 "The inner loop walks through the forty-five batches.",
 "The five lines, on the batch.",
 "Add this batch's loss to the total, weighted by its size.",
 "Every third epoch, print the average. Two point two seven, then one point one eight, zero point four five, and zero point two six.",
 "And the test accuracy after ten epochs: zero point eight eight nine."],
 SGD1 + ["for epoch in range(10):", "    total = 0.0", "    for xb, yb in loader:", "        loss = loss_fn(model(xb), yb)", "        opt.zero_grad()", "        loss.backward()", "        opt.step()", "        total += loss.item() * len(yb)", "    if epoch % 3 == 0:", "        avg = total / len(ytr)", "        print(epoch, round(avg, 3))", "print(accuracy(model, Xte, yte))"],
 ["0 2.275", "3 1.177", "6 0.453", "9 0.264", "0.889"],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4, 5]}, {"hl": [6]}, {"hl": [7, 8, 9, 10]}, {"hl": [11]}, {"hl": [12, 13, 14], "out": 4}, {"hl": [15], "out": 5}], ch="Training with mini-batches", pre=BASE + IMPL + TDS + LD, **SIDE)
code("Training with the full batch", ["Now the full batch version, from Unit 3.",
 "The same model, the same seed, the same optimizer, the same learning rate.",
 "Ten epochs. Each one is a single step on all the training images.",
 "After ten epochs, the loss is two point two nine. It has hardly moved from its starting value.",
 "And the test accuracy is zero point one three six. Still guessing. Same data, same number of passes, and a completely different result."],
 SGD1 + ["for epoch in range(10):", "    loss = loss_fn(model(Xtr), ytr)", "    opt.zero_grad()", "    loss.backward()", "    opt.step()", "print(round(loss.item(), 3))", "print(accuracy(model, Xte, yte))"],
 ["2.294", "0.136"],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6, 7, 8]}, {"hl": [9], "out": 1}, {"hl": [10], "out": 2}], ch="Training with the full batch", pre=BASE, **SIDE)
add("table", ["Step by step. Why is the difference so large?",
 "Both runs made ten passes over the data. They did about the same amount of arithmetic.",
 "But the full batch run updated the parameters ten times.",
 "The mini batch run updated them four hundred and fifty times: forty-five batches, times ten epochs.",
 "Each of those updates was based on a noisier gradient. But four hundred and fifty rough steps take you much further than ten precise ones. That is the whole case for mini batches."],
 ch="Step by step", head="Step by step: counting the updates", cols=["", "Full batch", "Mini-batches"], widths=[4.0, 4.0, 4.2],
 rows=[["Passes over the data", "10", "10"], ["Updates per epoch", "1", "45"], ["Total updates", "10", "450"], ["Test accuracy", "0.136", "0.889"]])
tips(["Result: 0.889 with mini-batches, 0.136 without", "Tip: steps = epochs x batches per epoch", "Tip: print the epoch average, not one batch"],
 ["The result: a test accuracy of zero point eight eight nine with mini batches, against zero point one three six without.",
  "A tip. The number of steps is the number of epochs, times the number of batches per epoch.",
  "Another tip. Print the average loss of the epoch, not the loss of one batch."])
mistakes(["Using Xtr and ytr inside the inner loop", "Resetting total inside the inner loop", "Dividing total by the number of batches"],
 ["Three mistakes to avoid.", "First, using the whole training set inside the inner loop, out of habit, instead of x b and y b. It runs, but every step is a full batch step again.",
  "Second, resetting the total inside the inner loop. It belongs at the start of each epoch.",
  "Third, dividing the total by the number of batches. We weighted by batch size, so divide by the number of examples."])
practice("6,400 training examples,  batch_size = 64,\n5 epochs.\nHow many times are the parameters updated?",
 "100 batches per epoch  x  5 epochs  =  500",
 ["Your turn.", "A training set has six thousand four hundred examples, the batch size is sixty-four, and you train for five epochs. How many times are the parameters updated?", "Pause and think.",
  "Five hundred times.", "Six thousand four hundred, divided by sixty-four, is one hundred batches per epoch. Five epochs make five hundred updates."], a_at=3)

# ---------------- Lesson 3
section(3, "Choosing a Batch Size", "noise against speed",
 ["Lesson 3. Choosing a batch size.", "If thirty-two is better than one thousand four hundred and thirty-seven, is eight better still? Let's find out what the batch size really changes."], "Lesson 3: Choosing a batch size")
add("table", ["The batch size is a trade.",
 "A small batch gives many updates per epoch, and each one is noisy.",
 "A large batch gives few updates per epoch, and each one is precise.",
 "A small batch also means many short trips through Python, so an epoch takes longer on the clock. A large batch lets the hardware do more work in one go.",
 "And memory sets a ceiling. A batch has to fit in memory all at once, which matters a great deal once the inputs are large images instead of sixty-four numbers."],
 ch="The trade", head="What the batch size changes", cols=["", "Small batch", "Large batch"], widths=[4.0, 4.1, 4.1],
 rows=[["Updates per epoch", "Many", "Few"], ["Each gradient", "Noisy", "Precise"], ["Time per epoch", "Longer", "Shorter"], ["Memory needed", "Little", "A lot"]])
add("bullets", ["So what do people actually use?",
 "Powers of two, by tradition: thirty-two, sixty-four, one hundred and twenty-eight, two hundred and fifty-six.",
 "Thirty-two or sixty-four is a safe place to start for a small dataset like ours.",
 "And remember that the batch size and the learning rate are linked. A larger batch gives a more reliable gradient, so it can take a larger step. If you change one, be ready to retune the other.",
 "For the rest of this unit, we keep thirty-two."],
 ch="In practice", head="Batch size in practice",
 items=["Common sizes: 32, 64, 128, 256", "Start with 32 or 64", "Batch size and learning rate are linked", "The batch must fit in memory"])
worked(3, "four batch sizes", "Train DigitNet for 5 epochs, lr = 0.1,\nwith batch sizes  8,  32,  128  and  1,437.\nCompare the batches per epoch, the loss\nand the test accuracy.", "a train() function, one loop",
 ["Let's work through an example. We'll train Digit Net for five epochs, with a learning rate of zero point one, and four batch sizes: eight, thirty-two, one hundred and twenty-eight, and the whole training set.",
  "We'll compare the number of batches per epoch, the loss, and the test accuracy."])
code("A train function", ["We're going to train many times in this unit, so let's put the loop into a function.",
 "It takes a model, an optimizer, a loader, and a number of epochs.",
 "The body is exactly the double loop from lesson 2.",
 "And it returns the average loss of the last epoch. Nothing is printed. This slide only defines the function."],
 TRAIN, [],
 [None, {"hl": [0]}, {"hl": [1, 2, 3, 4, 5, 6, 7, 8]}, {"hl": [9]}], ch="A train function", pre=BASE + IMPL + TDS, maxh=5.6)
code("Four batch sizes", ["Now the experiment.",
 "Loop over the four batch sizes.",
 "For each one: the same seed, a fresh model, and a fresh optimizer.",
 "A loader with that batch size.",
 "Train for five epochs, and print the batch size, the number of batches, the loss, and the test accuracy.",
 "Batches of eight: one hundred and eighty updates per epoch, and an accuracy of zero point eight five.",
 "Batches of thirty-two: forty-five updates, and zero point seven nine.",
 "With one hundred and twenty-eight, only twelve updates per epoch, and zero point two five. And the full batch, one update per epoch, is still at chance."],
 ["for bs in (8, 32, 128, 1437):"] + ["    " + l for l in SGD1[:3]] + ["                          lr=0.1)", "    dl = DataLoader(train_ds, batch_size=bs,", "                    shuffle=True)", "    loss = train(model, opt, dl, 5)", "    print(bs, len(dl), loss,", "          accuracy(model, Xte, yte))"],
 ["8 180 0.203 0.847", "32 45 0.8 0.786", "128 12 2.204 0.253", "1437 1 2.3 0.117"],
 [None, {"hl": [0]}, {"hl": [1, 2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8, 9]}, {"hl": [8, 9], "out": 1}, {"hl": [8, 9], "out": 2}, {"hl": [8, 9], "out": 4}], ch="Four batch sizes", pre=BASE + IMPL + TDS + TRAIN, maxh=5.9)
add("table", ["Step by step. Read the table from top to bottom.",
 "With a fixed number of epochs, and a fixed learning rate, the smaller batch wins, because it gets more updates out of the same data.",
 "Eight made nine hundred updates in five epochs. The full batch made five.",
 "But this isn't the whole story. The run with batches of eight took about three times as long on the clock as the run with thirty-two.",
 "And the larger batches aren't hopeless. They would simply need a higher learning rate, or more epochs. That link between batch size and learning rate is the subject of the next lesson."],
 ch="Step by step", head="Step by step: five epochs each", cols=["Batch size", "Updates", "Loss", "Test acc."], widths=[3.2, 3.0, 3.0, 3.0],
 rows=[["8", "900", "0.203", "0.847"], ["32", "225", "0.800", "0.786"], ["128", "60", "2.204", "0.253"], ["1,437", "5", "2.300", "0.117"]])
tips(["Result: smaller batches learned faster per epoch", "Tip: start with 32 or 64", "Tip: retune the learning rate with the batch size"],
 ["The result: with the same learning rate, the smaller batches learned faster per epoch.",
  "A tip. Start with thirty-two or sixty-four.",
  "Another tip. When you change the batch size, retune the learning rate."])
mistakes(["Judging a batch size after one setting of lr", "A batch too large for memory", "Comparing runs with different seeds"],
 ["Three mistakes to avoid.", "First, judging a batch size after trying only one learning rate.",
  "Second, choosing a batch that is too large for memory. The program stops with an out of memory error.",
  "Third, comparing runs that started from different random weights. Fix the seed, so that only one thing changes at a time."])
practice("Same data, same number of epochs.\nBatch size 16 or batch size 256:\nwhich makes more updates?  How many times more?",
 "Batch size 16:  256 / 16 = 16 times more updates.",
 ["Your turn.", "With the same data and the same number of epochs, which makes more updates: a batch size of sixteen, or of two hundred and fifty-six? And how many times more?", "Pause and think.",
  "Sixteen. It makes sixteen times as many updates.", "Each epoch is cut into sixteen times as many batches, and every batch is one update."], a_at=3)

# ---------------- Lesson 4
section(4, "The Learning Rate", "the most important setting",
 ["Lesson 4. The learning rate.", "If you only have time to tune one setting of a neural network, tune this one."], "Lesson 4: The learning rate")
add("bullets", ["You know what the learning rate does from Unit 1. It scales every step.",
 "Too small, and each update barely changes the parameters. The loss falls so slowly that training looks stuck.",
 "Too large, and each update overshoots. The loss bounces around, or climbs, and the network never settles.",
 "In between, there is a range where the loss falls quickly and steadily.",
 "That range depends on the model, the data, the batch size, and the optimizer. So nobody can tell you the right value in advance. You find it by trying."],
 ch="Three regimes", head="Too small, too large, about right",
 items=["Too small: the loss barely moves", "Too large: the loss bounces or climbs", "About right: a fast, steady fall", "The right value is found by trying"])
plot("Three learning rates", ["Here is what the three cases look like on Digit Net. Each curve is the average training loss over five epochs.",
 "With a learning rate of zero point zero zero one, the curve is flat. The loss stays at two point three.",
 "With three, it is flat as well, but for the opposite reason. The steps are so large that the network is thrown around, and learns nothing.",
 "With zero point one, the loss falls from two point three to zero point eight. Notice that the two bad curves look almost the same. A loss that doesn't move can mean too small, or far too large."],
 xr=[1, 5, 1], yr=[0, 2.5, 0.5], xl=6.6, yl=4.6, xlabel="epoch", ylabel="training loss",
 curves=[dict(f="np.interp(x,[1,2,3,4,5],[2.306,2.305,2.304,2.303,2.303])", col=1, label="lr = 0.001"), dict(f="np.interp(x,[1,2,3,4,5],[2.403,2.334,2.333,2.336,2.333])", col=2, label="lr = 3"), dict(f="np.interp(x,[1,2,3,4,5],[2.275,2.136,1.733,1.177,0.8])", col=0, label="lr = 0.1")],
 steps=[None, {"curves": [0]}, {"curves": [1]}, {"curves": [2]}])
add("table", ["So how do you search?",
 "Try values that differ by a factor of ten: zero point zero zero one, zero point zero one, zero point one, one.",
 "Train each for a few epochs only. You don't need a finished model, just the direction of the loss.",
 "Pick the largest value for which the loss still falls steadily.",
 "Then, if you want, refine around it, with factors of two or three. Tens first, then the fine tuning."],
 ch="How to search", head="How to find a learning rate", cols=["Step", "What to do"], widths=[2.6, 9.6],
 rows=[["1", "Try 0.001, 0.01, 0.1, 1  (factors of ten)"], ["2", "A few epochs each is enough"], ["3", "Keep the largest one with a steady fall"], ["4", "Refine around it, if needed"]])
worked(4, "three learning rates", "Train DigitNet for 5 epochs with SGD,\nbatches of 32, and the learning rates\n0.001,  0.1  and  3.0.\nWhich one learns?", "one loop over lr",
 ["Let's work through an example. We'll train Digit Net for five epochs with S G D, in batches of thirty-two, with three learning rates: zero point zero zero one, zero point one, and three.",
  "Then we'll see which of the three actually learns, and how the other two fail."])
code("Three learning rates", ["Here is the experiment. The loader and the train function come from the earlier lessons.",
 "Loop over the three learning rates.",
 "The same seed and a fresh model each time, so the learning rate is the only thing that changes.",
 "The optimizer gets the learning rate of this round.",
 "Train for five epochs, and print.",
 "Zero point zero zero one: the loss is two point three zero three, and the accuracy zero point one one. Nothing has happened.",
 "Zero point one: the loss is zero point eight, and the accuracy zero point seven nine.",
 "Three: the loss is two point three three, and the accuracy zero point one. Nothing learned here either."],
 ["for lr in (0.001, 0.1, 3.0):"] + ["    " + l for l in SGD1[:3]] + ["                          lr=lr)", "    loss = train(model, opt, loader, 5)", "    print(lr, loss, accuracy(model, Xte, yte))"],
 ["0.001 2.303 0.114", "0.1 0.8 0.786", "3.0 2.333 0.097"],
 [None, {"hl": [0]}, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6]}, {"hl": [6], "out": 1}, {"hl": [6], "out": 2}, {"hl": [6], "out": 3}], ch="Three learning rates", pre=BASE + IMPL + TDS + LD + TRAIN)
add("table", ["Step by step. How would you tell the two failures apart?",
 "Look at the very first epochs. With the tiny learning rate, the loss slides down, but only in the third decimal place: two point three zero six, two point three zero five, two point three zero four.",
 "With the huge one, it starts above its natural starting value, at two point four, and then jitters without any trend.",
 "A loss that falls smoothly but too slowly says: raise the learning rate.",
 "A loss that jumps, or sits above the logarithm of the number of classes, says: lower it."],
 ch="Step by step", head="Step by step: reading the first epochs", cols=["lr", "Loss, epochs 1 to 3", "Diagnosis"], widths=[2.2, 5.4, 4.6],
 rows=[["0.001", "2.306, 2.305, 2.304", "Too small: raise it"], ["0.1", "2.275, 2.136, 1.733", "About right"], ["3.0", "2.403, 2.334, 2.333", "Too large: lower it"]])
tips(["Result: only lr = 0.1 learned (0.786)", "Tip: search in factors of ten first", "Tip: a few epochs per trial is enough"],
 ["The result: only the learning rate of zero point one learned, reaching zero point seven nine.",
  "A tip. Search in factors of ten first.",
  "Another tip. A few epochs per trial is enough to see the trend."])
mistakes(["Trying only one learning rate", "Reading a flat loss as 'needs more epochs'", "Keeping the old lr after changing the optimizer"],
 ["Three mistakes to avoid.", "First, trying only one learning rate, and blaming the model when it fails.",
  "Second, reading a flat loss as a sign that the model needs more epochs. Check the learning rate first.",
  "Third, keeping the old learning rate after you change the optimizer. Each optimizer has its own good range, as you're about to see."])
practice("During training, the loss prints as:\n2.31,  5.87,  2.90,  11.4,  nan\nIs the learning rate too small or too large?",
 "Too large: the loss jumps, grows,\nand finally overflows to nan.",
 ["Your turn.", "During training, the loss prints as two point three one, five point eight seven, two point nine, eleven point four, and then nan. Is the learning rate too small, or too large?", "Pause and think.",
  "Too large.", "The loss jumps, grows, and finally overflows to nan, which stands for not a number. Divide the learning rate by ten, and start again."], a_at=3)

# ---------------- Lesson 5
section(5, "Momentum and Adam", "optimizers that do more with a gradient",
 ["Lesson 5. Momentum and Adam.", "Plain S G D uses each gradient once, and then forgets it. Better optimizers remember."], "Lesson 5: Momentum and Adam")
add("bullets", ["Start with momentum.",
 "Mini batch gradients are noisy. One batch says go left, the next says go slightly right.",
 "Momentum keeps a running average of the recent gradients, and steps along that average instead.",
 "The noise from the single batches cancels out, and the direction that they agree on builds up speed. Think of a heavy ball rolling down a valley: it doesn't turn at every small bump.",
 "In Pie Torch, momentum is one extra argument to S G D. Zero point nine is the standard value."],
 ch="Momentum", head="Momentum: remember the direction",
 items=["Single batch gradients are noisy", "Keep a running average of recent gradients", "Agreeing directions build up speed", "SGD(params, lr, momentum=0.9)"])
add("table", ["Adam goes one step further. Its name comes from adaptive moment estimation.",
 "Like momentum, it keeps a running average of the gradients.",
 "In addition, it keeps track of how large each parameter's gradients usually are, and scales the step for each parameter separately.",
 "A parameter whose gradients are always tiny gets relatively larger steps. One whose gradients are huge gets smaller ones.",
 "The effect is that Adam works well over a wide range of problems, with little tuning. Its usual learning rate is zero point zero zero one, much smaller than for S G D. It is the default choice for most deep learning today."],
 ch="Adam", head="Three optimizers", cols=["Optimizer", "Idea", "Typical lr"], widths=[3.6, 5.8, 2.8],
 rows=[["SGD", "Step against the gradient", "0.01 to 0.1"], ["SGD + momentum", "Average the recent gradients", "0.01 to 0.1"], ["Adam", "Average, and scale each step", "0.001"]])
worked(5, "three optimizers, one race", "Train DigitNet for 5 epochs, batches of 32,\nall with lr = 0.01:\nSGD,  SGD with momentum 0.9,  Adam.\nWhich gets furthest?", "torch.optim.SGD, torch.optim.Adam",
 ["Let's work through an example. We'll train Digit Net for five epochs, in batches of thirty-two, with three optimizers, all with a learning rate of zero point zero one.",
  "Plain S G D, S G D with a momentum of zero point nine, and Adam. Which one gets furthest?"])
code("Three optimizers", ["First, a small function that builds an optimizer from its name.",
 "It takes a name, and the parameters of a model, called p for short.",
 "For s g d: plain S G D.",
 "For momentum: S G D, with momentum equals zero point nine. One extra argument.",
 "Otherwise: torch dot optim dot Adam. It is created exactly like S G D. Nothing else in your training loop has to change."],
 MAKE, [],
 [None, {"hl": [0]}, {"hl": [1, 2]}, {"hl": [3, 4, 5]}, {"hl": [6]}], ch="Three optimizers", pre=BASE)
code("The race", ["Now the race.",
 "Loop over the three names. The same seed and a fresh model each time.",
 "Build the optimizer, and train for five epochs.",
 "Plain S G D: a loss of two point two eight, and an accuracy of zero point one eight. At this learning rate, it has barely started.",
 "With momentum: a loss of one point zero, and an accuracy of zero point seven nine.",
 "Adam: a loss of zero point one five, and an accuracy of zero point nine four. The same model, the same data, the same five epochs."],
 ["for name in (\"sgd\", \"momentum\", \"adam\"):", "    torch.manual_seed(0)", "    model = DigitNet()", "    opt = make(name, model.parameters())", "    loss = train(model, opt, loader, 5)", "    print(name, loss,", "          accuracy(model, Xte, yte))"],
 ["sgd 2.277 0.181", "momentum 1.003 0.789", "adam 0.154 0.936"],
 [None, {"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6], "out": 1}, {"hl": [5, 6], "out": 2}, {"hl": [5, 6], "out": 3}], ch="The race", pre=BASE + IMPL + TDS + LD + TRAIN + MAKE)
add("table", ["Step by step. Let's be fair to plain S G D.",
 "In lesson 4, with a learning rate of zero point one, it reached zero point seven nine in five epochs. Here, at zero point zero one, it reaches zero point one eight. It is very sensitive to that one setting.",
 "Momentum, at the lower learning rate, matches what plain S G D needed a ten times higher rate to do.",
 "Adam is ahead of both.",
 "The lesson isn't that S G D is bad. Well tuned, it trains excellent models. The lesson is that Adam gets you to a good result with far less searching, which is why you start with it."],
 ch="Step by step", head="Step by step: after 5 epochs", cols=["Optimizer", "lr", "Loss", "Test acc."], widths=[4.2, 2.4, 2.8, 2.8],
 rows=[["SGD", "0.01", "2.277", "0.181"], ["SGD (lesson 4)", "0.1", "0.800", "0.786"], ["SGD + momentum", "0.01", "1.003", "0.789"], ["Adam", "0.01", "0.154", "0.936"]])
tips(["Result: Adam 0.936, momentum 0.789, SGD 0.181", "Tip: start with Adam", "Tip: Adam's lr is usually 0.001 to 0.01"],
 ["The result: Adam reached zero point nine four, momentum zero point seven nine, and plain S G D zero point one eight.",
  "A tip. Start with Adam.",
  "Another tip. For Adam, try a learning rate between zero point zero zero one and zero point zero one."])
mistakes(["Using SGD's learning rate for Adam", "Comparing optimizers at one learning rate only", "Creating a new optimizer every epoch"],
 ["Three mistakes to avoid.", "First, using the learning rate of S G D for Adam. Zero point one is fine for S G D, and usually far too large for Adam.",
  "Second, comparing optimizers at a single learning rate, and calling one of them better. A fair comparison tunes each one.",
  "Third, creating a new optimizer in every epoch. Momentum and Adam keep their running averages inside the optimizer object, and you would throw them away."])
practice("You switch from  SGD(lr=0.1)  to Adam.\nWhich learning rate would you try first:\n0.1  or  0.001 ?",
 "0.001: Adam's usual starting value.",
 ["Your turn.", "You switch from S G D with a learning rate of zero point one, to Adam. Which learning rate would you try first: zero point one, or zero point zero zero one?", "Pause and think.",
  "Zero point zero zero one.", "It is Adam's usual starting value. Adam scales its own steps, so it needs a much smaller learning rate than S G D."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 4 together.", "We'll train Digit Net once more, this time the way a deep learning engineer would: with mini batches, and with Adam."],
 ch="Putting it all together: DigitNet, trained properly", tag="Putting it all together", color="#ffd166", title="DigitNet, Trained Properly", sub="mini-batches and Adam: 15 epochs instead of 500")
add("flow", ["Here is the plan.",
 "Load and split the digits, and wrap the training part in a Data Loader.",
 "Build Digit Net, with the cross entropy loss, and an Adam optimizer.",
 "Train for fifteen epochs, printing the average loss and the test accuracy.",
 "Then compare the result with Unit 3."],
 ch="The plan", head="The plan", steps=["1. Data and\nDataLoader", "2. Model,\nloss, Adam", "3. Train\n15 epochs", "4. Compare\nwith Unit 3"], note="Every lesson of this unit, in one program", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: data and loader", ["Part one: the data, and the loader.",
 "The digits, as scaled tensors.",
 "The split from Unit 3.",
 "The two classes from torch dot utils dot data.",
 "And the training set, wrapped in a Tensor Dataset, and a shuffled loader with batches of thirty-two. The accuracy function from Unit 3 is loaded as well."],
 DIG + SPLIT + IMPL + TDS + LD, [],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6, 7]}, {"hl": [8, 9]}, {"hl": [10, 11, 12]}], ch="Part 1: data and loader", pre=IMP, maxh=5.9)
code("The complete program, part 2: model, loss, Adam", ["Part two: the model, the loss, and the optimizer.",
 "Digit Net, unchanged since Unit 2.",
 "The cross entropy loss.",
 "Fix the seed, and build the model.",
 "And Adam, with a learning rate of zero point zero one. Compared with Unit 3, this is the only line of the setup that is different."],
 NET + LF + ADAM, [],
 [None, {"hl": [0, 1, 2, 3, 4, 5, 6, 7, 8]}, {"hl": [9]}, {"hl": [10, 11]}, {"hl": [12, 13]}], ch="Part 2: model, loss, Adam", pre=IMP, maxh=5.9)
code("The complete program, part 3: training", ["Part three: the training loop, with its two levels.",
 "Fifteen epochs. In each one, the inner loop walks through the forty-five batches, and runs the five lines on each.",
 "Every second epoch, print the epoch, the average training loss, and the test accuracy.",
 "After the very first epoch, the test accuracy is already zero point seven five. In Unit 3, the first epoch left it at chance.",
 "By epoch four, it is at zero point nine four. By epoch eight, zero point nine six.",
 "Look at epoch ten. The loss went up a little, and the accuracy dipped. That is the noise of mini batches, and it is normal. Judge the trend, not one line.",
 "At the end: a loss of zero point zero one eight, and a test accuracy of zero point nine six nine."],
 LOOPC + ["    if epoch % 2 == 0:", "        avg = round(total / len(ytr), 3)", "        print(epoch, avg,", "              accuracy(model, Xte, yte))"],
 ["0 1.501 0.753", "2 0.256 0.925", "4 0.154 0.936", "6 0.088 0.953", "8 0.062 0.958", "10 0.072 0.947", "12 0.034 0.969", "14 0.018 0.969"],
 [None, {"hl": [0, 1, 2, 3, 4, 5, 6, 7]}, {"hl": [8, 9, 10, 11]}, {"hl": [10, 11], "out": 1}, {"hl": [10, 11], "out": 5}, {"hl": [10, 11], "out": 6}, {"hl": [10, 11], "out": 8}], ch="Part 3: training", pre=BASE + IMPL + TDS + LD + ADAM, **SIDE)
code("The complete program, part 4: the result", ["Part four: the result.",
 "The training accuracy: zero point nine nine seven.",
 "The test accuracy: zero point nine six nine, on images that the network never trained on.",
 "And the number of updates: forty-five batches, times fifteen epochs, is six hundred and seventy-five."],
 ["print(accuracy(model, Xtr, ytr))", "print(accuracy(model, Xte, yte))", "print(len(loader) * 15)"],
 ["0.997", "0.969", "675"],
 [None, {"hl": [0], "out": 1}, {"hl": [1], "out": 2}, {"hl": [2], "out": 3}], ch="Part 4: the result", pre=BASE + IMPL + TDS + LD + ADAM + LOOPC)
add("table", ["Let's put Unit 3 and Unit 4 side by side.",
 "The test accuracy is the same: ninety-six point nine percent.",
 "But Unit 3 needed five hundred passes over the training data to get there. This run needed fifteen. That is more than thirty times less computation.",
 "On a dataset of a million images, that is the difference between a day, and a month.",
 "What hasn't changed is the gap. The training accuracy is higher than the test accuracy again. Training faster doesn't cure overfitting. Unit 5 does."],
 ch="Reading the result", head="Unit 3 against Unit 4", cols=["", "Unit 3", "Unit 4"], widths=[4.6, 3.8, 3.8],
 rows=[["Batches", "All images at once", "32 at a time"], ["Optimizer", "SGD, lr 0.5", "Adam, lr 0.01"], ["Passes over the data", "500", "15"], ["Test accuracy", "0.969", "0.969"]])
add("bullets", ["Here is Unit 4 in four lines.",
 "A Data Loader cuts the data into shuffled mini batches.",
 "The loop has two levels, and updates the parameters after every batch.",
 "Find the learning rate by trying factors of ten.",
 "And start with Adam."],
 ch="Unit 4 in four lines", head="Unit 4 in four lines",
 items=["DataLoader: shuffled mini-batches", "Two loops; one update per batch", "Learning rate: search in factors of ten", "Start with Adam"])
practice("With Adam, lr = 0.01, the loss falls fast\nbut then jitters:  0.06,  0.09,  0.05,  0.08\nName one thing you could try.",
 "A smaller learning rate (0.001),\nor a larger batch size.",
 ["One last question.", "With Adam and a learning rate of zero point zero one, the loss falls fast, but then jitters: zero point zero six, zero point zero nine, zero point zero five, zero point zero eight. Name one thing you could try.", "Pause and think.",
  "A smaller learning rate, or a larger batch.", "Smaller steps settle more gently. And a larger batch gives each step a less noisy gradient. Both calm the jitter."], a_at=3)
add("outro", ["That's Unit 4. You can cut data into mini batches, write the loop with two levels, choose a batch size and a learning rate, and pick an optimizer.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, Unit 5: regularizing deep networks. You'll watch a network overfit, and stop it with a validation set, early stopping, dropout, and weight decay."], next="Next: Unit 5, Regularizing Deep Networks")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix", "graph"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
