from llm_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="llm_u3", course=COURSE, unit_no=3, unit="A Neural Language Model", units=UNITS,
 title="Large Language Models, Unit 3: A Neural Language Model, Embeddings and Context in PyTorch",
 summary="Counting only goes so far. In this unit you build your first real neural language model in PyTorch, the direct ancestor of today's large language models. See why a table of counts breaks down when the context gets longer, and why it can say nothing about a sentence it has never seen. Then give every token an embedding, a short list of numbers that the model learns. Slide a window over the text to make training examples, build a small network that reads four tokens and predicts the next one, and train it with the loop from the Deep Learning course. Finally, test it on a sentence that was held out of the training text, look at which words ended up with similar embeddings, and let the model write. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program. Every program shown has been run, and its real output is on screen.",
 prev="Large Language Models, Unit 2: Tokens and Tokenization", next="Large Language Models, Unit 4: Self-Attention and the Transformer Block",
 tags="neural language model, word embeddings, embeddings explained, nn.Embedding, context window, next word prediction, PyTorch language model, language model from scratch, large language models, LLM course, how ChatGPT works, generalization, Python, Sigma AI Academy",
 hashtags="#LLM #Embeddings #PyTorch",
 thumb=("LANGUAGE MODELS  ·  UNIT 3", "NEURAL", "MODEL", "embeddings and context"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
IMP = ["import torch", "import torch.nn as nn", "import torch.nn.functional as F"]
IMPC = ["from collections import Counter, defaultdict"]
DATA = ['place = {"cat": "mat", "kitten": "mat",', '         "dog": "rug", "puppy": "rug"}', 'moves = ["sat on", "sleeps on", "ran to"]', 'sents = [f"the {a} {m} the {p} ."', "         for a, p in place.items()", "         for m in moves]", 'sents.remove("the kitten ran to the mat .")', 'words = " ".join(sents).split()']
VOC = ["vocab = sorted(set(words))", "stoi = {w: i for i, w in enumerate(vocab)}", "ids = [stoi[w] for w in words]"]
EX = ["N = 4", "X, Y = [], []", "for i in range(len(ids) - N):", "    X.append(ids[i:i + N])", "    Y.append(ids[i + N])", "X, Y = torch.tensor(X), torch.tensor(Y)"]
MODEL = ["class NeuralLM(nn.Module):", "    def __init__(self, V, d, h):", "        super().__init__()", "        self.emb = nn.Embedding(V, d)", "        self.hid = nn.Linear(N * d, h)", "        self.out = nn.Linear(h, V)", "    def forward(self, x):", "        e = self.emb(x).flatten(1)", "        h = torch.tanh(self.hid(e))", "        return self.out(h)"]
MK = ["torch.manual_seed(0)", "model = NeuralLM(13, 4, 16)"]
OPT = ["opt = torch.optim.Adam(model.parameters(),", "                       lr=0.02)"]
LOOP = ["for step in range(301):", "    loss = F.cross_entropy(model(X), Y)", "    opt.zero_grad()", "    loss.backward()", "    opt.step()"]
LOOPP = LOOP + ["    if step % 100 == 0:", "        print(step, round(loss.item(), 3))"]
PRED = ["def predict(context):", "    x = torch.tensor([[stoi[w] for w", "                       in context.split()]])", "    p = F.softmax(model(x), dim=1)[0]", "    top = torch.topk(p, 2)", "    return [(vocab[i], round(v.item(), 3))", "            for v, i in zip(*top)]"]
SIM = ["def sim(a, b):", "    E = model.emb.weight", "    s = F.cosine_similarity(E[stoi[a]],", "                            E[stoi[b]], dim=0)", "    return round(s.item(), 2)"]
GEN = ["def generate(start, n):", "    out = start.split()", "    for _ in range(n):", "        x = torch.tensor([[stoi[w] for w", "                           in out[-N:]]])", "        p = F.softmax(model(x), dim=1)[0]", "        i = torch.multinomial(p, 1).item()", "        out.append(vocab[i])", '    return " ".join(out)']
BASE = IMP + IMPC + DATA + VOC
TRAINED = BASE + EX + MODEL + MK + OPT + LOOP

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Large Language Models, Unit 3: a neural language model.",
 "In Unit 1, you built a language model by counting. In Unit 2, you learned how text becomes tokens. Now we replace the table of counts with a neural network. This is the step that leads, in a straight line, to today's large language models.",
 "First, why counting isn't enough.",
 "Then embeddings: a list of numbers for every token.",
 "Turning a text into training examples.",
 "The model itself, and its training.",
 "And using it: predicting, generalizing, and writing.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 3: A Neural Language Model",
 topics=["1  Why counting is not enough", "2  Embeddings", "3  Contexts and training examples", "4  The model and its training", "5  Predict, generalize, generate"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Why Counting Is Not Enough", "longer contexts break the table",
 ["Lesson 1. Why counting is not enough.", "The bigram model looks at one token to predict the next. To write well, a model has to look further back. Let's see what happens to a table of counts when it tries."], "Lesson 1: Why counting is not enough")
code("The text", ["Here is our text for this unit. To keep everything readable, the tokens are whole words again. Nothing would change with the word pieces from Unit 2.",
 "There are four animals. The cat and the kitten belong on the mat. The dog and the puppy belong on the rug.",
 "And three things they do: sat on, sleeps on, and ran to.",
 "Every animal with every action gives twelve sentences.",
 "But we remove one. The sentence, the kitten ran to the mat, is never shown to the model. Remember it. We'll come back to it.",
 "The first sentence: the cat sat on the mat.",
 "The fourth: the kitten sat on the mat.",
 "Eleven sentences, and seventy-seven words."],
 DATA + ["print(sents[0])", "print(sents[3])", "print(len(sents), len(words))"],
 ["the cat sat on the mat .", "the kitten sat on the mat .", "11 77"],
 [None, {"hl": [0, 1]}, {"hl": [2]}, {"hl": [3, 4, 5]}, {"hl": [6]}, {"hl": [8], "out": 1}, {"hl": [9], "out": 2}, {"hl": [10], "out": 3}], ch="The text", maxh=6.3, y=-0.65)
code("What a bigram model sees", ["What does a bigram model know here? Let's count what follows the word, the.",
 "Rug, six times. Mat, five times. Cat, three times.",
 "So after the words, the kitten sat on the, a bigram model looks only at the last word, the, and says: rug is the most likely. It can't see the kitten, four words back.",
 "The answer is in the context. The model just isn't allowed to look at it."],
 ["after = Counter(b for a, b", "                in zip(words, words[1:])", '                if a == "the")', "print(after.most_common(3))"],
 ["[('rug', 6), ('mat', 5), ('cat', 3)]"],
 [{"hl": [0, 1, 2]}, {"hl": [3], "out": 1}, {"hl": [3], "out": 1}, {"hl": [3], "out": 1}], ch="What a bigram model sees", pre=IMPC + DATA)
add("bullets", ["The obvious fix is a bigger table: count what follows every group of four words, instead of every single word.",
 "But our vocabulary has thirteen words. The number of possible groups of four is thirteen, times thirteen, times thirteen, times thirteen: more than twenty-eight thousand rows.",
 "With a real vocabulary of fifty thousand tokens, a table for just four tokens of context would need more rows than there are atoms in a person.",
 "And there is a deeper problem. Almost every row would be empty, because most contexts never appear in any text.",
 "A table of counts can only repeat what it has seen. It can't use what it knows about one context to help with another."],
 ch="The table explodes", head="A bigger table?",
 items=["Context of 4 words: 13 x 13 x 13 x 13 rows", "That is 28,561 rows for 13 words", "Real vocabularies make it impossible", "Almost every row is empty", "A table cannot share what it knows"])
worked(1, "a table for four words of context", "Count what follows every group of four\nwords. How full is the table? And what\ndoes it say about the missing sentence?", "defaultdict, Counter, tuple",
 ["Let's work through an example. We'll count what follows every group of four words.",
  "Then we'll ask two questions. How full is the table? And what does it say about the sentence we removed?"])
code("Count four-word contexts", ["N is the size of the context: four words.",
 "The table maps each context to a Counter of the words that follow it, just like the bigram table in Unit 1.",
 "Slide along the text. The context is a group of four words, and we count the word that comes next.",
 "The table has forty-nine rows. The number of possible rows is twenty-eight thousand, five hundred and sixty-one. So less than two rows in a thousand are filled."],
 ["N = 4", "table = defaultdict(Counter)", "for i in range(len(words) - N):", "    ctx = tuple(words[i:i + N])", "    table[ctx][words[i + N]] += 1", "print(len(table), 13 ** N)"],
 ["49 28561"],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [2, 3, 4]}, {"hl": [5], "out": 1}], ch="Count four-word contexts", pre=IMPC + DATA)
code("Ask the table", ["Now ask the table. After the words, cat ran to the, what comes next?",
 "Mat, seen once. Good.",
 "And after, kitten ran to the?",
 "Nothing. An empty row. That is the sentence we removed, so the table has never seen this context, and it has no opinion at all.",
 "But think about what you know. The kitten sat on the mat. The kitten sleeps on the mat. The kitten behaves exactly like the cat. You would guess, mat. We want a model that can make that guess."],
 ['key = ("cat", "ran", "to", "the")', "print(dict(table[key]))", 'key = ("kitten", "ran", "to", "the")', "print(dict(table[key]))"],
 ["{'mat': 1}", "{}"],
 [{"hl": [0]}, {"hl": [1], "out": 1}, {"hl": [2]}, {"hl": [3], "out": 2}, {"hl": [3], "out": 2}], ch="Ask the table", pre=IMPC + DATA + ["N = 4", "table = defaultdict(Counter)", "for i in range(len(words) - N):", "    ctx = tuple(words[i:i + N])", "    table[ctx][words[i + N]] += 1"])
add("table", ["Step by step.",
 "A table for one word of context has thirteen rows, and it can't see far enough.",
 "A table for four words has more than twenty-eight thousand possible rows.",
 "Only forty-nine of them are filled.",
 "And for a context that it hasn't seen, it has nothing to say."],
 ch="Step by step", head="Step by step: tables of counts", cols=["Context", "Possible rows", "Problem"], widths=[3.0, 3.6, 5.6],
 rows=[["1 word", "13", "Cannot see far enough"], ["4 words", "28,561", "Only 49 rows are filled"], ["New context", "-", "Nothing to say"]])
tips(["Result: 49 rows filled, of 28,561", "Tip: longer context means more empty rows", "Tip: a good model shares what it learns"],
 ["The result: forty-nine rows filled, out of more than twenty-eight thousand.",
  "A tip. The longer the context, the emptier the table. This problem has a name: sparsity.",
  "Another tip. A good model shares what it learns. What it knows about cats should help with kittens."])
mistakes(["Thinking more data fills the table", "Treating every word as unrelated", "Confusing memorizing with predicting"],
 ["Three mistakes to avoid.", "First, thinking that more data will fill the table. The number of possible contexts grows far faster than any amount of text.",
  "Second, treating every word as unrelated to every other. To a table, cat and kitten have nothing in common.",
  "Third, confusing memorizing with predicting. Repeating what was seen is easy. The real test is a sentence that is new."])
practice("A vocabulary has 100 tokens.\nHow many rows does a table need\nfor a context of 3 tokens?",
 "100 x 100 x 100 = 1,000,000 rows,\none for each possible context.",
 ["Your turn.", "A vocabulary has one hundred tokens. How many rows does a table need, for a context of three tokens?", "Pause and think.",
  "One hundred, times one hundred, times one hundred. One million rows.", "One row for each possible context, and nearly all of them empty."], a_at=3)

# ---------------- Lesson 2
section(2, "Embeddings", "a list of numbers for every token",
 ["Lesson 2. Embeddings.", "To a table, a token is just a row number. A neural network needs something richer: a description of each token, as numbers that it can learn."], "Lesson 2: Embeddings")
add("bullets", ["An embedding is a short list of numbers that stands for one token. A vector.",
 "Every token in the vocabulary has its own vector. Together they form a table, with one row for each token.",
 "At the start, the numbers are random. They mean nothing.",
 "During training, they are adjusted by gradient descent, just like every other weight in the network.",
 "And here is the key. Tokens that are used in similar ways are pushed toward similar vectors. Then whatever the network learns about one of them also applies to the other."],
 ch="What an embedding is", head="What is an embedding?",
 items=["A vector of numbers for each token", "One row per token in the vocabulary", "Random at the start", "Learned by gradient descent", "Similar use gives similar vectors"])
add("flow", ["Here is how a token reaches the network.",
 "The token.",
 "Its id, from the tokenizer.",
 "The id selects one row of the embedding table.",
 "That row, a vector, is what the network computes with. The id itself is never used as a number. It is only an address."],
 ch="From token to vector", head="From a token to a vector", steps=["Token:\nkitten", "Id:\n3", "Row 3 of the\nembedding table", "A vector of\n4 numbers"], note="The id is only an address", at=[1, 2, 3, 4, 4])
code("An embedding table", ["First, the vocabulary: thirteen words, sorted, and the map from each word to its id, as in Unit 1.",
 "In PyTorch, the table is nn dot Embedding. We ask for thirteen rows, one for each token, and four numbers in each row.",
 "Its weight has the shape, thirteen by four.",
 "The row for cat: four numbers. They are random for now. Training will give them meaning."],
 VOC + ["torch.manual_seed(0)", "emb = nn.Embedding(13, 4)", "print(emb.weight.shape)", 'print(emb.weight[stoi["cat"]].data)'],
 ["torch.Size([13, 4])", "tensor([ 0.8487,  0.6920, -0.3160, -2.1152])"],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5], "out": 1}, {"hl": [6], "out": 2}], ch="An embedding table", pre=IMP + DATA)
add("bullets", ["How many numbers should a vector have? That is a choice, called the embedding dimension.",
 "We use four, because our text is tiny.",
 "The neural language models of the early two thousands, which first showed that this idea works, used a few dozen.",
 "Today's large language models use from several hundred to several thousand numbers for every token.",
 "More dimensions leave room for more shades of meaning. They also mean more weights to train."],
 ch="How many numbers?", head="The embedding dimension",
 items=["A choice you make: the dimension", "Ours: 4", "Early neural models: a few dozen", "Large models: hundreds to thousands", "More room for meaning, more to train"])
worked(2, "from four words to sixteen numbers", "Take the context 'kitten sat on the'.\nTurn it into ids, look up the embeddings,\nand join them into one long vector.", "ids, emb(x), flatten",
 ["Let's work through an example. We'll take the context, kitten sat on the, and turn it into ids.",
  "Then we'll look up the four embeddings, and join them into one long vector for the network."])
code("Look up a context", ["The context is four words. Each is replaced by its id.",
 "Three, nine, five, eleven.",
 "Now pass all four ids to the embedding table at once. It returns one row for each id.",
 "The shape is four by four: four tokens, and four numbers for each.",
 "Flatten joins the rows, end to end, into a single vector of sixteen numbers. That vector is the input of our network: the whole context, as numbers."],
 ['context = "kitten sat on the"', "x = torch.tensor([stoi[w] for w", "                  in context.split()])", "print(x)", "e = emb(x)", "print(e.shape)", "print(e.flatten().shape)"],
 ["tensor([ 3,  9,  5, 11])", "torch.Size([4, 4])", "torch.Size([16])"],
 [{"hl": [0, 1, 2]}, {"hl": [3], "out": 1}, {"hl": [4]}, {"hl": [5], "out": 2}, {"hl": [6], "out": 3}], ch="Look up a context", pre=IMP + DATA + VOC + ["torch.manual_seed(0)", "emb = nn.Embedding(13, 4)"])
add("table", ["Step by step.",
 "Four words.",
 "Four ids.",
 "Four vectors of four numbers each.",
 "And one flat vector of sixteen numbers."],
 ch="Step by step", head="Step by step: a context becomes numbers", cols=["Stage", "What we have", "Shape"], widths=[3.4, 5.6, 3.2],
 rows=[["Words", "kitten  sat  on  the", "4 words"], ["Ids", "3, 9, 5, 11", "4"], ["Embeddings", "One vector per id", "4 by 4"], ["Flattened", "One long vector", "16"]])
tips(["Result: 4 words became 16 numbers", "Tip: the table is a layer, and it is trained", "Tip: one table serves every position"],
 ["The result: four words became sixteen numbers.",
  "A tip. The embedding table is a layer of the network, and its numbers are trained with everything else.",
  "Another tip. There is one table for all positions. The word, the, has the same vector wherever it stands."])
mistakes(["Feeding the ids in as numbers", "Thinking embeddings are written by hand", "Mixing up vocabulary size and dimension"],
 ["Three mistakes to avoid.", "First, feeding the ids to the network as numbers. Id eleven is not bigger, or better, than id three. It is only an address.",
  "Second, thinking that someone writes the embeddings by hand. They are learned.",
  "Third, mixing up the two sizes. The vocabulary size is the number of rows. The dimension is the length of each row."])
practice("A model has 50,000 tokens and an\nembedding dimension of 1,000.\nHow many numbers are in its table?",
 "50,000 x 1,000 = 50 million numbers,\nall of them learned.",
 ["Your turn.", "A model has fifty thousand tokens, and an embedding dimension of one thousand. How many numbers are in its embedding table?", "Pause and think.",
  "Fifty thousand, times one thousand. Fifty million numbers.", "And every one of them is learned during training."], a_at=3)

# ---------------- Lesson 3
section(3, "Contexts and Training Examples", "the text labels itself",
 ["Lesson 3. Contexts and training examples.", "A network learns from examples: an input, and the right answer. For a language model, where do the examples come from? From the text itself."], "Lesson 3: Contexts and training examples")
add("bullets", ["Take any position in the text.",
 "The four tokens before it are the input. We call them the context.",
 "The token at that position is the right answer. We call it the target.",
 "Move one step along, and you have the next example. A window slides over the text, and every position gives one example.",
 "Nobody has to label anything. The text supplies its own answers. This is why language models can be trained on enormous amounts of text."],
 ch="A sliding window", head="A sliding window",
 items=["Input: the 4 tokens before a position", "Target: the token at that position", "Slide one step: the next example", "Every position gives one example", "No labels needed: the text is the answer"])
add("flow", ["Here is the window on our first sentence.",
 "The cat sat on: the target is, the.",
 "Cat sat on the: the target is, mat.",
 "Sat on the mat: the target is the full stop.",
 "And so on, to the end of the text."],
 ch="The window moves", head="The window moves along", steps=["the cat sat on\n-> the", "cat sat on the\n-> mat", "sat on the mat\n-> .", "on the mat .\n-> the"], note="Each step is one training example", at=[1, 2, 3, 4, 4])
code("Build the examples", ["N is the context size, four.",
 "X will hold the contexts, and Y the targets.",
 "For every position where a full context fits: the context is a slice of four ids.",
 "And the target is the id that comes right after it.",
 "Turn both lists into tensors.",
 "X has seventy-three rows of four ids. Y has seventy-three ids. Seventy-seven words gave seventy-three examples, because the first four words have no full context in front of them."],
 EX + ["print(X.shape, Y.shape)"],
 ["torch.Size([73, 4]) torch.Size([73])"],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [5]}, {"hl": [6], "out": 1}], ch="Build the examples", pre=IMP + DATA + VOC, maxh=5.6)
worked(3, "reading the examples", "Print the first four training examples\nas words. Then count how many examples\nask for 'mat', and how many for 'rug'.", "X, Y, vocab",
 ["Let's work through an example. We'll print the first four training examples as words.",
  "Then we'll count how many examples ask for mat, and how many ask for rug."])
code("The first examples", ["For the first four pairs of context and target: turn the ids of the context back into words.",
 "And print the context, an arrow, and the target.",
 "The cat sat on, gives, the. Cat sat on the, gives mat. Sat on the mat, gives a full stop. On the mat, full stop, gives, the.",
 "Notice the last one. The window runs across the end of a sentence, so the model also learns how a sentence ends, and how the next one begins."],
 ["for x, y in zip(X[:4], Y[:4]):", '    ctx = " ".join(vocab[j] for j in x)', '    print(ctx, "->", vocab[y])'],
 ["the cat sat on -> the", "cat sat on the -> mat", "sat on the mat -> .", "on the mat . -> the"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [2], "out": 4}, {"hl": [2], "out": 4}], ch="The first examples", pre=IMP + DATA + VOC + EX)
code("Count the targets", ["How often is each word the target? A Counter over Y tells us.",
 "Mat is the answer five times, and rug six times. That is one example for each sentence.",
 "And the word, the, is the answer twenty-one times. Some answers are much more common than others, and the model will learn the easy, common ones first."],
 ["count = Counter(vocab[y] for y in Y)", 'print(count["mat"], count["rug"])', 'print(count["the"])'],
 ["5 6", "21"],
 [{"hl": [0]}, {"hl": [1], "out": 1}, {"hl": [2], "out": 2}], ch="Count the targets", pre=IMP + IMPC + DATA + VOC + EX)
add("table", ["Step by step.",
 "Seventy-seven words in the text.",
 "A context of four.",
 "Seventy-three examples.",
 "Each one is four ids in, and one id out."],
 ch="Step by step", head="Step by step: from text to examples", cols=["", "Value"], widths=[6.2, 6.0],
 rows=[["Words in the text", "77"], ["Context size", "4"], ["Training examples", "73"], ["One example", "4 ids in, 1 id out"]])
tips(["Result: 73 examples from 77 words", "Tip: the targets are the text, shifted", "Tip: the context size is fixed here"],
 ["The result: seventy-three examples, from seventy-seven words.",
  "A tip. The targets are simply the text, shifted along. You never need a separate file of answers.",
  "Another tip. In this model, the context size is fixed. Every input must be exactly four tokens."])
mistakes(["Letting the target into the context", "Dropping the windows across sentences", "Expecting one example per sentence"],
 ["Three mistakes to avoid.", "First, letting the target slip into the context. The model would simply copy the answer, and learn nothing.",
  "Second, dropping the windows that cross from one sentence to the next. The model needs them to learn how sentences start.",
  "Third, expecting one example for each sentence. There is one for nearly every token."])
practice("A text has 1,000 tokens.\nThe context size is 8.\nHow many training examples are there?",
 "1,000 - 8 = 992 examples:\none for each token that has 8 before it.",
 ["Your turn.", "A text has one thousand tokens. The context size is eight. How many training examples are there?", "Pause and think.",
  "One thousand, minus eight. Nine hundred and ninety-two.", "One for each token that has eight tokens in front of it."], a_at=3)

# ---------------- Lesson 4
section(4, "The Model and Its Training", "embed, combine, score every token",
 ["Lesson 4. The model, and its training.", "Now we build the network. It has three small layers, and you already know every one of them from the Deep Learning course."], "Lesson 4: The model and its training")
add("flow", ["Here is the path through the model.",
 "Four ids come in.",
 "The embedding table turns them into four vectors, which are flattened into sixteen numbers.",
 "A hidden layer mixes those numbers, with sixteen units and the tanh activation.",
 "And an output layer gives thirteen scores: one for each token in the vocabulary. The highest score is the model's guess for the next token."],
 ch="The path", head="The path through the model", steps=["4 ids", "Embeddings:\n16 numbers", "Hidden layer:\n16 units, tanh", "13 scores:\none per token"], note="Softmax turns the scores into probabilities", at=[1, 2, 3, 4, 4])
code("The model", ["The model is a class, as in the Deep Learning course. V is the vocabulary size, d is the embedding dimension, and h is the number of hidden units.",
 "Three layers. The embedding table.",
 "A linear layer, from N times d inputs, to h hidden units.",
 "And a linear layer from the hidden units to V scores.",
 "In forward: look up the embeddings, and flatten them. Flatten one keeps the first dimension, the batch, and joins the rest.",
 "Apply the hidden layer and tanh.",
 "And return the scores."],
 MODEL, [],
 [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4]}, {"hl": [5]}, {"hl": [6, 7]}, {"hl": [8]}, {"hl": [9]}], ch="The model", pre=IMP + ["N = 4"], maxh=6.0, y=-0.6)
code("Before training", ["Create the model: thirteen tokens, four numbers for each embedding, and sixteen hidden units.",
 "Give it all seventy-three contexts at once. Out come seventy-three rows of thirteen scores.",
 "It has five hundred and forty-five weights.",
 "And the loss, before any training, is about two point six five. That is the cross-entropy from Unit 1: the average surprise at the right answer. A model that guesses evenly among thirteen tokens would score two point five six, so our untrained model is no better than guessing."],
 MK + ["print(model(X).shape)", "n = sum(p.numel() for p in", "        model.parameters())", "print(n)", "loss = F.cross_entropy(model(X), Y)", "print(round(loss.item(), 3))"],
 ["torch.Size([73, 13])", "545", "2.653"],
 [{"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [3, 4, 5], "out": 2}, {"hl": [6, 7], "out": 3}], ch="Before training", pre=BASE + EX + MODEL, maxh=5.6)
add("table", ["Where are the five hundred and forty-five weights?",
 "The embedding table: thirteen rows of four. Fifty-two.",
 "The hidden layer: sixteen inputs to sixteen units, plus sixteen biases. Two hundred and seventy-two.",
 "The output layer: sixteen inputs to thirteen scores, plus thirteen biases. Two hundred and twenty-one.",
 "Compare that with the table of counts for the same context, which had more than twenty-eight thousand rows of thirteen numbers. The network is far smaller, and that forces it to find patterns instead of memorizing rows."],
 ch="Counting the weights", head="Counting the weights", cols=["Layer", "Size", "Weights"], widths=[3.8, 5.2, 3.2],
 rows=[["Embedding", "13 x 4", "52"], ["Hidden", "16 x 16 + 16", "272"], ["Output", "16 x 13 + 13", "221"], ["Total", "", "545"]])
add("table", ["It helps to follow the shapes through the model, for our seventy-three examples.",
 "The input: seventy-three rows of four ids.",
 "After the embedding table: every id has become a vector, so the shape is seventy-three, by four, by four.",
 "After flatten: seventy-three rows of sixteen numbers.",
 "After the hidden layer: still seventy-three rows of sixteen, because we chose sixteen hidden units.",
 "And after the output layer: seventy-three rows of thirteen scores. When a model fails with an error about shapes, write down this list, and you'll usually find the problem."],
 ch="Follow the shapes", head="Follow the shapes", cols=["After", "Shape", "Meaning"], widths=[3.4, 3.2, 5.6],
 rows=[["Input", "73 x 4", "4 ids per example"], ["Embedding", "73 x 4 x 4", "A vector per id"], ["Flatten", "73 x 16", "One vector per example"], ["Hidden layer", "73 x 16", "16 hidden units"], ["Output layer", "73 x 13", "A score per token"]])
worked(4, "training the model", "Train the model for 301 steps with Adam.\nWatch the loss, and compare it with\nthe bigram model on the same text.", "the training loop",
 ["Let's work through an example. We'll train the model for three hundred and one steps, with the Adam optimizer.",
  "We'll watch the loss, and compare it with the bigram model on the same text."])
code("The training loop", ["The optimizer is Adam, with a learning rate of zero point zero two.",
 "The loop is the one you know. Compute the scores, and the cross-entropy loss against the targets.",
 "Clear the gradients, backpropagate, and take a step.",
 "Every hundred steps, print the loss.",
 "It starts near two point six.",
 "After a hundred steps, it is already low.",
 "And it settles at about zero point two two. Notice what backward does here. The gradient flows through the output layer, through the hidden layer, and all the way into the embedding table. The vectors of the words are being trained."],
 OPT + LOOPP,
 ["0 2.653", "100 0.227", "200 0.223", "300 0.222"],
 [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4, 5, 6]}, {"hl": [7, 8]}, {"hl": [7, 8], "out": 1}, {"hl": [7, 8], "out": 2}, {"hl": [7, 8], "out": 4}], ch="The training loop", pre=BASE + EX + MODEL + MK, maxh=5.8, y=-0.6)
add("bullets", ["Why doesn't the loss go to zero?",
 "Because some things in this text can't be predicted. After a full stop and the word, the, which animal comes next? Several are possible.",
 "And after an animal, which action? Again, several.",
 "A good model should be unsure there. Its loss on those tokens can't be zero, and it shouldn't be.",
 "Everything else, it can know: that sat is followed by on, that ran is followed by to, and, with the animal in view, whether the sentence ends on the mat or on the rug."],
 ch="Why not zero?", head="Why not zero?",
 items=["Some tokens cannot be predicted", "Which animal starts the sentence?", "Which action follows?", "A good model stays unsure there", "The rest, it can learn exactly"])
add("table", ["Step by step.",
 "Before training, the loss is about two point six five, no better than guessing.",
 "The bigram model from Unit 1, counted on this text, reaches zero point six five.",
 "Our neural model, which sees four tokens, reaches zero point two two.",
 "As perplexity, that is one point two five. On average, the model is choosing between little more than one option."],
 ch="Step by step", head="Step by step: the loss", cols=["Model", "Loss", "Perplexity"], widths=[5.6, 3.2, 3.4],
 rows=[["Untrained network", "2.65", "14.2"], ["Bigram counts (1 token)", "0.65", "1.91"], ["Neural model (4 tokens)", "0.22", "1.25"]])
tips(["Result: loss 0.22, against 0.65 for bigrams", "Tip: check the first loss against guessing", "Tip: embeddings train with everything else"],
 ["The result: a loss of zero point two two, against zero point six five for the bigram model.",
  "A tip. Check the first loss against plain guessing, the logarithm of the vocabulary size. If it is far off, something is wrong.",
  "Another tip. The embeddings are trained together with the rest of the network. There is no separate step for them."])
mistakes(["Applying softmax before cross_entropy", "Forgetting to flatten the embeddings", "Expecting the loss to reach zero"],
 ["Three mistakes to avoid.", "First, applying softmax before cross entropy. The loss function expects raw scores, and does that step itself.",
  "Second, forgetting to flatten the embeddings. The linear layer needs one vector for each example.",
  "Third, expecting the loss to reach zero. In language, the next token is often truly uncertain."])
practice("A model has a vocabulary of 1,000 tokens.\nBefore training, its loss is about 6.9.\nIs that a problem?",
 "No: ln(1,000) is about 6.9.\nThat is exactly the loss of pure guessing.",
 ["Your turn.", "A model has a vocabulary of one thousand tokens. Before training, its loss is about six point nine. Is that a problem?", "Pause and think.",
  "No. The natural logarithm of one thousand is about six point nine.", "That is exactly the loss of pure guessing, which is what an untrained model should do."], a_at=3)

# ---------------- Lesson 5
section(5, "Predict, Generalize, Generate", "use the model on a sentence it never saw",
 ["Lesson 5. Predict, generalize, generate.", "The model has a low loss on its training text. But the table of counts could do that too. Now comes the real test."], "Lesson 5: Predict, generalize, generate")
code("Predict the next token", ["The function predict takes a context of four words, and turns it into a tensor of ids. The double brackets make a batch that holds one example.",
 "Softmax turns the thirteen scores into probabilities.",
 "Top k picks the two largest, and we return the words with their probabilities.",
 "After, cat sat on the: mat, with a probability of more than ninety-nine percent.",
 "After, dog sat on the: rug. The last three words are the same in both. The model has learned to use the animal, four tokens back. The bigram model couldn't do that."],
 PRED + ['print(predict("cat sat on the"))', 'print(predict("dog sat on the"))'],
 ["[('mat', 0.999), ('rug', 0.001)]", "[('rug', 0.998), ('mat', 0.001)]"],
 [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4, 5, 6]}, {"hl": [7], "out": 1}, {"hl": [8], "out": 2}], ch="Predict the next token", pre=TRAINED, maxh=5.8, y=-0.6)
worked(5, "the sentence it never saw", "Ask the model what follows\n'kitten ran to the', which was removed\nfrom the text. Then look at the embeddings.", "predict, cosine similarity",
 ["Let's work through an example. We'll ask the model what follows, kitten ran to the. That sentence was removed from the training text.",
  "Then we'll look at the embeddings, to see why it answers as it does."])
code("A new context", ["Here it is: kitten ran to the. The model has never seen these four words together. The table of counts had an empty row here.",
 "The model says mat, with a probability of ninety-five percent, and rug with five percent.",
 "It is right, and nobody told it. It learned, from the other sentences, that a kitten behaves like a cat. And it learned, from the cat, what happens after ran to the. It put the two together. This is called generalization, and it is the reason neural language models took over from counting."],
 ['print(predict("kitten ran to the"))'],
 ["[('mat', 0.952), ('rug', 0.047)]"],
 [None, {"hl": [0], "out": 1}, {"hl": [0], "out": 1}], ch="A new context", pre=TRAINED + PRED)
code("Similar words, similar vectors", ["How did it do that? Look at the embeddings. The function sim compares the vectors of two words, with the cosine similarity.",
 "It is one when two vectors point the same way, zero when they are unrelated, and negative when they point in opposite directions.",
 "Cat and kitten: zero point seven six. Quite similar.",
 "Dog and puppy: zero point seven one.",
 "Cat and dog: only zero point two two. Training pushed the two animals of the mat together, and the two animals of the rug together, because that helped it to predict. Nobody asked for it. The exact numbers change with the random start, but the pattern stays."],
 SIM + ['print(sim("cat", "kitten"))', 'print(sim("dog", "puppy"))', 'print(sim("cat", "dog"))'],
 ["0.76", "0.71", "0.22"],
 [{"hl": [0, 1, 2, 3, 4]}, {"hl": [2, 3]}, {"hl": [5], "out": 1}, {"hl": [6], "out": 2}, {"hl": [7], "out": 3}], ch="Similar words, similar vectors", pre=TRAINED, maxh=5.6)
code("Let it write", ["Finally, let the model write. Generate is the loop from Unit 1: predict, pick, add, and repeat.",
 "Start with four words. Each time, the input is the last N words of the text so far.",
 "Get the probabilities, and draw one token from them at random, with multinomial.",
 "Add it to the text.",
 "Start with, the dog sat on, and ask for ten more words.",
 "The rug, full stop. The dog ran to the rug, full stop. Both sentences are correct: the right word after sat and after ran, and the right place for the dog."],
 GEN + ["torch.manual_seed(1)", 'print(generate("the dog sat on", 10))'],
 ["the dog sat on the rug . the dog ran to the rug ."],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8]}, {"hl": [9, 10]}, {"hl": [10], "out": 1}], ch="Let it write", pre=TRAINED, maxh=6.3, y=-0.65)
add("bullets", ["Embeddings in large models behave in the same way, on a far larger scale.",
 "Words with related meanings sit close together: the names of colors, the days of the week, the names of cities.",
 "The model was never given a dictionary. It learned all of this from one task: predict the next token.",
 "To predict well, it helps to know which words can replace each other. So the network discovers it.",
 "That is the surprising power of this simple training goal. Meaning is learned as a side effect of prediction."],
 ch="Embeddings at scale", head="Embeddings in large models",
 items=["Related words sit close together", "Colors, weekdays, cities form groups", "No dictionary was given", "Learned from one task: predict the next", "Meaning is a side effect of prediction"])
add("table", ["Step by step, for the context, kitten ran to the.",
 "The table of counts: an empty row. No answer.",
 "The bigram model: it sees only the word, the, and prefers rug. Wrong.",
 "The neural model: mat, at ninety-five percent. Right, on a sentence it has never seen."],
 ch="Step by step", head="Step by step: 'kitten ran to the'", cols=["Model", "Answer", "Why"], widths=[4.0, 3.2, 5.0],
 rows=[["Counts, 4 words", "Nothing", "Never saw this context"], ["Bigram counts", "rug", "Sees only 'the'"], ["Neural model", "mat (95%)", "kitten is like cat"]])
tips(["Result: mat, 95%, on an unseen sentence", "Tip: always test on text the model has not seen", "Tip: compare embeddings to see what was learned"],
 ["The result: mat, at ninety-five percent, on a sentence the model has never seen.",
  "A tip. Always test a language model on text that it has not seen. That is where its real quality shows.",
  "Another tip. Comparing embeddings is a simple way to look inside a model, and to see what it has learned."])
mistakes(["Judging a model only on its training text", "Reading meaning into single numbers", "Giving a context of the wrong length"],
 ["Three mistakes to avoid.", "First, judging a model only on its training text. Memorizing would look just as good.",
  "Second, reading meaning into the single numbers of an embedding. What matters is how the vectors relate to each other.",
  "Third, giving this model a context of the wrong length. It needs exactly four tokens."])
practice("After training, sim('mat', 'rug')\nis clearly positive. Can you explain\nwhy these two words ended up similar?",
 "Both are places, used the same way:\nafter 'the', and before the full stop.",
 ["Your turn.", "After training, the similarity of mat and rug is clearly positive. Can you explain why these two words ended up similar?", "Pause and think.",
  "Both are places, and both are used in the same way.", "They come after the word, the, and they are followed by a full stop. Similar use gives similar vectors."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 3 together.", "Here is a complete neural language model, as one program: the data, the examples, the model, the training, and the test."],
 ch="Putting it all together: a neural language model", tag="Putting it all together", color="#ffd166", title="A Neural Language Model", sub="from text to a model that generalizes")
add("flow", ["Here is the plan.",
 "The text, and its ids.",
 "The training examples, and the model.",
 "The training loop.",
 "And the test, with a context the model has never seen, and some writing."],
 ch="The plan", head="The plan", steps=["1. Text\nand ids", "2. Examples\nand model", "3. Train", "4. Test\nand write"], note="Four tokens in, one token out", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: text and ids", ["Part one. The imports.",
 "The text: eleven sentences, with one held out.",
 "And the vocabulary, with the ids of every word."],
 IMP + DATA + VOC, [],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5, 6, 7, 8, 9, 10]}, {"hl": [11, 12, 13]}], ch="Part 1: text and ids", maxh=6.3, y=-0.65)
code("The complete program, part 2: examples and model", ["Part two. The sliding window builds the contexts, X, and the targets, Y.",
 "Then the model: an embedding table, a hidden layer, and an output layer.",
 "Forward embeds the four tokens, flattens them, and returns thirteen scores."],
 EX + MODEL, [],
 [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [6, 7, 8, 9, 10, 11]}, {"hl": [12, 13, 14, 15]}], ch="Part 2: examples and model", pre=IMP + DATA + VOC, maxh=6.3, y=-0.65)
code("The complete program, part 3: train", ["Part three. Create the model and the optimizer.",
 "Train for three hundred and one steps.",
 "And print the final loss: zero point two two two."],
 MK + OPT + LOOP + ["print(round(loss.item(), 3))"],
 ["0.222"],
 [{"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6, 7, 8]}, {"hl": [9], "out": 1}], ch="Part 3: train", pre=BASE + EX + MODEL, maxh=5.8, y=-0.6)
code("The complete program, part 4: test and write", ["Part four. With predict and generate from lesson 5, test the model.",
 "The held-out context, kitten ran to the: mat, at ninety-five percent.",
 "And let it write, starting from, the kitten ran to. It writes the very sentence that we removed: the kitten ran to the mat, full stop. A sentence that was never in its training text, and it is correct."],
 ['print(predict("kitten ran to the"))', "torch.manual_seed(2)", 'print(generate("the kitten ran to", 3))'],
 ["[('mat', 0.952), ('rug', 0.047)]", "the kitten ran to the mat ."],
 [None, {"hl": [0], "out": 1}, {"hl": [1, 2], "out": 2}], ch="Part 4: test and write", pre=TRAINED + PRED + GEN)
add("bullets", ["Our model works, but it has limits, and they point to the next unit.",
 "The context is fixed. It sees exactly four tokens: never three, and never forty.",
 "A longer context needs a wider first layer, so the model grows with the window.",
 "And each position has its own weights. What the model learns about a word in the first place of the window doesn't carry over to the second place.",
 "What we want is a model that can look at a context of any length, and decide for itself which earlier tokens matter. That mechanism is called attention."],
 ch="The limits", head="The limits of this model",
 items=["The context is fixed at 4 tokens", "A longer context needs a bigger layer", "Each position has its own weights", "Wanted: any length of context", "Wanted: choose which tokens matter"])
add("table", ["How does our model compare with a large language model?",
 "The task is the same: predict the next token.",
 "Both start with an embedding table, and both end with one score for every token.",
 "Ours sees four tokens. A large model sees thousands, or more.",
 "Ours has five hundred and forty-five weights. A large model has billions.",
 "And in the middle, where we have one hidden layer, a large model has a stack of transformer blocks. That is what we'll build next."],
 ch="Ours and a large model", head="Our model and a large model", cols=["", "Ours", "A large model"], widths=[3.4, 3.8, 5.0],
 rows=[["Task", "Next-token prediction", "Next-token prediction"], ["First layer", "Embedding table", "Embedding table"], ["Context", "4 tokens", "Thousands of tokens"], ["Weights", "545", "Billions"], ["In the middle", "One hidden layer", "Transformer blocks"]])
add("bullets", ["Let's collect the unit in four lines.",
 "A table of counts can't handle long contexts, and can't share what it knows.",
 "An embedding gives every token a learned vector, and similar tokens get similar vectors.",
 "A neural language model reads the embeddings of the context, and scores every token as the next one.",
 "And because it shares what it learns, it can be right about text that it has never seen."],
 ch="The unit in four lines", head="The unit in four lines",
 items=["Counting fails on long contexts", "Embeddings: a learned vector per token", "The network scores every next token", "Sharing lets the model generalize"])
practice("You add the word 'hamster' to the\nvocabulary, but it appears in no sentence.\nWhat will its embedding be after training?",
 "Still its random starting values:\nit never received a gradient.",
 ["One last question.", "You add the word, hamster, to the vocabulary, but it appears in no sentence of the training text. What will its embedding be after training?", "Pause and think.",
  "Still its random starting values.", "A token that never appears never receives a gradient, so the model learns nothing about it."], a_at=3)
add("outro", ["That's Unit 3. You've built a neural language model with embeddings, trained it, and watched it get a new sentence right.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, Unit 4: self-attention and the transformer block. You'll build the mechanism that lets every token look at all the tokens before it."], next="Next: Unit 4, Self-Attention")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
