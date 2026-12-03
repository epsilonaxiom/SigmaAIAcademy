from gen_common import COURSE, UNITS, helpers, verify, run, px
META = dict(
 slug="gen_u2", course=COURSE, unit_no=2, unit="Autoencoders: Compress and Rebuild", units=UNITS,
 title="Autoencoders Explained: Squeeze an Image to 8 Numbers in PyTorch | Generative AI Unit 2",
 summary="How can a neural network squeeze a whole image into a handful of numbers, and then rebuild it? In Unit 2 of the Generative AI course you build an autoencoder in PyTorch: an encoder that compresses each handwritten digit into a short code, and a decoder that rebuilds the image from that code. You train it with no labels at all, compare it with PCA, find out how big the code needs to be, and then use the decoder to make new images: smooth blends between two digits, and digits from random codes. That last experiment shows exactly where plain autoencoders fall short, and sets up Unit 3. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program. Every program shown has been run, and the output on screen is its real output.",
 prev="Generative AI, Unit 1: What Is Generative AI?", next="Generative AI, Unit 3: Variational Autoencoders: Sampling New Images",
 tags="autoencoder, autoencoders explained, autoencoder pytorch, encoder decoder, latent space, latent code, dimensionality reduction, PCA vs autoencoder, image compression neural network, reconstruction loss, interpolation, generative AI, generative AI for beginners, PyTorch, Python, Sigma AI Academy",
 hashtags="#GenerativeAI #Autoencoder #PyTorch",
 thumb=("GENERATIVE AI  ·  UNIT 2", "AUTO", "ENCODERS", "compress and rebuild"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)

IMP = ["import numpy as np", "import torch", "import torch.nn as nn", "from sklearn.datasets import load_digits", "import sklearn.model_selection as ms"]
LOAD = ["d = load_digits()", "X, y = d.data / 16, d.target"]
SPLIT = ["Xtr, Xte, ytr, yte = ms.train_test_split(", "    X, y, test_size=0.25, random_state=0,", "    stratify=y)"]
NP = IMP + LOAD + SPLIT
TEN = ["Xtr = torch.tensor(Xtr, dtype=torch.float32)", "Xte = torch.tensor(Xte, dtype=torch.float32)"]
D0 = NP + TEN
MAKE = ["def make(k):", "    torch.manual_seed(0)", "    enc = nn.Sequential(", "        nn.Linear(64, 32), nn.ReLU(),", "        nn.Linear(32, k))", "    dec = nn.Sequential(", "        nn.Linear(k, 32), nn.ReLU(),", "        nn.Linear(32, 64), nn.Sigmoid())", "    return enc, dec"]
TRAIN = ["def train(enc, dec, steps=500):", "    net = nn.Sequential(enc, dec)", "    opt = torch.optim.Adam(net.parameters(),", "                           lr=0.01)", "    for step in range(steps):", "        loss = ((net(Xtr) - Xtr) ** 2).mean()", "        opt.zero_grad()", "        loss.backward()", "        opt.step()", "    return loss.item()"]
ERR = ["def error(enc, dec, X):", "    with torch.no_grad():", "        R = dec(enc(X))", "    e = ((R - X) ** 2).mean().item()", "    return round(e, 4)"]
FN = MAKE + TRAIN + ERR
FIT8 = ["enc, dec = make(8)", "train(enc, dec)"]
JUDGE = ["import sklearn.linear_model as lm", "judge = lm.LogisticRegression(max_iter=2000)", "judge.fit(Xtr.numpy(), ytr)"]

# real images for the pixel slides, made by the same code
_g = run(D0 + FN + FIT8 + ["with torch.no_grad():", "    R = dec(enc(Xte)).numpy()",
     "idx = [int(np.where(yte == k)[0][0]) for k in range(10)]"])
_idx = _g["idx"]
_real = [px(_g["Xte"][i].numpy()) for i in _idx]; _reb = [px(_g["R"][i]) for i in _idx]
_g2 = run(D0 + FN + ["outs = {}", "i = int(np.where(yte == 5)[0][0])", "for k in (2, 4, 8, 16):", "    e, dd = make(k); train(e, dd)",
     "    with torch.no_grad(): outs[k] = dd(e(Xte[i:i+1]))[0].numpy()", "orig = Xte[i].numpy()"])
_sizes = [px(_g2["orig"])] + [px(_g2["outs"][k]) for k in (2, 4, 8, 16)]
LERP = ["a = Xte[yte == 3][0:1]", "b = Xte[yte == 8][0:1]", "with torch.no_grad():", "    za, zb = enc(a), enc(b)", "    mix = [dec((1 - t) * za + t * zb)", "           for t in np.linspace(0, 1, 6)]"]
_g3 = run(D0 + FN + FIT8 + LERP)
_lerp = [px(m[0].numpy()) for m in _g3["mix"]]
RAND = ["with torch.no_grad():", "    Z = enc(Xtr)", "    m, s = Z.mean(0), Z.std(0)", "    torch.manual_seed(1)", "    z = m + s * torch.randn(100, 8)", "    fake = dec(z).numpy()"]
_g4 = run(D0 + FN + FIT8 + RAND)
_rand = [px(_g4["fake"][j]) for j in range(10)]

# ---------------- Hook
add("pixels", ["Look at the top row. Ten handwritten digits, sixty-four pixels each.",
 "Now the bottom row. Each of these was rebuilt by a small neural network from just eight numbers. Sixty-four in, eight kept, sixty-four back out.",
 "In the next twenty-five minutes, you'll build that network yourself in PyTorch, train it in a few seconds with no labels at all, and then use it to make digits that were never in the data.",
 "And you'll find the one flaw that the most famous generators had to fix."],
 ch="What you'll build", head="64 numbers in, 8 kept, 64 back out", images=[dict(px=p, label="real" if k == 0 else "") for k, p in enumerate(_real)] + [dict(px=p, label="rebuilt" if k == 0 else "") for k, p in enumerate(_reb)],
 vmax=1, groups=[list(range(10)), list(range(10, 20))], at=[0, 1], cell=0.24, gap=0.35, per_row=10, vgap=0.45)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Generative AI, Unit 2: autoencoders, compress and rebuild.",
 "First, the idea: compress and rebuild.",
 "Then you'll build an autoencoder in PyTorch.",
 "Next, you'll train it, with no labels at all.",
 "Then you'll find out how big the code should be.",
 "And finally, you'll make new images from codes.",
 "As always, after each lesson we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 2: Autoencoders: Compress and Rebuild",
 topics=["1  Compress and rebuild", "2  Build an autoencoder", "3  Train it", "4  How big is the code?", "5  New images from codes"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "Compress and Rebuild", "an encoder, a code, and a decoder",
 ["Lesson 1. Compress and rebuild.", "An autoencoder is a neural network that learns to copy its input, through a narrow middle."], "Lesson 1: Compress and rebuild")
add("flow", ["Here is the shape of every autoencoder.",
 "An encoder takes the image, sixty-four numbers, and squeezes it into a short code. In this unit, usually eight numbers.",
 "That code is the narrow middle. It is called the latent code, or the bottleneck.",
 "A decoder takes the code, and tries to rebuild all sixty-four pixels.",
 "And the network is trained so that the output looks as much as possible like the input. That's the whole idea."],
 ch="Encoder, code, decoder", head="Encoder, code, decoder", steps=["Image\n64 numbers", "Encoder", "Code\n8 numbers", "Decoder", "Rebuilt\n64 numbers"], note="Trained so that the output matches the input", at=[1, 1, 2, 3, 3, 4])
add("bullets", ["Copying an image sounds pointless. Why is this useful?",
 "Because of the bottleneck. Eight numbers cannot hold sixty-four pixels exactly. So the network is forced to find what matters: the shape of the stroke, its slant, its thickness, and to throw away the rest.",
 "There's no label anywhere. The image is both the input and the target. This is called self-supervised learning, and it means any pile of unlabelled images can be used.",
 "And here's why it belongs in a course on generative AI: the decoder is a machine that turns a few numbers into an image. Feed it new numbers, and it draws something new."],
 ch="Why copy an image?", head="Why copy an image?",
 items=["The bottleneck forces it to keep what matters", "No labels: the image is the target", "The decoder turns numbers into images", "New codes give new images"])
add("compare", ["You may know another way to squeeze data: PCA, principal component analysis.",
 "PCA finds straight directions in the data, and keeps the most important ones. It is fast, and it has a single exact answer. But it can only draw straight lines through the data.",
 "An autoencoder can bend. Its encoder and decoder are neural networks, with ReLU in between, so it can follow curved patterns that PCA has to approximate.",
 "In fact, an autoencoder with no ReLU, only straight layers, learns essentially the same thing as PCA. So PCA is the perfect baseline to beat."],
 ch="PCA and autoencoders", head="PCA and autoencoders",
 left=dict(title="PCA", items=["Straight directions only", "One exact answer, fast", "A linear autoencoder"], color="#4cc9f0"),
 right=dict(title="Autoencoder", items=["Can follow curves", "Trained, like any network", "Encoder and decoder"], color="#ffd166"))
add("table", ["Where are autoencoders used? More places than you might expect.",
 "Cleaning images. Train the network to rebuild a clean image from a noisy or damaged one, and it learns to remove the noise. That's called a denoising autoencoder.",
 "Spotting the unusual. An autoencoder trained on normal data rebuilds normal examples well, and strange ones badly. A high error is an alarm. Banks and factories use this to flag fraud and faulty parts.",
 "Compression and search. The short codes are handy summaries: similar images get similar codes.",
 "And inside today's best image generators. Many of them first squeeze each picture with an autoencoder, and then do all their generating on the small codes, because that's far cheaper. You'll meet that idea again in Unit 4."],
 ch="Where autoencoders are used", head="Where autoencoders are used", cols=["Use", "How"], widths=[3.6, 8.8],
 rows=[["Cleaning images", "Rebuild clean from noisy"], ["Spotting the unusual", "High rebuild error is an alarm"], ["Compression, search", "Short codes as summaries"], ["Big image generators", "Generate on small codes, then decode"]])
code("The data, from 0 to 1", ["Our data is the same as in Unit 1: the handwritten digits from scikit-learn. One change: we divide by sixteen.",
 "Now every pixel is between zero and one. Neural networks train much better on small values like these.",
 "Split, exactly as before: a quarter of the images for testing, with the same share of each digit.",
 "Check the range of the training pixels.",
 "Zero to one. And one thousand three hundred and forty-seven training images, as in Unit 1."],
 NP + ["print(Xtr.min(), Xtr.max(), len(Xtr))"], ["0.0 1.0 1347"],
 [{"hl": [5, 6]}, {"hl": [6]}, {"hl": [7, 8, 9]}, {"hl": [10]}, {"hl": [10], "out": 1}], ch="The data, from 0 to 1")
worked(1, "the PCA baseline", "Squeeze each test digit to 8 numbers\nwith PCA, rebuild it, and measure the\nerror. This is the score to beat.", "PCA(n_components=8), inverse_transform",
 ["Let's work through an example. Before we build any network, let's measure the baseline.",
  "We'll squeeze each digit into eight numbers with PCA, rebuild it, and see how far the rebuilt pixels are from the real ones."])
PCA8 = ["from sklearn.decomposition import PCA", "pca = PCA(n_components=8).fit(Xtr)", "codes = pca.transform(Xte)", "R = pca.inverse_transform(codes)", "print(codes.shape)", "print(round(((R - Xte) ** 2).mean(), 4))"]
code("PCA: squeeze and rebuild", ["Import PCA, and fit it on the training images, keeping eight components.",
 "Transform the test images. Each one becomes a code of eight numbers.",
 "Then inverse transform: rebuild sixty-four pixels from each code.",
 "Print the shape of the codes.",
 "Four hundred and fifty test images, eight numbers each.",
 "And the error: the mean of the squared differences between rebuilt and real pixels. This is called the mean squared error.",
 "Zero point zero two four six. Remember that number. It is the score our autoencoder has to beat."],
 PCA8, ["(450, 8)", "0.0246"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [4]}, {"hl": [4], "out": 1}, {"hl": [5]}, {"hl": [5], "out": 2}], ch="PCA: squeeze and rebuild", pre=NP)
add("table", ["Step by step.",
 "Each test digit starts as sixty-four pixels between zero and one.",
 "PCA squeezes it into eight numbers: eight times smaller.",
 "Then it rebuilds sixty-four pixels from those eight.",
 "And the mean squared error between the rebuilt and the real pixels is zero point zero two four six."],
 ch="Step by step", head="Step by step: the PCA baseline", cols=["Step", "Result"], widths=[6.0, 6.2],
 rows=[["A test digit", "64 pixels, 0 to 1"], ["Squeeze with PCA", "8 numbers (8x smaller)"], ["Rebuild", "64 pixels again"], ["Mean squared error", "0.0246"]])
tips(["Result: PCA error with 8 numbers is 0.0246", "Tip: always measure a simple baseline first", "Tip: measure on test images, never training ones"],
 ["The result: with eight numbers per digit, PCA rebuilds the test images with an error of zero point zero two four six.",
  "A tip. Always measure a simple baseline first. Without one, you can't tell whether your neural network is any good.",
  "And measure on the test images. A model can rebuild images it has already seen better than new ones."])
practice("The mean squared error is 0.01.\nOn average, how far is a rebuilt pixel\nfrom the real one? (Pixels go 0 to 1.)",
 "About 0.1: the square root of 0.01.\nAbout a tenth of the full range.",
 ["Your turn.", "The mean squared error is zero point zero one. On average, roughly how far is a rebuilt pixel from the real one?", "Pause and think.",
  "About zero point one, the square root of zero point zero one.", "That's about a tenth of the way from empty to full ink."], a_at=3)

# ---------------- Lesson 2
section(2, "Build an Autoencoder", "two small networks in PyTorch",
 ["Lesson 2. Build an autoencoder.", "In PyTorch, an autoencoder is just two small networks, one after the other."], "Lesson 2: Build an autoencoder")
add("bullets", ["Let's plan the layers.",
 "The encoder goes from sixty-four numbers down to thirty-two, with a ReLU, and then down to the code size, which we'll call k.",
 "The decoder mirrors it: from k up to thirty-two, a ReLU, and up to sixty-four.",
 "At the very end, a sigmoid. It squeezes every output into the range from zero to one, exactly the range of our pixels.",
 "There's no ReLU on the code itself. The code numbers are allowed to be negative, or large. Only the pixels must stay between zero and one."],
 ch="Planning the layers", head="Planning the layers",
 items=["Encoder: 64 to 32, ReLU, 32 to k", "Decoder: k to 32, ReLU, 32 to 64", "Sigmoid at the end: pixels from 0 to 1", "The code itself can be any number"])
code("The make function", ["Here is the code. One function, make, which builds an encoder and a decoder for a code of size k.",
 "First, fix the random seed. The starting weights are random, and this makes every run of this video give the same numbers.",
 "The encoder: a Sequential of a linear layer from sixty-four to thirty-two, a ReLU, and a linear layer down to k.",
 "The decoder: from k to thirty-two, ReLU, thirty-two to sixty-four, and the sigmoid.",
 "And return both. Keeping them separate matters: later, we'll use the decoder on its own, to draw."],
 MAKE, [], [{"hl": [0]}, {"hl": [1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6, 7]}, {"hl": [8]}], ch="The make function")
code("Following the shapes", ["Let's follow five images through it. Make an autoencoder with a code of eight.",
 "Encode the first five training images, and print the shape of the codes.",
 "Five rows, eight numbers each.",
 "Decode those codes, and print the shape.",
 "Five rows of sixty-four. Back to full images. And because the network is untrained, they're just grey noise for now."],
 FIT8[:1] + ["with torch.no_grad():", "    z = enc(Xtr[:5])", "    r = dec(z)", "print(z.shape)", "print(r.shape)"],
 ["torch.Size([5, 8])", "torch.Size([5, 64])"],
 [{"hl": [0]}, {"hl": [1, 2, 4]}, {"hl": [4], "out": 1}, {"hl": [3, 5]}, {"hl": [5], "out": 2}], ch="Following the shapes", pre=D0 + MAKE)
add("bullets", ["Two lines in there need a word.",
 "torch dot tensor turns our NumPy arrays into PyTorch tensors, as float thirty-two, the number type that PyTorch layers expect.",
 "And torch dot no grad. When we only want answers, and not training, this tells PyTorch not to record the steps for backpropagation. It's faster, and it uses less memory.",
 "Both are habits from the Deep Learning course. If either is new to you, that course covers them in detail."],
 ch="Two PyTorch details", head="Two PyTorch details",
 items=["torch.tensor(..., dtype=torch.float32)", "with torch.no_grad(): answers only", "Both covered in the Deep Learning course"])
worked(2, "count the weights", "How many weights and biases does the\nautoencoder with a code of 8 have?\nCount by hand, then check in code.", "in x out + out, for each Linear layer",
 ["Worked example. How big is this network?",
  "We'll count every weight and bias by hand, and then let PyTorch check our answer."])
add("table", ["A linear layer from n inputs to m outputs has n times m weights, plus m biases.",
 "The first encoder layer: sixty-four times thirty-two, plus thirty-two. Two thousand and eighty.",
 "The second: thirty-two times eight, plus eight. Two hundred and sixty-four.",
 "The first decoder layer: eight times thirty-two, plus thirty-two. Two hundred and eighty-eight.",
 "The last: thirty-two times sixty-four, plus sixty-four. Two thousand one hundred and twelve.",
 "ReLU and sigmoid have no weights. Total: four thousand seven hundred and forty-four."],
 ch="Count by hand", head="Step by step: count by hand", cols=["Layer", "Weights + biases", "Total"], widths=[3.6, 5.0, 3.0],
 rows=[["Encoder 64 to 32", "64 x 32 + 32", "2080"], ["Encoder 32 to 8", "32 x 8 + 8", "264"], ["Decoder 8 to 32", "8 x 32 + 32", "288"], ["Decoder 32 to 64", "32 x 64 + 64", "2112"], ["All layers", "", "4744"]])
code("Check in code", ["Now let PyTorch count. Every layer's weights and biases are in parameters, and numel gives the number of values in each.",
 "Add them up for the encoder and the decoder.",
 "Four thousand seven hundred and forty-four. The same as our count by hand."],
 FIT8[:1] + ["n = sum(p.numel() for p in enc.parameters())", "n += sum(p.numel() for p in dec.parameters())", "print(n)"], ["4744"],
 [{"hl": [1]}, {"hl": [2, 3]}, {"hl": [3], "out": 1}], ch="Check in code", pre=D0 + MAKE)
tips(["Result: 4744 weights and biases", "Tip: count layers as in x out + out", "Tip: tiny by modern standards, and that's fine"],
 ["The result: four thousand seven hundred and forty-four weights and biases.",
  "A tip. Count any linear layer as inputs times outputs, plus outputs. It's the quickest way to sanity-check a design.",
  "And this is tiny by modern standards. Large image generators have billions. But the ideas you learn on a tiny one carry over."])
practice("If the code size k is 2 instead of 8,\nhow many weights and biases are in the\nlayer from 32 to k?",
 "32 x 2 + 2 = 66.",
 ["Your turn.", "If the code size is two instead of eight, how many weights and biases are in the encoder layer from thirty-two to k?", "Pause and work it out.",
  "Thirty-two times two, plus two.", "Sixty-six."], a_at=3)

# ---------------- Lesson 3
section(3, "Train It", "make the output match the input",
 ["Lesson 3. Train it.", "Training an autoencoder is ordinary neural network training, with one twist: the target is the input itself."], "Lesson 3: Train it")
add("bullets", ["Here's the training loop, in plain words.",
 "Push the training images through the encoder and the decoder.",
 "Measure the loss: the mean squared error between the rebuilt pixels and the real ones.",
 "Backpropagate, and let the optimizer nudge every weight to make that error smaller.",
 "Repeat a few hundred times. We'll use the whole training set in every step. With only thirteen hundred small images, that's fast, and simple."],
 ch="The training loop", head="The training loop",
 items=["Push images through encoder and decoder", "Loss: mean squared error to the input", "Backpropagate, optimizer step", "Repeat: 500 steps, all images each time"])
code("The train function", ["The code. Join the encoder and decoder into one network, with a Sequential.",
 "Make an Adam optimizer for all its parameters, with a learning rate of zero point zero one.",
 "Then the loop. The loss compares the rebuilt images, net of X train, with X train itself. No labels anywhere.",
 "Clear the old gradients, backpropagate, and step.",
 "And return the final training loss."],
 TRAIN, [], [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4, 5]}, {"hl": [6, 7, 8]}, {"hl": [9]}], ch="The train function")
code("Training, step by step", ["Let's watch it learn. The same loop, printing the loss every hundred steps.",
 "Run it.",
 "At the start, the loss is zero point one eight. The untrained network outputs grey mush.",
 "After a hundred steps, zero point zero two seven, already close to PCA. Then it keeps improving more slowly, down to zero point zero one four five.",
 "Most of the learning happens early. The rest is fine-tuning."],
 FIT8[:1] + ["net = nn.Sequential(enc, dec)", "opt = torch.optim.Adam(net.parameters(),", "                       lr=0.01)", "for step in range(500):", "    loss = ((net(Xtr) - Xtr) ** 2).mean()", "    opt.zero_grad()", "    loss.backward()", "    opt.step()", "    if step % 100 == 0:", "        print(step, round(loss.item(), 4))"],
 ["0 0.1835", "100 0.0266", "200 0.0172", "300 0.0155", "400 0.0145"],
 [{"hl": [0, 1, 2, 3, 4, 5, 6, 7, 8]}, {"hl": [9, 10]}, {"hl": [9, 10], "out": 1}, {"hl": [9, 10], "out": 5}, {"hl": [5], "out": 5}], ch="Training, step by step", pre=D0 + MAKE)
add("bullets", ["Why did we use the whole training set in every step, and not mini-batches, as in the Deep Learning course?",
 "With big data, you must use mini-batches. The data doesn't fit in memory, and many small steps learn faster.",
 "Here, all thirteen hundred images fit easily, and one step on all of them takes a few milliseconds. Training takes about one second.",
 "So we keep the code short and clear. In Unit 8, with more data, we'll go back to mini-batches."],
 ch="Why the whole set?", head="Why the whole set in every step?",
 items=["Big data: mini-batches are a must", "Here: 1347 small images, one step is milliseconds", "Training takes about one second", "Unit 8 goes back to mini-batches"])
code("The error function", ["One more helper: error. It measures how well an autoencoder rebuilds a set of images.",
 "Inside no grad, encode and decode the images.",
 "And return the mean squared error, rounded to four places, exactly like we measured PCA."],
 ERR, [], [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3, 4]}], ch="The error function")
worked(3, "beat the baseline", "Train the autoencoder with a code of 8.\nMeasure its test error, and compare it\nwith PCA's 0.0246.", "make(8), train, error",
 ["Worked example. Does our autoencoder beat PCA?",
  "Same eight numbers per digit, same test images. Let's measure."])
code("Train and measure", ["Make an autoencoder with a code of eight, and train it for five hundred steps. That takes about a second.",
 "Measure the error on the training images, and on the test images.",
 "Training error zero point zero one four, test error zero point zero one five nine.",
 "The test error is a little higher, as expected: those images are new to the network. But it's much lower than PCA's zero point zero two four six."],
 FIT8 + ["print(error(enc, dec, Xtr))", "print(error(enc, dec, Xte))"], ["0.014", "0.0159"],
 [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [2, 3], "out": 2}, {"hl": [3], "out": 2}], ch="Train and measure", pre=D0 + FN)
add("table", ["Step by step.",
 "PCA with eight numbers: test error zero point zero two four six.",
 "Our autoencoder with eight numbers: zero point zero one five nine on the test images.",
 "That's about thirty-five percent less error, from exactly the same amount of information.",
 "And the gap between training and test error is small, so the network hasn't simply memorised the training images."],
 ch="Step by step", head="Step by step: PCA against the autoencoder", cols=["Model, 8 numbers", "Test error"], widths=[7.0, 5.2],
 rows=[["PCA", "0.0246"], ["Autoencoder", "0.0159"], ["Improvement", "about 35% less error"], ["Autoencoder, training images", "0.014 (small gap)"]])
add("pixels", ["Numbers are good. Let's also look. The top row is one real test digit of each kind.",
 "The bottom row is the autoencoder's rebuild, from eight numbers each. Slightly softer, but every digit is clear, including its own particular slant and thickness."],
 ch="Real and rebuilt", head="Real test digits, and their rebuilds", images=[dict(px=p) for p in _real] + [dict(px=p) for p in _reb],
 vmax=1, groups=[list(range(10)), list(range(10, 20))], at=[0, 1], cell=0.26, gap=0.35, per_row=10, vgap=0.5)
tips(["Result: test error 0.0159, PCA 0.0246", "Tip: compare training and test error", "Tip: look at the images, not just the number"],
 ["The result: the autoencoder beats PCA, with a test error of zero point zero one five nine against zero point zero two four six.",
  "A tip. Compare training and test error. A big gap means the network memorised the training images instead of learning general patterns.",
  "And always look at the images as well as the number. Two models with the same error can look quite different."])
mistakes(["Forgetting the sigmoid: pixels outside 0 to 1", "Measuring only on training images", "Using labels: an autoencoder needs none"],
 ["Three common mistakes.",
  "Forgetting the sigmoid. Without it, the decoder can output pixels below zero or above one.",
  "Measuring only on the training images, which flatters the model.",
  "And passing labels to the loss. The target is the image itself. The labels are never used for training."])
practice("An autoencoder has a training error of\n0.002 and a test error of 0.040.\nWhat has gone wrong?",
 "It memorised the training images\n(overfitting). It rebuilds new images badly.",
 ["Your turn.", "An autoencoder has a training error of zero point zero zero two, and a test error of zero point zero four. What has gone wrong?", "Pause and think.",
  "It has memorised the training images.", "That's overfitting. It rebuilds the images it has seen almost perfectly, and new ones badly."], a_at=3)

# ---------------- Lesson 4
section(4, "How Big Is the Code?", "less room, more blur",
 ["Lesson 4. How big should the code be?", "The size of the code is the most important choice in an autoencoder."], "Lesson 4: How big is the code?")
add("bullets", ["Think about the two extremes.",
 "A code of sixty-four numbers, as big as the image. Then the network can just pass every pixel straight through. Perfect copies, and nothing learned.",
 "A code of one number. Then the whole digit, its shape, slant and thickness, must fit in a single value. The rebuilds will be blurry averages.",
 "The useful sizes are in between: small enough to force the network to find structure, big enough to keep the details you care about."],
 ch="Two extremes", head="Two extremes",
 items=["Code of 64: copies, nothing learned", "Code of 1: blurry averages", "In between: structure and detail"])
SIZES = ["for k in (2, 4, 8, 16):", "    enc, dec = make(k)", "    train(enc, dec)", "    print(k, error(enc, dec, Xte))"]
code("Try four code sizes", ["Let's measure. For code sizes two, four, eight and sixteen,",
 "make a fresh autoencoder, train it,",
 "and print its test error.",
 "Run it. Each one takes about a second.",
 "Two numbers: zero point zero four. Four: zero point zero two six. Eight: zero point zero one six. Sixteen: zero point zero one.",
 "Every doubling of the code makes the error smaller, but each step buys less than the one before."],
 SIZES, ["2 0.04", "4 0.0262", "8 0.0159", "16 0.0103"],
 [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3]}, {"hl": [0, 1, 2, 3]}, {"hl": [3], "out": 4}, {"hl": [3], "out": 4}], ch="Try four code sizes", pre=D0 + FN)
add("pixels", ["Here's what that looks like, for one five from the test set. On the left, the real digit.",
 "Then its rebuilds from two, four, eight and sixteen numbers. With two, you get a vague five-like blob. With sixteen, it's nearly the original."],
 ch="Seeing the code size", head="One five, rebuilt from 2, 4, 8 and 16 numbers", images=[dict(px=_sizes[0], label="real")] + [dict(px=p, label=f"k = {k}") for p, k in zip(_sizes[1:], (2, 4, 8, 16))],
 vmax=1, groups=[[0], [1, 2, 3, 4]], at=[0, 1], cell=0.36, gap=0.55)
worked(4, "choose a code size with a rule", "We want a test error below 0.02, with\nthe smallest code possible. Which code\nsize should we choose? And PCA?", "errors for k = 2, 4, 8, 16",
 ["Worked example. Let's choose a code size, with a rule we write down before deciding.",
  "The rule: the test error must be below zero point zero two, and among the sizes that pass, take the smallest."])
code("PCA at every size", ["First, PCA at the same four sizes, for comparison.",
 "Fit, squeeze and rebuild, and print the test error.",
 "Zero point zero five three, zero point zero three eight, zero point zero two five, and zero point zero one one five."],
 ["from sklearn.decomposition import PCA", "for k in (2, 4, 8, 16):", "    p = PCA(n_components=k).fit(Xtr)", "    R = p.inverse_transform(p.transform(Xte))", "    e = ((R - Xte) ** 2).mean()", "    print(k, round(e, 4))"],
 ["2 0.053", "4 0.0382", "8 0.0246", "16 0.0115"],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4, 5]}, {"hl": [5], "out": 4}], ch="PCA at every size", pre=NP)
add("table", ["Now both side by side.",
 "With two numbers, the autoencoder's error is zero point zero four, against PCA's zero point zero five three.",
 "With four: zero point zero two six against zero point zero three eight.",
 "With eight: zero point zero one six against zero point zero two five. The autoencoder passes our rule here. PCA doesn't.",
 "With sixteen, both pass, and the gap is small. When the code is roomy, bending matters less.",
 "So our rule chooses eight numbers for the autoencoder, and sixteen for PCA. The autoencoder needs half the space."],
 ch="Step by step", head="Step by step: below 0.02 with the smallest code", cols=["Code size", "Autoencoder", "PCA"], widths=[3.4, 4.4, 4.4],
 rows=[["2", "0.04", "0.053"], ["4", "0.0262", "0.0382"], ["8", "0.0159  passes", "0.0246"], ["16", "0.0103  passes", "0.0115  passes"]])
tips(["Result: code size 8 (PCA would need 16)", "Tip: write the rule before you look", "Tip: the autoencoder wins most with tiny codes"],
 ["The result: a code of eight numbers. PCA would need sixteen to reach the same quality.",
  "A tip. Write your rule down before you look at the results. Otherwise it's very easy to choose the rule that favours the answer you wanted.",
  "And notice where the autoencoder wins most: with tiny codes, where following curves really matters."])
practice("Why does the autoencoder's advantage\nover PCA shrink as the code gets\nbigger?",
 "With more room, straight directions\nare enough to keep most details.",
 ["Your turn.", "Why does the autoencoder's advantage over PCA shrink as the code gets bigger?", "Pause and think.",
  "With more room, straight directions are enough.", "PCA's limitation only really hurts when it has to squeeze hard."], a_at=3)

# ---------------- Lesson 5
section(5, "New Images from Codes", "use the decoder on its own",
 ["Lesson 5. New images from codes.", "Now the generative part: we throw away the encoder, and use the decoder on its own."], "Lesson 5: New images from codes")
add("bullets", ["Every image the decoder has ever made came from a code made by the encoder. But the decoder doesn't know that.",
 "Give it any eight numbers, and it will draw something.",
 "So there are two natural experiments. First, take the codes of two real digits, and walk from one to the other. This is called interpolation.",
 "Second, make up codes from scratch, at random, and see if the decoder draws real-looking digits. That would be a true generator."],
 ch="The decoder as a generator", head="The decoder as a generator",
 items=["Any 8 numbers in, an image out", "Experiment 1: walk between two codes", "Experiment 2: random codes from scratch"])
code("Walk from a 3 to an 8", ["Experiment one. Take the first three, and the first eight, from the test set.",
 "Encode both, to get their codes, z a and z b.",
 "Now mix the codes: one minus t, times z a, plus t times z b, for six values of t from zero to one. At t equals zero, it's all three. At one, all eight.",
 "And decode each mix."],
 LERP, [], [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4, 5]}, {"hl": [4]}], ch="Walk from a 3 to an 8", pre=D0 + FN + FIT8)
add("pixels", ["Here are the six decoded mixes.",
 "The three slowly closes its left side, and becomes an eight. Every step in between looks like a plausible digit, not two pictures faded on top of each other.",
 "That's the sign that the code has learned something real about digits: nearby codes give similar images."],
 ch="The walk", head="From a 3 to an 8, through the codes", images=[dict(px=p, label=f"t = {t:.1f}") for p, t in zip(_lerp, [0, 0.2, 0.4, 0.6, 0.8, 1.0])],
 vmax=1, groups=[[0, 1, 2, 3, 4, 5]], at=[0], cell=0.34, gap=0.45)
add("bullets", ["Experiment two: random codes. But random how?",
 "We can't pick numbers just anywhere. The codes of real digits live in some region, with their own typical values.",
 "So encode all the training images, and for each of the eight code numbers, find its mean and its standard deviation.",
 "Then draw new codes from bell curves with those means and spreads, the independent model from Unit 1, now in code space. And decode them."],
 ch="Random codes", head="Random codes: where from?",
 items=["Codes live in a region", "Encode all training images", "Mean and spread of each code number", "Draw new codes, decode them"])
code("Draw random codes", ["The code. Inside no grad, encode all the training images.",
 "Take the mean and the standard deviation of each of the eight columns.",
 "Fix a seed, and draw one hundred random codes: the mean, plus the spread times a standard normal number.",
 "Decode them, and convert to NumPy. One hundred brand-new images."],
 RAND, [], [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3, 4]}, {"hl": [5]}], ch="Draw random codes", pre=D0 + FN + FIT8)
add("pixels", ["Here are the first ten.",
 "Some look like real digits. But many are blends, smudges, or shapes between digits that don't belong to any of them.",
 "The decoder is fine. The problem is the codes. Let's measure it."],
 ch="Ten random digits", head="Ten digits from random codes", images=[dict(px=p) for p in _rand],
 vmax=1, groups=[list(range(10))], at=[0], cell=0.3, gap=0.45, per_row=5, vgap=0.35)
worked(5, "how real are random codes?", "Train a judge on real digits. How\nconfident is it on real test digits, and\non 100 digits from random codes?", "predict_proba, max confidence",
 ["Worked example. Let's measure how digit-like the random images are.",
  "We'll train a judge, as in Unit 1, and ask how confident it is about each image."])
code("Judge the random digits", ["Train the judge: logistic regression on the real training digits.",
 "For each image, the judge gives a probability for each of the ten digits. The largest one is its confidence.",
 "Average confidence on real test digits.",
 "Zero point nine. On real digits, the judge is usually very sure.",
 "And on our one hundred random ones.",
 "Zero point six five. Much less sure. Many random images don't clearly look like any digit."],
 JUDGE + ["def conf(imgs):", "    p = judge.predict_proba(imgs)", "    return round(p.max(axis=1).mean(), 2)", "print(conf(Xte.numpy()))", "print(conf(fake))"],
 ["0.9", "0.65"],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5]}, {"hl": [6]}, {"hl": [6], "out": 1}, {"hl": [7]}, {"hl": [7], "out": 2}], ch="Judge the random digits", pre=D0 + FN + FIT8 + RAND)
add("bullets", ["Why does this happen? Think of the codes of real digits as islands.",
 "The encoder was only trained to rebuild. Nothing told it to keep the codes tidy. So the codes of real digits form scattered islands, with empty sea between them.",
 "Our random codes often land in the sea. The decoder has never seen anything there, so it draws something in between.",
 "Interpolation worked because we walked between two islands that happen to be close. Random sampling doesn't have that luck."],
 ch="Islands and sea", head="Why random codes fail: islands and sea",
 items=["Real codes form scattered islands", "Nothing kept the code space tidy", "Random codes land in the empty sea", "The decoder guesses there"])
add("bullets", ["Notice something important about this measure.",
 "The judge's confidence tells us whether an image looks like some digit. It doesn't tell us whether the images are varied, or new.",
 "A generator that drew the same perfect seven a hundred times would get a high confidence, and be useless.",
 "That's why Unit 1 used three measures, not one. For this unit, confidence is enough to show the problem, and in Unit 3 we'll bring back the others."],
 ch="What confidence misses", head="What confidence misses",
 items=["Confidence: does it look like a digit?", "Not: are the images varied, or new?", "The same seven 100 times would score high", "Unit 3 brings back all three measures"])
add("table", ["Step by step.",
 "On real test digits, the judge's average confidence is zero point nine.",
 "On digits from random codes, zero point six five.",
 "So the plain autoencoder compresses and rebuilds very well,",
 "but as a generator from scratch, it's weak. The fix is to train the encoder so that the codes fill a tidy, known region, with no sea. That is exactly what a variational autoencoder does, in Unit 3."],
 ch="Step by step", head="Step by step: rebuilding against generating", cols=["Images", "Judge confidence"], widths=[7.0, 5.2],
 rows=[["Real test digits", "0.9"], ["From random codes", "0.65"], ["Rebuilding", "very good"], ["Generating from scratch", "weak: the next unit fixes it"]])
practice("Interpolating between a 3 and an 8\ngave clean digits, but random codes\ndid not. Why?",
 "The walk stayed near real codes.\nRandom codes often land in empty areas.",
 ["Your turn.", "Walking from a three to an eight gave clean digits, but random codes did not. Why?", "Pause and think.",
  "The walk stayed close to real codes.", "Random codes often land in the empty sea between the islands, where the decoder has never been trained."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 2 together.", "Here is the whole unit as one program: data, autoencoder, training, a test, and the decoder as a generator."],
 ch="Putting it all together: the complete program", tag="Putting it all together", color="#ffd166", title="An Autoencoder, Start to Finish", sub="data, model, training, test, generate")
add("flow", ["The program has four parts.",
 "Part one loads and prepares the data.",
 "Part two builds and trains the autoencoder.",
 "Part three tests it against PCA.",
 "And part four uses the decoder to generate, and judges the results."],
 ch="The plan", head="The plan", steps=["1 Data", "2 Build and\ntrain", "3 Test\nagainst PCA", "4 Generate\nand judge"], note="One program, from raw digits to new ones", at=[1, 2, 3, 4, 4])
code("Part 1: data", ["Part one. The imports: NumPy, PyTorch and its layers, and scikit-learn's digits and splitting tools.",
 "Load the digits, scaled from zero to one,",
 "split them,",
 "and turn the two image sets into float tensors."],
 D0, [], [{"hl": [0, 1, 2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8, 9]}, {"hl": [10, 11]}], ch="Part 1: data", maxh=6.3, y=-0.65)
code("Part 2: build and train", ["Part two. The make function: an encoder down to k numbers, and a decoder back up to sixty-four, ending in a sigmoid.",
 "And the train function: five hundred steps of Adam on the mean squared error between the output and the input."],
 MAKE + TRAIN, [], [{"hl": list(range(9))}, {"hl": list(range(9, 19))}], ch="Part 2: build and train", pre=D0, maxh=6.3, y=-0.65)
code("Part 3: test against PCA", ["Part three. The error function,",
 "a PCA with eight components,",
 "and our autoencoder with eight numbers, trained.",
 "Print both test errors.",
 "The same numbers as before: zero point zero two four six for PCA, zero point zero one five nine for the autoencoder. Because the seeds are fixed, anyone running this gets the same result."],
 ERR + ["from sklearn.decomposition import PCA", "pca = PCA(n_components=8).fit(Xtr)", "P = pca.inverse_transform(pca.transform(Xte))", "d2 = (P - Xte.numpy()) ** 2", "pca_err = round(float(d2.mean()), 4)", "enc, dec = make(8)", "train(enc, dec)", 'print("pca", pca_err)', 'print("autoencoder", error(enc, dec, Xte))'],
 ["pca 0.0246", "autoencoder 0.0159"],
 [{"hl": [0, 1, 2, 3, 4]}, {"hl": [5, 6, 7, 8, 9]}, {"hl": [10, 11]}, {"hl": [12, 13]}, {"hl": [12, 13], "out": 2}], ch="Part 3: test against PCA", pre=D0 + MAKE + TRAIN, maxh=6.3, y=-0.65)
code("Part 4: generate and judge", ["Part four. Draw one hundred random codes from the spread of the real codes, and decode them.",
 "Train the judge, and define the confidence measure.",
 "Print the confidence on real digits and on generated ones.",
 "Zero point nine against zero point six five. The decoder can draw, but random codes too often fall between the islands."],
 RAND + JUDGE + ["def conf(imgs):", "    p = judge.predict_proba(imgs)", "    return round(p.max(axis=1).mean(), 2)", 'print("real", conf(Xte.numpy()))', 'print("generated", conf(fake))'],
 ["real 0.9", "generated 0.65"],
 [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [6, 7, 8, 9, 10, 11]}, {"hl": [12, 13]}, {"hl": [12, 13], "out": 2}], ch="Part 4: generate and judge", pre=D0 + FN + FIT8, maxh=6.3, y=-0.65)
add("table", ["Let's collect the whole unit in one table.",
 "An autoencoder squeezes an image into a short code with an encoder, and rebuilds it with a decoder.",
 "It is trained with no labels: the target is the input itself.",
 "With the same code size, it rebuilds better than PCA, most of all when the code is tiny.",
 "And its decoder can generate. Walks between codes work well, but random codes land between the islands. Unit 3 fixes that."],
 ch="The unit in one table", head="The unit in one table", cols=["Idea", "In one line"], widths=[4.0, 8.4],
 rows=[["Autoencoder", "Encoder, short code, decoder"], ["Training", "No labels: rebuild the input"], ["Against PCA", "Better, most with tiny codes"], ["Generating", "Walks work; random codes miss"]])
practice("You want a generator that can draw\na digit from any random code. What\nmust be true about the codes?",
 "They must fill a known region with\nno gaps, so any random code is valid.",
 ["One last question.", "You want a generator that can draw a good digit from any random code. What must be true about the codes?", "Pause and think.",
  "They must fill a known region, with no gaps.", "Then any code you draw from that region is one the decoder knows. Hold on to that thought for Unit 3."], a_at=3)
add("outro", ["That's Unit 2. You've built an autoencoder, beaten PCA with it, chosen its code size with a rule, and used its decoder to draw.",
 "If this helped, subscribe to Sigma AI Academy.",
 "In Unit 3, you'll turn it into a real generator: the variational autoencoder, which keeps the codes tidy, so that any random code draws a digit."], next="Next: Unit 3, Variational Autoencoders")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
