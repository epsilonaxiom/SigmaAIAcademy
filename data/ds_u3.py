from ds_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, main, run
META = dict(
 slug="ds_u3", course=COURSE, unit_no=3, unit=UNITS[2],
 units=UNITS,
 title="How to Clean Messy Data in Python with Pandas | Data Science for AI Unit 3",
 summary="A messy file says the average bike trip lasts 66.8 minutes. After cleaning, the real answer is 16.5. In this unit you learn to find and fix the problems that real data always has. You count and handle missing values with isna, dropna and fillna, fix inconsistent text such as typos, capital letters and stray spaces with string methods and replace, convert mixed units and text into proper numbers, and remove duplicate rows and impossible values. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a complete cleaning function that turns a raw file into data you can trust, with a before-and-after comparison. Every program shown was run, and the output on screen is real.",
 prev="Data Science for AI, Unit 2: Loading and Exploring a Dataset", next="Data Science for AI, Unit 4: Charts That Tell the Truth",
 tags="data cleaning python, pandas data cleaning, missing values pandas, fillna, dropna, drop_duplicates, clean messy data, outliers, data science for beginners, data preparation, Sigma AI Academy",
 hashtags="#DataScience #Pandas #Python",
 thumb=("DATA SCIENCE  ·  UNIT 3", "CLEAN", "MESSY DATA", "gaps, typos, duplicates"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); k.setdefault("stack", True); _code(*a, **k)
MAKE = ["import numpy as np, pandas as pd",
 "rng = np.random.default_rng(3)",
 "n = 600",
 "st = ['Park Gate', 'River Walk', 'Station Sq', 'Old Town']",
 "station = rng.choice(st, n).astype(object)",
 "rider = rng.choice(['member', 'casual'], n, p=[0.7, 0.3])",
 "mins = np.where(rider == 'member', rng.lognormal(2.4, 0.4, n), rng.lognormal(3.2, 0.45, n)).round(1)",
 "km = (mins * rng.uniform(0.15, 0.3, n)).round(2)",
 "mins = mins.astype(object)",
 "i = rng.choice(n, 40, replace=False)",
 "station[i[:12]] = ['station sq', 'Station Sq ', 'STATION SQ', 'Park gate', 'River walk', ' Old Town', 'Stn Sq', 'park gate', 'River Walk ', 'old town', 'Station sq', 'Riverwalk']",
 "for j in i[12:20]: mins[j] = str(round(float(mins[j]) * 60)) + 's'",
 "for j in i[20:24]: mins[j] = 'n/a'",
 "km[i[24:34]] = np.nan",
 "for j in i[34:37]: mins[j] = 9999",
 "for j in i[37:40]: mins[j] = -5",
 "df = pd.DataFrame({'id': range(1, n + 1), 'station': station, 'rider': rider, 'mins': mins, 'km': km})",
 "df = pd.concat([df, df.iloc[[5, 50, 99, 200, 333, 410]]])",
 "df.to_csv('raw.csv', index=False)"]
LOAD = ["import pandas as pd",
 "raw = pd.read_csv('raw.csv')",
 "print(raw.shape)",
 "print(raw.dtypes.to_string())"]
HOOK = ["m = pd.to_numeric(raw.mins, errors='coerce')",
 'print("messy mean:", round(m.mean(), 1))',
 "df = clean(raw)",
 'print("clean mean:", round(df.mins.mean(), 1))']
MISS = ["print(raw.isna().sum().to_string())"]
STN = ["print(raw.station.nunique())",
 "vc = raw.station.value_counts()",
 "print(vc.head(8).to_string())"]
FIXSTN = ["s = raw.station.str.strip().str.title()",
 "FIX = {'Stn Sq': 'Station Sq',",
 "       'Riverwalk': 'River Walk'}",
 "s = s.replace(FIX)",
 "print(s.value_counts().to_string())"]
DUP = ["print(raw.duplicated().sum())",
 "print(raw.id.duplicated().sum())",
 "df = raw.drop_duplicates()",
 "print(df.shape)"]
BADM = ["ok = raw.mins.str.match(r'^[0-9.]+$')",
 "odd = raw.mins[~ok]",
 "print(odd.value_counts().to_string())"]
FIXM = ["def to_mins(v):",
 "    v = str(v)",
 "    if v.endswith('s'):",
 "        return float(v[:-1]) / 60",
 "    return pd.to_numeric(v, errors='coerce')",
 "m = raw.mins.apply(to_mins).round(1)",
 "print(m.describe().round(1).to_string())"]
RANGE = ["bad = (m < 1) | (m > 300)",
 'print("impossible:", bad.sum())',
 "print(sorted(m[bad].unique().tolist()))"]
FILL = ["km = raw.km.fillna(raw.km.median())",
 'print("median km:", raw.km.median())',
 "print(km.isna().sum())",
 "d = raw.dropna(subset=['km'])",
 "print(len(raw), '->', len(d))"]
CLEAN = ["def clean(raw):",
 "    df = raw.drop_duplicates().copy()",
 "    s = df.station.str.strip().str.title()",
 "    df['station'] = s.replace(FIX)",
 "    df['mins'] = df.mins.apply(to_mins)",
 "    ok = df.mins.between(1, 300)",
 "    df = df[ok].copy()",
 "    df['km'] = df.km.fillna(df.km.median())",
 "    return df",
 "df = clean(raw)",
 "print(raw.shape, '->', df.shape)",
 "print(df.isna().sum().sum())"]
GAPM = ["gap = raw[raw.mins.isna()]",
 "print(gap[['id', 'station', 'rider', 'km']]",
 "      .to_string(index=False))"]
COER = ["x = pd.to_numeric(raw.mins, errors='coerce')",
 'print("unreadable:", x.isna().sum())',
 "print(raw.mins[x.isna()].head(6).tolist())"]
import os as _os, tempfile as _tf
_here = _os.getcwd(); _os.chdir(_tf.mkdtemp())
G = run(MAKE + LOAD[:2] + FIXSTN[1:3] + FIXM[:5] + CLEAN[:10] + ["mm = pd.to_numeric(raw.mins, errors='coerce')"])
_os.chdir(_here)
MEANS = [round(float(G["mm"].mean()), 1), round(float(G["df"].mins.mean()), 1)]
MEMB = [round(float(G["mm"][G["raw"].rider == "member"].mean()), 1), round(float(G["df"].mins[G["df"].rider == "member"].mean()), 1)]
L = MAKE + LOAD[:2]
DEFS = FIXSTN[1:3] + FIXM[:5]

# ---------------- Hook + intro
code("How long is a trip?", ["Here's a file of six hundred bike trips. How long does a typical trip last? Let's ask pandas for the average.",
 "Sixty six point eight minutes. More than an hour, for a city bike ride? That can't be right.",
 "Now the same question, after we clean the file with a function you'll build in this video.",
 "Sixteen point five minutes. The messy answer was four times too big.",
 "Nothing was wrong with the maths. The data was dirty. In this video, you'll learn to find and fix the problems that real data always has."],
 ["# raw loaded, clean() built later"] + HOOK, ["messy mean: 66.8", "clean mean: 16.5"],
 [{}, {"hl": [1, 2], "out": 1}, {"hl": [3, 4]}, {"out": 2}, {"out": 2}], ch="How long is a trip?", pre=L + DEFS + CLEAN[:9])
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Data Science for AI, Unit 3: cleaning messy data.",
 "First, you'll find missing values, and decide whether to drop them or fill them in.",
 "Then you'll fix inconsistent text, like typos, capital letters and stray spaces.",
 "Next, you'll turn mixed units and text into proper numbers that pandas can do maths with.",
 "And finally, you'll remove duplicate rows and impossible values, before putting it all into one cleaning function.",
 "After each lesson, we work through an example together, step by step, with real code and real output."],
 ch="Introduction", course=COURSE, unit="Unit 3: Cleaning Messy Data",
 topics=["1  Missing values", "2  Inconsistent text", "3  Mixed units and types", "4  Duplicates and impossible values"], at=[2, 3, 4, 5])
add("bullets", ["Why does data get messy in the first place? Mostly because people and machines make small mistakes.",
 "People type station names in different ways, with capitals, spaces and abbreviations. Sensors fail, and leave gaps.",
 "Two systems record the same thing in different units, like minutes and seconds. And exports run twice, creating duplicate rows.",
 "Data scientists often say that cleaning takes most of the time on a project. It's not glamorous, but every result depends on it."],
 ch="Why data is messy", head="Why data gets messy",
 items=["Typing differences", "Sensor gaps", "Mixed units", "Duplicate exports"])
code("The raw file", ["Let's load the raw file, and look at its shape and types.",
 "Six hundred and six rows. But the company says there were exactly six hundred trips. That's our first clue.",
 "I D is an integer, and km is a float. So far, so good.",
 "But mins is stored as text, shown as s t r. A column of minutes should be numbers. Something in that column isn't a number, and we'll have to find out what."],
 LOAD, ["(606, 5)", "id           int64", "station        str", "rider          str", "mins           str", "km         float64"],
 [{"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 3}, {"out": 6}], ch="The raw file", pre=MAKE)

# ---------------- Lesson 1
section(1, "Missing Values", "find them, then drop or fill",
 ["Lesson 1. Missing values.", "Gaps are the most common problem in real data. Let's find them, and decide what to do with them."], "Lesson 1: Missing values")
add("bullets", ["In pandas, a missing value is shown as N a N, which stands for not a number.",
 "Read C S V turns empty cells, and common markers like N slash A, into N a N automatically.",
 "Is N A finds them, giving true wherever a value is missing. Adding sum counts them in each column.",
 "Most pandas summaries, like mean, quietly skip missing values. That's convenient, but it means gaps can hide unless you look for them."],
 ch="What missing looks like", head="Missing values in pandas",
 items=["Shown as NaN", "Empty cells and 'n/a' become NaN", "isna().sum() counts them", "mean() skips them quietly"])
add("table", ["There are two main ways to handle missing values.",
 "Dropping removes the rows with gaps. It's simple and honest, but you lose data, and if the gaps aren't random, you can bias your results.",
 "Filling replaces each gap with a value, usually the median of the column. You keep every row, but the filled values are guesses.",
 "A good rule of thumb: drop when there are very few gaps, or when the column is essential, and fill when gaps are common in a less important column."],
 ch="Drop or fill?", head="Drop or fill?", cols=["Method", "Code", "Trade-off"], widths=[2.2, 5.0, 5.0],
 rows=[["Drop", "dropna(subset=[col])", "Lose rows"], ["Fill", "fillna(median)", "Values are guesses"], ["Flag", "isna() as a column", "Keeps the info"]])
add("bullets", ["Before you drop or fill, ask why the values are missing. The reason changes the right choice.",
 "Sometimes gaps are random, like a G P S that fails now and then. Dropping or filling those does little harm.",
 "But sometimes gaps follow a pattern. If a fitness survey has missing weights mostly from heavier people, dropping them makes everyone look lighter than they are.",
 "So always look at the rows with gaps, and check whether they have something in common, before you decide."],
 ch="Why is it missing?", head="Why is it missing?",
 items=["Random gaps: little harm", "Patterned gaps: bias", "Example: missing weights", "Look before you decide"])
worked(1, "the missing distances", "Count the gaps in each column, then\ncompare dropping and filling the\nmissing km values.", "count, then choose",
 ["Let's work through an example. First we'll count the gaps, then we'll try both ways of handling them.",
  "We'll compare how many rows each method leaves."])
code("Counting gaps", ["Is N A, then sum, for every column.",
 "I D, station and rider have no gaps.",
 "Mins has four missing values. Those were cells marked N slash A in the file, which read C S V turned into N a N.",
 "And km has ten missing values. That's less than two percent of the rows."],
 ["# raw loaded as before"] + MISS, ["id          0", "station     0", "rider       0", "mins        4", "km         10"],
 [{"hl": [1]}, {"out": 3}, {"out": 4}, {"out": 5}], ch="Counting gaps", pre=L)
code("Filling or dropping", ["First, filling. Fillna replaces every missing km with the median distance.",
 "The median is two point nine nine five kilometres, and after filling, there are zero gaps left.",
 "Second, dropping. Dropna with subset km removes only the rows where km is missing.",
 "Six hundred and six rows become five hundred and ninety six. We lost ten rows, but every distance left is real."],
 ["# raw loaded as before"] + FILL, ["median km: 2.995", "0", "606 -> 596"],
 [{"hl": [1]}, {"hl": [2, 3], "out": 2}, {"hl": [4]}, {"hl": [5], "out": 3}], ch="Filling or dropping", pre=L)
code("Which rows are missing?", ["Before choosing, it's worth looking at the rows with gaps. Here we keep the rows where mins is missing.",
 "We show four columns, without the index.",
 "Four trips, from three different stations, by both kinds of rider. They all have a distance, but no time.",
 "Nothing links them together, so the gaps look random. Random gaps are the safest kind to drop, because dropping them doesn't push the results in one direction."],
 ["# raw loaded as before"] + GAPM, [' id    station  rider   km', ' 38 Station Sq member 3.68', ' 70  Park Gate member 2.35', '193 River Walk member 5.14', '393 Station Sq casual 3.20'],
 [{"hl": [1]}, {"hl": [2, 3]}, {"out": 5}, {"out": 5}], ch="Which rows are missing?", pre=L)
add("table", ["Step by step.", "We found four missing minutes and ten missing distances.",
 "Filling kept all the rows, using the median distance of about three kilometres.",
 "Dropping kept only real values, but lost ten rows. For our cleaning function, we'll fill the distances, because ten guesses out of six hundred won't change much, and we'll drop trips with no time at all, because time is what we want to study."],
 ch="Step by step", head="Step by step: missing values", cols=["Step", "Result"], widths=[4.4, 7.8],
 rows=[["isna().sum()", "mins 4, km 10"], ["fillna(median)", "0 gaps, all rows kept"], ["dropna(subset)", "606 -> 596 rows"], ["Decision", "Fill km, drop missing mins"]])
tips(["Result: 14 gaps found and handled", "Tip: the median resists extremes", "Tip: write down every choice"],
 ["The result: fourteen gaps found, and a clear plan for each column.",
  "A tip. Fill with the median rather than the mean. The median isn't dragged around by a few extreme values.",
  "Another tip. Write down every cleaning choice you make. Someone reading your results needs to know which values were guesses."])
mistakes(["Filling with zero", "Dropping every row with any gap", "Never checking for gaps"],
 ["Three mistakes to avoid.", "First, filling gaps with zero. A trip of zero kilometres is a real claim, and it drags every average down.",
  "Second, calling dropna on the whole table without a subset, which can throw away rows that only miss an unimportant column.",
  "Third, never checking for gaps at all, and trusting summaries that quietly skipped them."])
practice("Write one line that fills the missing\nmins with the median of mins.",
 "raw['mins'].fillna(raw['mins'].median())",
 ["Your turn.", "Imagine mins were already numbers. Write one line that fills its missing values with its median.", "Pause and think.",
  "raw mins dot fillna, with raw mins dot median inside the brackets.", "Same pattern as km, just a different column."], a_at=3)

# ---------------- Lesson 2
section(2, "Inconsistent Text", "typos, capitals and spaces",
 ["Lesson 2. Inconsistent text.", "To a computer, Station Sq and station sq are completely different values. Let's make them match."], "Lesson 2: Inconsistent text")
add("bullets", ["Text columns go wrong in a few predictable ways.",
 "Capital letters differ, like park gate and Park Gate. Stray spaces creep in at the start or end, which you can't even see.",
 "And people use abbreviations or typos, like Stn Sq for Station Square, or Riverwalk as one word.",
 "Each variant becomes its own category, so counts and groups get split into pieces."],
 ch="How text goes wrong", head="How text goes wrong",
 items=["Different capitals", "Invisible spaces", "Abbreviations and typos", "Groups split into pieces"])
add("table", ["Pandas has string methods for this, reached through dot s t r.",
 "Strip removes spaces from the start and end of every value.",
 "Lower and title change the capitals. Title gives each word a capital first letter, which suits names like Park Gate.",
 "And replace, with a dictionary, swaps whole values that are spelled differently, like Stn Sq to Station Sq."],
 ch="String tools", head="String tools in pandas", cols=["Code", "Does"], widths=[5.6, 6.6],
 rows=[[".str.strip()", "Remove outer spaces"], [".str.lower()", "all lower case"], [".str.title()", "Each Word Capitalised"], [".replace({old: new})", "Swap whole values"]])
add("bullets", ["Once you've fixed a text column, how do you know it stays fixed?",
 "Keep a reference list of the allowed values, like the four real station names.",
 "Isin checks each value against that list, giving true or false. Any false is a name that still needs fixing.",
 "This turns a one-off clean into a check you can run on every new file, and it catches new typos the moment they appear."],
 ch="A reference list", head="Check against a reference list",
 items=["Keep a list of allowed values", "isin() checks each value", "False means: fix me", "Catches new typos"])
worked(2, "the station names", "Count the station names, then fix the\ncapitals, spaces and spellings so there\nare exactly four stations.", "count, fix, count again",
 ["Let's work through an example. The company has four stations. Let's see how many the file thinks it has.",
  "Then we'll fix them, and count again to check."])
code("Counting stations", ["N unique counts the different station names.",
 "Sixteen. But there are only four stations.",
 "Value counts shows the problem. The four real names have well over a hundred trips each.",
 "Then come the one-offs: park gate in lower case, station sq, Riverwalk as one word. There's even a second Station Sq with a space at the end, which looks identical on screen."],
 ["# raw loaded as before"] + STN, ["16", "station", "Station Sq    163", "Park Gate     150", "River Walk    145", "Old Town      136", "park gate       1", "station sq      1", "Station sq      1", "Riverwalk       1"],
 [{"hl": [1]}, {"out": 1}, {"hl": [2, 3], "out": 6}, {"out": 10}], ch="Counting stations", pre=L, maxh=6.2)
code("Fixing the names", ["First, strip removes the outer spaces, and title fixes the capitals. Both run on every value at once.",
 "That leaves two spellings that are genuinely different words. Fix is a dictionary that maps each one to the right name.",
 "Replace applies the dictionary.",
 "Count again: exactly four stations, and Station Square now has one hundred and sixty eight trips instead of one hundred and sixty three."],
 ["# raw loaded as before"] + FIXSTN, ["station", "Station Sq    168", "Park Gate     152", "River Walk    148", "Old Town      138"],
 [{"hl": [1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [5], "out": 5}], ch="Fixing the names", pre=L)
add("table", ["Step by step.", "We started with sixteen station names for four real stations.",
 "Strip and title fixed the spaces and capitals, which covered most of the variants.",
 "Replace with a dictionary fixed the two real misspellings. And counting again proved that the fix worked: four stations, with every trip counted in the right place."],
 ch="Step by step", head="Step by step: fixing text", cols=["Step", "Station names"], widths=[5.4, 6.8],
 rows=[["Raw", "16"], ["strip + title", "6"], ["replace(FIX)", "4"], ["Check", "value_counts again"]])
tips(["Result: 16 names became 4", "Tip: value_counts finds variants", "Tip: always count again"],
 ["The result: sixteen names became four, and every trip is counted at the right station.",
  "A tip. Value counts is your best tool for spotting text problems, because the rare variants sink to the bottom of the list.",
  "Another tip. Always count again after a fix. It's the only way to prove the fix did what you meant."])
mistakes(["Fixing values one at a time", "Forgetting hidden spaces", "Over-merging names"],
 ["Three mistakes to avoid.", "First, fixing values one by one by hand. Use string methods that fix every row at once.",
  "Second, forgetting about hidden spaces. Always strip text columns first.",
  "Third, merging names that are really different. Check with someone who knows the data before you decide two names are the same thing."])
practice("A column has 'Member', 'member ' and\n'MEMBER'. Which two string methods make\nthem all 'member'?",
 ".str.strip().str.lower()",
 ["Your turn.", "A column holds capital Member, member with a trailing space, and member in capitals. Which two string methods make them all match?", "Pause and think.",
  "Strip, then lower.", "Strip removes the space, and lower fixes the capitals."], a_at=3)

# ---------------- Lesson 3
section(3, "Mixed Units and Types", "turning text into numbers",
 ["Lesson 3. Mixed units and types.", "Remember that the mins column was stored as text. Let's find out why, and turn it into real numbers."], "Lesson 3: Mixed units and types")
add("bullets", ["Pandas gives each column one type. If even one value in a column of numbers can't be read as a number, the whole column becomes text.",
 "Then maths fails or gives nonsense, because you can't average words.",
 "Units cause a similar problem. If one system records minutes and another records seconds, a single column can mix both, and nothing warns you.",
 "The fix has two parts: find the values that don't fit, then convert each kind into the right number."],
 ch="One bad value", head="One bad value spoils a column",
 items=["One type per column", "One word makes it text", "Mixed units hide silently", "Find, then convert"])
add("table", ["Here are the tools for this lesson.",
 "To numeric converts text to numbers. With errors equals coerce, anything it can't convert becomes N a N, instead of crashing.",
 "Str dot match tests each value against a pattern, so you can find the values that aren't plain numbers.",
 "And apply runs your own function on every value, for conversions that need a little logic, like turning seconds into minutes."],
 ch="Conversion tools", head="Conversion tools", cols=["Code", "Does"], widths=[6.4, 5.8],
 rows=[["pd.to_numeric(s, errors='coerce')", "Text to numbers, bad to NaN"], [".str.match(pattern)", "Find odd values"], [".apply(func)", "Your function, every value"]])
add("bullets", ["Dates are another column that often arrives as text.",
 "One system writes the fifth of July as zero five slash zero seven, another writes July fifth, and a third uses year, month, day.",
 "Pandas to datetime converts text into real dates, and the format option tells it exactly which pattern to expect, so it never guesses the day and month the wrong way round.",
 "Just like to numeric, it accepts errors equals coerce, so dates it can't read become a missing value you can count and check."],
 ch="Dates as text", head="Dates stored as text",
 items=["Many date formats", "pd.to_datetime() converts", "format= stops wrong guesses", "errors='coerce' for bad dates"])
worked(3, "the mixed-up minutes", "Find the values in mins that aren't\nplain numbers, then convert every value\nto minutes.", "find, then convert",
 ["Let's work through an example. First we'll find the odd values, then we'll write a small function to convert them all.",
  "Then describe will show us what's left."])
code("Finding odd values", ["The pattern means: only digits and dots, from start to end. The tilde means not, so odd keeps the values that don't match.",
 "Value counts on the odd ones.",
 "Minus five appears three times. That's a number, but a negative trip length is impossible. We'll deal with it in Lesson 4.",
 "And eight values end with a letter s. Five hundred and sixteen s, three thousand five hundred and eighty eight s. These trips were recorded in seconds."],
 ["# raw loaded as before"] + BADM, ["mins", "-5       3", "516s     1", "438s     1", "816s     1", "3588s    1", "1008s    1", "360s     1", "846s     1", "972s     1"],
 [{"hl": [1, 2]}, {"hl": [3]}, {"out": 2}, {"out": 10}], ch="Finding odd values", pre=L, maxh=6.2)
code("What coerce would do", ["Why not just use to numeric with coerce on the whole column? Let's see what happens.",
 "Twelve values can't be read, so they'd all become N a N.",
 "The list shows why. Some are the real gaps, but others are the trips in seconds, like five hundred and sixteen s.",
 "Coerce alone would throw away eight real trips. That's why we look at the odd values first, and write a function that rescues the ones we can."],
 ["# raw loaded as before"] + COER, ['unreadable: 12', "['516s', nan, nan, nan, '438s', '816s']"],
 [{"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 3}, {"out": 3}], ch="What coerce would do", pre=L)
code("Converting to minutes", ["To mins takes one value and turns it into a string first, so every value is handled the same way.",
 "If it ends with s, it's in seconds. We cut off the s, turn the rest into a float, and divide by sixty.",
 "Otherwise, to numeric converts it, and coerce turns anything unreadable into N a N.",
 "Apply runs the function on every value. Describe shows a mean of sixty six, and a maximum of nine thousand nine hundred and ninety nine minutes, almost a week. The column is numeric now, but it isn't clean yet."],
 ["# raw loaded as before"] + FIXM, ["count     602.0", "mean       66.2", "std       703.6", "min        -5.0", "25%         9.3", "50%        13.4", "75%        19.4", "max      9999.0"],
 [{"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5]}, {"hl": [6, 7], "out": 8}], ch="Converting to minutes", pre=L, maxh=6.2)
add("table", ["Step by step.", "The pattern found eleven values that weren't plain numbers: three negative values, and eight in seconds.",
 "Our function converted the seconds, so five hundred and sixteen seconds became eight point six minutes.",
 "Now mins is a real number column. Describe immediately exposed the next problem: impossible values, like minus five and nine thousand nine hundred and ninety nine."],
 ch="Step by step", head="Step by step: converting", cols=["Step", "Result"], widths=[4.6, 7.6],
 rows=[["str.match", "11 odd values found"], ["to_mins", "Seconds to minutes"], ["apply", "Numeric column"], ["describe", "min -5, max 9999"]])
tips(["Result: mins is numeric", "Tip: coerce, then count NaN", "Tip: describe after converting"],
 ["The result: the mins column is now made of real numbers, in one unit.",
  "A tip. After using coerce, count the new N a N values. Each one is a value that couldn't be read, and you should know why.",
  "Another tip. Run describe right after a conversion. The minimum and maximum often reveal the next problem straight away."])
mistakes(["Coerce without checking", "Assuming one unit", "Converting twice"],
 ["Three mistakes to avoid.", "First, using coerce and never checking what turned into N a N. You might be throwing away good data.",
  "Second, assuming every value uses the same unit, without looking.",
  "Third, running a conversion twice by accident, for example dividing by sixty again, which turns minutes into hours."])
practice("A price column holds '12.50', '£8' and\n'9'. Why is it stored as text, and what\nwould fix '£8'?",
 "'£8' isn't a number.\nRemove the £ with .str.replace('£', '')",
 ["Your turn.", "A price column holds twelve fifty, eight pounds with a pound sign, and nine. Why is it stored as text, and how would you fix it?", "Pause and think.",
  "The pound sign makes one value text, so the whole column becomes text. Remove it with str dot replace, then convert with to numeric.", "One symbol spoils the column."], a_at=3)

# ---------------- Lesson 4
section(4, "Duplicates and Impossible Values", "remove what can't be real",
 ["Lesson 4. Duplicates and impossible values.", "Some rows shouldn't be there at all. Let's find the copies, and the values that can't be true."], "Lesson 4: Duplicates and impossible values")
add("bullets", ["A duplicate is a row that appears more than once. It usually comes from an export or an upload that ran twice.",
 "Duplicated marks every repeat of an earlier row, and drop duplicates removes them, keeping the first copy.",
 "Impossible values are numbers outside any sensible range, like a negative trip length, or a trip lasting a week.",
 "To find them, decide on a sensible range, then filter with between, or with greater than and less than."],
 ch="Copies and impossible values", head="Copies and impossible values",
 items=["Duplicates: repeated rows", "duplicated(), drop_duplicates()", "Impossible: outside sensible range", "between(low, high)"])
add("bullets", ["Be careful with the word impossible. A very long trip isn't necessarily wrong.",
 "A tourist might really keep a bike for three hours. That's unusual, but real, and deleting it would hide real behaviour.",
 "A trip of minus five minutes, though, can't happen, and nine thousand nine hundred and ninety nine looks like a code someone typed for unknown.",
 "So set your limits using knowledge of the real world, not just statistics. Here, the company says bikes must be returned within five hours."],
 ch="Unusual or impossible?", head="Unusual or impossible?",
 items=["Unusual can still be real", "3-hour tourist trips: keep", "-5 and 9999: impossible", "Use real-world limits"])
add("table", ["Here's a simple way to decide what to do with a strange value.",
 "If it's impossible, like a negative time, remove it, or fix it if you know the right value.",
 "If it's possible but unusual, like a three hour trip, keep it, but check that it doesn't dominate your results.",
 "And if it looks like a code, like nine nine nine nine or minus one, find out what the code means before you decide. Often it simply means unknown, so it should become a missing value."],
 ch="Deciding about values", head="Strange value? Decide", cols=["Kind", "Example", "Action"], widths=[3.0, 4.0, 5.2],
 rows=[["Impossible", "-5 minutes", "Remove or fix"], ["Unusual", "180 minutes", "Keep, check impact"], ["A code", "9999, -1", "Ask, then treat as missing"]])
add("bullets", ["Duplicates aren't always exact copies. That makes them harder to spot.",
 "The same trip might be recorded twice with a slightly different time stamp, or once with the station name spelled differently.",
 "That's why it helps to clean text before removing duplicates in real projects, and to check a unique column, like an I D, when one exists.",
 "If there's no I D, decide which columns together identify a row, and use duplicated with a subset of just those columns."],
 ch="Near duplicates", head="Not every copy is exact",
 items=["Slightly different times", "Different spellings", "Check a unique ID", "duplicated(subset=[...])"])
worked(4, "copies and bad trips", "Count the duplicate rows and remove\nthem, then find trips shorter than 1\nminute or longer than 300 minutes.", "count, check, remove",
 ["Let's work through an example. Remember that the file had six hundred and six rows, but only six hundred trips.",
  "Let's find out why, and then find the impossible trip lengths."])
code("Duplicate rows", ["Duplicated, then sum, counts the rows that exactly repeat an earlier row. There are six.",
 "We also check the I D column on its own. Six repeated I Ds, so the same six trips appear twice.",
 "Drop duplicates removes the repeats.",
 "And the shape is now six hundred rows, exactly the number of trips the company expected."],
 ["# raw loaded as before"] + DUP, ["6", "6", "(600, 5)"],
 [{"hl": [1], "out": 1}, {"hl": [2], "out": 2}, {"hl": [3]}, {"hl": [4], "out": 3}], ch="Duplicate rows", pre=L)
code("Impossible trips", ["Using the minutes we converted in Lesson 3, bad is true for any trip under one minute or over three hundred minutes.",
 "Six trips are impossible.",
 "And the unique bad values are exactly the two we suspected: minus five, and nine thousand nine hundred and ninety nine.",
 "Three of each. These look like placeholder codes from the system, not real trips, so we'll remove them."],
 ["# m converted as before"] + RANGE, ["impossible: 6", "[-5.0, 9999.0]"],
 [{"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"out": 2}], ch="Impossible trips", pre=L + FIXM[:6])
add("table", ["Step by step.", "Six exact duplicate rows were removed, leaving the six hundred real trips.",
 "Six impossible trip lengths were found, three at minus five and three at nine thousand nine hundred and ninety nine.",
 "Both problems were invisible in the first rows of the file. They only showed up because we counted and checked ranges."],
 ch="Step by step", head="Step by step: copies and limits", cols=["Check", "Found"], widths=[5.0, 7.2],
 rows=[["duplicated()", "6 repeated rows"], ["drop_duplicates()", "606 -> 600 rows"], ["Range 1 to 300", "6 impossible trips"], ["Values", "-5 and 9999"]])
tips(["Result: 6 copies, 6 impossible trips", "Tip: compare with known totals", "Tip: ask about strange codes"],
 ["The result: six copies and six impossible trips, ready to remove.",
  "A tip. Compare your row count with any total you know, like the six hundred trips the company reported. A mismatch is a clue.",
  "Another tip. When you see a strange number like nine nine nine nine, ask the people who collect the data. It's often a code with a meaning."])
mistakes(["Deleting all outliers", "Dropping rows that only look alike", "Cleaning before copying"],
 ["Three mistakes to avoid.", "First, deleting every unusual value. Only remove values that are truly impossible.",
  "Second, dropping rows that only look alike. Two different riders can take the same trip, so check an I D, not just a few columns.",
  "Third, cleaning the raw table in place, so you can never go back and check what you changed."])
practice("A ages column has values from -1 to\n250. What range would you keep for\nadult learners?",
 "Something like 16 to 100:\nages.between(16, 100)",
 ["Your turn.", "An ages column for adult learners has values from minus one to two hundred and fifty. What range would you keep?", "Pause and think.",
  "Something like sixteen to one hundred, using between sixteen and one hundred.", "Real-world limits, not just statistics."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "one cleaning function",
 ["Now, let's put the whole unit together.", "We'll build one function that cleans the raw file from start to finish, and compare the results before and after."], "The whole unit: one cleaning function")
add("bullets", ["Why put the cleaning into a function, instead of running the steps one by one?",
 "Because data keeps arriving. Next month, the company will send a new file, with new typos and new gaps.",
 "A function runs every step in the same order, every time, with one line of code.",
 "It also documents your choices. Anyone can read the function and see exactly how the data was cleaned."],
 ch="Why a function?", head="Why a cleaning function?",
 items=["New files keep arriving", "Same steps, same order", "One line to run", "Documents your choices"])
add("table", ["Here's the plan, in order.",
 "Drop duplicates first, so we don't clean the same row twice. Then fix the station names with strip, title and the dictionary.",
 "Convert the minutes with our function, and keep only trips between one and three hundred minutes. That also removes the trips with no time.",
 "Finally, fill the missing distances with the median. The order matters: we fill last, so the median comes from clean data only."],
 ch="The plan", head="The cleaning plan", cols=["Step", "Problem fixed"], widths=[5.6, 6.6],
 rows=[["1 drop_duplicates", "Repeated rows"], ["2 strip, title, replace", "Station names"], ["3 to_mins, between", "Units, impossible, missing"], ["4 fillna(median)", "Missing km"]])
code("The cleaning function", ["Clean takes the raw table. Drop duplicates, then copy, so we never change the raw data itself.",
 "Fix the station names, exactly as in Lesson 2.",
 "Convert the minutes, and keep only the trips between one and three hundred minutes. Between gives false for missing values, so trips with no time are dropped too.",
 "Then fill the missing distances, and return the clean table.",
 "Six hundred and six rows became five hundred and ninety: six copies, six impossible trips and four with no time removed. And zero missing values remain anywhere."],
 ["# FIX and to_mins as before"] + CLEAN, ["(606, 5) -> (590, 5)", "0"],
 [{"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6, 7]}, {"hl": [8, 9]}, {"hl": [10, 11, 12], "out": 2}], ch="The cleaning function", pre=L + DEFS, maxh=6.2)
add("chart", ["Here's the difference cleaning made to the average trip.",
 "Before cleaning, the mean was sixty six point eight minutes, dragged up by those nine thousand nine hundred and ninety nine codes.",
 "After cleaning, it's sixteen point five minutes, which matches what we know about city bike trips.",
 "Six bad values out of six hundred were enough to make the average four times too big."],
 ch="Before and after", head="Mean trip length (minutes)", chart="bar", xr=[0, 3, 1], yr=[0, 80, 10],
 cats=["Messy", "Clean"], series=[dict(y=MEANS, fmt="{:.1f}")], vals=True, xl=6.0, x=-2.4,
 steps=[{}, {"series": [0], "hl": [0], "note": "9999 codes inflate it"}, {"note": "Clean: 16.5 minutes"}, {"note": "4x too big"}])
add("chart", ["The damage was even worse for one group. Here's the average trip for members.",
 "In the messy data, members seemed to ride for eighty two minutes on average. All three nine nine nine nine codes happened to be on member trips.",
 "After cleaning, members ride for about twelve minutes, just like the commuters we met in Unit 2.",
 "If a company had used the messy number, it might have designed the wrong prices for its most important customers."],
 ch="Members before and after", head="Members: mean trip (minutes)", chart="bar", xr=[0, 3, 1], yr=[0, 90, 10],
 cats=["Messy", "Clean"], series=[dict(y=MEMB, fmt="{:.1f}")], vals=True, xl=6.0, x=-2.4,
 steps=[{}, {"series": [0], "hl": [0], "note": "Messy: 82 minutes"}, {"note": "Clean: 11.9 minutes"}, {"note": "Wrong prices risk"}])
add("bullets", ["Here's something interesting. The median trip length was thirteen point four minutes, both before and after cleaning.",
 "The median only looks at the middle of the data, so a handful of extreme values at the ends can't move it.",
 "That's why the median is often a safer first summary of messy data. It gives you a sensible number even before the data is clean.",
 "But it isn't a replacement for cleaning. The median can't fix wrong station names, duplicates, or values in the wrong unit."],
 ch="The median held steady", head="The median held steady",
 items=["Median: 13.4 before and after", "Extremes can't move it", "Safer first summary", "Still clean the data"])
add("table", ["Let's record what the function did, as a cleaning log.",
 "Six duplicate rows removed, and sixteen station names reduced to four.",
 "Eight values converted from seconds, and ten trips removed: six impossible, and four with no time.",
 "And ten missing distances filled with the median. A log like this belongs with every cleaned dataset, so anyone can check your work."],
 ch="The cleaning log", head="Cleaning log", cols=["Problem", "Action", "Rows"], widths=[4.4, 5.0, 2.8],
 rows=[["Duplicates", "Removed", "6"], ["Station names", "16 -> 4", "12"], ["Seconds", "Converted", "8"], ["Impossible or no time", "Removed", "10"], ["Missing km", "Filled (median)", "10"]])
add("bullets", ["How could you take this further?",
 "Add a flag column that marks the filled distances, so a model can tell guesses from real values.",
 "Make the function check its own results, for example raising an error if more than four stations remain.",
 "And save the clean table to a new file, keeping the raw file untouched. In Unit 4, you'll take this clean data and learn to make charts that tell the truth."],
 ch="Going further", head="Going further",
 items=["Flag filled values", "Check results automatically", "Save to a new file", "Next: honest charts"])
add("bullets", ["How much cleaning is enough? It depends on the question you're answering.",
 "For a quick count of trips per station, fixing the names may be all you need. For a model that predicts trip length, every value in mins matters.",
 "Perfect data doesn't exist, so aim for data that's good enough for your question, and say clearly what you fixed and what you didn't.",
 "And never edit the raw file itself. Keep it untouched, so you can always run your cleaning again, or check a choice you made months ago."],
 ch="Enough cleaning", head="How much cleaning is enough?",
 items=["Depends on the question", "Models need more care", "Good enough, and say so", "Never edit the raw file"])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Count missing values with is N A, then drop or fill them, usually with the median.",
 "Fix text with strip, lower or title, and a replace dictionary for misspellings.",
 "Turn mixed text and units into numbers with to numeric, and your own function with apply.",
 "Remove duplicates, and values outside real-world limits.",
 "And put every step in one cleaning function, with a log of what changed."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["Missing: drop or fill", "Text: strip, title, replace", "Units: to_numeric, apply", "Duplicates and limits", "One function, one log"])
practice("A new file has 'Old town ' and a trip\nof 0 minutes. Which steps in clean()\nhandle them?",
 "strip + title fixes the name;\nbetween(1, 300) removes the 0.",
 ["One last question.", "Next month's file has Old town with a trailing space, and a trip of zero minutes. Which steps in our cleaning function handle them?", "Pause and think.",
  "Strip and title fix the station name, and between one and three hundred removes the zero minute trip.", "The function handles new files automatically."], a_at=3)
add("outro", ["That's Unit 3. You can now find and handle missing values, fix messy text, convert mixed units, and remove duplicates and impossible values.",
 "Try it yourself: add a check to the cleaning function that warns you if any station name isn't one of the four real ones.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 4, charts that tell the truth, and how charts can mislead. See you there."], next="Next: Unit 4, Charts That Tell the Truth")

load_api(S, META["slug"])
if __name__ == "__main__": main(S, META)
