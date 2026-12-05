from ds_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, main, run
META = dict(
 slug="ds_u4", course=COURSE, unit_no=4, unit=UNITS[3],
 units=UNITS,
 title="How Charts Lie (and How to Make Honest Ones) in Python | Data Science for AI Unit 4",
 summary="Bike rides fell by just 4 percent from July to August, but one small change to a chart makes it look like they collapsed. In this unit you learn to make charts with matplotlib that show the truth, and to spot charts that don't. You choose the right chart for each question: bar charts for categories, line charts for change over time, scatter plots for relationships and histograms for spread. You learn why bar charts must start at zero, how to read a distribution, and how totals, incomplete periods and cumulative charts can mislead. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with an honest chart report for a bike company. Every program shown was run, and the output on screen is real.",
 prev="Data Science for AI, Unit 3: Cleaning Messy Data", next="Data Science for AI, Unit 5: Summary Statistics and Patterns",
 tags="misleading charts, matplotlib tutorial, data visualization python, honest charts, truncated axis, histogram python, bar chart vs line chart, scatter plot, data science for beginners, how charts lie, Sigma AI Academy",
 hashtags="#DataScience #DataVisualization #Python",
 thumb=("DATA SCIENCE  ·  UNIT 4", "CHARTS", "THAT LIE", "and how to make honest ones"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); k.setdefault("stack", True); _code(*a, **k)
BIKES = ["import numpy as np, pandas as pd",
 "rng = np.random.default_rng(1)",
 "days = pd.date_range('2025-01-01',",
 "                     periods=365)",
 "doy = np.arange(365)",
 "temp = (12 - 9 * np.cos(2 * np.pi",
 "        * (doy - 15) / 365)",
 "        + rng.normal(0, 3, 365)).round(1)",
 "rain = rng.random(365) < 0.3",
 "weekend = np.asarray(days.day_of_week >= 5)",
 "rides = (300 + 40 * temp - 250 * rain",
 "         + 150 * weekend",
 "         + rng.normal(0, 80, 365)).clip(20)",
 "bikes = pd.DataFrame({'date': days,",
 "    'temp': temp, 'rain': rain,",
 "    'weekend': weekend,",
 "    'rides': rides.round().astype(int)})"]
MPL = ["import matplotlib", "matplotlib.use('Agg')"]
PREP = ["bikes['month'] = bikes.date.dt.month"]
LINE = ["import matplotlib.pyplot as plt",
 "m = bikes.groupby('month').rides.mean()",
 "plt.plot(m.index, m.values, marker='o')",
 "plt.title('Average daily rides by month')",
 "plt.ylim(0, None)",
 "plt.savefig('months.png')",
 "v = m.round().astype(int).tolist()",
 "print(v[:6])",
 "print(v[6:])"]
SCAT = ["plt.figure()",
 "plt.scatter(bikes.temp, bikes.rides, s=8)",
 "plt.xlabel('temperature (C)')",
 "plt.ylabel('rides')",
 "plt.savefig('temp.png')",
 "r = bikes.temp.corr(bikes.rides)",
 'print("correlation:", round(r, 2))']
TRUNC = ["ja = bikes.groupby('month').rides.mean()",
 "ja = ja.loc[[7, 8]].round()",
 "print(ja.astype(int).to_string())",
 "change = (ja[8] / ja[7] - 1) * 100",
 'print("change:", round(change, 1), "%")',
 "plt.figure()",
 "plt.bar(['July', 'August'], ja)",
 "plt.ylim(1030, 1085)",
 "plt.savefig('misleading.png')"]
HONEST = ["plt.figure()",
 "plt.bar(['July', 'August'], ja)",
 "plt.ylim(0, 1200)",
 "plt.savefig('honest.png')",
 "look = (ja[7] - 1030) / (ja[8] - 1030)",
 'print("cut axis:", round(look, 1), "x taller")',
 "real = ja[7] / ja[8]",
 'print("real:", round(real, 2), "x taller")']
HIST2 = ["plt.figure()",
 "c, e, _ = plt.hist(bikes.rides,",
 "                   bins=range(0, 1801, 200))",
 "plt.savefig('hist.png')",
 "print(c.astype(int).tolist())",
 'print("mean:", round(bikes.rides.mean()))',
 'print("median:", bikes.rides.median())']
WETDRY = ["bins = range(0, 1801, 300)",
 "wet = bikes[bikes.rain].rides",
 "dry = bikes[~bikes.rain].rides",
 "print(len(wet), 'wet days,', len(dry), 'dry')",
 "print(np.histogram(wet, bins)[0].tolist())",
 "print(np.histogram(dry, bins)[0].tolist())",
 'print("medians:", wet.median(), dry.median())']
TOTAV = ["g = bikes.groupby('month').rides",
 "t = pd.DataFrame({'total': g.sum(),",
 "    'days': g.size(),",
 "    'per_day': g.mean().round()})",
 "print(t.loc[[1, 2]].astype(int).to_string())"]
WK = ["w = bikes.set_index('date').rides",
 "wk = w.resample('W').agg(['sum', 'size'])",
 "print(wk.tail(3).to_string())"]
CUM2 = ["c = bikes.rides.cumsum()",
 "print(c.iloc[[89, 180, 270, 364]].tolist())",
 "print(c.is_monotonic_increasing)"]
import os as _os, tempfile as _tf
_here = _os.getcwd(); _os.chdir(_tf.mkdtemp())
G = run(MPL + BIKES + PREP + LINE + SCAT + TRUNC + WETDRY + TOTAV + WK + ["wk8 = w.resample('W').sum().tail(8)"])
_os.chdir(_here)
BYM = [int(round(v)) for v in G["m"]]
TX = [float(v) for v in G["bikes"].temp]; RY = [int(v) for v in G["bikes"].rides]
JA = [int(G["ja"][7]), int(G["ja"][8])]
import numpy as _np
WETC = [int(v) for v in _np.histogram(G["wet"], range(0, 1801, 300))[0]]
DRYC = [int(v) for v in _np.histogram(G["dry"], range(0, 1801, 300))[0]]
HC = [int(v) for v in _np.histogram(G["bikes"].rides, range(0, 1801, 200))[0]]
W8 = [int(v) for v in G["wk8"]]
P = MPL + BIKES + PREP + ["import matplotlib.pyplot as plt"]
PCT = ["n_wet = np.histogram(wet, bins)[0]",
 "n_dry = np.histogram(dry, bins)[0]",
 "pw = (n_wet / len(wet) * 100).round()",
 "pd_ = (n_dry / len(dry) * 100).round()",
 "print(pw.astype(int).tolist())",
 "print(pd_.astype(int).tolist())"]
WKC = ["Nov 16", "Nov 23", "Nov 30", "Dec 7", "Dec 14", "Dec 21", "Dec 28", "Jan 4"]

# ---------------- Hook + intro
add("chart", ["Here's a chart of average daily bike rides in July and August. It looks like rides collapsed in August.",
 "The August bar is barely there. July's bar is more than twelve times taller.",
 "But look at the axis. It doesn't start at zero. It starts at one thousand and thirty.",
 "The real numbers: one thousand and eighty rides a day in July, and one thousand and thirty four in August. A drop of just four percent."],
 ch="Did rides collapse?", head="Average daily rides", chart="bar", xr=[0, 3, 1], yr=[1030, 1090, 10],
 cats=["July", "August"], series=[dict(y=JA)], cut=True, xl=6.0, x=-2.4,
 steps=[{"series": [0]}, {"hl": [1], "note": "12 times taller?"}, {"note": "Axis starts at 1,030"}, {"note": "Real drop: 4%"}])
add("chart", ["Here's the same data, with the axis starting at zero.",
 "Now the two bars are almost the same height, which is the truth. August was only slightly quieter than July.",
 "Same numbers, same chart type, completely different story. One small setting changed everything.",
 "In this video, you'll learn to make charts that tell the truth, and to spot the ones that don't."],
 ch="The honest version", head="Average daily rides", chart="bar", xr=[0, 3, 1], yr=[0, 1200, 200],
 cats=["July", "August"], series=[dict(y=JA)], vals=True, xl=6.0, x=-2.4,
 steps=[{"series": [0]}, {"note": "Almost the same"}, {"note": "One setting changed it"}, {}])
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Data Science for AI, Unit 4: charts that tell the truth.",
 "First, you'll learn which chart fits which question, and draw each one with matplotlib.",
 "Then you'll see why bar charts must start at zero, and how cut axes exaggerate small changes.",
 "Next, you'll use histograms to see the spread of your data, not just its average.",
 "And finally, you'll learn to spot misleading comparisons, like unfair totals, incomplete weeks and charts that only ever go up.",
 "After each lesson, we work through an example together, step by step, with real code and real output."],
 ch="Introduction", course=COURSE, unit="Unit 4: Charts That Tell the Truth",
 topics=["1  The right chart", "2  Honest axes", "3  Histograms and spread", "4  Misleading comparisons"], at=[2, 3, 4, 5])
add("bullets", ["Why do charts matter so much in data science?",
 "People remember a picture far better than a table of numbers, and they often look at a chart for only a few seconds.",
 "That gives a chart great power to explain, and also great power to mislead, sometimes by accident.",
 "For AI, charts are also how you check your data before training, and how you explain a model's results to people who will use them."],
 ch="Why charts matter", head="Why charts matter",
 items=["Pictures beat tables", "Seconds of attention", "Power to explain or mislead", "Check data, explain models"])

# ---------------- Lesson 1
section(1, "The Right Chart", "match the chart to the question",
 ["Lesson 1. The right chart.", "Every chart type answers a different kind of question. Let's match them up."], "Lesson 1: The right chart")
add("table", ["Here are the four charts you'll use most.",
 "A bar chart compares categories, like rides at each station, or rides on wet and dry days.",
 "A line chart shows change over time, like rides month by month. The line suggests that the points are connected in order.",
 "A scatter plot shows the relationship between two numbers, like temperature and rides. And a histogram shows how one number is spread out."],
 ch="Four charts", head="Which chart for which question?", cols=["Question", "Chart", "matplotlib"], widths=[4.4, 2.8, 5.0],
 rows=[["Compare categories", "Bar", "plt.bar(x, y)"], ["Change over time", "Line", "plt.plot(x, y)"], ["Two numbers", "Scatter", "plt.scatter(x, y)"], ["Spread of one", "Histogram", "plt.hist(x)"]])
add("bullets", ["Matplotlib is the most widely used Python library for charts. Pandas and many other libraries use it behind the scenes.",
 "We import its plotting part as p l t. Each chart function takes the values to draw, and you add a title and axis labels.",
 "Savefig saves the chart as an image file. In a notebook, the chart also appears right below your code.",
 "In this video, the code runs for real, and the charts on screen are drawn from exactly the same numbers."],
 ch="Matplotlib", head="Drawing charts with matplotlib",
 items=["import matplotlib.pyplot as plt", "Chart, title, labels", "savefig() saves an image", "Same numbers on screen"])
add("bullets", ["Whatever chart you choose, less is usually more.",
 "Use colour to mean something, like one colour for wet days and another for dry days, not just to decorate.",
 "Avoid three D effects, shadows and heavy gridlines. They make values harder to read, and three D bars can even change how big they look.",
 "And keep the number of lines or categories small. A chart with fifteen coloured lines is a puzzle, not an answer."],
 ch="Less is more", head="Less is more",
 items=["Colour with meaning", "No 3D or shadows", "Few lines, few categories", "A chart is an answer"])
worked(1, "the bike year", "Show how rides change through the year,\nand how rides depend on temperature,\nusing the 2025 bike data from Unit 1.", "a line, then a scatter",
 ["Let's work through an example, with the year of daily bike rides from Unit 1.",
  "Change over time needs a line chart. Two numbers need a scatter plot."])
code("A line chart", ["We import p l t, and calculate the average daily rides for each month.",
 "Plot draws a line through the twelve monthly values, and marker equals o puts a dot on each one.",
 "We add a title, start the y axis at zero, and save the chart.",
 "The averages climb from about four hundred in winter to over one thousand in June and July, then fall again."],
 ["# bikes loaded as before"] + LINE, ["[396, 393, 535, 733, 937, 1087]", "[1080, 1034, 871, 733, 561, 444]"],
 [{"hl": [1, 2]}, {"hl": [3]}, {"hl": [4, 5, 6]}, {"hl": [7, 8, 9], "out": 2}], ch="A line chart", pre=P)
add("chart", ["Here's that line chart.",
 "The shape is clear at a glance: a smooth rise through spring, a peak in June and July, and a fall through autumn.",
 "A line works here because months come in order, and each month leads into the next.",
 "The same numbers in a pie chart would be almost impossible to read. Always ask what kind of question the chart answers."],
 ch="Rides through the year", head="Average daily rides by month", chart="line", xr=[1, 12, 1], yr=[0, 1200, 200],
 series=[dict(x=list(range(1, 13)), y=BYM)], xl=9.0, x=-1.4, xlabel="month",
 steps=[{"series": [0]}, {"note": "Peak: June and July"}, {"note": "Months are in order"}, {"note": "Match the question"}])
code("A scatter plot", ["Figure starts a new, empty chart, so the line isn't drawn on top.",
 "Scatter puts one dot for each day: temperature across, rides up. S sets the dot size.",
 "We label both axes and save the chart.",
 "Then we measure the relationship. The correlation is zero point eight eight. That's a strong link: warmer days have more rides. You'll learn exactly what correlation means in Unit 6."],
 ["# bikes loaded as before"] + SCAT, ["correlation: 0.88"],
 [{"hl": [1]}, {"hl": [2]}, {"hl": [3, 4, 5]}, {"hl": [6, 7], "out": 1}], ch="A scatter plot", pre=P)
add("chart", ["Here's the scatter plot, with three hundred and sixty five dots, one for each day of the year.",
 "The dots rise from left to right. Cold days at the left have few rides, and warm days at the right have many.",
 "But the dots also spread out up and down. Two days with the same temperature can have very different numbers of rides, because of rain and weekends.",
 "A scatter plot shows both the pattern and the noise around it. A single average can't show either."],
 ch="Temperature and rides", head="Daily rides vs temperature", chart="scatter", xr=[-5, 30, 5], yr=[0, 1800, 300],
 series=[dict(x=TX, y=RY, r=0.04)], xl=9.0, x=-1.4, xlabel="temperature (C)",
 steps=[{"series": [0]}, {"note": "Warmer: more rides"}, {"note": "Rain and weekends add spread"}, {"note": "Pattern and noise"}])
add("table", ["Step by step.", "The question about change over time got a line chart, which showed a clear yearly cycle.",
 "The question about two numbers got a scatter plot, which showed a strong link, with a correlation of zero point eight eight.",
 "Each chart answered its question in seconds. The wrong chart would have hidden the answer."],
 ch="Step by step", head="Step by step: choosing charts", cols=["Question", "Chart", "Finding"], widths=[4.0, 2.6, 5.6],
 rows=[["How do rides change?", "Line", "Peak in June and July"], ["Warmer, more rides?", "Scatter", "Yes, correlation 0.88"]])
tips(["Result: a cycle and a strong link", "Tip: start from the question", "Tip: titles that say the finding"],
 ["The result: rides follow the seasons, and temperature is a strong part of the reason.",
  "A tip. Always start from the question, then choose the chart. Not the other way round.",
  "Another tip. Give your chart a title that states the finding, like rides peak in summer. Readers then know what to look for."])
mistakes(["Lines for categories", "Pie charts with many slices", "No axis labels"],
 ["Three mistakes to avoid.", "First, joining categories with a line, like stations, which suggests an order that doesn't exist.",
  "Second, pie charts with many slices. People are bad at comparing angles, so bars are almost always clearer.",
  "Third, charts with no axis labels or units, which leave readers guessing what they're looking at."])
practice("Which chart would show trips at each\nof six stations?",
 "A bar chart: plt.bar(stations, trips)",
 ["Your turn.", "Which chart would you use to compare the number of trips at six stations?", "Pause and think.",
  "A bar chart. Stations are categories, so plt dot bar, with the stations and the trips.", "Categories get bars."], a_at=3)

# ---------------- Lesson 2
section(2, "Honest Axes", "why bars start at zero",
 ["Lesson 2. Honest axes.", "The opening chart fooled us with one setting. Let's see exactly how, and how to avoid it."], "Lesson 2: Honest axes")
add("bullets", ["In a bar chart, we judge values by the length of the bars. A bar twice as long should mean a value twice as big.",
 "That only works if every bar starts at zero. If the axis starts higher, the bottom of every bar is cut off, and small differences look huge.",
 "Line charts are different. We judge them by their shape and slope, so a line chart can zoom in on a range, as long as the axis is clearly labelled.",
 "So the rule is simple: bars start at zero, and lines may zoom in, but must say so."],
 ch="Bars and zero", head="Why bars start at zero",
 items=["Bar length shows the value", "A cut axis exaggerates", "Lines show shape, can zoom", "Bars: zero. Lines: label it"])
add("bullets", ["Here's an example of a line chart that zooms in honestly.",
 "A chart of body temperature might run from thirty six to forty degrees. Starting at zero would squash every change into a flat line, and hide a dangerous fever.",
 "That zoom is fine, because the axis is clearly labelled, and we're reading the shape of the line, not the length of a bar.",
 "The test is always the same: does the chart make the reader understand the real size of the change?"],
 ch="Honest zooming", head="When zooming is honest",
 items=["Temperature: 36 to 40", "Zero would hide a fever", "Labelled axis, line shape", "Real size of the change?"])
worked(2, "July and August", "Draw July and August rides with a cut\naxis and an honest one, and measure how\nmuch the cut axis exaggerates.", "draw both, then measure",
 ["Let's work through an example, and rebuild the opening charts ourselves.",
  "Then we'll put a number on how misleading the first one was."])
code("The cut axis", ["We take the monthly averages for July and August, and round them.",
 "One thousand and eighty, and one thousand and thirty four.",
 "The change: minus four point three percent. A small dip.",
 "Then the misleading chart: a bar chart, with y lim starting the axis at one thousand and thirty. Nothing in the code looks dishonest. It's a single line."],
 ["# bikes loaded as before"] + TRUNC, ["month", "7    1080", "8    1034", "change: -4.3 %"],
 [{"hl": [1, 2]}, {"hl": [3], "out": 3}, {"hl": [4, 5], "out": 4}, {"hl": [6, 7, 8, 9]}], ch="The cut axis", pre=P + ["import matplotlib.pyplot as plt"])
code("Measuring the trick", ["Now the honest chart: the same bars, with the axis from zero to one thousand two hundred.",
 "How much did the cut axis exaggerate? On the cut chart, July's bar is fifty units tall, and August's is just four.",
 "So July's bar looked twelve point five times taller.",
 "In reality, July was only one point zero four times bigger. The cut axis turned a four percent dip into a picture of a collapse."],
 ["# ja and plt as before"] + HONEST, ["cut axis: 12.5 x taller", "real: 1.04 x taller"],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5]}, {"hl": [6], "out": 1}, {"hl": [7, 8], "out": 2}], ch="Measuring the trick", pre=P + TRUNC[:2])
add("table", ["Step by step.", "The data showed a dip of four point three percent.",
 "The cut axis made the dip look like a twelve times difference, using one line of code.",
 "And the honest axis, starting at zero, showed what really happened. The numbers never changed. Only the picture did."],
 ch="Step by step", head="Step by step: the axis trick", cols=["Version", "Looks like", "Truth"], widths=[3.4, 4.2, 4.6],
 rows=[["Cut axis (1,030)", "12.5 x difference", "1.04 x"], ["Zero axis", "Almost equal", "1.04 x"]])
tips(["Result: a 12x illusion from a 4% dip", "Tip: check where the axis starts", "Tip: show the numbers too"],
 ["The result: a cut axis turned a tiny dip into an apparent collapse.",
  "A tip. Whenever you see a bar chart, check where the axis starts before you believe the bars.",
  "Another tip. Write the values on the bars, or next to them. Readers can then check the picture against the numbers."])
mistakes(["Letting the library choose", "Hiding the axis", "Zooming bars to show change"],
 ["Three mistakes to avoid.", "First, trusting the default. Some libraries start the axis near the smallest value automatically, so check every chart.",
  "Second, removing the axis numbers, which hides the trick from your readers, and from you.",
  "Third, zooming in on bars to make a change visible. If the change is small, say so, or show the percentage change instead."])
practice("A chart shows test scores of 71 and 74\nas bars, with the axis starting at 70.\nWhat's wrong?",
 "The bars look 4x different;\nthe real gap is about 4%.",
 ["Your turn.", "A bar chart shows test scores of seventy one and seventy four, with the axis starting at seventy. What's wrong?", "Pause and think.",
  "The bars are one and four units tall, so they look four times different, but the real gap is only about four percent.", "Bars start at zero."], a_at=3)

# ---------------- Lesson 3
section(3, "Histograms and Spread", "seeing more than the average",
 ["Lesson 3. Histograms and spread.", "An average is a single number. A histogram shows you every value at once."], "Lesson 3: Histograms and spread")
add("bullets", ["A histogram splits a number into ranges, called bins, and counts how many values fall into each bin.",
 "The bars touch, because the bins follow one after another with no gaps.",
 "The shape tells you a lot: where most values sit, how spread out they are, and whether there's a long tail on one side.",
 "Choosing the bin width matters. Too few bins hide the shape, and too many bins make it look noisy."],
 ch="What a histogram is", head="What a histogram shows",
 items=["Bins: ranges of values", "Count per bin", "Shape: centre, spread, tail", "Bin width matters"])
add("bullets", ["A box plot is a compact cousin of the histogram, and you'll often see it in reports.",
 "The box covers the middle half of the values, from the twenty fifth to the seventy fifth percentile, and the line inside is the median.",
 "Whiskers stretch out towards the smallest and largest typical values, and dots beyond them mark unusual values.",
 "Box plots are great for comparing many groups side by side, but they hide details like two peaks, so a histogram is still the best first look."],
 ch="Box plots", head="Box plots",
 items=["Box: middle half", "Line: the median", "Whiskers and outlier dots", "Compare many groups"])
worked(3, "daily rides", "Draw a histogram of daily rides, then\ncompare wet days with dry days.", "histogram, then compare",
 ["Let's work through an example. First, the whole year of daily rides.",
  "Then we'll split the days into wet and dry, and compare their shapes."])
code("A histogram", ["Plt dot hist takes the rides, and bins from zero to one thousand eight hundred, in steps of two hundred.",
 "It returns the count in each bin, which we print, along with the mean and the median.",
 "Most days fall between four hundred and one thousand two hundred rides. The busiest bin, six hundred to eight hundred, has eighty one days.",
 "The mean is seven hundred and thirty five, and the median is seven hundred and twenty one. They're close, so the shape is fairly balanced."],
 ["# bikes loaded as before"] + HIST2, ["[15, 48, 69, 81, 64, 57, 26, 5, 0]", "mean: 735", "median: 721.0"],
 [{"hl": [1, 2, 3]}, {"hl": [4, 5, 6, 7]}, {"out": 1}, {"out": 3}], ch="A histogram", pre=P)
add("chart", ["Here's the histogram. Each bar is one bin of two hundred rides.",
 "The tallest bar is six hundred to eight hundred rides a day, with eighty one days.",
 "On the left, fifteen days had fewer than two hundred rides: cold, rainy winter days. On the right, only five days had over one thousand four hundred.",
 "One average of seven hundred and thirty five can't tell you any of this. The histogram shows the whole range of days."],
 ch="Daily rides histogram", head="How many days had each number of rides?", chart="bar", xr=[0, 10, 1], yr=[0, 90, 15],
 cats=["0", "200", "400", "600", "800", "1000", "1200", "1400", "1600"], series=[dict(y=HC)], vals=True, bw=0.98, xl=9.4, x=-1.4, xlabel="rides (bin start)",
 steps=[{"series": [0]}, {"hl": [3], "note": "600-800: 81 days"}, {"note": "Few very quiet or busy days"}, {"note": "More than an average"}])
code("Wet and dry days", ["Now we split the days. Wet keeps the rides on rainy days, and dry keeps the rest.",
 "There were one hundred and three wet days, and two hundred and sixty two dry days.",
 "We count both with the same bins, three hundred rides wide, so the counts are comparable.",
 "The wet days pile up at the low end, and the dry days sit higher. The medians: five hundred and six rides on wet days, against eight hundred and fourteen on dry days."],
 ["# bikes loaded as before"] + WETDRY, ["103 wet days, 262 dry", "[26, 35, 34, 8, 0, 0]", "[6, 65, 79, 81, 30, 1]", "medians: 506.0 814.0"],
 [{"hl": [2, 3]}, {"hl": [4], "out": 1}, {"hl": [1, 5, 6], "out": 3}, {"hl": [7], "out": 4}], ch="Wet and dry days", pre=P + ["import numpy as np"])
add("chart", ["Here are both histograms side by side, in the same bins.",
 "Wet days, in the first colour, are mostly below nine hundred rides.",
 "Dry days spread higher, up to one thousand five hundred and more.",
 "But be careful: there are far more dry days than wet ones, so dry bars are taller partly because there are more days. To compare shapes fairly, you can show percentages instead of counts."],
 ch="Wet vs dry", head="Days in each range of rides", chart="bar", xr=[0, 7, 1], yr=[0, 90, 15],
 cats=["0", "300", "600", "900", "1200", "1500"], series=[dict(y=WETC, label="Wet days"), dict(y=DRYC, label="Dry days")], bw=0.98, xl=8.4, x=-1.8, xlabel="rides (bin start)",
 steps=[{"series": [0, 1]}, {"note": "Wet: mostly low"}, {"note": "Dry: spread higher"}, {"note": "262 dry vs 103 wet days"}])
code("Percentages, not counts", ["To compare fairly, we turn each group's counts into percentages of that group.",
 "We divide each count by the number of days in the group, and multiply by one hundred.",
 "Wet days: twenty five percent below three hundred rides, and almost none above nine hundred.",
 "Dry days: only two percent below three hundred, and forty two percent above nine hundred. Now both groups add up to one hundred, and the difference in shape is fair to compare."],
 ["# wet, dry and bins as before"] + PCT, ["[25, 34, 33, 8, 0, 0]", "[2, 25, 30, 31, 11, 0]"],
 [{"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5], "out": 1}, {"hl": [6], "out": 2}], ch="Percentages, not counts", pre=P + ["import numpy as np"] + WETDRY[:3])
add("table", ["Step by step.", "The full histogram showed a balanced shape, with most days between four hundred and one thousand two hundred rides.",
 "Splitting by rain showed two different shapes, with wet days much lower.",
 "And the group sizes reminded us to compare fairly. Counts depend on how many days are in each group."],
 ch="Step by step", head="Step by step: histograms", cols=["Chart", "Finding"], widths=[4.2, 8.0],
 rows=[["All days", "Mean 735, median 721"], ["Wet days", "Median 506"], ["Dry days", "Median 814"], ["Caution", "103 vs 262 days"]])
tips(["Result: rain shifts the whole shape", "Tip: use the same bins", "Tip: try a few bin widths"],
 ["The result: rain doesn't just lower the average, it shifts the whole shape of a day's rides.",
  "A tip. When you compare two histograms, always use exactly the same bins, or the shapes can't be compared.",
  "Another tip. Try a few bin widths before you choose one. A shape that only appears with one particular bin width probably isn't real."])
mistakes(["Gaps between histogram bars", "Comparing raw counts", "Only reporting the mean"],
 ["Three mistakes to avoid.", "First, drawing a histogram like a bar chart with gaps. The bins are continuous, so the bars should touch.",
  "Second, comparing counts from groups of very different sizes, without converting to percentages.",
  "Third, reporting only the mean, when the histogram shows a long tail or two separate groups."])
practice("A histogram of exam marks has two\nclear peaks. What might that mean?",
 "Two different groups of students,\nfor example two classes.",
 ["Your turn.", "A histogram of exam marks has two clear peaks, one low and one high. What might that mean?", "Pause and think.",
  "There may be two different groups mixed together, like two classes or two versions of the exam. One average would describe neither group.", "Two peaks, two groups."], a_at=3)

# ---------------- Lesson 4
section(4, "Misleading Comparisons", "totals, partial periods and running sums",
 ["Lesson 4. Misleading comparisons.", "A chart can have perfect axes and still mislead, if it compares the wrong things."], "Lesson 4: Misleading comparisons")
add("table", ["Here are three common traps.",
 "Unfair totals: comparing totals across groups of different sizes, like months with different numbers of days.",
 "Incomplete periods: the last week or month in a dataset is often only partly recorded, so it looks like a sudden drop.",
 "Running totals: a cumulative chart adds everything up, so it can only ever go up, even when things are getting worse."],
 ch="Three traps", head="Three comparison traps", cols=["Trap", "Looks like", "Fix"], widths=[3.6, 4.0, 4.6],
 rows=[["Unfair totals", "A real drop", "Compare per day"], ["Incomplete period", "A sudden crash", "Drop or label it"], ["Running total", "Always growing", "Show each period"]])
add("bullets", ["Two more tricks are worth knowing, because you'll see them in the news and in adverts.",
 "Dual axes put two different scales on the left and right of one chart. By stretching either scale, you can make two lines appear to move together, or apart, whenever you like.",
 "Cherry-picked ranges show only the stretch of time that supports a story, like the one week when rides rose, while hiding the rest of the year.",
 "When you see either one, ask for the full range of data, on a single scale."],
 ch="Two more tricks", head="Two more tricks",
 items=["Dual axes: two stretchable scales", "Cherry-picked time ranges", "Ask for the full range", "One scale, all the data"])
worked(4, "months and weeks", "Compare January and February fairly, and\nexplain the crash in the last week of\nthe year.", "check what's compared",
 ["Let's work through an example, with two charts that could easily mislead a manager.",
  "For each one, we'll find the trap and fix it."])
code("Totals or per day?", ["We group by month, and build a small table: the total rides, the number of days, and the rides per day.",
 "We show January and February.",
 "In total, February had about ten percent fewer rides than January: ten thousand nine hundred and ninety one, against twelve thousand two hundred and seventy two.",
 "But February has only twenty eight days. Per day, the two months are almost identical: three hundred and ninety six, and three hundred and ninety three."],
 ["# bikes loaded as before"] + TOTAV, ["       total  days  per_day", "month                      ", "1      12272    31      396", "2      10991    28      393"],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5], "out": 4}, {"out": 4}, {"out": 4}], ch="Totals or per day?", pre=P)
add("chart", ["Here's the trap as a chart. On the left, total rides. On the right, rides per day, scaled up to a thirty day month so both fit on one axis.",
 "The totals suggest February was a worse month for the company.",
 "Per day, there's no real difference. February was just three days shorter.",
 "Whenever groups differ in size, like months, stations or countries, compare rates such as per day or per person, not totals."],
 ch="Totals vs per day", head="January vs February", chart="bar", xr=[0, 3, 1], yr=[0, 14000, 2000],
 cats=["Total rides", "Rides per day x 30"], series=[dict(y=[12272, 396 * 30], label="January"), dict(y=[10991, 393 * 30], label="February")], xl=7.0, x=-2.0,
 steps=[{"series": [0, 1]}, {"note": "Totals: Feb 10% lower"}, {"note": "Per day: equal"}, {"note": "Compare rates"}])
code("The last week", ["Next, weekly totals. Resample W groups the daily rides into weeks, and agg finds the sum and the number of days in each week.",
 "We show the last three weeks of the data.",
 "The final week has only nine hundred and eighty five rides, a drop of about sixty five percent. A manager might panic.",
 "But the size column shows that week has only three days, because the data ends on the thirty first of December. It isn't a crash. It's an incomplete week."],
 ["# bikes loaded as before"] + WK, ["             sum  size", "date                  ", "2025-12-21  3720     7", "2025-12-28  2780     7", "2026-01-04   985     3"],
 [{"hl": [1, 2]}, {"hl": [3], "out": 5}, {"out": 5}, {"out": 5}], ch="The last week", pre=P)
add("chart", ["Here are the last eight weeks as a bar chart.",
 "The weeks bounce around between about two thousand eight hundred and three thousand seven hundred rides.",
 "Then the final bar falls off a cliff. But it covers only three days.",
 "The fix: drop incomplete periods from the chart, or label them clearly, like partial week, three days."],
 ch="Eight weeks", head="Weekly rides, end of 2025", chart="bar", xr=[0, 9, 1], yr=[0, 4000, 1000],
 cats=WKC, series=[dict(y=W8)], xl=9.6, x=-1.2,
 steps=[{"series": [0]}, {"note": "Normal weeks vary"}, {"hl": [7], "note": "Only 3 days"}, {"note": "Drop it, or label it"}])
code("Running totals", ["Cumsum gives the running total of rides, adding each day to all the days before it.",
 "We print it at the end of March, June, September and December.",
 "From under forty thousand to over two hundred and sixty eight thousand.",
 "And is monotonic increasing confirms it never once goes down, even though rides fell every month from August to December. A running total hides every slowdown."],
 ["# bikes loaded as before"] + CUM2, ["[39846, 123494, 213902, 268444]", "True"],
 [{"hl": [1]}, {"hl": [2]}, {"out": 1}, {"hl": [3], "out": 2}], ch="Running totals", pre=P)
add("table", ["Step by step.", "January against February: totals said ten percent down, but per day they were the same.",
 "The last week: it looked like a crash, but it held only three days.",
 "And the running total grew all year, hiding a five month decline. In each case, the chart was accurate, but the comparison was wrong."],
 ch="Step by step", head="Step by step: comparisons", cols=["Chart", "Looked like", "Truth"], widths=[3.4, 4.0, 4.8],
 rows=[["Jan vs Feb totals", "10% drop", "Equal per day"], ["Last week", "65% crash", "Only 3 days"], ["Running total", "Always growing", "Fell Aug to Dec"]])
tips(["Result: three traps found and fixed", "Tip: ask what's being compared", "Tip: check the edges of the data"],
 ["The result: three charts that would have misled a manager, each fixed with one change.",
  "A tip. Before you trust a comparison, ask: are these groups the same size, and the same length of time?",
  "Another tip. Always check the first and last periods of your data. They're the ones most likely to be incomplete."])
mistakes(["Totals across different sizes", "Plotting partial periods", "Cumulative charts for trends"],
 ["Three mistakes to avoid.", "First, comparing totals across groups of different sizes, instead of rates.",
  "Second, plotting the current, unfinished week or month next to complete ones.",
  "Third, using a running total to show whether things are getting better. It always looks like they are."])
practice("Town A had 900 accidents, town B had\n300. Town A has 10x the people. Which\nis safer?",
 "Town A: per person, its rate is\na third of town B's.",
 ["Your turn.", "Town A had nine hundred accidents, and town B had three hundred. But town A has ten times as many people. Which town is safer?", "Pause and think.",
  "Town A. Per person, it has ninety accidents for every three hundred in town B.", "Compare rates, not totals."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "an honest chart report",
 ["Now, let's put the whole unit together.", "The bike company wants a one-page chart report for its board. We'll make sure every chart tells the truth."], "The whole unit: an honest chart report")
add("bullets", ["The board has three questions.",
 "One: how do rides change through the year, and was August really a bad month?",
 "Two: how much does the weather matter?",
 "And three: is the business still growing at the end of the year? For each question, we'll choose the right chart, and check it against our honesty rules."],
 ch="The brief", head="The board's three questions",
 items=["How do rides change?", "Does weather matter?", "Still growing?", "Right chart, honest rules"])
add("chart", ["Question one. A line chart of rides per day, month by month, with the axis starting at zero.",
 "The yearly cycle is clear. August is a normal step down after the July peak, not a collapse.",
 "We used rides per day, not monthly totals, so short months like February aren't unfairly low.",
 "The title states the finding: rides peak in June and July, and August is normal."],
 ch="Report: the year", head="Rides peak in June and July", chart="line", xr=[1, 12, 1], yr=[0, 1200, 200],
 series=[dict(x=list(range(1, 13)), y=BYM)], xl=9.0, x=-1.4, xlabel="month",
 steps=[{"series": [0]}, {"note": "August: normal dip"}, {"note": "Per day, not totals"}, {"note": "Title = finding"}])
add("chart", ["Question two. The weather. A bar chart of median rides on wet and dry days, starting at zero, with the values written on the bars.",
 "Five hundred and six on wet days, eight hundred and fourteen on dry days.",
 "Rain cuts a typical day's rides by more than a third. That's a big effect, and an honest axis shows it fairly.",
 "We used medians, because the histograms showed the wet and dry days have different shapes."],
 ch="Report: the weather", head="Rain cuts rides by over a third", chart="bar", xr=[0, 3, 1], yr=[0, 1000, 200],
 cats=["Wet days", "Dry days"], series=[dict(y=[506, 814])], vals=True, xl=6.0, x=-2.4,
 steps=[{"series": [0]}, {"note": "506 vs 814"}, {"note": "Over a third lower"}, {"note": "Medians, from histograms"}])
add("bullets", ["Question three: is the business still growing? Here, we refuse to use a running total, because it would always say yes.",
 "Instead, the monthly line already answers it: rides per day fell every month from July to December. That's the normal winter pattern, not a crisis.",
 "To know whether the business is really growing, the board needs the same months from last year, like December twenty twenty four against December twenty twenty five.",
 "An honest report says what the data can answer, and what it can't yet."],
 ch="Report: growth", head="Is the business growing?",
 items=["No running totals", "Falling since July: winter", "Need last year to compare", "Say what data can't answer"])
add("table", ["Here's the checklist we used for every chart. Keep it, and use it on every chart you make or read.",
 "Is it the right chart for the question? Do bars start at zero?",
 "Are we comparing rates, not totals, and complete periods only?",
 "And does the title state the finding, with labelled axes? If a chart fails any of these, fix it before anyone sees it."],
 ch="Honest chart checklist", head="Honest chart checklist", cols=["Check", "Ask"], widths=[3.4, 8.8],
 rows=[["Type", "Right chart for the question?"], ["Axis", "Bars start at zero?"], ["Fair", "Rates, not totals?"], ["Complete", "Partial periods removed?"], ["Clear", "Title states the finding?"]])
add("bullets", ["How could you take this further?",
 "Show the weekly chart with the partial week marked in a different colour, instead of removing it.",
 "Add error ranges, showing how much the rides vary within each month, not just the average.",
 "And find a chart in the news this week, and test it with the checklist. In Unit 5, you'll learn the summary statistics behind these charts, and how averages can lie too."],
 ch="Going further", head="Going further",
 items=["Mark partial periods", "Show variation, not just averages", "Test a chart from the news", "Next: summary statistics"])
add("table", ["When someone else shows you a chart, five quick questions will catch most problems.",
 "What is the question, and is this the right kind of chart for it? Where does the axis start?",
 "Are the groups being compared the same size, and are the periods complete?",
 "And where did the data come from? A beautiful chart of bad data is still bad data. These questions take seconds, and they protect you from being misled."],
 ch="Reading others' charts", head="Five questions for any chart", cols=["Ask", "Catches"], widths=[5.6, 6.6],
 rows=[["What's the question?", "Wrong chart type"], ["Where's zero?", "Cut axes"], ["Same-size groups?", "Unfair totals"], ["Complete periods?", "Fake crashes"], ["Where's the data from?", "Bad data"]])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Choose the chart from the question: bars for categories, lines for time, scatter for two numbers, and histograms for spread.",
 "Bar charts start at zero, and a cut axis can turn a four percent dip into a twelve times illusion.",
 "Histograms show the whole shape of the data, and comparisons need the same bins.",
 "Compare rates, not totals, and leave out incomplete periods and running totals.",
 "And give every chart a title that states the finding."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["Chart from the question", "Bars start at zero", "Histograms show shape", "Rates, complete periods", "Titles state the finding"])
practice("A company's chart shows total sign-ups\nsince launch, always rising. What\nshould you ask for?",
 "Sign-ups per month (not cumulative),\nto see whether growth is slowing.",
 ["One last question.", "A company shows a chart of total sign-ups since launch, which always goes up. What chart should you ask for instead?", "Pause and think.",
  "Sign-ups per month, not the running total. That shows whether growth is speeding up or slowing down.", "Running totals always rise."], a_at=3)
add("outro", ["That's Unit 4. You can now choose the right chart, keep axes honest, read histograms, and spot misleading comparisons.",
 "Try it yourself: make a bar chart of rides on each day of the week, and run it through the checklist.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 5, summary statistics and patterns: means, medians, spread and percentiles. See you there."], next="Next: Unit 5, Summary Statistics and Patterns")

load_api(S, META["slug"])
if __name__ == "__main__": main(S, META)
