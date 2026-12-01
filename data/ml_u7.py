import warnings as _w
_w.filterwarnings("ignore")
from sklearn.datasets import load_iris as _li
from sklearn.cluster import KMeans as _KM
from ml_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="ml_u7", course=COURSE, unit_no=7, unit="Nearest Neighbors and Clustering", units=UNITS,
 title="Machine Learning Foundations, Unit 7: Nearest Neighbors and Clustering (KNN, K-Means, Elbow)",
 summary="Two ideas built on one simple measurement: distance. Learn how k-nearest neighbors classifies a new example by a vote among the closest training examples, why the choice of k and the scaling of the features decide whether it works, how unsupervised learning differs from everything in the course so far, how the k-means algorithm finds groups in data that has no labels by repeating two steps, and how the elbow method helps you choose the number of clusters. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete scikit-learn program that first discovers three groups of wine without any labels, then classifies wines with a tuned nearest-neighbors model. Every program shown has been run, and its real output is on screen.",
 prev="Machine Learning Foundations, Unit 6: Decision Trees and Random Forests", next="Machine Learning Foundations, Unit 8: A Complete Machine Learning Project",
 tags="k nearest neighbors, KNN, k-means, clustering, unsupervised learning, elbow method, euclidean distance, feature scaling, KNeighborsClassifier, KMeans, inertia, centroids, machine learning foundations, scikit-learn, machine learning for beginners, Sigma AI Academy",
 hashtags="#MachineLearning #Clustering #AI",
 thumb=("ML FOUNDATIONS  ·  UNIT 7", "NEIGHBORS", "AND CLUSTERS", "KNN, k-means, the elbow"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
KN = ["import numpy as np", "X = np.array([[1, 1], [2, 1], [1, 3],", "              [5, 4], [6, 5], [5, 6]])", "y = np.array([0, 0, 0, 1, 1, 1])", "new = np.array([3, 3])"]
WINE = ["from sklearn.datasets import load_wine", "from sklearn.model_selection import (", "    train_test_split)", "from sklearn.neighbors import (", "    KNeighborsClassifier)", "from sklearn.preprocessing import (", "    StandardScaler)", "from sklearn.pipeline import make_pipeline", "data = load_wine()", "X_tr, X_te, y_tr, y_te = train_test_split(", "    data.data, data.target, test_size=0.25,", "    random_state=0, stratify=data.target)"]
IR = ["import numpy as np", "from sklearn.datasets import load_iris", "from sklearn.cluster import KMeans", "data = load_iris()", "X = data.data[:, 2:4]"]
KM = ["km = KMeans(n_clusters=3, n_init=10,", "            random_state=0)", "km.fit(X)"]
CAP1 = ["import numpy as np", "from sklearn.datasets import load_wine", "from sklearn.preprocessing import (", "    StandardScaler)", "from sklearn.cluster import KMeans", "data = load_wine()", "X = StandardScaler().fit_transform(data.data)", "km = KMeans(n_clusters=3, n_init=10,", "            random_state=0).fit(X)", "print(np.bincount(km.labels_))", "for g in range(3):", "    inside = km.labels_[data.target == g]", "    print(g, np.bincount(inside, minlength=3))"]
CAP2 = ["from sklearn.model_selection import (", "    train_test_split, GridSearchCV)", "from sklearn.neighbors import (", "    KNeighborsClassifier)", "from sklearn.pipeline import make_pipeline", "X_tr, X_te, y_tr, y_te = train_test_split(", "    data.data, data.target, test_size=0.25,", "    random_state=0, stratify=data.target)", "pipe = make_pipeline(StandardScaler(),", "                     KNeighborsClassifier())", "name = \"kneighborsclassifier__n_neighbors\"", "grid = {name: [1, 3, 5, 7, 9, 15, 25]}", "search = GridSearchCV(pipe, grid, cv=5)", "search.fit(X_tr, y_tr)", "print(search.best_params_[name])", "print(round(search.best_score_, 3))", "print(round(search.score(X_te, y_te), 3))"]
# iris petals, for the cluster picture (every third flower)
_d = _li(); _X = _d.data[:, 2:4]; _km = _KM(n_clusters=3, n_init=10, random_state=0).fit(_X)
_order = list(_km.cluster_centers_[:, 0].argsort())          # small, medium, large petals
_idx = list(range(0, 150, 3))
PTS = [dict(p=[float(_X[i, 0]), float(_X[i, 1])], col=0) for i in _idx]
PB = [dict(p=[float(_X[i, 0]), float(_X[i, 1])], col=1) for i in _idx if _km.labels_[i] == _order[1]]
PC = [dict(p=[float(_X[i, 0]), float(_X[i, 1])], col=2) for i in _idx if _km.labels_[i] == _order[2]]
CEN = [dict(p=[float(_km.cluster_centers_[j, 0]), float(_km.cluster_centers_[j, 1])], col=4) for j in _order]
NB, NC = len(PTS), len(PTS) + len(PB)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Machine Learning Foundations, Unit 7: nearest neighbors and clustering.",
 "This unit is built on one simple measurement: distance. If two examples are close together, they are probably alike. From that single idea come two famous methods. One classifies new examples by looking at their neighbours. The other finds groups in data that has no labels at all.",
 "First, the k nearest neighbors classifier.",
 "Then its two pitfalls: the choice of k, and the scale of the features.",
 "You'll meet unsupervised learning, and the k means algorithm.",
 "You'll run k means in scikit learn.",
 "And you'll choose the number of clusters with the elbow method.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 7: Nearest Neighbors and Clustering",
 topics=["1  k-nearest neighbors", "2  Choosing k, and scaling", "3  The k-means algorithm", "4  k-means in scikit-learn", "5  How many clusters?"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "k-Nearest Neighbors", "you are like your neighbours",
 ["Lesson 1. k nearest neighbors.", "This may be the simplest idea in machine learning. To classify something new, find the examples most like it, and copy their answer."], "Lesson 1: k-nearest neighbors")
plot("A vote among neighbours", ["Here are six training examples, with two features each. Three belong to class zero, on the left. Three belong to class one, on the right.",
 "Now a new point arrives, in between. Which class is it?",
 "Measure the distance from the new point to every training point, and keep the three closest.",
 "Two of the three neighbours are class zero, and one is class one. The vote is two to one. So the new point is class zero.",
 "That is the whole algorithm. The k in the name is the number of neighbours that vote. Here, k is three."],
 xr=[0, 7, 1], yr=[0, 7, 1], xl=5.6, yl=4.6, xlabel="feature 1", ylabel="feature 2",
 points=[dict(p=[1, 1], col=0), dict(p=[2, 1], col=0), dict(p=[1, 3], col=0), dict(p=[5, 4], col=1), dict(p=[6, 5], col=1), dict(p=[5, 6], col=1), dict(p=[3, 3], col=4, label="new", dir="U")],
 segs=[dict(a=[3, 3], b=[1, 3], col=2), dict(a=[3, 3], b=[2, 1], col=2), dict(a=[3, 3], b=[5, 4], col=2)], show0=dict(points=[0, 1, 2, 3, 4, 5]),
 steps=[{"note": "Blue: class 0.   Yellow: class 1"}, {"points": [6]}, {"segs": [0, 1, 2], "note": "The 3 nearest neighbours"}, {"note": "Vote: 2 to 1, for class 0"}, {"note": "k = 3 neighbours vote"}])
add("big", ["How do we measure distance? With the formula you met in Math for A I.",
 "Subtract the two points, feature by feature. Square each difference, add the squares, and take the square root.",
 "It is the length of the straight line between the two points, and it is called the Euclidean distance. It works the same way with two features, or with two hundred."],
 ch="Distance", head="Distance between two points", text="distance  =  √( sum of (difference²) )", sub="the length of the straight line between them", sc=0.85)
add("bullets", ["Nearest neighbors is an unusual model.",
 "It has no training step. Fit simply stores the training data.",
 "All the work happens at prediction time: every new point is compared with every stored example.",
 "So it is quick to set up, and slow to use on large datasets.",
 "And for regression, the same idea works: instead of a vote, take the average of the neighbours' values."],
 ch="A lazy learner", head="A model with no training",
 items=["fit only stores the data", "The work happens at prediction time", "Simple, but slow on large datasets", "Regression: average the neighbours"])
worked(1, "classify one point", "Six training points, in two classes.\nA new point at (3, 3).\nFind its three nearest neighbours,\nand let them vote.", "distances, the three smallest, then the vote",
 ["Let's work through an example. We'll use the six training points from the picture, and the new point at three, three.",
  "We'll compute the distances, find the three nearest neighbours, and let them vote."])
add("table", ["Step by step. First, the distance to each point.",
 "To one, one: the differences are two and two. Four plus four is eight, and the square root of eight is two point eight three.",
 "To two, one: the differences are one and two. One plus four is five. The root is two point two four.",
 "To one, three: the differences are two and zero. The distance is exactly two. This is the nearest point.",
 "To five, four: two and one. The root of five again, two point two four.",
 "The last two points are both three point six one away. So the three nearest are at two, two point two four, and two point two four. Their classes are zero, zero, and one."],
 ch="Step by step", head="Step by step: six distances", cols=["Point", "Class", "Calculation", "Distance"], widths=[2.4, 2.0, 4.6, 3.2],
 rows=[["(1, 1)", "0", "√(2² + 2²)", "2.83"], ["(2, 1)", "0", "√(1² + 2²)", "2.24"], ["(1, 3)", "0", "√(2² + 0²)", "2"], ["(5, 4)", "1", "√(2² + 1²)", "2.24"], ["(6, 5)", "1", "√(3² + 2²)", "3.61"], ["(5, 6)", "1", "√(2² + 3²)", "3.61"]])
code("The program", ["Here is the same calculation in Num pie.",
 "The six points, their classes, and the new point.",
 "One line computes all six distances: subtract, square, sum along each row, and take the root.",
 "The same six numbers as in the table.",
 "Arg sort gives the positions from nearest to farthest. Keep the first three.",
 "The nearest are points two, one, and three, and their classes are zero, zero, and one. Class zero wins the vote."],
 KN + ["d = np.sqrt(((X - new) ** 2).sum(axis=1))", "print(d.round(2))", "near = np.argsort(d)[:3]", "print(near, y[near])"],
 ["[2.83 2.24 2.   2.24 3.61 3.61]", "[2 1 3] [0 0 1]"],
 [None, {"hl": [1, 2, 3, 4]}, {"hl": [5]}, {"hl": [6], "out": 1}, {"hl": [7]}, {"hl": [8], "out": 2}], ch="The program")
code("With scikit-learn", ["In practice, scikit learn does this for you.",
 "The class is k neighbors classifier. The setting n neighbors is our k.",
 "Fit stores the six points.",
 "Predict returns class zero, as we found by hand.",
 "And predict proba returns the share of the vote: two thirds for class zero, and one third for class one."],
 ["from sklearn.neighbors import (", "    KNeighborsClassifier)", "knn = KNeighborsClassifier(n_neighbors=3)", "knn.fit(X, y)", "print(knn.predict([new]))", "print(knn.predict_proba([new]).round(2))"], ["[0]", "[[0.67 0.33]]"],
 [None, {"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4], "out": 1}, {"hl": [5], "out": 2}], ch="With scikit-learn", pre=KN)
tips(["Result: class 0, by a vote of 2 to 1", "Tip: use an odd k with two classes, to avoid ties", "Tip: the probability is the share of the vote"],
 ["The result: class zero, by a vote of two to one.",
  "A tip. With two classes, use an odd k. Then the vote can never be a tie.",
  "Another tip. The probability is just the share of the vote. With k equal to three, it can only be zero, a third, two thirds, or one."])
mistakes(["Forgetting the square root, or the squares", "Expecting fit to take long: it only stores", "Using it on millions of rows without thinking"],
 ["Three mistakes to avoid.", "First, in the distance, forgetting to square the differences, or to take the root.",
  "Second, expecting fit to take a long time. It only stores the data. Predict is the slow part.",
  "Third, using nearest neighbors on millions of rows without thinking about speed."])
practice("k = 5.  The five nearest neighbours of a point\nhave the classes:  1, 0, 1, 1, 0\nWhat is the prediction?\nWhat probability does it give to class 1?",
 "Class 1: three votes against two.\nProbability: 3 / 5 = 0.6",
 ["Your turn.", "k is five. The five nearest neighbours of a point have the classes one, zero, one, one, zero. What is the prediction? And what probability does it give to class one?", "Pause and think.",
  "Class one, with a probability of zero point six.", "Three neighbours say one, and two say zero, so class one wins. And three votes out of five is zero point six."], a_at=3)

# ---------------- Lesson 2
section(2, "Choosing k, and Scaling", "the two pitfalls",
 ["Lesson 2. Choosing k, and scaling.", "Nearest neighbors is simple, but two decisions make or break it."], "Lesson 2: Choosing k, and scaling")
add("table", ["The first decision is k, and it is the complexity dial of this model.",
 "With k equal to one, each point copies its single nearest neighbour. One mislabelled example creates its own little island of wrong answers. The model follows the noise. That is overfitting.",
 "With a very large k, every prediction is a vote of almost the whole dataset, so the biggest class always wins. That is underfitting.",
 "A value in between smooths out the noise, and keeps the local pattern. As in Unit 5, you find it by cross validation."],
 ch="Choosing k", head="k is the complexity dial", cols=["k", "Behaviour", "Risk"], widths=[3.0, 5.6, 3.6],
 rows=[["1", "Copies one neighbour", "Overfitting"], ["Medium", "A local vote", "The sweet spot"], ["Very large", "The biggest class wins", "Underfitting"]])
add("bullets", ["The second decision is scaling, and it is easy to miss.",
 "Distance adds up the differences in every feature. A feature measured in large numbers produces large differences.",
 "Suppose one feature is a person's age, and another is their income. A gap of ten thousand in income swamps a gap of forty years in age.",
 "The model then listens to income only, for no better reason than its units.",
 "The cure is the standard scaler from Unit 3. After scaling, every feature has a mean of zero, and a spread of one, so each gets an equal say."],
 ch="Scaling", head="Distance needs scaled features",
 items=["Distance adds differences in every feature", "Large numbers dominate the sum", "Age 40 against income 10,000", "Cure: StandardScaler, in a pipeline"])
worked(2, "the effect of scaling", "The wine data:  178 wines, 13 measurements.\nAlcohol: about 13.  Proline: about 1,000.\nCompare k = 1, 5, 15 and 101,\nwith and without scaling.", "test accuracy, raw against scaled",
 ["Let's work through an example, with the wine data: a hundred and seventy-eight wines, and thirteen measurements.",
  "We'll compare four values of k, with and without scaling."])
code("The scales", ["First, let's look at the scales.",
 "Load the wine data, and hold out a quarter.",
 "Take two of the thirteen columns: alcohol, and proline.",
 "The alcohol values are around thirteen or fourteen.",
 "The proline values are around a thousand. A difference of a hundred in proline is ordinary. A difference of a hundred in alcohol is impossible. Without scaling, proline will decide every distance."],
 WINE + ["alcohol = data.data[:, 0]", "proline = data.data[:, 12]", "print(alcohol[:3])", "print(proline[:3])"],
 ["[14.23 13.2  13.16]", "[1065. 1050. 1185.]"],
 [None, {"hl": [8, 9, 10, 11]}, {"hl": [12, 13]}, {"hl": [14], "out": 1}, {"hl": [15], "out": 2}], ch="The scales", **SIDE)
code("Raw against scaled", ["Now the comparison.",
 "For each k, the raw model is a classifier trained directly on the measurements.",
 "The scaled model is a pipeline: a standard scaler, then the same classifier.",
 "Print k, the raw test accuracy, and the scaled test accuracy.",
 "With k equal to one: zero point seven one one raw, and a perfect one point zero scaled.",
 "Down the table, the raw model never passes zero point seven two. The scaled model stays above zero point nine three, until k reaches a hundred and one. There, both collapse: with a hundred and thirty-three training wines, a hundred and one neighbours is nearly everyone."],
 ["for k in (1, 5, 15, 101):", "    raw = KNeighborsClassifier(n_neighbors=k)", "    raw.fit(X_tr, y_tr)", "    sc = make_pipeline(", "        StandardScaler(),", "        KNeighborsClassifier(n_neighbors=k))", "    sc.fit(X_tr, y_tr)", "    print(k, round(raw.score(X_te, y_te), 3),", "          round(sc.score(X_te, y_te), 3))"],
 ["1 0.711 1.0", "5 0.667 0.933", "15 0.622 0.978", "101 0.6 0.667"],
 [None, {"hl": [1, 2]}, {"hl": [3, 4, 5, 6]}, {"hl": [7, 8]}, {"hl": [7, 8], "out": 1}, {"hl": [7, 8], "out": 4}], ch="Raw against scaled", pre=WINE)
add("table", ["Step by step. Let's read the table.",
 "The raw column is poor in every row: between zero point six and zero point seven one. The model is measuring proline, and little else.",
 "The scaled column is excellent for small and medium k: between zero point nine three and one point zero.",
 "Scaling alone lifted the accuracy by about thirty points. No other change in this course has done so much with one line.",
 "And the last row shows underfitting: with k at a hundred and one, even the scaled model falls to zero point six six seven."],
 ch="Step by step", head="Step by step: raw against scaled", cols=["k", "Raw", "Scaled", "Reading"], widths=[2.0, 2.6, 2.6, 5.0],
 rows=[["1", "0.711", "1.000", "Scaling fixes it"], ["5", "0.667", "0.933", "Scaling fixes it"], ["15", "0.622", "0.978", "Scaling fixes it"], ["101", "0.600", "0.667", "k too large: underfitting"]])
tips(["Result: about 0.7 raw, about 0.95 scaled", "Tip: always scale before a distance-based model", "Tip: choose k by cross-validation"],
 ["The result: about zero point seven raw, and about zero point nine five scaled.",
  "A tip. Always scale the features before a model that is based on distance.",
  "Another tip. Choose k by cross validation. A perfect test score with k equal to one, on forty-five wines, is partly luck."])
mistakes(["Skipping the scaler", "Fitting the scaler before the split", "Choosing k = 1 because its training score is 1.0"],
 ["Three mistakes to avoid.", "First, skipping the scaler.",
  "Second, fitting the scaler on all the data, before the split. Put it in a pipeline, and it learns from the training part only.",
  "Third, choosing k equal to one because its training score is perfect. It always is: every training point is its own nearest neighbour."])
practice("Two features:  height in metres (1.5 to 2.0)\nand weight in grams (50,000 to 100,000).\nYou run k-nearest neighbors without scaling.\nWhich feature decides the neighbours?  Why?",
 "Weight: its differences are in the thousands,\nheight differences are below 1.",
 ["Your turn.", "There are two features: height in metres, between one point five and two, and weight in grams, between fifty thousand and a hundred thousand. You run nearest neighbors without scaling. Which feature decides the neighbours? And why?", "Pause and think.",
  "Weight decides almost everything.", "Its differences are in the thousands, while height differences are less than one. In the distance, height is invisible. After scaling, both would count equally."], a_at=3)

# ---------------- Lesson 3
section(3, "The k-Means Algorithm", "finding groups without labels",
 ["Lesson 3. The k means algorithm.", "Every model in this course so far has learned from labelled examples. Now we take the labels away."], "Lesson 3: The k-means algorithm")
add("compare", ["There are two great families of machine learning.",
 "In supervised learning, every training example comes with the right answer.",
 "The model learns to predict that answer. Regression and classification are both supervised.",
 "You can measure success directly, against the known answers.",
 "In unsupervised learning, there are no answers. There are only the features.",
 "The model looks for structure. The most common task is clustering: finding groups of similar examples.",
 "Success is harder to measure, because nobody has told you what the right groups are."],
 ch="Two families", head="Supervised and unsupervised", left=dict(title="Supervised", items=["Examples with answers", "Predict the answer", "Easy to score"]), right=dict(title="Unsupervised", items=["Features only, no answers", "Find structure: clusters", "Harder to score"]))
add("bullets", ["Why would you cluster?",
 "A shop groups its customers by buying habits, and designs an offer for each group.",
 "A biologist groups cells by the genes they use, and discovers a new cell type.",
 "A bank groups ordinary transactions, so that the odd ones stand out.",
 "In each case, nobody labelled the data first. Labels are expensive. Unlabelled data is everywhere."],
 ch="Why cluster?", head="What clustering is for",
 items=["Customers: groups with similar habits", "Biology: discovering cell types", "Finance: making the odd ones stand out", "Labels are expensive, data is not"])
add("flow", ["K means is the classic clustering algorithm. You choose k, the number of clusters, and it repeats two steps.",
 "Start with k centres, placed at random.",
 "The assign step: give each point to its nearest centre.",
 "The update step: move each centre to the mean of the points it was given. That is where the name comes from.",
 "Repeat the two steps until nothing changes. The centres have then settled in the middle of their groups."],
 ch="The algorithm", head="k-means: two steps, repeated", steps=["1. Place k\ncentres", "2. Assign\nto nearest", "3. Move\nto the mean", "4. Repeat"], note="Assign, update, assign, update ...", at=[1, 2, 3, 4, 4])
worked(3, "k-means by hand", "Six numbers on a line:  1, 2, 3, 10, 11, 12\nk = 2.  Start the centres at 1 and 2.\nRun the two steps until nothing changes.", "assign, then update",
 ["Let's work through an example, small enough to do by hand. Six numbers on a line: one, two, three, ten, eleven, twelve.",
  "We want two clusters, and we start with two badly placed centres, at one and two. Let's run the algorithm."])
add("table", ["Step by step. Round one, the assign step. The point one is nearest to the centre at one. Every other point, from two up to twelve, is nearer to the centre at two.",
 "Round one, the update step. The first centre keeps its single point, and stays at one. The second centre moves to the mean of two, three, ten, eleven, and twelve. That is thirty-eight over five: seven point six.",
 "Round two, assign. With centres at one and seven point six, the points one, two, and three are now nearer to the first. Ten, eleven, and twelve are nearer to the second.",
 "Round two, update. The centres move to the means: two, and eleven.",
 "Round three. Assigning again changes nothing, so the centres don't move. The algorithm has finished, with the two groups you would have drawn yourself."],
 ch="Step by step", head="Step by step: three rounds", cols=["Round", "Group 1", "Group 2", "New centres"], widths=[1.8, 3.0, 4.6, 3.0],
 rows=[["1", "1", "2, 3, 10, 11, 12", "1 and 7.6"], ["2", "1, 2, 3", "10, 11, 12", "2 and 11"], ["3", "1, 2, 3", "10, 11, 12", "2 and 11"]])
code("The program", ["Here is the same thing as a program.",
 "The six points, and the two starting centres.",
 "Three rounds.",
 "The assign step: the distance from every point to both centres, and then the position of the smaller one.",
 "The update step: the mean of each group.",
 "Round one: the labels are zero, then five ones, and the centres are one and seven point six.",
 "Rounds two and three: three zeros and three ones, with centres at two and eleven. The same as by hand."],
 ["import numpy as np", "p = np.array([1, 2, 3, 10, 11, 12.0])", "c = np.array([1.0, 2.0])", "for step in range(3):", "    dist = np.abs(p[:, None] - c)", "    lab = dist.argmin(axis=1)", "    c = np.array([p[lab == 0].mean(),", "                  p[lab == 1].mean()])", "    print(lab, c)"],
 ["[0 1 1 1 1 1] [1.  7.6]", "[0 0 0 1 1 1] [ 2. 11.]", "[0 0 0 1 1 1] [ 2. 11.]"],
 [None, {"hl": [1, 2]}, {"hl": [3]}, {"hl": [4, 5]}, {"hl": [6, 7]}, {"hl": [8], "out": 1}, {"hl": [8], "out": 3}], ch="The program")
tips(["Result: two groups, with centres at 2 and 11", "Tip: the result can depend on the starting centres", "Tip: so k-means is run several times: n_init"],
 ["The result: the groups are one, two, three, and ten, eleven, twelve, with centres at two and eleven.",
  "A tip. The result can depend on where the centres start. An unlucky start can end in a poor grouping.",
  "Another tip. So in practice, k means is run several times from different starts, and the best run is kept. In scikit learn, that is the setting n init."])
mistakes(["Mixing up the two k's: neighbours and clusters", "Expecting k-means to choose k for you", "Forgetting to scale: it uses distance too"],
 ["Three mistakes to avoid.", "First, mixing up the two k's. In nearest neighbors, k is a number of neighbours, and the method is supervised. In k means, k is a number of clusters, and the method is unsupervised.",
  "Second, expecting k means to choose k for you. You choose it. Lesson 5 shows how.",
  "Third, forgetting to scale. K means is built on distance, so it has the same weakness as nearest neighbors."])
practice("Points on a line:  2, 4, 9, 11\nCentres at 3 and 8.\nDo one assign step and one update step.\nWhere are the new centres?",
 "Groups: (2, 4) and (9, 11).\nNew centres: 3 and 10.",
 ["Your turn.", "Four points on a line: two, four, nine, and eleven. The centres are at three and eight. Do one assign step, and one update step. Where are the new centres?", "Pause and think.",
  "At three, and ten.", "Two and four are nearer to three. Nine and eleven are nearer to eight. The mean of two and four is three, so that centre stays. The mean of nine and eleven is ten, so the other moves from eight to ten."], a_at=3)

# ---------------- Lesson 4
section(4, "k-Means in scikit-learn", "cluster real data",
 ["Lesson 4. K means in scikit learn.", "Let's run the algorithm on real data, and then check it against labels that we hid from it."], "Lesson 4: k-means in scikit-learn")
add("table", ["The class is called K means, and it follows the pattern you know.",
 "N clusters is k. N init is the number of restarts.",
 "After fit, cluster centers holds the final centres.",
 "Labels holds the cluster number of every training point.",
 "And predict gives the cluster of a new point: simply the nearest centre. Notice that fit takes only X. There is no y."],
 ch="KMeans", head="KMeans in scikit-learn", cols=["Part", "What it is"], widths=[4.6, 7.6],
 rows=[["KMeans(n_clusters=3)", "k: the number of clusters"], ["cluster_centers_", "The final centres"], ["labels_", "The cluster of each point"], ["predict(new)", "The nearest centre"]])
worked(4, "cluster the iris flowers", "150 iris flowers.  Hide the species.\nUse two features: petal length and width.\nAsk k-means for 3 clusters.\nDo they match the three species?", "fit on X only, then compare",
 ["Let's work through an example. We'll take the hundred and fifty iris flowers, and hide the species.",
  "We'll give k means only the petal length and the petal width, ask for three clusters, and then see whether the clusters match the species."])
code("The program", ["Here is the program.",
 "Load the flowers, and keep two columns: the petal length, and the petal width. The species are never passed to the model.",
 "Ask for three clusters, with ten restarts, and fit.",
 "Here are the three centres. One is at a petal length of four point two seven, one at one point four six, and one at five point six. Small, medium, and large petals.",
 "And the sizes of the clusters: fifty-two, fifty, and forty-eight flowers. Almost three equal groups."],
 IR + KM + ["print(km.cluster_centers_.round(2))", "print(np.bincount(km.labels_))"],
 ["[[4.27 1.34]", " [1.46 0.25]", " [5.6  2.04]]", "[52 50 48]"],
 [None, {"hl": [3, 4]}, {"hl": [5, 6, 7]}, {"hl": [8], "out": 3}, {"hl": [9], "out": 4}], ch="The program", **SIDE)
plot("The three clusters", ["Here are the flowers, plotted by petal length and petal width. Every third flower is shown.",
 "K means found this group first: the small petals, far from the rest.",
 "Then the medium petals.",
 "And the large petals. These last two groups touch, and that is where any mistakes will be.",
 "The three centres sit in the middle of their groups."],
 xr=[0, 7, 1], yr=[0, 3, 0.5], xl=6.4, yl=4.4, xlabel="petal length", ylabel="petal width",
 points=PTS + PB + PC + CEN, show0=dict(points=list(range(NB))),
 steps=[None, {"note": "Cluster 1: small petals"}, {"points": list(range(NB, NC)), "note": "Cluster 2: medium petals"}, {"points": list(range(NC, NC + len(PC))), "note": "Cluster 3: large petals"}, {"points": [NC + len(PC), NC + len(PC) + 1, NC + len(PC) + 2], "note": "Red: the three centres"}])
code("Checking against the species", ["Now let's bring back the species, only to check.",
 "For each species, count how its fifty flowers were spread over the three clusters.",
 "All fifty setosa are in cluster one.",
 "Forty-eight versicolor are in cluster zero, and two are in cluster two.",
 "Forty-six virginica are in cluster two, and four are in cluster zero. So a hundred and forty-four of the hundred and fifty flowers were grouped with their own species, by a model that never saw a species name.",
 "And predict places a new flower, with small petals, in cluster one."],
 ["for s in range(3):", "    inside = km.labels_[data.target == s]", "    print(data.target_names[s],", "          np.bincount(inside, minlength=3))", "print(km.predict([[1.5, 0.3]]))"],
 ["setosa [ 0 50  0]", "versicolor [48  0  2]", "virginica [ 4  0 46]", "[1]"],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [2, 3], "out": 1}, {"hl": [2, 3], "out": 2}, {"hl": [2, 3], "out": 3}, {"hl": [4], "out": 4}], ch="Checking against the species", pre=IR + KM)
add("table", ["Step by step. Let's read the table of counts.",
 "Setosa: fifty out of fifty in one cluster. A perfect match.",
 "Versicolor: forty-eight in one cluster, and two strays.",
 "Virginica: forty-six in one cluster, and four strays.",
 "Six flowers out of a hundred and fifty ended up in the neighbouring group, exactly where the two groups touch. And notice that the cluster numbers mean nothing. Cluster one is not species one. K means numbers its groups in whatever order it finds them."],
 ch="Step by step", head="Step by step: clusters against species", cols=["Species", "Cluster 0", "Cluster 1", "Cluster 2"], widths=[3.6, 2.8, 2.8, 2.8],
 rows=[["setosa", "0", "50", "0"], ["versicolor", "48", "0", "2"], ["virginica", "4", "0", "46"]])
tips(["Result: 144 of 150 flowers match their species", "Tip: cluster numbers are arbitrary names", "Tip: look at the centres to understand each group"],
 ["The result: a hundred and forty-four of the hundred and fifty flowers match their species.",
  "A tip. Cluster numbers are arbitrary names. Never compare them directly with class numbers.",
  "Another tip. Look at the centres. They describe a typical member of each group."])
mistakes(["Passing y to fit: clustering uses X only", "Calling the agreement with labels 'accuracy'", "Expecting clusters to match classes every time"],
 ["Three mistakes to avoid.", "First, thinking that fit needs y. Clustering uses X only.",
  "Second, treating the agreement with labels as an accuracy. In real clustering, there are no labels to check against.",
  "Third, expecting clusters to match classes every time. They matched here, because the species really do differ in petal size. Clusters reflect the features you give, not the labels you have in mind."])
practice("KMeans has centres at (1.5, 0.3) and (5.0, 1.8).\nA new flower measures (4.6, 1.5).\nWhich cluster does predict return?  Why?",
 "The second: (5.0, 1.8) is the nearest centre.",
 ["Your turn.", "A k means model has centres at one point five, zero point three, and at five point zero, one point eight. A new flower measures four point six, one point five. Which cluster does predict return? And why?", "Pause and think.",
  "The second cluster.", "Predict returns the nearest centre. The new flower is less than half a unit from the second centre, and more than three units from the first."], a_at=3)

# ---------------- Lesson 5
section(5, "How Many Clusters?", "inertia and the elbow",
 ["Lesson 5. How many clusters?", "We asked for three clusters, because we secretly knew there were three species. Usually, you don't know. So how do you choose k?"], "Lesson 5: How many clusters?")
add("big", ["K means scores itself with a number called the inertia.",
 "For every point, take the distance to its own centre, and square it. Add them all up.",
 "A low inertia means tight clusters. K means tries to make it as small as possible. But there is a catch: more clusters always give a lower inertia. With one cluster per point, it is zero. So you can't simply pick the k with the lowest value."],
 ch="Inertia", head="Inertia: how tight are the clusters?", text="inertia  =  sum of (distance to own centre)²", sub="lower = tighter.     More clusters always lower it", sc=0.85)
plot("The elbow", ["Instead, plot the inertia against k, and look at the shape. These are the real values for the iris petals.",
 "From one cluster to two, the inertia falls from five hundred and fifty-one to eighty-six. An enormous gain.",
 "From two to three, it falls to thirty-one. Still a clear gain.",
 "After that, the curve is nearly flat. Each extra cluster buys very little.",
 "The bend in the curve is called the elbow, and it marks a sensible k. Here, the elbow is at two or three."],
 xr=[0, 7, 1], yr=[0, 600, 100], xl=6.2, yl=4.4, xlabel="k", ylabel="inertia",
 points=[dict(p=[1, 550.9], col=0), dict(p=[2, 86.4], col=0, label="86", dir="UR"), dict(p=[3, 31.4], col=4, label="31", dir="UR"), dict(p=[4, 19.5], col=0), dict(p=[5, 13.9], col=0), dict(p=[6, 11.0], col=0)],
 segs=[dict(a=[1, 550.9], b=[2, 86.4], col=0), dict(a=[2, 86.4], b=[3, 31.4], col=0), dict(a=[3, 31.4], b=[4, 19.5], col=0), dict(a=[4, 19.5], b=[5, 13.9], col=0), dict(a=[5, 13.9], b=[6, 11.0], col=0)],
 show0=dict(points=[0]),
 steps=[None, {"points": [1], "segs": [0]}, {"points": [2], "segs": [1]}, {"points": [3, 4, 5], "segs": [2, 3, 4]}, {"note": "The elbow: k = 2 or 3"}])
add("bullets", ["The elbow is a guide, not a proof.",
 "Sometimes the curve bends smoothly, and there is no clear elbow.",
 "So combine it with what you know. If the business can only run three campaigns, three customer groups is the useful answer.",
 "Look at the clusters themselves. Do the groups make sense to someone who knows the subject?",
 "In clustering, there is often no single right answer. There are more useful answers, and less useful ones."],
 ch="A guide, not a proof", head="The elbow is a guide",
 items=["Sometimes there is no clear elbow", "Use what you know about the problem", "Check that the groups make sense", "Often there is no single right k"])
worked(5, "find the elbow", "The iris petals again, with no labels.\nRun k-means for k = 1 to 6.\nPrint the inertia each time.\nWhere is the elbow?", "the drop from each k to the next",
 ["Let's work through an example, with the iris petals again, and no labels.",
  "We'll run k means for every k from one to six, print the inertia each time, and look for the elbow."])
code("The program", ["Here is the program.",
 "Loop over k, from one to six.",
 "Fit k means with that many clusters.",
 "Inertia holds the score of the fitted model.",
 "Five hundred and fifty point nine, then eighty-six point four, then thirty-one point four.",
 "And then nineteen point five, thirteen point nine, and eleven. The big drops are over after k equals three."],
 ["for k in range(1, 7):", "    km = KMeans(n_clusters=k, n_init=10,", "                random_state=0).fit(X)", "    print(k, round(km.inertia_, 1))"],
 ["1 550.9", "2 86.4", "3 31.4", "4 19.5", "5 13.9", "6 11.0"],
 [None, {"hl": [0]}, {"hl": [1, 2]}, {"hl": [3]}, {"hl": [3], "out": 3}, {"hl": [3], "out": 6}], ch="The program", pre=IR)
add("table", ["Step by step. Let's compute the drop at each step.",
 "From one to two clusters, the inertia falls by four hundred and sixty-four. That is eighty-four percent of the total.",
 "From two to three, it falls by fifty-five. Still more than half of what was left.",
 "From three to four, by twelve. From four to five, by less than six.",
 "So the curve bends sharply at two, and again, more gently, at three. Two clusters separate the small petals from the rest. Three clusters also split the rest in two. Both are defensible, and knowing that there are three species settles it."],
 ch="Step by step", head="Step by step: the drop at each step", cols=["k", "Inertia", "Drop from the k before"], widths=[2.0, 3.6, 6.6],
 rows=[["1", "550.9", ""], ["2", "86.4", "464.5"], ["3", "31.4", "55.0"], ["4", "19.5", "11.9"], ["5", "13.9", "5.6"]])
tips(["Result: the elbow is at k = 2 or 3", "Tip: look for the last big drop", "Tip: use the elbow together with what you know"],
 ["The result: the elbow is at k equals two or three.",
  "A tip. Look for the last big drop. After it, extra clusters are not worth their cost.",
  "Another tip. Use the elbow together with what you know about the problem."])
mistakes(["Picking the k with the lowest inertia", "Comparing inertia between different datasets", "Treating the elbow as an exact answer"],
 ["Three mistakes to avoid.", "First, picking the k with the lowest inertia. That is always the largest k you tried.",
  "Second, comparing inertia between different datasets, or before and after scaling. The number depends on the units.",
  "Third, treating the elbow as an exact answer."])
practice("Inertia for k = 1 to 5:\n900,  400,  120,  100,  90\nWhere is the elbow?",
 "At k = 3: the drops are 500, 280, then only 20.",
 ["Your turn.", "The inertia for k from one to five is nine hundred, four hundred, a hundred and twenty, a hundred, and ninety. Where is the elbow?", "Pause and think.",
  "At k equals three.", "The drops are five hundred, then two hundred and eighty, and then only twenty and ten. The last big drop takes you to three clusters."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 7 together with one complete program.", "We'll look at the wine data twice: first with no labels, and then with them."],
 ch="Putting Unit 7 together: wines, twice", tag="Putting Unit 7 together", color="#ffd166", title="Wines, With and Without Labels", sub="discover groups, then classify")
add("flow", ["Here is the plan. The wine data has a hundred and seventy-eight wines, from three growers, with thirteen measurements each.",
 "Step one. Scale the measurements. Both methods depend on distance. Lesson 2.",
 "Step two. Hide the growers, and ask k means for three clusters. Then compare the clusters with the growers. Lessons 3 and 4.",
 "Step three. Bring the labels back, and tune a nearest neighbors classifier with a grid search. Lessons 1 and 2.",
 "Step four. Classify one wine both ways."],
 ch="The plan", head="The plan: discover, then classify", steps=["1. Scale", "2. k-means:\nno labels", "3. Neighbours:\nwith labels", "4. One wine,\nboth ways"], note="178 wines, 13 measurements, 3 growers", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: discover", ["Part one: discover the groups.",
 "Load the wines, and scale all thirteen measurements.",
 "Ask k means for three clusters. The growers are not passed in.",
 "The clusters hold sixty-five, fifty-one, and sixty-two wines.",
 "Now the check. All fifty-nine wines of grower zero are in cluster two.",
 "Sixty-five of the seventy-one wines of grower one are in cluster zero, with six strays. And all forty-eight wines of grower two are in cluster one. So a hundred and seventy-two of the hundred and seventy-eight wines were grouped by grower, from the chemistry alone."],
 CAP1, ["[65 51 62]", "0 [ 0  0 59]", "1 [65  3  3]", "2 [ 0 48  0]"],
 [None, {"hl": [5, 6]}, {"hl": [7, 8]}, {"hl": [9], "out": 1}, {"hl": [10, 11, 12], "out": 2}, {"hl": [10, 11, 12], "out": 4}], ch="Part 1: discover", **SIDE)
code("The complete program, part 2: classify", ["Part two: classify, with the labels.",
 "Hold out a quarter of the wines for testing.",
 "The pipeline is a scaler, followed by a nearest neighbors classifier.",
 "In a pipeline, the name of a setting is the name of the step, two underscores, and the setting. We store that long name in a variable.",
 "Search seven values of k, with five fold cross validation.",
 "The best k is twenty-five, with a cross validated accuracy of zero point nine five five.",
 "And on the forty-five test wines, the accuracy is zero point nine seven eight. One wine wrong."],
 CAP2, ["25", "0.955", "0.978"],
 [None, {"hl": [5, 6, 7]}, {"hl": [8, 9]}, {"hl": [10]}, {"hl": [11, 12, 13]}, {"hl": [14, 15], "out": 2}, {"hl": [16], "out": 3}], ch="Part 2: classify", pre=CAP1[:-4], **SIDE)
code("The complete program, part 3: one wine", ["Part three: one wine, both ways.",
 "Take the first test wine.",
 "The classifier predicts grower two, and the true grower is two.",
 "Its probabilities are the shares of the twenty-five votes. Zero point nine six for grower two: twenty-four of the twenty-five neighbours. One neighbour is from grower one.",
 "Now the clustering. Scale the wine the same way, and ask k means for its cluster.",
 "Cluster one. And in part one, cluster one was the cluster that held all of grower two's wines. The two methods agree, although only one of them was ever told what a grower is."],
 ["best = search.best_estimator_", "one = X_te[:1]", "print(best.predict(one), y_te[0])", "print(best.predict_proba(one).round(2))", "scaler = StandardScaler().fit(data.data)", "print(km.predict(scaler.transform(one)))"],
 ["[2] 2", "[[0.   0.04 0.96]]", "[1]"],
 [None, {"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4, 5]}, {"hl": [5], "out": 3}], ch="Part 3: one wine", pre=CAP1[:-4] + CAP2[:-3])
add("table", ["Here are the two methods, side by side.",
 "K means used no labels. It found three groups, and a hundred and seventy-two of a hundred and seventy-eight wines sit with their own grower.",
 "Nearest neighbors used the labels. It reaches zero point nine seven eight on wines it has never seen.",
 "They answer different questions. Clustering asks: what groups are in here? Classification asks: which known group does this belong to? When you have labels, use them. When you don't, clustering is how you start."],
 ch="Two methods", head="Two methods, side by side", cols=["", "k-means", "k-nearest neighbors"], widths=[2.8, 4.4, 5.0],
 rows=[["Labels?", "None", "Needed"], ["Question", "What groups exist?", "Which group is this?"], ["Result", "172 of 178 by grower", "Test accuracy 0.978"]])
add("table", ["Here are the key terms from this unit.",
 "K nearest neighbors: classify by a vote of the closest examples.",
 "Euclidean distance: the straight line length between two points.",
 "Unsupervised learning: learning from features alone.",
 "K means: assign each point to the nearest centre, move the centres, and repeat.",
 "Inertia: how tight the clusters are.",
 "And the elbow: the bend that suggests a number of clusters."],
 ch="Key terms from Unit 7", head="Key terms from Unit 7", cols=["Term", "Meaning"], widths=[4.2, 8.0],
 rows=[["k-nearest neighbors", "A vote of the closest examples"], ["Euclidean distance", "Straight-line length between points"], ["Unsupervised learning", "Learning from features alone"], ["k-means", "Assign to nearest centre, update, repeat"], ["Inertia", "How tight the clusters are"], ["Elbow", "The bend that suggests k"]])
add("bullets", ["Here is Unit 7 in four lines.",
 "Similar examples are close together. Both methods rest on that.",
 "Nearest neighbors lets the closest examples vote.",
 "K means finds groups with no labels, by repeating two steps.",
 "And both need scaled features, and a careful choice of k."],
 ch="Unit 7 in four lines", head="Unit 7 in four lines",
 items=["Close together means alike", "Neighbours vote: supervised", "k-means groups: unsupervised", "Scale the features, choose k with care"])
practice("A streaming service has listening data\nfor a million users, and no labels.\nIt wants 'types of listener' for its playlists.\nWhich method?  What must it decide first?",
 "k-means: there are no labels.\nIt must scale the features, and choose k.",
 ["One last question for you.", "A streaming service has listening data for a million users, and no labels. It wants types of listener, to build playlists for. Which method should it use? And what must it decide first?",
  "Pause and think.", "K means.", "There are no labels, so this is unsupervised learning, and the task is clustering. Before running it, the service must scale its features, and choose the number of clusters, using the elbow and its own knowledge of how many playlists it can maintain."], a_at=3)
add("outro", ["That's Unit 7 of Machine Learning Foundations. You can classify by neighbours, and find groups without any labels.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, in Unit 8, we bring the whole course together in one complete machine learning project, from raw data to a final report."], next="Next: Unit 8, A Complete Machine Learning Project")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix", "graph"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
