from math_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="math_ai_u8", course=COURSE, unit_no=8, unit="The Math Inside a Neural Network", units=UNITS,
 title="Math for AI, Unit 8: The Math Inside a Neural Network (Forward Pass, Loss, Backpropagation)",
 summary="This final unit brings the whole course together inside one neural network. Learn how a single neuron turns inputs into an output with a weighted sum and an activation function, how a layer of neurons is one matrix product, how the forward pass produces a prediction, how cross-entropy loss scores that prediction, how backpropagation uses the chain rule to find the gradient of every weight, and how gradient descent turns those gradients into learning. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete NumPy program that builds a two-layer neural network from scratch and trains it to solve a problem that a single neuron cannot. Every program shown has been run, and its real output is on screen.",
 prev="Math for AI, Unit 7: Statistics and Distributions", next="Machine Learning Foundations, Unit 1",
 tags="math for AI, neural network math, neural network from scratch, neuron, weights and biases, activation function, sigmoid, ReLU, forward pass, cross-entropy loss, backpropagation, chain rule, gradient descent, training loop, XOR problem, NumPy neural network, deep learning math, Sigma AI Academy",
 hashtags="#MathForAI #NeuralNetworks #AI",
 thumb=("MATH FOR AI  ·  UNIT 8", "NEURAL NETWORK", "MATH", "forward, loss, backprop"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)
NET = ["import numpy as np", "rng = np.random.default_rng(1)", "X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])", "y = np.array([[0], [1], [1], [0]])", "W1 = rng.normal(size=(2, 4)); b1 = np.zeros(4)", "W2 = rng.normal(size=(4, 1)); b2 = np.zeros(1)"]
FWD = ["h = np.maximum(0, X @ W1 + b1)", "p = 1 / (1 + np.exp(-(h @ W2 + b2)))"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Math for A I, Unit 8: the math inside a neural network.",
 "This is the last unit of the course, and it is where everything meets. Functions, vectors, matrices, derivatives, gradient descent, probability, and statistics. Each one has a job inside a neural network. Today you'll see all of them working together, and by the end, you'll build a network that learns, with nothing but Num pie.",
 "First, a single neuron: a weighted sum, and an activation.",
 "Then a layer of neurons, which is one matrix product.",
 "You'll score a prediction, with a loss.",
 "You'll find the gradient of every weight, with backpropagation.",
 "And you'll put it all in a loop that learns.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 8: The Math Inside a Neural Network",
 topics=["1  A single neuron", "2  Layers and the forward pass", "3  The loss", "4  Backpropagation", "5  The training loop"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "A Single Neuron", "a weighted sum, then an activation",
 ["Lesson 1. A single neuron.", "A neural network is built from one small part, repeated many times. So let's understand that part first."], "Lesson 1: A single neuron")
add("flow", ["A neuron takes some numbers in, and gives one number out. It works in two steps.",
 "The inputs are a vector, x. They might be the pixels of a photo, or the size and age of a house.",
 "Step one. Multiply each input by its own weight, add the products, and add one more number, called the bias. That is a dot product, from Unit 2, plus a constant. We call the result z.",
 "Step two. Pass z through a function, called the activation. Its output is the output of the neuron.",
 "The weights and the bias are the parameters. They are the numbers that training will change."],
 ch="Two steps", head="A neuron: two steps", steps=["Inputs\nx", "Weighted sum\nz = w · x + b", "Activation\nf(z)", "Output"], note="Parameters: the weights w, and the bias b", at=[1, 1, 2, 3, 4])
plot("The sigmoid activation", ["A popular activation is the sigmoid, which you met in Unit 1. It is one, divided by one plus e to the minus z.",
 "It squeezes any number into the range from zero to one. At z equals zero, the output is exactly one half.",
 "A large positive z gives an output close to one. At four, it is zero point nine eight.",
 "A large negative z gives an output close to zero. Since the output is always between zero and one, we can read it as a probability, from Unit 6."],
 xr=[-6, 6, 2], yr=[0, 1, 0.25], xl=7.0, yl=4.0, xlabel="z", ylabel="output",
 curves=[dict(f="1/(1+np.exp(-x))", col=1)],
 points=[dict(p=[0, 0.5], label="0.5", dir="UL", col=2), dict(p=[4, 0.982], label="0.98", dir="D", col=4), dict(p=[-4, 0.018], label="0.02", dir="U", col=4)],
 steps=[{"curves": [0]}, {"points": [0]}, {"points": [1]}, {"points": [2], "note": "Output: 0 to 1"}])
code("A neuron in NumPy", ["Here is a neuron in Num pie. It has two inputs: two, and three.",
 "It has two weights, zero point five and minus one, and a bias of one.",
 "The weighted sum is zero point five times two, plus minus one times three, plus one. That is one, minus three, plus one: minus one.",
 "The sigmoid of minus one is zero point two six nine. This neuron says: about a twenty-seven percent chance."],
 ["import numpy as np", "x = np.array([2.0, 3.0])", "w = np.array([0.5, -1.0])", "b = 1.0", "z = np.dot(w, x) + b", "print(z)", "print(round(1 / (1 + np.exp(-z)), 3))"], ["-1.0", "0.269"],
 [None, {"hl": [2, 3], "note": "Parameters: w and b"}, {"hl": [4, 5], "out": 1, "note": "1 - 3 + 1 = -1"}, {"hl": [6], "out": 2, "note": "sigmoid(-1) = 0.269"}], ch="In NumPy")
add("bullets", ["How should you think about the weights?",
 "A large positive weight says: this input pushes the answer toward yes.",
 "A negative weight says: this input pushes the answer toward no.",
 "A weight near zero says: ignore this input.",
 "And the bias shifts the whole decision. It sets how easily the neuron says yes when every input is zero. Nobody chooses these numbers by hand. Training finds them."],
 ch="Reading the weights", head="Reading the weights",
 items=["Positive weight: pushes toward yes", "Negative weight: pushes toward no", "Weight near 0: the input is ignored", "Bias: shifts the whole decision"])
worked(1, "compute a neuron", "A neuron has three inputs:  x = [1, 2, 3]\nWeights:  w = [0.2, -0.5, 0.4]\nBias:  b = 0.1\nFind its output, with a sigmoid activation.", "weighted sum first, then the sigmoid",
 ["Let's work through an example. A neuron has three inputs: one, two, and three. Its weights are zero point two, minus zero point five, and zero point four. Its bias is zero point one.",
  "We'll find its output, with a sigmoid activation."])
add("table", ["Step by step.",
 "Multiply each input by its weight. One times zero point two is zero point two. Two times minus zero point five is minus one. Three times zero point four is one point two.",
 "Add the products: zero point four.",
 "Add the bias. z is zero point five.",
 "Finally, the sigmoid of zero point five is zero point six two two. A little above one half, because z is a little above zero."],
 ch="Step by step", head="Step by step: sum, bias, activation", cols=["Step", "Calculation", "Result"], widths=[3.4, 6.2, 2.6],
 rows=[["Products", "1×0.2    2×(-0.5)    3×0.4", "0.2  -1.0  1.2"], ["Sum", "0.2 - 1.0 + 1.2", "0.4"], ["Add the bias", "0.4 + 0.1", "z = 0.5"], ["Sigmoid", "1 / (1 + e^-0.5)", "0.622"]])
code("The program", ["Here is the program.",
 "The sigmoid gets its own function, because we'll use it all through this unit.",
 "The inputs, the weights, and the bias.",
 "z is zero point five, and the output is zero point six two two."],
 ["import numpy as np", "def sigmoid(z):", "    return 1 / (1 + np.exp(-z))", "x = np.array([1.0, 2.0, 3.0])", "w = np.array([0.2, -0.5, 0.4])", "z = np.dot(w, x) + 0.1", "print(round(z, 2), round(sigmoid(z), 3))"], ["0.5 0.622"],
 [None, {"hl": [1, 2], "note": "The activation"}, {"hl": [3, 4]}, {"hl": [5, 6], "out": 1, "note": "z = 0.5, output 0.622"}], ch="The program")
tips(["Result: z = 0.5, output 0.622", "Tip: z = 0 always gives exactly 0.5", "Tip: a neuron with n inputs has n weights and 1 bias"],
 ["The result: z is zero point five, and the output is zero point six two two.",
  "A tip. A z of zero always gives exactly one half. Positive z means above one half, and negative z means below.",
  "Another tip. A neuron with n inputs has n weights, and one bias. Count them, and you know its size."])
mistakes(["Forgetting to add the bias", "Applying the sigmoid to each input, not to the sum", "Losing a minus sign on a negative weight"],
 ["Three mistakes to avoid.", "First, forgetting to add the bias.",
  "Second, applying the sigmoid to each input. It is applied once, to the sum.",
  "Third, losing a minus sign on a negative weight."])
practice("A neuron has inputs  x = [4, 1],\nweights  w = [0.5, -2],  and bias  b = 0.\nWhat is z?  What is the sigmoid output?",
 "z = 4×0.5 + 1×(-2) + 0 = 0\nOutput = sigmoid(0) = 0.5",
 ["Your turn.", "A neuron has inputs four and one, weights zero point five and minus two, and a bias of zero. What is z? And what is the sigmoid output?", "Pause and think.",
  "z is zero, and the output is one half.", "Four times zero point five is two. One times minus two is minus two. They cancel. And the sigmoid of zero is exactly one half: the neuron cannot decide."], a_at=3)

# ---------------- Lesson 2
section(2, "Layers and the Forward Pass", "a layer is one matrix product",
 ["Lesson 2. Layers, and the forward pass.", "One neuron can only do so much. The power comes from using many of them, side by side, and then in a row."], "Lesson 2: Layers and the forward pass")
add("bullets", ["A layer is a group of neurons that all read the same inputs.",
 "Each neuron has its own weights. So a layer of three neurons, reading two inputs, has three weight vectors.",
 "Put those vectors side by side, as the columns of a matrix. We call it W.",
 "Now the whole layer is one line: x times W, plus b. That is the matrix product from Unit 3. It computes every weighted sum at once.",
 "This is why A I runs on matrices. A layer of a thousand neurons is still one matrix product."],
 ch="A layer of neurons", head="A layer of neurons",
 items=["Many neurons, the same inputs", "One column of weights per neuron: a matrix W", "The whole layer:  z = x @ W + b", "A thousand neurons: still one product"])
add("flow", ["Stack layers, and you have a network. Here is a small one.",
 "The input has two numbers.",
 "They feed a layer of three neurons. It is called a hidden layer, because we never see its values in the data.",
 "The three outputs of the hidden layer feed one last neuron, the output layer.",
 "And its sigmoid gives the prediction: a probability. Computing all of this, from left to right, is called the forward pass."],
 ch="A small network", head="A small network: 2 inputs, 3 hidden, 1 output", steps=["Input\n2 numbers", "Hidden layer\n3 neurons", "Output layer\n1 neuron", "Prediction\n0 to 1"], note="Left to right: the forward pass", at=[1, 2, 3, 4, 4])
plot("The ReLU activation", ["Inside hidden layers, the usual activation is not the sigmoid. It is a simpler function, called ray-loo. Its name is short for rectified linear unit.",
 "For a negative input, the output is zero.",
 "For a positive input, the output is the input itself. So ray-loo of minus one is zero, and ray-loo of three is three.",
 "In code, it is the maximum of zero and z. It is cheap to compute, and its slope is simply one or zero. That will matter in Lesson 4."],
 xr=[-4, 4, 1], yr=[0, 4, 1], xl=6.4, yl=4.0, xlabel="z", ylabel="output",
 curves=[dict(f="np.maximum(0,x)", col=1)],
 points=[dict(p=[-1, 0], label="0", dir="U", col=4), dict(p=[3, 3], label="3", dir="UL", col=2)],
 steps=[{"curves": [0]}, {"points": [0]}, {"points": [1]}, {"note": "ReLU(z) = max(0, z)"}])
add("big", ["Why does a network need activations at all?",
 "Without them, layer two would simply multiply the output of layer one by another matrix. And in Unit 3, you saw that two matrix products in a row are the same as one.",
 "So a hundred layers without activations are worth exactly one layer. The bend in the activation is what lets a network learn curves, and not only straight lines."],
 ch="Why activations matter", head="Why activations matter", text="No activation:\n(x @ W1) @ W2  =  x @ (W1 @ W2)", sub="Many layers would collapse into one", sc=0.85)
add("table", ["How many parameters does our small network have? Let's count.",
 "The hidden layer has three neurons with two weights each. That is a two by three matrix: six weights. Plus three biases.",
 "The output neuron reads three values. So three weights, and one bias.",
 "The total is thirteen. A network that reads a small photo of seven hundred and eighty-four pixels, with one hidden layer of a hundred and twenty-eight neurons and ten outputs, has over one hundred thousand. And a large language model has billions. But each one is still just a weight or a bias."],
 ch="Counting parameters", head="Counting the parameters", cols=["Part", "Shape", "Count"], widths=[4.6, 4.2, 2.6],
 rows=[["Hidden weights W1", "2 × 3", "6"], ["Hidden biases b1", "3", "3"], ["Output weights W2", "3 × 1", "3"], ["Output bias b2", "1", "1"], ["Total", "—", "13"]])
worked(2, "a forward pass by hand", "Input:  x = [1, 2]\nHidden layer: 3 neurons, with ReLU.\nOutput layer: 1 neuron, with a sigmoid.\nFind the prediction.", "layer by layer, left to right",
 ["Let's work through an example. We'll push the input one, two through our small network, by hand.",
  "The weights are given. We go layer by layer, from left to right."])
add("table", ["Step by step. Each row is one hidden neuron, with its two weights and its bias.",
 "Neuron one. One times one, plus two times zero point five, plus zero. That is two. Ray-loo leaves it at two.",
 "Neuron two. One times minus one, plus two times one, minus two. That is minus one. Ray-loo turns it into zero.",
 "Neuron three. Zero point five, minus two, plus one: minus zero point five. Ray-loo gives zero again.",
 "So the hidden layer outputs two, zero, zero. Two of the three neurons are switched off for this input."],
 ch="Step by step: hidden layer", head="Step by step: the hidden layer", cols=["Neuron", "Weights", "Bias", "z", "ReLU"], widths=[2.2, 3.2, 2.0, 2.2, 2.2],
 rows=[["1", "1,  0.5", "0", "2", "2"], ["2", "-1,  1", "-2", "-1", "0"], ["3", "0.5,  -1", "1", "-0.5", "0"]])
code("The program", ["Here is the whole forward pass in Num pie.",
 "The hidden weights are a two by three matrix. Each column belongs to one neuron.",
 "The output neuron has weights one, minus one, and two, and a bias of minus zero point five.",
 "These three lines are the forward pass. A matrix product, the ray-loo, and another product.",
 "The hidden sums are two, minus one, and minus zero point five, and the ray-loo keeps only the two. Just as we found by hand.",
 "For the output: two times one, minus zero point five, is one point five. And the sigmoid of one point five is zero point eight one eight. The network predicts yes, with eighty-two percent confidence."],
 ["import numpy as np", "x = np.array([1.0, 2.0])", "W1 = np.array([[1.0, -1.0, 0.5],", "               [0.5, 1.0, -1.0]])", "b1 = np.array([0.0, -2.0, 1.0])", "W2 = np.array([1.0, -1.0, 2.0])", "b2 = -0.5", "z1 = x @ W1 + b1", "h = np.maximum(0, z1)", "z2 = h @ W2 + b2", "print(z1)", "print(h)", "print(z2, round(1 / (1 + np.exp(-z2)), 3))"], ["[ 2.  -1.  -0.5]", "[2. 0. 0.]", "1.5 0.818"],
 [None, {"hl": [2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8, 9]}, {"hl": [10, 11], "out": 2}, {"hl": [12], "out": 3}], ch="The program", side=True, maxh=6.2, y=-0.6, csc=0.75)
tips(["Result: hidden [2, 0, 0], prediction 0.818", "Tip: check the shapes. 2 inputs need a W with 2 rows", "Tip: ReLU in hidden layers, sigmoid at the output"],
 ["The result: the hidden layer gives two, zero, zero, and the prediction is zero point eight one eight.",
  "A tip. Check the shapes before anything else. Two inputs need a weight matrix with two rows. Most bugs in neural network code are shape bugs.",
  "Another tip. Use ray-loo in the hidden layers, and a sigmoid at the output, when the answer is yes or no."])
mistakes(["Skipping the activation between two layers", "Mixing up the rows and columns of W", "Forgetting that ReLU turns negatives into 0"],
 ["Three mistakes to avoid.", "First, skipping the activation between two layers. They collapse into one.",
  "Second, mixing up the rows and the columns of the weight matrix.",
  "Third, forgetting that ray-loo turns every negative value into zero."])
practice("A layer has 4 inputs and 5 neurons.\nHow many weights does it have?\nHow many biases?  How many parameters in all?",
 "Weights: 4 × 5 = 20.   Biases: 5\nParameters: 25",
 ["Your turn.", "A layer has four inputs, and five neurons. How many weights does it have? How many biases? And how many parameters in all?", "Pause and think.",
  "Twenty weights, five biases, and twenty-five parameters.", "Each of the five neurons has four weights, so the matrix is four by five. And each neuron has one bias."], a_at=3)

# ---------------- Lesson 3
section(3, "The Loss", "one number for how wrong the network is",
 ["Lesson 3. The loss.", "The forward pass gives a prediction. Before a network can improve, it needs to know how good that prediction was."], "Lesson 3: The loss")
add("big", ["In Unit 6, you met cross-entropy: the loss is minus the log of the probability that the model gave to the correct answer.",
 "With a yes or no question, there are two cases. If the true label is one, the model gave the correct answer a probability of p. If the label is zero, it gave the correct answer one minus p.",
 "Either way, call that probability q. The loss is minus the log of q."],
 ch="Cross-entropy for yes or no", head="Cross-entropy for yes or no", text="loss  =  -log(q)\nq = p  if the label is 1,   1 - p  if it is 0", sub="q: the probability given to the correct answer", sc=0.8)
add("table", ["Here is how that loss behaves.",
 "A prediction of zero point nine nine, when the label is one, is confident and right. The loss is almost zero.",
 "Zero point eight, with a label of one, is right, but less sure. The loss is zero point two two.",
 "Zero point five means: I don't know. The loss is zero point six nine, whatever the label is.",
 "Zero point eight with a label of zero is wrong. The correct answer got only zero point two. The loss is one point six one.",
 "And zero point zero one with a label of one is confident and wrong. The loss is four point six. Cross-entropy punishes confident mistakes very hard."],
 ch="How the loss behaves", head="How the loss behaves", cols=["Prediction p", "Label", "q", "Loss"], widths=[3.2, 2.2, 2.4, 2.6],
 rows=[["0.99", "1", "0.99", "0.01"], ["0.8", "1", "0.8", "0.22"], ["0.5", "1 or 0", "0.5", "0.69"], ["0.8", "0", "0.2", "1.61"], ["0.01", "1", "0.01", "4.61"]])
add("bullets", ["Three facts about the loss.",
 "For a whole dataset, the loss is the mean of the losses of its examples. A mean, from Unit 7.",
 "The loss is a function of every weight and bias in the network. Change any one of them, and the loss changes a little.",
 "So training is the problem from Unit 5: find the weights at the bottom of the loss surface. The only difference is the number of dimensions. Not two, but thousands, or billions.",
 "And accuracy cannot do this job. It jumps in steps, so it has no useful slope. The loss changes smoothly, and a smooth function has a gradient."],
 ch="Three facts", head="Three facts about the loss",
 items=["Dataset loss: the mean over the examples", "A function of every weight and bias", "Training: walk down this surface", "Smooth, so it has a gradient. Accuracy does not"])
worked(3, "score four predictions", "A network makes four predictions:\np = 0.9, 0.2, 0.6, 0.3\nThe true labels are:  1, 0, 1, 1\nFind the mean loss, and the accuracy.", "q first, then -log(q)",
 ["Let's work through an example. A network makes four predictions: zero point nine, zero point two, zero point six, and zero point three. The true labels are one, zero, one, and one.",
  "We'll find the mean loss, and the accuracy."])
add("table", ["Step by step. For each example, find q, the probability given to the correct answer.",
 "Example one. The label is one, so q is p: zero point nine. The loss is zero point one one.",
 "Example two. The label is zero, so q is one minus p: zero point eight. The loss is zero point two two.",
 "Example three: q is zero point six, and the loss is zero point five one.",
 "Example four. The label is one, but the model said zero point three. The loss is one point two.",
 "The four losses add up to two point zero four. Divided by four, the mean loss is zero point five one. And three of the four predictions are on the correct side of one half, so the accuracy is seventy-five percent."],
 ch="Step by step", head="Step by step: q, then -log(q)", cols=["p", "Label", "q", "Loss"], widths=[2.4, 2.4, 2.6, 3.0],
 rows=[["0.9", "1", "0.9", "0.105"], ["0.2", "0", "0.8", "0.223"], ["0.6", "1", "0.6", "0.511"], ["0.3", "1", "0.3", "1.204"], ["Mean", "—", "—", "0.511"]])
code("The program", ["Here is the program.",
 "The predictions, and the labels.",
 "Num pie's where function picks p when the label is one, and one minus p otherwise. That is q.",
 "The four losses, and their mean: zero point five one one.",
 "For the accuracy, a prediction above one half counts as a one. Three out of four match the labels."],
 ["import numpy as np", "p = np.array([0.9, 0.2, 0.6, 0.3])", "y = np.array([1, 0, 1, 1])", "q = np.where(y == 1, p, 1 - p)", "loss = -np.log(q)", "print(loss.round(3), loss.mean().round(3))", "print(np.mean((p > 0.5) == y))"], ["[0.105 0.223 0.511 1.204] 0.511", "0.75"],
 [None, {"hl": [1, 2]}, {"hl": [3], "note": "q: probability of the correct answer"}, {"hl": [4, 5], "out": 1, "note": "Mean loss: 0.511"}, {"hl": [6], "out": 2, "note": "Accuracy: 3 out of 4"}], ch="The program")
tips(["Result: mean loss 0.511, accuracy 75%", "Tip: a loss of 0.69 means the model is only guessing", "Tip: watch the loss in training, report the accuracy"],
 ["The result: the mean loss is zero point five one one, and the accuracy is seventy-five percent.",
  "A tip. Remember zero point six nine. It is the loss of a model that answers one half every time. A yes or no model must get below it.",
  "Another tip. Watch the loss during training, and report the accuracy to people."])
mistakes(["Using -log(p) when the label is 0", "Adding the losses, and forgetting to divide", "Letting p reach exactly 0: log(0) is undefined"],
 ["Three mistakes to avoid.", "First, using minus log of p when the label is zero. Use one minus p.",
  "Second, adding the losses, and forgetting to divide by the number of examples.",
  "Third, letting a prediction reach exactly zero. The log of zero is undefined. Real code keeps predictions a tiny distance away from zero and one."])
practice("Model A predicts 0.6 for an example\nwhose label is 1.  Model B predicts 0.9.\nBoth are correct.\nWhich one has the lower loss, and why?",
 "Model B:  -log(0.9) = 0.105\nModel A:  -log(0.6) = 0.511",
 ["Your turn.", "Model A predicts zero point six for an example whose label is one. Model B predicts zero point nine. Both are correct. Which one has the lower loss, and why?", "Pause and think.",
  "Model B.", "It gave the correct answer more probability, so its loss is zero point one, against zero point five. Accuracy cannot tell these two models apart. The loss can."], a_at=3)

# ---------------- Lesson 4
section(4, "Backpropagation", "the chain rule, from the loss back to each weight",
 ["Lesson 4. Backpropagation.", "We have a loss. To lower it, gradient descent needs one thing: the slope of the loss with respect to every weight."], "Lesson 4: Backpropagation")
add("flow", ["Look at how a weight reaches the loss, in a single neuron.",
 "The weight w changes the weighted sum, z.",
 "z changes the prediction, p, through the sigmoid.",
 "And p changes the loss.",
 "That is a chain of three functions. In Unit 4, you learned the rule for a chain: multiply the slopes of its links. Backpropagation is that rule, applied from the loss, backwards, to each weight."],
 ch="A chain of functions", head="From a weight to the loss: a chain", steps=["Weight\nw", "Sum\nz = w · x + b", "Prediction\np = sigmoid(z)", "Loss\n-log(q)"], note="Chain rule: multiply the slopes of the links", at=[1, 2, 3, 4, 4])
add("big", ["Start at the end of the chain, with two links: the slope of the loss with respect to p, and the slope of the sigmoid.",
 "Each one is a messy fraction. But multiply them, and almost everything cancels. What is left is p minus y: the prediction, minus the label.",
 "We call it the error. If the model says zero point seven and the label is one, the error is minus zero point three. This tidy result is the reason that the sigmoid and cross-entropy are always used as a pair."],
 ch="The error", head="The first two links: the error", text="slope of the loss with respect to z\n=  p - y", sub="prediction minus label: the error", sc=0.85)
add("table", ["One link remains: from z, back to each parameter.",
 "z is w times x, plus b. So the slope of z with respect to a weight is simply its input, x.",
 "By the chain rule, the gradient for a weight is the error, times the input of that weight.",
 "The slope of z with respect to the bias is one. So the gradient for the bias is the error itself.",
 "Read that again in plain words. A weight is blamed in proportion to the error, and to how large its input was. An input of zero gets no blame at all: it played no part in the mistake."],
 ch="The gradients", head="The gradients of one neuron", cols=["Quantity", "Gradient of the loss", "In words"], widths=[2.8, 4.4, 5.0],
 rows=[["z", "p - y", "The error"], ["Weight w", "(p - y) × x", "Error times its input"], ["Bias b", "p - y", "The error itself"]])
add("bullets", ["What about a network with hidden layers? The chain is longer, and the idea is the same.",
 "Start with the error at the output.",
 "Pass it backwards through the weights of the output layer. A hidden neuron with a large weight to the output receives a large share of the error.",
 "Then pass it through the activation. For ray-loo, the slope is one where the neuron was active, and zero where it was off.",
 "Now each hidden neuron has its own error, and its weights get the same recipe: error, times input. The error flows backwards, layer by layer. That is where the name comes from."],
 ch="Through hidden layers", head="Backpropagation through hidden layers",
 items=["Start from the error at the output", "Send it back through the weights", "Then through the activation's slope", "Each weight: its neuron's error × its input"])
worked(4, "one step of learning", "The neuron from Lesson 1:\nx = [2, 3],   w = [0.5, -1],   b = 1\nIt predicts 0.269.  The true label is 1.\nFind the gradients.\nThen take one step, of size 0.1.", "error, gradients, update",
 ["Let's work through an example, with the neuron from Lesson 1. Its inputs are two and three, and it predicts zero point two six nine. But the true label is one.",
  "We'll find the gradients, and take one step of gradient descent, with a learning rate of zero point one."])
add("table", ["Step by step.",
 "The error is the prediction minus the label: zero point two six nine, minus one. That is minus zero point seven three one.",
 "The gradient for each weight is the error times its input. Times two: minus one point four six two. Times three: minus two point one nine three.",
 "The gradient for the bias is the error: minus zero point seven three one.",
 "Now the update, from Unit 5: each parameter, minus the learning rate times its gradient. The gradients are negative, so every parameter goes up. The first weight goes from zero point five to zero point six four six.",
 "With the new parameters, the prediction rises from zero point two seven to zero point five one, and the loss falls from one point three one to zero point six eight. One step, and the neuron is already less wrong."],
 ch="Step by step", head="Step by step: error, gradients, update", cols=["Quantity", "Calculation", "Result"], widths=[3.2, 5.4, 3.6],
 rows=[["Error", "0.269 - 1", "-0.731"], ["Gradient of w", "-0.731 × [2, 3]", "[-1.462, -2.193]"], ["Gradient of b", "-0.731", "-0.731"], ["New w", "w - 0.1 × gradient", "[0.646, -0.781]"], ["New b", "1 - 0.1 × (-0.731)", "1.073"], ["Loss", "before, after", "1.313, 0.681"]])
code("The program", ["Here is the program.",
 "The forward pass gives the prediction, zero point two six nine.",
 "The error, and the two gradients. This is the whole of backpropagation for one neuron: two short lines.",
 "The gradient for the weights is minus one point four six two and minus two point one nine three.",
 "Then the update. Both weights and the bias move a small step against their gradients.",
 "And a second forward pass shows the new prediction: zero point five zero six."],
 ["import numpy as np", "def sigmoid(z):", "    return 1 / (1 + np.exp(-z))", "x = np.array([2.0, 3.0]); y = 1", "w = np.array([0.5, -1.0]); b = 1.0", "p = sigmoid(np.dot(w, x) + b)", "err = p - y", "grad_w = err * x", "print(round(p, 3), grad_w.round(3))", "w = w - 0.1 * grad_w", "b = b - 0.1 * err", "print(w.round(3), round(b, 3))", "print(round(sigmoid(np.dot(w, x) + b), 3))"], ["0.269 [-1.462 -2.193]", "[ 0.646 -0.781] 1.073", "0.506"],
 [None, {"hl": [5]}, {"hl": [6, 7], "note": "Backpropagation"}, {"hl": [8], "out": 1}, {"hl": [9, 10, 11], "out": 2, "note": "Gradient descent"}, {"hl": [12], "out": 3}], ch="The program", side=True, maxh=5.6, csc=0.75)
code("Checking with a nudge", ["Can we trust those formulas? In Unit 4, you measured a slope by nudging the input a tiny amount. Let's do that here.",
 "This function runs the forward pass, and returns the loss, for any weights.",
 "We nudge the first weight up by one ten-thousandth, and leave the second alone.",
 "The loss changes by minus one point four six two, per unit of nudge. Exactly the gradient that backpropagation gave us, without any nudging. For a network with a million weights, nudging would need a million forward passes. Backpropagation gets every gradient in one backward pass."],
 ["import numpy as np", "x = np.array([2.0, 3.0])", "def loss(w, b):", "    p = 1 / (1 + np.exp(-(np.dot(w, x) + b)))", "    return -np.log(p)", "w = np.array([0.5, -1.0]); b = 1.0", "nudged = w + np.array([0.0001, 0])", "rise = loss(nudged, b) - loss(w, b)", "print(round(rise / 0.0001, 3))"], ["-1.462"],
 [None, {"hl": [2, 3, 4], "note": "Forward pass, then the loss"}, {"hl": [6], "note": "Nudge the first weight"}, {"hl": [7, 8], "out": 1, "note": "The same: -1.462"}], ch="Checking with a nudge")
tips(["Result: loss 1.313 → 0.681 after one step", "Tip: error = prediction - label, in that order", "Tip: check a new gradient formula with a nudge"],
 ["The result: after one step, the loss falls from one point three one three to zero point six eight one.",
  "A tip. The error is the prediction minus the label, in that order. Reverse it, and the model learns to be wrong.",
  "Another tip. When you write a new gradient formula, check it against a nudge."])
mistakes(["Adding the gradient instead of subtracting it", "Forgetting to multiply the error by the input", "Updating w, then using the new w for b's gradient"],
 ["Three mistakes to avoid.", "First, adding the gradient, when you should subtract it. That walks uphill.",
  "Second, forgetting to multiply the error by the input.",
  "Third, updating one parameter, and then using its new value to compute another gradient. Compute all of the gradients first. Then update."])
practice("A neuron has inputs  x = [1, 2].\nIt predicts  p = 0.7.  The label is 0.\nWhat is the error?\nWhat are the gradients of the two weights?",
 "Error = 0.7 - 0 = 0.7\nGradients = 0.7 × [1, 2] = [0.7, 1.4]",
 ["Your turn.", "A neuron has inputs one and two. It predicts zero point seven, and the label is zero. What is the error? And what are the gradients of the two weights?", "Pause and think.",
  "The error is zero point seven. The gradients are zero point seven, and one point four.", "The error is the prediction minus the label. Each gradient is the error times its input. Both are positive, so gradient descent will lower both weights, and the prediction will come down."], a_at=3)

# ---------------- Lesson 5
section(5, "The Training Loop", "forward, loss, backward, update, repeat",
 ["Lesson 5. The training loop.", "One step made the neuron a little less wrong. Learning is that step, repeated."], "Lesson 5: The training loop")
add("flow", ["Every neural network, of any size, is trained with the same four steps.",
 "The forward pass: compute the predictions.",
 "The loss: measure how wrong they are.",
 "The backward pass: backpropagation finds the gradient of every parameter.",
 "The update: gradient descent moves every parameter a small step.",
 "Then go back to the start. Thousands of times. The loss falls, a little on each round."],
 ch="Four steps, repeated", head="The training loop", steps=["1. Forward\npredict", "2. Loss\nhow wrong?", "3. Backward\ngradients", "4. Update\nsmall step"], note="Repeat, thousands of times", at=[1, 2, 3, 4, 5])
add("bullets", ["In practice, we don't train on one example at a time. We stack the examples as the rows of a matrix, X.",
 "Then X times w, plus b, gives the weighted sum of every example at once.",
 "The error becomes a vector: one error per example.",
 "And the gradient of the weights becomes X transposed, times the error, divided by the number of examples. The transpose is from Unit 3. This one product adds up error times input over all the examples, and the division makes it a mean.",
 "The code stays the same for four examples, or four million."],
 ch="All examples at once", head="All the examples at once",
 items=["X: one row per example", "Forward:  p = sigmoid(X @ w + b)", "Error:  p - y,  one per example", "Gradient of w:  X.T @ error / n"])
worked(5, "teach a neuron OR", "Teach one neuron the OR rule:\n[0, 0] → 0     [0, 1] → 1\n[1, 0] → 1     [1, 1] → 1\nStart with all weights at 0.  Learning rate 1.", "do the first step by hand, then loop",
 ["Let's work through an example. We'll teach one neuron the OR rule. The answer is one when at least one of the two inputs is one.",
  "The weights and the bias start at zero. We'll do the first round by hand, and let the program do the rest."])
add("table", ["Step by step, for the first round.",
 "With all weights at zero, every z is zero. So every prediction is one half, and the loss is zero point six nine: the loss of pure guessing.",
 "The errors are the predictions minus the labels. Plus one half for the first example, and minus one half for the other three.",
 "For the first weight, multiply each error by the first input, and take the mean. Only the last two examples have a first input of one. So it is minus one, divided by four: minus zero point two five. The second weight gets the same.",
 "The gradient of the bias is the mean of the errors: also minus zero point two five.",
 "With a learning rate of one, all three parameters move from zero to plus zero point two five. Positive weights: the neuron has started to learn that an input of one means yes."],
 ch="Step by step", head="Step by step: the first round", cols=["Quantity", "Calculation", "Result"], widths=[3.0, 4.6, 4.6],
 rows=[["Predictions", "sigmoid(0)", "0.5, four times"], ["Errors p - y", "0.5 - label", "0.5, -0.5, -0.5, -0.5"], ["Gradient of w1", "(-0.5 - 0.5) / 4", "-0.25"], ["Gradient of b", "(0.5 - 1.5) / 4", "-0.25"], ["New w1, w2, b", "0 - 1 × (-0.25)", "0.25 each"]])
code("The program", ["Here is the complete training loop.",
 "The four examples, and their labels.",
 "The parameters start at zero.",
 "Inside the loop: the forward pass. Then the error, already divided by four.",
 "Then the update of the weights, and of the bias. That is all of the learning.",
 "Now and then, it prints the loss. It starts at zero point six nine three. After ten rounds: zero point three five. After a hundred: zero point zero nine. After a thousand: zero point zero zero nine.",
 "And the final predictions are zero point zero two, zero point nine nine, zero point nine nine, and one. The neuron has learned OR. Nobody told it the rule. It found the weights by walking downhill."],
 ["import numpy as np", "X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])", "y = np.array([0, 1, 1, 1])", "w = np.zeros(2); b = 0.0", "for step in range(1, 1001):", "    p = 1 / (1 + np.exp(-(X @ w + b)))", "    err = (p - y) / 4", "    w -= 1.0 * X.T @ err", "    b -= 1.0 * err.sum()", "    if step in (1, 10, 100, 1000):", "        q = np.where(y == 1, p, 1 - p)", "        L = -np.log(q).mean()", "        print(step, L.round(3))", "print(p.round(2))"], ["1 0.693", "10 0.349", "100 0.09", "1000 0.009", "[0.02 0.99 0.99 1.  ]"],
 [None, {"hl": [1, 2]}, {"hl": [3]}, {"hl": [5, 6]}, {"hl": [7, 8]}, {"hl": [9, 10, 11, 12], "out": 4}, {"hl": [13], "out": 5}], ch="The program", side=True, maxh=5.8, csc=0.75)
tips(["Result: loss 0.693 → 0.009. The neuron learned OR", "Tip: print the loss as you train. It should fall", "Tip: if it rises or jumps, lower the learning rate"],
 ["The result: the loss falls from zero point six nine three to zero point zero zero nine, and the neuron has learned OR.",
  "A tip. Always print the loss as you train. It should fall.",
  "Another tip. If the loss rises, or jumps around, lower the learning rate. You saw that in Unit 5."])
mistakes(["Running the loop once and expecting a trained model", "Forgetting to divide the gradient by n", "Judging a model on the data it was trained on"],
 ["Three mistakes to avoid.", "First, running the loop once, and expecting a trained model. Learning takes many small steps.",
  "Second, forgetting to divide the gradient by the number of examples. The step becomes far too large.",
  "Third, judging a model on the same data it was trained on. Unit 7 explained why."])
practice("During training, the loss goes:\n0.69,  0.52,  0.41,  0.35,  0.31\nIs the model learning?\nWhat would 0.69, 0.69, 0.69 mean?",
 "Yes: the loss falls on every round.\nStuck at 0.69: it is still only guessing.",
 ["Your turn.", "During training, the loss goes: zero point six nine, zero point five two, zero point four one, zero point three five, zero point three one. Is the model learning? And what would a loss stuck at zero point six nine mean?", "Pause and think.",
  "Yes, it is learning. A loss stuck at zero point six nine means it is still only guessing.", "A falling loss is the sign of learning. Zero point six nine is the loss of answering one half every time. A model stuck there has learned nothing yet. We are about to meet one."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 8, and the whole course, together with one complete program.", "We'll build a neural network with a hidden layer, from scratch, and train it on a problem that a single neuron cannot solve."],
 ch="Putting Unit 8 together: a neural network from scratch", tag="Putting Unit 8 together", color="#ffd166", title="A Neural Network from Scratch", sub="two layers, trained with backpropagation")
code("One neuron is not enough", ["Here is the problem. It is called exclusive or, or X OR. The answer is one when exactly one of the two inputs is one. So one, one now gives zero.",
 "Let's train the same single neuron on these new labels, for a thousand rounds.",
 "The predictions are all one half, and the weights never moved from zero. The neuron learned nothing. The reason is geometry: a single neuron can only split its inputs with one straight line, and no straight line separates these four points correctly.",
 "For years, this simple problem was a famous obstacle. The answer is a hidden layer."],
 ["y = np.array([0, 1, 1, 0])", "w = np.zeros(2); b = 0.0", "for step in range(1000):", "    p = 1 / (1 + np.exp(-(X @ w + b)))", "    err = (p - y) / 4", "    w -= 1.0 * X.T @ err", "    b -= 1.0 * err.sum()", "print(p, w, b)"], ["[0.5 0.5 0.5 0.5] [0. 0.] 0.0"],
 [None, {"hl": [0], "note": "XOR: [1, 1] → 0"}, {"hl": [7], "out": 1, "note": "Stuck at 0.5"}, {"hl": [7], "out": 1}], ch="The problem: XOR",
 pre=["import numpy as np", "X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])"])
add("flow", ["Here is the plan. The network has two inputs, a hidden layer of four neurons with ray-loo, and one output neuron with a sigmoid.",
 "Step one. Start with small random weights, drawn from a normal distribution. That is Unit 7.",
 "Step two. The forward pass: two matrix products, with an activation after each. Units 1, 2, and 3.",
 "Step three. The backward pass: the error at the output, sent back through the layers by the chain rule. Unit 4.",
 "Step four. The update: gradient descent, from Unit 5.",
 "And the loss that drives it all is cross-entropy, from Unit 6. The whole course, in one loop."],
 ch="The plan", head="The plan: 2 inputs, 4 hidden neurons, 1 output", steps=["1. Random\nweights", "2. Forward\npass", "3. Backward\npass", "4. Update"], note="Loss: cross-entropy", at=[1, 2, 3, 4, 5])
code("Step 1: weights, and the forward pass", ["Steps one and two. The weights of the hidden layer are a two by four matrix of random numbers, and the weights of the output layer are four by one. Why random? If every weight started at zero, every hidden neuron would compute the same thing, and get the same gradient. They would stay identical for ever.",
 "The forward pass is two lines. h holds the hidden layer, after the ray-loo. p holds the predictions.",
 "h has four rows and four columns: four examples, and four hidden neurons. p has one prediction per example.",
 "Before any training, the predictions are just noise from the random weights."],
 FWD + ["print(h.shape, p.shape)", "print(p.round(2).ravel())"], ["(4, 4) (4, 1)", "[0.5  0.69 0.59 0.7 ]"],
 [None, {"hl": [0, 1], "note": "Two layers, two lines"}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2, "note": "Untrained: noise"}], ch="Step 1: the forward pass", pre=NET)
code("Step 2: the backward pass", ["Step three, the backward pass. It is also two lines.",
 "d2 is the error at the output: the predictions minus the labels, divided by the four examples.",
 "d1 is the error of the hidden layer. We send d2 back through the output weights, and multiply by the slope of the ray-loo: one where a hidden neuron was active, and zero where it was off.",
 "Each gradient is then the inputs of that layer, transposed, times the error of that layer. The same recipe as Lesson 5, used twice. And notice the shapes: four by one, and two by four. Each gradient has exactly the shape of the weights it will update."],
 ["d2 = (p - y) / 4", "d1 = d2 @ W2.T * (h > 0)", "print((h.T @ d2).shape, (X.T @ d1).shape)"], ["(4, 1) (2, 4)"],
 [None, {"hl": [0], "note": "Error at the output"}, {"hl": [1], "note": "Error of the hidden layer"}, {"hl": [2], "out": 1, "note": "Same shapes as W2 and W1"}], ch="Step 2: the backward pass", pre=NET + FWD)
code("The complete program, running", ["Here is the complete program, and a real run.",
 "The data, and the random starting weights.",
 "Inside the loop, the forward pass, and the backward pass. The four lines you just saw.",
 "Then the update. Each weight matrix moves against its gradient, with a learning rate of zero point five. So do the biases.",
 "The loss starts at zero point six nine six: guessing. After a hundred rounds, it is zero point zero five nine. After two thousand, zero point zero zero one.",
 "And the final predictions are zero, one, one, zero. The network has learned X OR, the problem that a single neuron could not touch. The hidden layer built its own new features, and the output neuron drew its line through those.",
 "Eighteen lines. No library except Num pie. Every large model you have heard of trains with this same loop: forward, loss, backward, update."],
 NET + ["lr = 0.5", "for i in range(1, 2001):"] + ["    " + l for l in FWD] + ["    d2 = (p - y) / 4", "    d1 = d2 @ W2.T * (h > 0)", "    W2 -= lr * h.T @ d2; b2 -= lr * d2.sum(0)", "    W1 -= lr * X.T @ d1; b1 -= lr * d1.sum(0)", "    if i in (1, 100, 2000):", "        q = np.where(y == 1, p, 1 - p)", "        print(i, -np.log(q).mean().round(3))", "print(p.round(2).ravel())"],
 ["1 0.696", "100 0.059", "2000 0.001", "[0. 1. 1. 0.]"],
 [None, {"hl": [1, 2, 3, 4, 5]}, {"hl": [8, 9, 10, 11]}, {"hl": [6, 12, 13]}, {"hl": [14, 15, 16], "out": 3}, {"hl": [17], "out": 4}, {"hl": [17], "out": 4}], ch="The complete program", side=True, maxh=6.2, y=-0.6, csc=0.75)
add("table", ["Look at how much of this course is inside those eighteen lines.",
 "Unit 1, functions: the sigmoid and the ray-loo.",
 "Units 2 and 3, vectors and matrices: every layer is a matrix product.",
 "Unit 4, derivatives: the chain rule gave us backpropagation.",
 "Unit 5, gradient descent: the update, and the learning rate.",
 "Unit 6, probability: the output is a probability, and the loss is cross-entropy.",
 "And Unit 7, statistics: random starting weights, and a loss that is a mean over the data."],
 ch="The whole course in one program", head="The whole course, in one program", cols=["Unit", "Where it appears"], widths=[5.2, 7.0],
 rows=[["1  Functions", "sigmoid, ReLU"], ["2, 3  Vectors, matrices", "X @ W1,  h @ W2,  .T"], ["4  Derivatives", "Chain rule: d2, then d1"], ["5  Gradient descent", "W -= lr × gradient"], ["6  Probability", "p, and cross-entropy"], ["7  Statistics", "rng.normal, and the mean loss"]])
add("table", ["Here are the key terms from this unit.",
 "A neuron is a weighted sum, followed by an activation.",
 "An activation is the function that bends the output, such as the sigmoid or the ray-loo.",
 "The forward pass computes the prediction, layer by layer.",
 "The loss is one number for how wrong the predictions are.",
 "Backpropagation is the chain rule, used to find every gradient.",
 "And the training loop repeats forward, loss, backward, update."],
 ch="Key terms from Unit 8", head="Key terms from Unit 8", cols=["Term", "Meaning"], widths=[3.8, 8.4],
 rows=[["Neuron", "Weighted sum, then an activation"], ["Activation", "sigmoid, ReLU: bends the output"], ["Forward pass", "Inputs to prediction, layer by layer"], ["Loss", "One number: how wrong?"], ["Backpropagation", "The chain rule, for every weight"], ["Training loop", "Forward, loss, backward, update"]])
add("bullets", ["Here is Unit 8 in four lines.",
 "A neuron computes a weighted sum, and passes it through an activation.",
 "A layer is a matrix product, and a network is layers in a row.",
 "Backpropagation gives each weight its gradient: the error, times the input.",
 "And training repeats four steps: forward, loss, backward, update."],
 ch="Unit 8 in four lines", head="Unit 8 in four lines",
 items=["Neuron:  f(w · x + b)", "Layer:  f(x @ W + b)", "Gradient: error × input", "Loop: forward, loss, backward, update"])
practice("A network is training, and you print the loss:\n0.70,  0.71,  0.95,  1.80,  4.20\nWhat is going wrong?\nWhat would you change first?",
 "The loss is rising: the steps are too big.\nLower the learning rate.",
 ["One last question for you.", "A network is training, and you print the loss. It goes: zero point seven, zero point seven one, zero point nine five, one point eight, four point two. What is going wrong? And what would you change first?",
  "Pause and think.", "The steps are too big. Lower the learning rate.", "A loss that climbs faster and faster means every update overshoots the bottom of the valley, and lands higher on the other side. That is the diverging walk from Unit 5. A smaller learning rate fixes it."], a_at=3)
add("outro", ["That's Unit 8, and that's Math for A I. You started with numbers and functions, and you finished by training a neural network from scratch. You now know what is happening inside the models.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next comes a new course: Machine Learning Foundations, where we put this math to work on real data."], next="Next course: Machine Learning Foundations")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
