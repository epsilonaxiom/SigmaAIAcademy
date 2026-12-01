from math_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="math_ai_u7", course=COURSE, unit_no=7, unit="Statistics and Distributions", units=UNITS,
 title="Math for AI, Unit 7: Statistics and Distributions (Mean, Standard Deviation, Normal, Correlation)",
 summary="Before a model can learn from data, someone has to understand that data. Learn how the mean, median and mode describe the centre of a dataset, how variance and standard deviation measure its spread, what the normal distribution is and how z-scores put every feature on the same scale, why a sample is never exactly the truth and how its error shrinks as it grows, and how correlation measures the link between two variables. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete Python program that cleans, summarises and standardises a small dataset, ready for a model. Every program shown has been run, and its real output is on screen.",
 prev="Math for AI, Unit 6: Probability", next="Math for AI, Unit 8: The Math Inside a Neural Network",
 tags="math for AI, statistics for machine learning, mean median mode, variance, standard deviation, normal distribution, bell curve, z-score, standardization, feature scaling, sampling, standard error, correlation, correlation vs causation, outliers, NumPy statistics, Sigma AI Academy",
 hashtags="#MathForAI #Statistics #AI",
 thumb=("MATH FOR AI  ·  UNIT 7", "STATISTICS", "FOR AI", "mean, spread, bell curve"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)
BELL = "np.exp(-x**2/2)/np.sqrt(2*np.pi)"
DATA = ["import numpy as np", "data = np.array([[50, 30, 150], [60, 5, 200],", "                 [70, 20, 210], [80, 12, 250],", "                 [90, 25, 262], [100, 8, 335],", "                 [75, 18, 900], [85, 10, 262]])"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Math for A I, Unit 7: statistics and distributions.",
 "A model learns everything it knows from data. So before any training starts, someone has to look at that data and ask: what is typical? How much does it vary? Is anything strange in here? Statistics is the set of tools that answers those questions, with a handful of numbers.",
 "First, you'll find the centre of a dataset: mean, median, and mode.",
 "Then you'll measure its spread, with the standard deviation.",
 "You'll meet the normal distribution, and put data on a common scale with z-scores.",
 "You'll see why a sample is never exactly the truth.",
 "And you'll measure how two variables move together, with correlation.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 7: Statistics and Distributions",
 topics=["1  The centre: mean, median, mode", "2  The spread: standard deviation", "3  The normal distribution", "4  Samples and their error", "5  Correlation"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "The Centre of the Data", "mean, median, mode",
 ["Lesson 1. The centre of the data.", "The first question about any column of numbers is: what is a typical value?"], "Lesson 1: The centre of the data")
add("table", ["There are three common answers.",
 "The mean is the average. Add up all the values, and divide by how many there are.",
 "The median is the middle value, once the data is sorted. Half of the values are below it, and half are above.",
 "The mode is the value that appears most often. It is the only one that works for labels, such as cat and dog.",
 "For well-behaved data, the mean and the median are close. When they disagree, something interesting is going on."],
 ch="Three kinds of centre", head="Three kinds of centre", cols=["Name", "How to find it", "Good for"], widths=[2.4, 5.6, 4.2],
 rows=[["Mean", "Add up, divide by the count", "Most numeric data"], ["Median", "Sort, take the middle value", "Data with outliers"], ["Mode", "The most frequent value", "Labels and categories"]])
code("Mean and median in NumPy", ["Here are seven salaries, in thousands.",
 "The mean is thirty-seven point four, and the median is thirty-eight. They agree: a typical salary is in the high thirties.",
 "Now a chief executive joins the list, with a salary of four hundred.",
 "The mean jumps to eighty-two point eight. Nobody in the company earns anything close to that. But the median barely moves: thirty-nine.",
 "A value far from the rest is called an outlier. The mean is pulled toward outliers. The median is not."],
 ["import numpy as np", "pay = np.array([30, 32, 35, 38, 40, 42, 45])", "print(round(np.mean(pay), 1), np.median(pay))", "pay = np.append(pay, 400)", "print(round(np.mean(pay), 1), np.median(pay))"], ["37.4 38.0", "82.8 39.0"],
 [None, {"hl": [1, 2], "out": 1, "note": "Mean and median agree"}, {"hl": [3], "note": "One outlier: 400"}, {"hl": [4], "out": 2, "note": "The mean jumps. The median stays"}, {"hl": [4], "out": 2}], ch="In NumPy")
add("bullets", ["Why does A I care?",
 "The mean is everywhere in training. The loss you minimise is a mean, over the examples in a batch.",
 "The mean is also the best single guess. If you must predict one number for everyone, the mean gives the lowest squared error. That is the baseline every model has to beat.",
 "Outliers matter, because a model trained with squared error is pulled toward them, exactly like the mean.",
 "And the mode gives the baseline for a classifier: always predict the most common class."],
 ch="Why AI cares", head="Why AI cares",
 items=["A loss is a mean over the examples", "The mean: the simplest possible model", "Outliers pull a model, like they pull the mean", "The mode: the baseline for a classifier"])
worked(1, "response times", "A chatbot's response times, in seconds:\n12, 15, 11, 14, 13, 95, 12, 16\nFind the mean and the median.\nWhich one describes a typical response?", "sort first, then look at the middle",
 ["Let's work through an example. Here are eight response times for a chatbot, in seconds.",
  "We'll find the mean and the median, and decide which one describes a typical response."])
add("table", ["Step by step.",
 "The mean first. The eight values add up to one hundred and eighty-eight. Divided by eight, that is twenty-three point five.",
 "For the median, sort the values. With eight values, there are two in the middle: thirteen and fourteen. The median is halfway between them: thirteen point five.",
 "Seven of the eight responses took sixteen seconds or less. So twenty-three point five describes none of them. One slow response, ninety-five seconds, dragged the mean up.",
 "Without that outlier, the mean is thirteen point three, right next to the median."],
 ch="Step by step", head="Step by step: mean, then median", cols=["Quantity", "Calculation", "Result"], widths=[3.4, 6.0, 2.6],
 rows=[["Mean", "188 / 8", "23.5"], ["Sorted", "11 12 12 13 14 15 16 95", "—"], ["Median", "(13 + 14) / 2", "13.5"], ["Mean, no outlier", "93 / 7", "13.3"]])
code("The program", ["Here is the program.",
 "The eight times, and the sorted list. The outlier stands out at the end.",
 "The mean is twenty-three point five, and the median is thirteen point five.",
 "This line keeps only the times below fifty, and takes their mean: thirteen point three."],
 ["import numpy as np", "t = np.array([12, 15, 11, 14, 13, 95, 12, 16])", "print(np.sort(t))", "print(np.mean(t), np.median(t))", "print(round(np.mean(t[t < 50]), 1))"], ["[11 12 12 13 14 15 16 95]", "23.5 13.5", "13.3"],
 [None, {"hl": [1, 2], "out": 1}, {"hl": [3], "out": 2, "note": "Mean 23.5, median 13.5"}, {"hl": [4], "out": 3, "note": "Without the outlier"}], ch="The program")
tips(["Result: mean 23.5, median 13.5. The median is typical", "Tip: report both. A big gap means outliers or a long tail", "Tip: look at an outlier before you delete it"],
 ["The result: the mean is twenty-three point five, and the median is thirteen point five. The median describes a typical response.",
  "A tip. Report both. A big gap between them means outliers, or a long tail.",
  "Another tip. Look at an outlier before you delete it. It may be an error. It may also be the most important row in the data."])
mistakes(["Taking the middle value without sorting", "Forgetting to average the two middle values", "Using the mean alone on data with outliers"],
 ["Three mistakes to avoid.", "First, taking the middle value without sorting first.",
  "Second, with an even count, forgetting to average the two middle values.",
  "Third, using the mean alone on data with outliers, such as incomes, prices, or waiting times."])
practice("Five house prices, in thousands:\n200, 210, 220, 230, 1000\nWhat are the mean and the median?",
 "Mean = 1860 / 5 = 372.   Median = 220\nThe median is the typical price.",
 ["Your turn.", "Here are five house prices, in thousands: two hundred, two ten, two twenty, two thirty, and one thousand. What are the mean and the median?", "Pause and think.",
  "The mean is three hundred and seventy-two. The median is two hundred and twenty.", "The values add up to eighteen sixty. The middle value of the sorted list is two twenty. One mansion pulls the mean far above every ordinary house."], a_at=3)

# ---------------- Lesson 2
section(2, "The Spread of the Data", "variance and standard deviation",
 ["Lesson 2. The spread of the data.", "The centre is only half of the story. Two datasets can share a mean, and look nothing alike."], "Lesson 2: The spread of the data")
code("Same mean, different spread", ["Here are the test scores of two small classes.",
 "In class A, the scores are sixty-eight, seventy, and seventy-two. In class B: forty, seventy, and one hundred.",
 "Both classes have a mean of seventy.",
 "But in class A, everyone is near the mean. In class B, the scores are far apart. We need a number for that. It is called the standard deviation: one point six for class A, and twenty-four point five for class B."],
 ["import numpy as np", "a = np.array([68, 70, 72])", "b = np.array([40, 70, 100])", "print(a.mean(), b.mean())", "print(a.std().round(2), b.std().round(2))"], ["70.0 70.0", "1.63 24.49"],
 [None, {"hl": [1, 2]}, {"hl": [3], "out": 1, "note": "The same mean"}, {"hl": [4], "out": 2, "note": "Very different spread"}], ch="Same mean, different spread")
add("flow", ["The standard deviation takes four steps.",
 "Find the mean.",
 "Subtract it from every value. These differences are called deviations. Some are negative, and some are positive.",
 "Square every deviation, so that they are all positive, and take their mean. That number is the variance.",
 "Finally, take the square root. Squaring changed the units, and the square root changes them back. The result is the standard deviation: roughly, the typical distance from the mean."],
 ch="The recipe", head="Standard deviation: the recipe", steps=["1. Mean", "2. Deviations:\nvalue - mean", "3. Variance:\nmean of squares", "4. Square root"], note="Standard deviation: typical distance from the mean", at=[1, 2, 3, 4, 4])
add("table", ["Let's follow the recipe on eight values: two, four, four, four, five, five, seven, nine.",
 "The mean is five. So the deviations run from minus three to plus four.",
 "Squared, they become nine, one, one, one, zero, zero, four, and sixteen.",
 "The squares add up to thirty-two. Divided by eight, the variance is four.",
 "And the square root of four is two. The standard deviation is two. Most of the values sit within two of the mean."],
 ch="The recipe on real numbers", head="The recipe on eight values", cols=["Row", "Values"], widths=[3.6, 8.6],
 rows=[["Data", "2    4    4    4    5    5    7    9"], ["Deviation", "-3   -1   -1   -1    0    0    2    4"], ["Squared", "9    1    1    1    0    0    4   16"], ["Variance", "32 / 8 = 4"], ["Standard deviation", "√4 = 2"]])
add("bullets", ["Three things to know about spread.",
 "The symbol for the standard deviation is the Greek letter sigma. The variance is sigma squared. The mean is often written as mu.",
 "A standard deviation of zero means every value is identical. The larger it is, the more the data varies.",
 "In A I, spread is a measure of risk and of noise. Train the same model five times, and the accuracy changes a little each time. A result should be reported as a mean, plus or minus a standard deviation.",
 "And features with very different spreads cause trouble for gradient descent. We'll fix that in the next lesson."],
 ch="Three things to know", head="Three things to know",
 items=["σ: standard deviation.  σ²: variance.  μ: mean", "σ = 0: all values equal", "Report results as  mean ± standard deviation", "Features with different spreads: a problem"])
worked(2, "how stable is a model?", "A model is trained 5 times.\nIts accuracy, in percent:\n82, 85, 88, 90, 95\nFind the mean and the standard deviation.", "mean, deviations, squares, root",
 ["Let's work through an example. A model is trained five times, with different random starting weights. Its accuracy comes out as eighty-two, eighty-five, eighty-eight, ninety, and ninety-five percent.",
  "We'll find the mean, and the standard deviation."])
add("table", ["Step by step.",
 "The values add up to four hundred and forty. Divided by five, the mean is eighty-eight.",
 "The deviations are minus six, minus three, zero, two, and seven.",
 "Their squares are thirty-six, nine, zero, four, and forty-nine. They add up to ninety-eight. Divided by five, the variance is nineteen point six.",
 "The square root is four point four three. So this model scores eighty-eight percent, plus or minus about four and a half. A rival at eighty-nine percent is not clearly better."],
 ch="Step by step", head="Step by step: the four steps", cols=["Step", "Calculation", "Result"], widths=[3.2, 6.2, 2.8],
 rows=[["Mean", "440 / 5", "88"], ["Deviations", "-6   -3   0   2   7", "—"], ["Squares", "36   9   0   4   49", "sum = 98"], ["Variance", "98 / 5", "19.6"], ["Std. deviation", "√19.6", "4.43"]])
code("The program", ["Here is the recipe in Num pie, one step per line.",
 "The mean: eighty-eight.",
 "The deviations, and their squares.",
 "The variance, nineteen point six, and its square root: four point four three.",
 "And Num pie's own function gives the same answer in one call."],
 ["import numpy as np", "x = np.array([82, 85, 88, 90, 95])", "m = x.mean()", "d = x - m", "print(m, d)", "print(d ** 2)", "v = np.mean(d ** 2)", "print(v, round(np.sqrt(v), 2))", "print(round(x.std(), 2))"], ["88.0 [-6. -3.  0.  2.  7.]", "[36.  9.  0.  4. 49.]", "19.6 4.43", "4.43"],
 [None, {"hl": [1, 2]}, {"hl": [3, 4, 5], "out": 2, "note": "Deviations and squares"}, {"hl": [6, 7], "out": 3, "note": "Variance, then the root"}, {"hl": [8], "out": 4, "note": "The same, in one call"}], ch="The program", side=True, maxh=5.6, csc=0.75)
tips(["Result: mean 88, standard deviation 4.43", "Tip: the standard deviation has the units of the data", "Tip: some tools divide by n - 1. For large data it hardly matters"],
 ["The result: the mean is eighty-eight, and the standard deviation is four point four three.",
  "A tip. The standard deviation has the same units as the data. Here, percentage points.",
  "Another tip. Some tools divide by n minus one, in place of n. For a large dataset, the difference hardly matters."])
mistakes(["Averaging the deviations without squaring: you get 0", "Stopping at the variance, and forgetting the root", "Comparing two results without looking at the spread"],
 ["Three mistakes to avoid.", "First, averaging the deviations without squaring them. The negatives cancel the positives, and you always get zero.",
  "Second, stopping at the variance, and forgetting the square root.",
  "Third, comparing two results without looking at their spread."])
practice("Three values:  4,  6,  8.\nWhat are the mean, the variance,\nand the standard deviation?",
 "Mean 6.   Variance 8 / 3 = 2.67.   Std. deviation 1.63\nDeviations: -2, 0, 2.   Squares: 4, 0, 4.",
 ["Your turn.", "There are three values: four, six, and eight. What are the mean, the variance, and the standard deviation?", "Pause and think.",
  "The mean is six. The variance is two point six seven. The standard deviation is one point six three.", "The deviations are minus two, zero, and two. Their squares add up to eight. Eight divided by three is two point six seven, and its square root is one point six three."], a_at=3)

# ---------------- Lesson 3
section(3, "The Normal Distribution", "the bell curve, and z-scores",
 ["Lesson 3. The normal distribution.", "In Unit 6, a distribution was a short list of outcomes. For measurements, such as heights, it becomes a smooth curve. One curve appears more than any other."], "Lesson 3: The normal distribution")
plot("The bell curve", ["This is the normal distribution, also called the bell curve. The horizontal axis counts standard deviations from the mean.",
 "The peak is at the mean. Values near the mean are the most common, and the curve is the same on both sides.",
 "About sixty-eight percent of the values fall within one standard deviation of the mean.",
 "About ninety-five percent fall within two.",
 "And ninety-nine point seven percent fall within three. Anything beyond that is rare. This is called the sixty-eight, ninety-five, ninety-nine point seven rule."],
 xr=[-4, 4, 1], yr=[0, 0.45, 0.1], xl=7.0, yl=4.2, xlabel="σ from the mean", ylabel="",
 curves=[dict(f=BELL, col=1)],
 points=[dict(p=[0, 0.399], label="mean", dir="U", col=2)],
 segs=[dict(a=[-1, 0], b=[-1, 0.242], col=2), dict(a=[1, 0], b=[1, 0.242], col=2), dict(a=[-2, 0], b=[-2, 0.054], col=4), dict(a=[2, 0], b=[2, 0.054], col=4)],
 steps=[{"curves": [0]}, {"points": [0]}, {"segs": [0, 1], "note": "Within 1σ: 68%"}, {"segs": [2, 3], "note": "Within 2σ: 95%"}, {"note": "Within 3σ: 99.7%"}])
code("Checking the rule", ["Let's check the rule. Num pie draws one hundred thousand heights from a normal distribution, with a mean of one hundred and seventy centimetres, and a standard deviation of ten.",
 "The first four heights: one seventy-one, one sixty-nine, one seventy-six, and one seventy-one.",
 "The loop counts the fraction of heights within one, two, and three standard deviations of the mean.",
 "Sixty-eight point four percent. Ninety-five point five percent. Ninety-nine point seven percent. The rule holds."],
 ["import numpy as np", "rng = np.random.default_rng(0)", "h = rng.normal(170, 10, size=100000)", "print(h[:4].round(1))", "for k in [1, 2, 3]:", "    near = np.abs(h - 170) < k * 10", "    print(k, near.mean().round(3))"], ["[171.3 168.7 176.4 171. ]", "1 0.684", "2 0.955", "3 0.997"],
 [None, {"hl": [2, 3], "out": 1}, {"hl": [4, 5, 6], "note": "Within k standard deviations"}, {"hl": [6], "out": 4, "note": "68%, 95%, 99.7%"}], ch="Checking the rule")
add("big", ["The rule suggests a new way to describe a value: by how many standard deviations it is from the mean. That number is its z-score.",
 "Subtract the mean, and divide by the standard deviation.",
 "A height of one hundred and ninety, with a mean of one seventy and a standard deviation of ten, has a z-score of two. It is two standard deviations above average: unusual, but not extreme."],
 ch="The z-score", head="The z-score", text="z  =  (value - mean)  /  standard deviation", sub="(190 - 170) / 10 = 2:  two standard deviations above", sc=0.9)
add("bullets", ["Z-scores solve a real problem for models.",
 "Suppose a dataset has two features: age, from zero to a hundred, and income, from zero to a million. To gradient descent, income looks ten thousand times more important, just because its numbers are bigger.",
 "Replace every value with its z-score, and every feature has a mean of zero, and a standard deviation of one. This is called standardisation.",
 "Now the loss surface is a round bowl, not a long narrow valley, and gradient descent converges much faster. Remember the lopsided bowl in Unit 5.",
 "The normal distribution has one more job. The starting weights of a network are usually drawn from it."],
 ch="Why AI cares", head="Why AI cares: standardise the features",
 items=["Features come on very different scales", "z-scores: every feature gets mean 0, std 1", "Gradient descent then converges faster", "Starting weights: drawn from a normal"])
worked(3, "standardise a feature", "Seven test scores:\n55, 60, 65, 70, 75, 80, 85\nThe mean is 70. The standard deviation is 10.\nTurn every score into a z-score.", "(value - 70) / 10",
 ["Let's work through an example. Here are seven test scores, from fifty-five to eighty-five. Their mean is seventy, and their standard deviation is ten.",
  "We'll turn every score into a z-score."])
add("table", ["Step by step. Subtract seventy, then divide by ten.",
 "Fifty-five is fifteen below the mean. Its z-score is minus one point five.",
 "Seventy is exactly the mean. Its z-score is zero.",
 "Eighty-five is fifteen above. Its z-score is plus one point five.",
 "The z-scores are spread evenly around zero. And they have no units. A z-score of one point five means the same thing for a test score, a height, or an income."],
 ch="Step by step", head="Step by step: subtract the mean, divide by σ", cols=["Score", "Score - 70", "z-score"], widths=[3.0, 4.0, 3.0],
 rows=[["55", "-15", "-1.5"], ["65", "-5", "-0.5"], ["70", "0", "0"], ["80", "10", "1.0"], ["85", "15", "1.5"]])
code("The program", ["Here is the program.",
 "The scores, with their mean and standard deviation: seventy, and ten.",
 "One line standardises the whole array.",
 "The z-scores run from minus one point five to one point five. Their own mean is zero, and their own standard deviation is one. That is always true after standardising."],
 ["import numpy as np", "s = np.array([55, 60, 65, 70, 75, 80, 85])", "print(s.mean(), s.std())", "z = (s - s.mean()) / s.std()", "print(z)", "print(z.mean(), z.std())"], ["70.0 10.0", "[-1.5 -1.  -0.5  0.   0.5  1.   1.5]", "0.0 1.0"],
 [None, {"hl": [1, 2], "out": 1}, {"hl": [3], "note": "Standardise"}, {"hl": [4, 5], "out": 3, "note": "Mean 0, standard deviation 1"}], ch="The program")
tips(["Result: z-scores from -1.5 to 1.5, with mean 0 and std 1", "Tip: |z| above 3 is a likely outlier", "Tip: standardise with the training data's mean and std"],
 ["The result: the z-scores run from minus one point five to one point five, with a mean of zero and a standard deviation of one.",
  "A tip. A z-score beyond three, in either direction, marks a likely outlier.",
  "Another tip. Compute the mean and the standard deviation on the training data, and reuse those same two numbers for any new data."])
mistakes(["Dividing by the mean instead of the standard deviation", "Assuming all data is normal: incomes are not", "Standardising new data with its own mean and std"],
 ["Three mistakes to avoid.", "First, dividing by the mean, when you should divide by the standard deviation.",
  "Second, assuming all data is normal. Incomes, prices, and waiting times have a long tail on one side.",
  "Third, standardising new data with its own mean and standard deviation. The model was trained on the old scale."])
practice("Exam scores have a mean of 60\nand a standard deviation of 8.\nWhat is the z-score of a score of 76?\nIs that unusual?",
 "z = (76 - 60) / 8 = 2\nYes: only about 2.5% of scores are higher.",
 ["Your turn.", "Exam scores have a mean of sixty, and a standard deviation of eight. What is the z-score of a score of seventy-six? And is that unusual?", "Pause and think.",
  "The z-score is two. Yes, it is unusual.", "Seventy-six is sixteen above the mean, which is two standard deviations. Ninety-five percent of scores are within two, so only about two and a half percent are higher."], a_at=3)

# ---------------- Lesson 4
section(4, "Samples and Their Error", "a dataset is only a sample",
 ["Lesson 4. Samples, and their error.", "Every dataset is a sample: a small part of something much larger. So every number you compute from it is an estimate."], "Lesson 4: Samples and their error")
add("table", ["Two words keep this clear.",
 "The population is everything you care about. Every email that will ever be sent. Every photo a camera could take.",
 "A sample is the part you actually have: your dataset.",
 "The population has a true mean, which you can never see. The sample has a sample mean, which you can compute.",
 "The sample mean is close to the true mean, but not equal to it. Take a different sample, and you get a slightly different answer."],
 ch="Population and sample", head="Population and sample", cols=["", "Population", "Sample"], widths=[2.6, 4.8, 4.8],
 rows=[["What it is", "Everything you care about", "The data you have"], ["Size", "Huge, or endless", "n examples"], ["Mean", "True, but unknown", "Known, but approximate"]])
code("How much do samples disagree?", ["How far off can a sample be? Let's measure it. This program builds a population of one million numbers, with a mean of fifty and a standard deviation of twenty.",
 "The true mean is fifty.",
 "For a sample size of ten, it draws two thousand different samples, and records the mean of each one.",
 "Then it prints the standard deviation of those two thousand sample means. That is how much a sample mean typically misses by.",
 "With ten values, a sample mean is typically off by six point four. With a hundred values, by only two.",
 "A hundred times more data gave ten times less error, not a hundred. The error shrinks with the square root of the sample size."],
 ["import numpy as np", "rng = np.random.default_rng(1)", "pop = rng.normal(50, 20, size=1000000)", "print(round(pop.mean(), 2))", "for n in [10, 100]:", "    means = [rng.choice(pop, n).mean()", "             for i in range(2000)]", "    print(n, round(np.std(means), 2))"], ["50.0", "10 6.44", "100 2.03"],
 [None, {"hl": [2, 3], "out": 1}, {"hl": [4, 5, 6], "note": "2000 samples of size n"}, {"hl": [7], "note": "How much the means vary"}, {"hl": [7], "out": 3}, {"hl": [7], "out": 3, "note": "10× the data: about 3× less error"}], ch="In NumPy")
add("big", ["That pattern has a formula. The typical error of a sample mean is the standard deviation of the data, divided by the square root of the sample size.",
 "It is called the standard error. With a standard deviation of twenty, and ten values: twenty divided by three point one six, which is six point three. With a hundred values: twenty divided by ten, which is two. Just what the program found.",
 "To cut the error in half, you need four times as much data."],
 ch="The standard error", head="The standard error", text="standard error  =  σ / √n", sub="Half the error costs four times the data", sc=1.0)
add("bullets", ["This idea runs through all of machine learning.",
 "A training set is a sample. A model that memorises its quirks, and fails on new data, is said to overfit.",
 "A test set is a sample too. So a test accuracy is an estimate, with its own error. We'll measure it in a moment.",
 "A mini-batch is a small sample of the training set. That is why its gradient is noisy, as you saw in Unit 5.",
 "And a sample must be random. A survey of your friends says nothing about the whole country. A model trained on daytime photos will struggle at night."],
 ch="Samples in AI", head="Samples in AI",
 items=["Training set: a sample. Memorising it is overfitting", "Test accuracy: an estimate, with an error", "Mini-batch: a small sample, a noisy gradient", "A biased sample gives a biased model"])
worked(4, "can you trust a test score?", "A model scores 90% on a test set.\nHow far could that be from its true accuracy\nwith 100 test examples?\nAnd with 10,000?", "standard error = σ / √n",
 ["Let's work through an example. A model scores ninety percent on a test set. How far could that be from its true accuracy?",
  "We'll answer for a test set of one hundred examples, and for one of ten thousand."])
add("table", ["Step by step. Each test example is either right, which counts as one, or wrong, which counts as zero. The accuracy is the mean of those ones and zeros.",
 "For ones and zeros, the standard deviation is the square root of p times one minus p. Here, the square root of zero point nine times zero point one, which is zero point three.",
 "With a hundred examples, the standard error is zero point three, divided by ten: zero point zero three. So three percentage points.",
 "With ten thousand examples, it is zero point three divided by a hundred: zero point three of a point.",
 "So ninety percent on a hundred examples really means somewhere from about eighty-four to ninety-six. On ten thousand, it means ninety, give or take half a point."],
 ch="Step by step", head="Step by step: the error of an accuracy", cols=["Quantity", "Calculation", "Result"], widths=[4.0, 5.2, 2.8],
 rows=[["σ of right / wrong", "√(0.9 × 0.1)", "0.3"], ["Error, n = 100", "0.3 / √100", "0.03"], ["Error, n = 10,000", "0.3 / √10000", "0.003"], ["Likely range, n = 100", "0.90 ± 2 × 0.03", "0.84 to 0.96"]])
code("The program", ["Let's test that with a simulation. The model is right with probability zero point nine.",
 "For each test set size, we build five different test sets, and compute the accuracy on each one.",
 "The last line prints the standard error from the formula.",
 "With a hundred examples, the five accuracies run from eighty-five to ninety-three percent. The same model, and five quite different scores.",
 "With ten thousand examples, they all sit between eighty-nine point four and ninety point two."],
 ["import numpy as np", "rng = np.random.default_rng(2)", "for n in [100, 10000]:", "    acc = [np.mean(rng.random(n) < 0.9)", "           for i in range(5)]", "    print(n, np.array(acc))", "    print(round(np.sqrt(0.9 * 0.1 / n), 3))"], ["100 [0.93 0.85 0.92 0.89 0.93]", "0.03", "10000 [0.8971 0.8966 0.9016 0.8941 0.9004]", "0.003"],
 [None, {"hl": [2, 3, 4, 5], "note": "5 test sets of each size"}, {"hl": [6], "note": "σ / √n"}, {"hl": [5, 6], "out": 2}, {"hl": [5, 6], "out": 4}], ch="The program")
tips(["Result: ±3 points with 100 examples, ±0.3 with 10,000", "Tip: a small test set cannot separate two close models", "Tip: mean ± 2 standard errors covers about 95%"],
 ["The result: the error is about three points with a hundred examples, and zero point three with ten thousand.",
  "A tip. A small test set cannot separate two models that are close.",
  "Another tip. The estimate, plus or minus two standard errors, covers the truth about ninety-five percent of the time. That is the bell curve from Lesson 3."])
mistakes(["Treating a test score as exact", "Expecting 10 times the data to give 10 times less error", "Testing on the examples the model was trained on"],
 ["Three mistakes to avoid.", "First, treating a test score as exact.",
  "Second, expecting ten times the data to give ten times less error. It gives about three times less.",
  "Third, testing on the same examples the model was trained on. That sample is no longer a fair one."])
practice("A measurement has a standard deviation of 12.\nYou average 36 measurements.\nWhat is the standard error of the average?",
 "12 / √36 = 12 / 6 = 2",
 ["Your turn.", "A measurement has a standard deviation of twelve. You average thirty-six measurements. What is the standard error of the average?", "Pause and think.",
  "Two.", "The square root of thirty-six is six, and twelve divided by six is two. One measurement is typically off by twelve. The average of thirty-six is typically off by only two."], a_at=3)

# ---------------- Lesson 5
section(5, "Correlation", "how two variables move together",
 ["Lesson 5. Correlation.", "So far, we looked at one column at a time. Models are about relationships between columns."], "Lesson 5: Correlation")
plot("Two variables, one picture", ["Here is the data from Unit 5: five students, their hours of study, and their test scores. Each point is one student. This kind of picture is called a scatter plot.",
 "The points climb from the lower left to the upper right. More hours go with higher scores.",
 "And they sit almost on a straight line.",
 "Correlation turns that picture into one number, written r. For this data, r is zero point nine nine six. Very close to one."],
 xr=[0, 6, 1], yr=[50, 80, 5], xl=6.2, yl=4.6, xlabel="hours", ylabel="score",
 curves=[dict(f="4.9*x+50.3", col=4)],
 points=[dict(p=[1, 55]), dict(p=[2, 61]), dict(p=[3, 64]), dict(p=[4, 70]), dict(p=[5, 75])], show0=dict(points=[0, 1, 2, 3, 4]),
 steps=[None, None, {"curves": [0]}, {"note": "r = 0.996"}])
add("table", ["The correlation is always between minus one and one.",
 "Near plus one: when one variable goes up, the other goes up, along a line.",
 "Near minus one: when one goes up, the other goes down. Hours of television against test scores, perhaps.",
 "Near zero: no straight-line relationship. Shoe size against test scores.",
 "The sign gives the direction. The size gives the strength."],
 ch="Reading r", head="Reading the correlation, r", cols=["r", "Meaning", "Example"], widths=[2.4, 5.2, 4.6],
 rows=[["Near +1", "Up together, along a line", "Hours studied and score"], ["Near -1", "One up, the other down", "Hours of TV and score"], ["Near 0", "No straight-line link", "Shoe size and score"]])
add("big", ["The recipe uses z-scores. Standardise both variables. Multiply the two z-scores of each example. Then take the mean of those products.",
 "If both values tend to be above their means together, and below together, the products are positive, and r is positive.",
 "If one tends to be above when the other is below, the products are negative, and so is r."],
 ch="The recipe", head="Correlation: the recipe", text="r  =  mean of  ( z of x  ×  z of y )", sub="Both above, or both below, their means: positive", sc=0.9)
add("bullets", ["Correlation is useful in A I, and it is also a trap.",
 "It is useful for choosing features. A feature that is strongly correlated with the target will help a model. Two features that are almost perfectly correlated with each other carry the same information twice.",
 "The trap is this: correlation is not causation.",
 "Ice cream sales and drowning accidents are correlated. Ice cream does not cause drowning. Both rise in hot weather.",
 "A model only ever learns correlations. It will happily use a pattern that holds in the training data for the wrong reason. Spotting those is the engineer's job."],
 ch="Use it, but carefully", head="Correlation: use it, but carefully",
 items=["Features correlated with the target help", "Two near-identical features: one is enough", "Correlation is not causation", "A model learns correlations, right or wrong"])
worked(5, "compute a correlation", "Four data points:\nx = 1, 2, 3, 4   and   y = 2, 4, 5, 9\nFind the correlation r.", "z-scores, products, mean",
 ["Let's work through an example. There are four data points. x is one, two, three, four. y is two, four, five, nine.",
  "We'll compute the correlation by hand."])
add("table", ["Step by step.",
 "x has a mean of two point five, and a standard deviation of one point one two. So its z-scores are minus one point three four, minus zero point four five, and the same two with a plus sign.",
 "y has a mean of five, and a standard deviation of two point five five. Its z-scores are minus one point one eight, minus zero point three nine, zero, and one point five seven.",
 "Multiply each pair. One point five eight, zero point one eight, zero, and two point one. Every product is positive or zero: the two variables rise together.",
 "The mean of the products is zero point nine six five. A strong positive correlation."],
 ch="Step by step", head="Step by step: z-scores, then products", cols=["x", "y", "z of x", "z of y", "Product"], widths=[1.6, 1.6, 2.6, 2.6, 2.8],
 rows=[["1", "2", "-1.34", "-1.18", "1.58"], ["2", "4", "-0.45", "-0.39", "0.18"], ["3", "5", "0.45", "0", "0"], ["4", "9", "1.34", "1.57", "2.10"], ["Mean", "—", "—", "—", "r = 0.965"]])
code("The program", ["Here is the program.",
 "Both variables are standardised, exactly as in Lesson 3.",
 "The products of the z-scores.",
 "Their mean is zero point nine six five.",
 "And Num pie's own function, corr coef, agrees. It returns a small table, and we read the entry for x against y."],
 ["import numpy as np", "x = np.array([1, 2, 3, 4])", "y = np.array([2, 4, 5, 9])", "zx = (x - x.mean()) / x.std()", "zy = (y - y.mean()) / y.std()", "print(np.round(zx * zy, 2))", "print(round(np.mean(zx * zy), 3))", "print(round(np.corrcoef(x, y)[0, 1], 3))"], ["[1.58 0.18 0.   2.1 ]", "0.965", "0.965"],
 [None, {"hl": [3, 4], "note": "z-scores"}, {"hl": [5], "out": 1}, {"hl": [6], "out": 2, "note": "r = mean of the products"}, {"hl": [7], "out": 3, "note": "NumPy agrees"}], ch="The program", side=True, maxh=5.6, csc=0.75)
tips(["Result: r = 0.965, a strong positive correlation", "Tip: always draw the scatter plot as well", "Tip: r only measures straight-line relationships"],
 ["The result: r is zero point nine six five. A strong positive correlation.",
  "A tip. Always draw the scatter plot as well. One number can hide a lot.",
  "Another tip. r only measures straight-line relationships. A perfect curve, such as a U shape, can have a correlation of zero."])
mistakes(["Reading correlation as cause and effect", "Trusting r from a handful of points", "Letting one outlier create, or destroy, a correlation"],
 ["Three mistakes to avoid.", "First, reading a correlation as cause and effect.",
  "Second, trusting r from a handful of points. With four points, as here, it is only a rough estimate. That is Lesson 4.",
  "Third, letting a single outlier create a correlation, or destroy one."])
practice("As the temperature rises, a shop\nsells fewer cups of hot chocolate.\nIs r positive, negative, or near zero?\nCan r be -1.5?",
 "Negative: one goes up, the other goes down.\nNo: r is always between -1 and 1.",
 ["Your turn.", "As the temperature rises, a shop sells fewer cups of hot chocolate. Is the correlation positive, negative, or near zero? And can r be minus one point five?", "Pause and think.",
  "Negative. And no.", "One variable goes up while the other goes down, so r is negative. And r is always between minus one and one. A value outside that range means a calculation error."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 7 together with one complete program.", "It takes a small, messy dataset, and gets it ready for a model. This is the first thing a machine learning engineer does with any new data."],
 ch="Putting Unit 7 together: get a dataset ready for a model", tag="Putting Unit 7 together", color="#ffd166", title="Get a Dataset Ready for a Model", sub="clean, summarise, standardise")
add("flow", ["Here is the problem. We have eight houses. For each one, we know its size in square metres, its age in years, and its price in thousands. We want to predict the price. But first, we must check the data.",
 "The plan has four steps. First, compare the mean and the median of the price. That is Lesson 1.",
 "Second, compute z-scores, and remove any outlier. Lessons 2 and 3.",
 "Third, measure how each feature correlates with the price. Lesson 5.",
 "Fourth, standardise the features, so that a model can train on them.",
 "And all along, remember Lesson 4: eight houses is a tiny sample."],
 ch="The problem", head="The problem: is this data ready?", steps=["1. Mean\nand median", "2. z-scores,\nremove outliers", "3. Correlation\nwith the price", "4. Standardise\nthe features"], note="Columns: size, age, price", at=[1, 2, 3, 4, 5])
code("Step 1: mean and median", ["Step one. Each row of the array is one house: size, age, price.",
 "The price is the last column.",
 "Its mean is three hundred and twenty-one. Its median is two hundred and fifty-six. That is a big gap. Something is pulling the mean up."],
 ["price = data[:, 2]", "print(round(price.mean()), np.median(price))"], ["321 256.0"],
 [None, {"hl": [0], "note": "Column 2: the price"}, {"hl": [1], "out": 1, "note": "Mean 321, median 256: suspicious"}], ch="Step 1: mean and median", pre=DATA)
code("Step 2: find the outlier", ["Step two. The z-score of every price.",
 "Seven of them are between minus one and plus one. But the seventh house has a z-score of two point six. Its price is nine hundred, for a house of seventy-five square metres. That is almost certainly a typing error.",
 "This line keeps only the rows whose z-score is below two in size. Seven houses remain."],
 ["z = (price - price.mean()) / price.std()", "print(np.round(z, 1))", "data = data[np.abs(z) < 2]", "print(len(data))"], ["[-0.8 -0.5 -0.5 -0.3 -0.3  0.1  2.6 -0.3]", "7"],
 [None, {"hl": [0, 1], "out": 1, "note": "One z-score stands out: 2.6"}, {"hl": [2, 3], "out": 2, "note": "Keep |z| < 2"}], ch="Step 2: find the outlier", pre=DATA + ["price = data[:, 2]"])
code("The complete program, running", ["Here is the complete program, and a real run.",
 "The first two lines of output are the ones we just saw: the mean and the median, and the largest z-score, two point six.",
 "After the outlier is removed, the loop takes each feature in turn. It prints its mean, and its correlation with the price.",
 "Size has a correlation of zero point nine seven with the price. Bigger houses cost more, almost along a line. Age has minus zero point five one: older houses tend to be cheaper, but less reliably.",
 "Then the two feature columns are standardised, each with its own mean and standard deviation. Axis zero means: column by column.",
 "The first two rows are now z-scores. And both columns have a standard deviation of one. The data is clean, understood, and on a common scale. It is ready for a model."],
 DATA + ["price = data[:, 2]", "print(round(price.mean()), np.median(price))", "z = (price - price.mean()) / price.std()", "print(z.max().round(1))", "data = data[np.abs(z) < 2]", "size, age, price = data.T", "for name, c in [(\"size\", size), (\"age\", age)]:", "    r = np.corrcoef(c, price)[0, 1]", "    print(name, c.mean().round(1), r.round(2))", "X = data[:, :2]", "Xs = (X - X.mean(axis=0)) / X.std(axis=0)", "print(np.round(Xs[:2], 2))", "print(Xs.std(axis=0).round(2))"],
 ["321 256.0", "2.6", "size 76.4 0.97", "age 15.7 -0.51", "[[-1.63  1.64]", " [-1.01 -1.23]]", "[1. 1.]"],
 [None, {"hl": [5, 6, 7, 8], "out": 2}, {"hl": [9, 10, 11, 12, 13]}, {"hl": [11, 12, 13], "out": 4}, {"hl": [14, 15]}, {"hl": [16, 17], "out": 7}], ch="The complete program", side=True, maxh=6.2, y=-0.6, csc=0.75)
add("bullets", ["Look at what a few statistics told us.",
 "The gap between the mean and the median said: check for outliers.",
 "The z-scores found the bad row. With it, the correlation between size and price would have been badly distorted.",
 "The correlations said which feature matters most: size.",
 "And standardising put square metres and years on the same scale. In real projects, this stage is called exploratory data analysis. Skipping it is the most common reason that a model fails."],
 ch="What the statistics told us", head="What the statistics told us",
 items=["Mean far from median: look for outliers", "z-scores: found the bad row", "Correlation: size matters most", "Standardised: ready for gradient descent"])
add("table", ["Here are the key terms from this unit.",
 "The mean is the average, and the median is the middle value.",
 "The standard deviation is the typical distance from the mean.",
 "The normal distribution is the bell curve: sixty-eight percent within one standard deviation, ninety-five within two.",
 "A z-score counts standard deviations from the mean.",
 "The standard error is how far a sample mean typically is from the truth.",
 "And the correlation measures how two variables move together, from minus one to one."],
 ch="Key terms from Unit 7", head="Key terms from Unit 7", cols=["Term", "Meaning"], widths=[4.2, 8.0],
 rows=[["Mean, median", "The average; the middle value"], ["Standard deviation, σ", "Typical distance from the mean"], ["Normal distribution", "The bell curve: 68%, 95%, 99.7%"], ["z-score", "(value - mean) / σ"], ["Standard error", "σ / √n: the error of a sample mean"], ["Correlation, r", "How two variables move together"]])
add("bullets", ["Here is Unit 7 in four lines.",
 "The mean and the median give the centre. The standard deviation gives the spread.",
 "Z-scores put every feature on the same scale.",
 "A dataset is a sample, and its error shrinks with the square root of its size.",
 "And correlation measures a relationship, but never proves a cause."],
 ch="Unit 7 in four lines", head="Unit 7 in four lines",
 items=["Centre: mean, median.  Spread: σ", "z-score: (value - mean) / σ", "Sample error: σ / √n", "Correlation: a link, not a cause"])
practice("A feature has a mean of 50\nand a standard deviation of 5.\nOne value is 70.\nWhat is its z-score? Would you check it?",
 "z = (70 - 50) / 5 = 4\nYes: beyond 3 standard deviations is very rare.",
 ["One last question for you.", "A feature has a mean of fifty, and a standard deviation of five. One value is seventy. What is its z-score? And would you check it?",
  "Pause and think.", "The z-score is four. Yes, check it.", "Seventy is twenty above the mean, which is four standard deviations. In a normal distribution, that happens less than once in ten thousand values. It is either an error, or something worth knowing about."], a_at=3)
add("outro", ["That's Unit 7 of Math for A I. You can now look at a dataset, and say what is typical, what varies, and what is strange.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, in Unit 8, we bring the whole course together, with the math inside a neural network."], next="Next: Unit 8, The Math Inside a Neural Network")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
