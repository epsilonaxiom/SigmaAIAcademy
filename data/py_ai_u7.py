from py_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="py_ai_u7", course=COURSE, unit_no=7, unit="Pandas: Exploring Data", units=UNITS,
 title="Python for AI, Unit 7: Pandas DataFrames, read_csv, Filtering, Cleaning Data and groupby",
 summary="Meet pandas, the library every data scientist opens first. See how a DataFrame holds a table with named columns, how to load a CSV file and take a first look at it, how to select columns and filter rows, how to find and fill missing values, how to build new columns, and how groupby summarises a table in one line. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program that turns a raw customer file into clean arrays that are ready for a machine learning model. Every program shown has been run, and its real output is on screen.",
 prev="Python Programming for AI, Unit 6: NumPy: Fast Math with Arrays", next="Python Programming for AI, Unit 8: Your First Machine Learning Model",
 tags="python for AI, pandas tutorial, pandas for beginners, dataframe, read_csv, pandas filtering, loc and iloc, missing values, fillna, dropna, groupby, data cleaning, feature engineering, exploratory data analysis, learn python, Sigma AI Academy",
 hashtags="#Python #Pandas #AI",
 thumb=("PYTHON FOR AI  ·  UNIT 7", "PANDAS", "DATA", "load, clean, explore"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
PD = "import pandas as pd"
RD = 'df = pd.read_csv("students.csv")'
STUDENTS = ["name,city,hours,sleep,passed", "Ana,Lima,8,7,1", "Ben,Oslo,2,5,0", "Cy,Lima,6,8,1", "Dee,Oslo,3,4,0", "Eli,Oslo,7,,1", "Fay,Lima,4,6,0"]
CUSTOMERS = ["age,plan,visits,left", "34,pro,12,0", "51,basic,2,1", "28,pro,9,0", ",basic,3,1", "45,basic,8,0", "39,pro,1,1", "23,basic,11,0", "60,basic,2,1"]
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); _code(*a, **k)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Python Programming for AI, Unit 7: pandas, exploring data.",
 "Before any model can learn, somebody has to open the data, look at it, and clean it. In real A I projects, that is where most of the time goes. Pandas is the tool for the job. It puts a whole table in your hands, with named columns, and it is built on the Num pie arrays you met in Unit 6.",
 "First, you'll meet the series and the data frame.",
 "Then you'll load a file, and take a first look.",
 "You'll select columns, and filter rows.",
 "You'll clean the data, and build new columns.",
 "And you'll summarise a table by groups, and hand it over to a model.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 7: Pandas: Exploring Data",
 topics=["1  Series and DataFrames", "2  Loading and inspecting data", "3  Selecting and filtering", "4  Cleaning data and new columns", "5  Grouping, and handing data to a model"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Series and DataFrames", "a table with names on it",
 ["Lesson 1. Series and data frames.", "Pandas adds two data types to Python. A series is one column of data. A data frame is a whole table."], "Lesson 1: Series and DataFrames")
add("compare", ["Let's compare a Num pie array with a pandas data frame.",
 "An array holds values of one type.",
 "You reach them by position: row two, column zero.",
 "It is perfect for math.",
 "A data frame is a table, like a spreadsheet. Each column can have its own type: text in one, numbers in the next.",
 "You reach the data by name: the hours column, the city column.",
 "It is perfect for exploring and cleaning. And when the table is clean, it is turned into arrays for the model."],
 ch="Arrays and DataFrames", head="Arrays and DataFrames",
 left=dict(title="NumPy array", items=["One type for everything", "Reached by position", "Best for math"]),
 right=dict(title="pandas DataFrame", items=["A type for each column", "Reached by name", "Best for exploring and cleaning"]))
code("A Series: one column", ["We start with the series.",
 "We import pandas, and give it the short name p d. Like n p for Num pie, everyone uses this name.",
 "A series is a row of values, and every value has a label. The labels together are called the index. Here, the labels are three names.",
 "When printed, the labels are on the left, and the values on the right. The last line shows the d type: whole numbers.",
 "You can ask for a value by its label, like a dictionary. And you can do math on all the values, like an array. A series is a little of both."],
 [PD, 's = pd.Series([80, 90, 70],', '              index=["Ana", "Ben", "Cy"])', "print(s)", 'print(s["Ben"], s.mean())'], ["Ana    80", "Ben    90", "Cy     70", "dtype: int64", "90 80.0"],
 [None, {"hl": [0], "note": "pd: the name everyone uses"}, {"hl": [1, 2], "note": "Values, and a label for each"}, {"hl": [3], "out": 4}, {"hl": [4], "out": 5, "note": "By label, like a dictionary; math, like an array"}], ch="Series", csc=0.6, side=True)
code("A DataFrame: a whole table", ["Now the data frame.",
 "The easiest way to make one is from a dictionary. Each key becomes a column name, and each list becomes that column.",
 "When printed, it looks like a table. The column names are on top. On the left is the index. We gave no labels, so pandas numbered the rows: zero, one, two.",
 "The shape works as it did in Num pie: rows first, then columns. Three rows, and three columns."],
 [PD, 'df = pd.DataFrame({"name": ["Ana", "Ben", "Cy"],', '                   "hours": [8, 2, 6],', '                   "passed": [True, False, True]})', "print(df)", "print(df.shape)"],
 ["  name  hours  passed", "0  Ana      8    True", "1  Ben      2   False", "2   Cy      6    True", "(3, 3)"],
 [None, {"hl": [1, 2, 3], "note": "Each key is a column"}, {"hl": [4], "out": 4, "note": "The index: row labels 0, 1, 2"}, {"hl": [5], "out": 5, "note": "shape: (rows, columns)"}], ch="DataFrame", csc=0.6)
code("Columns and their types", ["Let's look more closely at the same table.",
 "Columns gives the column names.",
 "D types gives the type of every column. Text is shown as s t r, for string. Hours holds integers, and passed holds booleans. Each column has its own type, and that is the big difference from an array.",
 "Square brackets with a column name give you that one column, as a series. So you can ask it for its mean straight away."],
 [PD, 'df = pd.DataFrame({"name": ["Ana", "Ben", "Cy"],', '                   "hours": [8, 2, 6],', '                   "passed": [True, False, True]})', "print(df.columns.tolist())", "print(df.dtypes)", 'print(df["hours"].mean())'],
 ["['name', 'hours', 'passed']", "name        str", "hours     int64", "passed     bool", "dtype: object", "5.333333333333333"],
 [None, {"hl": [4], "out": 1}, {"hl": [5], "out": 5, "note": "One type per column"}, {"hl": [6], "out": 6, "note": 'df["hours"]: one column, as a Series'}], ch="columns and dtypes", csc=0.58)
add("bullets", ["Why does every A I project begin with pandas?",
 "Because data arrives as tables: a file of customers, of sensor readings, of reviews with their labels.",
 "Because you must look before you train. A model will happily learn from broken data, and give broken answers.",
 "Because real data needs cleaning: gaps, text where numbers should be, columns you don't need.",
 "And because pandas hands the clean table straight to Num pie, and to the model."],
 ch="Why pandas", head="Why AI projects begin with pandas",
 items=["Data arrives as tables", "You must look before you train", "Real data needs cleaning", "Clean tables become arrays for the model"])
worked(1, "a table of three songs", "Put three songs in a DataFrame.\nHow long do they last in total?", "titles, minutes, and a liked column",
 ["Let's work through an example. We have three songs: a title, a length in minutes, and whether we liked the song.", "We'll put them in a data frame, and answer two questions: how long do they last in total, and what fraction did we like?"])
code("The program", ["Here is the program.",
 "A dictionary with three keys gives a table with three columns.",
 "We print the shape first, to check: three rows, three columns.",
 "The sum of the minutes column is ten point five.",
 "And the mean of a column of true and false is the fraction that are true, exactly as in Num pie. Two of three songs: zero point six seven."],
 [PD, 'songs = pd.DataFrame({"title": ["Sun", "Rain", "Fog"],', '                      "minutes": [3.5, 4.0, 3.0],', '                      "liked": [True, False, True]})', "print(songs.shape)", 'print(songs["minutes"].sum())', 'print(round(songs["liked"].mean(), 2))'],
 ["(3, 3)", "10.5", "0.67"],
 [None, {"hl": [1, 2, 3]}, {"hl": [4], "out": 1}, {"hl": [5], "out": 2}, {"hl": [6], "out": 3, "note": "The mean of True / False is a fraction"}], ch="The program", csc=0.58)
add("table", ["Let's go through the three questions.",
 "The shape told us the table has three rows and three columns.",
 "The minutes column added up to ten point five.",
 "And the liked column has two trues out of three, so its mean is zero point six seven."],
 ch="Step by step", head="Step by step: three questions", cols=["We asked", "Answer", "Meaning"], widths=[4.6, 2.2, 5.4],
 rows=[["songs.shape", "(3, 3)", "3 rows, 3 columns"], ['songs["minutes"].sum()', "10.5", "3.5 + 4.0 + 3.0"], ['songs["liked"].mean()', "0.67", "2 of the 3 are True"]])
tips(["Result: 10.5 minutes; 0.67 liked", "Tip: think of a DataFrame as a dictionary of columns", "Tip: all the lists must have the same length"],
 ["The result: ten point five minutes in total, and two thirds of the songs liked.",
  "A tip. Think of a data frame as a dictionary of columns. The key is the column name, and the value is the column.",
  "Another tip. All the lists must have the same length, because every row needs a value in every column."])
mistakes(["Writing pd.dataframe: the F is a capital too", 'Forgetting the quotes: df[hours] instead of df["hours"]', "Lists of different lengths"],
 ["Three mistakes to avoid.", "First, the spelling. Data frame is written with a capital D and a capital F.",
  "Second, forgetting the quotes around a column name. Without them, Python looks for a variable called hours.",
  "Third, giving lists of different lengths. Pandas stops with an error."])
practice("What does this program print?",
 "(3, 2) 15   (three rows, two columns; 4 + 5 + 6)",
 ["Your turn.", "A data frame is made from two lists. What does the program print?", "Pause and think.",
  "It prints the shape, three comma two, and then fifteen.", "Each list has three values, so there are three rows. Two keys make two columns. And column b adds up to fifteen."], a_at=3,
 qcode=[PD, 'df = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})', 'print(df.shape, df["b"].sum())'])

# ---------------- Lesson 2
section(2, "Loading and Inspecting Data", "the first five minutes with a new dataset",
 ["Lesson 2. Loading and inspecting data.", "You will rarely type a table by hand. Data comes in files, and the first job is always the same: load it, and look at it."], "Lesson 2: Loading and inspecting data")
code("students.csv", ["Here is the file we'll use for the rest of this unit. It is a C S V file, like the ones you read by hand in Unit 5.",
 "The first line holds the column names: name, city, hours studied, hours slept, and passed.",
 "Then one line for each student. Passed is one for yes, and zero for no.",
 "Look closely at Eli's line. Between the seven and the one, there is nothing. Eli's sleep was never recorded. Real data always has gaps like this, and we'll deal with it in Lesson 4."],
 STUDENTS, [],
 [None, {"hl": [0], "note": "The header: five column names"}, {"hl": [1, 2, 3, 4, 5, 6], "note": "One line per student"}, {"hl": [5], "note": "Eli: the sleep value is missing"}], ch="The data file", run=False, csc=0.62)
code("read_csv and head", ["In Unit 5, reading this file took a loop, a split, and several conversions. Pandas does it in one line.",
 "Read C S V opens the file, uses the first line as column names, and works out the type of every column.",
 "The shape: six rows and five columns.",
 "Head shows the first rows. Real tables can have millions of rows, so you never print them all. Look at the sleep column: seven point zero. The column became floats, and you'll see why in a moment."],
 [PD, RD, "print(df.shape)", "print(df.head(3))"],
 ["(6, 5)", "  name  city  hours  sleep  passed", "0  Ana  Lima      8    7.0       1", "1  Ben  Oslo      2    5.0       0", "2   Cy  Lima      6    8.0       1"],
 [None, {"hl": [1], "note": "One line replaces the Unit 5 loop"}, {"hl": [2], "out": 1}, {"hl": [3], "out": 5, "note": "head(3): the first three rows"}], ch="read_csv and head", csc=0.6)
code("describe: statistics for every column", ["Describe gives you statistics for every numeric column at once.",
 "We choose two columns, and round to one decimal place.",
 "Count is the number of values. Hours has six, but sleep has only five. That is the missing value showing up.",
 "Mean and s t d are the average and the standard deviation from Unit 6. Students studied five hours on average.",
 "Then the smallest value, three quartiles, and the largest. The fifty percent line is the median: half of the values are below it. One call, and you know the range of every feature."],
 [PD, RD, 'cols = df[["hours", "sleep"]]', "print(cols.describe().round(1))"],
 ["       hours  sleep", "count    6.0    5.0", "mean     5.0    6.0", "std      2.4    1.6", "min      2.0    4.0", "25%      3.2    5.0", "50%      5.0    6.0", "75%      6.8    7.0", "max      8.0    8.0"],
 [None, {"hl": [2, 3]}, {"hl": [3], "out": 2, "note": "count: sleep has only 5 values"}, {"hl": [3], "out": 4, "note": "mean and standard deviation"}, {"hl": [3], "out": 9, "note": "50%: the median"}], ch="describe", csc=0.6, side=True)
code("Counting categories", ["Describe is for numbers. For a column of categories, use value counts.",
 "It counts how often each value appears. Three students from Lima, and three from Oslo.",
 "For a column of ones and zeros, the mean is the fraction of ones. Half of the students passed. In A I, this is called the class balance, and you should always check it. If ninety-nine percent of the rows have the same answer, a model can score ninety-nine percent by learning nothing.",
 "And n unique counts the different values in a column."],
 [PD, RD, 'print(df["city"].value_counts())', 'print(df["passed"].mean())', 'print(df["city"].nunique())'],
 ["city", "Lima    3", "Oslo    3", "Name: count, dtype: int64", "0.5", "2"],
 [None, {"hl": [2], "out": 4, "note": "value_counts: how often each value appears"}, {"hl": [3], "out": 5, "note": "Class balance: half passed"}, {"hl": [4], "out": 6}], ch="value_counts", csc=0.6)
worked(2, "a first look at new data", "A colleague sends you students.csv.\nWhat do you check before anything else?", "size, types, gaps, balance",
 ["Let's work through an example. A colleague sends you this file, and asks you to build a model with it.", "Before any model, we ask four questions. How big is it? What types are the columns? Are there gaps? And how balanced is the answer column?"])
code("The program", ["Here is the program. Four lines, four answers.",
 "The shape: six rows, five columns.",
 "Which columns are numeric? Select d types, with the word number, keeps only those. Three of the five. So the other two, name and city, are text.",
 "Is n a marks every missing value as true, and the sum counts them, column by column. We take the sum again for the whole table: one gap.",
 "And the mean of passed: zero point five. The classes are balanced."],
 [PD, RD, "print(df.shape)", 'print(df.select_dtypes("number").columns.tolist())', "print(df.isna().sum().sum())", 'print(df["passed"].mean())'],
 ["(6, 5)", "['hours', 'sleep', 'passed']", "1", "0.5"],
 [None, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3, "note": "isna: True where a value is missing"}, {"hl": [5], "out": 4}], ch="The program", csc=0.58)
add("table", ["Here are the four checks, side by side.",
 "Size: six rows, five columns. Tiny, but real tables are inspected in exactly the same way.",
 "Types: two columns of text, which a model cannot use directly.",
 "Gaps: one missing value.",
 "Balance: half and half."],
 ch="Step by step", head="Step by step: four checks", cols=["Check", "Code", "Answer"], widths=[2.4, 5.6, 4.2],
 rows=[["Size", "df.shape", "(6, 5)"], ["Types", "df.dtypes", "2 text, 3 numeric"], ["Gaps", "df.isna().sum()", "1, in sleep"], ["Balance", 'df["passed"].mean()', "0.5"]])
tips(["Result: 6 rows, 2 text columns, 1 gap, balanced", "Tip: run these four checks on every new dataset", "Tip: an integer column with a gap becomes float"],
 ["The result: six rows, two text columns, one gap, and balanced classes.",
  "A tip. Run these four checks on every new dataset, before you do anything else.",
  "Another tip, which explains the sleep column. A missing value is stored as a special float, written nan, for not a number. So an integer column with a gap becomes a float column."])
mistakes(["A wrong file name or folder: FileNotFoundError", "Printing a huge table instead of using head()", "Skipping the first look, and training on broken data"],
 ["Three mistakes to avoid.", "First, a wrong file name, or the wrong folder. You get the file not found error from Unit 5.",
  "Second, printing a huge table. Use head.",
  "Third, skipping the first look. The model will train anyway, on whatever is in the file."])
practice("What does this program print?",
 "(2, 5)   (head(2) keeps two rows, and all five columns)",
 ["Your turn.", "We load the students file, take the head with two, and print its shape. What does the program print?", "Pause and think.",
  "It prints two comma five.", "Head with two keeps the first two rows, and all five columns. The result of head is itself a data frame, so it has a shape."], a_at=3,
 qcode=[PD, RD, "print(df.head(2).shape)"])

# ---------------- Lesson 3
section(3, "Selecting and Filtering", "the rows and columns you need",
 ["Lesson 3. Selecting and filtering.", "A table usually holds more than you need. Here is how to pick out columns, rows, and the rows that match a condition."], "Lesson 3: Selecting and filtering")
code("Selecting columns", ["First, columns.",
 "One column name in square brackets gives a series. To list converts it to a plain Python list.",
 "A list of names, inside the brackets, gives a smaller data frame. Notice the double brackets: the outer pair selects, and the inner pair is the list.",
 "This is how you'll choose the features for a model: a list of the column names you want."],
 [PD, RD, 'print(df["hours"].tolist())', 'small = df[["name", "hours"]]', "print(small.head(2))"],
 ["[8, 2, 6, 3, 7, 4]", "  name  hours", "0  Ana      8", "1  Ben      2"],
 [None, {"hl": [2], "out": 1, "note": "One name: a Series"}, {"hl": [3, 4], "out": 4, "note": "A list of names: a DataFrame"}, {"hl": [3], "out": 4, "note": "Double brackets: a list inside the selector"}], ch="Selecting columns", csc=0.6)
code("Selecting rows: loc and iloc", ["Now rows. There are two tools, and their names tell you how they work.",
 "I lock selects by integer position, exactly like a Num pie array. Row one, column zero is Ben.",
 "Lock selects by label. Row label one, and the column called hours.",
 "Both accept slices. Here, i lock takes the first two rows and the first three columns.",
 "A good rule: use lock with names when you can. Code that says hours is much easier to read than code that says column two."],
 [PD, RD, "print(df.iloc[1, 0])", 'print(df.loc[1, "hours"])', "print(df.iloc[0:2, 0:3])"],
 ["Ben", "2", "  name  city  hours", "0  Ana  Lima      8", "1  Ben  Oslo      2"],
 [None, {"hl": [2], "out": 1, "note": "iloc: by integer position"}, {"hl": [3], "out": 2, "note": "loc: by label"}, {"hl": [4], "out": 5}, {"hl": [3], "out": 5, "note": "Prefer names: they explain themselves"}], ch="loc and iloc", csc=0.6)
code("Filtering rows with a condition", ["The most common selection of all is a filter: the rows that match a condition. It works with the boolean masks you learned in Unit 6.",
 "Comparing a column with a number gives a series of true and false: a mask.",
 "Put the mask inside the brackets, and you keep only the rows where it is true. Three students studied more than five hours. Notice that the rows keep their original labels: zero, two, and four.",
 "Read it as: d f, where hours is greater than five."],
 [PD, RD, 'mask = df["hours"] > 5', "print(mask.tolist())", "print(df[mask])"],
 ["[True, False, True, False, True, False]", "  name  city  hours  sleep  passed", "0  Ana  Lima      8    7.0       1", "2   Cy  Lima      6    8.0       1", "4  Eli  Oslo      7    NaN       1"],
 [None, {"hl": [2, 3], "out": 1, "note": "A mask: True or False for each row"}, {"hl": [4], "out": 5, "note": "Keep the rows where the mask is True"}, {"hl": [4], "out": 5, "note": "df, where hours > 5"}], ch="Filtering", csc=0.6)
code("Two conditions, and sorting", ["You can combine conditions, with the same symbols as in Num pie: the ampersand for and, the bar for or. Each condition needs its own brackets.",
 "Students from Oslo, who studied at least three hours: Dee and Eli.",
 "To put rows in order, use sort values, with the name of a column. Ascending equals false puts the largest first.",
 "Then we pick two columns, and take the head: the three students who studied the most."],
 [PD, RD, 'both = df[(df["city"] == "Oslo") & (df["hours"] >= 3)]', 'print(both["name"].tolist())', 'top = df.sort_values("hours", ascending=False)', 'print(top[["name", "hours"]].head(3))'],
 ["['Dee', 'Eli']", "  name  hours", "0  Ana      8", "4  Eli      7", "2   Cy      6"],
 [None, {"hl": [2, 3], "out": 1, "note": "& means and;  | means or"}, {"hl": [4], "out": 1, "note": "Largest first"}, {"hl": [5], "out": 5}], ch="Two conditions; sort_values", csc=0.56)
worked(3, "the well-rested students who failed", "Which students slept at least 5 hours\nbut still did not pass?", "two conditions, then one column",
 ["Let's work through an example. A teacher asks: which students slept at least five hours, but still did not pass?", "That is two conditions joined by and, followed by the selection of one column."])
code("The program", ["Here is the program.",
 "The first mask: sleep is at least five.",
 "The second mask: passed equals zero.",
 "We combine them with the ampersand, and filter.",
 "From the rows that remain, we take the names: Ben and Fay.",
 "And one extra line: how many hours did those students study, on average? Three. That may explain it."],
 [PD, RD, 'rested = df["sleep"] >= 5', 'failed = df["passed"] == 0', "found = df[rested & failed]", 'print(found["name"].tolist())', 'print(found["hours"].mean())'],
 ["['Ben', 'Fay']", "3.0"],
 [None, {"hl": [2]}, {"hl": [3]}, {"hl": [4], "note": "Both masks must be True"}, {"hl": [5], "out": 1}, {"hl": [6], "out": 2}], ch="The program", csc=0.6)
add("table", ["Let's trace the two masks, row by row.",
 "Ana slept seven hours, so the first mask is true. But she passed, so the second is false.",
 "Ben slept five hours, and did not pass. Both are true: he is kept.",
 "Cy passed. Dee slept only four hours.",
 "Eli's sleep is missing. A comparison with a missing value is always false, so Eli can never be selected by this mask.",
 "And Fay slept six hours, and did not pass. Kept."],
 ch="Step by step", head="Step by step: the two masks", cols=["name", "sleep >= 5", "passed == 0", "Kept?"], widths=[2.2, 3.2, 3.4, 2.2],
 rows=[["Ana", "True", "False", "no"], ["Ben", "True", "True", "yes"], ["Cy", "True", "False", "no"], ["Dee", "False", "True", "no"], ["Eli", "False (NaN)", "False", "no"], ["Fay", "True", "True", "yes"]])
tips(["Result: Ben and Fay", "Tip: name your masks; the filter then reads like a sentence", "Tip: a comparison with a missing value is always False"],
 ["The result: Ben and Fay.",
  "A tip. Give your masks names. The filter then reads like a sentence: rested and failed.",
  "Another tip. Remember that a comparison with a missing value is always false. Rows with gaps quietly drop out of filters."])
mistakes(["Writing and / or instead of & and |", "Forgetting the brackets around each condition", "Single brackets for several columns: df[\"name\", \"hours\"]"],
 ["Three mistakes to avoid.", "First, writing the words and, and or, between masks. Use the ampersand and the bar.",
  "Second, forgetting the brackets around each condition.",
  "Third, using single brackets for several columns. A list of columns needs double brackets."])
practice("What does this program print?",
 "['Ben', 'Dee']   (2 and 3 are the only hours below 4)",
 ["Your turn.", "We filter the students table, and print the names. What does the program print?", "Pause and think.",
  "It prints a list with Ben and Dee.", "The hours are eight, two, six, three, seven, and four. Only two and three are less than four, and they belong to Ben and Dee."], a_at=3,
 qcode=[PD, RD, 'print(df[df["hours"] < 4]["name"].tolist())'])

# ---------------- Lesson 4
section(4, "Cleaning Data and New Columns", "from a raw table to a useful one",
 ["Lesson 4. Cleaning data, and building new columns.", "A model needs numbers, with no gaps. Real tables have gaps, and text. This lesson closes the distance."], "Lesson 4: Cleaning data and new columns")
code("Finding missing values", ["First, find the gaps.",
 "Is n a gives true wherever a value is missing. The sum then counts the trues in every column. Four columns are complete, and sleep has one gap.",
 "Here is that gap, in Eli's row. Pandas prints it as nan: not a number.",
 "Most statistics simply skip missing values. The mean of sleep is six, calculated from the five values that exist."],
 [PD, RD, "print(df.isna().sum())", 'print(df.loc[4, "sleep"])', 'print(df["sleep"].mean())'],
 ["name      0", "city      0", "hours     0", "sleep     1", "passed    0", "dtype: int64", "nan", "6.0"],
 [None, {"hl": [2], "out": 6, "note": "The number of gaps in each column"}, {"hl": [3], "out": 7, "note": "NaN: not a number"}, {"hl": [4], "out": 8, "note": "mean() skips the gaps"}], ch="isna", csc=0.6, side=True)
code("Two ways to fix a gap", ["There are two common ways to fix a gap.",
 "The first is to drop it. Drop n a removes every row that has a missing value. Five rows are left. It is simple, but we lost Eli, and everything else we knew about Eli.",
 "The second is to fill it. Fill n a replaces each missing value with a value you choose. A common choice is the mean of the column.",
 "Eli's sleep is now six, and we kept all six rows. Notice the pattern: we compute a new column, and assign it back to the same name."],
 [PD, RD, "print(len(df.dropna()))", 'df["sleep"] = df["sleep"].fillna(df["sleep"].mean())', 'print(df["sleep"].tolist())'],
 ["5", "[7.0, 5.0, 8.0, 4.0, 6.0, 6.0]"],
 [None, {"hl": [2], "out": 1, "note": "dropna: remove rows with gaps"}, {"hl": [3], "note": "fillna: replace gaps with a value"}, {"hl": [3, 4], "out": 2, "note": "Assign the result back to the column"}], ch="dropna and fillna", csc=0.56)
code("New columns", ["A new column is made by assigning to a name that doesn't exist yet. The math is vectorised, as in Num pie.",
 "Total is hours plus sleep, row by row.",
 "A comparison makes a column of true and false: did the student study at least six hours?",
 "Here are the new columns. In machine learning, building new columns from old ones is called feature engineering. A good new feature can help a model more than a cleverer algorithm."],
 [PD, RD, 'df["total"] = df["hours"] + df["sleep"]', 'df["long"] = df["hours"] >= 6', 'print(df[["name", "total", "long"]].head(3))'],
 ["  name  total   long", "0  Ana   15.0   True", "1  Ben    7.0  False", "2   Cy   14.0   True"],
 [None, {"hl": [2], "note": "Row by row, with no loop"}, {"hl": [3]}, {"hl": [4], "out": 4, "note": "Feature engineering: new columns from old"}], ch="New columns", csc=0.6)
code("From text to numbers", ["Models need numbers, so text columns must be converted.",
 "For a column with two values, a comparison does it. City equals Oslo gives true or false, and as type int turns that into one or zero.",
 "Map replaces values using a dictionary. Here it goes the other way: from numbers to readable labels, which is handy for reports.",
 "And drop removes columns you no longer need. The name is different for every student, so it cannot help a model. We drop it, together with the original city."],
 [PD, RD, 'df["oslo"] = (df["city"] == "Oslo").astype(int)', 'df["result"] = df["passed"].map({1: "pass", 0: "fail"})', 'df = df.drop(columns=["name", "city"])', "print(df.head(2))"],
 ["   hours  sleep  passed  oslo result", "0      8    7.0       1     0   pass", "1      2    5.0       0     1   fail"],
 [None, {"hl": [2], "note": "True / False becomes 1 / 0"}, {"hl": [3], "note": "map: replace values with a dictionary"}, {"hl": [4, 5], "out": 3, "note": "drop: remove columns"}], ch="astype, map, drop", csc=0.54)
add("bullets", ["Why does cleaning matter so much?",
 "Because a model needs numbers. Text must be converted first.",
 "Because most models cannot handle a gap. One missing value can stop the training.",
 "Because of an old rule in computing: garbage in, garbage out. A model can only be as good as its data.",
 "And because this is the real work. People who build A I systems often say that most of their time goes to preparing data."],
 ch="Why cleaning matters", head="Why cleaning matters",
 items=["Models need numbers, not text", "Most models cannot handle gaps", "Garbage in, garbage out", "Preparing data is most of the work"])
worked(4, "fill the gap and add a feature", "Fill Eli's missing sleep with the median.\nThen add a new column: hours / sleep.", "fillna, then a new column",
 ["Let's work through an example. We'll fill Eli's missing sleep, this time with the median, and then add a new feature: hours studied for each hour slept.", "The order matters. We fill first, so that the new column has no gap either."])
code("The program", ["Here is the program.",
 "The median of the five sleep values is six.",
 "We fill the gap with it, and assign the column back.",
 "The new column, ratio, divides hours by sleep, and we round it to two places.",
 "And the gaps in the whole table: zero. The table is clean."],
 [PD, RD, 'mid = df["sleep"].median()', 'df["sleep"] = df["sleep"].fillna(mid)', 'df["ratio"] = (df["hours"] / df["sleep"]).round(2)', 'print(mid, df["ratio"].tolist())', "print(df.isna().sum().sum())"],
 ["6.0 [1.14, 0.4, 0.75, 0.75, 1.17, 0.67]", "0"],
 [None, {"hl": [2]}, {"hl": [3], "note": "Fill first"}, {"hl": [4, 5], "out": 1, "note": "Then build the new column"}, {"hl": [6], "out": 2}], ch="The program", csc=0.56)
add("table", ["Let's trace three of the rows.",
 "Ana: eight hours of study, seven of sleep. Eight divided by seven is one point one four.",
 "Ben: two divided by five is zero point four.",
 "And Eli. The sleep was missing, so it became the median, six. Seven divided by six is one point one seven. Without the fill, Eli's ratio would have been missing too."],
 ch="Step by step", head="Step by step: the trace table", cols=["name", "hours", "sleep", "ratio"], widths=[2.4, 2.4, 4.2, 2.4],
 rows=[["Ana", "8", "7.0", "1.14"], ["Ben", "2", "5.0", "0.4"], ["Eli", "7", "NaN, filled with 6.0", "1.17"]])
tips(["Result: no gaps, and a new ratio column", "Tip: the median is safer than the mean when a column has extreme values", "Tip: clean first, then build features"],
 ["The result: a table with no gaps, and a new ratio column.",
  "A tip. The median is a safer filler than the mean when a column has a few extreme values, because one huge number cannot pull it away.",
  "Another tip. Clean first, then build features. A gap in one column spreads to every column that is calculated from it."])
mistakes(["Calling fillna without assigning the result back", "Dropping rows without counting how many are lost", "Leaving text columns in the data for a model"],
 ["Three mistakes to avoid.", "First, calling fill n a without assigning the result back. The original column is not changed.",
  "Second, dropping rows without counting how many you lose. In a real table, drop n a can remove half of your data.",
  "Third, leaving text columns in the data you give to a model."])
practice("What does this program print?",
 "4.0 1   (the gap becomes 0, so 1 + 0 + 3; s itself still has one gap)",
 ["Your turn.", "A series has three values, and one of them is missing. What does the program print?", "Pause and think.",
  "It prints four point zero, and then one.", "Fill n a with zero gives one, zero, and three, which add up to four. But the result was not assigned back, so s itself still has one gap."], a_at=3,
 qcode=[PD, "s = pd.Series([1.0, None, 3.0])", "print(s.fillna(0).sum(), s.isna().sum())"])

# ---------------- Lesson 5
section(5, "Grouping, and Handing Data to a Model", "summaries, then arrays",
 ["Lesson 5. Grouping, and handing data to a model.", "The last two skills: comparing groups inside a table, and turning the finished table into the arrays a model expects."], "Lesson 5: Grouping and arrays")
code("groupby: one result per group", ["A question such as: do students in Lima study more than students in Oslo, is a question about groups. Group by answers it in one line.",
 "Read it in three parts. Group the rows by city. Take the hours column. And calculate the mean. You get one result for each group.",
 "Lima studies six hours on average, and Oslo four.",
 "Size counts the rows in each group. Always look at it: an average of three rows means much less than an average of three thousand."],
 [PD, RD, 'print(df.groupby("city")["hours"].mean())', 'print(df.groupby("city").size().tolist())'],
 ["city", "Lima    6.0", "Oslo    4.0", "Name: hours, dtype: float64", "[3, 3]"],
 [None, {"hl": [2], "note": "Split by city, take hours, calculate the mean"}, {"hl": [2], "out": 4}, {"hl": [3], "out": 5, "note": "size: the number of rows in each group"}], ch="groupby", csc=0.6)
code("Grouping by the answer", ["The most useful grouping in machine learning is by the answer column.",
 "We group by passed, choose the two features, and take the mean.",
 "The result is a small table. Students who failed studied three hours, and slept five. Students who passed studied seven hours, and slept seven and a half.",
 "Both features are clearly different between the two groups. That tells you, before any training, that a model has something to learn from."],
 [PD, RD, 'g = df.groupby("passed")[["hours", "sleep"]].mean()', "print(g)"],
 ["        hours  sleep", "passed              ", "0         3.0    5.0", "1         7.0    7.5"],
 [None, {"hl": [2], "note": "Group by the answer column"}, {"hl": [3], "out": 4}, {"hl": [3], "out": 4, "note": "The groups differ: the features carry information"}], ch="Group by the answer", csc=0.6)
code("Correlation", ["Another way to see which features matter is the correlation.",
 "Corr compares every numeric column with every other. The result runs from minus one to one. Close to one means the two columns rise together. Close to zero means no clear link.",
 "Look at the last row: the correlation of each feature with passed. Hours scores zero point nine three, and sleep zero point eight seven. Both are strongly linked to passing.",
 "One warning. Correlation shows a link, not a cause. It cannot tell you why."],
 [PD, RD, 'num = df[["hours", "sleep", "passed"]]', "print(num.corr().round(2))"],
 ["        hours  sleep  passed", "hours    1.00   0.79    0.93", "sleep    0.79   1.00    0.87", "passed   0.93   0.87    1.00"],
 [None, {"hl": [2, 3], "out": 4, "note": "From -1 to 1"}, {"hl": [3], "out": 4, "note": "Last row: each feature against the answer"}, {"hl": [3], "out": 4, "note": "A link, not a cause"}], ch="corr", csc=0.6)
code("From a DataFrame to arrays", ["And now the handover. A model wants two Num pie arrays: the features, and the answers.",
 "We fill the gap first.",
 "Capital X is the feature table. We choose the columns with a list, and to num pie turns them into a two-dimensional array.",
 "Small y is the answer column, as a one-dimensional array.",
 "Six rows and two features in X, and six answers in y. These are the same X and y you used in the Unit 6 project. Now you know where they come from."],
 [PD, RD, 'df["sleep"] = df["sleep"].fillna(df["sleep"].mean())', 'X = df[["hours", "sleep"]].to_numpy()', 'y = df["passed"].to_numpy()', "print(X.shape, y.shape)", "print(X[:2], y)"],
 ["(6, 2) (6,)", "[[8. 7.]", " [2. 5.]] [1 0 1 0 1 0]"],
 [None, {"hl": [2]}, {"hl": [3], "note": "X: the features, as a 2-D array"}, {"hl": [4], "note": "y: the answers, as a 1-D array"}, {"hl": [5, 6], "out": 3, "note": "One row of X for each value of y"}], ch="to_numpy", csc=0.56)
worked(5, "does the city matter?", "Compare the two cities:\npass rate, and average sleep.", "groupby, with two columns",
 ["Let's work through an example. Does the city matter? We'll compare Lima and Oslo on two things: the pass rate, and the average sleep.", "The pass rate is simply the mean of the passed column, inside each group."])
code("The program", ["Here is the program.",
 "We group by city, choose passed and sleep, and take the mean. We round to two places.",
 "In Lima, the pass rate is zero point six seven: two of three students. In Oslo, it is zero point three three.",
 "The sleep column shows seven hours for Lima, and four and a half for Oslo. But remember that Eli's sleep is missing, so the Oslo figure is an average of only two students."],
 [PD, RD, 'g = df.groupby("city")[["passed", "sleep"]].mean()', "print(g.round(2))"],
 ["      passed  sleep", "city               ", "Lima    0.67    7.0", "Oslo    0.33    4.5"],
 [None, {"hl": [2]}, {"hl": [3], "out": 3}, {"hl": [3], "out": 4, "note": "Oslo's sleep: from only two students"}], ch="The program", csc=0.6)
add("table", ["Let's check the numbers by hand.",
 "Lima has Ana, Cy and Fay. Two of the three passed. Their sleep was seven, eight and six: a mean of seven.",
 "Oslo has Ben, Dee and Eli. Only Eli passed. The sleep values are five, four, and one gap. The mean of five and four is four and a half."],
 ch="Step by step", head="Step by step: inside each group", cols=["city", "passed", "mean", "sleep", "mean"], widths=[1.8, 2.4, 1.8, 3.4, 1.8],
 rows=[["Lima", "1, 1, 0", "0.67", "7, 8, 6", "7.0"], ["Oslo", "0, 0, 1", "0.33", "5, 4, NaN", "4.5"]])
tips(["Result: Lima 0.67, Oslo 0.33", "Tip: read groupby as split, apply, combine", "Tip: check the group sizes before you believe a difference"],
 ["The result: a pass rate of zero point six seven in Lima, and zero point three three in Oslo.",
  "A tip. Read every group by as three steps: split the rows into groups, apply a calculation to each, and combine the results.",
  "Another tip. Check the group sizes before you believe a difference. With three students in each city, this one could easily be chance."])
mistakes(["Forgetting to choose a column before the calculation", "Trusting averages of very small groups", "Reading a correlation as a cause"],
 ["Three mistakes to avoid.", "First, forgetting to choose a column before the calculation. Pandas then tries every column, including the text ones.",
  "Second, trusting averages of very small groups.",
  "Third, reading a correlation as a cause."])
practice("What does this program print?",
 "[4, 5]   (team a: 1 + 3;  team b: 5)",
 ["Your turn.", "Three rows are grouped by team, and the points are added up. What does the program print?", "Pause and think.",
  "It prints a list with four and five.", "Team a has two rows, with one and three points: four. Team b has a single row, with five."], a_at=3,
 qcode=[PD, 'df = pd.DataFrame({"team": ["a", "b", "a"], "pts": [1, 5, 3]})', 'print(df.groupby("team")["pts"].sum().tolist())'])

# ---------------- Capstone
add("section", ["Now let's put Unit 7 together with one complete program.", "It uses everything from this unit: loading, inspecting, cleaning, a new column, a group summary, and the handover to Num pie."],
 ch="Putting Unit 7 together: a dataset ready for a model", tag="Putting Unit 7 together", color="#ffd166", title="A Dataset Ready for a Model", sub="from a raw customer file to clean arrays")
add("flow", ["Here is the problem. A streaming service wants to predict which customers will cancel. For eight customers, a file holds the age, the plan, basic or pro, the number of visits last month, and whether the customer left.",
 "Our job is not the model. Our job is everything before the model: turn the raw file into clean arrays. In Unit 8, a model will learn from arrays exactly like these.",
 "The plan has four steps. Load the file, and inspect it.",
 "Clean it: fill the gap, and turn the text into numbers.",
 "Summarise, to see whether the features carry information.",
 "And hand over the arrays."],
 ch="The problem", head="The problem: who will cancel?", steps=["1. Load\nand inspect", "2. Clean and\nconvert", "3. Summarise\nby group", "4. Hand over\nX and y"], note="Raw file  →  clean table  →  arrays for a model", at=[2, 3, 4, 5, 5])
code("customers.csv", ["Here is the raw file.",
 "Four columns: age, plan, visits, and left. Left is the answer column: one means the customer cancelled.",
 "Eight customers. The plan is text, so it will need converting.",
 "And the fourth customer has no age."],
 CUSTOMERS, [],
 [None, {"hl": [0], "note": "left: 1 means the customer cancelled"}, {"hl": [1, 2, 3, 4, 5, 6, 7, 8], "note": "plan is text: basic or pro"}, {"hl": [4], "note": "A missing age"}], ch="The data file", run=False, csc=0.62)
code("Step 1: load and inspect", ["Step one. Load, and inspect.",
 "Read C S V, as always.",
 "Then two of our checks in one line: the shape, and the total number of gaps."],
 ['df = pd.read_csv("customers.csv")', "print(df.shape, df.isna().sum().sum())"], [],
 [None, {"hl": [0]}, {"hl": [1], "note": "How big is it, and how many gaps?"}], ch="Step 1: load and inspect", run=False, csc=0.62)
code("Step 2: clean and convert", ["Step two. Clean, and convert.",
 "We fill the missing age with the median age.",
 "We turn the plan into a number: one for pro, zero for basic.",
 "And we drop the text column, which is no longer needed."],
 ['df["age"] = df["age"].fillna(df["age"].median())', 'df["pro"] = (df["plan"] == "pro").astype(int)', 'df = df.drop(columns=["plan"])'], [],
 [None, {"hl": [0], "note": "Fill the gap with the median"}, {"hl": [1], "note": "Text becomes 1 or 0"}, {"hl": [2], "note": "Only numbers remain"}], ch="Step 2: clean and convert", run=False, csc=0.6)
code("Step 3: summarise by group", ["Step three. Summarise.",
 "We group by the answer column, and take the mean of everything else. One line shows how the customers who left differ from those who stayed."],
 ['print(df.groupby("left").mean())'], [],
 [None, {"hl": [0], "note": "Stayed against left, feature by feature"}], ch="Step 3: summarise", run=False, csc=0.62)
code("Step 4: hand over the arrays", ["Step four. The handover.",
 "Capital X takes the three feature columns.",
 "Small y takes the answer column.",
 "And we print both shapes, as a final check."],
 ['X = df[["age", "visits", "pro"]].to_numpy()', 'y = df["left"].to_numpy()', "print(X.shape, y.shape)"], [],
 [None, {"hl": [0], "note": "X: three features"}, {"hl": [1], "note": "y: the answers"}, {"hl": [2]}], ch="Step 4: hand over", run=False, csc=0.62)
code("The complete program, running", ["Here is the complete program, and a real run.",
 "The first line of output: eight rows, four columns, and one gap.",
 "Then the summary. Customers who stayed are on the first row. They visited ten times a month on average. Customers who left visited only twice. That is a very strong signal.",
 "Those who left are also older, forty-seven against thirty-two and a half, and fewer of them are on the pro plan.",
 "And the handover: X has eight rows and three features, and y has eight answers. No gaps, no text.",
 "Ten lines took us from a raw file to data a model can learn from. This is what the first hour of every machine learning project looks like."],
 [PD, 'df = pd.read_csv("customers.csv")', "print(df.shape, df.isna().sum().sum())", 'df["age"] = df["age"].fillna(df["age"].median())', 'df["pro"] = (df["plan"] == "pro").astype(int)', 'df = df.drop(columns=["plan"])', 'print(df.groupby("left").mean())', 'X = df[["age", "visits", "pro"]].to_numpy()', 'y = df["left"].to_numpy()', "print(X.shape, y.shape)"],
 ["(8, 4) 1", "        age  visits   pro", "left                     ", "0     32.50    10.0  0.50", "1     47.25     2.0  0.25", "(8, 3) (8,)"],
 [None, {"hl": [1, 2], "out": 1}, {"hl": [6], "out": 5}, {"hl": [6], "out": 5}, {"hl": [7, 8, 9], "out": 6}, {"hl": []}], ch="The complete program", csc=0.6, stack=True, y=-0.62, maxh=5.3)
add("bullets", ["Compare this with real A I work.",
 "Real tables have millions of rows and hundreds of columns, but the steps are the ones you just did: inspect, clean, convert, summarise.",
 "The handover is the same too. Scikit-learn, which you'll meet in Unit 8, takes X and y exactly like these.",
 "Even language models start this way. Their training text is collected, filtered and cleaned with tools like these, long before any training begins.",
 "And the look at the data never stops. When a model behaves strangely, the first thing an engineer does is open the data."],
 ch="The same steps in real AI work", head="The same steps in real AI work",
 items=["Bigger tables, the same steps", "Models take X and y, exactly like ours", "Training text is cleaned in the same way", "When a model misbehaves, look at the data"])
add("table", ["Here are the key terms from this unit.",
 "A data frame is a table with named columns.",
 "A series is one column, with a label for every value.",
 "The index is the set of row labels.",
 "Nan marks a missing value.",
 "A filter keeps the rows where a mask is true.",
 "And group by gives one result for each group."],
 ch="Key terms from Unit 7", head="Key terms from Unit 7", cols=["Term", "Meaning"], widths=[3.4, 8.8],
 rows=[["DataFrame", "A table with named columns"], ["Series", "One column, with a label for every value"], ["Index", "The row labels: 0, 1, 2, ... by default"], ["NaN", "A missing value: find with isna, fix with fillna"], ["Filter", 'Rows where a mask is True: df[df["x"] > 0]'], ["groupby", "Split into groups, calculate, combine"]])
add("bullets", ["Here is Unit 7 in four lines.",
 "A data frame is a table, and each column has a name and a type.",
 "Load with read C S V, then look: shape, head, describe, and the gaps.",
 "Select with names, filter with masks, and fill or drop what is missing.",
 "And group by summarises, before to num pie hands the data to a model."],
 ch="Unit 7 in four lines", head="Unit 7 in four lines",
 items=["A DataFrame: a table of named, typed columns", "Load with read_csv, then look before you train", "Select by name, filter with masks, fix the gaps", "groupby summarises; to_numpy hands over"])
practice("Suppose step 2 used df = df.dropna()\ninstead of filling the age.\nWhat would the last line print?",
 "(7, 3) (7,)\nOne customer has no age, so that whole row is removed.\nSeven rows are left, in X and in y.",
 ["One last question for you.", "Suppose step two used drop n a, instead of filling the age. What would the last line print?",
  "Pause and think.", "It would print seven comma three, and then seven.", "One customer has no age, so drop n a removes that whole row. Seven customers are left, in X and in y. With eight rows, we lose an eighth of the data. That is why filling is often the better choice."], a_at=3)
add("outro", ["That's Unit 7. You can now open a raw file, understand it, clean it, and get it ready for a model.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next up is Unit 8: your first machine learning model."], next="Unit 8: Your First Machine Learning Model")

if __name__ == "__main__":
    import os, tempfile
    os.chdir(tempfile.mkdtemp())
    open("students.csv", "w").write("\n".join(STUDENTS) + "\n"); open("customers.csv", "w").write("\n".join(CUSTOMERS) + "\n")
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
