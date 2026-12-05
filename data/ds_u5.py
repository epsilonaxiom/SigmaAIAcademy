from ds_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, main, run
META = dict(
 slug="ds_u5", course=COURSE, unit_no=5, unit=UNITS[4],
 units=UNITS,
 title="Why the Average Can Lie: Mean, Median and Spread in Python | Data Science for AI Unit 5",
 summary="The average pay at this company is 35,250, yet 90 percent of the staff earn less than that. In this unit you learn the summary statistics every data scientist uses, and when each one tells the truth. You compare the mean, median and mode, measure spread with the range and standard deviation, use percentiles and the interquartile range to find outliers, and reveal patterns over time with groupby and rolling averages. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a complete comparison of two restaurants' delivery times to decide which one can promise delivery in 35 minutes. Every program shown was run, and the output on screen is real.",
 prev="Data Science for AI, Unit 4: Charts That Tell the Truth", next="Data Science for AI, Unit 6: Correlation vs Causation",
 tags="mean median mode, standard deviation python, percentiles pandas, interquartile range, outliers, rolling average pandas, summary statistics, descriptive statistics python, data science for beginners, statistics for AI, Sigma AI Academy",
 hashtags="#DataScience #Statistics #Python",
 thumb=("DATA SCIENCE  ·  UNIT 5", "AVERAGES", "CAN LIE", "mean, median and spread"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); k.setdefault("stack", True); _code(*a, **k)
PAY = ["import numpy as np, pandas as pd",
 "rng = np.random.default_rng(5)",
 "pay = np.r_[rng.normal(27000, 3000, 45).round(-2), rng.normal(48000, 6000, 4).round(-2), [410000]]",
 "staff = pd.Series(pay.astype(int), name='pay')"]
HOOK = ['print("mean:  ", round(staff.mean()))',
 'print("median:", round(staff.median()))',
 "below = (staff < staff.mean()).mean()",
 'print("below the mean:", f"{below:.0%}")']
MMM = ["print(round(staff.mean()))",
 "print(round(staff.median()))",
 "no_boss = staff[staff < 400000]",
 "print(round(no_boss.mean()))",
 "print(round(no_boss.median()))"]
MODE = ["sizes = pd.Series([8, 9, 9, 10, 9,",
 "                   11, 8, 9, 12, 10])",
 "print(sizes.mode().tolist())",
 "vc = sizes.value_counts()",
 "print(vc.head(3).to_string())"]
DEL = ["rng = np.random.default_rng(15)",
 "a = rng.normal(30, 3, 200).round(1)",
 "b = rng.normal(30, 11, 200).clip(8).round(1)",
 "d = pd.DataFrame({'Pasta Place': a, 'Burger Barn': b})"]
SPREAD = ["print(d.mean().round(1).to_string())",
 "spread = d.max() - d.min()",
 "print(spread.round(1).to_string())",
 "print(d.std().round(1).to_string())"]
PCTL = ["q = d.quantile([0.25, 0.5, 0.75, 0.9])",
 "print(q.round(1).to_string())"]
IQR = ["x = d['Burger Barn']",
 "q1, q3 = x.quantile([0.25, 0.75])",
 "iqr = q3 - q1",
 "lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr",
 'print("IQR:", round(iqr, 1))',
 'print("limits:", round(lo, 1), round(hi, 1))',
 "print(x[(x < lo) | (x > hi)].tolist())"]
LATE = ["late = (d > 40).mean() * 100",
 "print(late.round(1).to_string())"]
DESC = ["print(d.describe().round(1).to_string())"]
IQR2 = ["q1, q3 = staff.quantile([0.25, 0.75])",
 "iqr = q3 - q1",
 "lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr",
 'print("IQR:", iqr)',
 'print("limits:", lo, hi)',
 "out = staff[(staff < lo) | (staff > hi)]",
 "print(sorted(out.tolist()))"]
DAYS = ["rng = np.random.default_rng(7)",
 "idx = pd.date_range('2025-03-03', periods=63)",
 "t = np.arange(63)",
 "avg = 28 + 0.08 * t + 3 * (idx.day_of_week >= 5) + rng.normal(0, 1.5, 63)",
 "daily = pd.Series(avg.round(1), index=idx)"]
ROLL = ["r7 = daily.rolling(7).mean()",
 "print(daily.head(7).tolist())",
 "print(r7.iloc[[6, 34, 62]].round(1).tolist())"]
WK = ["wkend = daily.index.day_of_week >= 5",
 "m = daily.groupby(wkend).mean()",
 "print(m.round(1).to_string())"]
PROMISE = ["within = (d <= 35).mean() * 100",
 "print(within.round(1).to_string())",
 "print(d.quantile(0.9).round(1).to_string())"]
import numpy as _np
G = run(PAY + DEL + DAYS + ["r7 = daily.rolling(7).mean()"])
DA = [float(v) for v in G["daily"]]; R7 = [float(v) for v in G["r7"].round(2)]
HA = [int(v) for v in _np.histogram(G["d"]["Pasta Place"], range(5, 66, 5))[0]]
HB = [int(v) for v in _np.histogram(G["d"]["Burger Barn"], range(5, 66, 5))[0]]
PB = [int(v) for v in _np.histogram(G["staff"], [0, 25000, 30000, 35000, 50000, 500000])[0]]
LP = PAY[:2] + PAY[2:]
LD = PAY[:1] + DEL
LT = PAY[:1] + DAYS
BAL = ["p = d['Pasta Place']",
 'print("mean:  ", round(p.mean(), 1))',
 'print("median:", round(p.median(), 1))']
ONE = ["for name in d.columns:",
 "    x = d[name]",
 "    m, s = x.mean(), x.std()",
 "    inside = x.between(m - s, m + s).mean()",
 "    print(name, f'{inside:.0%}')"]
DOW = ["names = daily.index.day_name()",
 "dow = daily.groupby(names).mean().round(1)",
 "print(dow.sort_values().to_string())"]

# ---------------- Hook + intro
code("The average pay", ["Here's the pay of all fifty people at a small company. The company says the average pay is high. Let's check.",
 "The mean: thirty five thousand two hundred and fifty.",
 "The median: twenty six thousand four hundred. Almost nine thousand less.",
 "And ninety percent of the staff earn less than the mean. Only five people earn more, and one of them is the boss, on four hundred and ten thousand.",
 "Both numbers are averages. Both are correct. But only one describes a typical worker. In this video, you'll learn which summary to trust, and when."],
 ["# staff: pay of 50 people"] + HOOK, ["mean:   35250", "median: 26400", "below the mean: 90%"],
 [{}, {"hl": [1], "out": 1}, {"hl": [2], "out": 2}, {"hl": [3, 4], "out": 3}, {"out": 3}], ch="The average pay", pre=LP)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Data Science for AI, Unit 5: summary statistics and patterns.",
 "First, you'll compare the three kinds of average, the mean, the median and the mode, and learn when each one is fair.",
 "Then you'll measure spread, with the range and the standard deviation.",
 "Next, you'll use percentiles to describe whole distributions, and to find outliers.",
 "And finally, you'll find patterns over time, with group summaries and rolling averages.",
 "After each lesson, we work through an example together, step by step, with real code and real output."],
 ch="Introduction", course=COURSE, unit="Unit 5: Summary Statistics and Patterns",
 topics=["1  Mean, median and mode", "2  Measuring spread", "3  Percentiles and outliers", "4  Patterns over time"], at=[2, 3, 4, 5])
add("bullets", ["A summary statistic is a single number that describes a whole column of data.",
 "They're useful because nobody can read thousands of values. One or two good numbers can tell the story.",
 "But a summary always throws information away. The trick is choosing summaries that keep the part of the story you care about.",
 "For AI, summaries are everywhere: in checking data before training, in scaling features, and in reporting how well a model performs."],
 ch="What summaries do", head="What summary statistics do",
 items=["One number for a column", "Nobody reads thousands of values", "Every summary loses something", "Everywhere in AI"])

# ---------------- Lesson 1
section(1, "Mean, Median and Mode", "three kinds of average",
 ["Lesson 1. Mean, median and mode.", "The word average can mean three different things. Let's meet all three."], "Lesson 1: Mean, median and mode")
add("table", ["Here are the three averages.",
 "The mean adds up every value and divides by how many there are. It uses every value, so extreme values pull it strongly.",
 "The median is the middle value when you sort them. Half the values are below it, and half above, so extremes barely move it.",
 "The mode is the most common value. It's the only average that works for categories, like the most popular colour."],
 ch="Three averages", head="Three kinds of average", cols=["Average", "Meaning", "pandas"], widths=[2.6, 5.0, 4.6],
 rows=[["Mean", "Sum / count", ".mean()"], ["Median", "Middle value", ".median()"], ["Mode", "Most common", ".mode()"]])
add("bullets", ["So when should you use each one?",
 "Use the mean when the values are fairly balanced, without a long tail, like heights or exam marks in a big class.",
 "Use the median when there's a long tail, or a few extreme values, like pay, house prices or trip lengths.",
 "Use the mode for categories, or for counts where the most common value matters, like the most common shoe size a shop should stock."],
 ch="Which average?", head="Which average when?",
 items=["Mean: balanced data", "Median: long tails", "Mode: categories", "Pick by the shape"])
add("bullets", ["The shape of the data decides which average is fair, so it's worth knowing two words for shape.",
 "Data is skewed right when it has a long tail of big values, like pay, house prices, or the time people spend on a website. The mean sits above the median.",
 "Data is skewed left when the long tail is of small values, like marks on an easy test, where most people score high. Then the mean sits below the median.",
 "So comparing the mean and median tells you which way the data leans, even before you draw a chart."],
 ch="Skewed data", head="Skewed data",
 items=["Right skew: tail of big values", "Mean above median", "Left skew: tail of small values", "Mean below median"])
worked(1, "the company pay", "Compare the mean and median pay with\nand without the boss, then find the\nmode of a set of class sizes.", "measure, remove, compare",
 ["Let's work through an example. We'll see exactly how much one person moves each average.",
  "Then we'll find a mode."])
code("One person's effect", ["The mean and median of all fifty people, as before: thirty five thousand two hundred and fifty, and twenty six thousand four hundred.",
 "Now we remove the boss, by keeping only pay below four hundred thousand.",
 "Without the boss, the mean falls to twenty seven thousand six hundred and two. One person was adding over seven thousand six hundred to it.",
 "The median barely moves, from twenty six thousand four hundred to twenty six thousand three hundred. That's what we mean when we say the median is robust."],
 ["# staff loaded as before"] + MMM, ["35250", "26400", "27602", "26300"],
 [{"hl": [1, 2], "out": 2}, {"hl": [3]}, {"hl": [4], "out": 3}, {"hl": [5], "out": 4}], ch="One person's effect", pre=LP)
add("chart", ["Here's how the pay is spread across the fifty people.",
 "Forty one people earn under thirty thousand. Only five earn more than the mean, including the boss in the last group.",
 "The mean sits in the fourth group, above almost everybody, because the boss's pay drags it up.",
 "When a chart has a long tail like this, the median is the fairer description of a typical person."],
 ch="The pay spread", head="How many people earn each amount?", chart="bar", xr=[0, 6, 1], yr=[0, 30, 5],
 cats=["under 25k", "25-30k", "30-35k", "35-50k", "over 50k"], series=[dict(y=PB)], vals=True, xl=8.8, x=-1.6,
 steps=[{"series": [0]}, {"hl": [0, 1], "note": "41 under 30k"}, {"hl": [3], "note": "Mean: 35,250"}, {"note": "Median: fairer"}])
code("The mode", ["Here are the sizes of ten tutor groups.",
 "Mode gives the most common value. It returns a list, because there can be a tie.",
 "The mode is nine.",
 "Value counts shows why: nine appears four times, more than any other size. If you were ordering desks for a new group, nine would be the safest guess."],
 MODE[:1] + MODE[1:], ["[9]", "9     4", "8     2", "10    2"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"out": 1}, {"hl": [3, 4], "out": 4}], ch="The mode", pre=PAY[:1])
code("When they agree", ["For balance, here's a column without a long tail: Pasta Place's delivery times, which you'll meet properly in Lesson 2.",
 "The mean is thirty point two minutes.",
 "The median is thirty point four. Almost exactly the same.",
 "When the data is balanced, the mean and median agree, and either one is fine. It's only when they disagree that you need to think hard about which to use."],
 ["# d: delivery times (Lesson 2)"] + BAL, ["mean:   30.2", "median: 30.4"],
 [{"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"out": 2}], ch="When they agree", pre=LD)
add("table", ["Step by step.", "With everyone, the mean was nearly nine thousand above the median.",
 "Removing one person cut the mean by over seven thousand, but moved the median by just one hundred.",
 "And the mode answered a different question: not the middle, but the most common value."],
 ch="Step by step", head="Step by step: averages", cols=["Summary", "All 50", "Without boss"], widths=[3.4, 4.4, 4.4],
 rows=[["Mean", "35,250", "27,602"], ["Median", "26,400", "26,300"], ["Mode (groups)", "9", ""]])
tips(["Result: the median describes typical pay", "Tip: report mean and median", "Tip: a big gap means a tail"],
 ["The result: for pay, the median describes a typical worker far better than the mean.",
  "A tip. When in doubt, report both the mean and the median. Together they say more than either alone.",
  "Another tip. A big gap between the mean and median is a warning sign: there's a long tail or some extreme values."])
mistakes(["Mean for skewed data", "Median for categories", "Removing values to fix the mean"],
 ["Three mistakes to avoid.", "First, quoting the mean for data with a long tail, like pay or house prices.",
  "Second, trying to take a median of categories, like colours. Use the mode.",
  "Third, deleting real extreme values just to make the mean look nicer. The boss is real. Choose a better summary instead."])
practice("House prices: 200k, 210k, 220k, 230k\nand 2.4m. Which average describes a\ntypical house?",
 "The median: 220k.\n(The mean is 652k.)",
 ["Your turn.", "Five house prices: two hundred thousand, two hundred and ten, two hundred and twenty, two hundred and thirty thousand, and two point four million. Which average describes a typical house?", "Pause and think.",
  "The median, two hundred and twenty thousand. The mean is six hundred and fifty two thousand, higher than four of the five houses.", "Long tail, use the median."], a_at=3)

# ---------------- Lesson 2
section(2, "Measuring Spread", "range and standard deviation",
 ["Lesson 2. Measuring spread.", "Two sets of data can have exactly the same average, and still be completely different. Spread tells them apart."], "Lesson 2: Measuring spread")
add("bullets", ["Spread measures how far the values stray from the centre.",
 "The range is the simplest: the largest value minus the smallest. It's easy to understand, but a single extreme value can change it completely.",
 "The standard deviation is the typical distance of a value from the mean. Small means the values cluster tightly, and big means they're scattered.",
 "For roughly bell-shaped data, about two thirds of the values lie within one standard deviation of the mean."],
 ch="What spread means", head="Measuring spread",
 items=["Range: max minus min", "Easily moved by one value", "Std: typical distance from mean", "About 2/3 within one std"])
add("bullets", ["How is the standard deviation actually calculated? It takes four steps.",
 "First, find how far each value is from the mean. Then square those distances, so values below the mean don't cancel out values above it.",
 "Next, average the squared distances. Pandas divides by one less than the count, a small correction for samples. The result is the variance, measured in squared units, like squared minutes, which are hard to picture.",
 "Finally, take the square root of the variance, which brings it back to the original units. That's the standard deviation. Pandas does all of this in one call to s t d."],
 ch="How std works", head="How the standard deviation works",
 items=["Distance from the mean", "Square the distances", "Average: the variance", "Square root: the std"])
worked(2, "two restaurants", "Two restaurants each made 200\ndeliveries. Compare their average\ndelivery times and their spread.", "centre, then spread",
 ["Let's work through an example, with a food delivery app. The data holds two hundred delivery times, in minutes, for each of two restaurants: Pasta Place and Burger Barn.",
  "First the centre, then the spread."])
code("Same mean, different spread", ["First the mean delivery time for each restaurant: thirty point two minutes for both. Identical.",
 "Next the range. Pasta Place: fourteen point three minutes between its fastest and slowest delivery. Burger Barn: fifty one minutes.",
 "And the standard deviation: three minutes for Pasta Place, and ten point seven for Burger Barn.",
 "Same average, but Burger Barn is more than three times as unpredictable. A customer at Pasta Place knows roughly when their food will arrive. A Burger Barn customer doesn't."],
 ["# d: 200 delivery times each"] + SPREAD, ["Pasta Place    30.2", "Burger Barn    30.2", "Pasta Place    14.3", "Burger Barn    51.0", "Pasta Place     3.0", "Burger Barn    10.7"],
 [{"hl": [1], "out": 2}, {"hl": [2, 3], "out": 4}, {"hl": [4], "out": 6}, {"out": 6}], ch="Same mean, different spread", pre=LD)
add("chart", ["Here are both restaurants as histograms, in bins of five minutes.",
 "Pasta Place, in the first colour, is a tall, narrow spike. Almost every delivery takes between twenty five and thirty five minutes.",
 "Burger Barn is low and wide, from under ten minutes to nearly an hour.",
 "The means are identical, but the experience for customers is completely different. That difference is exactly what the standard deviation measures."],
 ch="Two shapes", head="Delivery times (minutes)", chart="bar", xr=[0, 13, 1], yr=[0, 100, 20],
 cats=[str(v) for v in range(5, 65, 5)], series=[dict(y=HA, label="Pasta Place"), dict(y=HB, label="Burger Barn")], bw=0.98, xl=9.0, x=-1.5, xlabel="minutes (bin start)",
 steps=[{"series": [0, 1]}, {"note": "Pasta: tight spike"}, {"note": "Burger: wide spread"}, {"note": "Std measures this"}])
code("Within one std", ["Let's test the two thirds rule. For each restaurant, we find the mean and standard deviation.",
 "Between gives true for deliveries within one standard deviation of the mean, and the mean of those gives the share.",
 "Pasta Place: sixty six percent. Burger Barn: sixty five percent.",
 "Both about two thirds, just as the rule says. So for Pasta Place, two thirds of deliveries arrive within three minutes of thirty, and for Burger Barn, only within about eleven minutes."],
 ["# d loaded as before"] + ONE, ["Pasta Place 66%", "Burger Barn 65%"],
 [{"hl": [1, 2, 3]}, {"hl": [4, 5]}, {"out": 2}, {"out": 2}], ch="Within one std", pre=LD)
add("table", ["Step by step.", "The means were identical, at thirty point two minutes, so the average alone said the restaurants were the same.",
 "The range and the standard deviation both said Burger Barn is far more variable.",
 "And the histograms showed what those numbers mean in practice: one restaurant is predictable, and the other isn't."],
 ch="Step by step", head="Step by step: spread", cols=["Measure", "Pasta Place", "Burger Barn"], widths=[3.6, 4.3, 4.3],
 rows=[["Mean", "30.2", "30.2"], ["Range", "14.3", "51.0"], ["Std", "3.0", "10.7"]])
tips(["Result: same mean, 3.5x the spread", "Tip: always pair centre with spread", "Tip: std has the same units"],
 ["The result: the same average hid a huge difference in reliability.",
  "A tip. Never report an average on its own. Always pair it with a measure of spread.",
  "Another tip. The standard deviation is in the same units as the data, here minutes, so you can explain it in plain words."])
mistakes(["Average without spread", "Trusting the range", "Std for long tails"],
 ["Three mistakes to avoid.", "First, comparing groups by their averages alone, as if spread didn't exist.",
  "Second, relying on the range. One lost delivery could double it overnight.",
  "Third, using the standard deviation for data with a long tail, like pay. Like the mean, it's pulled by extremes. Percentiles, coming next, work better."])
practice("Two classes both average 65%. Class A\nhas std 4, class B has std 15. Which\nclass has more very low marks?",
 "Class B: its marks spread\nmuch further from 65%.",
 ["Your turn.", "Two classes both average sixty five percent. Class A has a standard deviation of four, and class B fifteen. Which class probably has more very low marks?", "Pause and think.",
  "Class B. Its marks spread much further from the average, in both directions.", "Bigger spread, more extremes."], a_at=3)

# ---------------- Lesson 3
section(3, "Percentiles and Outliers", "describing the whole distribution",
 ["Lesson 3. Percentiles and outliers.", "Percentiles let you describe any point in the data, not just the middle."], "Lesson 3: Percentiles and outliers")
add("bullets", ["A percentile tells you the value below which a given share of the data falls.",
 "The twenty fifth percentile, also called the first quartile, has a quarter of the values below it. The fiftieth percentile is the median.",
 "The seventy fifth percentile is the third quartile, and the ninetieth percentile has nine out of ten values below it.",
 "In pandas, quantile does this, with shares between zero and one, so zero point nine means the ninetieth percentile."],
 ch="What percentiles are", head="Percentiles",
 items=["25th: first quartile", "50th: the median", "75th: third quartile", "quantile(0.9) = 90th"])
add("bullets", ["Percentiles also give a standard way to flag outliers, called the I Q R rule.",
 "The interquartile range, or I Q R, is the third quartile minus the first. It's the width of the middle half of the data.",
 "Any value more than one and a half I Q Rs below the first quartile, or above the third, is flagged as an outlier.",
 "Remember from Unit 3: an outlier is unusual, not necessarily wrong. The rule tells you where to look, not what to delete."],
 ch="The IQR rule", head="The IQR rule for outliers",
 items=["IQR = Q3 - Q1", "Middle half of the data", "Beyond 1.5 IQR: outlier", "Unusual, not wrong"])
add("bullets", ["Percentiles are everywhere in technology and AI.",
 "Engineers describe how fast a website or an AI model responds with percentiles, like p ninety five: ninety five percent of requests are faster than this.",
 "They use high percentiles because the average hides the slow requests that make users give up.",
 "Children's growth charts, exam results and salary surveys all use percentiles too, because they describe where you stand among everyone else."],
 ch="Percentiles in practice", head="Percentiles in practice",
 items=["p95 response times", "Averages hide slow requests", "Growth charts, exams, pay", "Where you stand"])
worked(3, "deliveries and pay", "Find the delivery percentiles for both\nrestaurants, then use the IQR rule on\nthe company pay.", "percentiles, then outliers",
 ["Let's work through an example. Percentiles first, for the restaurants.",
  "Then the I Q R rule, on the pay data from Lesson 1."])
code("Delivery percentiles", ["Quantile with a list gives several percentiles at once, for both restaurants.",
 "The medians match: thirty point four minutes each.",
 "But look at the ninetieth percentile. At Pasta Place, nine out of ten deliveries arrive within thirty four point two minutes. At Burger Barn, it's forty three point two.",
 "So the slowest ten percent of Burger Barn's customers wait at least forty three minutes. Percentiles describe the customers who matter most for complaints."],
 ["# d loaded as before"] + PCTL, ["      Pasta Place  Burger Barn", "0.25         27.9         22.8", "0.50         30.4         30.4", "0.75         32.2         37.8", "0.90         34.2         43.2"],
 [{"hl": [1], "out": 1}, {"out": 3}, {"hl": [2], "out": 5}, {"out": 5}], ch="Delivery percentiles", pre=LD)
code("Outliers in pay", ["We find the first and third quartiles of pay, and the I Q R between them: four thousand five hundred.",
 "The limits are one and a half I Q Rs beyond each quartile: from seventeen thousand three hundred and fifty, to thirty five thousand three hundred and fifty.",
 "Then we keep the values outside those limits.",
 "Five outliers: the boss, but also four managers on thirty six to forty eight thousand. They aren't errors. Most of the staff earn very similar pay, so anyone paid a little more stands out. The rule found the tail, and it's our job to explain it."],
 ["# staff loaded as before"] + IQR2, ["IQR: 4500.0", "limits: 17350.0 35350.0", "[36100, 46600, 48200, 48300, 410000]"],
 [{"hl": [1, 2, 4], "out": 1}, {"hl": [3, 5], "out": 2}, {"hl": [6]}, {"hl": [7], "out": 3}], ch="Outliers in pay", pre=LP)
add("table", ["Step by step.", "The quartiles showed that Burger Barn's middle half of deliveries spans fifteen minutes, against just four for Pasta Place.",
 "The ninetieth percentiles showed the slow end: thirty four against forty three minutes.",
 "And the I Q R rule flagged five unusually high salaries, all real. Percentiles described each dataset far better than a single average."],
 ch="Step by step", head="Step by step: percentiles", cols=["Measure", "Finding"], widths=[4.6, 7.6],
 rows=[["Middle half", "Pasta 4.3 min, Burger 15.0 min"], ["90th percentile", "Pasta 34.2, Burger 43.2"], ["IQR rule (pay)", "5 high earners flagged"]])
tips(["Result: percentiles show the slow tail", "Tip: the 90th for promises", "Tip: investigate, don't delete"],
 ["The result: percentiles showed which restaurant leaves customers waiting.",
  "A tip. Use a high percentile, like the ninetieth, when you make a promise. It tells you what nearly everyone will experience.",
  "Another tip. When the I Q R rule flags outliers, investigate them. Only delete a value if you can show it's impossible."])
mistakes(["Percent vs percentile", "Deleting flagged values", "Percentiles from tiny samples"],
 ["Three mistakes to avoid.", "First, mixing up percent and percentile. Scoring in the ninetieth percentile doesn't mean scoring ninety percent.",
  "Second, deleting every value the I Q R rule flags. The rule finds unusual values, not wrong ones.",
  "Third, trusting a ninety ninth percentile from twenty values. You need plenty of data for extreme percentiles."])
practice("Your test score is at the 80th\npercentile. What does that mean?",
 "80% of scores were lower\nthan yours.",
 ["Your turn.", "Your test score is at the eightieth percentile. What does that mean?", "Pause and think.",
  "Eighty percent of the scores were lower than yours. It says nothing about what percent of the questions you got right.", "Percentile is position, not percent correct."], a_at=3)

# ---------------- Lesson 4
section(4, "Patterns Over Time", "group summaries and rolling averages",
 ["Lesson 4. Patterns over time.", "Daily numbers jump around. Let's find the patterns hiding underneath the noise."], "Lesson 4: Patterns over time")
add("bullets", ["Data collected over time usually mixes three things.",
 "A trend: a slow rise or fall over weeks or months. A cycle: a pattern that repeats, like busier weekends.",
 "And noise: random ups and downs from day to day, that don't mean anything on their own.",
 "Group summaries reveal cycles, and rolling averages smooth away the noise, so the trend shows through."],
 ch="Trend, cycle, noise", head="Trend, cycle and noise",
 items=["Trend: slow change", "Cycle: repeats (weekends)", "Noise: random daily jumps", "Groupby and rolling"])
add("bullets", ["A rolling average, also called a moving average, replaces each day with the average of a window of recent days.",
 "With a seven day window, each value is the mean of that day and the six before it. Every day of the week appears exactly once in each window, so the weekly cycle cancels out.",
 "In pandas, it's rolling seven, then mean. The first six values are missing, because there aren't seven days yet.",
 "You've seen this in the news, in charts of seven day averages. Now you know how they're made."],
 ch="Rolling averages", head="Rolling averages",
 items=["Mean of a moving window", "7 days: weekly cycle cancels", "rolling(7).mean()", "First 6 values missing"])
add("bullets", ["Why does this matter for AI? Because many AI models learn from data collected over time.",
 "If you train a model on summer data only, it learns summer patterns, and it may fail in winter. Spotting cycles tells you what your training data must cover.",
 "Trends matter too. A model trained on last year's prices or delivery times may be out of date if things have been steadily changing.",
 "So before training any model on time-based data, look for the trend, the cycles and the noise, just as we're about to do."],
 ch="Time and AI", head="Why time patterns matter for AI",
 items=["Training data must cover cycles", "Summer-only data fails in winter", "Trends make models go stale", "Check before training"])
worked(4, "Burger Barn over time", "Burger Barn's average delivery time\nfor each of 63 days. Is there a weekly\ncycle? Is there a trend?", "cycle, then trend",
 ["Let's work through an example. We have Burger Barn's average delivery time for each day, over nine weeks in spring.",
  "First we'll check for a weekly cycle, then smooth out the noise to look for a trend."])
code("The weekly cycle", ["Day of week gives zero for Monday up to six for Sunday, so greater than or equal to five marks the weekend.",
 "We group the daily averages by that true or false value.",
 "Weekdays average thirty point two minutes.",
 "Weekends average thirty three. That's nearly three minutes slower, probably because of more orders. That's a cycle: it repeats every week."],
 ["# daily: 63 days of averages"] + WK, ["False    30.2", "True     33.0"],
 [{"hl": [1]}, {"hl": [2, 3]}, {"out": 1}, {"out": 2}], ch="The weekly cycle", pre=LT)
code("Day by day", ["We can split the cycle further, by each day of the week. Day name gives Monday, Tuesday and so on.",
 "We group by those names, take the mean, and sort from fastest to slowest.",
 "Thursday is the fastest day, at twenty nine point eight minutes, and the other weekdays are close behind.",
 "Saturday and Sunday are clearly slowest, at thirty two point six and thirty three point four. So the cycle really is a weekend effect, not a gradual change through the week."],
 ["# daily loaded as before"] + DOW, ["Thursday     29.8", "Wednesday    30.2", "Friday       30.3", "Monday       30.4", "Tuesday      30.5", "Saturday     32.6", "Sunday       33.4"],
 [{"hl": [1]}, {"hl": [2, 3]}, {"out": 5}, {"out": 7}], ch="Day by day", pre=LT)
code("The trend", ["Rolling seven, then mean, gives the seven day average for every day.",
 "The first week of raw values jumps around: from twenty six point nine up to thirty one point six, within just seven days.",
 "The rolling average is much calmer. We print it after the first week, in the middle, and on the last day.",
 "Twenty eight point six, then thirty point eight, then thirty three point nine. Underneath the noise, delivery times rose by over five minutes in nine weeks."],
 ["# daily loaded as before"] + ROLL, ["[28.0, 28.5, 27.7, 26.9, 27.6, 29.9, 31.6]", "[28.6, 30.8, 33.9]"],
 [{"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3]}, {"out": 2}], ch="The trend", pre=LT)
add("chart", ["Here's the whole picture. The first line shows the raw daily averages, and the second line shows the seven day rolling average.",
 "The raw line zigzags, with a bump every weekend.",
 "The rolling average smooths that out, and reveals a steady climb from about twenty nine minutes to about thirty four.",
 "Looking at any single day, you'd never be sure. The rolling average makes the trend impossible to miss. Burger Barn is getting slower."],
 ch="Raw vs rolling", head="Burger Barn: daily average delivery (minutes)", chart="line", xr=[0, 63, 7], yr=[20, 40, 5], cut=True,
 series=[dict(x=list(range(1, 64)), y=DA, label="Daily"), dict(x=list(range(7, 64)), y=R7[6:], label="7-day average")], xl=8.6, x=-1.8, xlabel="day",
 steps=[{"series": [0]}, {"note": "Weekend bumps"}, {"series": [1], "note": "Steady climb"}, {"note": "Getting slower"}])
add("table", ["Step by step.", "Grouping by weekend found the cycle: weekends are about three minutes slower.",
 "The rolling average removed both the cycle and the noise.",
 "And it revealed a trend of more than five minutes over nine weeks. Each tool answered a different question about the same data."],
 ch="Step by step", head="Step by step: patterns", cols=["Tool", "Found"], widths=[4.6, 7.6],
 rows=[["groupby(weekend)", "Cycle: weekends +2.8 min"], ["rolling(7).mean()", "Noise removed"], ["Compare start and end", "Trend: +5.3 min in 9 weeks"]])
tips(["Result: a cycle and a rising trend", "Tip: match the window to the cycle", "Tip: zoom lines honestly"],
 ["The result: weekends are slower, and on top of that, every week is getting slower.",
  "A tip. Match the rolling window to the cycle. For a weekly cycle, use seven days. For a yearly cycle in monthly data, use twelve.",
  "Another tip. This line chart zooms in, from twenty to forty minutes, so it's marked with a cut on the axis. As you learned in Unit 4, lines may zoom, but must say so."])
mistakes(["Reacting to one day", "Wrong window size", "Hiding the raw data"],
 ["Three mistakes to avoid.", "First, reacting to a single bad day. One day is mostly noise.",
  "Second, picking a window that doesn't match the cycle, like five days for a weekly pattern, which leaves a wobble in the line.",
  "Third, showing only the smoothed line. Keep the raw data visible, so readers can see how much noise there was."])
practice("Daily website visits have a weekly\ncycle. What rolling window would you\nuse to see the trend?",
 "7 days:\nvisits.rolling(7).mean()",
 ["Your turn.", "Daily visits to a website have a weekly cycle. What rolling window would you use to see the trend?", "Pause and think.",
  "Seven days. Visits dot rolling seven dot mean.", "Match the window to the cycle."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "the 35-minute promise",
 ["Now, let's put the whole unit together.", "The delivery app wants to add a badge, delivered in thirty five minutes or less, to one restaurant. Which one has earned it?"], "The whole unit: the 35-minute promise")
add("bullets", ["Here's the plan, using every tool from this unit.",
 "First, the full summary from describe, which puts centre and spread side by side.",
 "Second, the share of deliveries that actually arrive within thirty five minutes, which is what the badge promises.",
 "And third, the percentiles and the trend, to check whether the promise will still hold next month."],
 ch="The plan", head="The plan",
 items=["describe(): centre and spread", "Share within 35 minutes", "90th percentile", "Is it getting worse?"])
code("The full summary", ["Describe gives eight summaries at once for both restaurants.",
 "Count, mean and the fifty percent row match closely: two hundred deliveries, and about thirty minutes for both.",
 "Standard deviation: three against ten point seven. Minimum and maximum: twenty two point eight to thirty seven point one, against eight to fifty nine.",
 "On averages alone, the app couldn't choose. On spread, Pasta Place is clearly the more reliable restaurant."],
 ["# d loaded as before"] + DESC, ["       Pasta Place  Burger Barn", "count        200.0        200.0", "mean          30.2         30.2", "std            3.0         10.7", "min           22.8          8.0", "25%           27.9         22.8", "50%           30.4         30.4", "75%           32.2         37.8", "max           37.1         59.0"],
 [{"hl": [1]}, {"out": 3}, {"out": 9}, {"out": 9}], ch="The full summary", pre=LD, maxh=6.2)
code("Testing the promise", ["Now the badge itself. D less than or equal to thirty five gives true or false for every delivery, and the mean of those gives the share that's true.",
 "Pasta Place delivers ninety four point five percent of orders within thirty five minutes. Burger Barn manages only sixty nine percent.",
 "We also print the ninetieth percentile again: thirty four point two minutes, against forty three point two.",
 "Pasta Place keeps the promise for nineteen customers in twenty. Burger Barn would break it for almost one in three."],
 ["# d loaded as before"] + PROMISE, ["Pasta Place    94.5", "Burger Barn    69.0", "Pasta Place    34.2", "Burger Barn    43.2"],
 [{"hl": [1]}, {"hl": [2], "out": 2}, {"hl": [3], "out": 4}, {"out": 4}], ch="Testing the promise", pre=LD)
add("chart", ["Here's the share of deliveries within thirty five minutes, as a bar chart starting at zero.",
 "Pasta Place: ninety four point five percent.",
 "Burger Barn: sixty nine percent.",
 "This one chart is what the app's managers need to see. It answers their exact question, in their own terms."],
 ch="Within 35 minutes", head="Deliveries within 35 minutes (%)", chart="bar", xr=[0, 3, 1], yr=[0, 100, 20],
 cats=["Pasta Place", "Burger Barn"], series=[dict(y=[94.5, 69.0], fmt="{:.1f}")], vals=True, xl=6.0, x=-2.4,
 steps=[{"series": [0]}, {"hl": [0], "note": "94.5%"}, {"hl": [1], "note": "69%"}, {"note": "Answers the question"}])
add("table", ["Here's the recommendation, with the evidence behind it.",
 "Give the badge to Pasta Place: ninety four point five percent of its deliveries meet the promise, and its spread is small.",
 "Don't give it to Burger Barn yet. Its average is the same, but it's unpredictable, nearly a third of its deliveries are late, and its rolling average is rising.",
 "And tell Burger Barn about the weekend slowdown and the trend, so they can fix it, perhaps with more drivers at weekends."],
 ch="Recommendation", head="Recommendation", cols=["Restaurant", "Decision", "Evidence"], widths=[3.2, 3.4, 5.6],
 rows=[["Pasta Place", "Badge", "94.5% within 35 min, std 3.0"], ["Burger Barn", "Not yet", "69%, std 10.7, rising trend"]])
add("bullets", ["Before the app shows the badge, it's worth being honest about what this analysis can't tell us.",
 "Two hundred deliveries is a decent sample, but it's only one period of time. A summer heatwave or a new driver could change everything.",
 "We also don't know the distances. If Burger Barn delivers much further away, its slow times might not be its fault.",
 "So the recommendation should come with a review date, like checking the numbers again every month."],
 ch="Limits", head="What we can't tell yet",
 items=["One period only", "Distances unknown", "Conditions can change", "Review every month"])
add("bullets", ["How could you take this further?",
 "Track the share within thirty five minutes week by week, with a rolling average, to check that Pasta Place keeps earning the badge.",
 "Find out what's slowing Burger Barn down. Is it distance, time of day, or the number of orders?",
 "And ask whether some late deliveries matter more than others. A twenty minute delay is worse than a two minute one. In Unit 6, you'll learn how to tell whether one thing really causes another."],
 ch="Going further", head="Going further",
 items=["Track the badge weekly", "Why is Burger Barn slow?", "How late, not just late", "Next: correlation and causation"])
add("bullets", ["Let's collect the whole unit in five lines.",
 "The mean uses every value, the median resists extremes, and the mode finds the most common value.",
 "Spread matters as much as the centre: use the range, or better, the standard deviation.",
 "Percentiles describe any point in the data, and the I Q R rule flags outliers to investigate.",
 "Group summaries reveal cycles, and rolling averages reveal trends.",
 "And the best summary is the one that answers the real question, like the share within thirty five minutes."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["Mean, median, mode", "Spread: range and std", "Percentiles and the IQR rule", "Cycles and rolling trends", "Answer the real question"])
practice("A gym says members visit 12 times a\nmonth on average. What other numbers\nwould you ask for?",
 "The median and the spread\n(some members may never come).",
 ["One last question.", "A gym says its members visit twelve times a month on average. What other numbers would you ask for?", "Pause and think.",
  "The median, because a few very keen members could pull the mean up, and a measure of spread, like percentiles. Many members might hardly come at all.", "Centre, plus spread."], a_at=3)
add("outro", ["That's Unit 5. You can now choose between the mean, median and mode, measure spread, use percentiles and the I Q R rule, and find trends with rolling averages.",
 "Try it yourself: find the twenty fifth and seventy fifth percentiles of daily bike rides from Unit 1.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 6, correlation versus causation: why two things moving together doesn't mean one causes the other. See you there."], next="Next: Unit 6, Correlation vs Causation")

load_api(S, META["slug"])
if __name__ == "__main__": main(S, META)
