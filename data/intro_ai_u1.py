META = dict(
 slug="intro_ai_u1", course="Intro to AI", unit_no=1, unit="What Is AI?",
 title="What Is AI? Artificial Intelligence Explained for Beginners | Intro to AI Unit 1",
 summary="Start here if you are new to artificial intelligence. Learn what AI is and what it is not, the key moments in its history, the difference between narrow AI and general AI, where you already use AI every day, and the three parts inside every AI system: data, a model and a prediction. Every lesson is followed by a step-by-step worked example with tips and a practice question, and the video ends with one longer example that uses the whole unit. No coding or advanced math needed.",
 prev="This is the first video of the course", next="Intro to AI, Unit 2: Solving Problems with Search",
 tags="what is AI, artificial intelligence for beginners, intro to AI, AI explained, narrow AI vs general AI, history of AI, how AI works, machine learning basics",
 hashtags="#AI #ArtificialIntelligence #AIforBeginners",
 thumb=("INTRO TO AI  ·  UNIT 1", "WHAT IS", "AI?", "data → model → prediction"),
)
S = []
def add(kind, say, ch=None, **k): S.append(dict(kind=kind, say=say, ch=ch, **k))
def worked(n, title, text, sub, say):
    add("big", say, ch=f"Worked example: {title}", head=f"Worked example {n}: {title}", text=text, sub=sub, sc=0.8)
def tips(items, say): add("bullets", say, ch="Result and tips", head="Result and tips", items=items)
def practice(q, a, say, **k): add("practice", say, ch="Your turn", q=q, a=a, **k)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Intro to AI, Unit 1: What is AI?",
 "First, you'll learn what artificial intelligence really is, and what it is not.",
 "Then we'll walk through its history, from the nineteen fifties to today's chatbots.",
 "You'll learn the difference between narrow AI and general AI.",
 "You'll spot the AI you already use every day.",
 "And you'll learn the three parts inside every AI system: data, a model, and a prediction.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course="Intro to AI", unit="Unit 1: What Is AI?",
 topics=["1  What AI is, and what it is not", "2  A short history of AI", "3  Narrow AI, general AI and science fiction", "4  AI all around you", "5  How an AI system works"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
add("section", ["Lesson 1. What is artificial intelligence?", "People use the word AI for many different things, so let's make it precise."],
 ch="Lesson 1: What is artificial intelligence?", tag="Lesson 1", title="What Is Artificial Intelligence?", sub="and what it is not")
add("bullets", ["Here is a working definition. Artificial intelligence is when a machine does a task that normally needs human thinking.",
 "One such task is recognising things, like a face in a photo or a spoken word.",
 "Another is understanding language, like answering a question you typed.",
 "A third is making decisions, like choosing the next chess move or the fastest route home.",
 "And the fourth is learning, which means getting better at a task by seeing more examples."],
 ch="A working definition", head="AI: machines doing tasks that need thinking",
 items=["Recognising: a face, a voice, a handwritten word", "Understanding language: answering a question", "Deciding: the next chess move, the fastest route", "Learning: getting better with more examples"])
add("compare", ["So how is AI different from an ordinary computer program?",
 "In an ordinary program, a person writes every rule.",
 "The program follows the same steps every single time.",
 "A calculator is a good example. Two plus two is always handled by the same rule.",
 "An AI system is different. It finds patterns in data.",
 "That lets it handle new cases that nobody wrote a rule for.",
 "A spam filter is a good example, because new kinds of spam appear every day."],
 ch="Ordinary program or AI?", head="Ordinary program or AI?",
 left=dict(title="Ordinary program", items=["A person writes every rule", "Same steps every time", "Example: a calculator"]),
 right=dict(title="AI system", items=["Finds patterns in data", "Handles cases nobody wrote a rule for", "Example: a spam filter"]))
add("bullets", ["It also helps to know what AI is not.",
 "AI is not magic. Underneath, it is math and data, run by a computer.",
 "AI is not a human mind. It has no feelings, and it does not want anything.",
 "And AI is not always right. It can make mistakes, and it can sound very confident while doing it."],
 ch="What AI is not", head="What AI is not",
 items=["Not magic: it is math and data, run by a computer", "Not a human mind: no feelings, no wishes", "Not always right: it can be confidently wrong"])
worked(1, "is it AI?", "Which of these four things use AI?", "A calculator   ·   A photo app that finds faces\nA thermostat   ·   An email spam filter",
 ["Let's work through an example together. Here are four things: a calculator, a photo app that finds faces, a thermostat, and an email spam filter.",
  "Which of them use AI? Don't guess. We'll use a method."])
add("table", ["For each one, we ask two questions. Did a person write all the rules by hand? And does it learn from data?",
 "Start with the calculator. Its rules are fixed arithmetic, and it never learns anything. So it is not AI.",
 "Next, the face finder. Nobody can write a rule for every face in the world. It learned from many example photos. So it is AI.",
 "The thermostat follows one hand-written rule: turn on the heat when the room is too cold. No learning. Not AI.",
 "Last, the spam filter. It learned from emails that people marked as spam, and it keeps learning. So it is AI."],
 ch="Step by step", head="Step by step: ask two questions",
 cols=["Thing", "Rules written by hand?", "Learns from data?", "AI?"], widths=[2.8, 3.7, 3.9, 1.6],
 rows=[["Calculator", "Yes, fixed arithmetic", "No", "No"], ["Face finder", "No, too many faces", "Yes, from many photos", "Yes"],
       ["Thermostat", "Yes, one rule", "No", "No"], ["Spam filter", "Only partly", "Yes, from marked emails", "Yes"]])
tips(["Answer: the face finder and the spam filter", "Tip: \"automatic\" does not mean AI", "Tip: look for learning from examples"],
 ["So the answer is the face finder and the spam filter.",
  "Here's a tip. Automatic does not mean AI. A thermostat is automatic, but it only follows one rule.",
  "And a second tip. The clearest sign of modern AI is learning from examples."])
practice("A music app suggests new songs based on what you played before.\nIs that AI? Why?",
 "Yes. Nobody wrote a rule for your taste.\nThe app learned patterns from listening data.",
 ["Now it's your turn.", "A music app suggests new songs based on what you played before. Is that AI, and why?", "Pause the video and decide.",
  "The answer is yes.", "Nobody wrote a rule for your personal taste. The app learned patterns from listening data."])

# ---------------- Lesson 2
add("section", ["Lesson 2. A short history of AI.", "AI feels brand new, but the idea is more than seventy years old."],
 ch="Lesson 2: A short history of AI", tag="Lesson 2", title="A Short History of AI", sub="from Turing to chatbots")
add("timeline", ["Here are six moments worth knowing.",
 "In 1950, the mathematician Alan Turing asked a bold question: can machines think? He proposed a test based on conversation.",
 "In 1956, a summer workshop at Dartmouth College gave the field its name: artificial intelligence.",
 "In 1997, a chess computer called Deep Blue beat the world champion, Garry Kasparov.",
 "In 2012, a deep neural network won a major image recognition contest by a wide margin. That started the deep learning boom.",
 "In 2016, a program called AlphaGo beat Lee Sedol, one of the best Go players in the world.",
 "And in 2022, chatbots built on large language models reached millions of people in just a few weeks."],
 ch="Six key moments", head="Seventy years of AI",
 points=[[1950, "Turing asks:\ncan machines think?"], [1956, "The name \"artificial\nintelligence\" is born"], [1997, "Deep Blue beats the\nchess champion"],
         [2012, "Deep learning wins at\nimage recognition"], [2016, "AlphaGo beats a\nGo champion"], [2022, "Chatbots reach\nmillions of people"]])
add("flow", ["Progress did not come in a straight line. It came in waves.",
 "First, researchers made big promises.",
 "Then results came more slowly than people expected.",
 "Money for research was cut. These quiet periods are called AI winters.",
 "And then a new idea would start the next boom."],
 ch="Booms and AI winters", head="Progress came in waves", wrap=13,
 steps=["Big promises", "Slow results", "Funding cuts: an \"AI winter\"", "New idea, new boom"])
add("bullets", ["So why did AI take off after 2010? Three things came together.",
 "The first is data. The internet produced billions of photos, sentences and videos to learn from.",
 "The second is computing power. Graphics chips made for video games turned out to be perfect for training AI.",
 "The third is better methods, especially deep neural networks. We'll study those in Unit 5."],
 ch="Why AI took off", head="Why AI took off after 2010",
 items=["Data: billions of examples from the internet", "Computing power: fast graphics chips", "Better methods: deep neural networks"])
worked(2, "old AI or new AI?", "Deep Blue (1997)  vs  AlphaGo (2016)", "Both beat a world champion at a board game.\nHow did each one work?",
 ["Time for a worked example. Deep Blue and AlphaGo both beat a world champion at a board game.",
  "But inside, they worked in very different ways. Let's compare them, one question at a time."])
add("table", ["We ask the same four questions about each machine.",
 "Where did its skill come from? Deep Blue used rules and scoring written by chess experts. AlphaGo learned from millions of game positions.",
 "How did it choose a move? Deep Blue checked about two hundred million positions every second. AlphaGo used neural networks to pick only the promising moves.",
 "Did it improve by playing? Deep Blue did not. AlphaGo did, by playing against itself again and again.",
 "So what type of AI is each one? Deep Blue is rule-based search. AlphaGo is machine learning."],
 ch="Step by step", head="Step by step: same questions, two machines", last_hl=False,
 cols=["Question", "Deep Blue, 1997", "AlphaGo, 2016"], widths=[3.6, 4.3, 4.3],
 rows=[["Where did its skill come from?", "Rules and scoring written by experts", "Learned from millions of positions"],
       ["How did it choose a move?", "Checked about 200 million positions a second", "Neural networks picked promising moves"],
       ["Did it improve by playing?", "No", "Yes, by playing itself"],
       ["Type of AI", "Rule-based search", "Machine learning"]])
tips(["Result: same goal, two very different methods", "Tip: \"AI\" covers hand-written rules and learning", "Tip: most AI today is the learning kind"],
 ["The result: both reached the same goal, but with two very different methods.",
  "Here's the tip. The word AI covers both hand-written rules and learning from data.",
  "And most of the AI you hear about today is the learning kind."])
practice("In the 1970s, a medical program used about 600 if-then rules\nwritten with doctors. Rule-based, or machine learning?",
 "Rule-based. Experts supplied the rules.\nThe program did not learn them from data.",
 ["Your turn.", "In the nineteen seventies, a medical program used about six hundred if-then rules, written with doctors. Is that rule-based AI, or machine learning?",
  "Pause and think.", "It is rule-based.", "Experts supplied the rules. The program did not learn them from data."])

# ---------------- Lesson 3
add("section", ["Lesson 3. Narrow AI, general AI, and science fiction.", "Movies show one kind of AI. The real world has another."],
 ch="Lesson 3: Narrow AI and general AI", tag="Lesson 3", title="Narrow AI and General AI", sub="and what the movies get wrong")
add("compare", ["There are two kinds of AI you need to tell apart.",
 "Narrow AI does one kind of task.",
 "At that one task, it can even beat the best humans.",
 "Translation, chess, and face unlock are all narrow AI. Every AI product that exists today is in this group.",
 "General AI would be able to learn any task that a person can learn.",
 "It would carry skills from one task over to another, the way you do.",
 "For now, general AI is a research goal. It is not a product you can use."],
 ch="Two kinds of AI", head="Two kinds of AI",
 left=dict(title="Narrow AI: exists today", items=["Does one kind of task", "Can beat humans at that task", "Translation, chess, face unlock"]),
 right=dict(title="General AI: not yet", items=["Could learn any task a person can", "Carries skills between tasks", "A research goal, not a product"]))
add("bullets", ["Where do modern chatbots fit?",
 "They can handle many language tasks: writing, summarising, translating, even coding.",
 "That makes them much broader than older narrow AI.",
 "But they still make mistakes, and they can't do everything a person can.",
 "Experts disagree about how close this is to general AI. So keep an open mind."],
 ch="Where chatbots fit", head="Where do chatbots fit?",
 items=["Many language tasks: writing, summarising, coding", "Broader than older narrow AI", "Still make mistakes; can't do everything a person can"])
add("compare", ["Now let's separate science fiction from reality.",
 "In the movies, robots have feelings and secret plans.",
 "Movie AI wants things, like freedom or power.",
 "And one machine can do absolutely everything.",
 "In real life, AI is software that makes predictions from data.",
 "It has no wishes and no feelings.",
 "And it comes as many separate tools, each one trained for a particular job."],
 ch="Science fiction and reality", head="Science fiction and reality",
 left=dict(title="In the movies", items=["Robots with feelings and plans", "AI that wants things", "One machine does everything"]),
 right=dict(title="In real life", items=["Software that predicts from data", "No wishes, no feelings", "Many separate tools, each trained for a job"]))
worked(3, "narrow or general?", "Sort four systems", "A chess engine   ·   A voice assistant\nA self-driving car   ·   A movie robot that learns any job",
 ["Let's work through an example. We have four systems to sort: a chess engine, a voice assistant, a self-driving car, and a movie robot that can learn any job.",
  "For each one, we count how many kinds of task it can do."])
add("table", ["Here is the table.",
 "The chess engine does exactly one thing, chess. That is narrow AI.",
 "The voice assistant does a few things: timers, music, simple questions. A few fixed skills is still narrow.",
 "The self-driving car does one very hard task, driving. Hard does not mean general. It is narrow.",
 "The movie robot can learn any task, like a person. That would be general AI, and for now it is fiction."],
 ch="Step by step", head="Step by step: count the kinds of task",
 cols=["System", "How many kinds of task?", "Verdict"], widths=[3.4, 5.4, 3.4],
 rows=[["Chess engine", "One: chess", "Narrow"], ["Voice assistant", "A few: timers, music, questions", "Narrow"],
       ["Self-driving car", "One hard task: driving", "Narrow"], ["Movie robot", "Any task, like a person", "General (fiction)"]])
tips(["Result: every real system on the list is narrow AI", "Tip: very good at one thing is still narrow", "Tip: ask \"could it learn a totally new job by itself?\""],
 ["The result: every real system on the list is narrow AI.",
  "Tip one. Being very good at one thing, even better than humans, is still narrow.",
  "Tip two. Ask this question: could it learn a totally new job by itself? If not, it's narrow."])
practice("A program beats every human at one video game,\nbut it cannot play any other game. Narrow or general?",
 "Narrow. Superhuman at one task is still narrow AI.",
 ["Your turn.", "A program beats every human at one video game, but it cannot play any other game. Is it narrow or general?",
  "Pause and decide.", "It is narrow.", "Superhuman at one task is still narrow AI."])

# ---------------- Lesson 4
add("section", ["Lesson 4. AI all around you.", "You have probably used AI several times today without noticing."],
 ch="Lesson 4: AI all around you", tag="Lesson 4", title="AI All Around You", sub="the AI you already use every day")
add("bullets", ["Let's follow one ordinary day.",
 "In the morning, your phone unlocks by recognising your face.",
 "On the way to school, a map app predicts the traffic and picks a route.",
 "In class, autocorrect fixes your typing, and a translator helps with a new language.",
 "In the evening, apps recommend videos and music for you.",
 "And all day long, spam filters and bank fraud checks work quietly in the background."],
 ch="A day with AI", head="A day with AI",
 items=["Morning: face unlock on your phone", "On the way: a map app predicts traffic", "In class: autocorrect and translation", "Evening: video and music recommendations", "All day: spam filters and fraud checks"])
add("flow", ["Almost all of these fall into four jobs.",
 "Recognise. What is in this photo or this sound?",
 "Predict. What will happen next, like the traffic in ten minutes?",
 "Recommend. Out of millions of videos, which ones will you like?",
 "And generate. Make something new, like a paragraph of text or a picture."],
 ch="The four jobs of AI", head="The four jobs AI does most", wrap=15,
 steps=["Recognise\nWhat is this?", "Predict\nWhat happens next?", "Recommend\nWhat will you like?", "Generate\nMake something new"])
add("bullets", ["AI also works in places you never see.",
 "In medicine, it helps doctors spot disease in scans.",
 "In science, it predicts the shapes of proteins, which helps with designing new medicines.",
 "On farms, it finds weeds and sick plants from camera images.",
 "And in cars, it powers driver assistance, like automatic emergency braking."],
 ch="Beyond your phone", head="Beyond your phone",
 items=["Medicine: spotting disease in scans", "Science: predicting protein shapes", "Farming: finding weeds and sick plants", "Cars: driver assistance"])
worked(4, "name the job", "Match each feature to its job", "Recognise   ·   Predict   ·   Recommend   ·   Generate",
 ["Let's work through an example. We'll take four app features, and match each one to its job: recognise, predict, recommend, or generate.",
  "The trick is to look at what the feature outputs."])
add("table", ["Here are the four features.",
 "Your phone unlocks with your face. The output is a match: you, or not you. That is recognising.",
 "A map says twenty-five minutes to school. The output is a number about the future. That is predicting.",
 "A video app shows a row called because you watched. The output is a ranked list. That is recommending.",
 "A chatbot writes a poem. The output is brand-new text. That is generating."],
 ch="Step by step", head="Step by step: look at the output",
 cols=["Feature", "What it outputs", "Job"], widths=[5.0, 4.6, 2.6],
 rows=[["Phone unlocks with your face", "A match: you or not you", "Recognise"], ["Map says 25 minutes to school", "A number about the future", "Predict"],
       ["\"Because you watched\" row", "A ranked list of videos", "Recommend"], ["Chatbot writes a poem", "New text", "Generate"]])
tips(["Result: the output tells you the job", "Tip: one app often uses several jobs at once", "Tip: recommending is predicting what you will like"],
 ["The result: the output tells you the job.",
  "A tip. One app often uses several jobs at once. A photo app recognises faces, and also recommends memories.",
  "Another tip. Recommending is really predicting: predicting what you will like."])
practice("A phone keyboard suggests the next word as you type.\nWhich of the four jobs is that?",
 "Predict: it predicts the next word.\nChatbots generate text by doing this again and again.",
 ["Your turn.", "A phone keyboard suggests the next word as you type. Which of the four jobs is that?",
  "Pause and think.", "It is predicting. It predicts the next word.", "And here's a preview of Unit 6. Chatbots generate text by doing exactly this, again and again."], a_at=3)

# ---------------- Lesson 5
add("section", ["Lesson 5. How an AI system works.", "Every modern AI system, big or small, is built from the same three parts."],
 ch="Lesson 5: How an AI system works", tag="Lesson 5", title="How an AI System Works", sub="data, model, prediction")
add("flow", ["Here is the whole picture.",
 "It starts with data: a large set of examples.",
 "Next comes training. The computer searches the examples for patterns.",
 "The result is a model. The model stores the patterns that were found.",
 "Finally, you give the model a new case, and it makes a prediction.",
 "Notice the timing. Training happens ahead of time. Predicting happens every time you use the system."],
 ch="Data, model, prediction", head="Data, model, prediction", wrap=14,
 steps=["Data\nexamples to learn from", "Training\nfind the patterns", "Model\nthe learned patterns", "Prediction\nan answer for a new case"],
 note="Training happens ahead of time. Predicting happens every time you use it.")
add("table", ["Let's see those parts in a spam filter.",
 "The data is thousands of emails, each one labelled spam or not spam.",
 "Training finds the words, links and senders that show up mostly in spam.",
 "The model is the result: a formula that can give any email a spam score.",
 "And the prediction is what you see. This new email is ninety-seven percent likely to be spam, so it goes to the spam folder."],
 ch="Example: a spam filter", head="Example: inside a spam filter",
 cols=["Part", "In a spam filter"], widths=[3.0, 9.2],
 rows=[["Data", "Thousands of emails labelled \"spam\" or \"not spam\""], ["Training", "Finds words, links and senders common in spam"],
       ["Model", "A formula that gives any email a spam score"], ["Prediction", "\"This new email is 97% likely to be spam\""]])
add("bullets", ["One part matters more than any other: the data.",
 "A model only knows what its data showed it.",
 "If the data is wrong or one-sided, the predictions will be wrong or one-sided too. People call this garbage in, garbage out.",
 "And the more varied the examples, the better the model usually gets."],
 ch="Why data matters most", head="Why the data matters most",
 items=["A model only knows what its data showed it", "Bad or one-sided data gives bad predictions", "More varied examples usually mean better results"])
worked(5, "find the three parts", "An AI weather app says:\n80% chance of rain tomorrow", "What is the data? The model? The prediction?",
 ["Let's work through an example. An AI weather app says: eighty percent chance of rain tomorrow.",
  "Our job is to find the data, the model, and the prediction."])
add("table", ["For each part, there's a question to ask.",
 "Data. What examples did it learn from? Many years of past weather records.",
 "Model. What stores the patterns? A weather model that was trained on those records.",
 "Input. What new case goes in? Today's temperature, air pressure and wind.",
 "Prediction. What comes out? Eighty percent chance of rain tomorrow."],
 ch="Step by step", head="Step by step: one question per part",
 cols=["Part", "Question to ask", "Weather app"], widths=[2.4, 4.6, 5.2],
 rows=[["Data", "What examples did it learn from?", "Years of past weather records"], ["Model", "What stores the patterns?", "A model trained on those records"],
       ["Input", "What new case goes in?", "Today's temperature, pressure, wind"], ["Prediction", "What comes out?", "80% chance of rain tomorrow"]])
tips(["Result: old data in, patterns learned, prediction out", "Tip: a prediction is a best guess, often a percentage", "Tip: training data is old; the input is new"],
 ["The result: old data goes in, patterns are learned, and a prediction comes out.",
  "A tip. A prediction is a best guess, and it often comes with a percentage. Eighty percent means it can still stay dry.",
  "Another tip. Don't mix up the training data and the input. The training data is old. The input is the new case."])
practice("A photo app labels your picture \"dog\".\nName the data, the model and the prediction.",
 "Data: many labelled photos.   Model: the trained image recogniser.\nPrediction: the label \"dog\".",
 ["Your turn.", "A photo app labels your picture with the word dog. Name the data, the model, and the prediction.",
  "Pause and try it.", "The data is a large set of labelled photos. The model is the trained image recogniser.", "And the prediction is the label, dog."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 1 together with one bigger example.", "We'll take a music streaming app apart, using every idea from this unit."],
 ch="Putting Unit 1 together: taking a music app apart", tag="Putting Unit 1 together", color="#ffd166", title="Taking a Music App Apart", sub="one realistic problem, every idea from this unit")
add("big", ["Here is the problem. Every Monday, a music app gives you a playlist called made for you.",
 "We want to answer four questions. Is it AI? Is it narrow or general? Which job is it doing? And what are its data, model and prediction?"],
 ch="The problem", head="The problem", text="Every Monday, a music app gives you\na \"Made for you\" playlist", sc=0.75, wrap=50,
 sub="Is it AI?   Narrow or general?   Which job?\nWhat are its data, model and prediction?")
add("table", ["We'll go in order.",
 "Step one. Is it AI? Yes. Nobody wrote rules for your taste. It learns from listening data, just like in Lesson 1.",
 "Step two. Narrow or general? Narrow. It recommends music, and that is all it does.",
 "Step three. Which job? Recommend. And remember, recommending is built on predicting what you'll like."],
 ch="Steps 1 to 3: classify it", head="Steps 1 to 3: classify it",
 cols=["Step", "Question", "Answer"], widths=[1.3, 3.9, 7.0],
 rows=[["1", "Is it AI?", "Yes: no hand-written rules for your taste; it learns from listening data"],
       ["2", "Narrow or general?", "Narrow: it only recommends music"],
       ["3", "Which job?", "Recommend, built on predicting what you will like"]])
add("flow", ["Step four. Find the data, the model and the prediction.",
 "The data is what millions of people played, skipped and liked.",
 "Training looks for listeners whose taste is similar to yours.",
 "The model can then give every song a score, just for you.",
 "And the prediction is your Monday playlist: the songs with the highest scores that you haven't heard yet."],
 ch="Step 4: data, model, prediction", head="Step 4: data, model, prediction", wrap=15,
 steps=["Data\nsongs played, skipped, liked by millions", "Training\nfind listeners with similar taste", "Model\nscores every song for you", "Prediction\nyour Monday playlist"])
add("table", ["Step five. Let's test our understanding with three what-ifs.",
 "What if you are a brand-new user? You get generic, popular songs, because the app has no data about you yet.",
 "What if you only ever play one artist? Your playlist gets narrow, because the model only knows what its data shows.",
 "What if your little brother uses your account? Strange suggestions appear, because his plays became part of your data."],
 ch="Step 5: what if?", head="Step 5: what if...?",
 cols=["What if...", "What happens", "Why"], widths=[4.2, 3.6, 4.4],
 rows=[["You are a brand-new user", "Generic, popular songs", "No data about you yet"],
       ["You only play one artist", "The playlist gets narrow", "A model only knows what its data shows"],
       ["Someone else uses your account", "Strange suggestions appear", "Their plays became your data"]])
add("bullets", ["Here is Unit 1 in four lines.",
 "AI learns patterns from data, instead of following only hand-written rules.",
 "It began in the nineteen fifties, and took off with more data, faster chips and deep learning.",
 "All real AI today is narrow, even when it is impressive.",
 "And every system has the same three parts: data, model, prediction."],
 ch="Unit 1 in four lines", head="Unit 1 in four lines",
 items=["AI learns patterns from data, not only hand-written rules", "Born in the 1950s; took off with data, chips and deep learning", "All real AI today is narrow, even when it is impressive", "Every system: data, model, prediction"])
practice("A shopping site shows \"You might also like\".\nIs it AI? Narrow or general? Which job? What is its data?",
 "AI.   Narrow.   Recommend.\nData: what you and similar shoppers viewed and bought.",
 ["One last question for you.", "A shopping site shows a row called you might also like. Is it AI? Is it narrow or general? Which job is it? And what is its data?",
  "Pause and answer all four.", "It is AI, it is narrow, and the job is recommend.", "The data is what you, and shoppers similar to you, viewed and bought."], a_at=3)
add("outro", ["That's Unit 1. You now know what AI is, where it came from, and how every AI system works.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next up is Unit 2: solving problems with search."], next="Unit 2: Solving Problems with Search")

# ---------------- extra slides (25 to 30 minute version), inserted after a named chapter inside a lesson
def after(lesson, ch, kind, say, newch, **k):
    i = next(j for j, x in enumerate(S) if x.get("tag") == lesson)
    j = next(j for j in range(i, len(S)) if S[j]["ch"] == ch)
    while j + 1 < len(S) and S[j + 1].get("_ins") == (lesson, ch): j += 1
    S.insert(j + 1, dict(kind=kind, say=say, ch=newch, _ins=(lesson, ch), **k))
def mistakes(lesson, items, say): after(lesson, "Result and tips", "bullets", say, "Common mistakes", head="Common mistakes to avoid", items=items)

L = "Lesson 1"
after(L, "Ordinary program or AI?", "table", ["Here's why learning matters. Imagine you want a computer to recognise a cat in a photo.",
 "You could try writing rules. If it has pointy ears, whiskers and a tail, call it a cat. But that fails for a cat seen from behind, and it gets fooled by a fox.",
 "Or you could let the computer learn. You show it thousands of photos labelled cat or not cat, and it works out the patterns itself. It needs a lot of data, but it copes with cats it has never seen."],
 "Rules or learning: spotting a cat", head="Rules or learning: spotting a cat", cols=["Approach", "How it works", "What happens"], widths=[3.0, 4.6, 4.6], last_hl=False,
 rows=[["Write rules", "\"Pointy ears, whiskers and a tail means cat\"", "Fails from behind; fooled by a fox"], ["Learn from examples", "Thousands of photos labelled cat or not cat", "Needs lots of data; copes with new cats"]])
after(L, "What AI is not", "bullets", ["Before we go on, here are three terms you will hear all the time. They fit inside each other, like boxes.",
 "Artificial intelligence is the biggest box. It is the whole field.",
 "Machine learning is a box inside it. It is the kind of AI that learns from data.",
 "Deep learning is a smaller box inside that. It is machine learning that uses large neural networks.",
 "So all deep learning is machine learning, and all machine learning is AI. But not the other way round."],
 "AI, machine learning, deep learning", head="Three terms that fit inside each other",
 items=["Artificial intelligence: the whole field", "Machine learning: AI that learns from data", "Deep learning: machine learning with large neural networks", "Deep learning is inside machine learning, which is inside AI"])
mistakes(L, ["Calling every app, robot or automatic machine \"AI\"", "Thinking AI understands things the way a person does", "Trusting an answer just because it sounds confident"],
 ["Watch out for three common mistakes.", "The first is calling every app, robot or automatic machine AI. Many of them just follow fixed rules.",
  "The second is thinking AI understands things the way a person does. It finds patterns. That is not the same as understanding.",
  "The third is trusting an answer just because it sounds confident. Always check anything important."])

L = "Lesson 2"
after(L, "Six key moments", "bullets", ["Let's look closer at Turing's idea, which is now called the Turing test.",
 "A human judge chats by text with two hidden partners. One is a person, and the other is a machine.",
 "If the judge cannot reliably tell which one is the machine, the machine passes.",
 "Notice what this test measures. It looks only at behaviour, not at what happens inside.",
 "Today's chatbots can often fool people in short chats. Yet scientists still argue about whether that counts as thinking."],
 "The Turing test", head="The Turing test",
 items=["A judge chats by text with a hidden person and a hidden machine", "If the judge cannot tell which is which, the machine passes", "It measures behaviour, not what happens inside", "Chatbots can fool people now, but the debate goes on"])
after(L, "Booms and AI winters", "compare", ["You can split the history into two big eras.",
 "In the first era, from the nineteen fifties to the nineteen eighties, experts wrote if-then rules by hand.",
 "This produced expert systems, used in medicine and in business.",
 "But rules break when the real world gets messy, and there are never enough of them.",
 "In the second era, from the nineteen nineties until today, computers learn from examples instead.",
 "That gave us speech recognition, image recognition, translation and chatbots.",
 "The price is that learning needs huge amounts of data and computing power."],
 "Two eras of AI", head="Two eras of AI",
 left=dict(title="Rules era: 1950s to 1980s", items=["Experts write if-then rules", "Expert systems in medicine and business", "Breaks when the world gets messy"]),
 right=dict(title="Learning era: 1990s to today", items=["Computers learn from examples", "Speech, images, translation, chatbots", "Needs lots of data and computing"]))
mistakes(L, ["Thinking AI was invented a few years ago", "Thinking old AI and new AI work the same way", "Assuming progress is always smooth and steady"],
 ["Three mistakes to avoid.", "First, thinking AI was invented a few years ago. The field is older than the personal computer.",
  "Second, thinking old AI and new AI work the same way. One follows rules, the other learns.",
  "Third, assuming progress is always smooth and steady. History shows booms, and winters."])

L = "Lesson 3"
after(L, "Two kinds of AI", "bullets", ["Be careful with the word narrow. Narrow does not mean weak.",
 "A modern chess engine plays better than any human who has ever lived.",
 "A translation system can work with more than a hundred languages.",
 "But the chess engine cannot translate a single word, and the translator cannot play a single move.",
 "The skill does not transfer. That is exactly what makes it narrow."],
 "Narrow does not mean weak", head="Narrow does not mean weak",
 items=["A chess engine plays better than any human ever has", "A translation system handles 100+ languages", "The chess engine cannot translate one word", "Skills do not transfer: that is what \"narrow\" means"])
after(L, "Science fiction and reality", "bullets", ["If robot uprisings are fiction, what are the real risks today? They are less dramatic, but they matter.",
 "AI can make mistakes in important decisions, like a loan or a medical result.",
 "It can give unfair results when its data is one-sided.",
 "It can produce fake images, voices and text that look real.",
 "And people can trust it too much. We'll study all of these properly in Unit 8."],
 "The real risks", head="So what are the real risks?",
 items=["Mistakes in important decisions", "Unfair results from one-sided data", "Fake images, voices and text", "People trusting AI too much"])
mistakes(L, ["Treating a chatbot as if it were a person", "Thinking \"better than humans at one thing\" means general AI", "Believing confident predictions about when general AI arrives"],
 ["Three mistakes to avoid.", "First, treating a chatbot as if it were a person. It produces language, but it has no feelings or life of its own.",
  "Second, thinking that better than humans at one thing means general AI. It doesn't.",
  "Third, believing confident predictions about when general AI will arrive. Honest experts say nobody knows."])

L = "Lesson 4"
after(L, "The four jobs of AI", "table", ["One app can do several of these jobs at once. Take your phone's camera.",
 "It finds the faces in the frame so it can focus on them. That is recognising.",
 "It sharpens and brightens a dark photo by filling in detail. That is generating.",
 "It groups your photos by who is in them. That is recognising again.",
 "And it picks the best shot from a burst of pictures. That is recommending."],
 "One app, several jobs", head="One app, several jobs: a phone camera", cols=["What the camera does", "Job"], widths=[8.6, 3.6],
 rows=[["Finds faces so it can focus on them", "Recognise"], ["Brightens a dark photo by filling in detail", "Generate"], ["Groups your photos by person", "Recognise"], ["Picks the best shot from a burst", "Recommend"]])
after(L, "Beyond your phone", "compare", ["AI is not equally good everywhere. Here's how to judge.",
 "It works well when there are lots of examples to learn from.",
 "It works well when answers are clearly right or wrong.",
 "And it works well when a mistake is cheap to fix, like a bad song suggestion.",
 "Be careful when examples are few, or the event is rare.",
 "Be careful when the decision changes someone's life, like a job or a diagnosis.",
 "And be careful whenever no human checks the result."],
 "Where AI fits, and where to be careful", head="Where AI fits, and where to be careful", goodbad=True,
 left=dict(title="Good fit", items=["Lots of examples to learn from", "Clear right and wrong answers", "Mistakes are cheap to fix"]),
 right=dict(title="Be careful", items=["Few examples, or rare events", "Decisions about people's lives", "No human checks the result"]))
mistakes(L, ["Not noticing AI because it is hidden inside an app", "Treating a recommendation as a fact, not a prediction", "Mixing up recognising and generating"],
 ["Three mistakes to avoid.", "First, not noticing AI because it is hidden inside an ordinary app.",
  "Second, treating a recommendation as a fact. It is only a prediction about what you might like.",
  "Third, mixing up recognising and generating. Recognising labels something that exists. Generating makes something new."])

L = "Lesson 5"
after(L, "Data, model, prediction", "compare", ["Let's compare training with using a model. Using a trained model has a technical name: inference.",
 "Training happens before you ever open the app.",
 "It needs huge amounts of data and many powerful computers.",
 "And it can take days, or even weeks.",
 "Using the model happens every time you ask it something.",
 "It needs just one new input, such as your photo or your question.",
 "And it usually takes a fraction of a second."],
 "Training and inference", head="Training a model, then using it",
 left=dict(title="Training", items=["Happens before you use the app", "Huge data, many computers", "Takes days or weeks"]),
 right=dict(title="Using it (inference)", items=["Happens every time you ask", "Needs one new input", "Takes a fraction of a second"]))
after(L, "Example: a spam filter", "bullets", ["Here's a point that surprises people. A model is not a database.",
 "It does not keep a copy of the training emails to look things up.",
 "It keeps patterns, stored as numbers. Those numbers are called parameters.",
 "That is why it can judge an email it has never seen before.",
 "A small model has thousands of parameters. The largest language models have many billions."],
 "A model is not a database", head="A model is not a database",
 items=["It does not look answers up in the training data", "It stores patterns as numbers, called parameters", "So it can judge an email it has never seen", "Large language models have billions of parameters"])
after(L, "Why data matters most", "table", ["Here are three ways data goes wrong.",
 "If every training photo was taken in daylight, the model fails at night.",
 "If only adult voices were recorded, the model misunderstands children.",
 "And if the data is old and the world has changed, the predictions slowly go out of date."],
 "When data goes wrong", head="When data goes wrong", cols=["Problem with the data", "What the model does"], widths=[6.4, 5.8],
 rows=[["Every photo was taken in daylight", "Fails at night"], ["Only adult voices were recorded", "Misunderstands children"], ["The data is old and the world changed", "Predictions go out of date"]])
mistakes(L, ["Thinking the model looks answers up", "Treating a percentage as a certainty", "Never asking where the data came from"],
 ["Three mistakes to avoid.", "First, thinking the model looks answers up somewhere. It predicts from patterns.",
  "Second, treating a percentage as a certainty. Ninety percent sure still means wrong one time in ten.",
  "Third, never asking where the data came from. The data decides what the model can and cannot do."])

L = "Putting Unit 1 together"
after(L, "Step 5: what if?", "bullets", ["Step six. Use what you know to be a smarter user.",
 "Like and skip honestly, because every tap becomes training data about you.",
 "Search for something new on purpose, to widen what the app thinks you like.",
 "And remember what the playlist is. It is a prediction of what you will play, not a list of the best music in the world."],
 "Step 6: be a smart user", head="Step 6: be a smart user",
 items=["Like and skip honestly: every tap is data about you", "Explore on purpose to widen your playlist", "It predicts what you will play, not what is best"])

after("Lesson 4", "One app, several jobs", "flow", ["Let's look inside one of these jobs: recommending a video.",
 "First, the app records what you watched, and for how long.",
 "Then it finds other people whose watching history looks like yours.",
 "It scores videos that those people enjoyed, but that you haven't seen yet.",
 "And the videos with the highest scores appear on your home page. Nobody picked them by hand."],
 "How a recommendation is made", head="How a recommendation is made", wrap=15,
 steps=["Record\nwhat you watched and for how long", "Match\nfind people with similar history", "Score\nvideos they liked that you have not seen", "Show\nthe top scores on your home page"])
L = "Putting Unit 1 together"
after(L, "Step 6: be a smart user", "table", ["Before the summary, here are the key terms from this unit.",
 "Artificial intelligence: machines doing tasks that normally need human thinking.",
 "Machine learning: AI that learns patterns from data instead of following only hand-written rules.",
 "Narrow AI: AI that does one kind of task. General AI: a future AI that could learn any task.",
 "Training: finding the patterns in the data. Model: where those patterns are stored.",
 "And a prediction: the model's best guess for a new case."],
 "Key terms from Unit 1", head="Key terms from Unit 1", cols=["Term", "Meaning"], widths=[3.6, 8.6],
 rows=[["Artificial intelligence", "Machines doing tasks that normally need human thinking"], ["Machine learning", "AI that learns patterns from data"],
       ["Narrow AI / general AI", "One kind of task / any task a person can learn"], ["Training / model", "Finding the patterns / where the patterns are stored"],
       ["Prediction", "The model's best guess for a new case"]])
after(L, "Unit 1 in four lines", "bullets", ["Here's where the course goes from here.",
 "In Units 2 and 3, we look at classic AI: solving problems with search, and reasoning with logic and probability.",
 "In Units 4 and 5, we open up machine learning and neural networks, the engines of modern AI.",
 "In Units 6 and 7, we see how AI handles language, and how it generates text and images.",
 "And in Unit 8, we ask the big questions about fairness, privacy, safety and jobs."],
 "What comes next in this course", head="What comes next in this course",
 items=["Units 2 and 3: search, logic and probability", "Units 4 and 5: machine learning and neural networks", "Units 6 and 7: language and generative AI", "Unit 8: ethics, safety and society"])
for x in S: x.pop("_ins", None)
