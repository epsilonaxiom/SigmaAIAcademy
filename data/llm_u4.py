from llm_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="llm_u4", course=COURSE, unit_no=4, unit="Self-Attention and the Transformer Block", units=UNITS,
 title="Large Language Models, Unit 4: Self-Attention and the Transformer Block, Built in PyTorch",
 summary="Self-attention is the idea at the heart of every large language model. In this unit you build it from scratch in PyTorch, one small step at a time. Start with the simplest version, where every token takes an average of the tokens before it. Then let the model choose its own weights with queries, keys and values, and work one example through by hand. Wrap that up as a self-attention head with a causal mask, and prove that no token can see the future. Add several heads, a feed-forward network, residual connections and layer normalization, and you have a complete transformer block. Finally, add position embeddings, train a one-block language model, and look inside it to see which word a head attends to. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with one complete program. Every program shown has been run, and its real output is on screen.",
 prev="Large Language Models, Unit 3: A Neural Language Model", next="Large Language Models, Unit 5: Building a Small GPT",
 tags="self-attention, attention explained, transformer block, transformer from scratch, queries keys values, causal mask, multi-head attention, residual connection, layer normalization, position embeddings, attention is all you need, large language models, LLM course, how ChatGPT works, PyTorch, Sigma AI Academy",
 hashtags="#LLM #Transformer #Attention",
 thumb=("LANGUAGE MODELS  ·  UNIT 4", "TRANS", "FORMER", "self-attention, step by step"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
IMP = ["import torch", "import torch.nn as nn", "import torch.nn.functional as F"]
DATA = ['place = {"cat": "mat", "kitten": "mat",', '         "dog": "rug", "puppy": "rug"}', 'moves = ["sat on", "sleeps on", "ran to"]', 'sents = [f"the {a} {m} the {p} ."', "         for a, p in place.items()", "         for m in moves]", 'sents.remove("the kitten ran to the mat .")', 'words = " ".join(sents).split()']
VOC = ["vocab = sorted(set(words))", "stoi = {w: i for i, w in enumerate(vocab)}", "ids = [stoi[w] for w in words]"]
WIN = ["T = 8", "n = len(ids) - T", "X = torch.tensor([ids[i:i + T]", "                  for i in range(n)])", "Y = torch.tensor([ids[i + 1:i + T + 1]", "                  for i in range(n)])"]
HEAD = ["class Head(nn.Module):", "    def __init__(self, d, hs):", "        super().__init__()", "        self.q = nn.Linear(d, hs, bias=False)", "        self.k = nn.Linear(d, hs, bias=False)", "        self.v = nn.Linear(d, hs, bias=False)", "    def forward(self, x):", "        T = x.shape[1]", "        q, k = self.q(x), self.k(x)", "        v = self.v(x)", "        s = q @ k.transpose(1, 2)", "        s = s / k.shape[-1] ** 0.5", "        low = torch.tril(torch.ones(T, T))", "        s = s.masked_fill(low == 0, -torch.inf)", "        self.w = F.softmax(s, dim=-1)", "        return self.w @ v"]
BLOCK = ["class Block(nn.Module):", "    def __init__(self, d, n):", "        super().__init__()", "        hs = d // n", "        self.heads = nn.ModuleList(", "            Head(d, hs) for _ in range(n))", "        self.proj = nn.Linear(d, d)", "        self.ff = nn.Sequential(", "            nn.Linear(d, 4 * d), nn.ReLU(),", "            nn.Linear(4 * d, d))", "        self.ln1 = nn.LayerNorm(d)", "        self.ln2 = nn.LayerNorm(d)", "    def forward(self, x):", "        y = self.ln1(x)", "        y = [h(y) for h in self.heads]", "        x = x + self.proj(torch.cat(y, -1))", "        return x + self.ff(self.ln2(x))"]
LM = ["class TinyLM(nn.Module):", "    def __init__(self, V, d, n, T):", "        super().__init__()", "        self.tok = nn.Embedding(V, d)", "        self.pos = nn.Embedding(T, d)", "        self.block = Block(d, n)", "        self.out = nn.Linear(d, V)", "    def forward(self, x):", "        p = torch.arange(x.shape[1])", "        h = self.tok(x) + self.pos(p)", "        return self.out(self.block(h))"]
MK = ["torch.manual_seed(5)", "model = TinyLM(13, 16, 2, T)"]
OPT = ["opt = torch.optim.Adam(model.parameters(),", "                       lr=0.01)"]
LOOP = ["for step in range(301):", "    logits = model(X).view(-1, 13)", "    loss = F.cross_entropy(logits, Y.view(-1))", "    opt.zero_grad()", "    loss.backward()", "    opt.step()"]
LOOPP = LOOP + ["    if step % 100 == 0:", "        print(step, round(loss.item(), 3))"]
PRED = ["def predict(context):", "    x = torch.tensor([[stoi[w] for w", "                       in context.split()]])", "    p = F.softmax(model(x)[0, -1], dim=0)", "    top = torch.topk(p, 2)", "    return [(vocab[i], round(v.item(), 3))", "            for v, i in zip(*top)]"]
LOOK = ["def look(h):", "    w = model.block.heads[h].w[0, -1]", "    return [round(v, 2) for v in w.tolist()]"]
BASE = IMP + DATA + VOC + WIN
TRAINED = BASE + HEAD + BLOCK + LM + MK + OPT + LOOP

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Large Language Models, Unit 4: self-attention and the transformer block.",
 "In Unit 3, our model read a fixed window of four tokens. In this unit, you'll build the mechanism that removed that limit, and that every large language model is made of: self-attention.",
 "First, the idea of attention.",
 "Then queries, keys and values.",
 "A self-attention head.",
 "The transformer block.",
 "And positions, and a complete model.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 4: Self-Attention and the Transformer Block",
 topics=["1  The idea of attention", "2  Queries, keys and values", "3  A self-attention head", "4  The transformer block", "5  Positions, and a model"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "The Idea of Attention", "every token gathers from the tokens before it",
 ["Lesson 1. The idea of attention.", "Our last model glued four embeddings together, and gave them to a hidden layer. It worked, but the window was fixed, and every position had its own weights. Attention replaces the glue with something more flexible."], "Lesson 1: The idea of attention")
add("bullets", ["Here is the idea.",
 "Every token has a vector, its embedding.",
 "Each token looks back at the tokens before it, and at itself, and gathers information from them.",
 "It gathers by taking a weighted average of their vectors. A large weight means: this token matters to me. A weight of zero means: ignore it.",
 "The result is a new vector for every token, which now carries information about its context.",
 "And it works for any number of tokens. An average of three vectors, or of three thousand, has the same size."],
 ch="The idea", head="The idea of attention",
 items=["Every token has a vector", "Each token looks back at earlier tokens", "It takes a weighted average of them", "Result: a vector that knows its context", "Works for any number of tokens"])
add("flow", ["Think of the sentence, the dog sat on the, and the model has to say what comes next.",
 "The last token, the, looks back.",
 "It puts a large weight on dog, and small weights on the rest.",
 "So its new vector is mostly the vector of dog.",
 "And from that, the model can answer: rug. The token found the one word that it needed."],
 ch="An example", head="What should 'the' look at?", steps=["the dog sat on\nthe ...", "Large weight\non 'dog'", "New vector:\nmostly 'dog'", "Answer:\nrug"], note="Attention lets a token find what it needs", at=[1, 2, 3, 4, 4])
code("Averaging the past", ["Let's begin with the simplest attention: equal weights. Here are three tokens, each with a vector of two numbers.",
 "Tril builds a triangle of ones. Row one has a single one. Row two has two. Row three has three. The zeros above the diagonal mean that a token never looks ahead, at tokens that come after it.",
 "Divide each row by its sum, so the weights of every row add up to one.",
 "The first token looks only at itself. The second gives one half to each of the first two. The third gives one third to each.",
 "One matrix multiplication applies all the weights at once. The third row is two thirds, two thirds: the average of all three vectors. Every token now holds the average of its past."],
 ["x = torch.tensor([[1., 0.],", "                  [0., 1.],", "                  [1., 1.]])", "w = torch.tril(torch.ones(3, 3))", "w = w / w.sum(1, keepdim=True)", "print(w)", "print(w @ x)"],
 ["tensor([[1.0000, 0.0000, 0.0000],", "        [0.5000, 0.5000, 0.0000],", "        [0.3333, 0.3333, 0.3333]])", "tensor([[1.0000, 0.0000],", "        [0.5000, 0.5000],", "        [0.6667, 0.6667]])"],
 [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4]}, {"hl": [5], "out": 3}, {"hl": [6], "out": 6}], ch="Averaging the past", pre=IMP, maxh=6.3, y=-0.65)
worked(1, "weights that are not equal", "Start from a table of scores. Hide the\nfuture, and turn each row of scores into\nweights that add up to 1.", "masked_fill, softmax",
 ["Let's work through an example. Equal weights are a start, but we want a token to prefer some tokens over others. So we'll start from a table of scores.",
  "We'll hide the future, and turn each row of scores into weights that add up to one."])
code("From scores to weights", ["Low is the triangle of ones again.",
 "S is a table of scores. Row two says how much token two cares about each token. A higher score means more interest.",
 "Masked fill replaces every score above the diagonal with minus infinity. Those are the scores for tokens in the future.",
 "You can see it in the output: the future is now minus infinity.",
 "Softmax turns each row into weights. You know softmax from the output of a classifier: it makes the numbers positive, and makes them add up to one. And minus infinity becomes exactly zero.",
 "Row one: all of its weight on itself. Row two: scores of one and three give weights of zero point one two, and zero point eight eight. Row three: its two equal scores share most of the weight."],
 ["low = torch.tril(torch.ones(3, 3))", "s = torch.tensor([[2., 1., 5.],", "                  [1., 3., 4.],", "                  [0., 2., 2.]])", "s = s.masked_fill(low == 0, -torch.inf)", "print(s)", "w = F.softmax(s, dim=-1)", "print(w)"],
 ["tensor([[2., -inf, -inf],", "        [1., 3., -inf],", "        [0., 2., 2.]])", "tensor([[1.0000, 0.0000, 0.0000],", "        [0.1192, 0.8808, 0.0000],", "        [0.0634, 0.4683, 0.4683]])"],
 [{"hl": [0]}, {"hl": [1, 2, 3]}, {"hl": [4]}, {"hl": [5], "out": 3}, {"hl": [6]}, {"hl": [7], "out": 6}], ch="From scores to weights", pre=IMP, maxh=6.3, y=-0.65)
add("table", ["Step by step, for the second token.",
 "Its scores were one, three and four.",
 "The four belonged to a future token, so it was hidden.",
 "Softmax turned the remaining one and three into zero point one two, and zero point eight eight.",
 "The weights add up to one, and the future gets nothing."],
 ch="Step by step", head="Step by step: the second token", cols=["Stage", "Token 1", "Token 2", "Token 3"], widths=[3.8, 2.8, 2.8, 2.8],
 rows=[["Scores", "1", "3", "4"], ["Future hidden", "1", "3", "-inf"], ["After softmax", "0.12", "0.88", "0"]])
tips(["Result: weights that add up to 1", "Tip: the mask comes before softmax", "Tip: -inf becomes a weight of exactly 0"],
 ["The result: every row is a set of weights that add up to one.",
  "A tip. The mask is applied before softmax, to the scores.",
  "Another tip. Minus infinity becomes a weight of exactly zero, so the hidden tokens have no influence at all."])
mistakes(["Masking after softmax", "Letting a token look ahead", "Using the weights without the values"],
 ["Three mistakes to avoid.", "First, masking after softmax. Then the weights of a row no longer add up to one.",
  "Second, letting a token look ahead. A model that sees the next token while it learns to predict it learns nothing useful.",
  "Third, forgetting what the weights are for. They are only the recipe. The result is the weighted average of the vectors."])
practice("A token has the scores 0, 0 and 0\nfor itself and the two tokens before it.\nWhat are its attention weights?",
 "One third each: equal scores\nalways give equal weights.",
 ["Your turn.", "A token has the scores zero, zero and zero, for itself and the two tokens before it. What are its attention weights?", "Pause and think.",
  "One third each.", "Equal scores always give equal weights, whatever the scores are."], a_at=3)

# ---------------- Lesson 2
section(2, "Queries, Keys and Values", "where the scores come from",
 ["Lesson 2. Queries, keys and values.", "We used a table of scores that we wrote by hand. In a real model, the tokens compute the scores themselves. Here is how."], "Lesson 2: Queries, keys and values")
add("bullets", ["Every token produces three vectors from its own vector.",
 "A query. Think of it as a question: what am I looking for?",
 "A key. Think of it as a label: this is what I contain.",
 "And a value: this is what I'll hand over, if you pick me.",
 "The score between two tokens is the dot product of the query of one, with the key of the other. If the question matches the label, the score is high.",
 "The three vectors are made by three linear layers, and those layers are learned. So the model learns what to ask, and what to answer."],
 ch="Three vectors", head="Queries, keys and values",
 items=["Query: what am I looking for?", "Key: what do I contain?", "Value: what I hand over", "Score = query . key (dot product)", "All three come from learned layers"])
add("flow", ["Here is the whole computation, for one token.",
 "Its query is compared with the key of every token, with a dot product. That gives the scores.",
 "The future is hidden.",
 "Softmax turns the scores into weights.",
 "And the output is the weighted average of the values. That is attention, in four steps."],
 ch="Four steps", head="Attention in four steps", steps=["Scores:\nquery . keys", "Hide the\nfuture", "Softmax:\nweights", "Weighted sum\nof the values"], note="The same four steps for every token", at=[1, 2, 3, 4, 4])
add("bullets", ["A quick reminder of the dot product, from Math for AI.",
 "Multiply two vectors, number by number, and add the results.",
 "When two vectors point the same way, their dot product is large.",
 "When they are at right angles, it is zero. When they point in opposite directions, it is negative.",
 "So the dot product measures how well a query and a key agree."],
 ch="The dot product", head="A reminder: the dot product",
 items=["Multiply number by number, then add", "Same direction: large", "At right angles: zero", "Opposite: negative", "It measures agreement"])
worked(2, "one query, three keys", "A token has the query (1, 0). Three tokens\nhave keys and values. Compute the scores,\nthe weights, and the output by hand.", "dot product, softmax, weighted sum",
 ["Let's work through an example with small numbers. One token has the query, one, zero.",
  "Three tokens offer keys and values. We'll compute the scores, the weights, and the output."])
code("Attention by hand", ["The query is one, zero. It asks for tokens whose key is large in the first place.",
 "The three keys. The first matches a little. The second doesn't match at all. The third matches strongly.",
 "K at Q computes all three dot products.",
 "The scores: one, zero, and two.",
 "Softmax gives the weights: about zero point two four, zero point zero nine, and zero point six seven. The third token gets two thirds of the attention.",
 "To keep it simple, each value here is a single number: ten, twenty, and thirty.",
 "The output is the weighted average: about twenty-four. It is pulled toward thirty, the value of the token that matched best."],
 ["q = torch.tensor([1., 0.])", "k = torch.tensor([[1., 0.],", "                  [0., 1.],", "                  [2., 0.]])", "s = k @ q", "print(s)", "w = F.softmax(s, dim=0)", "print(w)", "v = torch.tensor([10., 20., 30.])", "print(w @ v)"],
 ["tensor([1., 0., 2.])", "tensor([0.2447, 0.0900, 0.6652])", "tensor(24.2051)"],
 [{"hl": [0]}, {"hl": [1, 2, 3]}, {"hl": [4]}, {"hl": [5], "out": 1}, {"hl": [6, 7], "out": 2}, {"hl": [8]}, {"hl": [9], "out": 3}], ch="Attention by hand", pre=IMP, maxh=6.3, y=-0.65)
code("With learned layers", ["Now the same thing, the way a model does it. Here are five tokens, each with a vector of sixteen numbers.",
 "Three linear layers, without a bias, make the queries, the keys and the values. Each has eight numbers.",
 "Apply them to all five tokens.",
 "Q, times K transposed, gives every query with every key: a table of five by five scores. We also divide by the square root of eight, the size of the keys. That keeps the scores from growing too large, which would make softmax put all the weight on one token.",
 "Then the mask, softmax, and the weighted sum of the values, as before. Five tokens went in, with sixteen numbers each. Five came out, with eight numbers each, and every one has gathered from its past."],
 ["torch.manual_seed(0)", "x = torch.randn(5, 16)", "Wq = nn.Linear(16, 8, bias=False)", "Wk = nn.Linear(16, 8, bias=False)", "Wv = nn.Linear(16, 8, bias=False)", "q, k, v = Wq(x), Wk(x), Wv(x)", "s = q @ k.T / 8 ** 0.5", "print(s.shape)", "low = torch.tril(torch.ones(5, 5))", "s = s.masked_fill(low == 0, -torch.inf)", "out = F.softmax(s, dim=-1) @ v", "print(out.shape)"],
 ["torch.Size([5, 5])", "torch.Size([5, 8])"],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [5]}, {"hl": [6, 7], "out": 1}, {"hl": [8, 9, 10, 11], "out": 2}], ch="With learned layers", pre=IMP, maxh=6.3, y=-0.65)
add("table", ["Step by step, for our small example.",
 "The dot products of the query with the three keys: one, zero, two.",
 "After softmax: zero point two four, zero point zero nine, zero point six seven.",
 "The values: ten, twenty, thirty.",
 "And the output, the weighted average: about twenty-four."],
 ch="Step by step", head="Step by step: one query, three keys", cols=["", "Token 1", "Token 2", "Token 3"], widths=[3.8, 2.8, 2.8, 2.8],
 rows=[["Score (query . key)", "1", "0", "2"], ["Weight", "0.24", "0.09", "0.67"], ["Value", "10", "20", "30"], ["Output", "24.2", "", ""]])
tips(["Result: an output of 24.2, pulled toward 30", "Tip: keys decide who is found", "Tip: values decide what is passed on"],
 ["The result: an output of about twenty-four, pulled toward the best match.",
  "A tip. The keys decide who is found.",
  "Another tip. The values decide what is passed on. A token can be easy to find, and still hand over something quite different from its key."])
mistakes(["Thinking the weights are fixed", "Mixing up queries and keys", "Forgetting to scale the scores"],
 ["Three mistakes to avoid.", "First, thinking that the attention weights are fixed numbers in the model. They are computed fresh for every input. What the model stores is the three layers.",
  "Second, mixing up queries and keys. The token that is looking uses its query. The tokens being looked at use their keys.",
  "Third, forgetting to scale the scores. Without it, training a larger model becomes unstable."])
practice("A query is (0, 1). Two keys are\n(3, 0) and (0, 2). Which token\ngets the larger attention weight?",
 "The second: its score is 2,\nand the first scores 0.",
 ["Your turn.", "A query is zero, one. Two keys are three, zero, and zero, two. Which token gets the larger attention weight?", "Pause and think.",
  "The second.", "Its dot product with the query is two. The first scores zero, although its key is a longer vector. What counts is the match."], a_at=3)

# ---------------- Lesson 3
section(3, "A Self-Attention Head", "the four steps as one layer",
 ["Lesson 3. A self-attention head.", "Let's wrap those four steps into a layer that we can use in a model. One such layer is called a head."], "Lesson 3: A self-attention head")
add("bullets", ["Why self-attention? Because the queries, the keys and the values all come from the same sequence. The text attends to itself.",
 "Why a mask? During training, the model predicts the next token at every position at the same time. Position three must not see token four, because token four is its answer.",
 "This is called a causal mask: each token sees only the past.",
 "And the layer works on a batch: many sequences at once, each with T tokens, each token with d numbers."],
 ch="Self, and causal", head="Self-attention, with a causal mask",
 items=["Self: the text attends to itself", "Every position predicts its next token", "So no position may see the future", "Causal mask: only the past is visible", "Input shape: batch, T tokens, d numbers"])
code("The Head class", ["Here is the head. D is the size of each token's vector, and h s is the head size.",
 "Three linear layers: for the queries, the keys and the values.",
 "In forward, T is the number of tokens in this input. It can be different every time.",
 "Make the queries, keys and values.",
 "The scores: Q, times K with its last two dimensions swapped, and scaled by the square root of the head size.",
 "Hide the future.",
 "Softmax gives the weights. We keep them in self dot w, so that we can look at them later.",
 "And return the weighted sum of the values."],
 HEAD, [],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5]}, {"hl": [6, 7]}, {"hl": [8, 9]}, {"hl": [10, 11]}, {"hl": [12, 13]}, {"hl": [14]}, {"hl": [15]}], ch="The Head class", pre=IMP, maxh=6.3, y=-0.65)
code("Try the head", ["Create a head for vectors of sixteen numbers, with a head size of eight.",
 "The input: one sequence of five tokens, with random vectors.",
 "The output has the shape, one, by five, by eight. One sequence, five tokens, eight numbers each.",
 "Here are the weights of the third token. It spreads its attention over the first three tokens, and gives exactly zero to the two that come after it.",
 "And the weights of every token add up to one."],
 ["torch.manual_seed(0)", "head = Head(16, 8)", "x = torch.randn(1, 5, 16)", "out = head(x)", "print(out.shape)", "print(head.w[0, 2].data)", "print(head.w[0].sum(1).data)"],
 ["torch.Size([1, 5, 8])", "tensor([0.2968, 0.4598, 0.2435, 0.0000, 0.0000])", "tensor([1., 1., 1., 1., 1.])"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3, 4], "out": 1}, {"hl": [5], "out": 2}, {"hl": [6], "out": 3}], ch="Try the head", pre=IMP + HEAD, maxh=5.6)
worked(3, "can it see the future?", "Change the last token of the input.\nThe outputs for the earlier tokens\nmust stay exactly the same. Check it.", "clone, allclose",
 ["Let's work through an example. We'll test the mask. We'll change the last token of the input.",
  "If no token can see the future, the outputs for all the earlier tokens must stay exactly the same."])
code("Test the mask", ["Copy the input, and replace its last token, token number four, with zeros.",
 "Run the head again.",
 "Compare the outputs for the first four tokens. They are the same: True. Those tokens never looked at the last one, so changing it made no difference.",
 "And the output of the last token itself: it changed, as it should. This small test is worth keeping. If the first line ever prints False, information is leaking from the future."],
 ["x2 = x.clone()", "x2[0, 4] = 0.0", "out2 = head(x2)", "print(torch.allclose(out[0, :4], out2[0, :4]))", "print(torch.allclose(out[0, 4], out2[0, 4]))"],
 ["True", "False"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}], ch="Test the mask", pre=IMP + HEAD + ["torch.manual_seed(0)", "head = Head(16, 8)", "x = torch.randn(1, 5, 16)", "out = head(x)"])
add("table", ["Step by step.",
 "The input: one sequence, five tokens, sixteen numbers each.",
 "Queries, keys and values: eight numbers each.",
 "Scores and weights: a table of five by five for the sequence.",
 "The output: five tokens, with eight numbers each.",
 "And the test: changing token four leaves tokens zero to three unchanged."],
 ch="Step by step", head="Step by step: one head", cols=["", "Shape or result"], widths=[5.6, 6.6],
 rows=[["Input", "1 x 5 x 16"], ["Queries, keys, values", "1 x 5 x 8 each"], ["Weights", "1 x 5 x 5"], ["Output", "1 x 5 x 8"], ["Change the last token", "Earlier outputs unchanged"]])
tips(["Result: the head cannot see the future", "Tip: test the mask on every new model", "Tip: keep the weights to look at them"],
 ["The result: the head can't see the future.",
  "A tip. Run this test on every attention layer you write. A leak is easy to make, and hard to notice, because the loss simply looks wonderful.",
  "Another tip. Keep the weights. Looking at them is the best way to understand what a head does."])
mistakes(["Transposing the wrong dimensions", "A mask of the wrong size", "Trusting a loss that is too good"],
 ["Three mistakes to avoid.", "First, transposing the wrong dimensions. Swap the last two, tokens and numbers, never the batch.",
  "Second, a mask of the wrong size. It must be T by T, for the number of tokens in this input.",
  "Third, trusting a loss that is too good to be true. Very often, it means that the model can see its own answers."])
practice("A sequence has 6 tokens.\nHow many attention weights does one\nhead compute, and how many are zero?",
 "36 weights (6 x 6). The 15 above\nthe diagonal are zero: the future.",
 ["Your turn.", "A sequence has six tokens. How many attention weights does one head compute, and how many of them are zero?", "Pause and think.",
  "Thirty-six weights: six by six.", "The fifteen above the diagonal are zero. They belong to the future."], a_at=3)

# ---------------- Lesson 4
section(4, "The Transformer Block", "attention, plus three supporting parts",
 ["Lesson 4. The transformer block.", "A head lets tokens gather information. A transformer block adds three things around it, and together they form the unit that large language models are stacked from."], "Lesson 4: The transformer block")
add("bullets", ["The transformer was introduced in two thousand and seventeen, in a paper with a famous title: Attention Is All You Need. Its block has four ingredients.",
 "Several heads, side by side. Each head has its own queries and keys, so each can look for something different. This is called multi-head attention.",
 "A feed-forward network: a small network with one hidden layer, applied to every token separately. Attention gathers. The feed-forward network thinks about what was gathered.",
 "Residual connections: the output of each part is added to its input, instead of replacing it.",
 "And layer normalization, which keeps the numbers in a steady range."],
 ch="Four ingredients", head="The four ingredients of a block",
 items=["Multi-head attention: several heads", "Feed-forward network: one per token", "Residual connections: add, not replace", "Layer normalization: steady numbers"])
add("flow", ["Here is the order inside a block.",
 "Normalize, then attention. The tokens talk to each other.",
 "Add the result to what came in.",
 "Normalize again, then the feed-forward network. Each token thinks on its own.",
 "And add again. What goes out has the same shape as what came in."],
 ch="Inside a block", head="Inside a block", steps=["Norm, then\nattention", "Add to\nthe input", "Norm, then\nfeed-forward", "Add\nagain"], note="Communicate, then compute", at=[1, 2, 3, 4, 4])
add("bullets", ["Why add, instead of replace? You met residual connections in the Deep Learning course.",
 "Each part of the block only has to compute a change: what should be added to the token's vector.",
 "The original information is never lost. It flows straight through.",
 "And so do the gradients, when we train. That is what makes it possible to stack dozens of blocks.",
 "You can picture each token's vector as a notebook that travels through the model. Every block reads it, and writes a few more notes into it."],
 ch="Why residual?", head="Why add instead of replace?",
 items=["Each part computes a change", "The original is never lost", "Gradients flow straight through", "So many blocks can be stacked", "A notebook that each block adds to"])
code("The Block class", ["Here is the block. D is the size of the vectors, and n is the number of heads.",
 "The head size is d divided by n. With sixteen and two heads, each head makes eight numbers.",
 "A list of n heads.",
 "A linear layer, which mixes what the heads found.",
 "The feed-forward network: up to four times d, a ReLU, and back down to d.",
 "And two layer normalizations.",
 "In forward: normalize, and give the same input to every head.",
 "Join their outputs, side by side, mix them, and add the result to x. That is the first residual connection.",
 "Then normalize, apply the feed-forward network, and add again."],
 BLOCK, [],
 [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4, 5]}, {"hl": [6]}, {"hl": [7, 8, 9]}, {"hl": [10, 11]}, {"hl": [12, 13, 14]}, {"hl": [15]}, {"hl": [16]}], ch="The Block class", pre=IMP + HEAD, maxh=6.3, y=-0.65)
worked(4, "run a block, and count its weights", "Create a block for vectors of 16 numbers\nwith 2 heads. Check the output shape,\nand count the weights in each part.", "Block(16, 2)",
 ["Let's work through an example. We'll create a block for vectors of sixteen numbers, with two heads.",
  "We'll check the shape of its output, and count the weights in each part."])
code("Run a block", ["Create the block, and an input of five tokens.",
 "The output has the shape, one, by five, by sixteen: exactly the shape of the input. That is why blocks can be stacked. The output of one is a valid input for the next.",
 "The block has three thousand, two hundred and thirty-two weights.",
 "The two heads have seven hundred and sixty-eight of them, and the feed-forward network has two thousand, one hundred and twenty-eight. That surprises many people: most of the weights of a transformer are not in the attention. They are in the feed-forward networks."],
 ["torch.manual_seed(0)", "block = Block(16, 2)", "x = torch.randn(1, 5, 16)", "print(block(x).shape)", "count = lambda m: sum(p.numel() for p", "                      in m.parameters())", "print(count(block))", "print(count(block.heads), count(block.ff))"],
 ["torch.Size([1, 5, 16])", "3232", "768 2128"],
 [{"hl": [0, 1, 2]}, {"hl": [3], "out": 1}, {"hl": [4, 5, 6], "out": 2}, {"hl": [7], "out": 3}], ch="Run a block", pre=IMP + HEAD + BLOCK, maxh=5.6)
add("table", ["Step by step: where the weights are.",
 "The two heads: three layers each, of sixteen by eight. Seven hundred and sixty-eight.",
 "The mixing layer: two hundred and seventy-two.",
 "The feed-forward network: two thousand, one hundred and twenty-eight.",
 "The two normalizations: sixty-four.",
 "In total, three thousand, two hundred and thirty-two."],
 ch="Step by step", head="Step by step: the weights of a block", cols=["Part", "Size", "Weights"], widths=[4.2, 5.2, 2.8],
 rows=[["2 heads", "2 x 3 x (16 x 8)", "768"], ["Mixing layer", "16 x 16 + 16", "272"], ["Feed-forward", "16 to 64 to 16", "2,128"], ["2 layer norms", "2 x 32", "64"], ["Total", "", "3,232"]])
tips(["Result: same shape in and out, 3,232 weights", "Tip: attention gathers, feed-forward thinks", "Tip: d must divide evenly by the heads"],
 ["The result: the same shape in and out, and three thousand, two hundred and thirty-two weights.",
  "A tip. Remember the two jobs. Attention lets the tokens communicate. The feed-forward network lets each one compute.",
  "Another tip. The vector size must divide evenly by the number of heads."])
mistakes(["Leaving out the residual connections", "Giving each head a different input", "Thinking attention holds most weights"],
 ["Three mistakes to avoid.", "First, leaving out the residual connections. A single block may still train, but a deep stack will not.",
  "Second, giving each head a different input. All the heads read the same vectors, and look for different things in them.",
  "Third, thinking that attention holds most of the weights. The feed-forward networks do."])
practice("A block works on vectors of 64 numbers\nand has 4 heads. How many numbers\ndoes each head produce per token?",
 "16: the head size is 64 / 4,\nand 4 heads x 16 = 64 again.",
 ["Your turn.", "A block works on vectors of sixty-four numbers, and has four heads. How many numbers does each head produce for each token?", "Pause and think.",
  "Sixteen. The head size is sixty-four divided by four.", "And four heads, times sixteen, gives sixty-four again, so the shape is unchanged."], a_at=3)

# ---------------- Lesson 5
section(5, "Positions, and a Model", "tell the model where each token stands",
 ["Lesson 5. Positions, and a model.", "One piece is missing before we can build a language model. Attention has a blind spot."], "Lesson 5: Positions, and a model")
add("bullets", ["Attention takes a weighted average, and an average has no order. If the earlier tokens are shuffled, the average stays the same.",
 "So to an attention head, the dog sat, and, sat the dog, would look alike. For language, that is a serious problem.",
 "The fix is simple. We give every position its own embedding: a learned vector for position zero, one for position one, and so on.",
 "And we add it to the embedding of the token. Now each vector says what the token is, and also where it stands."],
 ch="Order", head="Attention does not know the order",
 items=["An average has no order", "'the dog sat' = 'sat the dog'?", "Fix: an embedding for each position", "Add it to the token embedding", "The vector says what, and where"])
code("The model", ["Here is a language model with one transformer block. V is the vocabulary size, d the vector size, n the number of heads, and T the longest context.",
 "Two embedding tables: one for the tokens, and one for the positions.",
 "One block.",
 "And an output layer, with a score for every token of the vocabulary.",
 "In forward: the positions are simply zero, one, two, up to the length of the input.",
 "Add the token embeddings and the position embeddings.",
 "Then the block, and the output layer. For every position, the model returns its scores for the next token."],
 LM, [],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5]}, {"hl": [6]}, {"hl": [7, 8]}, {"hl": [9]}, {"hl": [10]}], ch="The model", pre=IMP + HEAD + BLOCK, maxh=6.0, y=-0.6)
code("Windows of eight tokens", ["The text is the one from Unit 3, with the sentence, the kitten ran to the mat, held out. This time, each example is a window of eight tokens.",
 "X is a window.",
 "And Y is the same window, moved along by one token. So the target of every position is the token that follows it.",
 "Sixty-nine windows of eight.",
 "The first window: the cat sat on the mat, full stop, the.",
 "And its targets: cat sat on the mat, full stop, the cat. One window gives eight examples at once: predict cat from, the. Predict sat from, the cat. And so on. This is why the mask matters. All eight are trained together, and none may look ahead."],
 WIN + ["print(X.shape, Y.shape)", 'print(" ".join(vocab[j] for j in X[0]))', 'print(" ".join(vocab[j] for j in Y[0]))'],
 ["torch.Size([69, 8]) torch.Size([69, 8])", "the cat sat on the mat . the", "cat sat on the mat . the cat"],
 [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4, 5]}, {"hl": [6], "out": 1}, {"hl": [7], "out": 2}, {"hl": [8], "out": 3}], ch="Windows of eight tokens", pre=IMP + DATA + VOC, maxh=5.8, y=-0.6)
code("Train it", ["Create the model: thirteen tokens, vectors of sixteen numbers, two heads, and a context of up to eight.",
 "Adam, with a learning rate of zero point zero one.",
 "The loop is the usual one, with one change. The model returns scores for sixty-nine windows of eight positions. View joins them into one long list of rows, and the targets into one long list, so cross entropy can compare them.",
 "Backpropagate, and step.",
 "The loss starts near three.",
 "And it falls to zero point two five. The model has learned the text."],
 MK + OPT + LOOPP,
 ["0 3.098", "100 0.294", "200 0.255", "300 0.248"],
 [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4, 5, 6]}, {"hl": [7, 8, 9]}, {"hl": [10, 11], "out": 1}, {"hl": [10, 11], "out": 4}], ch="Train it", pre=BASE + HEAD + BLOCK + LM, maxh=6.3, y=-0.65)
worked(5, "what does a head look at?", "Ask the trained model for the next word\nafter contexts of different lengths.\nThen read the attention weights.", "predict, head.w",
 ["Let's work through an example. We'll ask the trained model for the next word, after contexts of different lengths.",
  "Then we'll read the attention weights, to see where the model was looking."])
code("Any length of context", ["Predict is the function from Unit 3, with one difference: we take the scores of the last position.",
 "Five words: the dog sat on the. The answer is rug.",
 "Four words: dog sat on the. Rug again. The model in Unit 3 needed exactly four tokens. This one takes any number, up to eight.",
 "And the held-out sentence, the kitten ran to the: mat. The model has never seen it, and it is right. One honest note: with so little text, this last result depends on the random start. Some starts get it wrong."],
 PRED + ['print(predict("the dog sat on the"))', 'print(predict("dog sat on the"))', 'print(predict("the kitten ran to the"))'],
 ["[('rug', 1.0), ('dog', 0.0)]", "[('rug', 1.0), ('mat', 0.0)]", "[('mat', 1.0), ('rug', 0.0)]"],
 [{"hl": [0, 1, 2, 3, 4, 5, 6]}, {"hl": [7], "out": 1}, {"hl": [8], "out": 2}, {"hl": [9], "out": 3}], ch="Any length of context", pre=TRAINED, maxh=6.0, y=-0.6)
code("Look inside", ["Now let's look inside. The function look returns the attention weights of one head, for the last position of the last input.",
 "Run the model on, the dog sat on the.",
 "Head zero: five weights, one for each word. The, zero. Dog, one. Sat, on, the: zero. The head looks only at the word, dog.",
 "Head one looks elsewhere: mostly at the last word, and a little at the first two.",
 "Nobody programmed that. To decide between mat and rug, the model needs the animal, and training taught head zero to go and fetch it. This is the picture from lesson 1, and the model found it for itself."],
 LOOK + ['p = predict("the dog sat on the")', "print(look(0))", "print(look(1))"],
 ["[0.0, 1.0, 0.0, 0.0, 0.0]", "[0.24, 0.21, 0.05, 0.05, 0.45]"],
 [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4], "out": 1}, {"hl": [5], "out": 2}, {"hl": [5], "out": 2}], ch="Look inside", pre=TRAINED + PRED)
add("table", ["Step by step, for the words, the dog sat on the.",
 "Head zero puts all of its weight on dog.",
 "Head one spreads its weight, mostly on the last word.",
 "And the model answers rug, with a probability close to one."],
 ch="Step by step", head="Step by step: 'the dog sat on the'", cols=["", "the", "dog", "sat", "on", "the"], widths=[2.8, 1.9, 1.9, 1.9, 1.9, 1.9],
 rows=[["Head 0", "0", "1.00", "0", "0", "0"], ["Head 1", "0.24", "0.21", "0.05", "0.05", "0.45"], ["Answer", "rug", "", "", "", ""]])
tips(["Result: head 0 fetches the animal", "Tip: different heads do different jobs", "Tip: the context can be any length up to T"],
 ["The result: head zero fetches the animal.",
  "A tip. Different heads take on different jobs. That is the reason for having several.",
  "Another tip. The context can be any length, up to T, the number of position embeddings."])
mistakes(["Forgetting the position embeddings", "Feeding more than T tokens", "Reading too much into one head"],
 ["Three mistakes to avoid.", "First, forgetting the position embeddings. The model would not know the order of the words.",
  "Second, feeding more than T tokens. There is no embedding for a position beyond the last one.",
  "Third, reading too much into one head. In large models, most heads don't have a job that is this easy to name."])
practice("Without position embeddings, could the\nmodel tell 'dog sat on the' from\n'on sat dog the', at the last word?",
 "No: the last word would gather the\nsame average from both orders.",
 ["Your turn.", "Without position embeddings, could the model tell, dog sat on the, from, on sat dog the, when it stands at the last word?", "Pause and think.",
  "No.", "The last word would gather exactly the same weighted average from both. The order of the earlier tokens would be invisible."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 4 together.", "Here is a complete transformer language model with one block, as one program."],
 ch="Putting it all together: a one-block transformer", tag="Putting it all together", color="#ffd166", title="A One-Block Transformer", sub="head, block, positions, training")
add("flow", ["Here is the plan.",
 "The text, and its windows.",
 "The head, and the block.",
 "The model, and its training.",
 "And some writing, to test it."],
 ch="The plan", head="The plan", steps=["1. Text and\nwindows", "2. Head\nand block", "3. Model\nand training", "4. Write"], note="Every part is from this unit", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: text and windows", ["Part one. The imports and the text, as in Unit 3.",
 "The vocabulary and the ids.",
 "And the windows of eight tokens, with their targets."],
 DATA + VOC + WIN, [],
 [{"hl": [0, 1, 2, 3, 4, 5, 6, 7]}, {"hl": [8, 9, 10]}, {"hl": [11, 12, 13, 14, 15, 16]}], ch="Part 1: text and windows", pre=IMP, maxh=6.3, y=-0.65)
code("The complete program, part 2: the head", ["Part two. The head: queries, keys and values.",
 "Scores, the mask, softmax, and the weighted sum."],
 HEAD, [],
 [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [6, 7, 8, 9, 10, 11, 12, 13, 14, 15]}], ch="Part 2: the head", pre=IMP, maxh=6.3, y=-0.65)
code("The complete program, part 3: model and training", ["Part three. The block and the model are the classes from lessons 4 and 5. Create the model, and the optimizer.",
 "Train for three hundred and one steps.",
 "The final loss is zero point two four eight."],
 MK + OPT + LOOP + ["print(round(loss.item(), 3))"],
 ["0.248"],
 [{"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6, 7, 8, 9]}, {"hl": [10], "out": 1}], ch="Part 3: model and training", pre=BASE + HEAD + BLOCK + LM, maxh=5.8, y=-0.6)
code("The complete program, part 4: write", ["Part four. Generate is the loop you know. The one change: the input is the last T tokens of the text so far, and we use the scores of the last position.",
 "Draw the next token, and add it.",
 "Start from a single word, the, and ask for thirteen more.",
 "The kitten sat on the mat. The kitten sleeps on the mat. Two correct sentences, from a one-word start. The model began with a context of one token, and let it grow to eight. A fixed window couldn't do that."],
 ["def generate(start, n):", "    out = start.split()", "    for _ in range(n):", "        x = torch.tensor([[stoi[w] for w", "                           in out[-T:]]])", "        p = F.softmax(model(x)[0, -1], dim=0)", "        i = torch.multinomial(p, 1).item()", "        out.append(vocab[i])", "    return out", "torch.manual_seed(3)", 'out = generate("the", 13)', 'print(" ".join(out[:7]))', 'print(" ".join(out[7:]))'],
 ["the kitten sat on the mat .", "the kitten sleeps on the mat ."],
 [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [6, 7, 8]}, {"hl": [9, 10]}, {"hl": [11, 12], "out": 2}], ch="Part 4: write", pre=TRAINED, maxh=6.3, y=-0.65)
add("table", ["Let's compare this model with the one from Unit 3.",
 "The old model needed exactly four tokens. This one takes any number, up to eight, and eight is only a setting.",
 "The old model glued the embeddings together. This one lets every token choose what to gather.",
 "The old model had separate weights for each position in the window. Here, the same head serves every position.",
 "And we can look inside, and see where the model is looking."],
 ch="Unit 3 and Unit 4", head="The model of Unit 3 and this one", cols=["", "Unit 3", "Unit 4"], widths=[3.4, 4.2, 4.6],
 rows=[["Context", "Exactly 4 tokens", "Any length up to T"], ["Combining tokens", "Glue them together", "Attention"], ["Weights", "Separate per position", "Shared by all positions"], ["Looking inside", "Hard", "Attention weights"]])
add("bullets", ["Let's collect the unit in four lines.",
 "Attention lets every token gather a weighted average of the tokens before it.",
 "The weights come from queries and keys, and what is gathered comes from the values.",
 "A transformer block is attention, plus a feed-forward network, with residual connections and normalization.",
 "And position embeddings tell the model the order of the tokens."],
 ch="The unit in four lines", head="The unit in four lines",
 items=["Attention: a weighted average of the past", "Queries and keys choose, values deliver", "Block: attention + feed-forward", "Position embeddings give the order"])
practice("A block takes vectors of 16 numbers and\nreturns vectors of 16 numbers.\nWhy is that so useful?",
 "Blocks can be stacked: the output\nof one is the input of the next.",
 ["One last question.", "A block takes vectors of sixteen numbers, and returns vectors of sixteen numbers. Why is that so useful?", "Pause and think.",
  "Because blocks can be stacked.", "The output of one block is a valid input for the next. And that is exactly what we'll do in the next unit."], a_at=3)
add("outro", ["That's Unit 4. You've built self-attention, a transformer block, and a model that uses them, and you've seen where it looks.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, Unit 5: building a small GPT. You'll stack several blocks, train on a longer text, and watch your own model write."], next="Next: Unit 5, Building a Small GPT")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
