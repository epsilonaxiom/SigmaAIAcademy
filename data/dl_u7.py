from dl_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="dl_u7", course=COURSE, unit_no=7, unit="Sequences, Embeddings and Attention", units=UNITS,
 title="Deep Learning and Neural Networks, Unit 7: Embeddings, Attention and Sequences in PyTorch",
 summary="Teach a neural network to read text. Turn sentences into token ids with a vocabulary and padding, give every word a learned vector with nn.Embedding, and see why a bag-of-words network cannot tell 'good, not bad' from 'bad, not good'. Then compute attention by hand, with scores, softmax weights and a weighted sum, use nn.MultiheadAttention with a padding mask, and add position embeddings so that word order counts. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program: a small attention network that classifies sentences a bag-of-words network gets wrong. Every program shown has been run, and its real output is on screen.",
 prev="Deep Learning and Neural Networks, Unit 6: Convolutional Neural Networks", next="Deep Learning and Neural Networks, Unit 8: A Complete Deep Learning Project",
 tags="attention explained, self-attention, nn.MultiheadAttention, nn.Embedding, word embeddings, tokens vocabulary, padding mask, position embeddings, positional encoding, text classification PyTorch, bag of words, transformer basics, sequence models, deep learning course, PyTorch for beginners, Sigma AI Academy",
 hashtags="#DeepLearning #PyTorch #Attention",
 thumb=("DEEP LEARNING  ·  UNIT 7", "ATTENTION", "EXPLAINED", "tokens, embeddings, self-attention"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
SIDE = dict(side=True, maxh=6.2, y=-0.6, csc=0.75)
IMP = ["import torch", "from torch import nn", "from torch.utils.data import (", "    TensorDataset, DataLoader)"]
DATA = ["POS = [\"good\", \"great\", \"fun\", \"clever\"]", "NEG = [\"bad\", \"boring\", \"dull\", \"awful\"]", "data = []", "for s in [\"film\", \"book\", \"show\", \"game\"]:", "    for v in [\"was\", \"is\", \"seemed\"]:", "        start = \"the \" + s + \" \" + v + \" \"", "        for a in POS + NEG:", "            label = 1 if a in POS else 0", "            data.append((start + a, label))", "            data.append((start + \"not \" + a,", "                         1 - label))", "            others = NEG if a in POS else POS", "            for b in others:", "                s2 = start + a + \" , not \" + b", "                data.append((s2, label))"]
VOC = ["words = sorted({w for s, _ in data", "                for w in s.split()})", "vocab = {w: i + 1", "         for i, w in enumerate(words)}"]
ENC = ["def encode(s, n=7):", "    ids = [vocab[w] for w in s.split()]", "    return ids + [0] * (n - len(ids))"]
XY = ["X = torch.tensor([encode(s) for s, _ in data])", "y = torch.tensor([label for _, label in data])"]
SPLIT = ["torch.manual_seed(0)", "perm = torch.randperm(576)", "tr, te = perm[:460], perm[460:]", "Xtr, ytr = X[tr], y[tr]", "Xte, yte = X[te], y[te]"]
TOOLS = ["loss_fn = nn.CrossEntropyLoss()", "train_ds = TensorDataset(Xtr, ytr)", "loader = DataLoader(train_ds, batch_size=32,", "                    shuffle=True)"]
POOL = ["def mean_pool(e, ids):", "    real = (ids != 0).unsqueeze(-1)", "    total = (e * real).sum(dim=1)", "    return total / real.sum(dim=1)"]
BAG = ["class BagNet(nn.Module):", "    def __init__(self):", "        super().__init__()", "        self.emb = nn.Embedding(", "            19, 16, padding_idx=0)", "        self.out = nn.Sequential(", "            nn.Linear(16, 16), nn.ReLU(),", "            nn.Linear(16, 2))", "    def forward(self, ids):", "        e = self.emb(ids)", "        return self.out(mean_pool(e, ids))"]
ACC = ["def accuracy(model, X, y):", "    model.eval()", "    with torch.no_grad():", "        out = model(X)", "    hits = (out.argmax(dim=1) == y).float()", "    return round(hits.mean().item(), 3)"]
TRAIN = ["def train(model):", "    opt = torch.optim.Adam(", "        model.parameters(), lr=0.01)", "    for epoch in range(30):", "        model.train()", "        for xb, yb in loader:", "            loss = loss_fn(model(xb), yb)", "            opt.zero_grad()", "            loss.backward()", "            opt.step()"]
ATT = ["class AttNet(nn.Module):", "    def __init__(self, use_pos=True):", "        super().__init__()", "        self.use_pos = use_pos", "        self.emb = nn.Embedding(", "            19, 16, padding_idx=0)", "        self.pos = nn.Embedding(7, 16)", "        self.att = nn.MultiheadAttention(", "            16, num_heads=1, batch_first=True)", "        self.out = nn.Sequential(", "            nn.Linear(16, 16), nn.ReLU(),", "            nn.Linear(16, 2))"]
FWD = ["    def forward(self, ids):", "        x = self.emb(ids)", "        if self.use_pos:", "            x = x + self.pos(torch.arange(7))", "        pad = ids == 0", "        a, _ = self.att(", "            x, x, x, key_padding_mask=pad)", "        return self.out(mean_pool(a, ids))"]
TEXT = IMP + DATA + VOC + ENC + XY
BASE = TEXT + SPLIT + TOOLS + POOL + ACC + TRAIN
RUNBAG = ["torch.manual_seed(0)", "bag = BagNet()", "train(bag)"]
DEMO = ["torch.manual_seed(0)", "emb = nn.Embedding(19, 16, padding_idx=0)", "att = nn.MultiheadAttention(", "    16, num_heads=1, batch_first=True)", "ids = X[:5]", "x = emb(ids)", "pad = ids == 0", "out, w = att(x, x, x, key_padding_mask=pad)"]
CAPTRAIN = ["torch.manual_seed(0)", "model = AttNet()", "opt = torch.optim.Adam(model.parameters(),", "                       lr=0.01)", "for epoch in range(30):", "    model.train()", "    total = 0.0", "    for xb, yb in loader:", "        loss = loss_fn(model(xb), yb)", "        opt.zero_grad()", "        loss.backward()", "        opt.step()", "        total += loss.item() * len(yb)", "    if epoch < 4 or epoch == 29:", "        print(epoch,", "              round(total / len(ytr), 3))"]
PRED = ["def predict(s):", "    ids = torch.tensor([encode(s)])", "    model.eval()", "    with torch.no_grad():", "        p = torch.softmax(model(ids), dim=1)", "    return round(p[0, 1].item(), 3)"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Deep Learning and Neural Networks, Unit 7: sequences, embeddings and attention.",
 "Until now, our networks have read numbers and images. In this unit, you'll teach a network to read sentences, where the order of the words changes the meaning. And you'll meet attention, the idea at the heart of today's language models.",
 "First, turning text into numbers.",
 "Then embeddings: a learned vector for every word.",
 "Attention, computed by hand.",
 "The attention layer in Pie Torch, with positions.",
 "And finally, training a network that reads.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 7: Sequences, Embeddings and Attention",
 topics=["1  Text as numbers", "2  Embeddings", "3  Attention by hand", "4  The attention layer", "5  Training a network that reads"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Text as Numbers", "tokens, a vocabulary, and padding",
 ["Lesson 1. Text as numbers.", "A network can only work with numbers. So the first job is to turn a sentence into numbers, without losing the order of its words."], "Lesson 1: Text as numbers")
add("flow", ["It takes three steps.",
 "Split the text into pieces, called tokens. In this unit, a token is simply a word.",
 "Build a vocabulary: a table that gives every different token its own whole number, its id.",
 "Replace each token by its id. A sentence becomes a list of whole numbers, in the order of its words.",
 "A sentence is a sequence. Unlike a row of features, its length can vary, and its order carries meaning."],
 ch="Three steps", head="From text to numbers", steps=["Split into\ntokens", "Build a\nvocabulary", "Tokens\nto ids", "A sequence\nof ids"], note="The order of the words is kept", at=[1, 2, 3, 4, 4])
add("bullets", ["One practical problem remains. A batch must be a rectangular tensor, and sentences have different lengths.",
 "The fix is padding. Choose a length, and fill every shorter sentence up with a special id, usually zero.",
 "So id zero is reserved. It means: nothing here.",
 "The real words get the ids from one upwards.",
 "Later, we must make sure the network ignores the padding. Keep that in mind."],
 ch="Padding", head="Padding",
 items=["A batch must be a rectangle", "Fill short sentences with id 0", "Id 0 means: nothing here", "Real words: ids from 1 upwards"])
add("table", ["Here is the task for this unit: tiny reviews, to be labelled as positive, one, or negative, zero. There are three kinds of sentence.",
 "Plain ones. The film was good: positive.",
 "Negated ones. The film was not good: negative.",
 "And contrasts. The film was good, not bad: positive. The film was bad, not good: negative.",
 "Look closely at the last two. They contain exactly the same words. Only the order tells them apart. That is what makes this a sequence problem."],
 ch="The task", head="The task: tiny reviews", cols=["Kind", "Example", "Label"], widths=[2.6, 7.0, 2.2],
 rows=[["Plain", "the film was good", "1"], ["Negated", "the film was not good", "0"], ["Contrast", "the film was good , not bad", "1"], ["Contrast", "the film was bad , not good", "0"]])
worked(1, "sentences to a tensor", "Build 576 tiny reviews, give every word an id,\nand turn the reviews into one tensor of ids,\npadded to seven tokens.", "vocabulary, encode, pad",
 ["Let's work through an example. We'll build five hundred and seventy-six tiny reviews, and give every word an id.",
  "Then we'll turn all the reviews into one tensor of ids, padded to a length of seven tokens."])
code("Building the reviews", ["We generate the reviews with a few loops, so that you can run this yourself without downloading anything.",
 "Four positive words, and four negative ones.",
 "Four subjects and three verbs give twelve ways to start a sentence.",
 "For each adjective, add the plain sentence, with its label.",
 "Add the negated sentence, with the label flipped.",
 "And add the contrasts, with every adjective of the opposite kind. The comma is a token of its own, so there is a space before it."],
 DATA, [],
 [None, {"hl": [0, 1]}, {"hl": [3, 4, 5]}, {"hl": [6, 7, 8]}, {"hl": [9, 10]}, {"hl": [11, 12, 13, 14]}], ch="Building the reviews", pre=IMP, maxh=6.2)
code("The vocabulary", ["Five hundred and seventy-six reviews. Here are the first two, each with its label.",
 "Now the vocabulary. Collect every different word from every sentence, and sort them.",
 "Number them from one upwards, because zero is reserved for padding.",
 "Eighteen different tokens. Good has the id eleven, and not has the id fourteen."],
 ["print(len(data))", "print(data[0])", "print(data[1])"] + VOC + ["print(len(vocab))", "print(vocab[\"good\"], vocab[\"not\"])"],
 ["576", "('the film was good', 1)", "('the film was not good', 0)", "18", "11 14"],
 [{"hl": [0, 1, 2], "out": 3}, {"hl": [3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8], "out": 5}], ch="The vocabulary", pre=IMP + DATA, maxh=5.9)
code("Encode and pad", ["The function encode turns a sentence into ids.",
 "It looks up every word in the vocabulary.",
 "Then it adds zeros until the length is seven, the length of our longest sentence.",
 "The film was good: four ids, and three zeros.",
 "The film was good, not bad: seven ids, and no padding.",
 "Encode every sentence, and stack them into one tensor: five hundred and seventy-six rows of seven ids. The labels go in y."],
 ENC + ["print(encode(\"the film was good\"))", "print(encode(\"the film was good , not bad\"))"] + XY + ["print(X.shape)"],
 ["[17, 8, 18, 11, 0, 0, 0]", "[17, 8, 18, 11, 1, 14, 3]", "torch.Size([576, 7])"],
 [{"hl": [0, 1, 2]}, {"hl": [1]}, {"hl": [2]}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}, {"hl": [5, 6, 7], "out": 3}], ch="Encode and pad", pre=IMP + DATA + VOC, maxh=5.9)
add("table", ["Step by step, for one sentence.",
 "Split it into tokens: the, film, was, good.",
 "Look up their ids: seventeen, eight, eighteen, eleven.",
 "And pad with zeros, to a length of seven."],
 ch="Step by step", head="Step by step: one sentence", cols=["Step", "Result"], widths=[3.4, 8.8],
 rows=[["Text", "the film was good"], ["Tokens", "the | film | was | good"], ["Ids", "17, 8, 18, 11"], ["Padded", "17, 8, 18, 11, 0, 0, 0"]])
tips(["Result: a tensor of ids, shape [576, 7]", "Tip: reserve id 0 for padding", "Tip: ids are names, not quantities"],
 ["The result: a tensor of ids, with five hundred and seventy-six rows, and seven columns.",
  "A tip. Reserve the id zero for padding.",
  "Another tip. The ids are names, not quantities. Id fourteen is not larger than id eleven in any meaningful way."])
mistakes(["Feeding the ids to a Linear layer", "Giving a real word the id 0", "Building the vocabulary from the test set"],
 ["Three mistakes to avoid.", "First, feeding the ids straight to a linear layer, as if they were measurements. They are only labels.",
  "Second, giving a real word the id zero. It would be mistaken for padding.",
  "Third, building the vocabulary from the test set. In a real project, it comes from the training text only."])
practice("vocab = {\"a\": 1, \"cat\": 2, \"sat\": 3}\nEncode  \"a cat sat\"  padded to length 5.",
 "[1, 2, 3, 0, 0]",
 ["Your turn.", "The vocabulary gives a the id one, cat the id two, and sat the id three. Encode the sentence, a cat sat, padded to a length of five.", "Pause and think.",
  "One, two, three, zero, zero.", "Three ids for the three words, and two zeros of padding."], a_at=3)

# ---------------- Lesson 2
section(2, "Embeddings", "a learned vector for every word",
 ["Lesson 2. Embeddings.", "Ids are only names. To compute with words, the network needs to turn each id into something it can learn from."], "Lesson 2: Embeddings")
add("bullets", ["That something is an embedding: a vector of numbers for every word in the vocabulary.",
 "An embedding layer is simply a table, with one row for each id. To embed a word, it looks up the row with that id.",
 "The rows start as random numbers. They are parameters, so training adjusts them, like any other weight.",
 "After training, words that are used in similar ways end up with similar vectors.",
 "The length of each vector is yours to choose. We'll use sixteen. Large language models use thousands."],
 ch="What an embedding is", head="An embedding is a lookup table",
 items=["One row of numbers for each id", "Embedding a word: look up its row", "The rows are learned parameters", "Similar words get similar vectors"])
code("nn.Embedding", ["N n dot Embedding takes the number of rows, nineteen, for eighteen words and the padding. And the length of each vector: four, just for this demonstration.",
 "Padding i d x equals zero tells it that row zero is padding. That row stays at zero, and is never trained.",
 "Encode one sentence, and pass the ids in.",
 "Seven ids go in. Seven vectors of four numbers come out.",
 "Here is the vector for the word good. Four random numbers, for now.",
 "And the vector at a padded position: all zeros."],
 ["torch.manual_seed(0)", "emb = nn.Embedding(19, 4, padding_idx=0)", "ids = torch.tensor(encode(\"the film is good\"))", "e = emb(ids)", "print(e.shape)", "print([round(v, 2) for v in e[3].tolist()])", "print(e[6].tolist())"],
 ["torch.Size([7, 4])", "[0.52, 2.3, -1.47, -1.59]", "[0.0, 0.0, 0.0, 0.0]"],
 [{"hl": [1]}, {"hl": [1]}, {"hl": [2, 3]}, {"hl": [4], "out": 1}, {"hl": [5], "out": 2}, {"hl": [6], "out": 3}], ch="nn.Embedding", pre=TEXT, maxh=5.6)
add("flow", ["With embeddings, we can already build a first network that reads.",
 "Embed every token of the sentence.",
 "Average the vectors of the real tokens into one single vector. This is called mean pooling.",
 "And classify that vector with a small network.",
 "Averaging forgets the order of the words completely. That is why this is called a bag of words model: the sentence is treated as a bag that the words were thrown into."],
 ch="A first network", head="A bag of words network", steps=["Embed each\ntoken", "Average\nthe vectors", "Small\nclassifier", "Positive or\nnegative"], note="The average forgets the order", at=[1, 2, 3, 4, 4])
worked(2, "a bag of words classifier", "Train a network that embeds each word,\naverages the vectors, and classifies.\nHow well can it read the reviews?", "embed, average, classify",
 ["Let's work through an example. We'll train a network that embeds each word, averages the vectors, and classifies the average.",
  "Then we'll ask how well it can read our reviews, and why."])
code("Mean pooling and the model", ["Mean pool averages the vectors of the real tokens only.",
 "Real marks the positions where the id is not zero.",
 "Add up the vectors there, and divide by how many there are.",
 "The model has an embedding table, with vectors of length sixteen.",
 "And a small classifier with two outputs: negative, and positive.",
 "Forward: embed, average, classify."],
 POOL + BAG, [],
 [{"hl": [0, 1, 2, 3]}, {"hl": [1]}, {"hl": [2, 3]}, {"hl": [7, 8]}, {"hl": [9, 10, 11]}, {"hl": [12, 13, 14]}], ch="Mean pooling and the model", pre=IMP, maxh=6.2)
code("Train the bag of words network", ["Split the reviews at random: four hundred and sixty for training, one hundred and sixteen for testing.",
 "The training function is the loop you know, with Adam, for thirty epochs.",
 "Train the model.",
 "On the training set, it gets seventy percent right.",
 "On the test set, fifty-three percent. With two classes, that is hardly better than tossing a coin."],
 SPLIT + RUNBAG + ["print(accuracy(bag, Xtr, ytr))", "print(accuracy(bag, Xte, yte))"],
 ["0.7", "0.534"],
 [{"hl": [0, 1, 2, 3, 4]}, None, {"hl": [5, 6, 7]}, {"hl": [8], "out": 1}, {"hl": [9], "out": 2}], ch="Train the bag of words network", pre=TEXT + SPLIT + TOOLS + POOL + BAG + ACC + TRAIN, maxh=5.6)
code("Why it fails", ["Why so poor? Encode two reviews with opposite meanings: good, not bad. And bad, not good.",
 "Sort the ids of each, and compare.",
 "True. They are the same seven ids, in a different order. After averaging, the two sentences are exactly the same vector. No classifier, however clever, can give them different labels."],
 ["a = encode(\"the film was good , not bad\")", "b = encode(\"the film was bad , not good\")", "print(sorted(a) == sorted(b))"],
 ["True"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [2], "out": 1}], ch="Why it fails", pre=TEXT)
add("table", ["Step by step, through the three kinds of review.",
 "Plain reviews are easy. The adjective alone decides.",
 "Negated reviews are possible. The bag contains the word not.",
 "Contrasts are impossible. Both versions put the same words in the bag, so the network can only guess.",
 "Two thirds of our reviews are contrasts. So the bag of words network is stuck, however long we train it."],
 ch="Step by step", head="Step by step: what the bag can tell", cols=["Kind", "In the bag", "Can it tell?"], widths=[2.8, 5.8, 3.4],
 rows=[["Plain", "good", "Yes"], ["Negated", "not, good", "Yes"], ["Contrast", "good, not, bad", "No: a guess"]])
tips(["Result: 0.70 on training, 0.53 on test", "Tip: use padding_idx=0 in nn.Embedding", "Tip: average only the real tokens"],
 ["The result: seventy percent on the training set, and fifty-three on the test set.",
  "A tip. Pass padding i d x equals zero to the embedding layer.",
  "Another tip. When you average, average only the real tokens, not the padding."])
mistakes(["Averaging the padding in", "Expecting a bag to know word order", "Blaming the training for a model limit"],
 ["Three mistakes to avoid.", "First, averaging the padding in. A short sentence would be watered down.",
  "Second, expecting a bag of words to know the order of the words.",
  "Third, blaming the training, when the model itself is the limit. More epochs can't fix a network that can't see the difference."])
practice("nn.Embedding(1000, 32)\nHow many parameters does it have?\nWhat shape comes out for ids of shape [8, 20]?",
 "32,000 parameters.   Output: [8, 20, 32]",
 ["Your turn.", "An embedding layer has one thousand rows, and vectors of length thirty-two. How many parameters does it have? And what shape comes out, for a batch of ids with eight rows and twenty columns?", "Pause and think.",
  "Thirty-two thousand parameters, and an output of eight, by twenty, by thirty-two.", "One thousand rows of thirty-two numbers. And every id is replaced by a vector, so a new dimension of thirty-two is added at the end."], a_at=3)

# ---------------- Lesson 3
section(3, "Attention by Hand", "scores, weights, a weighted sum",
 ["Lesson 3. Attention, by hand.", "To read not good correctly, the word good needs to know that not stands in front of it. Attention is how words look at each other."], "Lesson 3: Attention by hand")
add("flow", ["Here is the idea, for one word of a sentence.",
 "Compare this word's vector with the vector of every word in the sentence. Each comparison gives a score: how relevant is that word to this one?",
 "Turn the scores into weights with soft max, so that they are positive, and add up to one.",
 "Take the weighted sum of all the vectors, using those weights.",
 "The result is a new vector for our word: a blend of the whole sentence, with the most relevant words counting the most."],
 ch="The idea", head="Attention, for one word", steps=["Score every\nword", "Softmax:\nweights", "Weighted\nsum", "A new\nvector"], note="Each word becomes a blend of the sentence", at=[1, 2, 3, 4, 4])
add("bullets", ["How do you compare two vectors? With the dot product, which you met in Math for A I.",
 "Multiply the two vectors, element by element, and add up.",
 "When two vectors point in a similar direction, their dot product is large. When they are unrelated, it is near zero.",
 "So the score between two words is the dot product of their vectors.",
 "Because every word of a sentence attends to the words of that same sentence, this is called self attention."],
 ch="The score", head="The score is a dot product",
 items=["Dot product: multiply and add", "Similar direction: a large score", "Score of two words: their dot product", "Within one sentence: self-attention"])
code("One word attends", ["Here are three words, as vectors of two numbers.",
 "Our word is the third one. In attention, the vector that does the asking is called the query.",
 "Its scores are the dot products with all three vectors: one, one, and two. It scores highest against itself.",
 "Soft max turns the scores into weights: zero point two one, zero point two one, and zero point five eight.",
 "And the weighted sum of the three vectors is the new vector for our word."],
 ["x = torch.tensor([[1., 0], [0, 1], [1, 1]])", "q = x[2]", "scores = x @ q", "print(scores.tolist())", "w = torch.softmax(scores, dim=0)", "print([round(v, 3) for v in w.tolist()])", "out = w @ x", "print([round(v, 3) for v in out.tolist()])"],
 ["[1.0, 1.0, 2.0]", "[0.212, 0.212, 0.576]", "[0.788, 0.788]"],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [2, 3], "out": 1}, {"hl": [4, 5], "out": 2}, {"hl": [6, 7], "out": 3}], ch="One word attends", pre=IMP, maxh=5.6)
worked(3, "every word attends", "Compute self-attention for all three words\nat once: a 3 by 3 table of weights,\nand three new vectors.", "softmax(x @ x.T / sqrt(d)) @ x",
 ["Let's work through an example. We'll compute self attention for all three words at once.",
  "That gives a three by three table of weights, and three new vectors."])
code("Every word attends", ["X, times its own transpose, gives every dot product at once: a three by three table of scores. Row i holds the scores of word i.",
 "The scores are divided by the square root of the vector length, here two. That keeps them from growing too large when the vectors are long.",
 "Soft max, along each row.",
 "Here are the weights. The first word gives forty percent of its attention to itself, twenty to the second word, and forty to the third.",
 "Every row adds up to one.",
 "And the weights, times x, give three new vectors, one for each word."],
 ["scores = x @ x.T / 2 ** 0.5", "W = torch.softmax(scores, dim=1)", "for row in W:", "    print([round(v, 2) for v in row.tolist()])", "print(W.sum(dim=1).tolist())", "out = W @ x", "print(out.shape)"],
 ["[0.4, 0.2, 0.4]", "[0.2, 0.4, 0.4]", "[0.25, 0.25, 0.5]", "[1.0, 1.0, 1.0]", "torch.Size([3, 2])"],
 [{"hl": [0]}, {"hl": [0]}, {"hl": [1]}, {"hl": [2, 3], "out": 3}, {"hl": [4], "out": 4}, {"hl": [5, 6], "out": 5}], ch="Every word attends", pre=IMP + ["x = torch.tensor([[1., 0], [0, 1], [1, 1]])"], maxh=5.6)
add("table", ["Step by step, for the first word.",
 "Its dot products with the three words are one, zero, and one.",
 "Divided by the square root of two: zero point seven one, zero, and zero point seven one.",
 "After soft max: zero point four, zero point two, and zero point four.",
 "So its new vector is forty percent of the first word, twenty percent of the second, and forty percent of the third."],
 ch="Step by step", head="Step by step: the first word", cols=["Step", "Word 1", "Word 2", "Word 3"], widths=[4.6, 2.5, 2.5, 2.5],
 rows=[["Dot product", "1", "0", "1"], ["Divided by sqrt(2)", "0.71", "0", "0.71"], ["Softmax: weights", "0.40", "0.20", "0.40"]])
tips(["Result: a 3 by 3 table of weights", "Tip: every row of weights adds up to 1", "Tip: the output has the shape of the input"],
 ["The result: a three by three table of attention weights, and three new vectors.",
  "A tip. Every row of weights adds up to one.",
  "Another tip. The output has the same shape as the input. Attention doesn't shorten a sentence. It rewrites every word in the light of the others."])
mistakes(["Softmax along the wrong dimension", "Thinking attention only looks nearby", "Expecting plain attention to know order"],
 ["Three mistakes to avoid.", "First, taking the soft max along the wrong dimension. Each word's own weights must add up to one.",
  "Second, thinking that attention only looks at nearby words. Any word can attend to any other, however far apart.",
  "Third, expecting plain attention to know the order of the words. It doesn't, and lesson 4 fixes that."])
practice("A word's attention scores are  [2, 2, 2, 2].\nWhat are its attention weights?",
 "[0.25, 0.25, 0.25, 0.25]\nEqual scores give equal weights.",
 ["Your turn.", "A word's attention scores are two, two, two, and two. What are its attention weights?", "Pause and think.",
  "A quarter each.", "Equal scores give equal weights, and four equal weights that add up to one are zero point two five each."], a_at=3)

# ---------------- Lesson 4
section(4, "The Attention Layer", "nn.MultiheadAttention, masks and positions",
 ["Lesson 4. The attention layer.", "In lesson 3, the words attended with their raw vectors. A real attention layer adds parameters, so that the network can learn what to pay attention to."], "Lesson 4: The attention layer")
add("table", ["The layer gives every word three learned views of its vector.",
 "The query: what this word is looking for.",
 "The key: what this word offers, to be matched against the queries of the others.",
 "The value: what this word passes on, when another word attends to it.",
 "The scores are dot products of queries with keys, and the output is the weighted sum of the values. Each view is a linear layer, so training decides what words look for."],
 ch="Query, key, value", head="Query, key and value", cols=["View", "Its role"], widths=[3.0, 9.2],
 rows=[["Query", "What this word is looking for"], ["Key", "What this word offers"], ["Value", "What this word passes on"]])
code("nn.MultiheadAttention", ["Pie Torch packs all of this into Multi head Attention. It takes the vector length, sixteen, and the number of heads. One head is one set of attention weights. Batch first means our tensors start with the batch dimension.",
 "Take five reviews, and embed them.",
 "Pad marks the padded positions.",
 "Call the layer with x three times: as the source of the queries, the keys, and the values. That is self attention. The key padding mask tells it which positions to ignore.",
 "It returns two things. The new vectors, with the same shape as the input. And the attention weights: for each review, a seven by seven table.",
 "Here are the weights of the first word of the first review. Four real words share the attention. The three padded positions get exactly zero."],
 DEMO + ["print(out.shape, w.shape)", "print([round(v, 2) for v in w[0, 0].tolist()])"],
 ["torch.Size([5, 7, 16]) torch.Size([5, 7, 7])", "[0.25, 0.34, 0.19, 0.22, 0.0, 0.0, 0.0]"],
 [{"hl": [2, 3]}, {"hl": [4, 5]}, {"hl": [6]}, {"hl": [7]}, {"hl": [8], "out": 1}, {"hl": [9], "out": 2}], ch="nn.MultiheadAttention", pre=TEXT, maxh=5.9)
add("bullets", ["One problem is left, and it is the one that sank the bag of words.",
 "Attention compares every word with every other, but nothing in it says which word came first. Shuffle the words, and each one gets the same new vector as before.",
 "The fix is simple. Give every position its own learned vector: one for position zero, one for position one, and so on.",
 "Add the position's vector to the word's vector, before attention.",
 "Now the word not at position three, and the word not at position five, look different to the network. Order has become visible."],
 ch="Positions", head="Attention needs positions",
 items=["Attention alone ignores word order", "A learned vector for every position", "Add it to the word's vector", "Now the order is visible"])
code("Position embeddings", ["A position embedding is one more embedding table: seven positions, vectors of length sixteen.",
 "Look up positions zero to six.",
 "Seven vectors of sixteen numbers.",
 "Adding them to x gives the same shape as before. The seven position vectors are added to every review in the batch."],
 ["pos = nn.Embedding(7, 16)", "p = pos(torch.arange(7))", "print(p.shape)", "print((x + p).shape)"],
 ["torch.Size([7, 16])", "torch.Size([5, 7, 16])"],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}], ch="Position embeddings", pre=TEXT + DEMO)
worked(4, "an attention network", "Build a network for the reviews:\nword + position embeddings, one attention\nlayer, mean pooling, a small classifier.", "embed, add positions, attend, pool, classify",
 ["Let's work through an example. We'll build a network for the reviews, with word and position embeddings, and one attention layer.",
  "After the attention layer, it averages the new vectors, and classifies, exactly as the bag of words network did."])
code("The layers", ["Here is the constructor.",
 "A switch, use pos, so that we can turn the positions off later, for an experiment.",
 "The word embeddings, as before.",
 "The position embeddings.",
 "The attention layer, with one head.",
 "And the same small classifier as before."],
 ATT, [],
 [None, {"hl": [3]}, {"hl": [4, 5]}, {"hl": [6]}, {"hl": [7, 8]}, {"hl": [9, 10, 11]}], ch="The layers", pre=IMP, maxh=6.2)
code("The forward pass", ["And the forward method.",
 "Embed the words.",
 "Add the position vectors.",
 "Mark the padding.",
 "Self attention. The underscore throws the weights away, because we only need the new vectors.",
 "Then average over the real tokens, and classify.",
 "Try it on five reviews: five rows of two scores come out."],
 FWD + ["torch.manual_seed(0)", "model = AttNet()", "print(model(X[:5]).shape)"],
 ["torch.Size([5, 2])"],
 [None, {"hl": [1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [5, 6]}, {"hl": [7]}, {"hl": [8, 9, 10], "out": 1}], ch="The forward pass", pre=TEXT + POOL + ATT, maxh=5.9)
add("table", ["Step by step, with the shapes for a batch of five reviews.",
 "The ids: five by seven.",
 "After the embeddings, and adding the positions: five, by seven, by sixteen.",
 "After attention: still five, by seven, by sixteen. Every word has been rewritten.",
 "After mean pooling: five by sixteen. And after the classifier: five by two."],
 ch="Step by step", head="Step by step: the shapes", cols=["Stage", "Shape"], widths=[7.2, 5.0],
 rows=[["Ids", "[5, 7]"], ["Embeddings + positions", "[5, 7, 16]"], ["After attention", "[5, 7, 16]"], ["After mean pooling", "[5, 16]"], ["Scores", "[5, 2]"]])
tips(["Result: ids in, two scores out", "Tip: pass a mask for the padding", "Tip: add positions before attention"],
 ["The result: a network that takes ids, and gives two scores.",
  "A tip. Always pass a mask for the padding.",
  "Another tip. Add the positions before the attention layer, not after."])
mistakes(["Forgetting batch_first=True", "Leaving out the padding mask", "Leaving out the positions"],
 ["Three mistakes to avoid.", "First, forgetting batch first equals true. Without it, the layer expects the sequence dimension first.",
  "Second, leaving out the padding mask. Real words would attend to empty positions.",
  "Third, leaving out the positions. Let's see what that costs."])
practice("Self-attention runs on a batch of shape\n[32, 10, 64]   (batch, tokens, vector length).\nWhat are the shapes of the output\nand of the attention weights?",
 "Output: [32, 10, 64].   Weights: [32, 10, 10]",
 ["Your turn.", "Self attention runs on a batch of thirty-two sentences, of ten tokens each, with vectors of length sixty-four. What are the shapes of the output, and of the attention weights?", "Pause and think.",
  "The output is thirty-two, by ten, by sixty-four. The weights are thirty-two, by ten, by ten.", "The output keeps the shape of the input. And every one of the ten tokens has ten weights, one for each token of its sentence."], a_at=3)

# ---------------- Lesson 5
section(5, "Training a Network That Reads", "bag of words, attention, attention with positions",
 ["Lesson 5. Training a network that reads.", "Once more, the training loop doesn't change. So let's run a fair experiment."], "Lesson 5: Training a network that reads")
add("table", ["We'll compare three networks, on the same reviews, with the same training.",
 "The bag of words network from lesson 2.",
 "The attention network, with its positions switched off.",
 "And the attention network with positions.",
 "If the argument of this unit is right, only the third one can read the contrasts."],
 ch="The experiment", head="The experiment: three networks", cols=["Network", "Words interact?", "Sees order?"], widths=[5.6, 3.6, 3.0],
 rows=[["Bag of words", "No", "No"], ["Attention, no positions", "Yes", "No"], ["Attention + positions", "Yes", "Yes"]])
worked(5, "three networks, one test", "Train the three networks for 30 epochs each.\nCompare their accuracy on 116 test reviews.", "same data, same loop, three models",
 ["Let's work through an example. We'll train the three networks, for thirty epochs each.",
  "Then we'll compare their accuracy on the one hundred and sixteen test reviews."])
code("Attention without positions", ["First, the attention network with use pos set to false.",
 "The same seed, and the same training.",
 "On the training set: sixty-five percent.",
 "On the test set: sixty-four percent. Better than the bag of words, but still far from reading. Without positions, good, not bad, and bad, not good, are still the same to it."],
 ["torch.manual_seed(0)", "nopos = AttNet(use_pos=False)", "train(nopos)", "print(accuracy(nopos, Xtr, ytr))", "print(accuracy(nopos, Xte, yte))"],
 ["0.646", "0.638"],
 [{"hl": [1]}, {"hl": [0, 2]}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}], ch="Attention without positions", pre=BASE + ATT + FWD)
code("Attention with positions", ["Now the full network.",
 "The same seed, and the same training.",
 "On the training set: one point zero. Every review is read correctly.",
 "And on the test set: one point zero as well. One hundred and sixteen reviews that it has never seen, and not one mistake."],
 ["torch.manual_seed(0)", "model = AttNet()", "train(model)", "print(accuracy(model, Xtr, ytr))", "print(accuracy(model, Xte, yte))"],
 ["1.0", "1.0"],
 [{"hl": [1]}, {"hl": [0, 2]}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}], ch="Attention with positions", pre=BASE + ATT + FWD)
code("Where the bag fails", ["One more look at the bag of words network. Let's split the test reviews by kind, using their length: four tokens for plain, five for negated, seven for a contrast.",
 "For each kind, print the accuracy of the bag of words network, and of the attention network.",
 "Plain reviews: both networks get everything right.",
 "Negated reviews: both get everything right, too. The word not is in the bag.",
 "Contrasts: the attention network is perfect. The bag of words scores zero point three two five. That is worse than tossing a coin.",
 "Here is why. It memorized the contrasts in its training set. And for many of those, the test set holds the mirror image: the same words in the other order, with the opposite label. So what it memorized is exactly wrong."],
 ["n = (Xte != 0).sum(dim=1)", "for k in [4, 5, 7]:", "    m = n == k", "    print(k, accuracy(bag, Xte[m], yte[m]),", "          accuracy(model, Xte[m], yte[m]))"],
 ["4 1.0 1.0", "5 1.0 1.0", "7 0.325 1.0"],
 [{"hl": [0]}, {"hl": [1, 2, 3, 4]}, {"hl": [3, 4], "out": 1}, {"hl": [3, 4], "out": 2}, {"hl": [3, 4], "out": 3}, {"hl": [3, 4], "out": 3}], ch="Where the bag fails", pre=BASE + BAG + RUNBAG + ATT + FWD + ["torch.manual_seed(0)", "model = AttNet()", "train(model)"])
add("table", ["Step by step.",
 "The bag of words network: fifty-three percent on the test set.",
 "Attention without positions: sixty-four percent.",
 "Attention with positions: one hundred percent.",
 "A word of honesty. These reviews follow three simple patterns, so a perfect score is possible here. Real language is far messier. But the lesson carries over: the network needed both things. Words that can look at each other, and a sense of where each word stands."],
 ch="Step by step", head="Step by step: the three results", cols=["Network", "Training", "Test"], widths=[6.0, 3.1, 3.1],
 rows=[["Bag of words", "0.700", "0.534"], ["Attention, no positions", "0.646", "0.638"], ["Attention + positions", "1.000", "1.000"]])
tips(["Result: 0.53, 0.64 and 1.00 on the test set", "Tip: change one thing at a time", "Tip: ask what the model cannot see"],
 ["The result: fifty-three, sixty-four, and one hundred percent on the test set.",
  "A tip. In an experiment, change one thing at a time. Here, only the model changed.",
  "Another tip. When a model is stuck, ask what it cannot see."])
mistakes(["Training longer to fix a blind model", "Comparing models on different splits", "Reading a toy result as a general one"],
 ["Three mistakes to avoid.", "First, training longer to fix a model that is blind to what matters.",
  "Second, comparing models on different splits of the data.",
  "Third, reading a result on a toy problem as a general one. It shows what a model can do, not how it will do on real text."])
practice("An attention network without positions\nreads  \"dog bites man\".\nDoes it give a different result for\n\"man bites dog\" ?",
 "No. Same words, so the same pooled vector.\nIt needs position embeddings.",
 ["Your turn.", "An attention network without positions reads the sentence, dog bites man. Does it give a different result for, man bites dog?", "Pause and think.",
  "No.", "The words are the same, so after pooling, the vector is the same. To tell the two apart, the network needs position embeddings."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 7 together.", "We'll write the review reader as one complete program, from raw sentences to predictions."],
 ch="Putting it all together: a network that reads", tag="Putting it all together", color="#ffd166", title="A Network That Reads", sub="tokens, embeddings, positions, attention")
add("flow", ["Here is the plan.",
 "Turn the reviews into padded ids, and split off a test set.",
 "Define the attention network.",
 "Train it for thirty epochs.",
 "Then test it, and ask it to read a few reviews it has never seen."],
 ch="The plan", head="The plan", steps=["1. Ids\nand split", "2. Attention\nnetwork", "3. Train\n30 epochs", "4. Test\nand read"], note="Every lesson of this unit, in one program", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: data", ["Part one: the data. The list of reviews is the one we generated in lesson 1.",
 "The vocabulary, numbered from one.",
 "The function encode, which looks up the ids, and pads to seven.",
 "The tensors X and y.",
 "And a random split: four hundred and sixty reviews for training, one hundred and sixteen for testing. The loss and the loader are the same as ever."],
 VOC + ENC + XY + SPLIT, [],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6]}, {"hl": [7, 8]}, {"hl": [9, 10, 11, 12, 13]}], ch="Part 1: data", pre=IMP + DATA, maxh=6.2)
code("The complete program, part 2: the model", ["Part two: the model. Its layers are the ones from lesson 4: word embeddings, position embeddings, attention, and a classifier.",
 "Forward. Embed the words, and add the positions.",
 "Self attention, with the padding masked.",
 "Mean pooling, and the classifier.",
 "Build it, and count: one thousand eight hundred and ten parameters."],
 FWD + ["torch.manual_seed(0)", "model = AttNet()", "print(sum(p.numel()", "          for p in model.parameters()))"],
 ["1810"],
 [None, {"hl": [1, 2, 3]}, {"hl": [4, 5, 6]}, {"hl": [7]}, {"hl": [8, 9, 10, 11], "out": 1}], ch="Part 2: the model", pre=TEXT + POOL + ATT, maxh=5.9)
code("The complete program, part 3: training", ["Part three: training.",
 "Fix the seed, build the model, and create Adam.",
 "Thirty epochs of the mini batch loop.",
 "Print the average loss for the first four epochs, and for the last.",
 "After the first epoch, the loss is zero point six seven. That is the loss of a network that is guessing between two classes.",
 "Then it falls fast: zero point two six, zero point one three, zero point zero nine. Within a few epochs, the network has found the pattern.",
 "And by the end, the loss rounds to zero."],
 CAPTRAIN,
 ["0 0.666", "1 0.261", "2 0.127", "3 0.086", "29 0.0"],
 [None, {"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6, 7, 8, 9, 10, 11, 12]}, {"hl": [13, 14, 15]}, {"hl": [14, 15], "out": 1}, {"hl": [14, 15], "out": 4}, {"hl": [14, 15], "out": 5}], ch="Part 3: training", pre=TEXT + SPLIT + TOOLS + POOL + ACC + ATT + FWD, **SIDE)
code("The complete program, part 4: test and read", ["Part four: the test.",
 "The test accuracy is one point zero.",
 "The function predict encodes one sentence, runs the model, and returns the probability that the review is positive.",
 "Now take the first four test reviews, and print each one, with the prediction, and the true label.",
 "Good, not bad: the probability of positive is one, and the label is one.",
 "Every prediction matches its label. The network reads the order of the words."],
 ["print(accuracy(model, Xte, yte))"] + PRED + ["for i in te[:4].tolist():", "    s, label = data[i]", "    print(s, \"|\", predict(s), label)"],
 ["1.0", "the book seemed good , not bad | 1.0 1", "the game seemed dull | 0.0 0", "the show is good , not bad | 1.0 1", "the game is boring , not great | 0.0 0"],
 [None, {"hl": [0], "out": 1}, {"hl": [1, 2, 3, 4, 5, 6]}, {"hl": [7, 8, 9]}, {"hl": [7, 8, 9], "out": 2}, {"hl": [7, 8, 9], "out": 5}], ch="Part 4: test and read", pre=TEXT + SPLIT + TOOLS + POOL + ACC + ATT + FWD + CAPTRAIN[:-3], maxh=6.3, y=-0.65)
add("bullets", ["What you have just built is, in miniature, the core of a transformer: the kind of network behind today's large language models.",
 "They start the same way: tokens, embeddings, and positions.",
 "They use the same attention, with many heads, in many layers stacked on top of each other.",
 "And they have billions of parameters, where ours has under two thousand.",
 "The scale is different. The idea is the one you now know. We'll build on it in the next course, on large language models."],
 ch="The bigger picture", head="From this network to language models",
 items=["Tokens, embeddings, positions: the same", "Attention: many heads, many layers", "Billions of parameters, not 1,810", "The same idea, at a different scale"])
add("bullets", ["Here is Unit 7 in four lines.",
 "Text becomes tokens, tokens become ids, and short sentences are padded.",
 "An embedding gives every id a learned vector.",
 "Attention lets every word become a weighted blend of the others.",
 "And position embeddings tell the network the order."],
 ch="Unit 7 in four lines", head="Unit 7 in four lines",
 items=["Text to tokens to padded ids", "Embedding: a learned vector per id", "Attention: a weighted blend of the words", "Positions: the order of the words"])
practice("Your model reads short sentences\nworse than long ones.\nThe short ones contain a lot of padding.\nWhat would you check first?",
 "The padding mask (key_padding_mask),\nand that pooling skips the padding.",
 ["One last question.", "Your attention model reads short sentences worse than long ones. The short ones contain a lot of padding. What would you check first?", "Pause and think.",
  "The padding mask.", "Check that the attention layer receives the key padding mask, and that the pooling skips the padded positions. Otherwise the padding is diluting the short sentences."], a_at=3)
add("outro", ["That's Unit 7. You can turn text into padded ids, embed them, compute attention by hand, and build and train an attention network that reads the order of words.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, Unit 8: a complete deep learning project. You'll take one problem from raw data to a tested, saved model, using everything in this course."], next="Next: Unit 8, A Complete Deep Learning Project")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] in ("plot", "matrix", "graph"): assert len(s.get("steps", [])) <= len(s["say"]), s["head"]
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
