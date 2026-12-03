from gen_common import COURSE, UNITS, helpers, verify, run, px
import torch as _t; _t.set_num_threads(1)
META = dict(
 slug="gen_u7", course=COURSE, unit_no=7, unit="Generating Video", units=UNITS,
 title="How AI Makes Video: Frames, Motion and Video Diffusion in PyTorch | Generative AI Unit 7",
 summary="How do AI video generators make clips where things move smoothly instead of flickering? In Unit 7 of the Generative AI course you build tiny video generators yourself, on clips of handwritten digits moving down the screen. You learn that a video is just a stack of frames, see why making each frame on its own gives a flickering mess, then fix it two ways: a keyframe plus a learned motion model, and a diffusion model that denoises the whole clip at once. You measure every method for consistency and flicker, and finish with how real video models work, what they cost, and how to use them responsibly. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program. Every program shown has been run, and the output on screen is its real output.",
 prev="Generative AI, Unit 6: Generating Audio", next="Generative AI, Unit 8: A Complete Generative AI Project",
 tags="AI video generation, how AI makes video, video diffusion, text to video, temporal consistency, flicker, keyframe, frame interpolation, deepfakes, generative AI, diffusion model, PyTorch, Python, Sigma AI Academy",
 hashtags="#GenerativeAI #AIVideo #PyTorch",
 thumb=("GENERATIVE AI  ·  UNIT 7", "AI MAKES", "VIDEO", "generating video"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)

IMP = ["import numpy as np", "import torch", "import torch.nn as nn", "from sklearn.datasets import load_digits", "import sklearn.model_selection as ms"]
LOAD = ["d = load_digits()", "X, y = d.data / 8 - 1, d.target"]
SPLIT = ["Xtr, Xte, ytr, yte = ms.train_test_split(", "    X, y, test_size=0.25, random_state=0,", "    stratify=y)"]
D0 = IMP + LOAD + SPLIT
CLIP = ["F, H, W = 4, 11, 8", "def place(frames):", "    v = -np.ones((F, H, W))", "    for f in range(F):", "        img = frames[f].reshape(8, 8)", "        v[f, f:f + 8] = img", "    return v",
        "def clip(img):", "    return place([img] * F)"]
CTR = ["Ctr = np.stack([clip(v) for v in Xtr])", "Ctr = torch.tensor(Ctr, dtype=torch.float32)"]
SCHED = ["T = 100", "beta = torch.linspace(1e-4, 0.1, T)", "alpha = 1 - beta", "abar = torch.cumprod(alpha, 0)"]
NOISY = ["def noisy(x0, t, e):", "    ab = abar[t].reshape(-1, 1)", "    keep = ab.sqrt() * x0", "    return keep + (1 - ab).sqrt() * e"]
MODEL = ["class Denoiser(nn.Module):", "    def __init__(self, D=64, h=256):", "        super().__init__()", "        self.time = nn.Embedding(T, h)", "        self.inp = nn.Linear(D, h)", "        self.mid = nn.Sequential(",
         "            nn.SiLU(), nn.Linear(h, h),", "            nn.SiLU(), nn.Linear(h, h),", "            nn.SiLU(), nn.Linear(h, D))", "    def forward(self, x, t):", "        h = self.inp(x) + self.time(t)", "        return self.mid(h)"]
GUESS = ["def clean_guess(x, e, t):", "    ab = abar[t]", "    x0 = (x - (1 - ab).sqrt() * e) / ab.sqrt()", "    x0 = x0.clamp(-1, 1)", "    e = (x - ab.sqrt() * x0) / (1 - ab).sqrt()", "    return x0, e"]
GEN = ["def generate(net, n, D, steps=20, seed=1):", "    torch.manual_seed(seed)", "    x = torch.randn(n, D)", "    ts = list(range(T - 1, -1, -(T // steps)))", "    with torch.no_grad():", "        for i, t in enumerate(ts):",
       "            e = net(x, torch.full((n,), t))", "            x0, e = clean_guess(x, e, t)", "            if i + 1 == len(ts):", "                return ((x0 + 1) / 2).numpy()", "            x = noisy(x0, ts[i + 1], e)"]
IMG = ["img = Denoiser()", 'img.load_state_dict(torch.load("denoiser.pt"))']
MEAS = ["import sklearn.linear_model as lm", "judge = lm.LogisticRegression(max_iter=2000)", "judge.fit((Xtr + 1) / 2, ytr)", "def crops(v):", "    c = [v[:, f, f:f + 8].reshape(len(v), 64)", "         for f in range(F)]", "    return np.stack(c, 1)",
        "def same(c):", "    p = [judge.predict(c[:, f])", "         for f in range(F)]", "    p = np.stack(p, 1)", "    return (p == p[:, :1]).all(1).mean()", "def flicker(c):", "    d = np.abs(np.diff(c, axis=1))", "    return round(d.mean(), 3)",
        "def conf(c):", "    p = judge.predict_proba(c[:, 0])", "    return round(p.max(1).mean(), 2)"]
MV = ["mv = nn.Sequential(", "    nn.Linear(H * W, 256), nn.ReLU(),", "    nn.Linear(256, H * W))"]
TRAINMV = ["A = Ctr[:, :-1].reshape(-1, H * W)", "B = Ctr[:, 1:].reshape(-1, H * W)", "torch.manual_seed(0)"] + MV + ["opt = torch.optim.Adam(mv.parameters(),", "                       lr=0.003)", "for step in range(1500):",
           "    loss = ((mv(A) - B) ** 2).mean()", "    opt.zero_grad()", "    loss.backward()", "    opt.step()", "    if step % 500 == 0:", "        print(step, round(loss.item(), 4))", 'torch.save(mv.state_dict(), "motion.pt")']
LOADMV = MV + ['mv.load_state_dict(torch.load("motion.pt"))']
ANIM = ["def animate(key):", "    fr = -torch.ones(len(key), H, W)", "    fr[:, :8] = key.reshape(-1, 8, 8)", "    fr = [fr.reshape(len(key), H * W)]", "    with torch.no_grad():", "        for f in range(F - 1):",
        "            nxt = mv(fr[-1]).clamp(-1, 1)", "            fr.append(nxt)", "    v = (torch.stack(fr, 1) + 1) / 2", "    return v.reshape(-1, F, H, W).numpy()"]
VID = ["vid = Denoiser(D=F * H * W, h=512)", 'vid.load_state_dict(torch.load("clip.pt"))']
TRAINVID = ["import torch.optim.lr_scheduler as ls", "Cf = Ctr.reshape(len(Ctr), -1)", "torch.manual_seed(0)", "vid = Denoiser(D=F * H * W, h=512)", "opt = torch.optim.Adam(vid.parameters(),", "                       lr=0.002)", "sched = ls.CosineAnnealingLR(opt, 16000)",
            "for step in range(16000):", "    t = torch.randint(0, T, (len(Cf),))", "    e = torch.randn_like(Cf)", "    pred = vid(noisy(Cf, t, e), t)", "    loss = ((pred - e) ** 2).mean()", "    opt.zero_grad()", "    loss.backward()", "    opt.step()", "    sched.step()",
            "    if step % 4000 == 0:", "        print(step, round(loss.item(), 3))", 'torch.save(vid.state_dict(), "clip.pt")']
BASE = D0 + CLIP + CTR + SCHED + NOISY + MODEL + GUESS + GEN + MEAS
INDEP = ["g = generate(img, 4 * 100, 64)", "g = g.reshape(100, F, 64) * 2 - 1", "v = np.stack([place(k) for k in g])", "c = crops((v + 1) / 2)"]
MOTION = ["key = torch.tensor(generate(img, 100, 64))", "c = crops(animate(key * 2 - 1))"]
JOINT = ["j = generate(vid, 100, F * H * W)", "c = crops(j.reshape(-1, F, H, W))"]

# pictures, made by the same code
_g = run(BASE + IMG + LOADMV + ANIM + VID + ["g = generate(img, 4 * 100, 64)", "g = g.reshape(100, F, 64) * 2 - 1", "vi = (np.stack([place(k) for k in g[:3]]) + 1) / 2",
     "key = torch.tensor(generate(img, 100, 64))", "vm = animate(key[:3] * 2 - 1)", "vj = generate(vid, 100, F * H * W).reshape(-1, F, H, W)[:3]",
     "real = (clip(Xte[0]) + 1) / 2"])
def _fr(v): return [[float(x) for x in row] for row in v]
_vi = [[_fr(v[f]) for f in range(4)] for v in _g["vi"]]
_vm = [[_fr(v[f]) for f in range(4)] for v in _g["vm"]]
_vj = [[_fr(v[f]) for f in range(4)] for v in _g["vj"]]
_real = [_fr(_g["real"][f]) for f in range(4)]

# ---------------- Hook
add("pixels", ["Each row here is a tiny video, four frames long. Read it from left to right.",
 "The top row was made one frame at a time, by a good image generator. Every frame is a decent digit, but it's a different digit each time. Played as a video, it would flicker like crazy.",
 "The bottom row was made by a model that thinks about time. One digit, sliding smoothly down the screen.",
 "That difference is the whole challenge of AI video. In this video you'll build both kinds of generator in PyTorch, and measure exactly how much smoother the second one is."],
 ch="What you'll build", head="Frame by frame, or a real video", images=[dict(px=p) for p in _vi[0] + _vm[0]],
 vmax=1, groups=[[0, 1, 2, 3], [4, 5, 6, 7]], at=[1, 2], cell=0.26, gap=0.45, per_row=4, vgap=0.6)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Generative AI, Unit 7: generating video.",
 "First, you'll see that a video is just a stack of frames.",
 "Then you'll make each frame on its own, and watch it flicker.",
 "Next, you'll fix it with one keyframe and a learned motion model.",
 "Then you'll train a diffusion model that denoises the whole clip at once.",
 "And finally, you'll see how real video models work, and how to use them responsibly.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 7: Generating Video",
 topics=["1  A stack of frames", "2  Frame by frame", "3  Keyframe and motion", "4  Denoise the whole clip", "5  Real video models"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "A Stack of Frames", "video is images, plus time",
 ["Lesson 1. A stack of frames.", "Before we generate any video, let's see what a video really is, in numbers."], "Lesson 1: A stack of frames")
add("bullets", ["A video is a flip book.",
 "It's a list of still images, called frames, shown quickly one after another. Films use twenty-four frames per second, and phone videos often use thirty.",
 "Your eye can't follow images that fast, so the small changes from frame to frame look like smooth motion.",
 "So, to a computer, a video is just one more dimension: an image has height and width, and a video adds time. A colour video is four numbers deep: frames, height, width, and colour."],
 ch="A flip book", head="A video is a flip book",
 items=["A list of still frames", "24 or 30 frames per second", "Small changes look like motion", "Frames x height x width x colour"])
add("pixels", ["Here's the tiny video we'll use in this unit. It's one handwritten digit from our dataset, a zero, sliding down the screen.",
 "Each frame is eleven pixels tall and eight wide, so there's room to move. In each new frame, the digit is one pixel lower.",
 "Four frames, one pixel per frame. Small enough to train on a laptop, but it has everything that makes video hard: the same object, in a new place, every frame."],
 ch="Our tiny video", head="Our tiny video: a digit sliding down", images=[dict(px=p, label=f"frame {k}") for k, p in enumerate(_real)],
 vmax=1, groups=[[0, 1, 2, 3]], at=[0], cell=0.34, gap=0.55)
code("Making a clip", ["Here's how we make those clips. F, H and W are the number of frames, the height, and the width: four, eleven, and eight.",
 "The place function takes a list of four eight by eight images. It starts with a blank clip, all minus one, which is black,",
 "and pastes frame f's image starting at row f. So each frame sits one row lower than the last.",
 "And clip makes the simplest video: the same image, four times, sliding down.",
 "Let's make a clip from the first training digit, and print its shape and its size."],
 CLIP + ["c = clip(Xtr[0])", "print(c.shape, c.size)"],
 ["(4, 11, 8) 352"], [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3, 4, 5, 6]}, {"hl": [7, 8]}, {"hl": [9, 10], "out": 1}], ch="Making a clip", pre=D0)
add("bullets", ["Why does the digit need to move?",
 "Because a video where nothing changes is just a photo, repeated. The interesting part of video is how things change over time, and stay the same at the same time.",
 "The digit must stay the same digit, with the same shape and the same stroke, in every frame. But its position must change, smoothly, by the right amount.",
 "Those two demands together are called temporal consistency. It's the single hardest thing in AI video, and it's what we'll measure all through this unit."],
 ch="Same, but moving", head="Same, but moving",
 items=["Nothing moving: just a photo", "The digit must stay the same digit", "Its position must change smoothly", "Together: temporal consistency"])
worked(1, "how many numbers in a video?", "Count the numbers in our tiny clip.\nThen count them in 5 seconds of\n512 x 512 colour video at 24 frames\nper second.", "numbers = frames x height x width x colours",
 ["Let's work through an example. How many numbers does a video hold?",
  "Multiply the frames, the height, the width, and the number of colour channels."])
add("table", ["Step by step.",
 "Our tiny clip: four frames, eleven by eight, one grey channel. Four times eighty-eight is three hundred and fifty-two numbers, just as our code printed.",
 "One digit image, for comparison, is sixty-four numbers. The clip is five and a half times bigger.",
 "Now a real clip. Five seconds at twenty-four frames per second is one hundred and twenty frames.",
 "Each frame is five hundred and twelve by five hundred and twelve, with three colours: about seven hundred and eighty-six thousand numbers.",
 "Times one hundred and twenty frames: about ninety-four million numbers. For five seconds."],
 ch="Step by step", head="Step by step: how many numbers?", cols=["What", "Calculation", "Numbers"], widths=[3.6, 5.4, 3.2],
 rows=[["Our clip", "4 x 11 x 8 x 1", "352"], ["One digit", "8 x 8", "64"], ["Real frames", "5 s x 24 fps", "120"], ["Real frame", "512 x 512 x 3", "786,432"], ["Real clip", "120 x 786,432", "94 million"]])
tips(["Result: our clip has 352 numbers", "Tip: video grows with every frame you add", "Tip: real models shrink video before working"],
 ["The result: our clip has three hundred and fifty-two numbers, and a short real clip has about ninety-four million.",
  "A tip. Video size grows with every frame you add, so doubling the length doubles the work. That's why most AI videos are only a few seconds long.",
  "And because ninety-four million numbers is far too many, real video models first squeeze each clip into a much smaller code, just like the autoencoders of Unit 2, and do their work there. We'll come back to that in Lesson 5."])
practice("A clip is 10 frames of 32 x 32 grey\npixels. How many numbers is it?",
 "10 x 32 x 32 = 10,240 numbers.",
 ["Your turn.", "A clip is ten frames of thirty-two by thirty-two grey pixels. How many numbers is it?", "Pause and think.",
  "Ten times thirty-two times thirty-two.", "That's ten thousand, two hundred and forty numbers."], a_at=3)

# ---------------- Lesson 2
section(2, "Frame by Frame", "the obvious idea, and why it flickers",
 ["Lesson 2. Frame by frame.", "We already have a good image generator, from Unit 4. So the obvious idea is to use it once for every frame."], "Lesson 2: Frame by frame")
add("flow", ["Here's the plan.",
 "Take the diffusion model from Unit 4, which turns random static into a new digit.",
 "Run it four times, with different random static each time,",
 "and place the four images in a clip, one row lower each frame.",
 "Each frame is made with no idea what the other frames look like. Let's see what that does."],
 ch="The obvious plan", head="The obvious plan", steps=["Unit 4\ngenerator", "Run it\n4 times", "Place in\na clip"], note="Each frame is made without seeing the others", at=[1, 1, 2, 3])
code("The Unit 4 generator", ["Here's the generator from Unit 4, with one change. The denoiser now takes D, the number of values it works on. For a digit, that's sixty-four.",
 "That's the only change, so we can load the weights we trained in Unit 4, unchanged.",
 "And generate now takes the network and D, so the same function will work for whole clips later.",
 "It's the same twenty-step sampling loop: start from static, guess the clean image, re-noise a little less, and repeat."],
 MODEL + IMG + GEN, [], [{"hl": [1, 4, 8]}, {"hl": [12, 13]}, {"hl": [14]}, {"hl": [16, 17, 18, 19, 20, 21, 22, 23, 24]}], ch="The Unit 4 generator", pre=D0 + SCHED + NOISY + GUESS, maxh=6.3, y=-0.65)
code("Measuring a video", ["Now we need ways to measure a video. First, a judge: the same digit classifier we've used all course.",
 "Crops cuts the eight by eight digit out of each frame, following it down one row at a time.",
 "Same asks the judge to read every frame, and returns the share of clips where all four frames show the same digit. One means perfectly consistent.",
 "Flicker is the average change in each pixel from one frame to the next, after following the motion. A perfect video has a flicker of zero.",
 "And conf is the judge's confidence on the first frame, to check the frames still look like real digits."],
 MEAS, [], [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5, 6]}, {"hl": [7, 8, 9, 10, 11]}, {"hl": [12, 13, 14]}, {"hl": [15, 16, 17]}], ch="Measuring a video", pre=D0 + ["F = 4"], maxh=6.3, y=-0.65)
code("Frame by frame", ["Let's try it. Generate four hundred digits, and reshape them into one hundred clips of four frames.",
 "Place each set of four into a clip, and cut out the crops.",
 "Then print our three measures.",
 "The same score is zero. In not one of the hundred clips did all four frames show the same digit. The flicker is zero point two one, and each frame on its own is a decent digit, with a confidence of zero point seven one."],
 INDEP + ["print(same(c), flicker(c), conf(c))"],
 ["0.0 0.211 0.71"], [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [4], "out": 1}], ch="Frame by frame", pre=BASE + IMG)
worked(2, "read a flickering clip", "Ask the judge to read each frame of\nfour frame-by-frame clips. How often\ndoes the digit change?", "a good video: the same digit in every frame",
 ["Let's work through an example. What does the judge see in a frame-by-frame clip?",
  "We'll read four clips, frame by frame, and count how often the digit changes."])
add("pixels", ["Here are three of those clips. Each row is one video.",
 "Look along any row. The digit is a different one in almost every frame. The first row turns from one digit into another, then another. Played at twenty-four frames per second, it would be a blur of changing shapes."],
 ch="Three flickering clips", head="Three clips, made frame by frame", images=[dict(px=p) for v in _vi for p in v],
 vmax=1, groups=[[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]], at=[0], cell=0.2, gap=0.4, per_row=4, vgap=0.35)
code("Read the frames", ["Let's ask the judge to read the first four clips, frame by frame.",
 "Each row is one clip, and each number is the digit the judge sees in one frame.",
 "The first clip reads three, six, nine, four. Four frames, four different digits. Every clip changes digit at least once, and most change at every frame."],
 ["p = [judge.predict(c[:4, f])", "     for f in range(F)]", "print(np.stack(p, 1))"],
 ["[[3 6 9 4]", " [8 9 8 3]", " [0 9 8 9]", " [2 1 8 1]]"], [{"hl": [0, 1]}, {"hl": [2], "out": 4}, {"hl": [2], "out": 4}], ch="Read the frames", pre=BASE + IMG + INDEP)
tips(["Result: 0 of 100 clips stay the same digit", "Tip: good frames do not make a good video", "Tip: each frame must know about the others"],
 ["The result: not one clip in a hundred kept the same digit, even though every frame was a good image.",
  "A tip. Good frames don't make a good video. Early AI video tools had exactly this problem: faces and objects that changed a little in every frame, a shimmering effect people called flicker.",
  "The cure is that each frame must know about the others. In the next two lessons, you'll see two ways to give it that knowledge."])
practice("Would using the same random seed for\nevery frame fix the flicker? What\nwould you get?",
 "No flicker, but no motion either: four\ncopies of one image, a still photo.",
 ["Your turn.", "Would using the same random seed for every frame fix the flicker? What would you get?", "Pause and think.",
  "The same seed gives the same digit every time, so there's no flicker.", "But there's no motion either. You'd get four copies of one image: a still photo, not a video."], a_at=3)

# ---------------- Lesson 3
section(3, "Keyframe and Motion", "draw one frame, then learn how things move",
 ["Lesson 3. Keyframe and motion.", "Animators have used this trick for a hundred years: draw the important frame first, then work out the motion."], "Lesson 3: Keyframe and motion")
add("flow", ["The idea has two parts.",
 "First, make one good frame, called the keyframe. Our Unit 4 generator can do that.",
 "Then a second model, the motion model, looks at a frame and predicts the next one.",
 "Feed its answer back in, and it predicts the frame after that, and so on, one frame at a time.",
 "Because every new frame is built from the one before, the digit can't suddenly change. Many real tools work this way: they turn one image into a video."],
 ch="The plan", head="Keyframe, then motion", steps=["Keyframe\n(Unit 4)", "Motion model:\nnext frame", "Repeat for\neach frame"], note="Each frame is built from the one before", at=[1, 1, 2, 3])
code("Train the motion model", ["Here's the motion model. First the training pairs. A is every frame except the last, and B is the frame that comes right after it.",
 "The model is small: eighty-eight pixels in, two hundred and fifty-six hidden values, and eighty-eight pixels out. A whole frame in, the next frame out.",
 "We train it to make its prediction match the real next frame, with the squared error, for fifteen hundred steps.",
 "The error falls from zero point eight to almost nothing. Moving a digit down one row is an easy rule to learn.",
 "And we save the weights."],
 TRAINMV, ["0 0.8336", "500 0.0005", "1000 0.0002"], [{"hl": [0, 1]}, {"hl": [3, 4, 5]}, {"hl": [6, 7, 8, 9, 10, 11, 12]}, {"hl": [13, 14], "out": 3}, {"hl": [15]}], ch="Train the motion model", pre=D0 + CLIP + CTR, maxh=6.3, y=-0.65)
code("Animate a keyframe", ["Now we animate. The keyframe goes at the top of a blank frame, the same place as frame zero of a real clip.",
 "Then, three times, the motion model predicts the next frame from the last one, and we clamp it into range.",
 "Finally we stack the frames into a clip, and scale it from zero to one."],
 ANIM, [], [{"hl": [1, 2, 3]}, {"hl": [4, 5, 6, 7]}, {"hl": [8, 9]}], ch="Animate a keyframe", pre=D0 + CLIP + LOADMV, maxh=6.3, y=-0.65)
worked(3, "measure the animated clips", "Make 100 keyframes with the Unit 4\ngenerator, animate each one, and\nmeasure same, flicker and confidence.", "compare with frame by frame: 0.0, 0.211, 0.71",
 ["Let's work through an example. How good are the animated clips?",
  "We'll make a hundred keyframes, animate them, and use the same three measures as in Lesson 2."])
code("Measure", ["One hundred keyframes from the Unit 4 generator, scaled to minus one to one, and animated.",
 "Then our three measures.",
 "Same is one: every clip keeps its digit in all four frames. Flicker drops from zero point two one to zero point zero zero three. And confidence stays at zero point seven one, because the keyframes are just as good as before."],
 MOTION + ["print(same(c), flicker(c), conf(c))"],
 ["1.0 0.003 0.71"], [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [2], "out": 1}], ch="Measure", pre=BASE + IMG + LOADMV + ANIM)
add("pixels", ["Here are three animated clips. A keyframe on the left, and the motion model's frames after it.",
 "Look along each row. One digit, sliding smoothly down, one pixel per frame. This is a video."],
 ch="Three animated clips", head="Three clips: keyframe plus motion", images=[dict(px=p) for v in _vm for p in v],
 vmax=1, groups=[[0, 4, 8], [1, 2, 3, 5, 6, 7, 9, 10, 11]], at=[0, 1], cell=0.2, gap=0.4, per_row=4, vgap=0.35)
add("table", ["Step by step, side by side.",
 "Same: from zero clips out of a hundred, to all one hundred.",
 "Flicker: from zero point two one, to zero point zero zero three. About seventy times smoother.",
 "And confidence: zero point seven one in both, because both use the same image generator for their frames."],
 ch="Step by step", head="Step by step: frame by frame vs keyframe", cols=["Measure", "Frame by frame", "Keyframe + motion"], widths=[3.4, 4.4, 4.6],
 rows=[["Same digit", "0.0", "1.0"], ["Flicker", "0.211", "0.003"], ["Confidence", "0.71", "0.71"]])
tips(["Result: same 1.0, flicker 0.003", "Tip: errors build up over long videos", "Tip: it only knows motion it has seen"],
 ["The result: a perfect same score, and almost no flicker.",
  "A tip. Each frame is built from the last, so any small error is copied forward, and grows. Over hundreds of frames, videos made this way slowly drift and melt. Real tools fix the keyframes at both ends, or add new ones along the way.",
  "And the motion model only knows the motion it was trained on. Ours knows exactly one move: down by one pixel. To show a digit turning, or growing, you'd need clips of that, too."])
practice("Your motion model is used for 100\nframes instead of 3. What might go\nwrong, and why?",
 "Small errors are copied forward and\ngrow: the digit slowly smears.",
 ["Your turn.", "Your motion model is used for a hundred frames instead of three. What might go wrong, and why?", "Pause and think.",
  "Each frame is predicted from the last one, including its small errors.", "So the errors are copied forward and grow, and the digit slowly smears. In our clip it would also slide off the bottom of the frame."], a_at=3)

# ---------------- Lesson 4
section(4, "Denoise the Whole Clip", "one diffusion model, all frames at once",
 ["Lesson 4. Denoise the whole clip.", "This is how most modern video generators work: not frame by frame, but the whole clip at once."], "Lesson 4: Denoise the whole clip")
add("compare", ["Here's the difference from Lesson 3.",
 "Keyframe and motion works in order: first frame, then the next, then the next. Each frame only sees the ones before it.",
 "Video diffusion treats the whole clip as one big image. It starts with static in every frame, and removes the noise from all of them together, so every frame can agree with every other frame, before and after.",
 "And because it's a diffusion model, it doesn't just copy one learned move. It can invent a whole new clip from pure static."],
 ch="In order, or all at once", head="In order, or all at once",
 left=dict(title="Keyframe + motion", items=["One frame at a time", "Sees only the past", "Errors build up"], color="#4cc9f0"),
 right=dict(title="Video diffusion", items=["All frames at once", "Every frame sees every other", "A whole new clip from static"], color="#ffd166"))
code("Train the video model", ["The code is almost exactly Unit 4. First, flatten each clip into one long row of three hundred and fifty-two values.",
 "The denoiser is our Denoiser class, with D set to the whole clip, and a wider hidden layer of five hundred and twelve, because the job is bigger.",
 "The training loop is unchanged: a random step, random noise, predict the noise, minimise the squared error.",
 "Sixteen thousand steps, twice as many as for single digits. It takes about twenty minutes on one laptop core, so we've saved the weights for you."],
 TRAINVID, [], [{"hl": [1]}, {"hl": [3]}, {"hl": [7, 8, 9, 10, 11, 12, 13, 14, 15]}, {"hl": [16, 17, 18]}], ch="Train the video model", run=False, maxh=6.3, y=-0.65)
code("Generate clips", ["To generate, we load the weights,",
 "and call the same generate function, with D set to the whole clip.",
 "Reshape each long row back into four frames, and measure.",
 "Same is zero point six two: in sixty-two clips out of a hundred, the judge reads one digit in all four frames, up from zero. Flicker halves, to zero point one. And confidence is zero point six four, a little lower, because the network now has to draw four frames at once."],
 VID + JOINT + ["print(same(c), flicker(c), conf(c))"],
 ["0.62 0.104 0.64"], [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3, 4]}, {"hl": [4], "out": 1}], ch="Generate clips", pre=BASE)
worked(4, "compare all three methods", "Put frame by frame, keyframe plus\nmotion, and video diffusion side by\nside on our three measures.", "same: higher is better; flicker: lower is better",
 ["Let's work through an example. How do all three methods compare?",
  "Same, where higher is better, flicker, where lower is better, and confidence."])
add("pixels", ["Here are three clips from the video diffusion model, each made from pure static, all four frames at once.",
 "Follow each row. The digit moves down, about one pixel per frame, and mostly keeps its shape, even though nobody told the model how things move. It learned that from the clips. But the strokes are a little blurry, and they wobble from frame to frame."],
 ch="Three diffusion clips", head="Three clips from video diffusion", images=[dict(px=p) for v in _vj for p in v],
 vmax=1, groups=[[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]], at=[0], cell=0.2, gap=0.4, per_row=4, vgap=0.35)
add("table", ["Step by step.",
 "Frame by frame: good frames, but zero consistency, and the most flicker.",
 "Video diffusion: sixty-two clips in a hundred stay the same digit, and the flicker is cut in half. That is from pure static, with no keyframe and no motion rule.",
 "Keyframe plus motion: the most consistent of all, on our simple task, because the motion is one easy rule.",
 "So the simple keyframe method wins on our tiny task. But real video has motion no simple rule can describe: people walking, water, a camera turning. That's where video diffusion wins, and why almost every modern video model uses it."],
 ch="Step by step", head="Step by step: three ways to make video", cols=["Method", "Same", "Flicker", "Conf"], widths=[4.6, 2.4, 2.6, 2.4],
 rows=[["Frame by frame", "0.0", "0.211", "0.71"], ["Video diffusion", "0.62", "0.104", "0.64"], ["Keyframe + motion", "1.0", "0.003", "0.71"]])
tips(["Result: same 0.62, flicker halved", "Tip: bigger clips need much bigger models", "Tip: real systems combine both ideas"],
 ["The result: video diffusion, from pure static, keeps the digit in sixty-two clips out of a hundred, and halves the flicker of frame by frame.",
  "A tip. Our video model is a plain network that must learn, from scratch, that frame two is frame one moved down. Real video models build that in, with layers that compare each frame to the others. We'll see them in Lesson 5.",
  "And real systems often combine both ideas: video diffusion to make a short clip, keyframes to control where it starts or ends, and extra models to fill in the frames between."])
practice("Why can video diffusion make a new\nkind of motion, but our motion model\ncan't?",
 "It learns whole clips from static, so\nit can sample new ones. Ours copies\none learned move.",
 ["Your turn.", "Why can video diffusion make a new kind of motion, but our motion model can't?", "Pause and think.",
  "Video diffusion learns what whole clips look like, so it can sample brand-new clips from static, motion and all.", "Our motion model learned one fixed rule, move down one pixel, and it applies that rule every time."], a_at=3)

# ---------------- Lesson 5
section(5, "Real Video Models", "how they work, what they cost, and using them well",
 ["Lesson 5. Real video models.", "Let's connect our tiny models to the video generators you've seen online."], "Lesson 5: Real video models")
add("flow", ["A typical text to video model has four stages.",
 "First, an autoencoder squeezes the video into a much smaller code, both in space and in time. The ninety-four million numbers become maybe a few hundred thousand.",
 "Then a diffusion model denoises that whole code at once, guided by your prompt, just like Units 4 and 5.",
 "Then the decoder turns the code back into full-size frames.",
 "And often, extra models raise the resolution, and fill in frames between, to make the video smoother and longer."],
 ch="Inside a video generator", head="Inside a video generator", steps=["Squeeze\n(autoencoder)", "Denoise the\nclip code", "Decode to\nframes", "Upscale and\nfill frames"], note="Units 2, 4 and 5, working together", at=[1, 1, 2, 3, 4])
add("bullets", ["How do real models make frames agree with each other?",
 "With a layer called temporal attention. For every spot in a frame, it looks at the same spot in all the other frames, and lets them share information. It's the same attention you met in the language models course, pointed along time.",
 "Most models alternate. One layer looks across space, inside each frame, and the next looks across time, between frames.",
 "That's exactly the knowledge our Lesson 2 generator was missing: what the other frames look like."],
 ch="Temporal attention", head="Temporal attention: frames talk to each other",
 items=["Each spot looks at the same spot in other frames", "Same attention as in language models", "Alternate: across space, then across time", "What frame by frame was missing"])
add("bullets", ["Video generation is expensive.",
 "Every extra second means more frames, and every frame is a full image. Making one short clip can take many times the computing work of making a single picture.",
 "That's why clips are often five to ten seconds, why longer videos are stitched together from pieces, and why many services charge per second of video.",
 "When you use these tools, plan short shots and edit them together, just as film makers do."],
 ch="The cost of video", head="The cost of video",
 items=["Every second adds many full frames", "One clip: many times one image's work", "Clips are short; long videos are stitched", "Plan short shots, then edit"])
add("bullets", ["Finally, responsibility. Realistic video can be used to deceive.",
 "A deepfake is a video that makes a real person appear to say or do something they never did. They've been used for fraud, harassment and false news.",
 "So, a few rules. Never make realistic video of a real person without their permission. Label AI video clearly as AI. And be careful what you believe: check surprising clips against trusted sources.",
 "Many tools now add hidden watermarks to the videos they make, so that others can detect them. Never try to remove them."],
 ch="Using video AI responsibly", head="Using video AI responsibly",
 items=["Deepfakes: real people, fake actions", "Never use a real person without consent", "Label AI video; check surprising clips", "Keep watermarks; never remove them"])
worked(5, "plan a video model's budget", "A model makes 5 s clips at 24 fps.\nYou need a 60 s video. How many clips,\nand how many frames in total?", "clips = total length / clip length",
 ["Let's work through an example. How do you plan a longer video?",
  "Divide the total length by the clip length, then count the frames."])
add("table", ["Step by step.",
 "Sixty seconds, in five second clips: twelve clips.",
 "Each clip has five times twenty-four: one hundred and twenty frames.",
 "Twelve clips times one hundred and twenty frames: one thousand, four hundred and forty frames, each one a full image.",
 "And the twelve clips must agree with each other where they join. A common trick: use the last frame of each clip as the keyframe for the next, just like our Lesson 3 model."],
 ch="Step by step", head="Step by step: a 60-second video", cols=["Question", "Calculation", "Answer"], widths=[4.0, 4.6, 3.6],
 rows=[["Clips", "60 / 5", "12"], ["Frames per clip", "5 x 24", "120"], ["Total frames", "12 x 120", "1,440"], ["Joining clips", "last frame -> next keyframe", "smooth cuts"]])
mistakes(["Judging a video by single frames", "Long rollouts without fresh keyframes", "Realistic video of real people"],
 ["Three common mistakes.",
  "Judging a video by its single frames. Every frame can be perfect while the video flickers. Always measure, and watch, the frames together.",
  "Running a frame-by-frame model for a long time with no fresh keyframes. The errors build up, and the video drifts.",
  "And making realistic video of a real person, without their permission. Don't."])
practice("A tool makes 4 s clips. How many do\nyou need for a 30 s ad, and how do\nyou keep the joins smooth?",
 "30 / 4 = 7.5, so 8 clips. Use each\nclip's last frame as the next keyframe.",
 ["Your turn.", "A tool makes four second clips. How many do you need for a thirty second ad, and how do you keep the joins smooth?", "Pause and think.",
  "Thirty divided by four is seven and a half, so you need eight clips.", "And to keep the joins smooth, use each clip's last frame as the keyframe for the next one."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 7 together.", "Here is the whole unit as one program: the clips, the generators, the motion model, the video model, and a fair comparison of all three."],
 ch="Putting it all together: the complete program", tag="Putting it all together", color="#ffd166", title="Three Video Generators, Compared", sub="frame by frame, keyframe + motion, video diffusion")
add("flow", ["The program has four parts.",
 "Part one, the data, the clips and the measures.",
 "Part two, the diffusion code from Unit 4, now for any size.",
 "Part three, the three generators, with their saved weights.",
 "And part four makes one hundred clips with each method, and prints a results table."],
 ch="The plan", head="The plan", steps=["1 Clips and\nmeasures", "2 Diffusion\ncode", "3 Three\ngenerators", "4 Compare"], note="One program, three ways to make video", at=[1, 2, 3, 4, 4])
code("Part 1: clips and measures", ["Part one. Load the digits and split them. Make sliding clips with place and clip,",
 "and set up the judge, the crops, and our three measures: same, flicker and confidence."],
 CLIP + CTR + MEAS, [], [{"hl": list(range(11))}, {"hl": list(range(11, 29))}], ch="Part 1: clips and measures", pre=D0, maxh=6.3, y=-0.65)
code("Part 2: diffusion code", ["Part two. The noise schedule and jump formula,",
 "the denoiser, for any size D,",
 "and the clean guess and twenty-step generate function."],
 SCHED + NOISY + MODEL + GUESS + GEN, [], [{"hl": list(range(8))}, {"hl": list(range(8, 20))}, {"hl": list(range(20, 37))}], ch="Part 2: diffusion code", pre=IMP, maxh=6.3, y=-0.65)
code("Part 3: three generators", ["Part three. Load the three trained models: the image denoiser from Unit 4, the motion model, and the video denoiser.",
 "And the animate function, which turns a keyframe into a clip."],
 IMG + LOADMV + VID + ANIM, [], [{"hl": list(range(8))}, {"hl": list(range(8, 18))}], ch="Part 3: three generators", pre=BASE, maxh=6.3, y=-0.65)
CAP = (["def by_frame():"] + ["    " + l for l in INDEP] + ["    return c", "def by_key():"] + ["    " + l for l in MOTION]
       + ["    return c", "def by_clip():"] + ["    " + l for l in JOINT] + ["    return c", "for fn in (by_frame, by_key, by_clip):", "    c = fn()", "    print(fn.__name__, same(c),", "          flicker(c), conf(c))"])
code("Part 4: compare", ["Part four. One function per method, each making one hundred clips with the code from the lessons,",
 "then a loop that prints one line per method: its name, same, flicker and confidence.",
 "Frame by frame: zero consistency. Keyframe plus motion: perfect on our simple slide. And video diffusion in between, at zero point six two, from pure static. The same results as in the lessons, in one program."],
 CAP, ["by_frame 0.0 0.211 0.71", "by_key 1.0 0.003 0.71", "by_clip 0.62 0.104 0.64"], [{"hl": list(range(14))}, {"hl": [14, 15, 16, 17]}, {"hl": [16, 17], "out": 3}], ch="Part 4: compare", pre=BASE + IMG + LOADMV + VID + ANIM, maxh=6.3, y=-0.65)
add("table", ["Let's collect the whole unit in one table.",
 "A video is a stack of frames, and its size grows with every frame.",
 "Making each frame on its own gives good frames, but a flickering video.",
 "A keyframe plus a motion model is smooth, but only knows the motion it was taught, and its errors build up.",
 "And video diffusion denoises every frame together, which is how most real video generators work, with temporal attention to help the frames agree."],
 ch="The unit in one table", head="The unit in one table", cols=["Idea", "In one line"], widths=[4.0, 8.4],
 rows=[["Video", "Frames x height x width x colour"], ["Frame by frame", "Good frames, flickering video"], ["Keyframe + motion", "Smooth, but errors build up"], ["Video diffusion", "All frames together, from static"]])
practice("You now know how to build image,\nsound and video generators. What does\na complete project need besides a model?",
 "Data, a plan, measures, a fair test,\nand a way to share it: Unit 8.",
 ["One last question.", "You now know how to build image, sound and video generators. What does a complete project need besides a model?", "Pause and think.",
  "Clean data, a clear plan, measures, a fair test against simple baselines, and a way to share the result.", "That's exactly what you'll do in Unit 8, the final unit: one complete generative AI project, from start to finish."], a_at=3)
add("outro", ["That's Unit 7. You've learned that a video is a stack of frames, seen why frame by frame flickers, and built two generators that keep a digit consistent while it moves.",
 "If this helped, subscribe to Sigma AI Academy.",
 "In Unit 8, the final unit, you'll build one complete generative AI project, from data to a finished, tested generator."], next="Next: Unit 8, A Complete Project")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
