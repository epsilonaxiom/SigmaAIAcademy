from py_ai_common import helpers, verify
COURSE = "AI Projects for Beginners"
UNITS = ["Your First AI Project: A Spam Detector", "A Handwritten Digit Reader", "A Movie Recommender",
         "A Review Mood Detector", "Predicting Exam Scores", "A Homework Help Chatbot",
         "A Shape Sorter with a Neural Network", "Your Own AI App, Start to Finish"]
FOLDER = "ai-projects-for-beginners"


def csv_writer(name, header, rows):
    """a pre line that silently writes a CSV file the code slides then read"""
    import json
    return f"import csv as _c; _w = _c.writer(open({name!r}, 'w', newline='')); _w.writerow({header!r}); _w.writerows({json.dumps(rows)}); del _w"


# Unit 1 data: original messages written for this course
SPAM = [
"WIN a free phone now, click the link to claim",
"Congratulations, you won a 500 dollar gift card",
"URGENT: your account is locked, send your password",
"Claim your prize today, only 3 hours left",
"Free entry to win a new laptop, reply YES",
"You have been selected for a cash reward",
"Cheap pills, best price, order now",
"Earn 1000 dollars a week from home, no work",
"Your parcel is waiting, pay the fee at this link",
"Final notice: claim your free vacation now",
"Get rich fast with this one simple trick",
"Act now, limited offer on free game coins",
"You won the lottery, send your bank details",
"Click here for a free gift, offer ends today",
"Exclusive deal: buy one get three free, click now",
"Your phone number won a prize, call now to claim",
"Hot singles in your area, click to chat",
"Verify your account now or it will be closed",
"Free followers for your profile, click the link",
"Congratulations, claim your reward before midnight",
"Lowest price on watches, order today, free delivery",
"Your bank card is blocked, reply with your PIN",
"Win cash every day, text WIN to this number",
"Special offer just for you, 90 percent off now",
"Make money online, no experience, start today",
"You are the lucky winner of a brand new car",
"Free trial, cancel anytime, enter your card now",
"Last chance to claim your free prize, click here",
"Double your money in one week, guaranteed",
"Urgent: confirm your details to receive your refund",
"Buy now and win a free holiday for two",
"Your free ringtone is ready, reply to download",
"Cash prize waiting, call this number today",
"Limited time: free voucher, claim it now",
"Congratulations, your number was picked, call now",
"Get a loan today, no checks, instant cash",
"Click the link to unlock your free reward",
"You have won, send a small fee to collect",
"Amazing offer, cheap tickets, buy now",
"Your account needs update, click to log in now",
]
HAM = [
"Are we still meeting at the library at 4?",
"Can you send me the notes from math class?",
"Mum says dinner is at 7 tonight",
"Don't forget your PE kit tomorrow",
"I finished the science homework, it was easy",
"What time does the bus leave on Saturday?",
"Happy birthday! Hope you have a great day",
"The football match moved to Thursday",
"Can I borrow your calculator for the test?",
"Thanks for helping me with the project",
"See you at practice after school",
"The teacher said the essay is due on Monday",
"Let's watch a movie this weekend",
"I'm running ten minutes late, sorry",
"Did you understand question five?",
"Grandma is visiting us on Sunday",
"Remember to bring the permission slip",
"We need two more people for the group project",
"Good luck on your exam today",
"Can you call me when you get home?",
"The library closes early on Friday",
"I left my jacket in your car",
"Our club meets in room 12 at lunch",
"Which chapters are on the history quiz?",
"Pick up some milk on the way home please",
"The trip to the museum is next week",
"I saved you a seat in the hall",
"My phone battery is almost dead, text later",
"Do you want to study together tonight?",
"The concert starts at six, don't be late",
"Nice work on the presentation today",
"Lunch at the cafe after the game?",
"Your book is on the kitchen table",
"Is the maths test on Tuesday or Wednesday?",
"I'll bring snacks for the trip",
"Send me a photo of the homework page",
"Coach wants everyone there by 3",
"We won the match, 2 to 1!",
"Can you help me move the desk on Saturday?",
"The new school timetable is on the website",
]


def msg_rows():
    """spam and normal messages, mixed in a fixed order, as [text, label] rows"""
    import random
    rows = [[t, "spam"] for t in SPAM] + [[t, "ham"] for t in HAM]
    random.Random(7).shuffle(rows)
    return rows


# Unit 1, Lesson 5: ten more normal messages that use "spammy" words
EXTRA_HAM = [
"Call me on my phone when you are free",
"Your mum asked you to text her now",
"I won the chess game at the club today",
"Free time on Friday, want to play football?",
"Your bag is in my locker, grab it now",
"Did your phone get fixed yet?",
"Click on the class page to see the homework",
"We get a free day off school on Monday",
"Your presentation was great, well done",
"Is your brother coming to the game now?",
]


# Unit 2: our own drawings ('#' = ink, '.' = paper). First try: wide and blocky.
_G1 = {
0: ["..####..", ".##..##.", ".#....#.", ".#....#.", ".#....#.", ".#....#.", ".##..##.", "..####.."],
1: ["...##...", "..###...", "...##...", "...##...", "...##...", "...##...", "...##...", "..####.."],
2: ["..####..", ".#....#.", "......#.", ".....#..", "....#...", "...#....", "..#.....", ".######."],
3: [".######.", "......##", "......##", "..#####.", "......##", "......##", "......##", ".######."],
4: ["....##..", "...#.#..", "..#..#..", ".#...#..", ".######.", ".....#..", ".....#..", ".....#.."],
7: ["########", "......##", ".....##.", "....##..", "...##...", "..##....", ".##.....", ".#......"],
9: ["..####..", ".#....#.", ".#....#.", "..#####.", "......#.", "......#.", ".....#..", "..###..."],
}
# Second try: narrow, in the middle six columns, like the training digits
_G2 = {
0: ["..###...", ".#...#..", ".#...#..", ".#...#..", ".#...#..", ".#...#..", ".#...#..", "..###..."],
1: ["...##...", "..###...", "...##...", "...##...", "...##...", "...##...", "...##...", "...##..."],
2: ["..###...", ".#...#..", ".....#..", "....#...", "...#....", "..#.....", ".#......", ".#####.."],
3: [".#####..", ".....##.", ".....##.", "..####..", ".....##.", ".....##.", ".....##.", ".#####.."],
4: ["...#....", "..##....", ".#.#....", "#..#..#.", "#######.", "...#....", "...#....", "...#...."],
7: [".######.", ".....#..", "....#...", "...#....", "..###...", "...#....", "..#.....", "..#....."],
9: ["..###...", ".#...#..", ".#...#..", "..####..", ".....#..", ".....#..", "....#...", ".###...."],
}
def drawings_file(name, G):
    """a pre line that silently writes drawings as blocks: label line, then 8 rows"""
    text = "\n\n".join(str(k) + "\n" + "\n".join(v) for k, v in G.items())
    return f"open({name!r}, 'w').write({text!r})"


# Unit 3: a small ratings table (1-5 stars, blank = not seen). Made-up films and viewers.
MOVIES = ["Space", "Robot", "Elves", "Magic", "Laugh", "Pizza"]
TITLES = ["Space Raiders", "Robot Rebellion", "Elves of the North", "Magic Academy", "Laugh Camp", "Pizza Panic"]
_n = None
RATINGS = {"Ana": [5, 4, 2, _n, 1, 2], "Ben": [5, 5, _n, 2, 1, _n], "Cara": [1, 2, 5, 4, _n, 2], "Dev": [_n, 1, 4, 5, 2, 1],
           "Eli": [2, _n, 1, 2, 5, 4], "Fay": [1, 2, 2, _n, 4, 5], "Gus": [4, _n, _n, 1, 2, 1], "Hana": [_n, 2, 5, 4, 1, _n],
           "Ivy": [4, 5, 1, _n, 4, _n], "Jon": [2, _n, 4, 5, _n, 2]}
def ratings_rows():
    return [[u] + ["" if v is None else v for v in r] for u, r in RATINGS.items()]


# Unit 4: short product reviews, written for this course
REV_POS = [
"Great headphones, clear sound and a long battery",
"I love this backpack, strong and roomy",
"Fun game, we play it every weekend",
"Good calculator, works perfectly for maths",
"Comfortable shoes, great for walking to school",
"Exciting book, I loved every chapter",
"Good pens, they write smoothly",
"Bright lamp, easy to use, very happy",
"Lovely puzzle, kept us busy for hours",
"Keeps my water cold all day, great bottle",
"Easy to set up and the screen is sharp",
"Great keyboard, the keys feel amazing",
"Warm jacket and a lovely colour",
"Helpful guide, my project was much easier",
"Nice notebook with good thick paper",
"Fast charger, works with all my devices",
"Brilliant board game, the family loved it",
"Comfortable chair, highly recommend",
"Small speaker but great sound",
"Happy with this watch, easy to read",
"Arrived quickly and works well",
"Beautiful colours, my drawings look great",
"Light helmet that fits perfectly",
"Smooth mouse, the battery lasts for months",
"Fun science kit, the experiments work",
"Strong case, it fits my tablet perfectly",
"Soft warm socks, good value",
"Reliable alarm clock, I recommend it",
"So easy to use, my grandad loves it",
"Good quality football, still like new",
"Perfect gift, my brother was really happy",
"Works great, I would buy it again",
"Excellent value for money",
"Really good, better than I expected",
"I love it, best purchase this year",
"Great quality and quick delivery",
"Very happy, it does exactly what it says",
"Easy to clean and looks great",
"Good size and very comfortable",
"Amazing, I use it every day",
"Not bad at all, it works well",
"Not expensive and works great",
"I was not disappointed, really good",
"No problems at all, very happy",
"Not perfect, but good for the price",
]
REV_NEG = [
"Terrible headphones, the sound crackles",
"The backpack ripped after a week, poor quality",
"Boring game, I stopped after ten minutes",
"The calculator arrived broken",
"Uncomfortable shoes that hurt my feet",
"Dull book, I could not finish it",
"Waste of money, the pens dried up",
"The lamp flickers and feels cheap",
"Missing pieces, so disappointing",
"The bottle leaks everywhere",
"Hard to set up and the screen is blurry",
"The keys stick and it is very loud",
"Thin jacket and the zip broke",
"Confusing guide full of mistakes",
"Thin paper, the ink comes through",
"The charger gets hot and stopped working",
"Awful board game, the rules make no sense",
"Hard chair, my back hurts",
"Quiet speaker with poor sound",
"The strap broke and the screen is hard to read",
"Arrived late and damaged",
"Dull colours and the brushes fall apart",
"Heavy helmet that does not fit",
"The mouse lags and the battery dies quickly",
"Parts were missing and the experiments failed",
"The case cracked on the first day",
"Holes in the socks after one wash",
"Unreliable alarm, I was late twice",
"Too complicated, my grandad gave up",
"The football went flat after two games",
"Bad gift, my brother was disappointed",
"Broke after a day, I want a refund",
"Poor value for money",
"Really bad, worse than I expected",
"I hate it, worst purchase this year",
"Bad quality and slow delivery",
"Very unhappy, it does not do what it says",
"Hard to clean and looks cheap",
"Wrong size and very uncomfortable",
"Useless, I sent it back",
"Not good at all, it stopped working",
"Not cheap and works badly",
"Not worth the money, really poor",
"Nothing but problems, very unhappy",
"Not great, and too expensive for what it is",
]

def review_rows():
    import random
    rows = [[t, "happy"] for t in REV_POS] + [[t, "unhappy"] for t in REV_NEG]
    random.Random(4).shuffle(rows)
    return rows

REV_POS += [
"Love it, works perfectly", "Great product, very happy", "Good quality, I recommend it", "Perfect, exactly what I needed",
"Really happy with it", "Great price and great quality", "Works well, no complaints", "Love the colour, great size",
"Easy to use and works great", "Good product, fast delivery", "Very good, my son loves it", "Happy with it, works well",
"Great, I recommend this to everyone", "Brilliant, works perfectly every time", "Nice design and good quality",
"Lovely, my daughter is very happy", "Excellent, it works great", "Good value, happy customer", "Fantastic, better than the old one",
"Great fit, very comfortable", "Works perfectly, easy to set up", "Really good quality for the price", "Love it, I use it every day",
"Very pleased, it looks great", "Good and strong, I recommend it", "Superb, my favourite purchase", "Great sound, love it",
"Quick delivery, works perfectly", "Comfortable and well made", "Exactly as described, very happy",
"So good, I bought another one", "Lovely quality, great gift", "Works great for school", "Nice and simple, works well",
"Great, my whole class wants one", "Really happy, it was worth it", "Solid and reliable, good buy", "Fun and easy, love it",
"Five stars, works perfectly", "Highly recommend, great quality",
]
REV_NEG += [
"Hate it, broke straight away", "Bad product, very unhappy", "Poor quality, do not buy it", "Useless, not what I needed",
"Really disappointed with it", "Bad price and bad quality", "Stopped working, lots of complaints", "Ugly colour, wrong size",
"Hard to use and works badly", "Bad product, slow delivery", "Very poor, my son hates it", "Unhappy with it, broke fast",
"Terrible, I warn everyone about this", "Rubbish, fails every time", "Cheap design and poor quality",
"Awful, my daughter was upset", "Dreadful, it never worked", "Poor value, unhappy customer", "Worse than the old one",
"Bad fit, very uncomfortable", "Broke at once, hard to set up", "Really poor quality for the price", "Disappointed, I never use it",
"Very annoyed, it looks cheap", "Weak and flimsy, do not buy", "Awful, my worst purchase", "Bad sound, hate it",
"Late delivery and it was broken", "Uncomfortable and badly made", "Not as described, very unhappy",
"So bad, I returned it", "Poor quality, terrible gift", "Useless for school", "Too complicated, works badly",
"Rubbish, nobody in my class likes it", "Really unhappy, a waste of money", "Flimsy and unreliable, bad buy", "Boring and hard, hate it",
"One star, broke in a day", "Do not recommend, poor quality",
]


# Unit 5 data: made-up students (hours of study a week, hours of sleep a night, classes missed, exam score)
def student_rows():
    import random
    rnd = random.Random(11); rows = []
    for i in range(150):
        h = round(min(12, max(0, rnd.gauss(5.5, 2.8))), 1)
        sl = round(min(9.5, max(4.5, rnd.gauss(7.2, 1.0))), 1)
        m = min(12, max(0, int(rnd.expovariate(0.35))))
        s = 38 + 4.2 * h + 3.0 * (sl - 7) - 1.6 * m + rnd.gauss(0, 6)
        rows.append([h, sl, m, int(round(min(100, max(0, s))))])
    rows[37] = [70.0, 7.4, 1, 71]   # a typo in the data: 7.0 hours typed as 70
    return rows


# Unit 6 data: homework help notes written for this course (question, answer)
FAQ = [
("What is photosynthesis?", "Plants use sunlight, water and carbon dioxide to make glucose and oxygen."),
("Why do we have seasons?", "The Earth is tilted, so each half gets more direct sunlight for part of the year."),
("What is the water cycle?", "Water evaporates, condenses into clouds, falls as rain, and flows back to the sea."),
("What is a food chain?", "It shows who eats whom, starting with a plant and ending with a top predator."),
("How do vaccines work?", "They train the immune system to recognise a germ before a real infection."),
("What is the difference between weather and climate?", "Weather is what happens today; climate is the pattern over many years."),
("How do I add fractions?", "Give them a common denominator, then add the numerators."),
("How do I find the area of a triangle?", "Multiply the base by the height, then divide by two."),
("What is a prime number?", "A whole number above 1 whose only factors are 1 and itself."),
("How do I find the mean of a list of numbers?", "Add all the numbers, then divide by how many there are."),
("What is Pythagoras' theorem?", "In a right triangle, a squared plus b squared equals c squared."),
("How do I solve a linear equation?", "Do the same operation to both sides until x is on its own."),
("What is a percentage?", "A number out of one hundred, so 30 percent means 30 out of 100."),
("How do I find the circumference of a circle?", "Multiply the diameter by pi, which is about 3.14."),
("What is a noun?", "A word that names a person, place, thing or idea."),
("What is a verb?", "A word for an action or a state, like run, think or be."),
("When do I use an apostrophe?", "To show ownership, like the dog's bone, or a missing letter, like don't."),
("How do I write a good paragraph?", "Start with a topic sentence, add evidence, then explain how it links back."),
("What is a metaphor?", "Describing something as if it were something else, like time is a thief."),
("What is the difference between their, there and they're?", "Their means belonging to them, there is a place, and they're means they are."),
("What caused World War One?", "Alliances, empires, an arms race, and the assassination of Franz Ferdinand in 1914."),
("Who built the pyramids of Giza?", "Ancient Egyptian workers, about 4,500 years ago, as tombs for the pharaohs."),
("What was the Industrial Revolution?", "A time from about 1760 when machines and factories changed how goods were made."),
("What is democracy?", "A system where the people choose their government by voting."),
("What is the capital of Australia?", "Canberra, not Sydney, which is the largest city."),
("What is the longest river in the world?", "The Nile and the Amazon are both about 6,500 km long, so sources differ."),
("What is an atom?", "The smallest part of an element, with protons, neutrons and electrons."),
("What is the difference between speed and velocity?", "Velocity is speed in a given direction."),
("What is gravity?", "A force that pulls masses towards each other, like you towards the Earth."),
("How does electricity flow in a circuit?", "Electrons flow around a closed loop from the battery and back."),
("What is a variable in programming?", "A named box that stores a value, like score = 10."),
("What is a loop in programming?", "Code that repeats, for example for each item in a list."),
("How do I revise for an exam?", "Test yourself with questions, space your revision out, and sleep well."),
("How do I manage my homework time?", "Make a list, do the hardest task first, and take short breaks."),
("How do I cite a source?", "Write the author, title, date and where you found it, like a website link."),
("How do I check if a website is reliable?", "Look for a named author, a date, sources, and a trusted organisation."),
]
FAQ_TESTS = [
("how do plants make food from sunlight", 0), ("why is it hot in summer and cold in winter", 1), ("where does rain come from", 2),
("how does a vaccine protect you", 4), ("how to add two fractions together", 6), ("area of a triangle formula", 7),
("is 7 a prime number", 8), ("how do i work out the average", 9), ("what does pythagoras say about triangles", 10),
("how to solve 2x + 3 = 11", 11), ("what does 30 percent mean", 12), ("circumference of a circle", 13),
("what is a verb in english", 15), ("where do apostrophes go", 16), ("what is a metaphor example", 18),
("their or there", 19), ("why did world war 1 start", 20), ("who made the pyramids", 21),
("what is the capital city of australia", 24), ("what are atoms made of", 26), ("velocity vs speed", 27),
("why do things fall down", 28), ("what is a variable", 30), ("best way to study for a test", 32),
("is this website trustworthy", 35),
]
# extra words students use, added to some notes after reading the bot's mistakes
FAQ_KEYS = {1: "summer winter hot cold", 2: "rain clouds", 4: "vaccine protect", 9: "average", 12: "percent",
            16: "apostrophe", 26: "made of", 28: "fall falling drop", 32: "study test", 33: "busy",
            10: "hypotenuse", 7: "formula", 3: "eat"}
def notes_rows(): return [[q, a, FAQ_KEYS.get(i, "")] for i, (q, a) in enumerate(FAQ)]
FAQ_NEW = [
("why does it snow in winter but not in summer", 1), ("what happens to rain after it falls", 2), ("what does mean mean in maths", 9),
("why does an apple fall from a tree", 28), ("how to find the hypotenuse", 10), ("what eats what in a food chain", 3),
("how can i stop being so busy with homework", 33), ("what is a good way to study", 32), ("what makes a number prime", 8), ("how do i add 1/2 and 1/3", 6),
]


# Unit 7: the shapes.py helper file the unit uses (written silently by a pre line)
SHAPES_SRC = 'import numpy as np\nNAMES = ["circle", "square", "triangle"]\ndef draw(kind, rng, n=12, filled=False):\n    img = np.zeros((n, n))\n    s = rng.integers(5, 11)                 # size in pixels\n    x0 = rng.integers(0, n - s + 1); y0 = rng.integers(0, n - s + 1)\n    yy, xx = np.mgrid[0:n, 0:n] + 0.5\n    cx, cy, r = x0 + s / 2, y0 + s / 2, s / 2\n    if kind == 0:\n        d = np.hypot(xx - cx, yy - cy)\n        m = d <= r if filled else abs(d - r + 0.5) <= 0.6\n    elif kind == 1:\n        inside = (xx >= x0) & (xx <= x0 + s) & (yy >= y0) & (yy <= y0 + s)\n        edge = (xx < x0 + 1) | (xx > x0 + s - 1) | (yy < y0 + 1) | (yy > y0 + s - 1)\n        m = inside if filled else inside & edge\n    else:\n        t = (yy - y0) / s                       # 0 at top, 1 at bottom\n        half = t * s / 2\n        inside = (t >= 0) & (t <= 1) & (abs(xx - cx) <= half + 0.3)\n        edge = (abs(abs(xx - cx) - half) <= 0.7) | (yy > y0 + s - 1)\n        m = inside if filled else inside & edge\n    img[m] = 1.0\n    img += rng.normal(0, 0.15, img.shape)          # a little noise\n    return np.clip(img, 0, 1)\ndef make_set(count, seed, filled=False):\n    rng = np.random.default_rng(seed)\n    y = rng.integers(0, 3, count)\n    X = np.stack([draw(k, rng, filled=filled).ravel() for k in y])\n    return X.astype("float32"), y\n'
def file_writer(name, text): return f"open({name!r}, 'w').write({text!r})"
# hand-typed 12x12 drawings: label, then 12 rows
MY_SHAPES = [
("triangle", ["............", ".....#......", "....#.#.....", "....#.#.....", "...#...#....", "...#...#....", "..#.....#...", "..#.....#...", ".#.......#..", ".#########..", "............", "............"]),
("square", ["............", "............", "..#######...", "..#######...", "..#######...", "..#######...", "..#######...", "..#######...", "..#######...", "............", "............", "............"]),
("circle", ["............", "....####....", "...#....#...", "..#......#..", "..#......#..", "..#......#..", "..#......#..", "...#....#...", "....####....", "............", "............", "............"]),
]
def shapes_text(): return "\n".join(l + "\n" + "\n".join(rows) for l, rows in MY_SHAPES) + "\n"


# Unit 8 data: homework tasks written for this course, labelled by subject
TASKS = {
"maths": ["finish the algebra worksheet", "practise long division", "solve ten equations on page 42", "revise times tables", "graph the linear functions",
 "learn the angle rules for triangles", "fractions homework sheet", "simplify the expressions in exercise 3", "work out the area of each shape", "percentages quiz practice",
 "probability questions on dice", "measure angles with a protractor", "factorise the quadratics", "mean median and mode questions", "complete the geometry proofs",
 "convert decimals to fractions", "solve the simultaneous equations", "draw a bar chart of the survey data", "learn the formula for circle area", "ratio and proportion problems",
 "rounding and estimation practice", "multiply the negative numbers", "find the volume of the cuboids", "pythagoras worksheet", "practise mental maths for the test",
 "plot coordinates on the grid", "write the number sequence rules", "algebra test revision", "calculate the perimeter of the garden", "square numbers and square roots"],
"science": ["label a diagram of a plant cell", "write up the experiment results", "learn the parts of the heart", "revise the periodic table", "draw a food web for the pond",
 "explain how magnets work", "research the planets in our solar system", "learn the states of matter", "write a method for the circuit experiment", "photosynthesis revision notes",
 "balance the chemical equations", "measure the speed of a toy car", "learn the bones of the skeleton", "make a poster on the water cycle", "describe how sound travels",
 "test which materials conduct electricity", "learn the life cycle of a frog", "revise acids and alkalis", "draw the digestive system", "explain why the moon has phases",
 "record the temperature of the water every minute", "learn about forces and friction", "classify animals into vertebrates and invertebrates", "write a hypothesis for the plant growth test", "revise atoms and elements",
 "label the layers of the earth", "investigate how light reflects off mirrors", "learn about germs and vaccines", "draw the results graph for the experiment", "revise energy stores and transfers"],
"english": ["read chapter five of the novel", "write a persuasive letter to the council", "learn the spelling list", "write a poem about autumn", "practise using apostrophes",
 "plan a story with a twist ending", "analyse the opening of the play", "find five metaphors in the poem", "write a diary entry as the main character", "revise nouns verbs and adjectives",
 "prepare a speech for class", "write a book review", "learn quotes from macbeth", "proofread my essay for punctuation", "write a newspaper report",
 "practise reading aloud", "summarise the article in a paragraph", "use speech marks correctly", "describe a setting using the five senses", "compare two poems about war",
 "write an argument for and against school uniform", "learn the meanings of the vocabulary words", "finish my short story", "identify the themes of the novel", "write instructions for making toast",
 "practise handwriting", "write a character profile of the villain", "learn about similes and personification", "edit the second draft of my essay", "read twenty pages of my reading book"],
"history": ["learn the dates of world war two", "write about life in a medieval castle", "research the ancient egyptians", "revise the causes of world war one", "make a timeline of the tudors",
 "explain why the romans built roads", "write about the industrial revolution", "learn about the battle of hastings", "research a famous explorer", "compare life in ancient greece and today",
 "write a source analysis on the propaganda poster", "learn the six wives of henry the eighth", "describe the role of women in the war", "research the history of our town", "explain the fall of the roman empire",
 "revise the cold war", "write about the civil rights movement", "learn the kings and queens of england", "research the vikings", "explain the causes of the french revolution",
 "make a fact file on the aztecs", "write about evacuees in world war two", "revise the great fire of london", "learn about the black death", "research the space race",
 "write about the suffragettes", "explain how the pyramids were built", "revise the slave trade and abolition", "learn about the stone age", "describe life in victorian times"],
}
def task_rows():
    import random
    rows = [[t, s] for s, ts in TASKS.items() for t in ts]
    random.Random(8).shuffle(rows); return rows
TASKS_NEW = [("revise for my maths exam on friday", "maths"), ("learn the parts of a flower", "science"), ("write a letter to my favourite author", "english"),
 ("research the history of the olympics", "history"), ("practise the 7 times table", "maths"), ("write up the volcano experiment", "science"),
 ("read the next chapter of my book", "english"), ("learn about the great wall of china", "history"), ("work out the angles in the shapes", "maths"),
 ("learn the names of the bones in the hand", "science"), ("write a poem using rhyme", "english"), ("make a poster about world war one", "history"),
 ("do the fractions homework", "maths"), ("explain how plants drink water", "science"), ("plan my essay about the play", "english"), ("research ancient rome", "history")]
