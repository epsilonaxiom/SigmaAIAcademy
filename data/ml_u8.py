from ml_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="ml_u8", course=COURSE, unit_no=8, unit="A Complete Machine Learning Project", units=UNITS,
 title="Machine Learning Foundations, Unit 8: A Complete Machine Learning Project (Start to Finish)",
 summary="The final unit brings the whole course together in one project, from a table of raw data to a tested model and a report. Follow the six steps of a real machine learning project: frame the problem and look at the data, prepare it without leaking the test set (missing values, categories and scaling in one ColumnTransformer pipeline), build an honest baseline, compare several models by cross-validation, tune the best one, and test it once before explaining what it learned. The project predicts used-car prices from age, mileage, engine size and fuel type, using a simulated dataset that the program creates itself, so you can run every line at home. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with the complete program on three pages. Every program shown has been run, and its real output is on screen.",
 prev="Machine Learning Foundations, Unit 7: Nearest Neighbors and Clustering", next="Deep Learning and Neural Networks, Unit 1",
 tags="machine learning project, end to end machine learning, ColumnTransformer, sklearn pipeline, missing values, SimpleImputer, one hot encoding, baseline model, model comparison, cross validation, random forest regressor, mean absolute error, data leakage, machine learning foundations, scikit-learn, machine learning for beginners, Sigma AI Academy",
 hashtags="#MachineLearning #DataScience #AI",
 thumb=("ML FOUNDATIONS  ·  UNIT 8", "A COMPLETE", "ML PROJECT", "from raw data to a tested model"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
D1 = ["import numpy as np", "import pandas as pd", "rng = np.random.default_rng(7)", "n = 600", "age = rng.integers(1, 16, n)", "km = age * rng.normal(15, 4, n)", "km = km.clip(1).round()", "sizes = [1.0, 1.4, 1.6, 2.0, 3.0]", "engine = rng.choice(sizes, n)", "fuel = rng.choice(", "    [\"petrol\", \"diesel\", \"electric\"], n,", "    p=[0.55, 0.3, 0.15])"]
D2 = ["extra = {\"petrol\": 0, \"diesel\": 1000,", "         \"electric\": 5000}", "bonus = pd.Series(fuel).map(extra).to_numpy()", "price = (30000 * 0.88 ** age - 40 * km", "         + 4000 * (engine - 1) + bonus", "         + rng.normal(0, 1200, n))", "cars = pd.DataFrame({", "    \"age\": age, \"km\": km, \"engine\": engine,", "    \"fuel\": fuel,", "    \"price\": price.clip(500).round(-1)})", "gaps = rng.choice(n, 48, replace=False)", "cars.loc[gaps, \"km\"] = np.nan"]
DATA = D1 + D2
PA = ["from sklearn.model_selection import (", "    train_test_split, cross_val_score,", "    GridSearchCV)", "from sklearn.compose import ColumnTransformer", "from sklearn.pipeline import make_pipeline", "from sklearn.impute import SimpleImputer", "from sklearn.preprocessing import (", "    StandardScaler, OneHotEncoder)", "X = cars.drop(columns=\"price\")", "y = cars[\"price\"]", "X_tr, X_te, y_tr, y_te = train_test_split(", "    X, y, test_size=0.2, random_state=0)"]
PB = ["num = make_pipeline(", "    SimpleImputer(strategy=\"median\"),", "    StandardScaler())", "prep = ColumnTransformer([", "    (\"num\", num, [\"age\", \"km\", \"engine\"]),", "    (\"cat\", OneHotEncoder(), [\"fuel\"])])"]
CV = ["from sklearn.dummy import DummyRegressor", "from sklearn.linear_model import (", "    LinearRegression, Ridge)", "def cv_mae(model):", "    pipe = make_pipeline(prep, model)", "    s = cross_val_score(", "        pipe, X_tr, y_tr, cv=5,", "        scoring=\"neg_mean_absolute_error\")", "    return round(-s.mean())"]
MODELS = ["from sklearn.neighbors import (", "    KNeighborsRegressor)", "from sklearn.ensemble import (", "    RandomForestRegressor)"]
TUNE = ["forest = RandomForestRegressor(random_state=0)", "pipe = make_pipeline(prep, forest)", "leaf = (\"randomforestregressor__\"", "        \"min_samples_leaf\")", "search = GridSearchCV(", "    pipe, {leaf: [1, 3, 10]}, cv=5,", "    scoring=\"neg_mean_absolute_error\")", "search.fit(X_tr, y_tr)"]
ALL = DATA + PA + PB + CV + MODELS + TUNE
C2 = ["from sklearn.dummy import DummyRegressor", "from sklearn.linear_model import (", "    LinearRegression)", "from sklearn.neighbors import (", "    KNeighborsRegressor)", "from sklearn.ensemble import (", "    RandomForestRegressor)", "models = [", "    DummyRegressor(), LinearRegression(),", "    KNeighborsRegressor(),", "    RandomForestRegressor(random_state=0)]", "for i, m in enumerate(models):", "    pipe = make_pipeline(prep, m)", "    s = cross_val_score(", "        pipe, X_tr, y_tr, cv=5,", "        scoring=\"neg_mean_absolute_error\")", "    print(i, round(-s.mean()))"]
NEW = ["new = pd.DataFrame({", "    \"age\": [3], \"km\": [40.0],", "    \"engine\": [1.6], \"fuel\": [\"diesel\"]})"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Machine Learning Foundations, Unit 8: a complete machine learning project.",
 "In seven units, you have collected the tools: regression, classification, honest evaluation, regularization, trees, forests, and neighbours. In this final unit, there are no new algorithms. Instead, we use everything, in order, on one problem, the way a real project runs from the first look at the data to the final report.",
 "First, the problem, and the data.",
 "Then the preparation: missing values, categories, and scaling.",
 "You'll set a baseline, so you know what good means.",
 "You'll compare several models, and tune the best one.",
 "And you'll test once, and explain the result.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 8: A Complete Machine Learning Project",
 topics=["1  The problem and the data", "2  Preparing the data", "3  A baseline first", "4  Compare and tune", "5  Test once, and explain"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "The Problem and the Data", "know what you are predicting",
 ["Lesson 1. The problem, and the data.", "A project doesn't start with a model. It starts with a question."], "Lesson 1: The problem and the data")
add("flow", ["Almost every machine learning project follows the same six steps.",
 "Frame the problem: what are you predicting, from what, and how will you measure success?",
 "Look at the data, before you touch a model.",
 "Prepare the data, so that a model can use it.",
 "Choose a model, by comparing several fairly.",
 "Test it once, on data it has never seen. And finally, explain and report what you found. Each lesson in this unit is one or two of these steps."],
 ch="Six steps", head="The six steps of a project", steps=["1. Frame", "2. Look", "3. Prepare", "4. Choose", "5. Test", "6. Report"], at=[1, 2, 3, 4, 5, 5])
add("table", ["Here is our problem. A website for used cars wants to suggest a fair asking price to people who list a car.",
 "The target is the price. It is a number, so this is regression, from Unit 2.",
 "The features are what a seller can tell us: the age of the car in years, the distance driven in thousands of kilometres, the engine size in litres, and the fuel type.",
 "For the metric, we choose the mean absolute error: on average, by how many dollars is the suggestion off? Everyone at the company can understand that number.",
 "And success means beating a simple baseline by a wide margin. We'll define that baseline in lesson 3."],
 ch="Framing", head="Framing the problem", cols=["Question", "Our answer"], widths=[3.6, 8.6],
 rows=[["Target", "The price: a number, so regression"], ["Features", "Age, km driven, engine size, fuel type"], ["Metric", "Mean absolute error, in dollars"], ["Success", "Far better than a simple baseline"]])
add("bullets", ["A word about the data. Real price data belongs to the companies that collect it, so for this unit, the program creates its own.",
 "It simulates six hundred cars, with a fixed random seed. You will get exactly the same cars at home.",
 "The prices follow realistic rules: a car loses about twelve percent of its value each year, and loses more as it is driven further.",
 "There is random noise, because two similar cars never sell for exactly the same price.",
 "And there are gaps: some sellers didn't enter the distance. Real tables always have gaps. Everything we do from here on is exactly what you would do with real data."],
 ch="The data", head="A simulated dataset you can run",
 items=["600 cars, created by the program", "Realistic rules: value falls with age and km", "Random noise in every price", "Missing values, as in real tables"])
worked(1, "create the data, and look", "Create the table of 600 cars.\nThen look before modelling:\nits size, its first rows,\nits missing values, its price range.", "shape, head, isna, min and max",
 ["Let's work through an example. We'll create the table of six hundred cars.",
  "Then we'll look at it before any modelling: its size, its first rows, its missing values, and the range of prices."])
code("Creating the data, part 1", ["Here is the first half of the program. It creates the features.",
 "A random generator with a fixed seed, and six hundred cars.",
 "The age: a whole number of years, from one to fifteen.",
 "The distance, in thousands of kilometres: about fifteen thousand a year, more for some drivers, and less for others.",
 "The engine size, picked from five common sizes.",
 "And the fuel type. A little over half of the cars run on petrol, thirty percent on diesel, and fifteen percent are electric. This column holds words, not numbers."],
 D1 + ["print(age[:5])"], ["[15 10 11 14  9]"],
 [None, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [5, 6]}, {"hl": [7, 8]}, {"hl": [9, 10, 11], "out": 1}], ch="Creating the data, part 1", **SIDE)
code("Creating the data, part 2", ["And the second half: the price, and the table.",
 "Diesel cars sell for a thousand more, and electric cars for five thousand more.",
 "The price starts at thirty thousand, multiplied by zero point eight eight for every year of age. Then forty dollars come off per thousand kilometres, larger engines add value, and random noise is added.",
 "Everything goes into a pandas data frame, with five columns.",
 "Finally, forty-eight cars lose their distance value. Those are our gaps.",
 "The table has six hundred rows and five columns. Remember: in a real project, you never see these rules. You only get the table. From here on, we pretend the same."],
 D2 + ["print(cars.shape)"], ["(600, 5)"],
 [None, {"hl": [0, 1, 2]}, {"hl": [3, 4, 5]}, {"hl": [6, 7, 8, 9]}, {"hl": [10, 11]}, {"hl": [12], "out": 1}], ch="Creating the data, part 2", pre=D1, **SIDE)
code("Looking at the data", ["Now, look.",
 "Head shows the first rows.",
 "Three cars. The first is fifteen years old, has two hundred and thirty-eight thousand kilometres, is electric, and costs nineteen hundred and eighty dollars.",
 "Count the missing values in each column.",
 "Forty-eight are missing in the distance column, and forty-eight in the whole table. So no other column has gaps.",
 "And the prices run from five hundred dollars to almost forty thousand, with a median of about ten thousand."],
 ["print(cars.head(3))", "m = cars.isna().sum()", "print(m[\"km\"], m.sum())", "p = cars[\"price\"]", "print(p.min(), p.median(), p.max())"],
 ["   age     km  engine      fuel    price", "0   15  238.0     1.4  electric   1980.0", "1   10  140.0     1.6  electric  11230.0", "2   11  156.0     2.0    diesel   6660.0", "48 48", "500.0 10020.0 39920.0"],
 [None, {"hl": [0]}, {"hl": [0], "out": 4}, {"hl": [1, 2]}, {"hl": [1, 2], "out": 5}, {"hl": [3, 4], "out": 6}], ch="Looking at the data", pre=DATA, maxh=5.6)
add("table", ["Step by step. What did this first look tell us?",
 "Three columns are numbers, on very different scales: age up to fifteen, distance up to a few hundred, engine size up to three.",
 "One column, the fuel type, is text. A model can't multiply the word diesel by a weight. It must be converted.",
 "One column has gaps. Most models refuse a table with missing values.",
 "And the target has a wide range. So we already know three jobs for the preparation step: fill the gaps, convert the text, and scale the numbers."],
 ch="Step by step", head="Step by step: what the look tells us", cols=["Observation", "Job for the preparation"], widths=[5.6, 6.6],
 rows=[["Numbers on different scales", "Scale them"], ["Fuel type is text", "Convert it to numbers"], ["48 distances are missing", "Fill the gaps"], ["Prices from 500 to 39,920", "Expect large errors in dollars"]])
tips(["Result: 600 cars, 48 gaps, 1 text column", "Tip: look at the rows before any modelling", "Tip: write down the metric before you start"],
 ["The result: six hundred cars, four features, forty-eight gaps, and one text column.",
  "A tip. Look at the actual rows before any modelling. Most surprises are visible in the first minute.",
  "Another tip. Write down the metric before you start, so that you can't change it later to flatter your model."])
mistakes(["Starting with a model instead of a question", "Choosing a metric nobody else understands", "Never looking at the raw rows"],
 ["Three mistakes to avoid.", "First, starting with a model instead of a question.",
  "Second, choosing a metric that nobody else in the project understands.",
  "Third, never looking at the raw rows."])
practice("A clinic wants to predict which patients\nwill miss their appointment.\nWhat is the target?\nRegression or classification?",
 "Target: missed or not (yes / no).\nTwo classes, so classification.",
 ["Your turn.", "A clinic wants to predict which patients will miss their appointment. What is the target? And is this regression, or classification?", "Pause and think.",
  "The target is whether the appointment was missed, and it is classification.", "The answer is yes or no: two classes. So the metrics come from Unit 4, such as precision and recall, and not the mean absolute error."], a_at=3)

# ---------------- Lesson 2
section(2, "Preparing the Data", "gaps, categories and scales, without leaking",
 ["Lesson 2. Preparing the data.", "In real projects, this step takes most of the time. And it hides the most dangerous mistake in machine learning."], "Lesson 2: Preparing the data")
add("table", ["We have three jobs, and scikit learn has a tool for each.",
 "For the gaps: simple imputer. It fills each missing value with a typical one, such as the median of the column.",
 "For the text: one hot encoder. It turns the fuel column into three columns, one per fuel type, holding a one or a zero.",
 "For the scales: the standard scaler you know from Unit 3.",
 "And one more tool ties them together. Column transformer sends each column to the right treatment."],
 ch="Three tools", head="Three jobs, three tools", cols=["Job", "Tool", "What it does"], widths=[2.6, 3.8, 5.8],
 rows=[["Gaps", "SimpleImputer", "Fills with the median"], ["Text", "OneHotEncoder", "One 0/1 column per category"], ["Scales", "StandardScaler", "Mean 0, spread 1"], ["All", "ColumnTransformer", "Right tool for each column"]])
add("table", ["Here is one hot encoding on three cars.",
 "A petrol car becomes zero, zero, one.",
 "A diesel car becomes one, zero, zero.",
 "An electric car becomes zero, one, zero. Exactly one column is hot, which gives the method its name. Why not simply number the fuels one, two, three? Because the model would then believe that electric is three times petrol. The categories have no order, and one hot encoding respects that."],
 ch="One-hot encoding", head="One-hot encoding", cols=["fuel", "diesel", "electric", "petrol"], widths=[3.4, 2.8, 2.8, 2.8],
 rows=[["petrol", "0", "0", "1"], ["diesel", "1", "0", "0"], ["electric", "0", "1", "0"]])
add("bullets", ["Now the dangerous mistake. It is called data leakage.",
 "The median used to fill the gaps, and the mean used for scaling, are learned from data.",
 "If you compute them on the whole table, the test rows have influenced your preparation. Information has leaked from the test set into the training.",
 "Your test score then looks a little better than the truth, and you can't see it happening.",
 "The rule is simple. Split first. Then put every preparation step inside a pipeline, so that it learns from the training rows only."],
 ch="Data leakage", head="The danger: data leakage",
 items=["Medians and means are learned from data", "Computed on all rows: the test set leaks", "The score looks better than the truth", "Rule: split first, prepare in a pipeline"])
worked(2, "build the preprocessor", "Split the cars:  80% training, 20% test.\nBuild one preprocessor that fills the gaps,\nscales the numbers, and encodes the fuel.\nWhat does one prepared row look like?", "split, then ColumnTransformer",
 ["Let's work through an example. We'll split the cars into training and test sets.",
  "Then we'll build one preprocessor that fills the gaps, scales the numbers, and encodes the fuel type. And we'll look at one prepared row."])
code("Split first", ["First, the split.",
 "X is every column except the price. y is the price.",
 "Hold out twenty percent for the final test. From this line on, the test set is locked away until lesson 5.",
 "Four hundred and eighty training cars, and a hundred and twenty test cars.",
 "Forty-four of the forty-eight gaps are in the training set. And the median distance of the training cars is a hundred and seventeen thousand kilometres. That is the value that will fill the gaps."],
 PA + ["print(len(X_tr), len(X_te))", "km_tr = X_tr[\"km\"]", "print(km_tr.isna().sum(), km_tr.median())"], ["480 120", "44 117.0"],
 [None, {"hl": [8, 9]}, {"hl": [10, 11]}, {"hl": [12], "out": 1}, {"hl": [13, 14], "out": 2}], ch="Split first", pre=DATA, **SIDE)
code("The preprocessor", ["Now the preprocessor.",
 "For the number columns, a small pipeline: fill the gaps with the median, then scale.",
 "The column transformer has two branches. Age, distance, and engine size go through the number pipeline.",
 "The fuel column goes through the one hot encoder.",
 "Fit it on the training set, and transform. Four columns have become six: three numbers, and three fuel columns.",
 "Here is the first row. Three scaled numbers, all slightly below average, and then zero, zero, one: a petrol car."],
 PB + ["Z = prep.fit_transform(X_tr)", "print(Z.shape)", "print(Z[0].round(2))"], ["(480, 6)", "[-0.51 -0.55 -0.63  0.    0.    1.  ]"],
 [None, {"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5]}, {"hl": [6, 7], "out": 1}, {"hl": [8], "out": 2}], ch="The preprocessor", pre=DATA + PA)
add("table", ["Step by step. Let's follow one column of the table through the preprocessor.",
 "Age, distance, and engine size: any gap is filled with the training median, and then the column is scaled to a mean of zero.",
 "Fuel: one text column becomes three columns of zeros and ones.",
 "In total, four raw columns go in, and six prepared columns come out.",
 "And the key point: the preprocessor is an object that has learned from the training rows. Later, it will apply the same medians and the same scaling to the test rows, and to any new car."],
 ch="Step by step", head="Step by step: four columns become six", cols=["Raw column", "Treatment", "Columns out"], widths=[3.4, 6.0, 2.8],
 rows=[["age", "Fill, then scale", "1"], ["km", "Fill (median 117), then scale", "1"], ["engine", "Fill, then scale", "1"], ["fuel", "One-hot encode", "3"]])
tips(["Result: 480 training rows, 6 prepared columns", "Tip: split before you compute anything", "Tip: preprocessor and model in one pipeline"],
 ["The result: four hundred and eighty training rows, and six prepared columns.",
  "A tip. Split before you compute anything from the data.",
  "Another tip. Keep the preprocessor and the model together in one pipeline. Then cross validation prepares each fold correctly, with no leakage."])
mistakes(["Filling gaps or scaling before the split", "Numbering categories 1, 2, 3", "Deleting every row that has a gap"],
 ["Three mistakes to avoid.", "First, filling the gaps, or scaling, before the split.",
  "Second, numbering categories one, two, three, which invents an order that isn't there.",
  "Third, deleting every row that has a gap. Here, that would throw away eight percent of the cars, and the model could never price a car with a missing distance."])
practice("A colleague scales the whole table,\nthen splits it into training and test sets.\nWhat is this mistake called?\nHow do you fix it?",
 "Data leakage: the test rows shaped the scaling.\nSplit first, and scale inside a pipeline.",
 ["Your turn.", "A colleague scales the whole table, and then splits it into training and test sets. What is this mistake called? And how do you fix it?", "Pause and think.",
  "It is data leakage.", "The mean and the spread were computed with the test rows included, so the test set has influenced the training. Split first, and put the scaler inside a pipeline."], a_at=3)

# ---------------- Lesson 3
section(3, "A Baseline First", "what does 'good' mean?",
 ["Lesson 3. A baseline first.", "Suppose your model is off by two thousand dollars on average. Is that good? You can't say, until you have something to compare it with."], "Lesson 3: A baseline first")
add("bullets", ["A baseline is the simplest prediction you can think of.",
 "For regression: always predict the average price, whatever the car.",
 "For classification: always predict the most common class. You met this trap in Unit 4, where a useless model scored ninety percent.",
 "A baseline costs one line of code, and it gives every later number its meaning.",
 "If your clever model can't beat it clearly, something is wrong: with the features, with the data, or with the code."],
 ch="Baselines", head="A baseline gives numbers their meaning",
 items=["Regression: always predict the mean", "Classification: the most common class", "One line of code", "A model must beat it clearly"])
add("table", ["How do we score models, without touching the test set? With cross validation, from Unit 4, on the training set.",
 "The scoring is the mean absolute error. Scikit learn reports it as a negative number, because its rule is that higher is always better. We flip the sign back.",
 "The pipeline holds the preprocessor and the model. So in each of the five rounds, the medians and the scaling are learned again from that round's training part only.",
 "That is leakage free evaluation, and the pipeline gives it to you for nothing."],
 ch="Scoring", head="Scoring without the test set", cols=["Part", "Choice"], widths=[3.6, 8.6],
 rows=[["Method", "5-fold cross-validation, training set only"], ["Metric", "\"neg_mean_absolute_error\", sign flipped"], ["Model", "A pipeline: preprocessor + model"]])
worked(3, "baseline against a first model", "Score two models by cross-validation:\na baseline that always predicts the mean,\nand a linear regression.\nHow much better is the real model?", "mean absolute error, in dollars",
 ["Let's work through an example. We'll score two models by cross validation.",
  "The first is a baseline that always predicts the mean price. The second is a linear regression. How much better is the real model?"])
code("The program", ["Here is the program.",
 "Dummy regressor is scikit learn's baseline. By default, it always predicts the mean of the training prices.",
 "This helper takes any model. It builds a pipeline with our preprocessor,",
 "runs five fold cross validation with the mean absolute error,",
 "and returns the average, with the sign flipped, rounded to whole dollars.",
 "The baseline is off by eight thousand and ninety-five dollars on average.",
 "The linear regression is off by one thousand nine hundred and sixty-three. Four times better."],
 CV + ["print(cv_mae(DummyRegressor()))", "print(cv_mae(LinearRegression()))"], ["8095", "1963"],
 [None, {"hl": [0]}, {"hl": [3, 4]}, {"hl": [5, 6, 7]}, {"hl": [8]}, {"hl": [9], "out": 1}, {"hl": [10], "out": 2}], ch="The program", pre=DATA + PA + PB, **SIDE)
add("table", ["Step by step. Let's give these numbers their meaning.",
 "The typical price is about ten to twelve thousand dollars.",
 "The baseline's error is about eight thousand. Knowing nothing about a car, you are off by most of its value.",
 "The linear model's error is under two thousand. It removes three quarters of the baseline's error.",
 "So the features carry real information, and the pipeline works. But two thousand dollars is still a lot on a ten thousand dollar car. Can other models do better?"],
 ch="Step by step", head="Step by step: reading the errors", cols=["Model", "Error (CV)", "Share of baseline"], widths=[4.6, 3.4, 4.2],
 rows=[["Baseline: the mean", "$8,095", "100%"], ["Linear regression", "$1,963", "24%"]])
tips(["Result: baseline $8,095, linear regression $1,963", "Tip: always report the baseline next to the model", "Tip: an error in dollars is easy to explain"],
 ["The result: eight thousand and ninety-five dollars for the baseline, and one thousand nine hundred and sixty-three for the linear regression.",
  "A tip. Always report the baseline next to your model.",
  "Another tip. An error in dollars is easy to explain to people who don't know machine learning."])
mistakes(["Skipping the baseline", "Forgetting to flip the sign of the score", "Scoring the first model on the test set"],
 ["Three mistakes to avoid.", "First, skipping the baseline, and having no idea whether a score is good.",
  "Second, forgetting to flip the sign, and being puzzled by a negative error.",
  "Third, scoring your first model on the test set. The test set is still locked away."])
practice("A spam filter reaches 96% accuracy.\n95% of all emails are not spam.\nWhat does the baseline score?\nIs 96% impressive?",
 "Baseline ('never spam'): 95%.\n96% is only one point better. Not impressive.",
 ["Your turn.", "A spam filter reaches ninety-six percent accuracy. Ninety-five percent of all emails are not spam. What does the baseline score? And is ninety-six percent impressive?", "Pause and think.",
  "The baseline scores ninety-five percent, so no.", "A filter that never says spam is right ninety-five percent of the time. The real filter is only one point better. Look at its precision and recall instead."], a_at=3)

# ---------------- Lesson 4
section(4, "Compare and Tune", "choose a model fairly",
 ["Lesson 4. Compare and tune.", "You now know five families of models. Nobody can tell in advance which one suits a dataset. So you try several, under identical conditions."], "Lesson 4: Compare and tune")
add("table", ["Here are our candidates, and what each could bring.",
 "Ridge regression is the linear model with a penalty, from Unit 5. It helps if the linear model is overfitting.",
 "Nearest neighbors, from Unit 7, in its regression form: the price is the average of the five most similar cars.",
 "A random forest, from Unit 6, also in its regression form. It can capture curves, and interactions between features.",
 "Each one gets the same preprocessor, the same folds, and the same metric. That is what makes the comparison fair."],
 ch="The candidates", head="The candidates", cols=["Model", "From", "Strength"], widths=[4.0, 2.2, 6.0],
 rows=[["Ridge", "Unit 5", "Linear, resists overfitting"], ["KNeighborsRegressor", "Unit 7", "Average of similar cars"], ["RandomForestRegressor", "Unit 6", "Curves and interactions"]])
add("flow", ["Here is the routine for choosing a model.",
 "Cross validate every candidate with default settings.",
 "Keep the best one or two.",
 "Tune them with a grid search, as in Unit 5.",
 "Then stop. Each extra experiment is one more chance to fit the noise in your training data."],
 ch="The routine", head="Compare, then tune", steps=["1. Cross-validate\nall candidates", "2. Keep\nthe best", "3. Grid search\nits settings", "4. Stop"], note="Same data, same folds, same metric", at=[1, 2, 3, 4, 4])
worked(4, "three models, then a grid search", "Cross-validate ridge, nearest neighbors\nand a random forest on the car data.\nThen tune the winner's min_samples_leaf\nwith a grid search.", "compare first, tune second",
 ["Let's work through an example. We'll cross validate ridge, nearest neighbors, and a random forest.",
  "Then we'll tune one setting of the winner with a grid search."])
code("Three candidates", ["Here is the comparison.",
 "Import the two new model classes.",
 "A dictionary of candidates, each with default settings.",
 "Loop over them, and print the cross validated error of each, using the helper from lesson 3.",
 "Ridge: one thousand nine hundred and sixty-two. One dollar better than the plain linear model. The linear model wasn't overfitting, so the penalty has nothing to fix.",
 "Nearest neighbors: one thousand five hundred and forty-eight. And the random forest: one thousand three hundred and eleven. The forest wins."],
 MODELS + ["models = {", "    \"ridge\": Ridge(),", "    \"neighbors\": KNeighborsRegressor(),", "    \"forest\": RandomForestRegressor(", "        random_state=0)}", "for name, m in models.items():", "    print(name, cv_mae(m))"],
 ["ridge 1962", "neighbors 1548", "forest 1311"],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6, 7, 8]}, {"hl": [9, 10]}, {"hl": [10], "out": 1}, {"hl": [10], "out": 3}], ch="Three candidates", pre=DATA + PA + PB + CV, **SIDE)
code("Tuning the forest", ["Now let's tune the winner.",
 "A pipeline with the preprocessor, and a random forest.",
 "We tune min samples leaf, the smallest allowed leaf, from Unit 6. In a pipeline, its full name is the step name, two underscores, and the setting.",
 "Search three values, with the same folds and the same metric.",
 "The best value is one, which is the default.",
 "Here are the three errors: one thousand three hundred and eleven, one thousand four hundred and fourteen, and one thousand eight hundred and twenty-four. Larger leaves made the forest worse. The tuning found nothing better, and that is a result too."],
 TUNE + ["print(search.best_params_[leaf])", "res = -search.cv_results_[\"mean_test_score\"]", "print(res.round())"], ["1", "[1311. 1414. 1824.]"],
 [None, {"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4, 5, 6, 7]}, {"hl": [8], "out": 1}, {"hl": [9, 10], "out": 2}], ch="Tuning the forest", pre=DATA + PA + PB + CV + MODELS, **SIDE)
add("table", ["Step by step. Here is the full league table.",
 "The baseline: eight thousand and ninety-five.",
 "The two linear models: about one thousand nine hundred and sixty. They can only draw a straight line through a price that falls along a curve.",
 "Nearest neighbors: one thousand five hundred and forty-eight. It follows the curve, by copying similar cars.",
 "The random forest: one thousand three hundred and eleven. One third less error than the linear model, and one sixth of the baseline. That is our model."],
 ch="Step by step", head="Step by step: the league table", cols=["Model", "Error (CV)"], widths=[6.6, 5.6],
 rows=[["Baseline: the mean", "$8,095"], ["Linear regression", "$1,963"], ["Ridge", "$1,962"], ["Nearest neighbors", "$1,548"], ["Random forest", "$1,311"]])
tips(["Result: the forest wins, with $1,311", "Tip: compare with defaults first, tune second", "Tip: 'tuning did not help' is a valid result"],
 ["The result: the random forest wins, with an error of one thousand three hundred and eleven dollars.",
  "A tip. Compare with default settings first, and tune second. The choice of model usually matters more than its settings.",
  "Another tip. Tuning did not help is a valid result. Don't keep searching until something looks better by chance."])
mistakes(["Comparing models on different data or metrics", "Tuning one model for hours, defaults for the rest", "Picking the winner by its test score"],
 ["Three mistakes to avoid.", "First, comparing models on different splits, or with different metrics.",
  "Second, tuning one favourite model for hours, and giving the others default settings. That isn't a fair race.",
  "Third, picking the winner by its test score. The choice is made by cross validation."])
practice("Cross-validated errors:\nmodel A  $1,500     model B  $1,495\nA is a small tree you can read.\nB is a forest of 500 trees.  Which one?",
 "A: five dollars is noise, and A can be explained.",
 ["Your turn.", "Two models have cross validated errors of one thousand five hundred dollars, and one thousand four hundred and ninety-five. Model A is a small tree that you can read. Model B is a forest of five hundred trees. Which one would you choose?", "Pause and think.",
  "Model A.", "A difference of five dollars is far smaller than the variation between folds. It is noise. When two models tie, take the simpler one, as in Unit 5. It is easier to explain, faster, and cheaper to maintain."], a_at=3)

# ---------------- Lesson 5
section(5, "Test Once, and Explain", "the honest final number",
 ["Lesson 5. Test once, and explain.", "The model is chosen. Now, and only now, we unlock the test set."], "Lesson 5: Test once, and explain")
add("bullets", ["Why only once?",
 "Every time you look at a test score and change something, a little of the test set leaks into your decisions.",
 "After enough rounds, the test score is as optimistic as a training score.",
 "So the test set answers exactly one question: how will the finished model do on new cars?",
 "If the answer disappoints you, you may go back and improve. But then, honestly, you need fresh test data."],
 ch="Only once", head="The test set is used once",
 items=["Each peek leaks a little", "Many peeks: the score becomes optimistic", "One question: how will it do on new data?", "Disappointed? You need fresh test data"])
add("table", ["A final number is not the end. A good report answers four questions.",
 "How good is it? The test error, next to the baseline.",
 "Where does it fail? Look at the largest errors.",
 "What does it rely on? The feature importances, from Unit 6.",
 "And what are its limits? What data it was trained on, and where it should not be trusted."],
 ch="The report", head="Four questions for the report", cols=["Question", "Evidence"], widths=[4.4, 7.8],
 rows=[["How good is it?", "Test error, next to the baseline"], ["Where does it fail?", "The largest errors"], ["What does it rely on?", "Feature importances"], ["What are its limits?", "The data it was trained on"]])
worked(5, "the final test", "Unlock the 120 test cars.\nScore the tuned forest once.\nThen: its largest error, what it relies on,\nand a price for one new car.", "predict, score, then explain",
 ["Let's work through an example. We unlock the hundred and twenty test cars, and score the tuned forest, once.",
  "Then we'll look at its largest error, at what it relies on, and we'll price one new car."])
code("The final score", ["Here is the final test.",
 "Predict the prices of the test cars. The search object holds the best pipeline, already refitted on the whole training set.",
 "The mean absolute error is one thousand one hundred and seventy-two dollars. Cross validation promised one thousand three hundred and eleven, so there is no bad surprise.",
 "R squared is zero point nine seven five. The model explains ninety-seven percent of the variation in price.",
 "Now the errors themselves. The median error is one thousand and twenty-three dollars. Half of the cars are priced closer than that. But the worst miss is five thousand two hundred and thirty-eight."],
 ["from sklearn.metrics import (", "    mean_absolute_error, r2_score)", "pred = search.predict(X_te)", "print(round(mean_absolute_error(y_te, pred)))", "print(round(r2_score(y_te, pred), 3))", "err = (y_te - pred).abs()", "print(round(err.median()), round(err.max()))"],
 ["1172", "0.975", "1023 5238"],
 [None, {"hl": [2]}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}, {"hl": [5, 6], "out": 3}], ch="The final score", pre=ALL, **SIDE)
code("Explain, and use", ["Now, explain and use.",
 "The best pipeline has two steps. Step zero is the preprocessor, which knows the names of the six prepared columns. The last step is the forest, which knows their importances.",
 "Print them side by side, without the short prefix that the preprocessor adds to each name.",
 "Age dominates, with zero point eight seven. Then the engine size, the distance, and whether the car is electric.",
 "Finally, a new car: three years old, forty thousand kilometres, a one point six litre diesel. It goes in as a raw row, exactly as a seller would type it.",
 "The pipeline prepares it, and suggests twenty-one thousand seven hundred and eighty dollars."],
 ["best = search.best_estimator_", "names = best[0].get_feature_names_out()", "imp = best[-1].feature_importances_", "for a, b in zip(names, imp.round(3)):", "    print(a[5:], b)"] + NEW + ["print(search.predict(new).round(-1))"],
 ["age 0.87", "km 0.034", "engine 0.074", "fuel_diesel 0.001", "fuel_electric 0.019", "fuel_petrol 0.003", "[21780.]"],
 [None, {"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [3, 4], "out": 6}, {"hl": [5, 6, 7]}, {"hl": [8], "out": 7}], ch="Explain, and use", pre=ALL, **SIDE)
add("table", ["Step by step. Let's answer the four questions.",
 "How good is it? The test error is one thousand one hundred and seventy-two dollars. The baseline, on the same cars, is off by seven thousand eight hundred and forty-one.",
 "Where does it fail? The worst miss is over five thousand dollars. A seller should treat the suggestion as a starting point, not a verdict.",
 "What does it rely on? Mostly the age. The distance scores low, but be careful: older cars have driven further, so age and distance are correlated, and they share the credit. That was the warning in Unit 6.",
 "And its limits? It has only seen cars up to fifteen years old, with these three fuels. For a twenty-five year old classic, or a hybrid, its answer means nothing."],
 ch="Step by step", head="Step by step: the four answers", cols=["Question", "Answer"], widths=[4.2, 8.0],
 rows=[["How good?", "$1,172 off on average (baseline: $7,841)"], ["Where does it fail?", "Worst miss: $5,238"], ["Relies on?", "Age 0.87, engine 0.07, km 0.03"], ["Limits?", "Cars up to 15 years, three fuel types"]])
tips(["Result: test error $1,172, against $7,841", "Tip: report the limits as clearly as the score", "Tip: save the whole pipeline, not just the model"],
 ["The result: a test error of one thousand one hundred and seventy-two dollars, against seven thousand eight hundred and forty-one for the baseline.",
  "A tip. Report the limits as clearly as the score.",
  "Another tip. When you save a model for later use, save the whole pipeline, with a library such as job lib. A model without its preprocessor can't read a raw row."])
mistakes(["Testing, tweaking, and testing again", "Reporting the score without the baseline", "Trusting predictions far outside the training data"],
 ["Three mistakes to avoid.", "First, testing, tweaking, and testing again, on the same test set.",
  "Second, reporting the score without the baseline.",
  "Third, trusting predictions for cases far outside the training data."])
practice("Cross-validation error:  $1,300\nTest error:  $2,900\nWhat might have gone wrong?  Name two causes.",
 "Leakage during training or tuning,\nor test data that differs from the training data.",
 ["Your turn.", "A model has a cross validation error of one thousand three hundred dollars, and a test error of two thousand nine hundred. What might have gone wrong? Name two possible causes.", "Pause and think.",
  "Leakage, or a test set that differs from the training data.", "If some preparation step saw the validation rows, the cross validation score was too optimistic. Or the test cars may come from a different time or place than the training cars. Too much tuning can cause the same gap."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 8, and the whole course, together.", "Here is the entire project as one program, on three pages."],
 ch="Putting it all together: the whole project", tag="Putting it all together", color="#ffd166", title="The Whole Project, on Three Pages", sub="prepare, choose, test and use")
add("flow", ["Here is the plan. The data creation from lesson 1 comes first, unchanged.",
 "Page one. Split the data, and build the preprocessor. Steps one to three of the workflow.",
 "Page two. Cross validate four models, the baseline included, and choose. Step four.",
 "Page three. Fit the winner, test it once, and price a new car. Steps five and six.",
 "About forty lines, and every one of them is something you have learned in this course."],
 ch="The plan", head="The plan: three pages", steps=["1. Prepare", "2. Choose", "3. Test\nand use"], note="The whole workflow, in about 40 lines", at=[1, 2, 3, 3])
code("The complete program, page 1: prepare", ["Page one: prepare.",
 "The imports for splitting, pipelines, and preprocessing.",
 "Separate the features from the price, and hold out twenty percent.",
 "The number pipeline: fill the gaps, and scale.",
 "The column transformer: numbers on one branch, the fuel type on the other.",
 "Four hundred and eighty training cars, and a hundred and twenty test cars, locked away."],
 PA + PB + ["print(len(X_tr), len(X_te))"], ["480 120"],
 [None, {"hl": [0, 1, 2, 3, 4, 5, 6, 7]}, {"hl": [8, 9, 10, 11]}, {"hl": [12, 13, 14]}, {"hl": [15, 16, 17]}, {"hl": [18], "out": 1}], ch="Page 1: prepare", pre=DATA, **SIDE)
code("The complete program, page 2: choose", ["Page two: choose.",
 "Four models in a list: the baseline, a linear regression, nearest neighbors, and a random forest.",
 "Each one is put in a pipeline with the preprocessor, and cross validated on the training set.",
 "The baseline: eight thousand and ninety-five dollars.",
 "Then one thousand nine hundred and sixty-three, one thousand five hundred and forty-eight, and one thousand three hundred and eleven. Model three, the forest, has the lowest error."],
 C2, ["0 8095", "1 1963", "2 1548", "3 1311"],
 [None, {"hl": [7, 8, 9, 10]}, {"hl": [11, 12, 13, 14, 15]}, {"hl": [16], "out": 1}, {"hl": [16], "out": 4}], ch="Page 2: choose", pre=DATA + PA + PB, **SIDE)
code("The complete program, page 3: test and use", ["Page three: test, and use.",
 "The final pipeline: the preprocessor, and the forest. Fit it on the whole training set.",
 "Predict the test cars, once.",
 "The mean absolute error is one thousand one hundred and seventy-two dollars.",
 "And the new car, the three year old diesel.",
 "Twenty-one thousand seven hundred and eighty dollars. From a raw table with gaps and text, to a price for a car the model has never seen."],
 ["from sklearn.metrics import (", "    mean_absolute_error)", "forest = RandomForestRegressor(random_state=0)", "final = make_pipeline(prep, forest)", "final.fit(X_tr, y_tr)", "pred = final.predict(X_te)", "print(round(mean_absolute_error(y_te, pred)))"] + NEW + ["print(final.predict(new).round(-1))"],
 ["1172", "[21780.]"],
 [None, {"hl": [2, 3, 4]}, {"hl": [5]}, {"hl": [6], "out": 1}, {"hl": [7, 8, 9]}, {"hl": [10], "out": 2}], ch="Page 3: test and use", pre=DATA + PA + PB + C2[:11], **SIDE)
add("table", ["Here is the report, in one table.",
 "The problem: suggest a price for a used car.",
 "The data: six hundred cars, four features, with gaps filled by the median, and the fuel type one hot encoded.",
 "The model: a random forest, chosen by cross validation over four candidates.",
 "The result: an average error of one thousand one hundred and seventy-two dollars on unseen cars, against seven thousand eight hundred and forty-one for the baseline.",
 "And the limits: cars up to fifteen years old, three fuel types, and occasional misses of several thousand dollars."],
 ch="The report", head="The final report", cols=["Section", "Content"], widths=[2.8, 9.4],
 rows=[["Problem", "Suggest a price for a used car"], ["Data", "600 cars, 4 features, gaps filled, fuel encoded"], ["Model", "Random forest, chosen by cross-validation"], ["Result", "Error $1,172 (baseline $7,841)"], ["Limits", "Up to 15 years, 3 fuels, some large misses"]])
add("table", ["And here is the whole course, on one page.",
 "Units 1 and 2: how machines learn from data, and linear regression.",
 "Units 3 and 4: classification, and how to evaluate a model honestly.",
 "Unit 5: overfitting, and the regularization that controls it.",
 "Units 6 and 7: trees, forests, neighbours, and clustering.",
 "And Unit 8: one project that used all of it."],
 ch="The whole course", head="Machine Learning Foundations, on one page", cols=["Units", "What you can do now"], widths=[2.6, 9.6],
 rows=[["1 and 2", "Fit a model to data; linear regression"], ["3 and 4", "Classify, and evaluate honestly"], ["5", "Detect and control overfitting"], ["6 and 7", "Trees, forests, neighbours, clustering"], ["8", "Run a project from start to finish"]])
add("bullets", ["Here is Unit 8 in four lines.",
 "Start with a question and a metric, not with a model.",
 "Split first, and prepare inside a pipeline.",
 "Compare against a baseline, by cross validation.",
 "And test once, then report the result with its limits."],
 ch="Unit 8 in four lines", head="Unit 8 in four lines",
 items=["A question and a metric come first", "Split first, prepare in a pipeline", "Baseline, then cross-validated comparison", "Test once, report the limits"])
practice("You have a table of 5,000 houses:\nsize, district (text), age, some gaps, price.\nList the steps of your project, in order.",
 "Frame, look, split, preprocess in a pipeline,\nbaseline, compare, tune, test once, report.",
 ["One last question for you, and for the course.", "You are given a table of five thousand houses, with the size, the district as text, the age, some gaps, and the price. List the steps of your project, in order.",
  "Pause and think.", "Frame, look, split, prepare, baseline, compare, tune, test, report.", "Frame the problem, and choose a metric. Look at the rows. Split off a test set. Build a preprocessor in a pipeline: fill the gaps, one hot encode the district, scale the numbers. Score a baseline. Compare a few models by cross validation, and tune the best. Test once. And report the result, with its limits. If you can do that, you have learned this course."], a_at=3)
add("outro", ["That's Unit 8, and that's Machine Learning Foundations. You started by fitting a line to a handful of points, and you finished by running a complete project. You now have the working method of a machine learning practitioner.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next comes a new course: Deep Learning and Neural Networks, where we build the models behind modern A I, layer by layer."], next="Next course: Deep Learning and Neural Networks")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix", "graph"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
