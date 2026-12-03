from gen_common import COURSE, UNITS, helpers, verify, run, px
import torch as _t; _t.set_num_threads(1)
META = dict(
 slug="gen_u8", course=COURSE, unit_no=8, unit="A Complete Generative AI Project", units=UNITS,
 title="Build a Complete Generative AI Project in PyTorch: Plan, Train, Test, Ship | Generative AI Unit 8",
 summary="In the final unit of the Generative AI course you build one complete project from start to finish: a handwriting generator that takes any number you type, like 2026, and writes it by hand, differently every time. You plan the project with clear goals and measures, split the data three ways, train with mini-batches and a data loader, track a validation loss and keep the best checkpoint, then test the model honestly against simple baselines that each beat it on one measure. Finally you ship it: a function anyone can call, a saved image, and a model card that says what it can and can't do. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program. Every program shown has been run, and the output on screen is its real output.",
 prev="Generative AI, Unit 7: Generating Video", next="Next course: AI Projects for Beginners",
 tags="generative AI project, machine learning project, PyTorch project, diffusion model project, DataLoader, mini-batch training, validation set, model checkpoint, baselines, model card, handwriting generator, generative AI, Python, Sigma AI Academy",
 hashtags="#GenerativeAI #PyTorch #MachineLearning",
 thumb=("GENERATIVE AI  ·  UNIT 8", "BUILD IT", "START TO END", "a complete project"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)

IMP = ["import numpy as np", "import torch", "import torch.nn as nn", "from sklearn.datasets import load_digits", "import sklearn.model_selection as ms"]
DATA = ["d = load_digits()", "X, y = d.data / 8 - 1, d.target", "Xtr, Xte, ytr, yte = ms.train_test_split(", "    X, y, test_size=0.25, random_state=0,", "    stratify=y)",
        "Xf, Xv, yf, yv = ms.train_test_split(", "    Xtr, ytr, test_size=0.2, random_state=0,", "    stratify=ytr)"]
LOADER = ["from torch.utils.data import TensorDataset", "from torch.utils.data import DataLoader", "def f32(a):", "    return torch.tensor(a).float()",
          "ds = TensorDataset(f32(Xf), torch.tensor(yf))", "dl = DataLoader(ds, batch_size=128,", "                shuffle=True)"]
SCHED = ["T = 100", "beta = torch.linspace(1e-4, 0.1, T)", "alpha = 1 - beta", "abar = torch.cumprod(alpha, 0)"]
NOISY = ["def noisy(x0, t, e):", "    ab = abar[t].reshape(-1, 1)", "    keep = ab.sqrt() * x0", "    return keep + (1 - ab).sqrt() * e"]
MODEL = ["class Denoiser(nn.Module):", "    def __init__(self, h=256):", "        super().__init__()", "        self.time = nn.Embedding(T, h)", "        self.label = nn.Embedding(11, h)", "        self.inp = nn.Linear(64, h)", "        self.mid = nn.Sequential(",
         "            nn.SiLU(), nn.Linear(h, h),", "            nn.SiLU(), nn.Linear(h, h),", "            nn.SiLU(), nn.Linear(h, 64))", "    def forward(self, x, t, c):", "        h = self.inp(x) + self.time(t)", "        h = h + self.label(c)", "        return self.mid(h)"]
LOSS = ["def step_loss(net, x, c, drop=0.1):", "    t = torch.randint(0, T, (len(x),))", "    e = torch.randn_like(x)", "    c = c.clone()", "    c[torch.rand(len(c)) < drop] = 10", "    pred = net(noisy(x, t, e), t, c)", "    return ((pred - e) ** 2).mean()"]
VAL = ["torch.manual_seed(123)", "xv = f32(Xv).repeat(4, 1)", "cv = torch.tensor(yv).repeat(4)", "tv = torch.randint(0, T, (len(xv),))", "ev = torch.randn_like(xv)", "def val_loss(net):", "    with torch.no_grad():",
       "        pred = net(noisy(xv, tv, ev), tv, cv)", "        err = ((pred - ev) ** 2).mean()", "    return round(err.item(), 4)"]
SAVE = ["def save(net):", '    torch.save(net.state_dict(), "best.pt")']
TRAIN = ["import torch.optim.lr_scheduler as ls", "torch.manual_seed(0)", "net = Denoiser()", "opt = torch.optim.Adam(net.parameters(),", "                       lr=0.002)", "sched = ls.CosineAnnealingLR(opt, 400)", 'best = float("inf")',
         "for epoch in range(1, 401):", "    for xb, cb in dl:", "        loss = step_loss(net, xb, cb)", "        opt.zero_grad()", "        loss.backward()", "        opt.step()", "    sched.step()", "    if epoch % 50 == 0:", "        v = val_loss(net)",
         "        print(epoch, v)", "        if v < best:", "            best = v", "            save(net)"]
LOADNET = ["net = Denoiser()", 'net.load_state_dict(torch.load("best.pt"))']
GUESS = ["def clean_guess(x, e, t):", "    ab = abar[t]", "    x0 = (x - (1 - ab).sqrt() * e) / ab.sqrt()", "    x0 = x0.clamp(-1, 1)", "    e = (x - ab.sqrt() * x0) / (1 - ab).sqrt()", "    return x0, e"]
GEN = ["def generate(labels, w=2.0, steps=20, seed=1):", "    torch.manual_seed(seed)", "    n = len(labels)", "    c = torch.tensor(labels)", "    u = torch.full((n,), 10)", "    x = torch.randn(n, 64)", "    ts = list(range(T - 1, -1, -(T // steps)))",
       "    with torch.no_grad():", "        for i, t in enumerate(ts):", "            tt = torch.full((n,), t)", "            ec = net(x, tt, c)", "            eu = net(x, tt, u)", "            e = eu + w * (ec - eu)", "            x0, e = clean_guess(x, e, t)",
       "            if i + 1 == len(ts):", "                return ((x0 + 1) / 2).numpy()", "            x = noisy(x0, ts[i + 1], e)"]
MEAS = ["import sklearn.linear_model as lm", "import sklearn.neighbors as nb", "judge = lm.LogisticRegression(max_iter=2000)", "judge.fit((Xtr + 1) / 2, ytr)", "near = nb.NearestNeighbors(n_neighbors=1)", "near.fit((Xf + 1) / 2)",
        "def report(name, imgs, labs):", "    lab = np.array(labs)", "    ok = (judge.predict(imgs) == lab).mean()", "    s = [imgs[lab == k].std(0).mean()", "         for k in range(10)]", "    dist = near.kneighbors(imgs)[0].mean()",
        "    print(name, round(ok, 2),", "          round(float(np.mean(s)), 3),", "          round(dist, 2))"]
LABS = ["labs = [k for k in range(10)", "        for _ in range(20)]"]
BASES = ['report("model", generate(labs), labs)', "avg = np.stack([(Xf[yf == k] + 1).mean(0) / 2", "                for k in range(10)])", 'report("average", avg[labs], labs)', "rng = np.random.default_rng(0)",
         "pick = [rng.choice(np.where(yf == k)[0])", "        for k in labs]", 'report("copy", (Xf[pick] + 1) / 2, labs)', 'report("noise", rng.random((200, 64)), labs)',
         "pick = [rng.choice(np.where(yte == k)[0])", "        for k in labs]", 'report("real", (Xte[pick] + 1) / 2, labs)']
WRITE = ["def write(number, seed=1):", "    labs = [int(ch) for ch in number]", "    imgs = generate(labs, seed=seed)", "    rows = imgs.reshape(-1, 8, 8)", "    return np.hstack(list(rows))"]
READ = ["def read(strip):", "    n = strip.shape[1] // 8", "    parts = np.hsplit(strip, n)", "    flat = [p.reshape(64) for p in parts]", "    d = judge.predict(flat)", '    return "".join(str(k) for k in d)']
PNG = ["from PIL import Image", "def save_png(strip, name):", "    a = (strip * 255).astype(np.uint8)", "    img = Image.fromarray(a)", "    big = img.resize((a.shape[1] * 10, 80))", "    big.save(name)"]
BASE = IMP + DATA + LOADER + SCHED + NOISY + MODEL + LOADNET + GUESS + GEN

# pictures, made by the same code
_g = run(BASE + MEAS + WRITE + ["strips = [write('2026', s) for s in (1, 2, 3)]", "nums = write('0123456789')", "real = (np.hstack(list(Xte[:4].reshape(-1, 8, 8))) + 1) / 2",
     "avg = np.stack([(Xf[yf == k] + 1).mean(0) / 2 for k in range(10)])", "avg2 = np.hstack([avg[k].reshape(8, 8) for k in (2, 0, 2, 6)])"])
def _fr(v): return [[float(x) for x in row] for row in v]
_strips = [_fr(s) for s in _g["strips"]]; _nums = _fr(_g["nums"]); _avg = _fr(_g["avg2"])

# ---------------- Hook
add("pixels", ["Type a number, any number. Here, twenty twenty-six.",
 "And a program writes it by hand. Run it again, and you get a different handwriting. And again. Three runs, three different hands, every digit readable.",
 "This is the final project of the course. You'll build it from start to finish, the way real AI projects are built: a clear plan, clean data, training you can trust, honest tests against simple baselines, and a finished tool anyone can use.",
 "And at the end, you'll find out which simple trick beats our model on every single test, except one."],
 ch="What you'll build", head='write("2026"), three times', images=[dict(px=p, label=f"seed {k + 1}") for k, p in enumerate(_strips)],
 vmax=1, groups=[[0], [1, 2]], at=[0, 1], cell=0.2, gap=0.45, per_row=1, vgap=0.55)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Generative AI, Unit 8: a complete generative AI project.",
 "First, you'll plan the project, with goals, measures and three data splits.",
 "Then you'll train in mini-batches, with a data loader.",
 "Next, you'll track a validation loss, and keep the best checkpoint.",
 "Then you'll test the model honestly, against simple baselines.",
 "And finally, you'll ship it, with a function, an image and a model card.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 8: A Complete Project",
 topics=["1  Plan the project", "2  Mini-batches", "3  Validation and checkpoints", "4  Test against baselines", "5  Ship it"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "Plan the Project", "goal, measures and data, before any code",
 ["Lesson 1. Plan the project.", "Most failed AI projects fail before the first line of code: nobody wrote down what success looks like."], "Lesson 1: Plan the project")
add("bullets", ["Here's our project, in one sentence.",
 "A handwriting generator. You type a number, like twenty twenty-six, and it writes each digit by hand, in a new handwriting every time.",
 "It brings the whole course together. The guided diffusion model from Unit 5 draws each digit, and we'll add everything a real project needs around it.",
 "Writing the goal as one plain sentence matters. It tells you what to build, and just as important, what not to build. We won't draw letters, or colours, or whole words."],
 ch="The goal", head="The goal, in one sentence",
 items=["Type a number, get it in handwriting", "A new handwriting every time", "Guided diffusion from Unit 5, plus a real project", "One sentence: what to build, and what not to"])
add("table", ["Next, the measures. How will we know it works? We write them down now, before we train anything, so we can't move the goal later.",
 "One. Asked: the judge must read the digit we asked for at least nine times in ten.",
 "Two. Variety: two sevens shouldn't be identical. Each digit should vary about as much as real handwriting does.",
 "Three. Not copied: the drawings mustn't be exact copies of training images. We'll measure the distance to the closest training image, which must not be zero."],
 ch="The measures", head="Three measures, written before training", cols=["Measure", "Question", "Pass if"], widths=[3.0, 5.6, 3.6],
 rows=[["Asked", "Is it the digit we asked for?", "0.9 or more"], ["Variety", "Do drawings of one digit differ?", "close to real"], ["Not copied", "Distance to the nearest training image", "above 0"]])
add("flow", ["And the data, split three ways.",
 "The training set is what the model learns from.",
 "The validation set is for choosing: which checkpoint to keep, and which settings to use. We look at it often.",
 "The test set is locked away until the very end. We use it once, for the final report. If you choose anything by looking at the test set, it's no longer a fair test.",
 "We already used this idea in the machine learning course. Now it's a habit."],
 ch="Three splits", head="Three data splits", steps=["Train\n(learn)", "Validation\n(choose)", "Test\n(report once)"], note="Never choose anything by looking at the test set", at=[1, 1, 2, 3])
code("Split the data", ["Here's the split. First, the familiar one: a quarter of the digits become the test set.",
 "Then we split the rest again: a fifth of it becomes the validation set. Stratify keeps the same share of every digit in each part.",
 "Let's print the sizes."],
 DATA + ["print(len(Xf), len(Xv), len(Xte))"],
 ["1077 270 450"], [{"hl": [2, 3, 4]}, {"hl": [5, 6, 7]}, {"hl": [8], "out": 1}], ch="Split the data", pre=IMP)
worked(1, "check the split", "1,797 digits: a quarter to test, then\na fifth of the rest to validation.\nHow many in each part, and per digit?", "keep each digit's share the same in every split",
 ["Let's work through an example. Where do our seventeen hundred and ninety-seven digits go?",
  "Take a quarter for testing, then a fifth of what's left for validation."])
add("table", ["Step by step.",
 "A quarter of one thousand, seven hundred and ninety-seven, rounded up, is four hundred and fifty. That's the test set.",
 "One thousand, three hundred and forty-seven remain. A fifth of them, rounded up, is two hundred and seventy, for validation.",
 "That leaves one thousand and seventy-seven to train on.",
 "And per digit: about a hundred and eight of each in training, twenty-seven in validation, and forty-five in the test set."],
 ch="Step by step", head="Step by step: where the digits go", cols=["Part", "Calculation", "Digits", "Per digit"], widths=[3.2, 4.6, 2.2, 2.4],
 rows=[["Test", "1,797 / 4", "450", "~45"], ["Left", "1,797 - 450", "1,347", ""], ["Validation", "1,347 / 5", "270", "~27"], ["Train", "1,347 - 270", "1,077", "~108"]])
tips(["Result: 1,077 train, 270 validate, 450 test", "Tip: write the measures before you train", "Tip: fix random_state so splits repeat"],
 ["The result: one thousand and seventy-seven digits to train on, two hundred and seventy to choose with, and four hundred and fifty locked away.",
  "A tip. Write the measures down before training. Once you've seen the results, it's very tempting to pick the measure your model happens to be good at.",
  "And always fix random state. Then the split is the same every time you run the program, and results from different days can be compared fairly."])
practice("You try 5 settings and keep the one\nwith the best test score. Is that\nscore a fair final result?",
 "No. You chose with it, so it's too\nhopeful. Choose on validation.",
 ["Your turn.", "You try five settings, and keep the one with the best test score. Is that score a fair final result?", "Pause and think.",
  "No. You used the test set to choose, so the score is too hopeful: it got a little lucky on exactly those images.", "Choose on the validation set, and touch the test set only once, at the end."], a_at=3)

# ---------------- Lesson 2
section(2, "Mini-Batches", "learn from a few examples at a time",
 ["Lesson 2. Mini-batches.", "Back in Unit 2, I promised we'd learn how real projects feed data to a model. Here it is."], "Lesson 2: Mini-batches")
add("compare", ["So far, every training step used the whole training set at once. That's called full-batch training.",
 "With seventeen hundred tiny images, that's fine. But real datasets have millions of large images. They don't fit in memory at once, and one step would take minutes.",
 "Mini-batch training takes a small random handful, say a hundred and twenty-eight images, takes one step, then the next handful, and so on.",
 "Each step is cheaper, there are many more of them, and the randomness even helps the model generalize. Almost every real model is trained this way."],
 ch="Full batch or mini-batch", head="Full batch, or mini-batches",
 left=dict(title="Full batch", items=["Every image, every step", "Must fit in memory", "Few, slow steps"], color="#4cc9f0"),
 right=dict(title="Mini-batches", items=["128 random images a step", "Any dataset size", "Many fast steps"], color="#ffd166"))
add("bullets", ["Three words you'll hear all the time.",
 "A batch is one handful of examples, used for one training step. The batch size is how many are in it.",
 "An epoch is one full pass through the training set, batch by batch, so that every example is seen once.",
 "And shuffling means mixing the order before each epoch. Without it, the model would see the same batches in the same order, every time, and could learn the order instead of the data."],
 ch="Batch, epoch, shuffle", head="Batch, epoch, shuffle",
 items=["Batch: one handful, one step", "Epoch: one full pass through the data", "Shuffle: a new order every epoch", "Without shuffling, the order is learned too"])
code("The data loader", ["PyTorch does all of this for us. A TensorDataset pairs each image with its label.",
 "A small helper, f32, turns a NumPy array into a float tensor.",
 "And the DataLoader serves the dataset in batches of a hundred and twenty-eight, shuffled every epoch.",
 "Let's take one batch, and print how many batches there are, the batch's shape, and its first eight labels.",
 "Nine batches per epoch. Each batch holds a hundred and twenty-eight images of sixty-four pixels, and the labels come in a random order, because of the shuffle."],
 LOADER + ["torch.manual_seed(0)", "xb, cb = next(iter(dl))", "print(len(dl), tuple(xb.shape))", "print(cb[:8].tolist())"],
 ["9 (128, 64)", "[3, 7, 2, 7, 5, 7, 5, 3]"], [{"hl": [0, 1, 4]}, {"hl": [2, 3]}, {"hl": [5, 6]}, {"hl": [7, 8, 9, 10]}, {"hl": [9, 10], "out": 2}], ch="The data loader", pre=IMP + DATA)
add("bullets", ["In bigger projects, the data loader does even more.",
 "Real images don't sit in memory. They're files on disk, and the loader reads each batch from disk only when it's needed.",
 "It can use several worker processes, so the next batch is being prepared while the model trains on this one.",
 "And it can change each image a little as it loads, flipping or cropping it, so the model sees more variety. That's called data augmentation. Our tiny project doesn't need any of this, but the code shape stays exactly the same."],
 ch="Loaders in real projects", head="Data loaders in real projects",
 items=["Read batches from disk, on demand", "Workers prepare the next batch", "Augmentation: small random changes", "Same code shape, any size"])
code("One training step", ["The loss for one batch is the same as in Unit 5. A random step and random noise for each image,",
 "and one label in ten hidden, so the model also learns to draw without a label, which guidance needs.",
 "Then predict the noise, and return the squared error.",
 "The only difference from Unit 5: it gets a batch, x and c, instead of the whole training set."],
 LOSS, [], [{"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6]}, {"hl": [0]}], ch="One training step", pre=IMP + SCHED + NOISY)
worked(2, "count the steps", "1,077 images, batches of 128, 400\nepochs. How many batches per epoch,\nhow many steps in all, and how big\nis the last batch?", "batches per epoch = 1,077 / 128, rounded up",
 ["Let's work through an example. How many training steps will we take?",
  "Divide the training set by the batch size, rounding up, then multiply by the epochs."])
add("table", ["Step by step.",
 "One thousand and seventy-seven divided by a hundred and twenty-eight is eight point four. Rounded up: nine batches per epoch, just as the loader said.",
 "Eight full batches hold a thousand and twenty-four images, so the last batch holds the remaining fifty-three.",
 "Four hundred epochs, times nine batches: three thousand, six hundred steps.",
 "Each step sees only a hundred and twenty-eight images, so the whole training takes about the same work as four hundred and twenty full-batch steps. It runs in about a quarter of a minute."],
 ch="Step by step", head="Step by step: counting steps", cols=["Question", "Calculation", "Answer"], widths=[4.2, 4.8, 3.2],
 rows=[["Batches per epoch", "1,077 / 128 = 8.4, round up", "9"], ["Last batch", "1,077 - 8 x 128", "53"], ["Steps in all", "400 x 9", "3,600"], ["Work", "400 full passes", "~15 s"]])
tips(["Result: 9 batches per epoch, 3,600 steps", "Tip: batch sizes are often powers of two", "Tip: smaller batches, smaller learning rate"],
 ["The result: nine batches per epoch, and three thousand six hundred steps, the last batch a little smaller.",
  "A tip. Batch sizes are usually powers of two, like thirty-two, sixty-four or a hundred and twenty-eight, because computer chips handle them efficiently.",
  "And if you make the batches much smaller, the steps get noisier, so you'll usually need a smaller learning rate too."])
practice("A dataset has 10,000 images and the\nbatch size is 64. How many batches\nper epoch?",
 "10,000 / 64 = 156.25, so 157 batches:\n156 full, one with 16.",
 ["Your turn.", "A dataset has ten thousand images, and the batch size is sixty-four. How many batches per epoch?", "Pause and think.",
  "Ten thousand divided by sixty-four is a hundred and fifty-six point two five.", "So a hundred and fifty-seven batches: a hundred and fifty-six full ones, and a last one with sixteen images."], a_at=3)

# ---------------- Lesson 3
section(3, "Validation and Checkpoints", "watch the right number, keep the best model",
 ["Lesson 3. Validation and checkpoints.", "While a model trains, we need a fair way to see how it's doing, and a way to keep its best version."], "Lesson 3: Validation and checkpoints")
add("bullets", ["Why not just watch the training loss?",
 "Because the training loss is measured on the images the model is learning from. A model can get better and better at its own training images, while getting worse at new ones. That's overfitting.",
 "The validation loss is the same loss, on images the model never trains on. If it stops falling, more training isn't helping.",
 "There's one more problem. Our loss is noisy, because every step picks random noise. So, for validation, we fix the noise once, and use the same noise every time. Then a change in the number means the model changed, not the dice."],
 ch="Why validation loss", head="Why a validation loss?",
 items=["Training loss: on images it learns from", "Validation loss: on images it never sees", "Stops falling? More training isn't helping", "Fix the noise, so the number is fair"])
code("A fair validation loss", ["Here's the validation loss. Seed the random numbers once, so the setup is the same every run.",
 "Repeat the validation images four times, for a steadier average.",
 "Draw the steps and the noise once, and keep them.",
 "Then val loss runs the model on exactly the same noisy images every time, with the real labels and no gradients, and returns the error."],
 VAL, [], [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6, 7, 8, 9]}], ch="A fair validation loss", pre=IMP + DATA + LOADER[2:4] + SCHED + NOISY)
add("bullets", ["Now, checkpoints.",
 "A checkpoint is a saved copy of the model's weights at one moment in training.",
 "Every fifty epochs, we measure the validation loss. If it's the best so far, we save the weights. If it's worse, we keep the old file.",
 "At the end, we load the best checkpoint, not simply the last one. If training ever starts to overfit, we've lost nothing. And if the computer crashes, we restart from the file."],
 ch="Checkpoints", head="Keep the best checkpoint",
 items=["Checkpoint: saved weights at one moment", "Every 50 epochs: measure validation loss", "Best so far? Save it", "Load the best, not the last"])
code("Train with validation", ["The training loop. Seed, model, Adam, and a cosine schedule over four hundred epochs.",
 "Best starts at infinity, so the first check always counts as an improvement.",
 "Each epoch walks through the loader, one batch at a time, taking one step per batch.",
 "Every fifty epochs, it measures the validation loss and prints it. If it beats the best so far, it saves a checkpoint.",
 "The validation loss falls all the way, from zero point three one one at epoch fifty, to zero point one nine zero five at epoch four hundred. It's still falling slowly at the end, so the last checkpoint is the best one, and it took about a quarter of a minute."],
 TRAIN, ["50 0.311", "100 0.2574", "150 0.242", "200 0.218", "250 0.207", "300 0.1989", "350 0.1918", "400 0.1905"], [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [6]}, {"hl": [7, 8, 9, 10, 11, 12, 13]}, {"hl": [14, 15, 16, 17, 18, 19]}, {"hl": [16], "out": 8}],
 ch="Train with validation", pre=IMP + DATA + LOADER + SCHED + NOISY + MODEL + LOSS + VAL + SAVE, maxh=6.3, y=-0.65)
worked(3, "read the validation curve", "Read the validation loss every 50\nepochs. Where does it improve most,\nand which checkpoint do we keep?", "keep the epoch with the lowest validation loss",
 ["Let's work through an example. What does the validation loss tell us?",
  "We'll read it every fifty epochs, and find the checkpoint to keep."])
add("table", ["Step by step.",
 "The big gains come early. From epoch fifty to one hundred, the loss drops by about zero point zero five.",
 "In the middle, the drops get smaller and smaller.",
 "Near the end, the cosine schedule lowers the learning rate, and the loss settles. The last hundred epochs improve it by less than zero point zero one.",
 "The lowest value is at epoch four hundred, so that's the checkpoint we keep. If the loss had started rising, we'd have kept an earlier one automatically."],
 ch="Step by step", head="Step by step: the validation loss", cols=["Epoch", "Validation loss", "Saved?"], widths=[3.0, 4.8, 3.4],
 rows=[["50", "0.311", "yes"], ["100", "0.2574", "yes"], ["200", "0.218", "yes"], ["300", "0.1989", "yes"], ["400", "0.1905", "yes, best"]])
tips(["Result: best checkpoint at epoch 400", "Tip: measure validation with fixed noise", "Tip: save often; keep the best file"],
 ["The result: the validation loss improved at every check, and the best checkpoint is the final one.",
  "A tip. For noisy losses like this one, always measure validation with fixed noise. Otherwise, the dice can make a worse model look better.",
  "And in long trainings, save often. A crash after ten hours shouldn't cost you ten hours."])
practice("Validation loss: 0.21, 0.20, 0.22,\n0.23 at four checks. Which checkpoint\ndo you keep, and what's happening?",
 "The second (0.20). After it the model\nstarts to overfit.",
 ["Your turn.", "The validation loss reads zero point two one, zero point two, zero point two two, and zero point two three, at four checks. Which checkpoint do you keep, and what's happening?", "Pause and think.",
  "Keep the second checkpoint, with zero point two.", "After it, the validation loss rises while training continues: the model has started to overfit."], a_at=3)

# ---------------- Lesson 4
section(4, "Test Against Baselines", "is the model actually better than something simple?",
 ["Lesson 4. Test against baselines.", "Now we open the test set, once, and ask the hardest question in any project: is our model better than something simple?"], "Lesson 4: Test against baselines")
add("bullets", ["A baseline is a simple method that needs no deep learning at all.",
 "Our first: the average. For each digit, average all its training images, and always return that. It always draws the right digit, but every seven is identical.",
 "Our second: the copy. Return a random training image of the digit you ask for. It looks perfect, because it's real handwriting. But it's not generating anything; it's stealing.",
 "And our third: noise. Random pixels. A floor that any model must beat. Each baseline will fail at least one of our three measures. The question is whether our model passes all three."],
 ch="Three baselines", head="Three simple baselines",
 items=["Average: one fixed image per digit", "Copy: a random training image", "Noise: random pixels", "Each fails at least one measure"])
code("The report", ["Here's our test report. The judge is the same digit classifier as always, and near finds the closest training image.",
 "Report takes a set of images and the labels we asked for. Ok is the share the judge reads correctly.",
 "Variety is how much the images of each digit differ from each other, averaged over the ten digits.",
 "And dist is the average distance to the nearest training image. Zero means a copy.",
 "Then it prints the name and the three numbers."],
 MEAS, [], [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [6, 7, 8]}, {"hl": [9, 10]}, {"hl": [11]}, {"hl": [12, 13, 14]}], ch="The report", pre=IMP + DATA, maxh=6.3, y=-0.65)
code("Model and baselines", ["Twenty of each digit, two hundred in all. First our model.",
 "Then the average baseline: the mean image of each digit.",
 "The copy baseline: a random training image of each digit asked for.",
 "Random noise.",
 "And, as a reference, real handwriting from the test set, which the model never saw.",
 "Our model: asked zero point nine six, variety zero point one seven three, and a distance of one point four nine. The baselines and real handwriting follow, and we'll compare them all in a moment."],
 LABS + BASES, ["model 0.96 0.173 1.49", "average 1.0 0.0 0.98", "copy 0.98 0.156 0.0", "noise 0.12 0.28 3.57", "real 0.96 0.152 1.07"], [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5]}, {"hl": [6, 7, 8, 9]}, {"hl": [10]}, {"hl": [11, 12, 13]}, {"hl": [2, 5, 9, 10, 13], "out": 5}],
 ch="Model and baselines", pre=BASE + MEAS, maxh=6.3, y=-0.65)
worked(4, "who passes all three?", "For each method, check our three\nmeasures: asked 0.9 or more, variety\nclose to real, and not copied.", "a pass must pass all three measures",
 ["Let's work through an example. Which method passes all three of the tests we wrote in Lesson 1?",
  "Remember: asked at least zero point nine, variety close to real handwriting, and a distance above zero."])
add("table", ["Step by step.",
 "The average: asked is perfect, but variety is zero. Every seven is the same image. It fails.",
 "The copy: asked and variety look just like real handwriting, but the distance is zero. Every image is a training image. It fails.",
 "Noise fails asked, badly.",
 "And our model: asked zero point nine six, the same as real handwriting. Variety zero point one seven three, close to real handwriting at zero point one five two. And a distance of one point four nine, so nothing is copied. It passes all three.",
 "So the simple average beats our model on asked, and copying looks better on almost everything. But only our model passes all three, and that last test, making something new, is the whole point of a generator."],
 ch="Step by step", head="Step by step: who passes?", cols=["Method", "Asked", "Variety", "Dist", "Passes?"], widths=[2.8, 2.0, 2.2, 2.0, 2.8],
 rows=[["Average", "1.0", "0.0", "0.98", "no: no variety"], ["Copy", "0.98", "0.156", "0.0", "no: copied"], ["Noise", "0.12", "0.28", "3.57", "no: not digits"], ["Our model", "0.96", "0.173", "1.49", "yes"], ["Real (ref)", "0.96", "0.152", "1.07", "reference"]])
add("pixels", ["Here's the difference, in pictures. On top, twenty twenty-six from the average baseline. Run it a thousand times, and you'll get exactly this, every time.",
 "Below, our model, with three different seeds. Each one is new, readable, and different from the others."],
 ch="Average vs model", head="The average baseline, then our model", images=[dict(px=_avg, label="average")] + [dict(px=p, label=f"model, seed {k + 1}") for k, p in enumerate(_strips)],
 vmax=1, groups=[[0], [1, 2, 3]], at=[0, 1], cell=0.15, gap=0.4, per_row=1, vgap=0.42)
tips(["Result: only our model passes all three", "Tip: baselines show what each number means", "Tip: open the test set once, at the end"],
 ["The result: only our model passes all three measures, though simple baselines beat it on single numbers.",
  "A tip. Without baselines, the numbers mean nothing. Is zero point nine six asked good? Only the baselines tell you that the average gets one point zero, and real handwriting gets zero point nine six too.",
  "And we opened the test set exactly once, here. Everything before was chosen with the validation set."])
practice("A generator scores asked 1.0 and a\ndistance of 0.0. What has it most\nlikely learned to do?",
 "Copy training images: perfect digits,\nbut nothing new.",
 ["Your turn.", "A generator scores asked one point zero, and a distance of zero. What has it most likely learned to do?", "Pause and think.",
  "It has memorised the training set, and returns copies.", "Perfect-looking digits, but nothing new, and possibly someone else's data reproduced exactly."], a_at=3)

# ---------------- Lesson 5
section(5, "Ship It", "a function, an image, and a model card",
 ["Lesson 5. Ship it.", "A model in a notebook helps nobody. Shipping means turning it into something other people can use, and understand."], "Lesson 5: Ship it")
code("The write function", ["First, the function people will call. Write takes a number, as text, and a seed.",
 "It turns each character into a digit label, so twenty twenty-six becomes two, zero, two, six.",
 "Generates one drawing per digit, and lays them side by side, into one strip eight pixels tall."],
 WRITE, [], [{"hl": [0]}, {"hl": [1]}, {"hl": [2, 3, 4]}], ch="The write function", pre=BASE)
code("Check it reads back", ["How do we check a whole number? Read cuts the strip back into eight by eight pieces,",
 "asks the judge for each digit, and joins the answers into text.",
 "Now, write twenty twenty-six with twenty different seeds, and count how often it reads back exactly.",
 "Seventeen out of twenty. Each digit is right about ninety-six times in a hundred, so all four right is about eighty-five percent of the time, and that's just what we see."],
 READ + ['ok = [read(write("2026", s)) == "2026"', "      for s in range(1, 21)]", 'print(sum(ok), "of 20")'],
 ["17 of 20"], [{"hl": [0, 1, 2, 3]}, {"hl": [4, 5]}, {"hl": [6, 7, 8]}, {"hl": [8], "out": 1}], ch="Check it reads back", pre=BASE + MEAS + WRITE)
code("Save an image", ["And a way to keep the result. Pillow, the standard image library, turns our strip into a picture.",
 "We scale the values to whole numbers from zero to two hundred and fifty-five, make an image, and enlarge it ten times, so the tiny digits are visible.",
 "Save it, and print the size of the strip.",
 "Eight pixels tall, thirty-two wide: four digits of eight. The saved picture is ten times bigger."],
 PNG + ['strip = write("2026")', 'save_png(strip, "2026.png")', "print(strip.shape)"],
 ["(8, 32)"], [{"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6, 7, 8]}, {"hl": [8], "out": 1}], ch="Save an image", pre=BASE + WRITE)
add("bullets", ["Finally, the model card: a short page that ships with every model, so anyone can see what it's for, and what it's not for.",
 "What it does: writes numbers, as eight by eight handwritten digits. Trained on about eleven hundred digit images from a public dataset.",
 "How well: the digit asked for is read correctly ninety-six times in a hundred, with variety close to real handwriting, and no copied images, all on a test set used once.",
 "And its limits: digits only, tiny and grey, in one style family, and it sometimes draws a digit the reader can't recognise. It is not for forging anyone's real handwriting, on cheques or documents."],
 ch="The model card", head="The model card",
 items=["What: numbers as 8 x 8 handwritten digits", "Data: ~1,100 public digit images", "How well: asked 0.96, varied, not copied", "Limits: digits only; never for forgery"])
add("bullets", ["Where could you take this project next?",
 "Make the digits bigger and sharper, with a larger dataset like the twenty-eight by twenty-eight digits used in many courses, and a convolutional denoiser from the deep learning course.",
 "Let people choose a style, by adding a second label for the writer, just like the digit label.",
 "Or put it behind a simple web page, so anyone can type a number and download the picture. Each of these is the same four steps again: plan, train, test and ship."],
 ch="Next steps", head="Where to take it next",
 items=["Bigger, sharper digits: 28 x 28 and convolutions", "A style label, like the digit label", "A web page anyone can use", "Each one: plan, train, test, ship"])
worked(5, "write the model card numbers", "Fill in the model card from the\nproject's own results: data sizes,\nthe three measures, and read-back.", "every number on the card comes from a test you ran",
 ["Let's work through an example. Every number on a model card should come from a test you actually ran.",
  "Let's collect them from this unit."])
add("table", ["Step by step.",
 "Data: one thousand and seventy-seven images to train, two hundred and seventy to validate, and four hundred and fifty to test.",
 "Asked, variety and distance, from our Lesson 4 test report.",
 "And the read-back: how often a full four-digit number comes back exactly, out of twenty tries.",
 "That's the card. Short, honest, and backed by real tests."],
 ch="Step by step", head="Step by step: the model card's numbers", cols=["Item", "Value", "From"], widths=[3.6, 4.4, 4.2],
 rows=[["Data", "1,077 / 270 / 450", "Lesson 1 split"], ["Asked", "0.96 (real: 0.96)", "Lesson 4 report"], ["Variety", "0.173 (real: 0.152)", "Lesson 4 report"], ["Not copied", "distance 1.49", "Lesson 4 report"], ["Read-back", "17 of 20 numbers", "Lesson 5 check"]])
mistakes(["Choosing settings by the test score", "No baselines, so numbers mean nothing", "Shipping without a model card"],
 ["Three common mistakes.",
  "Choosing settings, or checkpoints, by looking at the test score. Then the test isn't a test anymore.",
  "Reporting numbers with no baselines. Without them, nobody can tell whether zero point nine six is good.",
  "And shipping a model without a model card. People will use it in ways you never intended, unless you tell them its limits."])
practice("Users ask for letters too. What must\nchange: the data, the model, the\nmeasures, or the card?",
 "All four: letter data, 26 more labels,\na letter judge, and a new card.",
 ["Your turn.", "Users ask for letters too. What must change: the data, the model, the measures, or the card?", "Pause and think.",
  "All four. You need handwritten letter data, a label table with room for the letters, and a judge that can read letters.", "And a new model card, with new tests, because the old numbers no longer describe the new model."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 8, and the whole course, together.", "Here is the complete project as one program: data, loader, model, training with checkpoints, the test report, and the finished tool."],
 ch="Putting it all together: the complete program", tag="Putting it all together", color="#ffd166", title="A Handwriting Generator, Start to Finish", sub="plan, train, test, ship")
add("flow", ["The program has four parts.",
 "Part one, the data, the three splits, and the loader.",
 "Part two, the diffusion model and its training, with validation and checkpoints.",
 "Part three, generation and the test report.",
 "And part four, the finished tool: write, check, and save."],
 ch="The plan", head="The plan", steps=["1 Data and\nloader", "2 Model and\ntraining", "3 Test\nreport", "4 Ship"], note="One program, from raw data to a finished tool", at=[1, 2, 3, 4, 4])
code("Part 1: data and loader", ["Part one. Load the digits, scaled from minus one to one, and split them three ways.",
 "Then the dataset and the shuffled loader, in batches of a hundred and twenty-eight."],
 DATA + LOADER, [], [{"hl": list(range(8))}, {"hl": list(range(8, 15))}], ch="Part 1: data and loader", pre=IMP, maxh=6.3, y=-0.65)
code("Part 2: model and training", ["Part two. The guided denoiser from Unit 5, the batch loss, and the fixed validation loss,",
 "then four hundred epochs of mini-batch training, saving the best checkpoint."],
 MODEL + LOSS + VAL + SAVE + TRAIN[2:], [], [{"hl": list(range(31))}, {"hl": list(range(31, 51))}], ch="Part 2: model and training", run=False, maxh=6.3, y=-0.65)
code("Part 3: test report", ["Part three. Load the best checkpoint, and generate with guidance, in twenty steps.",
 "Then the test report, with our model and the three baselines, using the test set once."],
 LOADNET + GUESS + GEN + ["# report and baselines: as in Lesson 4"], [], [{"hl": list(range(25))}, {"hl": [25]}], ch="Part 3: test report", run=False, maxh=6.3, y=-0.65)
code("Part 4: ship", ["Part four. The finished tool: write a number, check that it reads back, and save it as an image.",
 "The judge reads one, seven, nine, four. The last seven came out so loose that it reads as a four. That is the kind of miss our read-back test predicted, about one number in seven, and it's exactly why the model card lists it as a limit. Run it with another seed, and you get a new try."],
 ['strip = write("1797")', "print(read(strip))", 'save_png(strip, "1797.png")'],
 ["1794"], [{"hl": [0, 1, 2]}, {"hl": [1], "out": 1}], ch="Part 4: ship", pre=BASE + MEAS + WRITE + READ + PNG)
add("table", ["Let's collect the whole unit in one table.",
 "Plan: one sentence of goal, three measures, and three data splits, all decided before training.",
 "Train: mini-batches from a data loader, with a fair validation loss and the best checkpoint kept.",
 "Test: once, on the test set, against simple baselines that each fail at least one measure.",
 "And ship: a function, a saved image, and a model card that says what it can't do."],
 ch="The unit in one table", head="The unit in one table", cols=["Step", "In one line"], widths=[3.0, 9.4],
 rows=[["Plan", "Goal, three measures, three splits"], ["Train", "Mini-batches, validation, best checkpoint"], ["Test", "Once, against simple baselines"], ["Ship", "A function, an image, a model card"]])
add("bullets", ["And that's the whole course.",
 "You started with what generative AI is, and built an autoencoder, a variational autoencoder, a diffusion model, and guidance, the core of modern image generators.",
 "You made sound and music from numbers, and video that stays consistent from frame to frame.",
 "And today you put it all together the way real projects are built. Next comes the course AI Projects for Beginners, where you'll use what you've learned to build useful things, step by step."],
 ch="The course in review", head="The course in review",
 items=["Autoencoders, VAEs, diffusion, guidance", "Sound and music from numbers", "Video that stays consistent", "Next: AI Projects for Beginners"])
add("outro", ["That's Unit 8, and the end of Generative AI: Images, Audio and Video. You've planned, trained, tested and shipped a complete generative AI project.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, a new course: AI Projects for Beginners."], next="Next course: AI Projects for Beginners")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
