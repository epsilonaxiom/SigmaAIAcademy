from ds_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, main, run
META = dict(
 slug="ds_u1", course=COURSE, unit_no=1, unit=UNITS[0],
 units=UNITS,
 title="What Is Data Science? A Beginner's First Project in Python | Data Science for AI Unit 1",
 summary="Warm days get 3.2 times as many bike rides as cold ones, and you can find that out in five lines of Python. In this first unit of Data Science for AI you learn what data science is, how it connects to AI and machine learning, and what data really looks like: rows, columns and types. You follow the data science process from a question to an answer, explore a year of city bike hire data with pandas, draw your first charts, and see why AI needs good data by training a model on clean data and on messy data. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a mini project that answers a real business question and predicts tomorrow's rides. Every program shown was run, and the output on screen is real.",
 prev="This is the first unit of the course", next="Data Science for AI, Unit 2: Loading and Exploring a Dataset",
 tags="what is data science, data science for beginners, data science for AI, pandas tutorial, python data analysis, data science process, garbage in garbage out, first data project, machine learning data, Sigma AI Academy",
 hashtags="#DataScience #Python #AI",
 thumb=("DATA SCIENCE  ·  UNIT 1", "WHAT IS", "DATA?", "your first data project"),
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
HOOK = ["hot = bikes[bikes.temp > 20].rides.mean()",
 "cold = bikes[bikes.temp < 5].rides.mean()",
 'print(f"warm days: {hot:.0f} rides")',
 'print(f"cold days: {cold:.0f} rides")',
 'print(f"{hot / cold:.1f} times as many")']
LOOK = ["print(bikes.shape)",
 "print(bikes.head(3).to_string(index=False))"]
RAINQ = ["wet = bikes[bikes.rain].rides.mean()",
 "dry = bikes[~bikes.rain].rides.mean()",
 'print(f"rainy days: {wet:.0f} rides")',
 'print(f"dry days:   {dry:.0f} rides")',
 'print(f"rain costs {dry - wet:.0f} rides/day")']
TYPES = ["print(bikes.dtypes.to_string())"]
MONTH = ["bikes['month'] = bikes.date.dt.month",
 "by_month = bikes.groupby('month').rides.mean()",
 "print(by_month.round().astype(int)",
 "      .to_string())"]
WEEK = ["avg = bikes.groupby('weekend').rides.mean()",
 "print(avg.round().astype(int).to_string())",
 "extra = avg[True] - avg[False]",
 'print(f"weekends: +{extra:.0f} rides a day")']
FIT = ["from sklearn.linear_model import (",
 "    LinearRegression)",
 "from sklearn.metrics import (",
 "    mean_absolute_error as mae)",
 "X = bikes[['temp', 'rain', 'weekend']]",
 "y = bikes.rides",
 "train, test = X.index < 300, X.index >= 300",
 "m = LinearRegression().fit(X[train], y[train])",
 "err = mae(y[test], m.predict(X[test]))",
 'print(f"clean data: off by {err:.0f} rides")']
BAD = ["bad = X.copy()",
 "# 1 in 3 temperatures typed in Fahrenheit",
 "oops = rng.random(365) < 1 / 3",
 "bad.loc[oops, 'temp'] = bad.temp * 9 / 5 + 32",
 "m2 = LinearRegression().fit(bad[train],",
 "                            y[train])",
 "err2 = mae(y[test], m2.predict(bad[test]))",
 'print(f"messy data: off by {err2:.0f} rides")']
PRED = ["sat = pd.DataFrame({'temp': [22],",
 "    'rain': [False], 'weekend': [True]})",
 'print("Saturday, 22 C, dry:",',
 "      round(m.predict(sat)[0]), 'rides')"]
G = run(BIKES + MONTH + WEEK + RAINQ)
BYM = [int(round(v)) for v in G["by_month"]]
AVG = [int(round(v)) for v in G["avg"]]
WD = [int(round(G["wet"])), int(round(G["dry"]))]
G2 = run(BIKES)
TEMPS, RIDES = list(G2["bikes"].temp), list(G2["bikes"].rides)

# ---------------- Hook + intro
code("Warm days, more bikes", ["Here's a year of data from a city bike hire scheme: one row for every day, with the temperature, whether it rained, and how many rides people took.",
 "Question: do people ride more when it's warm? We take the days above twenty degrees, and the days below five, and find the average rides for each.",
 "Warm days: one thousand one hundred and eighty four rides. Cold days: three hundred and sixty four.",
 "Three point two times as many. Five lines of code turned a table of numbers into a fact the bike company can plan around.",
 "That's data science. In this video, you'll learn what it is, why every A I system depends on it, and you'll do your first complete project."],
 ["# a year of bike hire data (built below)"] + HOOK, ["warm days: 1184 rides", "cold days: 364 rides", "3.2 times as many"],
 [{}, {"hl": [1, 2]}, {"hl": [3, 4], "out": 2}, {"hl": [5], "out": 3}, {"out": 3}], ch="Warm days, more bikes", pre=BIKES)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Data Science for AI, Unit 1: what data science is, and why A I needs it.",
 "First, you'll learn what data scientists actually do, and how data science connects to A I and machine learning.",
 "Then you'll look closely at data itself: rows, columns, and the different types of values.",
 "Next, you'll follow the data science process, from a question all the way to an answer.",
 "And finally, you'll see why A I needs good data, by training the same model on clean and messy data.",
 "After each lesson, we work through an example together, step by step, with real code and real output."],
 ch="Introduction", course=COURSE, unit="Unit 1: What Data Science Is and Why AI Needs It",
 topics=["1  What is data science?", "2  Rows, columns and types", "3  From question to answer", "4  Why AI needs good data"], at=[2, 3, 4, 5])

# ---------------- Lesson 1
section(1, "What Is Data Science?", "questions, data, answers",
 ["Lesson 1. What is data science?", "Let's start with what data scientists actually do all day."], "Lesson 1: What is data science?")
add("bullets", ["Data science is the skill of turning data into useful answers. You start with a question, find the right data, clean it, explore it, and explain what it tells you.",
 "It mixes three things: programming, to handle lots of data; statistics, to know which patterns are real; and knowledge of the subject, so you ask the right questions.",
 "The tools are often Python with libraries like pandas, which you'll use throughout this course.",
 "And the result isn't just a number. It's a decision someone can make, like how many bikes to put out on a warm Saturday."],
 ch="What is data science?", head="What is data science?",
 items=["Data into useful answers", "Programming, statistics, subject", "Python and pandas", "The result: a decision"])
add("table", ["Data science is everywhere, often where you don't see it.",
 "Streaming services use it to decide which shows to recommend, and which new shows to make.",
 "Weather services combine millions of measurements to make forecasts. Hospitals use it to predict which patients need extra care, and when wards will be busy.",
 "And sports teams use it to pick players, plan tactics, and prevent injuries."],
 ch="Where it's used", head="Data science around you", cols=["Where", "Question"], widths=[3.4, 8.8],
 rows=[["Streaming", "What will this person enjoy next?"], ["Weather", "Will it rain here tomorrow?"], ["Hospitals", "Who needs extra care, and when?"], ["Sports", "Which players, which tactics?"]])
add("bullets", ["So how does data science connect to A I and machine learning?",
 "Machine learning is a set of methods that learn patterns from data, like a model that predicts rides from the weather. It's one tool that data scientists use.",
 "Artificial intelligence is the bigger goal: computers doing things that seem intelligent. Today, most A I is built with machine learning.",
 "And every machine learning model is only as good as the data it learns from. Finding, cleaning and understanding that data is data science. That's why this course is called Data Science for A I."],
 ch="Data science, ML and AI", head="Data science, ML and AI",
 items=["ML: methods that learn from data", "AI: the bigger goal", "Most AI is built with ML", "ML needs good data: data science"])
add("table", ["Data science teams usually have a few different roles.",
 "A data analyst answers questions about what happened, with tables, charts and reports.",
 "A data scientist goes further, with statistics and models that predict what will happen, or explain why.",
 "A data engineer builds the pipelines that collect, store and move the data. And a machine learning engineer turns models into reliable products. In this course, you'll practise the core skills behind all four."],
 ch="Roles", head="Data roles", cols=["Role", "Main question"], widths=[4.2, 8.0],
 rows=[["Data analyst", "What happened?"], ["Data scientist", "Why, and what next?"], ["Data engineer", "How does data flow?"], ["ML engineer", "How do models run reliably?"]])
worked(1, "asking a question", "Does rain change how many bike rides\npeople take? Compare rainy days with dry\ndays.", "one question, one answer",
 ["Let's work through an example. We'll ask one clear question, and answer it with the bike data.",
  "First, let's see how the data was made, so we know what we're working with."])
code("The bike data", ["Here's how the data is built. Three hundred and sixty five days in twenty twenty five, starting on the first of January.",
 "The temperature follows the seasons: cold in January, warm in July, with some random variation each day.",
 "About thirty percent of days have rain, and the weekend column is true on Saturdays and Sundays.",
 "The number of rides goes up with temperature and at weekends, and down when it rains, plus some randomness. Real data would come from the bike scheme's records. We made it so you can run every line yourself."],
 BIKES, [], [{"hl": [2, 3, 4]}, {"hl": [5, 6, 7]}, {"hl": [8, 9]}, {"hl": [10, 11, 12, 13, 14, 15, 16]}], ch="The bike data", maxh=6.4)
code("Rain or dry?", ["bikes dot rain is true on rainy days. So bikes, with that in square brackets, keeps only the rainy rows. Then we take the mean of the rides column.",
 "The tilde means not, so the second line keeps the dry days.",
 "Rainy days: five hundred and fifteen rides. Dry days: eight hundred and twenty two.",
 "Rain costs the bike company about three hundred rides a day."],
 ["# bikes as before"] + RAINQ, ["rainy days: 515 rides", "dry days:   822 rides", "rain costs 307 rides/day"],
 [{"hl": [1]}, {"hl": [2]}, {"hl": [3, 4], "out": 2}, {"hl": [5], "out": 3}], ch="Rain or dry?", pre=BIKES)
add("chart", ["Here's the same answer as a chart. Two bars: rainy days and dry days.",
 "The dry bar is about sixty percent taller. Even someone who never reads the numbers can see that rain matters.",
 "Notice the axis starts at zero. That keeps the bars honest. In Unit 4, you'll see how charts can mislead when it doesn't."],
 ch="Rain as a chart", head="Average rides per day", chart="bar", xr=[0, 3, 1], yr=[0, 1000, 200],
 cats=["Rainy", "Dry"], series=[dict(y=WD)], vals=True, xl=6.0, x=-2.4,
 steps=[{"series": [0]}, {"note": "Dry: about 60% more"}, {"note": "Axis starts at zero"}])
add("table", ["Step by step.", "The question was clear: does rain change the number of rides?",
 "We split the days into two groups, rainy and dry, and found the average for each group.",
 "The answer: about three hundred fewer rides on rainy days. That's a fact the company can use, for example to plan bike repairs on rainy days, when fewer bikes are needed."],
 ch="Step by step", head="Step by step: rain or dry?", cols=["Step", "Result"], widths=[5.2, 7.0],
 rows=[["Question", "Does rain change rides?"], ["Split", "Rainy days, dry days"], ["Average", "515 vs 822"], ["Answer", "About 300 fewer when it rains"]])
tips(["Result: rain costs ~300 rides a day", "Tip: start with a clear question", "Tip: compare groups"],
 ["The result: rain costs the bike company about three hundred rides a day.",
  "A tip. Always start with a clear question. Tell me something interesting about this data is much harder to answer than does rain change rides.",
  "Another tip. Comparing groups, like rainy and dry, is one of the simplest and most powerful moves in data science."])
mistakes(["No question at all", "Trusting one day", "Forgetting how data was made"],
 ["Three mistakes to avoid.", "First, diving into data with no question. You'll find lots of numbers and no answers.",
  "Second, judging from one day. One rainy Saturday tells you very little. Averages over many days tell you much more.",
  "Third, forgetting how the data was collected. If the counter breaks on rainy days, rain would look much worse than it really is."])
practice("Write the line that finds the average\nrides on weekend days.",
 "bikes[bikes.weekend].rides.mean()",
 ["Your turn.", "Write the line that finds the average number of rides on weekend days.", "Pause and think.",
  "bikes, then in square brackets bikes dot weekend, then dot rides dot mean.", "The same pattern as the rain question."], a_at=3)

# ---------------- Lesson 2
section(2, "Rows, Columns and Types", "what data looks like",
 ["Lesson 2. Rows, columns and types.", "Before you can analyse data, you need to know its shape, and what kind of values it holds."], "Lesson 2: Rows, columns and types")
add("bullets", ["Most data in data science is a table. Each row is one thing you measured, like one day, one person or one sale.",
 "Each column is one property of that thing, like the temperature, a person's age, or the price of the sale.",
 "Data scientists call this tidy data: one row per thing, one column per property, and one value per cell.",
 "In pandas, a table is called a DataFrame, and each column is a Series. You'll use both in every unit of this course."],
 ch="Tables", head="Data as a table",
 items=["Row: one thing measured", "Column: one property", "Tidy: one value per cell", "pandas: DataFrame and Series"])
add("table", ["Values come in different types, and the type decides what you can do with them.",
 "Numbers can be measured, like temperature, or counted, like rides. You can average them.",
 "Categories are labels, like rain or dry, or the name of a city. You count them instead of averaging them. A true or false category is called a boolean.",
 "And dates and times, and free text, need special tools. In pandas, a date column lets you pull out the month or the day of the week."],
 ch="Types of values", head="Types of values", cols=["Type", "Example", "You can..."], widths=[3.0, 4.4, 4.8],
 rows=[["Number", "temp 18.5, rides 950", "Average, add, compare"], ["Category", "rain True, city", "Count, group by"], ["Date", "2025-07-14", "Month, weekday"], ["Text", "a review", "Search, count words"]])
add("bullets", ["Where does data come from? Often from machines: sensors, like a bike dock that counts every ride, or the logs a website keeps of every click.",
 "From people: forms, surveys, reviews and messages.",
 "From organisations: sales records, school results, and public datasets that governments and researchers publish for anyone to use.",
 "Knowing where your data came from tells you what could be wrong with it. A survey only hears from people who answered. A sensor can break."],
 ch="Where data comes from", head="Where data comes from",
 items=["Machines: sensors and logs", "People: forms and surveys", "Organisations: records, open data", "The source tells you the risks"])
worked(2, "the shape and types", "Find the shape of the bike table, its\nfirst rows, and the type of each column.", "know your table",
 ["Let's work through an example. These are the first commands a data scientist runs on any new table.",
  "Shape, the first few rows, and the types."])
code("Shape and first rows", ["Shape gives the number of rows and columns: three hundred and sixty five rows, one per day, and five columns.",
 "Head shows the first rows. We use three here.",
 "The first of January: four point three degrees, no rain, a weekday, and four hundred and twenty three rides. The second of January was rainy, and had only one hundred and ninety nine rides."],
 ["# bikes as before"] + LOOK, ["(365, 5)", "      date  temp  rain  weekend  rides", "2025-01-01   4.3 False    False    423", "2025-01-02   5.7  True    False    199", "2025-01-03   4.2 False    False    546"],
 [{"hl": [1], "out": 1}, {"hl": [2]}, {"out": 5}], ch="Shape and first rows", pre=BIKES)
code("Column types", ["Dtypes shows the type pandas has given each column.",
 "Date is a datetime, which means pandas understands it as a date, not just text.",
 "Temp is a float, a number with a decimal point. Rain and weekend are booleans, true or false.",
 "And rides is an integer, a whole number. Every column has the type we'd expect, which is a good sign. In Unit 3, you'll see what happens when it doesn't."],
 ["# bikes as before"] + TYPES, ["date       datetime64[us]", "temp              float64", "rain                 bool", "weekend              bool", "rides               int64"],
 [{"hl": [1]}, {"out": 1}, {"out": 4}, {"out": 5}], ch="Column types", pre=BIKES)
add("table", ["Step by step.", "Shape: three hundred and sixty five rows and five columns. One row per day, so no days are missing.",
 "Head: the values look sensible. Cold days in January, with a few hundred rides.",
 "Types: a date, a number, two booleans and a whole number. Checking the types early saves a lot of confusing errors later."],
 ch="Step by step", head="Step by step: know your table", cols=["Check", "Result"], widths=[4.2, 8.0],
 rows=[["Shape", "365 rows, 5 columns"], ["Head", "Values look sensible"], ["Types", "datetime, float, bool, bool, int"]])
tips(["Result: 365 tidy rows, 5 columns", "Tip: shape, head, dtypes first", "Tip: one row = one what?"],
 ["The result: a tidy table, one row per day, with the right type in every column.",
  "A tip. Run shape, head and dtypes on every new table, before anything else.",
  "Another tip. Always be able to say what one row means. Here, one row is one day. If you can't say it, the table probably isn't tidy."])
mistakes(["Averaging categories", "Skipping the type check", "Unclear rows"],
 ["Three mistakes to avoid.", "First, averaging a category. The average city doesn't mean anything.",
  "Second, skipping the type check. A number stored as text can't be averaged, and the error can be confusing.",
  "Third, mixing different kinds of rows in one table, like daily totals and monthly totals together."])
practice("A table of students has one row per\nstudent, with name, age, year group and\ntest score. Which are categories?",
 "Name and year group are categories.\nAge and test score are numbers.",
 ["Your turn.", "A table of students has one row per student, with their name, age, year group and test score. Which columns are categories?", "Pause and think.",
  "Name and year group are categories. Age and test score are numbers.", "Year group looks like a number, but it's really a label."], a_at=3)

# ---------------- Lesson 3
section(3, "From Question to Answer", "the data science process",
 ["Lesson 3. From question to answer.", "Data science projects follow a pattern. Let's learn it, and use it on a real question."], "Lesson 3: From question to answer")
add("flow", ["Here's the data science process, in six steps.", "First, ask a clear question.", "Then collect the data that could answer it.", "Clean it, fixing errors and gaps.", "Explore it, with numbers and charts.", "Model it, if you need predictions.", "And communicate the answer, so someone can act on it.", "In practice, you loop back often. Exploring usually leads to new questions."],
 ch="The process", head="The data science process", steps=["Ask", "Collect", "Clean", "Explore", "Model", "Tell"], note="Real projects loop back often", at=[1, 2, 3, 4, 5, 6, 7])
add("bullets", ["Each step has its own unit in this course.",
 "Unit 2 covers loading and exploring data. Unit 3 is all about cleaning, and Unit 4 is about drawing charts that tell the truth.",
 "Units 5 and 6 cover summary statistics, patterns, and the big trap of correlation and causation.",
 "And Unit 7 prepares data for a model, before Unit 8 puts the whole process together in one complete project."],
 ch="The course map", head="The course map",
 items=["Unit 2: load and explore", "Units 3-4: clean, chart", "Units 5-6: stats, causation", "Units 7-8: models, project"])
add("bullets", ["The first step, asking, is the one most people rush. A good data question has three properties.",
 "It's specific. Not, is the bike scheme doing well, but, how many rides do we get on a typical summer weekend?",
 "It's answerable with data you have, or could get.",
 "And it's useful: someone will do something differently because of the answer. If nobody would act on it, it's probably not worth the time."],
 ch="Good questions", head="What makes a good question?",
 items=["Specific", "Answerable with data", "Useful: leads to action", "Not: is it doing well?"])
worked(3, "weekends and seasons", "Do weekends get more rides? And which\nmonths are busiest? Answer both with\ngroupby, then a chart.", "ask, explore, tell",
 ["Let's work through an example. We'll answer two questions with one powerful pandas tool: groupby.",
  "Then we'll draw the answer as a chart, so anyone can see it at a glance."])
code("Weekends", ["Groupby splits the table into groups by the weekend column, and mean finds the average rides for each group.",
 "Weekdays: six hundred and eighty seven. Weekends: eight hundred and fifty six.",
 "Weekends get about one hundred and seventy more rides a day. People ride for fun at the weekend, as well as to get to work."],
 ["# bikes as before"] + WEEK, ["weekend", "False    687", "True     856", "weekends: +169 rides a day"],
 [{"hl": [1, 2]}, {"out": 3}, {"hl": [3, 4], "out": 4}], ch="Weekends", pre=BIKES)
code("Month by month", ["Now the seasons. dt dot month pulls the month number out of each date, and we save it as a new column.",
 "Then groupby month, and the mean of the rides.",
 "January and February: under four hundred rides a day. June and July: over a thousand.",
 "December drops back to four hundred and forty four. It's a clear seasonal pattern. But a list of twelve numbers is hard to read, so let's draw it."],
 ["# bikes as before"] + MONTH, ["month", "1      396", "2      393", "3      535", "4      733", "5      937", "6     1087", "7     1080", "8     1034", "9      871", "10     733", "11     561", "12     444"],
 [{"hl": [1]}, {"hl": [2]}, {"out": 8}, {"out": 13}], ch="Month by month", pre=BIKES, maxh=6.4)
add("chart", ["Here are the same twelve numbers as a bar chart, one bar per month.",
 "Now the pattern jumps out: a smooth rise from winter to a peak in June and July, then a fall through the autumn.",
 "June is the busiest month, with one thousand and eighty seven rides a day, almost three times as many as February.",
 "One chart tells the bike company when to add extra bikes, and when to schedule repairs. That's the communicate step."],
 ch="The months as a chart", head="Average rides per day, by month", chart="bar", xr=[0, 13, 1], yr=[0, 1200, 200],
 cats=["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"], series=[dict(y=BYM)], vals=True, xl=9.0, x=-1.6,
 steps=[{"series": [0]}, {"note": "Winter low, summer peak"}, {"hl": [5], "note": "June: 1,087 a day"}, {"note": "Plan bikes and repairs"}])
add("table", ["Step by step.", "Weekends: one hundred and sixty nine more rides a day than weekdays.",
 "Months: from about four hundred in winter to over a thousand in summer.",
 "And the chart made the seasonal pattern obvious in a second. The numbers and the chart say the same thing, but the chart is how you'd show it to the bike company."],
 ch="Step by step", head="Step by step: weekends and seasons", cols=["Question", "Answer"], widths=[5.2, 7.0],
 rows=[["Weekends busier?", "Yes, +169 rides a day"], ["Busiest month?", "June, 1,087 a day"], ["Quietest month?", "February, 393 a day"]])
tips(["Result: summer and weekends are busiest", "Tip: groupby answers 'by what?'", "Tip: show answers as charts"],
 ["The result: the busiest days are summer weekends, and the quietest are winter weekdays.",
  "A tip. Whenever a question contains the word by, like rides by month, reach for groupby.",
  "Another tip. When you communicate an answer, use a chart. Most people see a pattern in a chart much faster than in a list of numbers."])
mistakes(["Skipping steps", "A chart with no question", "Stopping at the number"],
 ["Three mistakes to avoid.", "First, jumping straight to a model, and skipping cleaning and exploring.",
  "Second, drawing charts with no question in mind. A chart should answer something.",
  "Third, stopping at the number. Seven hundred and thirty three means nothing until you say what someone should do about it."])
practice("How would you find the average\ntemperature in each month?",
 "bikes.groupby('month').temp.mean()",
 ["Your turn.", "How would you find the average temperature in each month?", "Pause and think.",
  "bikes dot groupby month, then dot temp dot mean.", "Same pattern, different column."], a_at=3)

# ---------------- Lesson 4
section(4, "Why AI Needs Good Data", "garbage in, garbage out",
 ["Lesson 4. Why A I needs good data.", "A model can only learn what's in its data, including the mistakes."], "Lesson 4: Why AI needs good data")
add("bullets", ["There's an old saying in computing: garbage in, garbage out. If the data going in is wrong, the answers coming out will be wrong too.",
 "With A I, it's worse. A model doesn't just repeat the mistakes. It learns patterns from them, and then uses those patterns on new data.",
 "Common problems include missing values, typing errors, mixed units, duplicated rows, and labels that are simply wrong.",
 "Data scientists often say that most of a project's time goes on getting the data right. The modelling part is usually much shorter."],
 ch="Garbage in, garbage out", head="Garbage in, garbage out",
 items=["Bad data in, bad answers out", "Models learn the mistakes", "Gaps, typos, units, duplicates", "Most time: getting data right"])
add("bullets", ["Here's a real example. In twenty twenty, during the pandemic, nearly sixteen thousand positive Covid test results in England went missing from the official counts.",
 "The cause was an old spreadsheet file format, which had a limit on the number of rows. When a file got too big, the extra rows were silently dropped.",
 "Contacts of those people weren't traced for several days.",
 "Nothing was wrong with the tests, or with the people. The data pipeline failed, quietly. Checking your data at every step is how you catch problems like this."],
 ch="A real case", head="A real case: the missing rows",
 items=["2020: ~16,000 results missing", "Old file format row limit", "Contact tracing delayed", "Check data at every step"])
add("bullets", ["Good data matters even more for big A I systems. Large language models learn from enormous amounts of text from the internet, books and code.",
 "A lot of internet text is low quality: spam, repeated pages, mistakes and worse. So A I companies spend huge effort filtering and cleaning their training data.",
 "Researchers have found that a smaller amount of carefully cleaned data can train a better model than a much larger amount of messy data.",
 "So the skills in this course, checking, cleaning and understanding data, are exactly the skills behind modern A I."],
 ch="Data for big AI", head="Data for big AI",
 items=["Huge amounts of text", "Lots of it is low quality", "Clean beats big", "Same skills, bigger scale"])
worked(4, "clean vs messy data", "Train a model to predict rides from\nthe weather, on clean data and on data\nwith a unit mix-up.", "same model, different data",
 ["Let's work through an example. We'll train a simple model on the bike data, and measure how far off its predictions are.",
  "Then we'll make one realistic mistake in the data, and train it again."])
code("A model on clean data", ["We import linear regression, and a measure called mean absolute error, which is how far off the predictions are, on average.",
 "The inputs are temperature, rain and weekend. The target is rides.",
 "We train on the first three hundred days, and test on the last sixty five, which the model hasn't seen.",
 "On clean data, the predictions are off by sixty seven rides a day, on average. That's pretty good, when a typical day has several hundred rides."],
 ["# bikes as before"] + FIT, ["clean data: off by 67 rides"],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8]}, {"hl": [9, 10], "out": 1}], ch="A model on clean data", pre=BIKES, maxh=6.0)
code("A model on messy data", ["Now a realistic mistake. Imagine the data came from three different stations, and one of them recorded temperatures in Fahrenheit instead of Celsius.",
 "So one in three temperatures is converted to Fahrenheit. Ten degrees Celsius becomes fifty.",
 "We train exactly the same model on this messy data, and test it the same way.",
 "Now the predictions are off by two hundred and sixty rides, almost four times worse. Same model, same code. Only the data changed."],
 ["# X, y, train, test as before"] + BAD, ["messy data: off by 260 rides"],
 [{"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6, 7]}, {"hl": [8], "out": 1}], ch="A model on messy data", pre=BIKES + FIT[:-1])
add("table", ["Step by step.", "On clean data, the model was off by sixty seven rides a day.",
 "On data with one unit mix-up, it was off by two hundred and sixty. The model can't know that fifty sometimes means ten.",
 "The fix isn't a better model. It's better data: spotting the mixed units and converting them. That's what Unit 3 is about."],
 ch="Step by step", head="Step by step: clean vs messy", cols=["Data", "Average error"], widths=[6.1, 6.1],
 rows=[["Clean", "67 rides"], ["1 in 3 temps in Fahrenheit", "260 rides"], ["Fix", "Better data, not a better model"]])
add("bullets", ["Bad data doesn't only make models less accurate. It can make them unfair.",
 "If one group of people is missing from the data, or measured less carefully, the model will work worse for them, and nobody may notice.",
 "That's why data scientists check not just whether data is clean, but who is in it, and who isn't.",
 "Our companion course, AI Ethics and Safety in Practice, goes deep into this. In this course, we'll keep asking the same question: does this data really represent the world we care about?"],
 ch="Data and fairness", head="Bad data can be unfair data",
 items=["Missing groups, worse results", "Often nobody notices", "Check who is in the data", "Does it represent the world?"])
tips(["Result: messy data, 4x worse", "Tip: check units and ranges", "Tip: test on unseen data"],
 ["The result: one unit mix-up made the model almost four times worse.",
  "A tip. Check units and ranges in every column. A temperature of sixty in London should make you suspicious straight away.",
  "Another tip. Always test a model on data it hasn't seen. That's the only fair way to measure it."])
mistakes(["Blaming the model", "Not checking ranges", "Testing on training data"],
 ["Three mistakes to avoid.", "First, blaming the model, and trying fancier ones, when the real problem is the data.",
  "Second, never checking the minimum and maximum of each column. That's where unit mix-ups and typos show up.",
  "Third, testing on the same data the model was trained on. It looks better than it really is."])
practice("A column of heights has values like\n1.72, 1.65 and 168. What's probably\nwrong?",
 "Mixed units: metres and centimetres.\n168 is probably 1.68 m.",
 ["Your turn.", "A column of people's heights has values like one point seven two, one point six five, and one hundred and sixty eight. What's probably wrong?", "Pause and think.",
  "Mixed units. Most heights are in metres, but one hundred and sixty eight is in centimetres. It's probably one point six eight metres.", "Check ranges, catch mix-ups."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "a mini project",
 ["Now, let's put the whole unit together.", "We'll run a complete mini project, from a business question to a prediction."], "The whole unit: a mini project")
add("bullets", ["Here's the question, from the bike company's manager: how many bikes should we have ready this Saturday?",
 "The forecast says twenty two degrees, and dry.",
 "We'll use the process. We already asked the question and collected the data. We'll explore the link between temperature and rides with a chart, and compare weekends and weekdays.",
 "Then we'll use the model trained on clean data to make a prediction, and turn it into a clear recommendation."],
 ch="The plan", head="The plan: Saturday's bikes",
 items=["Question: bikes for Saturday?", "Forecast: 22 C, dry", "Explore: temperature and weekends", "Predict, then recommend"])
add("chart", ["Here's every day of the year as a dot: temperature along the bottom, and rides up the side.",
 "The dots rise from left to right. Warmer days have more rides.",
 "But the dots are spread out, because rain and weekends matter too. The low dots on warm days are mostly rainy days.",
 "A Saturday at twenty two degrees would sit near the top right of this cloud."],
 ch="Temperature and rides", head="Temperature and rides, every day of 2025", chart="scatter", xr=[-5, 30, 5], yr=[0, 2000, 500],
 series=[dict(x=TEMPS, y=RIDES)], xlabel="temperature (C)", ylabel="rides", xl=8.6, x=-1.8,
 steps=[{"series": [0]}, {"note": "Warmer, more rides"}, {"note": "Low dots: mostly rainy days"}, {"note": "22 C: top right"}])
add("chart", ["And here's the weekend effect as a chart.",
 "Weekdays average six hundred and eighty seven rides, and weekends eight hundred and fifty six.",
 "So a Saturday should be busier than a weekday at the same temperature."],
 ch="Weekends vs weekdays", head="Average rides per day", chart="bar", xr=[0, 3, 1], yr=[0, 1000, 200],
 cats=["Weekday", "Weekend"], series=[dict(y=AVG)], vals=True, xl=6.0, x=-2.4,
 steps=[{}, {"series": [0]}, {"note": "+169 at weekends"}])
code("The prediction", ["Now the model. We make a one row table for Saturday: twenty two degrees, no rain, and a weekend.",
 "Then we ask the model trained on clean data to predict the rides.",
 "One thousand three hundred and thirty two rides. Remember the model is usually off by about sixty seven, so the real number will probably be between about one thousand two hundred and fifty and one thousand four hundred."],
 ["# model m, trained on clean data, as before"] + PRED, ["Saturday, 22 C, dry: 1332 rides"],
 [{"hl": [1, 2]}, {"hl": [3, 4], "out": 1}, {"out": 1}], ch="The prediction", pre=BIKES + FIT[:-1])
add("table", ["Let's turn this into a recommendation.", "The chart showed that warm days are busy, and weekends are busier still.",
 "The model predicts about one thousand three hundred and thirty rides, give or take about seventy.",
 "So the recommendation: have enough bikes ready for about fourteen hundred rides, to cover the busy end of the range, and don't schedule repairs on Saturday."],
 ch="The recommendation", head="Saturday: the recommendation", cols=["Step", "Finding"], widths=[3.4, 8.8],
 rows=[["Explore", "Warm days and weekends are busiest"], ["Predict", "About 1,332 rides, ±70"], ["Recommend", "Ready for ~1,400; no repairs Saturday"]])
add("bullets", ["Why give a range, and not just one number?",
 "Every prediction has some uncertainty. Our model was off by about sixty seven rides on average, so a single number would sound more certain than it is.",
 "A range tells the manager how much to trust the prediction, and helps them plan for a busy day without wasting bikes on a quiet one.",
 "Being honest about uncertainty is one of the most important habits a data scientist can have."],
 ch="Why a range?", head="Why give a range?",
 items=["Every prediction is uncertain", "One number sounds too sure", "A range helps people plan", "Be honest about uncertainty"])
add("bullets", ["Notice what made this project work. A clear question, from someone who'll act on the answer.",
 "Clean data, checked for type and range. Charts that made the patterns obvious.",
 "A model tested on data it hadn't seen, so we know roughly how far off it can be.",
 "And an answer in plain words, with a range, not just a single number. Those habits matter far more than any particular tool."],
 ch="What made it work", head="What made it work",
 items=["A real question", "Clean, checked data", "Clear charts", "A tested model, a plain answer"])
add("bullets", ["Here's what the rest of this course will build on today's mini project.",
 "In Units 2 and 3, you'll load real data files, explore them, and clean the mess that real data always has.",
 "In Units 4 and 5, you'll make honest charts, and summarise data with averages, spread and percentiles, without being fooled.",
 "And in Units 6 to 8, you'll separate correlation from causation, prepare data for a model, and finish with a complete data science project from start to end."],
 ch="The course ahead", head="The course ahead",
 items=["Units 2-3: load, explore, clean", "Units 4-5: charts and statistics", "Units 6-7: causes and model data", "Unit 8: a complete project"])
add("bullets", ["How could you take this further?",
 "Add the hour of the day, and predict rides for each hour, so bikes can be moved around the city during the day.",
 "Add more weather, like wind and humidity, and see whether the predictions improve.",
 "And check the model against real Saturdays, to see how good it really is. In Unit 2, you'll learn to load real data files, and explore them properly."],
 ch="Going further", head="Going further",
 items=["Hour by hour", "More weather", "Check against real days", "Next: loading real data"])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Data science turns data into answers that people can act on.",
 "Most data is a table: one row per thing, one column per property, with types like numbers, categories and dates.",
 "The process runs from question, to data, to cleaning, exploring, modelling, and telling.",
 "Groupby and charts answer questions like rides by month.",
 "And A I is only as good as its data: one unit mix-up made our model four times worse."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["Data into answers", "Rows, columns, types", "Ask to tell", "Groupby and charts", "Good data, good AI"])
practice("The manager asks: how many bikes for a\nrainy Tuesday at 8 C? What do you do?",
 "Make a one-row table (8, rain, weekday)\nand predict, then give a range.",
 ["One last question.", "The manager asks how many bikes to have ready for a rainy Tuesday at eight degrees. What do you do?", "Pause and think.",
  "Make a one row table with eight degrees, rain true and weekend false, ask the model to predict, and give the answer with a range.", "Same steps, new question."], a_at=3)
add("outro", ["That's Unit 1. You can now explain what data science is, describe a table's rows, columns and types, follow the process from question to answer, and show why A I needs good data.",
 "Try it yourself: find the busiest month for rainy days only.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 2, you'll load a real data file, and explore it step by step. See you there."], next="Next: Unit 2, Loading and Exploring a Dataset")

load_api(S, META["slug"])
if __name__ == "__main__": main(S, META)
