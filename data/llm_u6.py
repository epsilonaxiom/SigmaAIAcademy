from llm_common import COURSE, UNITS, helpers, verify
from llm_u5 import DATA, NET, EST, FIT, GOOD
META = dict(
 slug="llm_u6", course=COURSE, unit_no=6, unit="Generating Text: Sampling and Decoding", units=UNITS,
 title="Large Language Models, Unit 6: Temperature, Top-k and Top-p Sampling Explained",
 summary="How does a language model choose its next token? In this unit you take the small GPT you trained in Unit 5 and change the way it writes, without training it again. Start with greedy decoding and see why it repeats itself. Add temperature and watch the same model go from cautious to chaotic. Build top-k and top-p (nucleus) sampling from scratch in PyTorch, measure how many correct and how many different sentences each setting produces, and combine them into the generation function that real language models use, with a stop token and a length limit. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program. Every program shown has been run, and the output on screen is its real output.",
 prev="Large Language Models, Unit 5: Building a Small GPT", next="Large Language Models, Unit 7: Pretraining, Fine-Tuning and Prompts",
 tags="temperature sampling, top-k sampling, top-p sampling, nucleus sampling, greedy decoding, text generation, LLM temperature explained, decoding strategies, softmax temperature, how LLMs generate text, GPT sampling, large language models, LLM course, how ChatGPT works, PyTorch, Sigma AI Academy",
 hashtags="#LLM #GPT #Sampling",
 thumb=("LANGUAGE MODELS  ·  UNIT 6", "TOP-K", "TOP-P", "and temperature, explained"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
TRAIN = ["torch.manual_seed(0)", "model = GPT(V, 32, 4, 2, 48)", "fit(model, 2500, show=False)", 'torch.save(model.state_dict(), "gpt.pt")']
LD = ["model = GPT(V, 32, 4, 2, 48)", 'model.load_state_dict(torch.load("gpt.pt"))']
SC = ["@torch.no_grad()", "def scores(model, text):", "    ids = [stoi[c] for c in text[-model.T:]]", "    return model(torch.tensor([ids]))[0, -1]"]
SHOW = ["def show(s, n):", "    top = F.softmax(s, dim=-1).topk(n)", "    for v, i in zip(top.values, top.indices):", "        v = round(v.item(), 2)", "        print(repr(chars[i]), v)"]
WR = ["@torch.no_grad()", "def write(model, start, n, pick):", "    text = start", "    for _ in range(n):", "        s = scores(model, text)", "        text += chars[pick(s)]", "    return text"]
GR = ["def greedy(s):", "    return s.argmax()"]
REP = ["def report(pick):", "    torch.manual_seed(1)", '    out = write(model, "\\n", 2000, pick)', '    out = out.split("\\n")[1:-1]', "    ok = [s for s in out if s in good]", "    print(len(out), len(ok), len(set(ok)))"]
SA = ["def sample(s, temp=1.0):", "    p = F.softmax(s / temp, dim=-1)", "    return torch.multinomial(p, 1)"]
TK = ["def top_k(s, k):", "    kth = s.topk(k).values[-1]", "    return s.masked_fill(s < kth, -torch.inf)"]
TP = ["def top_p(s, p):", "    probs = F.softmax(s, dim=-1)", "    probs, order = probs.sort(descending=True)", "    before = probs.cumsum(0) - probs", "    cut = order[before >= p]", "    return s.index_fill(0, cut, -torch.inf)"]
PICK = ["def pick(s, temp=1.0, k=None, p=None):", "    if temp == 0:", "        return s.argmax()", "    s = s / temp", "    if k:", "        s = top_k(s, k)", "    if p:", "        s = top_p(s, p)", "    probs = F.softmax(s, dim=-1)", "    return torch.multinomial(probs, 1)"]
COMP = ["@torch.no_grad()", "def complete(model, start, choose, limit=60):", "    text = start", "    while len(text) < limit:", "        c = chars[choose(scores(model, text))]", '        if c == "\\n":', "            break", "        text += c", "    return text"]
BASE = DATA + NET + GOOD + LD
L1 = BASE + SC + SHOW + WR + GR + REP
L2 = L1 + SA
L3 = L2 + TK
L4 = L3 + TP

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Large Language Models, Unit 6: generating text.",
 "In Unit 5, you built a GPT and trained it. In this unit, you won't train anything. You'll change only how the model chooses its next token, and you'll see how much that one step matters.",
 "First, from scores to a choice.",
 "Then temperature.",
 "Top k.",
 "Top p.",
 "And how these settings are used in practice.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 6: Generating Text",
 topics=["1  From scores to a choice", "2  Temperature", "3  Top k", "4  Top p", "5  Settings in practice"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "From Scores to a Choice", "the last step of every prediction",
 ["Lesson 1. From scores to a choice.", "A language model does not produce text. It produces scores. Something else has to turn those scores into a decision."], "Lesson 1: From scores to a choice")
add("bullets", ["Let's remember where we are.",
 "Our GPT reads some text, and gives a score to every token that could come next.",
 "In Unit 5, we turned the scores into probabilities, and drew the next token at random.",
 "That worked, but not perfectly. Of forty-seven sentences, nine contained a mistake.",
 "The method that turns scores into a choice is called a decoding strategy. In this unit, we keep the model exactly as it is, and change only the strategy."],
 ch="Where we are", head="Where we are",
 items=["The model gives a score to every token", "Unit 5: draw at random from the probabilities", "Result: 9 of 47 sentences had a mistake", "Decoding strategy: how the choice is made"])
code("Load the GPT from Unit 5", ["Create the model with the same five numbers as in Unit 5.",
 "Load the weights that we saved after training.",
 "And check it. The validation loss is zero point two one one, the same as before. This is our model."],
 LD + ["print(estimate(model, val))"],
 ["0.211"],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [2], "out": 1}], ch="Load the GPT", pre=DATA + NET + EST + FIT + TRAIN)
code("Scores for the next character", ["A small function, scores. It takes a text, keeps the last T characters, and turns them into ids.",
 "It returns the model's scores at the last position.",
 "Ask the model: a sentence begins with the word the, and a space. What comes next?",
 "We get twenty-five scores: one for each character in the vocabulary."],
 SC + ['s = scores(model, "\\nthe ")', "print(s.shape)"],
 ["torch.Size([25])"],
 [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4]}, {"hl": [5], "out": 1}], ch="Scores for the next character", pre=BASE)
code("From scores to probabilities", ["A second helper, show, turns scores into probabilities with soft max, and takes the n most likely characters.",
 "It prints each one with its probability.",
 "So, what comes after the word the?",
 "C, with a probability of zero point three four. K, zero point two five. D, zero point two three. F, zero point one seven. Those are the cat, the king, the dog and the fox. All four are correct. And M, with one percent, is not: no sentence in the text begins with the M."],
 SHOW + ["show(s, 5)"],
 ["'c' 0.34", "'k' 0.25", "'d' 0.23", "'f' 0.17", "'m' 0.01"],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [5]}, {"hl": [5], "out": 5}], ch="From scores to probabilities", pre=BASE + SC + ['s = scores(model, "\\nthe ")'])
add("flow", ["So every step of writing has the same shape.",
 "The model gives scores.",
 "We may adjust the scores. That is where temperature, top k and top p will go.",
 "We turn them into probabilities, and pick one token.",
 "We add it to the text, and repeat."],
 ch="One step of writing", head="One step of writing", steps=["Scores from\nthe model", "Adjust\nthe scores", "Pick\none token", "Add it,\nand repeat"], note="This unit is about the two middle boxes", at=[1, 2, 3, 4, 4])
add("bullets", ["The simplest strategy has a name: greedy decoding.",
 "Always take the token with the highest score.",
 "It is simple, and it gives the same text every time.",
 "It never picks an unlikely token, so it makes few spelling mistakes.",
 "But there is a price, and we are about to see it. Before we do, make a guess: if a model always takes its favourite token, what will its second sentence look like?"],
 ch="Greedy decoding", head="Greedy decoding",
 items=["Always take the highest score", "Same input, same text, every time", "Never picks an unlikely token", "But there is a price"])
code("The write function", ["Here is the writing loop for this unit. It receives one extra thing: pick, a function that makes the choice.",
 "Start from the given text. Then, n times,",
 "get the scores for the text so far,",
 "let pick choose a token, and add its character.",
 "And greedy is the first pick function. Arg max returns the position of the highest score. Everything else in this unit is a different pick function. The loop stays the same."],
 WR + GR, [],
 [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [5, 6]}, {"hl": [7, 8]}], ch="The write function", pre=BASE + SC)
worked(1, "let greedy write", "Let the model write with greedy\ndecoding. How many of its sentences are\ncorrect, and how many are different?", "write, greedy, report",
 ["Let's work through an example. We'll let the model write with greedy decoding.",
  "Then we'll count its sentences: how many are correct, and how many are different from each other."])
code("Greedy writing", ["Start from a new line, and let greedy write one hundred and thirty-two characters.",
 "The cat wants a green door near the garden.",
 "And again. And again. Greedy decoding has no randomness, so after the same beginning it always makes the same choices. The model knows three hundred and sixty sentences, and greedy shows us one."],
 ['out = write(model, "\\n", 132, greedy)', "print(out.strip())"],
 ["the cat wants a green door near the garden.", "the cat wants a green door near the garden.", "the cat wants a green door near the garden."],
 [{"hl": [0, 1]}, {"hl": [1], "out": 1}, {"hl": [1], "out": 3}], ch="Greedy writing", pre=L1)
code("A report for any strategy", ["To compare strategies fairly, we need one measurement. The function report takes a pick function.",
 "It fixes the random seed, and writes two thousand characters.",
 "It splits the text into sentences, and keeps the ones that are in the set good: the three hundred and sixty correct sentences from Unit 5.",
 "It prints three numbers: sentences written, correct sentences, and different correct sentences.",
 "For greedy: forty-five written, forty-five correct, and one different sentence. Perfect quality, and no variety at all."],
 REP + ["report(greedy)"],
 ["45 45 1"],
 [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5]}, {"hl": [6], "out": 1}], ch="A report for any strategy", pre=BASE + SC + SHOW + WR + GR)
add("table", ["Step by step.",
 "Greedy wrote forty-five sentences.",
 "All forty-five are correct.",
 "But there is only one different sentence among them.",
 "Compare that with Unit 5, where we drew at random: thirty-eight correct sentences out of forty-seven, and thirty-seven different ones. These are the two things we want at the same time: quality, and variety."],
 ch="Step by step", head="Step by step: greedy against random drawing", cols=["", "Greedy", "Random draw"], widths=[5.6, 3.2, 3.4],
 rows=[["Sentences written", "45", "47"], ["Correct", "45", "38"], ["Different correct ones", "1", "37"]])
tips(["Result: greedy is correct, and repeats itself", "Tip: measure quality and variety together", "Tip: fix the seed when you compare"],
 ["The result: greedy decoding is correct, and repeats itself.",
  "A tip. Always measure quality and variety together. Either one alone is easy to get.",
  "Another tip. When you compare two strategies, fix the random seed, so that the strategy is the only difference."])
mistakes(["Thinking the model produces text", "Calling greedy the safe choice", "Judging a strategy by one sentence"],
 ["Three mistakes to avoid.", "First, thinking that the model produces text. It produces scores. The text depends on how you choose.",
  "Second, calling greedy the safe choice. It is safe for a single sentence, and useless when you need more than one answer.",
  "Third, judging a strategy by one sentence. Count over many."])
practice("You run greedy decoding twice from the\nsame start. How do the two texts differ?",
 "They don't. Greedy has no randomness,\nso the two texts are identical.",
 ["Your turn.", "You run greedy decoding twice, from the same start. How do the two texts differ?", "Pause and think.",
  "They don't differ at all.", "Greedy has no randomness. The same start gives the same scores, and the same scores give the same choice, every time."], a_at=3)

# ---------------- Lesson 2
section(2, "Temperature", "how bold the model is",
 ["Lesson 2. Temperature.", "Temperature is one number that moves a model smoothly between cautious and wild."], "Lesson 2: Temperature")
add("bullets", ["The idea is small. Before the soft max, divide every score by a number, called the temperature.",
 "With a temperature below one, the scores move further apart. The favourite becomes even more likely.",
 "With a temperature above one, the scores move closer together. Unlikely tokens get a real chance.",
 "A temperature of exactly one changes nothing. That is what we used in Unit 5.",
 "And as the temperature goes toward zero, the favourite takes everything. That is greedy decoding again."],
 ch="The idea of temperature", head="Temperature: divide the scores",
 items=["Divide the scores by the temperature", "Below 1: sharper, more cautious", "Above 1: flatter, more adventurous", "Exactly 1: no change", "Near 0: the same as greedy"])
add("bullets", ["Why is it called temperature? The word comes from physics.",
 "In a cold material, the particles barely move. Everything settles into its most stable arrangement.",
 "Heat it, and the particles jump around. Unlikely arrangements start to appear.",
 "The formula that describes this in physics has the same shape as our soft max, with the temperature in the same place.",
 "So a cold model settles on its favourite token, and a hot model jumps around."],
 ch="Why temperature?", head="Why is it called temperature?",
 items=["The word comes from physics", "Cold: particles settle, little movement", "Hot: particles jump around", "Same formula, same place for T", "Cold model: favourite. Hot model: jumps"])
code("Temperature by hand", ["Let's try it on three scores: two, one and zero.",
 "For three temperatures, divide the scores, and apply soft max.",
 "At a temperature of one, the probabilities are zero point six seven, zero point two four, and zero point zero nine.",
 "At one half, the scores become four, two and zero. The first token rises to zero point eight seven, and the last one falls under two percent.",
 "At two, the scores become one, one half and zero. Now the three are much closer: zero point five one, zero point three one, and zero point one nine. The order never changes. Only the gaps do."],
 ["s = torch.tensor([2.0, 1.0, 0.0])", "for temp in (1.0, 0.5, 2.0):", "    p = F.softmax(s / temp, dim=-1)", "    print(temp, p)"],
 ["1.0 tensor([0.6652, 0.2447, 0.0900])", "0.5 tensor([0.8668, 0.1173, 0.0159])", "2.0 tensor([0.5065, 0.3072, 0.1863])"],
 [{"hl": [0]}, {"hl": [1, 2, 3]}, {"hl": [3], "out": 1}, {"hl": [3], "out": 2}, {"hl": [3], "out": 3}], ch="Temperature by hand", pre=["import torch", "import torch.nn.functional as F"])
code("Temperature on real scores", ["Now the real model, after the word the.",
 "At a temperature of one half, the cat rises from zero point three four to zero point four four, and the fox falls from zero point one seven to zero point one one. The wrong letter, M, has disappeared.",
 "At a temperature of two,",
 "the four animals are almost equal, and M has grown from one percent to four. At high temperature, mistakes become likely."],
 ['s = scores(model, "\\nthe ")', "show(s / 0.5, 4)", "show(s / 2.0, 5)"],
 ["'c' 0.44", "'k' 0.25", "'d' 0.2", "'f' 0.11", "'c' 0.26", "'k' 0.23", "'d' 0.21", "'f' 0.19", "'m' 0.04"],
 [{"hl": [0]}, {"hl": [1], "out": 4}, {"hl": [2], "out": 4}, {"hl": [2], "out": 9}], ch="Temperature on real scores", pre=L1)
code("Sampling with a temperature", ["Here is the pick function. Sample takes the scores and a temperature.",
 "It divides, and applies soft max.",
 "And multinomial draws one token at random, according to those probabilities. A token with a probability of zero point three is drawn about three times in ten. With the temperature left at one, this is exactly what we did in Unit 5."],
 SA, [],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [2]}], ch="Sampling with a temperature", pre=L1)
worked(2, "three temperatures", "Let the model write at temperatures of\n0.5, 1 and 2. Compare the correct and\nthe different sentences.", "report, sample",
 ["Let's work through an example. We'll let the model write at three temperatures: one half, one, and two.",
  "And we'll compare the reports."])
code("Three temperatures", ["For each temperature, we hand report a small function that calls sample with that temperature.",
 "At one half: forty-seven sentences, all forty-seven correct, and thirty-six different ones. Compare that with greedy, which had one.",
 "At one: thirty-eight correct. This is the result from Unit 5.",
 "At two: forty-three sentences, and only two of them are correct."],
 ["for temp in (0.5, 1.0, 2.0):", "    report(lambda s: sample(s, temp))"],
 ["47 47 36", "47 38 37", "43 2 2"],
 [{"hl": [0, 1]}, {"hl": [1], "out": 1}, {"hl": [1], "out": 2}, {"hl": [1], "out": 3}], ch="Three temperatures", pre=L2)
code("Reading a temperature of 2", ["Let's read what a temperature of two produces. Fix the seed, and write a hundred and sixty characters.",
 "My sister door neas he forest.",
 "And another line: thesa bird wants an doy boat in the the market. You can still recognise the language, but the model keeps picking letters it considers unlikely, and each bad letter pushes it further off course."],
 ["torch.manual_seed(1)", "hot = lambda s: sample(s, 2.0)", 'out = write(model, "\\n", 160, hot).split("\\n")', "print(out[1])", "print(out[3])"],
 ["my sister door neas he forest.", "thesa bird wants an doy boat in the the market."],
 [{"hl": [0, 1, 2]}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}], ch="Reading a temperature of 2", pre=L2)
add("table", ["Step by step.",
 "A temperature of one half: every sentence correct, and thirty-six different ones.",
 "A temperature of one: more mistakes, and about the same variety.",
 "A temperature of two: almost nothing is correct.",
 "For this model, lowering the temperature removed the mistakes, and cost almost no variety. Raising it only did harm."],
 ch="Step by step", head="Step by step: three temperatures", cols=["Temperature", "Correct", "Different"], widths=[4.4, 3.8, 3.8],
 rows=[["0.5", "47 of 47", "36"], ["1.0", "38 of 47", "37"], ["2.0", "2 of 43", "2"], ["Greedy", "45 of 45", "1"]])
tips(["Result: 0.5 gives 47 of 47, with 36 different", "Tip: temperature changes gaps, not order", "Tip: lower it for facts, raise it for ideas"],
 ["The result: a temperature of one half gives forty-seven correct sentences out of forty-seven, with thirty-six different ones.",
  "A tip. Temperature changes the gaps between the probabilities, never their order. The favourite stays the favourite.",
  "Another tip. Lower the temperature when there is one right answer, as in facts or code. Raise it a little when you want many different ideas."])
mistakes(["Dividing the probabilities, not the scores", "Using a temperature of exactly 0 in the formula", "Thinking high temperature means creative"],
 ["Three mistakes to avoid.", "First, dividing the probabilities instead of the scores. Temperature is applied before the soft max.",
  "Second, putting a temperature of exactly zero into the formula. That divides by zero. Programs treat zero as a special case, and use greedy.",
  "Third, thinking that a high temperature makes a model creative. Past a certain point, it only makes it wrong."])
practice("Two tokens have scores 3 and 1.\nAt which temperature are they closer in\nprobability: 0.5 or 2?",
 "At 2. The scores become 1.5 and 0.5,\na gap of 1 instead of 4 at 0.5.",
 ["Your turn.", "Two tokens have scores three and one. At which temperature are their probabilities closer together: one half, or two?", "Pause and think.",
  "At two.", "Dividing by two gives one point five and zero point five, a gap of one. Dividing by one half gives six and two, a gap of four. A smaller gap means closer probabilities."], a_at=3)

# ---------------- Lesson 3
section(3, "Top k", "cut off the tail",
 ["Lesson 3. Top k.", "Temperature reshapes all the probabilities. Top k does something more direct: it removes the unlikely tokens completely."], "Lesson 3: Top k")
add("bullets", ["Why do mistakes happen at all, at a temperature of one?",
 "After the word the, the wrong letter M has a probability of one percent. That looks harmless.",
 "But the model writes two thousand characters, and there is a small risk at every one of them.",
 "Many small risks add up. And one wrong letter can spoil a whole sentence.",
 "Top k is a simple cure: keep the k tokens with the highest scores, and give all the others no chance at all."],
 ch="The problem of the tail", head="The problem of the tail",
 items=["A wrong letter: only 1 percent", "But 2,000 characters, 2,000 small risks", "Small risks add up", "One wrong letter spoils a sentence", "Top k: keep the best k, drop the rest"])
code("The top_k function", ["Top k takes the scores, and k.",
 "It finds the k highest scores, and remembers the smallest of them.",
 "Every score below that one is replaced by minus infinity. After soft max, minus infinity becomes a probability of zero. That is the same trick as the mask in Unit 4.",
 "Try it after the word the, with k equal to three.",
 "Three characters are left: C, K and D, and their probabilities have grown to fill the space. The wrong letter M is gone. But so is F. With k equal to three, the fox has been cut off, although it was a perfectly good choice."],
 TK + ['s = scores(model, "\\nthe ")', "show(top_k(s, 3), 3)"],
 ["'c' 0.41", "'k' 0.31", "'d' 0.28"],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [2]}, {"hl": [3, 4]}, {"hl": [4], "out": 3}], ch="The top_k function", pre=L2)
code("The same k in another place", ["Now a different moment. The sentence so far is: the fox sees a.",
 "Here the model is almost sure. A space, with zero point nine three, or the letter N, for an old clock.",
 "But top k still keeps three characters. The third one, I, makes no sense here, and it stays in the game. A fixed k is too small in one place, and too large in another."],
 ['s = scores(model, "\\nthe fox sees a")', "show(top_k(s, 3), 3)"],
 ["' ' 0.93", "'n' 0.07", "'i' 0.0"],
 [{"hl": [0]}, {"hl": [1], "out": 2}, {"hl": [1], "out": 3}], ch="The same k in another place", pre=L3)
worked(3, "three values of k", "Let the model write with k = 1, k = 3\nand k = 25. What does each value do?", "report, sample, top_k",
 ["Let's work through an example. We'll let the model write with three values of k: one, three, and twenty-five.",
  "Before we run it, try to guess what k equal to one will do."])
code("Three values of k", ["For each k, the pick function first filters the scores with top k, and then samples from what is left.",
 "With k equal to one, only the favourite survives. Forty-five, forty-five, one: that is greedy decoding.",
 "With k equal to three: forty correct sentences out of forty-seven, a little better than the thirty-eight without a filter.",
 "And with k equal to twenty-five, the whole vocabulary is kept, so nothing changes. The numbers are exactly those of plain sampling."],
 ["for k in (1, 3, 25):", "    report(lambda s: sample(top_k(s, k)))"],
 ["45 45 1", "47 40 35", "47 38 37"],
 [{"hl": [0, 1]}, {"hl": [1], "out": 1}, {"hl": [1], "out": 2}, {"hl": [1], "out": 3}], ch="Three values of k", pre=L3)
add("table", ["Step by step.",
 "K equal to one is greedy decoding.",
 "K equal to three removes some mistakes, and loses a little variety.",
 "K equal to the vocabulary size is no filter at all.",
 "So top k helps, but only a little here. The reason is the one we saw: the right number of choices is four in one place, and one in another, and k cannot be both. What we want is a cut that moves: wide where the model has many good options, and narrow where it has one. That is the next lesson."],
 ch="Step by step", head="Step by step: three values of k", cols=["k", "Correct", "Different"], widths=[4.4, 3.8, 3.8],
 rows=[["1", "45 of 45", "1"], ["3", "40 of 47", "35"], ["25 (everything)", "38 of 47", "37"]])
tips(["Result: k = 3 gives 40 of 47", "Tip: k = 1 is greedy decoding", "Tip: real models use k around 40 or 50"],
 ["The result: with k equal to three, forty of forty-seven sentences are correct.",
  "A tip. K equal to one is another way of saying greedy decoding.",
  "Another tip. Our vocabulary has twenty-five characters. A real model has tens of thousands of tokens, and typical values of k are around forty or fifty."])
mistakes(["Setting removed scores to 0", "Forgetting that soft max rescales", "Expecting one k to fit every position"],
 ["Three mistakes to avoid.", "First, setting the removed scores to zero. A score of zero is not a probability of zero. Use minus infinity.",
  "Second, forgetting that soft max rescales what is left. The probabilities of the survivors go up, so that they add to one.",
  "Third, expecting one value of k to fit every position."])
practice("A model has 50,000 tokens and you set\nk = 50,000. What does top k change?",
 "Nothing. Every token is kept, so it is\nplain sampling.",
 ["Your turn.", "A model has fifty thousand tokens, and you set k to fifty thousand. What does top k change?", "Pause and think.",
  "Nothing.", "Every token is kept, so this is plain sampling. We saw the same thing with k equal to twenty-five."], a_at=3)

# ---------------- Lesson 4
section(4, "Top p", "a cut that adapts",
 ["Lesson 4. Top p.", "Top p fixes the weakness of top k. Instead of a fixed number of tokens, it keeps a fixed amount of probability."], "Lesson 4: Top p")
add("bullets", ["Here is the idea. Sort the tokens from the most likely to the least likely.",
 "Go down the list, and add up the probabilities.",
 "Keep tokens until the sum reaches p, for example zero point nine. Drop everything after that.",
 "When the model is sure, one or two tokens are enough to reach p. When it is unsure, many tokens are kept.",
 "This method is also called nucleus sampling. The tokens that are kept are the nucleus."],
 ch="The idea of top p", head="Top p: keep a share of the probability",
 items=["Sort from most to least likely", "Add up the probabilities", "Keep tokens until the sum reaches p", "Sure: few tokens. Unsure: many", "Also called nucleus sampling"])
add("table", ["Let's do it by hand, after the word the, with p equal to zero point nine.",
 "C has zero point three four. Nothing comes before it, so it is kept.",
 "K has zero point two five. The sum before it is zero point three four, which is below zero point nine. Kept.",
 "D. The sum before it is zero point five nine. Kept.",
 "F. The sum before it is zero point eight two, still below zero point nine. Kept. So this time, the fox survives.",
 "M. The sum before it is zero point nine nine. We already have our ninety percent, so M is dropped, and so is everything after it."],
 ch="Top p by hand", head="Top p by hand, with p = 0.9", cols=["Character", "Probability", "Sum before it", "Keep?"], widths=[3.0, 3.0, 3.4, 2.6],
 rows=[["c", "0.34", "0.00", "Yes"], ["k", "0.25", "0.34", "Yes"], ["d", "0.23", "0.59", "Yes"], ["f", "0.17", "0.82", "Yes"], ["m", "0.01", "0.99", "No"]])
code("The top_p function", ["Top p takes the scores, and p.",
 "Turn the scores into probabilities.",
 "Sort them from the largest to the smallest. Order remembers which token each one belongs to.",
 "For every token, compute the sum of the probabilities before it: the running sum, minus the token's own probability.",
 "The tokens to cut are those where that sum has already reached p.",
 "And their scores are set to minus infinity, just as in top k."],
 TP, [],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [4]}, {"hl": [5]}], ch="The top_p function", pre=L3)
code("How many tokens are kept?", ["Let's count how many characters top p keeps, at three moments of a sentence.",
 "For each text, filter the scores, and count the ones that are not minus infinity.",
 "After the word the: four. The four animals.",
 "After the fox: five. Those are the first letters of the five verbs.",
 "And after the fox sees a: one. The model is sure, so a single character is enough. The same p gave us four, five and one. That is what a fixed k could not do."],
 ['texts = ["\\nthe ", "\\nthe fox ",', '         "\\nthe fox sees a"]', "for text in texts:", "    s = top_p(scores(model, text), 0.9)", "    print((s > -torch.inf).sum().item())"],
 ["4", "5", "1"],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [4], "out": 1}, {"hl": [4], "out": 2}, {"hl": [4], "out": 3}], ch="How many tokens are kept?", pre=L4)
worked(4, "two values of p", "Let the model write with p = 0.5 and\np = 0.9. Compare the correct and the\ndifferent sentences.", "report, sample, top_p",
 ["Let's work through an example. We'll let the model write with two values of p: zero point five, and zero point nine.",
  "And we'll compare the reports."])
code("Two values of p", ["The pick function filters the scores with top p, and samples from what is left.",
 "With p equal to zero point five: forty-seven correct sentences out of forty-seven, but only seventeen different ones. Half of the probability is a small nucleus, so the model stays close to its favourites.",
 "With p equal to zero point nine: forty-five correct out of forty-seven, and thirty-eight different ones. That is the most variety we have seen, with only two mistakes."],
 ["for p in (0.5, 0.9):", "    report(lambda s: sample(top_p(s, p)))"],
 ["47 47 17", "47 45 38"],
 [{"hl": [0, 1]}, {"hl": [1], "out": 1}, {"hl": [1], "out": 2}], ch="Two values of p", pre=L4)
add("table", ["Step by step.",
 "P equal to zero point five: all correct, little variety.",
 "P equal to zero point nine: almost all correct, and a lot of variety.",
 "Compare it with top k at three: more correct sentences, and more different ones.",
 "Top p wins on both counts, because it keeps few tokens where the model is sure, and many where several answers are good."],
 ch="Step by step", head="Step by step: top p against top k", cols=["Setting", "Correct", "Different"], widths=[4.4, 3.8, 3.8],
 rows=[["Top p, 0.5", "47 of 47", "17"], ["Top p, 0.9", "45 of 47", "38"], ["Top k, 3", "40 of 47", "35"]])
tips(["Result: p = 0.9 gives 45 of 47, 38 different", "Tip: top p adapts to how sure the model is", "Tip: 0.9 to 0.95 is a common choice"],
 ["The result: with p equal to zero point nine, forty-five of forty-seven sentences are correct, and thirty-eight are different.",
  "A tip. Top p adapts to how sure the model is. That is its whole advantage.",
  "Another tip. Values from zero point nine to zero point nine five are a common choice."])
mistakes(["Dropping the token that crosses p", "Thinking p = 0.9 keeps 90% of the tokens", "Setting p = 1 and expecting a filter"],
 ["Three mistakes to avoid.", "First, dropping the token that crosses the line. The token that takes the sum past p is kept. Otherwise, a model that is ninety-five percent sure would be left with nothing.",
  "Second, thinking that p equal to zero point nine keeps ninety percent of the tokens. It keeps ninety percent of the probability, which is often just one or two tokens.",
  "Third, setting p to one and expecting a filter. That keeps everything."])
practice("The top token has probability 0.95 and\nyou use top p with p = 0.9. How many\ntokens are kept?",
 "One. Before the first token the sum is\n0, so it is kept. Then 0.95 is past 0.9.",
 ["Your turn.", "The most likely token has a probability of zero point nine five, and you use top p with p equal to zero point nine. How many tokens are kept?", "Pause and think.",
  "One.", "Before the first token, the sum is zero, so it is kept. For the second token, the sum before it is already zero point nine five, which is past zero point nine."], a_at=3)

# ---------------- Lesson 5
section(5, "Settings in Practice", "choosing, combining, stopping",
 ["Lesson 5. Settings in practice.", "You now know the three controls. Let's see how they are used together, and what they cannot do."], "Lesson 5: Settings in practice")
add("table", ["Here is everything we have measured, on the same model, with the same seed.",
 "Greedy: correct, with no variety.",
 "Plain sampling: variety, with mistakes.",
 "A lower temperature: all correct, with good variety.",
 "A high temperature: a disaster.",
 "Top k and top p: fewer mistakes, and top p keeps the most variety. No row is the best for every purpose. A setting is a choice between safe and varied."],
 ch="All the results", head="One model, six ways to choose", cols=["Strategy", "Correct", "Different"], widths=[5.0, 3.5, 3.5],
 rows=[["Greedy", "45 of 45", "1"], ["Sampling, temperature 1", "38 of 47", "37"], ["Temperature 0.5", "47 of 47", "36"], ["Temperature 2", "2 of 43", "2"], ["Top k, 3", "40 of 47", "35"], ["Top p, 0.9", "45 of 47", "38"]])
add("bullets", ["These are the same settings you find in real language model services.",
 "Temperature and top p are offered almost everywhere. Top k, in some.",
 "For facts, data and code, people use a low temperature, sometimes zero. A temperature of zero means greedy.",
 "For stories, names and ideas, a higher temperature, up to about one.",
 "And two more settings decide when the writing ends: a maximum number of tokens, and a stop token. When the model produces the stop token, generation is finished."],
 ch="Settings in real systems", head="Settings in real systems",
 items=["Temperature and top p: almost everywhere", "Facts and code: low temperature, even 0", "Stories and ideas: up to about 1", "Maximum tokens: a hard limit", "Stop token: the model says it is done"])
add("bullets", ["This explains something you may have noticed. Ask a chat assistant the same question twice, and you often get two different answers.",
 "The model has not changed between the two questions. Its scores are the same.",
 "But the service samples, with a temperature above zero, so the draws come out differently.",
 "And one different token early on changes everything that follows, because each new token is chosen from the text so far.",
 "That is also why an answer can be right one time, and wrong the next. When it matters, ask again, or check."],
 ch="Same question, different answers", head="Same question, different answers",
 items=["Same model, same scores", "But the next token is drawn at random", "One early difference changes the rest", "Right once, wrong the next time", "When it matters: ask again, or check"])
add("bullets", ["One honest limit. Sampling settings choose among what the model already believes.",
 "They can remove a slip: an unlikely letter, picked by chance.",
 "They cannot repair a wrong belief. If the model gives a high probability to a wrong token, every strategy will pick it.",
 "And they cannot add knowledge that the model does not have.",
 "Better settings make the most of a model. A better model needs better training, and that is the subject of the next unit."],
 ch="What sampling cannot do", head="What sampling cannot do",
 items=["It chooses among the model's beliefs", "It can remove an unlucky slip", "It cannot repair a wrong belief", "It cannot add knowledge", "A better model needs better training"])
worked(5, "temperature and top p together", "Combine a temperature of 0.8 with\ntop p = 0.9. Does the mix beat\neach setting alone?", "sample(top_p(s / 0.8, 0.9))",
 ["Let's work through an example. We'll combine two settings: a temperature of zero point eight, and top p at zero point nine.",
  "Does the mix beat each setting alone?"])
code("Temperature and top p together", ["The pick function, mix, works in the usual order. First the temperature: divide the scores by zero point eight.",
 "Then the filter: top p, at zero point nine.",
 "Then sample from what is left.",
 "Forty-eight sentences, forty-eight correct, and thirty-five different ones. No mistakes, and almost the full variety."],
 ["def mix(s):", "    s = s / 0.8", "    s = top_p(s, 0.9)", "    return sample(s)", "report(mix)"],
 ["48 48 35"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [4], "out": 1}], ch="Temperature and top p together", pre=L4)
add("table", ["Step by step.",
 "Top p alone, at zero point nine: two mistakes, thirty-eight different sentences.",
 "The mix: no mistakes, thirty-five different sentences.",
 "A temperature of one half, alone, did about the same: no mistakes, thirty-six different.",
 "So there is more than one good answer, and that is normal. In practice, you pick a reasonable setting, measure, and adjust."],
 ch="Step by step", head="Step by step: the mix", cols=["Setting", "Correct", "Different"], widths=[5.4, 3.3, 3.3],
 rows=[["Top p 0.9", "45 of 47", "38"], ["Temperature 0.8 + top p 0.9", "48 of 48", "35"], ["Temperature 0.5", "47 of 47", "36"]])
tips(["Result: the mix gives 48 of 48, 35 different", "Tip: temperature first, then the filter", "Tip: change one setting at a time"],
 ["The result: the mix gives forty-eight correct sentences out of forty-eight, with thirty-five different ones.",
  "A tip. The usual order is temperature first, then the filter, then the draw.",
  "Another tip. Change one setting at a time. If you move the temperature and top p together, you cannot tell which one helped."])
mistakes(["Using a low temperature and a low p together", "Blaming the settings for missing knowledge", "Forgetting a length limit"],
 ["Three mistakes to avoid.", "First, using a very low temperature together with a very low p. Both remove variety, and together they bring you back to greedy.",
  "Second, blaming the settings for missing knowledge. If the model does not know something, no temperature will help.",
  "Third, forgetting a length limit. A model that never produces its stop token would write forever."])
practice("You need the same answer every time\nyou ask the same question. Which\nsetting do you choose?",
 "Temperature 0: greedy decoding, which\nhas no randomness.",
 ["Your turn.", "You need the same answer every time you ask the same question. Which setting do you choose?", "Pause and think.",
  "A temperature of zero.", "That is greedy decoding. It has no randomness, so the same question always gives the same answer."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 6 together.", "Here is a complete text generator, with every setting from this unit, in four parts."],
 ch="Putting it all together: a complete generator", tag="Putting it all together", color="#ffd166", title="A Complete Generator", sub="scores, filters, pick, complete")
add("flow", ["Here is the plan.",
 "The model, and its scores.",
 "The two filters: top k and top p.",
 "One pick function, with all the settings.",
 "And a function that completes a sentence, and knows when to stop."],
 ch="The plan", head="The plan", steps=["1. Scores", "2. Filters", "3. Pick", "4. Complete"], note="The model is the GPT from Unit 5, unchanged", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: the scores", ["Part one. The model is the GPT from Unit 5, with its saved weights.",
 "And scores returns what the model thinks about the next character."],
 LD + SC, [],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4, 5]}], ch="Part 1: the scores", pre=DATA + NET)
code("The complete program, part 2: the filters", ["Part two: the filters, exactly as in lessons 3 and 4. Top k keeps the k highest scores.",
 "Top p keeps the most likely tokens, until their probabilities add up to p."],
 TK + TP, [],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5, 6, 7, 8]}], ch="Part 2: the filters", pre=BASE + SC)
code("The complete program, part 3: pick", ["Part three: one pick function, with a temperature, a k, and a p.",
 "A temperature of zero is the special case: greedy.",
 "Otherwise, divide the scores by the temperature.",
 "If a k was given, apply top k. If a p was given, apply top p.",
 "Then soft max, and draw one token."],
 PICK, [],
 [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3]}, {"hl": [4, 5, 6, 7]}, {"hl": [8, 9]}], ch="Part 3: pick", pre=BASE + SC + TK + TP, maxh=5.6)
code("The complete program, part 4: complete", ["Part four. Complete takes the start of a sentence, and a function that chooses.",
 "It adds characters while the text is shorter than a limit. That is the maximum length.",
 "And if the chosen character is a new line, it stops. In our text, the new line plays the role of the stop token: it is how the model says that the sentence is finished."],
 COMP, [],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4, 7, 8]}, {"hl": [5, 6]}], ch="Part 4: complete", pre=BASE + SC + TK + TP + PICK, maxh=5.6)
code("Run it", ["Now use it. Choose with a temperature of zero point eight and top p at zero point nine, and complete the fox, three times.",
 "The fox wants a big cake in the forest.",
 "The fox sees a red ball near the forest. The fox sees a big cake in the forest. Three sentences, all correct, each ending in the forest."],
 ["torch.manual_seed(0)", "choose = lambda s: pick(s, temp=0.8, p=0.9)", "for _ in range(3):", '    print(complete(model, "the fox ", choose))'],
 ["the fox wants a big cake in the forest.", "the fox sees a red ball near the forest.", "the fox sees a big cake in the forest."],
 [{"hl": [0, 1, 2, 3]}, {"hl": [3], "out": 1}, {"hl": [3], "out": 3}], ch="Run it", pre=BASE + SC + TK + TP + PICK + COMP)
code("Run it cold", ["Now the cold setting: a temperature of zero, twice.",
 "The fox sees a big cake in the forest.",
 "And the same sentence again. At every step, greedy took the favourite. One model, and one function. The settings decide whether it surprises you, or repeats itself."],
 ["cold = lambda s: pick(s, temp=0)", "for _ in range(2):", '    print(complete(model, "the fox ", cold))'],
 ["the fox sees a big cake in the forest.", "the fox sees a big cake in the forest."],
 [{"hl": [0, 1, 2]}, {"hl": [2], "out": 1}, {"hl": [2], "out": 2}], ch="Run it cold", pre=BASE + SC + TK + TP + PICK + COMP)
add("bullets", ["Let's collect the unit in four lines.",
 "A model gives scores. A decoding strategy turns them into a choice.",
 "Temperature divides the scores: low is cautious, high is wild, and zero is greedy.",
 "Top k keeps a fixed number of tokens. Top p keeps a fixed share of the probability, and adapts.",
 "And settings choose among what the model believes. They cannot teach it anything new."],
 ch="The unit in four lines", head="The unit in four lines",
 items=["Scores in, a decoding strategy chooses", "Temperature: cautious, wild, or greedy at 0", "Top k: fixed count. Top p: adapts", "Settings choose. They cannot teach"])
practice("Your model's stories all begin with the\nsame sentence. Which setting would you\nchange first, and in which direction?",
 "Raise the temperature (or top p):\nthe choices are too narrow.",
 ["One last question.", "Your model's stories all begin with the same sentence. Which setting would you change first, and in which direction?", "Pause and think.",
  "Raise the temperature, or raise top p.", "Identical beginnings mean that the choices are too narrow. A higher temperature, or a larger nucleus, lets other good tokens through."], a_at=3)
add("outro", ["That's Unit 6. You've changed how a GPT writes, without training it again.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, Unit 7: pretraining, fine-tuning and prompts. You'll see how one model is first trained on general text, then adapted to a task, and how a prompt steers it."], next="Next: Unit 7, Pretraining and Fine-Tuning")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
