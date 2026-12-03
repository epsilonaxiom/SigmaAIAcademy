from proj_common import COURSE, UNITS, helpers, verify, csv_writer, notes_rows, FAQ, FAQ_TESTS, FAQ_NEW
META = dict(
 slug="proj_u6", course=COURSE, unit_no=6, unit="A Homework Help Chatbot", units=UNITS,
 title="Build a Homework Help Chatbot in Python (No API Needed) | AI Projects for Beginners Unit 6",
 summary="Build a homework help chatbot that answers students' questions from a set of class notes. Instead of making answers up, it finds the note that best matches the question, using TF-IDF and cosine similarity, and it says so when it has no notes on a topic. You test it on questions written the way students really ask them, read its mistakes, improve it with answer text, skip words and extra keywords, and then check the improvement on brand-new questions, so you don't fool yourself. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete chat program you can run yourself. Every program shown has been run, and the output on screen is its real output.",
 prev="AI Projects for Beginners, Unit 5: Predicting Exam Scores", next="AI Projects for Beginners, Unit 7: A Shape Sorter with a Neural Network",
 tags="AI project for beginners, chatbot python, FAQ chatbot, retrieval chatbot, TF-IDF, cosine similarity, homework helper, scikit-learn, search engine from scratch, python AI project, NLP project, Sigma AI Academy",
 hashtags="#AIProjects #Python #Chatbot",
 thumb=("AI PROJECTS  ·  UNIT 6", "HOMEWORK", "HELP BOT", "a chatbot in Python"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); _code(*a, **k)

FILES = [csv_writer("notes.csv", ["question", "answer", "extra"], notes_rows()),
         csv_writer("tests.csv", ["question", "note"], [list(x) for x in FAQ_TESTS]),
         csv_writer("new.csv", ["question", "note"], [list(x) for x in FAQ_NEW])]
IMP = ["import pandas as pd", "import textwrap as tw", "import sklearn.feature_extraction.text as fe", "import sklearn.metrics.pairwise as pw"]
LOAD = ['notes = pd.read_csv("notes.csv").fillna("")']
TESTS = ['t = pd.read_csv("tests.csv")', "tests = list(zip(t.question, t.note))"]
SC = ["def scores(q):", "    v = vec.transform([q])", "    return pw.cosine_similarity(v, M)[0]"]
CHECK = ["def check(tests):", "    return sum(scores(q).argmax() == i", "               for q, i in tests)"]
V1 = ["vec = fe.TfidfVectorizer()", "M = vec.fit_transform(notes.question)"]
SKIP = ['SKIP = ("what is the a an how do does did i "', '    "to of in and why can you my me it "', '    "for are be this that on who when where "', '    "we was").split()']
TEXT = ['text = (notes.question + " " + notes.answer', '        + " " + notes.extra)']
V3 = ["vec = fe.TfidfVectorizer(stop_words=SKIP)", "M = vec.fit_transform(text)"]
REPLY = ["def reply(question):", "    s = scores(question)", "    best = s.argmax()", "    if s[best] < 0.15:", '        return "Sorry, no notes on that."', "    return tw.fill(notes.answer[best], 40)"]
BASE = FILES + IMP + LOAD
FINAL = BASE + SKIP + TEXT + V3 + SC + REPLY

# ---------------- Hook
code("What you'll build", ["A student types: how do plants make food from sunlight? Our chatbot answers straight from the class notes: plants use sunlight, water and carbon dioxide to make glucose and oxygen.",
 "Now a question that has nothing to do with school: how do I bake a cake? The bot doesn't invent an answer. It says that it has no notes on that.",
 "This bot never makes things up, because every answer comes from notes that a teacher wrote. In this video you'll build it, test it on real-sounding questions, and more than double the number it gets right on brand-new ones."],
 ['q = "how do plants make food from sunlight"', "print(reply(q))", 'print(reply("how do i bake a cake"))'],
 ["Plants use sunlight, water and carbon", "dioxide to make glucose and oxygen.", "Sorry, no notes on that."], [{"hl": [0, 1], "out": 2}, {"hl": [2], "out": 3}, {}],
 ch="What you'll build", pre=FINAL, csc=0.62)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is AI Projects for Beginners, Unit 6: a homework help chatbot.",
 "First, you'll plan the project, and look at the notes that the bot answers from.",
 "Then you'll match a question to a note by the words they share.",
 "Next, you'll measure how close two texts are, with TF-IDF and cosine similarity.",
 "Then you'll test the bot on questions written the way students really ask them.",
 "And finally, you'll improve it, and check the improvement on brand-new questions.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 6: A Homework Help Chatbot",
 topics=["1  Plan and notes", "2  Matching words", "3  Cosine similarity", "4  Test it", "5  Improve it honestly"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "Plan and Notes", "a bot that looks things up",
 ["Lesson 1. Plan, and notes.", "There are two kinds of chatbot. One writes new text, like a large language model. Ours looks up answers, which is simpler, and it can't make things up."], "Lesson 1: Plan and notes")
add("compare", ["Let's compare the two kinds.",
 "A generating chatbot writes a brand-new answer, word by word. It can answer almost anything, but it can also sound confident while being wrong.",
 "A retrieval chatbot, which is what we're building, picks the best answer from a fixed set of notes. It can only answer what's in the notes, but every answer was checked by a person.",
 "For homework help in one class, retrieval is a great start: it's fast, free, runs on any laptop, and needs no internet connection or account."],
 ch="Two kinds of chatbot", head="Two kinds of chatbot",
 left=dict(title="Generating", items=["Writes a new answer", "Answers almost anything", "Can be confidently wrong"], color="#a78bfa"),
 right=dict(title="Retrieval (ours)", items=["Picks a written answer", "Only knows its notes", "Every answer was checked"], color="#06d6a0"))
add("table", ["Here's the plan, in our five steps.",
 "The goal: a student types a question, and the bot replies with the best matching answer from the notes, or says that it has no notes on that.",
 "The data: thirty-six short notes that we wrote for this course, each with a question and an answer, across science, maths, English, history and study skills.",
 "The model: TF-IDF, which you met in Unit 4, plus a way of measuring how close two texts are, called cosine similarity.",
 "And the test: twenty-five questions phrased the way students really type them, each with the number of the note that should answer it."],
 ch="The plan", head="The plan for our chatbot", cols=["Step", "Our choice"], widths=[2.6, 9.6],
 rows=[["Goal", "Question in: best answer, or no notes"], ["Data", "36 notes: question + answer"], ["Model", "TF-IDF + cosine similarity"], ["Test", "25 real-sounding questions"]])
code("Load the notes", ["We load the notes with pandas. Fill N A turns any empty cells into empty text, which we'll need later.",
 "There are thirty-six notes. Here are the first two questions, and the answer to the first one.",
 "Notice that the questions are written neatly, like a textbook. Students won't type them like that, and that's the main challenge of this project."],
 IMP[:1] + LOAD + ["print(len(notes))", "print(notes.question[0])", "print(notes.question[1])", "print(notes.answer[0][:40])"],
 ["36", "What is photosynthesis?", "Why do we have seasons?", "Plants use sunlight, water and carbon di"],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4, 5], "out": 4}, {}], ch="Load the notes", pre=FILES)
worked(1, "what can the bot answer?", "Which of these can our bot\nanswer from its notes?\nA: What is a prime number?\nB: Is 91 a prime number?\nC: What's the weather tomorrow?", "it can only return a note",
 ["Let's work through an example. A retrieval bot can only hand back one of its notes, so let's think about what that means.",
  "Here are three questions. Which ones can our bot answer well?"])
add("table", ["Step by step.",
 "Question A: what is a prime number? There's a note with exactly that question, so the bot answers it well.",
 "Question B: is ninety-one a prime number? The bot will find the prime number note and explain what a prime is. But it can't do the calculation, so the student still has to check ninety-one themselves.",
 "Question C: what's the weather tomorrow? There's no note about forecasts. The best the bot can do is say that it has no notes on that.",
 "So A is answered fully, B is answered partly, and C can't be answered. A retrieval bot is only as good as its notes."],
 ch="Step by step", head="Step by step: what can it answer?", cols=["Question", "Matching note", "Verdict"], widths=[2.8, 4.6, 4.6],
 rows=[["A", "What is a prime number?", "fully"], ["B", "What is a prime number?", "partly: no calculation"], ["C", "none", "no notes on that"]])
tips(["Result: A fully, B partly, C not at all", "Tip: the notes are the bot's knowledge", "Tip: be honest about gaps"],
 ["The result: A is answered fully, B partly, and C not at all.",
  "A tip: for a retrieval bot, the notes are its whole knowledge. Improving the notes improves the bot more than any clever code.",
  "And be honest about gaps. A bot that says I have no notes on that is much more useful than one that answers the wrong question."])
practice("A student asks: \"What's the\ncapital of Australia?\" Can the\nbot answer? What about France?",
 "Australia: yes, there's a note.\nFrance: no note, so it should\nsay it has no notes on that.",
 ["Your turn now.", "A student asks: what's the capital of Australia? Can the bot answer? And what about the capital of France?", "Pause the video, and think about it for a moment.",
  "Australia, yes, because there's a note about it.", "France, no. There's no note, so the bot should say that it has no notes on that. Keep that question in mind, because we'll come back to it."], a_at=3)

# ---------------- Lesson 2
section(2, "Matching Words", "count what two texts share",
 ["Lesson 2. Matching words.", "The simplest way to find the right note is to count the words that the question and each note have in common."], "Lesson 2: Matching words")
add("flow", ["Here's the idea, in three steps.",
 "First, split the student's question and each note's question into words.",
 "Next, count how many words each note shares with the student's question.",
 "Then pick the note with the most shared words, and reply with its answer.",
 "It's simple, and it often works. But, as we'll see, some words are much better clues than others."],
 ch="The idea", head="Matching by shared words", steps=["Split into\nwords", "Count shared\nwords", "Pick the\nbest note"], note="Some words are much better clues than others", at=[1, 2, 3, 4])
worked(2, "count shared words", "Student: \"how do i find the mean\"\nNote 8:  \"How do I find the area\n          of a triangle?\"\nNote 10: \"How do I find the mean of\n          a list of numbers?\"", "count the words they share",
 ["Let's work through an example. A student types: how do I find the mean.",
  "Let's count how many words it shares with two of our notes."])
add("table", ["Step by step.",
 "Note eight, about the area of a triangle, shares how, do, I, find and the. That's five words.",
 "Note ten, about the mean, shares how, do, I, find, the, and mean. That's six words.",
 "So note ten wins, but only by one word. Five of its six shared words, how, do, I, find and the, appear in lots of notes, so they tell us almost nothing.",
 "Only one word, mean, really points to the right note. We need a way to make rare words like mean count for more than everyday words like how and do."],
 ch="Step by step", head="Step by step: shared words", cols=["Note", "Shared words", "Count"], widths=[2.6, 7.0, 2.4],
 rows=[["8: area of a triangle", "how, do, i, find, the", "5"], ["10: mean of a list", "how, do, i, find, the, mean", "6"]])
tips(["Result: note 10 wins, 6 to 5", "Tip: common words are weak clues", "Tip: rare words should count more"],
 ["The result: note ten wins, by six shared words to five.",
  "A tip: common words like how, do and the are weak clues, because almost every question contains them.",
  "And rare words, like mean or triangle, should count for more. That's exactly what TF-IDF does, as you saw in Unit 4."])
practice("Student: \"what is the mean\".\nNote 13 (percentage) shares\n\"what is\". Note 10 shares \"the\nmean\". Which wins by counting?",
 "It's a tie, 2 to 2. Counting\nalone can't tell that \"mean\"\nmatters more than \"what\".",
 ["Your turn now.", "A student types: what is the mean. The percentage note shares the words what and is. The mean note shares the words the and mean. Which wins by counting?", "Pause the video, and think about it for a moment.",
  "It's a tie, two words each.", "Plain counting can't tell that mean matters much more than what. That's why we need weights."], a_at=3)

# ---------------- Lesson 3
section(3, "Cosine Similarity", "how close are two texts?",
 ["Lesson 3. Cosine similarity.", "TF-IDF turns each text into a list of word weights. Now we need a way to say how close two of those lists are."], "Lesson 3: Cosine similarity")
add("bullets", ["Cosine similarity gives a score between zero and one for any two texts.",
 "A score of one means that the two texts use the same words, in the same proportions.",
 "A score of zero means that they share no words at all, after weighting.",
 "Because TF-IDF weights rare words more, sharing a rare word like mean raises the score far more than sharing a common word like how."],
 ch="Cosine similarity", head="Cosine similarity in plain words",
 items=["A score from 0 to 1", "1: same words, same proportions", "0: no words in common", "Shared rare words count most"])
code("Score every note", ["We fit a TF-IDF vectorizer on the questions in the notes. M holds one row of weights for each note.",
 "Our scores function turns the student's question into weights, and compares it with every note at once, giving thirty-six scores.",
 "For how do I find the mean, we print the three best notes. The mean note wins, with point six two, thanks to the rare word mean. The circumference and area notes score point four seven, because they share how, do, I and find. Those words are common in questions, so they still pull the scores up, and we'll deal with that in Lesson 5."],
 V1 + SC + ['s = scores("how do i find the mean")', "for i in s.argsort()[::-1][:3]:", "    q = notes.question[i]", "    print(round(s[i], 2), q[:36].strip())"],
 ["0.62 How do I find the mean of a list of", "0.47 How do I find the circumference of a", "0.47 How do I find the area of a triangle"],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4, 5]}, {"hl": [6, 7, 8], "out": 3}], ch="Score every note", pre=BASE, csc=0.6)
worked(3, "rank by score", "Scores for \"what does 30 percent mean\":\nnote 10 (mean):        0.29\nnote 13 (percentage):  0.25\nnote 30 (electricity): 0.21\nWhich note does the bot pick?", "the highest score wins, right or wrong",
 ["Let's work through an example. Here are made-up scores for the question: what does thirty percent mean.",
  "Which note will the bot pick, and is it the right one?"])
add("table", ["Step by step.",
 "First, find the highest score. It's note ten, the mean note, with point two nine.",
 "So the bot replies with the answer about the mean: add all the numbers, then divide by how many there are.",
 "But the student wanted the percentage note. The word mean appeared in the question, but it meant what does it mean, not the average.",
 "And look how close the scores are: point two nine against point two five. A low, close score is a warning sign that the bot isn't sure."],
 ch="Step by step", head="Step by step: the highest score wins", cols=["Note", "Score", "Right note?"], widths=[4.6, 2.4, 4.4],
 rows=[["10: mean", "0.29", "no, but it wins"], ["13: percentage", "0.25", "yes"], ["30: electricity", "0.21", "no"]])
tips(["Result: the bot picks the wrong note", "Tip: one word can mean two things", "Tip: low, close scores mean unsure"],
 ["The result: the bot picks the mean note, which is wrong.",
  "A tip: the same word can mean different things. Word matching can't tell the average from what does it mean.",
  "And when the best scores are low and close together, the bot is unsure. We'll use that later, to make it more honest."])
practice("Two texts share no words at all.\nWhat is their cosine similarity?",
 "0. With no shared words, the\nweights never overlap.",
 ["Your turn now.", "Two texts share no words at all. What is their cosine similarity?", "Pause the video, and think about it for a moment.",
  "It's zero.", "With no words in common, the two lists of weights never overlap, so the score is zero."], a_at=3)

# ---------------- Lesson 4
section(4, "Test It", "questions the way students ask them",
 ["Lesson 4. Test it.", "Our notes are written neatly. Students type quickly, with different words. Let's see how the bot copes."], "Lesson 4: Test it")
add("table", ["We wrote twenty-five test questions, each with the number of the note that should answer it.",
 "Some are close to the notes, like area of a triangle formula, which should find the triangle note.",
 "Others use different words, like why is it hot in summer and cold in winter, which should find the seasons note, even though it never says seasons.",
 "And some are very short, like their or there. A good test set includes all of these kinds of question."],
 ch="The test questions", head="A few of the 25 test questions", cols=["Student types", "Right note"], widths=[7.4, 4.8],
 rows=[["area of a triangle formula", "7: area of a triangle"], ["why is it hot in summer and cold in winter", "1: seasons"], ["their or there", "19: their, there, they're"]])
code("How many are right?", ["Our check function counts how many test questions get their right note as the top score.",
 "Matching on the note questions alone, the bot gets sixteen out of twenty-five right. That's sixty-four percent, which isn't good enough.",
 "Next we match on the question and the answer together, so the bot also sees words like sunlight, average and rain. That gives eighteen out of twenty-five."],
 TESTS + CHECK + ["print(check(tests), len(tests))", 'M = vec.fit_transform(notes.question + " "', '                      + notes.answer)', "print(check(tests))"],
 ["16 25", "18"], [{"hl": [2, 3, 4]}, {"hl": [5], "out": 1}, {"hl": [6, 7, 8], "out": 2}], ch="How many are right?", pre=BASE + V1 + SC, csc=0.62)
code("Read the mistakes", ["As always, let's read the mistakes. We print each test question that went wrong, with the note the bot picked.",
 "Why is it hot in summer: the bot picked a programming note. Why do things fall down: it picked the seasons note, just because both questions start with why do.",
 "And how do I work out the average: it picked the vaccines note, because both contain the words how, do and work. Little words are still causing trouble, and some questions use words that the notes never use."],
 ['text = notes.question + " " + notes.answer', "M = vec.fit_transform(text)", "for q, i in tests:", "    best = scores(q).argmax()", "    if best != i:", "        print(q[:26], '->', best)"],
 ["why is it hot in summer an -> 31", "where does rain come from -> 29", "how does a vaccine protect -> 29", "how do i work out the aver -> 4", "where do apostrophes go -> 34", "what are atoms made of -> 9", "why do things fall down -> 1"],
 [{"hl": [0, 1, 2, 3, 4, 5]}, {"out": 1}, {"out": 7}], ch="Read the mistakes", pre=BASE + V1 + SC + TESTS, csc=0.6)
worked(4, "why did it fail?", "\"how do i work out the average\"\nwent to note 4: \"How do vaccines\nwork?\" Shared words: how, do, work.\nThe mean note never says \"average\".\nHow could we fix it?", "look at which words matched",
 ["Let's work through an example, using one of those mistakes.",
  "The question how do I work out the average went to the vaccines note."])
add("table", ["Step by step.",
 "First, the words that matched the vaccines note: how, do and work. How and do are in many notes, so they're weak. But work is fairly rare, so it carried the score.",
 "Next, the right note, about the mean, never uses the word average. So the most important word in the question matched nothing at all.",
 "Fix one: ignore little words like how and do completely, with a list of skip words.",
 "Fix two: add the word average to the mean note, as an extra keyword. That's how real help desks work: they add the words that people actually use."],
 ch="Step by step", head="Step by step: why it failed", cols=["Problem", "Fix"], widths=[6.2, 6.0],
 rows=[["how, do: common, still matched", "skip little words"], ["work: rare, wrong meaning", "skip words help here too"], ["average: not in the right note", "add it as an extra keyword"]])
tips(["Result: skip little words, add keywords", "Tip: read every mistake", "Tip: use your users' words"],
 ["The result: skip little words, and add the missing keywords.",
  "A tip: read every mistake, one by one. With only seven mistakes, that takes a minute, and it tells you exactly what to fix.",
  "And use your users' words. Students say average, not mean, so the notes should contain both."])
practice("\"where does rain come from\" went\nto the electricity note, which\nsays \"flow\". What extra keyword\nwould you add, and to which note?",
 "Add \"rain\" (or \"rain clouds\")\nto the water cycle note.",
 ["Your turn now.", "Where does rain come from went to the electricity note. What extra keyword would you add, and to which note?", "Pause the video, and think about it for a moment.",
  "Add the word rain, or rain and clouds, to the water cycle note.", "Its answer does say rain, but the word is easily outweighed, so an extra keyword makes the link stronger."], a_at=3)

# ---------------- Lesson 5
section(5, "Improve It Honestly", "fixes, then fresh questions",
 ["Lesson 5. Improve it, honestly.", "We'll make both fixes. Then we'll check them on questions the bot has never seen, so that we don't fool ourselves."], "Lesson 5: Improve it honestly")
code("Both fixes", ["Fix one: a list of skip words. The vectorizer ignores every word in it, like what, how, do and does.",
 "Fix two: our notes file has a third column, called extra, with keywords that students use, like average for the mean note, and summer and winter for the seasons note. We join the question, the answer and the extra words.",
 "With both fixes, the bot gets twenty-one of the twenty-five test questions right, up from eighteen."],
 SKIP + TEXT + V3 + ["print(check(tests))"], ["21"],
 [{"hl": [0, 1, 2, 3, 6]}, {"hl": [4, 5, 7]}, {"hl": [8], "out": 1}], ch="Both fixes", pre=BASE + SC + CHECK + TESTS, csc=0.6)
add("bullets", ["But there's a trap here. We read those twenty-five mistakes, and then we added keywords to fix them. So the test questions have now been used to build the bot.",
 "That makes twenty-one out of twenty-five an optimistic score, a bit like marking your own homework after looking at the answers.",
 "The honest way is to write a fresh set of questions, after the changes, and test on those, without changing anything else.",
 "We wrote ten new questions. Let's see how the first version and the improved version do on them."],
 ch="The trap", head="Don't mark your own homework",
 items=["We fixed the bot using the test mistakes", "So the test score is now optimistic", "Write fresh questions after the changes", "Test on those, and change nothing"])
code("Fresh questions", ["We load the ten fresh questions, and check both versions.",
 "The first version, matching note questions only, gets five out of ten.",
 "The improved version gets nine out of ten. So the fixes really do help on questions that we never looked at while building it. That's the number we report."],
 ['n = pd.read_csv("new.csv")', "new = list(zip(n.question, n.note))"] + V1 + ["print(check(new))"] + V3 + ["print(check(new))"],
 ["5", "9"], [{"hl": [0, 1]}, {"hl": [2, 3, 4], "out": 1}, {"hl": [5, 6, 7], "out": 2}], ch="Fresh questions", pre=BASE + SC + CHECK + SKIP + TEXT, csc=0.62)
code("Knowing when to say no", ["Last, the reply function. If even the best score is below point one five, the bot says that it has no notes on that, instead of answering the wrong question.",
 "Otherwise it replies with the best note's answer, wrapped to forty characters a line, so it's easy to read.",
 "How big is the moon scores zero against every note, so the bot says so. And who won the world cup scores just over the line, but the bot answers with the note about rivers, because of the word world. A threshold catches a lot, but not everything."],
 REPLY + ['print(reply("how big is the moon"))', 'print(reply("who won the world cup"))'],
 ["Sorry, no notes on that.", "The Nile and the Amazon are both about", "6,500 km long, so sources differ."],
 [{"hl": [0, 1, 2, 3, 4]}, {"hl": [5]}, {"hl": [6, 7], "out": 3}], ch="Knowing when to say no", pre=BASE + SKIP + TEXT + V3 + SC, csc=0.62)
worked(5, "choose the threshold", "Lowest score of a RIGHT answer: 0.19\nOff-topic questions scored:\n0.0, 0.0, 0.0, 0.27, 0.30, 0.36\nWhere should the line go?", "no line separates them perfectly",
 ["Let's work through an example. Where should the threshold go? Let's look at the real scores.",
  "The lowest score that a right answer got in our tests was point one nine. Six off-topic questions scored zero, zero, zero, point two seven, point three and point three six."])
add("table", ["Step by step.",
 "With the line at point one five: every right answer passes, and the three off-topic questions that scored zero are caught.",
 "But the off-topic questions that scored point two seven, point three and point three six still get through, because they share a word with a note, like capital or world.",
 "With the line at point four: all six off-topic questions are caught, but many right answers, which scored between point one nine and point four, would be refused too.",
 "So no line separates them perfectly. We choose point one five, which never refuses a good question, and we accept that a few odd questions slip through."],
 ch="Step by step", head="Step by step: where to draw the line", cols=["Threshold", "Right answers kept", "Off-topic caught"], widths=[3.0, 4.6, 4.6],
 rows=[["0.15", "all", "3 of 6"], ["0.40", "many refused", "6 of 6"], ["Our choice", "0.15", "accept a few slips"]])
tips(["Result: 0.15, with a few slips", "Tip: words aren't meaning", "Tip: next step, meaning-based search"],
 ["The result: a threshold of point one five, accepting a few slips.",
  "A tip: our bot matches words, not meaning. It thinks the capital of France is close to the capital of Australia, because they share the word capital.",
  "And the next step up is meaning-based search, using embeddings from a language model, which you can learn about in our Large Language Models course."])
mistakes(["Testing on neat, textbook questions", "Fixing mistakes, then reusing the same test", "Answering when the best score is tiny", "Blaming the code when the notes are thin"],
 ["Before we put it all together, here are four common mistakes to avoid.",
  "Testing only on neat, textbook questions, instead of the way students really type.",
  "Fixing the mistakes, and then reporting the score on the same test questions.",
  "Answering even when the best score is tiny, so the student gets an answer to a different question.",
  "And blaming the code when the real problem is thin notes. Often the best fix is to write a better note."])
practice("After more changes, the bot gets\n25 of 25 old test questions right.\nWhat should you do before\nannouncing it?",
 "Write new fresh questions and\ntest on those. The old ones\nhave been used to tune it.",
 ["Your turn now.", "After more changes, the bot gets all twenty-five old test questions right. What should you do before announcing it?", "Pause the video, and think about it for a moment.",
  "Write a new set of fresh questions, and test on those.", "The old questions have been used to tune the bot, so a perfect score on them doesn't prove much."], a_at=3)

# ---------------- Putting it together
add("section", ["Now let's put everything together into one complete program: your homework help chatbot, from start to finish.",
 "It loads the notes, builds the search, and then chats with you until you say goodbye."],
 ch="Putting it all together: the complete program", tag="Putting it all together", color="#ffd166", title="A Help Bot, Start to Finish", sub="notes, search, reply, chat")
add("flow", ["The program has four parts.",
 "Part one loads the notes.",
 "Part two sets the skip words, joins the text, and builds the TF-IDF search.",
 "Part three is the reply function, with its threshold.",
 "And part four is the chat loop, which keeps answering until you type bye."],
 ch="The plan", head="The plan", steps=["1 Notes", "2 Search", "3 Reply", "4 Chat"], note="One program, from a notes file to a working chatbot", at=[1, 2, 3, 4, 4])
code("Parts 1 to 3", ["Parts one to three. We load the notes, set the skip words, join the question, answer and extra columns, and fit the TF-IDF vectorizer.",
 "Then come the scores function and the reply function. Together they're the whole brain of the bot, in under twenty lines."],
 IMP + LOAD + SKIP + TEXT + V3 + SC + REPLY, [],
 [{"hl": list(range(0, 13))}, {"hl": list(range(13, 22))}], ch="Parts 1 to 3", run=False, maxh=6.3, y=-0.65, csc=0.48)
CHAT = ['print("Ask me about your homework.")', "while True:", '    q = input("You: ")', '    if q.lower() == "bye":', "        break", '    print("Bot:", reply(q))']
code("Part 4: chat", ["Part four. The bot greets you, and then keeps asking for questions until you type bye.",
 "Let's ask: what eats what in a food chain? The bot replies that a food chain shows who eats whom, starting with a plant and ending with a top predator.",
 "Now: how do I add a half and a third? It finds the fractions note: give them a common denominator, then add the numerators.",
 "And bye ends the chat. That's a complete homework help chatbot, which answers only from checked notes, and says so when it can't help."],
 CHAT, ["Ask me about your homework.", "You: what eats what in a food chain", "Bot: It shows who eats whom, starting with a", "plant and ending with a top predator.", "You: how do i add 1/2 and 1/3", "Bot: Give them a common denominator, then add", "the numerators.", "You: bye"],
 [{"hl": [0, 1, 2, 3, 4, 5], "out": 1}, {"out": 4}, {"out": 7}, {"out": 8}], ch="Part 4: chat", pre=FINAL,
 stdin=["what eats what in a food chain", "how do i add 1/2 and 1/3", "bye"], maxh=6.3, y=-0.65, csc=0.6)
add("table", ["Let's collect the whole unit in one table.",
 "The data: thirty-six notes, each with a question, an answer, and some extra keywords.",
 "The model: TF-IDF with skip words, and cosine similarity to find the closest note.",
 "The test: twenty-one of twenty-five tuned questions, and nine of ten fresh ones, up from five.",
 "And use: a chat loop that answers from the notes, and says when it has no notes on something."],
 ch="The unit in one table", head="The unit in one table", cols=["Step", "What we did"], widths=[2.6, 9.6],
 rows=[["Data", "36 notes: question, answer, extra"], ["Model", "TF-IDF + skip words + cosine similarity"], ["Test", "21/25 tuned, 9/10 fresh (was 5/10)"], ["Use", "Chat loop, says when it has no notes"]])
add("outro", ["That's Unit 6 of AI Projects for Beginners. You've built a homework help chatbot that answers from real notes, and you tested it honestly.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next time, you'll build a neural network that sorts drawings of shapes, and you'll watch it learn."], next="Unit 7: A Shape Sorter with a Neural Network")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
