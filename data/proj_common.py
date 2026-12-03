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
