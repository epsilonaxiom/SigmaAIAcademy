from dl_common import COURSE, UNITS, helpers, verify
import torch as _t
META = dict(
 slug="dl_u1", course=COURSE, unit_no=1, unit="Tensors and Automatic Differentiation", units=UNITS,
 title="Deep Learning and Neural Networks, Unit 1: PyTorch Tensors and Automatic Differentiation",
 summary="Start the Deep Learning and Neural Networks course here. Learn the two ideas that every deep learning framework is built on: tensors, the arrays that hold all of a network's data and weights, and automatic differentiation, which computes every gradient for you. Create tensors in PyTorch and read their shapes, run a whole layer of neurons on a batch with one matrix product, let autograd find the gradient of a loss with a single call to backward, and write the gradient descent loop that every later unit builds on. Then turn a real dataset of handwritten digits into tensors. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program that fits a line to noisy data using nothing but tensors and autograd. Every program shown has been run, and its real output is on screen.",
 prev="Machine Learning Foundations, Unit 8: A Complete Machine Learning Project", next="Deep Learning and Neural Networks, Unit 2: Building Neural Networks",
 tags="deep learning course, neural networks, PyTorch tutorial, PyTorch tensors, tensor shapes, autograd, automatic differentiation, backward, requires_grad, gradient descent PyTorch, matrix multiplication, broadcasting, deep learning for beginners, PyTorch for beginners, Sigma AI Academy",
 hashtags="#DeepLearning #PyTorch #AI",
 thumb=("DEEP LEARNING  ·  UNIT 1", "TENSORS &", "AUTOGRAD", "your first steps in PyTorch"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)
IMP = ["import torch"]
LAYER = ["W = torch.tensor([[0.5, -1.0, 2.0],", "                  [1.0, 0.0, -0.5]])", "bias = torch.tensor([0.1, -0.2])"]
DIG = ["from sklearn.datasets import load_digits", "d = load_digits()", "X = torch.from_numpy(d.data).float()", "y = torch.from_numpy(d.target)"]
CAPD = ["torch.manual_seed(0)", "x = torch.linspace(0, 4, 50)", "noise = 0.3 * torch.randn(50)", "y = 2 * x + 1 + noise"]
CAPT = ["w = torch.zeros(1, requires_grad=True)", "b = torch.zeros(1, requires_grad=True)", "for epoch in range(300):", "    pred = w * x + b", "    loss = ((pred - y) ** 2).mean()", "    loss.backward()", "    with torch.no_grad():", "        w -= 0.02 * w.grad", "        b -= 0.02 * b.grad", "    w.grad.zero_()", "    b.grad.zero_()", "    if epoch in (0, 1, 5, 299):", "        print(epoch, round(loss.item(), 3))"]
_t.manual_seed(0); _x = _t.linspace(0, 4, 50); _y = 2 * _x + 1 + 0.3 * _t.randn(50)
CPTS = [dict(p=[round(float(_x[i]), 2), round(float(_y[i]), 2)]) for i in range(0, 50, 3)]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Deep Learning and Neural Networks, Unit 1: tensors and automatic differentiation.",
 "In Math for A I, you built a tiny neural network by hand, and worked out every gradient with the chain rule. That teaches the idea, but nobody builds real networks that way. A modern network has millions of weights. In this course, you'll use Pie Torch, one of the tools that researchers and engineers use every day, and it starts with two ideas.",
 "First, the tensor: the object that holds every number in a network.",
 "Then the operations that run a whole layer in one line.",
 "You'll meet autograd, which computes gradients for you.",
 "You'll write the gradient descent loop that trains every model.",
 "And you'll turn a real dataset into tensors.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 1: Tensors and Automatic Differentiation",
 topics=["1  Tensors", "2  Tensor operations", "3  Autograd", "4  The gradient descent loop", "5  Real data as tensors"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Tensors", "the container for every number",
 ["Lesson 1. Tensors.", "Everything in deep learning is a tensor: the data going in, the weights inside, and the predictions coming out."], "Lesson 1: Tensors")
add("table", ["A tensor is an array of numbers with a number of dimensions. You know the first three already.",
 "A single number is a tensor with zero dimensions. It is also called a scalar.",
 "A row of numbers is a vector: one dimension.",
 "A table of numbers is a matrix: two dimensions.",
 "And a tensor can go further. A colour image has three dimensions: colour channel, height, and width. A batch of images has four. The word tensor simply covers all of these cases."],
 ch="What a tensor is", head="A tensor is an array with dimensions", cols=["Dimensions", "Name", "Example"], widths=[3.0, 3.0, 6.2],
 rows=[["0", "Scalar", "A loss:  0.25"], ["1", "Vector", "One row of features"], ["2", "Matrix", "A table: rows x features"], ["3", "3-D tensor", "A colour image"], ["4", "4-D tensor", "A batch of images"]])
add("bullets", ["If a tensor is just an array, why not keep using Num pie? Pie Torch tensors add two things.",
 "First, they can record how they were computed, so that gradients come for free. That is lesson 3.",
 "Second, the same code can run on a graphics card, which makes large networks tens of times faster.",
 "Apart from that, they feel almost the same. Indexing, slicing, and most function names match what you learned in Python Programming for A I.",
 "In this course, every program runs on an ordinary processor, so you can follow along on any computer."],
 ch="Why not NumPy?", head="Why tensors, and not NumPy arrays?",
 items=["They record how they were computed", "They can run on a graphics card (GPU)", "Indexing and slicing work like NumPy", "This course runs on any computer"])
add("table", ["Every tensor has three properties that you will check again and again.",
 "The shape: how many entries along each dimension. A table with two rows and three columns has the shape two, three.",
 "The data type. Decimal numbers are stored as float thirty-two by default. Whole numbers, such as class labels, are stored as int sixty-four.",
 "And whether it requires a gradient. That switch is off by default. You'll turn it on in lesson 3.",
 "When a deep learning program fails, the cause is very often a wrong shape. Printing the shape is the first debugging step."],
 ch="Three properties", head="Three properties of every tensor", cols=["Property", "Asks", "Typical value"], widths=[3.4, 4.6, 4.2],
 rows=[["shape", "Size per dimension?", "torch.Size([2, 3])"], ["dtype", "What kind of number?", "torch.float32"], ["requires_grad", "Track gradients?", "False"]])
worked(1, "create tensors, read shapes", "Create a vector and a matrix in PyTorch.\nRead the shape and the data type.\nThen pick out one entry, and one column.", "torch.tensor, shape, dtype, indexing",
 ["Let's work through an example. We'll create a vector and a matrix in Pie Torch.",
  "We'll read the shape and the data type. Then we'll pick out one entry, and one column."])
code("A vector", ["Here is the first program.",
 "Import torch. That is the name of the Pie Torch package.",
 "Torch dot tensor turns a Python list into a tensor. Notice the decimal points. They make it a tensor of floats.",
 "Printing shows the values, wrapped in the word tensor.",
 "The shape is three: one dimension, with three entries. And the data type is float thirty-two."],
 IMP + ["x = torch.tensor([2.0, 3.0, 5.0])", "print(x)", "print(x.shape, x.dtype)"],
 ["tensor([2., 3., 5.])", "torch.Size([3]) torch.float32"],
 [None, {"hl": [0]}, {"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}], ch="A vector")
code("A matrix", ["Now a matrix.",
 "A list of two lists gives a tensor with two rows and three columns.",
 "Its shape is two, three. Rows first, then columns.",
 "Indexing works as in Num pie, and counts from zero. Row one, column two is the last entry of the second row: six. But notice that the answer is still a tensor.",
 "Dot item converts a tensor with one entry into an ordinary Python number.",
 "And a colon means everything along that dimension. All rows, column zero, gives one and four."],
 ["m = torch.tensor([[1.0, 2.0, 3.0],", "                  [4.0, 5.0, 6.0]])", "print(m.shape)", "print(m[1, 2])", "print(m[1, 2].item())", "print(m[:, 0])"],
 ["torch.Size([2, 3])", "tensor(6.)", "6.0", "tensor([1., 4.])"],
 [None, {"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3}, {"hl": [5], "out": 4}], ch="A matrix", pre=IMP)
add("table", ["Step by step. Here is how to read a shape.",
 "Count the numbers in the shape. That is the number of dimensions.",
 "Multiply them. That is the total number of entries.",
 "So a shape of three is one dimension, with three entries.",
 "A shape of two, three is two dimensions, with six entries.",
 "And a shape of thirty-two, sixty-four, which you'll meet in lesson 5, is two dimensions: thirty-two rows of sixty-four numbers each. Two thousand and forty-eight entries."],
 ch="Step by step", head="Step by step: reading a shape", cols=["Shape", "Dimensions", "Entries"], widths=[5.0, 3.6, 3.6],
 rows=[["torch.Size([3])", "1", "3"], ["torch.Size([2, 3])", "2", "2 x 3 = 6"], ["torch.Size([32, 64])", "2", "32 x 64 = 2,048"]])
tips(["Result: shapes [3] and [2, 3]", "Tip: print the shape whenever you are unsure", "Tip: write 2.0, not 2, to get a tensor of floats"],
 ["The result: a vector of shape three, and a matrix of shape two, three.",
  "A tip. Print the shape whenever you are unsure. It costs one line.",
  "Another tip. Write two point zero, not two, to get a tensor of floats. Networks compute with floats."])
mistakes(["Mixing up rows and columns in a shape", "Using a one-entry tensor as a Python number", "Creating whole-number tensors for weights"],
 ["Three mistakes to avoid.", "First, mixing up rows and columns in a shape. Rows come first.",
  "Second, using a tensor with one entry where a Python number is needed. Call dot item.",
  "Third, creating whole number tensors for weights. Whole numbers can't hold a gradient."])
practice("t = torch.zeros(4, 5)\nWhat is t.shape?\nHow many entries does t have?",
 "torch.Size([4, 5]): 4 rows, 5 columns.\n20 entries, all equal to 0.",
 ["Your turn.", "A tensor is created with torch dot zeros, four, five. What is its shape? And how many entries does it have?", "Pause and think.",
  "The shape is four, five, and it has twenty entries.", "Torch dot zeros builds a tensor of the given shape, filled with zeros. Four rows of five columns make twenty entries."], a_at=3)

# ---------------- Lesson 2
section(2, "Tensor Operations", "a whole layer in one line",
 ["Lesson 2. Tensor operations.", "A network is nothing but tensor operations, applied one after another. Three kinds do almost all of the work."], "Lesson 2: Tensor operations")
add("table", ["Here are the three kinds.",
 "Elementwise operations act on matching entries. Plus, minus, and the star for multiplication all work this way. The two tensors must have the same shape.",
 "The matrix product, written with the at sign, combines rows with columns. It is the dot product from Math for A I, done many times at once.",
 "And reductions shrink a tensor: the sum, the mean, the largest value.",
 "A layer of neurons uses the first two. A loss uses the third."],
 ch="Three kinds", head="Three kinds of operation", cols=["Kind", "Symbols", "Result"], widths=[3.2, 4.0, 5.0],
 rows=[["Elementwise", "+   -   *   /", "Same shape as the inputs"], ["Matrix product", "@", "Rows combined with columns"], ["Reduction", "sum, mean, max", "Fewer dimensions"]])
add("flow", ["Remember what one layer does, from Math for A I, Unit 8.",
 "The inputs arrive as a vector.",
 "Each neuron multiplies them by its weights, and adds its bias. With the weights of all neurons stacked into one matrix, that is a single matrix product, plus a vector.",
 "Then an activation function, such as ray loo, replaces every negative number with zero.",
 "So a whole layer is one line of code, however many neurons it has."],
 ch="A layer", head="A layer is a matrix product", steps=["Inputs\nx", "W @ x + bias", "ReLU", "Outputs"], note="One line of code per layer", at=[1, 2, 3, 4, 4])
add("bullets", ["One more idea makes this practical. It is called broadcasting.",
 "When two shapes don't match, Pie Torch tries to stretch the smaller tensor.",
 "A single number is stretched to every entry. So a tensor times two doubles everything.",
 "A vector is stretched along the rows of a matrix. So one bias vector can be added to every row of a batch.",
 "Broadcasting saves a lot of code. But it can also hide a mistake: two wrong shapes may still combine, and give a result of a size you didn't expect. Check the shape of the result."],
 ch="Broadcasting", head="Broadcasting: stretching the smaller tensor",
 items=["Shapes differ: the smaller is stretched", "A number applies to every entry", "A vector applies to every row", "Always check the shape of the result"])
worked(2, "one layer, then a batch", "A layer has 2 neurons and 3 inputs.\nCompute its output for one input vector.\nThen for a batch of 4 inputs at once.", "W @ x + bias, then X @ W.T + bias",
 ["Let's work through an example. A layer has two neurons, and three inputs.",
  "We'll compute its output for one input vector. Then for a batch of four inputs, at once."])
code("One input", ["Here is the layer.",
 "The weight matrix has one row per neuron: two rows, and three columns.",
 "The bias has one entry per neuron.",
 "The input is a vector of three numbers.",
 "W at x, plus the bias. The matrix product gives two numbers, one per neuron, and the bias is added to each.",
 "The first neuron outputs eight point one, and the second, minus zero point seven.",
 "Ray loo keeps the eight point one, and replaces the negative value with zero."],
 LAYER + ["x = torch.tensor([2.0, 3.0, 5.0])", "z = W @ x + bias", "print(z)", "print(torch.relu(z))"],
 ["tensor([ 8.1000, -0.7000])", "tensor([8.1000, 0.0000])"],
 [None, {"hl": [0, 1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [4]}, {"hl": [5], "out": 1}, {"hl": [6], "out": 2}], ch="One input", pre=IMP)
code("A batch of four", ["Now a batch.",
 "Capital X holds four input vectors, one per row. Its shape is four, three.",
 "For a batch, the product is written X at W dot T. Dot T is the transpose: it swaps the rows and columns of W, so that the shapes line up. The bias is broadcast to all four rows.",
 "The result has the shape four, two: four inputs, and two neuron outputs for each.",
 "And the first row is eight point one and minus zero point seven, exactly as before. The other three rows came in the same single operation."],
 ["X = torch.tensor([[2.0, 3.0, 5.0],", "                  [1.0, 1.0, 1.0],", "                  [0.0, 2.0, 4.0],", "                  [4.0, 0.0, 1.0]])", "Z = X @ W.T + bias", "print(Z.shape)", "print(Z)"],
 ["torch.Size([4, 2])", "tensor([[ 8.1000, -0.7000],", "        [ 1.6000,  0.3000],", "        [ 6.1000, -2.2000],", "        [ 4.1000,  3.3000]])"],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4]}, {"hl": [5], "out": 1}, {"hl": [6], "out": 5}], ch="A batch of four", pre=IMP + LAYER, maxh=5.6)
add("table", ["Step by step. Let's check the first neuron by hand, and then the shapes.",
 "Its weights are zero point five, minus one, and two. The inputs are two, three, and five.",
 "Multiply in pairs: one, minus three, and ten. The sum is eight.",
 "Add the bias, zero point one: eight point one. That matches.",
 "Now the shapes of the batch. Four by three, times three by two, gives four by two. The two inner numbers must be equal, and they disappear. The two outer numbers remain. That rule tells you the output shape of any matrix product."],
 ch="Step by step", head="Step by step: the first neuron, and the shapes", cols=["Step", "Working", "Result"], widths=[3.4, 6.2, 2.6],
 rows=[["Multiply", "0.5 x 2,  -1 x 3,  2 x 5", "1, -3, 10"], ["Add up", "1 - 3 + 10", "8"], ["Add bias", "8 + 0.1", "8.1"], ["Batch shape", "[4, 3] @ [3, 2]", "[4, 2]"]])
tips(["Result: 8.1 and -0.7; the batch has shape [4, 2]", "Tip: inner sizes must match, outer sizes remain", "Tip: * is elementwise, @ is the matrix product"],
 ["The result: eight point one, and minus zero point seven. And the batch output has the shape four, two.",
  "A tip. In a matrix product, the inner sizes must match, and the outer sizes remain.",
  "Another tip. The star is elementwise. The at sign is the matrix product. They are not interchangeable."])
mistakes(["Using * where @ is needed", "Forgetting the transpose for a batch", "Trusting a broadcast without checking the shape"],
 ["Three mistakes to avoid.", "First, using the star where the at sign is needed.",
  "Second, forgetting the transpose when the inputs are stacked in rows.",
  "Third, trusting a broadcast without checking the shape of the result."])
practice("A has shape [32, 64].\nB has shape [64, 10].\nWhat is the shape of A @ B?",
 "[32, 10]: the inner 64s match and disappear.",
 ["Your turn.", "A has the shape thirty-two, sixty-four. B has the shape sixty-four, ten. What is the shape of A at B?", "Pause and think.",
  "Thirty-two, ten.", "The inner sizes are both sixty-four, so the product is allowed, and they disappear. The outer sizes remain: thirty-two rows, and ten columns. That is a batch of thirty-two inputs passing through a layer of ten neurons."], a_at=3)

# ---------------- Lesson 3
section(3, "Autograd", "gradients without the algebra",
 ["Lesson 3. Autograd.", "To train a network, you need the gradient of the loss with respect to every weight. Until now, you found it with the chain rule, by hand. Pie Torch can do that for you."], "Lesson 3: Autograd")
add("bullets", ["Autograd is short for automatic differentiation.",
 "You mark a tensor with requires grad equals true. That tells Pie Torch: I will want a gradient for this one.",
 "From then on, every operation that uses it is recorded, like the steps of a recipe.",
 "When you call backward on the final result, Pie Torch walks through the recorded steps in reverse, applying the chain rule at each one.",
 "And the gradient appears in the dot grad attribute of the tensor you marked. This is backpropagation, from Math for A I, Unit 8. It is exactly the same mathematics, but you never write it out again."],
 ch="How autograd works", head="Autograd: automatic differentiation",
 items=["Mark a tensor: requires_grad=True", "Every operation on it is recorded", "backward() applies the chain rule in reverse", "The gradient appears in .grad"])
add("flow", ["Here is the recording for a single neuron.",
 "The weight and the bias are marked. The input and the target are plain data.",
 "The prediction is the weight times the input, plus the bias.",
 "The loss is the squared difference between the prediction and the target.",
 "Calling backward on the loss sends the gradient back along the same path, from the loss to the prediction, and from there to the weight and the bias."],
 ch="The recording", head="What gets recorded", steps=["w, b\n(marked)", "pred =\nw * x + b", "loss =\n(pred - t)²"], note="backward() runs this path in reverse", at=[1, 2, 3, 4])
worked(3, "a gradient, two ways", "y = w² + 2w,  at w = 3.\nFind dy/dw with autograd.\nThen check it by hand.", "requires_grad, backward, .grad",
 ["Let's work through an example. The function is w squared plus two w, at w equals three.",
  "We'll find the derivative with autograd. Then we'll check it by hand."])
code("One call to backward", ["Here is the program.",
 "Create w with the value three, and mark it.",
 "Compute y. This line does two things: it calculates the value, and it records the operations.",
 "Y is fifteen. And the tensor remembers that it came out of an addition. That note, grad f n, is the recording.",
 "Call backward on y.",
 "And read the gradient from w. It is eight."],
 ["w = torch.tensor(3.0, requires_grad=True)", "y = w ** 2 + 2 * w", "print(y)", "y.backward()", "print(w.grad)"],
 ["tensor(15., grad_fn=<AddBackward0>)", "tensor(8.)"],
 [None, {"hl": [0]}, {"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3]}, {"hl": [4], "out": 2}], ch="One call to backward", pre=IMP)
code("A neuron and its loss", ["Now the single neuron from the diagram.",
 "The weight is two, and the bias is one. Both are marked.",
 "The input is three, and the target is ten.",
 "The prediction is two times three plus one: seven. The loss is seven minus ten, squared: nine.",
 "One call to backward computes both gradients.",
 "The gradient for the weight is minus eighteen, and for the bias, minus six. Both are negative. So increasing either one would lower the loss, which makes sense: the prediction, seven, is too low."],
 ["w = torch.tensor(2.0, requires_grad=True)", "b = torch.tensor(1.0, requires_grad=True)", "x, t = torch.tensor(3.0), torch.tensor(10.0)", "pred = w * x + b", "loss = (pred - t) ** 2", "loss.backward()", "print(pred.item(), loss.item())", "print(w.grad, b.grad)"],
 ["7.0 9.0", "tensor(-18.) tensor(-6.)"],
 [None, {"hl": [0, 1]}, {"hl": [2]}, {"hl": [3, 4, 6], "out": 1}, {"hl": [5]}, {"hl": [7], "out": 2}], ch="A neuron and its loss", pre=IMP)
add("table", ["Step by step. Let's check all three gradients by hand.",
 "For the first function, the derivative of w squared plus two w is two w plus two. At w equals three, that is eight.",
 "For the neuron, use the chain rule. The loss is the error squared, so its derivative is two times the error: two times minus three, which is minus six.",
 "The bias is added directly to the prediction, so its gradient is that same minus six.",
 "The weight is multiplied by the input, three. So its gradient is minus six times three: minus eighteen. Autograd agrees with the algebra, every time."],
 ch="Step by step", head="Step by step: checking by hand", cols=["Gradient", "By hand", "Value"], widths=[3.2, 6.4, 2.6],
 rows=[["dy/dw", "2w + 2  at  w = 3", "8"], ["d loss / d pred", "2 x (7 - 10)", "-6"], ["d loss / d b", "-6 x 1", "-6"], ["d loss / d w", "-6 x 3", "-18"]])
tips(["Result: 8, and for the neuron, -18 and -6", "Tip: call backward on a single number, the loss", "Tip: a negative gradient means 'increase me'"],
 ["The result: eight. And for the neuron, minus eighteen and minus six.",
  "A tip. Call backward on a single number. In training, that number is the loss.",
  "Another tip. A negative gradient means: increase me, and the loss goes down."])
mistakes(["Forgetting requires_grad=True", "Reading .grad before calling backward", "Marking the data instead of the weights"],
 ["Three mistakes to avoid.", "First, forgetting requires grad equals true. Then nothing is recorded.",
  "Second, reading dot grad before calling backward. It is still empty.",
  "Third, marking the data instead of the weights. You train the weights. The data stays as it is."])
practice("w = torch.tensor(2.0, requires_grad=True)\ny = 5 * w\ny.backward()\nWhat is w.grad?",
 "tensor(5.): the slope of 5w is 5, for any w.",
 ["Your turn.", "W is a marked tensor with the value two. Y is five times w. After calling backward on y, what is w dot grad?", "Pause and think.",
  "Five.", "Y equals five w is a straight line, and its slope is five everywhere. The value of w doesn't matter here."], a_at=3)

# ---------------- Lesson 4
section(4, "The Gradient Descent Loop", "four lines that train every model",
 ["Lesson 4. The gradient descent loop.", "A gradient tells you which way is downhill. Training means taking many small steps in that direction."], "Lesson 4: The gradient descent loop")
add("flow", ["Every training loop, from this toy example to the largest language model, repeats the same four steps.",
 "Compute the loss, from the current weights.",
 "Call backward, to get the gradients.",
 "Update each weight: subtract the learning rate times its gradient.",
 "And reset the gradients to zero, ready for the next round."],
 ch="Four steps", head="The four steps of every training loop", steps=["1. Loss", "2. backward()", "3. Update", "4. Zero\nthe gradients"], note="Repeat, many times", at=[1, 2, 3, 4, 4])
add("table", ["Two of these steps need a special line in Pie Torch.",
 "The update must happen inside a block called torch dot no grad. Without it, Pie Torch would record the update itself as part of the calculation, and that makes no sense. No grad says: this is bookkeeping, don't record it.",
 "And the gradients must be reset, with grad dot zero underscore. This surprises everyone. Backward doesn't replace the old gradient. It adds to it.",
 "So if you forget to reset, each new gradient is piled on top of all the earlier ones, and the steps grow larger and larger."],
 ch="Two special lines", head="Two special lines", cols=["Line", "Why it is needed"], widths=[5.0, 7.2],
 rows=[["with torch.no_grad():", "The update is not part of the model"], ["w.grad.zero_()", "backward() adds to the old gradient"]])
worked(4, "minimise (w - 3)²", "The loss is (w - 3)².  Start at w = 0.\nRun 5 steps of gradient descent\nwith a learning rate of 0.25.", "loss, backward, update, zero",
 ["Let's work through an example. The loss is w minus three, squared, and we start at w equals zero.",
  "We'll run five steps of gradient descent, with a learning rate of zero point two five. The lowest point is at three, so that is where w should go."])
code("Five steps", ["Here is the loop.",
 "W starts at zero, and is marked.",
 "Step one: compute the loss.",
 "Step two: backward.",
 "Step three: the update, inside no grad. The minus equals changes w in place.",
 "Step four: reset the gradient.",
 "After the first step, w is one point five. The loss, measured before that step, was nine.",
 "Then two point two five, two point six two five, and after five steps, two point nine. Each step covers half of the remaining distance to three, and the loss falls from nine to almost zero."],
 ["w = torch.tensor(0.0, requires_grad=True)", "for step in range(5):", "    loss = (w - 3) ** 2", "    loss.backward()", "    with torch.no_grad():", "        w -= 0.25 * w.grad", "    w.grad.zero_()", "    print(round(w.item(), 3),", "          round(loss.item(), 3))"],
 ["1.5 9.0", "2.25 2.25", "2.625 0.562", "2.812 0.141", "2.906 0.035"],
 [None, {"hl": [0]}, {"hl": [2]}, {"hl": [3]}, {"hl": [4, 5]}, {"hl": [6]}, {"hl": [7, 8], "out": 1}, {"hl": [7, 8], "out": 5}], ch="Five steps", pre=IMP, **SIDE)
plot("The steps, on the curve", ["Here are those steps on the curve of the loss.",
 "W starts at zero, high on the left side, where the loss is nine.",
 "The first step takes it to one point five.",
 "The second, to two point two five. The curve is flatter there, so the gradient is smaller, and the step is shorter.",
 "The steps keep shrinking as w approaches the bottom, at three. Nobody told the program where the bottom is. It only ever followed the slope."],
 xr=[-1, 6, 1], yr=[0, 10, 2], xl=6.6, yl=4.6, xlabel="w", ylabel="loss",
 curves=[dict(f="(x-3)**2", col=0, dom=[-0.1, 6.0])],
 points=[dict(p=[0, 9], label="start", dir="R", col=4), dict(p=[1.5, 2.25], label="1", dir="R", col=1), dict(p=[2.25, 0.5625], label="2", dir="U", col=1), dict(p=[2.625, 0.14], col=1), dict(p=[2.906, 0.01], col=2)],
 show0=dict(curves=[0]),
 steps=[None, {"points": [0]}, {"points": [1]}, {"points": [2]}, {"points": [3, 4], "note": "Shorter and shorter steps"}])
code("Forgetting to reset", ["What happens without the reset? Let's look at the gradient alone.",
 "This loop computes the same loss three times, at the same w, and never resets.",
 "The true gradient at w equals zero is minus six.",
 "But the second call adds another minus six, and the third another. The stored value becomes minus twelve, then minus eighteen. That is wrong, and Pie Torch gives no warning."],
 ["w = torch.tensor(0.0, requires_grad=True)", "for step in range(3):", "    loss = (w - 3) ** 2", "    loss.backward()", "    print(w.grad.item())"],
 ["-6.0", "-12.0", "-18.0"],
 [None, {"hl": [1, 2, 3]}, {"hl": [4], "out": 1}, {"hl": [4], "out": 3}], ch="Forgetting to reset", pre=IMP)
add("table", ["Step by step. Let's trace the first two steps by hand.",
 "At w equals zero, the loss is nine. The gradient is two times zero minus three: minus six.",
 "The update subtracts zero point two five times minus six. That adds one point five. So w becomes one point five.",
 "At one point five, the loss is two point two five, and the gradient is minus three.",
 "The update adds zero point seven five. W becomes two point two five. The gradient halves at every step, and so does the distance to the bottom."],
 ch="Step by step", head="Step by step: two steps by hand", cols=["w", "Loss", "Gradient", "New w"], widths=[2.4, 2.6, 3.0, 4.2],
 rows=[["0", "9", "2 x (0 - 3) = -6", "0 + 1.5 = 1.5"], ["1.5", "2.25", "2 x (-1.5) = -3", "1.5 + 0.75 = 2.25"], ["2.25", "0.5625", "-1.5", "2.625"]])
tips(["Result: w moves from 0 to 2.906 in five steps", "Tip: loss, backward, update, zero. Always.", "Tip: if the loss explodes, check the reset first"],
 ["The result: w moves from zero to two point nine in five steps.",
  "A tip. Loss, backward, update, zero. Always in that order.",
  "Another tip. If the loss explodes, check the reset first, and the learning rate second."])
mistakes(["Forgetting to zero the gradients", "Updating the weights outside no_grad", "A learning rate that is far too large"],
 ["Three mistakes to avoid.", "First, forgetting to zero the gradients.",
  "Second, updating the weights outside of no grad. Pie Torch stops with an error.",
  "Third, a learning rate that is far too large. As in Math for A I, Unit 5, the steps then jump over the bottom, and the loss grows."])
practice("w = 1.0,  w.grad = 4.0,  learning rate = 0.1\nWhat is w after one update?",
 "w = 1.0 - 0.1 x 4.0 = 0.6",
 ["Your turn.", "W is one, its gradient is four, and the learning rate is zero point one. What is w after one update?", "Pause and think.",
  "Zero point six.", "The update subtracts the learning rate times the gradient: one, minus zero point one times four, which is zero point six. The gradient is positive, so w moves down."], a_at=3)

# ---------------- Lesson 5
section(5, "Real Data as Tensors", "from a dataset to a batch",
 ["Lesson 5. Real data as tensors.", "So far, you have typed every number yourself. Real data arrives in files and arrays, and has to be converted."], "Lesson 5: Real data as tensors")
add("table", ["Our dataset for the next units is a classic: one thousand seven hundred and ninety-seven small images of handwritten digits. It comes with scikit learn.",
 "Each image is eight pixels by eight. Stretched into one row, that is sixty-four numbers, each between zero, for white, and sixteen, for the darkest ink.",
 "The label is the digit that was written: a whole number from zero to nine.",
 "So the features form a table with one thousand seven hundred and ninety-seven rows and sixty-four columns. That is a two-dimensional tensor.",
 "And the labels form a vector of the same length."],
 ch="The digits", head="The dataset: handwritten digits", cols=["Part", "What it holds", "Shape"], widths=[2.6, 6.2, 3.4],
 rows=[["One image", "8 x 8 pixels, values 0 to 16", "64 numbers"], ["Features X", "One row per image", "[1797, 64]"], ["Labels y", "The digit, 0 to 9", "[1797]"]])
add("table", ["Three conversions prepare almost any dataset for a network.",
 "Torch dot from Num pie turns an array into a tensor.",
 "Dot float converts the features to float thirty-two. Num pie prefers float sixty-four, but Pie Torch layers expect thirty-two.",
 "The labels stay whole numbers, int sixty-four, because they are class numbers, not quantities.",
 "And the features are scaled to a small range. Here, dividing by sixteen puts every pixel between zero and one. You know why from Machine Learning Foundations: large inputs make gradient descent unstable."],
 ch="Three conversions", head="Three conversions", cols=["Step", "Code", "Why"], widths=[2.6, 5.4, 4.2],
 rows=[["To a tensor", "torch.from_numpy(a)", "Networks need tensors"], ["To float32", ".float()", "Layers expect float32"], ["Scale", "X / 16", "Inputs between 0 and 1"]])
add("bullets", ["One last idea: the batch.",
 "A network rarely sees the whole dataset at once, and rarely one example at a time.",
 "It works on a batch: a small group of rows, often thirty-two or sixty-four.",
 "Slicing gives you one. X, from zero to thirty-two, is the first batch, with the shape thirty-two, sixty-four.",
 "The first dimension of almost every tensor in deep learning is the batch. Unit 4 is all about choosing its size."],
 ch="Batches", head="The batch: a small group of rows",
 items=["Not the whole dataset, not one row", "A batch: often 32 or 64 rows", "X[:32] has shape [32, 64]", "The first dimension is the batch"])
worked(5, "digits through a layer", "Load the digits as tensors, and scale them.\nTake a batch of 32 images.\nPass it through an untrained layer\nof 10 neurons.  How good are its guesses?", "from_numpy, float, slicing, argmax",
 ["Let's work through an example. We'll load the digits as tensors, and scale them.",
  "Then we'll take a batch of thirty-two images, and pass it through an untrained layer of ten neurons, one per digit. How good are its guesses?"])
code("Loading and converting", ["Here is the loading.",
 "Load the digits from scikit learn.",
 "Convert the features to a float tensor, and the labels to a tensor.",
 "X has the shape one thousand seven hundred and ninety-seven, sixty-four, and the type float thirty-two.",
 "The labels are int sixty-four, and the first five are zero, one, two, three, four.",
 "Divide by sixteen. Now the largest pixel value is one."],
 DIG + ["print(X.shape, X.dtype)", "print(y.dtype, y[:5])", "X = X / 16", "print(X.max().item())"],
 ["torch.Size([1797, 64]) torch.float32", "torch.int64 tensor([0, 1, 2, 3, 4])", "1.0"],
 [None, {"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4], "out": 1}, {"hl": [5], "out": 2}, {"hl": [6, 7], "out": 3}], ch="Loading and converting", pre=IMP)
code("A batch through a layer", ["Now the layer.",
 "Fix the random seed, so that you get the same numbers.",
 "The weights: ten neurons, each with sixty-four inputs, filled with small random values. And ten biases, all zero.",
 "Take the first thirty-two images, and run them through the layer: X at W dot T, plus the bias.",
 "The output has the shape thirty-two, ten. Ten scores for each image.",
 "Arg max along dimension one picks the position of the highest score in each row. That is the layer's guess for each image.",
 "Compare the guesses with the true labels, and take the mean. The accuracy is zero point one two five: four correct out of thirty-two. With ten digits, pure guessing gives about one in ten. The layer knows nothing yet, because nobody has trained it."],
 ["torch.manual_seed(0)", "W = torch.randn(10, 64) * 0.1", "b = torch.zeros(10)", "xb, yb = X[:32], y[:32]", "out = xb @ W.T + b", "print(out.shape)", "guess = out.argmax(dim=1)", "acc = (guess == yb).float().mean()", "print(acc.item())"],
 ["torch.Size([32, 10])", "0.125"],
 [None, {"hl": [0]}, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5], "out": 1}, {"hl": [6]}, {"hl": [7, 8], "out": 2}], ch="A batch through a layer", pre=IMP + DIG + ["X = X / 16"], **SIDE)
add("table", ["Step by step. Follow the shapes through the program.",
 "The batch: thirty-two, sixty-four.",
 "The transposed weights: sixty-four, ten. The inner sizes match.",
 "The output: thirty-two, ten.",
 "Arg max removes the second dimension, and leaves thirty-two guesses.",
 "And the mean reduces those to a single number. Being able to predict every one of these shapes before you run the code is the most useful habit in deep learning."],
 ch="Step by step", head="Step by step: following the shapes", cols=["Tensor", "Shape", "Meaning"], widths=[3.6, 3.2, 5.4],
 rows=[["xb", "[32, 64]", "32 images, 64 pixels each"], ["W.T", "[64, 10]", "64 inputs, 10 neurons"], ["out", "[32, 10]", "10 scores per image"], ["guess", "[32]", "One digit per image"], ["acc", "[ ]", "One number"]])
tips(["Result: shape [32, 10], accuracy 0.125 (untrained)", "Tip: features float32, class labels int64", "Tip: predict each shape before you run the code"],
 ["The result: an output of shape thirty-two, ten, and an accuracy of zero point one two five before any training.",
  "A tip. Features are float thirty-two. Class labels are int sixty-four.",
  "Another tip. Predict each shape before you run the code. When your prediction is wrong, you have found a bug, or learned something."])
mistakes(["Leaving the features as float64", "Feeding unscaled inputs to a network", "Expecting an untrained layer to be right"],
 ["Three mistakes to avoid.", "First, leaving the features as float sixty-four. The first layer will refuse them.",
  "Second, feeding unscaled inputs to a network.",
  "Third, expecting an untrained layer to be right. Its weights are random. Training is the subject of the next two units."])
practice("A dataset has 1,000 colour images,\neach 3 channels, 28 x 28 pixels.\nWhat is the shape of a batch of 16 images?",
 "[16, 3, 28, 28]: batch, channels, height, width.",
 ["Your turn.", "A dataset has one thousand colour images, each with three channels and twenty-eight by twenty-eight pixels. What is the shape of a batch of sixteen images?", "Pause and think.",
  "Sixteen, three, twenty-eight, twenty-eight.", "The batch comes first. Then the colour channels, the height, and the width. The size of the whole dataset doesn't appear. You'll use exactly this layout in Unit 6."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 1 together.", "We'll fit a line to noisy data, using nothing but tensors and autograd."],
 ch="Putting it all together: fit a line", tag="Putting it all together", color="#ffd166", title="Fitting a Line with Autograd", sub="tensors, backward, and the loop")
add("flow", ["Here is the plan.",
 "Create fifty points that follow a line, with some noise. The true line has a slope of two, and starts at one. The program must rediscover those two numbers.",
 "Create a weight and a bias, both zero, both marked.",
 "Run the four step loop three hundred times, with the mean squared error as the loss.",
 "Then read the learned line, and use it for a prediction."],
 ch="The plan", head="The plan", steps=["1. Data:\n50 noisy points", "2. w and b,\nboth 0", "3. The loop,\n300 times", "4. Read\nthe line"], note="True line: y = 2x + 1", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: the data", ["Part one: the data.",
 "Fix the seed.",
 "Lin space gives fifty evenly spaced values from zero to four. These are the inputs.",
 "The noise: fifty random values, scaled down to zero point three.",
 "The targets: two x plus one, plus the noise. Every operation here is elementwise, on all fifty values at once.",
 "Both tensors have the shape fifty. And the first target is zero point six six, not one, because of the noise."],
 CAPD + ["print(x.shape, y.shape)", "print(round(y[0].item(), 2))"],
 ["torch.Size([50]) torch.Size([50])", "0.66"],
 [None, {"hl": [0]}, {"hl": [1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [4, 5], "out": 2}], ch="Part 1: the data", pre=IMP)
code("The complete program, part 2: training", ["Part two: training.",
 "The weight and the bias start at zero, and are marked.",
 "The prediction for all fifty points, in one line.",
 "The loss: the mean of the squared errors. That is one number, so we can call backward on it.",
 "Backward fills in both gradients.",
 "Update both, inside no grad, with a learning rate of zero point zero two.",
 "Reset both gradients.",
 "Print the loss in a few chosen rounds. It starts at thirty-one. After a single update, it is seventeen point seven. After five, one point nine. And in the last round, zero point one. It can't reach zero, because of the noise in the data."],
 CAPT, ["0 31.041", "1 17.669", "5 1.93", "299 0.102"],
 [None, {"hl": [0, 1]}, {"hl": [3]}, {"hl": [4]}, {"hl": [5]}, {"hl": [6, 7, 8]}, {"hl": [9, 10]}, {"hl": [11, 12], "out": 4}], ch="Part 2: training", pre=IMP + CAPD, **SIDE)
code("The complete program, part 3: the result", ["Part three: the result.",
 "Print the learned weight and bias.",
 "Two point zero five, and zero point nine two. The true values were two and one. The program found them, closely, from the data alone. The small difference comes from the noise.",
 "Now a prediction for x equals five, which is outside the data. No grad again, because we are using the model, not training it.",
 "Eleven point two. The true line gives eleven."],
 ["print(round(w.item(), 2), round(b.item(), 2))", "with torch.no_grad():", "    p = w * 5 + b", "print(round(p.item(), 1))"],
 ["2.05 0.92", "11.2"],
 [None, {"hl": [0]}, {"hl": [0], "out": 1}, {"hl": [1, 2, 3]}, {"hl": [3], "out": 2}], ch="Part 3: the result", pre=IMP + CAPD + [l for l in CAPT if "print" not in l and "in (0" not in l])
plot("The fitted line", ["Here is the result as a picture.",
 "The points are a sample of the fifty noisy targets.",
 "And this is the learned line. It runs through the middle of the cloud, as a good fit should.",
 "At the start of training, the line was flat, along the horizontal axis. Three hundred small steps turned it into this."],
 xr=[0, 5, 1], yr=[0, 12, 2], xl=6.6, yl=4.6, xlabel="x", ylabel="y",
 curves=[dict(f="2.05*x+0.92", col=2, dom=[0, 5])], points=CPTS, show0=dict(points=list(range(len(CPTS)))),
 steps=[None, None, {"curves": [0], "note": "y = 2.05x + 0.92"}, None])
add("table", ["Let's compare this with what you did before.",
 "In Math for A I, you derived the two gradient formulas yourself, and typed them in.",
 "Here, you only wrote the forward calculation, and called backward.",
 "For a line, the saving is small. But the same four lines will train a network with ten layers, where deriving the gradients by hand would take pages.",
 "That is why autograd changed the field: you describe the model, and the framework does the calculus."],
 ch="Before and after", head="By hand, and with autograd", cols=["", "By hand", "With autograd"], widths=[3.0, 4.6, 4.6],
 rows=[["You write", "Forward and gradients", "Forward only"], ["Gradients", "Derived on paper", "loss.backward()"], ["A deeper model", "Derive everything again", "Same four lines"]])
add("bullets", ["Here is Unit 1 in four lines.",
 "A tensor is an array with a shape. Check the shape, always.",
 "A layer is a matrix product, plus a bias.",
 "Mark the weights, call backward on the loss, and the gradients appear.",
 "And the loop is: loss, backward, update, zero."],
 ch="Unit 1 in four lines", head="Unit 1 in four lines",
 items=["A tensor is an array with a shape", "A layer is a matrix product plus a bias", "backward() on the loss gives every gradient", "The loop: loss, backward, update, zero"])
practice("In the capstone, the two zero_() lines\nare deleted by accident.\nWhat happens to the training?",
 "Gradients pile up, steps grow, the loss explodes.",
 ["One last question.", "In the program we just wrote, the two lines that reset the gradients are deleted by accident. What happens to the training?", "Pause and think.",
  "The gradients pile up, and the loss explodes.", "Each call to backward adds to the stored gradients. So the updates use the sum of all the gradients so far, the steps grow instead of shrinking, and the line swings further and further away from the data."], a_at=3)
add("outro", ["That's Unit 1. You can create tensors and read their shapes, run a layer on a whole batch, and let autograd compute any gradient. And you have written the loop that trains every model in this course.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, Unit 2: building neural networks. You'll stack layers into a real network with Pie Torch's building blocks, and see why activation functions are what make a network deep."], next="Next: Unit 2, Building Neural Networks")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix", "graph"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
