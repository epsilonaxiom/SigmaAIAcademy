from dl_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="dl_u2", course=COURSE, unit_no=2, unit="Building Neural Networks", units=UNITS,
 title="Deep Learning and Neural Networks, Unit 2: Building Neural Networks in PyTorch (nn.Module)",
 summary="Build your first real neural networks with PyTorch's building blocks. Learn how nn.Linear packages a whole layer of neurons with its weights and biases, why activation functions such as ReLU, sigmoid and tanh are what make a network more than one straight line, how nn.Sequential stacks layers into a network and how to count its parameters, how to write your own model as an nn.Module class with a forward method, and how softmax turns a network's raw scores (logits) into probabilities. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program that builds a three-layer network for handwritten digits and runs 1,797 images through it. Every program shown has been run, and its real output is on screen.",
 prev="Deep Learning and Neural Networks, Unit 1: Tensors and Automatic Differentiation", next="Deep Learning and Neural Networks, Unit 3: Training a Network",
 tags="neural networks, PyTorch tutorial, nn.Module, nn.Linear, nn.Sequential, activation functions, ReLU, sigmoid, tanh, softmax, logits, forward method, count parameters, hidden layers, deep learning course, deep learning for beginners, PyTorch for beginners, Sigma AI Academy",
 hashtags="#DeepLearning #PyTorch #NeuralNetworks",
 thumb=("DEEP LEARNING  ·  UNIT 2", "BUILDING", "NETWORKS", "layers, activations, nn.Module"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)
IMP = ["import torch", "from torch import nn"]
L1 = ["torch.manual_seed(0)", "layer = nn.Linear(3, 2)"]
AB = ["torch.manual_seed(0)", "a = nn.Linear(1, 4)", "b = nn.Linear(4, 1)", "xs = torch.tensor([[0.0], [1.0],", "                   [2.0], [3.0]])"]
SEQ = ["net = nn.Sequential(", "    nn.Linear(64, 32),", "    nn.ReLU(),", "    nn.Linear(32, 10))"]
CLS = ["class TwoLayer(nn.Module):", "    def __init__(self, n_in, n_hid, n_out):", "        super().__init__()", "        self.hidden = nn.Linear(n_in, n_hid)", "        self.out = nn.Linear(n_hid, n_out)", "    def forward(self, x):", "        h = torch.relu(self.hidden(x))", "        return self.out(h)"]
DIG = ["from sklearn.datasets import load_digits", "d = load_digits()", "X = torch.from_numpy(d.data).float() / 16", "y = torch.from_numpy(d.target)"]
NET = ["class DigitNet(nn.Module):", "    def __init__(self):", "        super().__init__()", "        self.layers = nn.Sequential(", "            nn.Linear(64, 32), nn.ReLU(),", "            nn.Linear(32, 16), nn.ReLU(),", "            nn.Linear(16, 10))", "    def forward(self, x):", "        return self.layers(x)"]
RUN = ["torch.manual_seed(0)", "model = DigitNet()", "with torch.no_grad():", "    logits = model(X)"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Deep Learning and Neural Networks, Unit 2: building neural networks.",
 "In Unit 1, you ran a layer by writing out its weight matrix yourself, and multiplying. That works for one layer. But a real network has many layers, and thousands of weights that all need to be created, stored, and handed to the training loop. Pie Torch has a set of building blocks for exactly this, and in this unit, you'll learn to use them.",
 "First, the layer as an object.",
 "Then activation functions, and why a network is useless without them.",
 "You'll stack layers into a network, and count its parameters.",
 "You'll write a model as a class of your own.",
 "And you'll turn a network's raw scores into probabilities.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 2: Building Neural Networks",
 topics=["1  Layers as objects", "2  Activation functions", "3  Stacking layers", "4  Your own model class", "5  Scores to probabilities"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Layers as Objects", "nn.Linear holds the weights for you",
 ["Lesson 1. Layers as objects.", "In Unit 1, a layer was a weight matrix, a bias vector, and one line of arithmetic. Pie Torch wraps all three into a single object."], "Lesson 1: Layers as objects")
add("table", ["The object is called n n dot Linear. The two letters n n stand for neural network, the part of Pie Torch that holds the building blocks.",
 "You give it two numbers: how many inputs each neuron receives, and how many neurons the layer has.",
 "It creates the weight matrix, with one row per neuron, and fills it with small random numbers.",
 "It creates the bias vector, with one entry per neuron.",
 "And it marks both with requires grad equals true, so autograd will track them. Everything you did by hand in Unit 1 happens in one line."],
 ch="nn.Linear", head="nn.Linear(inputs, neurons)", cols=["It creates", "Shape", "Filled with"], widths=[3.4, 4.6, 4.2],
 rows=[["weight", "[neurons, inputs]", "Small random values"], ["bias", "[neurons]", "Small random values"], ["Both", "requires_grad=True", "Ready for training"]])
add("bullets", ["Why random numbers, and not zeros?",
 "If every weight started at zero, every neuron in a layer would compute exactly the same thing.",
 "They would receive exactly the same gradient, and stay identical for ever. A layer of thirty-two neurons would behave like a single one.",
 "Random starting values break that symmetry. Each neuron starts somewhere different, and learns something different.",
 "It also means that two runs of the same program give different results, unless you fix the seed. In this course, we always fix it."],
 ch="Why random?", head="Why the weights start random",
 items=["All zeros: every neuron computes the same", "Same gradients: they stay identical", "Random values break the symmetry", "Fix the seed to repeat a run"])
add("flow", ["A layer object is used like a function.",
 "You build it once, giving it the two sizes.",
 "Then you call it on a batch of inputs, with the usual brackets.",
 "It computes X at W dot T, plus the bias, and returns the outputs. The rows of the input are the examples of the batch. The columns must equal the number of inputs you gave when you built the layer."],
 ch="Using a layer", head="Build once, call many times", steps=["nn.Linear\n(3, 2)", "out =\nlayer(X)", "X @ W.T + bias"], note="Input [batch, 3]  gives output [batch, 2]", at=[1, 2, 3, 3])
worked(1, "one nn.Linear layer", "Build a layer with 3 inputs and 2 neurons.\nInspect its weights and bias.\nRun one example through it.\nHow many parameters does it have?", "nn.Linear, shapes, parameters()",
 ["Let's work through an example. We'll build a layer with three inputs and two neurons, and inspect its weights and bias.",
  "Then we'll run one example through it, and count its parameters."])
code("Building the layer", ["Here is the program.",
 "Two imports: torch, and n n from torch.",
 "Fix the seed, and build the layer: three inputs, two neurons.",
 "The weight has the shape two, three: two neurons, each with three weights. The bias has the shape two.",
 "And the weight already requires a gradient. You didn't have to ask."],
 IMP + L1 + ["print(layer.weight.shape, layer.bias.shape)", "print(layer.weight.requires_grad)"],
 ["torch.Size([2, 3]) torch.Size([2])", "True"],
 [None, {"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4], "out": 1}, {"hl": [5], "out": 2}], ch="Building the layer")
code("Calling the layer", ["Now let's use it.",
 "One example with three features. Notice the double brackets: this is a batch with one row. Layers always expect a batch.",
 "Call the layer on it.",
 "The output has the shape one, two: one example, and two neuron outputs.",
 "Here they are: minus one point four seven, and minus zero point two eight. These numbers mean nothing yet. They come from random weights.",
 "To count the parameters, loop over layer dot parameters, and add up the number of elements in each. Six weights plus two biases: eight."],
 ["x = torch.tensor([[2.0, 3.0, 5.0]])", "out = layer(x)", "print(out.shape)", "print(out.detach())", "n = sum(p.numel()", "        for p in layer.parameters())", "print(n)"],
 ["torch.Size([1, 2])", "tensor([[-1.4669, -0.2850]])", "8"],
 [None, {"hl": [0]}, {"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4, 5, 6], "out": 3}], ch="Calling the layer", pre=IMP + L1)
add("table", ["Step by step. The parameter count of any linear layer follows one formula.",
 "Weights: the number of inputs times the number of neurons. Three times two is six.",
 "Biases: one per neuron. Two.",
 "Together: eight. That matches the program.",
 "Try it on a bigger layer: sixty-four inputs, and thirty-two neurons. Two thousand and forty-eight weights, plus thirty-two biases, makes two thousand and eighty. You'll see that number again in lesson 3."],
 ch="Step by step", head="Step by step: counting parameters", cols=["Layer", "Weights", "Biases", "Total"], widths=[4.0, 3.4, 2.2, 2.6],
 rows=[["nn.Linear(3, 2)", "3 x 2 = 6", "2", "8"], ["nn.Linear(64, 32)", "64 x 32 = 2,048", "32", "2,080"]])
tips(["Result: weight [2, 3], bias [2], 8 parameters", "Tip: parameters = inputs x neurons + neurons", "Tip: a layer expects a batch, even of one row"],
 ["The result: a weight of shape two, three, a bias of shape two, and eight parameters.",
  "A tip. The number of parameters is inputs times neurons, plus neurons.",
  "Another tip. A layer expects a batch, even when the batch has only one row."])
mistakes(["Swapping the two sizes in nn.Linear", "Passing a batch with the wrong number of columns", "Expecting the same output without a seed"],
 ["Three mistakes to avoid.", "First, swapping the two sizes. Inputs come first, then neurons.",
  "Second, passing a batch with the wrong number of columns. Pie Torch stops with a shape error.",
  "Third, expecting the same output on every run without fixing the seed."])
practice("layer = nn.Linear(10, 4)\nWhat is the shape of layer.weight?\nHow many parameters in total?",
 "weight: [4, 10].  Parameters: 10 x 4 + 4 = 44.",
 ["Your turn.", "A layer is built with n n dot Linear, ten, four. What is the shape of its weight? And how many parameters does it have in total?", "Pause and think.",
  "Four, ten. And forty-four parameters.", "One row per neuron, so four rows of ten weights: forty weights. Plus four biases makes forty-four."], a_at=3)

# ---------------- Lesson 2
section(2, "Activation Functions", "what makes a network more than a line",
 ["Lesson 2. Activation functions.", "Between two layers, a network always applies a simple function to every number. It looks like a detail. It is the most important design decision in the whole network."], "Lesson 2: Activation functions")
add("bullets", ["Here is the problem that activations solve.",
 "A linear layer multiplies and adds. Its output is a straight line function of its input.",
 "Feed that into a second linear layer, and you multiply and add again. A straight line of a straight line is still a straight line.",
 "So two linear layers, or ten, or a hundred, can only do what a single layer can do. All the extra weights buy nothing.",
 "An activation function bends the line between the layers. That bend is what allows a deep network to represent curves, corners, and complicated boundaries."],
 ch="The problem", head="Without activations, depth is wasted",
 items=["One linear layer: a straight-line function", "Two linear layers: still a straight line", "A hundred layers: still one layer's power", "An activation bends the line in between"])
plot("Three activation functions", ["Here are the three you will meet most often.",
 "Ray loo: zero for negative inputs, and the input itself for positive ones. It is the default choice for hidden layers, because it is cheap, and its gradient doesn't fade for positive values.",
 "Sigmoid: an S shaped curve from zero to one. You know it from logistic regression. It turns a score into a probability.",
 "And tan h: the same S shape, but from minus one to one, centred on zero. You'll meet it again with sequence models, in Unit 7."],
 xr=[-4, 4, 1], yr=[-1, 3, 1], xl=6.6, yl=4.6, xlabel="input", ylabel="output",
 curves=[dict(f="np.maximum(0,x)", col=0, dom=[-4, 3], label="ReLU"), dict(f="1/(1+np.exp(-x))", col=1, label="sigmoid"), dict(f="np.tanh(x)", col=2, label="tanh")],
 steps=[None, {"curves": [0]}, {"curves": [1]}, {"curves": [2]}])
add("table", ["Here is the same information as a table.",
 "Ray loo: outputs from zero upwards. Use it between hidden layers.",
 "Sigmoid: outputs between zero and one. Use it on the final output of a yes or no model.",
 "Tan h: outputs between minus one and one. Used inside some sequence models.",
 "In Pie Torch, each exists as a function, such as torch dot ray loo, and as a layer object, such as n n dot Ray loo. They compute exactly the same thing. The object form is convenient when you stack layers, as you'll see in lesson 3."],
 ch="When to use which", head="When to use which", cols=["Function", "Output range", "Typical use"], widths=[2.8, 3.6, 5.8],
 rows=[["ReLU", "0 and up", "Between hidden layers"], ["sigmoid", "0 to 1", "Final output: yes / no"], ["tanh", "-1 to 1", "Inside sequence models"]])
worked(2, "is the network still a line?", "Two layers:  1 input, 4 hidden neurons,\n1 output.  Feed in x = 0, 1, 2, 3.\nCompare the outputs without and with\na ReLU between the layers.", "equal steps mean a straight line",
 ["Let's work through an example. A tiny network has one input, four hidden neurons, and one output.",
  "We feed in zero, one, two, and three, and compare the outputs without, and with, a ray loo between the layers. If the output rises by the same amount each time, the network is a straight line."])
code("Three activations", ["First, the three functions on three numbers.",
 "The inputs are minus two, zero, and two.",
 "Ray loo replaces the negative value with zero, and keeps the two.",
 "Sigmoid squeezes everything between zero and one: zero point one two, one half, and zero point eight eight. An input of zero always maps to exactly one half.",
 "And tan h squeezes everything between minus one and one: minus zero point nine six, zero, and zero point nine six. It is symmetric around zero."],
 ["z = torch.tensor([-2.0, 0.0, 2.0])", "print(torch.relu(z))", "s = torch.sigmoid(z)", "print(s.round(decimals=2))", "t = torch.tanh(z)", "print(t.round(decimals=2))"],
 ["tensor([0., 0., 2.])", "tensor([0.1200, 0.5000, 0.8800])", "tensor([-0.9600,  0.0000,  0.9600])"],
 [None, {"hl": [0]}, {"hl": [1], "out": 1}, {"hl": [2, 3], "out": 2}, {"hl": [4, 5], "out": 3}], ch="Three activations", pre=IMP)
code("With and without ReLU", ["Now the experiment.",
 "Two layers: one input to four neurons, and four neurons to one output.",
 "Four inputs: zero, one, two, three.",
 "Y one sends them through both layers, with nothing in between.",
 "Y two applies ray loo after the first layer.",
 "Print the steps between neighbouring outputs. Without an activation, every step is zero point two six eight. Equal steps: a straight line, in spite of the two layers and thirteen parameters.",
 "With ray loo, the steps are zero point one four, zero point zero eight, and zero point zero seven. They differ. The network has bent."],
 AB + ["with torch.no_grad():", "    y1 = b(a(xs)).flatten()", "    y2 = b(torch.relu(a(xs))).flatten()", "print((y1[1:] - y1[:-1]).round(decimals=3))", "print((y2[1:] - y2[:-1]).round(decimals=3))"],
 ["tensor([0.2680, 0.2680, 0.2680])", "tensor([0.1430, 0.0770, 0.0710])"],
 [None, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [6]}, {"hl": [7]}, {"hl": [8], "out": 1}, {"hl": [9], "out": 2}], ch="With and without ReLU", pre=IMP)
add("table", ["Step by step. Why does ray loo bend the line?",
 "Each hidden neuron computes its own straight line in x.",
 "Ray loo cuts each of those lines off at zero. So each neuron contributes a line with one corner, and the corners sit at different values of x.",
 "The output layer adds the four cornered lines together. The sum is a line made of several straight pieces, with a different slope in each piece.",
 "With more neurons, there are more pieces, and the pieces can approximate any smooth curve. That is the whole trick behind a neural network."],
 ch="Step by step", head="Step by step: how ReLU bends the line", cols=["Stage", "Shape of the function"], widths=[4.6, 7.6],
 rows=[["Hidden neuron", "A straight line in x"], ["After ReLU", "A line with one corner"], ["Output: a weighted sum", "Several straight pieces"], ["More neurons", "More pieces: closer to any curve"]])
tips(["Result: equal steps without ReLU, unequal with", "Tip: use ReLU between hidden layers by default", "Tip: no activation after the last layer (lesson 5)"],
 ["The result: equal steps without ray loo, and unequal steps with it.",
  "A tip. Use ray loo between hidden layers by default.",
  "Another tip. Don't put an activation after the last layer. Lesson 5 explains what goes there instead."])
mistakes(["Stacking linear layers with nothing between", "Putting ReLU on the final output", "Using sigmoid in every hidden layer"],
 ["Three mistakes to avoid.", "First, stacking linear layers with nothing in between.",
  "Second, putting ray loo on the final output. The network could then never produce a negative score.",
  "Third, using sigmoid in every hidden layer of a deep network. Its curve is almost flat at both ends, so the gradients fade, and training slows to a crawl."])
practice("What does ReLU return for\n-3,  0,  and 2.5 ?",
 "0,  0,  and 2.5",
 ["Your turn.", "What does ray loo return for minus three, for zero, and for two point five?", "Pause and think.",
  "Zero, zero, and two point five.", "Negative inputs become zero. Zero stays zero. And positive inputs pass through unchanged."], a_at=3)

# ---------------- Lesson 3
section(3, "Stacking Layers", "nn.Sequential, and counting parameters",
 ["Lesson 3. Stacking layers.", "A network is a list of layers, where the output of each one is the input of the next. Pie Torch has a container for exactly that."], "Lesson 3: Stacking layers")
add("flow", ["The container is called n n dot Sequential.",
 "You give it the layers, in order.",
 "When you call it on a batch, it passes the batch through the first layer,",
 "hands the result to the second,",
 "and so on, to the end. Here, sixty-four inputs go into thirty-two hidden neurons, through a ray loo, and into ten output neurons: one for each digit."],
 ch="nn.Sequential", head="nn.Sequential: layers in a row", steps=["Input\n64", "Linear\n64 to 32", "ReLU", "Linear\n32 to 10"], note="The output of each layer feeds the next", at=[1, 2, 3, 4, 4])
add("bullets", ["One rule decides whether a stack of layers fits together.",
 "The number of neurons in one layer must equal the number of inputs of the next.",
 "Thirty-two neurons, then a layer that expects thirty-two inputs. They match.",
 "Activation layers don't change the shape, so you can ignore them when you check.",
 "The first size is fixed by your data: sixty-four pixels. The last is fixed by your task: ten digits. Everything in between, the hidden sizes, is your choice."],
 ch="The matching rule", head="The rule: sizes must chain",
 items=["Neurons of one layer = inputs of the next", "64 to 32, then 32 to 10: they match", "Activations don't change the shape", "First size: the data. Last size: the task."])
add("table", ["How many hidden layers, and how wide? There is no formula, but there are sensible habits.",
 "More neurons in a layer, more width, lets that layer detect more patterns at once.",
 "More layers, more depth, lets the network build patterns out of patterns: strokes from pixels, and digits from strokes.",
 "Both add parameters, and with them, the risk of overfitting that you studied in Machine Learning Foundations, Unit 5.",
 "So start small. One or two hidden layers, with widths somewhere between the input size and the output size, is a good first attempt for a table of data like ours. Then let a validation score tell you whether more is needed."],
 ch="Width and depth", head="How wide? How deep?", cols=["Choice", "Effect"], widths=[4.0, 8.2],
 rows=[["More width", "More patterns per layer"], ["More depth", "Patterns built from patterns"], ["Both", "More parameters, more overfitting risk"], ["First attempt", "1 or 2 hidden layers, moderate width"]])
worked(3, "a network for the digits", "Build the network  64 - 32 - 10\nwith nn.Sequential.\nList its parameters, and count them.\nThen run a batch of 5 through it.", "named_parameters, numel",
 ["Let's work through an example. We'll build the network sixty-four, thirty-two, ten, with n n dot Sequential.",
  "We'll list its parameters, and count them. Then we'll run a batch of five through it."])
code("Building and inspecting", ["Here is the network.",
 "Three items, in order: a linear layer, a ray loo, and a second linear layer.",
 "Named parameters gives every parameter tensor with its name. Print the name, the shape, and the number of entries.",
 "Layer zero has a weight of thirty-two by sixty-four, which is two thousand and forty-eight numbers, and thirty-two biases.",
 "Layer one is the ray loo. It has no parameters, so it doesn't appear. Layer two has three hundred and twenty weights, and ten biases."],
 SEQ + ["for name, p in net.named_parameters():", "    print(name, tuple(p.shape), p.numel())"],
 ["0.weight (32, 64) 2048", "0.bias (32,) 32", "2.weight (10, 32) 320", "2.bias (10,) 10"],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4, 5]}, {"hl": [5], "out": 2}, {"hl": [5], "out": 4}], ch="Building and inspecting", pre=IMP + ["torch.manual_seed(0)"])
code("Counting, and a forward pass", ["Now the total, and a test run.",
 "Add up the entries of all the parameters.",
 "Two thousand four hundred and ten.",
 "Make a batch of five random inputs, with sixty-four features each, and call the network on it.",
 "The output has the shape five, ten. Five examples in, and ten scores for each one out. The shapes chain correctly."],
 ["total = sum(p.numel()", "            for p in net.parameters())", "print(total)", "X = torch.rand(5, 64)", "print(net(X).shape)"],
 ["2410", "torch.Size([5, 10])"],
 [None, {"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [3, 4]}, {"hl": [4], "out": 2}], ch="Counting, and a forward pass", pre=IMP + ["torch.manual_seed(0)"] + SEQ)
add("table", ["Step by step. Check the count with the formula from lesson 1.",
 "First layer: sixty-four times thirty-two, plus thirty-two. Two thousand and eighty.",
 "The ray loo: nothing.",
 "Second layer: thirty-two times ten, plus ten. Three hundred and thirty.",
 "Together: two thousand four hundred and ten. Notice where the parameters are. Most of them sit in the first layer, because it is connected to the sixty-four inputs. That is typical: wide inputs make the first layer the heaviest."],
 ch="Step by step", head="Step by step: 2,410 parameters", cols=["Layer", "Working", "Parameters"], widths=[4.2, 5.0, 3.0],
 rows=[["Linear 64 to 32", "64 x 32 + 32", "2,080"], ["ReLU", "none", "0"], ["Linear 32 to 10", "32 x 10 + 10", "330"], ["Total", "", "2,410"]])
tips(["Result: 2,410 parameters, output shape [5, 10]", "Tip: test a new network with one random batch", "Tip: count the parameters before you train"],
 ["The result: two thousand four hundred and ten parameters, and an output of shape five, ten.",
  "A tip. Test every new network with one random batch. If the shapes are wrong, you find out in a second.",
  "Another tip. Count the parameters before you train. A model with far more parameters than training examples will need the regularization of Unit 5."])
mistakes(["Layer sizes that do not chain", "Forgetting the activations between layers", "Counting ReLU as a layer with weights"],
 ["Three mistakes to avoid.", "First, layer sizes that don't chain.",
  "Second, forgetting the activations between the layers. The code still runs, and the network silently becomes a single linear layer.",
  "Third, counting ray loo as a layer with weights. It has none."])
practice("nn.Sequential(\n    nn.Linear(20, 8), nn.ReLU(),\n    nn.Linear(8, 3))\nHow many parameters?",
 "20 x 8 + 8 = 168,   8 x 3 + 3 = 27.\nTotal: 195.",
 ["Your turn.", "A network has a linear layer from twenty to eight, a ray loo, and a linear layer from eight to three. How many parameters does it have?", "Pause and think.",
  "One hundred and ninety-five.", "The first layer has a hundred and sixty weights and eight biases: one hundred and sixty-eight. The second has twenty-four weights and three biases: twenty-seven. Together, one hundred and ninety-five."], a_at=3)

# ---------------- Lesson 4
section(4, "Your Own Model Class", "nn.Module, __init__ and forward",
 ["Lesson 4. Your own model class.", "Sequential is fine for a plain stack. But most real models are written as a class. It is the standard form, and every Pie Torch project you'll ever read uses it."], "Lesson 4: Your own model class")
add("table", ["A model class has a fixed pattern, with two methods. You know classes from Python Programming for A I.",
 "The class inherits from n n dot Module. That base class does the bookkeeping: it finds all the parameters, and much more.",
 "In the init method, you create the layers, and store them on self. The first line must call super init, so that the bookkeeping is set up.",
 "In the forward method, you describe how an input travels through those layers.",
 "So init says what the model has, and forward says what the model does."],
 ch="The pattern", head="The pattern of a model class", cols=["Part", "What you write there"], widths=[4.4, 7.8],
 rows=[["class Name(nn.Module)", "Inherit the bookkeeping"], ["__init__", "Create the layers, store them on self"], ["super().__init__()", "Always the first line of __init__"], ["forward(self, x)", "How x flows through the layers"]])
add("bullets", ["Two things about this pattern surprise beginners.",
 "First, you never call forward yourself. You call the model like a function, model of x, and Pie Torch runs forward for you, along with some extra housekeeping.",
 "Second, you never list the parameters. Any layer that you store on self is registered automatically. Model dot parameters finds them all.",
 "And why bother with a class at all? Because forward is ordinary Python. You can add a skip connection, reuse a layer twice, or branch on a condition. Sequential can't do any of that."],
 ch="Two surprises", head="Two things to know",
 items=["Call model(x), never model.forward(x)", "Layers stored on self are registered", "model.parameters() finds them all", "forward is ordinary Python: full freedom"])
add("table", ["So when do you use which form?",
 "Sequential is perfect when the data flows straight through, one layer after another, and you want the shortest code.",
 "A class is needed as soon as the flow isn't a straight line: two inputs, a branch, a layer used twice.",
 "In practice, most people write a class, and use small Sequential blocks inside it. You'll see that combination in the capstone."],
 ch="Sequential or class?", head="Sequential, or a class?", cols=["Form", "Best for"], widths=[4.0, 8.2],
 rows=[["nn.Sequential", "A straight stack, short code"], ["A class", "Any flow: branches, reuse, conditions"], ["Both together", "A class with Sequential blocks inside"]])
worked(4, "the same network, as a class", "Write the network  64 - 32 - 10  as a class\nwith an __init__ and a forward method.\nCheck: same parameter count as before?", "class TwoLayer(nn.Module)",
 ["Let's work through an example. We'll write the same network, sixty-four, thirty-two, ten, as a class with an init and a forward method.",
  "Then we'll check that it has the same number of parameters as before."])
code("The class", ["Here is the class.",
 "It is called Two Layer, and inherits from n n dot Module.",
 "Init takes three sizes, so the same class can build networks of any width.",
 "Super init comes first.",
 "Then the two layers, stored on self, under names that we choose: hidden, and out.",
 "Forward takes a batch. It applies the hidden layer and a ray loo, and returns the result of the output layer. Nothing is printed, because a class definition only describes the model. It doesn't build one."],
 CLS, [],
 [None, {"hl": [0]}, {"hl": [1]}, {"hl": [2]}, {"hl": [3, 4]}, {"hl": [5, 6, 7]}], ch="The class", pre=IMP)
code("Using the class", ["Now let's build a model from the class.",
 "Fix the seed, and create the model with our three sizes. This line runs init.",
 "List the parameters. The names are now the ones we chose: hidden dot weight, and so on.",
 "The total is two thousand four hundred and ten. The same as the Sequential version.",
 "Call the model on five random inputs. This runs forward.",
 "The output has the shape five, ten. It is the same network, written in the standard form."],
 ["torch.manual_seed(0)", "model = TwoLayer(64, 32, 10)", "for name, p in model.named_parameters():", "    print(name, p.numel())", "total = sum(p.numel()", "            for p in model.parameters())", "print(total)", "X = torch.rand(5, 64)", "print(model(X).shape)"],
 ["hidden.weight 2048", "hidden.bias 32", "out.weight 320", "out.bias 10", "2410", "torch.Size([5, 10])"],
 [None, {"hl": [0, 1]}, {"hl": [2, 3], "out": 4}, {"hl": [4, 5, 6], "out": 5}, {"hl": [7, 8]}, {"hl": [8], "out": 6}], ch="Using the class", pre=IMP + CLS, **SIDE)
add("table", ["Step by step. Follow one call through the class.",
 "Model of X starts forward, with X of shape five, sixty-four.",
 "Self dot hidden turns it into five, thirty-two.",
 "Ray loo keeps the shape, and removes the negative values.",
 "Self dot out turns it into five, ten, and that is returned.",
 "When you read someone else's model, read it in this order: init first, to see the parts. Then forward, to see how they are connected."],
 ch="Step by step", head="Step by step: one call to model(X)", cols=["Line in forward", "Shape after it"], widths=[7.0, 5.2],
 rows=[["x arrives", "[5, 64]"], ["self.hidden(x)", "[5, 32]"], ["torch.relu(...)", "[5, 32]"], ["self.out(h)", "[5, 10]"]])
tips(["Result: the same 2,410 parameters, as a class", "Tip: __init__ = the parts, forward = the wiring", "Tip: give layers names that say what they do"],
 ["The result: the same two thousand four hundred and ten parameters, as a class.",
  "A tip. Init holds the parts, and forward connects them.",
  "Another tip. Give your layers names that say what they do. Those names appear in every listing, and in every saved model."])
mistakes(["Forgetting super().__init__()", "Creating layers inside forward", "Calling model.forward(x) directly"],
 ["Three mistakes to avoid.", "First, forgetting super init. Pie Torch stops with an error as soon as you store the first layer.",
  "Second, creating layers inside forward. They would be rebuilt, with new random weights, on every call, and nothing could ever be learned.",
  "Third, calling forward directly. Call the model."])
practice("In which method do you write\nself.fc = nn.Linear(8, 4) ?\nAnd where do you write  self.fc(x) ?",
 "Create it in __init__.\nUse it in forward.",
 ["Your turn.", "In which method do you write self dot f c equals n n dot Linear, eight, four? And where do you write self dot f c of x?", "Pause and think.",
  "Create it in init, and use it in forward.", "Init runs once, when the model is built, so the layer and its weights are created once. Forward runs on every batch, and uses the layer that already exists."], a_at=3)

# ---------------- Lesson 5
section(5, "From Scores to Probabilities", "logits and softmax",
 ["Lesson 5. From scores to probabilities.", "Our network ends with ten numbers for each image. What do they mean?"], "Lesson 5: Scores to probabilities")
add("bullets", ["The raw outputs of the last layer are called logits.",
 "A logit is a score. It can be any number: positive, negative, large, or small.",
 "A higher logit means that the network favours that class more.",
 "But logits aren't probabilities. They don't lie between zero and one, and they don't add up to one.",
 "To say the network is ninety percent sure, we need one more step. For many classes, that step is called soft max. You met it briefly in Machine Learning Foundations, Unit 3."],
 ch="Logits", head="Logits: the raw scores",
 items=["The outputs of the last layer", "Any number, positive or negative", "Higher means: this class is favoured", "Not probabilities yet"])
add("flow", ["Soft max works in two steps.",
 "Start from the logits.",
 "Raise e to the power of each one. That makes every value positive, and stretches the gaps: a larger logit grows much faster than a smaller one.",
 "Then divide each value by the total. Now they add up to one.",
 "The results are probabilities. The largest logit always gets the largest probability, so the order never changes."],
 ch="Softmax", head="Softmax in two steps", steps=["Logits", "e to the\npower of each", "Divide by\nthe total", "Probabilities"], note="Positive, and they add up to 1", at=[1, 2, 3, 4, 4])
worked(5, "softmax by hand and in code", "A network gives the logits  2.0,  1.0,  0.1\nfor three classes.\nTurn them into probabilities.\nWhich class does it predict?", "torch.softmax, argmax",
 ["Let's work through an example. A network gives the logits two, one, and zero point one, for three classes.",
  "We'll turn them into probabilities, and read off the prediction."])
code("Softmax in PyTorch", ["Here is the program.",
 "The three logits.",
 "Torch dot soft max, along dimension zero, the only dimension this tensor has.",
 "The probabilities are zero point six six, zero point two four, and zero point one.",
 "They add up to one.",
 "And arg max gives the position of the largest: class zero. Notice that arg max of the logits would give the same answer. Soft max changes the scale, not the order."],
 ["logits = torch.tensor([2.0, 1.0, 0.1])", "p = torch.softmax(logits, dim=0)", "print(p.round(decimals=3))", "print(round(p.sum().item(), 3))", "print(p.argmax().item())"],
 ["tensor([0.6590, 0.2420, 0.0990])", "1.0", "0"],
 [None, {"hl": [0]}, {"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3}], ch="Softmax in PyTorch", pre=IMP)
add("table", ["Step by step. Let's do it by hand.",
 "E to the power of two is seven point three nine. E to the power of one is two point seven two. E to the power of zero point one is one point one one.",
 "The total is eleven point two one.",
 "Seven point three nine, divided by eleven point two one, is zero point six six.",
 "Two point seven two gives zero point two four. And one point one one gives zero point one. The same three numbers as the program."],
 ch="Step by step", head="Step by step: softmax by hand", cols=["Logit", "e to that power", "Divided by 11.21"], widths=[3.0, 4.6, 4.6],
 rows=[["2.0", "7.39", "0.659"], ["1.0", "2.72", "0.242"], ["0.1", "1.11", "0.099"], ["Total", "11.21", "1.000"]])
add("table", ["One practical point, before the mistakes. Where does soft max go in your model?",
 "Not inside it. The model's forward method should return the logits.",
 "The reason comes in Unit 3: the loss function that trains a classifier takes logits, and applies soft max internally, in a way that is more accurate numerically.",
 "So you only apply soft max yourself when you want to show probabilities to a person.",
 "And for a plain prediction, you don't need it at all. Arg max of the logits is enough."],
 ch="Where softmax goes", head="Where does softmax go?", cols=["You want", "Use"], widths=[5.0, 7.2],
 rows=[["To train", "The logits (the loss does the rest)"], ["To show probabilities", "torch.softmax(logits, dim=1)"], ["Just the prediction", "logits.argmax(dim=1)"]])
tips(["Result: 0.659, 0.242, 0.099; prediction: class 0", "Tip: a model returns logits, not probabilities", "Tip: for a batch, use dim=1 (across the classes)"],
 ["The result: zero point six six, zero point two four, and zero point one. The prediction is class zero.",
  "A tip. A model returns logits, not probabilities.",
  "Another tip. For a batch, use dimension one, so that each row, each example, adds up to one."])
mistakes(["Reading logits as probabilities", "Softmax along the wrong dimension", "Adding softmax inside the model before the loss"],
 ["Three mistakes to avoid.", "First, reading logits as probabilities.",
  "Second, soft max along the wrong dimension. With dimension zero on a batch, each column adds up to one, across different examples, which is meaningless.",
  "Third, adding soft max inside the model, and then using a loss that applies it again."])
practice("Logits for three classes:  1.0,  1.0,  1.0\nWhat are the softmax probabilities?",
 "0.333 each: equal scores, equal probabilities.",
 ["Your turn.", "The logits for three classes are one, one, and one. What are the soft max probabilities?", "Pause and think.",
  "One third each.", "Equal scores give equal values after the exponential, so each one is a third of the total. The network has no preference. It would be the same for three zeros, or three hundreds."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 2 together.", "We'll build a complete network for the handwritten digits from Unit 1, and send every image through it."],
 ch="Putting it all together: a network for digits", tag="Putting it all together", color="#ffd166", title="A Network for the Digits", sub="three layers, 2,778 parameters")
add("flow", ["Here is the plan.",
 "Load the digits as tensors, as in Unit 1.",
 "Define the model as a class, with three linear layers: sixty-four to thirty-two, thirty-two to sixteen, and sixteen to ten.",
 "Count its parameters.",
 "Then run all one thousand seven hundred and ninety-seven images through it, turn the logits into probabilities, and measure the accuracy. The weights are random, so don't expect much. That is the point of this experiment."],
 ch="The plan", head="The plan", steps=["1. Digits\nas tensors", "2. Model:\n64-32-16-10", "3. Count\nparameters", "4. Forward:\n1,797 images"], note="Untrained: random weights", at=[1, 2, 3, 4, 4])
add("flow", ["Here is the architecture as a picture.",
 "Sixty-four pixel values enter.",
 "The first hidden layer has thirty-two neurons. Each one looks at all sixty-four pixels.",
 "The second hidden layer has sixteen neurons. Each one combines the thirty-two outputs of the layer before.",
 "And the output layer has ten neurons, one per digit. The layers narrow step by step, squeezing sixty-four pixels down to ten scores. A ray loo sits after each hidden layer."],
 ch="The architecture", head="The architecture: 64 - 32 - 16 - 10", steps=["Input\n64 pixels", "Hidden 1\n32 neurons", "Hidden 2\n16 neurons", "Output\n10 logits"], note="ReLU after each hidden layer", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: data and model", ["Part one: the data, and the model.",
 "The digits, converted and scaled, in four lines.",
 "The class Digit Net.",
 "Inside init, a Sequential holds the stack: linear, ray loo, linear, ray loo, linear. You can combine the two styles freely.",
 "No activation after the last layer. It returns logits.",
 "And forward simply passes the batch to the stack."],
 DIG + NET, [],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6]}, {"hl": [7, 8, 9]}, {"hl": [10]}, {"hl": [11, 12]}], ch="Part 1: data and model", pre=IMP)
code("The complete program, part 2: build and count", ["Part two: build, and count.",
 "Fix the seed, and create the model.",
 "Count the parameters: two thousand seven hundred and seventy-eight.",
 "Now the forward pass, on the whole dataset at once. No grad, because we are only looking, not training.",
 "The logits have the shape one thousand seven hundred and ninety-seven, ten. Ten scores for every image, from a single call."],
 RUN[:2] + ["n = sum(p.numel()", "        for p in model.parameters())", "print(n)"] + RUN[2:] + ["print(logits.shape)"],
 ["2778", "torch.Size([1797, 10])"],
 [None, {"hl": [0, 1]}, {"hl": [2, 3, 4], "out": 1}, {"hl": [5, 6]}, {"hl": [7], "out": 2}], ch="Part 2: build and count", pre=IMP + DIG + NET)
code("The complete program, part 3: predictions", ["Part three: the predictions.",
 "Soft max along dimension one turns each row of logits into ten probabilities.",
 "For the first image, the smallest probability is zero point zero eight, and the largest is zero point one two. All ten are close to one tenth. The network is saying: I have no idea.",
 "Arg max picks a digit for each image.",
 "For the first eight images, it answers nine almost every time. The true digits are zero to seven.",
 "And the accuracy over all the images is zero point zero nine eight. One in ten: exactly what guessing gives."],
 ["probs = torch.softmax(logits, dim=1)", "lo, hi = probs[0].min(), probs[0].max()", "print(round(lo.item(), 2),", "      round(hi.item(), 2))", "guess = probs.argmax(dim=1)", "print(guess[:8])", "print(y[:8])", "acc = (guess == y).float().mean()", "print(round(acc.item(), 3))"],
 ["0.08 0.12", "tensor([9, 9, 9, 9, 9, 9, 9, 8])", "tensor([0, 1, 2, 3, 4, 5, 6, 7])", "0.098"],
 [None, {"hl": [0]}, {"hl": [1, 2, 3], "out": 1}, {"hl": [4]}, {"hl": [5, 6], "out": 3}, {"hl": [7, 8], "out": 4}], ch="Part 3: predictions", pre=IMP + DIG + NET + RUN, maxh=5.9)
add("table", ["Let's read this result carefully, because it sets up the next unit.",
 "The architecture is complete. The shapes chain, the parameters are registered, and the forward pass runs.",
 "But the two thousand seven hundred and seventy-eight parameters are random, so the output is noise. Ten percent accuracy on ten classes is the baseline, in the sense of Machine Learning Foundations.",
 "What is missing is training: a loss that measures how wrong those probabilities are, and the loop from Unit 1 that adjusts every parameter to reduce it.",
 "That is Unit 3. The same network will go from ten percent to well above ninety."],
 ch="Reading the result", head="Built, but not trained", cols=["Part", "Status"], widths=[4.6, 7.6],
 rows=[["Architecture", "Done: 64 - 32 - 16 - 10"], ["Parameters", "2,778, all random"], ["Accuracy", "0.098: the same as guessing"], ["Missing", "A loss, and the training loop (Unit 3)"]])
add("bullets", ["Here is Unit 2 in four lines.",
 "N n dot Linear is a layer with its weights and biases.",
 "Activations between the layers make depth worth having.",
 "A model is a class: init creates the layers, and forward connects them.",
 "And the model returns logits. Soft max turns them into probabilities."],
 ch="Unit 2 in four lines", head="Unit 2 in four lines",
 items=["nn.Linear: a layer with weights and biases", "Activations make depth worth having", "__init__ creates layers, forward connects them", "Models return logits; softmax gives probabilities"])
practice("In DigitNet, both nn.ReLU() are removed.\nDoes the parameter count change?\nDoes the network's power change?",
 "The count stays 2,778.\nThe power drops to that of one linear layer.",
 ["One last question.", "In Digit Net, both ray loo layers are removed. Does the number of parameters change? And does the power of the network change?", "Pause and think.",
  "The count stays the same, but the power collapses.", "Ray loo has no parameters, so there are still two thousand seven hundred and seventy-eight. But three linear layers with nothing between them can only compute what one linear layer can. The extra parameters are wasted."], a_at=3)
add("outro", ["That's Unit 2. You can build a layer, choose an activation, stack layers into a network, write it as a class of your own, and turn its scores into probabilities.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, Unit 3: training a network. You'll give this model a loss function and an optimizer, and watch it learn to read handwritten digits."], next="Next: Unit 3, Training a Network")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix", "graph"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
