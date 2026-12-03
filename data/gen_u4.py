from gen_common import COURSE, UNITS, helpers, verify, run, px
import torch as _t; _t.set_num_threads(1)
META = dict(
 slug="gen_u4", course=COURSE, unit_no=4, unit="Diffusion Models: From Noise to Images", units=UNITS,
 title="How AI Turns Noise into Images: Diffusion Models in PyTorch | Generative AI Unit 4",
 summary="Today's best image generators start from pure static and remove it, one small step at a time. In Unit 4 of the Generative AI course you build that kind of generator yourself: a diffusion model. You learn the forward process that slowly buries an image in noise, the one formula that jumps to any noise level, a denoiser network that learns to predict the noise, and the sampling loop that turns random static into brand-new handwritten digits. Then you measure the results against the autoencoders of Units 2 and 3, and find out how few steps you can get away with. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program. Every program shown has been run, and the output on screen is its real output.",
 prev="Generative AI, Unit 3: Variational Autoencoders: Sampling New Images", next="Generative AI, Unit 5: Guided Generation: Labels and Prompts",
 tags="diffusion model, diffusion models explained, how diffusion works, stable diffusion explained, DDPM, DDIM, denoising, noise schedule, image generation, generative AI, how AI makes images, PyTorch, Python, Sigma AI Academy",
 hashtags="#GenerativeAI #DiffusionModels #PyTorch",
 thumb=("GENERATIVE AI  ·  UNIT 4", "NOISE TO", "IMAGES", "diffusion models"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)

IMP = ["import numpy as np", "import torch", "import torch.nn as nn", "from sklearn.datasets import load_digits", "import sklearn.model_selection as ms"]
LOAD = ["d = load_digits()", "X, y = d.data / 8 - 1, d.target"]
SPLIT = ["Xtr, Xte, ytr, yte = ms.train_test_split(", "    X, y, test_size=0.25, random_state=0,", "    stratify=y)"]
TEN = ["Xtr = torch.tensor(Xtr, dtype=torch.float32)", "Xte = torch.tensor(Xte, dtype=torch.float32)"]
D0 = IMP + LOAD + SPLIT + TEN
SCHED = ["T = 100", "beta = torch.linspace(1e-4, 0.1, T)", "alpha = 1 - beta", "abar = torch.cumprod(alpha, 0)"]
NOISY = ["def noisy(x0, t, e):", "    ab = abar[t].reshape(-1, 1)", "    keep = ab.sqrt() * x0", "    return keep + (1 - ab).sqrt() * e"]
MODEL = ["class Denoiser(nn.Module):", "    def __init__(self, h=256):", "        super().__init__()", "        self.time = nn.Embedding(T, h)", "        self.inp = nn.Linear(64, h)", "        self.mid = nn.Sequential(",
         "            nn.SiLU(), nn.Linear(h, h),", "            nn.SiLU(), nn.Linear(h, h),", "            nn.SiLU(), nn.Linear(h, 64))", "    def forward(self, x, t):", "        h = self.inp(x) + self.time(t)", "        return self.mid(h)"]
TRAIN = ["import torch.optim.lr_scheduler as ls", "torch.manual_seed(0)", "net = Denoiser()", "opt = torch.optim.Adam(net.parameters(),", "                       lr=0.002)", "sched = ls.CosineAnnealingLR(opt, 8000)",
         "for step in range(8000):", "    t = torch.randint(0, T, (len(Xtr),))", "    e = torch.randn_like(Xtr)", "    pred = net(noisy(Xtr, t, e), t)", "    loss = ((pred - e) ** 2).mean()", "    opt.zero_grad()", "    loss.backward()", "    opt.step()", "    sched.step()",
         "    if step % 2000 == 0:", "        print(step, round(loss.item(), 3))", 'torch.save(net.state_dict(), "denoiser.pt")']
LOADNET = ["net = Denoiser()", 'net.load_state_dict(torch.load("denoiser.pt"))']
GUESS = ["def clean_guess(x, e, t):", "    ab = abar[t]", "    x0 = (x - (1 - ab).sqrt() * e) / ab.sqrt()", "    x0 = x0.clamp(-1, 1)", "    e = (x - ab.sqrt() * x0) / (1 - ab).sqrt()", "    return x0, e"]
GEN = ["def generate(n, steps=100, seed=1):", "    torch.manual_seed(seed)", "    x = torch.randn(n, 64)", "    ts = list(range(T - 1, -1, -(T // steps)))", "    with torch.no_grad():", "        for i, t in enumerate(ts):",
       "            e = net(x, torch.full((n,), t))", "            x0, e = clean_guess(x, e, t)", "            if i + 1 == len(ts):", "                return ((x0 + 1) / 2).numpy()", "            x = noisy(x0, ts[i + 1], e)"]
MEAS = ["import sklearn.linear_model as lm", "import sklearn.neighbors as nb", "Xn = (Xtr.numpy() + 1) / 2", "judge = lm.LogisticRegression(max_iter=2000)", "judge.fit(Xn, ytr)", "near = nb.NearestNeighbors(n_neighbors=1)", "near.fit(Xn)",
        "def conf(imgs):", "    p = judge.predict_proba(imgs)", "    return round(p.max(axis=1).mean(), 2)", "def distance(imgs):", "    dist, _ = near.kneighbors(imgs)", "    return round(dist.mean(), 2)",
        "def sharp(imgs):", "    m = np.abs(2 * imgs - 1).mean()", "    return round(m, 2)"]
BASE = D0 + SCHED + NOISY + MODEL + LOADNET + GUESS + GEN

# pictures, made by the same code
_g = run(BASE + ["frames = []", "torch.manual_seed(1)", "x = torch.randn(2, 64)", "ts = list(range(T - 1, -1, -1))", "with torch.no_grad():", "    for i, t in enumerate(ts):",
     "        if t in (99, 79, 59, 39, 19): frames.append(((x.clamp(-1, 1) + 1) / 2).numpy())", "        e = net(x, torch.full((2,), t))", "        x0, e = clean_guess(x, e, t)",
     "        if i + 1 == len(ts): frames.append(((x0 + 1) / 2).numpy()); break", "        x = noisy(x0, ts[i + 1], e)",
     "torch.manual_seed(2)", "e1 = torch.randn(1, 64)", "fw = [((noisy(Xte[:1], t, e1).clamp(-1, 1) + 1) / 2)[0].numpy() for t in (0, 24, 49, 74, 99)]",
     "xt = noisy(Xte[:1], 49, e1)", "with torch.no_grad(): g49, _ = clean_guess(xt, net(xt, torch.tensor([49])), 49)",
     "trio = [((v[0].clamp(-1, 1) + 1) / 2).numpy() for v in (Xte[:1], xt, g49)]", "samp = generate(10)"])
_hook = [px(f[k]) for k in range(2) for f in _g["frames"]]
_fw = [px(v) for v in _g["fw"]]; _trio = [px(v) for v in _g["trio"]]; _samp = [px(v) for v in _g["samp"]]
_g2 = run(BASE + ["few = [generate(5, s) for s in (100, 20, 5, 1)]"])
_few = [px(f[k]) for f in _g2["few"] for k in range(5)]

# ---------------- Hook
add("pixels", ["Watch the left end of each row. Pure random static. No digit hidden in it, just random numbers.",
 "Now follow each row to the right. A network removes a little of the noise at every step, and a handwritten digit appears, one that was never in any dataset.",
 "This is how today's best image generators work, the ones that make pictures from a sentence. They're called diffusion models. In this video you'll build one in PyTorch, from the noise schedule to the sampling loop, and train it on your own laptop.",
 "And at the end, you'll find out how to make it twenty times faster."],
 ch="What you'll build", head="From pure noise to a digit", images=[dict(px=p) for p in _hook],
 vmax=1, groups=[[0, 6], [1, 2, 3, 4, 5, 7, 8, 9, 10, 11]], at=[0, 1], cell=0.24, gap=0.4, per_row=6, vgap=0.5)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Generative AI, Unit 4: diffusion models, from noise to images.",
 "First, the idea: destroy an image with noise, then learn to reverse it.",
 "Then the jump formula, which reaches any noise level in one step.",
 "Next, you'll train the network that removes the noise.",
 "Then you'll turn pure static into a brand-new digit.",
 "And finally, you'll use fewer steps, for faster generation.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 4: Diffusion Models",
 topics=["1  Destroy, then reverse", "2  The jump formula", "3  Train the denoiser", "4  From static to digits", "5  Fewer steps"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "Destroy, Then Reverse", "add noise slowly, then learn to undo it",
 ["Lesson 1. Destroy, then reverse.", "A diffusion model learns to make images by learning to undo a very simple kind of damage: noise."], "Lesson 1: Destroy, then reverse")
add("bullets", ["Picture a drop of ink in a glass of water.",
 "Over time it spreads out, a little at each moment, until the water is evenly grey. That spreading is called diffusion, and it gives these models their name.",
 "Spreading out is easy, and needs no knowledge at all. Running it backwards, gathering the grey back into a sharp drop, seems impossible.",
 "But if you watched millions of drops spread, step by step, you could learn what each step looks like in reverse. That's exactly what a diffusion model does, with images and noise."],
 ch="Ink in water", head="Ink in water",
 items=["Ink spreads a little at each moment", "Forward: easy, needs no knowledge", "Backward: seems impossible", "Learn the reverse of each small step"])
add("flow", ["The plan has two halves.",
 "The forward process takes a real image,",
 "and adds a little random noise at each of a hundred steps,",
 "until nothing is left but pure static.",
 "The reverse process is what we train: a network that takes a noisy image, and removes a little noise. Start it on pure static, run it a hundred times, and a new image appears."],
 ch="Two processes", head="Forward and reverse", steps=["Real\nimage", "Add a little\nnoise x 100", "Pure\nstatic"], note="Train a network to undo one small step at a time", at=[1, 1, 2, 3])
add("compare", ["How is this different from the autoencoders of the last two units?",
 "A VAE makes an image in one shot. The decoder gets a code, and must produce every pixel at once. That's a lot to ask, so it plays safe, and the result is a little soft.",
 "A diffusion model takes a hundred small steps. Each step only has to fix a little noise, which is a much easier job. And it can correct its own mistakes along the way.",
 "The price is time. A hundred network calls instead of one. We'll deal with that in Lesson 5."],
 ch="One shot or many steps", head="One shot, or many small steps",
 left=dict(title="VAE", items=["One decoder call", "Must get everything at once", "Often a little soft"], color="#4cc9f0"),
 right=dict(title="Diffusion", items=["Many small steps", "Each step: remove a little noise", "Slower, but sharper"], color="#ffd166"))
add("bullets", ["Why noise, and not some other kind of damage, like blur?",
 "Because random noise from a bell curve is the simplest thing there is to sample. Every pixel independent, centred at zero, with a spread of one. You never need any data to make it.",
 "So if the forward process ends in pure noise, the reverse process can start from something we can always produce: plain random numbers.",
 "And noise has one more gift. Mixing an image with noise follows a simple formula, which we'll use in Lesson 2 to jump to any step at once. Researchers have tried blur and other damage too, but noise remains the standard."],
 ch="Why noise?", head="Why noise?",
 items=["Bell-curve noise is trivial to sample", "The reverse starts from plain random numbers", "Mixing with noise has a simple formula", "Other damage tried; noise is the standard"])
code("The noise schedule", ["Here's the forward process in code. Our data now runs from minus one to one, so that it matches the noise, which is centred at zero.",
 "T is the number of steps: one hundred.",
 "Beta is the noise schedule: how much noise each step adds. It grows from tiny, zero point zero zero zero one, to zero point one.",
 "Alpha is one minus beta, the share kept at each step,",
 "and alpha bar is the running product of all the alphas: how much of the original image is left after t steps.",
 "Let's print alpha bar at a few steps."],
 IMP[:2] + SCHED + ["for t in (0, 24, 49, 74, 99):", "    print(t, round(abar[t].item(), 3))"],
 ["0 1.0", "24 0.735", "49 0.283", "74 0.056", "99 0.006"],
 [{"hl": []}, {"hl": [2]}, {"hl": [3]}, {"hl": [4]}, {"hl": [5]}, {"hl": [6, 7], "out": 5}], ch="The noise schedule")
worked(1, "how much image is left?", "Use alpha bar to find the share of the\noriginal image at steps 0, 24, 49, 74\nand 99. Then look at the noisy digits.", "signal share = square root of alpha bar",
 ["Let's work through an example. How much of the image survives at each step?",
  "The share of the original pixels is the square root of alpha bar. The rest is noise."])
add("table", ["Step by step.",
 "At step zero, alpha bar is one. The square root is one: the image is untouched.",
 "At step twenty-four, alpha bar is zero point seven three five, and its square root about zero point eight six. Mostly image.",
 "At step forty-nine, zero point two eight three, a square root of about zero point five three. Half image, half noise.",
 "At step seventy-four, the square root is about zero point two four. Mostly noise.",
 "And at step ninety-nine, about zero point zero eight. Almost pure static."],
 ch="Step by step", head="Step by step: how much image is left", cols=["Step t", "alpha bar", "Image share"], widths=[3.2, 4.4, 4.6],
 rows=[["0", "1.0", "1.0"], ["24", "0.735", "0.86"], ["49", "0.283", "0.53"], ["74", "0.056", "0.24"], ["99", "0.006", "0.08"]])
add("pixels", ["Here's what that looks like on one test digit. Step zero, the clean image.",
 "Then steps twenty-four, forty-nine, seventy-four, and ninety-nine. By the last one, you can't see the digit at all. That last image is the kind of thing our generator will start from."],
 ch="One digit, buried", head="One digit, buried in noise", images=[dict(px=p, label=f"t = {t}") for p, t in zip(_fw, (0, 24, 49, 74, 99))],
 vmax=1, groups=[[0], [1, 2, 3, 4]], at=[0, 1], cell=0.34, gap=0.55)
tips(["Result: half image, half noise near step 49", "Tip: the schedule starts gentle and speeds up", "Tip: the last step must be almost pure noise"],
 ["The result: the image fades steadily, and around step forty-nine it's half image, half noise.",
  "A tip. Good schedules start gently and add more noise later. Small early steps keep the fine details learnable.",
  "And the last step must be almost pure static. That's what makes it possible to start the generator from plain random numbers."])
practice("Alpha bar at some step is 0.25. What\nshare of the original image is left?",
 "The square root: 0.5. Half image,\nhalf noise.",
 ["Your turn.", "Alpha bar at some step is zero point two five. What share of the original image is left?", "Pause and think.",
  "The square root of zero point two five: zero point five.", "Half image, half noise."], a_at=3)

# ---------------- Lesson 2
section(2, "The Jump Formula", "any noise level, in one step",
 ["Lesson 2. The jump formula.", "We never have to add noise a hundred times. One formula jumps straight to any step."], "Lesson 2: The jump formula")
add("bullets", ["Here's the formula. The noisy image at step t equals",
 "the square root of alpha bar, times the clean image,",
 "plus the square root of one minus alpha bar, times a fresh noise image, epsilon, drawn from the standard bell curve.",
 "Two ingredients, mixed in the right proportions. This is what makes training fast: for any image, pick any step at random, and make its noisy version instantly."],
 ch="One formula", head="One formula for any step",
 items=["noisy = sqrt(abar) x clean", "      + sqrt(1 - abar) x noise", "Any step t, instantly", "Makes training fast"])
code("The noisy function", ["The code. Look up alpha bar for step t, and reshape it into a column, so it works for one image or a whole batch at once.",
 "Keep the square root of alpha bar of the clean image,",
 "and add the square root of one minus alpha bar of the noise.",
 "We'll use this one small function both for training and, later, for generating."],
 NOISY, [], [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [0]}], ch="The noisy function")
add("bullets", ["Now the clever part. What should the network learn?",
 "You might think: predict the clean image. That works, but there's a better target.",
 "Predict the noise. Give the network the noisy image and the step number, and ask it which epsilon was mixed in.",
 "If it knows the noise, the formula can be turned around to find the clean image. And predicting noise turns out to be an easier, steadier job for the network, at every noise level."],
 ch="Predict the noise", head="What the network learns: the noise",
 items=["Input: the noisy image and the step t", "Output: the noise that was mixed in", "Know the noise, find the clean image", "Easier and steadier to learn"])
worked(2, "one pixel by hand", "A pixel is full ink, 1.0. At step 49,\nthe noise for it is 0.5. What is its\nnoisy value?", "sqrt(abar) x 1.0 + sqrt(1 - abar) x 0.5",
 ["Worked example. Let's follow one pixel through the formula, at step forty-nine.",
  "The pixel is full ink, one point zero, and its noise happens to be zero point five."])
add("table", ["Step by step.",
 "Alpha bar at step forty-nine is zero point two eight three. Its square root is zero point five three two.",
 "One minus alpha bar is zero point seven one seven. Its square root is zero point eight four seven.",
 "The image part: zero point five three two times one, is zero point five three two.",
 "The noise part: zero point eight four seven times zero point five, about zero point four two three.",
 "Add them: about zero point nine five five."],
 ch="Step by step", head="Step by step: one pixel at step 49", cols=["Part", "Value"], widths=[6.8, 5.4],
 rows=[["sqrt(abar), abar = 0.283", "0.532"], ["sqrt(1 - abar)", "0.847"], ["Image part: 0.532 x 1.0", "0.532"], ["Noise part: 0.847 x 0.5", "0.423"], ["Noisy pixel", "0.955"]])
code("Check in code", ["Check it with our function. One pixel, full ink, at step forty-nine, with noise zero point five.",
 "Print the result, rounded.",
 "Zero point nine five five. The same as by hand."],
 ["x = noisy(torch.tensor([[1.0]]), 49,", "          torch.tensor([[0.5]]))", "print(round(x.item(), 3))"], ["0.955"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [2], "out": 1}], ch="Check in code", pre=IMP[:2] + SCHED + NOISY)
tips(["Result: the noisy pixel is 0.955", "Tip: the two weights' squares add to 1", "Tip: the network sees only the noisy value"],
 ["The result: the noisy pixel is zero point nine five five.",
  "A tip. The squares of the two weights always add up to one: alpha bar plus one minus alpha bar. That keeps the noisy images at the same overall scale at every step.",
  "And notice the network's problem. It only sees zero point nine five five. It must work out, from all the pixels around it, how much of that was ink, and how much was noise."])
practice("At step 0, alpha bar is 1. What does\nthe formula give for the noisy image?",
 "Exactly the clean image: the noise\npart is multiplied by 0.",
 ["Your turn.", "At step zero, alpha bar is one. What does the formula give?", "Pause and think.",
  "Exactly the clean image.", "The square root of one minus one is zero, so the noise part vanishes."], a_at=3)

# ---------------- Lesson 3
section(3, "Train the Denoiser", "a network that predicts the noise",
 ["Lesson 3. Train the denoiser.", "Now the network. It takes a noisy image and a step number, and predicts the noise."], "Lesson 3: Train the denoiser")
code("The denoiser", ["The class. A time embedding: a table that turns each step number, from zero to ninety-nine, into a vector of two hundred and fifty-six numbers. The network needs to know how noisy its input is.",
 "An input layer that turns the sixty-four pixels into two hundred and fifty-six numbers.",
 "Then a few layers with SiLU, a smooth cousin of ReLU, and a last layer back to sixty-four: one noise value per pixel.",
 "In the forward pass, add the step's vector to the image's, and run the layers. That's all."],
 MODEL, [], [{"hl": [0, 1, 2, 3]}, {"hl": [4]}, {"hl": [5, 6, 7, 8]}, {"hl": [9, 10, 11]}], ch="The denoiser", pre=IMP[:3] + ["T = 100"], maxh=6.3, y=-0.65)
add("bullets", ["Why does the network need the step number?",
 "Because the same noisy picture means different things at different steps. At step five, almost everything you see is real image. At step ninety, almost everything is noise.",
 "Without the step, the network would have to guess how much to remove. With it, it knows.",
 "Large image generators use the same trick, with a bigger network, usually a U-Net or a transformer, instead of our three layers."],
 ch="Why the step number?", head="Why the network needs the step number",
 items=["Same picture, different meaning per step", "Step 5: mostly image", "Step 90: mostly noise", "Big models: U-Nets or transformers"])
code("Training", ["Training. Fix the seed, make the network, and an Adam optimizer. The learning rate starts at zero point zero zero two, and a cosine schedule lowers it smoothly to zero over eight thousand steps.",
 "Each step: for every training image, pick a random step t, and a random noise image.",
 "Make the noisy images with our formula, and ask the network to predict the noise.",
 "The loss: mean squared error between the predicted and the true noise. Then the usual update.",
 "At the end, save the trained weights to a file, so we never have to train again.",
 "Run it. It takes about two minutes on an ordinary laptop.",
 "The loss starts at one: pure guessing, since the noise has a spread of one. It falls to about zero point one six. The network can't predict noise perfectly, especially at the noisiest steps, where any digit could be hiding."],
 TRAIN, ["0 1.0", "2000 0.177", "4000 0.162", "6000 0.167"],
 [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [6, 7, 8]}, {"hl": [9]}, {"hl": [10, 11, 12, 13, 14]}, {"hl": [17]}, {"hl": [15, 16]}, {"hl": [15, 16], "out": 4}], ch="Training", pre=D0 + SCHED + NOISY + MODEL, maxh=6.3, y=-0.65)
add("bullets", ["Notice how training picks the step: at random, for every image, every time.",
 "That's important. Over eight thousand steps, the network sees every digit at every noise level, many times over. It becomes one network that can denoise at all one hundred steps.",
 "And training never runs the slow, step-by-step chain. Thanks to the jump formula, each training example costs a single network call.",
 "That's why diffusion models are easy to train, even though generating with them takes many steps."],
 ch="Random steps in training", head="Why a random step for every image?",
 items=["Every digit, at every noise level", "One network for all 100 steps", "Training never runs the slow chain", "Easy to train, slower to sample"])
worked(3, "denoise in one go", "Bury a test digit at steps 24, 49 and 74.\nAsk the trained network for the clean\nimage. How much closer does it get?", "noisy, net, clean_guess",
 ["Worked example. Before we generate anything, let's see what the trained denoiser can do in a single step.",
  "We'll bury a real test digit in noise, and ask for the clean image straight away."])
code("The clean guess", ["First, the helper that turns predicted noise into a clean image. It's the jump formula, solved for the clean image.",
 "Clamp it to the range from minus one to one, since real pixels can't go beyond that.",
 "And then recompute the noise to match the clamped image. We'll need that when we generate."],
 GUESS, [], [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4, 5]}], ch="The clean guess", pre=IMP[:2] + SCHED)
code("Bury and recover", ["Take the first test digit. It's a two. Draw one noise image.",
 "For three steps, make the noisy version, and ask the network for the clean guess.",
 "Measure the mean squared error of the noisy image, and of the guess, against the real digit.",
 "Run it.",
 "At step twenty-four, the error falls from zero point two seven to zero point zero nine.",
 "At step forty-nine, from zero point eight six to zero point three. And even at step seventy-four, from one point three seven to zero point three eight."],
 ["x0 = Xte[:1]", "torch.manual_seed(2)", "e = torch.randn_like(x0)", "for t in (24, 49, 74):", "    xt = noisy(x0, t, e)", "    with torch.no_grad():", "        p = net(xt, torch.tensor([t]))", "    g, _ = clean_guess(xt, p, t)",
  "    before = ((xt - x0) ** 2).mean().item()", "    after = ((g - x0) ** 2).mean().item()", "    print(t, round(before, 2),", "          round(after, 2))"],
 ["24 0.27 0.09", "49 0.86 0.3", "74 1.37 0.38"],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5, 6, 7]}, {"hl": [8, 9, 10, 11]}, {"hl": [3, 10, 11]}, {"hl": [10, 11], "out": 1}, {"hl": [10, 11], "out": 3}], ch="Bury and recover", pre=D0 + SCHED + NOISY + MODEL + LOADNET + GUESS)
add("pixels", ["Here's step forty-nine as pictures. On the left, the real two. In the middle, the noisy version the network was given.",
 "And on the right, its clean guess, in one single step. The shape is there, but blurred. That's why we don't stop at one step: we take many small ones, and let each improve on the last."],
 ch="The guess at step 49", head="Real, noisy (t = 49), and the one-step guess", images=[dict(px=p, label=l) for p, l in zip(_trio, ("real", "noisy", "guess"))],
 vmax=1, groups=[[0, 1], [2]], at=[0, 1], cell=0.42, gap=0.8)
tips(["Result: errors cut by two thirds or more", "Tip: save trained weights with torch.save", "Tip: one step gives a blurry average"],
 ["The result: in one step, the denoiser cuts the error by two thirds or more, at every noise level.",
  "A tip. Save trained weights with torch dot save, and load them with load state dict. Train once, use many times.",
  "And notice the blur. From heavy noise, a single guess is an average of all the digits that could be hiding there. Many small steps let the image commit to one."])
practice("Why does the one-step guess get more\nblurred as the step number rises?",
 "More noise means more possible digits\nunderneath; the guess averages them.",
 ["Your turn.", "Why does the one-step guess get more blurred as the step number rises?", "Pause and think.",
  "With more noise, more different digits could be underneath.", "The best single guess is an average of all of them, and averages are blurry."], a_at=3)

# ---------------- Lesson 4
section(4, "From Static to Digits", "the sampling loop",
 ["Lesson 4. From static to digits.", "Now we generate. Start from pure static, and walk back down the steps."], "Lesson 4: From static to digits")
add("flow", ["Each step of the sampling loop does three things.",
 "Ask the network for the noise in the current image.",
 "Use it to make a clean guess.",
 "Then add back a little less noise than before, using the same jump formula, to land on the next, quieter step.",
 "Repeat down to step zero, where the clean guess is the final image."],
 ch="One step of sampling", head="One step of the sampling loop", steps=["Predict\nthe noise", "Clean\nguess", "Re-noise to\nthe next step"], note="Repeat from step 99 down to 0", at=[1, 2, 3, 4])
code("The generate function", ["The code. Fix the seed, and start from pure static: random numbers for every pixel.",
 "The list of steps to visit: ninety-nine, ninety-eight, all the way down to zero. Ignore the steps argument for now.",
 "At each step, predict the noise, and make the clean guess.",
 "At the last step, return the clean guess, scaled back to the range from zero to one.",
 "Otherwise, re-noise the guess to the next step, with the noisy function from training. This way of sampling is called DDIM."],
 GEN, [], [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4, 5, 6, 7]}, {"hl": [8, 9]}, {"hl": [10]}], ch="The generate function", pre=D0 + SCHED + NOISY + MODEL + LOADNET + GUESS)
add("pixels", ["Here are ten digits from generate, each from its own random static.",
 "Different digits, different styles, and none of them copied from the training set. Each one emerged, step by step, from noise."],
 ch="Ten new digits", head="Ten digits from pure static", images=[dict(px=p) for p in _samp],
 vmax=1, groups=[list(range(10))], at=[0], cell=0.3, gap=0.45, per_row=5, vgap=0.35)
add("pixels", ["Let's watch two of those digits being born, using the frames from the very start of this video. On the left, the static at step ninety-nine.",
 "Then steps seventy-nine, fifty-nine, thirty-nine, nineteen, and the final image. The rough shape appears early, around step sixty. The later steps mostly sharpen the edges. That's typical: diffusion decides the big picture first, and the details last."],
 ch="Watching a digit appear", head="Steps 99, 79, 59, 39, 19, and the final digit", images=[dict(px=p) for p in _hook],
 vmax=1, groups=[[0, 6], [1, 2, 3, 4, 5, 7, 8, 9, 10, 11]], at=[0, 1], cell=0.24, gap=0.4, per_row=6, vgap=0.5)
worked(4, "diffusion against the VAE", "Generate 100 digits. Measure confidence,\ndistance, and sharpness, and compare\nwith real digits and Unit 3's VAE.", "generate, conf, distance, sharp",
 ["Worked example. How does our diffusion model compare with the VAE of Unit 3?",
  "Same measures, plus a new one: sharpness."])
code("A sharpness measure", ["The same judge and distance measures as in Unit 3,",
 "and one more: sharpness. Real pixels are mostly either empty or full ink. So take each pixel's distance from the middle grey, and average it. Zero is all grey mush. One is perfectly crisp."],
 MEAS, [], [{"hl": list(range(13))}, {"hl": [13, 14, 15]}], ch="A sharpness measure", pre=D0, maxh=6.3, y=-0.65)
code("Measure", ["Generate one hundred digits.",
 "Measure the real test digits, scaled to zero to one.",
 "Real: confidence zero point nine, distance one point zero eight, sharpness zero point seven nine.",
 "And our diffusion model.",
 "Confidence zero point seven one, distance one point four one, sharpness zero point seven."],
 ["f = generate(100)", "R = ((Xte + 1) / 2).numpy()", 'print("real", conf(R), distance(R), sharp(R))', 'print("diff", conf(f), distance(f), sharp(f))'],
 ["real 0.9 1.08 0.79", "diff 0.71 1.41 0.7"],
 [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [2], "out": 1}, {"hl": [3]}, {"hl": [3], "out": 2}], ch="Measure", pre=BASE + MEAS)
add("table", ["Step by step, with the VAE's numbers from Unit 3, measured in the same way.",
 "Confidence: the diffusion model's digits are the most recognisable of all our generators so far, zero point seven one, against the VAE's zero point six eight.",
 "Sharpness: zero point seven against zero point six seven. Crisper strokes, closer to real handwriting's zero point seven nine.",
 "Distance: the VAE wins here, one point one seven against one point four one. Why? Blurry images sit close to the average of many real digits, so they are never far from any of them. Sharp strokes in slightly new places cost more distance.",
 "So no single number tells the whole story. At our tiny scale, the gap between the two is modest. With large, detailed images, the gap becomes enormous, and that's why diffusion took over."],
 ch="Step by step", head="Step by step: diffusion and the VAE", cols=["Measure", "Real", "VAE", "Diffusion"], widths=[3.6, 2.6, 2.6, 3.0],
 rows=[["Confidence", "0.9", "0.68", "0.71"], ["Sharpness", "0.79", "0.67", "0.7"], ["Distance", "1.08", "1.17", "1.41"]])
tips(["Result: most recognisable and sharpest so far", "Tip: use several measures, never one", "Tip: blur can look good on some measures"],
 ["The result: our diffusion model gives the most recognisable and sharpest digits so far.",
  "A tip. Judge generators with several measures, never just one. Each one can be fooled in its own way.",
  "And watch out for blur. It can score well on distance measures while looking worse to a person. That's one reason why researchers also ask people to rate the images."])
practice("A generator outputs the same blurry\naverage digit every time. Which of our\nmeasures would catch it?",
 "Sharpness (low), and confidence\n(the judge is unsure). Not distance.",
 ["Your turn.", "A generator outputs the same blurry average digit every time. Which of our measures would catch it?", "Pause and think.",
  "Sharpness would be low, and the judge would be unsure.", "But distance might look fine, because an average is close to many real digits."], a_at=3)

# ---------------- Lesson 5
section(5, "Fewer Steps", "skip steps, generate faster",
 ["Lesson 5. Fewer steps.", "A hundred network calls per image is slow. Can we skip steps?"], "Lesson 5: Fewer steps")
add("bullets", ["Look again at the generate function. Each step makes a clean guess, and then re-noises it to the next step.",
 "Nothing says the next step has to be one lower. We could jump from ninety-nine to ninety-four, to eighty-nine, and so on, visiting only every fifth step.",
 "That's what the steps argument does: it sets how many steps we visit, evenly spread from ninety-nine down to zero.",
 "Fewer steps means fewer network calls, so faster generation. The question is how much quality we lose."],
 ch="Skipping steps", head="Skipping steps",
 items=["Each step: clean guess, then re-noise", "The next step needn't be one lower", "steps = how many steps we visit", "Fewer calls, faster; but quality?"])
code("Which steps?", ["Let's see which steps are visited. For one hundred, twenty and five steps,",
 "print how many steps are in the list, and the first few.",
 "One hundred steps: every step.",
 "Twenty: every fifth step, ninety-nine, ninety-four, eighty-nine, and so on.",
 "Five: every twentieth, ninety-nine, seventy-nine, fifty-nine, thirty-nine and nineteen."],
 ["for steps in (100, 20, 5):", "    ts = list(range(T - 1, -1, -(T // steps)))", "    print(steps, len(ts), ts[:5])"],
 ["100 100 [99, 98, 97, 96, 95]", "20 20 [99, 94, 89, 84, 79]", "5 5 [99, 79, 59, 39, 19]"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [2], "out": 1}, {"hl": [2], "out": 2}, {"hl": [2], "out": 3}], ch="Which steps?", pre=["T = 100"])
worked(5, "how few steps can we use?", "Generate 100 digits with 100, 20, 5 and\n1 steps. What is the fewest steps that\nkeeps confidence at 0.7 or more?", "generate(100, steps)",
 ["Worked example. Let's find the fewest steps we can get away with, using a rule.",
  "The rule: the judge's confidence must stay at zero point seven or more."])
code("Fewer and fewer steps", ["For one hundred, twenty, five, and a single step,",
 "generate one hundred digits, and print the confidence, distance and sharpness.",
 "Run it.",
 "One hundred steps: zero point seven one, as before.",
 "Twenty steps: the same confidence and sharpness, and even a little closer to real digits. Five times faster, and nothing lost.",
 "Five steps: confidence drops below our line, to zero point six seven.",
 "And one step: confidence zero point six, and a distance of three. The pixels are pushed hard to black or white, which is why sharpness looks high, but the shapes are smeared, and far from any real digit."],
 ["for steps in (100, 20, 5, 1):", "    f = generate(100, steps)", "    print(steps, conf(f), distance(f),", "          sharp(f))"],
 ["100 0.71 1.41 0.7", "20 0.71 1.38 0.7", "5 0.67 1.35 0.68", "1 0.6 3.04 0.74"], [{"hl": [0]}, {"hl": [1, 2, 3]}, {"hl": [0, 1, 2, 3]}, {"hl": [2, 3], "out": 1}, {"hl": [2, 3], "out": 2}, {"hl": [2, 3], "out": 3}, {"hl": [2, 3], "out": 4}], ch="Fewer and fewer steps", pre=BASE + MEAS)
add("pixels", ["Here are five digits for each setting, from the same random static. The top row used one hundred steps, then twenty, then five, and the bottom row a single step.",
 "Twenty steps look just like a hundred. Five start to lose detail. And one step gives smeared shapes."],
 ch="Seeing the steps", head="100, 20, 5 and 1 steps, from the same static", images=[dict(px=p, label=(f"{s} steps" if k == 0 else "")) for s, row in zip((100, 20, 5, 1), [_few[i:i + 5] for i in (0, 5, 10, 15)]) for k, p in enumerate(row)],
 vmax=1, groups=[list(range(20))], at=[0], cell=0.17, gap=0.3, per_row=5, vgap=0.3, maxh=5.6)
add("table", ["Step by step, with our rule: confidence of at least zero point seven.",
 "One hundred steps: zero point seven one. Passes.",
 "Twenty steps: zero point seven one. Passes, with a fifth of the work.",
 "Five steps: zero point six seven. Fails, though not by much.",
 "One step: zero point six. Fails clearly.",
 "So our rule chooses twenty steps: five times faster than a hundred, with the same quality."],
 ch="Step by step", head="Step by step: the fewest good steps", cols=["Steps", "Confidence", "Passes?"], widths=[3.4, 4.4, 4.4],
 rows=[["100", "0.71", "passes"], ["20", "0.71", "passes"], ["5", "0.67", "fails"], ["1", "0.6", "fails"]])
add("bullets", ["This is exactly the path that real image generators took.",
 "The first diffusion models needed a thousand steps per image, and took minutes. Better samplers, like DDIM, which we just used, cut that to twenty or fifty.",
 "The biggest speed-up came from the idea in Unit 3. Squeeze each picture with an autoencoder first, run the diffusion on the small codes, and decode at the end. That's called latent diffusion, and it's the design behind many famous image generators.",
 "Newer methods go further, down to just a handful of steps, or even one, by training a second network to copy the many-step result."],
 ch="Diffusion in the real world", head="Diffusion in the real world",
 items=["Early models: 1000 steps", "Better samplers: 20 to 50 steps", "Latent diffusion: work on small codes", "Newest: a few steps, or one"])
add("bullets", ["The same loop now generates much more than images.",
 "Audio: a sound is just a long list of numbers, and diffusion models can denoise it into speech or music. You'll see how sound becomes numbers in Unit 6.",
 "Video: a clip is a stack of images, and the denoiser learns to clean all the frames together, so they stay consistent. That's Unit 7.",
 "Even molecules, weather maps and robot movements. Whatever can be written as numbers can be buried in noise, and recovered."],
 ch="Beyond images", head="The same loop, beyond images",
 items=["Audio: denoise a list of sound samples", "Video: denoise a stack of frames together", "Molecules, weather, robot motion", "Anything written as numbers"])
mistakes(["Data in 0 to 1 while noise is centred at 0", "Forgetting to give the network the step", "Last step not close to pure noise"],
 ["Three common mistakes.",
  "Leaving the data between zero and one, while the noise is centred at zero. Scale the data to minus one to one.",
  "Forgetting to tell the network which step it's on. It then has to guess how noisy its input is.",
  "And a schedule whose last step still shows the image. Then starting from pure static doesn't match what the network was trained on."])
practice("Generating with 20 steps instead of 100:\nhow many times faster, and why?",
 "About 5 times: 20 network calls\ninstead of 100.",
 ["Your turn.", "Generating with twenty steps instead of a hundred: how many times faster, and why?", "Pause and think.",
  "About five times faster.", "Almost all the time is spent in network calls, and there are twenty instead of a hundred."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 4 together.", "Here is the whole unit as one program: data, schedule, denoiser, training, generating and measuring."],
 ch="Putting it all together: the complete program", tag="Putting it all together", color="#ffd166", title="A Diffusion Model, Start to Finish", sub="schedule, denoiser, training, sampling")
add("flow", ["The program has four parts.",
 "Part one, the data and the noise schedule.",
 "Part two, the denoiser network.",
 "Part three, training.",
 "And part four generates digits with twenty steps, and measures them."],
 ch="The plan", head="The plan", steps=["1 Data and\nschedule", "2 Denoiser", "3 Train", "4 Generate\nand measure"], note="One program, from static to new digits", at=[1, 2, 3, 4, 4])
code("Part 1: data and schedule", ["Part one. Load the digits, scaled from minus one to one, split them, and make tensors.",
 "The schedule: one hundred steps, beta growing from tiny to zero point one, and alpha bar.",
 "And the jump formula, which makes any noisy version in one step."],
 D0[3:] + SCHED + NOISY, [], [{"hl": [0, 1, 2, 3, 4, 5, 6]}, {"hl": [7, 8, 9, 10]}, {"hl": [11, 12, 13, 14]}], ch="Part 1: data and schedule", pre=IMP[:3], maxh=6.3, y=-0.65)
code("Part 2: the denoiser", ["Part two. The denoiser: a time embedding for the step, an input layer for the pixels,",
 "and a few layers that predict one noise value per pixel."],
 MODEL, [], [{"hl": [0, 1, 2, 3, 4, 9, 10]}, {"hl": [5, 6, 7, 8, 11]}], ch="Part 2: the denoiser", pre=IMP[:3] + ["T = 100"], maxh=6.3, y=-0.65)
code("Part 3: train", ["Part three. For each image, a random step and random noise; predict the noise; minimise the squared error.",
 "Eight thousand steps with a cosine learning-rate schedule, and save the weights."],
 TRAIN, [], [{"hl": [6, 7, 8, 9, 10, 11, 12, 13, 14]}, {"hl": [0, 1, 2, 3, 4, 5, 17]}], ch="Part 3: train", run=False, maxh=6.3, y=-0.65)
code("Part 4: generate and measure", ["Part four. Load the weights. The clean guess and the generate function, as before,",
 "then one hundred digits with twenty steps, measured with our three measures.",
 "Confidence zero point seven one, a distance of one point three eight, and a sharpness of zero point seven, from pure static, with twenty network calls per digit."],
 LOADNET + GUESS + GEN + ["f = generate(100, steps=20)", "print(conf(f), distance(f), sharp(f))"],
 ["0.71 1.38 0.7"], [{"hl": list(range(19))}, {"hl": [19, 20]}, {"hl": [20], "out": 1}], ch="Part 4: generate and measure", pre=D0 + SCHED + NOISY + MODEL + MEAS, maxh=6.3, y=-0.65)
add("table", ["Let's collect the whole unit in one table.",
 "The forward process buries an image in noise over a hundred steps, and the jump formula reaches any step at once.",
 "The denoiser learns to predict the noise, given the noisy image and the step.",
 "Sampling starts from pure static, and repeatedly guesses the clean image and re-noises it a little less.",
 "And skipping steps makes it much faster, with little or no loss."],
 ch="The unit in one table", head="The unit in one table", cols=["Idea", "In one line"], widths=[4.0, 8.4],
 rows=[["Forward process", "Bury the image in noise, 100 steps"], ["Denoiser", "Predicts the noise, given the step"], ["Sampling", "Static, guess, re-noise less, repeat"], ["Fewer steps", "20 steps: 5x faster, same quality"]])
practice("Our generator draws a random digit.\nHow could you ask it for a 7?",
 "Give the denoiser the label too, so it\nlearns noise for each digit: Unit 5.",
 ["One last question.", "Our generator draws a random digit. How could you ask it for a seven?", "Pause and think.",
  "Give the denoiser the label as well, just like the step number.", "That's called guided generation, and it's how prompts steer image generators. It's Unit 5."], a_at=3)
add("outro", ["That's Unit 4. You've built a diffusion model, trained it to predict noise, and turned pure static into new digits, in just twenty steps.",
 "If this helped, subscribe to Sigma AI Academy.",
 "In Unit 5, you'll take control: guided generation, where labels and prompts tell the model what to draw."], next="Next: Unit 5, Guided Generation")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
