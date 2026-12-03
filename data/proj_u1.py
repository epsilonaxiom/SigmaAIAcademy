from proj_common import COURSE, UNITS, helpers, verify, csv_writer, msg_rows, EXTRA_HAM
META = dict(
 slug="proj_u1", course=COURSE, unit_no=1, unit="Your First AI Project: A Spam Detector", units=UNITS,
 title="Build a Spam Detector in Python: Your First AI Project | AI Projects for Beginners Unit 1",
 summary="Build your first complete AI project: a spam detector that reads a text message and tells you whether it's spam, and how sure it is. You plan the project in five steps, write and label your own small dataset of messages, turn words into numbers with a bag of words, train a Naive Bayes model with scikit-learn, test it fairly on messages it has never seen, read its mistakes, and then improve it with better data. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program you can run yourself. Every program shown has been run, and the output on screen is its real output.",
 prev="Generative AI, Unit 8: A Complete Generative AI Project", next="AI Projects for Beginners, Unit 2: A Handwritten Digit Reader",
 tags="AI project for beginners, spam detector python, spam filter machine learning, text classification, naive bayes, scikit-learn tutorial, CountVectorizer, bag of words, train test split, confusion matrix, first AI project, python AI project, machine learning project, Sigma AI Academy",
 hashtags="#AIProjects #Python #MachineLearning",
 thumb=("AI PROJECTS  ·  UNIT 1", "SPAM", "DETECTOR", "your first AI project"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); _code(*a, **k)

FILES = [csv_writer("messages.csv", ["text", "label"], msg_rows()),
         csv_writer("more.csv", ["text", "label"], [[t, "ham"] for t in EXTRA_HAM])]
IMP = ["import pandas as pd"]
LOAD = ['df = pd.read_csv("messages.csv")']
SPLIT = ["from sklearn.model_selection import train_test_split", "tr, te = train_test_split(df, test_size=0.25,", "    random_state=1, stratify=df.label)"]
SPLIT_S = ["import sklearn.model_selection as ms", "tr, te = ms.train_test_split(df, test_size=0.25,", "    random_state=1, stratify=df.label)"]
VEC = ["import sklearn.feature_extraction.text as fe", "vec = fe.CountVectorizer()", "A = vec.fit_transform(tr.text)"]
MODEL = ["from sklearn.naive_bayes import MultinomialNB", "model = MultinomialNB()", "model.fit(A, tr.label)"]
TEST = ["B = vec.transform(te.text)", "pred = model.predict(B)"]
CHECK = ["def check(text):", "    x = vec.transform([text])", "    label = model.predict(x)[0]", "    p = model.predict_proba(x).max()", '    return f"{label} ({p:.0%} sure)"']
SPLIT2 = ["import sklearn.model_selection as ms", "tr, te = ms.train_test_split(", "    df, test_size=0.25, random_state=1,", "    stratify=df.label)"]
BASE = FILES + IMP + LOAD + SPLIT2 + VEC + MODEL

# ---------------- Hook
code("What you'll build", ["Here's a message: claim your free prize now. One function call, and the program answers: spam, and it's a hundred percent sure.",
 "Now a normal message from a friend: can you bring the notes? Not spam, and again a hundred percent sure. Nobody wrote a rule for either of these messages. The program learned the difference from examples.",
 "In this video, you'll build it yourself, from an empty folder to a working spam detector, in the same five steps that every real AI project follows.",
 "And along the way, you'll find out why the word free doesn't always mean spam, and how ten new examples fixed every mistake on our test."],
 ['print(check("Claim your free prize now"))', 'print(check("Can you bring the notes?"))'],
 ["spam (100% sure)", "ham (100% sure)"], [{"hl": [0], "out": 1}, {"hl": [1], "out": 2}, {}, {}],
 ch="What you'll build", pre=BASE + CHECK, csc=0.75)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is AI Projects for Beginners, Unit 1: your first AI project, a spam detector.",
 "First, you'll plan the project, in five steps that work for any AI project.",
 "Then you'll collect and label your own data, and split it fairly into two parts.",
 "Next, you'll turn words into numbers, so that a model can read them.",
 "Then you'll train a model, and test it on messages it has never seen.",
 "And finally, you'll use the detector, read its mistakes, and make it better.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 1: A Spam Detector",
 topics=["1  Plan the project", "2  Collect and label data", "3  Words into numbers", "4  Train and test", "5  Use it and improve it"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "Plan the Project", "five steps for any AI project",
 ["Lesson 1. Plan the project.", "Welcome to the first course where every unit ends with something you've built, and can show to other people."], "Lesson 1: Plan the project")
add("bullets", ["So what is an AI project? It's a program that learns a job from examples, instead of following rules that you wrote by hand.",
 "Our job for today is a spam detector. It reads a text message, and decides whether it's spam, meaning an unwanted message that tries to sell you something or trick you, or a normal message, which programmers often call ham.",
 "Why not just write rules, like: if the message contains the word free, it's spam? Because a friend might write: are you free on Friday? And a scammer can simply avoid the word.",
 "Learning from examples handles all of this, because the model weighs every word in the message together, instead of looking for a single trigger."],
 ch="What is an AI project?", head="What is an AI project?",
 items=["A program that learns a job from examples", "Today: spam, or a normal message (ham)?", "Hand-written rules break easily", "A model weighs every word together"])
add("flow", ["Every project in this course follows the same five steps, so let's meet them now.",
 "Step one is the goal. You write one plain sentence that says what the program should do, and how you'll know it works.",
 "Step two is the data. You collect examples and label them with the right answers.",
 "Step three is the model. You turn the data into numbers, and the model learns from them.",
 "Step four is the test. You check the model fairly, on examples it has never seen before.",
 "And step five is to use it. You wrap the model in something people can use, watch where it fails, and then go back and improve it."],
 ch="The five steps", head="Five steps for any AI project", steps=["1 Goal", "2 Data", "3 Model", "4 Test", "5 Use"], note="Then go round again to improve it", at=[1, 2, 3, 4, 5, 5])
add("table", ["Let's write down the plan for our spam detector before we write any code.",
 "The goal: read one text message, and say spam or ham, with how sure the model is.",
 "The data: eighty short messages that we write ourselves, forty spam and forty normal ones.",
 "The model: a word counter, plus a classic text model called Naive Bayes, which is fast, simple and works well on small datasets.",
 "And the test: we hide a quarter of the messages, and we want at least nine out of ten of them right."],
 ch="The plan", head="The plan for our spam detector", cols=["Step", "Our choice"], widths=[2.6, 9.6],
 rows=[["Goal", "One message in: spam or ham, and how sure"], ["Data", "80 messages: 40 spam, 40 ham"], ["Model", "Word counts + Naive Bayes"], ["Test", "Hide 25%, aim for 9 in 10 right"]])
worked(1, "write the goal", "Project idea: sort school emails.\nWrite a one-sentence goal and a\nway to know it works.", "a goal says what goes in, what comes out, and how you'll measure it",
 ["Let's work through an example together.", "Your friend has an idea: an AI that sorts school emails. Let's turn that into a goal we can actually build and test."])
add("table", ["Step by step.",
 "First, decide what goes in. That's one email, its subject line and its text.",
 "Next, decide what comes out. We'll keep it small: one of three labels, which are homework, events, or other.",
 "Then, decide how to measure it. We'll hide some emails and check how many the model labels correctly, and we'll aim for at least eight in ten.",
 "And finally, put it together in one sentence: given one school email, the program picks homework, events or other, and gets at least eight in ten hidden emails right."],
 ch="Step by step", head="Step by step: one clear goal", cols=["Question", "Answer"], widths=[3.2, 9.0],
 rows=[["What goes in?", "One email: subject and text"], ["What comes out?", "homework, events, or other"], ["How to measure?", "Hidden emails: 8 in 10 right"], ["Goal sentence", "Email in, one of 3 labels out, 80% on hidden emails"]])
tips(["Result: in, out, and a number to hit", "Tip: start with few labels, add more later", "Tip: pick the target before training"],
 ["The result is a goal with three parts: what goes in, what comes out, and a number to hit.",
  "A tip: start with only a few labels. Three labels that work are much better than twenty labels that don't. You can always add more later.",
  "And pick your target number before you train, so that you can't quietly lower it once you see the results."])
practice("Is this a good goal?\n\"Make an AI that understands\nmessages really well.\"",
 "No. There's no clear output and\nno way to measure it. Say what\ncomes out, and the number to hit.",
 ["Your turn now.", "Is this a good goal? Make an AI that understands messages really well.", "Pause the video, and think about it for a moment.",
  "No, it isn't. It doesn't say what comes out of the program, and there's no way to measure really well.", "A good goal names the output, like spam or ham, and the number you want to hit."], a_at=3)

# ---------------- Lesson 2
section(2, "Collect and Label Data", "examples with the right answers",
 ["Lesson 2. Collect and label data.", "A model can only be as good as the examples it learns from, so this step deserves real care."], "Lesson 2: Collect and label data")
add("bullets", ["For our project, we wrote eighty short messages ourselves. Forty of them are spam, and forty are normal messages between friends and family.",
 "Each message gets a label, which is the right answer: spam, or ham. Labelled examples like these are what the model learns from.",
 "We kept the two groups the same size on purpose. If ninety percent of the messages were normal, a lazy model could say ham every time and still look ninety percent right.",
 "And we wrote a mix of styles in each group: long and short messages, with capitals and without, and with numbers and without, so the model can't learn a shortcut."],
 ch="Our dataset", head="Our dataset: 80 labelled messages",
 items=["80 messages we wrote ourselves", "Each with a label: spam or ham", "40 and 40: balanced on purpose", "Mixed styles, so there are no shortcuts"])
add("compare", ["Here are a few of them, so you can see what the model will learn from.",
 "On the left, some spam. Notice the words that come up again and again: free, win, claim, click, and now.",
 "On the right, some normal messages. They talk about school, family and meeting up.",
 "Some words appear on both sides, like phone or your. Those will be the hard cases for our model."],
 ch="A look at the data", head="Spam, and ham",
 left=dict(title="spam", items=["WIN a free phone now, click the link", "Claim your prize today, only 3 hours left", "Your bank card is blocked, reply with your PIN"], color="#ef476f"),
 right=dict(title="ham", items=["Are we still meeting at the library at 4?", "Mum says dinner is at 7 tonight", "Good luck on your exam today"], color="#06d6a0"))
code("Load the data", ["The messages are saved in a file called messages dot CSV, with one message on each row: the text, and its label. Pandas reads it in one line.",
 "Let's check that the file looks right. There are eighty messages.",
 "Forty of them are ham and forty are spam, so the data is balanced.",
 "And here are the first three rows, with each label and the start of each message."],
 IMP + LOAD + ["print(len(df))", "print(df.label.value_counts().to_dict())", "for i in range(3):", '    print(df.label[i], "|", df.text[i][:30])'],
 ["80", "{'ham': 40, 'spam': 40}", "ham | The trip to the museum is next", "spam | WIN a free phone now, click th", "ham | Don't forget your PE kit tomor"],
 [{"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4, 5], "out": 5}], ch="Load the data", pre=FILES)
add("flow", ["Now the most important idea in this whole course, which is to split the data before training.",
 "The training set is what the model learns from. We'll use three quarters of the messages, which is sixty.",
 "The test set is hidden from the model while it learns. That's the other twenty messages.",
 "At the end, we ask the model about the test messages. They're new to it, just like the messages it will meet in real life, so the score is a fair one. Testing on the training messages would be like marking a test that you'd already seen the answers to."],
 ch="Train and test", head="Split before you train", steps=["80 messages", "Train: 60\n(learn)", "Test: 20\n(hidden)"], note="The test set is only used at the end", at=[0, 1, 2, 3])
code("Split the data", ["Scikit-learn splits the data for us. We import its model selection tools.",
 "Train test split shuffles the rows, and puts a quarter of them in the test set.",
 "Random state fixes the shuffle, so we get the same split every time we run the program. And stratify keeps the same share of spam in both parts.",
 "Sixty messages to train on, and twenty to test with. Ten of the test messages are spam, and ten are ham."],
 SPLIT2 + ["print(len(tr), len(te))", "print(te.label.value_counts().to_dict())"],
 ["60 20", "{'ham': 10, 'spam': 10}"], [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [2, 3]}, {"hl": [4, 5], "out": 2}], ch="Split the data", pre=FILES + IMP + LOAD)
worked(2, "label tricky messages", "Label each message spam or ham:\n1  \"Free pizza in the hall at lunch\"\n2  \"Click the link to claim your gift\"\n3  \"Your mum says call her now\"", "label by meaning, not by single words",
 ["Let's work through an example. Labelling isn't always easy, so let's label three tricky messages together.",
  "Each one contains at least one word that often appears in spam."])
add("table", ["Step by step.",
 "Message one says free pizza in the hall at lunch. It contains the word free, but it's a real school event that nobody is trying to sell you. So we label it ham.",
 "Message two says click the link to claim your gift. A stranger wants you to click a link to claim something, which is the classic spam pattern. So that's spam.",
 "Message three says your mum says call her now. It contains your and now, but it's family news. So that's ham.",
 "So the rule for labelling is to read the whole message and ask what the sender wants. Never label by a single word."],
 ch="Step by step", head="Step by step: labelling by meaning", cols=["Message", "Spammy words", "What it wants", "Label"], widths=[4.6, 2.6, 3.4, 1.6],
 rows=[["Free pizza in the hall at lunch", "free", "tell you about an event", "ham"], ["Click the link to claim your gift", "click, claim", "get you to click", "spam"], ["Your mum says call her now", "your, now", "pass on a message", "ham"]])
tips(["Result: ham, spam, ham", "Tip: label by meaning, not by one word", "Tip: check a few labels twice"],
 ["The result is ham, spam, ham, even though all three messages contain words that often appear in spam.",
  "A tip: label by meaning. If your labels follow single words, the model will learn exactly that shortcut, and it'll make the same mistakes you made.",
  "And check a few of your labels a second time, or ask a friend to. One wrong label in eighty messages is already more than one percent of your data."])
practice("You test your model on the same\n60 messages it trained on and get\n100%. Is it a great spam detector?",
 "Not proven. It has seen those\nanswers. Only hidden test\nmessages give a fair score.",
 ["Your turn now.", "You test your model on the same sixty messages that it trained on, and you get a hundred percent. Is it a great spam detector?", "Pause the video, and think about it for a moment.",
  "We can't tell yet. The model has already seen the answers to those messages, so a perfect score proves very little.", "Only the hidden test messages can give you a fair score."], a_at=3)

# ---------------- Lesson 3
section(3, "Words into Numbers", "a bag of words",
 ["Lesson 3. Words into numbers.", "A model only understands numbers, so before it can learn anything, every message has to become a list of numbers."], "Lesson 3: Words into numbers")
add("bullets", ["The simplest way to do that is called a bag of words.",
 "First, we collect every different word that appears in the training messages. That list of words is called the vocabulary.",
 "Then each message becomes one row of numbers, with one number for every word in the vocabulary, counting how many times that word appears in the message.",
 "The order of the words is thrown away, as if the words were shaken up in a bag. That sounds like a big loss, but for spam it works surprisingly well, because spam is mostly about which words appear."],
 ch="A bag of words", head="A bag of words",
 items=["Vocabulary: every different word", "One count per word, for each message", "Word order is thrown away", "For spam, which words appear matters most"])
add("table", ["Here's a tiny example with three short messages, so that you can see the whole table.",
 "The vocabulary has six words: claim, free, now, prize, see, and you.",
 "Claim free prize now gets a one in four of the columns.",
 "See you now gets a one for see, you and now.",
 "And free free now counts free twice, so its row has a two."],
 ch="A tiny example", head="Three messages as word counts", cols=["Message", "claim", "free", "now", "prize", "see", "you"], widths=[3.8, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3],
 rows=[["claim free prize now", "1", "1", "1", "1", "0", "0"], ["see you now", "0", "0", "1", "0", "1", "1"], ["free free now", "0", "2", "1", "0", "0", "0"]])
code("Count the words", ["In code, scikit-learn's CountVectorizer builds the table for us.",
 "Fit transform does two jobs at once. It learns the vocabulary from the training messages, and it turns them into a table of counts.",
 "The table has sixty rows, one for each training message, and two hundred and forty-five columns, one for each word in the vocabulary.",
 "Most of the table is zeros, because each message uses only a few of the words. Scikit-learn stores it in a compact way that skips the zeros."],
 VEC + ["print(A.shape)"], ["(60, 245)"], [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3], "out": 1}, {}], ch="Count the words", pre=FILES + IMP + LOAD + SPLIT2)
code("One new message", ["Now a new message. For new messages we call transform, not fit transform, so the vocabulary stays the same as the one learned in training.",
 "Then we look up which words the vectorizer found in the message.",
 "It found claim, free, now, prize and your. Notice that it lowercased everything, so Claim and claim count as the same word.",
 "And any word that isn't in the vocabulary is simply ignored, because the model has never seen it, so it has nothing to say about it."],
 ['msg = "Claim your free prize now"', "x = vec.transform([msg])", "words = vec.get_feature_names_out()", "print(list(words[x.indices]))"],
 ["['claim', 'free', 'now', 'prize', 'your']"], [{"hl": [0, 1]}, {"hl": [2, 3]}, {"out": 1}, {}], ch="One new message", pre=FILES + IMP + LOAD + SPLIT2 + VEC)
worked(3, "count by hand", "Vocabulary: click, free, here, now, win\nCount the words in:\n\"Win now, win free! Click here\"", "lowercase, split into words, then count",
 ["Let's work through an example. We'll do the vectorizer's job by hand, for one message.",
  "The vocabulary has five words: click, free, here, now and win."])
add("table", ["Step by step.",
 "First, make everything lowercase, so Win and win become the same word.",
 "Next, split the message into words, and drop the punctuation. That gives win, now, win, free, click, here.",
 "Then count each word in the vocabulary. Click appears once, free once, here once, now once, and win twice.",
 "So the row for this message is one, one, one, one, two."],
 ch="Step by step", head="Step by step: one row of counts", cols=["Step", "Result"], widths=[3.0, 9.2],
 rows=[["Lowercase", "win now, win free! click here"], ["Split", "win, now, win, free, click, here"], ["Count", "click 1, free 1, here 1, now 1, win 2"], ["Row", "[1, 1, 1, 1, 2]"]])
tips(["Result: [1, 1, 1, 1, 2]", "Tip: fit on training data only", "Tip: unknown words are ignored"],
 ["The result is the row one, one, one, one, two, in the same order as the vocabulary.",
  "A tip: always fit the vectorizer on the training data only, and use transform for everything else. If the test messages helped build the vocabulary, the test wouldn't be completely hidden any more.",
  "And remember that unknown words are ignored. A message made only of new words becomes a row of zeros, and the model has to guess."])
practice("Vocabulary: free, now, win\nWhat row does \"Hello, see you\nsoon\" become?",
 "[0, 0, 0]: none of its words\nare in the vocabulary.",
 ["Your turn now.", "The vocabulary is free, now and win. What row does hello, see you soon become?", "Pause the video, and work it out.",
  "Zero, zero, zero. None of its words are in the vocabulary, so every count is zero.", "That's exactly the situation where a model can only guess, and we'll see it happen in Lesson 5."], a_at=3)

# ---------------- Lesson 4
section(4, "Train and Test", "learn the words, then check fairly",
 ["Lesson 4. Train and test.", "Our messages are numbers now, so it's time for the model to learn from them."], "Lesson 4: Train and test")
add("bullets", ["Our model is called Naive Bayes. It's one of the oldest text models, and real email filters used it for years.",
 "During training it counts how often each word appears in spam, and how often it appears in normal messages.",
 "To judge a new message, it combines the evidence from every word in it. Free and claim push the message towards spam, while words like we and can push it towards ham.",
 "It's called naive because it treats every word as separate from the others, which is never quite true. But it's fast, it needs very little data, and it's easy to explain."],
 ch="Naive Bayes", head="How Naive Bayes thinks",
 items=["Count each word in spam, and in ham", "Combine the evidence from every word", "Spammy words push one way, normal words the other", "Naive: each word on its own. Simple and fast"])
code("Train the model", ["Training takes three lines. First, import the model.",
 "Then create the model, which hasn't learned anything yet.",
 "And fit it, which means learning from the table of counts and the labels.",
 "Now we turn the test messages into counts, using transform with the same vocabulary, and we predict a label for each one.",
 "Then we compare the predictions with the true labels. Nine out of ten are right, which is ninety percent on messages the model has never seen. That hits the target from our plan."],
 MODEL + TEST + ["print((pred == te.label).mean())"], ["0.9"],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [2]}, {"hl": [3, 4]}, {"hl": [5], "out": 1}], ch="Train the model", pre=FILES + IMP + LOAD + SPLIT2 + VEC)
code("Which mistakes?", ["A score of ninety percent tells us how many mistakes there were, but not which kind. A confusion matrix shows both.",
 "The rows are the true labels, and the columns are the predictions, both in the order ham, then spam.",
 "All ten spam messages were caught. But two of the ten normal messages were wrongly called spam. Those are called false alarms.",
 "For a spam filter, false alarms are the worse mistake, because a message from a friend ends up hidden in the spam folder."],
 ["from sklearn.metrics import confusion_matrix", "print(confusion_matrix(te.label, pred))"],
 ["[[ 8  2]", " [ 0 10]]"], [{"hl": [0, 1], "out": 2}, {}, {}, {}], ch="Which mistakes?", pre=FILES + IMP + LOAD + SPLIT2 + VEC + MODEL + TEST)
code("Read the mistakes", ["Let's read the two false alarms themselves. We loop over the test messages, and print every one where the true label and the prediction disagree.",
 "My phone battery is almost dead. And don't forget your PE kit tomorrow.",
 "Both are completely normal. But phone and your appear in many of our spam messages, and the model only has sixty examples to learn from. In Lesson 5 we'll fix this with better data."],
 ["for t, a, p in zip(te.text, te.label, pred):", "    if a != p:", '        print(a, "->", p, "|", t[:26])'],
 ["ham -> spam | My phone battery is almost", "ham -> spam | Don't forget your PE kit t"], [{"hl": [0, 1, 2]}, {"out": 2}, {}], ch="Read the mistakes", pre=FILES + IMP + LOAD + SPLIT2 + VEC + MODEL + TEST)
code("What did it learn?", ["We can also look inside the model, and ask which words it thinks are the most spammy.",
 "For each word, the model stores how likely it is in ham, and how likely it is in spam. The gap between the two tells us which way the word pushes.",
 "The six most spammy words are free, now, click, claim, win and your. Those are just the words we noticed in the data ourselves.",
 "And the model learned that from examples. Nobody gave it a list."],
 ["import numpy as np", "words = vec.get_feature_names_out()", "lp = model.feature_log_prob_", "gap = lp[1] - lp[0]", "for i in np.argsort(gap)[-6:][::-1]:", "    print(words[i], round(gap[i], 1))"],
 ["free 2.4", "now 2.2", "click 1.9", "claim 1.7", "win 1.5", "your 1.4"], [{}, {"hl": [1, 2, 3]}, {"hl": [4, 5], "out": 6}, {}], ch="What did it learn?", pre=FILES + IMP + LOAD + SPLIT2 + VEC + MODEL)
worked(4, "read a confusion matrix", "Another filter's test result:\n              said ham   said spam\ntrue ham         45          5\ntrue spam        10         40", "accuracy, false alarms, and missed spam",
 ["Let's work through an example. Here's the confusion matrix of a different spam filter, tested on a hundred messages.",
  "Let's work out its accuracy, and both kinds of mistake."])
add("table", ["Step by step.",
 "The correct answers lie on the diagonal: forty-five ham messages called ham, and forty spam messages called spam. That's eighty-five out of a hundred, so the accuracy is eighty-five percent.",
 "The false alarms are the normal messages called spam. There are five of them, out of fifty normal messages, which is ten percent.",
 "The missed spam is the spam called ham. There are ten, out of fifty, which is twenty percent.",
 "So this filter lets one spam in five through, but it hides only one normal message in ten. Whether that's good enough depends on which mistake you care about more."],
 ch="Step by step", head="Step by step: reading the matrix", cols=["Measure", "Calculation", "Result"], widths=[3.4, 5.6, 2.6],
 rows=[["Accuracy", "(45 + 40) / 100", "85%"], ["False alarms", "5 of 50 ham", "10%"], ["Missed spam", "10 of 50 spam", "20%"], ["Verdict", "safe for friends, leaky for spam", ""]])
tips(["Result: 85% right, 10% false alarms, 20% missed", "Tip: one score hides the kind of mistake", "Tip: read the mistakes themselves"],
 ["The result: eighty-five percent accuracy, ten percent false alarms, and twenty percent missed spam.",
  "A tip: one accuracy number hides the kind of mistake. Always look at the confusion matrix as well.",
  "And read the actual mistakes, like we did. They usually tell you exactly what data is missing."])
practice("A filter calls EVERY message ham.\nThe test has 90 ham and 10 spam.\nWhat is its accuracy? Is it useful?",
 "90% accuracy, but it catches no\nspam at all. Useless, which is\nwhy we balanced our data.",
 ["Your turn now.", "A filter calls every single message ham. The test has ninety ham messages and ten spam. What's its accuracy, and is it useful?", "Pause the video, and work it out.",
  "Its accuracy is ninety percent, but it catches no spam at all, so it's useless.", "That's why we balanced our data, and why we always read the confusion matrix."], a_at=3)

# ---------------- Lesson 5
section(5, "Use It and Improve It", "a function anyone can call, and better data",
 ["Lesson 5. Use it, and improve it.", "A model sitting inside a notebook helps nobody, so let's turn ours into a tool, and then make it better."], "Lesson 5: Use it and improve it")
code("A check function", ["We wrap everything in one function called check, which takes any message as text.",
 "It turns the message into word counts, using the same vectorizer as before.",
 "It asks the model for the label, and for how sure it is. Predict proba gives the probability of each label, and we take the bigger one.",
 "Then it returns both, as one short, readable answer."],
 CHECK, [], [{"hl": [0]}, {"hl": [1]}, {"hl": [2, 3]}, {"hl": [4]}], ch="A check function", run=False)
code("Try it", ["Let's try four messages that the model has never seen before.",
 "Reply to confirm your free trial is spam, and the model is a hundred percent sure.",
 "Free pizza in the hall at lunch is ham, at ninety-four percent, even though it contains free. The other words, like hall and lunch, outweigh it.",
 "Win tickets to the school concert is ham, but only sixty-seven percent sure. A close call.",
 "And hi is fifty-fifty. The word hi isn't in the vocabulary, so the model has no evidence at all, and it just guesses."],
 ['tests = ["Reply to confirm your free trial",', '         "Free pizza in the hall at lunch",', '         "Win tickets to the school concert",', '         "Hi"]', "for t in tests:", "    print(check(t))"],
 ["spam (100% sure)", "ham (94% sure)", "ham (67% sure)", "ham (50% sure)"],
 [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [0], "out": 1}, {"hl": [1], "out": 2}, {"hl": [2], "out": 3}, {"hl": [3], "out": 4}], ch="Try it", pre=BASE + CHECK)
add("bullets", ["How sure the model is matters as much as the label itself.",
 "When it's very sure, like a hundred percent, you can act on its answer automatically.",
 "When it's close to fifty percent, the honest answer is: I don't know. A real app might leave those messages in the inbox, or ask a person to decide.",
 "So your tool can use a threshold. For example, only move a message to spam when the model is at least ninety percent sure. That cuts false alarms, which were our worst mistake."],
 ch="How sure is it?", head="Use how sure the model is",
 items=["Very sure: act automatically", "Near 50%: the honest answer is I don't know", "Use a threshold, like 90% for spam", "Fewer false alarms in the spam folder"])
code("Better data", ["Now let's fix those false alarms. They happened because normal messages hardly ever used words like phone, your and free in our data.",
 "So we wrote ten more normal messages that do use them, like: call me on my phone when you are free. They're saved in more dot CSV.",
 "We add them to the training set only. The test set stays exactly the same, so the comparison is fair.",
 "Then we build the vocabulary again, and train again, with seventy messages.",
 "And on the same twenty test messages, the score goes from ninety percent to a hundred percent. Both false alarms are gone, and every spam message is still caught."],
 ['more = pd.read_csv("more.csv")', "tr2 = pd.concat([tr, more])", "A2 = vec.fit_transform(tr2.text)", "model.fit(A2, tr2.label)", "B2 = vec.transform(te.text)", "pred2 = model.predict(B2)", "print(len(tr2), (pred2 == te.label).mean())"],
 ["70 1.0"], [{}, {"hl": [0]}, {"hl": [1]}, {"hl": [2, 3]}, {"hl": [4, 5, 6], "out": 1}], ch="Better data", pre=BASE + TEST)
worked(5, "choose the next fix", "After the update, a user reports:\n\"Congrats on the match, see you\nat training\" went to spam.\nWhat do you do next?", "find the cause, add data, test again on the same test set",
 ["Let's work through an example. Our detector is out in the world, and a user reports a new mistake.",
  "Congrats on the match, see you at training, went to the spam folder. What should we do next?"])
add("table", ["Step by step.",
 "First, find the likely cause. Congrats looks a lot like congratulations, which appears in our spam, and our normal messages rarely use it.",
 "Next, collect more examples of that kind. We'd write or gather normal messages that congratulate people, like well done on the test, or congrats on your new puppy.",
 "Then label them carefully, add them to the training set only, and train again.",
 "And finally, test again on the same hidden test set, to make sure that nothing else got worse, and add the reported message to a list of cases you check every time."],
 ch="Step by step", head="Step by step: the improvement loop", cols=["Step", "What we do"], widths=[2.8, 9.4],
 rows=[["Cause", "congrats looks like spam's congratulations"], ["Collect", "more normal messages that congratulate"], ["Retrain", "add to training only, fit again"], ["Retest", "same test set, plus the reported case"]])
tips(["Result: cause, collect, retrain, retest", "Tip: more of the right data beats a fancier model", "Tip: keep reported mistakes as test cases"],
 ["The result is the improvement loop: find the cause, collect data, retrain, and retest.",
  "A tip: for small projects, more of the right data almost always helps more than a fancier model does.",
  "And keep every mistake that users report as a test case. Over time, those cases become the most valuable test you have."])
mistakes(["Testing on the training messages", "Fitting the vectorizer on test data", "Labelling by single words", "Trusting one accuracy number"],
 ["Before we put it all together, here are four common mistakes to avoid.",
  "Testing on the training messages, which gives a score that's far too hopeful.",
  "Fitting the vectorizer on the test data, which quietly leaks the test into training.",
  "Labelling by single words instead of meaning, which teaches the model the wrong shortcut.",
  "And trusting one accuracy number, without looking at which mistakes are hiding behind it."])
practice("Your detector gets 95% on the test\nset. You keep tweaking settings until\nit gets 100% on that same test set.\nIs 100% a fair score?",
 "No. You chose the settings using\nthe test set, so it's no longer\nhidden. Use fresh messages.",
 ["Your turn now.", "Your detector gets ninety-five percent on the test set. You keep changing settings until it gets a hundred percent on that same test set. Is a hundred percent a fair score?", "Pause the video, and think about it for a moment.",
  "No, it isn't. You used the test set to choose the settings, so it's no longer hidden from your decisions.", "To get a fair score now, you'd need fresh messages that you haven't looked at."], a_at=3)

# ---------------- Putting it together
add("section", ["Now let's put everything together into one complete program: your spam detector, from start to finish.",
 "It loads the data, splits it, trains, tests, and then answers any message that you type in."],
 ch="Putting it all together: the complete program", tag="Putting it all together", color="#ffd166", title="A Spam Detector, Start to Finish", sub="data, model, test, use")
add("flow", ["The program has four parts.",
 "Part one loads and splits the data.",
 "Part two counts the words, and trains the model.",
 "Part three tests it fairly, on the hidden messages.",
 "And part four is the finished tool: a check function, and a loop that answers whatever you type."],
 ch="The plan", head="The plan", steps=["1 Load and\nsplit", "2 Count and\ntrain", "3 Test", "4 Use"], note="One program, from a CSV file to a working tool", at=[1, 2, 3, 4, 4])
FULL1 = IMP + LOAD + SPLIT2 + ['more = pd.read_csv("more.csv")', "tr = pd.concat([tr, more])"]
FULL2 = VEC + MODEL
FULL3 = ["from sklearn.metrics import confusion_matrix"] + TEST + ["print((pred == te.label).mean())", "print(confusion_matrix(te.label, pred))"]
code("Parts 1 to 3", ["Parts one to three. We load the eighty messages, split them, and add the ten extra normal messages to the training set.",
 "Then we count the words, and train Naive Bayes.",
 "And we test once, on the twenty hidden messages. A hundred percent, with all ten ham and all ten spam correct."],
 FULL1 + FULL2 + FULL3, ["1.0", "[[10  0]", " [ 0 10]]"], [{"hl": list(range(0, 8))}, {"hl": list(range(8, 14))}, {"hl": list(range(14, 19)), "out": 3}],
 ch="Parts 1 to 3", pre=FILES, maxh=6.3, y=-0.65, csc=0.5)
LOOP = CHECK + ["while True:", '    msg = input("Message: ")', '    if msg == "":', "        break", "    print(check(msg))"]
code("Part 4: use it", ["Part four. The check function from Lesson 5, and a loop that keeps asking for messages until you press enter on an empty line.",
 "Let's type two messages. Claim your free reward, click now. That's spam, and the model is a hundred percent sure.",
 "Are you free to study on Sunday? That's ham, at ninety-one percent, even though it uses the word free.",
 "And an empty line ends the program. That's your first complete AI project, and it fits on one screen."],
 LOOP, ["Message: Claim your free reward, click now", "spam (100% sure)", "Message: Are you free to study on Sunday?", "ham (91% sure)", "Message: "],
 [{"hl": list(range(0, 10))}, {"out": 2}, {"out": 4}, {"out": 5}], ch="Part 4: use it",
 pre=FILES + FULL1 + FULL2, stdin=["Claim your free reward, click now", "Are you free to study on Sunday?", ""], maxh=6.3, y=-0.65)
add("table", ["Let's collect the whole unit in one table.",
 "The goal: one message in, spam or ham out, with how sure the model is.",
 "The data: eighty labelled messages, balanced, plus ten extra normal ones, split into training and test sets.",
 "The model: word counts and Naive Bayes, trained in three lines.",
 "And the test and use steps: ninety percent at first, a hundred percent after better data, and a tool that answers any message you type."],
 ch="The unit in one table", head="The unit in one table", cols=["Step", "What we did"], widths=[2.6, 9.6],
 rows=[["Goal", "Message in: spam or ham, and how sure"], ["Data", "80 labelled + 10 extra, train and test split"], ["Model", "CountVectorizer + MultinomialNB"], ["Test and use", "90%, then 100%; a check() tool"]])
add("outro", ["That's Unit 1 of AI Projects for Beginners. You've planned, built, tested and improved your first AI project: a working spam detector.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next time, you'll build an AI that reads handwritten digits, and you'll test it on numbers that you draw yourself."], next="Unit 2: A Handwritten Digit Reader")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
