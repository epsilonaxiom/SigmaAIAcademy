from math_ai_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="math_ai_u6", course=COURSE, unit_no=6, unit="Probability", units=UNITS,
 title="Math for AI, Unit 6: Probability (Conditional Probability, Bayes' Rule, Softmax, Cross-Entropy)",
 summary="Every answer an AI model gives is a probability. Learn what a probability is and how to estimate one by counting or by simulation, how to combine events with the addition and multiplication rules, what conditional probability means and how Bayes' rule updates a belief with evidence, what a probability distribution and an expected value are, and how a model turns raw scores into probabilities with softmax and is graded with cross-entropy loss. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete Python program: a spam filter built from scratch with Bayes' rule. Every program shown has been run, and its real output is on screen.",
 prev="Math for AI, Unit 5: Gradients and Gradient Descent", next="Math for AI, Unit 7: Statistics and Distributions",
 tags="math for AI, probability for machine learning, probability explained, conditional probability, Bayes rule, Bayes theorem, independent events, expected value, probability distribution, softmax explained, cross-entropy loss, log probability, naive Bayes from scratch, spam filter python, Sigma AI Academy",
 hashtags="#MathForAI #Probability #AI",
 thumb=("MATH FOR AI  ·  UNIT 6", "PROBABILITY", "FOR AI", "chance, Bayes, softmax"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def plot(head, say, ch=None, **k): add("plot", say, ch=ch or head, head=head, **k)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Math for A I, Unit 6: probability.",
 "Ask an image model what is in a photo, and it does not say cat. It says cat, with a probability of ninety-two percent. A spam filter, a chatbot, a self-driving car: all of them answer with probabilities, because the world is uncertain, and a good model knows how sure it is.",
 "First, you'll learn what a probability is, and how to estimate one.",
 "Then you'll combine events, with two simple rules.",
 "You'll update a belief with new evidence, using Bayes' rule.",
 "You'll describe a whole set of outcomes, with a distribution and an expected value.",
 "And you'll see how a model turns its scores into probabilities, and how it is graded.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 6: Probability",
 topics=["1  What a probability is", "2  Combining events", "3  Conditional probability and Bayes", "4  Distributions and expected value", "5  Softmax and cross-entropy"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "What a Probability Is", "a number between 0 and 1",
 ["Lesson 1. What a probability is.", "A probability measures how likely something is, on a scale from zero to one."], "Lesson 1: What a probability is")
add("table", ["Four words come up again and again. We'll use a six-sided die as the example.",
 "An outcome is one thing that can happen. The die shows a four.",
 "The sample space is the set of all outcomes: one to six.",
 "An event is a set of outcomes that we care about. For example: the die shows an even number.",
 "And the probability of an event is a number from zero to one. Zero means impossible. One means certain."],
 ch="Four words", head="Four words", cols=["Word", "Meaning", "With a die"], widths=[3.0, 5.2, 4.0],
 rows=[["Outcome", "One thing that can happen", "a 4"], ["Sample space", "All the outcomes", "1, 2, 3, 4, 5, 6"], ["Event", "The outcomes we care about", "an even number"], ["Probability", "How likely: from 0 to 1", "P(even) = 0.5"]])
add("big", ["When every outcome is equally likely, the probability of an event is a count: the number of outcomes in the event, divided by the total number of outcomes.",
 "For an even number, three outcomes out of six: one half, or zero point five, or fifty percent. They all mean the same thing.",
 "We write it as P, then the event in brackets."],
 ch="Counting", head="Probability by counting", text="P(event)  =\noutcomes in the event  /  all outcomes", sub="P(even) = 3 / 6 = 0.5 = 50%", sc=0.8)
add("bullets", ["Two rules follow at once.",
 "The probabilities of all the outcomes add up to one. Something must happen.",
 "So the probability that an event does not happen is one, minus the probability that it does. This is called the complement.",
 "If the chance of rain is zero point three, the chance of no rain is zero point seven.",
 "The complement is often a shortcut. When an event is hard to count, count its opposite."],
 ch="Two rules", head="Two rules",
 items=["All the outcomes together:  total = 1", "Complement:  P(not A) = 1 - P(A)", "P(rain) = 0.3,  so  P(no rain) = 0.7", "Hard to count? Count the opposite"])
code("Probability by simulation", ["There is a second way to find a probability: try it many times, and count. Here, Num pie rolls a die ten thousand times.",
 "A random number generator, with a seed, so that the run can be repeated. And ten thousand rolls, from one to six.",
 "The first eight rolls: six, four, four, two, and so on.",
 "This line marks every roll that is even.",
 "The mean of true and false values is the fraction that are true. After ten rolls, it is zero point six. After a hundred, zero point five.",
 "After ten thousand, zero point five zero one nine. The more you try, the closer the fraction gets to the true probability. That is called the law of large numbers."],
 ["import numpy as np", "rng = np.random.default_rng(0)", "rolls = rng.integers(1, 7, size=10000)", "print(rolls[:8])", "even = rolls % 2 == 0", "print(np.mean(even[:10]))", "print(np.mean(even[:100]))", "print(np.mean(even))"], ["[6 4 4 2 2 1 1 1]", "0.6", "0.5", "0.5019"],
 [None, {"hl": [1, 2]}, {"hl": [3], "out": 1}, {"hl": [4], "note": "True where the roll is even"}, {"hl": [5, 6], "out": 3}, {"hl": [7], "out": 4, "note": "More tries: closer to 0.5"}], ch="By simulation")
add("bullets", ["Why does A I care?",
 "A model's answer is a probability. This photo is a cat, with probability zero point nine two. This email is spam, with probability zero point nine eight.",
 "A language model gives a probability to every possible next word, and picks from them.",
 "A model learns its probabilities from data, by something very close to counting.",
 "And a probability lets you decide what to do. At ninety-nine percent, block the email. At sixty percent, ask a human."],
 ch="Why AI cares", head="Why AI cares",
 items=["Every answer comes with a probability", "A language model: one for each next word", "Learned from data, much like counting", "Sure? Act.  Unsure? Ask a human"])
worked(1, "probabilities from a dataset", "A dataset has 500 photos:\n200 cats, 250 dogs and 50 birds.\nOne photo is picked at random.\nFind P(cat), P(not dog) and P(cat or bird).", "count, then divide by the total",
 ["Let's work through an example. A dataset has five hundred photos: two hundred cats, two hundred and fifty dogs, and fifty birds. One photo is picked at random.",
  "We'll find the probability of a cat, of anything except a dog, and of a cat or a bird."])
add("table", ["Step by step.",
 "A cat: two hundred photos out of five hundred. Zero point four.",
 "Not a dog: use the complement. The probability of a dog is zero point five, so the answer is one minus zero point five: zero point five.",
 "A cat or a bird: a photo cannot be both, so we add the counts. Two hundred and fifty out of five hundred: zero point five.",
 "The last two answers are equal, and that is no accident. Not a dog, and a cat or a bird, are the same event."],
 ch="Step by step", head="Step by step: count and divide", cols=["Event", "Calculation", "Probability"], widths=[3.4, 5.4, 3.0],
 rows=[["Cat", "200 / 500", "0.4"], ["Not a dog", "1 - 250 / 500", "0.5"], ["Cat or bird", "(200 + 50) / 500", "0.5"]])
code("The program", ["Here is the program.",
 "The counts are in a dictionary, and the total is five hundred.",
 "This line divides every count by the total. Cat: zero point four. Dog: zero point five. Bird: zero point one. Together, they add up to one.",
 "Not a dog: one, minus zero point five.",
 "And a cat or a bird: zero point four, plus zero point one."],
 ["counts = {\"cat\": 200, \"dog\": 250, \"bird\": 50}", "total = sum(counts.values())", "p = {k: v / total for k, v in counts.items()}", "print(total)", "print(p)", "print(1 - p[\"dog\"])", "print(p[\"cat\"] + p[\"bird\"])"], ["500", "{'cat': 0.4, 'dog': 0.5, 'bird': 0.1}", "0.5", "0.5"],
 [None, {"hl": [0, 1, 3], "out": 1}, {"hl": [2, 4], "out": 2, "note": "count / total"}, {"hl": [5], "out": 3, "note": "Complement"}, {"hl": [6], "out": 4, "note": "Add: no overlap"}], ch="The program")
tips(["Result: P(cat) = 0.4, P(not dog) = 0.5, P(cat or bird) = 0.5", "Tip: check that your probabilities add up to 1", "Tip: a probability is never below 0 or above 1"],
 ["The result: a cat, zero point four. Not a dog, zero point five. A cat or a bird, zero point five.",
  "A tip. Check that the probabilities of all the outcomes add up to one.",
  "Another tip. A probability is never below zero, or above one. If you get one point two, look for a mistake."])
mistakes(["Dividing by the wrong total", "Mixing up 0.4 and 4%: 0.4 is 40%", "Trusting a simulation with very few tries"],
 ["Three mistakes to avoid.", "First, dividing by the wrong total. Always ask: out of how many?",
  "Second, mixing up zero point four and four percent. Zero point four is forty percent.",
  "Third, trusting a simulation with very few tries. After ten rolls, we had zero point six, not zero point five."])
practice("A test set has 80 emails: 20 are spam.\nOne email is picked at random.\nWhat are P(spam) and P(not spam)?",
 "P(spam) = 20 / 80 = 0.25\nP(not spam) = 1 - 0.25 = 0.75",
 ["Your turn.", "A test set has eighty emails, and twenty of them are spam. One email is picked at random. What is the probability of spam, and of not spam?", "Pause and think.",
  "Zero point two five, and zero point seven five.", "Twenty out of eighty is one quarter. The complement is three quarters."], a_at=3)

# ---------------- Lesson 2
section(2, "Combining Events", "or, and, independent",
 ["Lesson 2. Combining events.", "Real questions involve more than one event. This one or that one. This one and that one."], "Lesson 2: Combining events")
add("bullets", ["Start with or. What is the probability that A happens, or B happens?",
 "If the two events cannot happen together, just add. A die shows a one or a two: one sixth plus one sixth.",
 "If they can happen together, adding counts the overlap twice. So subtract it once.",
 "A die shows an even number, or a number above three. Even is three outcomes. Above three is three outcomes. But four and six are in both. Three plus three, minus two, is four outcomes out of six.",
 "This is the addition rule."],
 ch="Or: the addition rule", head="Or: the addition rule",
 items=["No overlap:  P(A or B) = P(A) + P(B)", "Overlap:  P(A) + P(B) - P(A and B)", "Even or above 3:  3/6 + 3/6 - 2/6 = 4/6", "Never count the overlap twice"])
add("bullets", ["Now and. What is the probability that A and B both happen?",
 "Two events are independent when one tells you nothing about the other. Two coin flips. Two rolls of a die.",
 "For independent events, multiply. Two heads in a row: one half times one half, which is one quarter.",
 "Three heads: one eighth. Every extra event multiplies by a number below one, so the result shrinks fast.",
 "This is the multiplication rule. If the events are not independent, we need the next lesson."],
 ch="And: the multiplication rule", head="And: the multiplication rule",
 items=["Independent: one tells nothing about the other", "P(A and B) = P(A) × P(B)", "Two heads:  0.5 × 0.5 = 0.25", "More events: the product shrinks fast"])
code("Two dice", ["Let's test both rules, by rolling two dice a hundred thousand times.",
 "The arrays a and b hold the two dice.",
 "This line is true when both dice show a six. The ampersand means and.",
 "This one is true when at least one shows a six. The bar means or.",
 "Both sixes happened zero point zero two eight of the time. The multiplication rule says one sixth times one sixth: one in thirty-six, which is also zero point zero two eight.",
 "At least one six: zero point three zero four. The addition rule says one sixth, plus one sixth, minus one thirty-sixth: zero point three zero six. Close, as a simulation should be."],
 ["import numpy as np", "rng = np.random.default_rng(1)", "a = rng.integers(1, 7, size=100000)", "b = rng.integers(1, 7, size=100000)", "two = (a == 6) & (b == 6)", "any6 = (a == 6) | (b == 6)", "print(np.mean(two).round(3), round(1/36, 3))", "print(np.mean(any6).round(3), round(11/36, 3))"], ["0.028 0.028", "0.304 0.306"],
 [None, {"hl": [1, 2, 3]}, {"hl": [4], "note": "& means and"}, {"hl": [5], "note": "| means or"}, {"hl": [6], "out": 1, "note": "1/6 × 1/6 = 1/36"}, {"hl": [7], "out": 2, "note": "1/6 + 1/6 - 1/36 = 11/36"}], ch="In NumPy")
add("bullets", ["Why does A I care?",
 "A language model builds a sentence one word at a time. The probability of the whole sentence is the product of the probabilities of its words.",
 "Multiply fifty numbers below one, and the result is tiny. So tiny that a computer can round it to zero.",
 "That is why A I works with logarithms of probabilities. From Unit 1: the log of a product is a sum of logs. Sums are safe.",
 "We'll use that idea in Lesson 5, and again in the final program."],
 ch="Why AI cares", head="Why AI cares",
 items=["A sentence: a product of word probabilities", "Many small numbers: a tiny product", "log(a × b) = log(a) + log(b)", "So models add logs, not multiply"])
worked(2, "a model that is right 90% of the time", "A model answers each question correctly\nwith probability 0.9, independently.\nIt gets 3 questions.\nFind P(all 3 right) and P(at least one wrong).", "multiply, then use the complement",
 ["Let's work through an example. A model answers each question correctly with probability zero point nine, and its answers are independent.",
  "It gets three questions. We'll find the probability that all three are right, and the probability that at least one is wrong."])
add("table", ["Step by step.",
 "All three right means right, and right, and right. The answers are independent, so multiply: zero point nine, three times. That is zero point seven two nine.",
 "At least one wrong sounds hard. It covers one wrong, two wrong, or three wrong. But it is simply the opposite of all three right.",
 "So use the complement: one, minus zero point seven two nine, which is zero point two seven one.",
 "And over twenty questions? Zero point nine to the power twenty is only zero point one two. A model that is right nine times out of ten will almost surely slip somewhere in a long task."],
 ch="Step by step", head="Step by step: multiply, then complement", cols=["Event", "Calculation", "Probability"], widths=[4.0, 4.8, 3.0],
 rows=[["All 3 right", "0.9 × 0.9 × 0.9", "0.729"], ["At least one wrong", "1 - 0.729", "0.271"], ["All 20 right", "0.9 to the power 20", "0.122"]])
code("The program", ["Here is the program.",
 "p is the probability of one right answer. Three in a row is p to the power three: zero point seven two nine.",
 "The complement: zero point two seven one.",
 "And twenty in a row: zero point one two two."],
 ["p = 0.9", "all_right = p ** 3", "print(round(all_right, 3))", "print(round(1 - all_right, 3))", "print(round(p ** 20, 3))"], ["0.729", "0.271", "0.122"],
 [None, {"hl": [0, 1, 2], "out": 1, "note": "0.9 × 0.9 × 0.9"}, {"hl": [3], "out": 2, "note": "1 - P(all right)"}, {"hl": [4], "out": 3, "note": "20 questions in a row"}], ch="The program")
tips(["Result: P(all right) = 0.729, P(at least one wrong) = 0.271", "Tip: \"at least one\" usually means: use the complement", "Tip: \"and\" multiplies, \"or\" adds"],
 ["The result: all three right, zero point seven two nine. At least one wrong, zero point two seven one.",
  "A tip. The words at least one usually mean: use the complement.",
  "Another tip. And multiplies. Or adds."])
mistakes(["Adding when you should multiply: 0.9 + 0.9 + 0.9 = 2.7", "Multiplying events that are not independent", "Forgetting to subtract the overlap in an \"or\""],
 ["Three mistakes to avoid.", "First, adding when you should multiply. Zero point nine, three times, adds up to two point seven. That cannot be a probability.",
  "Second, multiplying events that are not independent. Rain today and rain tomorrow are linked.",
  "Third, forgetting to subtract the overlap in an or."])
practice("Two sensors work independently.\nEach one fails with probability 0.1.\nWhat is P(both fail)?\nWhat is P(at least one works)?",
 "P(both fail) = 0.1 × 0.1 = 0.01\nP(at least one works) = 1 - 0.01 = 0.99",
 ["Your turn.", "Two sensors work independently, and each one fails with probability zero point one. What is the probability that both fail? And that at least one works?", "Pause and think.",
  "Zero point zero one, and zero point nine nine.", "Both failing is zero point one times zero point one. At least one working is the opposite of both failing. That is why critical systems carry a backup."], a_at=3)

# ---------------- Lesson 3
section(3, "Conditional Probability and Bayes' Rule", "updating a belief with evidence",
 ["Lesson 3. Conditional probability, and Bayes' rule.", "Most events are not independent. Knowing one thing changes the odds of another. That is exactly what a model exploits."], "Lesson 3: Conditional probability and Bayes' rule")
add("table", ["Here are one hundred emails, sorted in two ways: spam or not, and whether they contain the word free.",
 "Forty are spam, and sixty are not. So the probability of spam is zero point four.",
 "Now suppose you are told that the email contains the word free. Only thirty-six emails do. Of those, thirty are spam.",
 "So among the emails with free, the probability of spam is thirty out of thirty-six: zero point eight three.",
 "That is a conditional probability: the probability of spam, given free. The new information shrank the sample space, from a hundred emails to thirty-six."],
 ch="Given that...", head="100 emails", cols=["", "Has \"free\"", "No \"free\"", "Total"], widths=[3.0, 3.0, 3.0, 2.4],
 rows=[["Spam", "30", "10", "40"], ["Not spam", "6", "54", "60"], ["Total", "36", "64", "100"]])
add("big", ["Here is the definition. The probability of A given B is the probability of both, divided by the probability of B.",
 "The vertical bar is read as given. With our emails: zero point three, divided by zero point three six, which is zero point eight three.",
 "The order matters. The probability of spam given free is zero point eight three. But the probability of free given spam is thirty out of forty: zero point seven five. They are different questions."],
 ch="The definition", head="Conditional probability", text="P(A | B)  =  P(A and B)  /  P(B)", sub="P(spam | free) = 0.30 / 0.36 = 0.83", sc=1.0)
add("big", ["Bayes' rule connects those two directions.",
 "The probability of A given B equals the probability of B given A, times the probability of A, divided by the probability of B.",
 "It matters because one direction is usually easy to measure, and the other is the one we want. It is easy to count how often spam contains free. What we want is how likely an email with free is to be spam."],
 ch="Bayes' rule", head="Bayes' rule", text="P(A | B)  =  P(B | A) × P(A)  /  P(B)", sub="From P(free | spam), get P(spam | free)", sc=1.0)
add("table", ["Each part of Bayes' rule has a name.",
 "The prior is what you believed before seeing the evidence. Forty percent of emails are spam.",
 "The likelihood is how well the evidence fits. Seventy-five percent of spam contains free.",
 "The evidence is how common the clue is overall. Thirty-six percent of emails contain free.",
 "And the posterior is the updated belief: eighty-three percent. Learning from evidence is moving from a prior to a posterior."],
 ch="Prior, likelihood, posterior", head="Prior, likelihood, posterior", cols=["Name", "Meaning", "Email example"], widths=[2.8, 5.2, 4.2],
 rows=[["Prior", "Belief before the evidence", "P(spam) = 0.40"], ["Likelihood", "How well the evidence fits", "P(free | spam) = 0.75"], ["Evidence", "How common the clue is", "P(free) = 0.36"], ["Posterior", "Belief after the evidence", "P(spam | free) = 0.83"]])
code("Bayes' rule in Python", ["Here is Bayes' rule in Python.",
 "The prior, and the two likelihoods: how often free appears in spam, and in normal email.",
 "The probability of free overall has two parts: free and spam, plus free and not spam.",
 "That gives zero point three six.",
 "And Bayes' rule gives the posterior: zero point eight three three. One word moved the belief from forty percent to eighty-three."],
 ["p_spam = 40 / 100", "p_free_spam = 30 / 40", "p_free_ham = 6 / 60", "p_free = (p_free_spam * p_spam", "          + p_free_ham * (1 - p_spam))", "print(round(p_free, 2))", "print(round(p_free_spam * p_spam / p_free, 3))"], ["0.36", "0.833"],
 [None, {"hl": [0, 1, 2]}, {"hl": [3, 4], "note": "Both ways to see \"free\""}, {"hl": [5], "out": 1}, {"hl": [6], "out": 2, "note": "likelihood × prior / evidence"}], ch="In Python")
worked(3, "a positive test", "1% of people have a disease.\nA test finds 90% of the people who have it.\nIt also flags 5% of healthy people.\nYou test positive. What is P(disease)?", "Bayes' rule, with a rare event",
 ["Let's work through a famous example. One percent of people have a disease. A test detects ninety percent of the people who have it. But it also gives a positive result for five percent of healthy people.",
  "You take the test, and it is positive. What is the probability that you have the disease? Make a guess before we work it out."])
add("table", ["The easiest way is to imagine ten thousand people.",
 "One percent are sick: one hundred people. The test finds ninety percent of them: ninety true positives.",
 "The other nine thousand nine hundred are healthy. The test wrongly flags five percent of them: four hundred and ninety-five false positives.",
 "So five hundred and eighty-five people test positive, and only ninety of them are sick.",
 "Ninety out of five hundred and eighty-five is about zero point one five. A positive test means a fifteen percent chance, not ninety. The disease is so rare that false alarms outnumber real cases."],
 ch="Step by step", head="Step by step: imagine 10,000 people", cols=["Group", "People", "Test positive"], widths=[3.4, 3.4, 5.0],
 rows=[["Sick", "100", "90% of 100 = 90"], ["Healthy", "9,900", "5% of 9,900 = 495"], ["All positives", "—", "90 + 495 = 585"], ["P(sick | positive)", "—", "90 / 585 = 0.154"]])
code("The program", ["Here is the same calculation with Bayes' rule.",
 "The prior is zero point zero one. The test's hit rate is zero point nine, and its false alarm rate is zero point zero five.",
 "The probability of a positive test, counting both the sick and the healthy, is zero point zero five eight five.",
 "And the posterior is zero point one five four. The same answer as the table."],
 ["prior = 0.01", "hit = 0.90", "false_pos = 0.05", "p_pos = hit * prior + false_pos * (1 - prior)", "print(round(p_pos, 4))", "print(round(hit * prior / p_pos, 3))"], ["0.0585", "0.154"],
 [None, {"hl": [0, 1, 2]}, {"hl": [3, 4], "out": 1, "note": "All the positives"}, {"hl": [5], "out": 2, "note": "P(disease | positive)"}], ch="The program")
tips(["Result: P(disease | positive) = 0.154, about 15%", "Tip: when in doubt, imagine 10,000 cases and count", "Tip: a rare event needs strong evidence"],
 ["The result: the probability of the disease, given a positive test, is zero point one five four. About fifteen percent.",
  "A tip. When in doubt, imagine ten thousand cases, and count.",
  "Another tip. A rare event needs strong evidence. The same is true for a fraud detector, or any model that looks for something unusual."])
mistakes(["Confusing P(A | B) with P(B | A)", "Ignoring the prior: how rare the event is", "Forgetting the false positives in P(B)"],
 ["Three mistakes to avoid.", "First, confusing the probability of A given B, with the probability of B given A. Ninety percent of sick people test positive. That does not mean ninety percent of positives are sick.",
  "Second, ignoring the prior. How rare the event is matters as much as how good the test is.",
  "Third, forgetting the false positives when you compute the evidence."])
practice("Of 100 emails, 20 are spam.\nThe word \"win\" is in 10 spam emails\nand in 2 normal emails.\nWhat is P(spam | win)?",
 "P(spam | win) = 10 / 12 = 0.83\n12 emails contain \"win\", and 10 of them are spam.",
 ["Your turn.", "Of one hundred emails, twenty are spam. The word win appears in ten spam emails, and in two normal emails. What is the probability of spam, given win?", "Pause and think.",
  "Ten out of twelve: about zero point eight three.", "Given win, the sample space shrinks to the twelve emails that contain it. Ten of those are spam."], a_at=3)

# ---------------- Lesson 4
section(4, "Distributions and Expected Value", "all the outcomes at once",
 ["Lesson 4. Distributions, and expected value.", "So far, we asked about one event at a time. A distribution describes every outcome at once."], "Lesson 4: Distributions and expected value")
add("bullets", ["A random variable is a number that depends on chance. The result of a die. The reward in a game. The number of clicks on an ad.",
 "Its probability distribution lists every value it can take, with the probability of each one.",
 "The probabilities in a distribution are never negative, and they add up to one.",
 "For a fair die, each of the six values has probability one sixth. That is a uniform distribution: all equal.",
 "Most distributions are not uniform. Some values are far more likely than others."],
 ch="A probability distribution", head="A probability distribution",
 items=["Random variable: a number that depends on chance", "Distribution: each value, with its probability", "Never negative. The total is 1", "Uniform: every value equally likely"])
add("table", ["Here is a distribution that is not uniform. A game pays a reward.",
 "Seventy percent of the time, the reward is zero. Twenty-five percent of the time, it is ten. And five percent of the time, it is one hundred.",
 "What do you win on average? Multiply each value by its probability, and add. Zero, plus two point five, plus five.",
 "The total is seven point five. That is the expected value: the long-run average.",
 "Notice that you never actually win seven point five. The expected value is an average over many plays, not a prediction for one."],
 ch="Expected value", head="Expected value: value × probability, added up", cols=["Reward", "Probability", "Reward × probability"], widths=[3.0, 3.4, 5.0],
 rows=[["0", "0.70", "0"], ["10", "0.25", "2.5"], ["100", "0.05", "5"], ["Expected value", "total = 1", "7.5"]])
code("Expected value in NumPy", ["In Num pie, a distribution is two arrays: the values, and their probabilities.",
 "The probabilities add up to one.",
 "Multiply matching entries, and add. That is a dot product, from Unit 2. The expected value is seven point five.",
 "Now let's play. This line draws one hundred thousand rewards from the distribution. The first ten are mostly zeros, with a few tens.",
 "And their average is seven point five one. The law of large numbers again: the average of many draws approaches the expected value."],
 ["import numpy as np", "values = np.array([0, 10, 100])", "probs = np.array([0.7, 0.25, 0.05])", "print(probs.sum())", "print(np.dot(values, probs))", "rng = np.random.default_rng(0)", "draws = rng.choice(values, 100000, p=probs)", "print(draws[:10])", "print(round(draws.mean(), 2))"], ["1.0", "7.5", "[ 0  0  0  0 10 10  0 10  0 10]", "7.51"],
 [None, {"hl": [1, 2, 3], "out": 1}, {"hl": [4], "out": 2, "note": "Expected value = a dot product"}, {"hl": [5, 6, 7], "out": 3, "note": "Sampling: draw from the distribution"}, {"hl": [8], "out": 4, "note": "Average of 100,000 draws"}], ch="In NumPy")
add("bullets", ["Distributions are everywhere in A I.",
 "A classifier outputs a distribution over its classes. Cat, zero point seven. Dog, zero point two. Bird, zero point one.",
 "A language model outputs a distribution over every word it knows. Then it samples from it, just like the last program. That is why the same question can get different answers.",
 "The loss that training minimises is an expected value: the average loss over the data.",
 "And an agent that plays a game learns to maximise its expected reward."],
 ch="Distributions in AI", head="Distributions in AI",
 items=["A classifier: a distribution over classes", "A language model: one over the next word", "Generating text is sampling", "Training: lower the expected loss"])
worked(4, "what is an ad view worth?", "Each time an ad is shown:\n88% of viewers do nothing ($0),\n10% click ($0.50), and 2% buy ($20).\nFind the expected revenue per view.", "value × probability, added up",
 ["Let's work through an example. Each time an ad is shown, eighty-eight percent of viewers do nothing, which earns zero. Ten percent click, which earns fifty cents. And two percent buy, which earns twenty dollars.",
  "We'll find the expected revenue for one view, and then for a thousand views."])
add("table", ["Step by step. First, check the distribution: zero point eight eight, plus zero point one, plus zero point zero two, is one.",
 "Now multiply each value by its probability. Nothing: zero.",
 "A click: fifty cents, times zero point one, is five cents.",
 "A purchase: twenty dollars, times zero point zero two, is forty cents.",
 "Add them: forty-five cents per view. Notice where it comes from. The rare purchase is worth eight times more than all the clicks."],
 ch="Step by step", head="Step by step: one row for each outcome", cols=["Outcome", "Value", "Probability", "Value × prob."], widths=[2.8, 2.4, 3.0, 3.6],
 rows=[["Nothing", "0", "0.88", "0"], ["Click", "0.50", "0.10", "0.05"], ["Purchase", "20", "0.02", "0.40"], ["Expected", "—", "1.00", "0.45"]])
code("The program", ["Here is the program.",
 "The values, and their probabilities.",
 "The expected value is the dot product: zero point four five.",
 "For a thousand views, multiply by a thousand: four hundred and fifty dollars. No single view earns forty-five cents. But a thousand of them will earn very close to four hundred and fifty."],
 ["import numpy as np", "values = np.array([0, 0.5, 20])", "probs = np.array([0.88, 0.10, 0.02])", "ev = np.dot(values, probs)", "print(round(ev, 2))", "print(round(1000 * ev))"], ["0.45", "450"],
 [None, {"hl": [1, 2]}, {"hl": [3, 4], "out": 1, "note": "Expected revenue for one view"}, {"hl": [5], "out": 2, "note": "For 1000 views"}], ch="The program")
tips(["Result: $0.45 per view, about $450 per 1000 views", "Tip: first check that the probabilities add up to 1", "Tip: rare, large outcomes can dominate the average"],
 ["The result: forty-five cents per view, and about four hundred and fifty dollars per thousand views.",
  "A tip. First check that the probabilities add up to one.",
  "Another tip. Rare outcomes with large values can dominate an expected value. Don't ignore them."])
mistakes(["Averaging the values and ignoring the probabilities", "Expecting the expected value on every single try", "Using percentages as whole numbers: 10% is 0.10"],
 ["Three mistakes to avoid.", "First, averaging the values and ignoring the probabilities. The plain average of zero, fifty cents, and twenty dollars is almost seven dollars. That is far from forty-five cents.",
  "Second, expecting the expected value on every single try. It is a long-run average.",
  "Third, using percentages as whole numbers. Ten percent is zero point one."])
practice("A fair die is rolled.\nWhat is the expected value of the result?",
 "3.5\n(1 + 2 + 3 + 4 + 5 + 6) × 1/6 = 21 / 6 = 3.5",
 ["Your turn.", "A fair die is rolled. What is the expected value of the result?", "Pause and think.",
  "Three point five.", "Each value has probability one sixth. The values add up to twenty-one, and twenty-one divided by six is three point five. A die can never show three point five. An expected value does not have to be a possible outcome."], a_at=3)

# ---------------- Lesson 5
section(5, "Softmax and Cross-Entropy", "probability inside a model",
 ["Lesson 5. Softmax, and cross-entropy.", "Two questions remain. How does a model produce a distribution? And how do we grade one?"], "Lesson 5: Softmax and cross-entropy")
add("bullets", ["The last layer of a network produces one raw score for each class. These scores are called logits.",
 "A score can be any number: large, small, or negative. So scores are not probabilities.",
 "We need a function that turns any list of scores into a distribution: every entry positive, and a total of one.",
 "It should also keep the order. The highest score must get the highest probability.",
 "That function is called softmax."],
 ch="From scores to probabilities", head="From scores to probabilities",
 items=["A network outputs raw scores: logits", "Any number: even negative", "We need: all positive, total of 1", "Softmax does exactly that"])
add("table", ["Softmax has two steps. Take the scores two, one, and zero.",
 "First, raise e to the power of each score. From Unit 1, an exponential is always positive. We get seven point three nine, two point seven two, and one.",
 "Second, divide each one by their total, which is eleven point one one.",
 "The results are zero point six six five, zero point two four five, and zero point zero nine. All positive, and they add up to one.",
 "The exponential also stretches the gaps. A score that is higher by one gets a probability that is two point seven times larger."],
 ch="Softmax", head="Softmax: exponentiate, then divide by the total", cols=["Score", "e to the score", "Divided by 11.11"], widths=[2.8, 4.0, 4.4],
 rows=[["2", "7.39", "0.665"], ["1", "2.72", "0.245"], ["0", "1.00", "0.090"], ["Total", "11.11", "1"]])
code("Softmax in NumPy", ["In Num pie, softmax takes two lines.",
 "The scores.",
 "e to the power of each score, all at once. The total is eleven point one one.",
 "Divide by the total. The result is a distribution, and it sums to one."],
 ["import numpy as np", "scores = np.array([2.0, 1.0, 0.0])", "e = np.exp(scores)", "print(np.round(e, 2), round(e.sum(), 2))", "probs = e / e.sum()", "print(np.round(probs, 3), probs.sum())"], ["[7.39 2.72 1.  ] 11.11", "[0.665 0.245 0.09 ] 1.0"],
 [None, {"hl": [1]}, {"hl": [2, 3], "out": 1, "note": "Always positive"}, {"hl": [4, 5], "out": 2, "note": "A distribution: the total is 1"}], ch="In NumPy")
add("big", ["Now the grading. For each training example, we know the correct class. We look at one number: the probability that the model gave to that class.",
 "The loss is minus the logarithm of that probability. It is called the cross-entropy loss.",
 "If the model gave the correct class a probability of one, the loss is zero. The lower that probability, the higher the loss."],
 ch="Cross-entropy loss", head="Cross-entropy loss", text="loss  =  - log( P(correct class) )", sub="Probability 1 gives a loss of 0. Lower is worse.", sc=1.0)
plot("The loss for each probability", ["Here is that loss, for every probability from zero to one. The log is the natural logarithm.",
 "When the model gives the correct class zero point nine, the loss is small: zero point one one.",
 "At zero point five, the loss is zero point six nine.",
 "At zero point one, it is two point three. And the curve keeps climbing: at zero point zero one, the loss is four point six.",
 "So a model that is confident and wrong pays a heavy price. Training with this loss, by gradient descent, pushes probability toward the right answers."],
 xr=[0, 1, 0.2], yr=[0, 5, 1], xl=6.4, yl=4.6, xlabel="P(correct)", ylabel="loss",
 curves=[dict(f="-np.log(x)", label="-log(p)", col=1, dom=[0.007, 1])],
 points=[dict(p=[0.9, 0.105], label="0.11", dir="U", col=2), dict(p=[0.5, 0.693], label="0.69", dir="UR", col=2), dict(p=[0.1, 2.303], label="2.3", dir="R", col=4)],
 steps=[{"curves": [0]}, {"points": [0]}, {"points": [1]}, {"points": [2]}, {"note": "Confident and wrong: costly"}])
worked(5, "grade one prediction", "A model scores a photo:\ncat 2.0,  dog 1.0,  bird 0.1.\nThe photo is really a dog.\nFind the probabilities, and the loss.", "softmax, then -log of the right one",
 ["Let's work through an example. A model looks at a photo, and gives a score of two to cat, one to dog, and zero point one to bird. But the photo is really a dog.",
  "We'll turn the scores into probabilities with softmax, and then compute the cross-entropy loss."])
add("table", ["Step by step.",
 "Exponentials first: seven point three nine, two point seven two, and one point one one. Their total is eleven point two one.",
 "Divide each by the total. Cat gets zero point six five nine. Dog gets zero point two four two. Bird gets zero point zero nine nine.",
 "The model's best guess is cat, which is wrong. The correct class, dog, only got zero point two four two.",
 "The loss is minus the log of zero point two four two: one point four two. If the photo had been a cat, the loss would have been only zero point four two."],
 ch="Step by step", head="Step by step: softmax, then the loss", cols=["Class", "Score", "e to the score", "Probability"], widths=[2.6, 2.4, 3.6, 3.2],
 rows=[["Cat", "2.0", "7.39", "0.659"], ["Dog (correct)", "1.0", "2.72", "0.242"], ["Bird", "0.1", "1.11", "0.099"], ["Loss", "—", "-log(0.242)", "1.417"]])
code("The program", ["Here is the program.",
 "The three scores.",
 "Softmax, in two lines. The probabilities are zero point six five nine, zero point two four two, and zero point zero nine nine.",
 "Dog is at position one. The loss is minus the log of that entry: one point four one seven."],
 ["import numpy as np", "scores = np.array([2.0, 1.0, 0.1])", "e = np.exp(scores)", "probs = e / e.sum()", "print(np.round(probs, 3))", "loss = -np.log(probs[1])", "print(round(loss, 3))"], ["[0.659 0.242 0.099]", "1.417"],
 [None, {"hl": [1]}, {"hl": [2, 3, 4], "out": 1, "note": "Softmax"}, {"hl": [5, 6], "out": 2, "note": "-log of the correct class"}], ch="The program")
tips(["Result: probabilities [0.659, 0.242, 0.099]; loss 1.417", "Tip: only the correct class's probability enters the loss", "Tip: a loss near 0 means confident and right"],
 ["The result: the probabilities are zero point six five nine, zero point two four two, and zero point zero nine nine. The loss is one point four one seven.",
  "A tip. Only the probability of the correct class enters the loss.",
  "Another tip. A loss near zero means the model was confident, and right."])
mistakes(["Treating raw scores as probabilities", "Taking the log of the highest probability, not the correct one", "Forgetting the minus sign: a loss is never negative"],
 ["Three mistakes to avoid.", "First, treating raw scores as probabilities. Scores can be negative, and they don't add up to one.",
  "Second, taking the log of the highest probability, instead of the probability of the correct class.",
  "Third, forgetting the minus sign. The log of a probability is negative or zero, so the loss is positive or zero."])
practice("A model gives the correct class\na probability of 0.9 on one photo,\nand 0.1 on another.\nWhich loss is larger, and by how much?",
 "The second one, by far:\n-log(0.9) = 0.11   and   -log(0.1) = 2.3",
 ["Your turn.", "A model gives the correct class a probability of zero point nine on one photo, and zero point one on another. Which loss is larger, and roughly by how much?", "Pause and think.",
  "The second one. About two point three, against zero point one one.", "You can read both from the curve. The second loss is about twenty times larger, so that photo will drive most of the next weight update."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 6 together with one complete program.", "It is a spam filter, built from scratch with Bayes' rule. This method is called naive Bayes, and it was the first spam filter that really worked."],
 ch="Putting Unit 6 together: a spam filter with Bayes' rule", tag="Putting Unit 6 together", color="#ffd166", title="A Spam Filter with Bayes' Rule", sub="naive Bayes, from scratch")
add("flow", ["Here is the problem. We have seven short messages, already labelled: three are spam, and four are normal. A new message arrives. Is it spam?",
 "The plan has four steps. First, count how often each word appears in spam, and in normal messages. That is Lesson 1.",
 "Second, turn the counts into likelihoods: the probability of each word, given the class.",
 "Third, for each class, start from the prior, and multiply by the likelihood of every word in the message. That is Bayes' rule, with the multiplication rule. To stay safe, we add logs.",
 "Fourth, turn the two scores into a probability, exactly like softmax.",
 "Multiplying the words treats them as independent. That is not quite true, which is why the method is called naive. It works well anyway."],
 ch="The problem", head="The problem: is this message spam?", steps=["1. Count\nthe words", "2. Word\nlikelihoods", "3. Prior ×\nlikelihoods", "4. Normalise\nto a probability"], note="Add logs, in place of multiplying", at=[1, 2, 3, 4, 5])
code("Step 1: count the words", ["Step one. The data, and the counts.",
 "Three spam messages, and four normal ones. Normal email is often called ham.",
 "A Counter is a dictionary that counts. We join the spam messages, split them into words, and count each word.",
 "The same for ham. And V is the size of the vocabulary: the number of different words overall. There are fourteen."],
 ["spam = [\"win free prize now\", \"free money\",", "        \"claim your free prize\"]", "ham = [\"meeting at noon\", \"lunch at noon\",", "       \"your report is due\", \"lunch money\"]", "cs = Counter(\" \".join(spam).split())", "ch = Counter(\" \".join(ham).split())", "V = len(set(cs) | set(ch))"], [],
 [None, {"hl": [0, 1, 2, 3], "note": "3 spam, 4 ham"}, {"hl": [4], "note": "cs[\"free\"] is 3"}, {"hl": [5, 6], "note": "V = 14 different words"}], ch="Step 1: count the words", run=False)
code("Step 2 and 3: the score of a class", ["Steps two and three. The score of a message, for one class.",
 "n is the total number of words seen in that class.",
 "For each word in the message, the likelihood is its count, divided by n. But we add one to the count, and V to the total. Without that, a word never seen in a class would have probability zero, and wipe out everything else. This trick is called smoothing.",
 "We take the log of each likelihood, and add them to the log of the prior. A sum of logs, in place of a product of small numbers."],
 ["def score(msg, c, prior):", "    n = sum(c.values())", "    logs = [np.log((c[w] + 1) / (n + V))", "            for w in msg.split()]", "    return np.log(prior) + sum(logs)"], [],
 [None, {"hl": [1], "note": "Words seen in this class"}, {"hl": [2, 3], "note": "Smoothing: +1, so never zero"}, {"hl": [4], "note": "log prior + sum of log likelihoods"}], ch="Steps 2 and 3: the score", run=False)
add("table", ["Let's trace the message free prize by hand, with plain probabilities.",
 "For spam, the prior is three out of seven. Free appears three times in the ten spam words. With smoothing, four out of twenty-four. Prize: three out of twenty-four. The product is zero point zero zero eight nine.",
 "For ham, the prior is four out of seven. Neither word ever appears in ham, so with smoothing, each one gets one out of twenty-six. The product is zero point zero zero zero eight.",
 "Now normalise. Divide the spam product by the sum of the two.",
 "The result is zero point nine one. The filter is ninety-one percent sure that free prize is spam."],
 ch="Tracing one message", head="Tracing \"free prize\"", cols=["Class", "Prior", "free", "prize", "Product"], widths=[2.2, 2.0, 2.6, 2.6, 2.8],
 rows=[["Spam", "3/7", "4/24", "3/24", "0.0089"], ["Ham", "4/7", "1/26", "1/26", "0.0008"], ["P(spam)", "—", "—", "—", "0.91"]])
code("The complete program, running", ["Here is the complete program, and a real run on three new messages.",
 "For each message, a is the log score for spam, and b is the log score for ham.",
 "This line turns the two log scores back into a probability. It is a softmax over two classes.",
 "Free prize: zero point nine one, as we traced by hand. Spam.",
 "Lunch at noon: zero point zero three. Every word points to ham.",
 "And free lunch: zero point five four. One word from each side, and the filter is honestly unsure. That is what a good probability looks like."],
 ["import numpy as np", "from collections import Counter", "spam = [\"win free prize now\", \"free money\",", "        \"claim your free prize\"]", "ham = [\"meeting at noon\", \"lunch at noon\",", "       \"your report is due\", \"lunch money\"]", "cs = Counter(\" \".join(spam).split())", "ch = Counter(\" \".join(ham).split())", "V = len(set(cs) | set(ch))", "def score(msg, c, prior):", "    n = sum(c.values())", "    logs = [np.log((c[w] + 1) / (n + V))", "            for w in msg.split()]", "    return np.log(prior) + sum(logs)", "for msg in [\"free prize\", \"lunch at noon\",", "            \"free lunch\"]:", "    a = score(msg, cs, 3 / 7)", "    b = score(msg, ch, 4 / 7)", "    p = np.exp(a) / (np.exp(a) + np.exp(b))", "    print(msg, \"->\", round(p, 2))"],
 ["free prize -> 0.91", "lunch at noon -> 0.03", "free lunch -> 0.54"],
 [None, {"hl": [16, 17]}, {"hl": [18, 19]}, {"hl": [19], "out": 1}, {"hl": [19], "out": 2}, {"hl": [19], "out": 3}], ch="The complete program", side=True, maxh=6.2, y=-0.6, csc=0.75)
add("bullets", ["This small program holds the whole unit.",
 "Counting words gave us probabilities.",
 "Bayes' rule turned the probability of a word given spam, into the probability of spam given the words.",
 "The multiplication rule combined the words, and logs kept the numbers safe.",
 "And the last line produced a distribution over two classes. A modern language model is far larger, but it ends the same way: scores, then softmax, then a probability for every possible answer."],
 ch="What the program used", head="What the program used",
 items=["Lesson 1: probabilities from counts", "Lesson 3: Bayes' rule, from words to spam", "Lesson 2: multiply, by adding logs", "Lessons 4 and 5: a distribution as the answer"])
add("table", ["Here are the key terms from this unit.",
 "A probability is a number from zero to one, that says how likely an event is.",
 "Independent events don't affect each other, so their probabilities multiply.",
 "A conditional probability is the probability of A, once you know B.",
 "Bayes' rule turns a prior into a posterior, using evidence.",
 "The expected value is the long-run average of a random variable.",
 "Softmax turns scores into a distribution. And cross-entropy is the loss that grades it."],
 ch="Key terms from Unit 6", head="Key terms from Unit 6", cols=["Term", "Meaning"], widths=[4.8, 7.4],
 rows=[["Probability", "How likely: a number from 0 to 1"], ["Independent", "P(A and B) = P(A) × P(B)"], ["Conditional, P(A | B)", "The probability of A, given B"], ["Bayes' rule", "Prior × likelihood / evidence"], ["Expected value", "Sum of value × probability"], ["Softmax, cross-entropy", "Scores to probabilities; -log(p)"]])
add("bullets", ["Here is Unit 6 in four lines.",
 "A probability is a count, divided by a total.",
 "Or adds, and multiplies when the events are independent.",
 "Bayes' rule updates a belief when evidence arrives.",
 "And a model answers with a distribution, made by softmax, and graded by cross-entropy."],
 ch="Unit 6 in four lines", head="Unit 6 in four lines",
 items=["Probability: count / total, from 0 to 1", "Or adds.  And multiplies, if independent", "Bayes: prior × likelihood / evidence", "Models: softmax out, cross-entropy to grade"])
practice("A model's scores for two classes are\nA: 1.0   and   B: 1.0.\nWhat probabilities does softmax give?\nWhat is the loss if A is correct?",
 "0.5 and 0.5.   The loss is -log(0.5) = 0.69\nEqual scores always give equal probabilities.",
 ["One last question for you.", "A model's scores for two classes are both one. What probabilities does softmax give? And what is the cross-entropy loss, if class A is correct?",
  "Pause and think.", "One half each, and a loss of zero point six nine.", "Equal scores give equal exponentials, so each class gets one half. Minus the log of one half is zero point six nine. That is the loss of a model that is just guessing between two classes."], a_at=3)
add("outro", ["That's Unit 6 of Math for A I. You can now read, combine, and update probabilities, the language every model speaks.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, in Unit 7, we describe whole datasets, with statistics and distributions."], next="Next: Unit 7, Statistics and Distributions")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
