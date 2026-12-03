from gen_common import COURSE, UNITS, helpers, verify, run, px
META = dict(
 slug="gen_u1", course=COURSE, unit_no=1, unit="What Is Generative AI?", units=UNITS,
 title="Generative AI, Unit 1: What Is Generative AI? Make Your First Images from Data",
 summary="What does it mean for a computer to create something new? In this first unit of the Generative AI course you learn the one idea behind every image, audio and video generator: learn how the data is spread out, then draw new samples from what you learned. You build three image generators yourself in Python, on a real dataset of handwritten digits: the average digit, a model of independent pixels, and a Gaussian model in which pixels work together. Then you measure them with three questions that every generator must answer: is the output recognisable, is it realistic, and is it new? Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program that builds and judges all three generators. Every program shown has been run, and the output on screen is its real output.",
 prev="Building AI Apps and Agents, Unit 8: A Complete AI Agent Project", next="Generative AI, Unit 2: Autoencoders: Compress and Rebuild",
 tags="generative AI, what is generative AI, generative models, how AI makes images, image generation, generative AI explained, generative AI for beginners, probability distribution, sampling, Gaussian model, covariance, handwritten digits, scikit-learn, numpy, Python, Sigma AI Academy",
 hashtags="#GenerativeAI #AI #Python",
 thumb=("GENERATIVE AI  ·  UNIT 1", "MAKE", "IMAGES", "your first generator"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)

IMP = ["import numpy as np", "from sklearn.datasets import load_digits", "import sklearn.model_selection as ms"]
LOAD = ["d = load_digits()", "X, y = d.data, d.target"]
SPLIT = ["Xtr, Xte, ytr, yte = ms.train_test_split(", "    X, y, test_size=0.25, random_state=0,", "    stratify=y)"]
D0 = IMP + LOAD + SPLIT
AVG = ["def average(k, n):", "    m = Xtr[ytr == k].mean(axis=0)", "    return np.tile(m, (n, 1))"]
IND = ["rng = np.random.default_rng(0)", "def independent(k, n):", "    A = Xtr[ytr == k]", "    m, s = A.mean(axis=0), A.std(axis=0)", "    x = rng.normal(m, s, size=(n, 64))", "    return np.clip(x, 0, 16).round()"]
GAU = ["def gaussian(k, n):", "    A = Xtr[ytr == k]", "    m = A.mean(axis=0)", "    C = np.cov(A, rowvar=False)", "    x = rng.multivariate_normal(m, C, size=n)", "    return np.clip(x, 0, 16).round()"]
GENS = AVG + IND + GAU
JUDGE = ["import sklearn.linear_model as lm", "judge = lm.LogisticRegression(max_iter=2000)", "judge.fit(Xtr, ytr)"]
REC = ["def recognised(gen, n=100):", "    hits = 0", "    for k in range(10):", "        guess = judge.predict(gen(k, n))", "        hits += (guess == k).sum()", "    return hits / (10 * n)"]
DET = ["import sklearn.ensemble as en", "def detect(fake, real):", "    Z = np.vstack([real, fake])", "    t = [0] * len(real) + [1] * len(fake)", "    f = en.RandomForestClassifier(", "        n_estimators=200, random_state=0)", "    s = ms.cross_val_score(f, Z, t, cv=5)", "    return round(s.mean(), 2)"]
NEW = ["import sklearn.neighbors as nb", "near = nb.NearestNeighbors(n_neighbors=1)", "near.fit(Xtr)", "def distance(imgs):", "    dist, _ = near.kneighbors(imgs)", "    return round(dist.mean(), 1)"]
MEAS = JUDGE + REC + DET + NEW

# real images for the pixel slides, made by the same code
_g = run(D0 + GENS)
_real = [px(_g["Xtr"][_g["ytr"] == k][0]) for k in range(10)]
_avg = [px(_g["average"](k, 1)[0]) for k in range(10)]
_g = run(D0 + GENS + ["ind3 = independent(3, 5)", "gau3 = gaussian(3, 5)"])
_ind3 = [px(v) for v in _g["ind3"]]; _gau3 = [px(v) for v in _g["gau3"]]
_g = run(D0 + GENS + ["rng = np.random.default_rng(1)", "ia = [independent(k, 1)[0] for k in range(10)]", "ga = [gaussian(k, 1)[0] for k in range(10)]"])
_inda = [px(v) for v in _g["ia"]]; _gaua = [px(v) for v in _g["ga"]]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Generative AI, Unit 1: what is generative AI?",
 "Programs that draw pictures, compose music and make video from a sentence look like magic. They are not. They all rest on one idea, and in this unit you'll build that idea yourself, in a few lines of Python, and make your first images from data.",
 "First, you'll see what generative AI really is.",
 "Then you'll build the simplest possible generators.",
 "Next, you'll make pixels that work together.",
 "Then you'll learn how to judge a generator.",
 "And finally, you'll see generative AI in the real world.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 1: What Is Generative AI?",
 topics=["1  What generative AI is", "2  The simplest generators", "3  Pixels that work together", "4  Judging a generator", "5  In the real world"], at=[3, 4, 5, 6, 7])
add("bullets", ["Before we start, what do you need for this course?",
 "Python, and the libraries NumPy and scikit-learn. From Unit 2 on, we'll also use PyTorch, as in the earlier courses on this channel.",
 "No graphics card. Every model in this course is small enough to train on an ordinary laptop, in minutes.",
 "And no downloads. Our first dataset comes inside scikit-learn: about eighteen hundred small images of handwritten digits.",
 "The models are small, but the ideas are exactly the ones behind the large image, audio and video generators."],
 ch="What you need", head="What you need for this course",
 items=["Python, NumPy, scikit-learn, later PyTorch", "No graphics card: small models, minutes", "No downloads: the digits come with scikit-learn", "Small models, the same ideas as the big ones"])

# ---------------- Lesson 1
section(1, "What Generative AI Is", "learn the data, then draw new examples",
 ["Lesson 1. What generative AI is.", "Generative AI is AI that produces new examples, of the same kind as the examples it learned from."], "Lesson 1: What generative AI is")
add("compare", ["Most of the AI you may have met so far answers questions about an example.",
 "Is this email spam? Which digit is in this picture? That kind of model is called discriminative. It takes an example in, and gives a label out.",
 "A generative model goes the other way. It makes the example itself. Give it the label seven, and it draws a seven. A new one, that was never in the data.",
 "Both learn from the same data. The difference is what they learn. A discriminative model learns where the borders between the classes are. A generative model has to learn what the examples themselves look like."],
 ch="Two kinds of model", head="Two kinds of model",
 left=dict(title="Discriminative", items=["Example in, label out", "Is this a seven?", "Learns the borders"], color="#4cc9f0"),
 right=dict(title="Generative", items=["Label in, example out", "Draw me a seven", "Learns the examples"], color="#ffd166"))
add("flow", ["Here is the idea behind every generator, in three steps.",
 "First, collect many examples: photos, sounds, sentences.",
 "Second, learn how the examples are spread out. Which values are common? Which are rare? Which go together? This is called learning the distribution of the data.",
 "Third, sample. Draw new values at random, but following what was learned, so that common things come out often and impossible things almost never.",
 "That's it. Every image, audio and video generator in this course is a cleverer version of these three steps. What changes from unit to unit is only how the distribution is learned."],
 ch="The one idea", head="The one idea behind every generator", steps=["Collect\nexamples", "Learn the\ndistribution", "Sample new\nexamples"], note="What changes: how the distribution is learned", at=[1, 2, 3, 4])
add("bullets", ["Let's make the word distribution concrete with something simple: dice.",
 "One fair die gives each number from one to six equally often. That is its distribution. Sampling from it is just rolling it.",
 "Now roll two dice and add them. Seven comes up six times as often as two. A good generator for this would have to learn that.",
 "Images work the same way, with many more numbers. A small picture of a digit has sixty-four pixels, and the distribution says which combinations of sixty-four values look like a digit.",
 "Almost all combinations look like noise. A generator must find the tiny corner of that huge space where the real images live."],
 ch="What a distribution is", head="What a distribution is",
 items=["One die: each number equally often", "Two dice: seven is six times as common as two", "A digit: which 64 pixel values go together", "Most combinations are noise", "Find the corner where real images live"])
code("Load the digits", ["Our data. Import NumPy and the digit loader.",
 "Load the digits. X holds the images, and y holds the labels: which digit each image shows.",
 "How many images, and how many numbers each?",
 "One thousand seven hundred and ninety-seven images, each one a row of sixty-four numbers. Eight by eight pixels.",
 "And the range of the values.",
 "From zero to sixteen. Zero is an empty pixel, and sixteen is full ink."],
 IMP[:2] + LOAD + ["print(X.shape)", "print(X.min(), X.max())"],
 ["(1797, 64)", "0.0 16.0"],
 [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [4], "out": 1}, {"hl": [5]}, {"hl": [5], "out": 2}], ch="Load the digits")
code("One digit, as numbers", ["Look at one image as numbers. Take the first image, and reshape its sixty-four values into eight rows of eight.",
 "Print each row.",
 "Can you see it? The large numbers form a ring. It's a zero.",
 "And the label agrees: zero. To a computer, an image is nothing more than this: a grid of numbers. So making an image means choosing sixty-four numbers."],
 IMP[:2] + LOAD + ["img = X[0].reshape(8, 8).astype(int)", "for row in img:", '    print(" ".join(f"{v:2}" for v in row))', "print(y[0])"],
 [" 0  0  5 13  9  1  0  0", " 0  0 13 15 10 15  5  0", " 0  3 15  2  0 11  8  0", " 0  4 12  0  0  8  8  0", " 0  5  8  0  0  9  8  0", " 0  4 11  0  1 12  7  0", " 0  2 14  5 10 12  0  0", " 0  0  6 13 10  0  0  0", "0"],
 [{"hl": [4]}, {"hl": [5, 6]}, {"hl": [5, 6], "out": 8}, {"hl": [7], "out": 9}], ch="One digit, as numbers", maxh=6.3, y=-0.65)
add("pixels", ["Here are ten real digits from the data, zero to nine, drawn as pixels. This is what our generators will try to imitate.",
 "Notice how much they vary. Different people write the same digit in different ways: thicker, thinner, slanted, open, closed. A good generator should produce that variety too, and not just one perfect digit."],
 ch="Ten real digits", head="Ten real digits", images=[dict(px=p, label=str(k)) for k, p in enumerate(_real)], vmax=16, groups=[list(range(10))], at=[0], cell=0.3, gap=0.45, per_row=5, vgap=0.35)
worked(1, "a first look at the data", "Split the digits into training and test\nimages. How many of each digit are there\nin the training set?", "train_test_split, np.bincount",
 ["Let's work through an example. We'll split the digits into a training set and a test set, as in earlier courses.",
  "And we'll count how many of each digit the training set holds."])
code("Split and count", ["Split. A quarter of the images go to the test set. Random state fixes the shuffle, and stratify keeps the share of each digit the same in both parts.",
 "We'll learn only from the training images. The test images are kept for checking, later.",
 "Count the training labels.",
 "Between one hundred and thirty and one hundred and thirty-seven of each digit. Roughly the same number of each, so no digit will be neglected.",
 "And the sizes of the two parts.",
 "One thousand three hundred and forty-seven training images, and four hundred and fifty for the test."],
 D0 + ["print(np.bincount(ytr))", "print(len(Xtr), len(Xte))"],
 ["[133 136 133 137 136 136 136 134 131 135]", "1347 450"],
 [{"hl": [5, 6, 7]}, {"hl": [5]}, {"hl": [8]}, {"hl": [8], "out": 1}, {"hl": [9]}, {"hl": [9], "out": 2}], ch="Split and count")
add("table", ["Step by step.",
 "The data has one thousand seven hundred and ninety-seven images.",
 "Each one is eight by eight pixels, with values from zero to sixteen.",
 "The training set has one thousand three hundred and forty-seven images, about one hundred and thirty-five of each digit.",
 "And four hundred and fifty images are kept back for testing."],
 ch="Step by step", head="Step by step: the data", cols=["Question", "Answer"], widths=[6.6, 5.6],
 rows=[["Images in the data", "1797"], ["Each image", "8 x 8 pixels, 0 to 16"], ["Training images", "1347, about 135 per digit"], ["Test images", "450"]])
tips(["Result: 1347 training images, 64 numbers each", "Tip: always look at your data as numbers", "Tip: an image is a grid of numbers"],
 ["The result: one thousand three hundred and forty-seven training images, each a row of sixty-four numbers.",
  "A tip. Always look at a few examples as raw numbers, before you build anything.",
  "Another tip. Keep this picture in mind for the whole course: an image is a grid of numbers, and a sound is a list of numbers. Generating means choosing the numbers."])
mistakes(["Thinking generators copy and paste pieces", "Forgetting that images are numbers", "Learning from the test images"],
 ["Three mistakes to avoid.", "First, thinking that a generator copies pieces of its training images and glues them together. It samples from what it learned.",
  "Second, forgetting that an image is just numbers. Everything we do is arithmetic on those numbers.",
  "Third, learning from the test images. They are for checking only."])
practice("A model reads a photo and says\n'cat'. Another draws a new cat.\nWhich one is generative?",
 "The one that draws the cat. It makes\nnew examples instead of labelling them.",
 ["Your turn.", "A model reads a photo and says cat. Another model draws a new cat. Which one is generative?", "Pause and think.",
  "The one that draws the cat.", "It makes a new example, instead of putting a label on an existing one."], a_at=3)

# ---------------- Lesson 2
section(2, "The Simplest Generators", "an average, and then some randomness",
 ["Lesson 2. The simplest generators.", "Let's build the simplest generators we can think of, and see exactly where they fail. Each failure will show us what a real generator needs."], "Lesson 2: The simplest generators")
code("Generator 1: the average", ["Our first generator is the average. To draw digit k, take all the training images of k,",
 "and average them, pixel by pixel. Axis zero means: average down the column, so each of the sixty-four pixels gets its own average.",
 "To return n images, we repeat the average n times. That's what tile does.",
 "Try it: three images of the digit seven.",
 "Three rows of sixty-four values. And are the first two identical?",
 "True. All three are the same image, to the last pixel."],
 AVG + ["sevens = average(7, 3)", "print(sevens.shape)", "print(np.array_equal(sevens[0], sevens[1]))"],
 ["(3, 64)", "True"],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [4], "out": 1}, {"hl": [5], "out": 2}], ch="Generator 1: the average", pre=D0)
add("pixels", ["Here are the ten averages, one for each digit.",
 "They look like digits, but blurred, because every way of writing the digit is mixed into one image.",
 "And they never change. Ask for a hundred zeros, and you get the same blurry zero a hundred times. An average describes the data, but it can't produce anything new. A generator needs randomness."],
 ch="The ten averages", head="The ten averages", images=[dict(px=p, label=str(k)) for k, p in enumerate(_avg)], vmax=16, groups=[list(range(10))], at=[0], cell=0.3, gap=0.45, per_row=5, vgap=0.35,
 note="Recognisable, but blurred, and always the same")
add("bullets", ["So let's add randomness, in the simplest possible way.",
 "For each pixel, we already know its average. Let's also measure how much it varies, its standard deviation. A pixel in the middle of a zero hardly varies. A pixel on the edge of a stroke varies a lot.",
 "To draw a new digit, pick each pixel at random, from a bell curve with that pixel's own average and spread.",
 "Each pixel is chosen on its own, without looking at any other pixel. That's why we call this the independent pixel model.",
 "This is a real generative model. It learns a distribution, two numbers per pixel, and it samples from it."],
 ch="Adding randomness", head="Adding randomness: independent pixels",
 items=["Each pixel: its average and its spread", "Spread = standard deviation", "Draw each pixel from its own bell curve", "Every pixel is chosen on its own", "A real generative model"])
code("Generator 2: independent pixels", ["Here it is in code. First, a random number generator with a fixed seed, so that you get the same results as me.",
 "For digit k, take its training images,",
 "and compute the average and the standard deviation of every pixel.",
 "Draw n new images. Normal draws from a bell curve. Each of the sixty-four columns gets its own average and spread.",
 "The bell curve can go below zero or above sixteen, so clip the values into the range, and round them to whole numbers, like the real data.",
 "Make two fours, and check whether they are identical.",
 "False. This time, every image is different."],
 IND + ["fours = independent(4, 2)", "print(np.array_equal(fours[0], fours[1]))"],
 ["False"],
 [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3]}, {"hl": [4]}, {"hl": [5]}, {"hl": [6, 7]}, {"hl": [7], "out": 1}], ch="Generator 2: independent pixels", pre=D0)
worked(2, "five new threes", "Draw five threes with the independent\npixel model, and look at them closely.\nWhat is right, and what is wrong?", "independent(3, 5)",
 ["Let's work through an example. We'll draw five threes with the independent pixel model.",
  "And we'll look at them closely. What is right about them, and what is wrong?"])
add("pixels", ["Here are the five threes.",
 "What's right: the ink is roughly where a three should be. Every pixel has the right average brightness.",
 "What's wrong: the strokes are broken and speckled. A bright pixel sits next to a dark one, where a real stroke would be smooth. Some pixels light up far from any stroke.",
 "The reason is in the name. Each pixel was chosen without looking at its neighbours. But in a real digit, pixels are not independent at all. If one pixel of a stroke is dark, the next one along the stroke is almost certainly dark too."],
 ch="Five independent threes", head="Five threes: independent pixels", images=[dict(px=p) for p in _ind3], vmax=16, groups=[[0, 1, 2, 3, 4]], at=[0], cell=0.3, gap=0.45,
 note="Right place, but speckled: pixels ignore their neighbours")
add("table", ["Step by step.",
 "The average generator gives one image per digit, blurred, and always the same.",
 "The independent pixel generator gives a new image every time, with ink in the right places.",
 "But its strokes are broken, because each pixel ignores the others. So we have variety now, but not yet realism."],
 ch="Step by step", head="Step by step: two simple generators", cols=["Generator", "Variety", "Problem"], widths=[4.4, 3.2, 5.0],
 rows=[["Average", "None", "One blurry image"], ["Independent pixels", "Yes", "Speckled, broken strokes"]])
tips(["Result: variety, but broken strokes", "Tip: always draw several samples", "Tip: clip and round to the data's range"],
 ["The result: the independent pixel model gives variety, but broken strokes.",
  "A tip. Always draw several samples, and look at them side by side. One sample hides the problems that five reveal.",
  "Another tip. Make the samples follow the rules of the data: clip them into the real range, and round them if the data is whole numbers."])
mistakes(["Calling an average a generator", "Judging from a single sample", "Leaving values outside the data's range"],
 ["Three mistakes to avoid.", "First, calling an average a generator. Without randomness, nothing new is made.",
  "Second, judging a generator from a single sample.",
  "Third, leaving values outside the range of the real data, like negative ink."])
practice("Why are the averaged digits\nblurred?",
 "Every way of writing the digit is\nmixed into one image.",
 ["Your turn.", "Why are the averaged digits blurred?", "Pause and think.",
  "Because every way of writing the digit is mixed into one image.", "Thick and thin, slanted and upright, all averaged together."], a_at=3)

# ---------------- Lesson 3
section(3, "Pixels That Work Together", "learn which pixels go together",
 ["Lesson 3. Pixels that work together.", "The independent model's problem was that pixels ignore each other. So now we'll learn how pixels move together, and use it."], "Lesson 3: Pixels that work together")
code("Do pixels move together?", ["Let's measure it. Take all the training images of the digit one.",
 "Pixel twenty is in the third row, and pixel twenty-eight is right below it, in the fourth row. Both are in the middle, where the stroke of a one runs down.",
 "The correlation measures how much two values move together. One means always together. Zero means not at all.",
 "Zero point seven. When pixel twenty is dark, pixel twenty-eight is usually dark too. They belong to the same stroke.",
 "Now two pixels far apart, in the top left and the bottom right corner of a zero.",
 "Minus zero point three. A small value, in the opposite direction. Far-apart pixels have much less to do with each other."],
 ["ones = Xtr[ytr == 1]", "r = np.corrcoef(ones[:, 20], ones[:, 28])", "print(round(r[0, 1], 2))", "zeros = Xtr[ytr == 0]", "r = np.corrcoef(zeros[:, 2], zeros[:, 61])", "print(round(r[0, 1], 2))"],
 ["0.7", "-0.3"],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [1, 2]}, {"hl": [2], "out": 1}, {"hl": [3, 4]}, {"hl": [5], "out": 2}], ch="Do pixels move together?", pre=D0)
add("bullets", ["So pixels do move together. How do we put that into a generator?",
 "We measure the covariance of every pair of pixels. Covariance is like the correlation, but it keeps the size of the spread. Sixty-four pixels give a table of sixty-four by sixty-four numbers: the covariance matrix.",
 "Together with the average, it defines a multivariate Gaussian: a bell curve in sixty-four dimensions, stretched along the directions in which pixels vary together.",
 "Sampling from it picks all sixty-four pixels at once, so that pixels that move together in the data move together in the sample.",
 "The independent model kept two numbers per pixel. This one keeps the average plus a whole table: about two thousand numbers per digit. More knowledge about the data, better samples. That trade will come back in every unit."],
 ch="The Gaussian model", head="The Gaussian model",
 items=["Covariance: how each pair of pixels moves together", "64 x 64 table: the covariance matrix", "A bell curve in 64 dimensions", "All pixels sampled together", "More knowledge, better samples"])
code("Generator 3: the Gaussian", ["Here is the third generator. Take the training images of digit k,",
 "and compute the average, as before.",
 "Now the covariance matrix. Rowvar equals false tells NumPy that each column is one pixel.",
 "Multivariate normal draws n images from the Gaussian, with that average and that covariance. One line does all the work.",
 "Clip and round, as before.",
 "The shape of the covariance matrix for one digit.",
 "Sixty-four by sixty-four: the relationship between every pair of pixels."],
 GAU + ["A = Xtr[ytr == 5]", "print(np.cov(A, rowvar=False).shape)"],
 ["(64, 64)"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [4]}, {"hl": [5]}, {"hl": [6, 7]}, {"hl": [7], "out": 1}], ch="Generator 3: the Gaussian", pre=D0 + IND[:1])
worked(3, "threes from the Gaussian", "Draw five threes from the Gaussian\nmodel, and compare them with the\nfive from the independent model.", "gaussian(3, 5)",
 ["Let's work through an example. We'll draw five threes from the Gaussian model,",
  "and compare them with the five threes from the independent model."])
add("pixels", ["On the top row, the five threes from the independent model, again.",
 "On the bottom row, five threes from the Gaussian model.",
 "Look at the difference. The Gaussian threes have strokes that hang together, and each one has its own style. Some are thinner, some are wider, some lean a little.",
 "They are still not perfect. Some are smudged, and a few pixels are out of place. A Gaussian can only capture straight-line relationships between pixels, and handwriting is more complicated than that. That limit is exactly why the next units turn to neural networks."],
 ch="Independent versus Gaussian", head="Threes: independent (top) and Gaussian (bottom)", images=[dict(px=p) for p in _ind3] + [dict(px=p) for p in _gau3], vmax=16, per_row=5,
 groups=[[0, 1, 2, 3, 4], [5, 6, 7, 8, 9]], at=[0, 1], cell=0.24, gap=0.45, vgap=0.45)
add("pixels", ["And here is one sample of every digit from each model. Independent on top, Gaussian below.",
 "Across all ten digits, the same pattern. The Gaussian digits are cleaner and more connected. The independent ones are speckled. Learning how pixels go together made the difference."],
 ch="All ten digits", head="Every digit: independent (top) and Gaussian (bottom)", images=[dict(px=p) for p in _inda] + [dict(px=p) for p in _gaua], vmax=16, per_row=10,
 groups=[list(range(10)), list(range(10, 20))], at=[0, 1], cell=0.18, gap=0.3, vgap=0.5)
add("table", ["Step by step.",
 "The independent model keeps one hundred and twenty-eight numbers per digit: an average and a spread for each pixel. Its strokes are broken.",
 "The Gaussian model keeps an average and a covariance matrix: over four thousand numbers, of which about two thousand are different, because the table is symmetric. Its strokes hang together.",
 "Both produce a new image every time. The difference is how much of the data's structure they learned."],
 ch="Step by step", head="Step by step: what each model learns", cols=["Model", "Numbers per digit", "Strokes"], widths=[4.0, 4.4, 4.2],
 rows=[["Independent", "128", "Broken, speckled"], ["Gaussian", "64 + 4096", "Connected, varied"]])
tips(["Result: Gaussian digits have connected strokes", "Tip: measure how features move together", "Tip: more structure learned, better samples"],
 ["The result: the Gaussian digits have connected strokes and their own styles.",
  "A tip. Before you build a generator, measure how the parts of your data move together. That structure is what the generator must learn.",
  "Another tip. The more of the data's structure a model captures, the better its samples. Neural networks, coming next, capture much more."])
mistakes(["Assuming pixels are independent", "Confusing correlation with covariance", "Expecting a Gaussian to be perfect"],
 ["Three mistakes to avoid.", "First, assuming that the parts of an image are independent. They almost never are.",
  "Second, confusing correlation and covariance. Correlation is scaled between minus one and one. Covariance keeps the size of the spread.",
  "Third, expecting a Gaussian to be perfect. It only captures straight-line relationships."])
practice("Two pixels have a correlation of 0.9.\nOne is dark in a sample. What does a\ngood generator do with the other?",
 "Make it dark too, most of the time:\nthey move together in the data.",
 ["Your turn.", "Two pixels have a correlation of zero point nine. One of them is dark in a new sample. What should a good generator do with the other?", "Pause and think.",
  "Make it dark too, most of the time.", "In the data, these two pixels move together, so in the samples they should as well."], a_at=3)

# ---------------- Lesson 4
section(4, "Judging a Generator", "recognisable, realistic, and new",
 ["Lesson 4. Judging a generator.", "So far, we've judged by eye. That doesn't scale, and eyes can be fooled. Let's turn our judgement into numbers."], "Lesson 4: Judging a generator")
add("bullets", ["Every generator, for images, sound or video, is judged with three questions.",
 "Is it recognisable? When we ask for a seven, do we get something that is clearly a seven?",
 "Is it realistic? Could the output pass for real data, or is it easy to tell apart?",
 "Is it new? A generator that returns exact copies of its training images would score perfectly on the first two questions, and be useless.",
 "Each question gets its own measure. And a good generator has to do well on all three at the same time."],
 ch="Three questions", head="Three questions for every generator",
 items=["Recognisable: is it the digit we asked for?", "Realistic: could it pass for real?", "New: is it more than a copy?", "A good generator passes all three"])
code("Measure 1: recognisable", ["The first measure uses a judge: a classifier trained on the real training digits. Logistic regression, from the machine learning course.",
 "Recognised takes a generator. For each digit k, it asks the generator for n images,",
 "and asks the judge what digit it sees in each.",
 "It counts the images that the judge labels with the digit we asked for,",
 "and returns the share. One means every image was recognised.",
 "How good is the judge itself, on real test digits?",
 "Ninety-six percent. Not perfect, but good enough to judge with."],
 JUDGE + REC + ["print(round(judge.score(Xte, yte), 2))"],
 ["0.96"],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5]}, {"hl": [6]}, {"hl": [7]}, {"hl": [8]}, {"hl": [9]}, {"hl": [9], "out": 1}], ch="Measure 1: recognisable", pre=D0)
code("Measure 2: realistic", ["The second measure uses a detective. Detect takes fake images and real images,",
 "puts them together,",
 "and labels them: zero for real, one for fake.",
 "Then it trains a random forest to tell them apart,",
 "and measures how often it is right on images it did not train on, with cross-validation.",
 "It returns the detective's accuracy. Now read it carefully. Point five means the detective is guessing: real and fake are indistinguishable. That's the goal. One means every fake is caught."],
 DET, [],
 [{"hl": [1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [4, 5]}, {"hl": [6]}, {"hl": [7]}], ch="Measure 2: realistic", pre=D0)
code("Measure 3: new", ["The third measure checks for copying. A nearest neighbour search remembers all the training images,",
 "and for any image, finds the most similar training image.",
 "Distance returns the average distance from each image to its closest training image. Zero means exact copies.",
 "What is normal? Measure the real test images. They are real digits, but not copies of the training ones.",
 "Seventeen point two. A good generator should land near this: close to the training data, but not on top of it."],
 NEW + ["print(distance(Xte))"],
 ["17.2"],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5]}, {"hl": [6]}, {"hl": [6], "out": 1}], ch="Measure 3: new", pre=D0)
worked(4, "judge all three generators", "Measure the average, independent and\nGaussian generators: recognised, detected\nand distance. Which one is best?", "recognised, detect, distance",
 ["Let's work through an example. We'll measure all three generators with all three measures.",
  "And then we'll decide which one is best."])
code("Score the three generators", ["For each generator, start from the same random seed, so the comparison is fair.",
 "Measure the recognised share, with one hundred images of each digit.",
 "Then make four hundred and fifty fake images, forty-five of each digit, the same number as the real test set.",
 "Measure the detective's accuracy and the distance, and print all three.",
 "The average: recognised every time, but the detective catches eighty percent. It's easy to spot an image that never changes.",
 "Independent pixels: ninety-six percent recognised, the detective catches seventy percent, and the distance is twenty-four point six. Far from any real digit: that's the speckle.",
 "The Gaussian: ninety-nine percent recognised, the detective drops to sixty-three percent, and the distance is nineteen point four, close to the seventeen point two of real digits. The best of the three, on every measure that matters."],
 ["for gen in (average, independent, gaussian):", "    rng = np.random.default_rng(0)", "    r = recognised(gen)", "    fake = np.vstack([gen(k, 45)", "                      for k in range(10)])", "    print(gen.__name__, r,", "          detect(fake, Xte), distance(fake))"],
 ["average 1.0 0.8 15.7", "independent 0.96 0.7 24.6", "gaussian 0.99 0.63 19.4"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3, 4]}, {"hl": [5, 6]}, {"hl": [5, 6], "out": 1}, {"hl": [5, 6], "out": 2}, {"hl": [5, 6], "out": 3}], ch="Score the three generators", pre=D0 + GENS + MEAS, maxh=5.6)
add("table", ["Step by step. Here are the results side by side, with the real test digits for comparison.",
 "The average is recognised every time, but it's caught eighty percent of the time, and it only ever makes ten different images.",
 "Independent pixels: new images, but far from real ones, and easy to catch.",
 "The Gaussian is the hardest to catch, and its distance is closest to that of real digits.",
 "And real digits: the detective is at fifty-one percent, which is guessing. That's the target that every generator in this course will chase."],
 ch="Step by step", head="Step by step: three generators, three measures", cols=["Generator", "Recognised", "Detected", "Distance"], widths=[3.8, 2.9, 2.6, 2.6],
 rows=[["Average", "1.00", "0.80", "15.7"], ["Independent", "0.96", "0.70", "24.6"], ["Gaussian", "0.99", "0.63", "19.4"], ["Real test digits", "0.96", "0.51", "17.2"]])
tips(["Result: the Gaussian wins on every measure", "Tip: use several measures, never one", "Tip: compare with real data's own scores"],
 ["The result: the Gaussian wins. Most recognisable apart from the frozen average, hardest to catch, and closest to real digits.",
  "A tip. Use several measures, never just one. The average generator wins the first measure and is useless.",
  "Another tip. Always measure real data with the same tools. Real data's own scores tell you what good looks like."])
mistakes(["Trusting one measure", "Forgetting to check for copies", "Reading detector accuracy backwards"],
 ["Three mistakes to avoid.", "First, trusting one measure. Each one can be gamed on its own.",
  "Second, forgetting to check for copies. A generator that memorises looks perfect, until you measure the distance.",
  "Third, reading the detective backwards. For a generator, a low detection accuracy, near one half, is good."])
practice("A generator scores 1.00 recognised\nand a distance of 0.0. What has it\nlearned to do?",
 "Copy training images. They are real\nand recognisable, but nothing is new.",
 ["Your turn.", "A generator scores one point zero for recognised, and a distance of zero. What has it learned to do?", "Pause and think.",
  "It copies training images.", "They are real and recognisable, because they are real. But nothing is new."], a_at=3)

# ---------------- Lesson 5
section(5, "Generative AI in the Real World", "the same recipe, at a much larger scale",
 ["Lesson 5. Generative AI in the real world.", "Our generators are tiny. But the recipe is exactly the one used by the big systems."], "Lesson 5: In the real world")
add("table", ["Here is where generative AI is used today.",
 "Images. From a short description, models produce photographs, drawings and designs.",
 "Audio. Text to speech, like the voice you're hearing now, which is generated. And music, and sound effects.",
 "Video. Short clips from a sentence or a still image.",
 "And text, which you met in the Large Language Models course: a model that samples the next word."],
 ch="Where it is used", head="Where generative AI is used", cols=["Kind", "Examples"], widths=[3.0, 9.4],
 rows=[["Images", "Photos, drawings and designs from text"], ["Audio", "Speech, music, sound effects"], ["Video", "Short clips from text or an image"], ["Text", "Chat, writing, code: the next word"]])
add("compare", ["What's the difference between our digits and those systems? Less than you might think.",
 "Ours: sixty-four pixels, about one hundred and thirty-five examples per digit, and a Gaussian, trained in a second.",
 "Theirs: millions of pixels, billions of examples, and neural networks with billions of weights, trained for weeks.",
 "But the recipe is the same: collect examples, learn the distribution, sample. And they are judged with the same three questions: recognisable, realistic, new."],
 ch="Ours and theirs", head="Our generator and the big ones",
 left=dict(title="Ours", items=["64 pixels", "~135 examples per digit", "A Gaussian, one second"], color="#4cc9f0"),
 right=dict(title="Large systems", items=["Millions of pixels", "Billions of examples", "Huge networks, weeks"], color="#ffd166"))
add("bullets", ["Generative AI also raises real questions, and a course about it should name them.",
 "Copying. If a model memorises its training images, it can reproduce someone's work. That's why we measure distance.",
 "Fakes. Realistic images, voices and video can be used to deceive. Detecting generated content is a whole field, and our detective is its simplest form.",
 "Consent. The examples come from people. Whose photos, voices and drawings may be used, and how, is an open debate.",
 "Knowing how these systems work is the best starting point for thinking about all three."],
 ch="Questions it raises", head="Questions generative AI raises",
 items=["Copying: memorised training data", "Fakes: realistic, deceptive content", "Consent: whose data is used", "Understanding helps you judge"])
add("table", ["Here is the map of this course.",
 "In Units 2 and 3, autoencoders and variational autoencoders: neural networks that learn a compact code for images, and sample new ones from it.",
 "In Units 4 and 5, diffusion models, the method behind today's best image generators, and how to steer them with labels and prompts.",
 "In Units 6 and 7, audio and video: the same ideas, applied to sound waves and to moving pictures.",
 "And Unit 8: a complete generative AI project, from data to a tested generator."],
 ch="The course map", head="The course map", cols=["Units", "Topic"], widths=[2.4, 10.0],
 rows=[["2 and 3", "Autoencoders and variational autoencoders"], ["4 and 5", "Diffusion models, guided by labels and prompts"], ["6 and 7", "Generating audio and video"], ["8", "A complete generative AI project"]])
practice("Which of the three questions protects\nthe people whose work was used to\ntrain a generator?",
 "Is it new? The distance check catches\na model that copies its training data.",
 ["Your turn.", "Which of our three questions protects the people whose work was used to train a generator?", "Pause and think.",
  "Is it new?", "The distance check catches a model that reproduces its training data."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 1 together.", "Here is the whole unit as one program: the data, three generators, three measures, and a verdict."],
 ch="Putting it all together: the complete program", tag="Putting it all together", color="#ffd166", title="Three Generators, Three Measures", sub="data, generators, judges, verdict")
add("flow", ["The program has four parts.",
 "Part one loads and splits the data.",
 "Part two defines the three generators.",
 "Part three defines the three measures.",
 "And part four runs every generator through every measure, and picks the winner with a rule."],
 ch="The plan", head="The plan", steps=["1 Data", "2 Three\ngenerators", "3 Three\nmeasures", "4 Score and\nchoose"], note="One program, from raw digits to a verdict", at=[1, 2, 3, 4, 4])
code("Part 1: data", ["Part one. The imports: NumPy, the digit loader, and scikit-learn's model selection tools.",
 "Load the digits,",
 "and split them: three quarters for learning, one quarter for checking, with the same share of each digit in both parts."],
 D0, [],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6, 7]}], ch="Part 1: data")
code("Part 2: the generators", ["Part two. The average: one image per digit, repeated.",
 "Independent pixels: each pixel from its own bell curve.",
 "And the Gaussian: all pixels together, with the covariance matrix.",
 "Three generators with the same interface: digit k and a count n in, n images out. That shared interface is what lets one loop test them all."],
 GENS, [],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5, 6, 7, 8]}, {"hl": [9, 10, 11, 12, 13, 14]}, {"hl": [0, 4, 9]}], ch="Part 2: the generators", pre=D0, maxh=6.3, y=-0.65)
code("Part 3: the judge", ["Part three. The judge, trained on the real training digits,",
 "and the recognised measure, which asks the judge about one hundred images of each digit."],
 JUDGE + REC, [],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5, 6, 7, 8]}], ch="Part 3: the judge", pre=D0 + GENS)
code("Part 3: detective and distance", ["Still part three. The detective, a random forest that tries to tell real from fake,",
 "and the distance to the nearest training image, which catches copying."],
 DET + NEW, [],
 [{"hl": list(range(8))}, {"hl": list(range(8, 14))}], ch="Part 3: detective and distance", pre=D0 + GENS + JUDGE + REC, maxh=6.3, y=-0.65)
SCORE = ["scores = {}", "for gen in (average, independent, gaussian):", "    rng = np.random.default_rng(0)", "    r = recognised(gen)", "    fake = np.vstack([gen(k, 45)", "                      for k in range(10)])", "    scores[gen.__name__] = (float(r),", "        detect(fake, Xte), distance(fake))"]
code("Part 4: score", ["Part four. For each generator, start from the same seed, and measure all three things, in the same order as before.",
 "Keep the three scores of each generator in a dictionary, under its name.",
 "Print them.",
 "The same numbers as in the worked example, because the seed is the same."],
 SCORE + ["for g in scores:", "    print(g, *scores[g])"],
 ["average 1.0 0.8 15.7", "independent 0.96 0.7 24.6", "gaussian 0.99 0.63 19.4"],
 [{"hl": [1, 2, 3, 4, 5]}, {"hl": [0, 6, 7]}, {"hl": [8, 9]}, {"hl": [8, 9], "out": 3}], ch="Part 4: score", pre=D0 + GENS + MEAS)
code("Part 4: choose", ["Still part four. Now our rule, written before we looked at any numbers. Keep only the generators that are recognised at least ninety percent of the time.",
 "Among those, choose the one that the detective catches least often.",
 "Print the generators that passed, and the winner.",
 "All three pass the first test. And the winner is the Gaussian. The rule we wrote down gives the same answer as our eyes did, and now anyone can run it again, and check."],
 ["ok = [g for g in scores", "      if scores[g][0] >= 0.9]", "best = min(ok, key=lambda g: scores[g][1])", "print(ok)", 'print("best:", best)'],
 ["['average', 'independent', 'gaussian']", "best: gaussian"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3, 4]}, {"hl": [3, 4], "out": 2}], ch="Part 4: choose", pre=D0 + GENS + MEAS + SCORE)
add("bullets", ["Let's read the winner's line once more, and put each number next to what real digits score.",
 "Recognised: zero point nine nine. Almost every Gaussian digit is read as the digit we asked for.",
 "Detected: zero point six three. Real digits score zero point five one, so the detective can still find some fakes.",
 "Distance: nineteen point four, against seventeen point two for real digits. New images, close to real ones, and not copies.",
 "Recognisable, harder to catch than the others, and new. But not yet good enough to fool the detective completely. Closing that gap is what the rest of this course is about."],
 ch="Reading the winner", head="Reading the winner: the Gaussian",
 items=["Recognised: 0.99", "Detected: 0.63 (real data: 0.51)", "Distance: 19.4 (real data: 17.2)", "Good, but the detective still wins"])
add("table", ["Let's collect the whole unit in one table.",
 "Generative AI makes new examples, where a discriminative model labels them.",
 "Every generator learns a distribution, and samples from it.",
 "Our three generators showed why both variety and structure matter.",
 "And three measures, recognised, detected and distance, tell us how good a generator is."],
 ch="The unit in one table", head="The unit in one table", cols=["Idea", "In one line"], widths=[4.0, 8.4],
 rows=[["Generative AI", "Makes new examples"], ["The recipe", "Learn the distribution, then sample"], ["Our generators", "Variety needs randomness; realism, structure"], ["Judging", "Recognised, detected, distance"]])
practice("Our Gaussian is detected 63% of the\ntime. What would a perfect generator\nscore on that measure?",
 "About 0.5: the detective could only\nguess, as it does with real data.",
 ["One last question.", "Our Gaussian is detected sixty-three percent of the time. What would a perfect generator score on that measure?", "Pause and think.",
  "About zero point five.", "The detective could only guess, exactly as it does with two sets of real digits."], a_at=3)
add("outro", ["That's Unit 1. You've built three generators, judged them with three measures, and seen why structure matters.",
 "If this helped, subscribe to Sigma AI Academy.",
 "In Unit 2, you'll build your first neural generator: an autoencoder, which squeezes each image into a few numbers, and rebuilds it."], next="Next: Unit 2, Autoencoders")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
