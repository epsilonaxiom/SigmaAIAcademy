from gen_common import COURSE, UNITS, helpers, verify, run, px
import torch as _t; _t.set_num_threads(1)
META = dict(
 slug="gen_u5", course=COURSE, unit_no=5, unit="Guided Generation: Labels and Prompts", units=UNITS,
 title="How AI Draws What You Ask For: Guidance and Prompts in PyTorch | Generative AI Unit 5",
 summary="How does an image generator draw exactly what your prompt asks for? In Unit 5 of the Generative AI course you add control to the diffusion model from Unit 4. You give the denoiser a label, train it to work both with and without one, and then use classifier-free guidance, the trick behind the guidance scale in today's image generators, to make it follow your request. You measure how often it draws the digit you asked for, find the sweet spot between accuracy and variety, and finish by turning a typed prompt into a picture, with a look at how text encoders do this for real systems. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program. Every program shown has been run, and the output on screen is its real output.",
 prev="Generative AI, Unit 4: Diffusion Models: From Noise to Images", next="Generative AI, Unit 6: Generating Audio",
 tags="classifier-free guidance, guidance scale, conditional diffusion, text to image, prompts, how prompts work, CFG scale, label conditioning, text encoder, CLIP, diffusion model, generative AI, PyTorch, Python, Sigma AI Academy",
 hashtags="#GenerativeAI #DiffusionModels #PyTorch",
 thumb=("GENERATIVE AI  ·  UNIT 5", "DRAW WHAT", "YOU ASK", "guided generation"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)

IMP = ["import numpy as np", "import torch", "import torch.nn as nn", "from sklearn.datasets import load_digits", "import sklearn.model_selection as ms"]
LOAD = ["d = load_digits()", "X, y = d.data / 8 - 1, d.target"]
SPLIT = ["Xtr, Xte, ytr, yte = ms.train_test_split(", "    X, y, test_size=0.25, random_state=0,", "    stratify=y)"]
TEN = ["Xtr = torch.tensor(Xtr, dtype=torch.float32)"]
D0 = IMP + LOAD + SPLIT + TEN
SCHED = ["T = 100", "beta = torch.linspace(1e-4, 0.1, T)", "alpha = 1 - beta", "abar = torch.cumprod(alpha, 0)"]
NOISY = ["def noisy(x0, t, e):", "    ab = abar[t].reshape(-1, 1)", "    keep = ab.sqrt() * x0", "    return keep + (1 - ab).sqrt() * e"]
MODEL = ["class Denoiser(nn.Module):", "    def __init__(self, h=256):", "        super().__init__()", "        self.time = nn.Embedding(T, h)", "        self.label = nn.Embedding(11, h)", "        self.inp = nn.Linear(64, h)", "        self.mid = nn.Sequential(",
         "            nn.SiLU(), nn.Linear(h, h),", "            nn.SiLU(), nn.Linear(h, h),", "            nn.SiLU(), nn.Linear(h, 64))", "    def forward(self, x, t, c):", "        h = self.inp(x) + self.time(t)", "        h = h + self.label(c)", "        return self.mid(h)"]
TRAIN = ["import torch.optim.lr_scheduler as ls", "ytr_t = torch.tensor(ytr)", "torch.manual_seed(0)", "net = Denoiser()", "opt = torch.optim.Adam(net.parameters(),", "                       lr=0.002)", "sched = ls.CosineAnnealingLR(opt, 8000)",
         "for step in range(8000):", "    t = torch.randint(0, T, (len(Xtr),))", "    e = torch.randn_like(Xtr)", "    c = ytr_t.clone()", "    c[torch.rand(len(c)) < 0.1] = 10", "    pred = net(noisy(Xtr, t, e), t, c)", "    loss = ((pred - e) ** 2).mean()",
         "    opt.zero_grad()", "    loss.backward()", "    opt.step()", "    sched.step()", "    if step % 2000 == 0:", "        print(step, round(loss.item(), 3))", 'torch.save(net.state_dict(), "guided.pt")']
LOADNET = ["net = Denoiser()", 'net.load_state_dict(torch.load("guided.pt"))']
GUESS = ["def clean_guess(x, e, t):", "    ab = abar[t]", "    x0 = (x - (1 - ab).sqrt() * e) / ab.sqrt()", "    x0 = x0.clamp(-1, 1)", "    e = (x - ab.sqrt() * x0) / (1 - ab).sqrt()", "    return x0, e"]
GEN = ["def generate(labels, w=2.0, steps=20, seed=1):", "    torch.manual_seed(seed)", "    n = len(labels)", "    c = torch.tensor(labels)", "    u = torch.full((n,), 10)", "    x = torch.randn(n, 64)", "    ts = list(range(T - 1, -1, -(T // steps)))",
       "    with torch.no_grad():", "        for i, t in enumerate(ts):", "            tt = torch.full((n,), t)", "            ec = net(x, tt, c)", "            eu = net(x, tt, u)", "            e = eu + w * (ec - eu)", "            x0, e = clean_guess(x, e, t)",
       "            if i + 1 == len(ts):", "                return ((x0 + 1) / 2).numpy()", "            x = noisy(x0, ts[i + 1], e)"]
MEAS = ["import sklearn.linear_model as lm", "Xn = (Xtr.numpy() + 1) / 2", "judge = lm.LogisticRegression(max_iter=2000)", "judge.fit(Xn, ytr)",
        "def asked(imgs, labels):", "    guess = judge.predict(imgs)", "    hits = guess == np.array(labels)", "    return round(hits.mean(), 2)",
        "def variety(imgs, labels):", "    lab = np.array(labels)", "    s = [imgs[lab == k].std(axis=0).mean()", "         for k in range(10)]", "    return round(float(np.mean(s)), 3)"]
NEGGEN = ["def generate_not(labels, avoid, w=2.0):", "    torch.manual_seed(1)", "    n = len(labels)", "    c = torch.tensor(labels)", "    v = torch.full((n,), avoid)", "    x = torch.randn(n, 64)", "    ts = list(range(T - 1, -1, -5))",
       "    with torch.no_grad():", "        for i, t in enumerate(ts):", "            tt = torch.full((n,), t)", "            ec = net(x, tt, c)", "            ev = net(x, tt, v)", "            e = ev + w * (ec - ev)", "            x0, e = clean_guess(x, e, t)",
       "            if i + 1 == len(ts):", "                return ((x0 + 1) / 2).numpy()", "            x = noisy(x0, ts[i + 1], e)"]
LABS = ["labs = [k for k in range(10)", "        for _ in range(20)]"]
BASE = D0 + SCHED + NOISY + MODEL + LOADNET + GUESS + GEN

_g = run(BASE + ["top = generate(list(range(10)))", "sev = [generate([7] * 6, w)[:6] for w in (0.0, 1.0, 2.0, 5.0)]", "free = generate(list(range(10)), w=0.0)"])
_top = [px(v) for v in _g["top"]]; _free = [px(v) for v in _g["free"]]
_sev = [px(r[k]) for r in _g["sev"] for k in range(6)]

# ---------------- Hook
add("pixels", ["Last unit, our diffusion model drew whatever digit it liked. You couldn't ask for anything.",
 "This row was made by the network you'll build today. I asked for zero, one, two, all the way to nine, in that order. And it drew exactly that.",
 "That's the step from a random generator to a tool, and it's the same step that lets an image generator follow a prompt. You'll build it in PyTorch with two small changes to Unit 4, and one formula that every major image generator uses: classifier-free guidance.",
 "By the end, you'll type a sentence, and get the digit it asks for."],
 ch="What you'll build", head="I asked for 0 to 9, in order", images=[dict(px=p, label=str(k)) for k, p in enumerate(_top)],
 vmax=1, groups=[list(range(10))], at=[1], cell=0.26, gap=0.4, per_row=10)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Generative AI, Unit 5: guided generation, with labels and prompts.",
 "First, you'll give the denoiser a label.",
 "Then you'll train it both with and without labels.",
 "Next comes the key trick, classifier-free guidance.",
 "Then you'll measure guidance, and find the sweet spot.",
 "And finally, you'll go from typed prompts to pictures.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 5: Guided Generation",
 topics=["1  Give it a label", "2  Train with and without", "3  Classifier-free guidance", "4  The sweet spot", "5  From prompts to pictures"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "Give It a Label", "tell the denoiser what to draw",
 ["Lesson 1. Give it a label.", "To control what the model draws, we tell the denoiser what it's looking at, the same way we told it the step number."], "Lesson 1: Give it a label")
add("bullets", ["Remember how the denoiser in Unit 4 learned the step number. A table, an embedding, turned each step into a vector, which was added to the image's vector.",
 "We'll do exactly the same with the label. A second table turns each digit, zero to nine, into its own vector.",
 "Now when the network predicts noise, it knows two things: how noisy the image is, and which digit it's supposed to be.",
 "So from pure static, it removes noise in the direction of a seven, if we said seven. This is called conditioning, and the label is the condition."],
 ch="Conditioning", head="Conditioning on a label",
 items=["Step number: a table of vectors", "Label: a second table of vectors", "The network knows the step and the digit", "From static, it heads for that digit"])
code("The guided denoiser", ["Here is the new denoiser. Almost everything is Unit 4: the time table, the input layer, and the same layers.",
 "One new line: a label table, with eleven rows. Ten for the digits, and an eleventh, number ten, which means: no label. We'll see why in Lesson 2.",
 "The forward pass takes the label c as a third input,",
 "and adds the label's vector, just like the step's."],
 MODEL, [], [{"hl": [0, 1, 2, 3, 5, 6, 7, 8, 9]}, {"hl": [4]}, {"hl": [10, 11]}, {"hl": [12, 13]}], ch="The guided denoiser", pre=IMP[:3] + ["T = 100"], maxh=6.3, y=-0.65)
add("bullets", ["Why add the vectors, and not something more complicated?",
 "Adding is the simplest way to mix information, and the layers after it are free to untangle it. It works well for small models like ours.",
 "Larger image generators condition in richer ways. A popular one is cross-attention, which you met in the language model course: every part of the image can look at every word of the prompt.",
 "But the principle is the same: the denoiser gets the condition as an extra input."],
 ch="Why add?", head="Why simply add the vectors?",
 items=["Adding: the simplest mix", "Later layers untangle it", "Big models: cross-attention to the prompt", "Same principle: an extra input"])
add("pixels", ["Before we train anything, remember what Unit 4's model gave us when we wanted zero to nine. This row is our new network, with the label ignored: we asked for zero to nine, but the label had no effect.",
 "Any digit comes out, in any order. Some rows happen to match, most don't. That's the problem this unit solves. In Lesson 3, the same network, with the same static, will produce the row you saw at the start."],
 ch="Without the label", head="Asked for 0 to 9, label ignored", images=[dict(px=p, label=str(k)) for k, p in enumerate(_free)],
 vmax=1, groups=[list(range(10))], at=[0], cell=0.26, gap=0.4, per_row=10)
worked(1, "count the new weights", "The label table has 11 rows of 256\nnumbers. How many new weights does it\nadd? What share of the whole network?", "11 x 256, sum of numel",
 ["Let's work through an example. How much bigger does the label make our network?",
  "We'll count by hand, and then let PyTorch count everything."])
code("Count the weights", ["Make the network, and count the values in the label table, and in the whole network.",
 "Print both, and the share.",
 "Two thousand eight hundred and sixteen new weights: eleven times two hundred and fifty-six. Out of about one hundred and ninety-three thousand in total. About one and a half percent."],
 ["net = Denoiser()", "n_label = net.label.weight.numel()", "ps = net.parameters()", "n_all = sum(p.numel() for p in ps)", "share = round(n_label / n_all, 3)", "print(n_label, n_all, share)"],
 ["2816 193088 0.015"], [{"hl": [0, 1, 2, 3]}, {"hl": [4, 5]}, {"hl": [5], "out": 1}], ch="Count the weights", pre=IMP[:3] + ["T = 100"] + MODEL)
add("table", ["Step by step.",
 "The label table: eleven rows, two hundred and fifty-six numbers each. Two thousand eight hundred and sixteen weights.",
 "The whole network: one hundred and ninety-three thousand and eighty-eight.",
 "So the label adds about one and a half percent.",
 "A tiny change in size, and as you'll see, a huge change in what the model can do."],
 ch="Step by step", head="Step by step: the cost of a label", cols=["Part", "Weights"], widths=[6.6, 5.6],
 rows=[["Label table, 11 x 256", "2816"], ["Whole network", "193088"], ["Share", "about 1.5%"]])
tips(["Result: 2816 new weights, about 1.5%", "Tip: conditions enter like the step number", "Tip: keep one row for 'no label'"],
 ["The result: the label adds two thousand eight hundred and sixteen weights, about one and a half percent of the network.",
  "A tip. Any condition can enter the same way as the step number: a label, a style, even a whole sentence turned into a vector.",
  "And keep one extra row that means no label. It's the key to the next lesson."])
practice("If we also wanted to condition on 3\nstroke thicknesses (thin, normal, thick),\nhow could we add them?",
 "A third table with 3 rows (plus one for\n'none'), added like the label.",
 ["Your turn.", "If we also wanted to choose between three stroke thicknesses, thin, normal and thick, how could we add that?", "Pause and think.",
  "A third embedding table, with three rows, plus one for none.", "Its vector is added in, just like the label and the step."], a_at=3)

# ---------------- Lesson 2
section(2, "Train With and Without", "sometimes hide the label",
 ["Lesson 2. Train with and without labels.", "We'll train one network that works both with a label, and without one."], "Lesson 2: Train with and without")
add("bullets", ["Training is almost the same as in Unit 4. The only change is that each image comes with its label.",
 "But with one twist. For one image in ten, chosen at random, we hide the label, and pass number ten instead: no label.",
 "So the network learns two jobs at once. With a label: predict the noise for that digit. Without: predict the noise for any digit, just like Unit 4.",
 "Why would we want the second job? Because comparing the two answers is what makes guidance work, in Lesson 3."],
 ch="Hiding some labels", head="Hide the label one time in ten",
 items=["Each image comes with its label", "One in ten: replace the label with 'none'", "Learns: with a label, and without", "Comparing the two powers guidance"])
code("Training", ["The code. Turn the training labels into a tensor, and make the network and optimizer, exactly as in Unit 4.",
 "Each step: a random step and random noise for every image.",
 "Copy the labels, and replace about ten percent of them, at random, with ten: no label.",
 "Predict the noise, given the noisy images, the steps and the labels, and do the usual update.",
 "Save the weights.",
 "Run it, about two minutes.",
 "The loss starts at one and falls to about zero point one four six. A little lower than Unit 4's zero point one six, because knowing the digit makes the noise easier to predict."],
 TRAIN, ["0 1.002", "2000 0.166", "4000 0.147", "6000 0.146"], [{"hl": [0, 1, 2, 3, 4, 5, 6]}, {"hl": [7, 8, 9]}, {"hl": [10, 11]}, {"hl": [12, 13, 14, 15, 16, 17]}, {"hl": [20]}, {"hl": [18, 19]}, {"hl": [18, 19], "out": 4}], ch="Training", pre=D0 + SCHED + NOISY + MODEL, maxh=6.3, y=-0.65)
add("bullets", ["Why did the loss end lower than in Unit 4?",
 "Think about the hardest case: a very noisy image. Without a label, the network has to hedge between all ten digits, and its noise prediction is a blurry compromise.",
 "With the label, it only has to consider one digit. Its prediction can be much more specific, so it's more often right.",
 "That's the basic reason conditioning helps: information that narrows down the answer makes the denoiser's job easier, and the images cleaner."],
 ch="Why the loss is lower", head="Why a label makes denoising easier",
 items=["Very noisy image: many possible digits", "No label: hedge between all ten", "Label: consider just one", "Less uncertainty, cleaner images"])
add("bullets", ["What exactly does row ten, the no-label row, learn?",
 "Every time a label is hidden, the network must predict the noise without knowing the digit. So row ten learns to stand for: any digit at all.",
 "In effect, we get Unit 4's unguided model for free, hidden inside the guided one. Give it label ten, and it draws whatever it likes.",
 "Real text-to-image systems do the same with an empty prompt. During training, some captions are replaced with nothing, and the model learns what an image looks like with no description."],
 ch="The no-label row", head="What the no-label row learns",
 items=["Row ten: 'any digit at all'", "Unit 4's model, hidden inside", "Label ten: draws freely", "Big systems: the empty prompt"])
worked(2, "how many labels are hidden?", "In one training step, how many of the\n1347 labels are replaced with 10?\nAnd how many of each digit remain?", "torch.rand(len(c)) < 0.1",
 ["Worked example. Let's look inside one training step, and count the hidden labels.",
  "We expect about ten percent, but let's check."])
code("Count the hidden labels", ["Make the labels, fix a seed, and hide about one in ten, as in training.",
 "Count how many became ten,",
 "and how many of each digit remain.",
 "One hundred and forty-four hidden. Ten percent would be about one hundred and thirty-five, so that's close, as you'd expect from a random draw.",
 "And between one hundred and ten and one hundred and twenty-seven of each digit still carry their label."],
 ["c = torch.tensor(ytr)", "torch.manual_seed(0)", "c[torch.rand(len(c)) < 0.1] = 10", "print((c == 10).sum().item())", "print(torch.bincount(c)[:10].tolist())"],
 ["144", "[110, 121, 121, 125, 117, 127, 122, 118, 123, 119]"], [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4]}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}], ch="Count the hidden labels", pre=D0)
add("table", ["Step by step.",
 "There are one thousand three hundred and forty-seven training images.",
 "Each has a one in ten chance of losing its label, so we expect about one hundred and thirty-five.",
 "In this draw, one hundred and forty-four were hidden: a little above the average, which is normal for a random draw.",
 "And because a new random draw happens at every step, each image is shown sometimes with its label, sometimes without, over the eight thousand steps."],
 ch="Step by step", head="Step by step: hidden labels in one step", cols=["Quantity", "Value"], widths=[6.8, 5.4],
 rows=[["Training images", "1347"], ["Expected hidden (10%)", "about 135"], ["Hidden in this draw", "144"], ["Left per digit", "110 to 127"]])
tips(["Result: about 10% hidden, new ones each step", "Tip: one network, two jobs", "Tip: 10% to 20% hidden is typical"],
 ["The result: about ten percent of labels hidden, a different ten percent at every step.",
  "A tip. This gives us one network with two jobs, instead of training two separate networks. That's cheaper, and the two answers are directly comparable.",
  "And the share is a choice. Ten to twenty percent is typical in real systems."])
practice("What would go wrong if we never hid\nany labels during training?",
 "The network would never learn the\n'no label' answer that guidance needs.",
 ["Your turn.", "What would go wrong if we never hid any labels?", "Pause and think.",
  "The network would never learn to answer without a label.", "Row ten of the label table would stay untrained, and guidance needs that answer."], a_at=3)

# ---------------- Lesson 3
section(3, "Classifier-Free Guidance", "push away from 'any digit'",
 ["Lesson 3. Classifier-free guidance.", "One formula, with one number, w, that controls how strongly the model follows the label."], "Lesson 3: Classifier-free guidance")
add("bullets", ["At every sampling step, ask the network twice.",
 "Once with the label. Call its answer e c: the noise, if this is a seven.",
 "Once with no label. Call it e u: the noise, if this is any digit.",
 "The difference, e c minus e u, points from any digit towards a seven. Guidance takes the unlabelled answer and adds w times that difference.",
 "With w equal to zero, we ignore the label. With w equal to one, we use the labelled answer as it is. And with w bigger than one, we push even further towards a seven than the network would on its own."],
 ch="The formula", head="Guidance: e = e_u + w x (e_c - e_u)",
 items=["e_c: noise, if it's a seven", "e_u: noise, if it's any digit", "e_c - e_u: points towards a seven", "w = 0 ignore; 1 plain; above 1 push harder"])
add("bullets", ["Here's an everyday way to think about it.",
 "Imagine asking two friends to sketch something. One hears your request, a seven. The other wasn't listening, and just sketches any digit.",
 "Compare their sketches. Whatever the first did differently from the second, that's what makes it a seven. Guidance says: take the difference, and exaggerate it.",
 "If you exaggerate a little, you get a clearer seven. If you exaggerate a lot, you get a caricature of a seven. Both are useful to know."],
 ch="Two friends sketching", head="An everyday picture: two friends sketching",
 items=["One heard 'seven', one wasn't listening", "The difference is what makes it a seven", "Guidance exaggerates the difference", "A lot: a caricature"])
worked(3, "guidance on one number", "For one pixel, e_u is 0.2 and e_c is\n0.5. What is the guided noise with\nw = 0, 1 and 3?", "e_u + w x (e_c - e_u)",
 ["Worked example. Let's apply the formula to one pixel by hand.",
  "Without a label, the network says zero point two. With the label, zero point five."])
add("table", ["Step by step. The difference, e c minus e u, is zero point three.",
 "With w equal to zero: zero point two, plus zero. Just the unlabelled answer.",
 "With w equal to one: zero point two plus zero point three, which is zero point five. Exactly the labelled answer.",
 "With w equal to three: zero point two plus three times zero point three, which is one point one. Further than either answer alone. That's what pushing harder means."],
 ch="Step by step", head="Step by step: guidance on one pixel", cols=["w", "Formula", "Guided noise"], widths=[2.4, 6.2, 3.6],
 rows=[["0", "0.2 + 0 x 0.3", "0.2"], ["1", "0.2 + 1 x 0.3", "0.5"], ["3", "0.2 + 3 x 0.3", "1.1"]])
code("The generate function", ["Here's generate, with guidance. The start is as before: a seed, the labels, and the no-label tensor u, all tens.",
 "At each step, ask the network with the labels, e c, and without, e u.",
 "Combine them with the guidance formula.",
 "And the rest is exactly Unit 4: clean guess, and re-noise to the next step. Twenty steps by default."],
 GEN, [], [{"hl": [0, 1, 2, 3, 4, 5, 6]}, {"hl": [9, 10, 11]}, {"hl": [12]}, {"hl": [13, 14, 15, 16]}], ch="The generate function", pre=D0 + SCHED + NOISY + MODEL + LOADNET + GUESS, maxh=6.3, y=-0.65)
add("bullets", ["Why is it called classifier-free?",
 "An older method steered generation with a separate classifier: a network that judged which digit the noisy image looked like, and pushed towards the one you wanted.",
 "That meant training an extra network, on noisy images, which is hard.",
 "Classifier-free guidance gets the same push from the difference between two answers of one network. No classifier needed. It's simpler, and it works better, which is why the guidance scale you'll see in image generator apps is exactly our w."],
 ch="Why 'classifier-free'?", head="Why 'classifier-free'?",
 items=["Older: a separate classifier steers", "Needed training on noisy images", "Now: the difference of two answers", "The app's guidance scale is our w"])
code("Check in code", ["Let's check the hand calculation with tensors. The two answers, for one pixel.",
 "Apply the formula for w equal to zero, one, and three.",
 "Zero point two, zero point five, and one point one. Exactly our table."],
 ["eu = torch.tensor(0.2)", "ec = torch.tensor(0.5)", "for w in (0.0, 1.0, 3.0):", "    e = eu + w * (ec - eu)", "    print(w, round(e.item(), 2))"],
 ["0.0 0.2", "1.0 0.5", "3.0 1.1"], [{"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [4], "out": 3}], ch="Check in code", pre=["import torch"])
tips(["Result: 0.2, 0.5 and 1.1", "Tip: guidance costs two network calls per step", "Tip: w is the 'guidance scale' in real apps"],
 ["The result: zero point two, zero point five, and one point one.",
  "A tip. Guidance costs two network calls per step instead of one. Real systems often run both in one batch, to save time.",
  "And when an image generator app shows a guidance scale or CFG scale, that's our w."])
practice("With w = 0.5, where does the guided\nnoise lie, compared with e_u and e_c?",
 "Halfway between them: a weak push\ntowards the label.",
 ["Your turn.", "With w equal to zero point five, where does the guided noise lie?", "Pause and think.",
  "Exactly halfway between e u and e c.", "A gentle push towards the label."], a_at=3)

# ---------------- Lesson 4
section(4, "The Sweet Spot", "accuracy against variety",
 ["Lesson 4. The sweet spot.", "How big should w be? Let's measure, and find the trade-off."], "Lesson 4: The sweet spot")
code("Two measures", ["Two measures. The judge from earlier units, trained on real digits.",
 "Asked: the share of images that the judge reads as the digit we asked for.",
 "And variety: for each digit, how much the images differ from each other, pixel by pixel, averaged over the ten digits. If every seven came out identical, variety would be zero."],
 MEAS, [], [{"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6, 7]}, {"hl": [8, 9, 10, 11, 12]}], ch="Two measures", pre=D0, maxh=6.3, y=-0.65)
worked(4, "find the sweet spot", "Generate 20 of each digit with w = 0, 1,\n2, 3 and 5. Measure 'asked' and variety.\nWhich w is best?", "generate(labs, w), asked, variety",
 ["Worked example. We'll ask for twenty of each digit, two hundred images, at five different guidance scales.",
  "And our rule, written in advance: the smallest guidance at which at least ninety-nine percent come out as asked. Less guidance means less pushing, and more natural images."])
code("Five guidance scales", ["Make the list of labels: twenty zeros, twenty ones, and so on.",
 "For each w, generate, and print the two measures.",
 "And for reference, the variety of the real test digits: zero point one six three.",
 "Run it.",
 "W equal to zero, no guidance: only twelve percent are the digit we asked for. That's about chance. The label is ignored, and the variety is high because we get every kind of digit.",
 "W equal to one: ninety-four percent right, with good variety, zero point one three nine.",
 "W equal to two and three: every single one is right, and the variety falls a little, to zero point one two eight and zero point one two five.",
 "And w equal to five: still all right, and the variety ticks up. But look closely at the pictures next: that isn't more natural handwriting. The over-guided pixels are pushed to harsh extremes, and that harshness also counts as difference."],
 LABS + ["for w in (0.0, 1.0, 2.0, 3.0, 5.0):", "    f = generate(labs, w)", "    print(w, asked(f, labs), variety(f, labs))", "R = (Xte + 1) / 2", 'print("real", variety(R, list(yte)))'],
 ["0.0 0.12 0.176", "1.0 0.94 0.139", "2.0 1.0 0.128", "3.0 1.0 0.125", "5.0 1.0 0.131", "real 0.163"], [{"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6]}, {"hl": [2, 3, 4, 5, 6]}, {"hl": [4], "out": 1}, {"hl": [4], "out": 2}, {"hl": [4], "out": 4}, {"hl": [4], "out": 5}], ch="Five guidance scales", pre=BASE + MEAS)
add("pixels", ["Here are six sevens at four guidance scales, from the same static. Top row, w equal to zero: the label is ignored, and we get any digit.",
 "Then w equal to one, two, and five. With more guidance, every image becomes a clear seven. At five, the strokes get heavy and harsh: obedient, but less natural."],
 ch="Six sevens, four scales", head="Asking for 7 with w = 0, 1, 2 and 5", images=[dict(px=p, label=(f"w = {w}" if k == 0 else "")) for w, row in zip((0, 1, 2, 5), [_sev[i:i + 6] for i in (0, 6, 12, 18)]) for k, p in enumerate(row)],
 vmax=1, groups=[list(range(6)), list(range(6, 24))], at=[0, 1], cell=0.16, gap=0.3, per_row=6, vgap=0.3, maxh=5.6)
add("table", ["Step by step, with our rule.",
 "W zero: twelve percent as asked. Fails.",
 "W one: ninety-four percent. Fails, but not by much.",
 "W two: one hundred percent. Passes, and it's the smallest that does.",
 "W three and five also pass, but with more pushing than we need.",
 "So our rule chooses w equal to two. That's why generate uses two by default."],
 ch="Step by step", head="Step by step: the sweet spot", cols=["w", "Asked", "Variety", "Passes?"], widths=[2.0, 3.2, 3.2, 3.8],
 rows=[["0", "0.12", "0.176", "fails"], ["1", "0.94", "0.139", "fails"], ["2", "1.0", "0.128", "passes  chosen"], ["3", "1.0", "0.125", "passes"], ["5", "1.0", "0.131", "passes"]])
tips(["Result: w = 2, the smallest that always obeys", "Tip: more guidance, less natural variety", "Tip: write the rule before measuring"],
 ["The result: a guidance scale of two, the smallest that draws the requested digit every time.",
  "A tip. Remember the trade-off. More guidance makes the model follow the request more strictly, but its images become more alike. That's true in large image generators too: very high guidance gives over-saturated, samey pictures.",
  "And as always, write your rule before you look at the numbers."])
practice("A user complains that all their\ngenerated cats look the same. What\nsetting could they change?",
 "Lower the guidance scale: more\nvariety, a little less obedience.",
 ["Your turn.", "A user complains that all their generated cats look the same. What setting could they change?", "Pause and think.",
  "Lower the guidance scale.", "They'll get more variety, at the cost of following the prompt a little less strictly."], a_at=3)

# ---------------- Lesson 5
section(5, "From Prompts to Pictures", "words in, images out",
 ["Lesson 5. From prompts to pictures.", "Real image generators take a sentence, not a label. How do we get from words to a condition?"], "Lesson 5: From prompts to pictures")
add("bullets", ["Our condition is a number from zero to nine. A sentence is something much richer.",
 "Real systems use a text encoder: a language model, like the ones in our language model course, that turns the whole prompt into vectors. Some of them were trained on hundreds of millions of pictures with captions, so that matching words and images get similar vectors.",
 "Those vectors replace our label table. The denoiser attends to them at every step, and guidance works exactly as ours does, comparing the answer with the prompt and with an empty prompt.",
 "We'll build the tiniest possible version: a function that reads a prompt, and finds the digit it asks for."],
 ch="Text encoders", head="From words to a condition",
 items=["Real systems: a text encoder", "Turns the prompt into vectors", "Replaces our label table", "Guidance: prompt against empty prompt"])
PROMPT = ["WORDS = [\"zero\", \"one\", \"two\", \"three\",", "         \"four\", \"five\", \"six\", \"seven\",", "         \"eight\", \"nine\"]", "def read_prompt(text):", "    for w in text.lower().split():", "        w = w.strip(\".,!?\")", "        if w in WORDS:", "            return WORDS.index(w)", "        if w.isdigit() and len(w) == 1:", "            return int(w)", "    return 10"]
code("Reading a prompt", ["The code. A list of the ten number words.",
 "Read the prompt word by word, in lower case, and strip off punctuation.",
 "If a word is a number word, return its position. Seven gives seven.",
 "If it's a single digit, like 7, return it.",
 "And if nothing matches, return ten: no label. Then the model just draws any digit, like an empty prompt."],
 PROMPT, [], [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5]}, {"hl": [6, 7]}, {"hl": [8, 9]}, {"hl": [10]}], ch="Reading a prompt")
worked(5, "prompts to pictures", "Turn four prompts into labels, generate\none image for each, and ask the judge\nwhat it sees.", "read_prompt, generate, judge.predict",
 ["Worked example. Let's type some prompts, and see what comes out.",
  "We'll ask the judge to read each picture, so we don't have to trust our eyes."])
code("Four prompts", ["Four prompts: three that name a digit in different ways, and one that doesn't.",
 "Read each prompt into a label, and print the labels.",
 "Three, nine, five, and ten for the last one, which names no digit.",
 "Generate one image per prompt, with guidance two.",
 "And ask the judge what it sees.",
 "Three, nine and five: each picture is the digit its prompt asked for. And for surprise me, with no label, the model chose freely, and drew a four."],
 ["prompts = [\"Draw a three, please.\",", "           \"A neat 9\",", "           \"I'd like the number five!\",", "           \"Surprise me\"]", "labels = [read_prompt(p) for p in prompts]", "print(labels)", "f = generate(labels, w=2.0)", "print(judge.predict(f).tolist())"],
 ["[3, 9, 5, 10]", "[3, 9, 5, 4]"], [{"hl": [0, 1, 2, 3]}, {"hl": [4, 5]}, {"hl": [5], "out": 1}, {"hl": [6]}, {"hl": [7]}, {"hl": [7], "out": 2}], ch="Four prompts", pre=BASE + MEAS + PROMPT)
add("bullets", ["Our prompt reader is a toy. It only knows ten words. But look at what it shares with the real thing.",
 "Words are turned into a condition. The condition enters the denoiser like the step number. Training hides the condition some of the time. And guidance pushes away from the empty prompt.",
 "Every one of those ideas is in the big text-to-image systems. What changes is size: a real text encoder understands millions of phrases, and a real denoiser works on large images, or on VAE codes of them, as you saw in Unit 4.",
 "There's one more idea worth knowing: a negative prompt. Instead of pushing away from the empty prompt, push away from something you don't want, like 'blurry'. Same formula, a different e u."],
 ch="Toy and real", head="Our toy and the real thing",
 items=["Words become a condition", "Enters the denoiser like the step", "Hidden sometimes in training", "Negative prompts: a different e_u"])
add("bullets", ["Prompts can make almost anything, which raises real questions, and they're worth naming.",
 "Fakes of real people. Most image services refuse prompts that name private people, or that ask for realistic images of public figures doing things they never did.",
 "Copying an artist's style. A prompt can name a living artist. Whether a model should imitate them, and whether their work should have been in the training data, is an open debate.",
 "Labelling. Many services now attach an invisible watermark or a label to generated images, so they can be identified later. Our detective from Unit 1 was the simplest version of the detection side."],
 ch="Responsible prompting", head="Prompts and responsibility",
 items=["Fakes of real people: often refused", "Imitating living artists: an open debate", "Watermarks and labels on outputs", "Detection: Unit 1's detective, scaled up"])
code("A negative prompt", ["Let's try a negative prompt. This version of generate replaces the no-label answer with the answer for a digit we want to avoid, v. Everything else is the same, with twenty steps.",
 "Ask for six ones, while avoiding seven, and six ones with no negative prompt, using the plain generate.",
 "Ask the judge what it sees with the negative prompt, and how likely it thinks each set is to be a seven.",
 "All six are ones. The chance of a seven is already tiny without the negative prompt, zero point zero zero two, and with it, it rounds to zero. Our ones were clean to begin with, so there was little to fix. In big systems, where prompts are vaguer, negative prompts make a much bigger difference."],
 NEGGEN + ["a = generate_not([1] * 6, avoid=7)", "b = generate([1] * 6)", "print(judge.predict(a).tolist())", "def p7(f):", "    p = judge.predict_proba(f)[:, 7]", "    return round(p.mean(), 3)", "print(p7(a), p7(b))"],
 ["[1, 1, 1, 1, 1, 1]", "0.0 0.002"], [{"hl": [0, 4, 11, 12]}, {"hl": [17, 18]}, {"hl": [19, 20, 21, 22, 23]}, {"hl": [19, 23], "out": 2}], ch="A negative prompt", pre=BASE + MEAS, maxh=6.3, y=-0.65)
mistakes(["Never hiding labels in training", "Guidance far too high: samey images", "No fallback for an unknown prompt"],
 ["Three common mistakes.",
  "Never hiding the label during training. Then there's no unlabelled answer, and guidance can't work.",
  "Turning the guidance far too high. The images all start to look the same, and in big systems, colours look burnt.",
  "And forgetting what happens when the prompt isn't understood. Our reader falls back to no label, which is a safe default."])
practice("What would a negative prompt of\n'seven' do, if we asked for 'one'?",
 "Push away from seven-like strokes,\ntowards a clean one without a bar.",
 ["Your turn.", "What would a negative prompt of seven do, if we asked for a one?", "Pause and think.",
  "Push the image away from seven-like shapes.", "So the one would come out without the little flag that can make it look like a seven."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 5 together.", "Here is the whole unit as one program: from a prompt to a measured picture."],
 ch="Putting it all together: the complete program", tag="Putting it all together", color="#ffd166", title="Prompt to Picture", sub="guided denoiser, guidance, prompts")
add("flow", ["The program has four parts.",
 "Part one, the guided denoiser.",
 "Part two, training with hidden labels.",
 "Part three, guided generation.",
 "And part four reads prompts, draws them, and checks them."],
 ch="The plan", head="The plan", steps=["1 Guided\ndenoiser", "2 Train with\nhidden labels", "3 Guidance", "4 Prompts\nand checks"], note="One program, from words to digits", at=[1, 2, 3, 4, 4])
code("Part 1: the guided denoiser", ["Part one. On top of Unit 4's data, schedule and noisy function, the denoiser gets a label table with eleven rows,",
 "and adds the label's vector in the forward pass."],
 MODEL, [], [{"hl": [4]}, {"hl": [10, 11, 12, 13]}], ch="Part 1: the guided denoiser", pre=IMP[:3] + ["T = 100"], maxh=6.3, y=-0.65)
code("Part 2: train", ["Part two. Training, with one label in ten hidden at random,",
 "and the weights saved at the end."],
 TRAIN, [], [{"hl": [10, 11, 12]}, {"hl": [20]}], ch="Part 2: train", run=False, maxh=6.3, y=-0.65)
code("Part 3: guidance", ["Part three. Generate asks the network twice at each step,",
 "and combines the answers with the guidance scale w."],
 GEN, [], [{"hl": [10, 11]}, {"hl": [12]}], ch="Part 3: guidance", pre=D0 + SCHED + NOISY + MODEL + LOADNET + GUESS, maxh=6.3, y=-0.65)
code("Part 4: prompts and checks", ["Part four. Read ten prompts, one for each digit,",
 "generate them with guidance two,",
 "and check them with the judge.",
 "One point zero. Ten prompts, ten digits, every one drawn as asked, from pure static."],
 ["prompts = [f\"draw a {w}\" for w in WORDS]", "labels = [read_prompt(p) for p in prompts]", "f = generate(labels, w=2.0)", 'print("asked:", asked(f, labels))'],
 ["asked: 1.0"], [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [3], "out": 1}], ch="Part 4: prompts and checks", pre=BASE + MEAS + PROMPT)
add("bullets", ["Let's step back and see how far the course has come.",
 "Unit 1: generators that counted pixels. Units 2 and 3: networks that compress and draw. Unit 4: a diffusion model that turns static into digits. And now, Unit 5: one that draws what you ask for.",
 "Every piece of this program is a scaled-down copy of a piece of a real text-to-image system: a noise schedule, a denoiser that knows the step and the condition, hidden labels during training, guidance, and a reader for prompts.",
 "What the big systems add is scale, and a few engineering tricks. The ideas, you now know."],
 ch="How far we've come", head="How far we've come",
 items=["Unit 1: counting pixels", "Units 2 and 3: compress and draw", "Unit 4: static to digits", "Unit 5: draw what you ask for"])
add("table", ["Let's collect the whole unit in one table.",
 "Conditioning gives the denoiser a label, added in like the step number.",
 "Training hides the label one time in ten, so one network learns both with and without.",
 "Classifier-free guidance pushes from the unlabelled answer towards the labelled one, with a strength w, trading variety for accuracy.",
 "And prompts become conditions through a text encoder, or, in our toy, a word list."],
 ch="The unit in one table", head="The unit in one table", cols=["Idea", "In one line"], widths=[4.0, 8.4],
 rows=[["Conditioning", "A label table, added like the step"], ["Training", "Hide the label 1 time in 10"], ["Guidance", "e_u + w x (e_c - e_u)"], ["Prompts", "Text encoder (toy: a word list)"]])
practice("Could the same guided diffusion idea\ngenerate a sound from the prompt\n'a dog barking'?",
 "Yes: denoise a list of sound samples,\nconditioned on the prompt. Unit 6.",
 ["One last question.", "Could the same guided diffusion idea generate a sound from the prompt, a dog barking?", "Pause and think.",
  "Yes. A sound is a list of numbers, and the same loop can denoise it, guided by a prompt.", "That's where we go next, in Unit 6."], a_at=3)
add("outro", ["That's Unit 5. You've given the denoiser a label, trained it with hidden labels, used classifier-free guidance, and turned typed prompts into digits.",
 "If this helped, subscribe to Sigma AI Academy.",
 "In Unit 6, we leave images behind and generate sound: how audio becomes numbers, and how to make new sounds from them."], next="Next: Unit 6, Generating Audio")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
