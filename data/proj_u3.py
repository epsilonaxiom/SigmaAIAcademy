from proj_common import COURSE, UNITS, helpers, verify, csv_writer, ratings_rows, MOVIES, TITLES, RATINGS
META = dict(
 slug="proj_u3", course=COURSE, unit_no=3, unit="A Movie Recommender", units=UNITS,
 title="Build a Movie Recommender in Python from Scratch | AI Projects for Beginners Unit 3",
 summary="Build a movie recommender that suggests films someone is likely to enjoy, using nothing but a small table of star ratings. You start with a popularity baseline, measure how similar two viewers' tastes are, predict the rating a viewer would give a film they haven't seen, and turn those predictions into a ranked list of recommendations. Then you test it fairly by hiding ratings you already know, compare it with the baseline, and handle brand-new users who haven't rated anything yet. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program you can run yourself. Every program shown has been run, and the output on screen is its real output.",
 prev="AI Projects for Beginners, Unit 2: A Handwritten Digit Reader", next="AI Projects for Beginners, Unit 4: A Review Mood Detector",
 tags="AI project for beginners, movie recommender python, recommendation system from scratch, collaborative filtering, user similarity, pandas project, cold start problem, mean absolute error, python AI project, machine learning project, Sigma AI Academy",
 hashtags="#AIProjects #Python #RecommenderSystems",
 thumb=("AI PROJECTS  ·  UNIT 3", "WHAT TO", "WATCH NEXT", "a movie recommender in Python"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); _code(*a, **k)

FILES = [csv_writer("ratings.csv", ["user"] + MOVIES, ratings_rows())]
IMP = ["import numpy as np", "import pandas as pd"]
LOAD = ['df = pd.read_csv("ratings.csv", index_col=0)']
SIM = ["def sim(a, b):", "    r, s = df.loc[a], df.loc[b]", "    both = r.notna() & s.notna()", "    d = (r[both] - s[both]).abs().mean()", "    return max(0.0, 1 - d / 2)"]
PRED = ["def predict(user, movie, k=2):", "    raters = df[movie].dropna().index", "    pairs = [(sim(user, o), o) for o in raters", "             if o != user]", "    top = sorted(pairs, reverse=True)[:k]",
        "    w = sum(s for s, o in top)", "    if w == 0:", "        return df[movie].mean()", "    return sum(s * df.loc[o, movie]", "               for s, o in top) / w"]
REC = ["def recommend(user):", "    unseen = df.columns[df.loc[user].isna()]", "    guess = []", "    for m in unseen:", "        p = float(round(predict(user, m), 1))", "        guess.append((m, p))", "    return sorted(guess, key=lambda x: -x[1])"]
HIDE = ['hidden = [("Ana", "Laugh"), ("Ben", "Space"),', '          ("Cara", "Magic"), ("Dev", "Pizza"),', '          ("Eli", "Laugh"), ("Fay", "Space"),', '          ("Gus", "Magic"), ("Hana", "Elves"),', '          ("Ivy", "Robot"), ("Jon", "Elves")]']
TEST = ["errs, base = [], []", "for user, movie in hidden:", "    true = df.loc[user, movie]", "    df.loc[user, movie] = np.nan", "    p = predict(user, movie)", "    errs.append(abs(p - true))", "    base.append(abs(df[movie].mean() - true))", "    df.loc[user, movie] = true"]
BASE = FILES + IMP + LOAD

def _cell(v): return "-" if v is None else str(v)

# ---------------- Hook
code("What you'll build", ["Meet Gus. He's rated four films. He loved Space Raiders, and he didn't enjoy Magic Academy at all. So what should he watch next?",
 "Our program answers in one line. Robot Rebellion, which it predicts he'll rate five stars out of five. And Elves of the North, which it predicts he'll rate only one and a half.",
 "Nobody told the program that Gus likes science fiction. It worked it out from other viewers whose ratings look like his. In this video you'll build it from scratch, and then test whether its guesses are any good, against a simple rival that it has to beat."],
 ['print(recommend("Gus"))'], ["[('Robot', 5.0), ('Elves', 1.5)]"], [{}, {"hl": [0], "out": 1}, {}],
 ch="What you'll build", pre=BASE + SIM + PRED + REC, csc=0.75)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is AI Projects for Beginners, Unit 3: a movie recommender.",
 "First, you'll plan the project, and explore a table of star ratings.",
 "Then you'll build a simple rival, which recommends the most popular films.",
 "Next, you'll measure how similar two viewers' tastes are.",
 "Then you'll predict ratings, and turn them into recommendations.",
 "And finally, you'll test the recommender fairly, and handle brand-new users.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 3: A Movie Recommender",
 topics=["1  A table of ratings", "2  A popularity baseline", "3  Similar viewers", "4  Predict and recommend", "5  Test it fairly"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "A Table of Ratings", "the plan, and the data",
 ["Lesson 1. A table of ratings.", "Recommenders choose what you see next on almost every video and music app, so let's find out how a simple one works."], "Lesson 1: A table of ratings")
add("table", ["Here's the plan, in our five steps.",
 "The goal: for one viewer, list the films they haven't seen, with a predicted star rating for each one, best first.",
 "The data: a table of star ratings from one to five, given by ten viewers to six films. A blank means the viewer hasn't seen that film.",
 "The model: find the viewers whose ratings look most like yours, and use their ratings to guess yours.",
 "And the test: hide ratings that we already know, predict them, and check how far off we are, compared with a simple rival."],
 ch="The plan", head="The plan for our recommender", cols=["Step", "Our choice"], widths=[2.6, 9.6],
 rows=[["Goal", "Unseen films, with predicted stars, best first"], ["Data", "10 viewers, 6 films, 1 to 5 stars"], ["Model", "Ratings of the most similar viewers"], ["Test", "Hide known ratings, measure the error"]])
add("table", ["Here are our six films. They're made up for this lesson, and they come in three pairs.",
 "Two science fiction films, Space Raiders and Robot Rebellion.",
 "Two fantasy films, Elves of the North and Magic Academy.",
 "And two comedies, Laugh Camp and Pizza Panic. In the code, each film has a short name, like Space or Pizza."],
 ch="The films", head="Six films, three kinds", cols=["Short name", "Title", "Kind"], widths=[2.8, 5.6, 3.6],
 rows=[[m, t, k] for m, t, k in zip(MOVIES, TITLES, ["science fiction"] * 2 + ["fantasy"] * 2 + ["comedy"] * 2)])
code("Load the ratings", ["The ratings are saved in a CSV file, with one row for each viewer. Index col equals zero makes the viewer's name the label of each row.",
 "And here's the whole table. Every NaN, which means not a number, is a film that the viewer hasn't seen. Those are the gaps that our recommender has to fill in.",
 "Notice the patterns you can already see. Ana, Ben and Ivy give high marks to science fiction, Cara, Dev and Jon love fantasy, and Eli and Fay prefer comedy."],
 IMP + LOAD + ["df.index.name = None", "print(df)"],
 ["      Space  Robot  Elves  Magic  Laugh  Pizza", "Ana     5.0    4.0    2.0    NaN    1.0    2.0", "Ben     5.0    5.0    NaN    2.0    1.0    NaN", "Cara    1.0    2.0    5.0    4.0    NaN    2.0", "Dev     NaN    1.0    4.0    5.0    2.0    1.0",
  "Eli     2.0    NaN    1.0    2.0    5.0    4.0", "Fay     1.0    2.0    2.0    NaN    4.0    5.0", "Gus     4.0    NaN    NaN    1.0    2.0    1.0", "Hana    NaN    2.0    5.0    4.0    1.0    NaN", "Ivy     4.0    5.0    1.0    NaN    4.0    NaN", "Jon     2.0    NaN    4.0    5.0    NaN    2.0"],
 [{"hl": [2]}, {"hl": [3, 4], "out": 11}, {}], ch="Load the ratings", pre=FILES, csc=0.5)
worked(1, "count the gaps", "10 viewers, 6 films.\nThe table has 45 ratings.\nHow many gaps are there, and what\nshare of the table is filled?", "cells, minus ratings, gives gaps",
 ["Let's work through an example. Real rating tables are mostly empty, so let's see how empty ours is.",
  "Ten viewers and six films, with forty-five ratings in the table."])
add("table", ["Step by step.",
 "First, count the cells: ten viewers times six films is sixty cells.",
 "Next, the gaps: sixty cells minus forty-five ratings leaves fifteen gaps.",
 "Then the share that's filled: forty-five out of sixty is seventy-five percent.",
 "Real services are far emptier than that. Someone might have rated fifty films out of a hundred thousand, which is well under one percent of the row. Filling in gaps is the whole job of a recommender."],
 ch="Step by step", head="Step by step: how full is the table?", cols=["Step", "Calculation", "Result"], widths=[3.0, 6.2, 2.8],
 rows=[["Cells", "10 x 6", "60"], ["Gaps", "60 - 45", "15"], ["Filled", "45 / 60", "75%"], ["A real service", "50 of 100,000 films", "0.05%"]])
tips(["Result: 15 gaps, 75% filled", "Tip: a gap is not a zero", "Tip: real tables are almost empty"],
 ["The result is fifteen gaps, and the table is seventy-five percent full.",
  "A tip: a gap is not a zero. A blank means we don't know, and that's very different from one star, which means they didn't like it. That's why we keep blanks as NaN, and not as zeros.",
  "And remember that real rating tables are almost completely empty, so recommenders must work with very little information about each person."])
practice("Someone fills every gap with 0\nbefore computing average ratings.\nWhat goes wrong?",
 "Every film's average drops, most\nof all for films few people saw.\nUnknown is not zero stars.",
 ["Your turn now.", "Someone fills every gap with zero, before computing each film's average rating. What goes wrong?", "Pause the video, and think about it for a moment.",
  "Every film's average drops, and films that few people have seen drop the most.", "Unknown is not the same as zero stars, so a gap must never count as a rating."], a_at=3)

# ---------------- Lesson 2
section(2, "A Popularity Baseline", "the simple rival to beat",
 ["Lesson 2. A popularity baseline.", "Before building anything clever, we build the simplest thing that could work, so that we know what clever has to beat."], "Lesson 2: A popularity baseline")
code("Average ratings", ["The simplest recommender suggests the films that everyone likes the most. Let's find each film's average rating. Pandas skips the gaps automatically.",
 "Magic Academy has the highest average, at three point three. Space Raiders, Robot Rebellion and Elves of the North all sit at three.",
 "And we can count how many people rated each film. Every film has seven or eight ratings, so none of these averages comes from just one or two people."],
 IMP + LOAD + ["print(df.mean().round(1).to_dict())", "print(df.count().to_dict())"],
 ["{'Space': 3.0, 'Robot': 3.0, 'Elves': 3.0,", " 'Magic': 3.3, 'Laugh': 2.5, 'Pizza': 2.4}", "{'Space': 8, 'Robot': 7, 'Elves': 8,", " 'Magic': 7, 'Laugh': 8, 'Pizza': 7}"],
 [{"hl": [3]}, {"out": 2}, {"hl": [4], "out": 4}], ch="Average ratings", pre=FILES, run=False)
add("compare", ["So for Gus, the popularity recommender looks at his two unseen films, Robot Rebellion and Elves of the North. Both have an average of three, so it can't choose between them.",
 "And it gives exactly the same advice to every viewer, no matter what they like.",
 "On the other side is what we want: a recommender that knows that Gus loved Space Raiders, and that viewers who love Space Raiders tend to love Robot Rebellion too.",
 "The popularity recommender is still useful. It's our baseline, the simple rival that the real model has to beat. And as we'll see, it's also the best we can do for someone brand new."],
 ch="Popular, or personal?", head="Popular, or personal?",
 left=dict(title="Popularity", items=["Same list for everyone", "Robot or Elves? A tie at 3.0", "Ignores what Gus likes"], color="#4cc9f0"),
 right=dict(title="Personal", items=["A list for each viewer", "Uses viewers like Gus", "The model we'll build"], color="#ffd166"))
worked(2, "a fair average", "Film A: one rating, 5 stars.\nFilm B: forty ratings, average 4.6.\nWhich should a popularity\nrecommender put first?", "averages from very few ratings can't be trusted",
 ["Let's work through an example. Popularity sounds simple, but there's a trap in it.",
  "Film A has one single rating of five stars. Film B has forty ratings, with an average of four point six."])
add("table", ["Step by step.",
 "At first sight, Film A wins: five is bigger than four point six.",
 "But Film A's five comes from one person. One more viewer with a two would drop its average to three and a half.",
 "Film B's average comes from forty people, so one new rating barely moves it.",
 "So a sensible recommender puts Film B first, and only trusts an average once enough people have rated the film, for example at least five."],
 ch="Step by step", head="Step by step: trust needs numbers", cols=["", "Film A", "Film B"], widths=[4.0, 4.0, 4.0],
 rows=[["Ratings", "1", "40"], ["Average", "5.0", "4.6"], ["After one more 2-star rating", "3.5", "about 4.5"], ["Trust it?", "not yet", "yes"]])
tips(["Result: Film B first", "Tip: require a minimum number of ratings", "Tip: always build the baseline first"],
 ["The result: Film B goes first, because its average is backed by forty people.",
  "A tip: require a minimum number of ratings before you trust an average. Many real sites do exactly this.",
  "And always build the baseline first. If your clever model can't beat the simple one, you've learned something important, before wasting any more time."])
practice("A new film has 3 ratings: 5, 5, 5.\nAn old favourite has 200 ratings,\naverage 4.4. With a minimum of 5\nratings, which is recommended?",
 "The old favourite. The new film\nis left out until it has at\nleast 5 ratings.",
 ["Your turn now.", "A new film has three ratings, all fives. An old favourite has two hundred ratings, with an average of four point four. With a minimum of five ratings, which one is recommended?", "Pause the video, and think about it for a moment.",
  "The old favourite. The new film is left out for now, because it has fewer than five ratings.", "Once two more people rate it, it can join the list, if its average is still high."], a_at=3)

# ---------------- Lesson 3
section(3, "Similar Viewers", "whose taste is most like yours?",
 ["Lesson 3. Similar viewers.", "The idea behind a personal recommender is simple: people who agreed in the past tend to agree again."], "Lesson 3: Similar viewers")
add("bullets", ["To compare two viewers, we only look at the films that both of them have rated. Films that only one of them has seen tell us nothing about whether they agree.",
 "On those shared films, we work out how many stars apart they are, on average. If they always give the same stars, the gap is zero.",
 "Then we turn the gap into a similarity between zero and one. A gap of zero gives a similarity of one, and a gap of two stars or more gives zero.",
 "The formula is one minus the gap divided by two. It's simple enough to work out by hand, which is exactly what we'll do in the worked example."],
 ch="Measuring similar taste", head="How similar are two viewers?",
 items=["Only films they both rated", "Average gap in stars", "Similarity = 1 - gap / 2, never below 0", "1 means same taste, 0 means very different"])
code("The similarity function", ["Here's the similarity function. It takes two viewers' names, and gets their rows of ratings.",
 "Both marks the films that both viewers have rated. Not NA means that the value isn't missing.",
 "Then we take the difference on those films, make it positive with abs, and average it.",
 "And we turn that gap into a similarity, with one minus the gap over two. Max with zero stops it from going below zero."],
 SIM, [], [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [4]}], ch="The similarity function", run=False)
code("Who is like Gus?", ["Let's compare Gus with every other viewer.",
 "Ana, Ben and Ivy have the highest similarity with Gus, at point five. Like Gus, they're science fiction fans.",
 "Dev comes next, at point three three. Everyone else scores zero, because on the films they share with Gus, they're two stars or more apart on average."],
 ["for o in df.index:", '    if o != "Gus":', '        print(o, round(sim("Gus", o), 2))'],
 ["Ana 0.5", "Ben 0.5", "Cara 0.0", "Dev 0.33", "Eli 0.0", "Fay 0.0", "Hana 0.0", "Ivy 0.5", "Jon 0.0"], [{"hl": [0, 1, 2]}, {"out": 2}, {"out": 9}], ch="Who is like Gus?", pre=BASE + SIM)
worked(3, "similarity by hand", "Ratings on the films both have seen:\n         Space  Magic  Laugh  Pizza\nGus        4      1      2      1\nAna        5      -      1      2\nHow similar are Gus and Ana?", "shared films, average gap, then 1 - gap / 2",
 ["Let's work through an example. We'll compute the similarity of Gus and Ana by hand, and check that it matches the program.",
  "Ana hasn't seen Magic Academy, so that film doesn't count."])
add("table", ["Step by step.",
 "First, the shared films are Space Raiders, Laugh Camp and Pizza Panic.",
 "Next, the gaps: four and five are one apart, two and one are one apart, and one and two are one apart.",
 "The average gap is one plus one plus one, divided by three, which is one star.",
 "So the similarity is one minus one half, which is point five. That's exactly what the program printed for Ana."],
 ch="Step by step", head="Step by step: Gus and Ana", cols=["Film", "Gus", "Ana", "Gap"], widths=[3.6, 2.6, 2.6, 2.6],
 rows=[["Space", "4", "5", "1"], ["Laugh", "2", "1", "1"], ["Pizza", "1", "2", "1"], ["Average gap", "", "", "1"]])
tips(["Result: gap 1, similarity 0.5", "Tip: check the program against hand work", "Tip: fewer shared films, less trust"],
 ["The result is a similarity of point five.",
  "A tip: always check a program against a small example that you've worked out by hand. It's the fastest way to catch a bug.",
  "And remember that two viewers with only one shared film can look identical just by luck, so similarities based on very few films deserve less trust."])
practice("Eli and Fay share 4 films.\nTheir gaps are 1, 0, 1 and 0.\nWhat is their similarity?",
 "Average gap = 2 / 4 = 0.5,\nso similarity = 1 - 0.25 = 0.75.",
 ["Your turn now.", "Eli and Fay share four films, and their gaps are one, zero, one and zero. What's their similarity?", "Pause the video, and work it out.",
  "The average gap is two divided by four, which is a half. So the similarity is one minus a quarter, which is point seven five.", "Two comedy fans, with very similar taste."], a_at=3)

# ---------------- Lesson 4
section(4, "Predict and Recommend", "borrow the stars of similar viewers",
 ["Lesson 4. Predict, and recommend.", "Now we can guess how Gus would rate a film he hasn't seen, by asking the viewers who are most like him."], "Lesson 4: Predict and recommend")
add("flow", ["Here's how one prediction works.",
 "First, take everyone who has rated the film.",
 "Then keep the two who are most similar to our viewer. That's k equal to two, just like the nearest neighbours in Unit 2.",
 "And take a weighted average of their stars, where the more similar viewer counts for more.",
 "If nobody similar has rated the film at all, we fall back to the film's average rating."],
 ch="One prediction", head="Predicting one rating", steps=["Everyone who\nrated the film", "The 2 most\nsimilar", "Weighted\naverage"], note="Nobody similar? Use the film's average", at=[1, 2, 3, 4])
code("The predict function", ["Here's the predict function. Raters lists every viewer who has rated the film.",
 "For each of them, except the viewer we're predicting for, we compute the similarity, and keep pairs of similarity and name.",
 "Sorted with reverse equals true puts the most similar first, and we keep the top k.",
 "W is the total weight. If it's zero, nobody similar has rated the film, so we return the film's average.",
 "Otherwise, we return the weighted average: each rating times its viewer's similarity, added up, and divided by the total weight."],
 PRED, [], [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [5, 6, 7]}, {"hl": [8, 9]}], ch="The predict function", run=False)
code("Predict for Gus", ["Let's predict Gus's two unseen films.",
 "Robot Rebellion gets five stars. Ana, Ben and Ivy all have a similarity of point five, so the tie is broken by name, and Ivy and Ben are picked. They both gave it five stars.",
 "Elves of the North gets one and a half stars. Ivy rated it one, and Ana rated it two. Gus's science fiction friends don't like fantasy, so Gus probably won't either."],
 ['print(round(predict("Gus", "Robot"), 1))', 'print(round(predict("Gus", "Elves"), 1))'],
 ["5.0", "1.5"], [{}, {"hl": [0], "out": 1}, {"hl": [1], "out": 2}], ch="Predict for Gus", pre=BASE + SIM + PRED)
code("Recommend", ["Recommend wraps it all up. It finds the films that the viewer hasn't rated, which are the NaN gaps in their row.",
 "It predicts a rating for each one, rounded to one decimal place.",
 "And it sorts them from the highest prediction to the lowest.",
 "For Gus, it's Robot Rebellion at five, then Elves of the North at one and a half. And Eli, a comedy fan, has only one unseen film: Robot Rebellion, at three and a half. That's a fair match, but not a strong one."],
 REC + ['print(recommend("Gus"))', 'print(recommend("Eli"))'],
 ["[('Robot', 5.0), ('Elves', 1.5)]", "[('Robot', 3.5)]"], [{"hl": [0, 1]}, {"hl": [2, 3, 4, 5]}, {"hl": [6]}, {"hl": [7, 8], "out": 2}], ch="Recommend", pre=BASE + SIM + PRED)
worked(4, "a weighted average", "Hana's 2 most similar viewers who\nrated Laugh Camp:\nCara: similarity 0.9, gave it 2 stars\nDev:  similarity 0.6, gave it 4 stars\nPredict Hana's rating.", "multiply, add, divide by the total weight",
 ["Let's work through an example. We'll make one prediction by hand.",
  "Hana's two most similar viewers who rated Laugh Camp are Cara, with a similarity of point nine, and Dev, with point six."])
add("table", ["Step by step.",
 "First, multiply each rating by its similarity. Cara gives point nine times two, which is one point eight. Dev gives point six times four, which is two point four.",
 "Next, add them up: one point eight plus two point four is four point two.",
 "Then divide by the total weight, point nine plus point six, which is one point five. Four point two divided by one point five is two point eight.",
 "So the prediction is two point eight stars. That's closer to Cara's two than to Dev's four, because Cara is more like Hana."],
 ch="Step by step", head="Step by step: one prediction", cols=["Step", "Calculation", "Result"], widths=[3.0, 6.2, 2.8],
 rows=[["Cara", "0.9 x 2", "1.8"], ["Dev", "0.6 x 4", "2.4"], ["Add", "1.8 + 2.4", "4.2"], ["Divide", "4.2 / (0.9 + 0.6)", "2.8"]])
tips(["Result: 2.8 stars", "Tip: the closer viewer counts for more", "Tip: show only good predictions"],
 ["The result is two point eight stars.",
  "A tip: the weighted average lets closer viewers count for more. A plain average would say three, which ignores that Cara is much more like Hana.",
  "And in a real app, only show recommendations with a high prediction. Suggesting a film someone will rate two point eight does more harm than good."])
practice("Two similar viewers rated a film.\nSimilarity 1.0 gave 5 stars,\nsimilarity 0.5 gave 2 stars.\nWhat is the prediction?",
 "(1.0 x 5 + 0.5 x 2) / 1.5\n= 6 / 1.5 = 4.0 stars.",
 ["Your turn now.", "Two similar viewers rated a film. The one with similarity one gave it five stars, and the one with similarity point five gave it two. What's the prediction?", "Pause the video, and work it out.",
  "One times five, plus point five times two, is six. Divided by one point five, that's four stars.", "Closer to five than to two, because the first viewer counts twice as much."], a_at=3)

# ---------------- Lesson 5
section(5, "Test It Fairly", "hide what you know, then guess it",
 ["Lesson 5. Test it fairly.", "Our recommendations look sensible, but looking sensible isn't a test. We need a number, and a rival to compare it with."], "Lesson 5: Test it fairly")
add("bullets", ["Here's the trick for testing a recommender. We already know some ratings, so we hide them, one at a time, and ask the model to predict them.",
 "We hide one rating from each of our ten viewers, and the model never sees the hidden rating while it predicts.",
 "For each one, we measure the error: how many stars the prediction is off by, ignoring whether it's too high or too low.",
 "The average of those errors is called the mean absolute error. Smaller is better, and we compute the same number for the popularity baseline, so that we can compare them fairly."],
 ch="How to test it", head="Testing a recommender",
 items=["Hide ratings you already know", "One per viewer, ten in total", "Error = stars off, too high or too low", "Mean absolute error: smaller is better"])
code("Hide and predict", ["Here are the ten ratings that we'll hide, one from each viewer.",
 "For each one, we remember the true rating, and then we blank it out in the table.",
 "Then we predict it with our model, and also with the baseline, which is the film's average from the remaining ratings. We store both errors.",
 "And then we put the true rating back, so that the table is unchanged for the next test.",
 "Our model is off by one point two six stars on average. The popularity baseline is off by two point zero one stars. So the personal recommender's guesses are about forty percent closer, which is a clear win."],
 HIDE + TEST + ["mae = round(np.mean(errs), 2)", "print(mae, round(np.mean(base), 2))"],
 ["1.26 2.01"], [{"hl": [0, 1, 2, 3, 4]}, {"hl": [6, 7, 8]}, {"hl": [9, 10, 11]}, {"hl": [12]}, {"hl": [13, 14], "out": 1}],
 ch="Hide and predict", pre=BASE + SIM + PRED, maxh=6.0, y=-0.6, csc=0.5)
add("bullets", ["One problem is left: what about a brand-new viewer, who hasn't rated anything yet?",
 "They share no films with anyone, so every similarity is zero, and our model has nothing to go on. This is called the cold start problem.",
 "The fix is to fall back to the baseline. A new viewer sees the most popular films first. Our predict function already does this, because when the total weight is zero it returns the film's average.",
 "Many apps also ask new users to rate a few films when they sign up, to get the personal recommender started as quickly as possible."],
 ch="Brand-new viewers", head="The cold start problem",
 items=["New viewer: no ratings, no similar viewers", "Every similarity is zero", "Fall back to the most popular films", "Or ask them to rate a few films first"])
worked(5, "mean absolute error", "Three hidden ratings:\ntrue 5, predicted 4.5\ntrue 1, predicted 2.5\ntrue 3, predicted 3.0\nWhat is the mean absolute error?", "errors without signs, then the average",
 ["Let's work through an example. We'll compute a mean absolute error by hand.",
  "There are three hidden ratings, with their true values and our predictions."])
add("table", ["Step by step.",
 "First, the errors without signs. Five and four and a half are half a star apart.",
 "One and two and a half are one and a half stars apart. We ignore that the guess was too high.",
 "Three and three are zero apart, a perfect guess.",
 "Then the average: a half plus one and a half plus zero is two, and divided by three, that's about point six seven stars."],
 ch="Step by step", head="Step by step: the error", cols=["True", "Predicted", "Error"], widths=[3.4, 3.4, 3.4],
 rows=[["5", "4.5", "0.5"], ["1", "2.5", "1.5"], ["3", "3.0", "0"], ["", "Average", "0.67"]])
tips(["Result: about 0.67 stars", "Tip: always report the baseline too", "Tip: test new users separately"],
 ["The result is a mean absolute error of about point six seven stars.",
  "A tip: always report the baseline's error next to your model's. One point two six means little on its own, but one point two six against two point zero one tells a clear story.",
  "And test brand-new users separately, because the cold start case is where recommenders are weakest."])
mistakes(["Treating gaps as zero stars", "Skipping the baseline", "Testing on ratings the model can see", "Ignoring brand-new users"],
 ["Before we put it all together, here are four common mistakes to avoid.",
  "Treating gaps as zero stars, which makes every unseen film look terrible.",
  "Skipping the baseline, so you never find out whether the model is actually any better.",
  "Testing on ratings that the model can see, instead of hiding them first.",
  "And ignoring brand-new users, who are the first people to try your app."])
practice("Your recommender's error is 1.5 stars.\nThe popularity baseline's error is\n1.4 stars. What does that tell you?",
 "The model is worse than the\nsimple baseline. Use the baseline\nuntil the model can beat it.",
 ["Your turn now.", "Your recommender's error is one point five stars, and the popularity baseline's error is one point four. What does that tell you?", "Pause the video, and think about it for a moment.",
  "Your model is worse than the simple baseline, even though it's more complicated.", "So use the baseline for now, and only switch once the model clearly beats it."], a_at=3)

# ---------------- Putting it together
add("section", ["Now let's put everything together into one complete program: your movie recommender, from start to finish.",
 "It loads the ratings, tests the model fairly, and then makes recommendations for every viewer."],
 ch="Putting it all together: the complete program", tag="Putting it all together", color="#ffd166", title="A Movie Recommender, Start to Finish", sub="ratings, similarity, predictions, test")
add("flow", ["The program has four parts.",
 "Part one loads the ratings.",
 "Part two holds the model: similarity, predict and recommend.",
 "Part three tests it against the baseline.",
 "And part four recommends a film to every viewer, including a brand-new one."],
 ch="The plan", head="The plan", steps=["1 Load", "2 Model", "3 Test", "4 Recommend"], note="One program, from a ratings table to recommendations", at=[1, 2, 3, 4, 4])
code("Parts 1 and 2", ["Parts one and two. We load the ratings, and define the three functions of the model: sim, predict and recommend.",
 "About twenty-five lines in total, with no machine learning library at all. Just pandas, and careful thinking."],
 IMP + LOAD + SIM + PRED + REC, [], [{"hl": list(range(0, 3))}, {"hl": list(range(3, 25))}], ch="Parts 1 and 2", run=False, maxh=6.3, y=-0.65, csc=0.42)
code("Parts 3 and 4", ["Part three, the test, using the same ten hidden ratings: one point two six stars of error, against two point zero one for the baseline.",
 "Part four. We add a brand-new viewer called Zoe, with no ratings at all, and recommend for everyone who has a gap.",
 "Each viewer gets their best unseen film. Gus gets Robot Rebellion at five stars, and Eli gets it at three and a half. Zoe gets Magic Academy, the most popular film, because of the cold start fallback. And many viewers' best unseen film is predicted below three stars, so a real app would only show the strong ones, and say: you've seen all of our best matches."],
 ["hidden = [...]  # the same ten as before"] + TEST[:2] + ["    # ... hide, predict, restore"] + ["mae = round(np.mean(errs), 2)", "print(mae, round(np.mean(base), 2))", 'df.loc["Zoe"] = np.nan', "for user in df.index:", "    recs = recommend(user)", "    if recs:", "        print(user, recs[0])"],
 ["1.26 2.01", "Ana ('Magic', 1.6)", "Ben ('Elves', 1.7)", "Cara ('Laugh', 1.3)", "Dev ('Space', 1.6)", "Eli ('Robot', 3.5)", "Fay ('Magic', 2.7)", "Gus ('Robot', 5.0)", "Hana ('Pizza', 2.0)", "Ivy ('Pizza', 2.5)", "Jon ('Laugh', 1.6)", "Zoe ('Magic', 3.3)"],
 [{"hl": [0, 1, 2, 3, 4, 5], "out": 1}, {"hl": [6, 7, 8, 9, 10]}, {"out": 12}], ch="Parts 3 and 4", run=False, maxh=6.3, y=-0.65, csc=0.46)
add("table", ["Let's collect the whole unit in one table.",
 "The data: ten viewers, six films, and forty-five star ratings, with gaps kept as unknowns.",
 "The model: the similarity of two viewers' tastes, and a weighted average of the two most similar viewers' stars.",
 "The test: ten hidden ratings, with an error of one point two six stars, against two point zero one for the popularity baseline.",
 "And use: a ranked list for every viewer, with the most popular films for anyone brand new."],
 ch="The unit in one table", head="The unit in one table", cols=["Step", "What we did"], widths=[2.6, 9.6],
 rows=[["Data", "10 viewers, 6 films, 45 ratings"], ["Model", "similar viewers, weighted average, k = 2"], ["Test", "error 1.26 stars vs. 2.01 baseline"], ["Use", "ranked lists; popular films for new users"]])
add("outro", ["That's Unit 3 of AI Projects for Beginners. You've built a movie recommender from scratch, and proved that it beats a simple rival.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next time, you'll build a review mood detector, which reads a product review and tells you whether the writer was happy or unhappy, and which words gave it away."], next="Unit 4: A Review Mood Detector")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
