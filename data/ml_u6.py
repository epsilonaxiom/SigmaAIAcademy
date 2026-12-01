from ml_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="ml_u6", course=COURSE, unit_no=6, unit="Decision Trees and Random Forests", units=UNITS,
 title="Machine Learning Foundations, Unit 6: Decision Trees and Random Forests (Gini, Feature Importance)",
 summary="Decision trees make predictions by asking a chain of simple yes-or-no questions, and random forests combine hundreds of trees into one of the most reliable models in machine learning. Learn how a tree is read from root to leaf, how the Gini impurity chooses each split, why a tree grown to full depth overfits and how to limit it, how a random forest uses bootstrap samples, random features and a majority vote to cut the variance, and how feature importance shows what a model relies on. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete scikit-learn program that tells three kinds of wine apart with a single tree and with a forest. Every program shown has been run, and its real output is on screen.",
 prev="Machine Learning Foundations, Unit 5: Overfitting and Regularization", next="Machine Learning Foundations, Unit 7: Nearest Neighbors and Clustering",
 tags="decision tree, random forest, gini impurity, decision tree classifier, random forest classifier, feature importance, bagging, bootstrap, ensemble learning, max depth, tree overfitting, machine learning foundations, scikit-learn, machine learning for beginners, Sigma AI Academy",
 hashtags="#MachineLearning #RandomForest #AI",
 thumb=("ML FOUNDATIONS  ·  UNIT 6", "DECISION TREES", "AND FORESTS", "split, vote, importance"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
IRIS = ["from sklearn.datasets import load_iris", "from sklearn.model_selection import (", "    train_test_split)", "from sklearn.tree import (", "    DecisionTreeClassifier, export_text)", "data = load_iris()", "X_tr, X_te, y_tr, y_te = train_test_split(", "    data.data, data.target, test_size=0.25,", "    random_state=0, stratify=data.target)"]
TREE = ["tree = DecisionTreeClassifier(", "    max_depth=2, random_state=0)", "tree.fit(X_tr, y_tr)"]
BC = ["from sklearn.datasets import (", "    load_breast_cancer)", "from sklearn.model_selection import (", "    train_test_split, cross_val_score)", "from sklearn.tree import (", "    DecisionTreeClassifier)", "from sklearn.ensemble import (", "    RandomForestClassifier)", "data = load_breast_cancer()", "X_tr, X_te, y_tr, y_te = train_test_split(", "    data.data, data.target, test_size=0.25,", "    random_state=0, stratify=data.target)"]
FOREST = ["forest = RandomForestClassifier(", "    n_estimators=100, random_state=0)", "forest.fit(X_tr, y_tr)"]
IMP = ["import numpy as np", "imp = forest.feature_importances_", "order = np.argsort(imp)[::-1]"]
CAP1 = ["from sklearn.datasets import load_wine", "from sklearn.model_selection import (", "    train_test_split, cross_val_score)", "from sklearn.tree import (", "    DecisionTreeClassifier)", "from sklearn.ensemble import (", "    RandomForestClassifier)", "data = load_wine()", "X_tr, X_te, y_tr, y_te = train_test_split(", "    data.data, data.target, test_size=0.25,", "    random_state=0, stratify=data.target)", "tree = DecisionTreeClassifier(random_state=0)", "tree.fit(X_tr, y_tr)", "print(len(X_tr), len(X_te))", "print(tree.get_depth(), tree.get_n_leaves())", "print(tree.score(X_tr, y_tr))", "print(round(tree.score(X_te, y_te), 3))"]
CAP2 = FOREST + ["print(forest.score(X_te, y_te))", "for m in (tree, forest):", "    s = cross_val_score(m, data.data,", "                        data.target, cv=5)", "    print(round(s.mean(), 3))"]
TG = dict(nodes={"A": [0, 1.9], "B": [-3.0, 0.1], "C": [3.0, 0.1], "D": [1.2, -1.75], "E": [4.8, -1.75]},
          edges=[["A", "B", "yes"], ["A", "C", "no"], ["C", "D", "yes"], ["C", "E", "no"]],
          labels={"A": "≤ 0.8\nwidth", "B": "setosa", "C": "≤ 1.75\nwidth", "D": "versicolor", "E": "virginica"}, nsc=1.9, note_y=-3.5)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Machine Learning Foundations, Unit 6: decision trees and random forests.",
 "Every model so far has been built from a weighted sum: a line, or a curve made from one. In this unit, we leave that behind. A decision tree predicts by asking a short chain of yes or no questions. And when you combine many trees into a forest, you get one of the most dependable models in machine learning.",
 "First, how a decision tree decides.",
 "Then how it chooses its questions.",
 "You'll see why trees overfit, and how to stop them.",
 "You'll combine many trees into a random forest.",
 "And you'll ask a forest which features matter.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 6: Decision Trees and Random Forests",
 topics=["1  How a tree decides", "2  Choosing a split", "3  Depth and overfitting", "4  Random forests", "5  Feature importance"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "How a Tree Decides", "a chain of yes or no questions",
 ["Lesson 1. How a tree decides.", "A decision tree works the way a careful person does: one simple question at a time."], "Lesson 1: How a tree decides")
add("graph", ["Here is a real decision tree. It tells three species of iris flower apart, using one measurement: the width of a petal, in centimetres.",
 "Start at the top. Is the petal width at most zero point eight? If yes, go left, and the answer is setosa.",
 "If no, go right, to a second question. Is the petal width at most one point seven five?",
 "If yes, the answer is versicolor. If no, it is virginica.",
 "That is the whole model. Two questions, three answers. To predict, you just follow the branches."],
 ch="A real tree", head="A decision tree for iris flowers", **TG,
 steps=[None, {"hl": ["A"], "done": ["B"], "edges": [["A", "B"]]}, {"hl": ["C"], "edges": [["A", "C"]]}, {"done": ["D", "E"], "edges": [["C", "D"], ["C", "E"]]}, {"note": "To predict: follow the branches from the top"}])
add("table", ["Trees come with their own vocabulary.",
 "The first question, at the top, is the root.",
 "Every question is a node, or a split. It tests one feature against one threshold.",
 "A leaf is an end point. It holds the answer.",
 "And the depth is the number of questions on the longest path. This tree has a depth of two."],
 ch="Vocabulary", head="The vocabulary of trees", cols=["Word", "Meaning"], widths=[3.2, 9.0],
 rows=[["Root", "The first question, at the top"], ["Node (split)", "One question: a feature and a threshold"], ["Leaf", "An end point, holding the answer"], ["Depth", "Questions on the longest path"]])
add("bullets", ["Why are trees so popular?",
 "You can read them. Every prediction comes with its reasons.",
 "They need no scaling. A question like, is the width at most zero point eight, doesn't care about units.",
 "They capture patterns that a straight line can't, such as, this matters only when that is high.",
 "And the same idea works for regression: a leaf then holds a number, the average of its training examples."],
 ch="Why trees?", head="Why trees are popular",
 items=["Readable: every answer has its reasons", "No feature scaling needed", "Handle patterns a line can't", "Work for regression too"])
worked(1, "train and read a tree", "The iris data:  150 flowers, 3 species.\nTrain a tree of depth 2.\nPrint its rules, and classify a flower\nwith a petal width of 1.5 cm.", "fit, export_text, then follow the rules",
 ["Let's work through an example. We'll take the iris data: a hundred and fifty flowers, of three species.",
  "We'll train a tree of depth two, print its rules, and use them to classify one flower."])
code("The program", ["Here is the program.",
 "Load the data, and hold out a quarter for testing. Stratify keeps the three species balanced in both parts.",
 "Create a decision tree classifier, limited to a depth of two, and fit it.",
 "There are a hundred and twelve training flowers, and thirty-eight test flowers.",
 "The accuracy is zero point nine six four on the training set, and zero point nine four seven on the test set. Two questions get almost every flower right."],
 IRIS + TREE + ["print(len(X_tr), len(X_te))", "print(round(tree.score(X_tr, y_tr), 3))", "print(round(tree.score(X_te, y_te), 3))"], ["112 38", "0.964", "0.947"],
 [None, {"hl": [5, 6, 7, 8]}, {"hl": [9, 10, 11]}, {"hl": [12], "out": 1}, {"hl": [13, 14], "out": 3}], ch="The program", **SIDE)
code("The rules", ["Now let's look inside.",
 "Export text turns the tree into written rules.",
 "Read it from the left. Petal width at most zero point eight: class zero, which is setosa. Otherwise, a second test at one point seven five: class one, versicolor, or class two, virginica. This is the tree from the start of the lesson.",
 "Now a new flower, with a petal width of one point five.",
 "The tree says versicolor."],
 ["rules = export_text(", "    tree, feature_names=data.feature_names)", "print(rules.rstrip())", "flower = [[5.9, 3.0, 4.2, 1.5]]", "print(data.target_names[tree.predict(flower)])"],
 ["|--- petal width (cm) <= 0.80", "|   |--- class: 0", "|--- petal width (cm) >  0.80", "|   |--- petal width (cm) <= 1.75", "|   |   |--- class: 1", "|   |--- petal width (cm) >  1.75", "|   |   |--- class: 2", "['versicolor']"],
 [None, {"hl": [0, 1, 2]}, {"hl": [2], "out": 7}, {"hl": [3], "out": 7}, {"hl": [4], "out": 8}], ch="The rules", pre=IRIS + TREE, maxh=5.6)
add("table", ["Step by step. Let's trace that flower by hand.",
 "Its petal width is one point five. The first question: is one point five at most zero point eight? No. Go right.",
 "The second question: is one point five at most one point seven five? Yes. Go left.",
 "We have reached a leaf, and it says versicolor. The same answer as the program.",
 "Notice that the other three measurements were never used. This tree found that one feature was enough."],
 ch="Step by step", head="Step by step: trace one flower", cols=["Step", "Question", "Answer", "Go"], widths=[1.6, 5.4, 2.2, 3.0],
 rows=[["1", "Is 1.5 ≤ 0.8 ?", "No", "Right"], ["2", "Is 1.5 ≤ 1.75 ?", "Yes", "Left"], ["3", "Leaf", "versicolor", "Done"]])
tips(["Result: versicolor.  Test accuracy 0.947", "Tip: print the rules to see what a tree learned", "Tip: set random_state so the tree is repeatable"],
 ["The result: versicolor, and a test accuracy of zero point nine four seven.",
  "A tip. Print the rules. It is the fastest way to see what a tree has learned.",
  "Another tip. Set random state, so that you get the same tree on every run."])
mistakes(["Scaling features for a tree: it is not needed", "Reading 'feature unused' as 'feature useless'", "Trusting a deep tree without a test set"],
 ["Three mistakes to avoid.", "First, scaling the features for a tree. It does no harm, but it is not needed.",
  "Second, reading an unused feature as a useless one. Another feature may simply carry the same information.",
  "Third, trusting a deep tree without a test set. We'll see why in lesson 3."])
practice("Use the tree's rules.\nFlower A:  petal width 0.3 cm\nFlower B:  petal width 2.1 cm\nWhat does the tree predict for each?",
 "A: 0.3 ≤ 0.8, so setosa.\nB: 2.1 > 0.8 and 2.1 > 1.75, so virginica.",
 ["Your turn.", "Use the tree's rules. Flower A has a petal width of zero point three centimetres. Flower B has a petal width of two point one. What does the tree predict for each?", "Pause and think.",
  "Setosa, and virginica.", "Zero point three is at most zero point eight, so flower A stops at the first leaf: setosa. Two point one fails both tests, so flower B ends at the last leaf: virginica."], a_at=3)

# ---------------- Lesson 2
section(2, "Choosing a Split", "the Gini impurity",
 ["Lesson 2. Choosing a split.", "The tree picked petal width, and a threshold of zero point eight. Nobody told it to. So how did it choose?"], "Lesson 2: Choosing a split")
add("bullets", ["The goal of every split is purity.",
 "A group is pure when all its examples belong to one class. A pure group needs no more questions.",
 "A group is impure when the classes are mixed.",
 "A good question takes a mixed group, and produces two groups that are each purer.",
 "So the tree needs a number that measures how mixed a group is. The usual one is the Gini impurity."],
 ch="Purity", head="A good split makes purer groups",
 items=["Pure: one class only", "Impure: classes mixed together", "Good question: two purer groups", "Needed: a number for 'how mixed'"])
add("big", ["Here is the formula.",
 "Take the fraction of each class in the group. Square each fraction, add the squares, and subtract the total from one.",
 "If the group is pure, one fraction is one, and the Gini is zero. If two classes are split half and half, it is zero point five, the worst case for two classes. The lower, the purer."],
 ch="The Gini impurity", head="The Gini impurity", text="Gini  =  1 − (sum of fraction²)", sub="0 = pure.     0.5 = two classes, half and half", sc=0.85)
add("table", ["Three quick examples, each with ten items.",
 "Ten of one class, none of the other. The fractions are one and zero. One minus one is zero. Pure.",
 "Eight and two. The fractions are zero point eight and zero point two. Their squares are zero point six four and zero point zero four. One minus zero point six eight is zero point three two.",
 "Five and five. The squares are zero point two five each. One minus zero point five is zero point five. As mixed as it gets."],
 ch="Three examples", head="Three examples", cols=["Group", "Calculation", "Gini"], widths=[3.2, 6.0, 3.0],
 rows=[["10 and 0", "1 − 1² − 0²", "0"], ["8 and 2", "1 − 0.64 − 0.04", "0.32"], ["5 and 5", "1 − 0.25 − 0.25", "0.5"]])
add("flow", ["Here is how a tree is built.",
 "Take every feature, and every possible threshold. Each pair is a candidate question.",
 "For each candidate, compute the Gini of the two groups it makes, weighted by their sizes.",
 "Keep the question with the lowest result.",
 "Then repeat the whole search inside each of the two groups, until the groups are pure, or a limit is reached."],
 ch="Building a tree", head="How a tree is built", steps=["1. Try every\nquestion", "2. Weighted\nGini", "3. Keep\nthe lowest", "4. Repeat in\neach group"], note="One greedy step at a time: no going back", at=[1, 2, 3, 4, 4])
worked(2, "which question is better?", "10 customers:  6 buy,  4 do not.\nQuestion A:  'visited before?'\n   yes: 4 buy, 0 not.     no: 2 buy, 4 not\nQuestion B:  'over 30?'\n   yes: 3 buy, 2 not.     no: 3 buy, 2 not", "weighted Gini of each question",
 ["Let's work through an example. A shop has ten customers. Six buy, and four do not. We have two candidate questions.",
  "Question A, visited before, gives a group of four buyers, and a group with two buyers and four others. Question B, over thirty, gives two identical groups of three and two. Which question should the tree ask?"])
add("table", ["Step by step. First, the group before any split. Six and four. One, minus zero point three six, minus zero point one six, is zero point four eight.",
 "Question A, the yes group: four and zero. It is pure. Gini zero.",
 "Question A, the no group: two and four, out of six. The fractions are a third and two thirds. The Gini is zero point four four four.",
 "Now weight them by size. Four customers out of ten are in the first group, and six out of ten in the second. Zero point four times zero, plus zero point six times zero point four four four, is zero point two six seven.",
 "Question B: both groups are three and two, which gives zero point four eight each. The weighted result is zero point four eight. Exactly where we started.",
 "Question A lowers the impurity from zero point four eight to zero point two six seven. Question B changes nothing. The tree asks question A."],
 ch="Step by step", head="Step by step: the weighted Gini", cols=["Group", "Calculation", "Gini"], widths=[3.4, 6.0, 2.8],
 rows=[["Before: 6 and 4", "1 − 0.36 − 0.16", "0.48"], ["A, yes: 4 and 0", "1 − 1 − 0", "0"], ["A, no: 2 and 4", "1 − 0.111 − 0.444", "0.444"], ["A, weighted", "0.4 × 0 + 0.6 × 0.444", "0.267"], ["B, weighted", "0.5 × 0.48 + 0.5 × 0.48", "0.48"]])
code("The program", ["Here is the same calculation as a program.",
 "A function for the Gini of a group with two classes.",
 "Before the split: zero point four eight.",
 "The weighted Gini of each question.",
 "Zero point two six seven for A, and zero point four eight for B. The same as by hand."],
 ["def gini(a, b):", "    n = a + b", "    return 1 - (a / n) ** 2 - (b / n) ** 2", "print(round(gini(6, 4), 3))", "split_a = 0.4 * gini(4, 0) + 0.6 * gini(2, 4)", "split_b = 0.5 * gini(3, 2) + 0.5 * gini(3, 2)", "print(round(split_a, 3), round(split_b, 3))"], ["0.48", "0.267 0.48"],
 [None, {"hl": [0, 1, 2]}, {"hl": [3], "out": 1}, {"hl": [4, 5]}, {"hl": [6], "out": 2, "note": "A wins: the lower, the better"}], ch="The program")
code("Inside the iris tree", ["The iris tree from lesson 1 stores these same numbers.",
 "The first line prints how many training flowers reach each node. The second prints each node's Gini.",
 "The root holds all one hundred and twelve flowers, of three species in equal parts. Its Gini is zero point six six seven.",
 "The first split sends thirty-seven flowers to a leaf with a Gini of zero: pure setosa. The other seventy-five have a Gini of zero point five: two species, half and half.",
 "The second split leaves two groups, of thirty-nine and thirty-six, with Ginis of zero point one four and zero point zero five. Almost pure."],
 ["print(tree.tree_.n_node_samples)", "print(tree.tree_.impurity.round(3))"], ["[112  37  75  39  36]", "[0.667 0.    0.5   0.142 0.054]"],
 [None, {"hl": [0, 1]}, {"out": 2}, {"out": 2}, {"out": 2, "note": "From 0.667 down to nearly 0, in two questions"}], ch="Inside the iris tree", pre=IRIS + TREE)
tips(["Result: A gives 0.267, B gives 0.48.  Ask A", "Tip: lower weighted Gini means a better question", "Tip: a pure group has a Gini of 0"],
 ["The result: question A gives zero point two six seven, and question B gives zero point four eight. The tree asks A.",
  "A tip. A lower weighted Gini means a better question.",
  "Another tip. A pure group has a Gini of zero, and the tree stops splitting it."])
mistakes(["Forgetting to weight the groups by their size", "Thinking the tree plans several steps ahead", "Expecting Gini above 0.5 with two classes"],
 ["Three mistakes to avoid.", "First, forgetting to weight the two groups by their size.",
  "Second, thinking the tree plans ahead. It is greedy. It takes the best question now, and never revises it.",
  "Third, expecting a Gini above zero point five with two classes. That is the maximum."])
practice("A group holds 10 emails:\n9 are spam,  1 is not.\nWhat is its Gini impurity?",
 "1 − 0.9² − 0.1²  =  1 − 0.81 − 0.01  =  0.18",
 ["Your turn.", "A group holds ten emails. Nine are spam, and one is not. What is its Gini impurity?", "Pause and think.",
  "Zero point one eight.", "The fractions are zero point nine and zero point one. Their squares are zero point eight one and zero point zero one. One minus zero point eight two is zero point one eight. A low number, because the group is nearly pure."], a_at=3)

# ---------------- Lesson 3
section(3, "Depth and Overfitting", "when a tree memorises",
 ["Lesson 3. Depth and overfitting.", "A tree will keep asking questions for as long as you let it. That is its great weakness."], "Lesson 3: Depth and overfitting")
add("bullets", ["Think about what happens with no limit.",
 "The tree splits until every leaf is pure. In the end, a leaf may hold a single training example.",
 "The training accuracy is then a perfect one point zero. The tree has memorised the data, noise included.",
 "That is the overfitting of Unit 5. A full tree is a model with low bias, and high variance.",
 "The cure is also the same: restrain the model. For a tree, that means limiting its growth."],
 ch="A tree with no limit", head="A tree with no limit",
 items=["Splits until every leaf is pure", "Training accuracy: a perfect 1.0", "It has memorised the noise", "Low bias, high variance: overfitting"])
add("table", ["Scikit learn gives you several brakes.",
 "Max depth limits the number of questions on any path. It is the most used.",
 "Min samples leaf says that every leaf must hold at least this many examples. It prevents leaves built for one odd case.",
 "Max leaf nodes limits the total number of leaves.",
 "These are hyperparameters, so you choose them the way you chose alpha in Unit 5: with a grid search and cross validation."],
 ch="The brakes", head="Brakes for a tree", cols=["Setting", "What it limits"], widths=[4.4, 7.8],
 rows=[["max_depth", "Questions on any path"], ["min_samples_leaf", "Smallest allowed leaf"], ["max_leaf_nodes", "Total number of leaves"]])
worked(3, "how deep should it go?", "The breast cancer data:  569 tumours,\n30 measurements, benign or malignant.\nTrain trees of depth 1, 2, 3, 4, and no limit.\nCompare leaves, training and test accuracy.", "watch the gap, as in Unit 5",
 ["Let's work through an example. We'll use the breast cancer data from Unit 3: five hundred and sixty-nine tumours, with thirty measurements each.",
  "We'll train trees of depth one, two, three, four, and with no limit, and compare their training and test accuracy."])
code("The program", ["Here is the program.",
 "Load the data, and hold out a quarter.",
 "For each depth, train a tree. None means no limit.",
 "Print the depth, the number of leaves, the training accuracy, and the test accuracy.",
 "With depth one, a single question already gets zero point eight eight eight on the test set.",
 "With depth three, eight leaves, the test accuracy peaks at zero point nine one six.",
 "With no limit, the tree grows eighteen leaves, and its training accuracy reaches one point zero. But the test accuracy falls back to zero point nine zero two."],
 BC[:6] + BC[8:] + ["for d in (1, 2, 3, 4, None):", "    t = DecisionTreeClassifier(", "        max_depth=d, random_state=0)", "    t.fit(X_tr, y_tr)", "    a = round(t.score(X_tr, y_tr), 3)", "    b = round(t.score(X_te, y_te), 3)", "    print(d, t.get_n_leaves(), a, b)"],
 ["1 2 0.93 0.888", "2 4 0.932 0.888", "3 8 0.977 0.916", "4 13 0.986 0.909", "None 18 1.0 0.902"],
 [None, {"hl": [6, 7, 8, 9]}, {"hl": [10, 11, 12, 13]}, {"hl": [14, 15, 16]}, {"hl": [16], "out": 1}, {"hl": [16], "out": 3}, {"hl": [16], "out": 5}], ch="The program", **SIDE)
add("table", ["Step by step. Let's read the table.",
 "Depths one and two: the two accuracies are close, around zero point nine. The tree is simple, and honest.",
 "Depth three: the best test accuracy, zero point nine one six.",
 "Depth four, and no limit: the training accuracy keeps climbing to a perfect score, while the test accuracy slips. The gap grows from four points to ten.",
 "It is the complexity curve of Unit 5 again. And notice how small and jumpy the differences are. A single tree is an unstable model. The next lesson fixes that."],
 ch="Step by step", head="Step by step: the gap grows", cols=["Depth", "Leaves", "Train", "Test", "Gap"], widths=[2.4, 2.2, 2.4, 2.4, 2.4],
 rows=[["1", "2", "0.930", "0.888", "0.042"], ["2", "4", "0.932", "0.888", "0.044"], ["3", "8", "0.977", "0.916", "0.061"], ["4", "13", "0.986", "0.909", "0.077"], ["No limit", "18", "1.000", "0.902", "0.098"]])
tips(["Result: depth 3 is best here, with 0.916", "Tip: a training accuracy of 1.0 is a warning sign", "Tip: choose the depth with a grid search"],
 ["The result: depth three is best here, with zero point nine one six.",
  "A tip. For a tree, a training accuracy of one point zero is a warning sign, not a success.",
  "Another tip. Choose the depth with a grid search and cross validation, exactly as in Unit 5."])
mistakes(["Leaving every setting at its default", "Reading a perfect training score as a good model", "Choosing the depth on the test set"],
 ["Three mistakes to avoid.", "First, leaving every setting at its default. By default, a tree grows without limit.",
  "Second, reading a perfect training score as a good model.",
  "Third, choosing the depth on the test set."])
practice("A tree has 400 leaves.\nTraining accuracy 1.00,   test accuracy 0.78\nWhat is wrong?  Name two settings to change.",
 "Overfitting: it memorised the training set.\nLower max_depth, or raise min_samples_leaf.",
 ["Your turn.", "A tree has four hundred leaves. Its training accuracy is one point zero, and its test accuracy is zero point seven eight. What is wrong? And name two settings you could change.", "Pause and think.",
  "It is overfitting.", "The tree has memorised its training set. Lower the max depth, or raise min samples leaf, and choose the value by cross validation."], a_at=3)

# ---------------- Lesson 4
section(4, "Random Forests", "many trees, one vote",
 ["Lesson 4. Random forests.", "One tree is unstable. Change a few training examples, and you may get a very different tree. So don't rely on one."], "Lesson 4: Random forests")
add("bullets", ["The idea is old, and it works far beyond machine learning.",
 "Ask one person to guess the weight of an ox, and the guess may be far off.",
 "Ask a large crowd, and average the guesses. The errors point in different directions, and they cancel.",
 "But this only works if the people think independently. A crowd that copies one person is no better than that person.",
 "So a forest needs many trees, and the trees must differ from one another. A model built from many models is called an ensemble."],
 ch="The wisdom of crowds", head="The wisdom of crowds",
 items=["One guess can be far off", "Many guesses: the errors cancel", "Only if the guessers are independent", "Ensemble: a model made of models"])
add("flow", ["Here is how a random forest makes its trees different.",
 "Each tree gets its own training set: a random sample of the data, drawn with replacement. Some examples appear twice, and others not at all. This is called a bootstrap sample.",
 "At every split, the tree may only choose among a random handful of the features. So different trees are forced to ask different questions.",
 "Each tree is grown deep, with no limit.",
 "To predict, every tree votes, and the majority wins. For regression, the forest takes the average."],
 ch="How a forest is built", head="How a random forest is built", steps=["1. A random\nsample per tree", "2. Random features\nat each split", "3. Grow\ndeep trees", "4. Vote"], note="Randomness makes the trees different", at=[1, 2, 3, 4, 4])
add("table", ["Why does this beat a single tree?",
 "Each deep tree has low bias, and high variance. It overfits, in its own particular way.",
 "Averaging many of them keeps the low bias, and cancels much of the variance.",
 "The price is readability. You can print one tree. You can't read a hundred of them."],
 ch="Tree or forest?", head="One tree, or a forest?", cols=["", "One deep tree", "A forest"], widths=[3.0, 4.4, 4.8],
 rows=[["Bias", "Low", "Low"], ["Variance", "High", "Much lower"], ["Readable?", "Yes", "No"]])
worked(4, "how many trees?", "The breast cancer data again.\nForests of 1, 10 and 100 trees:\ncompare them by 5-fold cross-validation.\nThen watch 100 trees vote on one patient.", "cross-validate, then count the votes",
 ["Let's work through an example, with the breast cancer data again.",
  "We'll compare forests of one, ten, and a hundred trees by cross validation. Then we'll watch a hundred trees vote on one patient."])
code("The program", ["Here is the program.",
 "The same data, and the same split.",
 "For each size, create a random forest classifier. The number of trees is called n estimators.",
 "Score it by five fold cross validation on the training set.",
 "One tree: zero point nine two five.",
 "Ten trees: zero point nine six. A hundred trees: zero point nine five eight. Most of the gain comes early, and then the score levels off."],
 BC[:4] + BC[6:] + ["for n in (1, 10, 100):", "    f = RandomForestClassifier(", "        n_estimators=n, random_state=0)", "    s = cross_val_score(f, X_tr, y_tr, cv=5)", "    print(n, round(s.mean(), 3))"],
 ["1 0.925", "10 0.96", "100 0.958"],
 [None, {"hl": [6, 7, 8, 9]}, {"hl": [10, 11, 12]}, {"hl": [13]}, {"hl": [14], "out": 1}, {"hl": [14], "out": 3}], ch="The program", **SIDE)
code("Watching the vote", ["Now let's watch a forest vote.",
 "Train a forest of a hundred trees.",
 "Take one patient from the test set.",
 "A fitted forest keeps its trees in a list. Ask every tree for its prediction.",
 "Here are the first seven votes. Six trees say class one, which means benign. One tree says zero, malignant. The trees really do disagree.",
 "In total, ninety-two of the hundred trees vote for class one.",
 "So the forest predicts one, and the true answer is one. On the whole test set, the forest scores zero point nine four four. The best single tree in lesson 3 scored zero point nine one six."],
 FOREST + ["one = X_te[20:21]", "votes = [int(t.predict(one)[0])", "         for t in forest.estimators_]", "print(votes[:7])", "print(sum(votes), \"of\", len(votes))", "print(forest.predict(one), y_te[20])", "print(round(forest.score(X_te, y_te), 3))"],
 ["[1, 0, 1, 1, 1, 1, 1]", "92 of 100", "[1] 1", "0.944"],
 [None, {"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4, 5]}, {"hl": [6], "out": 1}, {"hl": [7], "out": 2}, {"hl": [8, 9], "out": 4}], ch="Watching the vote", pre=BC, **SIDE)
add("table", ["Step by step. Let's put the numbers together.",
 "One tree alone, cross validated: zero point nine two five.",
 "Ten trees: zero point nine six. Thirty-five more correct answers in every thousand.",
 "A hundred trees: about the same. More trees never hurt the accuracy. They only cost time.",
 "And for our patient, the vote was ninety-two to eight. That share, zero point nine two, is also what predict proba returns. A forest's confidence is simply the share of the vote."],
 ch="Step by step", head="Step by step: trees and votes", cols=["Forest", "Cross-validated accuracy"], widths=[5.0, 7.2],
 rows=[["1 tree", "0.925"], ["10 trees", "0.960"], ["100 trees", "0.958"], ["Vote on one patient", "92 to 8, for class 1"]])
tips(["Result: 0.925, 0.96, 0.958.  Vote: 92 of 100", "Tip: 100 trees is a good default", "Tip: n_jobs=-1 trains the trees in parallel"],
 ["The result: zero point nine two five, zero point nine six, and zero point nine five eight. And the vote was ninety-two of a hundred.",
  "A tip. A hundred trees is a good default. Add more only if the score is still rising.",
  "Another tip. Set n jobs to minus one, and the trees are trained in parallel, on all your processor cores."])
mistakes(["Limiting the depth of the trees in a forest", "Expecting more trees to cause overfitting", "Forgetting random_state, then getting new scores"],
 ["Three mistakes to avoid.", "First, limiting the depth of the trees in a forest, out of habit. The forest wants deep, different trees. The vote does the restraining.",
  "Second, expecting more trees to cause overfitting. They don't.",
  "Third, forgetting random state, and getting slightly different scores on every run."])
practice("A forest of 9 trees classifies an email.\n5 trees say spam,  4 say not spam.\nWhat does the forest predict?\nHow confident is it?",
 "Spam: the majority wins.\nConfidence: 5 / 9, about 0.56. Not very sure.",
 ["Your turn.", "A forest of nine trees classifies an email. Five trees say spam, and four say not spam. What does the forest predict? And how confident is it?", "Pause and think.",
  "It predicts spam, with a confidence of about zero point five six.", "The majority wins, five to four. But five ninths is barely more than half. This is a close call, and a careful system might send such an email to a person."], a_at=3)

# ---------------- Lesson 5
section(5, "Feature Importance", "what does the model rely on?",
 ["Lesson 5. Feature importance.", "A forest is hard to read, tree by tree. But it can still tell you what it relies on."], "Lesson 5: Feature importance")
add("bullets", ["Here is the idea.",
 "Every split lowers the impurity by some amount. You computed one such amount by hand in lesson 2.",
 "For each feature, add up all the reductions it produced, over every split, in every tree.",
 "Scale the totals so that they add up to one.",
 "The result is a score for each feature. A high score means the forest leaned on that feature often, and to good effect."],
 ch="The idea", head="Feature importance",
 items=["Each split lowers the impurity", "Add up the reductions, per feature", "Scale: the scores sum to 1", "High score: the model relies on it"])
add("table", ["What is it good for, and where does it mislead?",
 "It helps you understand a model, and explain it to others.",
 "It helps you simplify: features with almost no importance can often be dropped.",
 "But when two features are strongly correlated, they share the credit, and each looks less important than it is.",
 "And importance is not cause. It says what the model uses to predict. It doesn't say what makes the outcome happen."],
 ch="Uses and limits", head="Uses and limits", cols=["", "Feature importance"], widths=[3.0, 9.2],
 rows=[["Use", "Understand and explain a model"], ["Use", "Drop features that add nothing"], ["Limit", "Correlated features share the credit"], ["Limit", "Importance is not cause"]])
worked(5, "what does the forest use?", "The forest of 100 trees from lesson 4:\n30 measurements of a tumour.\nWhich 4 matter most?\nHow good is a forest with only the top 5?", "sort the importances, then retrain",
 ["Let's work through an example, with the forest of a hundred trees from lesson 4. It was given thirty measurements of each tumour.",
  "Which four matter most? And how good is a forest that sees only the top five?"])
code("The program", ["Here is the program. The forest is already trained.",
 "Feature importances holds one score per feature.",
 "Arg sort gives the positions in increasing order. Reversing it puts the most important first.",
 "Print the top four, with their names.",
 "Worst perimeter leads, with zero point one nine five. Then worst radius, and two measures of concave points. In this dataset, worst means the largest value found in the sample. So the forest relies on the size and the outline of the largest cells."],
 IMP + ["for i in order[:4]:", "    name = data.feature_names[i]", "    print(name, round(imp[i], 3))"],
 ["worst perimeter 0.195", "worst radius 0.125", "worst concave points 0.101", "mean concave points 0.092"],
 [None, {"hl": [1]}, {"hl": [2]}, {"hl": [3, 4, 5]}, {"hl": [5], "out": 4}], ch="The program", pre=BC + FOREST)
code("Only the top five", ["Now the second question.",
 "Keep the positions of the five most important features.",
 "Train a new forest that sees only those five columns.",
 "Score it on the same five columns of the test set.",
 "Zero point nine one six. The full forest, with thirty features, scored zero point nine four four. So five measurements out of thirty carry most of the signal, but not quite all of it."],
 ["top = order[:5]", "small = RandomForestClassifier(", "    n_estimators=100, random_state=0)", "small.fit(X_tr[:, top], y_tr)", "acc = small.score(X_te[:, top], y_te)", "print(round(acc, 3))"], ["0.916"],
 [None, {"hl": [0]}, {"hl": [1, 2, 3]}, {"hl": [4]}, {"hl": [5], "out": 1, "note": "30 features: 0.944.   Top 5: 0.916"}], ch="Only the top five", pre=BC + FOREST + IMP)
add("table", ["Step by step. Let's read the scores.",
 "The top four add up to about zero point five one. Four features out of thirty do half the work.",
 "Three of the four start with worst, and two measure concave points. They are correlated, so they are sharing credit.",
 "At the other end, the weakest features score about zero point zero zero three each. The forest barely uses them.",
 "And the top five alone reach zero point nine one six, against zero point nine four four for all thirty. Whether that trade is worth it depends on what each measurement costs."],
 ch="Step by step", head="Step by step: reading the scores", cols=["Feature", "Importance"], widths=[7.0, 5.2],
 rows=[["worst perimeter", "0.195"], ["worst radius", "0.125"], ["worst concave points", "0.101"], ["mean concave points", "0.092"], ["The weakest features", "about 0.003 each"]])
tips(["Result: worst perimeter leads.  Top 5 score 0.916", "Tip: the importances always sum to 1", "Tip: check correlated features before dropping any"],
 ["The result: worst perimeter leads, and the top five features score zero point nine one six.",
  "A tip. The importances always sum to one, so each is a share of the total.",
  "Another tip. Check for correlated features before you drop any."])
mistakes(["Reading importance as cause", "Trusting the ranking of two correlated features", "Using importances from an overfitted single tree"],
 ["Three mistakes to avoid.", "First, reading importance as cause.",
  "Second, trusting the exact ranking of two correlated features. Their order can flip with a different random state.",
  "Third, using the importances of one overfitted tree. A forest's importances are far more stable."])
practice("A forest gives a feature an importance of 0.\nWhat does that tell you about the forest?\nIs the feature certainly useless?",
 "No tree ever split on it.\nNot certainly: another feature may carry\nthe same information.",
 ["Your turn.", "A forest gives a feature an importance of zero. What does that tell you about the forest? And is the feature certainly useless?", "Pause and think.",
  "No tree ever used it, but it is not certainly useless.", "An importance of zero means that no split, in any tree, chose that feature. Often that means it carries no signal. But a correlated feature may simply have taken its place every time."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 6 together with one complete program.", "We'll tell three kinds of wine apart, first with one tree, and then with a forest."],
 ch="Putting Unit 6 together: three wines", tag="Putting Unit 6 together", color="#ffd166", title="Tell Three Wines Apart", sub="one tree, then a forest")
add("flow", ["Here is the plan. The wine data has a hundred and seventy-eight wines, from three growers. Each wine has thirteen chemical measurements.",
 "Step one. Train a single decision tree, with no limit, and look at its size and its two scores. Lessons 1 and 3.",
 "Step two. Train a forest of a hundred trees, and compare the two models fairly, by cross validation. Lesson 4.",
 "Step three. Ask the forest which measurements matter most. Lesson 5.",
 "Step four. Predict one wine, and see how sure the forest is."],
 ch="The plan", head="The plan: one tree, then a forest", steps=["1. A single\ntree", "2. A forest", "3. Feature\nimportance", "4. Predict\none wine"], note="178 wines, 13 measurements, 3 growers", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: one tree", ["Part one: a single tree.",
 "Load the wine data, and hold out a quarter, stratified.",
 "Train a decision tree with no limits.",
 "There are a hundred and thirty-three training wines, and forty-five test wines.",
 "The tree has a depth of four, and seven leaves. A small tree.",
 "Its training accuracy is a perfect one point zero. Its test accuracy is zero point eight eight nine. The warning sign from lesson 3."],
 CAP1, ["133 45", "4 7", "1.0", "0.889"],
 [None, {"hl": [7, 8, 9, 10]}, {"hl": [11, 12]}, {"hl": [13], "out": 1}, {"hl": [14], "out": 2}, {"hl": [15, 16], "out": 4}], ch="Part 1: one tree", **SIDE)
code("The complete program, part 2: a forest", ["Part two: a forest.",
 "A hundred trees, trained on the same wines.",
 "On the test set, the forest scores a perfect one point zero. All forty-five wines are right.",
 "But forty-five wines is a small exam, and a perfect score on it could be luck. So let's cross validate both models on all the data.",
 "The single tree averages zero point eight eight eight.",
 "The forest averages zero point nine eight three. That is the honest comparison, and the forest wins clearly."],
 CAP2, ["1.0", "0.888", "0.983"],
 [None, {"hl": [0, 1, 2]}, {"hl": [3], "out": 1}, {"hl": [4, 5, 6, 7]}, {"hl": [7], "out": 2}, {"hl": [7], "out": 3}], ch="Part 2: a forest", pre=CAP1[:-4])
code("The complete program, part 3: explain", ["Part three: explain, and predict.",
 "Sort the importances, and print the top three.",
 "Proline, an amino acid, leads with zero point one nine eight. Then flavanoids, and colour intensity. Three of the thirteen measurements carry more than half the importance.",
 "Now take one test wine, and ask for the probabilities.",
 "Zero point six one for grower zero, zero point three nine for grower one, and zero for grower two. The true grower is zero. The forest is right, but it was not sure: thirty-nine trees voted the other way."],
 ["import numpy as np", "imp = forest.feature_importances_", "for i in np.argsort(imp)[::-1][:3]:", "    name = data.feature_names[i]", "    print(name, round(imp[i], 3))", "p = forest.predict_proba(X_te[1:2])", "print(p.round(2), y_te[1])"],
 ["proline 0.198", "flavanoids 0.167", "color_intensity 0.159", "[[0.61 0.39 0.  ]] 0"],
 [None, {"hl": [1, 2, 3, 4]}, {"hl": [4], "out": 3}, {"hl": [5]}, {"hl": [6], "out": 4}], ch="Part 3: explain", pre=CAP1[:-4] + CAP2[:3])
add("table", ["Here are the two models, side by side.",
 "The single tree: seven leaves, readable, and a cross validated accuracy of zero point eight eight eight.",
 "The forest: a hundred trees, not readable, and zero point nine eight three.",
 "So which should you use? If someone must be able to follow every decision, a small tree is hard to beat. If you want the most reliable predictions, with almost no tuning, start with a forest."],
 ch="Tree against forest", head="Tree against forest", cols=["", "One tree", "Forest of 100"], widths=[4.6, 3.6, 4.0],
 rows=[["Test accuracy (45 wines)", "0.889", "1.000"], ["Cross-validated accuracy", "0.888", "0.983"], ["Readable?", "Yes: 7 leaves", "No"]])
add("table", ["Here are the key terms from this unit.",
 "A decision tree: a chain of yes or no questions.",
 "The root, the splits, and the leaves.",
 "The Gini impurity: how mixed a group is.",
 "Max depth: the main brake on a tree.",
 "A random forest: many different trees, and a vote.",
 "And feature importance: each feature's share of the work."],
 ch="Key terms from Unit 6", head="Key terms from Unit 6", cols=["Term", "Meaning"], widths=[4.0, 8.2],
 rows=[["Decision tree", "A chain of yes or no questions"], ["Root, split, leaf", "First question, a question, an answer"], ["Gini impurity", "How mixed a group is: 0 = pure"], ["max_depth", "The main brake on a tree"], ["Random forest", "Many different trees, and a vote"], ["Feature importance", "Each feature's share of the work"]])
add("bullets", ["Here is Unit 6 in four lines.",
 "A tree predicts by following questions from the root to a leaf.",
 "Each split is chosen to lower the weighted Gini impurity.",
 "A deep tree overfits. Limit it, or better, average many.",
 "And a forest trades readability for accuracy, but still reports what it relies on."],
 ch="Unit 6 in four lines", head="Unit 6 in four lines",
 items=["Follow the questions, root to leaf", "Splits lower the weighted Gini", "Deep trees overfit: limit or average", "Forests: accurate, and still explainable"])
practice("A bank must give every customer the reason\nfor a loan decision.\nA hospital wants the most accurate screening.\nOne tree, or a forest?  Choose for each.",
 "Bank: a small tree, because it can be read.\nHospital: a forest, for accuracy.",
 ["One last question for you.", "A bank must give every customer the reason for a loan decision. A hospital wants the most accurate screening it can get. One tree, or a forest? Choose for each.",
  "Pause and think.", "A small tree for the bank, and a forest for the hospital.", "The bank needs rules that a person can read and repeat, and a shallow tree gives exactly that. The hospital needs accuracy first, and a forest is more accurate and more stable. It can still report which measurements it relied on."], a_at=3)
add("outro", ["That's Unit 6 of Machine Learning Foundations. You can read a tree, explain how it was built, and grow a forest.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, in Unit 7, we meet models that learn from their neighbours, and models that find groups with no labels at all."], next="Next: Unit 7, Nearest Neighbors and Clustering")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix", "graph"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
