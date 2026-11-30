META = dict(
 slug="intro_ai_u4", course="Intro to AI", unit_no=4, unit="Machine Learning",
 title="Machine Learning Explained for Beginners: How Computers Learn from Data | Intro to AI Unit 4",
 summary="Learn how a computer can learn from examples instead of following hand-written rules. See what data, features, labels and models are, the three types of machine learning (supervised, unsupervised and reinforcement), how two simple models make predictions, why we split data into training and test sets, what overfitting is, and how to measure whether a model is any good. Every lesson is followed by a step-by-step worked example with tips and a practice question, and the video ends with one longer example that builds a model to predict apartment rent. No coding or advanced math needed.",
 prev="Intro to AI, Unit 3: Knowledge, Logic and Uncertainty", next="Intro to AI, Unit 5: Neural Networks",
 tags="machine learning explained, machine learning for beginners, supervised learning, unsupervised learning, reinforcement learning, overfitting, training and test data, intro to AI, artificial intelligence for beginners",
 hashtags="#AI #MachineLearning #ArtificialIntelligence",
 thumb=("INTRO TO AI  ·  UNIT 4", "MACHINE", "LEARNING", "how computers learn from data"),
)
S = []
def add(kind, say, ch=None, **k): S.append(dict(kind=kind, say=say, ch=ch, **k))
def section(n, title, sub, say, ch): add("section", say, ch=ch, tag=f"Lesson {n}", title=title, sub=sub)
def worked(n, title, text, sub, say): add("big", say, ch=f"Worked example: {title}", head=f"Worked example {n}: {title}", text=text, sub=sub, sc=0.8)
def tips(items, say): add("bullets", say, ch="Result and tips", head="Result and tips", items=items)
def mistakes(items, say): add("bullets", say, ch="Common mistakes", head="Common mistakes to avoid", items=items)
def practice(q, a, say, **k): add("practice", say, ch="Your turn", q=q, a=a, **k)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Intro to AI, Unit 4: Machine Learning.",
 "In Unit 3, people wrote the rules. In this unit, the computer finds the rules by itself, from examples.",
 "First, you'll learn what it means for a machine to learn, and the words data, features, labels and model.",
 "Then you'll meet the three types of machine learning.",
 "You'll see how two simple models actually make a prediction.",
 "You'll learn why we test a model on data it has never seen, and what overfitting is.",
 "And you'll learn how to measure whether a model is any good.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course="Intro to AI", unit="Unit 4: Machine Learning",
 topics=["1  Learning from examples", "2  Three types of machine learning", "3  How a model makes predictions", "4  Training, testing and overfitting", "5  Measuring a model"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Learning from Examples", "data, features, labels and models",
 ["Lesson 1. Learning from examples.", "Machine learning is a way of building programs by showing the computer examples, instead of telling it the rules."], "Lesson 1: Learning from examples")
add("compare", ["Compare the two ways of building a program.",
 "In traditional programming, a person writes the rules.",
 "The computer applies those rules to the data.",
 "And out comes the answer.",
 "In machine learning, a person collects examples: data, together with the right answers.",
 "A learning algorithm studies the examples.",
 "And out comes the rules, packaged as something we call a model."],
 ch="Rules or examples", head="Two ways to build a program",
 left=dict(title="Traditional programming", items=["A person writes the rules", "The computer applies them to data", "Output: answers"]),
 right=dict(title="Machine learning", items=["A person collects examples with answers", "An algorithm studies the examples", "Output: the rules (a model)"]))
add("bullets", ["Why bother? Because some rules are almost impossible to write down.",
 "Try to write rules that recognise a cat in a photo. Pointed ears? Some cats have folded ears. Whiskers? They may be hidden.",
 "But it is easy to collect ten thousand photos labelled cat or not cat.",
 "Machine learning turns those examples into a working cat detector.",
 "So we use machine learning when examples are easy to get, and rules are hard to write."],
 ch="Why machine learning", head="When rules are too hard to write",
 items=["Recognising a cat: no simple rule covers every cat", "But labelled photos are easy to collect", "Learning turns examples into a working detector", "Use it when examples are easy and rules are hard"])
add("table", ["Machine learning has four key words. Let's use the example of predicting house prices.",
 "Data is the collection of examples: say, five thousand houses that were sold.",
 "Features are the things we know about each example: its size, its number of rooms, its age.",
 "The label is the answer we want to predict: the price.",
 "And the model is what the computer builds: something that takes the features of a new house, and gives back a predicted price."],
 ch="Four key words", head="Four key words", cols=["Word", "Meaning", "House price example"], widths=[2.4, 5.0, 4.8], last_hl=False,
 rows=[["Data", "The collection of examples", "5,000 houses that were sold"], ["Features", "What we know about each example", "Size, rooms, age"], ["Label", "The answer we want to predict", "The price"], ["Model", "Turns features into a prediction", "Features in, price out"]])
add("flow", ["Every machine learning project has two phases.",
 "First, training. The algorithm looks at many examples, and adjusts the model until its predictions are close to the true labels.",
 "Then, prediction. We give the finished model a new example it has never seen, and it gives us its best guess.",
 "Training is slow, and may take hours or weeks. Prediction is fast, usually a fraction of a second.",
 "When you unlock a phone with your face, you are using prediction. The training happened long before, in a data centre."],
 ch="Training and prediction", head="Two phases: training, then prediction", steps=["Examples\nfeatures + labels", "Training\nadjust the model", "Model", "Prediction\non a new example"], note="Training is slow and happens once. Prediction is fast and happens every time.")
add("bullets", ["Here is the most important fact about machine learning: the model can only be as good as its data.",
 "With too little data, the model has not seen enough cases.",
 "With wrong labels, it learns the wrong lessons.",
 "And with data that leaves out some groups or situations, it will do badly on exactly those.",
 "Engineers have a blunt saying for this: garbage in, garbage out."],
 ch="Data quality", head="A model is only as good as its data",
 items=["Too little data: not enough cases seen", "Wrong labels: wrong lessons learned", "Missing groups or situations: poor results on those", "Garbage in, garbage out"])
worked(1, "find the features and the label", "An airline wants to predict\nwhether a flight will be late", "It has records of 50,000 past flights: airline, departure time, weather,\nairport, day of the week, and whether each flight was late.",
 ["Let's work through an example. An airline wants to predict whether a flight will be late.",
  "It has records of fifty thousand past flights. Each record has the airline, the departure time, the weather, the airport, the day of the week, and whether the flight was late."])
add("table", ["We match the problem to the four key words.",
 "The data is the fifty thousand past flights.",
 "The label is the thing we want to predict: late, or on time.",
 "The features are everything else that is known before take-off: departure time, weather, airport, day of the week.",
 "And the model will take the features of tomorrow's flight, and predict late or on time."],
 ch="Step by step", head="Step by step: match the four key words", cols=["Key word", "In the flight problem"], widths=[2.8, 9.4],
 rows=[["Data", "50,000 past flights"], ["Label", "Late or on time"], ["Features", "Departure time, weather, airport, day of the week"], ["Model", "Features of a new flight in, 'late' or 'on time' out"]])
tips(["Result: 4 features, 1 label, 50,000 examples", "Tip: the label is the thing you wish you knew in advance", "Tip: a feature must be known before the prediction is made"],
 ["The result: four features, one label, and fifty thousand examples.",
  "A tip. The label is the thing you wish you knew in advance.",
  "Another tip. A feature must be something you know before you make the prediction. The landing time is not a feature. It gives the answer away."])
mistakes(["Using a feature that secretly contains the answer", "Thinking the model understands flights: it only finds patterns", "Expecting good predictions from a handful of examples"],
 ["Three mistakes to avoid.", "First, using a feature that secretly contains the answer. The model will look brilliant in the lab, and fail in real use.",
  "Second, thinking the model understands flights. It only finds patterns in numbers.",
  "Third, expecting good predictions from a handful of examples."])
practice("A streaming app wants to predict whether you will finish a film.\nName the label and two possible features.",
 "Label: finished or not finished.\nFeatures: film length, genre, time of day, films you finished before.",
 ["Your turn.", "A streaming app wants to predict whether you will finish a film. Name the label, and two possible features.", "Pause and think.",
  "The label is finished or not finished.", "Features could be the film's length, its genre, the time of day, and the films you finished before."], a_at=3)

# ---------------- Lesson 2
section(2, "Three Types of Machine Learning", "supervised, unsupervised and reinforcement",
 ["Lesson 2. Three types of machine learning.", "They differ in one thing: what kind of feedback the learner gets."], "Lesson 2: Three types of machine learning")
add("bullets", ["The first type is supervised learning. It is the most common.",
 "Every training example comes with the right answer, the label. It is like studying with an answer key.",
 "If the label is a category, like spam or not spam, the task is called classification.",
 "If the label is a number, like a price or a temperature, the task is called regression.",
 "Spam filters, medical image checks and price predictions are all supervised learning."],
 ch="Supervised learning", head="1. Supervised learning: examples with answers",
 items=["Every example has a label: like an answer key", "Classification: the label is a category (spam / not spam)", "Regression: the label is a number (a price)", "Used for spam filters, medical images, price prediction"])
add("bullets", ["The second type is unsupervised learning. Here there are no labels at all.",
 "The algorithm is given raw data, and asked to find structure in it by itself.",
 "The most common task is clustering: putting similar items into groups.",
 "A shop might cluster its customers and discover bargain hunters, weekend shoppers, and big spenders, without anyone defining those groups in advance.",
 "It is also used to spot unusual items, such as a strange payment on a bank card."],
 ch="Unsupervised learning", head="2. Unsupervised learning: find structure, no answers",
 items=["No labels: only raw data", "Clustering: put similar items into groups", "Example: discovering types of customers", "Also: spotting unusual items, like a strange payment"])
add("bullets", ["The third type is reinforcement learning. It learns by trial and error.",
 "A learner, called an agent, takes actions in an environment.",
 "After its actions, it receives a reward or a penalty. Nobody tells it the right move. It only finds out how well things went.",
 "Over many attempts, it learns which actions lead to the most reward.",
 "This is how AlphaGo learned to play Go, and how robots learn to walk."],
 ch="Reinforcement learning", head="3. Reinforcement learning: trial, error and reward",
 items=["An agent takes actions in an environment", "It receives rewards or penalties, not answers", "Over many tries it learns what earns the most reward", "Used for game playing and robot control"])
add("table", ["Here are the three types side by side.",
 "Supervised learning gets labelled examples, and learns to predict the label.",
 "Unsupervised learning gets unlabelled data, and finds groups or patterns.",
 "Reinforcement learning gets rewards, and learns what to do.",
 "A quick way to remember: a teacher with an answer key, an explorer with no map, and a player learning a game."],
 ch="The three types compared", head="The three types side by side", cols=["Type", "What it gets", "What it learns", "Like..."], widths=[2.8, 3.2, 3.2, 3.0], last_hl=False,
 rows=[["Supervised", "Labelled examples", "To predict the label", "An answer key"], ["Unsupervised", "Unlabelled data", "Groups and patterns", "An explorer, no map"], ["Reinforcement", "Rewards", "What to do", "Learning a game"]])
add("bullets", ["Modern systems often mix the types.",
 "A large language model first learns from huge amounts of plain text, by predicting the next word. The text itself supplies the answers, so this is called self-supervised learning.",
 "Then it is refined with labelled examples, which is supervised learning.",
 "And then with human ratings of its answers, which works like reinforcement learning.",
 "You'll see this in detail in Unit 6."],
 ch="Mixing the types", head="Real systems mix the types",
 items=["Self-supervised: predict the next word from plain text", "Then supervised: refine with labelled examples", "Then reinforcement-style: learn from human ratings", "More on this in Unit 6"])
worked(2, "which type is it?", "Four projects. Which type of learning does each need?", "(a) Predict tomorrow's temperature     (b) Group news articles by topic\n(c) Teach a robot arm to stack blocks     (d) Detect tumours in labelled scans",
 ["Let's work through an example. Here are four projects. Which type of learning does each one need?",
  "Predict tomorrow's temperature. Group news articles by topic. Teach a robot arm to stack blocks. And detect tumours in labelled scans."])
add("table", ["For each one we ask: what feedback is available?",
 "Tomorrow's temperature. We have past days with known temperatures, so there are labels, and the label is a number. Supervised learning, regression.",
 "Grouping news articles. Nobody has labelled the topics. Unsupervised learning, clustering.",
 "The robot arm. It tries, and gets a reward when the blocks stay up. Reinforcement learning.",
 "Tumours in labelled scans. There are labels, and the label is a category. Supervised learning, classification."],
 ch="Step by step", head="Step by step: what feedback is available?", cols=["Project", "Feedback", "Type"], widths=[4.2, 3.8, 4.2],
 rows=[["Tomorrow's temperature", "Labels: a number", "Supervised: regression"], ["Group news by topic", "No labels", "Unsupervised: clustering"], ["Robot stacks blocks", "Reward when it works", "Reinforcement"], ["Tumours in labelled scans", "Labels: a category", "Supervised: classification"]])
tips(["Result: regression, clustering, reinforcement, classification", "Tip: first ask 'Do I have the right answers?'", "Tip: number label means regression; category label means classification"],
 ["The result: regression, clustering, reinforcement, and classification.",
  "A tip. Always ask first: do I have the right answers for my examples? If yes, it is supervised.",
  "Another tip. A number label means regression. A category label means classification."])
mistakes(["Calling every prediction task 'classification'", "Thinking unsupervised learning needs no people at all", "Using reinforcement learning when labelled examples exist"],
 ["Three mistakes to avoid.", "First, calling every prediction task classification. Predicting a number is regression.",
  "Second, thinking unsupervised learning needs no people. Someone still has to decide what the groups mean.",
  "Third, reaching for reinforcement learning when labelled examples exist. Supervised learning is usually simpler and faster."])
practice("A bank has 1 million card payments, each marked 'fraud' or 'genuine'.\nIt wants to flag new fraud. Which type of learning?",
 "Supervised learning (classification):\nthe examples have labels, and the label is a category.",
 ["Your turn.", "A bank has one million card payments, each marked fraud or genuine. It wants to flag new fraud. Which type of learning is this?",
  "Pause and decide.", "It is supervised learning, because the examples have labels.", "And it is classification, because the label is a category."], a_at=3)

# ---------------- Lesson 3
section(3, "How a Model Makes Predictions", "two simple models you can run by hand",
 ["Lesson 3. How a model makes predictions.", "The word model can sound mysterious. So let's look inside two of the simplest ones."], "Lesson 3: How a model makes predictions")
add("bullets", ["The first model is a straight line. It is called linear regression.",
 "Suppose we record how many hours students studied, and their test scores.",
 "The scores rise steadily with the hours. So we describe the pattern with a line: score equals a starting value, plus an amount for every hour.",
 "For example: score equals fifty, plus five times the hours.",
 "The two numbers, fifty and five, are called the parameters of the model. Training means finding the parameters that fit the data best."],
 ch="Model 1: a straight line", head="Model 1: a straight line (linear regression)",
 items=["Data: hours studied and test scores", "Pattern: score = start value + amount per hour", "Example: score = 50 + 5 × hours", "50 and 5 are the parameters; training finds them"])
add("table", ["How does training find the best line? By measuring error.",
 "For each example, the model makes a prediction. The error is the gap between the prediction and the true answer.",
 "Take the line: score equals fifty plus five times hours. For a student who studied two hours, it predicts sixty. The true score was sixty-two. The error is two.",
 "For four hours, it predicts seventy. The true score was sixty-nine. The error is one.",
 "The algorithm tries different parameters, and keeps the ones with the smallest total error. That, in one sentence, is how machines learn."],
 ch="Error: how training works", head="Training means making the error small", cols=["Hours", "Prediction: 50 + 5 × hours", "True score", "Error"], widths=[2.0, 5.0, 2.6, 2.4],
 rows=[["2", "60", "62", "2"], ["4", "70", "69", "1"], ["6", "80", "83", "3"], ["Average error", "", "", "2"]])
NN = dict(nodes={"a1": [-3.0, 1.2], "a2": [-1.8, 0.4], "a3": [-3.4, -0.4], "a4": [-2.0, 1.8], "o1": [2.5, 0.8], "o2": [3.4, -0.6], "o3": [1.8, -1.2], "o4": [3.2, 1.6], "q": [-0.4, 0.0]},
          edges=[["q", "a2"], ["q", "a4"], ["q", "o3"]],
          labels={"a1": "A", "a2": "A", "a3": "A", "a4": "A", "o1": "O", "o2": "O", "o3": "O", "o4": "O", "q": "?"}, hide=["q"], nsc=0.9)
add("graph", ["The second model is even simpler. It is called nearest neighbours, and it classifies things.",
 "Each circle is a fruit, placed by its colour and its weight. A is for apple, and O is for orange. Similar fruits sit close together.",
 "A new fruit arrives. We do not know what it is. We find the three known fruits closest to it.",
 "Two of them are apples, and one is an orange. The neighbours vote.",
 "Apple wins, two votes to one. So the model predicts: apple."],
 ch="Model 2: nearest neighbours", head="Model 2: nearest neighbours", **NN,
 steps=[None, {"note": "Each fruit is placed by colour (left to right) and weight (bottom to top)"}, {"show": ["q"], "hl": ["q"], "note": "A new fruit: find its 3 nearest neighbours"},
        {"done": ["a2", "a4"], "hl": ["o3"], "edges": [["q", "a2"], ["q", "a4"], ["q", "o3"]], "ecol": "#94a3b8", "note": "The neighbours: 2 apples, 1 orange"}, {"done": ["q"], "labels": {"q": "A"}, "note": "Apple wins the vote, 2 to 1"}])
add("compare", ["These two models show two different styles of learning.",
 "The line boils the data down to a few numbers.",
 "After training, the data can be thrown away.",
 "Predictions are instant: just plug into the formula.",
 "Nearest neighbours keeps all the data.",
 "It needs no training at all.",
 "But every prediction means comparing with the stored examples, which gets slow when there are millions."],
 ch="Two styles of model", head="Two styles of model",
 left=dict(title="The line", items=["Boils data down to a few parameters", "The data can then be thrown away", "Predictions are instant"]),
 right=dict(title="Nearest neighbours", items=["Keeps all the examples", "Needs no training", "Predictions get slow with lots of data"]))
add("bullets", ["Real models follow the same idea, with more parameters.",
 "The line had two parameters.",
 "A model that predicts house prices from twenty features has about twenty-one.",
 "A neural network that recognises photos has millions.",
 "And the largest language models have hundreds of billions. But training still means the same thing: adjust the parameters to make the error small."],
 ch="From 2 parameters to billions", head="From 2 parameters to billions",
 items=["Our line: 2 parameters", "House prices from 20 features: about 21", "A photo recogniser: millions", "Large language models: hundreds of billions", "Training is always: adjust parameters to shrink the error"])
worked(3, "predict with a line", "A model for ice cream sales:\nsales = 20 + 6 × temperature", "Sales are in cones per day; temperature is in °C.\nPredict the sales at 15° and at 30°. What does the 6 mean?",
 ["Let's work through an example. A trained model for ice cream sales says: sales equals twenty, plus six times the temperature.",
  "Predict the sales at fifteen degrees, and at thirty degrees. And what does the six mean?"])
add("table", ["We plug each temperature into the formula.",
 "At fifteen degrees: six times fifteen is ninety. Plus twenty is one hundred and ten cones.",
 "At thirty degrees: six times thirty is one hundred and eighty. Plus twenty is two hundred cones.",
 "The six is the amount added for each extra degree. One degree warmer means six more cones.",
 "And the twenty is the starting value: the sales the model expects at zero degrees."],
 ch="Step by step", head="Step by step: plug into the formula", cols=["Temperature", "20 + 6 × temperature", "Predicted sales"], widths=[3.2, 5.2, 3.8],
 rows=[["15 °C", "20 + 90", "110 cones"], ["30 °C", "20 + 180", "200 cones"], ["Meaning of 6", "extra cones per extra degree", "+6 per °C"], ["Meaning of 20", "sales at 0 °C", "20 cones"]])
tips(["Result: 110 cones at 15 °C, 200 cones at 30 °C", "Tip: each parameter has a meaning you can say in words", "Tip: only trust the line inside the range of the training data"],
 ["The result: one hundred and ten cones at fifteen degrees, and two hundred at thirty.",
  "A tip. Each parameter has a meaning you can say in words. If you cannot explain a parameter, be careful with the model.",
  "Another tip. Only trust the line inside the range of the data it was trained on. At minus ten degrees, this formula predicts minus forty cones, which is nonsense."])
mistakes(["Using the model far outside its training range", "Thinking the line proves heat causes sales", "Expecting zero error: real data is noisy"],
 ["Three mistakes to avoid.", "First, using the model far outside its training range.",
  "Second, thinking the line proves that heat causes sales. A model shows a pattern. It does not prove a cause.",
  "Third, expecting zero error. Real data is noisy, and a good model is close, not perfect."])
practice("5 nearest neighbours of a new email:\n3 are spam, 2 are not spam. What does the model predict?",
 "Spam. The neighbours vote 3 to 2.",
 ["Your turn.", "A nearest neighbours model looks at the five nearest neighbours of a new email. Three are spam, and two are not. What does it predict?",
  "Pause and decide.", "The neighbours vote three to two.", "So the model predicts spam."], a_at=3)

# ---------------- Lesson 4
section(4, "Training, Testing and Overfitting", "does the model work on new data?",
 ["Lesson 4. Training, testing and overfitting.", "A model that does well on its training examples has not proved anything yet. What matters is how it does on new ones."], "Lesson 4: Training, testing and overfitting")
add("bullets", ["Think of a student preparing for an exam with a book of practice questions.",
 "One student understands the ideas. A different student simply memorises the answers to every practice question.",
 "On the practice questions, both score one hundred percent.",
 "On the real exam, with new questions, the memoriser fails.",
 "A model can do exactly the same thing. It can memorise its training data, instead of learning the pattern."],
 ch="Memorising is not learning", head="Memorising is not learning",
 items=["Student A understands the ideas", "Student B memorises the practice answers", "Both score 100% on the practice questions", "Only A passes the real exam, with new questions"])
add("flow", ["So we never judge a model on the data it trained on. We split the data in two.",
 "Most of it, often eighty percent, becomes the training set. The model learns from this.",
 "The rest, about twenty percent, becomes the test set. It is locked away, and the model never sees it during training.",
 "At the end, we measure the model on the test set. That score tells us how it will do on new data.",
 "The test set is the real exam."],
 ch="Training set and test set", head="Split the data: training set and test set", steps=["All data\n100%", "Training set\n80%: learn from it", "Test set\n20%: locked away", "Final score\non the test set"], note="The test set is the real exam: the model must never see it while training")
add("table", ["A model can go wrong in two opposite ways.",
 "Underfitting means the model is too simple. It misses the pattern, and does badly on both training and test data.",
 "Overfitting means the model is too complex. It memorises the training data, including its noise and accidents. It scores very well in training, and badly on the test.",
 "In between is a good fit: it does well on both.",
 "The warning sign of overfitting is a big gap between the training score and the test score."],
 ch="Underfitting and overfitting", head="Underfitting, good fit, overfitting", cols=["", "Training score", "Test score", "What happened"], widths=[2.8, 2.8, 2.6, 4.0], last_hl=False,
 rows=[["Underfitting", "low", "low", "Too simple: missed the pattern"], ["Good fit", "high", "high", "Learned the pattern"], ["Overfitting", "very high", "low", "Memorised the training data"]])
add("bullets", ["How do we fight overfitting? There are three main tools.",
 "More data. The more examples the model sees, the harder they are to memorise, and the clearer the true pattern becomes.",
 "A simpler model. Fewer parameters leave less room for memorising.",
 "And stopping early. We watch the score on held-out data during training, and stop when it stops improving.",
 "All three push the model to learn the pattern, not the examples."],
 ch="Fighting overfitting", head="Three ways to fight overfitting",
 items=["More data: harder to memorise, clearer pattern", "A simpler model: less room to memorise", "Stop early: when held-out scores stop improving"])
worked(4, "choose the best model", "Three models were trained to recognise handwritten digits.\nWhich one should we use?", "Model A: training 70%, test 68%      Model B: training 93%, test 91%\nModel C: training 100%, test 74%",
 ["Let's work through an example. Three models were trained to recognise handwritten digits. Which one should we use?",
  "Model A scores seventy percent in training and sixty-eight on the test. Model B scores ninety-three and ninety-one. Model C scores one hundred in training, and seventy-four on the test."])
add("table", ["For each model we look at the test score, and at the gap.",
 "Model A. Both scores are low, and the gap is small. It is underfitting.",
 "Model B. Both scores are high, and the gap is only two points. A good fit.",
 "Model C. A perfect training score, but a gap of twenty-six points. It has memorised the training data. It is overfitting.",
 "We choose by the test score. Model B wins with ninety-one percent."],
 ch="Step by step", head="Step by step: compare test scores and gaps", cols=["Model", "Training", "Test", "Gap", "Verdict"], widths=[2.0, 2.4, 2.0, 2.0, 3.8],
 rows=[["A", "70%", "68%", "2", "Underfitting"], ["B", "93%", "91%", "2", "Good fit: choose this"], ["C", "100%", "74%", "26", "Overfitting"]])
tips(["Result: Model B, with 91% on the test set", "Tip: judge by the test score, never the training score", "Tip: a big gap between the two means overfitting"],
 ["The result: Model B, with ninety-one percent on the test set.",
  "A tip. Always judge by the test score, never by the training score.",
  "Another tip. A big gap between training and test means overfitting."])
mistakes(["Being impressed by 100% on the training data", "Testing on examples the model has already seen", "Tuning the model again and again on the same test set"],
 ["Three mistakes to avoid.", "First, being impressed by one hundred percent on the training data. It is often a bad sign.",
  "Second, testing on examples the model has already seen. That is like handing out the exam questions in advance.",
  "Third, tuning the model again and again on the same test set. Bit by bit, you end up fitting the test set too."])
practice("A model scores 99% on training data and 62% on test data.\nWhat is wrong, and name one fix.",
 "It is overfitting (a 37-point gap).\nFixes: more data, a simpler model, or stopping earlier.",
 ["Your turn.", "A model scores ninety-nine percent on its training data, and sixty-two percent on test data. What is wrong? And name one fix.",
  "Pause and think.", "It is overfitting. The gap is thirty-seven points.", "Fixes are more data, a simpler model, or stopping the training earlier."], a_at=3)

# ---------------- Lesson 5
section(5, "Measuring a Model", "accuracy, two kinds of error, and fairness",
 ["Lesson 5. Measuring a model.", "We need a number that says how good a model is. The obvious number is accuracy, but it can fool you."], "Lesson 5: Measuring a model")
add("bullets", ["Accuracy is the simplest measure. It is the share of predictions that were correct.",
 "If a model gets eighty-six out of one hundred test examples right, its accuracy is eighty-six percent.",
 "But here is a trap. Suppose one payment in a hundred is fraud.",
 "A lazy model that always says not fraud is right ninety-nine times in a hundred. Its accuracy is ninety-nine percent.",
 "And it is useless, because it never catches a single fraud. When one class is rare, accuracy alone tells you very little."],
 ch="Accuracy and its trap", head="Accuracy, and the trap inside it",
 items=["Accuracy = correct predictions ÷ all predictions", "86 right out of 100 gives 86%", "Trap: only 1 payment in 100 is fraud", "'Never fraud' scores 99% and catches nothing"])
add("table", ["So we look at the two kinds of mistake separately. Take a medical test for an illness.",
 "A false positive is a false alarm. The model says ill, but the person is healthy.",
 "A false negative is a miss. The model says healthy, but the person is ill.",
 "The two mistakes have very different costs. A false alarm means worry and another test. A miss can mean an illness goes untreated.",
 "Which mistake is worse depends on the job. So a good engineer always asks about both."],
 ch="Two kinds of mistake", head="Two kinds of mistake", cols=["Mistake", "Model says", "Truth", "Cost in a medical test"], widths=[3.2, 2.4, 2.2, 4.4], last_hl=False,
 rows=[["False positive (false alarm)", "ill", "healthy", "Worry, and another test"], ["False negative (a miss)", "healthy", "ill", "Illness goes untreated"]])
add("bullets", ["There is a third thing to measure: does the model work equally well for everyone?",
 "A model learns from its data. If the data mostly shows one group of people, the model will be less accurate for the others.",
 "Some early face recognition systems made far more mistakes on darker-skinned faces, because their training photos were mostly of lighter-skinned people.",
 "So we check accuracy separately for each group, not just overall.",
 "We return to fairness in Unit 8."],
 ch="Does it work for everyone?", head="Does it work equally well for everyone?",
 items=["A model reflects the data it learned from", "Groups missing from the data get worse results", "Example: early face recognition and skin tone", "Check accuracy for each group, not only overall"])
worked(5, "score a spam filter", "A spam filter is tested on 100 emails:\n40 are spam and 60 are normal.", "It catches 32 of the spam emails, and wrongly flags 6 normal ones.\nWhat is its accuracy? How many of each mistake?",
 ["Let's work through an example. A spam filter is tested on one hundred emails. Forty are spam, and sixty are normal.",
  "It catches thirty-two of the spam emails, and it wrongly flags six normal ones. What is its accuracy? And how many of each kind of mistake does it make?"])
add("table", ["We fill in a small table of the four possible outcomes.",
 "Of the forty spam emails, it caught thirty-two. So it missed eight. Those eight are false negatives.",
 "Of the sixty normal emails, it wrongly flagged six. Those are false positives. The other fifty-four were handled correctly.",
 "Correct predictions: thirty-two plus fifty-four is eighty-six. Out of one hundred, the accuracy is eighty-six percent.",
 "And we know more than that. Six good emails went to the spam folder, and eight spam emails reached the inbox."],
 ch="Step by step", head="Step by step: count the four outcomes", cols=["", "Model says spam", "Model says normal", "Total"], widths=[3.6, 3.2, 3.4, 2.0],
 rows=[["Really spam", "32  (correct)", "8  (missed)", "40"], ["Really normal", "6  (false alarms)", "54  (correct)", "60"], ["Accuracy", "(32 + 54) ÷ 100", "= 86%", ""]])
tips(["Result: 86% accuracy, 6 false alarms, 8 misses", "For email, a false alarm is worse: you may lose a real message", "Tip: always report both kinds of mistake, not just accuracy"],
 ["The result: eighty-six percent accuracy, with six false alarms and eight misses.",
  "For email, a false alarm is the worse mistake. You might lose a real message. So spam filters are tuned to make very few of them, even if a little more spam gets through.",
  "The tip. Always report both kinds of mistake, not just accuracy."])
mistakes(["Trusting accuracy when one class is rare", "Treating the two kinds of mistake as equally bad", "Measuring only the overall score, not each group"],
 ["Three mistakes to avoid.", "First, trusting accuracy when one class is rare.",
  "Second, treating the two kinds of mistake as equally bad. They rarely are.",
  "Third, measuring only the overall score, and never checking each group."])
practice("A smoke detector is being designed. Which mistake is worse:\na false positive or a false negative? Why?",
 "A false negative: missing a real fire is far worse than a false alarm.\nSo the detector is tuned to be sensitive.",
 ["Your turn.", "A smoke detector is being designed. Which mistake is worse: a false positive, or a false negative? And why?",
  "Pause and think.", "A false negative. Missing a real fire is far worse than a false alarm.", "So smoke detectors are tuned to be sensitive, even if the toast sometimes sets them off."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 4 together with one bigger example.", "We'll build a small model that predicts apartment rent, going through every stage of a machine learning project."],
 ch="Putting Unit 4 together: predicting apartment rent", tag="Putting Unit 4 together", color="#ffd166", title="Predicting Apartment Rent", sub="one realistic problem, every idea from this unit")
add("table", ["Step one. Describe the problem with the four key words, from Lesson 1.",
 "The data is eight apartments in one neighbourhood, with their size and their monthly rent.",
 "The feature is the size, in square metres.",
 "The label is the rent, in dollars. It is a number, and we have the right answers.",
 "So, from Lesson 2, this is supervised learning, and the task is regression."],
 ch="Step 1: describe the problem", head="Step 1: describe the problem", cols=["Key word", "In the rent problem"], widths=[2.8, 9.4],
 rows=[["Data", "8 apartments in one neighbourhood"], ["Feature", "Size in square metres"], ["Label", "Monthly rent in dollars"], ["Type", "Supervised learning: regression"]])
add("table", ["Step two. Split the data, as in Lesson 4.",
 "Six apartments go into the training set.",
 "Two apartments are locked away as the test set.",
 "Look at the training data. Each extra ten square metres adds roughly one hundred dollars. That steady rise suggests a straight line."],
 ch="Step 2: split the data", head="Step 2: 6 apartments to train, 2 to test", cols=["Set", "Size (m²)", "Rent ($)"], widths=[3.4, 4.6, 4.2], last_hl=False,
 rows=[["Training", "30,  40,  50,  60,  70,  80", "510,  590,  710,  790,  910,  990"], ["Test (locked away)", "45,  90", "665,  1,075"]])
add("table", ["Step three. Train the model, as in Lesson 3. The algorithm tries different lines, and keeps the one with the smallest error. It finds: rent equals two hundred, plus ten times the size.",
 "Let's check it on the training data. For thirty square metres it predicts five hundred. The true rent is five hundred and ten. The error is ten.",
 "For forty, it predicts six hundred. The true rent is five hundred and ninety. The error is ten again.",
 "In fact the error is ten dollars on every training example. So the average training error is ten dollars."],
 ch="Step 3: train the model", head="Step 3: the trained model:   rent = 200 + 10 × size", cols=["Size", "Prediction", "True rent", "Error"], widths=[2.4, 3.6, 3.2, 2.4],
 rows=[["30", "500", "510", "10"], ["40", "600", "590", "10"], ["50", "700", "710", "10"], ["60 to 80", "800,  900,  1,000", "790,  910,  990", "10 each"], ["Average training error", "", "", "$10"]])
add("table", ["Step four. Test the model on the two apartments it has never seen.",
 "For forty-five square metres, it predicts six hundred and fifty. The true rent is six hundred and sixty-five. The error is fifteen.",
 "For ninety square metres, it predicts eleven hundred. The true rent is one thousand and seventy-five. The error is twenty-five.",
 "The average test error is twenty dollars. That is a little more than in training, which is normal.",
 "The gap is small, so the model is not overfitting. On rents of several hundred dollars, an error of twenty is a good result."],
 ch="Step 4: test the model", head="Step 4: test on apartments it has never seen", cols=["Size", "Prediction", "True rent", "Error"], widths=[2.4, 3.6, 3.2, 2.4],
 rows=[["45", "650", "665", "15"], ["90", "1,100", "1,075", "25"], ["Average test error", "", "", "$20"], ["Training error was", "", "", "$10"]])
add("bullets", ["Step five. Use the model, and know its limits.",
 "A new apartment of fifty-five square metres comes on the market. The model predicts two hundred, plus five hundred and fifty: seven hundred and fifty dollars.",
 "But the model knows only size. It ignores the floor, the view, and the condition.",
 "It learned from one neighbourhood, so it will be wrong in another city.",
 "And it saw apartments from thirty to ninety square metres. For a three hundred square metre villa, do not trust it."],
 ch="Step 5: use it, and know its limits", head="Step 5: use the model, and know its limits",
 items=["55 m²:  200 + 10 × 55 = $750", "It knows only size: not floor, view or condition", "It learned one neighbourhood: wrong for another city", "Trained on 30 to 90 m²: do not trust it for a 300 m² villa"])
add("flow", ["Those five steps are the life cycle of every machine learning project.",
 "Define the problem and collect the data.",
 "Split it into training and test sets.",
 "Train a model.",
 "Test it on unseen data.",
 "And then use it with care, watching for the day the world changes and it needs retraining."],
 ch="The machine learning life cycle", head="The machine learning life cycle", steps=["Define\nand collect data", "Split\ntrain / test", "Train", "Test", "Use\nand monitor"], wrap=12)
add("table", ["Here are the key terms from this unit.",
 "Features are the inputs. The label is the answer to predict.",
 "A model turns features into a prediction, and its parameters are the numbers that training adjusts.",
 "Supervised learning uses labelled examples. Unsupervised learning finds patterns without labels. Reinforcement learning learns from rewards.",
 "Overfitting means memorising the training data.",
 "And the test set is the unseen data that gives the honest score."],
 ch="Key terms from Unit 4", head="Key terms from Unit 4", cols=["Term", "Meaning"], widths=[3.8, 8.4],
 rows=[["Features / label", "The inputs / the answer to predict"], ["Model / parameters", "Features in, prediction out / the numbers training adjusts"], ["The three types", "Learn from labels / find patterns / learn from rewards"],
       ["Overfitting", "Memorising the training data instead of the pattern"], ["Test set", "Unseen data that gives the honest score"]])
add("bullets", ["Here is Unit 4 in four lines.",
 "Machine learning builds a model from examples, instead of hand-written rules.",
 "There are three types: supervised, unsupervised and reinforcement.",
 "Training adjusts a model's parameters to make its error small.",
 "And a model is judged only on data it has never seen."],
 ch="Unit 4 in four lines", head="Unit 4 in four lines",
 items=["Models are built from examples, not hand-written rules", "Three types: supervised, unsupervised, reinforcement", "Training adjusts parameters to shrink the error", "Judge a model only on data it has never seen"])
practice("Use the rent model:  rent = 200 + 10 × size.\nPredict the rent of a 65 m² apartment. Should you trust it?",
 "200 + 10 × 65 = $850.   Yes: 65 m² is inside the 30 to 90 m² training range.",
 ["One last question for you.", "Use the rent model: rent equals two hundred, plus ten times the size. Predict the rent of a sixty-five square metre apartment. And should you trust the answer?",
  "Pause and work it out.", "Two hundred, plus six hundred and fifty, is eight hundred and fifty dollars.", "And yes, you can trust it, because sixty-five square metres is inside the range the model was trained on."], a_at=3)
add("outro", ["That's Unit 4. You now know how a machine learns from data, and how to tell whether it learned well.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next up is Unit 5: neural networks."], next="Unit 5: Neural Networks")

# ---------------- extra slides
def ins(after_head, kind, say, ch, **k):
    i = next(j for j, x in enumerate(S) if x.get("head") == after_head)
    S.insert(i + 1, dict(kind=kind, say=say, ch=ch, **k))
ins("When rules are too hard to write", "bullets", ["You already use machine learning many times a day.",
 "Your email sorts spam with a model trained on billions of messages.",
 "Your phone's camera finds faces, and its keyboard predicts your next word.",
 "A map app predicts how long your journey will take, from the journeys of millions of other drivers.",
 "And video and music apps recommend what to play next, from what people like you enjoyed. None of these were written as rules. All of them were learned from data."],
 "Machine learning you already use", head="Machine learning you already use",
 items=["Spam filters: trained on billions of messages", "Phones: face detection and next-word prediction", "Maps: journey times learned from millions of trips", "Recommendations: learned from what similar people enjoyed"])
ins("Three ways to fight overfitting", "bullets", ["In practice, engineers often split the data into three parts, not two.",
 "The training set is for learning the parameters.",
 "A second part, the validation set, is for making choices along the way: which type of model to use, and when to stop training.",
 "And the test set stays locked away until the very end, and is used once.",
 "Think of it as homework, practice exams, and the final exam."],
 "The validation set", head="A third part: the validation set",
 items=["Training set: learn the parameters (homework)", "Validation set: make choices along the way (practice exams)", "Test set: used once at the end (the final exam)"])
ins("Two kinds of mistake", "bullets", ["The two kinds of mistake pull against each other.",
 "Most models give a probability, such as seventy percent likely to be ill. We choose a cut-off, called a threshold, above which the model says yes.",
 "Lower the threshold, and the model says yes more often. It misses fewer real cases, but raises more false alarms.",
 "Raise the threshold, and the false alarms fall, but the misses grow.",
 "There is no free choice. Someone has to decide which mistake matters more, and that is a human decision, not a mathematical one."],
 "The trade-off", head="The trade-off between the two mistakes",
 items=["The model gives a probability; we choose a threshold", "Lower threshold: fewer misses, more false alarms", "Higher threshold: fewer false alarms, more misses", "Which matters more is a human decision"])
