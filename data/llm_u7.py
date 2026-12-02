from llm_common import COURSE, UNITS, helpers, verify
from llm_u5 import DATA, NET, EST, FIT, GOOD
META = dict(
 slug="llm_u7", course=COURSE, unit_no=7, unit="Pretraining, Fine-Tuning and Prompts", units=UNITS,
 title="Large Language Models, Unit 7: Pretraining, Fine-Tuning and Prompts Explained",
 summary="How is one language model adapted to many tasks? In this unit you take the small GPT from Unit 5 as a pretrained model and teach it something new. Test what the pretrained model already knows, fine-tune it on forty short sentences, and watch it answer correctly about characters that never appeared in the new data. Train the same network from scratch on the same data and see why pretraining matters. Then meet the main risk of fine-tuning, forgetting, measure it, and reduce it by mixing old data into the training. Finally, see what a prompt can do and what it cannot, and compare the three ways of adapting a model: pretraining, fine-tuning and prompting. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete fine-tuning program. Every program shown has been run, and the output on screen is its real output.",
 prev="Large Language Models, Unit 6: Generating Text: Sampling and Decoding", next="Large Language Models, Unit 8: A Complete Language Model Project",
 tags="pretraining, fine-tuning, fine-tune a language model, prompts, prompt engineering basics, transfer learning, catastrophic forgetting, few-shot prompting, in-context learning, instruction tuning, fine-tuning in PyTorch, large language models, LLM course, how ChatGPT works, PyTorch, Sigma AI Academy",
 hashtags="#LLM #FineTuning #GPT",
 thumb=("LANGUAGE MODELS  ·  UNIT 7", "FINE", "TUNE", "pretrain, fine-tune, prompt"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
TRAIN = ["torch.manual_seed(0)", "model = GPT(V, 32, 4, 2, 48)", "fit(model, 2500, show=False)", 'torch.save(model.state_dict(), "gpt.pt")']
PRE = ["def pretrained():", "    torch.manual_seed(0)", "    model = GPT(V, 32, 4, 2, 48)", '    model.load_state_dict(torch.load("gpt.pt"))', "    return model"]
COMP = ["@torch.no_grad()", "def complete(model, start, limit=60):", '    text = "\\n" + start', "    while len(text) < limit:", "        ids = [stoi[c] for c in text[-model.T:]]", "        s = model(torch.tensor([ids]))[0, -1]", "        c = chars[s.argmax()]", '        if c == "\\n":', "            break", "        text += c", "    return text[1:]"]
SCORE = ["def score(model, verb, answers):", '    out = [complete(model, f"{w} {verb} ")', "           for w in who]", "    return sum(s in answers for s in out)", 'new_good = {f"{w} is in the {who[w]}."', "            for w in who}"]
MK = ["def make_data(names):", "    random.seed(1)", "    picks = random.choices(names, k=40)", '    lines = [f"{w} is in the {who[w]}."', "             for w in picks]", '    text = "\\n".join(lines) + "\\n"', "    return torch.tensor([stoi[c] for c in text])"]
SEEN = ['seen = ["the cat", "a bird",', '        "my sister", "the fox"]', "new = make_data(seen)"]
TUNE1 = ["def tune(model, d, steps, lr):", "    opt = torch.optim.AdamW(model.parameters(),", "                            lr=lr)", "    for step in range(steps):", "        x, y = get_batch(d, 16, model.T)", "        out = model(x).view(-1, V)", "        loss = F.cross_entropy(out, y.view(-1))", "        opt.zero_grad()", "        loss.backward()", "        opt.step()"]
TUNE2 = ["def tune(model, d, steps, lr, old=0):", "    opt = torch.optim.AdamW(model.parameters(),", "                            lr=lr)", "    for step in range(steps):", "        x, y = get_batch(d, 16, model.T)", "        if old:", "            a, b = get_batch(train, old, model.T)", "            x = torch.cat([x, a])", "            y = torch.cat([y, b])", "        out = model(x).view(-1, V)", "        loss = F.cross_entropy(out, y.view(-1))", "        opt.zero_grad()", "        loss.backward()", "        opt.step()"]
B0 = DATA + NET + EST + GOOD + PRE
B1 = B0 + COMP + SCORE
B2 = B1 + MK + SEEN + TUNE2

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Large Language Models, Unit 7: pretraining, fine-tuning and prompts.",
 "A large language model is trained once, at great cost, and then used for thousands of different tasks. In this unit, you'll see the three ways a model is shaped for a task, and you'll try each of them on your own GPT.",
 "First, pretraining.",
 "Then fine-tuning.",
 "Why pretraining matters.",
 "The risk of forgetting.",
 "And prompts.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 7: Pretraining, Fine-Tuning, Prompts",
 topics=["1  Pretraining", "2  Fine-tuning", "3  Why pretraining matters", "4  Forgetting", "5  Prompts"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Pretraining", "learn the language first",
 ["Lesson 1. Pretraining.", "Pretraining is the long first stage, in which a model learns a language from a large amount of ordinary text."], "Lesson 1: Pretraining")
add("bullets", ["What is pretraining? It is exactly what we did in Unit 5, on a much larger scale.",
 "The task is to predict the next token.",
 "The data is plain text. Nobody has to label it, because the next token is already there, in the text itself. That is why the amount of data can be enormous.",
 "It is expensive: weeks of computing, on thousands of processors. So it is done once.",
 "And the result is a general model. It is not trained for any one job. It has picked up grammar, facts and patterns, because all of them help to predict the next token."],
 ch="What pretraining is", head="What is pretraining?",
 items=["The task: predict the next token", "The data: plain text, no labels needed", "Expensive, so it is done once", "The result: a general model", "It learns whatever helps prediction"])
add("bullets", ["Why does such a simple task teach so much? Think about what it takes to predict well.",
 "To continue the words, the dog sees a blue, the model needs to know which things are blue in this world.",
 "To finish, near the, it needs to remember who the sentence is about, and where that character belongs.",
 "Nobody told our model these rules. It found them, because they lower the loss.",
 "On real text, the same pressure produces grammar, facts about the world, and even some reasoning. Everything that helps to guess the next token is worth learning."],
 ch="Why prediction teaches", head="Why predicting the next token teaches so much",
 items=["To predict well, you must know things", "Which word fits: vocabulary and grammar", "Which place fits: memory of the sentence", "No rules were given. They lower the loss", "On real text: grammar, facts, reasoning"])
add("flow", ["Here is the life of a language model.",
 "First, pretraining, on a huge amount of general text.",
 "Then, often, fine-tuning: a short second training, on a small amount of text for a particular task.",
 "And then the model is used, and steered with prompts.",
 "The cost falls sharply from left to right. Pretraining is done by a few laboratories. Fine-tuning can be done by a small team. And anyone can write a prompt."],
 ch="The life of a model", head="The life of a language model", steps=["Pretraining:\nhuge general text", "Fine-tuning:\nsmall task text", "Prompting:\nno training", "Answers"], note="Each stage costs far less than the one before", at=[1, 2, 3, 4, 4])
code("Load the pretrained GPT", ["Our pretrained model is the GPT from Unit 5. It was trained on four hundred sentences. That is tiny, but the principle is the same. This function creates the model,",
 "and loads the saved weights. We'll call it every time we need a fresh copy of the pretrained model.",
 "Make one, and check it.",
 "The validation loss is zero point two one one, as before."],
 PRE + ["model = pretrained()", "print(estimate(model, val))"],
 ["0.211"],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6]}, {"hl": [6], "out": 1}], ch="Load the pretrained GPT", pre=DATA + NET + EST + FIT + TRAIN)
code("Finish a sentence", ["To test a model, we let it finish sentences. Complete is the function from Unit 6, in its simplest form.",
 "It starts on a new line, with the text we give it.",
 "At each step, it takes the model's scores for the next character,",
 "picks the most likely one, and stops at the end of the line. So it is greedy: a temperature of zero. The same start always gives the same answer, which is what we want for a test.",
 "Try it. The dog sees,",
 "a blue kite in the garden. A correct sentence, with the right place for the dog."],
 COMP + ['print(complete(model, "the dog sees "))'],
 ["the dog sees a blue kite in the garden."],
 [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4, 5]}, {"hl": [6, 7, 8, 9, 10]}, {"hl": [11]}, {"hl": [11], "out": 1}], ch="Finish a sentence", pre=B0 + ["model = pretrained()"], maxh=6.0, y=-0.6)
worked(1, "what does the model know?", "Test the pretrained model on a task it\nwas trained for, and on a new kind of\nsentence: \"the dog is in the garden.\"", "score, complete",
 ["Let's work through an example. We'll test the pretrained model on a task it was trained for.",
  "And then on a new kind of sentence, which it has never seen: the dog is in the garden."])
code("Two tests", ["The function score runs one test. For each of the six characters, it lets the model complete a sentence that starts with the character and a verb.",
 "And it counts how many of the six results are in a set of correct answers.",
 "For the new task, the correct answers are six sentences of the form: the cat is in the garden.",
 "First, the old task, with the verb sees. Six out of six.",
 "Now the new task, with the verb is. Zero out of six.",
 "Let's look at one. The dog is a blue kite in the garden. The model has never seen the word is, so it treats it like a verb it knows, and continues in the only way it has learned. But look at the end of the sentence. The garden is right. The knowledge is there. The form is missing."],
 SCORE + ['print(score(model, "sees", good))', 'print(score(model, "is", new_good))', 'print(complete(model, "the dog is "))'],
 ["6", "0", "the dog is a blue kite in the garden."],
 [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [4, 5]}, {"hl": [6], "out": 1}, {"hl": [7], "out": 2}, {"hl": [8], "out": 3}], ch="Two tests", pre=B0 + COMP + ["model = pretrained()"], maxh=5.6)
add("table", ["Step by step.",
 "On the kind of sentence it was trained on, the model scores six out of six.",
 "On the new kind of sentence, zero out of six.",
 "And yet the place at the end of its answers is right. A pretrained model knows a lot. What it lacks is the form of the new task."],
 ch="Step by step", head="Step by step: the pretrained model", cols=["Test", "Correct"], widths=[8.0, 4.0],
 rows=[["Old task: the dog sees ...", "6 of 6"], ["New task: the dog is ...", "0 of 6"], ["Right place in its answers", "Yes"]])
tips(["Result: old task 6 of 6, new task 0 of 6", "Tip: test before you train", "Tip: greedy decoding makes tests repeatable"],
 ["The result: six out of six on the old task, and zero out of six on the new one.",
  "A tip. Always test a pretrained model before you train it further. You need to know where you start.",
  "Another tip. Use greedy decoding for tests. Then a change in the score comes from the model, and not from luck."])
mistakes(["Thinking pretraining needs labelled data", "Expecting a pretrained model to know your task", "Testing with random sampling"],
 ["Three mistakes to avoid.", "First, thinking that pretraining needs labelled data. The text is its own label.",
  "Second, expecting a pretrained model to know the form of your task. It knows the language, not your format.",
  "Third, testing with random sampling, and comparing single runs."])
practice("Why can pretraining use far more data\nthan most other kinds of training?",
 "The next token is the label, so any\nplain text works. No one has to label it.",
 ["Your turn.", "Why can pretraining use far more data than most other kinds of training?", "Pause and think.",
  "Because the next token is the label.", "Any plain text can be used as it is. Nobody has to sit down and label it."], a_at=3)

# ---------------- Lesson 2
section(2, "Fine-Tuning", "a short second training",
 ["Lesson 2. Fine-tuning.", "Fine-tuning means: take the pretrained weights, and continue training, on a small amount of new text."], "Lesson 2: Fine-tuning")
add("bullets", ["Fine-tuning uses the same training loop as before. Three things are different.",
 "The starting point. The weights are not random. They are the pretrained weights.",
 "The data. It is small, and it shows the task you care about.",
 "The size of the steps. The learning rate is lower, and there are far fewer steps. We want to adjust the model, not to rebuild it.",
 "Everything else is unchanged: the same model, the same loss, the same optimizer."],
 ch="What fine-tuning is", head="Fine-tuning: what is different",
 items=["Start from the pretrained weights", "Small data, from your task", "Lower learning rate, few steps", "Same model, same loss, same loop"])
code("The new data", ["Here is the data for our new task. Make data takes a list of characters.",
 "It picks forty of them at random, with repeats,",
 "and writes one sentence for each: the character is in its place.",
 "Then it turns the text into token ids, with the same vocabulary as before.",
 "Now the important part. We use only four of the six characters. The dog and the king are left out.",
 "The new data has one thousand and thirty-nine characters, about one sixteenth of the pretraining text.",
 "And these are its first two sentences. Notice how narrow this text is. It has one sentence form, and only four different sentences in all, repeated. Real fine-tuning data is often like this: small, and all about one thing."],
 MK + SEEN + ["print(len(new))", "print(decode(new[:51].tolist()))"],
 ["1039", "the cat is in the garden.", "the fox is in the forest."],
 [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8, 9]}, {"hl": [10], "out": 1}, {"hl": [11], "out": 3}], ch="The new data", pre=B1, maxh=6.3, y=-0.65)
code("The tune function", ["Tune is the training loop from Unit 5, made a little more general. It takes a model, the data, a number of steps, and a learning rate.",
 "The optimizer is the same, Adam W.",
 "Each step draws sixteen random windows from the data,",
 "computes the loss on the next characters,",
 "and updates the weights. Nothing in this code knows whether the model is pretrained or new. That depends only on the model we pass in."],
 TUNE1, [],
 [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8, 9]}], ch="The tune function", pre=B1, maxh=5.6)
worked(2, "fine-tune the GPT", "Fine-tune the pretrained GPT on the new\ndata. Does it learn the new sentences,\neven for the dog and the king?", "tune(model, new, 100, 3e-4)",
 ["Let's work through an example. We'll fine-tune the pretrained GPT on the new data.",
  "And then the real question: does it learn the new sentences, even for the dog and the king, who are not in the new data?"])
code("Fine-tune", ["Take a fresh copy of the pretrained model.",
 "Fine-tune it for one hundred steps, with a learning rate of three ten-thousandths. That is ten times lower than in pretraining, and twenty-five times fewer steps. It takes about a second.",
 "The new task: six out of six.",
 "The dog is in the garden.",
 "The king is in the market. The model has never seen these two sentences. The new data taught it the form, from four other characters. The places of the dog and the king come from pretraining. Fine-tuning has joined the two."],
 ["model = pretrained()", "tune(model, new, 100, 3e-4)", 'print(score(model, "is", new_good))', 'print(complete(model, "the dog is "))', 'print(complete(model, "the king is "))'],
 ["6", "the dog is in the garden.", "the king is in the market."],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3}], ch="Fine-tune", pre=B2)
code("The loss on the new data", ["We can see the same thing in the loss. Estimate, from Unit 5, measures the loss on any text. Here is the pretrained model, on the new data.",
 "One point four two. For a model whose loss on its own text is zero point two one, that is very high. The new sentences surprise it at almost every word.",
 "Now the fine-tuned model, on the same data.",
 "Zero point one one. The new sentences have become easy to predict. They are even easier than the old ones, because there is less to guess: once you know the character, the rest of the sentence is fixed."],
 ["base = pretrained()", "print(estimate(base, new))", "print(estimate(model, new))"],
 ["1.42", "0.112"],
 [{"hl": [0, 1]}, {"hl": [1], "out": 1}, {"hl": [2]}, {"hl": [2], "out": 2}], ch="The loss on the new data", pre=B2 + ["model = pretrained()", "tune(model, new, 100, 3e-4)"])
add("table", ["Step by step.",
 "Before fine-tuning, the new task scored zero out of six.",
 "After one hundred small steps, six out of six.",
 "Four of those were in the new data. Two were not.",
 "This is called transfer. What the model learned in pretraining is carried over to the new task."],
 ch="Step by step", head="Step by step: fine-tuning", cols=["", "New task"], widths=[8.0, 4.0],
 rows=[["Pretrained model", "0 of 6"], ["After fine-tuning", "6 of 6"], ["Characters in the new data", "4 of 6"], ["The dog and the king", "Both correct"]])
tips(["Result: 6 of 6, with two unseen characters", "Tip: use a lower learning rate than before", "Tip: hold some cases out to test transfer"],
 ["The result: six out of six, including two characters that were never in the new data.",
  "A tip. Fine-tune with a lower learning rate than the one used in pretraining.",
  "Another tip. Keep some cases out of the fine-tuning data, as we did with the dog and the king. That is the only way to know whether the model has learned the task, or only memorized your examples."])
mistakes(["Starting from random weights by accident", "Using a different vocabulary", "Testing only on the fine-tuning examples"],
 ["Three mistakes to avoid.", "First, starting from random weights by accident. If you forget to load the pretrained weights, the code still runs.",
  "Second, using a different vocabulary. The token ids must mean the same thing as they did in pretraining.",
  "Third, testing only on the examples you fine-tuned on."])
practice("Fine-tuning used 100 steps and\npretraining 2,500. Fine-tuning also used\nhalf the batch size. How much less work?",
 "50 times less: 25 times fewer steps,\nand each step is half the size.",
 ["Your turn.", "Fine-tuning used one hundred steps, and pretraining used two thousand five hundred. Fine-tuning also used half the batch size: sixteen windows instead of thirty-two. How much less work was it?", "Pause and think.",
  "Fifty times less.", "Twenty-five times fewer steps, and each step is half the size. Twenty-five times two is fifty."], a_at=3)

# ---------------- Lesson 3
section(3, "Why Pretraining Matters", "the same data, from scratch",
 ["Lesson 3. Why pretraining matters.", "Maybe the new task is just easy. Let's check, by training a model on the new data alone."], "Lesson 3: Why pretraining matters")
add("bullets", ["Here is a fair experiment.",
 "Take the same architecture, with random weights. No pretraining.",
 "Train it on the same forty sentences.",
 "Give it every advantage: three times as many steps, and the full learning rate.",
 "And run the same test. If it also scores six out of six, pretraining did not matter."],
 ch="A fair experiment", head="A fair experiment",
 items=["Same architecture, random weights", "Same 40 sentences", "More steps, full learning rate", "Same test: 6 sentences"])
worked(3, "train from scratch", "Train a new GPT on the 40 sentences\nonly. How does it do on the dog and\nthe king?", "tune(fresh, new, 300, 3e-3)",
 ["Let's work through an example. We'll train a new GPT, from random weights, on the forty sentences only.",
  "How does it do on the dog and the king?"])
code("From scratch", ["Create a new model, with random weights.",
 "Train it on the new data: three hundred steps, at the learning rate we used in Unit 5.",
 "It scores four out of six.",
 "The dog is in the forest. That is wrong.",
 "And the king: the king is the forest. Not even a proper sentence. The four characters it has seen are fine. But it has never read a word about the dog or the king, so it can only guess."],
 ["torch.manual_seed(0)", "fresh = GPT(V, 32, 4, 2, 48)", "tune(fresh, new, 300, 3e-3)", 'print(score(fresh, "is", new_good))', 'print(complete(fresh, "the dog is "))', 'print(complete(fresh, "the king is "))'],
 ["4", "the dog is in the forest.", "the king is the forest."],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}, {"hl": [5], "out": 3}], ch="From scratch", pre=B2)
add("table", ["Step by step.",
 "The pretrained model alone: zero out of six. It has the knowledge, and not the form.",
 "The model trained from scratch: four out of six. It has the form, and not the knowledge.",
 "The fine-tuned model: six out of six. It has both.",
 "That is the whole case for pretraining. A small dataset can teach a form. It cannot teach everything a model needs to know about the world."],
 ch="Step by step", head="Step by step: three models, one test", cols=["Model", "New task", "Dog and king"], widths=[5.6, 3.0, 3.6],
 rows=[["Pretrained only", "0 of 6", "Wrong form"], ["From scratch, 40 sentences", "4 of 6", "Both wrong"], ["Pretrained, then fine-tuned", "6 of 6", "Both right"]])
add("bullets", ["What exactly was carried over from pretraining? Three layers of knowledge.",
 "The spelling of every word. The fine-tuned model never had to learn how to write garden or market.",
 "The shape of a sentence: a character first, a place at the end, a full stop, and a new line.",
 "And the links between characters and places, including the two that the new data never showed.",
 "The model trained from scratch had to learn the first two from forty sentences, and it had no way to learn the third."],
 ch="What was carried over", head="What was carried over?",
 items=["The spelling of every word", "The shape of a sentence", "Who belongs where", "From scratch: none of this is free"])
add("bullets", ["The same thing happens with real models, on a much larger scale.",
 "Pretraining on a large part of the web gives a model grammar, facts, and styles of writing.",
 "Fine-tuning then adapts it: to medical notes, to a company's support tickets, to a programming language.",
 "The best known example is the chat assistant. A pretrained model only continues text. It becomes an assistant by fine-tuning on many examples of questions with good answers.",
 "In every case, the fine-tuning data is tiny, compared with what the model has already read."],
 ch="In the real world", head="In the real world",
 items=["Pretraining: grammar, facts, styles", "Fine-tuning: a field, a company, a format", "Chat assistants are fine-tuned models", "Tiny data, on top of huge knowledge"])
tips(["Result: scratch 4 of 6, fine-tuned 6 of 6", "Tip: compare against a from-scratch baseline", "Tip: small data teaches form, not knowledge"],
 ["The result: four out of six from scratch, and six out of six with pretraining.",
  "A tip. When someone says that pretraining helps, ask for the from-scratch baseline. Now you know how to run one.",
  "Another tip. Remember what small data can do. It teaches a form. It does not teach knowledge."])
mistakes(["Crediting fine-tuning for pretrained knowledge", "Training from scratch on tiny data", "Comparing models on different tests"],
 ["Three mistakes to avoid.", "First, giving fine-tuning the credit for knowledge that came from pretraining.",
  "Second, training from scratch on a tiny dataset, and trusting the result.",
  "Third, comparing models on different tests. We used the same six sentences every time."])
practice("The from-scratch model got 4 of 6.\nWhich 4, and why those?",
 "The 4 characters in its data. It never\nread about the dog or the king.",
 ["Your turn.", "The model trained from scratch got four out of six. Which four, and why those?", "Pause and think.",
  "The four characters in its training data.", "The cat, the bird, my sister and the fox. It has never read anything about the dog or the king, so it has nothing to go on."], a_at=3)

# ---------------- Lesson 4
section(4, "Forgetting", "what fine-tuning can cost",
 ["Lesson 4. Forgetting.", "Fine-tuning changes the weights. And the same weights were holding everything the model knew before."], "Lesson 4: Forgetting")
code("What happened to the old skill?", ["Let's fine-tune again, exactly as in lesson 2.",
 "And this time, test the old task, with the verb sees. Before fine-tuning, it scored six out of six.",
 "Now: zero out of six.",
 "The dog sees in the garden. The model has lost its old sentences. It now turns everything into the new form.",
 "And the validation loss on the original text has gone from zero point two one to zero point six four. This is called catastrophic forgetting. One hundred small steps were enough."],
 ["model = pretrained()", "tune(model, new, 100, 3e-4)", 'print(score(model, "sees", good))', 'print(complete(model, "the dog sees "))', "print(estimate(model, val))"],
 ["0", "the dog sees in the garden.", "0.638"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3}], ch="What happened to the old skill?", pre=B2)
add("bullets", ["Why does this happen? There is no separate place in the model for old skills and new skills.",
 "All knowledge is stored in the same weights.",
 "During fine-tuning, the loss is measured on the new text only.",
 "So every step moves the weights toward the new sentences, and nothing in the loss rewards the model for keeping the old ones.",
 "The model is not careless. It is doing exactly what the loss asks."],
 ch="Why models forget", head="Why do models forget?",
 items=["Old and new share the same weights", "The loss sees only the new text", "Nothing rewards keeping old skills", "The model does what the loss asks"])
code("A learning rate that is too high", ["It gets worse with larger steps. Fine-tune once more, but with the pretraining learning rate, ten times higher.",
 "The new task drops from six to five.",
 "The king is in the garden. The steps were so large that they damaged the knowledge from pretraining. The model no longer knows where the king belongs.",
 "And the loss on the original text is now one point three two. That is why fine-tuning uses a low learning rate."],
 ["model = pretrained()", "tune(model, new, 100, 3e-3)", 'print(score(model, "is", new_good))', 'print(complete(model, "the king is "))', "print(estimate(model, val))"],
 ["5", "the king is in the garden.", "1.316"],
 [{"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3}], ch="A learning rate that is too high", pre=B2)
add("bullets", ["So how do we protect what the model already knows? There are three common tools.",
 "Small steps, and few of them. Change the weights as little as the task allows.",
 "Mix in old data. Show the model some of its original text during fine-tuning, so that it keeps practising its old skills.",
 "Or freeze part of the model, and train only some of the weights. Many modern methods add a small set of new weights, and leave the pretrained ones untouched.",
 "We'll try the second tool."],
 ch="Protecting old knowledge", head="Protecting what the model knows",
 items=["Small steps, and few of them", "Mix old data into the training", "Freeze part of the model", "Or add a few new weights"])
code("Mixing in old data", ["Here is tune again, with one new argument: old, the number of old windows to add to each batch.",
 "If it is not zero, we draw that many windows from the original training text.",
 "And we join them to the new ones. Torch dot cat puts the two batches together, for the inputs and for the targets.",
 "The rest is unchanged. Each step now learns from both kinds of text at once."],
 TUNE2, [],
 [{"hl": [0]}, {"hl": [5, 6]}, {"hl": [7, 8]}, {"hl": [9, 10, 11, 12, 13]}], ch="Mixing in old data", pre=B1, maxh=6.0, y=-0.6)
worked(4, "fine-tune without forgetting", "Fine-tune again, with 16 old windows\nin every batch. Test the old task and\nthe new task.", "tune(model, new, 100, 3e-4, old=16)",
 ["Let's work through an example. We'll fine-tune again, with sixteen old windows in every batch, next to the sixteen new ones.",
  "Then we'll test both tasks."])
code("Fine-tune with a mix", ["A fresh pretrained model, and the same hundred steps, now with the mix.",
 "The old task: six out of six. Nothing has been forgotten.",
 "The new task: five out of six. Almost.",
 "The one that fails is the king. The king is a big cake in the market. Can you see why? The king is not in the new data. But he is in the old data, again and again, always in an old sentence. So the mix keeps telling the model: after the king comes an old sentence.",
 "And the loss on the original text is zero point two three, close to the zero point two one we started from."],
 ["model = pretrained()", "tune(model, new, 100, 3e-4, old=16)", 'print(score(model, "sees", good))', 'print(score(model, "is", new_good))', 'print(complete(model, "the king is "))', "print(estimate(model, val))"],
 ["6", "5", "the king is a big cake in the market.", "0.234"],
 [{"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4], "out": 3}, {"hl": [5], "out": 4}], ch="Fine-tune with a mix", pre=B2)
add("table", ["Step by step.",
 "Plain fine-tuning: the new task is perfect, and the old task is gone.",
 "With too high a learning rate, both are damaged.",
 "With the mix: the old task is kept, and the new task is nearly perfect.",
 "Fine-tuning is a balance between learning the new and keeping the old. And the one failure tells us something useful about data, which we'll use at the end of this unit."],
 ch="Step by step", head="Step by step: new task and old task", cols=["Fine-tuning", "New task", "Old task"], widths=[6.0, 3.0, 3.0],
 rows=[["Plain, low learning rate", "6 of 6", "0 of 6"], ["Plain, high learning rate", "5 of 6", "0 of 6"], ["With old data mixed in", "5 of 6", "6 of 6"]])
tips(["Result: the mix keeps the old task, 6 of 6", "Tip: test the old skills after fine-tuning", "Tip: start with a low learning rate"],
 ["The result: with old data mixed in, the old task stays at six out of six.",
  "A tip. After fine-tuning, test the old skills too. Forgetting is silent. The training loss will not show it.",
  "Another tip. Start with a low learning rate. You can always train a little longer."])
mistakes(["Checking only the new task", "Fine-tuning at the pretraining learning rate", "Assuming more steps is always better"],
 ["Three mistakes to avoid.", "First, checking only the new task, and missing what was lost.",
  "Second, fine-tuning at the pretraining learning rate.",
  "Third, assuming that more steps are always better. Every extra step moves the model further from what it knew."])
practice("After fine-tuning, the training loss is\nvery low. Does that show the model kept\nits old skills?",
 "No. That loss is measured on the new\ndata only. Test the old task separately.",
 ["Your turn.", "After fine-tuning, the training loss is very low. Does that show that the model has kept its old skills?", "Pause and think.",
  "No.", "That loss is measured on the new data only. It says nothing about the old task. You have to test the old task separately."], a_at=3)

# ---------------- Lesson 5
section(5, "Prompts", "steering without training",
 ["Lesson 5. Prompts.", "The third way to shape a model's behaviour changes no weights at all. You only choose the text it continues."], "Lesson 5: Prompts")
add("bullets", ["A prompt is the text you give the model to continue.",
 "The model's weights stay exactly the same. Only its input changes.",
 "And since every prediction depends on the text so far, a different prompt gives different behaviour.",
 "It costs nothing to try, and it takes effect immediately.",
 "But a prompt can only bring out what the model is already able to do."],
 ch="What a prompt is", head="What is a prompt?",
 items=["The text the model continues", "The weights do not change", "Different prompt, different behaviour", "Free to try, instant", "Only brings out what is already there"])
code("One model, two behaviours", ["Here is the model we fine-tuned with the mix. It knows both kinds of sentence. Which one it writes depends only on the prompt.",
 "The dog is: in the garden. The new form.",
 "The dog wants: a big cake in the garden. The old form.",
 "A bird is: in the forest.",
 "A bird paints: a big cake in the forest. One set of weights, and two behaviours. The prompt selects between them."],
 ['print(complete(model, "the dog is "))', 'print(complete(model, "the dog wants "))', 'print(complete(model, "a bird is "))', 'print(complete(model, "a bird paints "))'],
 ["the dog is in the garden.", "the dog wants a big cake in the garden.", "a bird is in the forest.", "a bird paints a big cake in the forest."],
 [{"hl": [0, 1, 2, 3]}, {"hl": [0], "out": 1}, {"hl": [1], "out": 2}, {"hl": [2], "out": 3}, {"hl": [3], "out": 4}], ch="One model, two behaviours", pre=B2 + ["model = pretrained()", "tune(model, new, 100, 3e-4, old=16)"])
add("bullets", ["With a large model, a prompt can carry much more than the start of a sentence.",
 "An instruction: what you want, in plain words.",
 "Context: a document, a table, or notes that the answer should be based on.",
 "Examples: a few inputs with the outputs you expect. This is called few-shot prompting.",
 "And the question itself. A large model can pick up a new format from the examples alone, with no training. That ability is called in-context learning."],
 ch="Prompts for large models", head="What a prompt can contain",
 items=["An instruction", "Context: documents, data, notes", "Examples: few-shot prompting", "The question itself", "Learning from the prompt: in-context"])
add("bullets", ["This is also how a chat assistant works.",
 "The model still does one thing: it continues a text.",
 "That text begins with instructions from the company that runs the assistant. They are often called the system prompt.",
 "Then comes the whole conversation so far: your messages, and the assistant's earlier answers.",
 "The model continues that text with the next answer. So the entire conversation is the prompt, and that is why an assistant can refer to something you said earlier, as long as it still fits in the context."],
 ch="A chat is a prompt", head="A chat is one long prompt",
 items=["The model only continues a text", "First: the system prompt", "Then: the conversation so far", "The next answer continues that text", "Earlier messages count, if they fit"])
worked(5, "can a prompt replace fine-tuning?", "Give the pretrained model two examples\nof the new sentence in its prompt.\nDoes it pick up the form?", "a few-shot prompt",
 ["Let's work through an example. We go back to the pretrained model, before any fine-tuning.",
  "We'll put two examples of the new kind of sentence in its prompt. Does it pick up the form?"])
code("A few-shot prompt", ["A fresh pretrained model.",
 "The prompt has two examples: the cat is in the garden, and the fox is in the forest. Then the start of a third sentence: the dog is.",
 "Let the model complete it, and print the last line.",
 "The dog is a blue kite in the garden. Exactly what it wrote without the examples. Our model cannot learn from its prompt. It is far too small, and its context is forty-eight characters, so the first example is already out of sight. In-context learning appears only in much larger models. For ours, the new form needed fine-tuning."],
 ["model = pretrained()", 'prompt = ("the cat is in the garden.\\n"', '          "the fox is in the forest.\\n"', '          "the dog is ")', "out = complete(model, prompt, limit=120)", 'print(out.split("\\n")[-1])'],
 ["the dog is a blue kite in the garden."],
 [{"hl": [0]}, {"hl": [1, 2, 3]}, {"hl": [4, 5]}, {"hl": [5], "out": 1}], ch="A few-shot prompt", pre=B2)
add("table", ["So there are three ways to shape what a model does. Let's put them side by side.",
 "Pretraining needs a huge amount of text and computing. It changes all the weights, and it gives the model its general knowledge.",
 "Fine-tuning needs a small dataset and a little computing. It changes the weights too, and it teaches a task, a format or a style.",
 "Prompting needs no training at all. It changes nothing in the model, and it steers what the model already can do.",
 "In practice, you try them from the bottom up. Start with a prompt. Fine-tune only if prompting is not enough."],
 ch="Three ways to adapt a model", head="Three ways to shape a model", cols=["", "Data", "Changes weights?", "Gives"], widths=[2.6, 3.0, 3.2, 3.6],
 rows=[["Pretraining", "Huge", "Yes, all", "General knowledge"], ["Fine-tuning", "Small", "Yes", "A task or a style"], ["Prompting", "None", "No", "Steering"]])
tips(["Result: the prompt selects, it does not teach", "Tip: try a prompt before you fine-tune", "Tip: match the form the model was trained on"],
 ["The result: for our model, a prompt selects a behaviour. It does not teach a new one.",
  "A tip. Try a prompt before you fine-tune. It costs nothing.",
  "Another tip. A prompt works best when it looks like the text the model was trained on. Our fine-tuned model expects a character, then the word is."])
mistakes(["Expecting a prompt to add knowledge", "Fine-tuning before trying a prompt", "A prompt longer than the context"],
 ["Three mistakes to avoid.", "First, expecting a prompt to add knowledge the model does not have, unless you put that knowledge into the prompt itself.",
  "Second, fine-tuning before you have tried a prompt.",
  "Third, writing a prompt that is longer than the context. The model cannot see what does not fit."])
practice("You want a large model to answer in the\nstyle of your company, and you have five\nexample answers. What do you try first?",
 "A few-shot prompt with the five\nexamples. Fine-tune only if that fails.",
 ["Your turn.", "You want a large model to answer in the style of your company, and you have five example answers. What do you try first?", "Pause and think.",
  "A few-shot prompt, with the five examples in it.", "It needs no training, and you can test it in a minute. Fine-tune only if that is not good enough."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 7 together.", "Here is a complete fine-tuning program, in four parts, with one improvement that comes from what we have learned."],
 ch="Putting it all together: a complete fine-tuning", tag="Putting it all together", color="#ffd166", title="A Complete Fine-Tuning", sub="model, data, training, tests")
add("flow", ["Here is the plan.",
 "Load the pretrained model.",
 "Build the new data. In lesson 4, the king failed, because the new data never mentioned him. So this time, the data covers all six characters.",
 "Fine-tune, with old data mixed in.",
 "And test everything: the new task, and every old verb."],
 ch="The plan", head="The plan", steps=["1. Pretrained\nmodel", "2. New data,\nall six", "3. Tune,\nwith a mix", "4. Test new\nand old"], note="The improvement: data for every case we care about", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: the model", ["Part one: the pretrained model. The data, the GPT class and the saved weights all come from Unit 5.",
 "One call gives us a fresh copy."],
 PRE + ["model = pretrained()"], [],
 [{"hl": [0, 1, 2, 3, 4]}, {"hl": [5]}], ch="Part 1: the model", pre=DATA + NET)
code("The complete program, part 2: the data", ["Part two: the data. Make data is the function from lesson 2.",
 "But now we pass all six characters.",
 "It is still forty sentences: one thousand and forty-five characters."],
 MK + ["new = make_data(list(who))", "print(len(new))"],
 ["1045"],
 [{"hl": [0, 1, 2, 3, 4, 5, 6]}, {"hl": [7]}, {"hl": [8], "out": 1}], ch="Part 2: the data", pre=B1)
code("The complete program, part 3: fine-tune", ["Part three: tune, with the mix from lesson 4.",
 "One hundred steps, a learning rate of three ten-thousandths, and sixteen old windows next to the sixteen new ones in every batch."],
 TUNE2 + ["tune(model, new, 100, 3e-4, old=16)"], [],
 [{"hl": list(range(14))}, {"hl": [14]}], ch="Part 3: fine-tune", pre=B1 + MK + ["new = make_data(list(who))", "model = pretrained()"], maxh=6.3, y=-0.65)
code("The complete program, part 4: test", ["Part four: the tests. First, the new task.",
 "Six out of six. The king is in the market now.",
 "Then the old task, for every one of the five verbs.",
 "Six out of six, five times. Nothing was forgotten.",
 "And the loss on the original text: zero point two three. One model, with an old skill and a new one. It took one second of training, on top of a pretrained model."],
 ['print(score(model, "is", new_good))', "for verb in does:", "    print(verb, score(model, verb, good))", "print(estimate(model, val))"],
 ["6", "sees 6", "likes 6", "finds 6", "wants 6", "paints 6", "0.234"],
 [{"hl": [0]}, {"hl": [0], "out": 1}, {"hl": [1, 2]}, {"hl": [2], "out": 6}, {"hl": [3], "out": 7}], ch="Part 4: test", pre=B1 + MK + TUNE2 + ["new = make_data(list(who))", "model = pretrained()", "tune(model, new, 100, 3e-4, old=16)"], maxh=6.3, y=-0.65)
code("Ask the finished model", ["Finally, let's ask the finished model a few questions, in both forms.",
 "The king is in the market. The king likes a big cake in the market. The same character, in the new form and in the old one, and the place is right both times.",
 "My sister is in the market. My sister likes a blue kite in the market. This is what a successful fine-tuning looks like: the model has gained a skill, and has kept the ones it had. And we did not find that out by hoping. We tested it."],
 ['for w in ("the king", "my sister"):', '    print(complete(model, w + " is "))', '    print(complete(model, w + " likes "))'],
 ["the king is in the market.", "the king likes a big cake in the market.", "my sister is in the market.", "my sister likes a blue kite in the market."],
 [{"hl": [0, 1, 2]}, {"hl": [1, 2], "out": 2}, {"hl": [1, 2], "out": 4}], ch="Ask the finished model", pre=B1 + MK + TUNE2 + ["new = make_data(list(who))", "model = pretrained()", "tune(model, new, 100, 3e-4, old=16)"])
add("bullets", ["Let's collect the unit in four lines.",
 "Pretraining gives a model general knowledge, from a huge amount of plain text.",
 "Fine-tuning adapts it with small data and small steps, and what was pretrained transfers to the new task.",
 "Fine-tuning can also make a model forget. Test the old skills, and mix in old data.",
 "And a prompt steers a model without changing it. Try it first."],
 ch="The unit in four lines", head="The unit in four lines",
 items=["Pretraining: general knowledge", "Fine-tuning: small data, small steps", "Watch for forgetting, mix in old data", "Prompts steer. Try them first"])
practice("A fine-tuned model is great on your\ntask but has become worse at everything\nelse. Name two things you would change.",
 "Lower the learning rate or the steps,\nand mix general data into the training.",
 ["One last question.", "A fine-tuned model is great on your task, but it has become worse at everything else. Name two things you would change.", "Pause and think.",
  "Lower the learning rate or the number of steps, and mix general data into the training.", "Both protect what the model already knew."], a_at=3)
add("outro", ["That's Unit 7. You've pretrained, fine-tuned and prompted the same model, and you've seen what each one can do.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, Unit 8, the last unit of this course: a complete language model project, from raw text to a model that writes."], next="Next: Unit 8, A Complete Project")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
