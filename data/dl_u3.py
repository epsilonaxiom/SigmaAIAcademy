from dl_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="dl_u3", course=COURSE, unit_no=3, unit="Training a Network", units=UNITS,
 title="Deep Learning and Neural Networks, Unit 3: Training a Network in PyTorch (Loss, Optimizer, Loop)",
 summary="Train your first neural network with PyTorch. Learn how cross-entropy loss measures how wrong a classifier is and why nn.CrossEntropyLoss takes logits, how an optimizer such as torch.optim.SGD updates every parameter with zero_grad, backward and step, how the five-line training loop turns a random network into one that reads handwritten digits, why you must measure accuracy on a test set the network never trained on, and how to save and reload a trained model with its state_dict. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program that trains a three-layer network to 96.9% test accuracy. Every program shown has been run, and its real output is on screen.",
 prev="Deep Learning and Neural Networks, Unit 2: Building Neural Networks", next="Deep Learning and Neural Networks, Unit 4: Batches, Optimizers and Learning Rates",
 tags="train a neural network, PyTorch training loop, cross entropy loss, nn.CrossEntropyLoss, torch.optim.SGD, optimizer, zero_grad, backward, step, epochs, train test split, test accuracy, state_dict, save PyTorch model, load_state_dict, deep learning course, PyTorch for beginners, Sigma AI Academy",
 hashtags="#DeepLearning #PyTorch #NeuralNetworks",
 thumb=("DEEP LEARNING  ·  UNIT 3", "TRAINING", "A NETWORK", "loss, optimizer, training loop"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)
IMP = ["import torch", "from torch import nn", "import os", "os.chdir('/tmp')"]
LF = ["loss_fn = nn.CrossEntropyLoss()"]
CLS = ["class TwoLayer(nn.Module):", "    def __init__(self, n_in, n_hid, n_out):", "        super().__init__()", "        self.hidden = nn.Linear(n_in, n_hid)", "        self.out = nn.Linear(n_hid, n_out)", "    def forward(self, x):", "        h = torch.relu(self.hidden(x))", "        return self.out(h)"]
DIG = ["from sklearn.datasets import load_digits", "d = load_digits()", "X = torch.from_numpy(d.data).float() / 16", "y = torch.from_numpy(d.target)"]
SPLIT = ["from sklearn.model_selection import (", "    train_test_split)", "Xtr, Xte, ytr, yte = train_test_split(", "    X, y, test_size=0.2, random_state=0)"]
ACC = ["def accuracy(model, X, y):", "    with torch.no_grad():", "        guess = model(X).argmax(dim=1)", "    hits = (guess == y).float()", "    return round(hits.mean().item(), 3)"]
OPT1 = ["torch.manual_seed(0)", "model = nn.Linear(3, 2)", "loss_fn = nn.CrossEntropyLoss()", "opt = torch.optim.SGD(model.parameters(),", "                      lr=0.01)", "x = torch.tensor([[2.0, 3.0, 5.0]])", "t = torch.tensor([0])", "loss = loss_fn(model(x), t)"]
SETUP = ["torch.manual_seed(0)", "model = TwoLayer(64, 32, 10)", "loss_fn = nn.CrossEntropyLoss()", "opt = torch.optim.SGD(model.parameters(),", "                      lr=0.5)"]
LOOP = ["for epoch in range(201):", "    loss = loss_fn(model(X), y)", "    opt.zero_grad()", "    loss.backward()", "    opt.step()"]
TR4 = ["torch.manual_seed(0)", "model = TwoLayer(64, 32, 10)", "opt = torch.optim.SGD(model.parameters(),", "                      lr=0.5)"]
LOOP4 = ["for epoch in range(300):", "    loss = loss_fn(model(Xtr), ytr)", "    opt.zero_grad()", "    loss.backward()", "    opt.step()"]
NET = ["class DigitNet(nn.Module):", "    def __init__(self):", "        super().__init__()", "        self.layers = nn.Sequential(", "            nn.Linear(64, 32), nn.ReLU(),", "            nn.Linear(32, 16), nn.ReLU(),", "            nn.Linear(16, 10))", "    def forward(self, x):", "        return self.layers(x)"]
BUILD = ["torch.manual_seed(0)", "model = DigitNet()", "loss_fn = nn.CrossEntropyLoss()", "opt = torch.optim.SGD(model.parameters(),", "                      lr=0.5)"]
LOOP5 = ["for epoch in range(500):", "    loss = loss_fn(model(Xtr), ytr)", "    opt.zero_grad()", "    loss.backward()", "    opt.step()"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Deep Learning and Neural Networks, Unit 3: training a network.",
 "At the end of Unit 2, you had a complete network for handwritten digits. It had two thousand seven hundred and seventy-eight parameters, all of them random, and it was right one time in ten. In this unit, you'll make it learn.",
 "First, a loss that measures how wrong a classifier is.",
 "Then the optimizer, the object that updates the parameters.",
 "You'll write the training loop, the five lines at the heart of deep learning.",
 "You'll measure the result honestly, on a test set.",
 "And you'll save a trained model, and load it again.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 3: Training a Network",
 topics=["1  A loss for classifiers", "2  The optimizer", "3  The training loop", "4  Train and test", "5  Saving a model"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "A Loss for Classifiers", "cross-entropy: how wrong, in one number",
 ["Lesson 1. A loss for classifiers.", "Training means reducing a loss. So before anything can be trained, we need one number that says how wrong the network is."], "Lesson 1: A loss for classifiers")
add("bullets", ["In Unit 1, the loss was the mean squared error. That suits a model that predicts a number. A classifier needs something else.",
 "A classifier gives a probability to every class. What matters is the probability that it gave to the correct one.",
 "If that probability is close to one, the network was right, and confident. The loss should be close to zero.",
 "If that probability is close to zero, the network was confidently wrong. The loss should be large.",
 "The loss that does exactly this is called cross entropy. It is the same idea as the log loss you met with logistic regression, in Machine Learning Foundations, extended to many classes."],
 ch="What the loss must do", head="What a classifier's loss must do",
 items=["Look at the probability of the correct class", "Close to 1: a loss near zero", "Close to 0: a large loss", "This loss is called cross-entropy"])
plot("Cross-entropy: minus the log", ["The formula is short. The loss for one example is minus the natural logarithm of the probability given to the correct class.",
 "Here is that curve. On the right, a probability of one gives a loss of zero. Moving left, the loss rises slowly at first, and then very steeply.",
 "A probability of zero point six six gives a loss of zero point four two.",
 "A probability of zero point one gives a loss of two point three two. Being confidently wrong is punished much harder than being unsure. That steep rise is what pushes a network to fix its worst mistakes first."],
 xr=[0, 1, 0.2], yr=[0, 4, 1], xl=6.6, yl=4.6, xlabel="probability of the correct class", ylabel="loss",
 curves=[dict(f="-np.log(x)", col=0, dom=[0.02, 1], label="-ln(p)")],
 points=[dict(p=[0.659, 0.417], label="0.42", dir="UR", col=1), dict(p=[0.099, 2.317], label="2.32", dir="UR", col=2)],
 steps=[None, {"curves": [0]}, {"points": [0]}, {"points": [1]}])
add("table", ["In Pie Torch, this loss is an object: n n dot Cross Entropy Loss.",
 "Its first input is the logits, the raw scores of the model, with one row per example and one column per class. Not the probabilities.",
 "Its second input is the correct classes, as whole numbers: one number per example.",
 "Inside, it applies soft max, takes the logarithm, picks the correct class, and averages over the batch.",
 "That is why, in Unit 2, the model returned logits. The loss does the soft max itself, in a way that stays accurate even when the scores are very large."],
 ch="nn.CrossEntropyLoss", head="nn.CrossEntropyLoss()(logits, targets)", cols=["Part", "What it is"], widths=[3.4, 8.8],
 rows=[["logits", "Raw scores, shape [batch, classes]"], ["targets", "Correct class numbers, shape [batch]"], ["Inside", "softmax, log, pick the class, average"], ["Returns", "One number: the mean loss"]])
worked(1, "cross-entropy on three logits", "A network gives the logits  2.0,  1.0,  0.1\nWhat is the loss if the correct class is 0?\nAnd if the correct class is 2?\nCheck one of them by hand.", "nn.CrossEntropyLoss",
 ["Let's work through an example. A network gives the logits two, one, and zero point one. These are the logits from Unit 2.",
  "What is the loss if the correct class is zero? And if it is class two? We'll check one of them by hand."])
code("The loss in PyTorch", ["Here is the program.",
 "Create the loss object once. By convention, it is called loss f n, for loss function.",
 "The logits, with double brackets, because the loss expects a batch.",
 "If the correct class is zero, the one with the highest score, the loss is zero point four one seven.",
 "If the correct class is two, the one with the lowest score, the loss is two point three one seven. More than five times larger.",
 "Now by hand. Soft max gives class zero a probability of zero point six five nine. Minus its logarithm is zero point four one seven. The same number."],
 LF + ["logits = torch.tensor([[2.0, 1.0, 0.1]])", "right = loss_fn(logits, torch.tensor([0]))", "wrong = loss_fn(logits, torch.tensor([2]))", "print(round(right.item(), 3))", "print(round(wrong.item(), 3))", "p = torch.softmax(logits, dim=1)", "print(round(-torch.log(p[0, 0]).item(), 3))"],
 ["0.417", "2.317", "0.417"],
 [None, {"hl": [0]}, {"hl": [1]}, {"hl": [2, 4], "out": 1}, {"hl": [3, 5], "out": 2}, {"hl": [6, 7], "out": 3}], ch="The loss in PyTorch", pre=IMP)
code("A batch, and a blank network", ["Two more experiments.",
 "A batch of three examples, with three rows of logits.",
 "The correct classes are zero, one, and two.",
 "The loss is zero point five seven one: the average of the three individual losses.",
 "Now a network that knows nothing: ten logits that are all zero.",
 "Whatever the correct class is, the loss is two point three zero three. That is the natural logarithm of ten. Remember this number. An untrained network for ten classes always starts near it."],
 ["batch = torch.tensor([[2.0, 1.0, 0.1],", "                      [0.5, 2.5, 0.0],", "                      [1.0, 1.0, 1.0]])", "target = torch.tensor([0, 1, 2])", "print(round(loss_fn(batch, target).item(), 3))", "blank = torch.zeros(1, 10)", "three = torch.tensor([3])", "print(round(loss_fn(blank, three).item(), 3))"],
 ["0.571", "2.303"],
 [None, {"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4], "out": 1}, {"hl": [5, 6]}, {"hl": [7], "out": 2}], ch="A batch, and a blank network", pre=IMP + LF)
add("table", ["Step by step. Here is the batch, one example at a time.",
 "Example one: the correct class has a probability of zero point six six. Its loss is zero point four two.",
 "Example two: the correct class has the highest score by far, a probability of zero point eight two. Its loss is only zero point two.",
 "Example three: the three scores are equal, so the correct class gets one third. Its loss is one point one, the logarithm of three.",
 "The mean of the three is zero point five seven. The undecided example contributes the most, so it is the one that training will work on hardest."],
 ch="Step by step", head="Step by step: the batch of three", cols=["Example", "p (correct)", "Loss"], widths=[4.2, 4.0, 4.0],
 rows=[["1: class 0", "0.659", "0.417"], ["2: class 1", "0.821", "0.197"], ["3: class 2", "0.333", "1.099"], ["Mean", "", "0.571"]])
tips(["Result: 0.417 (class 0), 2.317 (class 2)", "Tip: 10 classes, untrained: about 2.3", "Tip: pass logits and class numbers"],
 ["The result: a loss of zero point four one seven if class zero is correct, and two point three one seven if class two is.",
  "A tip. With ten classes, an untrained network starts with a loss of about two point three. If yours starts far above that, something is wrong.",
  "Another tip. Pass the logits, and the class numbers. Nothing else."])
mistakes(["Applying softmax before the loss", "Passing one-hot rows instead of class numbers", "Targets stored as floats, not whole numbers"],
 ["Three mistakes to avoid.", "First, applying soft max before the loss. It would then be applied twice, and the network learns badly, without any error message.",
  "Second, passing one hot rows as targets. The loss expects plain class numbers.",
  "Third, targets stored as floats. They must be whole numbers, the type that torch dot from num pie gives for our labels."])
practice("Two classes.  Logits:  0.0,  0.0\nWhat is the cross-entropy loss?\n(ln 2 = 0.693)",
 "Each class gets 0.5.   Loss = -ln(0.5) = 0.693",
 ["Your turn.", "A network for two classes gives the logits zero and zero. What is the cross entropy loss? The natural logarithm of two is zero point six nine three.", "Pause and think.",
  "Zero point six nine three.", "Equal scores give each class a probability of one half. Minus the logarithm of one half is the logarithm of two. It doesn't matter which class is correct."], a_at=3)

# ---------------- Lesson 2
section(2, "The Optimizer", "torch.optim updates every parameter",
 ["Lesson 2. The optimizer.", "In Unit 1, you updated two parameters by hand, inside a no grad block. A network has thousands. Pie Torch gives you an object that updates them all."], "Lesson 2: The optimizer")
add("flow", ["That object is called an optimizer, and it lives in torch dot optim.",
 "You create it once, and hand it the parameters of the model, and a learning rate.",
 "After backward has filled in the gradients, you call step.",
 "Step moves every parameter a little, against its gradient. For the simplest optimizer, S G D, the rule is the one you know: the new value is the old value, minus the learning rate times the gradient. S G D stands for stochastic gradient descent. Unit 4 explains the word stochastic."],
 ch="What an optimizer does", head="The optimizer: one object, all parameters", steps=["optim.SGD\n(params, lr)", "loss\n.backward()", "opt.step()"], note="new = old - lr x gradient", at=[1, 2, 3, 3])
add("table", ["An optimizer has two methods that you'll call in every single training step.",
 "Zero grad sets all the gradients back to zero.",
 "Step applies the update rule to every parameter.",
 "Compare this with Unit 1. There, you wrote the update for each parameter, wrapped it in no grad, and then called zero on each gradient. The optimizer does the same work, for any number of parameters, in two short calls."],
 ch="Two methods", head="Two methods, every step", cols=["Call", "What it does", "In Unit 1"], widths=[3.4, 4.6, 4.2],
 rows=[["opt.zero_grad()", "Clears all gradients", "w.grad.zero_()"], ["opt.step()", "Updates all parameters", "w -= lr * w.grad"]])
add("bullets", ["Why does zero grad exist at all?",
 "Because backward doesn't replace the gradients. It adds to them. You saw that in Unit 1.",
 "Without clearing, the gradient of step two would be added to the gradient of step one, and every update would point in a stale direction.",
 "So the order inside a training step is always the same: zero grad, then backward, then step.",
 "And the learning rate has the meaning it had in Unit 1. Too small, and training crawls. Too large, and the loss jumps around, or explodes."],
 ch="Why zero_grad?", head="Why clear the gradients?",
 items=["backward() adds to the gradients", "Old gradients would spoil the update", "Order: zero_grad, backward, step", "The learning rate sets the step size"])
worked(2, "one optimizer step", "A layer with 3 inputs and 2 outputs.\nOne example, correct class 0.\nTake one SGD step with lr = 0.01.\nDoes the loss go down?", "zero_grad, backward, step",
 ["Let's work through an example. We'll take the small layer from Unit 2, three inputs and two outputs, and one example whose correct class is zero.",
  "We'll take a single S G D step, with a learning rate of zero point zero one, and see whether the loss goes down."])
code("Before the step", ["Here is the setup.",
 "Fix the seed, and build the layer. A single layer is already a model.",
 "The loss function.",
 "The optimizer: S G D, with the model's parameters, and a learning rate of zero point zero one.",
 "One example, and its correct class, zero.",
 "The forward pass and the loss, in one line. The loss is one point four four nine. The random layer favours the wrong class."],
 OPT1 + ["print(round(loss.item(), 3))"],
 ["1.449"],
 [None, {"hl": [0, 1]}, {"hl": [2]}, {"hl": [3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8], "out": 1}], ch="Before the step", pre=IMP)
code("One step", ["Now the step itself.",
 "Print the two biases before the update: minus zero point zero one one, and zero point four five eight.",
 "Zero grad, then backward.",
 "The gradients of the biases are minus zero point seven seven, and plus zero point seven seven.",
 "Step.",
 "The first bias rose to minus zero point zero zero four, and the second fell to zero point four five. Each moved against its gradient, by one hundredth of it.",
 "And the loss, computed again, is one point zero two eight. One step, and the layer is already less wrong."],
 ["print(model.bias.detach())", "opt.zero_grad()", "loss.backward()", "print(model.bias.grad)", "opt.step()", "print(model.bias.detach())", "print(round(loss_fn(model(x), t).item(), 3))"],
 ["tensor([-0.0114,  0.4578])", "tensor([-0.7653,  0.7653])", "tensor([-0.0038,  0.4501])", "1.028"],
 [None, {"hl": [0], "out": 1}, {"hl": [1, 2]}, {"hl": [3], "out": 2}, {"hl": [4]}, {"hl": [5], "out": 3}, {"hl": [6], "out": 4}], ch="One step", pre=IMP + OPT1)
add("table", ["Step by step. Check the first bias by hand.",
 "Its old value is minus zero point zero one one four.",
 "Its gradient is minus zero point seven six five three. A negative gradient means: raising this bias lowers the loss.",
 "The learning rate times the gradient is minus zero point zero zero seven seven.",
 "Old value minus that is minus zero point zero zero three eight. Exactly what the optimizer produced. And it did the same for the other bias, and for all six weights."],
 ch="Step by step", head="Step by step: the first bias", cols=["Quantity", "Value"], widths=[6.6, 5.6],
 rows=[["Old value", "-0.0114"], ["Gradient", "-0.7653"], ["lr x gradient", "-0.0077"], ["New = old - lr x gradient", "-0.0038"]])
tips(["Result: the loss fell from 1.449 to 1.028", "Tip: create the optimizer once, before the loop", "Tip: always zero_grad, backward, step"],
 ["The result: one step took the loss from one point four four nine, to one point zero two eight.",
  "A tip. Create the optimizer once, before the loop. Not inside it.",
  "Another tip. Always the same order: zero grad, backward, step."])
mistakes(["Forgetting opt.zero_grad()", "Calling step() before backward()", "Giving the optimizer the model, not its parameters"],
 ["Three mistakes to avoid.", "First, forgetting zero grad. The gradients pile up, and the training goes wrong, silently.",
  "Second, calling step before backward. There are no gradients yet, so nothing moves.",
  "Third, giving the optimizer the model itself. It needs model dot parameters, with the brackets."])
practice("A weight is 0.50.  Its gradient is 2.0.\nSGD with lr = 0.1 takes one step.\nWhat is the new weight?",
 "0.50 - 0.1 x 2.0 = 0.30",
 ["Your turn.", "A weight is zero point five, and its gradient is two. S G D, with a learning rate of zero point one, takes one step. What is the new weight?", "Pause and think.",
  "Zero point three.", "The learning rate times the gradient is zero point two. The gradient is positive, so the weight moves down: zero point five, minus zero point two."], a_at=3)

# ---------------- Lesson 3
section(3, "The Training Loop", "five lines, repeated",
 ["Lesson 3. The training loop.", "One step made the loss a little smaller. Training is nothing more than taking that step again, and again, and again."], "Lesson 3: The training loop")
add("flow", ["Every training loop in deep learning has the same five parts.",
 "The forward pass: send the inputs through the model, to get the logits.",
 "The loss: compare the logits with the correct answers.",
 "Zero grad: clear the old gradients.",
 "Backward: compute the new ones.",
 "And step: update the parameters. Then go back to the start. Whether the model has two thousand parameters or two billion, the loop looks like this."],
 ch="The five parts", head="The training loop", steps=["Forward", "Loss", "zero_grad", "backward", "step"], note="Repeat, epoch after epoch", at=[1, 2, 3, 4, 5, 5])
add("bullets", ["Two words describe how long you train.",
 "One pass over the whole training set is called an epoch.",
 "In this unit, we give the model all the images at once, so one epoch is exactly one step. Unit 4 cuts the data into smaller batches, and then an epoch contains many steps.",
 "You choose the number of epochs. Too few, and the loss is still falling when you stop. More than enough, and you waste time.",
 "So always print the loss as you go. The numbers tell you which case you're in."],
 ch="Epochs", head="Epochs",
 items=["Epoch: one pass over the training data", "Here: all images at once, one step per epoch", "You choose the number of epochs", "Print the loss to see how it is going"])
worked(3, "training on the digits", "Train the network  64 - 32 - 10\non all 1,797 digit images.\n201 epochs, SGD, lr = 0.5.\nPrint the loss every 50 epochs.", "the full training loop",
 ["Let's work through an example. We'll train the network sixty-four, thirty-two, ten, from Unit 2, on all one thousand seven hundred and ninety-seven digit images.",
  "Two hundred and one epochs of S G D, with a learning rate of zero point five, printing the loss every fifty epochs."])
code("The training loop", ["Here is the loop. The data and the class Two Layer are loaded as in Unit 2.",
 "Three objects: the model, the loss function, and the optimizer.",
 "Then the loop, over two hundred and one epochs.",
 "The forward pass and the loss.",
 "Zero grad, backward, step.",
 "Every fifty epochs, print the loss. It starts at two point three three, close to the logarithm of ten, as predicted.",
 "After fifty epochs, zero point three nine. Then zero point two, zero point one four, and zero point one one five. The network is learning."],
 SETUP + LOOP + ["    if epoch % 50 == 0:", "        print(epoch, round(loss.item(), 3))"],
 ["0 2.326", "50 0.39", "100 0.198", "150 0.143", "200 0.115"],
 [None, {"hl": [0, 1, 2, 3, 4]}, {"hl": [5]}, {"hl": [6]}, {"hl": [7, 8, 9]}, {"hl": [10, 11], "out": 1}, {"hl": [10, 11], "out": 5}], ch="The training loop", pre=IMP + CLS + DIG, **SIDE)
plot("The loss curve", ["Here is the loss of that run, drawn against the epoch.",
 "It starts at two point three three, and for the first few epochs, hardly moves.",
 "Then it drops steeply. By epoch fifty, it is at zero point three nine.",
 "After that, it flattens. Each further epoch helps a little less. By epoch two hundred, it is at zero point one one, and still creeping down. This shape, a steep fall and a long flat tail, is what a healthy training run looks like."],
 xr=[0, 200, 50], yr=[0, 2.5, 0.5], xl=6.6, yl=4.6, xlabel="epoch", ylabel="training loss",
 curves=[dict(f="np.interp(x,[0,10,20,30,40,50,60,70,80,90,100,110,120,130,140,150,160,170,180,190,200],[2.33,2.04,1.41,0.79,0.52,0.39,0.32,0.27,0.24,0.22,0.2,0.18,0.17,0.16,0.15,0.14,0.14,0.13,0.12,0.12,0.11])", col=0, label="loss")],
 points=[dict(p=[0, 2.33], label="2.33", dir="R", col=1), dict(p=[50, 0.39], label="0.39", dir="UR", col=1), dict(p=[200, 0.11], label="0.11", dir="U", col=1)],
 steps=[None, {"curves": [0], "points": [0]}, {"points": [1]}, {"points": [2]}])
code("Did it learn?", ["A falling loss is a good sign. But can the network read digits now?",
 "Send all the images through the trained model, without gradients, and take the arg max of each row.",
 "For the first eight images, it answers zero, one, two, three, four, nine, six, seven.",
 "The true digits are zero to seven. So seven of the eight are right, and one five was read as a nine. In Unit 2, the answer was nine, almost every time.",
 "And the accuracy over all the images is zero point nine seven three. From ten percent, to ninety-seven percent, with five lines in a loop."],
 ["with torch.no_grad():", "    guess = model(X).argmax(dim=1)", "print(guess[:8])", "print(y[:8])", "acc = (guess == y).float().mean()", "print(round(acc.item(), 3))"],
 ["tensor([0, 1, 2, 3, 4, 9, 6, 7])", "tensor([0, 1, 2, 3, 4, 5, 6, 7])", "0.973"],
 [None, {"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4, 5], "out": 3}], ch="Did it learn?", pre=IMP + CLS + DIG + SETUP + LOOP)
add("table", ["Step by step. Here is what one trip around the loop does to the shapes.",
 "The forward pass turns one thousand seven hundred and ninety-seven rows of sixty-four pixels, into the same number of rows of ten logits.",
 "The loss turns those logits, and the labels, into a single number.",
 "Backward gives every one of the two thousand four hundred and ten parameters a gradient.",
 "And step changes all two thousand four hundred and ten of them, slightly. Two hundred and one trips, and they have moved from random values, to values that read digits."],
 ch="Step by step", head="Step by step: one trip around the loop", cols=["Line", "Produces"], widths=[5.2, 7.0],
 rows=[["model(X)", "Logits [1797, 10]"], ["loss_fn(logits, y)", "One number"], ["loss.backward()", "2,410 gradients"], ["opt.step()", "2,410 updated parameters"]])
tips(["Result: loss 2.326 to 0.115, accuracy 0.973", "Tip: the first loss should be near ln(classes)", "Tip: print the loss; never train blind"],
 ["The result: the loss fell from two point three two six to zero point one one five, and the accuracy reached zero point nine seven three.",
  "A tip. The first loss should be near the logarithm of the number of classes.",
  "Another tip. Print the loss while you train. Never train blind."])
mistakes(["Building the model inside the loop", "Printing loss instead of loss.item()", "Trusting accuracy on the training images"],
 ["Three mistakes to avoid.", "First, building the model or the optimizer inside the loop. Every epoch would start again from random weights.",
  "Second, printing the loss tensor instead of loss dot item. It works, but it drags the whole computation graph along with it.",
  "Third, trusting that ninety-seven percent. It was measured on the very images the network trained on. Lesson 4 fixes this."])
practice("The loss printed during training is:\n2.30,  2.30,  2.30,  2.30\nName one likely cause.",
 "Nothing is being updated: for example,\nopt.step() is missing, or lr is far too small.",
 ["Your turn.", "During training, the loss prints as two point three, two point three, two point three, two point three. Name one likely cause.", "Pause and think.",
  "The parameters aren't being updated.", "The most common reasons are a missing call to step, or a learning rate that is far too small. A loss that never moves from its starting value always means: the updates aren't arriving."], a_at=3)

# ---------------- Lesson 4
section(4, "Train and Test", "measuring a network honestly",
 ["Lesson 4. Train and test.", "Ninety-seven percent sounds excellent. But the network had seen every one of those images two hundred times."], "Lesson 4: Train and test")
add("bullets", ["You know this problem from Machine Learning Foundations.",
 "A model can score well on its training data by memorizing it. That score says nothing about new data.",
 "A neural network is especially good at memorizing, because it has so many parameters.",
 "So the rule is the same as before. Set aside a test set before training, never train on it, and report the accuracy on it.",
 "The gap between the training accuracy and the test accuracy tells you how much the network has memorized."],
 ch="Why a test set", head="Why a test set?",
 items=["Training accuracy can come from memorizing", "Networks have many parameters to memorize with", "Hold out a test set; never train on it", "The gap between train and test shows memorizing"])
add("flow", ["With tensors, the workflow has three stages.",
 "Split the data once, into a training part and a test part. Scikit learn's train test split accepts tensors, and returns tensors.",
 "Run the training loop on the training part only.",
 "Then evaluate on the test part: a forward pass, an arg max, and a comparison with the true labels. No loss, no backward, no step."],
 ch="The workflow", head="Split, train, evaluate", steps=["Split\n80 / 20", "Train on\nXtr, ytr", "Evaluate on\nXte, yte"], note="The test set never enters the loop", at=[1, 2, 3, 3])
add("table", ["Evaluation has its own small set of habits.",
 "Wrap it in no grad. You aren't going to call backward, so there is no reason to record the graph. It runs faster, and uses less memory.",
 "Take the arg max of the logits along dimension one, to get one predicted class per row.",
 "Compare with the labels, convert true and false to one and zero, and take the mean. That mean is the accuracy.",
 "You'll do this so often that it deserves a function of its own. We'll write one in the example."],
 ch="How to evaluate", head="How to evaluate a classifier", cols=["Step", "Code"], widths=[5.0, 7.2],
 rows=[["No gradients", "with torch.no_grad():"], ["Predicted classes", "model(X).argmax(dim=1)"], ["Right or wrong", "(guess == y).float()"], ["Accuracy", ".mean().item()"]])
worked(4, "an honest accuracy", "Split the digits  80 / 20.\nTrain  64 - 32 - 10  on the training part\nfor 300 epochs.\nCompare train and test accuracy.", "train_test_split, accuracy()",
 ["Let's work through an example. We'll split the digits, eighty percent for training, and twenty percent for testing.",
  "We'll train the same network on the training part, for three hundred epochs, and compare the two accuracies."])
code("The split, and an accuracy function", ["First, the split, and a helper.",
 "Import train test split. The brackets only let us break the long line.",
 "Split X and y, with twenty percent for the test set, and a fixed random state.",
 "One thousand four hundred and thirty-seven images for training, and three hundred and sixty for testing.",
 "The function accuracy takes a model, inputs, and labels.",
 "Inside, the four habits from the table: no grad, arg max, compare, and mean."],
 SPLIT + ["print(Xtr.shape, Xte.shape)"] + ACC,
 ["torch.Size([1437, 64]) torch.Size([360, 64])"],
 [None, {"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4], "out": 1}, {"hl": [5]}, {"hl": [6, 7, 8, 9]}], ch="The split, and an accuracy function", pre=IMP + CLS + DIG, maxh=5.6)
code("Train on one part, test on the other", ["Now the training.",
 "A fresh model, and its optimizer.",
 "Before training, the accuracies are zero point zero four, and zero point zero five. Random weights.",
 "The loop is the one from lesson 3. The only change: it uses X t r and y t r, the training part.",
 "After three hundred epochs, the training accuracy is zero point nine eight six.",
 "And the test accuracy is zero point nine five three. That is the honest number: ninety-five percent, on three hundred and sixty images that the network had never seen."],
 TR4 + ["print(accuracy(model, Xtr, ytr),", "      accuracy(model, Xte, yte))"] + LOOP4 + ["print(accuracy(model, Xtr, ytr),", "      accuracy(model, Xte, yte))"],
 ["0.042 0.053", "0.986 0.953"],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4, 5], "out": 1}, {"hl": [6, 7, 8, 9, 10]}, {"hl": [11], "out": 2}, {"hl": [12], "out": 2}], ch="Train on one part, test on the other", pre=IMP + CLS + DIG + SPLIT + ACC + LF, **SIDE)
add("table", ["Step by step. Let's read the two numbers.",
 "Before training, both are near one in ten, or below. The network guesses.",
 "After training, the training accuracy is ninety-eight point six percent.",
 "The test accuracy is ninety-five point three percent. Of three hundred and sixty test images, about seventeen are read wrongly.",
 "The gap is about three points. The network has memorized a little, but most of what it learned carries over to new images. A gap of twenty points would be a warning. Closing the gap is the subject of Unit 5."],
 ch="Step by step", head="Step by step: reading the result", cols=["When", "Train", "Test"], widths=[5.2, 3.5, 3.5],
 rows=[["Before training", "0.042", "0.053"], ["After 300 epochs", "0.986", "0.953"], ["Gap", "", "0.033"]])
tips(["Result: train 0.986, test 0.953", "Tip: report the test accuracy", "Tip: split before you train, and only once"],
 ["The result: zero point nine eight six on the training set, and zero point nine five three on the test set.",
  "A tip. Report the test accuracy, not the training one.",
  "Another tip. Split before you train, and only once. The same images must stay in the test set for the whole project."])
mistakes(["Training on the test set", "Evaluating without torch.no_grad()", "Tuning choices on the test set, again and again"],
 ["Three mistakes to avoid.", "First, training on the test set, even for one epoch. Its accuracy is then worthless.",
  "Second, evaluating without no grad. The answer is the same, but Pie Torch builds a graph that nobody needs.",
  "Third, tuning your choices on the test set, again and again. For that, use a validation set, as in Machine Learning Foundations. We'll do exactly that in Unit 5."])
practice("Model A:  train 0.99,  test 0.80\nModel B:  train 0.95,  test 0.93\nWhich would you use on new images?",
 "Model B: its test accuracy is higher,\nand its gap is small.",
 ["Your turn.", "Model A has a training accuracy of zero point nine nine, and a test accuracy of zero point eight. Model B has zero point nine five, and zero point nine three. Which one would you use on new images?", "Pause and think.",
  "Model B.", "Only the test accuracy tells you about new images, and B's is much higher. Model A's large gap shows that it has mostly memorized its training set."], a_at=3)

# ---------------- Lesson 5
section(5, "Saving a Model", "state_dict, save and load",
 ["Lesson 5. Saving a model.", "Training took a second here. For a large model, it takes days. Either way, when the program ends, the trained weights are gone, unless you save them."], "Lesson 5: Saving a model")
add("bullets", ["What exactly is there to save?",
 "The code of the class describes the architecture. That is already saved, in your Python file.",
 "What training produced is the values of the parameters. Nothing else.",
 "Pie Torch collects them in a dictionary, called the state dict. Each key is the name of a parameter, and each value is its tensor.",
 "So saving a model means saving its state dict to a file. And loading a model means building the same architecture again, and pouring the saved values into it."],
 ch="What to save", head="What is there to save?",
 items=["The architecture is in your code", "Training produced the parameter values", "state_dict: name of parameter, tensor", "Save the state_dict; load it into a new model"])
add("table", ["Three calls do the whole job.",
 "Torch dot save writes the state dict to a file. The usual file ending is dot p t.",
 "Torch dot load reads the file, and returns the dictionary.",
 "And load state dict, a method of the model, copies the values into the parameters. The model must have the same layers, with the same names and shapes, or Pie Torch refuses.",
 "One more call belongs here: model dot eval. It switches the model to evaluation mode. For our network, it changes nothing. But some layers that you'll meet in Unit 5 behave differently during training, so it is a good habit before you use a loaded model."],
 ch="Three calls", head="Saving and loading", cols=["Call", "What it does"], widths=[6.4, 5.8],
 rows=[["torch.save(sd, \"file.pt\")", "Writes the values to a file"], ["sd = torch.load(\"file.pt\")", "Reads them back"], ["model.load_state_dict(sd)", "Copies them into a model"], ["model.eval()", "Evaluation mode (Unit 5)"]])
worked(5, "save, then load", "Save the trained network from lesson 4.\nBuild a new, untrained network.\nLoad the saved values into it.\nIs its test accuracy 0.953 again?", "state_dict, torch.save, load_state_dict",
 ["Let's work through an example. We'll save the trained network from lesson 4, and build a new, untrained one.",
  "Then we'll load the saved values into it, and check that its test accuracy is zero point nine five three again."])
code("Inside the state_dict", ["First, let's look inside the state dict of the trained model.",
 "Loop over its items, and print each name with the shape of its tensor.",
 "Four entries: the weight and the bias of the hidden layer, and the weight and the bias of the output layer. The names are the ones we chose in the class.",
 "Those four tensors hold two thousand four hundred and ten numbers. That is everything the network has learned."],
 ["for name, t in model.state_dict().items():", "    print(name, tuple(t.shape))"],
 ["hidden.weight (32, 64)", "hidden.bias (32,)", "out.weight (10, 32)", "out.bias (10,)"],
 [None, {"hl": [0, 1]}, {"hl": [1], "out": 4}, {"hl": [1], "out": 4}], ch="Inside the state_dict", pre=IMP + CLS + DIG + SPLIT + ACC + LF + TR4 + LOOP4)
code("Save, and load", ["Now save, and load.",
 "Torch dot save writes the state dict to the file digits dot p t.",
 "Build a new model, with the same three sizes. Its weights are random.",
 "Its test accuracy is zero point one one seven. It knows nothing.",
 "Read the file back with torch dot load.",
 "Load state dict copies the values in. The message says that all keys matched.",
 "And the test accuracy of the new model is zero point nine five three. The same network, restored from a file, without a single epoch of training."],
 ["torch.save(model.state_dict(), \"digits.pt\")", "new = TwoLayer(64, 32, 10)", "print(accuracy(new, Xte, yte))", "state = torch.load(\"digits.pt\")", "print(new.load_state_dict(state))", "print(accuracy(new, Xte, yte))"],
 ["0.117", "<All keys matched successfully>", "0.953"],
 [None, {"hl": [0]}, {"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3]}, {"hl": [4], "out": 2}, {"hl": [5], "out": 3}], ch="Save, and load", pre=IMP + CLS + DIG + SPLIT + ACC + LF + TR4 + LOOP4)
add("table", ["Step by step. Follow the values.",
 "After training, they live in the model, in memory.",
 "Torch dot save copies them into a file of about twelve kilobytes. Four bytes for each of the two thousand four hundred and ten numbers, plus the names.",
 "The new model starts with random values of its own.",
 "Load state dict overwrites them with the saved ones. From then on, the two models compute exactly the same outputs."],
 ch="Step by step", head="Step by step: where the values are", cols=["Moment", "Trained values are in"], widths=[5.6, 6.6],
 rows=[["After training", "model (in memory)"], ["After torch.save", "digits.pt (about 12 KB)"], ["New model built", "Not in it yet: random weights"], ["After load_state_dict", "The new model too"]])
tips(["Result: the loaded model scores 0.953 again", "Tip: save the state_dict, not the model object", "Tip: keep the class code with the file"],
 ["The result: the loaded model scores zero point nine five three again.",
  "A tip. Save the state dict, not the whole model object. It is the form that survives changes to your code.",
  "Another tip. Keep the code of the class together with the file. Without the class, the numbers can't be used."])
mistakes(["Loading into a model with different layer sizes", "Renaming layers after saving", "Loading files from sources you don't trust"],
 ["Three mistakes to avoid.", "First, loading into a model with different layer sizes. The shapes don't match, and Pie Torch stops.",
  "Second, renaming the layers in the class after saving. The keys in the file no longer match the names in the model.",
  "Third, loading model files from sources you don't trust. A model file can carry more than numbers. Only load files that you made, or that come from a source you trust."])
practice("You saved  TwoLayer(64, 32, 10).\nYou load it into  TwoLayer(64, 16, 10).\nWhat happens?",
 "An error: hidden.weight is [32, 64] in the file,\nbut [16, 64] in the new model.",
 ["Your turn.", "You saved a Two Layer model with sizes sixty-four, thirty-two, ten. You try to load the file into a Two Layer model with sizes sixty-four, sixteen, ten. What happens?", "Pause and think.",
  "An error: the shapes don't match.", "The file holds a hidden weight of thirty-two by sixty-four. The new model expects sixteen by sixty-four. A state dict only fits the architecture that it came from."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 3 together.", "We'll take Digit Net, the three layer network that ended Unit 2 at ten percent accuracy, and train it properly."],
 ch="Putting it all together: training DigitNet", tag="Putting it all together", color="#ffd166", title="Training DigitNet", sub="from 10% to 97% on unseen digits")
add("flow", ["Here is the plan.",
 "Load the digits, and split them into a training set and a test set.",
 "Build Digit Net, with a loss function and an optimizer.",
 "Train for five hundred epochs, and print the loss and the test accuracy along the way.",
 "Then evaluate, look at some predictions, and save the model."],
 ch="The plan", head="The plan", steps=["1. Data\nand split", "2. Model,\nloss, opt", "3. Train\n500 epochs", "4. Evaluate\nand save"], note="Every lesson of this unit, in one program", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: data and tools", ["Part one: the data, and the tools.",
 "The digits, as scaled tensors.",
 "The split: eighty percent for training, twenty for testing.",
 "And the accuracy function from lesson 4."],
 DIG + SPLIT + ACC, [],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6, 7]}, {"hl": [8, 9, 10, 11, 12]}], ch="Part 1: data and tools", pre=IMP, maxh=5.9)
code("The complete program, part 2: model, loss, optimizer", ["Part two: the three objects that every training run needs.",
 "The class Digit Net, exactly as in Unit 2: sixty-four, thirty-two, sixteen, ten, with a ray loo after each hidden layer.",
 "It returns logits.",
 "Fix the seed, and build the model.",
 "The loss: cross entropy.",
 "And the optimizer: S G D, with a learning rate of zero point five."],
 NET + BUILD, [],
 [None, {"hl": [0, 1, 2, 3, 4, 5, 6]}, {"hl": [7, 8]}, {"hl": [9, 10]}, {"hl": [11]}, {"hl": [12, 13]}], ch="Part 2: model, loss, optimizer", pre=IMP, maxh=5.9)
code("The complete program, part 3: training", ["Part three: the training loop.",
 "Five hundred epochs. Forward and loss, on the training set.",
 "Zero grad, backward, step.",
 "Every hundred epochs, print the epoch, the training loss, and the test accuracy.",
 "At the start: a loss of two point three one, and a test accuracy of zero point one two. The network from the end of Unit 2.",
 "After a hundred epochs: zero point two four, and ninety-two and a half percent.",
 "Then the loss keeps falling, to zero point zero one four. The test accuracy climbs more slowly, and ends at zero point nine six nine."],
 LOOP5 + ["    if epoch % 100 == 0 or epoch == 499:", "        print(epoch, round(loss.item(), 3),", "              accuracy(model, Xte, yte))"],
 ["0 2.306 0.117", "100 0.237 0.925", "200 0.074 0.958", "300 0.038 0.958", "400 0.022 0.964", "499 0.014 0.969"],
 [None, {"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6, 7]}, {"hl": [6, 7], "out": 1}, {"hl": [6, 7], "out": 2}, {"hl": [6, 7], "out": 6}], ch="Part 3: training", pre=IMP + DIG + SPLIT + ACC + NET + BUILD, **SIDE)
code("The complete program, part 4: evaluate and save", ["Part four: evaluate, and save.",
 "The training accuracy is one point zero. Every single training image is now read correctly.",
 "The logits for the test set, and the predicted digits.",
 "The first ten predictions: two, eight, two, six, six, seven, one, nine, eight, five.",
 "The true digits are exactly the same.",
 "Over the whole test set, eleven images out of three hundred and sixty are wrong.",
 "Finally, save the state dict, so that this network never has to be trained again."],
 ["print(accuracy(model, Xtr, ytr))", "with torch.no_grad():", "    logits = model(Xte)", "guess = logits.argmax(dim=1)", "print(guess[:10])", "print(yte[:10])", "wrong = (guess != yte).sum().item()", "print(wrong, \"wrong out of\", len(yte))", "torch.save(model.state_dict(), \"digitnet.pt\")"],
 ["1.0", "tensor([2, 8, 2, 6, 6, 7, 1, 9, 8, 5])", "tensor([2, 8, 2, 6, 6, 7, 1, 9, 8, 5])", "11 wrong out of 360"],
 [None, {"hl": [0], "out": 1}, {"hl": [1, 2, 3]}, {"hl": [4], "out": 2}, {"hl": [5], "out": 3}, {"hl": [6, 7], "out": 4}, {"hl": [8], "out": 4}], ch="Part 4: evaluate and save", pre=IMP + DIG + SPLIT + ACC + NET + BUILD + LOOP5, maxh=5.9)
add("table", ["Let's read this result carefully, because it sets up the rest of the course.",
 "The test accuracy is ninety-six point nine percent. The same architecture that guessed in Unit 2 now reads handwritten digits. The only thing that changed is the values of its parameters.",
 "The training accuracy is one hundred percent, and the training loss is still falling, while the test accuracy has almost stopped improving. That widening gap is overfitting, and Unit 5 deals with it.",
 "We also gave the network all the training images at once, five hundred times. That doesn't scale to large datasets.",
 "Unit 4 fixes that, with mini batches, better optimizers, and a closer look at the learning rate."],
 ch="Reading the result", head="Trained: what we have, what comes next", cols=["Observation", "Meaning"], widths=[5.0, 7.2],
 rows=[["Test accuracy 0.969", "It reads digits it never saw"], ["Train 1.000, test 0.969", "Some overfitting (Unit 5)"], ["All images in every step", "Does not scale (Unit 4)"]])
add("bullets", ["Here is Unit 3 in four lines.",
 "Cross entropy measures how wrong a classifier is, and takes logits.",
 "An optimizer updates every parameter: zero grad, backward, step.",
 "The training loop repeats forward, loss, and update, epoch after epoch.",
 "And you measure on a test set, and save the state dict."],
 ch="Unit 3 in four lines", head="Unit 3 in four lines",
 items=["Cross-entropy: the loss for classifiers", "Optimizer: zero_grad, backward, step", "The loop: forward, loss, update, repeat", "Measure on a test set; save the state_dict"])
practice("Put these five lines in the right order:\nloss.backward()     opt.step()\nopt.zero_grad()     logits = model(X)\nloss = loss_fn(logits, y)",
 "model(X),  loss_fn,  zero_grad,\nbackward,  step",
 ["One last question.", "Put these five lines of a training step in the right order: loss dot backward, opt dot step, opt dot zero grad, the forward pass, and the loss.", "Pause and think.",
  "Forward, loss, zero grad, backward, step.", "The forward pass comes first, because the loss needs the logits. The gradients are cleared before backward fills them in. And step comes last, because it uses those gradients."], a_at=3)
add("outro", ["That's Unit 3. You can choose a loss for a classifier, set up an optimizer, write the training loop, measure a network on a test set, and save it.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, Unit 4: batches, optimizers, and learning rates. You'll train on small batches with a Data Loader, meet the Adam optimizer, and learn how to choose a learning rate."], next="Next: Unit 4, Batches, Optimizers and Learning Rates")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix", "graph"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
