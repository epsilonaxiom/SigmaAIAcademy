from ds_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, main, run
META = dict(
 slug="ds_u6", course=COURSE, unit_no=6, unit=UNITS[5],
 units=UNITS,
 title="Correlation vs Causation: Do Bike Lanes Cause Accidents? | Data Science for AI Unit 6",
 summary="Cities with more bike lanes have more bike accidents, with a correlation of 0.8. But per cyclist, the link turns negative. In this unit you learn what correlation measures and why it so often misleads. You calculate correlations with pandas, read a correlation matrix, and see why correlation only finds straight-line links. You find hidden confounders, compare rates instead of totals, and meet Simpson's paradox, where a trend in every group reverses when the groups are combined. Then you learn how randomised experiments and A/B tests reveal real causes, and check a result with a permutation test. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends by testing the claim that a study app raises grades. Every program shown was run, and the output on screen is real.",
 prev="Data Science for AI, Unit 5: Summary Statistics and Patterns", next="Data Science for AI, Unit 7: Preparing Data for a Model",
 tags="correlation vs causation, correlation python, pandas corr, confounding variable, simpsons paradox, A/B test python, permutation test, randomised experiment, data science for beginners, statistics for AI, Sigma AI Academy",
 hashtags="#DataScience #Statistics #Python",
 thumb=("DATA SCIENCE  ·  UNIT 6", "CORRELATION", "ISN'T CAUSE", "do bike lanes cause accidents?"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); k.setdefault("stack", True); _code(*a, **k)
CITY = ["import numpy as np, pandas as pd",
 "rng = np.random.default_rng(6)",
 "n = 30",
 "cyclists = rng.integers(5, 120, n) * 1000",
 "lanes = (cyclists / 1000 * rng.uniform(0.8, 1.6, n)).round()",
 "rate = 9 - 0.04 * lanes / (cyclists / 1000) * 40 + rng.normal(0, 0.6, n)",
 "acc = (cyclists / 1000 * rate.clip(1)).round().astype(int)",
 "city = pd.DataFrame({'lanes_km': lanes, 'cyclists': cyclists, 'accidents': acc})"]
HOOK = ["r = city.lanes_km.corr(city.accidents)",
 'print("lanes vs accidents:", round(r, 2))',
 "k = city.cyclists / 1000",
 "city['acc_rate'] = city.accidents / k",
 "city['lane_rate'] = city.lanes_km / k",
 "r2 = city.lane_rate.corr(city.acc_rate)",
 'print("per cyclist:", round(r2, 2))']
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
CORRM = ["cols = ['temp', 'rain', 'weekend', 'rides']",
 "print(bikes[cols].corr().round(2).to_string())"]
CURVE = ["x = np.linspace(-3, 3, 61)",
 "y = x ** 2",
 'print("r:", round(np.corrcoef(x, y)[0, 1], 2))']
HOSP = ["h = pd.DataFrame({",
 "  'hospital': ['A', 'A', 'B', 'B'],",
 "  'case': ['mild', 'severe'] * 2,",
 "  'patients': [100, 400, 400, 100],",
 "  'recovered': [95, 300, 360, 65]})"]
AB = ["rng = np.random.default_rng(16)",
 "group = rng.permutation(['A'] * 2000 + ['B'] * 2000)",
 "p = np.where(group == 'A', 0.10, 0.13)",
 "bought = rng.random(4000) < p",
 "ab = pd.DataFrame({'group': group, 'bought': bought})"]
ABRES = ["rates = ab.groupby('group').bought.mean()",
 "print(rates.round(3).to_string())",
 "diff = rates['B'] - rates['A']",
 'print("difference:", round(diff, 3))']
SIMP = ["tot = h.groupby('hospital')",
 "tot = tot[['patients', 'recovered']].sum()",
 "print((tot.recovered / tot.patients)",
 "      .round(2).to_string())",
 "h['rate'] = h.recovered / h.patients",
 "t = h.pivot(index='case', columns='hospital',",
 "            values='rate')",
 "print(t.round(2).to_string())"]
PERM = ["rng = np.random.default_rng(0)",
 "b = ab.bought.to_numpy()",
 "g0 = ab.group.to_numpy()",
 "fake = []",
 "for _ in range(2000):",
 "    g = rng.permutation(g0)",
 "    m = b[g == 'B'].mean()",
 "    fake.append(m - b[g == 'A'].mean())",
 "big = np.abs(fake) >= abs(diff)",
 'print("p-value:", round(big.mean(), 3))']
APP = ["rng = np.random.default_rng(26)",
 "n = 1000",
 "prior = rng.normal(60, 12, n).clip(20, 98)",
 "uses = rng.random(n) < 1 / (1 + np.exp(-(prior - 60) / 6))",
 "grade = (prior + 2 * uses + rng.normal(0, 6, n)).clip(0, 100).round()",
 "app = pd.DataFrame({'prior': prior.round(), 'uses_app': uses, 'grade': grade})"]
APPRAW = ["g = app.groupby('uses_app')",
 "print(g.grade.mean().round(1).to_string())",
 "print(g.prior.mean().round(1).to_string())"]
APPBAND = ["bins = [0, 50, 60, 70, 100]",
 "app['band'] = pd.cut(app.prior, bins)",
 "t = app.groupby(['band', 'uses_app'],",
 "                observed=True).grade.mean()",
 "print(t.unstack().round(1).to_string())"]
EXP = ["rng = np.random.default_rng(38)",
 "prior = rng.normal(60, 12, 2000).clip(20, 98)",
 "given = rng.permutation([True] * 1000 + [False] * 1000)",
 "grade = (prior + 2 * given + rng.normal(0, 6, 2000)).clip(0, 100).round()",
 "exp = pd.DataFrame({'prior': prior.round(), 'given_app': given, 'grade': grade})"]
EXPR = ["cols = ['prior', 'grade']",
 "m = exp.groupby('given_app')[cols].mean()",
 "print(m.round(1).to_string())"]
G = run(CITY + HOOK)
C = G["city"]
LX = [float(v) for v in C.lanes_km]; AY = [int(v) for v in C.accidents]
RX = [round(float(v), 2) for v in C.lane_rate]; RY = [round(float(v), 2) for v in C.acc_rate]
LB = BIKES
WALK = ["rng = np.random.default_rng(1)",
 "a = rng.normal(0, 1, 100).cumsum()",
 "b = rng.normal(0, 1, 100).cumsum()",
 "r = np.corrcoef(a, b)[0, 1]",
 'print("r:", round(r, 2))']
G2 = run(BIKES)
TX = [float(v) for v in G2["bikes"].temp]; RY0 = [int(v) for v in G2["bikes"].rides]
LA = AB[:0] + CITY[:1] + AB
LAPP = CITY[:1] + APP

# ---------------- Hook + intro
code("Do bike lanes cause accidents?", ["Here's data from thirty cities: kilometres of bike lanes, number of cyclists, and bike accidents in a year. Do bike lanes cause accidents?",
 "The correlation between lanes and accidents is zero point eight. Cities with more lanes have many more accidents.",
 "But bigger cities have more cyclists, and more of everything. So let's divide by the number of cyclists, and compare rates instead.",
 "Per cyclist, the correlation is minus zero point seven one. Cities with more lanes for each cyclist have fewer accidents for each cyclist. The link has flipped.",
 "Same data, opposite stories. In this video, you'll learn what correlation really measures, why it misleads, and how to find out what actually causes what."],
 ["# city: 30 cities (as below)"] + HOOK, ["lanes vs accidents: 0.8", "per cyclist: -0.71"],
 [{}, {"hl": [1, 2], "out": 1}, {"hl": [3, 4, 5]}, {"hl": [6, 7], "out": 2}, {"out": 2}], ch="Do bike lanes cause accidents?", pre=CITY)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Data Science for AI, Unit 6: correlation versus causation.",
 "First, you'll learn what a correlation measures, and how to calculate and read one in pandas.",
 "Then you'll find hidden confounders, like city size, that create links which aren't causes.",
 "Next, you'll meet Simpson's paradox, where a pattern in every group reverses when the groups are combined.",
 "And finally, you'll see how randomised experiments, like A B tests, can show real causes.",
 "After each lesson, we work through an example together, step by step, with real code and real output."],
 ch="Introduction", course=COURSE, unit="Unit 6: Correlation vs Causation",
 topics=["1  Measuring correlation", "2  Hidden confounders", "3  Simpson's paradox", "4  Experiments"], at=[2, 3, 4, 5])
add("bullets", ["Why does this matter so much for AI?",
 "Machine learning models are built to find correlations. They learn which inputs go with which outputs, whether or not one causes the other.",
 "That's fine for predicting. But if people use a model to decide what to change, like where to build bike lanes, a correlation can point them the wrong way.",
 "Knowing the difference between predicting and causing is one of the most important skills in data science."],
 ch="Why it matters for AI", head="Why it matters for AI",
 items=["Models learn correlations", "Fine for predicting", "Risky for deciding", "Predict vs cause"])

# ---------------- Lesson 1
section(1, "Measuring Correlation", "the number from -1 to 1",
 ["Lesson 1. Measuring correlation.", "Correlation puts a single number on how closely two things move together. Let's see what that number means."], "Lesson 1: Measuring correlation")
add("table", ["The correlation coefficient, often called r, always lies between minus one and one.",
 "Close to one means a strong positive link: when one goes up, the other usually goes up too, like temperature and bike rides.",
 "Close to minus one means a strong negative link: when one goes up, the other usually goes down, like rain and rides.",
 "And close to zero means no straight-line link at all. In pandas, you calculate it with corr."],
 ch="Reading r", head="Reading a correlation", cols=["r", "Meaning", "Example"], widths=[2.4, 4.6, 5.2],
 rows=[["near 1", "Strong, rise together", "Temperature, rides"], ["near 0", "No straight-line link", "Shoe size, exam mark"], ["near -1", "Strong, opposite", "Price, sales"]])
add("chart", ["Here's what a strong positive correlation looks like: daily bike rides against temperature, from Unit 4.",
 "The dots rise from left to right, in a fairly tight band. The correlation is zero point eight eight.",
 "Notice that even at zero point eight eight, the dots don't sit on a perfect line. Rain and weekends add scatter.",
 "A correlation of one would mean every dot on one straight line. Real data almost never does that."],
 ch="A strong link", head="Rides vs temperature: r = 0.88", chart="scatter", xr=[-5, 30, 5], yr=[0, 1800, 300],
 series=[dict(x=TX, y=RY0, r=0.04)], xl=9.0, x=-1.4, xlabel="temperature (C)",
 steps=[{"series": [0]}, {"note": "r = 0.88"}, {"note": "Still scattered"}, {"note": "r = 1: perfect line"}])
add("bullets", ["How strong is strong? There's no strict rule, but here's a common guide.",
 "Below about zero point three, in either direction, the link is weak. Between zero point three and zero point seven, it's moderate. Above zero point seven, it's strong.",
 "Another way to read r is to square it. With r of zero point eight eight, r squared is about zero point seven seven, so temperature accounts for roughly three quarters of the ups and downs in rides.",
 "And remember, a strong correlation can still be completely non-causal, as you'll see in a moment."],
 ch="How strong is strong?", head="How strong is strong?",
 items=["Under 0.3: weak", "0.3 to 0.7: moderate", "Over 0.7: strong", "r squared: share explained"])
worked(1, "the bike data", "Calculate the correlation between every\npair of columns in the bike data, then\ntest a curved relationship.", "a matrix, then a curve",
 ["Let's work through an example, with the year of bike data.",
  "We'll get every correlation at once, and then find something correlation can't see."])
code("A correlation matrix", ["We choose four columns, and call corr on all of them at once. That gives a correlation matrix.",
 "Each cell is the correlation between its row and its column. The diagonal is always one, because every column matches itself perfectly.",
 "Rides and temperature: zero point eight eight, strong and positive. Rides and rain: minus zero point four two, a moderate negative link.",
 "Rides and weekend: zero point two three, weak but positive. And temperature and weekend: zero, to two decimal places, which makes sense. The weather doesn't know what day it is."],
 ["# bikes loaded as before"] + CORRM, ["         temp  rain  weekend  rides", "temp     1.00 -0.07     0.00   0.88", "rain    -0.07  1.00    -0.07  -0.42", "weekend  0.00 -0.07     1.00   0.23", "rides    0.88 -0.42     0.23   1.00"],
 [{"hl": [1, 2]}, {"out": 5}, {"out": 5}, {"out": 5}], ch="A correlation matrix", pre=LB)
code("A curve it can't see", ["Now a test. X runs from minus three to three, and y is x squared, a perfect U shape.",
 "Y depends completely on x. If you know x, you know y exactly.",
 "But corrcoef, numpy's correlation function, gives zero.",
 "Correlation only measures straight-line links. Going down on one side and up on the other cancels out. So a correlation near zero doesn't prove there's no relationship. Always draw the scatter plot too."],
 ["import numpy as np"] + CURVE, ["r: 0.0"],
 [{"hl": [1, 2]}, {"hl": [2]}, {"hl": [3], "out": 1}, {"out": 1}], ch="A curve it can't see", pre=[])
code("Chance correlations", ["Here's another warning. We make two completely separate random walks. Each one adds a random step to its previous value, a hundred times.",
 "A and b have nothing to do with each other. They come from separate random numbers.",
 "Yet their correlation is zero point seven five, which looks strong.",
 "Anything that drifts over time, like prices, population or website visits, can correlate with anything else that drifts. That's why so many silly correlations exist, like the sales of two unrelated products in two different countries, both rising over the same ten years."],
 ["import numpy as np"] + WALK, ["r: 0.75"],
 [{"hl": [1, 2, 3]}, {"hl": [2, 3]}, {"hl": [4, 5], "out": 1}, {"out": 1}], ch="Chance correlations", pre=[])
add("table", ["Step by step.", "The matrix showed every pair of columns at once, with temperature as the strongest link to rides.",
 "Rain had a moderate negative link, and weekends a weak positive one.",
 "And the U shaped curve showed the limit: a perfect relationship can still have a correlation of zero."],
 ch="Step by step", head="Step by step: correlation", cols=["Pair", "r", "Strength"], widths=[4.6, 2.4, 5.2],
 rows=[["rides, temp", "0.88", "Strong positive"], ["rides, rain", "-0.42", "Moderate negative"], ["rides, weekend", "0.23", "Weak positive"], ["y = x squared", "0.0", "Curve, not a line"]])
tips(["Result: temperature links most to rides", "Tip: always plot the scatter", "Tip: describe strength in words"],
 ["The result: temperature has the strongest link to rides, followed by rain.",
  "A tip. Never report a correlation without looking at the scatter plot. Curves, outliers and separate groups can all fool the number.",
  "Another tip. Describe the strength in words, like strong, moderate or weak, so non-experts understand it."])
mistakes(["Zero means no link", "One outlier sets r", "Correlation as proof"],
 ["Three mistakes to avoid.", "First, assuming a correlation of zero means no relationship. It only means no straight-line relationship.",
  "Second, ignoring outliers. A single extreme point can create a strong correlation, or hide one.",
  "Third, treating a correlation as proof that one thing causes the other. That's the rest of this video."])
practice("Hours of sleep and test scores have\nr = 0.45. Describe the link in words.",
 "A moderate positive link: more\nsleep tends to go with higher scores.",
 ["Your turn.", "Hours of sleep and test scores have a correlation of zero point four five. How would you describe the link in words?", "Pause and think.",
  "A moderate positive link. Students who sleep more tend to score higher, but with plenty of exceptions.", "Moderate, positive, not proof."], a_at=3)

# ---------------- Lesson 2
section(2, "Hidden Confounders", "the third thing behind the link",
 ["Lesson 2. Hidden confounders.", "When two things move together, there's often a third thing pushing both of them. Let's learn to find it."], "Lesson 2: Hidden confounders")
add("bullets", ["A confounder is a hidden variable that affects both things you're comparing, and creates a link between them.",
 "The classic example: ice cream sales and swimming accidents rise and fall together. Ice cream doesn't cause accidents. Hot weather causes both.",
 "With the bike lanes, the confounder is city size. Bigger cities have more cyclists, so they build more lanes, and they also have more accidents.",
 "Whenever you see a surprising correlation, ask: what else could be driving both of these?"],
 ch="What a confounder is", head="Confounders",
 items=["A third variable", "Ice cream and accidents: heat", "Lanes and accidents: city size", "Ask what drives both"])
add("table", ["There are a few ways to deal with a confounder.",
 "Use rates: divide by the confounder, like accidents per thousand cyclists. That's what we did in the opening example.",
 "Compare within groups: split the data by the confounder, like small, medium and large cities, and look for the link inside each group.",
 "Or, best of all, run an experiment, where you choose who gets the change at random. We'll do that in Lesson 4."],
 ch="Dealing with confounders", head="Dealing with confounders", cols=["Method", "Idea"], widths=[4.2, 8.0],
 rows=[["Rates", "Divide by the confounder"], ["Within groups", "Compare like with like"], ["Experiment", "Random assignment"]])
add("bullets", ["Sometimes the cause runs the opposite way to the one you expect. That's called reverse causation.",
 "Cities with more police officers often have more crime. That doesn't mean police cause crime. More crime leads cities to hire more police.",
 "People who use a medicine may be sicker than people who don't, because sick people are the ones who take it.",
 "So for every link, ask both questions: could A cause B, and could B cause A?"],
 ch="Reverse causation", head="Reverse causation",
 items=["The arrow can point back", "Crime leads to more police", "Sick people take medicine", "Ask both directions"])
worked(2, "the thirty cities", "Look at the bike lane data as raw\ntotals and as rates per 1,000 cyclists,\nand compare the two pictures.", "totals, then rates",
 ["Let's work through the opening example properly, with charts.",
  "First the totals, then the rates."])
add("chart", ["Here are the thirty cities, with kilometres of bike lanes across, and accidents up.",
 "The dots rise steeply from left to right. More lanes, more accidents. A correlation of zero point eight.",
 "But the cities on the right are the big ones, with the most cyclists. The cities on the left are small towns.",
 "This chart is really showing city size. Both numbers grow with the number of people on bikes."],
 ch="Totals", head="Bike lanes vs accidents (totals)", chart="scatter", xr=[0, 180, 30], yr=[0, 900, 150],
 series=[dict(x=LX, y=AY, r=0.09)], xl=9.0, x=-1.4, xlabel="km of bike lanes",
 steps=[{"series": [0]}, {"note": "r = 0.8"}, {"note": "Right: big cities"}, {"note": "It's city size"}])
add("chart", ["Now the same cities as rates. Across: kilometres of lane for every thousand cyclists. Up: accidents for every thousand cyclists.",
 "The dots now fall from left to right. A correlation of minus zero point seven one.",
 "Cities that build more lanes for each cyclist have fewer accidents for each cyclist.",
 "Dividing by the confounder removed the size effect, and revealed the opposite story. This is still a correlation, not proof, but it's a much fairer comparison."],
 ch="Rates", head="Per 1,000 cyclists: lanes vs accidents", chart="scatter", xr=[0.8, 1.6, 0.2], yr=[5, 9, 1], cut=True,
 series=[dict(x=RX, y=RY, r=0.09, col=1)], xl=9.0, x=-1.4, xlabel="km of lane per 1,000 cyclists",
 steps=[{"series": [0]}, {"note": "r = -0.71"}, {"note": "More lanes, fewer accidents"}, {"note": "Fairer, not proof"}])
add("table", ["Step by step.", "The totals showed a strong positive link, because big cities have more of everything.",
 "The rates removed city size, and the link became strongly negative.",
 "The lesson: before you trust a correlation between totals, divide by the obvious confounder, usually the number of people involved."],
 ch="Step by step", head="Step by step: confounders", cols=["View", "r", "Story"], widths=[4.4, 2.2, 5.6],
 rows=[["Totals", "0.80", "Lanes cause accidents?"], ["Per 1,000 cyclists", "-0.71", "Lanes linked to safety"]])
tips(["Result: the link flipped", "Tip: divide by population", "Tip: list possible confounders"],
 ["The result: once we compared rates, the link between lanes and accidents flipped from positive to negative.",
  "A tip. When comparing places, divide by population or by the number of people involved. Size is the most common confounder of all.",
  "Another tip. Before analysing any link, write a list of possible confounders. It's quicker than discovering them after a wrong conclusion."])
mistakes(["Totals across sizes", "One confounder only", "Rates as proof"],
 ["Three mistakes to avoid.", "First, comparing totals across places of different sizes.",
  "Second, assuming one fix removes every confounder. Weather, hills and traffic could all still matter.",
  "Third, treating the rate correlation as proof. It's fairer evidence, but it's still a correlation."])
practice("Towns with more doctors have more\nsick people. Do doctors cause illness?\nWhat's the confounder?",
 "No. Town size (population)\ndrives both.",
 ["Your turn.", "Towns with more doctors have more sick people. Do doctors cause illness? What's the confounder?", "Pause and think.",
  "No. Town size, the population, drives both. Bigger towns have more doctors and more sick people.", "Size again."], a_at=3)

# ---------------- Lesson 3
section(3, "Simpson's Paradox", "when combining groups flips the answer",
 ["Lesson 3. Simpson's paradox.", "Here's one of the strangest results in statistics. A pattern can hold in every group, and reverse when you add the groups together."], "Lesson 3: Simpson's paradox")
add("bullets", ["Simpson's paradox happens when groups of different sizes are combined, and a confounder decides which group people end up in.",
 "It sounds impossible, but it has happened in real hospital studies, university admissions and sports statistics.",
 "The cause is always the same: the groups being compared contain very different mixes of easy and hard cases.",
 "The fix is to look inside the groups, and to ask whether the overall total is a fair comparison."],
 ch="The paradox", head="Simpson's paradox",
 items=["Groups of different sizes", "Real studies have shown it", "Different mixes of cases", "Look inside the groups"])
add("bullets", ["A famous real case comes from the University of California, Berkeley, in nineteen seventy three.",
 "Overall, men applying for graduate study were admitted at a noticeably higher rate than women, and the university was worried about bias.",
 "But when researchers looked department by department, most departments admitted women at a similar or slightly higher rate.",
 "The difference came from where people applied. More women applied to very competitive departments, which turned most applicants away."],
 ch="A real case", head="A real case: Berkeley, 1973",
 items=["Overall: men admitted more", "By department: little difference", "Women applied to harder departments", "Mix of cases again"])
worked(3, "two hospitals", "Hospital A and hospital B each treated\n500 patients. Which hospital has the\nbetter recovery rate?", "overall, then by group",
 ["Let's work through an example, with two hospitals and made-up numbers that show the paradox clearly.",
  "Each hospital treated mild and severe cases."])
code("Two hospitals", ["Here's the data as a small table. Each row is one hospital and one kind of case.",
 "Hospital A treated one hundred mild cases and four hundred severe ones.",
 "Hospital B did the opposite: four hundred mild cases, and just one hundred severe ones.",
 "We'll compare the recovery rates, first for all patients, then separately for mild and severe cases."],
 ["import pandas as pd"] + HOSP + ["print(h.to_string(index=False))"], ["hospital   case  patients  recovered", "       A   mild       100         95", "       A severe       400        300", "       B   mild       400        360", "       B severe       100         65"],
 [{"hl": [1, 2, 3]}, {"hl": [4], "out": 3}, {"hl": [4], "out": 5}, {"hl": [5, 6], "out": 5}], ch="Two hospitals", pre=[])
code("The paradox", ["First, the overall rates. We add up patients and recoveries for each hospital, and divide.",
 "Hospital A: seventy nine percent recover. Hospital B: eighty five percent. B looks better.",
 "Now the rates by kind of case, in a pivot table.",
 "Mild cases: A ninety five percent, B ninety percent. Severe cases: A seventy five, B sixty five. Hospital A is better for both kinds of patient, yet worse overall."],
 ["# h loaded as before"] + SIMP, ["hospital", "A    0.79", "B    0.85", "hospital     A     B", "case                ", "mild      0.95  0.90", "severe    0.75  0.65"],
 [{"hl": [1, 2, 3, 4]}, {"out": 3}, {"hl": [5, 6, 7, 8]}, {"out": 7}], ch="The paradox", pre=["import pandas as pd"] + HOSP)
add("chart", ["Here are the recovery rates by kind of case.",
 "For mild cases, hospital A beats hospital B. For severe cases, hospital A beats hospital B again, by ten points.",
 "So why is A worse overall? Because most of A's patients were severe cases, which are much harder to treat.",
 "A's overall rate is dragged down by its difficult patients, not by worse care. If anything, A is the better hospital."],
 ch="Inside the groups", head="Recovery rate by kind of case (%)", chart="bar", xr=[0, 3, 1], yr=[0, 100, 20],
 cats=["Mild", "Severe"], series=[dict(y=[95, 75], label="Hospital A"), dict(y=[90, 65], label="Hospital B")], vals=True, xl=6.6, x=-2.2,
 steps=[{"series": [0, 1]}, {"note": "A wins both"}, {"note": "A: mostly severe"}, {"note": "A is better"}])
add("table", ["Step by step.", "Overall, B looked better: eighty five percent against seventy nine.",
 "Inside each group, A was better: by five points for mild cases, and ten for severe.",
 "The confounder was severity. It decided which hospital people went to, and it also decided how likely they were to recover."],
 ch="Step by step", head="Step by step: the paradox", cols=["Comparison", "A", "B"], widths=[5.2, 3.5, 3.5],
 rows=[["Overall", "79%", "85%"], ["Mild cases", "95%", "90%"], ["Severe cases", "75%", "65%"], ["Severe share", "80%", "20%"]])
tips(["Result: A is better in every group", "Tip: check the mix of cases", "Tip: break totals down"],
 ["The result: hospital A gives better care to every kind of patient, even though its overall rate is lower.",
  "A tip. When two groups are compared, always check whether they contain the same mix of easy and hard cases.",
  "Another tip. Break overall rates down by the most important category. If the answer flips, the overall rate is misleading."])
mistakes(["Trusting overall rates", "Ignoring group sizes", "Splitting by everything"],
 ["Three mistakes to avoid.", "First, ranking hospitals, schools or companies on overall rates without checking their mix.",
  "Second, ignoring how many people are in each group. The paradox comes from unequal sizes.",
  "Third, splitting the data by every possible category until something interesting appears. Choose the split for a reason, before you look."])
practice("School X has lower average results\nthan school Y, but does better with\nevery type of pupil. How?",
 "X has more pupils from groups\nthat score lower everywhere.",
 ["Your turn.", "School X has lower average results than school Y, but does better with every type of pupil. How is that possible?", "Pause and think.",
  "School X teaches more pupils from groups that score lower at every school, so its overall average is pulled down. It's Simpson's paradox.", "Different mixes, different totals."], a_at=3)

# ---------------- Lesson 4
section(4, "Experiments", "how to find real causes",
 ["Lesson 4. Experiments.", "Confounders are hard to remove after the fact. Experiments stop them from appearing in the first place."], "Lesson 4: Experiments")
add("bullets", ["In a randomised experiment, you decide at random who gets the change and who doesn't.",
 "Because the choice is random, the two groups end up alike in every way, on average: age, size, motivation, everything, even things you never measured.",
 "So if the groups end up different, the only systematic difference between them is the change you made. That's evidence of a real cause.",
 "Medicine calls this a randomised controlled trial. Websites and apps call it an A B test."],
 ch="Randomised experiments", head="Randomised experiments",
 items=["Random choice of who gets it", "Groups alike in every way", "Only difference: the change", "Trials and A/B tests"])
add("bullets", ["But even in a perfect experiment, the two groups will differ a little by pure chance.",
 "So we need to ask: is the difference we saw bigger than chance alone would usually produce?",
 "A permutation test answers that directly. It shuffles the group labels many times, as if the change did nothing, and counts how often chance produces a difference as big as the real one.",
 "That share is called the p value. A small p value, like under five percent, means chance alone rarely produces a gap that large."],
 ch="Could it be chance?", head="Could it be chance?",
 items=["Groups differ by chance", "Bigger than chance?", "Shuffle the labels", "p-value: how often chance wins"])
add("bullets", ["Experiments aren't always possible. You can't randomly make people smoke, or randomly give cities more bike lanes.",
 "Then data scientists look for natural experiments, where something close to random happened by itself, like a new rule that applied to some towns but not others.",
 "They also combine many kinds of evidence: a strong link, the right timing, a dose effect, where more of the cause gives more of the result, and a sensible explanation.",
 "That's how we know smoking causes cancer, without ever running a randomised experiment on people."],
 ch="When you can't experiment", head="When you can't experiment",
 items=["Some experiments are wrong", "Natural experiments", "Many kinds of evidence", "How we know smoking kills"])
worked(4, "a new checkout button", "An online shop shows half its visitors\nthe old checkout button (A) and half a\nnew one (B), at random. Does B work?", "compare, then shuffle",
 ["Let's work through an example. A shop ran an A B test on four thousand visitors, two thousand in each group.",
  "First we'll compare the buying rates, then check whether the difference could be chance."])
code("The A/B result", ["We group by A or B, and take the mean of the bought column, which is true or false. That gives the share of visitors who bought something.",
 "Group A, with the old button: nine point nine percent bought.",
 "Group B, with the new button: twelve percent.",
 "A difference of about two percentage points. That's promising, but is it real, or just the luck of which visitors landed in each group?"],
 ["# ab: 4,000 visitors, A or B"] + ABRES, ["group", "A    0.099", "B    0.120", "difference: 0.02"],
 [{"hl": [1]}, {"hl": [2], "out": 2}, {"out": 3}, {"hl": [3, 4], "out": 4}], ch="The A/B result", pre=LA)
code("A permutation test", ["We take the bought values, and the real group labels.",
 "Then, two thousand times, we shuffle the labels at random, as if the button made no difference, and record the gap between the shuffled groups.",
 "Finally, we count how often a shuffled gap was at least as big as the real one.",
 "The p value is zero point zero three eight. Chance alone produced a gap this big only about four times in a hundred. That's good evidence that the new button really does help."],
 ["# ab and diff as before"] + PERM, ["p-value: 0.038"],
 [{"hl": [1, 2, 3]}, {"hl": [4, 5, 6, 7, 8]}, {"hl": [9]}, {"hl": [10], "out": 1}], ch="A permutation test", pre=LA + [ABRES[0], ABRES[2]])
add("table", ["Step by step.", "Random assignment made the two groups alike, so the button was the only real difference.",
 "Group B bought more often: twelve percent against nine point nine.",
 "And the permutation test showed that chance would rarely produce such a gap. Together, that's the strongest kind of evidence that the change caused the result."],
 ch="Step by step", head="Step by step: the A/B test", cols=["Step", "Result"], widths=[4.6, 7.6],
 rows=[["Random groups", "Alike except the button"], ["Buying rate", "A 9.9%, B 12.0%"], ["Permutation test", "p = 0.038"], ["Conclusion", "B likely helps"]])
tips(["Result: the new button helps", "Tip: decide the test before", "Tip: big samples, small effects"],
 ["The result: the new button probably raises buying by about two percentage points.",
  "A tip. Decide what you'll measure, and how long the test will run, before you start. Stopping as soon as the result looks good is a common way to fool yourself.",
  "Another tip. Small effects need big samples. With only two hundred visitors per group, a two point difference would easily be chance."])
mistakes(["Choosing groups by hand", "Stopping early", "p-value as importance"],
 ["Three mistakes to avoid.", "First, choosing who gets the change by hand. Your choices can bring confounders right back in.",
  "Second, peeking every day and stopping the moment the result looks good.",
  "Third, treating a small p value as proof that the effect is big or important. It only says the effect probably isn't zero."])
practice("A test gives p = 0.41. What does that\nmean for the new design?",
 "Chance often makes a gap that big:\nno good evidence it works.",
 ["Your turn.", "An A B test of a new design gives a p value of zero point four one. What does that mean?", "Pause and think.",
  "Chance alone produces a gap that big about four times in ten. There's no good evidence that the new design makes a difference.", "Big p, weak evidence."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "does the study app raise grades?",
 ["Now, let's put the whole unit together.", "A company claims that students who use its study app get much higher grades. Let's test that claim properly."], "The whole unit: does the study app raise grades?")
add("bullets", ["Here's the plan, using every idea from this unit.",
 "First, the claim itself: compare the grades of students who chose to use the app with those who didn't.",
 "Second, look for a confounder. Students who were already doing well might be more likely to use the app.",
 "And third, look at an experiment where the app was given out at random, to see the real effect."],
 ch="The plan", head="The plan",
 items=["Check the raw claim", "Look for a confounder", "Compare within groups", "Use the random experiment"])
code("The raw claim", ["The first dataset has a thousand students: their grade last year, whether they chose to use the app, and their grade this year.",
 "App users averaged sixty nine point five this year. Non-users averaged fifty three point one. A gap of over sixteen points. That's the company's claim.",
 "But look at last year's grades, before anyone used the app: sixty seven point four for app users, and fifty two point seven for non-users.",
 "The app users were already almost fifteen points ahead. Strong students chose the app. That's a confounder."],
 ["# app: 1,000 students"] + APPRAW, ["uses_app", "False    53.1", "True     69.5", "uses_app", "False    52.7", "True     67.4"],
 [{"hl": [1]}, {"hl": [2], "out": 3}, {"hl": [3], "out": 6}, {"out": 6}], ch="The raw claim", pre=LAPP)
code("Within groups", ["Now we compare like with like. Cut puts each student into a band by last year's grade.",
 "Then we group by band and app use, and unstack to see users and non-users side by side.",
 "Within each band, app users still do better, but only by between two and six and a half points, not sixteen.",
 "Comparing within groups removed most of the confounding. But students in the same band can still differ, for example in motivation, so even this isn't a perfect answer."],
 ["# app loaded as before"] + APPBAND, ["uses_app   False  True ", "band                   ", "(0, 50]     43.5   49.9", "(50, 60]    56.3   58.4", "(60, 70]    63.7   68.0", "(70, 100]   73.0   78.7"],
 [{"hl": [1, 2]}, {"hl": [3, 4, 5]}, {"out": 6}, {"out": 6}], ch="Within groups", pre=LAPP, maxh=6.2)
code("The experiment", ["Finally, a school ran an experiment with two thousand students. Half were given the app at random.",
 "We compare the two groups' grades from last year, and this year.",
 "Last year, the groups were almost identical: fifty nine point nine, and sixty. Random assignment worked.",
 "This year, the students given the app scored sixty two point one, against fifty nine point nine. A real effect, of about two points."],
 ["# exp: 2,000 students, random"] + EXPR, ["           prior  grade", "given_app              ", "False       59.9   59.9", "True        60.0   62.1"],
 [{}, {"hl": [1, 2, 3]}, {"out": 4}, {"out": 4}], ch="The experiment", pre=CITY[:1] + EXP)
add("chart", ["Here are the three answers to the same question, side by side.",
 "The raw comparison said the app adds about sixteen points.",
 "Comparing within bands of last year's grades cut that to about four and a half points, on average across the bands.",
 "And the randomised experiment gave the real effect: about two points. The app helps a little, but most of the company's claim came from who chose to use it."],
 ch="Three answers", head="How much does the app add? (points)", chart="bar", xr=[0, 4, 1], yr=[0, 18, 3],
 cats=["Raw claim", "Within bands", "Experiment"], series=[dict(y=[16.4, 4.6, 2.2], fmt="{:.1f}")], vals=True, xl=7.6, x=-2.0,
 steps=[{"series": [0]}, {"hl": [0], "note": "Raw: +16.4"}, {"hl": [1], "note": "Within bands: 4.6"}, {"hl": [2], "note": "Experiment: +2.2"}])
add("table", ["Here's how we'd report this to the school.",
 "The company's claim of sixteen points is mostly a confounder: strong students chose the app.",
 "The random experiment shows a real but small effect, of about two points.",
 "So the app is worth using, but it shouldn't be sold as a big fix. And the honest number to quote is the one from the experiment."],
 ch="The report", head="Report to the school", cols=["Evidence", "Effect", "Trust"], widths=[4.4, 2.8, 5.0],
 rows=[["Raw comparison", "+16.4", "Low: confounded"], ["Within bands", "+4.6", "Medium"], ["Random experiment", "+2.2", "High"]])
add("table", ["Here's a checklist for any claim that one thing causes another. Use it on news stories, adverts and your own results.",
 "Is it a correlation, or an experiment? Could a confounder, like size or ability, drive both?",
 "Could the arrow point the other way? Are the groups the same mix, or could Simpson's paradox be at work?",
 "And could it be chance? With these five questions, you'll see through most misleading claims in seconds."],
 ch="Causal claim checklist", head="Checklist for a causal claim", cols=["Ask", "Watch for"], widths=[5.4, 6.8],
 rows=[["Experiment or observation?", "No random groups"], ["Confounder?", "Size, ability, weather"], ["Reverse?", "B causes A"], ["Same mix?", "Simpson's paradox"], ["Chance?", "Small samples, high p"]])
add("bullets", ["One last idea before we finish. Correlations are still very useful, as long as you use them for the right job.",
 "If you only need to predict, like which students might need extra help, a correlation with last year's grades is perfectly fine, whatever causes it.",
 "But if you want to change something, like giving every student the app, you need a cause, because only a cause will change the result.",
 "Machine learning is brilliant at prediction. Deciding what to change still needs the careful thinking from this unit."],
 ch="Predict or change?", head="Predict, or change?",
 items=["Correlations predict well", "Fine for spotting who needs help", "Changing things needs causes", "ML predicts; you still think"])
add("bullets", ["How could you take this further?",
 "Run a permutation test on the experiment, to check that the two point gap is bigger than chance.",
 "Look at whether the effect differs for weaker and stronger students. A small average effect might hide a big effect for some.",
 "And measure how much students actually used the app, not just whether they had it. In Unit 7, you'll prepare data like this for a machine learning model, without letting any answers leak in."],
 ch="Going further", head="Going further",
 items=["Permutation test the experiment", "Effects for different students", "Measure actual use", "Next: preparing data for a model"])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Correlation runs from minus one to one, and only measures straight-line links.",
 "A confounder drives both variables, so compare rates, or compare within groups.",
 "Simpson's paradox can flip a result when groups with different mixes are combined.",
 "Randomised experiments remove confounders, and a permutation test checks for chance.",
 "And for AI: models learn correlations, so be careful before using them to decide what to change."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["r: straight-line links", "Confounders: rates, groups", "Simpson's paradox", "Experiments and p-values", "Models learn correlations"])
practice("A news story says people who drink\ncoffee live longer. What would you\nask before believing it?",
 "What else differs between coffee\ndrinkers? Was it an experiment?",
 ["One last question.", "A news story says people who drink coffee live longer. What would you ask before believing that coffee is the cause?", "Pause and think.",
  "Ask what else differs between coffee drinkers and others, like income, health or work, and ask whether it was an experiment or just an observation.", "Look for the confounder."], a_at=3)
add("outro", ["That's Unit 6. You can now measure correlation, find confounders, spot Simpson's paradox, and test causes with experiments.",
 "Try it yourself: find a surprising correlation in the news, and list three possible confounders.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 7, preparing data for a model: splitting, scaling, encoding, and avoiding data leaks. See you there."], next="Next: Unit 7, Preparing Data for a Model")

load_api(S, META["slug"])
if __name__ == "__main__": main(S, META)
