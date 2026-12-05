from ds_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, main, run
META = dict(
 slug="ds_u7", course=COURSE, unit_no=7, unit=UNITS[6],
 units=UNITS,
 title="Prepare Data for Machine Learning (and Avoid Data Leakage) | Data Science for AI Unit 7",
 summary="A model predicts which bike-share members will quit with 99 percent accuracy, until we find the column that gave the answer away. Without it, the honest accuracy is 77 percent. In this unit you learn to prepare data for a machine learning model with pandas and scikit-learn. You separate features from the target, split data into training and test sets, turn categories into numbers with one-hot encoding, scale numeric features with StandardScaler, and find and prevent data leakage. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a complete scikit-learn pipeline, checked with cross-validation and a final test, that predicts which members are at risk of quitting. Every program shown was run, and the output on screen is real.",
 prev="Data Science for AI, Unit 6: Correlation vs Causation", next="Data Science for AI, Unit 8: A Complete Data Science Project",
 tags="data preparation machine learning, data leakage, train test split, one hot encoding pandas, get_dummies, StandardScaler, feature scaling, scikit-learn pipeline, ColumnTransformer, cross validation, data science for beginners, Sigma AI Academy",
 hashtags="#MachineLearning #DataScience #Python",
 thumb=("DATA SCIENCE  ·  UNIT 7", "DATA LEAKS", "INTO MODELS", "prepare data the right way"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); k.setdefault("stack", True); _code(*a, **k)
MAKE = ["import numpy as np, pandas as pd",
 "rng = np.random.default_rng(7)",
 "n = 1200",
 "months = rng.integers(1, 49, n)",
 "rides = rng.gamma(2.0, 6.0, n).round()",
 "plan = rng.choice(['monthly', 'annual'], n, p=[0.6, 0.4])",
 "city = rng.choice(['North', 'South', 'East'], n)",
 "complaints = rng.poisson(0.6, n)",
 "z = 0.6 - 0.09 * months - 0.12 * rides + 2.2 * (plan == 'monthly') + 1.0 * complaints + 0.8 * (city == 'East')",
 "quit = rng.random(n) < 1 / (1 + np.exp(-z))",
 "refund = quit & (rng.random(n) < 0.97)",
 "members = pd.DataFrame({'months': months, 'rides': rides, 'plan': plan, 'city': city, 'complaints': complaints, 'refund': refund.astype(int), 'quit': quit.astype(int)})"]
TESTFN = ["from sklearn.model_selection import (",
 "    train_test_split)",
 "from sklearn.tree import (",
 "    DecisionTreeClassifier)",
 "y = members.quit",
 "def test_model(X):",
 "    parts = train_test_split(X, y,",
 "        test_size=0.25, random_state=0,",
 "        stratify=y)",
 "    Xtr, Xte, ytr, yte = parts",
 "    tree = DecisionTreeClassifier(",
 "        max_depth=4, random_state=0)",
 "    tree.fit(Xtr, ytr)",
 "    return tree.score(Xte, yte)"]
HOOK = ["X = members.drop(columns='quit')",
 "X = pd.get_dummies(X)",
 'print("accuracy:", round(test_model(X), 3))',
 "X2 = X.drop(columns='refund')",
 "acc = test_model(X2)",
 'print("without refund:", round(acc, 3))']
LOOK = ["print(members.shape)",
 "print(members.head(3).T.to_string())",
 "q = members.quit.mean()",
 'print("quit rate:", round(q, 3))']
FEAT = ["y = members.quit",
 "X = members.drop(columns=['quit', 'refund'])",
 "print(X.shape, y.shape)",
 "print(list(X.columns))"]
SPLIT = ["from sklearn.model_selection import (",
 "    train_test_split)",
 "Xtr, Xte, ytr, yte = train_test_split(",
 "    X, y, test_size=0.25,",
 "    random_state=0, stratify=y)",
 "print(len(Xtr), len(Xte))",
 "print(round(ytr.mean(), 3),",
 "      round(yte.mean(), 3))"]
BASE = ["base = (yte == 0).mean()",
 'print("always say stays:", round(base, 3))']
CATS = ["print(X.plan.unique().tolist())",
 "print(X.city.unique().tolist())",
 "d = pd.get_dummies(X[['plan', 'city']])",
 "print(d.head(3).astype(int).T.to_string())"]
DROPF = ["d = pd.get_dummies(X[['plan', 'city']],",
 "                   drop_first=True)",
 "print(list(d.columns))"]
RANGES = ["Xd = pd.get_dummies(X).astype(float)",
 "r = Xd.agg(['min', 'max']).T",
 "print(r.to_string())"]
KNN = ["from sklearn.neighbors import (",
 "    KNeighborsClassifier)",
 "Xtr, Xte, ytr, yte = train_test_split(",
 "    Xd, y, test_size=0.25,",
 "    random_state=0, stratify=y)",
 "knn = KNeighborsClassifier(15)",
 "knn.fit(Xtr, ytr)",
 'print("raw:", round(knn.score(Xte, yte), 3))']
SCALE = ["from sklearn.preprocessing import (",
 "    StandardScaler)",
 "sc = StandardScaler().fit(Xtr)",
 "knn.fit(sc.transform(Xtr), ytr)",
 "acc = knn.score(sc.transform(Xte), yte)",
 'print("scaled:", round(acc, 3))',
 "t = pd.DataFrame(sc.transform(Xte),",
 "                 columns=Xd.columns)",
 "print(t[['months', 'rides']].mean().round(2)",
 "      .to_string())"]
LEAKC = ["Xl = members.drop(columns='quit')",
 "Xl = pd.get_dummies(Xl).astype(float)",
 "c = Xl.corrwith(members.quit)",
 "print(c.abs().sort_values(ascending=False)",
 "      .round(2).to_string())"]
DUPS = ["both = pd.merge(Xtr.assign(t=1), Xte,",
 "                 how='inner')",
 'print("rows in both:", len(both))']
PIPE = ["from sklearn.compose import (",
 "    ColumnTransformer)",
 "from sklearn.preprocessing import (",
 "    OneHotEncoder, StandardScaler)",
 "from sklearn.pipeline import make_pipeline",
 "from sklearn.linear_model import (",
 "    LogisticRegression)",
 "prep = ColumnTransformer([",
 "    ('num', StandardScaler(),",
 "     ['months', 'rides', 'complaints']),",
 "    ('cat', OneHotEncoder(),",
 "     ['plan', 'city'])])",
 "model = make_pipeline(prep,",
 "    LogisticRegression(max_iter=1000))"]
CV = ["from sklearn.model_selection import (",
 "    cross_val_score)",
 "Xtr, Xte, ytr, yte = train_test_split(",
 "    X, y, test_size=0.25,",
 "    random_state=0, stratify=y)",
 "cv = cross_val_score(model, Xtr, ytr, cv=5)",
 "print(cv.round(3).tolist())",
 'print("mean:", round(cv.mean(), 3))']
FINAL = ["model.fit(Xtr, ytr)",
 "acc = model.score(Xte, yte)",
 'print("test:", round(acc, 3))',
 "new = pd.DataFrame([",
 "  {'months': 6, 'rides': 6,",
 "   'plan': 'monthly', 'city': 'North',",
 "   'complaints': 1},",
 "  {'months': 30, 'rides': 15,",
 "   'plan': 'annual', 'city': 'North',",
 "   'complaints': 0}])",
 "p = model.predict_proba(new)[:, 1]",
 'print("risk of quitting:", p.round(2))']
L = MAKE
LX = MAKE + FEAT[:2]

# ---------------- Hook + intro
code("A 99% model?", ["A bike-share company wants to know which members are about to quit. Here's a model trained on twelve hundred members.",
 "We give it every column except the answer, and test it on members it has never seen.",
 "Ninety nine percent accuracy. Almost perfect. Time to celebrate?",
 "Not yet. One column is called refund. Members get a refund after they quit. So the model was reading the answer, not predicting it. Without that column: seventy seven point three percent.",
 "That's called data leakage, and it ruins real projects. In this video, you'll learn to prepare data for a model the right way."],
 ["# test_model() built in Lesson 1"] + HOOK, ["accuracy: 0.99", "without refund: 0.773"],
 [{}, {"hl": [1, 2]}, {"hl": [3], "out": 1}, {"hl": [4, 5, 6], "out": 2}, {"out": 2}], ch="A 99% model?", pre=L + TESTFN)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Data Science for AI, Unit 7: preparing data for a model.",
 "First, you'll separate the features from the target, and split the data into a training set and a test set.",
 "Then you'll turn categories, like plan and city, into numbers a model can use.",
 "Next, you'll scale numeric features, so that no column dominates just because of its units.",
 "And finally, you'll learn to find and prevent data leakage, before putting everything into one scikit-learn pipeline.",
 "After each lesson, we work through an example together, step by step, with real code and real output."],
 ch="Introduction", course=COURSE, unit="Unit 7: Preparing Data for a Model",
 topics=["1  Features, target and splits", "2  Encoding categories", "3  Scaling numbers", "4  Data leakage"], at=[2, 3, 4, 5])
add("bullets", ["Where does this unit fit in a machine learning project?",
 "Before this point, you've loaded, explored and cleaned your data, and you understand it. After this point, you train and test a model.",
 "This step turns a clean table into exactly what a model needs: numbers only, in sensible ranges, with a fair test waiting at the end.",
 "Mistakes here are dangerous because they don't cause errors. The code runs, the scores look great, and the model fails in the real world."],
 ch="Where this fits", head="Where this step fits",
 items=["After cleaning and exploring", "Before training", "Numbers, ranges, a fair test", "Mistakes don't cause errors"])

# ---------------- Lesson 1
section(1, "Features, Target and Splits", "what the model learns from",
 ["Lesson 1. Features, target and splits.", "Every supervised model needs two things: inputs to learn from, and the answers to learn."], "Lesson 1: Features, target and splits")
add("table", ["Here are the words you'll meet in every machine learning project.",
 "The target is the column you want to predict. Here it's quit: one if the member quit, and zero if they stayed. It's usually called y.",
 "The features are the columns the model uses to predict it, like months as a member and rides per month. Together they're called X.",
 "And the data is split into a training set, which the model learns from, and a test set, which is kept hidden until the very end."],
 ch="Key words", head="Key words", cols=["Word", "Meaning", "Name"], widths=[3.0, 6.0, 3.2],
 rows=[["Target", "What to predict", "y"], ["Features", "What to predict from", "X"], ["Training set", "Model learns from it", "Xtr, ytr"], ["Test set", "Final, fair check", "Xte, yte"]])
add("bullets", ["Why keep a test set hidden? Because a model can memorise its training data.",
 "A student who has seen the exam answers can score full marks without understanding anything. A model is the same.",
 "The test set plays the part of new members the model has never met. Its score is our best guess of how the model will do in real life.",
 "That only works if nothing from the test set leaks into training, not even small summaries like the mean of a column."],
 ch="Why a test set", head="Why a hidden test set?",
 items=["Models can memorise", "Like seeing exam answers", "Test set = new members", "Nothing may leak in"])
add("bullets", ["How big should the test set be? There's no single right answer, but a few guidelines help.",
 "Twenty to thirty percent is common for small and medium datasets like ours. With millions of rows, even one percent can be plenty.",
 "The test set must be big enough that its score is stable. With only thirty test members, a few lucky guesses could swing the score by ten points.",
 "And when data is scarce, cross-validation, which you'll see at the end of this unit, lets every row take a turn at being tested."],
 ch="How big a test set?", head="How big should the test set be?",
 items=["20-30% is common", "Big data: less is fine", "Too small: unstable score", "Scarce data: cross-validation"])
worked(1, "the members data", "Look at the members table, choose the\nfeatures and target, split the data,\nand find a baseline to beat.", "look, choose, split",
 ["Let's work through an example, with the bike-share members.",
  "We'll look at the data first, then choose, split and set a baseline."])
code("The members", ["Twelve hundred members and seven columns.",
 "Transposing with dot T turns the first three rows into columns, so the wide table fits.",
 "Months as a member, rides per month, the plan, the city, the number of complaints, the refund column, and quit, which is the target.",
 "Overall, thirty nine point eight percent of members quit."],
 ["# members loaded"] + LOOK, ["(1200, 7)", "                  0       1        2", "months           46      31       33", "rides          13.0    20.0     10.0", "plan        monthly  annual  monthly", "city           East   North    North", "complaints        0       0        0", "refund            0       0        0", "quit              0       0        0", "quit rate: 0.398"],
 [{"hl": [1], "out": 1}, {"hl": [2]}, {"out": 9}, {"hl": [3, 4], "out": 10}], ch="The members", pre=L, maxh=6.4)
code("Features and split", ["Y is the quit column. X is everything else, except quit and refund. We'll see exactly why refund must go in Lesson 4.",
 "Train test split shuffles the rows and puts twenty five percent aside for testing. Random state makes the split the same every time.",
 "Stratify equals y keeps the share of quitters the same in both parts.",
 "Nine hundred members to train on, three hundred to test. And the quit rates match: thirty nine point nine and thirty nine point seven percent."],
 ["# members loaded"] + FEAT[:2] + SPLIT, ["900 300", "0.399 0.397"],
 [{"hl": [1, 2]}, {"hl": [3, 4, 5, 6]}, {"hl": [7]}, {"hl": [8, 9, 10], "out": 2}], ch="Features and split", pre=L)
code("A baseline", ["Before training anything, we need a baseline: the score of the dumbest possible model.",
 "Here, that's a model that always says the member stays. It's right for every member who didn't quit.",
 "That scores sixty point three percent on the test set.",
 "So any real model must beat sixty percent to be useful. Our tree's seventy seven percent does, but the ninety nine percent from the hook was too good to be true."],
 ["# split as before"] + BASE, ["always say stays: 0.603"],
 [{}, {"hl": [1]}, {"hl": [2], "out": 1}, {"out": 1}], ch="A baseline", pre=L + FEAT[:2] + SPLIT[:5])
code("The test function", ["Here's the test model function from the hook. It splits the data in the same way, every time.",
 "It trains a decision tree, with a maximum depth of four, on the training part.",
 "And it returns the accuracy on the test part.",
 "With our five honest features, turned into numbers by get dummies, the tree scores seventy seven point three percent."],
 ["# members and X as before"] + TESTFN + ["acc = test_model(pd.get_dummies(X))", 'print("tree:", round(acc, 3))'], ["tree: 0.773"],
 [{"hl": [6, 7, 8, 9, 10]}, {"hl": [11, 12, 13]}, {"hl": [14]}, {"hl": [15, 16], "out": 1}], ch="The test function", pre=L + FEAT[:2], maxh=6.4)
add("table", ["Step by step.", "We chose quit as the target, and five features, leaving out refund.",
 "We split the data seventy five to twenty five, keeping the same share of quitters in both parts.",
 "And we set a baseline of sixty point three percent. A model is only useful if it beats that."],
 ch="Step by step", head="Step by step: features and splits", cols=["Step", "Result"], widths=[4.4, 7.8],
 rows=[["Target y", "quit (39.8% quit)"], ["Features X", "5 columns, no refund"], ["Split", "900 train, 300 test"], ["Baseline", "60.3%"], ["Tree", "77.3%"]])
tips(["Result: a fair test and a baseline", "Tip: always compute a baseline", "Tip: stratify for imbalanced targets"],
 ["The result: a fair test set, and a baseline score that any model has to beat.",
  "A tip. Always compute a baseline. A model with eighty percent accuracy sounds good, until you learn that always saying no scores eighty five.",
  "Another tip. Use stratify when one answer is much rarer than the other, so the test set isn't missing the rare cases."])
mistakes(["Testing on training data", "No baseline", "Peeking at the test set"],
 ["Three mistakes to avoid.", "First, scoring a model on the data it was trained on. It measures memory, not skill.",
  "Second, reporting accuracy without a baseline, so nobody knows whether it's impressive.",
  "Third, looking at the test set again and again while you improve your model. You slowly tune to it, and it stops being a fair test."])
practice("A disease affects 2% of patients. A\nmodel scores 97% accuracy. Is it good?",
 "No: always saying 'healthy'\nscores 98%.",
 ["Your turn.", "A disease affects two percent of patients. A model scores ninety seven percent accuracy. Is that good?", "Pause and think.",
  "No. A model that always says healthy would score ninety eight percent, so this model is worse than the baseline.", "Always check the baseline."], a_at=3)

# ---------------- Lesson 2
section(2, "Encoding Categories", "turning words into numbers",
 ["Lesson 2. Encoding categories.", "Models only understand numbers. So what do we do with columns like plan and city?"], "Lesson 2: Encoding categories")
add("bullets", ["The tempting idea is to number the categories: North is zero, South is one, East is two.",
 "But that tells the model that East is bigger than South, and that South sits exactly halfway between North and East. None of that is true.",
 "One-hot encoding avoids this. It makes one new column for each category, holding one if the row belongs to that category, and zero otherwise.",
 "In pandas, get dummies does it. In scikit-learn, the one hot encoder does the same thing inside a pipeline."],
 ch="Why not just number them?", head="Why one-hot encoding?",
 items=["Numbering invents an order", "East > South? Not true", "One column per category", "get_dummies, OneHotEncoder"])
add("table", ["Here are the three most common ways to encode categories, and when to use each one.",
 "One-hot encoding, for categories with no order and not too many values, like city or plan.",
 "Ordinal encoding, which numbers the categories in their real order, for things like small, medium and large, or exam grades.",
 "And for categories with thousands of values, like postcodes, you can group rare values into an other category first, or use more advanced methods."],
 ch="Encoding choices", head="Encoding choices", cols=["Method", "Use for", "Example"], widths=[3.4, 4.6, 4.2],
 rows=[["One-hot", "No order, few values", "City, plan"], ["Ordinal", "Real order", "S, M, L"], ["Group rare values", "Many values", "Postcodes"]])
worked(2, "plan and city", "Find the categories in plan and city,\nthen one-hot encode them, with and\nwithout drop_first.", "list, then encode",
 ["Let's work through an example. Two of our five features are text.",
  "We'll list their values, then encode them."])
code("One-hot encoding", ["Unique lists the different values. Plan has two: monthly and annual. City has three: East, North and South.",
 "Get dummies on those two columns creates one column per category: five new columns in total.",
 "We show the first three members, transposed again so it fits.",
 "Member zero is on a monthly plan in East, so plan monthly and city East are one, and everything else is zero. Each member has exactly one plan column and one city column switched on."],
 ["# X as before"] + CATS, ["['monthly', 'annual']", "['East', 'North', 'South']", "              0  1  2", "plan_annual   0  1  0", "plan_monthly  1  0  1", "city_East     1  0  0", "city_North    0  1  1", "city_South    0  0  0"],
 [{"hl": [1, 2], "out": 2}, {"hl": [3]}, {"hl": [4], "out": 8}, {"out": 8}], ch="One-hot encoding", pre=LX, maxh=6.2)
code("drop_first", ["Notice that plan annual and plan monthly always add up to one. If you know one, you know the other.",
 "Drop first equals true removes the first column for each category.",
 "That leaves plan monthly, city North and city South. A member with zeros in both city columns must be in East.",
 "Some models, like linear regression, work better without these repeated columns. Tree models don't mind either way."],
 ["# X as before"] + DROPF, ["['plan_monthly', 'city_North', 'city_South']"],
 [{}, {"hl": [1, 2]}, {"hl": [3], "out": 1}, {"out": 1}], ch="drop_first", pre=LX)
add("table", ["Step by step.", "Plan and city held five different text values between them.",
 "Get dummies turned them into five columns of zeros and ones, without inventing any order.",
 "And drop first removed the repeated information, leaving three columns that say exactly the same thing."],
 ch="Step by step", head="Step by step: encoding", cols=["Step", "Columns"], widths=[5.4, 6.8],
 rows=[["Text: plan, city", "2"], ["get_dummies", "5 (0 or 1)"], ["drop_first=True", "3"]])
tips(["Result: text became 0s and 1s", "Tip: one-hot for no order", "Tip: watch rare categories"],
 ["The result: the model can now use plan and city, as honest zeros and ones.",
  "A tip. Use one-hot encoding when categories have no natural order. If they do, like small, medium and large, numbering them can be fine.",
  "Another tip. Watch out for categories with thousands of values, like postcodes. One-hot encoding them creates thousands of columns."])
mistakes(["Numbering unordered categories", "New categories at test time", "Encoding the target by accident"],
 ["Three mistakes to avoid.", "First, numbering categories that have no order, which invents a false pattern.",
  "Second, forgetting that new data can contain a category the model never saw, like a new city. The one hot encoder has an option to handle that safely.",
  "Third, encoding the whole table including the target, and accidentally feeding the answer to the model as a feature."])
practice("A colour column has red, green and\nblue. How many columns does\nget_dummies create?",
 "3 columns (or 2 with\ndrop_first=True).",
 ["Your turn.", "A colour column holds red, green and blue. How many columns does get dummies create?", "Pause and think.",
  "Three: colour blue, colour green and colour red. Or two, with drop first.", "One column per category."], a_at=3)

# ---------------- Lesson 3
section(3, "Scaling Numbers", "putting features on the same scale",
 ["Lesson 3. Scaling numbers.", "Some models measure distances between rows. If one column has big numbers, it can drown out all the others."], "Lesson 3: Scaling numbers")
add("bullets", ["Imagine comparing two members. One difference is ten months. Another is one complaint.",
 "A model that measures distance, like k nearest neighbours, sees ten as much bigger than one, so months dominates, even if complaints matter more.",
 "Standard scaling fixes this. For each column, it subtracts the mean and divides by the standard deviation, so every column ends up with a mean of zero and a standard deviation of one.",
 "Distance-based models and linear models need scaling. Tree models don't, because they only ask yes or no questions about one column at a time."],
 ch="Why scale?", head="Why scale features?",
 items=["Big numbers dominate distances", "Months vs complaints", "Standard scaling: mean 0, std 1", "Trees don't need it"])
add("bullets", ["Standard scaling isn't the only option.",
 "Min max scaling squeezes every column into the range from zero to one, using the smallest and largest values. It's simple, but one extreme value can squash everything else.",
 "Robust scaling uses the median and the interquartile range from Unit 5, so outliers barely affect it.",
 "Whichever you choose, the rule never changes: learn the numbers from the training data, then apply them to everything else."],
 ch="Other scalers", head="Other ways to scale",
 items=["MinMaxScaler: 0 to 1", "Squashed by outliers", "RobustScaler: median, IQR", "Always fit on training data"])
worked(3, "a neighbours model", "Compare a k-nearest-neighbours model on\nraw and scaled features, and check that\nthe scaler only learned from training.", "raw, then scaled",
 ["Let's work through an example with k nearest neighbours, which predicts from the fifteen most similar members.",
  "First the raw numbers, then scaled ones."])
code("Feature ranges", ["We encode X and convert everything to floats, then find each column's minimum and maximum.",
 "Months runs from one to forty eight, and rides from zero to fifty six.",
 "Complaints only reaches four, and every one-hot column is just zero or one.",
 "So in a raw distance, months and rides would count up to fifty times more than plan or city, just because of their units."],
 ["# X as before"] + RANGES, ["              min   max", "months        1.0  48.0", "rides         0.0  56.0", "complaints    0.0   4.0", "plan_annual   0.0   1.0", "plan_monthly  0.0   1.0", "city_East     0.0   1.0", "city_North    0.0   1.0", "city_South    0.0   1.0"],
 [{"hl": [1, 2]}, {"out": 3}, {"out": 9}, {"out": 9}], ch="Feature ranges", pre=LX, maxh=6.4)
code("Raw neighbours", ["We split the encoded data exactly as before.",
 "K neighbours classifier with fifteen neighbours, trained on the raw numbers.",
 "Seventy one point three percent on the test set.",
 "That beats the baseline of sixty point three, but it's well below the tree's seventy seven. The neighbours are chosen mostly by months and rides."],
 ["# Xd encoded as before"] + KNN, ["raw: 0.713"],
 [{"hl": [3, 4, 5]}, {"hl": [1, 2, 6, 7]}, {"hl": [8], "out": 1}, {"out": 1}], ch="Raw neighbours", pre=LX + RANGES[:1] + SPLIT[:2])
code("Scaled neighbours", ["Standard scaler is fitted on the training set only. It learns the training means and standard deviations.",
 "Then we transform both sets with those same numbers, train again, and test. Seventy seven point three percent: six points better, from scaling alone.",
 "As a check, we look at the scaled test set. Its means are close to zero, but not exactly zero: minus zero point one and minus zero point zero six.",
 "That's correct. The scaler never saw the test set, so the test set isn't perfectly centred. If those means were exactly zero, it would be a sign that the test data had leaked into the scaler."],
 ["# split and knn as before"] + SCALE, ["scaled: 0.773", "months   -0.10", "rides    -0.06"],
 [{"hl": [1, 2, 3]}, {"hl": [4, 5, 6], "out": 1}, {"hl": [7, 8, 9, 10], "out": 3}, {"out": 3}], ch="Scaled neighbours", pre=LX + RANGES[:1] + SPLIT[:2] + KNN[:7], maxh=6.2)
add("chart", ["Here are the two neighbours models side by side, with the baseline for comparison.",
 "Always saying stays: sixty point three percent.",
 "Raw features: seventy one point three. Scaled features: seventy seven point three.",
 "Same model, same data, same neighbours setting. The only change was putting every column on the same scale."],
 ch="Raw vs scaled", head="Test accuracy (%)", chart="bar", xr=[0, 4, 1], yr=[0, 100, 20],
 cats=["Baseline", "KNN raw", "KNN scaled"], series=[dict(y=[60.3, 71.3, 77.3], fmt="{:.1f}")], vals=True, xl=7.6, x=-2.0,
 steps=[{"series": [0]}, {"hl": [0]}, {"hl": [1, 2], "note": "+6 points"}, {"note": "Only the scale changed"}])
add("table", ["Step by step.", "The raw ranges differed by a factor of up to fifty six.",
 "Scaling, fitted on training data only, raised the neighbours model from seventy one point three to seventy seven point three percent.",
 "And the slightly off-centre test means proved the scaler hadn't seen the test set."],
 ch="Step by step", head="Step by step: scaling", cols=["Step", "Result"], widths=[4.6, 7.6],
 rows=[["Ranges", "0-1 up to 1-56"], ["KNN raw", "71.3%"], ["Scaler fit on train", "Mean 0, std 1 (train)"], ["KNN scaled", "77.3%"], ["Test means", "-0.10, -0.06: no leak"]])
tips(["Result: +6 points from scaling", "Tip: fit on train, transform both", "Tip: scale for distance models"],
 ["The result: six points of accuracy, just from scaling.",
  "A tip. Always fit the scaler on the training data, then use it to transform both the training and test data.",
  "Another tip. Scale for neighbours models, linear models and neural networks. Tree models can skip it."])
mistakes(["Scaling before splitting", "Scaling the target by accident", "Refitting on the test set"],
 ["Three mistakes to avoid.", "First, scaling the whole dataset before splitting it. The test set's values then shape the scaler, which is a small leak.",
  "Second, scaling the target column along with the features, and then wondering why predictions look strange.",
  "Third, calling fit on the test set. Only ever call transform on it."])
practice("Heights in cm (150-200) and shoe sizes\n(4-12) go into a neighbours model.\nWhat should you do first?",
 "Scale both, e.g. with\nStandardScaler fitted on train.",
 ["Your turn.", "Heights in centimetres, from one hundred and fifty to two hundred, and shoe sizes, from four to twelve, go into a neighbours model. What should you do first?", "Pause and think.",
  "Scale both features, with a standard scaler fitted on the training data, so height doesn't drown out shoe size.", "Same scale, fair distances."], a_at=3)

# ---------------- Lesson 4
section(4, "Data Leakage", "when the answer sneaks in",
 ["Lesson 4. Data leakage.", "Leakage is the most dangerous mistake in machine learning, because it makes a bad model look brilliant."], "Lesson 4: Data leakage")
add("table", ["Data leakage happens when information that won't be available at prediction time sneaks into training.",
 "Target leakage: a feature that's created by the answer, like the refund that only happens after a member quits.",
 "Test leakage: the test set influences training, for example by scaling or filling gaps using the whole dataset.",
 "And time leakage: using the future to predict the past, like training on next month's data to predict this month."],
 ch="Kinds of leakage", head="Three kinds of leakage", cols=["Kind", "Example"], widths=[3.4, 8.8],
 rows=[["Target", "Refund after quitting"], ["Test", "Scaler fitted on all data"], ["Time", "Future data in training"]])
add("bullets", ["The best defence is one question, asked about every feature: would I know this value at the moment I make the prediction?",
 "For a member who is still with us, we know their months, rides, plan, city and complaints. We don't know whether they'll get a refund, because that only happens after they quit.",
 "Warning signs of leakage include an accuracy that seems too good, and a single feature that's almost perfectly linked to the target.",
 "When you see either one, stop and investigate before you celebrate."],
 ch="Spotting leakage", head="Spotting leakage",
 items=["Known at prediction time?", "Refund: only after quitting", "Too-good accuracy", "One near-perfect feature"])
add("bullets", ["Leakage isn't just a classroom problem. It happens in real projects all the time.",
 "In one well-known kind of case, medical image models learned to spot the hospital a scan came from, through tiny marks on the image, instead of the illness itself.",
 "In competitions, teams have found that row numbers or file names carried hints about the answer.",
 "In every case, the model looked brilliant in testing, and failed when it met truly new data."],
 ch="Leaks in the real world", head="Leakage in the real world",
 items=["Hospital marks on scans", "Row numbers as hints", "Brilliant in testing", "Failed on new data"])
worked(4, "the refund column", "Find the feature that leaks the answer,\nby checking how strongly each column is\nlinked to quitting.", "check every link",
 ["Let's work through an example. We'll check how strongly each column is linked to the target.",
  "A leaked column usually stands out immediately."])
code("Finding the leak", ["We encode every column except quit, including refund, and convert them to numbers.",
 "Corrwith gives the correlation of each column with quit. We take the absolute value, so strong negative links count too, and sort from strongest to weakest.",
 "Refund: zero point nine eight. Almost a perfect match with the target.",
 "The next strongest is months, at just zero point three six. A real feature is rarely that much stronger than all the others. Refund is the leak."],
 ["# members loaded"] + LEAKC, ["refund          0.98", "months          0.36", "plan_annual     0.32", "plan_monthly    0.32", "rides           0.28", "complaints      0.27", "city_North      0.10", "city_East       0.10", "city_South      0.00"],
 [{"hl": [1, 2]}, {"hl": [3, 4, 5]}, {"out": 1}, {"out": 9}], ch="Finding the leak", pre=L, maxh=6.4)
add("chart", ["Here's what leakage did to our results.",
 "With refund, the tree scored ninety nine percent. Without it, seventy seven point three. The baseline is sixty point three.",
 "The ninety nine percent model would be useless in practice. When you need to predict, before a member quits, the refund column is always zero.",
 "The honest model is less impressive on paper, but it's the only one that works on real members."],
 ch="Leaky vs honest", head="Test accuracy (%)", chart="bar", xr=[0, 4, 1], yr=[0, 100, 20],
 cats=["Baseline", "Honest", "With leak"], series=[dict(y=[60.3, 77.3, 99.0], fmt="{:.1f}")], vals=True, xl=7.6, x=-2.0,
 steps=[{"series": [0]}, {"hl": [2], "note": "99% is fake"}, {"note": "Refund is always 0 then"}, {"hl": [1], "note": "Honest: 77.3%"}])
add("table", ["Step by step.", "The correlation check made refund stand out, at zero point nine eight.",
 "Asking whether we'd know it at prediction time confirmed the leak: no, refunds come after quitting.",
 "Removing it dropped the score from ninety nine to seventy seven point three percent, which is the score we can actually trust."],
 ch="Step by step", head="Step by step: the leak", cols=["Check", "Finding"], widths=[4.6, 7.6],
 rows=[["Correlation with target", "refund 0.98, next 0.36"], ["Known in advance?", "No"], ["Remove it", "99% -> 77.3%"]])
tips(["Result: the leak found and removed", "Tip: ask 'known in advance?'", "Tip: too good is a warning"],
 ["The result: the leaked column is gone, and the score we report is honest.",
  "A tip. For every feature, ask whether you'd know it at the moment you make a prediction. If not, remove it.",
  "Another tip. Treat any score that seems too good as a bug until you've proved otherwise."])
mistakes(["Celebrating 99%", "Preparing all data together", "Random splits for time data"],
 ["Three mistakes to avoid.", "First, celebrating a near-perfect score without asking why it's so good.",
  "Second, filling gaps or scaling with the whole dataset before splitting. Prepare using the training set only.",
  "Third, splitting data that has a time order at random. For predictions about the future, train on the past and test on later data."])
practice("A model predicting hospital readmission\nuses 'days of follow-up care'. Leak or\nnot?",
 "Likely a leak: follow-up care\nhappens after the decision point.",
 ["Your turn.", "A model predicting whether a patient will be readmitted to hospital uses the number of days of follow-up care. Is that a leak?", "Pause and think.",
  "Probably. Follow-up care is decided and counted after discharge, so you wouldn't know it at the moment of prediction.", "Known in advance?"], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "a complete pipeline",
 ["Now, let's put the whole unit together.", "We'll build a scikit-learn pipeline that does every preparation step correctly, every time, and use it to find members at risk of quitting."], "The whole unit: a complete pipeline")
add("bullets", ["Why a pipeline? Because doing each step by hand invites mistakes.",
 "A pipeline joins the preparation steps and the model into one object. When you call fit, every step learns from the training data only.",
 "When you call predict or score, the same steps are applied to new data, using what was learned in training. Leakage from scaling or encoding becomes impossible.",
 "A column transformer lets different columns get different steps: scaling for numbers, and one-hot encoding for categories."],
 ch="Why a pipeline", head="Why a pipeline?",
 items=["Preparation + model in one", "fit learns from training only", "Same steps on new data", "ColumnTransformer per column"])
code("Building the pipeline", ["We import the tools: the column transformer, the one hot encoder, the standard scaler, make pipeline, and logistic regression.",
 "The column transformer scales the three number columns.",
 "And it one-hot encodes plan and city.",
 "Make pipeline joins the preparation to a logistic regression model. The two steps are listed by name: column transformer, then logistic regression."],
 ["# members, X and y as before"] + PIPE + ['print(model.steps[0][0], "->")', "print(model.steps[1][0])"], ["columntransformer ->", "logisticregression"],
 [{"hl": [1, 2, 3, 4, 5, 6]}, {"hl": [7, 8, 9]}, {"hl": [10, 11]}, {"hl": [12, 13, 14, 15], "out": 2}], ch="Building the pipeline", pre=LX, maxh=6.4)
code("Cross-validation", ["We split off the test set, exactly as before, and leave it alone.",
 "Cross val score splits the training set into five parts. It trains on four and checks on the fifth, five times, so every part gets a turn as the check.",
 "The five scores range from seventy two point eight to eighty two point two percent. That spread shows how much a single split can vary.",
 "The mean is seventy eight point six percent. That's a more reliable estimate than any one split, and we got it without touching the test set."],
 ["# model built as before"] + CV, ["[0.794, 0.822, 0.728, 0.794, 0.789]", "mean: 0.786"],
 [{"hl": [3, 4, 5]}, {"hl": [1, 2, 6]}, {"hl": [7], "out": 1}, {"hl": [8], "out": 2}], ch="Cross-validation", pre=LX + SPLIT[:2] + PIPE)
code("The final test", ["Now, once, we fit the pipeline on the whole training set, and score it on the test set: eighty one percent.",
 "Then we ask about two members. The first joined six months ago, rides six times a month, is on a monthly plan, and has made one complaint.",
 "The second has been a member for thirty months, rides fifteen times a month, and has an annual plan.",
 "The model gives the first member a ninety percent risk of quitting, and the second just three percent. The company knows exactly who to contact first."],
 ["# split and model as before"] + FINAL, ["test: 0.81", "risk of quitting: [0.9  0.03]"],
 [{"hl": [1, 2, 3], "out": 1}, {"hl": [4, 5, 6, 7]}, {"hl": [8, 9, 10]}, {"hl": [11, 12], "out": 2}], ch="The final test", pre=LX + SPLIT[:2] + PIPE + CV[2:5], maxh=6.4)
add("bullets", ["Once you're happy with the pipeline, you can save it to a file, for example with the joblib library, and load it inside an app.",
 "Because the preparation steps live inside the pipeline, the app can pass in raw member details, with text for plan and city, and get back a risk score.",
 "That's another big advantage over preparing data by hand: there's no separate scaling or encoding code that could drift out of step with the model.",
 "In real projects, you'd also keep checking the model's accuracy on new members every month, because people's behaviour changes over time."],
 ch="Using the pipeline", head="Using the pipeline in an app",
 items=["Save with joblib", "Raw details in, risk out", "No separate prep code", "Keep checking monthly"])
add("chart", ["Here's every honest model from this unit, against the baseline.",
 "The baseline scored sixty point three percent. The tree and the scaled neighbours model each scored seventy seven point three.",
 "The complete pipeline with logistic regression scored eighty one percent on the test set.",
 "And every one of these scores is honest: no refund, no scaling leaks, and a test set used only at the end."],
 ch="All the models", head="Test accuracy (%)", chart="bar", xr=[0, 5, 1], yr=[0, 100, 20],
 cats=["Baseline", "Tree", "KNN scaled", "Pipeline"], series=[dict(y=[60.3, 77.3, 77.3, 81.0], fmt="{:.1f}")], vals=True, xl=8.4, x=-1.8,
 steps=[{"series": [0]}, {"hl": [1, 2]}, {"hl": [3], "note": "Pipeline: 81%"}, {"note": "All honest"}])
add("bullets", ["Notice what the final model is good for, and what it isn't.",
 "It predicts who is likely to quit, so the company can contact those members first, with an offer or a question about their complaint.",
 "It doesn't tell us why they quit. From Unit 6, you know that a link between monthly plans and quitting isn't proof that monthly plans cause quitting.",
 "To learn what actually keeps members, the company would test its offers with a randomised experiment."],
 ch="What the model is for", head="What the model is for",
 items=["Predicts who may quit", "Contact them first", "Doesn't explain why", "Test offers with experiments"])
add("bullets", ["How could you take this further?",
 "Try other models in the same pipeline, like a random forest, and compare them with cross-validation, not the test set.",
 "Add new features that would be known in advance, like the number of rides in the last month compared with the month before.",
 "And look at the mistakes: which members did the model miss? In Unit 8, you'll put everything from this course together in one complete data science project."],
 ch="Going further", head="Going further",
 items=["Compare models with CV", "Add known-in-advance features", "Study the mistakes", "Next: a complete project"])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Separate the target from the features, split off a test set, and always compute a baseline.",
 "One-hot encode categories that have no order.",
 "Scale numeric features for distance and linear models, fitting on training data only.",
 "Ask whether each feature is known at prediction time, and distrust scores that look too good.",
 "And put it all in a pipeline, checked with cross-validation and one final test."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["Target, features, split, baseline", "One-hot encoding", "Scale on training data", "Hunt for leakage", "Pipeline + cross-validation"])
practice("A colleague scaled all the data, then\nsplit it, and got 84%. What should\nthey change?",
 "Split first, then fit the scaler\non training data (use a pipeline).",
 ["One last question.", "A colleague scaled all the data, then split it into training and test sets, and got eighty four percent. What should they change?", "Pause and think.",
  "Split first, then fit the scaler on the training data only. A pipeline does that automatically.", "Split before you prepare."], a_at=3)
add("outro", ["That's Unit 7. You can now split data fairly, set a baseline, encode categories, scale features, hunt for leakage, and build a complete pipeline.",
 "Try it yourself: add a random forest to the pipeline, and compare it with cross-validation.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 8, a complete data science project, from a raw file to a final report. See you there."], next="Next: Unit 8, A Complete Data Science Project")

load_api(S, META["slug"])
if __name__ == "__main__": main(S, META)
