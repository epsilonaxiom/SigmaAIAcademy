from ds_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, main, run
META = dict(
 slug="ds_u8", course=COURSE, unit_no=8, unit=UNITS[7],
 units=UNITS,
 title="A Complete Data Science Project in Python, Start to Finish | Data Science for AI Unit 8",
 summary="A cafe bakes 60 croissants every day and throws away 4,900 in a year. By the end of this video, a simple model cuts that by nearly 2,000 while selling out on fewer days. In this final unit you carry out a complete data science project with pandas and scikit-learn: you define a business question, load and check a messy two-year sales file, clean it, explore it with group summaries and correlations, prepare features and split by time to avoid leakage, compare a fixed rule, linear regression and a random forest, and turn predictions into a baking decision that balances waste against sold-out days. Every stage is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a one-page report for the cafe and a review of the whole course. Every program shown was run, and the output on screen is real.",
 prev="Data Science for AI, Unit 7: Preparing Data for a Model", next="This is the final unit of the course",
 tags="data science project, end to end data science, python data science project, pandas project, scikit-learn regression, demand forecasting, time based split, mean absolute error, data science for beginners, portfolio project, Sigma AI Academy",
 hashtags="#DataScience #MachineLearning #Python",
 thumb=("DATA SCIENCE  ·  UNIT 8", "A DATA", "PROJECT", "from raw file to decision"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); k.setdefault("stack", True); _code(*a, **k)
MAKE = ["import numpy as np, pandas as pd",
 "rng = np.random.default_rng(8)",
 "days = pd.date_range('2024-01-01', '2025-12-31')",
 "n = len(days)",
 "doy = days.day_of_year.to_numpy()",
 "temp = (11 - 8 * np.cos(2 * np.pi * (doy - 20) / 365) + rng.normal(0, 3, n)).round(1)",
 "rain = (rng.random(n) < 0.32).astype(int)",
 "dow = days.day_of_week.to_numpy()",
 "holiday = (rng.random(n) < 0.03).astype(int)",
 "base = 38 + 14 * (dow == 5) + 18 * (dow == 6) + 0.6 * temp - 7 * rain + 15 * holiday",
 "sold = rng.poisson(np.clip(base, 5, None)).astype(object)",
 "sold[rng.choice(n, 5, replace=False)] = 'x'",
 "df = pd.DataFrame({'date': days.strftime('%Y-%m-%d'), 'temp': temp, 'rain': rain, 'holiday': holiday, 'sold': sold})",
 "df.loc[rng.choice(n, 20, replace=False), 'temp'] = np.nan",
 "df = pd.concat([df, df.iloc[[100, 400, 650]]])",
 "df.to_csv('cafe.csv', index=False)"]
LOAD = ["cafe = pd.read_csv('cafe.csv',",
 "                   parse_dates=['date'])",
 "print(cafe.shape)",
 "print(cafe.dtypes.to_string())"]
CHECK = ["print(cafe.isna().sum().to_string())",
 'print("duplicates:", cafe.duplicated().sum())',
 "odd = pd.to_numeric(cafe.sold,",
 "                    errors='coerce')",
 'print("unreadable sold:", odd.isna().sum())']
CLEAN = ["cafe = cafe.drop_duplicates().copy()",
 "cafe['sold'] = pd.to_numeric(cafe.sold,",
 "                             errors='coerce')",
 "cafe = cafe.dropna(subset=['sold'])",
 "med = cafe.temp.median()",
 "cafe['temp'] = cafe.temp.fillna(med)",
 "cafe['dow'] = cafe.date.dt.day_of_week",
 "print(cafe.shape)",
 "print(cafe.isna().sum().sum())"]
SUMM = ["s = cafe.sold.describe()",
 "print(s.round(1).to_string())"]
DOW = ["by = cafe.groupby('dow').sold.mean()",
 "print(by.round(1).to_string())"]
OTHER = ["for col in ['rain', 'holiday']:",
 "    m = cafe.groupby(col).sold.mean()",
 "    print(col, m.round(1).tolist())",
 "r = cafe.temp.corr(cafe.sold)",
 'print("temp corr:", round(r, 2))']
PREP = ["cols = ['temp', 'rain', 'holiday', 'dow']",
 "X = cafe[cols].astype({'dow': str})",
 "X = pd.get_dummies(X)",
 "y = cafe.sold",
 "tr = (cafe.date.dt.year == 2024).to_numpy()",
 "print(tr.sum(), 'train days,',",
 "      (~tr).sum(), 'test days')"]
MODELS = ["from sklearn.linear_model import (",
 "    LinearRegression)",
 "from sklearn.ensemble import (",
 "    RandomForestRegressor)",
 "from sklearn.metrics import (",
 "    mean_absolute_error as mae)",
 "yt = y[~tr]",
 "fixed = np.full(len(yt), 60)",
 'print("fixed 60:", round(mae(yt, fixed), 1))',
 "lr = LinearRegression().fit(X[tr], y[tr])",
 "p_lr = lr.predict(X[~tr])",
 'print("linear:", round(mae(yt, p_lr), 1))',
 "rf = RandomForestRegressor(300,",
 "    min_samples_leaf=5, random_state=0)",
 "rf.fit(X[tr], y[tr])",
 "p_rf = rf.predict(X[~tr])",
 'print("forest:", round(mae(yt, p_rf), 1))']
COEF = ["c = pd.Series(lr.coef_, index=X.columns)",
 "print(c.round(1).to_string())"]
WASTE = ["def outcome(bake):",
 "    waste = (bake - yt).clip(lower=0).sum()",
 "    short = (yt - bake).clip(lower=0).sum()",
 "    out = (bake < yt).mean() * 100",
 "    pct = float(round(out, 1))",
 "    return int(waste), int(short), pct",
 'print("fixed 60:", outcome(fixed))',
 "for extra in [0, 5, 8]:",
 "    bake = np.round(p_lr) + extra",
 '    print("model +", extra, outcome(bake))']
PIV = ["t = cafe.pivot_table(index='dow',",
 "    columns='rain', values='sold',",
 "    aggfunc='mean').round(1)",
 "print(t.to_string())"]
ERR = ["err = (yt - p_lr).abs()",
 "dows = cafe.dow[~tr]",
 "e = err.groupby(dows).mean().round(1)",
 "print(e.to_string())"]
import os as _os, tempfile as _tf, numpy as _np
_here = _os.getcwd(); _os.chdir(_tf.mkdtemp())
G = run(MAKE + LOAD[:2] + CLEAN[:7] + PREP[:5] + MODELS[:8] + MODELS[9:11])
_os.chdir(_here)
DOWV = [round(float(v), 1) for v in G["cafe"].groupby("dow").sold.mean()]
YT = [int(v) for v in G["yt"].to_numpy()[:28]]; PB = [int(v) for v in (_np.round(G["p_lr"][:28]) + 8)]
L = MAKE + LOAD[:2]
LC = L + CLEAN[:7]
LP = LC + PREP[:5]
LM = LP + MODELS[:8] + MODELS[9:11]
LW = LM + WASTE[:6]

# ---------------- Hook + intro
code("How many croissants?", ["A small cafe bakes sixty croissants every day. Some days they sell out, and most days they throw some away. Here's what happened over a whole year.",
 "Baking sixty every day: four thousand nine hundred croissants thrown away, three hundred and forty seven customers turned away, and sold out on thirteen point seven percent of days.",
 "Now the same year, baking whatever a simple model predicts, plus eight for safety.",
 "Three thousand and twenty seven thrown away. That's nearly two thousand fewer, and the cafe sells out on fewer days, not more.",
 "In this final unit, you'll build that model from a messy raw file, using every skill from the course, and turn it into a decision the cafe can use tomorrow."],
 ["# outcome() and the model: built later"] + ['print("fixed 60:", outcome(fixed))', "bake = np.round(p_lr) + 8", 'print("model + 8:", outcome(bake))'],
 ["fixed 60: (4900, 347, 13.7)", "model + 8: (3027, 165, 12.4)"],
 [{}, {"hl": [1], "out": 1}, {"hl": [2]}, {"hl": [3], "out": 2}, {"out": 2}], ch="How many croissants?", pre=LW)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Data Science for AI, Unit 8: a complete data science project.",
 "First, you'll turn a business problem into a clear question, and check a raw data file.",
 "Then you'll clean the data, and explore it to find what drives sales.",
 "Next, you'll prepare features, split the data by time, and compare three ways of predicting sales.",
 "And finally, you'll turn the predictions into a baking decision, and write a report the cafe owner can act on.",
 "After each stage, we work through the details together, step by step, with real code and real output."],
 ch="Introduction", course=COURSE, unit="Unit 8: A Complete Data Science Project",
 topics=["1  Question and data", "2  Clean and explore", "3  Model", "4  Decide"], at=[2, 3, 4, 5])
add("table", ["Here's the shape of almost every data science project, and where each stage came from in this course.",
 "Ask a clear question, then load and check the data, which you learned in Units 1 and 2.",
 "Clean it, and explore it with honest charts and summaries, from Units 3, 4 and 5, while remembering that correlation isn't causation, from Unit 6.",
 "Then prepare it and model it, from Unit 7. And finally, turn the results into a decision, which is what this unit adds."],
 ch="The project path", head="The project path", cols=["Stage", "Units"], widths=[6.8, 5.4],
 rows=[["Question, load, check", "1, 2"], ["Clean", "3"], ["Explore and chart", "4, 5, 6"], ["Prepare and model", "7"], ["Decide and report", "8"]])

# ---------------- Stage 1
section(1, "The Question and the Data", "from a problem to a plan",
 ["Stage 1. The question and the data.", "Every good project starts with a question someone actually needs answered."], "Stage 1: The question and the data")
add("bullets", ["The cafe owner's problem is simple to say: too many croissants go in the bin, but running out annoys customers.",
 "As a data science question, that becomes: how many croissants will be sold tomorrow, given the weather, the day of the week and whether it's a holiday?",
 "Notice that everything in the question is known the evening before, when the baker plans tomorrow's batch. That protects us from leakage.",
 "And we'll judge success in the owner's terms: croissants wasted, customers turned away, and days sold out."],
 ch="The question", head="From problem to question",
 items=["Problem: waste vs sell-outs", "Predict tomorrow's sales", "Inputs known the night before", "Judge by waste and sell-outs"])
add("table", ["The cafe has kept a simple file for two years, twenty twenty four and twenty twenty five.",
 "Each row is one day: the date, the forecast temperature, whether it rained, whether it was a public holiday, and how many croissants were sold.",
 "On every day, they baked sixty, so sold can never be more than sixty in reality. To keep this example simple, the file records the full demand, including customers who were turned away.",
 "The data is generated for this course, but it's shaped like a real small business's records, mistakes included."],
 ch="The data", head="The cafe's file", cols=["Column", "Meaning"], widths=[3.2, 9.0],
 rows=[["date", "One row per day"], ["temp", "Forecast temperature (C)"], ["rain", "1 if it rained"], ["holiday", "1 on public holidays"], ["sold", "Croissants wanted that day"]])
add("bullets", ["Before touching the data, it's worth asking who will use the answer, and how.",
 "Here, the baker will use it every evening, in about a minute, to set tomorrow's batch. So the final output must be a single number, not a chart or a report.",
 "The owner will review it each season, so they need a short summary of waste and sell-outs they can compare with before.",
 "Knowing the users early stops you from building something clever that nobody can actually use."],
 ch="Who uses the answer?", head="Who will use the answer?",
 items=["Baker: one number each evening", "Owner: a seasonal summary", "Fits their routine", "Clever but unused = wasted"])
worked(1, "the raw file", "Load cafe.csv, check its shape and\ntypes, and look for gaps, duplicates and\nunreadable values.", "load, then check",
 ["Let's work through it. Two years should mean seven hundred and thirty one days, because twenty twenty four was a leap year.",
  "Let's see what the file actually holds."])
code("Loading the file", ["Read C S V, with the date column parsed as dates.",
 "Seven hundred and thirty four rows. That's three more than the number of days. A clue.",
 "Date, temperature, rain and holiday all have sensible types.",
 "But sold is stored as text, so something in it isn't a number. Just like Unit 3."],
 ["import pandas as pd"] + LOAD, ["(734, 5)", "date       datetime64[us]", "temp              float64", "rain                int64", "holiday             int64", "sold                  str"],
 [{"hl": [1, 2]}, {"hl": [3], "out": 1}, {"hl": [4], "out": 5}, {"out": 6}], ch="Loading the file", pre=MAKE)
code("Checking the problems", ["First, the gaps: twenty missing temperatures. Nothing else is missing.",
 "Then duplicates: three repeated rows, which explains the three extra days.",
 "Then the sold column. To numeric with coerce shows which values can't be read as numbers.",
 "Five unreadable values. Looking at the file, they're the letter x, which the staff typed on days the count was lost."],
 ["# cafe loaded as before"] + CHECK, ["date        0", "temp       20", "rain        0", "holiday     0", "sold        0", "duplicates: 3", "unreadable sold: 5"],
 [{"hl": [1], "out": 5}, {"hl": [2], "out": 6}, {"hl": [3, 4]}, {"hl": [5], "out": 7}], ch="Checking the problems", pre=L)
add("table", ["Step by step.", "The question was set in the owner's terms, using only information known the night before.",
 "The file had the right columns, but three problems: twenty missing temperatures, three duplicate days, and five unreadable sales counts.",
 "Writing these down now gives us a cleaning plan for Stage 2."],
 ch="Step by step", head="Step by step: the first look", cols=["Check", "Found", "Plan"], widths=[3.4, 4.0, 4.8],
 rows=[["Duplicates", "3 rows", "Drop"], ["sold", "5 'x' values", "Drop those days"], ["temp", "20 missing", "Fill with median"]])
tips(["Result: a question and a cleaning plan", "Tip: count rows you expect", "Tip: frame it in business terms"],
 ["The result: a clear question, and a list of problems to fix.",
  "A tip. Work out how many rows you expect, like seven hundred and thirty one days, and compare. It's the quickest duplicate check there is.",
  "Another tip. Agree how success will be measured before you start, in terms the owner cares about, not just model scores."])
mistakes(["Vague questions", "Inputs from the future", "Skipping the first look"],
 ["Three mistakes to avoid.", "First, starting with a vague goal, like use A I on the sales data, instead of a specific question.",
  "Second, planning to use inputs that won't be known in time, like the actual weather tomorrow afternoon.",
  "Third, jumping straight to modelling without checking the raw file."])
practice("Why use the forecast temperature, not\nthe actual temperature, as an input?",
 "The forecast is known the night\nbefore; the actual isn't.",
 ["Your turn.", "Why should the model use the forecast temperature, rather than the actual temperature measured the next day?", "Pause and think.",
  "Because the baker decides the night before. The forecast is known then, and the actual temperature isn't, so using it would be a leak.", "Known at decision time."], a_at=3)

# ---------------- Stage 2
section(2, "Clean and Explore", "fix it, then understand it",
 ["Stage 2. Clean and explore.", "Now we fix the problems we found, and then find out what really drives croissant sales."], "Stage 2: Clean and explore")
add("bullets", ["Each cleaning choice should be quick to explain to the owner.",
 "Duplicates are simply removed, because the same day can't happen twice.",
 "Days with an unreadable count are dropped. There are only five, and guessing a sales figure would put made-up answers into the training data.",
 "Missing temperatures are filled with the median, because temperature is an input, not the answer, and twenty guesses won't change much."],
 ch="The cleaning choices", head="The cleaning choices",
 items=["Duplicates: remove", "Unreadable sales: drop the day", "Never invent the answer", "Missing temps: median"])
worked(2, "cleaning and exploring", "Clean the cafe file, then find how\nsales depend on the day, rain, holidays\nand temperature.", "clean, then explore",
 ["Let's work through it. First the three fixes from our plan, then a series of quick group summaries.",
  "Each summary answers one question about what drives sales."])
code("Cleaning", ["Drop duplicates, then copy, so we never change the raw table.",
 "To numeric with coerce turns the x values into gaps, and dropna removes those five days.",
 "We fill missing temperatures with the median, and add a day of week column: zero for Monday up to six for Sunday.",
 "Seven hundred and twenty six days remain: seven hundred and thirty one, minus the five lost counts. And zero gaps anywhere."],
 ["# cafe loaded as before"] + CLEAN, ["(726, 6)", "0"],
 [{"hl": [1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6, 7]}, {"hl": [8, 9], "out": 2}], ch="Cleaning", pre=L)
code("Summary", ["Describe the sold column.",
 "On a typical day, the cafe sells forty six croissants. That's the median. The mean is forty seven point two.",
 "The middle half of days sell between thirty nine and fifty five.",
 "The quietest day sold twenty, and the busiest eighty five. So a fixed batch of sixty is far too many on quiet days, and far too few on busy ones."],
 ["# cafe cleaned as before"] + SUMM, ["count    726.0", "mean      47.2", "std       11.4", "min       20.0", "25%       39.0", "50%       46.0", "75%       55.0", "max       85.0"],
 [{"hl": [1, 2]}, {"out": 7}, {"out": 7}, {"out": 8}], ch="Summary", pre=LC, maxh=6.2)
code("Day of the week", ["Group by day of the week, and take the mean.",
 "Monday to Friday are all very similar, at about forty two to forty three croissants.",
 "Saturday jumps to fifty seven point one.",
 "And Sunday is the busiest, at sixty one point two. The day of the week is clearly one of the biggest drivers."],
 ["# cafe cleaned as before"] + DOW, ["dow", "0    42.0", "1    43.2", "2    42.8", "3    42.4", "4    42.1", "5    57.1", "6    61.2"],
 [{"hl": [1, 2]}, {"out": 6}, {"out": 7}, {"out": 8}], ch="Day of the week", pre=LC, maxh=6.2)
add("chart", ["Here are those averages as a bar chart, starting at zero.",
 "Five similar weekdays, then a clear weekend jump.",
 "On a Sunday, the cafe sells about nineteen more croissants than on a typical weekday.",
 "A fixed batch of sixty is too many on every weekday, and only about right on Sundays."],
 ch="Sales by day", head="Average croissants sold", chart="bar", xr=[0, 8, 1], yr=[0, 70, 10],
 cats=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], series=[dict(y=DOWV, fmt="{:.0f}")], vals=True, xl=9.0, x=-1.6,
 steps=[{"series": [0]}, {"note": "Weekdays: ~42"}, {"hl": [6], "note": "Sunday: 61"}, {"note": "60 fits only Sunday"}])
code("Rain, holidays, weather", ["For rain and for holidays, we compare the average sales without and with.",
 "Rain: forty nine point three on dry days, forty two point five on rainy days. Rain costs about seven croissants.",
 "Holidays: forty seven point one normally, and sixty one point nine on holidays. A big boost.",
 "And temperature has a correlation of zero point three three with sales: a moderate link, so warmer days sell a little more. Remember Unit 6: these are links, and we're using them to predict, not to claim causes."],
 ["# cafe cleaned as before"] + OTHER, ["rain [49.3, 42.5]", "holiday [47.1, 61.9]", "temp corr: 0.33"],
 [{"hl": [1, 2, 3]}, {"out": 1}, {"out": 2}, {"hl": [4, 5], "out": 3}], ch="Rain, holidays, weather", pre=LC)
code("Two drivers together", ["Do the drivers simply add up? A pivot table shows day of the week down the side, rain across the top, and the average sales in each cell.",
 "On weekdays, rain lowers sales from about forty five to about thirty seven.",
 "On Saturdays and Sundays, rain lowers sales by a similar amount: Sunday drops from sixty two point seven to fifty seven point eight.",
 "Because the effects roughly add up, a simple linear model, which adds effects together, should work well. That's a hint for Stage 3."],
 ["# cafe cleaned as before"] + PIV, ["rain     0     1", "dow             ", "0     44.2  37.4", "1     45.6  38.4", "2     45.0  36.3", "3     44.9  37.6", "4     44.4  35.6", "5     58.3  54.1", "6     62.7  57.8"],
 [{"hl": [1, 2, 3, 4]}, {"out": 7}, {"out": 9}, {"out": 9}], ch="Two drivers together", pre=LC, maxh=6.4)
add("table", ["Step by step.", "Cleaning left seven hundred and twenty six trustworthy days.",
 "Exploring found four drivers: the weekend, holidays, rain and temperature.",
 "And it showed why a fixed batch fails: demand ranges from about forty on a rainy weekday to over sixty on a weekend or holiday."],
 ch="Step by step", head="Step by step: what drives sales", cols=["Driver", "Effect"], widths=[4.4, 7.8],
 rows=[["Weekend", "+15 to +19 croissants"], ["Holiday", "+15"], ["Rain", "-7"], ["Temperature", "Moderate link (r = 0.33)"]])
tips(["Result: four clear drivers", "Tip: explain each cleaning choice", "Tip: explore before modelling"],
 ["The result: we know what moves sales, before any model is trained.",
  "A tip. Make every cleaning choice something you could explain to the owner in one sentence.",
  "Another tip. Always explore before modelling. If the model later disagrees with what you saw, you'll know something is wrong."])
mistakes(["Filling in the answer", "Skipping exploration", "Reading links as causes"],
 ["Three mistakes to avoid.", "First, filling missing values in the target column. A model trained on guessed answers learns your guesses.",
  "Second, skipping exploration and letting the model find patterns you never check.",
  "Third, telling the owner that rain causes exactly seven fewer sales. It's a pattern in this data, good for prediction."])
practice("Sales on a rainy Sunday: about how\nmany would you expect, from these\naverages?",
 "About 61 - 7 = 54.",
 ["Your turn.", "Using these averages, roughly how many croissants would you expect to sell on a rainy Sunday?", "Pause and think.",
  "About fifty four: sixty one for a Sunday, minus about seven for rain. That's exactly the kind of sum a model does for us, more carefully.", "Add up the effects."], a_at=3)

# ---------------- Stage 3
section(3, "Model", "predict tomorrow's sales",
 ["Stage 3. Model.", "Now we let a model combine all four drivers, and test it on a year it has never seen."], "Stage 3: Model")
add("bullets", ["This data has a time order, so a random split would be a mistake. The model could learn from December twenty twenty five and then be tested on January twenty twenty five, using the future to predict the past.",
 "Instead, we train on all of twenty twenty four, and test on all of twenty twenty five. That's exactly how the cafe would use it: learn from the past, predict the future.",
 "We'll measure accuracy with the mean absolute error: on average, how many croissants the prediction is off by.",
 "And we'll compare three approaches: the current rule of always sixty, a linear regression, and a random forest."],
 ch="The plan", head="The modelling plan",
 items=["Split by time, not at random", "Train 2024, test 2025", "Mean absolute error", "Rule vs linear vs forest"])
worked(3, "predicting sales", "Train on 2024, test on 2025, and compare\na fixed rule, a linear regression and a\nrandom forest.", "split by time, then compare",
 ["Let's work through it. We'll build the features, split by year, and train two models.",
  "Then we'll compare them with the current rule, and look inside the winner."])
code("Features and split", ["The features are temperature, rain, holiday and the day of the week. We treat the day as a category, by turning it into text, so get dummies makes one column for each day.",
 "The target is sold.",
 "Train is true for every day in twenty twenty four.",
 "Three hundred and sixty two training days, and three hundred and sixty four test days. Each year lost a few days in cleaning."],
 ["# cafe cleaned as before"] + PREP, ["362 train days, 364 test days"],
 [{"hl": [1, 2, 3]}, {"hl": [4]}, {"hl": [5]}, {"hl": [6, 7], "out": 1}], ch="Features and split", pre=LC)
code("Three approaches", ["First, the current rule. Baking sixty every day is off by fourteen point four croissants on an average day.",
 "Second, a linear regression, trained on twenty twenty four. Its predictions for twenty twenty five are off by only five point four.",
 "Third, a random forest with three hundred trees. It's off by five point nine, slightly worse than the simpler model.",
 "The linear model wins. With a few clear, additive effects, a simple model is often the best choice, and it's easier to explain."],
 ["# X, y and tr as before"] + MODELS, ["fixed 60: 14.4", "linear: 5.4", "forest: 5.9"],
 [{"hl": [7, 8, 9], "out": 1}, {"hl": [1, 2, 10, 11, 12], "out": 2}, {"hl": [3, 4, 13, 14, 15, 16, 17], "out": 3}, {"out": 3}], ch="Three approaches", pre=LP, maxh=6.4)
add("bullets", ["Why did the random forest lose to the simpler model?",
 "A forest is great at finding complicated patterns, like effects that only appear in certain combinations. But here, the effects simply add up, as the pivot table showed.",
 "With only three hundred and sixty two training days, the forest also spends some of its effort learning noise, random ups and downs that don't repeat the next year.",
 "The linear model can only add effects together, which happens to be exactly the right shape for this data."],
 ch="Why simple won", head="Why the simple model won",
 items=["Forests find complex patterns", "Here, effects just add up", "Small data: forests learn noise", "Linear fits the true shape"])
code("What the model learned", ["A linear regression has one number, called a coefficient, for each feature. Here they are.",
 "Each degree warmer adds about zero point six croissants. Rain takes off about six point six. A holiday adds about eleven.",
 "The weekday columns are all negative, between about minus three and minus six, while Saturday is plus nine and Sunday plus fourteen.",
 "These match what we found by exploring. When the model agrees with the exploration, we can trust it much more."],
 ["# lr trained as before"] + COEF, ["temp        0.6", "rain       -6.6", "holiday    11.3", "dow_0      -5.7", "dow_1      -3.3", "dow_2      -5.4", "dow_3      -3.3", "dow_4      -5.5", "dow_5       9.0", "dow_6      14.1"],
 [{"hl": [1, 2]}, {"out": 3}, {"out": 10}, {"out": 10}], ch="What the model learned", pre=LM, maxh=6.4)
code("Errors by day", ["Where does the model make its biggest mistakes? We take the absolute error for every test day, and average it by day of the week.",
 "On weekdays, the model is off by about five croissants on average.",
 "Saturday is the hardest day, at six point four. Weekend crowds are less predictable.",
 "That's useful for the decision. The cafe might want a slightly bigger safety margin on Saturdays than on other days."],
 ["# yt, p_lr and tr as before"] + ERR, ["dow", "0    5.4", "1    5.0", "2    5.4", "3    5.3", "4    5.1", "5    6.4", "6    5.6"],
 [{"hl": [1, 2, 3]}, {"hl": [4], "out": 6}, {"out": 7}, {"out": 8}], ch="Errors by day", pre=LM, maxh=6.2)
add("chart", ["Here are the first four weeks of twenty twenty five. The first line is what customers actually wanted, and the second is what the model says to bake, with eight extra for safety.",
 "The model follows the weekly rhythm: low on weekdays, high at weekends.",
 "It isn't perfect. Some days are higher or lower than any model could know.",
 "But compared with a flat line at sixty, it's much closer to reality almost every day."],
 ch="Four weeks", head="January 2025: wanted vs baked", chart="line", xr=[0, 28, 7], yr=[0, 80, 20],
 series=[dict(x=list(range(1, 29)), y=YT, label="Wanted"), dict(x=list(range(1, 29)), y=PB, label="Model + 8")], xl=8.6, x=-1.8, xlabel="day",
 steps=[{"series": [0]}, {"series": [1], "note": "Follows the weekly rhythm"}, {"note": "Not perfect"}, {"note": "Better than flat 60"}])
add("table", ["Step by step.", "A time-based split gave a fair test: a whole year the model had never seen.",
 "The fixed rule was off by fourteen point four a day, the linear model by five point four, and the forest by five point nine.",
 "And the linear model's coefficients matched the exploration, which gives us confidence in it."],
 ch="Step by step", head="Step by step: modelling", cols=["Approach", "Average error"], widths=[5.4, 6.8],
 rows=[["Always bake 60", "14.4 croissants"], ["Linear regression", "5.4"], ["Random forest", "5.9"]])
tips(["Result: errors cut from 14.4 to 5.4", "Tip: split by time for time data", "Tip: try the simple model first"],
 ["The result: the linear model's errors are under half the size of the fixed rule's.",
  "A tip. When data has a time order, train on the past and test on the future.",
  "Another tip. Always try a simple model first. A complex one has to earn its place by doing clearly better."])
mistakes(["Random splits on time data", "Choosing the fanciest model", "Ignoring the coefficients"],
 ["Three mistakes to avoid.", "First, a random split on time data, which leaks the future into training.",
  "Second, choosing a complex model because it sounds impressive, even when it scores worse.",
  "Third, never looking at what the model learned. Strange coefficients are often the first sign of a bug or a leak."])
practice("The forest's error is 5.9 and the\nlinear model's is 5.4. Which would you\nchoose, and why?",
 "Linear: lower error, simpler\nand easier to explain.",
 ["Your turn.", "The random forest's error is five point nine, and the linear model's is five point four. Which would you choose?", "Pause and think.",
  "The linear model. It's more accurate here, and it's simpler and easier to explain to the owner.", "Simple and better wins."], a_at=3)

# ---------------- Stage 4
section(4, "Decide", "from predictions to a baking plan",
 ["Stage 4. Decide.", "A prediction isn't a decision. The cafe needs to know how many to bake, and that means balancing two kinds of mistake."], "Stage 4: Decide")
add("bullets", ["If the baker bakes exactly the prediction, they'll run short about half the time, because real sales land above the prediction roughly as often as below it.",
 "So the decision adds a safety margin. A bigger margin means fewer sell-outs, but more waste.",
 "Which balance is right is a business choice, not a data science one. The owner might care more about disappointed customers than about wasted dough.",
 "Our job is to show the trade-off clearly, in numbers the owner understands, and let them choose."],
 ch="Two kinds of mistake", head="Waste vs sell-outs",
 items=["Exact prediction: short half the time", "Margin: fewer sell-outs", "More margin: more waste", "The owner chooses"])
add("bullets", ["How will the baker actually use this? The simplest version is a small spreadsheet or app.",
 "Each evening, the baker types in tomorrow's forecast temperature, whether rain is expected, and whether it's a holiday. The day of the week fills itself in.",
 "The saved model gives a prediction, adds the safety margin, and shows one number: how many to bake.",
 "No charts, no statistics, just one number that fits into their routine. That's what a finished data science project often looks like."],
 ch="In the kitchen", head="How the baker uses it",
 items=["Type in the forecast", "Model predicts", "Add the margin", "One number to bake"])
worked(4, "the safety margin", "For 2025, compare baking 60 every day\nwith baking the prediction plus 0, 5 or\n8 extra croissants.", "simulate the year",
 ["Let's work through it, by replaying the whole of twenty twenty five with different baking rules.",
  "For each rule, we'll count waste, customers turned away, and sold-out days."])
code("Replaying the year", ["Outcome takes a baking plan for every day. Waste adds up the croissants left over, and short adds up the customers turned away. Out is the percentage of days that sold out.",
 "The current rule, sixty a day: four thousand nine hundred wasted, three hundred and forty seven customers turned away, and sold out on thirteen point seven percent of days.",
 "The exact prediction wastes only nine hundred and sixty two, but sells out on almost half of all days. Plus five is better balanced, but still sells out more often than now.",
 "Plus eight wastes three thousand and twenty seven, turns away only one hundred and sixty five, and sells out on twelve point four percent of days. Better than the current rule on every measure."],
 ["# yt, fixed and p_lr as before"] + WASTE, ["fixed 60: (4900, 347, 13.7)", "model + 0 (962, 1012, 47.3)", "model + 5 (2126, 356, 21.7)", "model + 8 (3027, 165, 12.4)"],
 [{"hl": [1, 2, 3, 4, 5, 6]}, {"hl": [7], "out": 1}, {"hl": [8, 9, 10], "out": 3}, {"out": 4}], ch="Replaying the year", pre=LM, maxh=6.4)
add("chart", ["Here's the waste for each rule, across the whole of twenty twenty five.",
 "Baking sixty every day threw away four thousand nine hundred croissants.",
 "The model plus eight threw away three thousand and twenty seven: one thousand eight hundred and seventy three fewer, a cut of thirty eight percent.",
 "And it did that while turning away fewer than half as many customers. That's a result the owner can see in the bin and in the queue."],
 ch="Waste per year", head="Croissants wasted in 2025", chart="bar", xr=[0, 5, 1], yr=[0, 5000, 1000],
 cats=["Fixed 60", "Model + 0", "Model + 5", "Model + 8"], series=[dict(y=[4900, 962, 2126, 3027])], vals=True, xl=8.4, x=-1.8,
 steps=[{"series": [0]}, {"hl": [0], "note": "4,900 wasted"}, {"hl": [3], "note": "38% less waste"}, {"note": "And fewer turned away"}])
add("table", ["Step by step.", "Every model-based rule wasted less than the current rule.",
 "Small margins sold out too often, so they'd swap waste for unhappy customers.",
 "A margin of eight beat the current rule on all three measures at once. That's the recommendation, with the trade-off table to back it up."],
 ch="Step by step", head="Step by step: 2025 replayed", cols=["Rule", "Wasted", "Turned away", "Sold out"], widths=[3.2, 2.8, 3.2, 3.0],
 rows=[["Fixed 60", "4,900", "347", "13.7%"], ["Model + 0", "962", "1,012", "47.3%"], ["Model + 5", "2,126", "356", "21.7%"], ["Model + 8", "3,027", "165", "12.4%"]])
tips(["Result: less waste, fewer sell-outs", "Tip: measure in business terms", "Tip: show the trade-off"],
 ["The result: a baking rule that beats the current one on waste, customers and sell-out days.",
  "A tip. Translate model errors into the things people care about, like croissants and customers. Mean absolute error alone wouldn't convince the owner.",
  "Another tip. Show the whole trade-off table, not just your favourite row, so the owner can make the final choice."])
mistakes(["Baking the exact prediction", "Choosing for the owner", "Testing the rule on training data"],
 ["Three mistakes to avoid.", "First, using the raw prediction as the decision, which sells out half the time.",
  "Second, picking the margin yourself without showing the owner the trade-off.",
  "Third, choosing the margin by replaying the training year. Choose and check it on data the model hasn't learned from."])
practice("The owner says sell-outs matter most.\nWhich margin should they consider?",
 "A bigger one, like +10,\naccepting more waste.",
 ["Your turn.", "The owner says that sell-outs matter more than waste. Which way should the margin move?", "Pause and think.",
  "Up, to something like ten or more, accepting extra waste in return for fewer sold-out days. We'd replay the year again to show the exact numbers.", "Their priorities, your numbers."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "the report, and the whole course",
 ["Now, let's put the whole project together.", "We'll write the one-page report for the owner, and then look back at the whole course."], "The whole unit: the report and the course")
add("table", ["Here's the report, on one page.",
 "The question: how many croissants to bake each day. The finding: sales depend on the weekend, holidays, rain and temperature, all known the night before.",
 "The recommendation: bake the model's prediction plus eight. In twenty twenty five, that would have wasted thirty eight percent fewer croissants, and turned away fewer than half as many customers.",
 "And the next steps: keep recording sales, retrain the model every few months, and review the margin together each season."],
 ch="The report", head="Report: croissant baking", cols=["Section", "Summary"], widths=[3.0, 9.2],
 rows=[["Question", "How many to bake each day?"], ["Drivers", "Weekend, holidays, rain, temperature"], ["Recommendation", "Prediction + 8"], ["Impact (2025)", "-38% waste, -52% turned away"], ["Next", "Retrain, review margin"]])
add("bullets", ["How should you present this to the owner? Lead with the result, not the method.",
 "Start with the headline: thirty eight percent less waste, and fewer than half as many customers turned away. Then show the trade-off table, and the one chart of waste per year.",
 "Keep words like regression and coefficients for the appendix. The owner needs to trust the result, and to know what to do tomorrow.",
 "If they ask how it works, the answer can be one sentence: it learns how weekends, holidays, rain and temperature changed sales in the past."],
 ch="Presenting it", head="Presenting to the owner",
 items=["Lead with the result", "Trade-off table and one chart", "Jargon in the appendix", "How it works: one sentence"])
add("bullets", ["A good report is also honest about its limits.",
 "The model has only seen two years, so a new competitor next door, or a price change, could make it wrong.",
 "The file counted the croissants customers wanted, but in real life a cafe only knows what it sold. On sold-out days, true demand is hidden, and a real project would need to handle that.",
 "Saying this out loud makes the owner trust the rest of the report more, not less."],
 ch="Limits", head="Limits of this project",
 items=["Only two years of data", "New events can break it", "Hidden demand on sold-out days", "Honesty builds trust"])
add("table", ["Now let's look back at the whole course, and what each unit gave you.",
 "Units one and two: what data science is, and how to load and explore any dataset with pandas. Unit three: cleaning messy data.",
 "Units four, five and six: honest charts, summary statistics, and the difference between correlation and causation.",
 "Unit seven: preparing data for a model without leakage. And Unit eight: putting it all together, from a raw file to a decision."],
 ch="The whole course", head="The whole course", cols=["Units", "Skill"], widths=[2.4, 9.8],
 rows=[["1-2", "Questions, loading, exploring"], ["3", "Cleaning"], ["4-6", "Charts, statistics, causation"], ["7", "Preparing data, avoiding leaks"], ["8", "A complete project"]])
add("bullets", ["Where should you go from here?",
 "Pick a dataset you care about, from sport, music, school or your own life, and run the same five stages on it. That project is the best thing you can show anyone.",
 "Then go deeper into the models themselves. Sigma AI Academy has full courses on machine learning, deep learning and large language models.",
 "Whatever you build, keep the habits from this course: a clear question, honest checks, and results people can act on."],
 ch="What's next", head="Where to go next",
 items=["Your own dataset project", "Same five stages", "Machine learning courses", "Keep the honest habits"])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Turn a business problem into a precise question, using only inputs known at decision time.",
 "Check, clean and explore the data before any model sees it.",
 "Split time data by time, start with a baseline, and prefer the simplest model that wins.",
 "Turn predictions into decisions, and show the trade-off in business terms.",
 "And report the result, the next steps and the limits honestly."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["A precise question", "Check, clean, explore", "Time split, baseline, simple model", "Decisions and trade-offs", "An honest report"])
practice("A shop wants to predict daily ice cream\nsales. Name the five project stages\nyou'd follow.",
 "Question, check and clean,\nexplore, model, decide and report.",
 ["One last question.", "An ice cream shop wants to predict daily sales. What are the stages you'd follow?", "Pause and think.",
  "Set a clear question, load and clean the data, explore it, model it with a time split and a baseline, then turn the predictions into a decision and report it.", "The same path, every time."], a_at=3)
add("outro", ["That's Unit 8, and the end of Data Science for AI. You can now take a raw file all the way to a decision that saves real waste.",
 "Try it yourself: change the margin to ten, and replay the year to see the trade-off.",
 "If this course helped you, subscribe to Sigma AI Academy, and share your own project in the comments.",
 "Thank you for learning with us. See you in the next course."], next="Course complete: Data Science for AI")

load_api(S, META["slug"])
if __name__ == "__main__": main(S, META)
