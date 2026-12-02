from llm_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="llm_u5", course=COURSE, unit_no=5, unit="Building a Small GPT", units=UNITS,
 title="Large Language Models, Unit 5: Building a Small GPT From Scratch in PyTorch",
 summary="Build a complete GPT, small enough to train on a laptop in under a minute. In this unit you stack the transformer blocks from Unit 4 into a real GPT model, with token embeddings, position embeddings, a final normalization and an output layer. Prepare a text for training with a character tokenizer, a training and validation split, and random mini-batches. Train the model, watch the training and validation loss fall together, and save the result. Then let your GPT write, count how many of its sentences are correct and how many are completely new, and run an experiment that shows why the length of the context matters. Finish by comparing your model, part by part, with a GPT of real size. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program. Every program shown has been run, and its real output is on screen.",
 prev="Large Language Models, Unit 4: Self-Attention and the Transformer Block", next="Large Language Models, Unit 6: Generating Text: Sampling and Decoding",
 tags="build GPT from scratch, small GPT, GPT in PyTorch, transformer language model, train a language model, character level GPT, mini-batches, validation loss, text generation, context length, GPT architecture, large language models, LLM course, how ChatGPT works, PyTorch, Sigma AI Academy",
 hashtags="#LLM #GPT #PyTorch",
 thumb=("LANGUAGE MODELS  ·  UNIT 5", "BUILD", "A GPT", "from scratch, in PyTorch"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
IMP = ["import random", "import torch", "import torch.nn as nn", "import torch.nn.functional as F"]
TEXT1 = ['who = {"the cat": "garden",', '       "the dog": "garden",', '       "a bird": "forest",', '       "the fox": "forest",', '       "my sister": "market",', '       "the king": "market"}', 'does = ["sees", "likes", "finds",', '        "wants", "paints"]', 'what = ["a red ball", "a blue kite",', '        "a toy boat", "a green door",', '        "a big cake", "an old clock"]']
TEXT2 = ["def sentence():", "    w = random.choice(list(who))", "    d = random.choice(does)", "    t = random.choice(what)", '    p = random.choice(["in", "near"])', '    return f"{w} {d} {t} {p} the {who[w]}."', "random.seed(0)", "lines = [sentence() for _ in range(400)]", 'text = "\\n".join(lines) + "\\n"']
TEXT = TEXT1 + TEXT2
TOK = ["chars = sorted(set(text))", "V = len(chars)", "stoi = {c: i for i, c in enumerate(chars)}", "data = torch.tensor([stoi[c] for c in text])", "n = int(0.9 * len(data))", "train, val = data[:n], data[n:]", "def decode(ids):", '    return "".join(chars[i] for i in ids)']
BATCH = ["def windows(d, idx, T):", "    x = torch.stack([d[j:j + T] for j in idx])", "    y = torch.stack([d[j + 1:j + T + 1]", "                     for j in idx])", "    return x, y", "def get_batch(d, B, T):", "    idx = torch.randint(len(d) - T, (B,))", "    return windows(d, idx, T)"]
HEAD = ["class Head(nn.Module):", "    def __init__(self, d, hs):", "        super().__init__()", "        self.q = nn.Linear(d, hs, bias=False)", "        self.k = nn.Linear(d, hs, bias=False)", "        self.v = nn.Linear(d, hs, bias=False)", "    def forward(self, x):", "        T = x.shape[1]", "        q, k = self.q(x), self.k(x)", "        v = self.v(x)", "        s = q @ k.transpose(1, 2)", "        s = s / k.shape[-1] ** 0.5", "        low = torch.tril(torch.ones(T, T))", "        s = s.masked_fill(low == 0, -torch.inf)", "        self.w = F.softmax(s, dim=-1)", "        return self.w @ v"]
BLOCK = ["class Block(nn.Module):", "    def __init__(self, d, n):", "        super().__init__()", "        hs = d // n", "        self.heads = nn.ModuleList(", "            Head(d, hs) for _ in range(n))", "        self.proj = nn.Linear(d, d)", "        self.ff = nn.Sequential(", "            nn.Linear(d, 4 * d), nn.ReLU(),", "            nn.Linear(4 * d, d))", "        self.ln1 = nn.LayerNorm(d)", "        self.ln2 = nn.LayerNorm(d)", "    def forward(self, x):", "        y = self.ln1(x)", "        y = [h(y) for h in self.heads]", "        x = x + self.proj(torch.cat(y, -1))", "        return x + self.ff(self.ln2(x))"]
GPT = ["class GPT(nn.Module):", "    def __init__(self, V, d, heads, layers, T):", "        super().__init__()", "        self.T = T", "        self.tok = nn.Embedding(V, d)", "        self.pos = nn.Embedding(T, d)", "        bs = [Block(d, heads)", "              for _ in range(layers)]", "        self.blocks = nn.Sequential(*bs)", "        self.ln = nn.LayerNorm(d)", "        self.out = nn.Linear(d, V)", "    def forward(self, x):", "        p = torch.arange(x.shape[1])", "        h = self.tok(x) + self.pos(p)", "        h = self.ln(self.blocks(h))", "        return self.out(h)"]
EST = ["@torch.no_grad()", "def estimate(model, d):", "    T = model.T", "    idx = range(0, len(d) - T - 1, T)", "    x, y = windows(d, idx, T)", "    logits = model(x).view(-1, V)", "    loss = F.cross_entropy(logits, y.view(-1))", "    return round(loss.item(), 3)"]
FIT = ["def fit(model, steps, show=True):", "    opt = torch.optim.AdamW(model.parameters(),", "                            lr=3e-3)", "    for step in range(steps + 1):", "        x, y = get_batch(train, 32, model.T)", "        out = model(x).view(-1, V)", "        loss = F.cross_entropy(out, y.view(-1))", "        opt.zero_grad()", "        loss.backward()", "        opt.step()", "        if show and step % 500 == 0:", "            print(step, estimate(model, train),", "                  estimate(model, val))"]
GEN = ["@torch.no_grad()", "def generate(model, start, n):", "    ids = [stoi[c] for c in start]", "    x = torch.tensor([ids])", "    for _ in range(n):", "        logits = model(x[:, -model.T:])[:, -1]", "        p = F.softmax(logits, dim=-1)", "        nxt = torch.multinomial(p, 1)", "        x = torch.cat([x, nxt], dim=1)", "    return decode(x[0].tolist())"]
GOOD = ['good = {f"{w} {d} {t} {p} the {who[w]}."', "        for w in who for d in does", '        for t in what for p in ("in", "near")}']
MK = ["torch.manual_seed(0)", "model = GPT(V, 32, 4, 2, 48)"]
DATA = IMP + TEXT + TOK + BATCH
NET = HEAD + BLOCK + GPT
C8 = ["torch.manual_seed(0)", "small = GPT(V, 32, 4, 2, 8)", "fit(small, 2500, show=False)", "print(estimate(small, val))", "torch.manual_seed(1)", 'out = generate(small, "\\n", 2000)', 'out = out.split("\\n")[1:-1]', "print(len(out), sum(s in good for s in out))"]
LOAD = DATA + NET + EST + FIT + GEN + ["model = GPT(V, 32, 4, 2, 48)", 'model.load_state_dict(torch.load("gpt.pt"))']

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Large Language Models, Unit 5: building a small GPT.",
 "You have every part now: tokens, embeddings, attention, and the transformer block. In this unit, you'll put them together into a complete GPT, train it, and watch your own model write.",
 "First, from one block to a GPT.",
 "Then the data: tokens, a split, and batches.",
 "Training the model.",
 "Letting it write.",
 "And what changes when a GPT grows.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 5: Building a Small GPT",
 topics=["1  From one block to a GPT", "2  The data: tokens, split and batches", "3  Training", "4  Letting the model write", "5  Growing a GPT"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "From One Block to a GPT", "stack the blocks",
 ["Lesson 1. From one block to a GPT.", "In Unit 4, our model had a single transformer block. A GPT is the same design, with the blocks stacked one on top of another."], "Lesson 1: From one block to a GPT")
add("bullets", ["What does the name mean? G P T stands for generative pretrained transformer.",
 "Generative: it produces text, one token at a time.",
 "Pretrained: it is first trained on a large amount of general text, before it is used for anything specific. Unit 7 is about that.",
 "Transformer: it is built from transformer blocks.",
 "And inside, it does exactly what our models have done since Unit 1: it predicts the next token."],
 ch="What GPT means", head="What does GPT mean?",
 items=["G: generative, it writes text", "P: pretrained on a lot of text", "T: transformer, built from blocks", "Its one task: predict the next token"])
add("flow", ["Here is the whole architecture.",
 "Token embeddings, plus position embeddings. That is the input of Unit 4.",
 "Then a stack of blocks. Each block reads the vectors, and adds its own notes to them. Early blocks tend to pick up simple patterns, and later blocks build on what the earlier ones found.",
 "After the last block, one more layer normalization.",
 "And the output layer, with a score for every token in the vocabulary."],
 ch="The architecture", head="The architecture of a GPT", steps=["Token + position\nembeddings", "Block, block,\nblock, ...", "Final layer\nnorm", "Output layer:\nscores"], note="The same shape of vector flows through every block", at=[1, 2, 3, 4, 4])
add("bullets", ["Why more than one block? Think of what a single block can do.",
 "In one block, a token gathers information from the other tokens, once.",
 "With a second block, it gathers again. And this time, the other tokens already carry what they gathered in the first round. So information can travel in two hops.",
 "For example, the first block might let each letter find out which word it is part of. The second might let the end of a sentence find the character at its beginning.",
 "Every added block allows one more round of gather, then think. Depth is what lets large models combine many separate facts into one answer."],
 ch="Why stack blocks?", head="Why stack blocks?",
 items=["One block: gather once", "Two blocks: gather what was gathered", "Information travels in several hops", "Each block: one more round", "Depth combines many facts"])
add("table", ["A GPT is described by five numbers.",
 "The vocabulary size: how many tokens it knows.",
 "The embedding size: how many numbers each vector has.",
 "The number of heads in each block.",
 "The number of blocks, also called layers.",
 "And the context length: how many tokens it can look at. Our model will be tiny. For comparison, here is the smallest model of the G P T 2 family, from two thousand and nineteen: twelve layers, vectors of seven hundred and sixty-eight numbers, and a context of one thousand and twenty-four tokens."],
 ch="Five numbers", head="Five numbers describe a GPT", cols=["", "Ours", "GPT-2 (small)"], widths=[4.6, 3.4, 4.2],
 rows=[["Vocabulary size", "25", "50,257"], ["Embedding size", "32", "768"], ["Heads per block", "4", "12"], ["Blocks (layers)", "2", "12"], ["Context length", "48", "1,024"]])
code("The GPT class", ["Here is the model. Its five numbers are V, d, heads, layers, and T. The Head and the Block are the classes from Unit 4, unchanged.",
 "We keep T, the context length, because we'll need it when the model writes.",
 "The two embedding tables.",
 "A list of blocks, wrapped in Sequential, so the output of each one goes into the next.",
 "The final layer normalization, and the output layer.",
 "In forward: add the token and position embeddings.",
 "Send them through all the blocks, and normalize.",
 "And return the scores. Compare this with the model of Unit 4. Only two things are new: the stack, and the final normalization."],
 GPT, [],
 [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4, 5]}, {"hl": [6, 7, 8]}, {"hl": [9, 10]}, {"hl": [11, 12, 13]}, {"hl": [14]}, {"hl": [15]}], ch="The GPT class", pre=IMP + HEAD + BLOCK, maxh=6.3, y=-0.65)
worked(1, "create the model, and count its weights", "Create a GPT with 25 tokens, vectors of\n32 numbers, 4 heads, 2 blocks and a\ncontext of 48. Where are its weights?", "GPT(25, 32, 4, 2, 48)",
 ["Let's work through an example. We'll create a GPT with twenty-five tokens, vectors of thirty-two numbers, four heads, two blocks, and a context of forty-eight.",
  "Then we'll count its weights, part by part."])
code("Create the model", ["Create the model.",
 "Give it a batch of four sequences of forty-eight token ids. Here they are just random ids.",
 "Out come four, by forty-eight, by twenty-five scores: for every position of every sequence, a score for each of the twenty-five tokens.",
 "The model has twenty-eight thousand, four hundred and forty-one weights.",
 "And here is where they are. The two embedding tables: eight hundred, and one thousand five hundred and thirty-six. The two blocks: twenty-five thousand, two hundred and sixteen. The output layer: eight hundred and twenty-five. Almost nine tenths of the weights are in the blocks."],
 ["torch.manual_seed(0)", "model = GPT(25, 32, 4, 2, 48)", "x = torch.randint(25, (4, 48))", "print(model(x).shape)", "count = lambda m: sum(p.numel() for p", "                      in m.parameters())", "print(count(model))", "print(count(model.tok), count(model.pos),", "      count(model.blocks), count(model.out))"],
 ["torch.Size([4, 48, 25])", "28441", "800 1536 25216 825"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3], "out": 1}, {"hl": [4, 5, 6], "out": 2}, {"hl": [7, 8], "out": 3}], ch="Create the model", pre=IMP + NET, maxh=5.8, y=-0.6)
add("table", ["Step by step.",
 "Token embeddings: twenty-five rows of thirty-two. Eight hundred.",
 "Position embeddings: forty-eight rows of thirty-two. One thousand five hundred and thirty-six.",
 "Two blocks, with twelve thousand six hundred and eight weights each.",
 "The final normalization: sixty-four.",
 "And the output layer: eight hundred and twenty-five. Together, twenty-eight thousand, four hundred and forty-one."],
 ch="Step by step", head="Step by step: the weights of our GPT", cols=["Part", "Size", "Weights"], widths=[4.4, 4.6, 3.2],
 rows=[["Token embeddings", "25 x 32", "800"], ["Position embeddings", "48 x 32", "1,536"], ["2 blocks", "2 x 12,608", "25,216"], ["Final layer norm", "2 x 32", "64"], ["Output layer", "32 x 25 + 25", "825"], ["Total", "", "28,441"]])
tips(["Result: 28,441 weights, most in the blocks", "Tip: a GPT is five numbers and one class", "Tip: check the output shape first"],
 ["The result: twenty-eight thousand, four hundred and forty-one weights, and most of them are in the blocks.",
  "A tip. A whole GPT is five numbers and one class. Changing its size means changing those numbers, not the code.",
  "Another tip. Before you train anything, check the shape of the output: batch, positions, vocabulary."])
mistakes(["Forgetting the final normalization", "Sharing one block object in the stack", "Confusing layers with heads"],
 ["Three mistakes to avoid.", "First, forgetting the final normalization. The model still runs, but it trains less well.",
  "Second, putting the same block object into the stack several times. Then all the layers share one set of weights. Each layer must be a new block.",
  "Third, confusing layers with heads. Heads work side by side, inside one block. Layers work one after another."])
practice("You change the model from 2 blocks to 4,\nand nothing else. Roughly how many\nweights does it have now?",
 "About 53,700: two more blocks\nadd 2 x 12,608 = 25,216 weights.",
 ["Your turn.", "You change the model from two blocks to four, and nothing else. Roughly how many weights does it have now?", "Pause and think.",
  "About fifty-three thousand, seven hundred.", "Two more blocks add twice twelve thousand six hundred and eight, which is twenty-five thousand, two hundred and sixteen."], a_at=3)

# ---------------- Lesson 2
section(2, "The Data: Tokens, Split and Batches", "prepare a text for training",
 ["Lesson 2. The data.", "A model needs a text to learn from. Ours has to be small enough to train in under a minute, and still rich enough to be interesting."], "Lesson 2: The data: tokens, split and batches")
code("A text with a hidden rule", ["We'll write the text with a small program. Each sentence has four parts.",
 "Who: one of six characters. And notice that each one belongs to a place: the cat and the dog to the garden, the bird and the fox to the forest, my sister and the king to the market.",
 "Does: one of five verbs.",
 "What: one of six things."],
 TEXT1, [],
 [None, {"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [6, 7]}, {"hl": [8, 9, 10]}], ch="A text with a hidden rule", pre=IMP, maxh=6.0, y=-0.6)
code("Make the sentences", ["The function sentence picks a character, a verb and a thing, at random.",
 "Then the word in, or the word near.",
 "And it always ends with the place that belongs to the character.",
 "So there is a rule hidden in the text. The last word of a sentence depends on its first words, about forty characters earlier. To follow it, the model has to carry information a long way.",
 "Four hundred sentences, one on each line, form our text."],
 TEXT2, [],
 [{"hl": [0, 1, 2, 3]}, {"hl": [4]}, {"hl": [5]}, {"hl": [5]}, {"hl": [6, 7, 8]}], ch="Make the sentences", pre=IMP + TEXT1, maxh=5.6)
code("Look at the text", ["Let's look at it.",
 "The first sentence: the fox wants a red ball near the forest.",
 "The second: my sister wants a green door near the market.",
 "The text has almost seventeen thousand characters.",
 "Among the four hundred lines, two hundred and twenty-eight are different. The rule allows three hundred and sixty different sentences, so more than a hundred correct sentences never appear in the text. Keep that in mind for later."],
 ["print(lines[0])", "print(lines[1])", "print(len(text))", "print(len(set(lines)))"],
 ["the fox wants a red ball near the forest.", "my sister wants a green door near the market.", "16826", "228"],
 [None, {"hl": [0], "out": 1}, {"hl": [1], "out": 2}, {"hl": [2], "out": 3}, {"hl": [3], "out": 4}], ch="Look at the text", pre=IMP + TEXT)
code("Tokens and a split", ["Our tokens are characters, as in the first tokenizer of Unit 2. That keeps the vocabulary tiny, and it makes the task harder in an interesting way: the model must learn to spell every word.",
 "The vocabulary has twenty-five characters: the letters we use, the space, the full stop, and the new line.",
 "The whole text becomes one long tensor of ids.",
 "Then we split it. The first nine tenths are the training set. The last tenth is the validation set, which the model never trains on. You know this idea from Machine Learning Foundations. It is how we'll see whether the model has learned, or only memorized.",
 "Fifteen thousand characters for training, and about seventeen hundred for validation.",
 "And decode turns ids back into text."],
 TOK + ["print(V, len(train), len(val))"],
 ["25 15143 1683"],
 [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3]}, {"hl": [4, 5]}, {"hl": [8], "out": 1}, {"hl": [6, 7], "out": 1}], ch="Tokens and a split", pre=IMP + TEXT, maxh=5.8, y=-0.6)
add("bullets", ["In Unit 4, we gave the model every window of the text in every step. With a longer text, that is too slow.",
 "Instead, each step uses a mini-batch: a small random sample of windows. You met mini-batches in the Deep Learning course.",
 "We pick thirty-two random starting points in the training text.",
 "From each, we cut a window of T tokens. That is the input.",
 "And the same window, moved along by one, is the target. Thirty-two windows of forty-eight tokens give more than fifteen hundred predictions to learn from, in a single step."],
 ch="Mini-batches", head="Mini-batches of windows",
 items=["Every window in every step: too slow", "Each step: a random sample of windows", "Pick 32 random starting points", "Input: T tokens from each start", "Target: the same window, shifted by 1"])
worked(2, "one batch, up close", "Write get_batch. Draw a small batch of\n4 windows of 8 characters, and read\none input with its target.", "randint, stack",
 ["Let's work through an example. We'll write the function that makes a batch.",
  "Then we'll draw a small batch of four windows of eight characters, and read one input with its target."])
code("get_batch", ["The helper, windows, takes a list of starting points, i d x. For each one, it cuts T tokens for x.",
 "And the T tokens that begin one place later, for y.",
 "Stack turns the list of windows into one tensor.",
 "Get batch draws B random starting points, and calls the helper.",
 "A batch of four windows of eight: both tensors are four by eight.",
 "The first input is the text: the king. Eight characters.",
 "And its target is: h, e, space, king, space. The same text, moved along by one character. For the first position, the model sees t, and must predict h. For the last, it sees, the king, and must predict the space that follows."],
 BATCH + ["torch.manual_seed(0)", "x, y = get_batch(train, 4, 8)", "print(x.shape, y.shape)", "print(repr(decode(x[0].tolist())))", "print(repr(decode(y[0].tolist())))"],
 ["torch.Size([4, 8]) torch.Size([4, 8])", "'the king'", "'he king '"],
 [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [5, 6, 7]}, {"hl": [8, 9, 10], "out": 1}, {"hl": [11], "out": 2}, {"hl": [12], "out": 3}], ch="get_batch", pre=IMP + TEXT + TOK, maxh=6.3, y=-0.65)
add("table", ["Step by step.",
 "The text: almost seventeen thousand characters, and a vocabulary of twenty-five.",
 "Nine tenths for training, one tenth for validation.",
 "A batch: B random windows of T tokens.",
 "And the targets are the inputs, shifted by one."],
 ch="Step by step", head="Step by step: the data", cols=["", "Value"], widths=[5.2, 7.0],
 rows=[["Text", "16,826 characters"], ["Vocabulary", "25 characters"], ["Training / validation", "15,143 / 1,683"], ["One batch", "B windows of T tokens"], ["Targets", "The inputs, shifted by 1"]])
tips(["Result: text in, batches of ids out", "Tip: keep validation text out of training", "Tip: random windows start anywhere"],
 ["The result: text goes in, and batches of ids come out.",
  "A tip. Keep the validation text out of training completely. It is your honest measure.",
  "Another tip. Random windows start anywhere, even in the middle of a word. That is fine. The model learns to continue from any point."])
mistakes(["Drawing batches from the validation set", "Targets not shifted by exactly one", "Building the vocabulary from part of the text"],
 ["Three mistakes to avoid.", "First, drawing training batches from the validation set.",
  "Second, targets that are not shifted by exactly one. Shifted by zero, the model learns to copy. Shifted by two, it learns the wrong task.",
  "Third, building the vocabulary from only a part of the text. A character that is missing will cause an error later."])
practice("The training text has 15,143 tokens and\nT is 48. How many different windows\ncan get_batch choose from?",
 "15,095: one for each starting\npoint from 0 to 15,094.",
 ["Your turn.", "The training text has fifteen thousand, one hundred and forty-three tokens, and T is forty-eight. How many different windows can get batch choose from?", "Pause and think.",
  "Fifteen thousand and ninety-five.", "One for each starting point that leaves room for a full window and its target."], a_at=3)

# ---------------- Lesson 3
section(3, "Training", "the loop, with an honest measure",
 ["Lesson 3. Training.", "The training loop is the one you have used since the Deep Learning course. We add one thing: a careful measurement of the loss, on text the model has not trained on."], "Lesson 3: Training")
add("bullets", ["Each step of training does four things.",
 "Draw a random batch from the training text.",
 "Run the model, and compute the cross-entropy loss over every position.",
 "Backpropagate, and let the optimizer adjust the weights. We use Adam W, the version of Adam that is standard for transformers.",
 "And every few hundred steps, we stop to measure: the loss on the training text, and the loss on the validation text. If the two stay close, the model is learning the patterns of the language. If the training loss keeps falling while the validation loss rises, it is memorizing."],
 ch="One step", head="One step of training",
 items=["Draw a random batch", "Compute the loss over every position", "Backpropagate and update (AdamW)", "Now and then: measure train and val loss", "Close together: learning, not memorizing"])
code("Measure the loss", ["The function estimate measures the loss of a model on a piece of text.",
 "No grad tells PyTorch that we're only measuring, not training, so it can skip the bookkeeping for gradients.",
 "It cuts the text into windows that sit side by side, with no randomness. So the measurement is the same every time, and two measurements can be compared.",
 "Then it runs the model on all of them, and returns the loss.",
 "The loss of a single training batch jumps around from step to step. This number is much steadier."],
 EST, [],
 [{"hl": [1]}, {"hl": [0]}, {"hl": [2, 3, 4]}, {"hl": [5, 6, 7]}, {"hl": [5, 6, 7]}], ch="Measure the loss", pre=DATA + NET, maxh=5.6)
code("The training function", ["And here is fit, the training function.",
 "The optimizer: Adam W, with a learning rate of zero point zero zero three.",
 "In each step: draw a batch of thirty-two windows.",
 "Compute the scores, and the loss.",
 "Clear the gradients, backpropagate, and update.",
 "And every five hundred steps, print the step, the training loss, and the validation loss."],
 FIT, [],
 [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8, 9]}, {"hl": [10, 11, 12]}], ch="The training function", pre=DATA + NET + EST, maxh=6.0, y=-0.6)
worked(3, "train the GPT", "Train the model for 2,500 steps.\nRead the training and validation loss,\nand save the trained weights.", "fit(model, 2500)",
 ["Let's work through an example. We'll train our GPT for two thousand five hundred steps.",
  "We'll read the training loss and the validation loss, and save the trained weights."])
code("Train", ["Create the model, and train it. On an ordinary laptop, without a graphics card, this takes well under a minute.",
 "Before training, both losses are about three point three. Pure guessing among twenty-five characters would give three point two.",
 "After five hundred steps, the loss has dropped to about zero point two three. The model has learned to spell the words.",
 "Then progress is slow. The last part of the loss is the hard part: the hidden rule.",
 "At the end, the training loss is zero point two zero, and the validation loss is zero point two one. They are close together, so the model is not memorizing.",
 "Save the weights to a file, as you learned in the Deep Learning course. Now we can load the trained model whenever we need it, without training again."],
 MK + ["fit(model, 2500)", 'torch.save(model.state_dict(), "gpt.pt")'],
 ["0 3.304 3.296", "500 0.226 0.233", "1000 0.214 0.217", "1500 0.209 0.215", "2000 0.204 0.212", "2500 0.199 0.211"],
 [{"hl": [0, 1, 2]}, {"hl": [2], "out": 1}, {"hl": [2], "out": 2}, {"hl": [2], "out": 4}, {"hl": [2], "out": 6}, {"hl": [3], "out": 6}], ch="Train", pre=DATA + NET + EST + FIT)
add("bullets", ["Is zero point two one a good loss? We can work out the best possible value.",
 "Much of this text is predictable. Once a word has begun, the rest of its letters are certain.",
 "The real choices are few: which character, which verb, which thing, and in or near. Three hundred and sixty possible sentences in all.",
 "A perfect model would be unsure only at those choices. Spread over the forty or so characters of a sentence, that comes to a loss of about zero point one four.",
 "So our model is close to the limit, but not at it. It has learned nearly everything. We'll see what is missing when it writes."],
 ch="How good is 0.21?", head="How good is 0.21?",
 items=["Most characters are predictable", "Real choices: who, does, what, in or near", "360 possible sentences", "Best possible loss: about 0.14", "Ours: 0.21. Close, not perfect"])
add("table", ["Step by step.",
 "Guessing: a loss of three point two.",
 "Before training: three point three.",
 "After five hundred steps: zero point two three.",
 "After two thousand five hundred steps: zero point two zero on the training text, and zero point two one on the validation text.",
 "And the best possible: about zero point one four."],
 ch="Step by step", head="Step by step: the loss", cols=["", "Training", "Validation"], widths=[5.2, 3.4, 3.6],
 rows=[["Pure guessing", "3.22", "3.22"], ["Before training", "3.30", "3.30"], ["After 500 steps", "0.23", "0.23"], ["After 2,500 steps", "0.20", "0.21"], ["Best possible", "about 0.14", "about 0.14"]])
tips(["Result: loss 0.20 / 0.21, no memorizing", "Tip: always watch both losses", "Tip: save the weights after training"],
 ["The result: a loss of zero point two zero, and zero point two one, with no sign of memorizing.",
  "A tip. Always watch both losses. The training loss alone can't tell you whether the model has learned the language, or the text.",
  "Another tip. Save the weights after training. Training is the expensive part. Using the model is cheap."])
mistakes(["Judging by one batch's loss", "Measuring only on the training text", "Stopping at the first slow stretch"],
 ["Three mistakes to avoid.", "First, judging progress by the loss of a single batch. It is too noisy.",
  "Second, measuring only on the training text.",
  "Third, stopping at the first slow stretch. Here, the model learned spelling in a few hundred steps, and needed two thousand more for the rule."])
practice("After training, the training loss is 0.05\nand the validation loss is 0.90.\nWhat has happened?",
 "The model has memorized its training\ntext, and does poorly on new text.",
 ["Your turn.", "After training, the training loss is zero point zero five, and the validation loss is zero point nine. What has happened?", "Pause and think.",
  "The model has memorized its training text.", "It does poorly on text that it hasn't seen. That is overfitting, and it calls for more data, or a smaller model."], a_at=3)

# ---------------- Lesson 4
section(4, "Letting the Model Write", "generate, one token at a time",
 ["Lesson 4. Letting the model write.", "Now the moment we've been working toward. Our GPT will write text of its own, one character at a time."], "Lesson 4: Letting the model write")
add("flow", ["Writing is the loop from Unit 1, and it has not changed.",
 "Give the model the text so far.",
 "Take the scores of the last position, and turn them into probabilities.",
 "Draw one token from them.",
 "Add it to the text, and go around again. A model that writes like this, feeding on its own output, is called autoregressive."],
 ch="The loop", head="The writing loop", steps=["The text\nso far", "Probabilities for\nthe next token", "Draw one\ntoken", "Add it,\nand repeat"], note="The same loop as in Unit 1", at=[1, 2, 3, 4, 4])
code("The generate function", ["Here is generate. Start is the text to begin with, and n is the number of tokens to add.",
 "Turn the start into a batch that holds one sequence of ids.",
 "In each round, give the model the last T tokens. That is all it can look at. If the text is longer than the context, the oldest tokens are dropped.",
 "Take the scores of the last position.",
 "Softmax, and draw one token.",
 "Cat joins it to the end of the sequence.",
 "And at the end, decode the ids into text."],
 GEN, [],
 [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4, 5]}, {"hl": [5]}, {"hl": [6, 7]}, {"hl": [8]}, {"hl": [9]}], ch="The generate function", pre=DATA + NET, maxh=5.8, y=-0.6)
code("Before and after training", ["First, a model that has not been trained. Start with the word, the, and ask for thirty more characters.",
 "Nonsense. Random letters, with no words at all.",
 "Now load the trained weights, and ask again, for more characters.",
 "Real sentences. The dog sees a red ball in the garden. A bird finds a toy boat near the forest. Every word is spelled correctly, and look at the places: the dog is in the garden, and the bird is near the forest. The model has picked up the hidden rule.",
 "The third line shows a slip. It wrote fog, instead of fox, and after that wrong letter it lost its way for a few characters, before it recovered. Keep this line in mind. The last sentence is simply cut off, because we asked for a fixed number of characters."],
 ["torch.manual_seed(0)", "new = GPT(V, 32, 4, 2, 48)", 'print(generate(new, "the ", 30))', 'model.load_state_dict(torch.load("gpt.pt"))', "torch.manual_seed(2)", 'print(generate(model, "the ", 125))'],
 ["the pnwccfl mwk mtemobtmkckgiifddy", "the dog sees a red ball in the garden.", "a bird finds a toy boat near the forest.", "the fog pauet kite near the market.", "the king find"],
 [{"hl": [0, 1, 2]}, {"hl": [2], "out": 1}, {"hl": [3, 4, 5], "out": 1}, {"hl": [5], "out": 5}, {"hl": [5], "out": 5}], ch="Before and after training", pre=DATA + NET + GEN + ["model = GPT(V, 32, 4, 2, 48)"], maxh=5.6)
worked(4, "how good is the writing?", "Let the model write 2,000 characters.\nCount its sentences: how many are\ncorrect, and how many are new?", "generate, split, a set of good sentences",
 ["Let's work through an example. We'll let the model write two thousand characters.",
  "Then we'll count its sentences. How many are correct? And how many are new: correct, but never seen in the text?"])
code("Count the good sentences", ["First, build the set of all correct sentences: every character, verb and thing, with in or near, and the right place. Three hundred and sixty of them.",
 "Let the model write two thousand characters, starting from a new line.",
 "Split the result into lines, and drop the first and the last, which may be incomplete.",
 "It wrote forty-seven sentences.",
 "Thirty-eight of them are correct: about four out of five.",
 "And fifteen are correct and new. They follow every rule, with the right place for the character, and they never appeared in the text. The model didn't copy them. It composed them."],
 GOOD + ["torch.manual_seed(1)", 'out = generate(model, "\\n", 2000)', 'out = out.split("\\n")[1:-1]', "print(len(out))", "print(sum(s in good for s in out))", "print(sum(s in good and s not in lines", "          for s in out))"],
 ["47", "38", "15"],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5]}, {"hl": [6], "out": 1}, {"hl": [7], "out": 2}, {"hl": [8, 9], "out": 3}], ch="Count the good sentences", pre=LOAD, maxh=6.0, y=-0.6)
add("bullets", ["Why are some sentences wrong? There are two reasons.",
 "The first is the model. Its loss is not at the limit, so now and then it gives a real chance to a wrong letter, or to the wrong place.",
 "The second is the way we choose. We draw at random from the probabilities. So even a letter with a chance of one in a hundred is picked, one time in a hundred. And a sentence has more than forty characters.",
 "One unlucky draw is enough to spoil a sentence, because the model then has to continue from its own mistake.",
 "This second problem has a cure. We can change how the next token is chosen. That is the whole subject of the next unit."],
 ch="Why mistakes happen", head="Why are some sentences wrong?",
 items=["The model is good, not perfect", "We draw at random from the probabilities", "Unlikely letters are sometimes picked", "One bad draw spoils a sentence", "Next unit: better ways to choose"])
add("table", ["Step by step.",
 "Forty-seven sentences.",
 "Thirty-eight are correct, about four in five.",
 "Fifteen of those are new.",
 "And nine contain a mistake: a wrong letter, or the wrong place."],
 ch="Step by step", head="Step by step: 2,000 characters of writing", cols=["", "Count"], widths=[7.4, 4.8],
 rows=[["Sentences written", "47"], ["Correct sentences", "38"], ["Correct and new", "15"], ["With a mistake", "9"]])
tips(["Result: 38 of 47 correct, 15 of them new", "Tip: new and correct means it generalizes", "Tip: read many samples, not one"],
 ["The result: thirty-eight of forty-seven sentences are correct, and fifteen of them are new.",
  "A tip. A sentence that is correct, and was never in the training text, shows that the model learned the pattern, not the lines.",
  "Another tip. Read many samples, not one. A single lucky or unlucky sample tells you little."])
mistakes(["Feeding more than T tokens", "Using the scores of the wrong position", "Judging a model by one sample"],
 ["Three mistakes to avoid.", "First, feeding the model more than T tokens. Always cut the text to the last T.",
  "Second, using the scores of the wrong position. The next token comes from the last position only.",
  "Third, judging a model by a single sample."])
practice("The context is 48 tokens. The model has\nalready written 200. How many of them\ndoes it look at for the next token?",
 "The last 48. Everything older\nis out of sight.",
 ["Your turn.", "The context is forty-eight tokens. The model has already written two hundred. How many of them does it look at, for the next token?", "Pause and think.",
  "The last forty-eight.", "Everything older is out of sight. That is why the context length matters so much, as we'll see now."], a_at=3)

# ---------------- Lesson 5
section(5, "Growing a GPT", "context, size, and scale",
 ["Lesson 5. Growing a GPT.", "Our model has two blocks and a context of forty-eight characters. What happens when those numbers change? Let's test one of them, and then look at the path to a model of real size."], "Lesson 5: Growing a GPT")
worked(5, "does the context length matter?", "Train the same GPT with a context of\nonly 8 characters. Compare its loss and\nits sentences with the first model.", "GPT(V, 32, 4, 2, 8)",
 ["Let's work through an example, as an experiment. We'll train the same GPT, with a context of only eight characters.",
  "Then we'll compare its loss, and its sentences, with our first model."])
code("A context of 8", ["Create the model again, with one change: T is eight instead of forty-eight. Train it for the same two thousand five hundred steps, without printing.",
 "Its validation loss is zero point four two: twice as high as the zero point two one of our first model.",
 "Now count its sentences, in exactly the same way.",
 "It wrote forty-nine sentences, and only fourteen are correct. The first model had thirty-eight correct, out of forty-seven.",
 "What goes wrong? Let's read some of them."],
 C8,
 ["0.42", "49 14"],
 [{"hl": [0, 1, 2]}, {"hl": [3], "out": 1}, {"hl": [4, 5, 6]}, {"hl": [7], "out": 2}, {"hl": [7], "out": 2}], ch="A context of 8", pre=LOAD + GOOD, maxh=5.6)
code("Read its writing", ["Here are five of its sentences.",
 "The fox paints a green door in the market. The spelling is perfect. But the fox belongs to the forest.",
 "The dog, near the garden: correct. The fox, near the market: wrong. The fox, near the forest: correct. My sister, near the forest: wrong.",
 "The place is a guess. With three places to choose from, it is right about one time in three. And you can see why. When this model reaches the end of a sentence, the character at its start is forty characters back, and it can only see eight. The rule is outside its view."],
 ["for s in out[1:6]:", "    print(s)"],
 ["the fox paints a green door in the market.", "the dog likes a green door near the garden.", "the fox sees a blue kite near the market.", "the fox wants a green door near the forest.", "my sister sees a big cake near the forest."],
 [{"hl": [0, 1]}, {"hl": [1], "out": 1}, {"hl": [1], "out": 5}, {"hl": [1], "out": 5}], ch="Read its writing", pre=LOAD + GOOD + C8[:3] + C8[4:7])
add("table", ["Step by step.",
 "The validation loss: zero point two one, against zero point four two.",
 "Correct sentences: thirty-eight of forty-seven, against fourteen of forty-nine.",
 "Same blocks, same training, same text. The only difference is how far the model can see."],
 ch="Step by step", head="Step by step: context 48 and context 8", cols=["", "Context 48", "Context 8"], widths=[5.0, 3.6, 3.6],
 rows=[["Validation loss", "0.21", "0.42"], ["Correct sentences", "38 of 47", "14 of 49"], ["Follows the hidden rule", "Mostly", "No"]])
add("table", ["So how do we get from our model to a large one? Every number grows.",
 "Tokens: we used twenty-five characters. Real models use a vocabulary of tens of thousands of word pieces, from a tokenizer like the one you built in Unit 2.",
 "Size: we have two blocks and vectors of thirty-two numbers. Large models have dozens of blocks, and vectors of thousands of numbers.",
 "Context: forty-eight characters, against many thousands of tokens.",
 "Weights: twenty-eight thousand, against billions.",
 "Data: seventeen thousand characters, against a large part of the public internet, and books, and code.",
 "And the training takes weeks on thousands of specialized chips, instead of a minute on a laptop. But the class you wrote today is, in its essentials, the same program."],
 ch="From ours to a large one", head="From our GPT to a large one", cols=["", "Ours", "A large model"], widths=[3.0, 4.2, 5.0],
 rows=[["Tokens", "25 characters", "Tens of thousands of pieces"], ["Blocks", "2", "Dozens"], ["Vector size", "32", "Thousands"], ["Context", "48 tokens", "Many thousands"], ["Weights", "28,441", "Billions"], ["Training text", "17,000 characters", "A large part of the web"]])
add("bullets", ["A few more ingredients appear in real GPT code. None of them changes the idea.",
 "Dropout, which you know from the Deep Learning course, to reduce overfitting.",
 "A learning rate that warms up at the start, and then slowly falls.",
 "Attention for all the heads computed in one step, instead of in a loop, to make it fast.",
 "And graphics cards, which do the matrix multiplications many times faster.",
 "When you read the code of a real model, look for the parts you know: embeddings, blocks, a final normalization, an output layer. They will all be there."],
 ch="A few more ingredients", head="What real GPT code adds",
 items=["Dropout against overfitting", "A learning-rate schedule", "All heads computed at once", "Graphics cards (GPUs) for speed", "The same parts, in the same order"])
tips(["Result: context 8 spells, but breaks the rule", "Tip: the context limits what can be learned", "Tip: change one number at a time"],
 ["The result: with a context of eight, the model spells well, and breaks the rule.",
  "A tip. The context limits what a model can learn. A rule that reaches further back than the context is invisible to it.",
  "Another tip. When you experiment, change one number at a time, and keep everything else the same. Then you know what caused the difference."])
mistakes(["Comparing models trained differently", "Expecting size alone to fix the data", "Thinking a big model is a different idea"],
 ["Three mistakes to avoid.", "First, comparing two models that were trained in different ways, and blaming the result on the wrong cause.",
  "Second, expecting size alone to make up for too little data. A large model on a small text will simply memorize it.",
  "Third, thinking that a large model is a different idea. It is this idea, at a much larger scale."])
practice("A text has a rule that links each\nsentence to the one before it. Sentences\nare 45 tokens long. Is a context of 48 enough?",
 "No: the model needs to see most of the\nprevious sentence too, so about 90.",
 ["Your turn.", "A text has a rule that links each sentence to the sentence before it. Sentences are about forty-five tokens long. Is a context of forty-eight enough?", "Pause and think.",
  "No.", "To use the rule, the model has to see the previous sentence as well as the current one. It needs a context of about ninety tokens."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 5 together.", "Here is the complete GPT program, from the text to the writing, in four parts."],
 ch="Putting it all together: a complete GPT", tag="Putting it all together", color="#ffd166", title="A Complete GPT", sub="data, model, training, writing")
add("flow", ["Here is the plan.",
 "The data: text, tokens, the split, and batches.",
 "The model: the head and the block from Unit 4, and the GPT class.",
 "Training, with the two losses.",
 "And writing."],
 ch="The plan", head="The plan", steps=["1. Data", "2. Model", "3. Train", "4. Write"], note="About 120 lines of Python in all", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: the data", ["Part one: the data. The text itself is the one from lesson 2.",
 "Characters become ids, and the ids are split into training and validation.",
 "Windows cuts inputs and targets.",
 "And get batch picks random starting points."],
 TOK + BATCH, [],
 [None, {"hl": [0, 1, 2, 3, 4, 5, 6, 7]}, {"hl": [8, 9, 10, 11, 12]}, {"hl": [13, 14, 15]}], ch="Part 1: the data", pre=IMP + TEXT, maxh=6.3, y=-0.65)
code("The complete program, part 2: the model", ["Part two: the model. The head and the block are the classes from Unit 4.",
 "The GPT adds the embeddings, the stack of blocks, the final normalization, and the output layer.",
 "And its forward pass runs them in that order."],
 GPT, [],
 [None, {"hl": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]}, {"hl": [11, 12, 13, 14, 15]}], ch="Part 2: the model", pre=IMP + HEAD + BLOCK, maxh=6.3, y=-0.65)
code("The complete program, part 3: train", ["Part three: training. Fit and estimate are the functions from lesson 3. Create the model.",
 "Train it.",
 "And save it. The losses are the ones we saw before: zero point two zero for training, and zero point two one for validation."],
 MK + ["fit(model, 2500)", 'torch.save(model.state_dict(), "gpt.pt")'],
 ["0 3.304 3.296", "500 0.226 0.233", "1000 0.214 0.217", "1500 0.209 0.215", "2000 0.204 0.212", "2500 0.199 0.211"],
 [{"hl": [0, 1]}, {"hl": [2], "out": 6}, {"hl": [3], "out": 6}], ch="Part 3: train", pre=DATA + NET + EST + FIT)
code("The complete program, part 4: write", ["Part four: writing. With generate, from lesson 4, we start two sentences, and let the model finish each one. We keep only the first line of what it writes.",
 "My sister likes a toy boat near the market.",
 "A bird sees a toy boat in the forest. Two sentences, started by us and finished by the model, each with the right place. That is a complete GPT, in about a hundred and twenty lines of Python."],
 ["torch.manual_seed(4)", 'for start in ("my sister ", "a bird "):', "    s = generate(model, start, 40)", '    print(s.split("\\n")[0])'],
 ["my sister likes a toy boat near the market.", "a bird sees a toy boat in the forest."],
 [{"hl": [0]}, {"hl": [1, 2, 3], "out": 1}, {"hl": [1, 2, 3], "out": 2}], ch="Part 4: write", pre=LOAD)
add("bullets", ["Let's collect the unit in four lines.",
 "A GPT is embeddings, a stack of transformer blocks, a final normalization, and an output layer.",
 "It is trained on random windows of text, to predict the next token at every position.",
 "The validation loss tells you whether it has learned the language, or memorized the text.",
 "And it writes by predicting one token, adding it, and repeating."],
 ch="The unit in four lines", head="The unit in four lines",
 items=["GPT: embeddings, blocks, norm, output", "Trained on random windows of text", "Validation loss: learned or memorized?", "Writes one token at a time"])
practice("Your GPT writes correct words, but the\nplaces at the end of its sentences are\nrandom. Which number would you raise first?",
 "The context length: the model cannot\nsee the start of the sentence.",
 ["One last question.", "Your GPT writes correct words, but the places at the end of its sentences are random. Which of its five numbers would you raise first?", "Pause and think.",
  "The context length.", "The words are right, so the model has learned what is near. The link to the start of the sentence is missing, and that is a matter of how far it can see."], a_at=3)
add("outro", ["That's Unit 5. You've built a complete GPT, trained it, and read what it wrote.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, Unit 6: generating text. You'll learn temperature, top k and top p, the settings that decide how a model chooses its next token, and you'll make your GPT write better without training it again."], next="Next: Unit 6, Generating Text")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
