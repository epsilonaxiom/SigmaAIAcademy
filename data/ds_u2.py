from ds_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, main, run
META = dict(
 slug="ds_u2", course=COURSE, unit_no=2, unit=UNITS[1],
 units=UNITS,
 title="How to Explore Any Dataset in Python with Pandas | Data Science for AI Unit 2",
 summary="Two thousand bike trips in a CSV file, and two lines of pandas show that casual riders ride more than twice as long as members. In this unit you learn the first steps every data scientist takes with a new dataset. You load a CSV file with read_csv, check its shape, columns and types, and summarise it with describe and a count of missing values. You select columns, filter rows with conditions, sort and find the largest values, count categories with value_counts, and summarise groups with groupby and agg. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a full exploration that answers three questions for the bike company and charts riders hour by hour. Every program shown was run, and the output on screen is real.",
 prev="Data Science for AI, Unit 1: What Data Science Is and Why AI Needs It", next="Data Science for AI, Unit 3: Cleaning Messy Data",
 tags="pandas tutorial, explore a dataset python, read_csv, pandas groupby, value_counts, describe, filter rows pandas, exploratory data analysis, EDA python, data science for beginners, Sigma AI Academy",
 hashtags="#DataScience #Pandas #Python",
 thumb=("DATA SCIENCE  ·  UNIT 2", "EXPLORE", "ANY DATA", "load, filter, group, count"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); k.setdefault("stack", True); _code(*a, **k)
MAKE = ["import numpy as np, pandas as pd",
 "rng = np.random.default_rng(2)",
 "n = 2000",
 "kind = rng.choice(['member', 'casual'], n, p=[0.7, 0.3])",
 "st = ['Park Gate', 'River Walk', 'Station Sq', 'Market St', 'Old Town', 'Uni Campus']",
 "station = rng.choice(st, n, p=[0.12, 0.2, 0.28, 0.16, 0.1, 0.14])",
 "hour = np.where(kind == 'member', rng.choice([8, 8, 9, 17, 17, 18, 12, 7], n), rng.integers(10, 19, n))",
 "mins = np.where(kind == 'member', rng.lognormal(2.4, 0.4, n), rng.lognormal(3.2, 0.45, n)).round(1)",
 "day = rng.integers(1, 32, n)",
 "start = pd.to_datetime([f'2025-07-{d:02d} {h:02d}:{m:02d}' for d, h, m in zip(day, hour, rng.integers(0, 60, n))])",
 "km = (mins * rng.uniform(0.15, 0.3, n)).round(2)",
 "km[rng.random(n) < 0.02] = np.nan",
 "df = pd.DataFrame({'start': start, 'station': station, 'rider': kind, 'mins': mins, 'km': km})",
 "df.sort_values('start').to_csv('trips.csv', index=False)"]
LOAD = ["import pandas as pd",
 "trips = pd.read_csv('trips.csv',",
 "                    parse_dates=['start'])",
 "print(trips.shape)",
 "print(list(trips.columns))"]
PEEK = ["cols = ['station', 'rider', 'mins', 'km']",
 "print(trips[cols].head(4).to_string())"]
TYPES = ["print(trips.dtypes.to_string())"]
DESC = ["d = trips[['mins', 'km']].describe()",
 "print(d.round(1).to_string())"]
MISS = ["print(trips.isna().sum().to_string())"]
HOOK = ["top = trips.station.value_counts()",
 'print("busiest:", top.index[0], top.iloc[0])',
 "mins = trips.groupby('rider').mins.median()",
 "print(mins.to_string())"]
FILTER = ["long = trips[trips.mins > 60]",
 'print("over an hour:", len(long))',
 "early = trips[(trips.rider == 'member')",
 "              & (trips.start.dt.hour < 10)]",
 'print("members before 10am:", len(early))']
TOP3 = ["top3 = trips.nlargest(3, 'mins')",
 "print(top3[cols].to_string(index=False))"]
COUNT = ["print(trips.station.value_counts()",
 "      .to_string())",
 "share = trips.rider.value_counts(",
 "    normalize=True)",
 "print(share.round(2).to_string())"]
GROUP = ["by = trips.groupby('station').agg(",
 "    trips=('mins', 'size'),",
 "    avg_mins=('mins', 'mean'))",
 "by = by.sort_values('trips', ascending=False)",
 "print(by.round(1).to_string())"]
HOUR = ["trips['hour'] = trips.start.dt.hour",
 "h = trips.groupby(['hour', 'rider']).size()",
 "h = h.unstack(fill_value=0)",
 "print(h.loc[7:18].to_string())"]
NUNI = ["print(trips.nunique().to_string())"]
SORT = ["s = trips.sort_values('km', ascending=False)",
 "print(s[cols].head(3).to_string(index=False))"]
LOC = ["row = trips.loc[10, ['station', 'mins']]",
 "print(row.to_string())",
 "print(trips.iloc[-1].station)"]
DAY = ["trips['day'] = trips.start.dt.day_name()",
 "d = trips.day.value_counts()",
 "print(d.to_string())"]
SPEED = ["trips['kmh'] = trips.km / (trips.mins / 60)",
 "print(trips.groupby('rider').kmh",
 "      .median().round(1).to_string())"]
CROSS = ["t = pd.crosstab(trips.station, trips.rider)",
 "print(t.to_string())"]
MM = ["m = trips.groupby('rider').mins.agg(",
 "    ['mean', 'median']).round(1)", "print(m.to_string())"]
GAP = ["gap = trips[trips.km.isna()]",
 "print(gap.station.value_counts().to_string())"]
import os as _os, tempfile as _tf
_here = _os.getcwd(); _os.chdir(_tf.mkdtemp())
G = run(MAKE + LOAD + COUNT + HOUR + HOOK)
_os.chdir(_here)
ST = list(G["trips"].station.value_counts().index); STN = [int(v) for v in G["trips"].station.value_counts()]
HRS = list(range(7, 19)); CAS = [int(G["h"].loc[x, "casual"]) for x in HRS]; MEM = [int(G["h"].loc[x, "member"]) for x in HRS]
MED = [float(G["mins"]["member"]), float(G["mins"]["casual"])]
L = MAKE + LOAD[:3]

# ---------------- Hook + intro
code("Who rides longer?", ["Here's a file of two thousand bike trips from one month. Who rides longer, members who pay a yearly fee, or casual riders who pay per trip?",
 "First, the busiest station: Station Square, with five hundred and fifty trips.",
 "Now, the median trip length for each kind of rider.",
 "Casual riders: twenty five point three minutes. Members: eleven point one. Casual riders ride more than twice as long.",
 "Members use bikes to get somewhere. Casual riders use them to explore. In this video, you'll learn to find facts like these in any dataset, in a few lines of pandas."],
 ["# trips.csv loaded (as below)"] + HOOK, ["busiest: Station Sq 550", "rider", "casual    25.3", "member    11.1"],
 [{}, {"hl": [1, 2], "out": 1}, {"hl": [3]}, {"hl": [4], "out": 4}, {"out": 4}], ch="Who rides longer?", pre=L)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Data Science for AI, Unit 2: loading and exploring a dataset.",
 "First, you'll load a data file into pandas, and take your first look at its shape, columns and types.",
 "Then you'll pick out the columns and rows you need, with filters and sorting.",
 "Next, you'll count categories and summarise groups, with value counts and groupby.",
 "And finally, you'll learn a checklist for a first look at any dataset, including the gaps.",
 "After each lesson, we work through an example together, step by step, with real code and real output."],
 ch="Introduction", course=COURSE, unit="Unit 2: Loading and Exploring a Dataset",
 topics=["1  Loading a file", "2  Choosing rows and columns", "3  Counting and grouping", "4  A first-look checklist"], at=[2, 3, 4, 5])

# ---------------- Lesson 1
section(1, "Loading a File", "read_csv and a first look",
 ["Lesson 1. Loading a file.", "Most data arrives as a file. Let's get it into pandas."], "Lesson 1: Loading a file")
add("bullets", ["The most common data file is a C S V file, which stands for comma separated values. It's plain text, with one row per line, and commas between the values.",
 "The first line usually holds the column names. You can open a C S V file in any text editor or spreadsheet program.",
 "Other common formats include Excel files, J SON files from websites, and databases. Pandas can read all of them.",
 "For C S V files, the function is read C S V. It returns a DataFrame, ready to explore."],
 ch="CSV files", head="CSV files",
 items=["Comma-separated values", "First line: column names", "Also Excel, JSON, databases", "pd.read_csv() gives a DataFrame"])
add("bullets", ["Read C S V has many options for files that aren't quite standard.",
 "If the values are separated by semicolons or tabs instead of commas, the sep option tells pandas which character to split on.",
 "If a file is huge, n rows reads only the first few thousand rows, so you can look at it quickly before loading everything.",
 "And for Excel files, read Excel works the same way, with a sheet name option to choose which sheet to load."],
 ch="Loading options", head="Useful loading options",
 items=["sep=';' for other separators", "nrows=1000 for a quick look", "pd.read_excel() for Excel", "sheet_name= picks a sheet"])
add("table", ["Here's what the first lines of our trips file look like as plain text.",
 "The header line names the five columns: start, station, rider, mins and km.",
 "Each line after that is one trip: when it started, the station, the kind of rider, the length in minutes, and the distance in kilometres.",
 "The file was generated for this course, so the trips aren't real people, but it's shaped just like real bike share data."],
 ch="Inside the file", head="Inside trips.csv", cols=["start", "station", "rider", "mins", "km"], widths=[3.8, 2.6, 2.0, 1.8, 1.8],
 rows=[["2025-07-01 07:08", "Park Gate", "member", "12.2", "2.02"], ["2025-07-01 07:13", "Uni Campus", "member", "5.7", "0.89"], ["2025-07-01 07:29", "River Walk", "member", "13.5", "2.22"]])
add("bullets", ["Before you load someone else's data, look for its data dictionary. That's a short document that explains every column.",
 "It tells you what each column means, its units, like minutes or kilometres, and how missing values are marked.",
 "Without one, you have to guess. Is km the distance ridden, or the straight line between two stations? The answer changes your analysis.",
 "If there's no dictionary, write your own as you explore. Your future self, and your teammates, will thank you."],
 ch="Data dictionaries", head="Read the data dictionary",
 items=["Explains every column", "Meanings, units, missing marks", "Without it, you guess", "No dictionary? Write one"])
worked(1, "loading the trips", "Load trips.csv, check its shape and\ncolumns, and look at the first rows.", "load, then look",
 ["Let's work through an example. We'll load the file, and run the first checks from Unit 1.",
  "This time, the data comes from a real file on disk."])
code("Loading trips.csv", ["We import pandas, and call read C S V with the file name.",
 "Parse dates tells pandas that the start column holds dates and times, so it can work with them as dates, not text.",
 "The shape: two thousand rows and five columns.",
 "And the column names, as a list: start, station, rider, mins and km."],
 LOAD, ["(2000, 5)", "['start', 'station', 'rider', 'mins', 'km']"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}], ch="Loading trips.csv", pre=MAKE)
code("The first rows", ["Cols is a list of four column names. Trips, with that list in square brackets, keeps just those columns.",
 "Head four shows the first four rows. The numbers on the left are the index: pandas numbers rows from zero.",
 "Four trips, all by members, all short, between about six and fourteen minutes. That fits morning commuters."],
 ["# trips loaded as before"] + PEEK, ["      station   rider  mins    km", "0   Park Gate  member  12.2  2.02", "1  Uni Campus  member   5.7  0.89", "2  River Walk  member  13.5  2.22", "3  Station Sq  member  14.1  2.32"],
 [{"hl": [1]}, {"hl": [2], "out": 5}, {"out": 5}], ch="The first rows", pre=L)
add("table", ["Step by step.", "Read C S V loaded the file into a DataFrame, and parse dates turned the start column into real dates.",
 "The shape confirmed two thousand trips and five columns.",
 "And the first rows looked sensible: real station names, two kinds of rider, and believable trip lengths. If the first rows look strange, stop and find out why before going further."],
 ch="Step by step", head="Step by step: loading", cols=["Step", "Result"], widths=[4.8, 7.4],
 rows=[["read_csv + parse_dates", "DataFrame with real dates"], ["shape", "2000 rows, 5 columns"], ["columns", "start, station, rider, mins, km"], ["head", "Sensible values"]])
add("bullets", ["It helps to picture what pandas has built in memory.",
 "A DataFrame is a table where every column is a Series, a list of values that all share one type, plus the index down the left side.",
 "The index is how pandas names each row. Here it's simply the numbers from zero to one thousand nine hundred and ninety nine.",
 "Because each column has one type, pandas can do maths on a whole column at once, which is much faster than a loop in plain Python."],
 ch="What a DataFrame is", head="What a DataFrame is",
 items=["A table of columns", "Each column is a Series", "Index names each row", "Whole-column maths is fast"])
tips(["Result: 2,000 trips loaded", "Tip: parse dates when loading", "Tip: always look at the rows"],
 ["The result: two thousand trips, loaded and ready to explore.",
  "A tip. Use parse dates when you load a file with dates in it. It saves a conversion step later.",
  "Another tip. Always look at a few real rows. Numbers like the shape can look fine, even when the values are nonsense."])
mistakes(["Wrong file path", "Dates left as text", "Not looking at the data"],
 ["Three mistakes to avoid.", "First, the wrong file path. If pandas can't find the file, check the folder you're running from.",
  "Second, leaving dates as text. You can't sort or group text dates properly.",
  "Third, starting analysis without ever looking at the rows themselves."])
practice("How would you show the last 5 rows of\ntrips?",
 "trips.tail(5)",
 ["Your turn.", "Head shows the first rows. How would you show the last five rows?", "Pause and think.",
  "trips dot tail five.", "Head for the start, tail for the end."], a_at=3)

# ---------------- Lesson 2
section(2, "Choosing Rows and Columns", "filter and sort",
 ["Lesson 2. Choosing rows and columns.", "Most questions are about part of the data. Let's learn to pick out exactly the part you need."], "Lesson 2: Choosing rows and columns")
add("table", ["Here are the main ways to choose parts of a DataFrame.",
 "One column name in square brackets gives a single column, a Series. A list of names gives a smaller DataFrame.",
 "A condition in square brackets keeps only the rows where it's true, like trips where mins is more than sixty.",
 "And sort values sorts the rows by a column. N largest is a quick way to get the top few."],
 ch="Choosing parts", head="Choosing parts of a table", cols=["Code", "Gives"], widths=[6.2, 6.0],
 rows=[["trips['mins']", "One column"], ["trips[['station', 'mins']]", "Some columns"], ["trips[trips.mins > 60]", "Rows where true"], ["trips.nlargest(3, 'mins')", "Top 3 rows"]])
add("bullets", ["How does a filter actually work? It happens in two stages.",
 "First, a comparison like trips dot mins greater than sixty gives a column of trues and falses, one for every row.",
 "Then, putting that column inside square brackets keeps only the rows marked true, and drops the rest.",
 "So a filter is really a yes or no question asked of every row at once. Once you see it that way, complicated filters become much easier to read."],
 ch="How filters work", head="How a filter works",
 items=["Comparison: True/False per row", "[ ] keeps the True rows", "One question, every row", "Easier to read complex filters"])
add("bullets", ["Conditions can be combined. In pandas, the and sign is an ampersand, and or is a vertical bar.",
 "Each condition needs its own brackets, because of the order Python works things out in.",
 "So members before ten in the morning is: rider equals member, in brackets, ampersand, start hour less than ten, in brackets.",
 "Dt dot hour pulls the hour out of a date column, just like dt dot month in Unit 1."],
 ch="Combining conditions", head="Combining conditions",
 items=["& means and, | means or", "Brackets round each condition", "(rider == 'member') & (hour < 10)", "dt.hour, dt.month"])
worked(2, "long trips and early members", "How many trips last over an hour? How\nmany member trips start before 10 am?\nWhat are the 3 longest trips?", "filter, then count",
 ["Let's work through an example. Three questions, each answered by choosing rows.",
  "We'll count the results with len, which gives the number of rows."])
code("Filtering rows", ["Trips where mins is more than sixty: we save them as long.",
 "Len of long: twenty six trips lasted over an hour.",
 "Now two conditions together: the rider is a member, and the start hour is before ten.",
 "Seven hundred and eighteen member trips started before ten in the morning. That's about half of all member trips: commuting."],
 ["# trips loaded as before"] + FILTER, ["over an hour: 26", "members before 10am: 718"],
 [{"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3, 4]}, {"hl": [5], "out": 2}], ch="Filtering rows", pre=L)
code("The three longest", ["N largest three, by mins, gives the three longest trips.",
 "We show the same four columns as before.",
 "Ninety seven minutes from Park Gate, ninety four from Station Square, and ninety three from Old Town.",
 "All three are casual riders, which matches what we found at the start: casual riders take long, relaxed trips."],
 ["# trips and cols as before"] + TOP3, ["   station  rider  mins    km", " Park Gate casual  97.4 17.82", "Station Sq casual  94.1 24.45", "  Old Town casual  93.2 14.24"],
 [{"hl": [1]}, {"hl": [2]}, {"out": 4}, {"out": 4}], ch="The three longest", pre=L + PEEK[:1])
code("loc and iloc", ["Sometimes you want one exact cell, not a filter. Loc picks rows and columns by their labels: row ten, with the station and mins columns.",
 "Trip number ten started at Station Square, and lasted thirteen point eight minutes.",
 "I loc works by position instead. Minus one means the last row, so this is the station of the very last trip in the file.",
 "Use loc when you know the label, and I loc when you know the position. For a filtered table, the two can be quite different."],
 ["# trips loaded as before"] + LOC, ["station    Station Sq", "mins             13.8", "Station Sq"],
 [{"hl": [1, 2], "out": 2}, {"out": 2}, {"hl": [3], "out": 3}, {"out": 3}], ch="loc and iloc", pre=L)
code("Sorting", ["Sort values sorts the whole table by one column. Ascending equals false puts the biggest values first.",
 "We sort by distance, and show the top three rows.",
 "The longest ride covered twenty four point four kilometres, from Station Square. The next two are from Old Town and River Walk.",
 "Notice these aren't exactly the same trips as the longest by time. A long trip in minutes isn't always a long trip in distance, because some riders stop along the way."],
 ["# trips and cols as before"] + SORT, ["   station  rider  mins    km", "Station Sq casual  94.1 24.45", "  Old Town casual  83.5 23.79", "River Walk casual  75.7 22.24"],
 [{"hl": [1]}, {"hl": [2], "out": 1}, {"out": 4}, {"out": 4}], ch="Sorting", pre=L + PEEK[:1])
add("table", ["Step by step.", "Twenty six trips lasted more than an hour, about one percent.",
 "Seven hundred and eighteen member trips started before ten.",
 "And the three longest trips were all by casual riders, each over ninety minutes. Each answer came from choosing the right rows, then counting or sorting them."],
 ch="Step by step", head="Step by step: filtering", cols=["Question", "Answer"], widths=[6.6, 5.6],
 rows=[["Trips over an hour?", "26"], ["Members before 10 am?", "718"], ["Three longest?", "All casual, 93-97 mins"]])
tips(["Result: 26 long trips, 718 early members", "Tip: brackets round every condition", "Tip: save filters with names"],
 ["The result: a handful of very long trips, and a big morning commute by members.",
  "A tip. Put brackets round every condition when you combine them. Forgetting them is the most common pandas error.",
  "Another tip. Save a filtered table with a clear name, like long or early, so your code reads like your question."])
mistakes(["Using 'and' instead of &", "Single = in a condition", "Changing the original table"],
 ["Three mistakes to avoid.", "First, writing the word and instead of the ampersand. With pandas columns, that gives an error.",
  "Second, a single equals sign. Comparing needs two: double equals.",
  "Third, changing the original table by accident when you meant to work on a filtered copy."])
practice("Write a filter for casual trips that\nstart at Old Town.",
 "trips[(trips.rider == 'casual')\n      & (trips.station == 'Old Town')]",
 ["Your turn.", "Write a filter for casual trips that start at Old Town.", "Pause and think.",
  "trips, square brackets, then rider equals casual in brackets, ampersand, station equals Old Town in brackets.", "Two conditions, two sets of brackets."], a_at=3)

# ---------------- Lesson 3
section(3, "Counting and Grouping", "value_counts and groupby",
 ["Lesson 3. Counting and grouping.", "Now let's summarise the whole table: how many of each, and what's typical for each group."], "Lesson 3: Counting and grouping")
add("bullets", ["Value counts counts how many times each value appears in a column, from most to least common. It's the fastest way to understand a category column.",
 "With normalize equals true, it gives shares instead of counts, which add up to one.",
 "Groupby, which you met in Unit 1, splits the table into groups, and then a summary like mean or size combines each group into one number.",
 "And agg lets you calculate several summaries at once, each with its own name."],
 ch="Counting and grouping", head="Counting and grouping",
 items=["value_counts(): how many of each", "normalize=True: shares", "groupby: split, then combine", "agg: several summaries at once"])
worked(3, "stations and riders", "Count trips per station, find the share\nof each kind of rider, then summarise\neach station with agg.", "count, then group",
 ["Let's work through an example. First we'll count, then we'll group.",
  "Then we'll draw the counts as a chart."])
code("Counting", ["Value counts on the station column: Station Square has the most trips, five hundred and fifty, then River Walk with four hundred and ten.",
 "Old Town is the quietest, with two hundred and six.",
 "Now value counts on rider, with normalize equals true.",
 "Seventy percent of trips are by members, and thirty percent by casual riders."],
 ["# trips loaded as before"] + COUNT, ["station", "Station Sq    550", "River Walk    410", "Market St     303", "Uni Campus    298", "Park Gate     233", "Old Town      206", "rider", "member    0.7", "casual    0.3"],
 [{"hl": [1, 2], "out": 3}, {"out": 7}, {"hl": [3, 4, 5]}, {"out": 10}], ch="Counting", pre=L, maxh=6.2)
add("chart", ["Here are the station counts as a bar chart.",
 "Station Square stands out. It's next to the train station, so lots of trips start there.",
 "The other five are closer together, between about two hundred and four hundred.",
 "If the company had extra bikes to place, Station Square and River Walk would be the first places to put them."],
 ch="Trips per station", head="Trips per station, July", chart="bar", xr=[0, 7, 1], yr=[0, 600, 100],
 cats=ST, series=[dict(y=STN)], vals=True, xl=9.0, x=-1.6,
 steps=[{"series": [0]}, {"hl": [0], "note": "Station Sq: 550"}, {"note": "Others: 200 to 400"}, {"note": "Extra bikes here first"}])
code("Grouping with agg", ["Groupby station, then agg with two named summaries. Trips is the size of each group, and avg mins is the mean of the mins column.",
 "Then we sort by trips, from most to least.",
 "Station Square: five hundred and fifty trips, averaging sixteen point one minutes.",
 "The average trip length is similar everywhere, between sixteen and seventeen and a half minutes. So stations differ in how many trips start there, not in how long people ride."],
 ["# trips loaded as before"] + GROUP, ["            trips  avg_mins", "station                    ", "Station Sq    550      16.1", "River Walk    410      17.4", "Market St     303      17.0", "Uni Campus    298      17.4", "Park Gate     233      16.5", "Old Town      206      17.1"],
 [{"hl": [1, 2, 3]}, {"hl": [4]}, {"hl": [5], "out": 3}, {"out": 8}], ch="Grouping with agg", pre=L, maxh=6.2)
code("Two categories at once", ["What if you want to count two categories together? Crosstab makes a table of counts, with one category down the side and the other across the top.",
 "Each cell counts the trips with that station and that kind of rider. Station Square: one hundred and fifty three casual trips, and three hundred and ninety seven by members.",
 "Members make up most of the trips at every station, roughly two out of every three or more.",
 "Old Town has the fewest casual trips, sixty one, even though it sounds like a tourist area. That's the kind of surprise worth checking with the company."],
 ["# trips loaded as before"] + CROSS, ["rider       casual  member", "station                   ", "Market St       93     210", "Old Town        61     145", "Park Gate       65     168", "River Walk     123     287", "Station Sq     153     397", "Uni Campus      99     199"],
 [{"hl": [1], "out": 2}, {"hl": [2], "out": 8}, {"out": 8}, {"out": 8}], ch="Two categories at once", pre=L, maxh=6.2)
code("Trips by weekday", ["Dates hold a lot of hidden information. Day name turns each start time into the name of the weekday, and we save it as a new column.",
 "Then value counts counts the trips on each day.",
 "Wednesday is the busiest, with three hundred and forty three trips, and Monday the quietest, with two hundred and thirty eight.",
 "But be careful. July twenty twenty five had five Tuesdays, Wednesdays and Thursdays, and only four of the other days. Some of the difference is just the calendar, not the riders."],
 ["# trips loaded as before"] + DAY, ["day", "Wednesday    343", "Thursday     328", "Tuesday      290", "Sunday       289", "Saturday     273", "Friday       239", "Monday       238"],
 [{"hl": [1]}, {"hl": [2, 3]}, {"out": 8}, {"out": 8}], ch="Trips by weekday", pre=L, maxh=6.2)
code("Mean or median?", ["Agg can also take a list of summary names. Here we ask for the mean and the median of mins, for each kind of rider.",
 "Casual riders: a mean of twenty eight point two minutes, but a median of twenty five point three.",
 "Members: a mean of twelve, and a median of eleven point one.",
 "In both groups the mean is higher than the median, because a few very long trips pull it up. The median tells you what a typical trip looks like."],
 ["# trips loaded as before"] + MM, ["        mean  median", "rider               ", "casual  28.2    25.3", "member  12.0    11.1"],
 [{"hl": [1, 2]}, {"hl": [3], "out": 3}, {"out": 4}, {"out": 4}], ch="Mean or median?", pre=L)
add("table", ["Step by step.", "Value counts showed how trips are spread across stations, with Station Square far ahead.",
 "Normalize showed that seventy percent of trips are by members.",
 "And agg gave two numbers per station at once, which revealed something new: stations differ in how busy they are, but not in trip length."],
 ch="Step by step", head="Step by step: counting and grouping", cols=["Tool", "Finding"], widths=[4.6, 7.6],
 rows=[["value_counts", "Station Sq busiest (550)"], ["normalize=True", "70% members, 30% casual"], ["groupby + agg", "Similar trip length everywhere"]])
tips(["Result: busy stations, similar trips", "Tip: value_counts every category", "Tip: name your agg columns"],
 ["The result: Station Square is by far the busiest, but trips from every station last about the same time.",
  "A tip. Run value counts on every category column in a new dataset. It often reveals typos and odd values.",
  "Another tip. Give your agg columns clear names, like trips and avg mins, so the table explains itself."])
mistakes(["Counting with mean", "Forgetting to sort", "Too many groups"],
 ["Three mistakes to avoid.", "First, using mean when you wanted a count, or count when you wanted a mean. Ask: how many, or how big?",
  "Second, forgetting to sort a summary, so the most important rows are hidden in the middle.",
  "Third, grouping by a column with thousands of values, like the exact start time. The result is as long as the original table."])
practice("How would you find the average trip\nlength for each kind of rider?",
 "trips.groupby('rider').mins.mean()",
 ["Your turn.", "How would you find the average trip length for each kind of rider?", "Pause and think.",
  "trips dot groupby rider, then dot mins dot mean.", "By rider means groupby rider."], a_at=3)

# ---------------- Lesson 4
section(4, "A First-Look Checklist", "types, summaries and gaps",
 ["Lesson 4. A first-look checklist.", "Before you trust any analysis, check the data itself: its types, its ranges and its gaps."], "Lesson 4: A first-look checklist")
add("table", ["Here's a checklist for the first look at any dataset.",
 "Shape and head: how big is it, and do the rows look sensible?",
 "Types: is every column the type you expect? Numbers as numbers, dates as dates.",
 "Describe: the count, mean, spread, minimum and maximum of each number column. And missing values: how many gaps are there in each column?"],
 ch="The checklist", head="A first-look checklist", cols=["Check", "Code", "Look for"], widths=[2.6, 4.8, 4.8],
 rows=[["Size", "shape, head()", "Sensible rows"], ["Types", "dtypes", "Expected types"], ["Ranges", "describe()", "Odd min or max"], ["Gaps", "isna().sum()", "Missing values"]])
add("bullets", ["Why bother with a checklist, when you could jump straight to the interesting questions?",
 "Because every later step trusts the data. If a column of numbers was loaded as text, your averages will fail or, worse, quietly give nonsense.",
 "If there are gaps, some functions skip them and others break, so your results can change without warning.",
 "And for AI, it matters even more. A model learns from whatever you give it, including the mistakes, so problems you miss now become wrong predictions later."],
 ch="Why check first", head="Why check first?",
 items=["Every later step trusts the data", "Wrong types break averages", "Gaps change results", "Models learn the mistakes"])
worked(4, "checking the trips", "Run the checklist on the trips: types,\na summary of the numbers, and missing\nvalues.", "check before you trust",
 ["Let's work through an example. We've already done shape and head, so we'll check types, ranges and gaps.",
  "Each check takes one line."])
code("Types", ["Dtypes for the trips table.",
 "Start is a datetime, thanks to parse dates.",
 "Station and rider are text, shown as s t r. Mins and km are float numbers. Every type is what we'd expect."],
 ["# trips loaded as before"] + TYPES, ["start      datetime64[us]", "station               str", "rider                 str", "mins              float64", "km                float64"],
 [{"hl": [1]}, {"out": 1}, {"out": 5}], ch="Types", pre=L)
code("Distinct values", ["N unique counts how many different values each column holds. It's a quick way to spot what kind of column you have.",
 "Station has six values and rider has two. Those are categories, perfect for value counts and groupby.",
 "Mins has four hundred different values, and km has six hundred and ninety two. Those are measurements, better summarised with describe.",
 "And if a category column showed seven stations when you expected six, you'd know at once that something like a typo had crept in."],
 ["# trips loaded as before"] + NUNI, ["start      1862", "station       6", "rider         2", "mins        400", "km          692"],
 [{"hl": [1]}, {"out": 3}, {"out": 5}, {"out": 5}], ch="Distinct values", pre=L)
code("Describe", ["Describe summarises the number columns. We pick mins and km.",
 "Count: two thousand values for mins, but only one thousand nine hundred and sixty seven for km. Some distances are missing.",
 "The mean trip is sixteen point eight minutes, but the median, the fifty percent row, is thirteen point four. A few long trips pull the mean up.",
 "Minimum three point two minutes, maximum ninety seven point four. And the longest distance is twenty four point four kilometres. Nothing impossible."],
 ["# trips loaded as before"] + DESC, ["         mins      km", "count  2000.0  1967.0", "mean     16.8     3.8", "std      11.4     2.7", "min       3.2     0.7", "25%       9.5     2.1", "50%      13.4     2.9", "75%      20.3     4.5", "max      97.4    24.4"],
 [{"hl": [1, 2]}, {"out": 2}, {"out": 7}, {"out": 9}], ch="Describe", pre=L, maxh=6.2)
code("Missing values", ["Is N A gives true wherever a value is missing, and sum counts the trues in each column.",
 "Start, station, rider and mins have no gaps.",
 "But km has thirty three missing values. Maybe the G P S failed on those trips. Before using km, we'll need to decide what to do about them, and that's exactly what Unit 3 is about."],
 ["# trips loaded as before"] + MISS, ["start       0", "station     0", "rider       0", "mins        0", "km         33"],
 [{"hl": [1]}, {"out": 4}, {"out": 5}], ch="Missing values", pre=L)
code("Where are the gaps?", ["Before deciding what to do about missing values, it helps to know where they are. We filter the rows where km is missing.",
 "Then value counts on the station column of just those rows.",
 "Station Square has thirteen of the thirty three gaps, but it also has the most trips, so that's roughly what we'd expect.",
 "The gaps seem spread fairly evenly, which suggests random G P S failures rather than one broken bike or one broken station. That will matter when we clean the data in Unit 3."],
 ["# trips loaded as before"] + GAP, ["station", "Station Sq    13", "Uni Campus     6", "Market St      5", "River Walk     5", "Park Gate      4"],
 [{"hl": [1]}, {"hl": [2]}, {"out": 2}, {"out": 6}], ch="Where are the gaps?", pre=L)
add("table", ["Step by step.", "Types: all as expected.",
 "Ranges: no impossible values, but the mean is pulled up by a few long trips, so the median is a better typical value here.",
 "Gaps: thirty three missing distances. Each check took one line, and together they tell us what we can trust, and what needs work."],
 ch="Step by step", head="Step by step: the checklist", cols=["Check", "Finding"], widths=[3.4, 8.8],
 rows=[["Types", "All as expected"], ["Ranges", "Mean 16.8, median 13.4: a few long trips"], ["Gaps", "33 missing km values"]])
tips(["Result: good types, 33 gaps in km", "Tip: compare mean and median", "Tip: note every gap"],
 ["The result: the data is mostly in good shape, with thirty three missing distances to deal with.",
  "A tip. Compare the mean and the median. When they're far apart, a few extreme values are pulling the mean.",
  "Another tip. Write down every problem you find during the first look. That list becomes your cleaning plan."])
mistakes(["Skipping isna", "Trusting the mean alone", "Ignoring the count row"],
 ["Three mistakes to avoid.", "First, skipping the missing value check. Many pandas functions quietly ignore gaps, so you might never notice.",
  "Second, reporting only the mean when the data has a long tail of big values.",
  "Third, ignoring the count row in describe. A count lower than the number of rows means missing values."])
practice("describe() shows count 1,967 for km but\nthe table has 2,000 rows. What does\nthat mean?",
 "33 km values are missing.",
 ["Your turn.", "Describe shows a count of one thousand nine hundred and sixty seven for km, but the table has two thousand rows. What does that mean?", "Pause and think.",
  "Thirty three km values are missing.", "Count only includes values that are there."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "exploring for the bike company",
 ["Now, let's put the whole unit together.", "We'll explore the trips to answer three questions for the bike company."], "The whole unit: exploring for the bike company")
add("bullets", ["Here are the bike company's three questions.",
 "One: who are our riders, and how do they use the bikes differently?",
 "Two: when are bikes busiest, hour by hour, for each kind of rider?",
 "And three: what should we change? We'll answer with the tools from this unit: filtering, value counts, groupby, and a chart."],
 ch="The plan", head="The plan: three questions",
 items=["Who rides, and how?", "When are bikes busiest?", "What should change?", "Filter, count, group, chart"])
add("chart", ["First question: who rides, and how? Here's the median trip length for each kind of rider.",
 "Members: about eleven minutes. That's a typical commute across the city.",
 "Casual riders: about twenty five minutes. They're sightseeing, or riding for fun.",
 "Two very different kinds of customer, using the same bikes."],
 ch="Trip length by rider", head="Median trip length (minutes)", chart="bar", xr=[0, 3, 1], yr=[0, 30, 5],
 cats=["Member", "Casual"], series=[dict(y=MED, fmt="{:.1f}")], vals=True, xl=6.0, x=-2.4,
 steps=[{}, {"series": [0]}, {"note": "Casual: 2.3x longer"}, {"note": "Two kinds of customer"}])
code("Hour by hour", ["Second question: when? We pull the hour out of each start time, and save it as a column.",
 "Then groupby hour and rider together, and size counts the trips in each pair.",
 "Unstack turns the rider values into columns, so each row is one hour, with casual and member counts side by side.",
 "Members peak at eight in the morning and five in the evening: rush hour. Casual riders spread across the middle of the day."],
 ["# trips loaded as before"] + HOUR, ["rider  casual  member", "hour                 ", "7           0     196", "8           0     337", "9           0     185", "10         76       0", "11         55       0", "12         65     175", "13         67       0", "14         57       0", "15         79       0", "16         68       0", "17         71     346", "18         56     167"],
 [{"hl": [1]}, {"hl": [2]}, {"hl": [3, 4]}, {"out": 14}], ch="Hour by hour", pre=L, maxh=6.4)
add("chart", ["Here are those numbers as a line chart, one line for each kind of rider.",
 "The member line has two big peaks, at eight and at five, with a smaller bump at lunchtime.",
 "The casual line is low and steady from ten until six.",
 "So the busiest moments are the commuting peaks. That's when stations run out of bikes."],
 ch="Riders by hour", head="Trips by hour, July", chart="line", xr=[7, 18, 1], yr=[0, 400, 100],
 series=[dict(x=HRS, y=MEM, label="Members"), dict(x=HRS, y=CAS, label="Casual")], xl=8.6, x=-1.8, xlabel="hour",
 steps=[{"series": [0, 1]}, {"note": "Members: 8 am and 5 pm"}, {"note": "Casual: steady 10 to 6"}, {"note": "Peaks empty the stations"}])
add("table", ["Third question: what should change? Here's what the exploration suggests.",
 "Before eight in the morning and five in the evening, move extra bikes to the busiest stations, starting with Station Square.",
 "Offer casual riders longer day passes, since they ride for twenty five minutes or more.",
 "And fix the G P S on bikes that lose their distance, since thirty three trips have none. Each suggestion comes straight from a number or a chart we made."],
 ch="Recommendations", head="Recommendations", cols=["Finding", "Suggestion"], widths=[5.4, 6.8],
 rows=[["Peaks at 8 am and 5 pm", "Move bikes before the peaks"], ["Station Sq busiest", "Start there"], ["Casual: 25 min trips", "Offer day passes"], ["33 missing km", "Check the GPS"]])
add("bullets", ["Let's step back and notice how the exploration went.",
 "We didn't start with a model or a fancy method. We started by asking simple questions, and answering each one with a few lines of pandas.",
 "Each answer raised a new question. Who rides longer led to when they ride, and that led to where the bikes should be.",
 "That loop of asking, checking and asking again is the heart of data science, and it's how every AI project should begin."],
 ch="How exploring works", head="How exploring works",
 items=["Start with simple questions", "A few lines per answer", "Each answer raises a question", "Ask, check, ask again"])
add("bullets", ["How could you take this further?",
 "Compare weekdays with weekends, hour by hour. Members probably commute less at the weekend.",
 "Find the most common routes, by adding the station where each trip ends.",
 "And look at the trips with missing distances. Are they from one station, or one kind of bike? In Unit 3, you'll clean those gaps, and a lot more."],
 ch="Going further", head="Going further",
 items=["Weekdays vs weekends", "Most common routes", "Where are the gaps?", "Next: cleaning messy data"])
add("bullets", ["One more habit is worth building: look at a random sample of rows, not just the first few.",
 "Head shows the top of the file, which is often the oldest or the most tidy data. Problems can hide much further down.",
 "Sample, with a number like five, picks rows at random from anywhere in the table. Run it a few times, and you'll see a fair cross-section.",
 "Head, tail and sample together give you a much better feel for a dataset than any one of them alone."],
 ch="Random rows", head="Look at random rows too",
 items=["head(): only the top", "Problems hide further down", "sample(5): random rows", "head, tail and sample"])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Read C S V loads a file, and parse dates makes date columns real dates.",
 "Shape, head, dtypes, describe and is N A make up the first-look checklist.",
 "Square brackets choose columns, and conditions choose rows, combined with ampersands and brackets.",
 "Value counts counts categories, and groupby with agg summarises groups.",
 "And every number becomes more useful as a chart and a recommendation."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["read_csv", "First-look checklist", "Filter rows and columns", "value_counts, groupby, agg", "Charts and recommendations"])
practice("The company asks: which station has the\nlongest average casual trips? Outline\nthe code.",
 "Filter casual trips, then\ngroupby('station').mins.mean(),\nthen sort.",
 ["One last question.", "The company asks which station has the longest average trip by casual riders. Outline the code.", "Pause and think.",
  "Filter the casual trips, then groupby station, take the mean of mins, and sort from largest to smallest.", "Filter, group, sort."], a_at=3)
add("outro", ["That's Unit 2. You can now load a data file, run a first-look checklist, filter and sort rows, and summarise groups with value counts and groupby.",
 "Try it yourself: find the busiest hour at Station Square only.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 3, cleaning messy data: gaps, typos, duplicates and mixed units. See you there."], next="Next: Unit 3, Cleaning Messy Data")

load_api(S, META["slug"])
if __name__ == "__main__": main(S, META)
