from llm_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="llm_u1", course=COURSE, unit_no=1, unit="What Is a Language Model?", units=UNITS,
 title="Large Language Models, Unit 1: What Is a Language Model? Build One from Scratch in Python",
 summary="Start the Large Language Models course here. A language model does one thing: it predicts the next word. In this unit you build a complete language model from scratch in plain Python, and it is small enough to understand completely. Turn text into words and pairs, count which word follows which, turn the counts into probabilities, and generate new sentences by sampling. Then learn how language models are scored, with loss and perplexity, see why unseen word pairs are a problem, and rebuild the very same model as a tiny neural network in PyTorch, trained with the loop from the Deep Learning course. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program. Every program shown has been run, and its real output is on screen.",
 prev="Deep Learning and Neural Networks, Unit 8: A Complete Deep Learning Project", next="Large Language Models, Unit 2: Tokens and Tokenization",
 tags="large language models, LLM course, what is a language model, how ChatGPT works, next word prediction, bigram model, n-gram language model, language model from scratch, perplexity, cross entropy loss, text generation Python, sampling, PyTorch language model, LLM for beginners, Sigma AI Academy",
 hashtags="#LLM #LanguageModels #AI",
 thumb=("LANGUAGE MODELS  ·  UNIT 1", "NEXT", "WORD", "your first language model"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
TEXT = ['text = ("the cat sat on the mat . "', '        "the dog sat on the rug . "', '        "the cat saw the dog . "', '        "the dog saw the cat . "', '        "the cat ran to the mat . "', '        "the dog ran to the rug .")', "words = text.split()"]
COUNT = ["from collections import Counter, defaultdict", "counts = defaultdict(Counter)", "for a, b in zip(words, words[1:]):", "    counts[a][b] += 1"]
PROB = ["def prob(a, b):", "    c = counts[a]", "    return c[b] / sum(c.values())"]
GEN = ["import random", "def generate(start, n):", "    out = [start]", "    for _ in range(n):", "        c = counts[out[-1]]", "        nxt = random.choices(", "            list(c), weights=list(c.values()))", "        out.append(nxt[0])", '    return " ".join(out)']
PAIRS = ["def pairs(sentence):", "    w = sentence.split()", "    return list(zip(w, w[1:]))"]
LOSS = ["import math", "def loss(sentence):", "    logs = [math.log(prob(a, b))", "            for a, b in pairs(sentence)]", "    return -sum(logs) / len(logs)"]
BASE = TEXT + COUNT + PROB
IDS = ["import torch", "from torch import nn", "vocab = sorted(set(words))", "stoi = {w: i for i, w in enumerate(vocab)}", "ids = torch.tensor([stoi[w] for w in words])", "x, y = ids[:-1], ids[1:]"]
TRAIN = ["torch.manual_seed(0)", "model = nn.Embedding(11, 11)", "opt = torch.optim.Adam(model.parameters(),", "                       lr=0.1)", "loss_fn = nn.CrossEntropyLoss()", "for epoch in range(301):", "    loss = loss_fn(model(x), y)", "    opt.zero_grad()", "    loss.backward()", "    opt.step()", "    if epoch in (0, 10, 100, 300):", "        print(epoch, round(loss.item(), 3))"]
GENN = ["def generate(start, n):", "    out = [stoi[start]]", "    for _ in range(n):", "        logits = model(torch.tensor(out[-1]))", "        p = torch.softmax(logits, dim=0)", "        nxt = torch.multinomial(p, 1)", "        out.append(nxt.item())", '    return " ".join(vocab[i] for i in out)']

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Large Language Models, Unit 1: what is a language model?",
 "The systems that write essays, answer questions and produce code are all built on one simple idea: predict the next word. In this course, you'll build that idea up, step by step, into a working model of your own. And in this unit, you'll build the smallest language model there is, and understand every part of it.",
 "First, predicting the next word.",
 "Then counting: a bigram model.",
 "Generating text.",
 "Scoring text, with loss and perplexity.",
 "And the same model as a neural network.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 1: What Is a Language Model?",
 topics=["1  Predicting the next word", "2  Counting: a bigram model", "3  Generating text", "4  Scoring text: loss and perplexity", "5  The same model as a neural network"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Predicting the Next Word", "the one job of a language model",
 ["Lesson 1. Predicting the next word.", "Every language model, from the smallest to the largest, has the same job. Let's see what that job is."], "Lesson 1: Predicting the next word")
add("bullets", ["A language model is a program that reads some text, and predicts what comes next.",
 "Give it the words, the cat sat on the. It answers with a probability for every word it knows.",
 "Mat might get a high probability. Rug, a little less. Saw, almost none.",
 "That list of probabilities is the whole output of the model. Nothing more.",
 "A large language model is this same idea, with a very large neural network, trained on a very large amount of text."],
 ch="What a language model is", head="What is a language model?",
 items=["It reads text and predicts what comes next", "The output: a probability for every word", "mat: high   rug: lower   saw: almost none", "Large models: the same job, much bigger"])
add("flow", ["How does predicting one word turn into writing a whole answer? With a loop.",
 "Start with some text.",
 "The model gives a probability for every possible next word.",
 "Pick one of them.",
 "Add it to the text, and go around again. Every sentence a language model has ever written was produced this way: one word at a time."],
 ch="The loop", head="From prediction to writing", steps=["Text\nso far", "Probabilities\nfor the next word", "Pick\none word", "Add it,\nand repeat"], note="One word at a time", at=[1, 2, 3, 4, 4])
add("bullets", ["Why is this simple job so powerful? Because to predict the next word well, you have to know a great deal.",
 "To finish the sentence, the capital of France is, you need a fact.",
 "To finish, she picked up the ball and threw, you need grammar.",
 "To finish, two plus two equals, you need a little arithmetic.",
 "Nobody teaches the model these things one by one. It picks them up, because they all help with the one task it is trained on."],
 ch="Why prediction is enough", head="Why is prediction so powerful?",
 items=["Good prediction needs knowledge", "Facts: The capital of France is ...", "Grammar: she picked up the ball and ...", "All learned from one task"])
add("table", ["Four words will come up again and again in this course, so let's fix them now.",
 "A token is one unit of text that the model reads or writes. In this unit, a token is a word. In Unit 2, tokens will become smaller pieces.",
 "The vocabulary is the list of all the tokens that the model knows.",
 "The context is the text that the model is allowed to look at when it predicts.",
 "And the parameters are the numbers inside the model that are set by training. When people say that a model has billions of parameters, this is what they are counting."],
 ch="Four words to know", head="Four words to know", cols=["Word", "Meaning"], widths=[3.4, 8.8],
 rows=[["Token", "One unit of text (here: a word)"], ["Vocabulary", "All the tokens the model knows"], ["Context", "The text the model can look at"], ["Parameters", "The numbers set by training"]])
worked(1, "text, words and pairs", "Take a tiny text of six sentences.\nSplit it into words, list the vocabulary,\nand make the pairs a model can learn from.", "text, words, vocabulary, pairs",
 ["Let's work through an example. We'll take a tiny text of six sentences, and split it into words.",
  "Then we'll list its vocabulary, and make the pairs of words that a model can learn from."])
code("A tiny text", ["Here is our text. Six short sentences about a cat and a dog. We wrote it ourselves, and it is small on purpose, so that we can check everything by hand.",
 "Each full stop has a space before it, so that it becomes a word of its own.",
 "Split turns the text into a list of words.",
 "There are forty words in all.",
 "The first seven are: the, cat, sat, on, the, mat, and a full stop."],
 TEXT + ["print(len(words))", "print(words[:7])"],
 ["40", "['the', 'cat', 'sat', 'on', 'the', 'mat', '.']"],
 [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [6]}, {"hl": [7], "out": 1}, {"hl": [8], "out": 2}], ch="A tiny text", maxh=5.9)
code("The vocabulary", ["The vocabulary is the set of different words in the text, in sorted order.",
 "There are only eleven. The full stop comes first, and counts as a word.",
 "Whatever this model writes, it will be built from these eleven words. A model can only produce what is in its vocabulary."],
 ["vocab = sorted(set(words))", "print(len(vocab))", "print(vocab[:6])", "print(vocab[6:])"],
 ["11", "['.', 'cat', 'dog', 'mat', 'on', 'ran']", "['rug', 'sat', 'saw', 'the', 'to']"],
 [{"hl": [0]}, {"hl": [1, 2, 3], "out": 3}, {"hl": [1, 2, 3], "out": 3}], ch="The vocabulary", pre=TEXT)
code("Pairs to learn from", ["Now the training examples. Zip the list of words with the same list, moved along by one place.",
 "That gives pairs: a word, and the word that followed it.",
 "The, cat. Cat, sat. Sat, on. On, the.",
 "From forty words, we get thirty-nine pairs. Each pair is one small lesson: after this word, that word came next. Nobody had to label anything. The text is its own answer key."],
 ["pairs = list(zip(words, words[1:]))", "print(pairs[:2])", "print(pairs[2:4])", "print(len(pairs))"],
 ["[('the', 'cat'), ('cat', 'sat')]", "[('sat', 'on'), ('on', 'the')]", "39"],
 [{"hl": [0]}, {"hl": [1, 2], "out": 2}, {"hl": [1, 2], "out": 2}, {"hl": [3], "out": 3}], ch="Pairs to learn from", pre=TEXT)
add("table", ["Step by step.",
 "The text: six sentences.",
 "The words: forty of them, with the full stops.",
 "The vocabulary: eleven different words.",
 "The pairs: thirty-nine examples of a word, and the word that came next."],
 ch="Step by step", head="Step by step: from text to examples", cols=["Step", "Result"], widths=[4.2, 8.0],
 rows=[["Text", "6 sentences"], ["Words", "40, full stops included"], ["Vocabulary", "11 different words"], ["Pairs", "39 examples: word, next word"]])
tips(["Result: 39 training pairs from 40 words", "Tip: the text labels itself", "Tip: keep a first dataset tiny"],
 ["The result: thirty-nine training pairs, from forty words.",
  "A tip. The text labels itself. The right answer for each word is simply the word that follows it.",
  "Another tip. Keep your first dataset tiny, so that you can check every number by hand."])
mistakes(["Thinking the model stores sentences", "Forgetting punctuation is a word too", "Expecting words outside the vocabulary"],
 ["Three mistakes to avoid.", "First, thinking that the model stores whole sentences. It stores what tends to come next.",
  "Second, forgetting that punctuation is a word too. The model has to learn where sentences end.",
  "Third, expecting the model to produce a word that is not in its vocabulary."])
practice("A text has 1,000 words.\nHow many (word, next word) pairs\ndoes it give?",
 "999. Every word except the last\nhas a next word.",
 ["Your turn.", "A text has one thousand words. How many pairs of a word and its next word does it give?", "Pause and think.",
  "Nine hundred and ninety-nine.", "Every word except the last one has a next word."], a_at=3)

# ---------------- Lesson 2
section(2, "Counting: A Bigram Model", "which word follows which?",
 ["Lesson 2. Counting: a bigram model.", "The simplest way to predict the next word is to count what happened before."], "Lesson 2: Counting: a bigram model")
add("bullets", ["A bigram is a pair of neighboring words. A bigram model looks at just one word, the current one, to predict the next.",
 "To build it, go through the text, and for every word, count the words that followed it.",
 "To predict, look up the current word, and turn its counts into probabilities: each count, divided by the total.",
 "That is all. There is no training loop, and no neural network. And yet it is a real language model, with the same input and output as the largest ones."],
 ch="The bigram idea", head="The bigram model",
 items=["Bigram: a pair of neighboring words", "Count what followed each word", "Probability = count / total", "A real language model, in a few lines"])
code("Counting", ["Here is the whole model.",
 "Counts is a dictionary. For each word, it holds a Counter of the words that came next.",
 "Go through the pairs. For the pair a, b, add one to the count of b after a.",
 "Look up the word, the. It was followed by cat four times, mat twice, dog four times, and rug twice.",
 "And the word, sat, was followed by, on, both times."],
 COUNT + ['print(dict(counts["the"]))', 'print(dict(counts["sat"]))'],
 ["{'cat': 4, 'mat': 2, 'dog': 4, 'rug': 2}", "{'on': 2}"],
 [None, {"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4], "out": 1}, {"hl": [5], "out": 2}], ch="Counting", pre=TEXT)
add("bullets", ["Simple as it is, this kind of model did real work for decades.",
 "Models that count short runs of words are called n gram models. A bigram is the case of two.",
 "They suggested the next word on phone keyboards.",
 "And they helped speech recognition systems choose between words that sound alike.",
 "So you are not building a toy. You are building the ancestor of today's language models."],
 ch="N-gram models", head="Counting models did real work",
 items=["n-gram models: count short runs of words", "Next-word suggestions on keyboards", "Choosing words in speech recognition", "The ancestor of today's models"])
worked(2, "from counts to probabilities", "Write a function prob(a, b): the probability\nthat word b follows word a.\nUse it for the words after 'the' and 'cat'.", "count of b after a, divided by the total",
 ["Let's work through an example. We'll write a function that gives the probability that one word follows another.",
  "Then we'll use it for the words that follow, the, and the words that follow, cat."])
code("prob(a, b)", ["The function prob takes two words.",
 "It gets the counts for the first word, and divides the count of the second word by the total.",
 "After, the: cat has a probability of zero point three three. That is four out of twelve.",
 "Mat has zero point one seven. Two out of twelve.",
 "And, sat, has zero. In our text, sat never came straight after the."],
 PROB + ['print(round(prob("the", "cat"), 2))', 'print(round(prob("the", "mat"), 2))', 'print(prob("the", "sat"))'],
 ["0.33", "0.17", "0.0"],
 [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}, {"hl": [5], "out": 3}], ch="prob(a, b)", pre=TEXT + COUNT)
code("A whole row", ["Let's see the whole prediction for one word. For every word that followed, cat, print its probability.",
 "Sat, saw, the full stop, and ran: each has zero point two five. After, cat, the model sees four equally likely choices.",
 "Now the word, on. There is one choice only: the, with a probability of one. In our text, on was always followed by the.",
 "So some words leave the model unsure, and others leave it certain. That is exactly what a good prediction should express."],
 ['for w in counts["cat"]:', '    print(w, prob("cat", w))', 'for w in counts["on"]:', '    print(w, prob("on", w))'],
 ["sat 0.25", "saw 0.25", ". 0.25", "ran 0.25", "the 1.0"],
 [{"hl": [0, 1]}, {"hl": [0, 1], "out": 4}, {"hl": [2, 3], "out": 5}, {"hl": [2, 3], "out": 5}], ch="A whole row", pre=BASE, side=True, maxh=6.2, y=-0.6, csc=1.0)
code("How full is the table?", ["Think of the model as a table: eleven current words, by eleven next words. That is one hundred and twenty-one cells.",
 "Count the cells that are not zero: add up the number of different next words, for every word.",
 "Twenty. Only twenty of the one hundred and twenty-one pairs ever appeared.",
 "The other one hundred and one are zero. Some of those pairs really are bad English. Others are perfectly good, and simply didn't occur in six sentences. The model can't tell the difference, and that will matter in lesson 4."],
 ["filled = sum(len(c) for c in counts.values())", "print(filled)", "print(11 * 11 - filled)"],
 ["20", "101"],
 [None, {"hl": [0]}, {"hl": [1], "out": 1}, {"hl": [2], "out": 2}], ch="How full is the table?", pre=BASE)
add("table", ["Step by step, for the word, the.",
 "It appears twelve times with a next word.",
 "Cat follows four times: a probability of one third.",
 "Dog, the same.",
 "Mat and rug follow twice each: one sixth. The four probabilities add up to one, as probabilities must."],
 ch="Step by step", head="Step by step: what follows 'the'?", cols=["Next word", "Count", "Probability"], widths=[4.4, 3.4, 4.4],
 rows=[["cat", "4", "4 / 12 = 0.33"], ["dog", "4", "4 / 12 = 0.33"], ["mat", "2", "2 / 12 = 0.17"], ["rug", "2", "2 / 12 = 0.17"]])
tips(["Result: a table of next-word probabilities", "Tip: each row must add up to 1", "Tip: the table is the whole model"],
 ["The result: for every word, a row of probabilities for the next word.",
  "A tip. Check that each row adds up to one.",
  "Another tip. Remember that this table is the whole model. There is nothing hidden behind it."])
mistakes(["Dividing by the wrong total", "Mixing up the order of the pair", "Reading 0 as 'impossible in English'"],
 ["Three mistakes to avoid.", "First, dividing by the wrong total. Divide by the number of times the first word appeared, not by the length of the text.",
  "Second, mixing up the order of the pair. The cat, and cat the, are different bigrams.",
  "Third, reading a zero as, impossible in English. It only means: not seen in this text."])
practice("After the word 'to', a text continues\nwith 'the' 6 times and 'a' 2 times.\nWhat is the probability of 'a'?",
 "2 / 8 = 0.25",
 ["Your turn.", "After the word, to, a text continues with, the, six times, and with, a, two times. What is the probability of, a?", "Pause and think.",
  "Two out of eight.", "That is zero point two five."], a_at=3)

# ---------------- Lesson 3
section(3, "Generating Text", "pick a word, add it, repeat",
 ["Lesson 3. Generating text.", "We have a model that predicts. Now let's make it write."], "Lesson 3: Generating text")
add("bullets", ["To generate text, we run the loop from lesson 1.",
 "Start with one word.",
 "Look up the probabilities for the next word.",
 "Then choose. And here there is a real decision to make. We could always take the most likely word. That is called greedy decoding.",
 "Or we could sample: pick at random, so that a word with a probability of one third is chosen one third of the time. Let's try both."],
 ch="Two ways to choose", head="Two ways to choose the next word",
 items=["Start with one word", "Look up the next-word probabilities", "Greedy: always take the most likely", "Sampling: pick at random, by probability"])
code("generate", ["Here is the generator, with sampling.",
 "Out is the text so far, as a list. It starts with one word.",
 "N times: get the counts for the last word.",
 "Random dot choices picks one next word. The weights are the counts, so a word that followed four times is twice as likely to be picked as one that followed twice.",
 "Add the chosen word to the list. At the end, join the words with spaces."],
 GEN, [],
 [None, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8]}], ch="generate", pre=BASE, maxh=5.6)
worked(3, "writing with the bigram model", "Generate twelve words after 'the',\nwith two different random seeds.\nThen try greedy decoding, and compare.", "sample twice, then always take the top word",
 ["Let's work through an example. We'll generate twelve words after the word, the, with two different random seeds.",
  "Then we'll try greedy decoding, and compare."])
code("Sampling", ["Fix the random seed, and generate twelve words.",
 "The cat ran to the mat. The dog sat on the mat. Two proper sentences. And notice the second one: the dog sat on the mat. That sentence is not in our text. The model has written something new.",
 "Another seed gives different text.",
 "The cat. The dog saw the cat ran to the rug. That one goes wrong in the middle. After, cat, the model has forgotten that the sentence already has a verb."],
 ["random.seed(1)", 'print(generate("the", 12))', "random.seed(3)", 'print(generate("the", 12))'],
 ["the cat ran to the mat . the dog sat on the mat", "the cat . the dog saw the cat ran to the rug ."],
 [{"hl": [0, 1]}, {"hl": [1], "out": 1}, {"hl": [2, 3]}, {"hl": [3], "out": 2}], ch="Sampling", pre=BASE + GEN)
code("Greedy decoding", ["Now the greedy version. Instead of sampling, most common takes the word with the highest count.",
 "Generate eleven words.",
 "The cat sat on the cat sat on the cat sat on. It is stuck in a loop. After, the, the top word is always cat. After, on, it is always the. So the model goes around forever, and never reaches a full stop.",
 "This is a real effect, even in large models. Always taking the most likely word tends to give repetitive text. Unit 6 of this course is about better ways to choose."],
 ["def greedy(start, n):", "    out = [start]", "    for _ in range(n):", "        top = counts[out[-1]].most_common(1)", "        out.append(top[0][0])", '    return " ".join(out)', 'print(greedy("the", 11))'],
 ["the cat sat on the cat sat on the cat sat on"],
 [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [6]}, {"hl": [6], "out": 1}, {"hl": [6], "out": 1}], ch="Greedy decoding", pre=BASE, maxh=5.6)
add("bullets", ["Why did the sampled text go wrong? Because a bigram model has a memory of exactly one word.",
 "When it chooses what follows, cat, it can't see whether the sentence began with, the dog saw.",
 "So each pair of neighbors looks fine, while the sentence as a whole does not.",
 "The cure is more context: let the model look at many earlier words, not just one. How to do that well is the story of this whole course, and it ends at the transformer."],
 ch="One word of memory", head="The limit: one word of memory",
 items=["The model sees only the last word", "Each neighboring pair looks fine", "The whole sentence may not", "The cure: more context"])
add("table", ["Step by step.",
 "Sampling with seed one gave two good sentences, one of them new.",
 "Sampling with seed three gave a sentence that lost its way.",
 "Greedy decoding gave a loop.",
 "Same model, same probabilities. The way we choose changes the text completely."],
 ch="Step by step", head="Step by step: three runs", cols=["Method", "What came out"], widths=[4.0, 8.2],
 rows=[["Sample, seed 1", "Two good sentences, one new"], ["Sample, seed 3", "A sentence that loses its way"], ["Greedy", "A loop: the cat sat on the cat ..."]])
tips(["Result: new sentences from 39 pairs", "Tip: fix the seed to repeat a run", "Tip: judge several samples, not one"],
 ["The result: new sentences, from a model built on thirty-nine pairs.",
  "A tip. Fix the random seed when you want to repeat a run exactly.",
  "Another tip. Judge a model on several samples, never on a single one."])
mistakes(["Expecting the same text every time", "Thinking greedy is always best", "Blaming sampling for a weak model"],
 ["Three mistakes to avoid.", "First, expecting the same text every time. With sampling, each run is different, by design.",
  "Second, thinking that the most likely word is always the best choice.",
  "Third, blaming the sampling, when the real problem is that the model sees too little context."])
practice("A model always picks the most likely word.\nYou run it twice from the same start.\nWill the two texts differ?",
 "No. Greedy decoding has no randomness:\nthe same start gives the same text.",
 ["Your turn.", "A model always picks the most likely word. You run it twice from the same start. Will the two texts differ?", "Pause and think.",
  "No.", "Greedy decoding has no randomness in it. The same start always gives the same text."], a_at=3)

# ---------------- Lesson 4
section(4, "Scoring Text: Loss and Perplexity", "how good is a language model?",
 ["Lesson 4. Scoring text: loss and perplexity.", "Reading samples is useful, but it isn't a measurement. We need a number that says how good a language model is."], "Lesson 4: Scoring text: loss and perplexity")
add("bullets", ["Here is the idea. Take some real text, and walk through it word by word.",
 "At each step, ask the model: what probability did you give to the word that really came next?",
 "A good model gives high probabilities to what really happens. It is rarely surprised.",
 "To get one number, take the logarithm of each probability, average them, and flip the sign. This is the cross entropy loss from the Deep Learning course. Lower is better.",
 "Perplexity is e to the power of that loss. You can read it as: on average, how many words was the model choosing between?"],
 ch="Scoring a model", head="How to score a language model",
 items=["Walk through real text, word by word", "How likely was the true next word?", "Loss: the average of -log(probability)", "Perplexity = e ** loss   (lower is better)"])
worked(4, "the loss of a sentence", "Score the sentence 'the cat sat on the mat .'\nFind each probability, the average loss,\nand the perplexity.", "probabilities, then -log, then the average",
 ["Let's work through an example. We'll score the sentence, the cat sat on the mat.",
  "We'll find the probability of each step, the average loss, and the perplexity."])
code("The probability of each step", ["The function pairs splits a sentence into words, and returns its pairs of neighbors.",
 "For each pair, print the probability that the model gives to the second word.",
 "The, then cat: zero point three three. Cat, then sat: zero point two five.",
 "Sat, then on: one. On, then the: one. The model was certain, and it was right.",
 "The, then mat: zero point one seven. And mat, then a full stop: one."],
 PAIRS + ['s = "the cat sat on the mat ."', "for a, b in pairs(s):", "    print(a, b, round(prob(a, b), 2))"],
 ["the cat 0.33", "cat sat 0.25", "sat on 1.0", "on the 1.0", "the mat 0.17", "mat . 1.0"],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5]}, {"hl": [4, 5], "out": 2}, {"hl": [4, 5], "out": 4}, {"hl": [4, 5], "out": 6}], ch="The probability of each step", pre=BASE, side=True, maxh=6.2, y=-0.6, csc=1.0)
code("Loss and perplexity", ["The function loss takes the logarithm of each of those probabilities.",
 "It returns the average, with the sign flipped.",
 "For our sentence, the loss is zero point seven one three.",
 "And the perplexity, e to the power of the loss, is two point zero four. On average, the model was choosing between about two words at each step.",
 "For comparison, a model that knew nothing would spread its probability evenly over all eleven words. Its perplexity would be eleven. So ours has learned a lot."],
 LOSS + ['s = "the cat sat on the mat ."', "print(round(loss(s), 3))", "print(round(math.exp(loss(s)), 2))"],
 ["0.713", "2.04"],
 [{"hl": [0, 1, 2, 3]}, {"hl": [4]}, {"hl": [5, 6], "out": 1}, {"hl": [7], "out": 2}, {"hl": [7], "out": 2}], ch="Loss and perplexity", pre=BASE + PAIRS)
code("New sentences, and the whole text", ["Let's score two more things.",
 "First, the sentence that the model wrote itself in lesson 3: the dog sat on the mat. It is not in the text, and yet its loss is zero point seven one three, as good as a sentence that is. The model has generalized a little.",
 "Second, the whole training text. Take the logarithm for all thirty-nine pairs.",
 "The average loss is zero point six nine three, which is a perplexity of exactly two. Remember that number. We'll meet it again in lesson 5."],
 ['s = "the dog sat on the mat ."', "print(round(loss(s), 3))", "logs = [math.log(prob(a, b))", "        for a, b in zip(words, words[1:])]", "whole = -sum(logs) / len(logs)", "print(round(whole, 3))", "print(round(math.exp(whole), 2))"],
 ["0.713", "0.693", "2.0"],
 [None, {"hl": [0, 1], "out": 1}, {"hl": [2, 3, 4]}, {"hl": [5, 6], "out": 3}], ch="New sentences, and the whole text", pre=BASE + PAIRS + LOSS)
code("A pair it has never seen", ["Now a sentence with a pair that never appeared in our text: mat, followed by sat.",
 "Its probability is zero.",
 "And the logarithm of zero doesn't exist. Python raises an error, and the loss would be infinite. One unseen pair, and the model calls the whole sentence impossible.",
 "A simple repair is called smoothing. Add one to every count, as if each pair had been seen once already. The total grows by eleven, the size of the vocabulary.",
 "Now mat, then sat, gets a small probability, zero point zero seven seven, instead of zero. The neural models in the next units have a much better answer to this problem."],
 ['print(prob("mat", "sat"))', "try:", '    print(loss("the mat sat on the cat ."))', "except ValueError as err:", '    print("error:", err)', "def smooth(a, b):", "    c = counts[a]", "    return (c[b] + 1) / (sum(c.values()) + 11)", 'print(round(smooth("mat", "sat"), 3))'],
 ["0.0", "error: math domain error", "0.077"],
 [{"hl": [0]}, {"hl": [0], "out": 1}, {"hl": [1, 2, 3, 4], "out": 2}, {"hl": [5, 6, 7]}, {"hl": [8], "out": 3}], ch="A pair it has never seen", pre=BASE + PAIRS + LOSS, maxh=5.9)
add("table", ["Step by step, for our sentence.",
 "Six steps, with probabilities from zero point one seven up to one.",
 "The average of the negative logarithms: a loss of zero point seven one.",
 "E to that power: a perplexity of about two.",
 "And for a model that guesses evenly among eleven words: a perplexity of eleven."],
 ch="Step by step", head="Step by step: scoring one sentence", cols=["Quantity", "Value"], widths=[6.6, 5.6],
 rows=[["Step probabilities", "0.33, 0.25, 1, 1, 0.17, 1"], ["Loss (average -log)", "0.713"], ["Perplexity (e ** loss)", "2.04"], ["Even guessing, 11 words", "perplexity 11"]])
tips(["Result: loss 0.713, perplexity 2.04", "Tip: compare with even guessing", "Tip: score text the model has not seen"],
 ["The result: a loss of zero point seven one three, and a perplexity of two point zero four.",
  "A tip. Always compare with even guessing. For a vocabulary of V words, that is a perplexity of V.",
  "Another tip. For an honest score, use text the model wasn't built from, just as you would use a test set."])
mistakes(["Multiplying many probabilities directly", "Comparing models with different vocabularies", "Letting one zero ruin the score"],
 ["Three mistakes to avoid.", "First, multiplying many probabilities directly. The product quickly becomes too small to store. Add logarithms instead.",
  "Second, comparing the perplexity of models that use different vocabularies. The numbers are not on the same scale.",
  "Third, letting a single zero ruin the whole score."])
practice("A model has a perplexity of 50\non some text. Another has 20\non the same text. Which is better?",
 "The one with 20: it is less surprised\nby what really comes next.",
 ["Your turn.", "A model has a perplexity of fifty on some text. Another has twenty, on the same text. Which is better?", "Pause and think.",
  "The one with twenty.", "A lower perplexity means the model is less surprised by what really comes next."], a_at=3)

# ---------------- Lesson 5
section(5, "The Same Model as a Neural Network", "learn the table instead of counting it",
 ["Lesson 5. The same model as a neural network.", "Counting works for one word of context. To go further, we need a model that learns. So let's rebuild our bigram model as a tiny neural network."], "Lesson 5: The same model as a neural network")
add("bullets", ["Our model is a table: eleven rows, one for each current word, and eleven columns, one for each next word.",
 "By counting, we filled that table directly.",
 "The neural way is different. Start with a table of random numbers, called logits. Soft max turns a row of logits into probabilities.",
 "Then train: show the model each pair, measure the cross entropy loss, and let gradient descent adjust the table.",
 "In Pie Torch, a table with one row per word is exactly n n dot Embedding, from Unit 7 of the Deep Learning course."],
 ch="A table that learns", head="A table that learns",
 items=["The model: an 11 by 11 table", "Counting fills the table directly", "Neural: start random, then train", "In PyTorch: nn.Embedding(11, 11)"])
worked(5, "train the table", "Turn the words into numbers.\nTrain an 11 by 11 table of logits with\ncross-entropy, and compare with counting.", "ids, nn.Embedding, the training loop",
 ["Let's work through an example. We'll turn the words into numbers, and train an eleven by eleven table of logits with the cross entropy loss.",
  "Then we'll compare what it learned with what we counted."])
code("Words to numbers", ["A network needs numbers, so give every word in the vocabulary an id.",
 "S to i maps each word to its position in the sorted vocabulary.",
 "Ids is the whole text, as a tensor of forty numbers.",
 "X is every word except the last. Y is every word except the first. So y holds the next word for each word in x.",
 "The first five inputs are: nine, one, seven, four, nine. That is: the, cat, sat, on, the. And the targets are the same numbers, moved along by one."],
 IDS + ["print(x[:5].tolist())", "print(y[:5].tolist())"],
 ["[9, 1, 7, 4, 9]", "[1, 7, 4, 9, 3]"],
 [{"hl": [2, 3]}, {"hl": [3]}, {"hl": [4]}, {"hl": [5]}, {"hl": [6, 7], "out": 2}], ch="Words to numbers", pre=TEXT, maxh=5.6)
code("Train the table", ["The model is an embedding with eleven rows of eleven numbers: one hundred and twenty-one parameters.",
 "Adam, and the cross entropy loss.",
 "And the training loop from the Deep Learning course. Model of x looks up one row of logits for each of the thirty-nine input words.",
 "At the start, the loss is three point one five eight. The table is random.",
 "After three hundred steps, it is zero point six nine seven. Now here is the remarkable part. The loss of the counting model on this same text is zero point six nine three. Gradient descent has found, by itself, the table that we built by counting."],
 TRAIN,
 ["0 3.158", "10 1.798", "100 0.707", "300 0.697"],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6, 7, 8, 9]}, {"hl": [10, 11], "out": 1}, {"hl": [10, 11], "out": 4}], ch="Train the table", pre=TEXT + IDS, maxh=6.2)
code("What did it learn?", ["Let's check. Take the row of logits for the word, the, and apply soft max.",
 "Print the probability of each word that is above one percent.",
 "Cat: zero point three three. Dog: zero point three three. Mat: zero point one seven. Rug: zero point one seven.",
 "Those are the same numbers that we counted in lesson 2. The two models are one and the same."],
 ['row = model(torch.tensor(stoi["the"]))', "p = torch.softmax(row, dim=0)", "for i, w in enumerate(vocab):", "    if p[i] > 0.01:", "        print(w, round(p[i].item(), 2))"],
 ["cat 0.33", "dog 0.33", "mat 0.17", "rug 0.17"],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [2, 3, 4], "out": 4}, {"hl": [2, 3, 4], "out": 4}], ch="What did it learn?", pre=TEXT + IDS + TRAIN[:-2], side=True, maxh=6.2, y=-0.6, csc=0.9)
add("bullets", ["If the result is the same, why bother with the neural version?",
 "Because counting can't grow. With two words of context, the table needs a row for every pair of words. With ten words of context, it would need more rows than there are atoms in the universe.",
 "A neural network doesn't need a row for every case. It can share what it learns between similar words, and similar contexts.",
 "And it can be made deeper. Replace the single table with embeddings, attention, and many layers, keep the same loss and the same loop, and you have a large language model."],
 ch="Why the neural version?", head="Why the neural version?",
 items=["Counting cannot grow to long contexts", "A network shares what it learns", "It can be made deeper", "Same loss, same loop, bigger model"])
add("table", ["Step by step.",
 "Words became ids: thirty-nine inputs, and thirty-nine targets.",
 "The model: a table of one hundred and twenty-one logits.",
 "The loss fell from three point one six to zero point seven.",
 "And the learned probabilities match the counted ones."],
 ch="Step by step", head="Step by step: training the table", cols=["Step", "Result"], widths=[4.6, 7.6],
 rows=[["Words to ids", "39 inputs, 39 targets"], ["Model", "121 logits: nn.Embedding(11, 11)"], ["Loss", "3.158 down to 0.697"], ["After 'the'", "0.33, 0.33, 0.17, 0.17: as counted"]])
tips(["Result: training finds the counted table", "Tip: inputs and targets are one step apart", "Tip: the loss here is lesson 4's loss"],
 ["The result: training finds the same table that we counted.",
  "A tip. The inputs and the targets are the same text, one step apart.",
  "Another tip. The loss that we minimize here is exactly the loss from lesson 4. Training a language model means lowering its perplexity."])
mistakes(["Forgetting to shift the targets", "Applying softmax before the loss", "Thinking logits are probabilities"],
 ["Three mistakes to avoid.", "First, forgetting to shift the targets. Then the model learns to copy its input.",
  "Second, applying soft max before the cross entropy loss. As in the Deep Learning course, the loss does that itself.",
  "Third, thinking that logits are probabilities. They become probabilities only after soft max."])
practice("A vocabulary has 1,000 words.\nHow many numbers are in the table\nof a bigram model?",
 "1,000 x 1,000 = 1,000,000:\none row and one column per word.",
 ["Your turn.", "A vocabulary has one thousand words. How many numbers are in the table of a bigram model?", "Pause and think.",
  "One thousand times one thousand: one million.", "There is one row for each current word, and one column for each next word."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 1 together.", "Here is a complete language model in one program: it reads text, trains, writes, and scores itself."],
 ch="Putting it all together: a complete language model", tag="Putting it all together", color="#ffd166", title="A Complete Language Model", sub="read, train, write, score")
add("flow", ["Here is the plan.",
 "Turn the text into ids, and into inputs and targets.",
 "Train the table of logits.",
 "Generate text, by sampling from the model.",
 "And score the model, with its perplexity."],
 ch="The plan", head="The plan", steps=["1. Text\nto ids", "2. Train\nthe table", "3. Generate\nby sampling", "4. Score:\nperplexity"], note="Every large language model follows this plan", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: data", ["Part one: the data.",
 "The text, and its words.",
 "The vocabulary, and the map from words to ids.",
 "The ids, the inputs x, and the targets y, one step later."],
 TEXT + IDS, [],
 [None, {"hl": [0, 1, 2, 3, 4, 5, 6]}, {"hl": [9, 10]}, {"hl": [11, 12]}], ch="Part 1: data", maxh=6.2)
code("The complete program, part 2: training", ["Part two: training.",
 "The model, the optimizer, and the loss.",
 "Three hundred and one steps of the loop.",
 "The loss falls from three point one five eight to zero point six nine seven."],
 TRAIN,
 ["0 3.158", "10 1.798", "100 0.707", "300 0.697"],
 [None, {"hl": [0, 1, 2, 3, 4]}, {"hl": [5, 6, 7, 8, 9]}, {"hl": [10, 11], "out": 4}], ch="Part 2: training", pre=TEXT + IDS, maxh=6.2)
code("The complete program, part 3: generate", ["Part three: generate.",
 "Start with the id of one word.",
 "Get the logits for the last word, and turn them into probabilities with soft max.",
 "Torch dot multinomial samples one id from those probabilities.",
 "Join the words, and print. The cat. The dog sat on the mat. The mat. This is the trained network writing, one word at a time."],
 GENN + ["torch.manual_seed(1)", 'print(generate("the", 12))'],
 ["the cat . the dog sat on the mat . the mat ."],
 [None, {"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8, 9], "out": 1}], ch="Part 3: generate", pre=TEXT + IDS + TRAIN[:-2], maxh=6.2)
code("The complete program, part 4: score", ["Part four: score the model.",
 "The loss on the whole text, with no gradients needed.",
 "Zero point six nine seven.",
 "And the perplexity: about two. On average, this model is choosing between two words. An untrained model would be choosing between eleven."],
 ["with torch.no_grad():", "    final = loss_fn(model(x), y)", "print(round(final.item(), 3))", "print(round(torch.exp(final).item(), 2))"],
 ["0.697", "2.01"],
 [None, {"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}], ch="Part 4: score", pre=TEXT + IDS + TRAIN[:-2])
add("table", ["Our model is tiny. But set it beside a large language model, and look at how much is the same.",
 "The job: predict the next token. The same.",
 "The training data: text that labels itself. The same.",
 "The loss: cross entropy. The same.",
 "Writing: sample a token, add it, and repeat. The same.",
 "What differs is the context, one word against many thousands, and the network in the middle. And those two things are what the rest of this course is about."],
 ch="Small and large", head="Our model and a large one", cols=["", "Our bigram model", "A large language model"], widths=[2.6, 4.6, 5.0],
 rows=[["Job", "Predict the next word", "Predict the next token"], ["Data", "Text labels itself", "Text labels itself"], ["Loss", "Cross-entropy", "Cross-entropy"], ["Writing", "Sample and repeat", "Sample and repeat"], ["Context", "1 word", "Thousands of tokens"], ["Network", "One table", "A deep transformer"]])
add("table", ["Here is the road ahead.",
 "Unit 2: tokens. How real models cut text into pieces smaller than words.",
 "Unit 3: a neural language model that looks at several words of context.",
 "Units 4 and 5: self attention, the transformer block, and a small G P T of your own.",
 "Units 6, 7 and 8: better ways to generate, fine tuning and prompts, and a complete project."],
 ch="The road ahead", head="The road ahead", cols=["Units", "What you will build"], widths=[2.6, 9.6],
 rows=[["2", "A tokenizer"], ["3", "A neural model with more context"], ["4 and 5", "Attention, then a small GPT"], ["6 to 8", "Decoding, fine-tuning, a project"]])
practice("Your bigram model writes:\n'the dog saw the cat ran to the rug .'\nEach pair is fine. What is missing?",
 "Context. The model sees one word,\nso it cannot know the sentence has a verb.",
 ["One last question.", "Your bigram model writes: the dog saw the cat ran to the rug. Each pair of neighbors is fine. What is missing?", "Pause and think.",
  "Context.", "The model sees only one word, so it can't know that the sentence already has a verb. Giving the model more context is where we go next."], a_at=3)
add("outro", ["That's Unit 1. You've built a complete language model, twice: once by counting, and once as a neural network. You can make it write, and you can measure how good it is.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, Unit 2: tokens and tokenization. You'll see how language models cut text into pieces, and you'll build a tokenizer of your own."], next="Next: Unit 2, Tokens and Tokenization")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
