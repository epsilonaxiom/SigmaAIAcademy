from dl_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="dl_u5", course=COURSE, unit_no=5, unit="Regularizing Deep Networks", units=UNITS,
 title="Deep Learning and Neural Networks, Unit 5: Overfitting, Early Stopping, Dropout, Weight Decay",
 summary="Stop a neural network from memorizing its training data. Watch a network overfit by tracking its training loss and its validation loss, then fix it three ways: early stopping that keeps the best checkpoint, dropout with nn.Dropout and the difference between model.train() and model.eval(), and weight decay through the optimizer. Finally, learn to choose between settings with a validation set and to touch the test set only once. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program that combines dropout, weight decay and checkpointing on handwritten digits. Every program shown has been run, and its real output is on screen.",
 prev="Deep Learning and Neural Networks, Unit 4: Batches, Optimizers and Learning Rates", next="Deep Learning and Neural Networks, Unit 6: Convolutional Neural Networks",
 tags="overfitting neural network, regularization deep learning, early stopping PyTorch, dropout, nn.Dropout, model.train model.eval, weight decay, L2 regularization, validation set, validation loss, checkpoint best model, train validation test split, deep learning course, PyTorch for beginners, Sigma AI Academy",
 hashtags="#DeepLearning #PyTorch #NeuralNetworks",
 thumb=("DEEP LEARNING  ·  UNIT 5", "STOP", "OVERFITTING", "early stopping, dropout, weight decay"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)
IMP = ["import torch", "from torch import nn", "import copy", "from torch.utils.data import (", "    TensorDataset, DataLoader)", "from sklearn.model_selection import (", "    train_test_split)"]
DIG = ["from sklearn.datasets import load_digits", "d = load_digits()", "X = torch.from_numpy(d.data).float() / 16", "y = torch.from_numpy(d.target)"]
SPLIT = ["Xtr, Xte, ytr, yte = train_test_split(", "    X, y, test_size=0.2, random_state=0)", "Xtr, Xva, ytr, yva = train_test_split(", "    Xtr, ytr, test_size=0.25, random_state=0)"]
SMALL = ["Xtr, ytr = Xtr[:300], ytr[:300]"]
TOOLS = ["loss_fn = nn.CrossEntropyLoss()", "train_ds = TensorDataset(Xtr, ytr)", "loader = DataLoader(train_ds, batch_size=32,", "                    shuffle=True)"]
EVAL = ["def evaluate(model, X, y):", "    model.eval()", "    with torch.no_grad():", "        out = model(X)", "    loss = round(loss_fn(out, y).item(), 3)", "    hits = (out.argmax(dim=1) == y).float()", "    return loss, round(hits.mean().item(), 3)"]
NET = ["def make_net():", "    return nn.Sequential(", "        nn.Linear(64, 128), nn.ReLU(),", "        nn.Linear(128, 64), nn.ReLU(),", "        nn.Linear(64, 10))"]
EPOCH = ["def train_epoch(model, opt):", "    model.train()", "    total = 0.0", "    for xb, yb in loader:", "        loss = loss_fn(model(xb), yb)", "        opt.zero_grad()", "        loss.backward()", "        opt.step()", "        total += loss.item() * len(yb)", "    return round(total / len(ytr), 3)"]
BASE = IMP + DIG + SPLIT + SMALL + TOOLS + EVAL + NET + EPOCH
START = ["torch.manual_seed(0)", "model = make_net()", "opt = torch.optim.Adam(model.parameters(),", "                       lr=0.003)"]
ES = START + ["best, best_state, wait = 9.0, None, 0", "for epoch in range(60):", "    train_epoch(model, opt)", "    va, acc = evaluate(model, Xva, yva)", "    if va < best:", "        best, wait = va, 0", "        best_state = copy.deepcopy(", "            model.state_dict())", "    else:", "        wait += 1", "    if wait == 10:", "        break"]
DROP = ["def make_drop(p):", "    return nn.Sequential(", "        nn.Linear(64, 128), nn.ReLU(),", "        nn.Dropout(p),", "        nn.Linear(128, 64), nn.ReLU(),", "        nn.Dropout(p),", "        nn.Linear(64, 10))"]
FIT = ["def fit(p, wd):", "    torch.manual_seed(0)", "    model = make_drop(p)", "    opt = torch.optim.Adam(", "        model.parameters(), lr=0.003,", "        weight_decay=wd)", "    for epoch in range(60):", "        train_epoch(model, opt)", "    return model"]
SIZE = ["def size(model):", "    total = sum((q ** 2).sum()", "                for q in model.parameters())", "    return round(total.item(), 1)"]
CAP = ["torch.manual_seed(0)", "model = make_drop(0.5)", "opt = torch.optim.Adam(", "    model.parameters(), lr=0.003,", "    weight_decay=0.001)"]
CAPLOOP = ["best, best_state = 9.0, None", "for epoch in range(60):", "    tr = train_epoch(model, opt)", "    va, acc = evaluate(model, Xva, yva)", "    if va < best:", "        best, best_epoch = va, epoch", "        best_state = copy.deepcopy(", "            model.state_dict())"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Deep Learning and Neural Networks, Unit 5: regularizing deep networks.",
 "At the end of Unit 4, our network scored ninety-nine point seven percent on its training images, and ninety-six point nine on the test images. That gap is overfitting: the network has learned some things that are only true of its training set. In this unit, you'll learn to see overfitting as it happens, and to fight it.",
 "First, you'll watch a network overfit, with a validation set.",
 "Then three remedies. Early stopping.",
 "Dropout.",
 "And weight decay.",
 "Finally, how to choose between them honestly.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 5: Regularizing Deep Networks",
 topics=["1  Watching a network overfit", "2  Early stopping", "3  Dropout", "4  Weight decay", "5  Choosing with validation"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Watching a Network Overfit", "training loss against validation loss",
 ["Lesson 1. Watching a network overfit.", "You met overfitting in Machine Learning Foundations. Neural networks are especially prone to it, and they show it in a very particular way."], "Lesson 1: Watching a network overfit")
add("table", ["To see overfitting, we need three sets of data, not two. You know the idea from Machine Learning Foundations, Unit 7.",
 "The training set is what the network learns from.",
 "The validation set is never trained on. We look at it after every epoch, to watch how the network is doing on unseen data, and to make our decisions.",
 "The test set is locked away until the very end, and used once, for the final honest score.",
 "Why not simply watch the test set? Because every decision that you base on a set of data leaks a little of it into your model. The validation set is there to absorb that."],
 ch="Three sets", head="Three sets of data", cols=["Set", "Used for", "How often"], widths=[3.0, 6.0, 3.2],
 rows=[["Training", "Learning the parameters", "Every step"], ["Validation", "Watching, and deciding", "Every epoch"], ["Test", "The final score", "Once"]])
add("bullets", ["Overfitting needs two ingredients, and to see it clearly, we'll supply both.",
 "A network with plenty of capacity. Ours will have two hidden layers, of one hundred and twenty-eight and sixty-four neurons: more than seventeen thousand parameters.",
 "And only a little data. We'll keep just three hundred training images.",
 "Seventeen thousand adjustable numbers, and three hundred examples. The network can easily memorize every one of them.",
 "This is the usual situation in deep learning, by the way. Real networks almost always have far more parameters than training examples."],
 ch="The setup", head="A recipe for overfitting",
 items=["A large network: 64 - 128 - 64 - 10", "17,226 parameters", "Only 300 training images", "Enough capacity to memorize them all"])
add("bullets", ["One more thing before the code. From this unit on, every model has two modes.",
 "Model dot train puts it in training mode.",
 "Model dot eval puts it in evaluation mode.",
 "For the networks you've built so far, the two modes behave the same. But dropout, which comes in lesson 3, does different things in each.",
 "So we build the habit now: call train before the training steps, and eval before you measure anything."],
 ch="Two modes", head="Two modes: train and eval",
 items=["model.train(): before the training steps", "model.eval(): before measuring", "The same so far; different with dropout", "Make it a habit now"])
worked(1, "seeing the gap open", "Train  64 - 128 - 64 - 10  on 300 digits\nfor 60 epochs.\nAfter every epoch, measure the loss on\n360 validation digits.", "training loss, validation loss",
 ["Let's work through an example. We'll train the large network on three hundred digits, for sixty epochs.",
  "After every epoch, we'll measure the loss on three hundred and sixty validation digits, and compare it with the training loss."])
code("Three sets, and an evaluate function", ["First, the data. The digits are loaded as before.",
 "The first split sets aside twenty percent as the test set.",
 "The second split takes a quarter of what is left as the validation set.",
 "And we keep only the first three hundred training images, to make memorizing easy.",
 "The function evaluate measures a model on any set. It starts with model dot eval.",
 "It returns two numbers: the loss, and the accuracy."],
 SPLIT + SMALL + EVAL, [],
 [None, {"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [5, 6, 7, 8]}, {"hl": [9, 10, 11]}], ch="Three sets, and an evaluate function", pre=IMP + DIG + ["loss_fn = nn.CrossEntropyLoss()"], maxh=5.9)
code("One epoch of training", ["Next, two small functions.",
 "Make net builds the large network.",
 "Train epoch runs one epoch of the mini batch loop from Unit 4. It starts with model dot train.",
 "The five lines, on each batch.",
 "And it returns the average training loss of the epoch."],
 NET + EPOCH, [],
 [None, {"hl": [0, 1, 2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8, 9, 10, 11, 12, 13]}, {"hl": [14]}], ch="One epoch of training", pre=IMP + DIG + SPLIT + SMALL + TOOLS + EVAL, maxh=5.9)
code("Sixty epochs", ["Now the experiment.",
 "The model, and Adam, with a learning rate of zero point zero zero three.",
 "Sixty epochs. In each one: train, then evaluate on the validation set.",
 "Every tenth epoch, print the epoch, the training loss, the validation loss, and the validation accuracy.",
 "After ten epochs, the training loss is zero point one five five, and the validation loss is zero point three four.",
 "After twenty, the training loss has dropped to zero point zero four. The validation loss hasn't moved.",
 "From there on, the training loss keeps falling, all the way to zero point zero zero two. And the validation loss goes up: zero point three six, zero point four, zero point four four."],
 START + ["for epoch in range(60):", "    tr = train_epoch(model, opt)", "    va, acc = evaluate(model, Xva, yva)", "    if epoch % 10 == 0 or epoch == 59:", "        print(epoch, tr, va, acc)"],
 ["0 2.245 2.13 0.389", "10 0.155 0.342 0.906", "20 0.038 0.337 0.928", "30 0.014 0.363 0.928", "40 0.006 0.403 0.925", "50 0.004 0.433 0.933", "59 0.002 0.44 0.931"],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6]}, {"hl": [7, 8]}, {"hl": [8], "out": 2}, {"hl": [8], "out": 3}, {"hl": [8], "out": 7}], ch="Sixty epochs", pre=BASE, **SIDE)
plot("The two curves", ["Here are the two losses as curves, from epoch five onwards.",
 "The training loss falls smoothly towards zero. On its own, it says that everything is going well.",
 "The validation loss falls with it at first. Then it turns, and climbs.",
 "Its lowest point is at epoch sixteen, at zero point three. Everything the network learned after that point made it better on the training images, and worse on new ones. That turning point is the signature of overfitting."],
 xr=[0, 60, 10], yr=[0, 0.6, 0.1], xl=6.6, yl=4.6, xlabel="epoch", ylabel="loss",
 curves=[dict(f="np.interp(x,[5,10,15,20,25,30,35,40,45,50,55],[0.421,0.155,0.07,0.038,0.023,0.014,0.008,0.006,0.005,0.004,0.003])", col=0, dom=[5, 55], label="training"), dict(f="np.interp(x,[5,10,12,16,20,25,30,35,40,45,50,55],[0.503,0.342,0.304,0.297,0.337,0.339,0.363,0.386,0.403,0.407,0.433,0.43])", col=1, dom=[5, 55], label="validation")],
 points=[dict(p=[16, 0.297], label="lowest: epoch 16", dir="DR", col=2)],
 steps=[None, {"curves": [0]}, {"curves": [1]}, {"points": [0]}])
add("table", ["Step by step. Compare three moments.",
 "At epoch ten, the two losses are close. The network is still learning things that are true in general.",
 "At epoch twenty, the training loss is nine times smaller than the validation loss. The gap has opened.",
 "At epoch fifty-nine, the training loss is practically zero. The network is certain about every training image. On the validation images, its loss is almost fifty percent higher than at its best.",
 "Notice that the validation accuracy stayed near ninety-three percent. The loss reacts first, because it also measures confidence. An overfitted network is not only wrong more often. It is wrong with great confidence."],
 ch="Step by step", head="Step by step: the gap opens", cols=["Epoch", "Training loss", "Validation loss"], widths=[3.0, 4.6, 4.6],
 rows=[["10", "0.155", "0.342"], ["20", "0.038", "0.337"], ["59", "0.002", "0.440"]])
tips(["Result: training 0.002, validation 0.440", "Tip: always print both losses", "Tip: a rising validation loss means overfitting"],
 ["The result: a training loss of zero point zero zero two, against a validation loss of zero point four four.",
  "A tip. Always print both losses, side by side.",
  "Another tip. A validation loss that rises while the training loss falls means overfitting."])
mistakes(["Watching only the training loss", "Using the test set as the validation set", "Forgetting model.eval() before measuring"],
 ["Three mistakes to avoid.", "First, watching only the training loss. It always looks good.",
  "Second, using the test set as the validation set. Then you have no honest number left at the end.",
  "Third, forgetting model dot eval before you measure."])
practice("Epoch 30:  training loss 0.05,  validation 0.30\nEpoch 60:  training loss 0.01,  validation 0.45\nIs the network improving?",
 "Only on the training set.\nOn new data it is getting worse: overfitting.",
 ["Your turn.", "At epoch thirty, the training loss is zero point zero five, and the validation loss zero point three. At epoch sixty, they are zero point zero one, and zero point four five. Is the network improving?", "Pause and think.",
  "Only on the training set.", "On new data, it is getting worse. The validation loss went up by half. That is overfitting."], a_at=3)

# ---------------- Lesson 2
section(2, "Early Stopping", "keep the best epoch, not the last",
 ["Lesson 2. Early stopping.", "If the network was at its best at epoch sixteen, the simplest cure is obvious: use the network from epoch sixteen."], "Lesson 2: Early stopping")
add("flow", ["That is early stopping, and it has two parts.",
 "After every epoch, measure the validation loss.",
 "If it is the lowest so far, save a copy of the model's parameters. That copy is called a checkpoint.",
 "If it hasn't improved for a number of epochs in a row, stop training. That number is called the patience.",
 "At the end, load the checkpoint back. You get the network from its best epoch, however long you trained."],
 ch="Two parts", head="Early stopping", steps=["Validation\nloss", "Best so far?\nSave a copy", "No gain for\n10 epochs?", "Stop; load\nthe copy"], note="The patience: how long to wait", at=[1, 2, 3, 4, 4])
add("bullets", ["Two details make this work in practice.",
 "First, the copy must be a real copy. A state dict holds references to the live tensors, which keep changing as training goes on. Copy dot deep copy takes a snapshot that stays fixed.",
 "Second, why wait at all? Why not stop at the first epoch that is worse?",
 "Because the validation loss is noisy. You saw it wobble in Unit 4. One bad epoch means nothing.",
 "A patience of five to twenty epochs is typical. We'll use ten."],
 ch="Two details", head="Two details",
 items=["Save with copy.deepcopy(model.state_dict())", "A plain state_dict keeps changing", "One worse epoch is only noise", "Patience: typically 5 to 20 epochs"])
worked(2, "stopping at the right time", "Train the same network again.\nKeep the best checkpoint.\nStop after 10 epochs without improvement.\nWhen does it stop?  What do we keep?", "copy.deepcopy, patience",
 ["Let's work through an example. We'll train the same network again, keeping the best checkpoint, and stopping after ten epochs without improvement.",
  "When does it stop? And what do we keep?"])
code("The loop with early stopping", ["Here is the loop.",
 "The model and the optimizer, exactly as in lesson 1.",
 "Three variables: the best validation loss so far, starting high. The best state. And a counter for the waiting.",
 "Train one epoch, and evaluate.",
 "If the validation loss beats the best, record it, reset the counter,",
 "and take a deep copy of the state dict.",
 "Otherwise, count one more epoch of waiting.",
 "And when the counter reaches ten, break out of the loop."],
 ES, [],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4]}, {"hl": [5, 6, 7]}, {"hl": [8, 9]}, {"hl": [10, 11]}, {"hl": [12, 13]}, {"hl": [14, 15]}], ch="The loop with early stopping", pre=BASE, maxh=5.9)
code("What we kept", ["Let's see what happened.",
 "The loop stopped at epoch twenty-six, and the best validation loss was zero point two nine seven.",
 "Right now, the model holds the parameters of epoch twenty-six. Its validation loss is zero point three five seven.",
 "Load the checkpoint back.",
 "And the validation loss is zero point two nine seven again. We have the network from epoch sixteen. Compare that with zero point four four, after sixty epochs, in lesson 1."],
 ["print(epoch, best)", "print(evaluate(model, Xva, yva))", "model.load_state_dict(best_state)", "print(evaluate(model, Xva, yva))"],
 ["26 0.297", "(0.357, 0.931)", "(0.297, 0.931)"],
 [None, {"hl": [0], "out": 1}, {"hl": [1], "out": 2}, {"hl": [2], "out": 2}, {"hl": [3], "out": 3}], ch="What we kept", pre=BASE + ES)
add("table", ["Step by step. Here is the timeline.",
 "Until epoch sixteen, the validation loss kept reaching new lows, and each time, a checkpoint was saved.",
 "Epoch sixteen set the record: zero point two nine seven.",
 "For the next ten epochs, nothing beat it, so the counter climbed from one to ten.",
 "At epoch twenty-six, the loop stopped. We trained twenty-seven epochs instead of sixty, and kept a better network. Early stopping saves time, and improves the result."],
 ch="Step by step", head="Step by step: the timeline", cols=["Epochs", "What happened", "wait"], widths=[2.8, 7.0, 2.4],
 rows=[["0 to 16", "New records; checkpoints saved", "0"], ["16", "Best: 0.297", "0"], ["17 to 26", "No improvement", "1 to 10"], ["26", "Stop; load epoch 16", "10"]])
tips(["Result: stopped at epoch 26, kept epoch 16", "Tip: always keep the best checkpoint", "Tip: monitor the validation loss, not accuracy"],
 ["The result: training stopped at epoch twenty-six, and we kept the network from epoch sixteen.",
  "A tip. Always keep the best checkpoint, even if you don't stop early.",
  "Another tip. Monitor the validation loss, not the accuracy. The loss reacts earlier, and more smoothly."])
mistakes(["Saving model.state_dict() without a copy", "A patience of 1", "Stopping on the test loss"],
 ["Three mistakes to avoid.", "First, saving the state dict without a deep copy. Your checkpoint would silently follow the model, and end up equal to the last epoch.",
  "Second, a patience of one. Noise would stop the training far too soon.",
  "Third, stopping on the test loss. The test set must play no part in training."])
practice("Validation loss per epoch:\n0.50,  0.40,  0.42,  0.38,  0.41,  0.43,  0.44\nPatience = 3.  When does training stop?\nWhich epoch is kept?",
 "Best: epoch 3 (0.38).  Three worse epochs\nfollow, so it stops at epoch 6.",
 ["Your turn.", "The validation loss, epoch by epoch, from epoch zero, is zero point five, zero point four, zero point four two, zero point three eight, zero point four one, zero point four three, zero point four four. The patience is three. When does training stop, and which epoch is kept?", "Pause and think.",
  "It stops at epoch six, and keeps epoch three.", "Epoch three sets the record, at zero point three eight. Epochs four, five, and six are all worse. That is three in a row."], a_at=3)

# ---------------- Lesson 3
section(3, "Dropout", "switching neurons off at random",
 ["Lesson 3. Dropout.", "Early stopping limits how long a network can memorize. Dropout makes memorizing harder in the first place."], "Lesson 3: Dropout")
add("bullets", ["The idea sounds strange at first.",
 "During training, at every step, switch off a random selection of the neurons in a layer. Set their outputs to zero.",
 "A different random selection at every step.",
 "Now, no neuron can rely on any particular other neuron being there. A fragile chain of neurons that has memorized one training image stops working as soon as one link is dropped.",
 "What survives is knowledge that is spread out, and stored in more than one place. And that kind of knowledge carries over to new data much better."],
 ch="The idea", head="Dropout: the idea",
 items=["Each step: switch off random neurons", "A different selection every time", "No neuron can rely on another", "Knowledge must be spread out"])
add("table", ["In Pie Torch, dropout is a layer: n n dot Dropout, with one number, p.",
 "P is the probability that each value is set to zero. Zero point five means that about half of them are dropped.",
 "You place it after the activation of a hidden layer.",
 "In training mode, it drops values, and multiplies the survivors by one over one minus p, to keep the average size of the signal the same.",
 "In evaluation mode, it does nothing at all. Every neuron is used. That is why model dot train and model dot eval matter: they switch dropout on and off."],
 ch="nn.Dropout", head="nn.Dropout(p)", cols=["Mode", "What the layer does"], widths=[4.0, 8.2],
 rows=[["model.train()", "Zeros each value with probability p"], ["", "Scales the rest by 1 / (1 - p)"], ["model.eval()", "Nothing: passes every value through"], ["Typical p", "0.2 to 0.5"]])
worked(3, "dropout against the gap", "Apply nn.Dropout(0.5) to eight ones.\nThen add dropout to the network,\ntrain 60 epochs, and compare the\nvalidation loss with lesson 1.", "nn.Dropout, train() and eval()",
 ["Let's work through an example. First, we'll apply a dropout of zero point five to a tensor of eight ones, in both modes.",
  "Then we'll add dropout to the network, train for sixty epochs, and compare the validation loss with lesson 1."])
code("Dropout on eight ones", ["Here is the layer on its own.",
 "A dropout layer with p equal to zero point five, and a tensor of eight ones.",
 "Switch to training mode, and apply it.",
 "Five of the eight values are zero. The three survivors are two, not one: one divided by one minus a half. The sum is six, close to the original eight.",
 "Switch to evaluation mode, and apply it again.",
 "Eight ones. Nothing was changed."],
 ["torch.manual_seed(0)", "drop = nn.Dropout(0.5)", "x = torch.ones(8)", "drop.train()", "print(drop(x))", "drop.eval()", "print(drop(x))"],
 ["tensor([0., 0., 2., 0., 0., 0., 2., 2.])", "tensor([1., 1., 1., 1., 1., 1., 1., 1.])"],
 [None, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [4], "out": 1}, {"hl": [5, 6]}, {"hl": [6], "out": 2}], ch="Dropout on eight ones", pre=IMP)
code("A network with dropout", ["Now the network.",
 "Make drop builds the same network as before, with one addition.",
 "A dropout layer after each of the two ray loos.",
 "The function fit wraps up a whole training run. It takes the dropout probability, and a second setting, w d, that we'll need in lesson 4.",
 "It builds the model and the optimizer,",
 "trains for sixty epochs, and returns the model."],
 DROP + FIT, [],
 [None, {"hl": [0, 1, 2, 4, 6]}, {"hl": [3, 5]}, {"hl": [7]}, {"hl": [8, 9, 10, 11, 12]}, {"hl": [13, 14, 15]}], ch="A network with dropout", pre=BASE, maxh=5.9)
code("With and without dropout", ["And the comparison.",
 "Two runs: p equal to zero, which is no dropout at all, and p equal to zero point five.",
 "For each, print the result on the training set, and on the validation set.",
 "Without dropout: a training loss of zero point zero zero two, and a validation loss of zero point four four. The numbers from lesson 1.",
 "With dropout: a training loss of zero point zero one two, and a validation loss of zero point two eight five. The gap has shrunk, and the validation accuracy has risen to zero point nine three nine."],
 ["for p in (0, 0.5):", "    model = fit(p, 0)", "    print(p, evaluate(model, Xtr, ytr),", "          evaluate(model, Xva, yva))"],
 ["0 (0.002, 1.0) (0.44, 0.931)", "0.5 (0.012, 1.0) (0.285, 0.939)"],
 [None, {"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [2, 3], "out": 1}, {"hl": [2, 3], "out": 2}], ch="With and without dropout", pre=BASE + DROP + FIT)
add("table", ["Step by step. What changed?",
 "The training loss is six times higher with dropout. Training has become harder, on purpose.",
 "The validation loss is a third lower. The network is better on new data.",
 "And after sixty epochs, the network with dropout is better than the one without was at its very best moment, zero point two nine seven.",
 "One warning. During training, the loss printed for the training batches is measured with dropout switched on, so it looks worse than it is. To compare fairly, evaluate the training set in eval mode, as we did here."],
 ch="Step by step", head="Step by step: 60 epochs each", cols=["", "No dropout", "Dropout 0.5"], widths=[4.6, 3.8, 3.8],
 rows=[["Training loss", "0.002", "0.012"], ["Validation loss", "0.440", "0.285"], ["Validation accuracy", "0.931", "0.939"]])
tips(["Result: validation loss 0.440 down to 0.285", "Tip: put dropout after the activation", "Tip: model.eval() before every measurement"],
 ["The result: dropout took the validation loss from zero point four four, down to zero point two eight five.",
  "A tip. Put dropout after the activation of a hidden layer.",
  "Another tip. Call model dot eval before every measurement, and model dot train before you train again."])
mistakes(["Leaving the model in train mode when testing", "Dropout after the output layer", "A very high p on a small network"],
 ["Three mistakes to avoid.", "First, leaving the model in training mode when you test it. Half of the neurons are missing, and the predictions are random from one call to the next.",
  "Second, putting dropout after the output layer. It would delete some of the final scores.",
  "Third, a very high p on a small network. With too few neurons left, the network can't learn at all. That is underfitting."])
practice("nn.Dropout(0.2) in training mode.\nAbout what share of the values is set to zero?\nBy what factor are the others multiplied?",
 "About 20% become zero.\nThe rest are multiplied by 1 / 0.8 = 1.25.",
 ["Your turn.", "A dropout layer with p equal to zero point two is in training mode. About what share of the values is set to zero? And by what factor are the others multiplied?", "Pause and think.",
  "About twenty percent, and a factor of one point two five.", "P is the share that is dropped. The survivors are multiplied by one over one minus p, which is one over zero point eight."], a_at=3)

# ---------------- Lesson 4
section(4, "Weight Decay", "keeping the weights small",
 ["Lesson 4. Weight decay.", "The third remedy is the oldest. You met it in Machine Learning Foundations, under the name ridge regression."], "Lesson 4: Weight decay")
add("bullets", ["Here is the reasoning.",
 "To memorize individual training examples, a network needs sharp, extreme behaviour: a big reaction to a tiny difference between two images. That takes large weights.",
 "A network with small weights changes its output gently as the input changes. It is a smoother function, and smoother functions carry over to new data better.",
 "Weight decay pushes every weight a little towards zero, at every step.",
 "A weight then only stays large if the data keeps pulling it back. Weights that serve a single training example quietly fade away."],
 ch="The idea", head="Weight decay: the idea",
 items=["Memorizing needs large weights", "Small weights give a smoother function", "Each step: shrink every weight a little", "Only useful weights stay large"])
add("table", ["In Pie Torch, weight decay is not a layer. It is one argument of the optimizer.",
 "Weight decay equals zero is the default: no shrinking.",
 "Values between zero point zero zero zero one and zero point zero one are typical.",
 "Too high, and the weights are squeezed so hard that the network can't fit even the training data.",
 "Like the learning rate, the right value is found by trying a few, in factors of ten, and looking at the validation loss."],
 ch="In PyTorch", head="Adam(params, lr, weight_decay=...)", cols=["weight_decay", "Effect"], widths=[4.2, 8.0],
 rows=[["0", "No shrinking (the default)"], ["0.0001 to 0.01", "The typical range"], ["Too high", "Underfitting: weights too small"], ["How to choose", "Factors of ten, validation loss"]])
worked(4, "smaller weights, smaller gap", "Train the network for 60 epochs with\nweight_decay = 0  and  weight_decay = 0.01.\nCompare the size of the weights\nand the validation loss.", "the weight_decay argument",
 ["Let's work through an example. We'll train the network for sixty epochs, once with a weight decay of zero, and once with zero point zero one.",
  "We'll compare the size of the weights, and the validation loss."])
code("Measuring the weights", ["First, a way to measure how large the weights are.",
 "The function size takes a model.",
 "It squares every parameter, and adds all the squares up.",
 "And returns that sum as a rounded number. A model with larger weights gets a larger size."],
 SIZE, [],
 [None, {"hl": [0]}, {"hl": [1, 2]}, {"hl": [3]}], ch="Measuring the weights", pre=BASE)
code("With and without weight decay", ["Now the comparison. The function fit, from lesson 3, passes its second argument to the optimizer as the weight decay.",
 "Two runs, without dropout: a weight decay of zero, and of zero point zero one.",
 "Print the weight decay, the size of the weights, and the result on the validation set.",
 "Without weight decay, the size is two hundred and eighty-six, and the validation loss is zero point four four.",
 "With weight decay, the size is seventy-five point five. The weights are almost four times smaller. And the validation loss is zero point three zero four."],
 ["for wd in (0, 0.01):", "    model = fit(0, wd)", "    print(wd, size(model),", "          evaluate(model, Xva, yva))"],
 ["0 285.8 (0.44, 0.931)", "0.01 75.5 (0.304, 0.917)"],
 [None, {"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [2, 3], "out": 1}, {"hl": [2, 3], "out": 2}], ch="With and without weight decay", pre=BASE + DROP + FIT + SIZE)
add("table", ["Step by step. Read the two rows.",
 "The sum of the squared weights fell from two hundred and eighty-six, to seventy-five.",
 "The validation loss fell from zero point four four, to zero point three.",
 "But look at the accuracy. It went down slightly, from zero point nine three one, to zero point nine one seven. Five more validation images are wrong.",
 "So this network is less overconfident, which is why its loss is better, but it isn't more accurate. Regularization always trades something. Whether this trade is worth it is exactly the kind of question the next lesson is about."],
 ch="Step by step", head="Step by step: the effect of weight decay", cols=["", "wd = 0", "wd = 0.01"], widths=[5.0, 3.6, 3.6],
 rows=[["Sum of squared weights", "285.8", "75.5"], ["Validation loss", "0.440", "0.304"], ["Validation accuracy", "0.931", "0.917"]])
tips(["Result: weights 4 times smaller, loss 0.304", "Tip: start with weight_decay = 0.0001 to 0.001", "Tip: check loss and accuracy together"],
 ["The result: weights almost four times smaller, and a validation loss of zero point three zero four.",
  "A tip. Start with a weight decay between zero point zero zero zero one, and zero point zero zero one.",
  "Another tip. Check the loss and the accuracy together. They don't always move the same way."])
mistakes(["A weight decay so high that training fails", "Expecting a layer called weight decay", "Tuning it on the test set"],
 ["Three mistakes to avoid.", "First, a weight decay so high that even the training loss stays large. That is underfitting.",
  "Second, looking for a layer called weight decay. It is an argument of the optimizer.",
  "Third, tuning it on the test set."])
practice("With weight_decay = 0.5, the training loss\nstays at 2.1 and never falls.\nWhat is happening?",
 "Underfitting: the weights are pushed to zero\nfaster than the data can grow them.",
 ["Your turn.", "With a weight decay of zero point five, the training loss stays at two point one, and never falls. What is happening?", "Pause and think.",
  "Underfitting.", "The weights are pushed towards zero faster than the data can grow them. The network can't even fit its training set. Divide the weight decay by ten, or by a hundred."], a_at=3)

# ---------------- Lesson 5
section(5, "Choosing with Validation", "which settings, and how to decide",
 ["Lesson 5. Choosing with validation.", "You now have three tools, and each one has a setting. How do you decide what to use?"], "Lesson 5: Choosing with validation")
add("flow", ["The procedure is the one you learned for classical models, and it applies unchanged.",
 "Write down a short list of candidate settings.",
 "Train each candidate on the training set.",
 "Compare them on the validation set, and choose the best.",
 "Only then, measure the chosen model on the test set. Once."],
 ch="The procedure", head="Choosing settings honestly", steps=["Candidate\nsettings", "Train each\non training", "Compare on\nvalidation", "Test the\nwinner once"], note="The test set plays no part in the choice", at=[1, 2, 3, 4, 4])
add("table", ["Here is how the three tools compare.",
 "Early stopping costs nothing, and saves time. There is almost no reason not to use it.",
 "Dropout is the strongest of the three for large networks. Its price is slower training.",
 "Weight decay is a gentle, general purpose brake.",
 "They don't compete. They are routinely used together: a little dropout, a little weight decay, and the best checkpoint. And never forget the fourth remedy, the best of all when you can get it: more training data."],
 ch="Three tools", head="Three tools, compared", cols=["Tool", "Setting", "Good to know"], widths=[3.4, 3.4, 5.4],
 rows=[["Early stopping", "patience", "Free; saves time"], ["Dropout", "p", "Strong; slows training"], ["Weight decay", "weight_decay", "Gentle; in the optimizer"], ["More data", "", "The best cure of all"]])
worked(5, "four candidates", "Train four versions for 60 epochs:\nplain,  dropout 0.5,  weight decay 0.01,\nand dropout 0.5 with weight decay 0.001.\nWhich has the best validation result?", "one loop over the candidates",
 ["Let's work through an example. We'll train four versions of the network for sixty epochs: the plain one, one with dropout, one with weight decay, and one with both.",
  "Which has the best result on the validation set?"])
code("Four candidates", ["Here is the comparison, in one loop.",
 "Four pairs of settings: the dropout probability, and the weight decay.",
 "Train each candidate with fit.",
 "Print the settings, and the result on the validation set. The test set isn't mentioned anywhere.",
 "The plain network: a loss of zero point four four.",
 "Dropout alone: zero point two eight five. Weight decay alone: zero point three zero four.",
 "And both together: a loss of zero point two four eight, and an accuracy of zero point nine four four. The best on both counts."],
 ["for p, wd in ((0, 0), (0.5, 0), (0, 0.01),", "              (0.5, 0.001)):", "    model = fit(p, wd)", "    print(p, wd, evaluate(model, Xva, yva))"],
 ["0 0 (0.44, 0.931)", "0.5 0 (0.285, 0.939)", "0 0.01 (0.304, 0.917)", "0.5 0.001 (0.248, 0.944)"],
 [None, {"hl": [0, 1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [3], "out": 1}, {"hl": [3], "out": 3}, {"hl": [3], "out": 4}], ch="Four candidates", pre=BASE + DROP + FIT)
add("table", ["Step by step. Rank the four candidates.",
 "The combination comes first, with the lowest loss, and the highest accuracy.",
 "Dropout alone is second.",
 "Weight decay alone is third on loss, and last on accuracy.",
 "The plain network is last on loss. So the decision is made: dropout of zero point five, with a weight decay of zero point zero zero one. And notice what we haven't done. We haven't looked at the test set. Its score is still an honest surprise."],
 ch="Step by step", head="Step by step: ranking on validation", cols=["Candidate", "Val. loss", "Val. acc."], widths=[6.2, 3.0, 3.0],
 rows=[["Dropout 0.5 + decay 0.001", "0.248", "0.944"], ["Dropout 0.5", "0.285", "0.939"], ["Weight decay 0.01", "0.304", "0.917"], ["Plain", "0.440", "0.931"]])
tips(["Result: dropout 0.5 + weight decay 0.001 wins", "Tip: change one setting at a time at first", "Tip: decide on validation; report on test"],
 ["The result: dropout of zero point five, with a weight decay of zero point zero zero one, wins.",
  "A tip. At first, change one setting at a time, so you know what caused what.",
  "Another tip. Decide on the validation set. Report on the test set."])
mistakes(["Choosing the candidate with the best test score", "Comparing candidates with different seeds", "Regularizing a network that underfits"],
 ["Three mistakes to avoid.", "First, choosing the candidate with the best test score. That score then flatters your model.",
  "Second, comparing candidates that started from different random weights.",
  "Third, regularizing a network that underfits. If the training loss is still high, the network needs more capacity, or more training. Not a brake."])
practice("Candidate A:  validation loss 0.25,  test loss 0.31\nCandidate B:  validation loss 0.28,  test loss 0.27\nWhich do you choose?  Why?",
 "A: the choice is made on validation.\nThe test set must not decide.",
 ["Your turn.", "Candidate A has a validation loss of zero point two five, and a test loss of zero point three one. Candidate B has zero point two eight, and zero point two seven. Which do you choose, and why?", "Pause and think.",
  "Candidate A.", "The choice is made on the validation set. In a real project, you wouldn't even know the two test losses at this point. If you let them decide, the test set stops being a fair exam."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 5 together.", "We'll train the winning configuration with a checkpoint, and then, for the first time in this unit, open the test set."],
 ch="Putting it all together: a regularized network", tag="Putting it all together", color="#ffd166", title="A Regularized Network", sub="dropout, weight decay, best checkpoint, one test")
add("flow", ["Here is the plan.",
 "Three sets of data: three hundred training images, three hundred and sixty for validation, and three hundred and sixty for testing.",
 "The network with dropout, and Adam with weight decay.",
 "Sixty epochs, keeping the checkpoint with the lowest validation loss.",
 "Then load that checkpoint, and test it once."],
 ch="The plan", head="The plan", steps=["1. Train,\nval, test", "2. Dropout +\nweight decay", "3. Train; keep\nthe best", "4. Test\nonce"], note="Every lesson of this unit, in one program", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: data", ["Part one: the data.",
 "The digits, as scaled tensors.",
 "Two splits give the training, validation, and test sets.",
 "Keep three hundred training images.",
 "And the loss function, and a shuffled loader with batches of thirty-two. The functions evaluate and train epoch are the ones from lesson 1."],
 DIG + SPLIT + SMALL + TOOLS, [],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6, 7]}, {"hl": [8]}, {"hl": [9, 10, 11, 12]}], ch="Part 1: data", pre=IMP, maxh=5.9)
code("The complete program, part 2: model and optimizer", ["Part two: the model, and the optimizer.",
 "The network, with a dropout layer after each hidden layer.",
 "Fix the seed, and build it with p equal to zero point five.",
 "Adam, with a learning rate of zero point zero zero three, and a weight decay of zero point zero zero one. These are the settings that won on the validation set."],
 DROP + CAP, [],
 [None, {"hl": [0, 1, 2, 3, 4, 5, 6]}, {"hl": [7, 8]}, {"hl": [9, 10, 11]}], ch="Part 2: model and optimizer", pre=IMP, maxh=5.9)
code("The complete program, part 3: train and checkpoint", ["Part three: training, with a checkpoint.",
 "The best validation loss so far, and the best state.",
 "Sixty epochs: train, then evaluate on the validation set.",
 "Whenever the validation loss sets a record, remember the epoch, and take a deep copy of the parameters.",
 "Every tenth epoch, print. After ten epochs, the training loss is zero point six six, and the validation loss is lower, at zero point five five. That is dropout: the training loss is measured with half the neurons switched off.",
 "By epoch thirty, the validation loss is zero point two eight. And at the end, zero point two four eight. It never turned upwards."],
 CAPLOOP + ["    if epoch % 10 == 0 or epoch == 59:", "        print(epoch, tr, va, acc)"],
 ["0 2.283 2.212 0.314", "10 0.659 0.554 0.833", "20 0.394 0.359 0.889", "30 0.235 0.278 0.922", "40 0.228 0.259 0.919", "50 0.148 0.288 0.925", "59 0.207 0.248 0.944"],
 [None, {"hl": [0]}, {"hl": [1, 2, 3]}, {"hl": [4, 5, 6, 7]}, {"hl": [8, 9], "out": 2}, {"hl": [8, 9], "out": 7}], ch="Part 3: train and checkpoint", pre=BASE + DROP + CAP, **SIDE)
code("The complete program, part 4: the test", ["Part four: the test.",
 "The best epoch was the last one, fifty-nine, with a validation loss of zero point two four eight. The network was still improving when we stopped.",
 "Load the best checkpoint.",
 "And now, once, the test set. A loss of zero point two four two, and an accuracy of zero point nine two eight.",
 "For comparison, train the plain network from lesson 1, and test it too: a loss of zero point three eight four, and an accuracy of zero point nine one seven."],
 ["print(best_epoch, best)", "model.load_state_dict(best_state)", "print(evaluate(model, Xte, yte))", "plain = fit(0, 0)", "print(evaluate(plain, Xte, yte))"],
 ["59 0.248", "(0.242, 0.928)", "(0.384, 0.917)"],
 [None, {"hl": [0], "out": 1}, {"hl": [1]}, {"hl": [2], "out": 2}, {"hl": [3, 4], "out": 3}], ch="Part 4: the test", pre=BASE + DROP + FIT + CAP + CAPLOOP)
add("table", ["Let's read this result honestly.",
 "The test loss fell from zero point three eight, to zero point two four. More than a third lower.",
 "The test accuracy rose from ninety-one point seven percent, to ninety-two point eight. That is four more test images read correctly, out of three hundred and sixty. A real gain, but a modest one.",
 "That is typical. Regularization doesn't work miracles. It makes a network more trustworthy on new data, and a little more accurate.",
 "The big jump comes from somewhere else. With all one thousand four hundred training images, in Unit 4, the same kind of network reached ninety-seven percent. Data beats tricks. And so does a better architecture, which is the subject of Unit 6."],
 ch="Reading the result", head="Plain against regularized, on the test set", cols=["", "Plain", "Regularized"], widths=[4.6, 3.8, 3.8],
 rows=[["Test loss", "0.384", "0.242"], ["Test accuracy", "0.917", "0.928"], ["Validation loss", "0.440", "0.248"]])
add("bullets", ["Here is Unit 5 in four lines.",
 "Watch the validation loss. When it rises while the training loss falls, the network is overfitting.",
 "Keep the checkpoint with the best validation loss.",
 "Dropout and weight decay make memorizing harder.",
 "And choose on the validation set, then test once."],
 ch="Unit 5 in four lines", head="Unit 5 in four lines",
 items=["Validation loss rising: overfitting", "Keep the best checkpoint", "Dropout and weight decay fight memorizing", "Choose on validation; test once"])
practice("A model with dropout gives a different\nprediction each time you call it\non the same image.\nWhat was forgotten?",
 "model.eval(): dropout is still switched on.",
 ["One last question.", "A model with dropout gives a different prediction each time you call it on the same image. What was forgotten?", "Pause and think.",
  "Model dot eval.", "The model is still in training mode, so dropout is still switching off random neurons on every call. In evaluation mode, the same input always gives the same output."], a_at=3)
add("outro", ["That's Unit 5. You can spot overfitting with a validation set, stop early, keep the best checkpoint, add dropout and weight decay, and choose between them honestly.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, Unit 6: convolutional neural networks. You'll build a network that looks at an image the way we do, patch by patch, and reads digits better with far fewer parameters."], next="Next: Unit 6, Convolutional Neural Networks")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix", "graph"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
