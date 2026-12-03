from gen_common import COURSE, UNITS, helpers, verify, run, px
import torch as _t; _t.set_num_threads(1)
META = dict(
 slug="gen_u3", course=COURSE, unit_no=3, unit="Variational Autoencoders: Sampling New Images", units=UNITS,
 title="Variational Autoencoders (VAE) Explained: Draw New Images in PyTorch | Generative AI Unit 3",
 summary="A plain autoencoder rebuilds images well, but random codes give smudges. In Unit 3 of the Generative AI course you fix that with a variational autoencoder, or VAE: an encoder that outputs a small cloud instead of a point, the reparameterization trick that lets it train, and a loss with two parts, rebuilding and keeping the codes close to a standard bell curve. You build and train a VAE in PyTorch on handwritten digits, sample brand-new digits from pure random numbers, measure them against the plain autoencoder, draw a whole map of digits from a two-number code, and learn how the balance between the two parts of the loss changes everything. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program. Every program shown has been run, and the output on screen is its real output.",
 prev="Generative AI, Unit 2: Autoencoders: Compress and Rebuild", next="Generative AI, Unit 4: Diffusion Models: From Noise to Images",
 tags="variational autoencoder, VAE, VAE explained, VAE pytorch, reparameterization trick, KL divergence, ELBO, latent space, sampling, generative model, autoencoder, generative AI, generative AI for beginners, PyTorch, Python, Sigma AI Academy",
 hashtags="#GenerativeAI #VAE #PyTorch",
 thumb=("GENERATIVE AI  ·  UNIT 3", "VARIATIONAL", "AUTOENCODER", "draw new images"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)

IMP = ["import numpy as np", "import torch", "import torch.nn as nn", "import torch.nn.functional as F", "from sklearn.datasets import load_digits", "import sklearn.model_selection as ms"]
LOAD = ["d = load_digits()", "X, y = d.data / 16, d.target"]
SPLIT = ["Xtr, Xte, ytr, yte = ms.train_test_split(", "    X, y, test_size=0.25, random_state=0,", "    stratify=y)"]
TEN = ["Xtr = torch.tensor(Xtr, dtype=torch.float32)", "Xte = torch.tensor(Xte, dtype=torch.float32)"]
D0 = IMP + LOAD + SPLIT + TEN
CLS = ["class VAE(nn.Module):", "    def __init__(self, k):", "        super().__init__()", "        self.body = nn.Sequential(", "            nn.Linear(64, 32), nn.ReLU())",
       "        self.mu = nn.Linear(32, k)", "        self.logvar = nn.Linear(32, k)", "        self.dec = nn.Sequential(", "            nn.Linear(k, 32), nn.ReLU(),", "            nn.Linear(32, 64), nn.Sigmoid())"]
FWD = ["    def forward(self, x):", "        h = self.body(x)", "        mu = self.mu(h)", "        logvar = self.logvar(h)", "        std = torch.exp(0.5 * logvar)", "        z = mu + std * torch.randn_like(std)", "        return self.dec(z), mu, logvar"]
MODEL = CLS + FWD
LOSS = ["def vae_loss(r, x, mu, logvar, beta=1.0):", "    rec = F.binary_cross_entropy(", '        r, x, reduction="none").sum(1).mean()', "    kl = 0.5 * (mu ** 2 + logvar.exp()", "                - 1 - logvar).sum(1).mean()", "    return rec + beta * kl, rec, kl"]
TRAIN = ["def train(k=8, beta=1.0, steps=1000):", "    torch.manual_seed(0)", "    vae = VAE(k)", "    opt = torch.optim.Adam(vae.parameters(),", "                           lr=0.005)", "    for step in range(steps):", "        r, mu, logvar = vae(Xtr)",
         "        loss, rec, kl = vae_loss(r, Xtr, mu,", "                                 logvar, beta)", "        opt.zero_grad()", "        loss.backward()", "        opt.step()", "    return vae"]
SAMPLE = ["def sample(vae, n, seed=1):", "    torch.manual_seed(seed)", "    k = vae.mu.out_features", "    with torch.no_grad():", "        z = torch.randn(n, k)", "        return vae.dec(z).numpy()"]
ERR = ["def error(vae, X):", "    with torch.no_grad():", "        R = vae.dec(vae.mu(vae.body(X)))", "    e = ((R - X) ** 2).mean().item()", "    return round(e, 4)"]
FN = MODEL + LOSS + TRAIN + SAMPLE + ERR
MEAS = ["import sklearn.linear_model as lm", "import sklearn.neighbors as nb", "Xn = Xtr.numpy()", "judge = lm.LogisticRegression(max_iter=2000)", "judge.fit(Xn, ytr)", "near = nb.NearestNeighbors(n_neighbors=1)", "near.fit(Xn)",
        "def conf(imgs):", "    p = judge.predict_proba(imgs)", "    return round(p.max(axis=1).mean(), 2)", "def distance(imgs):", "    dist, _ = near.kneighbors(imgs)", "    return round(dist.mean(), 2)"]
# the plain autoencoder from Unit 2, for comparison
AE = ["def plain_ae_samples(n=100):", "    torch.manual_seed(0)", "    enc = nn.Sequential(nn.Linear(64, 32),", "        nn.ReLU(), nn.Linear(32, 8))", "    dec = nn.Sequential(nn.Linear(8, 32),", "        nn.ReLU(), nn.Linear(32, 64), nn.Sigmoid())",
      "    net = nn.Sequential(enc, dec)", "    opt = torch.optim.Adam(net.parameters(),", "                           lr=0.01)", "    for step in range(500):", "        loss = ((net(Xtr) - Xtr) ** 2).mean()", "        opt.zero_grad()", "        loss.backward()", "        opt.step()",
      "    with torch.no_grad():", "        Z = enc(Xtr)", "        m, s = Z.mean(0), Z.std(0)", "        torch.manual_seed(1)", "        z = m + s * torch.randn(n, 8)", "        return dec(z).numpy()"]
FIT = ["vae = train()"]

_g = run(D0 + FN + AE + FIT + ["vf = sample(vae, 10)", "af = plain_ae_samples(10)"])
_vae = [px(v) for v in _g["vf"]]; _ae = [px(v) for v in _g["af"]]
_g2 = run(D0 + FN + ["v2 = train(k=2)", "g = np.linspace(-2, 2, 6)", "with torch.no_grad():", "    zs = torch.tensor([[a, b] for b in g[::-1] for a in g], dtype=torch.float32)", "    grid = v2.dec(zs).numpy()"])
_grid = [px(v) for v in _g2["grid"]]
_g3 = run(D0 + FN + ["v4 = train(beta=4.0)", "f4 = sample(v4, 10)"])
_b4 = [px(v) for v in _g3["f4"]]

# ---------------- Hook
add("pixels", ["Ten digits drawn by an autoencoder from random codes, the experiment we ended Unit 2 with. Smudges and in-between shapes.",
 "Now ten digits from the network you'll build in this video, also from pure random numbers. Cleaner shapes, much closer to real handwriting.",
 "The change that makes the difference is small: a few lines of code, and one new term in the loss. It's the idea behind the variational autoencoder, one of the most important generators ever invented, and it still sits inside many of today's image generators.",
 "Let's build it."],
 ch="What you'll build", head="Random codes in, digits out", images=[dict(px=p, label="Unit 2" if k == 0 else "") for k, p in enumerate(_ae)] + [dict(px=p, label="this unit" if k == 0 else "") for k, p in enumerate(_vae)],
 vmax=1, groups=[list(range(10)), list(range(10, 20))], at=[0, 1], cell=0.24, gap=0.35, per_row=10, vgap=0.45)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Generative AI, Unit 3: variational autoencoders, sampling new images.",
 "First, the idea: from points to clouds.",
 "Then you'll build a variational autoencoder in PyTorch.",
 "Next comes its loss, which has two parts.",
 "Then you'll sample new digits, and measure them.",
 "And finally, the balance between the two parts of the loss.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 3: Variational Autoencoders",
 topics=["1  From points to clouds", "2  Build a VAE", "3  A loss with two parts", "4  Sampling new digits", "5  The balance"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "From Points to Clouds", "tidy codes you can sample from",
 ["Lesson 1. From points to clouds.", "A variational autoencoder, or VAE, changes what the encoder outputs, and what the codes are trained to look like."], "Lesson 1: From points to clouds")
add("bullets", ["Remember the problem from Unit 2.",
 "The codes of real digits formed scattered islands. Nothing in the training kept them tidy.",
 "So when we drew random codes, many landed in the empty sea between islands, and the decoder drew smudges.",
 "To sample freely, we need two things. The codes must fill one known region, with no gaps. And every point in that region must decode to something sensible."],
 ch="The problem", head="The problem, from Unit 2",
 items=["Codes formed scattered islands", "Random codes landed in the sea", "Need: one known region, no gaps", "Need: every point decodes well"])
add("compare", ["The VAE makes two changes.",
 "First, the encoder no longer gives one point. It gives a small cloud: a mean, the centre of the cloud, and a spread, how wide it is. The code is then drawn at random from that cloud.",
 "So during training, the decoder sees many nearby codes for each image, and learns that the whole neighbourhood means that digit. No more single points with sea around them.",
 "Second, a new part of the loss pulls every cloud towards one standard bell curve, centred at zero with a spread of one. Then all the clouds overlap in one known region, and that's exactly where we'll sample from."],
 ch="Two changes", head="Autoencoder and variational autoencoder",
 left=dict(title="Autoencoder", items=["Encoder gives a point", "Codes go anywhere", "Random codes miss"], color="#4cc9f0"),
 right=dict(title="VAE", items=["Encoder gives a cloud", "Pulled to one bell curve", "Sample from that curve"], color="#ffd166"))
add("flow", ["Here's the VAE from end to end.",
 "The encoder reads the image,",
 "and outputs a mean and a spread for each code number.",
 "A code is drawn at random from that cloud.",
 "The decoder rebuilds the image from that code.",
 "And after training, we skip the encoder entirely: draw a code from the standard bell curve, and decode it into a brand-new image."],
 ch="The whole VAE", head="The whole VAE", steps=["Image", "Encoder", "Mean and\nspread", "Random\ncode", "Decoder"], note="To generate: draw a code from the bell curve, decode it", at=[1, 1, 2, 3, 4, 5])
add("bullets", ["There's one technical snag, and it has a famous fix.",
 "Training needs gradients to flow back through every step. But you can't take the gradient of a random draw.",
 "The fix is called the reparameterization trick. Instead of drawing the code directly from the cloud, draw a plain random number, epsilon, from the standard bell curve. Then compute the code as the mean, plus the spread times epsilon.",
 "The randomness now sits off to the side, in epsilon. The mean and the spread are ordinary numbers in a formula, so the gradients flow straight through them."],
 ch="The reparameterization trick", head="The reparameterization trick",
 items=["Can't take a gradient through a random draw", "Draw epsilon from the standard bell curve", "code = mean + spread x epsilon", "Gradients flow through mean and spread"])
worked(1, "codes from a cloud", "A cloud has mean 1.0 and log-variance\n-2. What is its spread? Draw three codes\nwith the reparameterization trick.", "std = exp(0.5 x logvar), z = mu + std x eps",
 ["Let's work through an example. One code number, with a mean of one, and a log-variance of minus two.",
  "Why log-variance? Because a network can output any number, positive or negative, but a spread must be positive. Storing its logarithm takes care of that."])
code("Three codes from one cloud", ["The mean and the log-variance, as tensors.",
 "The spread: e to the power of half the log-variance. Half, because the variance is the spread squared.",
 "Fix a seed, and draw three epsilons from the standard bell curve.",
 "Then the codes: the mean plus the spread times epsilon.",
 "Print the spread.",
 "Zero point three seven. A narrow cloud.",
 "And the three codes.",
 "All close to one, the mean, each a little different. That's one image, giving three slightly different codes."],
 ["import torch", "mu = torch.tensor(1.0)", "logvar = torch.tensor(-2.0)", "std = torch.exp(0.5 * logvar)", "torch.manual_seed(0)", "eps = torch.randn(3)", "z = mu + std * eps", "print(round(std.item(), 2))", "print(z.round(decimals=2))"],
 ["0.37", "tensor([1.5700, 0.8900, 0.2000])"],
 [{"hl": [1, 2]}, {"hl": [3]}, {"hl": [4, 5]}, {"hl": [6]}, {"hl": [7]}, {"hl": [7], "out": 1}, {"hl": [8]}, {"hl": [8], "out": 2}], ch="Three codes from one cloud")
add("table", ["Step by step.",
 "The log-variance is minus two, so the variance is e to the minus two, about zero point one three five.",
 "The spread is the square root of that: e to the minus one, zero point three seven.",
 "The three epsilons came out as about one point five four, minus zero point two nine, and minus two point one eight.",
 "Times zero point three seven, plus one: one point five seven, zero point eight nine, and zero point two. The last epsilon was unusually far out, so that code landed far from the mean."],
 ch="Step by step", head="Step by step: codes from a cloud", cols=["Quantity", "Value"], widths=[6.6, 5.6],
 rows=[["Log-variance", "-2"], ["Variance, e^-2", "about 0.135"], ["Spread, e^-1", "0.37"], ["Epsilons", "1.54, -0.29, -2.18"], ["Codes: 1 + 0.37 x eps", "1.57, 0.89, 0.20"]])
tips(["Result: spread 0.37, codes near the mean 1.0", "Tip: networks output log-variance, not spread", "Tip: the randomness lives only in epsilon"],
 ["The result: a spread of zero point three seven, and three codes scattered around the mean.",
  "A tip. Networks output the log-variance, never the spread directly. Any number is a valid log-variance, and the exponential turns it into a positive spread.",
  "And remember where the randomness lives: only in epsilon. That's what makes the whole thing trainable."])
practice("A cloud has mean 0 and log-variance 0.\nWhat is its spread? Where have you\nseen this cloud before?",
 "Spread e^0 = 1. It is the standard bell\ncurve itself, centred at 0.",
 ["Your turn.", "A cloud has a mean of zero and a log-variance of zero. What is its spread, and where have you seen this cloud before?", "Pause and think.",
  "The spread is e to the zero, which is one.", "It's the standard bell curve itself: exactly the target that the VAE pulls every cloud towards."], a_at=3)

# ---------------- Lesson 2
add("bullets", ["Here's an everyday picture of the idea.",
 "Imagine a library where every book has an exact shelf position. Ask for a position between two books, and you find an empty gap. That's the plain autoencoder.",
 "Now imagine every book is described by a small area of the shelves instead, and the librarian is told to keep all the areas packed into one aisle. Any spot in that aisle is close to some book, and in between two books you find something that mixes them.",
 "That aisle is the standard bell curve. The areas are the clouds. And packing them together is the job of the new term in the loss."],
 ch="An everyday picture", head="An everyday picture: one packed aisle",
 items=["Plain autoencoder: exact spots, gaps between", "VAE: each book covers a small area", "All areas packed into one aisle", "Any spot is near some book"])
section(2, "Build a VAE", "an encoder with two heads",
 ["Lesson 2. Build a VAE.", "In PyTorch, a VAE is a small class: a shared body, two heads for the mean and the log-variance, and a decoder."], "Lesson 2: Build a VAE")
code("The layers", ["Here's the class. It's an nn dot Module, like the networks in the Deep Learning course.",
 "The body: a linear layer from sixty-four to thirty-two, and a ReLU. Both heads share it.",
 "Two heads on top of the body. One gives the mean of each code number, the other gives its log-variance. Each outputs k numbers.",
 "And the decoder, exactly as in Unit 2: k to thirty-two, ReLU, thirty-two to sixty-four, and a sigmoid."],
 CLS, [], [{"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8, 9]}], ch="The layers", pre=["import torch", "import torch.nn as nn"])
code("The forward pass", ["The forward pass. Run the body.",
 "Get the mean and the log-variance from the two heads.",
 "Turn the log-variance into a spread,",
 "and use the reparameterization trick: the mean, plus the spread times random numbers of the same shape. That's randn like.",
 "Return the rebuilt image, and also the mean and log-variance, because the loss needs them."],
 FWD, [], [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [5]}, {"hl": [6]}], ch="The forward pass", pre=["import torch", "import torch.nn as nn"] + CLS)
add("bullets", ["Why two heads on one body, and not two separate encoders?",
 "The mean and the spread describe the same image. Reading the image once, and then making two small predictions, is cheaper and shares what the body has learned.",
 "And the decoder is no different from Unit 2. All the new ideas sit in the encoder and in the loss.",
 "That's a pattern worth remembering. A new kind of model is often an old one with a few lines changed."],
 ch="Why this design?", head="Why this design?",
 items=["One body reads the image once", "Two small heads: mean and log-variance", "Decoder unchanged from Unit 2", "New ideas: encoder output and loss"])
worked(2, "one image, two runs", "Push the same five images through an\nuntrained VAE twice. Are the shapes\nright? Are the outputs the same?", "vae(x) twice, compare",
 ["Worked example. Let's check the shapes, and see the randomness for ourselves.",
  "We'll push the same five images through the network, twice."])
code("Shapes, and two runs", ["Make a VAE with a code of eight. Fix the seed first, so the starting weights are the same every time.",
 "Run five images through it, and print the shapes of the rebuilt images and of the means.",
 "Five rebuilt images of sixty-four pixels, and five means of eight numbers.",
 "Now run the same five images a second time.",
 "Are the means the same? And are the rebuilt images the same?",
 "The means are identical: the encoder is an ordinary function. But the rebuilt images differ, because a fresh random code is drawn every time."],
 ["torch.manual_seed(0)", "vae = VAE(8)", "x = Xtr[:5]", "with torch.no_grad():", "    r1, mu1, lv1 = vae(x)", "    r2, mu2, lv2 = vae(x)", "print(r1.shape, mu1.shape)", "print(torch.equal(mu1, mu2))", "print(torch.equal(r1, r2))"],
 ["torch.Size([5, 64]) torch.Size([5, 8])", "True", "False"],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4, 6]}, {"hl": [6], "out": 1}, {"hl": [5]}, {"hl": [7, 8]}, {"hl": [7, 8], "out": 3}], ch="Shapes, and two runs", pre=D0 + MODEL)
add("table", ["Step by step.",
 "The input: five images of sixty-four pixels.",
 "The means: five rows of eight numbers, one cloud centre per image.",
 "Two runs give exactly the same means.",
 "But different rebuilt images, because each run draws a new code from each cloud."],
 ch="Step by step", head="Step by step: one image, two runs", cols=["What", "Result"], widths=[5.6, 6.6],
 rows=[["Input", "5 x 64"], ["Means (and log-variances)", "5 x 8"], ["Means, run 1 and run 2", "identical"], ["Rebuilt images, runs 1 and 2", "different: new random codes"]])
tips(["Result: right shapes; means fixed, outputs random", "Tip: check shapes before you train", "Tip: to rebuild without noise, decode the mean"],
 ["The result: the shapes are right, the means are fixed, and the outputs are random.",
  "A tip. Always push a few examples through a new network and check the shapes, before you spend any time training it.",
  "And when you just want the best rebuild of an image, without randomness, decode the mean directly. We'll do exactly that when we measure errors."])
practice("During training, why is it useful that\nthe same image gives slightly different\ncodes each time?",
 "The decoder learns that a whole area\nnear the code means that digit: no gaps.",
 ["Your turn.", "During training, why is it useful that the same image gives slightly different codes each time?", "Pause and think.",
  "The decoder sees a whole neighbourhood of codes for each image.", "So it learns that the whole area means that digit, and the gaps between islands get filled in."], a_at=3)

# ---------------- Lesson 3
section(3, "A Loss with Two Parts", "rebuild well, stay near the bell curve",
 ["Lesson 3. A loss with two parts.", "The VAE's loss asks for two things at once, and the balance between them is what makes it work."], "Lesson 3: A loss with two parts")
add("bullets", ["Part one is the rebuild loss. As in Unit 2, it compares the rebuilt image with the real one.",
 "This time we'll use binary cross-entropy, summed over the sixty-four pixels. It treats each pixel as a probability of ink, and it punishes confident mistakes hard. It's the usual choice for pixels between zero and one.",
 "Part two is the KL divergence. It measures how far each cloud is from the standard bell curve. A cloud at zero with a spread of one costs nothing. A cloud far away, or very narrow, costs a lot.",
 "The loss is the rebuild part plus beta times the KL part. For now, beta is one."],
 ch="The two parts", head="The two parts of the loss",
 items=["Rebuild: binary cross-entropy, summed", "KL: how far each cloud is from the bell curve", "Loss = rebuild + beta x KL", "For now, beta = 1"])
add("compare", ["The two parts pull in opposite directions.",
 "The rebuild part wants every image to have its own narrow, separate cloud, so it can be rebuilt exactly. Left alone, that gives the islands of Unit 2.",
 "The KL part wants every cloud to be the same standard bell curve. Left alone, every image gets the same code, and the decoder can only draw one average blur.",
 "Together they meet in the middle: clouds that are different enough to rebuild each digit, and overlapping enough to fill one tidy region."],
 ch="A tug of war", head="A tug of war",
 left=dict(title="Rebuild part", items=["Narrow, separate clouds", "Exact rebuilds", "Alone: islands"], color="#4cc9f0"),
 right=dict(title="KL part", items=["Every cloud = bell curve", "Tidy, shared region", "Alone: one blur"], color="#ffd166"))
code("The loss function", ["The code. The rebuild part: binary cross-entropy between the rebuilt and real pixels, with no reduction, so we get one value per pixel.",
 "Sum over the sixty-four pixels, and average over the images.",
 "The KL part. For a bell-curve cloud, it has an exact formula: a half, times the mean squared, plus the variance, minus one, minus the log-variance.",
 "Again, sum over the code numbers and average over the images.",
 "Return the total, and the two parts separately, so we can watch them."],
 LOSS, [], [{"hl": [1, 2]}, {"hl": [2]}, {"hl": [3, 4]}, {"hl": [4]}, {"hl": [5]}], ch="The loss function", pre=["import torch", "import torch.nn.functional as F"])
worked(3, "KL by hand", "Find the KL cost of three clouds:\nmean 0 and log-variance 0; mean 2 and\nlog-variance 0; mean 0, log-variance -2.", "0.5 x (mu^2 + e^logvar - 1 - logvar)",
 ["Worked example. Let's get a feel for the KL part, by computing it for three single clouds.",
  "One sitting on the bell curve, one moved away from it, and one squeezed narrow."])
add("table", ["Step by step, with the formula: a half, times the mean squared, plus e to the log-variance, minus one, minus the log-variance.",
 "Cloud one, mean zero, log-variance zero. Zero, plus one, minus one, minus zero, is zero. No cost. It is the bell curve.",
 "Cloud two, mean two. Four, plus one, minus one, minus zero, is four. Times a half: a cost of two. Moving away costs.",
 "Cloud three, log-variance minus two. Zero, plus zero point one three five, minus one, plus two, is one point one three five. Times a half: about zero point five seven. Squeezing narrow costs too."],
 ch="Step by step", head="Step by step: the KL cost of three clouds", cols=["Cloud", "Inside the bracket", "KL"], widths=[4.4, 4.8, 3.0],
 rows=[["mean 0, logvar 0", "0 + 1 - 1 - 0 = 0", "0"], ["mean 2, logvar 0", "4 + 1 - 1 - 0 = 4", "2"], ["mean 0, logvar -2", "0 + 0.135 - 1 + 2", "0.57"]])
code("Check in code", ["Let's check with the code. Three clouds as tensors: the means, and the log-variances.",
 "Apply the same formula, element by element.",
 "Zero, two, and zero point five seven. Exactly our hand calculation."],
 ["mu = torch.tensor([0.0, 2.0, 0.0])", "logvar = torch.tensor([0.0, 0.0, -2.0])", "kl = 0.5 * (mu ** 2 + logvar.exp()", "            - 1 - logvar)", "print(kl.round(decimals=2))"],
 ["tensor([0.0000, 2.0000, 0.5700])"],
 [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4], "out": 1}], ch="Check in code", pre=["import torch"])
code("The train function", ["Now training. Fix the seed, and make a VAE.",
 "An Adam optimizer, with a learning rate of zero point zero zero five.",
 "Each step: run all the training images through the VAE,",
 "compute the loss with its two parts,",
 "and the usual three lines: clear, backpropagate, step. One thousand steps takes a few seconds."],
 TRAIN, [], [{"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8]}, {"hl": [9, 10, 11, 12]}], ch="The train function", pre=D0 + MODEL + LOSS)
code("Watching both parts", ["Let's watch both parts as it learns. The same loop, printing the loss, the rebuild part, and the KL part every two hundred and fifty steps.",
 "Run it.",
 "At the start, the rebuild part is about forty-five, and the KL part is almost zero. The untrained encoder gives clouds near the bell curve, but useless rebuilds.",
 "Then the rebuild part falls fast, to about twenty-one, while the KL part rises to about three. The clouds move apart just enough to tell the digits apart.",
 "That rise in the KL part isn't a failure. It's the price of rebuilding well, and the loss keeps it small."],
 ["torch.manual_seed(0)", "vae = VAE(8)", "opt = torch.optim.Adam(vae.parameters(),", "                       lr=0.005)", "for step in range(1000):", "    r, mu, logvar = vae(Xtr)", "    loss, rec, kl = vae_loss(r, Xtr, mu,", "                             logvar)", "    opt.zero_grad()", "    loss.backward()", "    opt.step()", "    if step % 250 == 0:", "        print(step, round(rec.item(), 1),", "              round(kl.item(), 1))"],
 ["0 44.9 0.1", "250 22.9 2.2", "500 21.5 2.9", "750 21.3 3.0"], [{"hl": [4, 5, 6, 7, 8, 9, 10]}, {"hl": [11, 12, 13]}, {"hl": [12, 13], "out": 1}, {"hl": [12, 13], "out": 4}, {"hl": [13], "out": 4}], ch="Watching both parts", pre=D0 + MODEL + LOSS)
tips(["Result: rebuild part falls, KL part rises a little", "Tip: print the two parts separately", "Tip: KL of exactly 0 is a warning sign"],
 ["The result: the rebuild part falls from about forty-five, and the KL part settles at a small, steady value.",
  "A tip. Always print the two parts separately. The total alone can hide which part is doing what.",
  "And a KL part of exactly zero is a warning sign. It means the codes carry no information at all. We'll see that happen in Lesson 5."])
practice("A cloud has mean 1 and log-variance 0.\nWhat is its KL cost?",
 "0.5 x (1 + 1 - 1 - 0) = 0.5.",
 ["Your turn.", "A cloud has a mean of one and a log-variance of zero. What is its KL cost?", "Pause and work it out.",
  "One, plus one, minus one, minus zero, is one.", "Times a half: zero point five."], a_at=3)

# ---------------- Lesson 4
section(4, "Sampling New Digits", "random numbers in, digits out",
 ["Lesson 4. Sampling new digits.", "Now the payoff. We throw away the encoder, and draw codes straight from the standard bell curve."], "Lesson 4: Sampling new digits")
code("The sample function", ["Sampling takes three lines. Fix a seed, so the samples are repeatable.",
 "Find the code size from the mean head.",
 "Then draw n codes from the standard bell curve with randn, and decode them. No encoder, and no training images. Just random numbers."],
 SAMPLE, [], [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3, 4, 5]}], ch="The sample function", pre=["import torch"])
add("bullets", ["To judge the samples fairly, we'll bring back two measures from the earlier units.",
 "Confidence: how sure a judge, trained on real digits, is about each image. Does it look like some digit?",
 "Distance: how far each image is from the nearest real training digit. Too far means unrealistic. Almost zero would mean a copy.",
 "And we'll compare three things: real test digits, the plain autoencoder's random codes from Unit 2, and our VAE."],
 ch="Two measures", head="Two measures, three contenders",
 items=["Confidence: does it look like a digit?", "Distance: how far from the nearest real digit?", "Real digits, plain autoencoder, VAE"])
code("The measures", ["The judge: logistic regression on the real training digits.",
 "A nearest-neighbour search over the training digits, for the distance.",
 "Confidence: the judge's largest probability, averaged over the images.",
 "And distance: the average distance to the nearest training digit."],
 MEAS, [], [{"hl": [0, 2, 3, 4]}, {"hl": [1, 5, 6]}, {"hl": [7, 8, 9]}, {"hl": [10, 11, 12]}], ch="The measures", pre=D0, maxh=6.3, y=-0.65)
worked(4, "the VAE against the plain autoencoder", "Draw 100 digits from each generator.\nMeasure confidence and distance, and\ncompare with real test digits.", "sample, plain_ae_samples, conf, distance",
 ["Worked example. Is the VAE really a better generator than the plain autoencoder?",
  "One hundred samples from each, the same two measures, and real digits as the reference."])
code("Measure all three", ["Train the VAE, and draw one hundred samples. And one hundred from the plain autoencoder of Unit 2, built exactly as in that unit.",
 "Measure the real test digits first.",
 "Confidence zero point nine, distance one point zero eight. That's what real looks like.",
 "The plain autoencoder.",
 "The confidence we saw in Unit 2, and a distance of one point five: far from any real digit. Its samples are out at sea.",
 "And the VAE.",
 "A little more confident, and a distance of one point one seven, close to the real digits. Not copies, but close to where real digits live."],
 FIT + ["vf = sample(vae, 100)", "af = plain_ae_samples(100)", "R = Xte.numpy()", 'print("real", conf(R), distance(R))', 'print("plain", conf(af), distance(af))', 'print("vae", conf(vf), distance(vf))'],
 ["real 0.9 1.08", "plain 0.65 1.48", "vae 0.68 1.17"], [{"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [4], "out": 1}, {"hl": [5]}, {"hl": [5], "out": 2}, {"hl": [6]}, {"hl": [6], "out": 3}], ch="Measure all three", pre=D0 + FN + AE + MEAS)
add("table", ["Step by step.",
 "Real test digits: confidence zero point nine, distance one point zero eight.",
 "The plain autoencoder from random codes: confidence zero point six five, and a distance of one point five. Far from the real digits.",
 "The VAE from the bell curve: confidence zero point six eight, a little higher, and a distance of one point one seven.",
 "The confidence gain is modest, but the distance tells the real story. The VAE's digits sit in the same neighbourhood as the real ones, not out at sea. That's what the tidy code space buys."],
 ch="Step by step", head="Step by step: three contenders", cols=["Images", "Confidence", "Distance"], widths=[5.2, 3.5, 3.5],
 rows=[["Real test digits", "0.9", "1.08"], ["Plain autoencoder", "0.65", "1.5"], ["VAE", "0.68", "1.17"]])
add("pixels", ["Here's a map of the code space itself. For this picture we trained a VAE with only two code numbers, so the whole space is a flat square.",
 "Each tile is the decoder's output for one point, from minus two to two in both directions. There's no sea: every point draws a digit, and neighbouring points draw similar digits, with smooth changes from one kind to the next."],
 ch="A map of the code space", head="A VAE with a 2-number code: the whole map", images=[dict(px=p) for p in _grid],
 vmax=1, groups=[list(range(36))], at=[1], cell=0.105, gap=0.12, per_row=6, vgap=0.12, maxh=5.6)
tips(["Result: much closer to real digits (1.17 vs 1.48)", "Tip: sample from exactly the training prior", "Tip: compare generators with the same measures"],
 ["The result: the VAE's random digits are a little more recognisable, and much closer to real ones, than the plain autoencoder's.",
  "A tip. Sample from exactly the bell curve that the KL part pulled the clouds towards. That's the region the decoder was trained on.",
  "And compare generators with the same measures, the same number of samples, and fixed seeds. Otherwise the comparison means nothing."])
add("bullets", ["Where are VAEs used today?",
 "As generators on their own, for small images, molecules for new medicines, and music. They train quickly and steadily, and their code space is smooth to explore.",
 "Inside larger systems. Many of today's best image and video generators start with a VAE, which squeezes each picture into a small grid of codes. All the generating happens there, and the VAE's decoder turns the result back into pixels at the end.",
 "And for finding what's unusual, as with plain autoencoders, but with a score that comes from probability.",
 "Their main weakness is the one you can see on screen: samples tend to be a little soft. Fixing that is where diffusion models come in."],
 ch="Where VAEs are used", head="Where VAEs are used",
 items=["Small images, molecules, music", "Inside big image and video generators", "Spotting the unusual", "Weakness: samples a little soft"])
practice("Why can we sample from the standard\nbell curve, without ever looking at the\ncodes of the training images?",
 "The KL part pulled every cloud onto\nthat bell curve during training.",
 ["Your turn.", "Why can we sample from the standard bell curve, without ever looking at the codes of the training images?", "Pause and think.",
  "Because the KL part pulled every cloud onto that bell curve during training.", "So we already know where the codes live. In Unit 2, we had to measure that."], a_at=3)

# ---------------- Lesson 5
section(5, "The Balance", "beta, between sharp and tidy",
 ["Lesson 5. The balance.", "The number beta, in front of the KL part, sets the balance of the tug of war. It changes everything."], "Lesson 5: The balance")
add("bullets", ["What does beta do?",
 "With a small beta, the rebuild part wins. Sharp rebuilds, but the clouds drift apart, and we drift back towards islands.",
 "With a large beta, the KL part wins. The clouds all collapse onto the bell curve, the codes carry no information, and the decoder can only draw one blurry average.",
 "Beta equal to one is the classic VAE. But it's a choice, and like the code size in Unit 2, we should measure it."],
 ch="What beta does", head="What beta does",
 items=["Small beta: sharp rebuilds, drifting clouds", "Large beta: collapse, one blurry average", "Beta = 1: the classic VAE", "Measure, don't guess"])
worked(5, "choose beta", "Train VAEs with beta 0.25, 1 and 4.\nMeasure the rebuild error and how\nclose the samples are to real digits.", "train(beta=...), error, sample, distance",
 ["Worked example. Let's try three values of beta, and measure both sides of the trade.",
  "The rebuild error on test images, and the confidence and distance of random samples."])
code("Three values of beta", ["For beta a quarter, one, and four,",
 "train a VAE,",
 "draw one hundred samples,",
 "and print the rebuild error on the test images, the confidence, and the distance.",
 "Run it.",
 "Beta a quarter: the best rebuilds.",
 "Beta one: worse rebuilds, but samples much closer to real digits, one point one seven against one point two seven.",
 "Beta four: everything falls apart. The rebuild error jumps, the confidence drops to zero point three, and the samples drift far from real digits."],
 ["for beta in (0.25, 1.0, 4.0):", "    vae = train(beta=beta)", "    f = sample(vae, 100)", "    print(beta, error(vae, Xte),", "          conf(f), distance(f))"],
 ["0.25 0.0172 0.67 1.27", "1.0 0.0286 0.68 1.17", "4.0 0.0741 0.3 1.51"], [{"hl": [0]}, {"hl": [1]}, {"hl": [2]}, {"hl": [3, 4]}, {"hl": [0, 1, 2, 3, 4]}, {"hl": [3, 4], "out": 1}, {"hl": [3, 4], "out": 2}, {"hl": [3, 4], "out": 3}], ch="Three values of beta", pre=D0 + FN + MEAS)
add("pixels", ["Here are ten samples from the beta four VAE.",
 "They're nearly all the same grey blob. The KL part won the tug of war completely: every cloud sits on the bell curve, the code says nothing about the image, and the decoder draws its one safe average. This failure has a name: posterior collapse."],
 ch="Collapse", head="Beta = 4: posterior collapse", images=[dict(px=p) for p in _b4],
 vmax=1, groups=[list(range(10))], at=[0], cell=0.3, gap=0.45, per_row=5, vgap=0.35)
add("table", ["Step by step, with the rule: the samples closest to real digits, as long as the rebuild error stays below zero point zero five.",
 "Beta a quarter: rebuild error zero point zero one seven, which passes, and a distance of one point two seven.",
 "Beta one: rebuild error zero point zero two nine, which passes, and a distance of one point one seven. The closest.",
 "Beta four: rebuild error zero point zero seven four. It fails the rule, and its samples are the furthest away anyway.",
 "So our rule chooses beta equal to one, the classic VAE."],
 ch="Step by step", head="Step by step: choosing beta", cols=["Beta", "Rebuild error", "Distance"], widths=[3.4, 4.4, 4.4],
 rows=[["0.25", "0.0172  passes", "1.27"], ["1", "0.0286  passes", "1.17  closest"], ["4", "0.0741  fails", "1.51"]])
tips(["Result: beta = 1, the classic balance", "Tip: watch the KL part for collapse", "Tip: the right beta depends on your goal"],
 ["The result: beta equal to one gives the most realistic samples, with rebuilds that are still good.",
  "A tip. Watch the KL part during training. If it drops to zero, the codes have collapsed, and beta is too large.",
  "And the right beta depends on your goal. For compression, a smaller beta. For generating, around one. Some researchers use a larger beta on purpose, to make each code number mean one clear thing, like slant or thickness."])
mistakes(["Outputting spread instead of log-variance", "Forgetting the KL part: back to islands", "Sampling from the wrong region"],
 ["Three common mistakes.",
  "Making the encoder output the spread itself. It can go negative. Output the log-variance.",
  "Forgetting the KL part, or setting beta to zero. Then you have a plain autoencoder again, with islands.",
  "And sampling from anywhere other than the standard bell curve, which is the only region the decoder was trained to understand."])
practice("A VAE's KL part is exactly 0 after\ntraining. What will its samples\nlook like?",
 "Nearly all the same blurry average:\nthe codes carry no information.",
 ["Your turn.", "A VAE's KL part is exactly zero after training. What will its samples look like?", "Pause and think.",
  "Nearly all the same blurry average.", "A KL part of zero means every cloud is the bell curve, so the code tells the decoder nothing about the image."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 3 together.", "Here is the whole unit as one program: data, the VAE, its loss, training, sampling and measuring."],
 ch="Putting it all together: the complete program", tag="Putting it all together", color="#ffd166", title="A VAE, Start to Finish", sub="model, loss, training, sampling, measures")
add("flow", ["The program has four parts.",
 "Part one, the data.",
 "Part two, the VAE and its loss.",
 "Part three, training and sampling.",
 "And part four measures the samples, and compares them with real digits."],
 ch="The plan", head="The plan", steps=["1 Data", "2 Model\nand loss", "3 Train and\nsample", "4 Measure"], note="One program, from digits to brand-new digits", at=[1, 2, 3, 4, 4])
code("Part 1: data", ["Part one. The imports, including torch dot nn dot functional for the binary cross-entropy.",
 "Load the digits from zero to one, split them,",
 "and turn them into tensors."],
 D0, [], [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [6, 7, 8, 9, 10]}, {"hl": [11, 12]}], ch="Part 1: data", maxh=6.3, y=-0.65)
code("Part 2: model", ["Part two. The VAE: a shared body, the two heads for the mean and the log-variance, and the decoder.",
 "And the forward pass, with the reparameterization trick."],
 MODEL, [], [{"hl": list(range(10))}, {"hl": list(range(10, 17))}], ch="Part 2: model", pre=D0, maxh=6.3, y=-0.65)
code("Part 2: loss", ["Still part two. The loss: the rebuild part, binary cross-entropy summed over the pixels,",
 "plus beta times the KL part, the cost of each cloud's distance from the standard bell curve."],
 LOSS, [], [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5]}], ch="Part 2: loss", pre=D0 + MODEL)
code("Part 3: train and sample", ["Part three. The train function: one thousand steps of Adam on the full training set.",
 "The sample function: random codes from the bell curve, through the decoder.",
 "And the error function, which rebuilds each image from its mean code."],
 TRAIN + SAMPLE + ERR, [], [{"hl": list(range(13))}, {"hl": list(range(13, 19))}, {"hl": list(range(19, 24))}], ch="Part 3: train and sample", pre=D0 + MODEL + LOSS, maxh=6.3, y=-0.65)
code("Part 4: measure", ["Part four. With the judge and the distance measure from before, train the VAE and draw one hundred digits.",
 "Print the rebuild error, and the confidence and distance of the samples, next to those of real digits.",
 "The same numbers as in the worked examples. Because every seed is fixed, anyone who runs this program gets exactly these results."],
 FIT + ["vf = sample(vae, 100)", 'print("rebuild", error(vae, Xte))', "R = Xte.numpy()", 'print("real", conf(R), distance(R))', 'print("vae", conf(vf), distance(vf))'],
 ["rebuild 0.0286", "real 0.9 1.08", "vae 0.68 1.17"], [{"hl": [0, 1]}, {"hl": [2, 3, 4, 5]}, {"hl": [2, 3, 4, 5], "out": 3}], ch="Part 4: measure", pre=D0 + FN + MEAS)
add("table", ["Let's collect the whole unit in one table.",
 "A VAE's encoder gives a cloud, a mean and a log-variance, instead of a point.",
 "The reparameterization trick, mean plus spread times epsilon, makes it trainable.",
 "The loss has two parts: rebuild well, and keep every cloud near the standard bell curve.",
 "And to generate, draw codes from that bell curve and decode them, with beta setting the balance."],
 ch="The unit in one table", head="The unit in one table", cols=["Idea", "In one line"], widths=[4.0, 8.4],
 rows=[["VAE encoder", "A cloud: mean and log-variance"], ["The trick", "z = mean + spread x epsilon"], ["The loss", "Rebuild + beta x KL"], ["Generating", "Bell-curve codes through the decoder"]])
practice("Our VAE's samples are recognisable,\nbut a little blurry. What could make\nthem sharper?",
 "A bigger decoder, more data, or a\ndifferent kind of model: Unit 4.",
 ["One last question.", "Our VAE's samples are recognisable, but a little blurry. What could make them sharper?", "Pause and think.",
  "A bigger network, more data, or a smaller beta, at some cost.", "Or a different kind of generator altogether, one that builds an image in many small steps. That's Unit 4."], a_at=3)
add("outro", ["That's Unit 3. You've built a variational autoencoder, trained it with a two-part loss, and drawn brand-new digits from pure random numbers.",
 "If this helped, subscribe to Sigma AI Academy.",
 "In Unit 4, you'll meet the method behind today's best image generators: diffusion models, which turn pure noise into an image, one small step at a time."], next="Next: Unit 4, Diffusion Models")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
