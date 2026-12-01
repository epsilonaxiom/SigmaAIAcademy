from dl_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="dl_u6", course=COURSE, unit_no=6, unit="Convolutional Neural Networks", units=UNITS,
 title="Deep Learning and Neural Networks, Unit 6: Convolutional Neural Networks (CNNs) in PyTorch",
 summary="Build your first convolutional neural network in PyTorch. See why a fully connected network throws away the layout of an image, compute a convolution by hand with a small kernel, then let nn.Conv2d learn its own kernels. Learn how channels, kernel size and padding set the shape of a feature map, how weight sharing keeps the parameter count tiny, and how nn.MaxPool2d and nn.Flatten connect convolution layers to a classifier. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program: a CNN that reads handwritten digits as well as the fully connected network with fewer than half the parameters. Every program shown has been run, and its real output is on screen.",
 prev="Deep Learning and Neural Networks, Unit 5: Regularizing Deep Networks", next="Deep Learning and Neural Networks, Unit 7: Sequences, Embeddings and Attention",
 tags="convolutional neural network, CNN PyTorch, nn.Conv2d, convolution explained, kernel filter, feature map, padding, max pooling, nn.MaxPool2d, nn.Flatten, weight sharing, image classification PyTorch, handwritten digits CNN, deep learning course, PyTorch for beginners, Sigma AI Academy",
 hashtags="#DeepLearning #PyTorch #CNN",
 thumb=("DEEP LEARNING  ·  UNIT 6", "BUILD", "A CNN", "kernels, feature maps, pooling"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
IMP = ["import torch", "from torch import nn", "import torch.nn.functional as F", "from torch.utils.data import (", "    TensorDataset, DataLoader)", "from sklearn.model_selection import (", "    train_test_split)"]
DIG = ["from sklearn.datasets import load_digits", "d = load_digits()", "X = torch.from_numpy(d.data).float() / 16", "y = torch.from_numpy(d.target)"]
VIEW = ["X = X.view(-1, 1, 8, 8)"]
EDGE = ["img = torch.tensor([[0., 0, 9, 9, 9]] * 5)", "k = torch.tensor([[-1., 0, 1]] * 3)"]
COUNT = ["def count(m):", "    return sum(p.numel()", "               for p in m.parameters())"]
NET = ["def make_cnn():", "    return nn.Sequential(", "        nn.Conv2d(1, 8, kernel_size=3),", "        nn.ReLU(),", "        nn.Conv2d(8, 16, kernel_size=3),", "        nn.ReLU(),", "        nn.MaxPool2d(2),", "        nn.Flatten(),", "        nn.Linear(64, 10))"]
SPLIT = ["Xtr, Xte, ytr, yte = train_test_split(", "    X, y, test_size=0.2, random_state=0)"]
TOOLS = ["loss_fn = nn.CrossEntropyLoss()", "train_ds = TensorDataset(Xtr, ytr)", "loader = DataLoader(train_ds, batch_size=32,", "                    shuffle=True)"]
ACC = ["def accuracy(model, X, y):", "    model.eval()", "    with torch.no_grad():", "        out = model(X)", "    hits = (out.argmax(dim=1) == y).float()", "    return round(hits.mean().item(), 3)"]
TRAIN = ["def train(model):", "    opt = torch.optim.Adam(", "        model.parameters(), lr=0.01)", "    for epoch in range(15):", "        model.train()", "        for xb, yb in loader:", "            loss = loss_fn(model(xb), yb)", "            opt.zero_grad()", "            loss.backward()", "            opt.step()"]
BASE = IMP + DIG + VIEW + COUNT + NET + SPLIT + TOOLS + ACC + TRAIN
RUNCNN = ["torch.manual_seed(0)", "cnn = make_cnn()", "train(cnn)"]
MLP = ["def make_mlp():", "    return nn.Sequential(", "        nn.Flatten(),", "        nn.Linear(64, 64), nn.ReLU(),", "        nn.Linear(64, 10))"]
RUNMLP = ["torch.manual_seed(0)", "mlp = make_mlp()", "train(mlp)"]
CLS = ["class DigitCNN(nn.Module):", "    def __init__(self):", "        super().__init__()", "        self.conv1 = nn.Conv2d(1, 8, 3)", "        self.conv2 = nn.Conv2d(8, 16, 3)", "        self.pool = nn.MaxPool2d(2)", "        self.out = nn.Linear(64, 10)", "    def forward(self, x):", "        x = torch.relu(self.conv1(x))", "        x = torch.relu(self.conv2(x))", "        x = self.pool(x)", "        x = x.flatten(start_dim=1)", "        return self.out(x)"]
CAPTRAIN = ["torch.manual_seed(0)", "model = DigitCNN()", "opt = torch.optim.Adam(model.parameters(),", "                       lr=0.01)", "for epoch in range(15):", "    model.train()", "    total = 0.0", "    for xb, yb in loader:", "        loss = loss_fn(model(xb), yb)", "        opt.zero_grad()", "        loss.backward()", "        opt.step()", "        total += loss.item() * len(yb)", "    if epoch % 2 == 0:", "        print(epoch,", "              round(total / len(ytr), 3))"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Deep Learning and Neural Networks, Unit 6: convolutional neural networks.",
 "So far, every network you've built has treated an image as a plain list of sixty-four numbers. In this unit, you'll build a network that knows an image is a grid, and looks at it the way we do: one small patch at a time.",
 "First, images as grids, and what a fully connected layer misses.",
 "Then the convolution itself, computed by hand.",
 "The layer that learns its own kernels: n n dot Conv 2 d.",
 "Pooling and flattening.",
 "And finally, training a convolutional network.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 6: Convolutional Neural Networks",
 topics=["1  Images as grids", "2  The convolution", "3  nn.Conv2d", "4  Pooling and flattening", "5  Training a CNN"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Images as Grids", "what a fully connected layer misses",
 ["Lesson 1. Images as grids.", "Before we build anything new, let's see what is wrong with what we have."], "Lesson 1: Images as grids")
add("bullets", ["Our digit images are eight pixels high and eight wide. To feed them to a linear layer, we unrolled each one into a row of sixty-four numbers.",
 "That throws away the layout. To a linear layer, pixel ten and pixel eleven are no more related than pixel ten and pixel sixty.",
 "In fact, you could shuffle the sixty-four pixels into any fixed order, and a fully connected network would learn exactly as well. It never knew which pixels were neighbors.",
 "It also has to learn everything separately for every position. A stroke in the top left corner, and the same stroke in the bottom right, use completely different weights.",
 "And it doesn't scale. A small color photo has one hundred and fifty thousand numbers. A first layer of one thousand neurons would need one hundred and fifty million weights."],
 ch="What is lost", head="What a fully connected layer misses",
 items=["Flattening throws away the layout", "Neighboring pixels are not special", "Every position is learned separately", "A photo would need 150 million weights"])
add("bullets", ["A convolutional network is built on two ideas instead.",
 "First, look locally. A small detector looks at one little patch of the image at a time, say three pixels by three.",
 "Second, share. The same detector is used at every position of the image. What it learns in one corner, it knows everywhere.",
 "The result is a network with far fewer parameters, that doesn't care exactly where in the image a shape appears.",
 "A convolutional neural network is called a C N N for short."],
 ch="Two ideas", head="Two ideas behind a CNN",
 items=["Look locally: one small patch at a time", "Share: the same detector everywhere", "Far fewer parameters", "CNN: convolutional neural network"])
add("table", ["To keep the layout, PyTorch stores a batch of images as a tensor with four dimensions.",
 "The first is the batch: how many images.",
 "The second is the channels. A gray image has one channel. A color image has three: red, green, and blue.",
 "The third and fourth are the height, and the width.",
 "The order is always the same: batch, channels, height, width. For our digits, that will be one thousand seven hundred and ninety-seven, one, eight, eight."],
 ch="Four dimensions", head="A batch of images: four dimensions", cols=["Dimension", "Meaning", "Our digits"], widths=[3.4, 5.4, 3.4],
 rows=[["N", "Images in the batch", "1797"], ["C", "Channels: 1 gray, 3 color", "1"], ["H", "Height in pixels", "8"], ["W", "Width in pixels", "8"]])
worked(1, "from rows to grids", "Turn the digits from 1797 rows of 64 numbers\ninto 1797 grids of 8 by 8,\nand look at one image and one patch.", "X.view(-1, 1, 8, 8)",
 ["Let's work through an example. We'll turn the digits from rows of sixty-four numbers back into grids of eight by eight.",
  "Then we'll look at one image as a grid, and cut a small patch out of it, exactly as a convolution will."])
code("Reshape to N, C, H, W", ["Load the digits, as in every unit.",
 "The shape is one thousand seven hundred and ninety-seven rows of sixty-four.",
 "View reshapes the tensor without copying it. Minus one means: work this dimension out for me. Then one channel, eight rows, and eight columns.",
 "Now the shape has four dimensions: batch, channels, height, width."],
 DIG + ["print(X.shape)", "X = X.view(-1, 1, 8, 8)", "print(X.shape)"],
 ["torch.Size([1797, 64])", "torch.Size([1797, 1, 8, 8])"],
 [{"hl": [0, 1, 2, 3]}, {"hl": [4], "out": 1}, {"hl": [5]}, {"hl": [6], "out": 2}], ch="Reshape to N, C, H, W", pre=IMP, maxh=5.6)
code("One image as a grid", ["Take image zero, channel zero. We multiply by sixteen to get back the original whole numbers.",
 "Print it row by row.",
 "Zero is a dark pixel, and sixteen is the brightest. Look at the shape the large numbers make: a ring, with zeros in the middle.",
 "And the label confirms it. This is a zero."],
 ["img = (X[0, 0] * 16).int()", "for row in img:", "    print(row.tolist())", "print(y[0].item())"],
 ["[0, 0, 5, 13, 9, 1, 0, 0]", "[0, 0, 13, 15, 10, 15, 5, 0]", "[0, 3, 15, 2, 0, 11, 8, 0]", "[0, 4, 12, 0, 0, 8, 8, 0]", "[0, 5, 8, 0, 0, 9, 8, 0]", "[0, 4, 11, 0, 1, 12, 7, 0]", "[0, 2, 14, 5, 10, 12, 0, 0]", "[0, 0, 6, 13, 10, 0, 0, 0]", "0"],
 [{"hl": [0]}, {"hl": [1, 2], "out": 8}, {"hl": [1, 2], "out": 8}, {"hl": [3], "out": 9}], ch="One image as a grid", pre=IMP + DIG + VIEW, side=True, maxh=6.2, y=-0.6, csc=1.0)
code("One patch", ["Now cut out a patch: rows two to four, and columns one to three.",
 "Three rows of three numbers.",
 "Read down the middle column: fifteen, twelve, eight. That is a piece of the left side of the zero. Bright in the middle, dark on the right. A convolution looks at the image through windows like this one."],
 ["patch = img[2:5, 1:4]", "for row in patch:", "    print(row.tolist())"],
 ["[3, 15, 2]", "[4, 12, 0]", "[5, 8, 0]"],
 [{"hl": [0]}, {"hl": [1, 2], "out": 3}, {"hl": [1, 2], "out": 3}], ch="One patch", pre=IMP + DIG + VIEW + ["img = (X[0, 0] * 16).int()"])
add("table", ["Step by step.",
 "Before, each image was a row of sixty-four numbers.",
 "View gave it back its layout: one channel, eight rows, eight columns. Not one number changed.",
 "And a patch is simply a slice of rows, and a slice of columns."],
 ch="Step by step", head="Step by step: from rows to grids", cols=["Step", "Code", "Shape"], widths=[3.2, 5.6, 3.6],
 rows=[["Flat", "X", "[1797, 64]"], ["Grid", "X.view(-1, 1, 8, 8)", "[1797, 1, 8, 8]"], ["One patch", "img[2:5, 1:4]", "[3, 3]"]])
tips(["Result: a tensor of shape [1797, 1, 8, 8]", "Tip: the order is N, C, H, W", "Tip: -1 lets view work out one dimension"],
 ["The result: a tensor of one thousand seven hundred and ninety-seven images, each with one channel, eight by eight.",
  "A tip. The order is always batch, channels, height, width.",
  "Another tip. Minus one lets view work out one dimension by itself."])
mistakes(["Leaving out the channel dimension", "Putting the channels last", "Passing a single image without a batch"],
 ["Three mistakes to avoid.", "First, leaving out the channel dimension. Even a gray image needs it, with a size of one.",
  "Second, putting the channels last. Many image libraries do, and PyTorch wants them second.",
  "Third, passing a single image without a batch dimension. Slice with zero colon one, and you keep it."])
practice("A batch holds 32 color photos,\neach 64 pixels high and 48 wide.\nWhat is the shape of the tensor?",
 "[32, 3, 64, 48]",
 ["Your turn.", "A batch holds thirty-two color photos, each sixty-four pixels high, and forty-eight wide. What is the shape of the tensor?", "Pause and think.",
  "Thirty-two, three, sixty-four, forty-eight.", "Batch first, then three color channels, then the height, then the width."], a_at=3)

# ---------------- Lesson 2
section(2, "The Convolution", "slide a kernel, multiply, add",
 ["Lesson 2. The convolution.", "The operation at the heart of this unit is simple enough to do by hand. So let's do it by hand."], "Lesson 2: The convolution")
add("flow", ["A convolution needs two things: an image, and a small grid of weights, called a kernel, or a filter.",
 "Place the kernel on the top left corner of the image. It covers one patch.",
 "Multiply each pixel of the patch by the weight that lies on top of it, and add everything up. That gives one number.",
 "Slide the kernel one step to the right, and do it again. At the end of the row, move down, and carry on.",
 "All those numbers, laid out in the same order, form a new grid. It is called a feature map."],
 ch="How it works", head="A convolution", steps=["Place the\nkernel", "Multiply\nand add", "Slide\none step", "A feature\nmap"], note="The same kernel at every position", at=[1, 2, 3, 4, 4])
add("bullets", ["How big is the feature map?",
 "A three by three kernel fits in three positions across an image five pixels wide: on the left, in the middle, and on the right.",
 "In general, the output size is the input size, minus the kernel size, plus one.",
 "So an eight by eight digit, with a three by three kernel, gives a six by six feature map.",
 "Every convolution without padding shrinks the image a little. We'll come back to padding in lesson 3."],
 ch="Output size", head="How big is the feature map?",
 items=["Width 5, kernel 3: three positions", "output = input - kernel + 1", "8 by 8 image, 3 by 3 kernel: 6 by 6", "Each convolution shrinks the image"])
code("By hand: one patch at a time", ["Here is a tiny image, five by five. Every row is the same: two dark pixels, then three bright ones. So there is a vertical edge in it.",
 "And a kernel, three by three. Every row is minus one, zero, one. It subtracts the pixels on its left from the pixels on its right.",
 "Take the top left patch, multiply it by the kernel, and add up. The right column of the patch holds three nines, so the answer is twenty-seven. The kernel is sitting on the edge.",
 "Now the top right patch. It is all nines. Minus twenty-seven on the left, plus twenty-seven on the right: zero. No edge here."],
 EDGE + ["patch = img[0:3, 0:3]", "print((patch * k).sum().item())", "patch = img[0:3, 2:5]", "print((patch * k).sum().item())"],
 ["27.0", "0.0"],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [2, 3], "out": 1}, {"hl": [4, 5], "out": 2}], ch="By hand", pre=IMP, maxh=5.6)
code("F.conv2d does the sliding", ["PyTorch does all the sliding for us, with the function conv 2 d.",
 "It wants four dimensions for the image: one image, one channel, five by five. And four for the kernel: one kernel, one channel, three by three.",
 "The result is one feature map, three by three. Five, minus three, plus one.",
 "And here it is. Twenty-seven wherever the kernel sat on the edge. Zero where the image was flat.",
 "So this kernel is an edge detector. Its feature map answers one question, at every position: is there a dark to bright edge here?"],
 ["out = F.conv2d(img.view(1, 1, 5, 5),", "               k.view(1, 1, 3, 3))", "print(out.shape)", "for row in out[0, 0]:", "    print(row.tolist())"],
 ["torch.Size([1, 1, 3, 3])", "[27.0, 27.0, 0.0]", "[27.0, 27.0, 0.0]", "[27.0, 27.0, 0.0]"],
 [{"hl": [0, 1]}, {"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [3, 4], "out": 4}, {"hl": [3, 4], "out": 4}], ch="F.conv2d", pre=IMP + EDGE, maxh=5.6)
worked(2, "an edge detector on a digit", "Slide the kernel  [-1, 0, 1]  (three rows)\nover the handwritten zero from lesson 1,\nand read the feature map.", "F.conv2d(image, kernel)",
 ["Let's work through an example. We'll slide the same kernel over the handwritten zero from lesson 1.",
  "Then we'll read the feature map, and see what the kernel found in the image."])
code("The kernel on a real digit", ["X zero colon one is the first image, with its batch dimension kept.",
 "The feature map is six by six, as the rule predicted.",
 "We scale it back to whole numbers, and print it.",
 "Look at the third row. It starts with thirty-five: a strong dark to bright edge. That is the left side of the zero's left stroke.",
 "Then minus thirty-five. A negative value means bright to dark: the right side of that same stroke.",
 "Then twenty-six, and minus twenty-eight: the two sides of the right stroke. One small kernel has traced the outline of the digit."],
 ["out = F.conv2d(X[0:1], k.view(1, 1, 3, 3))", "print(out.shape)", "out = (out[0, 0] * 16).round().int()", "for row in out:", "    print(row.tolist())"],
 ["torch.Size([1, 1, 6, 6])", "[33, 27, -14, -3, -6, -27]", "[40, 10, -30, 17, 11, -34]", "[35, -10, -35, 26, 24, -28]", "[31, -13, -30, 29, 22, -29]", "[33, -6, -22, 28, 4, -33]", "[31, 12, -10, 6, -14, -24]"],
 [{"hl": [0]}, {"hl": [1], "out": 1}, {"hl": [2, 3, 4], "out": 7}, {"hl": [3, 4], "out": 7}, {"hl": [3, 4], "out": 7}, {"hl": [3, 4], "out": 7}], ch="The kernel on a real digit", pre=IMP + DIG + VIEW + EDGE, maxh=5.6)
add("table", ["Step by step, along the third row of the feature map.",
 "At the first position, the kernel sits where the background meets the left stroke. Dark to bright: plus thirty-five.",
 "Two steps further, it sits where the stroke meets the hollow middle. Bright to dark: minus thirty-five.",
 "Then the hollow meets the right stroke: plus twenty-six.",
 "And the right stroke meets the background: minus twenty-eight."],
 ch="Step by step", head="Step by step: one row of the feature map", cols=["Position", "What the kernel sees", "Output"], widths=[2.6, 6.6, 2.6],
 rows=[["1", "Background, then stroke", "35"], ["3", "Stroke, then hollow", "-35"], ["4", "Hollow, then stroke", "26"], ["6", "Stroke, then background", "-28"]])
tips(["Result: a 6 by 6 map of left-right edges", "Tip: a large value means the pattern is here", "Tip: output = input - kernel + 1"],
 ["The result: a six by six feature map, that marks the left to right edges of the digit.",
  "A tip. Read a feature map like this: a large value means, the kernel's pattern is here.",
  "Another tip. The output size is the input size, minus the kernel size, plus one."])
mistakes(["Expecting the output to keep its size", "Passing a 2D image to conv2d", "Thinking a kernel sees the whole image"],
 ["Three mistakes to avoid.", "First, expecting the output to keep the size of the input. Without padding, it shrinks.",
  "Second, passing a two dimensional image to conv 2 d. It needs all four dimensions.",
  "Third, thinking that a kernel sees the whole image. It only ever sees one patch at a time."])
practice("A 28 by 28 image goes through a\nconvolution with a 5 by 5 kernel.\nHow big is the feature map?",
 "24 by 24:   28 - 5 + 1 = 24",
 ["Your turn.", "A twenty-eight by twenty-eight image goes through a convolution with a five by five kernel. How big is the feature map?", "Pause and think.",
  "Twenty-four by twenty-four.", "Twenty-eight, minus five, plus one, is twenty-four."], a_at=3)

# ---------------- Lesson 3
section(3, "nn.Conv2d", "kernels that the network learns",
 ["Lesson 3. The layer n n dot Conv 2 d.", "We chose that edge detector by hand. A convolutional network doesn't. It learns its own kernels."], "Lesson 3: nn.Conv2d")
add("bullets", ["Here is the key idea. The nine numbers in a kernel are just weights.",
 "So we can start them at random, and let gradient descent adjust them, exactly as it adjusts the weights of a linear layer.",
 "One kernel can only look for one pattern. So a convolution layer holds several kernels, and each one produces its own feature map.",
 "Those feature maps are stacked, as the channels of the output. Eight kernels in, eight channels out.",
 "During training, the kernels turn into whatever detectors help with the task: edges, corners, curves."],
 ch="Learned kernels", head="Kernels are weights",
 items=["A kernel is nine weights", "Start at random; learn by gradient descent", "Several kernels: several feature maps", "8 kernels give 8 output channels"])
code("A convolution layer", ["Conv 2 d takes the number of input channels, the number of output channels, and the kernel size. One channel in, for our gray images. Eight out. Kernels of three by three.",
 "Its weight has the shape eight, one, three, three: eight kernels, each with one channel, each three by three.",
 "And it has one bias per kernel.",
 "Pass in five images.",
 "Out come five images, with eight channels each, six by six. Each channel is the feature map of one kernel."],
 ["torch.manual_seed(0)", "conv = nn.Conv2d(1, 8, kernel_size=3)", "print(conv.weight.shape)", "print(conv.bias.shape)", "out = conv(X[:5])", "print(out.shape)"],
 ["torch.Size([8, 1, 3, 3])", "torch.Size([8])", "torch.Size([5, 8, 6, 6])"],
 [{"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4], "out": 2}, {"hl": [5], "out": 3}], ch="A convolution layer", pre=IMP + DIG + VIEW, maxh=5.6)
add("bullets", ["Now count the parameters of that layer.",
 "Eight kernels of nine weights are seventy-two weights. Plus eight biases: eighty parameters.",
 "And notice what does not appear in that sum: the size of the image. The same eighty parameters would process an image of eight by eight, or of one thousand by one thousand.",
 "That is weight sharing. One kernel is reused at every position.",
 "A convolution layer is followed by ReLU, like any other layer. Negative responses become zero."],
 ch="Weight sharing", head="Weight sharing",
 items=["8 kernels x 9 weights + 8 biases = 80", "The image size is not in the sum", "One kernel, reused at every position", "Then ReLU, as after any layer"])
code("Padding keeps the size", ["Without padding, every convolution shrinks the image, and the pixels at the border are seen less often than those in the middle.",
 "Padding equals one surrounds the image with one ring of zeros before the kernel slides.",
 "Now a three by three kernel gives an output as large as the input: eight by eight.",
 "For small images like ours, we can afford to shrink, and we'll leave padding out. In deep networks for real photos, padding of one with three by three kernels is the usual choice."],
 ["conv = nn.Conv2d(1, 8, kernel_size=3,", "                 padding=1)", "print(conv(X[:5]).shape)"],
 ["torch.Size([5, 8, 8, 8])"],
 [None, {"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [2], "out": 1}], ch="Padding", pre=IMP + DIG + VIEW)
worked(3, "two layers, counted", "Stack  Conv2d(1, 8, 3)  and  Conv2d(8, 16, 3).\nCount the parameters of each,\nand find the shape that comes out.", "channels in, channels out, kernel size",
 ["Let's work through an example. We'll stack two convolution layers: one from one channel to eight, and one from eight channels to sixteen.",
  "We'll count the parameters of each, find the shape that comes out, and compare with a fully connected layer."])
code("Two layers, counted", ["A small helper, count, adds up the number of values in every parameter of a module.",
 "The first layer: one channel in, eight out.",
 "The second layer: eight channels in, sixteen out. The input channels of a layer must match the output channels of the one before.",
 "Eighty parameters in the first layer, and one thousand one hundred and sixty-eight in the second.",
 "Pass five images through both. Eight by eight becomes six by six, and then four by four, with sixteen channels.",
 "For comparison, a linear layer that turned sixty-four pixels into as many values as the first layer produces would need eighteen thousand seven hundred and twenty parameters. The convolution needs eighty."],
 COUNT + ["conv1 = nn.Conv2d(1, 8, kernel_size=3)", "conv2 = nn.Conv2d(8, 16, kernel_size=3)", "print(count(conv1), count(conv2))", "out = conv2(conv1(X[:5]))", "print(out.shape)", "lin = nn.Linear(64, 8 * 6 * 6)", "print(count(lin))"],
 ["80 1168", "torch.Size([5, 16, 4, 4])", "18720"],
 [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4]}, {"hl": [5], "out": 1}, {"hl": [6, 7], "out": 2}, {"hl": [8, 9], "out": 3}], ch="Two layers, counted", pre=IMP + DIG + VIEW, maxh=5.9)
add("table", ["Step by step. Where do one thousand one hundred and sixty-eight parameters come from?",
 "In the second layer, each kernel looks at all eight input channels at once. So one kernel is eight, times three, times three: seventy-two weights.",
 "There are sixteen kernels: one thousand one hundred and fifty-two weights.",
 "Plus one bias for each kernel: sixteen.",
 "In total, one thousand one hundred and sixty-eight."],
 ch="Step by step", head="Step by step: Conv2d(8, 16, 3)", cols=["Part", "Calculation", "Count"], widths=[4.2, 5.0, 2.8],
 rows=[["One kernel", "8 x 3 x 3", "72"], ["Sixteen kernels", "16 x 72", "1152"], ["Biases", "one per kernel", "16"], ["Total", "1152 + 16", "1168"]])
tips(["Result: 80 and 1,168 parameters; [5, 16, 4, 4]", "Tip: parameters = out x (in x k x k) + out", "Tip: each kernel spans all input channels"],
 ["The result: eighty, and one thousand one hundred and sixty-eight parameters, and an output of five images, with sixteen channels, four by four.",
  "A tip. The parameters of a convolution layer are: output channels, times input channels times kernel height times kernel width, plus one bias per output channel.",
  "Another tip. Each kernel spans all the input channels."])
mistakes(["Mismatched channels between layers", "Confusing channels with image size", "Forgetting ReLU between convolutions"],
 ["Three mistakes to avoid.", "First, mismatched channels. If one layer puts out eight channels, the next must take in eight.",
  "Second, confusing the channels with the image size. Conv 2 d never asks for the height or the width.",
  "Third, forgetting ReLU between two convolutions. Without it, the two layers collapse into one."])
practice("How many parameters does\nnn.Conv2d(3, 10, kernel_size=5)\nhave?",
 "760:   10 x (3 x 5 x 5) + 10",
 ["Your turn.", "How many parameters does a Conv 2 d layer have, with three input channels, ten output channels, and a kernel size of five?", "Pause and think.",
  "Seven hundred and sixty.", "Each kernel has three times five times five, seventy-five weights. Ten kernels make seven hundred and fifty. Plus ten biases."], a_at=3)

# ---------------- Lesson 4
section(4, "Pooling and Flattening", "from feature maps to class scores",
 ["Lesson 4. Pooling and flattening.", "Convolution layers produce feature maps. To classify, we still need ten scores. Two small layers build the bridge."], "Lesson 4: Pooling and flattening")
add("bullets", ["The first is max pooling.",
 "It cuts each feature map into blocks of two by two, and keeps only the largest value in each block.",
 "So the height and the width are halved. A four by four map becomes two by two.",
 "A max pooling layer has no parameters at all. There is nothing to learn.",
 "And it adds a little tolerance. If a pattern moves by one pixel, the largest value in its block often stays the same."],
 ch="Max pooling", head="Max pooling",
 items=["Blocks of 2 by 2: keep the largest value", "Height and width are halved", "No parameters", "Tolerates small shifts"])
code("Max pooling on a small grid", ["Here is a four by four grid.",
 "Max Pool 2 d, with a size of two.",
 "It needs four dimensions, like every image layer.",
 "The top left block holds one, three, four, and two. The largest is four.",
 "The bottom right block holds five, six, seven, and three. The largest is seven. Sixteen numbers have become four: the strongest response in each region."],
 ["t = torch.tensor([[1., 3, 2, 0],", "                  [4, 2, 1, 1],", "                  [0, 1, 5, 6],", "                  [2, 0, 7, 3]])", "pool = nn.MaxPool2d(2)", "out = pool(t.view(1, 1, 4, 4))", "for row in out[0, 0]:", "    print(row.tolist())"],
 ["[4.0, 2.0]", "[2.0, 7.0]"],
 [{"hl": [0, 1, 2, 3]}, {"hl": [4]}, {"hl": [5]}, {"hl": [6, 7], "out": 1}, {"hl": [6, 7], "out": 2}], ch="Max pooling on a small grid", pre=IMP, maxh=5.6)
add("flow", ["Now we can lay out a complete convolutional network.",
 "Convolution and ReLU, once or several times. These layers find patterns.",
 "Max pooling shrinks the feature maps.",
 "Flatten unrolls what is left into one row of numbers per image.",
 "And a linear layer turns that row into ten scores, one for each digit. The front of the network finds features. The end of it classifies them."],
 ch="The layout", head="The layout of a CNN", steps=["Conv +\nReLU", "Max\npooling", "Flatten", "Linear:\n10 scores"], note="Find features, then classify", at=[1, 2, 3, 4, 4])
worked(4, "tracing the shapes", "Build a CNN for the digits:\nconv 8, conv 16, pool, flatten, linear.\nTrace the shape of a batch, layer by layer.", "print the shape after each layer",
 ["Let's work through an example. We'll build a convolutional network for the digits: two convolutions, a pooling layer, flatten, and a linear layer.",
  "Then we'll follow the shape of a batch through every layer, one at a time."])
code("The network", ["Here is the network, as a Sequential.",
 "A convolution from one channel to eight, and ReLU.",
 "A convolution from eight channels to sixteen, and ReLU.",
 "Max pooling.",
 "Flatten.",
 "And a linear layer, from sixty-four values to ten scores. Where does sixty-four come from? Let's trace it."],
 NET, [],
 [None, {"hl": [2, 3]}, {"hl": [4, 5]}, {"hl": [6]}, {"hl": [7]}, {"hl": [8]}], ch="The network", pre=IMP, maxh=5.6)
code("Tracing the shapes", ["Build the model, and take five images.",
 "A Sequential can be looped over, layer by layer. We pass the batch through one layer at a time, and print the layer's name, and the shape that comes out.",
 "The first convolution: eight channels, six by six. ReLU doesn't change a shape.",
 "The second convolution: sixteen channels, four by four.",
 "Max pooling halves that: two by two.",
 "Flatten: sixteen channels, times two, times two, is sixty-four values per image. That is the sixty-four in the linear layer.",
 "And the linear layer gives ten scores per image."],
 ["torch.manual_seed(0)", "model = make_cnn()", "h = X[:5]", "for layer in model:", "    h = layer(h)", "    print(type(layer).__name__,", "          tuple(h.shape))"],
 ["Conv2d (5, 8, 6, 6)", "ReLU (5, 8, 6, 6)", "Conv2d (5, 16, 4, 4)", "ReLU (5, 16, 4, 4)", "MaxPool2d (5, 16, 2, 2)", "Flatten (5, 64)", "Linear (5, 10)"],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5, 6]}, {"hl": [5, 6], "out": 2}, {"hl": [5, 6], "out": 4}, {"hl": [5, 6], "out": 5}, {"hl": [5, 6], "out": 6}, {"hl": [5, 6], "out": 7}], ch="Tracing the shapes", pre=IMP + DIG + VIEW + NET, side=True, maxh=6.2, y=-0.6, csc=1.0)
add("table", ["Step by step, with the parameters of each layer.",
 "The first convolution: eighty parameters.",
 "The second: one thousand one hundred and sixty-eight.",
 "Pooling and flatten have none.",
 "The linear layer: sixty-four times ten weights, plus ten biases, six hundred and fifty. In total, one thousand eight hundred and ninety-eight parameters. The fully connected network of Unit 4 had four thousand eight hundred and ten."],
 ch="Step by step", head="Step by step: shapes and parameters", cols=["Layer", "Output shape", "Parameters"], widths=[4.4, 4.2, 3.4],
 rows=[["Conv2d(1, 8, 3)", "8 x 6 x 6", "80"], ["Conv2d(8, 16, 3)", "16 x 4 x 4", "1168"], ["MaxPool2d, Flatten", "64", "0"], ["Linear(64, 10)", "10", "650"]])
tips(["Result: 1,898 parameters, 10 scores", "Tip: print the shape after every layer", "Tip: Flatten size = channels x height x width"],
 ["The result: a network of one thousand eight hundred and ninety-eight parameters, that turns an image into ten scores.",
  "A tip. When you design a network, print the shape after every layer.",
  "Another tip. The size after flatten is the channels, times the height, times the width."])
mistakes(["Guessing the input size of the Linear layer", "Forgetting Flatten before Linear", "Pooling until nothing is left"],
 ["Three mistakes to avoid.", "First, guessing the input size of the linear layer. Trace the shapes, and you'll know it.",
  "Second, forgetting flatten before the linear layer.",
  "Third, pooling too often. Each pooling halves the image, and an eight by eight image doesn't survive many."])
practice("A feature map has shape  [32, 28, 28]\n(channels, height, width).\nAfter  MaxPool2d(2)  and  Flatten,\nhow many values per image?",
 "6272:   32 x 14 x 14",
 ["Your turn.", "A feature map has thirty-two channels, and is twenty-eight by twenty-eight. After max pooling with a size of two, and flatten, how many values are there per image?", "Pause and think.",
  "Six thousand two hundred and seventy-two.", "Pooling halves the height and the width, to fourteen by fourteen. Thirty-two, times fourteen, times fourteen."], a_at=3)

# ---------------- Lesson 5
section(5, "Training a CNN", "the same loop, a different model",
 ["Lesson 5. Training a convolutional network.", "Here is the good news. You already know how to do this."], "Lesson 5: Training a CNN")
add("table", ["Compare training this network with training the fully connected one from Unit 4.",
 "The data has a different shape: grids instead of rows.",
 "The model is different.",
 "And everything else is identical. The same loss, the same optimizer, the same Data Loader, the same five lines in the loop.",
 "That is the payoff for learning the training loop properly. From now on, a new kind of network is only a new model."],
 ch="What changes", head="What changes, and what doesn't", cols=["", "Unit 4", "Unit 6"], widths=[3.4, 4.4, 4.4],
 rows=[["Data shape", "[N, 64]", "[N, 1, 8, 8]"], ["Model", "Linear layers", "Conv, pool, Linear"], ["Loss", "CrossEntropyLoss", "The same"], ["Optimizer, loop", "Adam, mini-batches", "The same"]])
code("The tools", ["Here are the tools, all familiar.",
 "Split off twenty percent of the grids as a test set.",
 "The loss, and a shuffled loader, with batches of thirty-two.",
 "The accuracy function, from Unit 3."],
 SPLIT + TOOLS + ACC, [],
 [None, {"hl": [0, 1]}, {"hl": [2, 3, 4, 5]}, {"hl": [6, 7, 8, 9, 10, 11]}], ch="The tools", pre=IMP + DIG + VIEW, maxh=5.9)
code("Train it", ["The function train is the mini batch loop from Unit 4, with Adam, for fifteen epochs.",
 "The five lines, unchanged. Each x b is now a batch of grids, thirty-two, one, eight, eight.",
 "Fix the seed, build the network, and train it.",
 "On the training set, it reads ninety-nine point nine percent correctly.",
 "And on the test set, ninety-seven and a half percent."],
 TRAIN + RUNCNN + ["print(accuracy(cnn, Xtr, ytr))", "print(accuracy(cnn, Xte, yte))"],
 ["0.999", "0.975"],
 [{"hl": [0, 1, 2, 3, 4]}, {"hl": [5, 6, 7, 8, 9]}, {"hl": [10, 11, 12]}, {"hl": [13], "out": 1}, {"hl": [14], "out": 2}], ch="Train it", pre=IMP + DIG + VIEW + COUNT + NET + SPLIT + TOOLS + ACC, **SIDE)
worked(5, "CNN against fully connected", "Train a fully connected network the same way.\nCompare parameters and test accuracy.\nThen shift every test image one pixel right.", "same data, same loop, two models",
 ["Let's work through an example. We'll train a fully connected network in exactly the same way, and compare the two: their parameters, and their test accuracy.",
  "Then we'll run an experiment. We'll shift every test image one pixel to the right, and see which network copes better."])
code("The fully connected network", ["Here is the fully connected network of Unit 4: sixty-four inputs, sixty-four hidden neurons, ten outputs. It begins with flatten, so that it accepts the same grids.",
 "The same seed, and the same training.",
 "Four thousand eight hundred and ten parameters, and a test accuracy of zero point nine seven eight.",
 "The convolutional network: one thousand eight hundred and ninety-eight parameters, and zero point nine seven five.",
 "That is a difference of one test image, out of three hundred and sixty. A tie, with forty percent of the parameters."],
 MLP + RUNMLP + ["print(count(mlp), accuracy(mlp, Xte, yte))", "print(count(cnn), accuracy(cnn, Xte, yte))"],
 ["4810 0.978", "1898 0.975"],
 [{"hl": [0, 1, 2, 3, 4]}, {"hl": [5, 6, 7]}, {"hl": [8], "out": 1}, {"hl": [9], "out": 2}, {"hl": [8, 9], "out": 2}], ch="The fully connected network", pre=BASE + RUNCNN, maxh=5.9)
code("Shift every image one pixel", ["Now the experiment. Torch dot roll shifts every test image one pixel to the right. Dimension three is the width.",
 "To us, a digit moved by one pixel is the same digit. The fully connected network now reads only forty-nine percent correctly.",
 "The convolutional network reads sixty-three percent.",
 "Neither was trained on shifted digits, and both suffer. But the network with shared kernels and pooling holds up clearly better. Its detectors work wherever the stroke is."],
 ["Xs = torch.roll(Xte, shifts=1, dims=3)", "print(accuracy(mlp, Xs, yte))", "print(accuracy(cnn, Xs, yte))"],
 ["0.492", "0.628"],
 [{"hl": [0]}, {"hl": [1], "out": 1}, {"hl": [2], "out": 2}, {"hl": [1, 2], "out": 2}], ch="Shift every image one pixel", pre=BASE + RUNCNN + MLP + RUNMLP)
add("table", ["Step by step.",
 "Parameters: four thousand eight hundred and ten, against one thousand eight hundred and ninety-eight.",
 "Test accuracy: practically the same.",
 "Test accuracy on shifted images: forty-nine percent, against sixty-three.",
 "Let's be honest about what this shows. On tiny, centered, eight by eight digits, a fully connected network is hard to beat. The convolutional network matches it with far fewer parameters, and is less thrown by a shift. On larger, real images, that advantage becomes decisive."],
 ch="Step by step", head="Step by step: the comparison", cols=["", "Fully connected", "CNN"], widths=[4.6, 3.8, 3.8],
 rows=[["Parameters", "4810", "1898"], ["Test accuracy", "0.978", "0.975"], ["Shifted one pixel", "0.492", "0.628"]])
tips(["Result: the same accuracy, 40% of the size", "Tip: only the data shape and model change", "Tip: test on shifted images too"],
 ["The result: the same accuracy, with forty percent of the parameters.",
  "A tip. To switch to a convolutional network, only the shape of the data and the model change.",
  "Another tip. Test your image models on slightly shifted images too. It tells you how fragile they are."])
mistakes(["Feeding flat rows to a Conv2d layer", "Judging a model by accuracy alone", "Expecting a CNN to ignore any shift"],
 ["Three mistakes to avoid.", "First, feeding flat rows to a convolution layer. Reshape the data first.",
  "Second, judging a model by its accuracy alone. Its size, and how it copes with changes, matter too.",
  "Third, expecting a convolutional network to ignore any shift at all. It is more tolerant, not immune. Training on shifted images helps further."])
practice("You move from 8 by 8 digits to\n224 by 224 photos.\nDoes  nn.Conv2d(1, 8, kernel_size=3)\nneed more parameters?",
 "No: still 80.\nThe kernel does not depend on the image size.",
 ["Your turn.", "You move from eight by eight digits, to photos of two hundred and twenty-four by two hundred and twenty-four. Does the layer Conv 2 d, from one channel to eight, with a kernel size of three, need more parameters?", "Pause and think.",
  "No. It still has eighty.", "The kernels don't depend on the size of the image. Only the linear layer at the end would grow."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 6 together.", "We'll write the digit reader once more, as a convolutional network, in one complete program."],
 ch="Putting it all together: a CNN digit reader", tag="Putting it all together", color="#ffd166", title="A CNN Digit Reader", sub="grids in, two convolutions, pooling, ten scores")
add("flow", ["Here is the plan.",
 "Load the digits, reshape them into grids, and split off a test set.",
 "Define the network as a class, with two convolutions, pooling, and a linear layer.",
 "Train it with mini batches and Adam, for fifteen epochs.",
 "Then test it once, and count its parameters."],
 ch="The plan", head="The plan", steps=["1. Grids\nand split", "2. The CNN\nas a class", "3. Train\n15 epochs", "4. Test\nand count"], note="Every lesson of this unit, in one program", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: data", ["Part one: the data.",
 "The digits, as scaled tensors.",
 "Reshape them into grids, with one channel.",
 "Split off the test set.",
 "And the loss function, and a shuffled loader of batches of thirty-two."],
 DIG + VIEW + SPLIT + TOOLS, [],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4]}, {"hl": [5, 6]}, {"hl": [7, 8, 9, 10]}], ch="Part 1: data", pre=IMP, maxh=5.9)
code("The complete program, part 2: the model", ["Part two: the model, written as a class, as in Unit 2.",
 "In the constructor, the layers that have parameters: two convolutions and a linear layer, plus the pooling layer.",
 "In forward, the path of the data. Convolution and ReLU, twice.",
 "Pooling.",
 "Flatten everything except the batch dimension.",
 "And the ten scores. No soft max: the cross entropy loss takes care of it."],
 CLS, [],
 [None, {"hl": [1, 2, 3, 4, 5, 6]}, {"hl": [7, 8, 9]}, {"hl": [10]}, {"hl": [11]}, {"hl": [12]}], ch="Part 2: the model", pre=IMP, maxh=5.9)
code("The complete program, part 3: training", ["Part three: training.",
 "Fix the seed, build the model, and create Adam, with a learning rate of zero point zero one.",
 "Fifteen epochs. Model dot train, then the five lines on every batch.",
 "Every second epoch, print the average training loss.",
 "After the first epoch, the loss is one point two five.",
 "It falls quickly: zero point one six, zero point one one, zero point zero four.",
 "And it ends at zero point zero one five."],
 CAPTRAIN,
 ["0 1.253", "2 0.165", "4 0.108", "6 0.045", "8 0.02", "10 0.018", "12 0.016", "14 0.015"],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6, 7, 8, 9, 10, 11, 12]}, {"hl": [13, 14, 15]}, {"hl": [14, 15], "out": 1}, {"hl": [14, 15], "out": 4}, {"hl": [14, 15], "out": 8}], ch="Part 3: training", pre=IMP + DIG + VIEW + SPLIT + TOOLS + ACC + CLS, **SIDE)
code("The complete program, part 4: the test", ["Part four: the test.",
 "The model has one thousand eight hundred and ninety-eight parameters.",
 "Its training accuracy is zero point nine nine nine.",
 "And now, once, the test set: zero point nine seven five.",
 "Count the mistakes: nine test images, out of three hundred and sixty."],
 ["print(count(model))", "print(accuracy(model, Xtr, ytr))", "print(accuracy(model, Xte, yte))", "pred = model(Xte).argmax(dim=1)", "print((pred != yte).sum().item())"],
 ["1898", "0.999", "0.975", "9"],
 [None, {"hl": [0], "out": 1}, {"hl": [1], "out": 2}, {"hl": [2], "out": 3}, {"hl": [3, 4], "out": 4}], ch="Part 4: the test", pre=IMP + DIG + VIEW + COUNT + SPLIT + TOOLS + ACC + CLS + CAPTRAIN[:-3])
add("table", ["Let's put the digit readers of this course side by side.",
 "In Unit 4, Digit Net, a fully connected network with four thousand eight hundred and ten parameters, reached about ninety-seven percent on the test set.",
 "This convolutional network reaches ninety-seven and a half percent, with one thousand eight hundred and ninety-eight.",
 "So it reads the digits just as well, with fewer than half the parameters. And it does so because of its design: small detectors, shared across the whole image.",
 "On images this small, that is a saving. On photographs, it is the difference between a network that can be trained, and one that can't. Nearly every network that works with images is built from the layers you have just used."],
 ch="Reading the result", head="Two digit readers", cols=["", "Fully connected", "CNN"], widths=[4.6, 3.8, 3.8],
 rows=[["Parameters", "4810", "1898"], ["Test accuracy", "about 0.97", "0.975"], ["Looks at", "All 64 pixels", "3 by 3 patches"]])
add("bullets", ["Here is Unit 6 in four lines.",
 "Keep images as grids: batch, channels, height, width.",
 "A convolution slides a small kernel over the image, and the network learns the kernels.",
 "Pooling shrinks the feature maps, and flatten leads to a linear layer.",
 "And the training loop doesn't change at all."],
 ch="Unit 6 in four lines", head="Unit 6 in four lines",
 items=["Images as grids: N, C, H, W", "Conv2d: small learned kernels, shared", "Pool, flatten, then Linear", "The training loop does not change"])
practice("You add  padding=1  to both convolutions\nof DigitCNN and get a shape error\nin the Linear layer.  Why?",
 "The maps stay 8 by 8, then pool to 4 by 4:\n16 x 4 x 4 = 256 values, not 64.",
 ["One last question.", "You add padding equals one to both convolutions of Digit C N N, and you get a shape error in the linear layer. Why?", "Pause and think.",
  "The linear layer now receives two hundred and fifty-six values, not sixty-four.", "With padding, the feature maps stay eight by eight. Pooling makes them four by four. Sixteen channels, times four, times four, is two hundred and fifty-six. So the linear layer must be changed to match."], a_at=3)
add("outro", ["That's Unit 6. You can keep images as grids, compute a convolution by hand, build a network from convolution, pooling and linear layers, trace its shapes, and train it.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, Unit 7: sequences, embeddings and attention. You'll teach a network to work with text, where the order of the words matters, and meet the idea behind today's language models."], next="Next: Unit 7, Sequences, Embeddings and Attention")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix", "graph"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
