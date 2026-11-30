META = dict(
 slug="intro_ai_u6", course="Intro to AI", unit_no=6, unit="AI and Language",
 title="How ChatGPT-Style AI Works: Tokens, Embeddings, Transformers and LLMs | Intro to AI Unit 6",
 summary="See how a computer can read and write human language. Learn why language is so hard for machines, how text is cut into tokens and turned into numbers called embeddings, how a language model predicts the next word, how transformers use attention to understand context, and how large language models (LLMs) are trained and why they sometimes make things up. Every lesson is followed by a step-by-step worked example with tips and a practice question, and the video ends with one longer example that follows a chatbot as it answers a question. No coding or advanced math needed.",
 prev="Intro to AI, Unit 5: Neural Networks", next="Intro to AI, Unit 7: Generative AI",
 tags="how LLMs work, large language models explained, tokens and embeddings, transformers explained, attention mechanism, natural language processing, how chatbots work, intro to AI, artificial intelligence for beginners",
 hashtags="#AI #LLM #NaturalLanguageProcessing",
 thumb=("INTRO TO AI  ·  UNIT 6", "AI AND", "LANGUAGE", "tokens, transformers, LLMs"),
)
S = []
def add(kind, say, ch=None, **k): S.append(dict(kind=kind, say=say, ch=ch, **k))
def section(n, title, sub, say, ch): add("section", say, ch=ch, tag=f"Lesson {n}", title=title, sub=sub)
def worked(n, title, text, sub, say): add("big", say, ch=f"Worked example: {title}", head=f"Worked example {n}: {title}", text=text, sub=sub, sc=0.8)
def tips(items, say): add("bullets", say, ch="Result and tips", head="Result and tips", items=items)
def mistakes(items, say): add("bullets", say, ch="Common mistakes", head="Common mistakes to avoid", items=items)
def practice(q, a, say, **k): add("practice", say, ch="Your turn", q=q, a=a, **k)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Intro to AI, Unit 6: AI and Language.",
 "Chatbots can now write essays, translate, and answer questions. In this unit, you'll see how that is possible.",
 "First, you'll see why human language is so hard for a computer.",
 "Then you'll learn how text is cut into tokens, and turned into numbers called embeddings.",
 "You'll see the simple idea at the heart of every language model: predict the next word.",
 "You'll meet the transformer, and the attention mechanism that lets it use context.",
 "And you'll learn how large language models are trained, and why they sometimes make things up.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course="Intro to AI", unit="Unit 6: AI and Language",
 topics=["1  Why language is hard", "2  Tokens and embeddings", "3  Predicting the next word", "4  Transformers and attention", "5  Large language models"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Why Language Is Hard", "ambiguity, context and common sense",
 ["Lesson 1. Why language is hard.", "You learned your first language without effort, so it feels easy. For a computer, it is one of the hardest things there is."], "Lesson 1: Why language is hard")
add("bullets", ["The field that teaches computers to work with human language is called natural language processing, or N L P.",
 "It covers many tasks you use every day.",
 "Translation, from one language to another.",
 "Search, autocomplete and spelling correction.",
 "Voice assistants, which turn speech into text and back.",
 "And chatbots, which answer in full sentences."],
 ch="Natural language processing", head="Natural language processing (NLP)",
 items=["Teaching computers to work with human language", "Translation", "Search, autocomplete, spelling correction", "Voice assistants", "Chatbots"], at=[0, 2, 3, 4, 5])
add("table", ["Language is hard for three main reasons. The first is ambiguity: the same words can mean different things.",
 "A word can have several meanings. A bank can hold money, or be the side of a river.",
 "A sentence can have several structures. I saw the man with the telescope. Who has the telescope?",
 "And a pronoun can point to several things. The trophy did not fit in the suitcase because it was too big. What was too big?",
 "You answered that without thinking. The trophy. But notice that you needed to know how trophies and suitcases work."],
 ch="Ambiguity", head="Reason 1: ambiguity", cols=["Type", "Example", "The question"], widths=[2.8, 6.2, 3.2], last_hl=False,
 rows=[["Word meaning", "I went to the bank", "Money, or a river?"], ["Sentence structure", "I saw the man with the telescope", "Who has it?"], ["Reference", "The trophy did not fit in the suitcase because it was too big", "What is 'it'?"]])
add("bullets", ["The second reason is context. Meaning depends on what came before, and on the situation.",
 "The phrase, that's just great, can be praise, or it can be sarcasm. Only the context tells you which.",
 "The third reason is common sense. People leave out everything that is obvious.",
 "If I say, I dropped the glass and swept up the pieces, you know the glass broke. I never said so.",
 "A computer has to fill in all of these gaps, which people fill in without noticing."],
 ch="Context and common sense", head="Reasons 2 and 3: context and common sense",
 items=["Context: 'That's just great' can be praise or sarcasm", "Common sense: people leave out the obvious", "'I dropped the glass and swept up the pieces'", "Nobody said the glass broke, yet you know it did"])
add("timeline", ["Researchers have tried three main approaches over the years.",
 "From the nineteen fifties, hand-written rules: grammar books turned into code. They broke on real, messy sentences.",
 "From the nineteen nineties, statistics: programs counted how often words appear together in huge collections of text.",
 "From about two thousand and thirteen, neural networks, which learn the meaning of words as numbers.",
 "And since two thousand and seventeen, transformers, the design behind today's large language models. Each step used less hand-written knowledge, and more data."],
 ch="Three approaches over time", head="How the approach changed",
 points=[["1950s", "Hand-written rules"], ["1990s", "Statistics: counting words"], ["2013", "Neural networks: words as numbers"], ["2017", "Transformers"]])
worked(1, "spot the ambiguity", "Three sentences. What is ambiguous in each one?", "(a) The chicken is ready to eat.\n(b) She read the letter to her friend.\n(c) Visiting relatives can be tiring.",
 ["Let's work through an example. Here are three sentences. What is ambiguous in each one?",
  "The chicken is ready to eat. She read the letter to her friend. Visiting relatives can be tiring."])
add("table", ["For each sentence we look for two different readings.",
 "The chicken is ready to eat. Either the chicken is cooked and we can eat it, or a live chicken is hungry.",
 "She read the letter to her friend. Either she read it aloud to her friend, or she read a letter that was addressed to her friend.",
 "Visiting relatives can be tiring. Either going to visit them is tiring, or relatives who come to visit are tiring.",
 "In each case, a person picks the likely meaning from the situation. A computer has to learn to do the same."],
 ch="Step by step", head="Step by step: find two readings", cols=["Sentence", "Reading 1", "Reading 2"], widths=[4.2, 4.0, 4.0],
 rows=[["The chicken is ready to eat", "The chicken is cooked", "The chicken is hungry"], ["She read the letter to her friend", "She read it aloud to her friend", "The letter was addressed to her friend"], ["Visiting relatives can be tiring", "Going to visit them is tiring", "Relatives who visit are tiring"]])
tips(["Result: every sentence has two sensible readings", "Tip: ask 'who is doing what to whom?'", "Tip: context usually settles it, so a model needs the surrounding text"],
 ["The result: every one of these ordinary sentences has two sensible readings.",
  "A tip. To find an ambiguity, ask: who is doing what, to whom?",
  "Another tip. Context usually settles the meaning. So a language model needs to see the surrounding text, not just one sentence."])
mistakes(["Thinking language is just a list of words and grammar rules", "Assuming a sentence has only one meaning", "Forgetting how much common sense people add"],
 ["Three mistakes to avoid.", "First, thinking that language is just a list of words plus grammar rules.",
  "Second, assuming a sentence has only one meaning because you saw only one.",
  "Third, forgetting how much common sense people add without noticing."])
practice("What is ambiguous in:  'I saw her duck' ?",
 "'Duck' can be a bird she owns,\nor the action of lowering her head.",
 ["Your turn.", "What is ambiguous in this sentence: I saw her duck?", "Pause and think.",
  "The word duck can be a bird that she owns.", "Or it can be an action: I saw her lower her head quickly."], a_at=3)

# ---------------- Lesson 2
section(2, "Tokens and Embeddings", "turning text into numbers",
 ["Lesson 2. Tokens and embeddings.", "A neural network works only with numbers. So the first job is to turn text into numbers, in a way that keeps its meaning."], "Lesson 2: Tokens and embeddings")
add("bullets", ["Step one is to cut the text into small pieces called tokens.",
 "A token can be a whole word, part of a word, or a punctuation mark.",
 "Common words, like the and cat, are one token each.",
 "Rare or long words are split into pieces. Unbelievable might become un, believ, and able.",
 "This way a model needs only about fifty thousand to one hundred thousand different tokens, and can still write any word, even one it has never seen."],
 ch="Tokens", head="Step 1: cut the text into tokens",
 items=["A token is a word, part of a word, or punctuation", "Common words: one token each", "Rare words are split: un + believ + able", "About 50,000 to 100,000 tokens cover any text"])
add("bullets", ["A handy rule of thumb for English: one hundred tokens is about seventy-five words.",
 "So a page of five hundred words is roughly six hundred and seventy tokens.",
 "Tokens matter in practice, because language models measure everything in tokens.",
 "The amount of text a model can read at once is counted in tokens.",
 "And companies that sell access to these models usually charge by the token."],
 ch="Counting tokens", head="A rule of thumb for counting tokens",
 items=["100 tokens ≈ 75 English words", "A 500-word page ≈ 670 tokens", "A model's reading limit is counted in tokens", "Usage is usually charged per token"])
add("bullets", ["Step two is to turn each token into a list of numbers, called an embedding.",
 "You can think of an embedding as the token's position on a map of meaning.",
 "Tokens with similar meanings get positions that are close together. Cat is near dog, and far from car.",
 "Real embeddings are not points on a flat map. They have hundreds or thousands of numbers each.",
 "And nobody chooses the numbers. The model learns them during training, from how words are used."],
 ch="Embeddings", head="Step 2: embeddings, a map of meaning",
 items=["Embedding: a list of numbers for each token", "Like a position on a map of meaning", "Similar meanings sit close together", "Hundreds or thousands of numbers per token", "Learned from how words are used"])
EMB = dict(nodes={"cat": [-3.6, 1.3], "dog": [-2.2, 1.9], "kit": [-4.4, 0.2], "car": [3.2, -0.6], "bus": [4.4, 0.4], "trk": [2.4, -1.7], "app": [0.2, -1.9], "ban": [-1.0, -1.2]},
           edges=[], labels={"cat": "cat", "dog": "dog", "kit": "kitten", "car": "car", "bus": "bus", "trk": "truck", "app": "apple", "ban": "banana"}, nsc=1.25)
add("graph", ["Here is a toy map with eight words.",
 "Cat, dog and kitten sit close together. They are all pets.",
 "Car, bus and truck form another group: vehicles.",
 "And apple and banana form a third group: fruit.",
 "The model was never told these categories. It discovered them, because words in the same group appear in similar sentences."],
 ch="A toy map of meaning", head="A toy map of meaning", **EMB,
 steps=[None, {"done": ["cat", "dog", "kit"], "note": "Pets sit close together"}, {"hl": ["car", "bus", "trk"], "note": "Vehicles form another group"},
        {"done": ["app", "ban"], "note": "Fruit forms a third group"}, {"note": "The groups were discovered, not programmed"}])
worked(2, "which word is closest?", "Each word has a 2-number embedding:\ncat (9, 8)     dog (8, 9)     car (1, 3)", "A new word, 'kitten', has the embedding (9, 7).\nWhich word is it closest to?",
 ["Let's work through an example. Each word has an embedding of just two numbers. Cat is nine, eight. Dog is eight, nine. Car is one, three.",
  "A new word, kitten, has the embedding nine, seven. Which word is it closest to?"])
add("table", ["We measure the distance by adding up the differences in each number.",
 "Kitten to cat. Nine minus nine is zero. Eight minus seven is one. The distance is one.",
 "Kitten to dog. The differences are one and two. The distance is three.",
 "Kitten to car. The differences are eight and four. The distance is twelve.",
 "The smallest distance wins. Kitten is closest to cat."],
 ch="Step by step", head="Step by step: add up the differences", cols=["Compare 'kitten' (9, 7) with", "Differences", "Distance"], widths=[5.2, 4.0, 3.0],
 rows=[["cat (9, 8)", "0 and 1", "1"], ["dog (8, 9)", "1 and 2", "3"], ["car (1, 3)", "8 and 4", "12"], ["Closest", "", "cat"]])
tips(["Result: 'kitten' is closest to 'cat' (distance 1)", "Tip: small distance means similar meaning", "This is how search finds pages about 'automobiles' when you type 'cars'"],
 ["The result: kitten is closest to cat, with a distance of one.",
  "The tip. A small distance means a similar meaning.",
  "And this is useful. It is how a search engine can find pages about automobiles when you type cars. The words differ, but their embeddings are close."])
mistakes(["Thinking a token is always a whole word", "Thinking someone types in the embedding numbers", "Thinking the model stores a dictionary definition for each word"],
 ["Three mistakes to avoid.", "First, thinking a token is always a whole word.",
  "Second, thinking someone types in the embedding numbers. They are learned.",
  "Third, thinking the model stores a dictionary definition for each word. It stores only a position, and that position captures how the word is used."])
practice("About how many tokens is a 1,500-word essay?\n(Use: 100 tokens ≈ 75 words.)",
 "1,500 ÷ 75 = 20.   20 × 100 = about 2,000 tokens.",
 ["Your turn.", "About how many tokens is an essay of one thousand five hundred words? Use the rule: one hundred tokens is about seventy-five words.", "Pause and work it out.",
  "One thousand five hundred divided by seventy-five is twenty.", "Twenty times one hundred is two thousand tokens."], a_at=3)

# ---------------- Lesson 3
section(3, "Predicting the Next Word", "the one idea behind every language model",
 ["Lesson 3. Predicting the next word.", "A language model has one job. Given some text, it estimates what comes next."], "Lesson 3: Predicting the next word")
add("table", ["You already do this. Finish the sentence: the cat sat on the...",
 "Most people say mat. Some might say sofa, or floor. Nobody says democracy.",
 "A language model does the same, with numbers. It gives every possible next token a probability, as you learned in Unit 3.",
 "Mat might get forty percent, sofa fifteen, floor twelve, and so on, down to almost zero for democracy.",
 "That list of probabilities is the entire output of a language model."],
 ch="A probability for every next word", head="'The cat sat on the ...'", cols=["Next word", "Probability"], widths=[5.0, 4.0], last_hl=False,
 rows=[["mat", "40%"], ["sofa", "15%"], ["floor", "12%"], ["... thousands of others ...", "33% in total"], ["democracy", "almost 0%"]])
add("flow", ["How does predicting one word produce a whole paragraph? With a loop.",
 "The model reads the text so far.",
 "It produces a probability for every possible next token.",
 "One token is chosen, usually one of the likely ones.",
 "That token is added to the text. And the loop starts again, with the longer text.",
 "A chatbot's long answer is written this way, one token at a time."],
 ch="The generation loop", head="Writing text: one token at a time", steps=["Read the\ntext so far", "Probability for\nevery next token", "Choose\none token", "Add it to\nthe text"], note="Repeat until the answer is finished")
add("bullets", ["How is the token chosen? A setting called temperature controls how adventurous the choice is.",
 "At a low temperature, the model almost always picks the most likely token. The writing is focused and predictable. Ask twice, and you get nearly the same answer.",
 "At a high temperature, less likely tokens get chosen more often. The writing is more varied and creative, and more likely to wander off.",
 "This is why the same question can give different answers each time you ask."],
 ch="Temperature", head="Temperature: how adventurous is the choice?",
 items=["Low temperature: nearly always the most likely token", "Result: focused, predictable, repeatable", "High temperature: less likely tokens more often", "Result: varied and creative, but more errors"])
add("compare", ["The earliest language models were simple counting machines.",
 "They looked only at the last one or two words.",
 "They counted, in a big pile of text, which word followed most often.",
 "That is enough for autocomplete on an old phone, but it loses the thread after a few words.",
 "Modern neural language models read thousands of words of context.",
 "They use embeddings, so they understand that cat and kitten are similar.",
 "And they can keep a topic, a style and an argument going over many pages."],
 ch="Counting models and neural models", head="From counting to neural networks",
 left=dict(title="Counting models", items=["Look at the last 1 or 2 words", "Count what usually follows", "Lose the thread quickly"]),
 right=dict(title="Neural language models", items=["Read thousands of words of context", "Use embeddings for meaning", "Keep topic and style over pages"]))
worked(3, "build a tiny language model", "Training text:\nI like tea.   I like coffee.\nI like tea.   I drink tea.", "Count which word follows each word.\nThen predict the next word after 'I', and after 'like'.",
 ["Let's work through an example. We'll build the simplest language model there is, by counting. The training text is four short sentences. I like tea. I like coffee. I like tea. I drink tea.",
  "We count which word follows each word. Then we predict the word after I, and the word after like."])
add("table", ["We count, then turn the counts into probabilities.",
 "After the word I, we see like three times, and drink once. Four in total. So like is seventy-five percent, and drink is twenty-five percent.",
 "After the word like, we see tea twice, and coffee once. Three in total. So tea is sixty-seven percent, and coffee thirty-three.",
 "Now generate. Start with I. The most likely next word is like. After like, the most likely is tea.",
 "The model writes: I like tea. It has learned the most common pattern in its training text."],
 ch="Step by step", head="Step by step: count, then divide", cols=["After the word", "What follows (count)", "Probabilities"], widths=[3.2, 4.8, 4.2],
 rows=[["I", "like (3),  drink (1)", "like 75%,  drink 25%"], ["like", "tea (2),  coffee (1)", "tea 67%,  coffee 33%"], ["Generate", "I → like → tea", "'I like tea'"]])
tips(["Result: the model writes 'I like tea'", "It can only repeat patterns found in its training text", "Tip: probability = count of this word ÷ count of all words that followed"],
 ["The result: the model writes, I like tea.",
  "Notice its limit. It can only repeat patterns that were in its training text. It will never say, I like juice.",
  "The tip. The probability of a next word is the count for that word, divided by the count of all the words that followed."])
mistakes(["Thinking the model looks up a stored answer", "Thinking it plans the whole reply before it starts", "Reading 'most likely next word' as 'true'"],
 ["Three mistakes to avoid.", "First, thinking the model looks up a stored answer. It builds every reply token by token.",
  "Second, thinking it writes out the whole reply in advance. Each token is chosen only when its turn comes.",
  "Third, reading most likely as true. The model produces what is probable given its training text, and that is not always what is correct."])
practice("After the word 'good', a training text has:\nmorning (6 times), idea (3 times), luck (1 time). What is P(morning)?",
 "6 + 3 + 1 = 10 in total.   P(morning) = 6 ÷ 10 = 60%.",
 ["Your turn.", "After the word good, a training text has morning six times, idea three times, and luck once. What is the probability of morning?", "Pause and work it out.",
  "There are ten in total.", "Six out of ten is sixty percent."], a_at=3)

# ---------------- Lesson 4
section(4, "Transformers and Attention", "how a model uses context",
 ["Lesson 4. Transformers and attention.", "To predict the next word well, a model must work out which earlier words matter. The breakthrough that made this possible is called attention."], "Lesson 4: Transformers and attention")
add("bullets", ["Think again about this sentence. The animal did not cross the street because it was too tired.",
 "To understand it, you connect the word it to the word animal, eight words earlier.",
 "Older networks read one word at a time, and their memory of early words faded. Long sentences defeated them.",
 "In two thousand and seventeen, researchers at Google published a new design, in a paper called Attention Is All You Need.",
 "They named the design the transformer. Today, nearly every large language model is a transformer."],
 ch="The problem of long-range context", head="The problem: connecting distant words",
 items=["'The animal did not cross the street because it was too tired'", "'it' must be linked to 'animal', eight words back", "Older networks forgot early words", "2017: the transformer, from 'Attention Is All You Need'"])
ATT = dict(nodes={"it": [0, -1.6], "an": [-4.4, 1.3], "st": [0, 1.6], "ti": [4.4, 1.3]},
           edges=[["it", "an", "0.6"], ["it", "st", "0.2"], ["it", "ti", "0.2"]], labels={"it": "it", "an": "animal", "st": "street", "ti": "tired"}, nsc=1.5)
add("graph", ["Here is the idea of attention. Take the word it.",
 "The model asks: which other words in this sentence help me understand this one?",
 "It gives every other word a weight. The weights add up to one, like a budget of attention to spend.",
 "Here, animal gets zero point six. Street and tired get zero point two each.",
 "Then the model blends in the meanings of those words, in those proportions. After attention, the embedding of it carries mostly the meaning of animal."],
 ch="How attention works", head="Attention: which words matter for 'it'?", **ATT,
 steps=[{"hl": ["it"], "note": "Focus on one word: 'it'"}, {"note": "Which other words help to understand it?"}, {"edges": [["it", "an"], ["it", "st"], ["it", "ti"]], "ecol": "#94a3b8", "note": "Every word gets a weight; the weights add up to 1"},
        {"done": ["an"], "edges": [["it", "an"]], "note": "'animal' gets 0.6: the largest share"}, {"done": ["it"], "note": "Now 'it' carries mostly the meaning of 'animal'"}])
add("bullets", ["A transformer does this for every word at once, and it does it many times.",
 "Every token looks at every other token, all in parallel. That makes transformers fast to train on modern chips.",
 "There are many attention units, called heads, working side by side. One might track who did what. Another might track grammar.",
 "And the whole thing is stacked in layers, dozens deep, as in Unit 5. Each layer refines the meaning a little more.",
 "By the top layer, every token's embedding has been enriched by its whole context."],
 ch="Inside a transformer", head="Inside a transformer",
 items=["Every token looks at every other token, in parallel", "Many attention heads track different relationships", "Dozens of layers, each refining the meaning", "At the top: every token understands its context"])
add("bullets", ["Attention also solves the bank problem from Lesson 1.",
 "In, she sat on the bank of the river, the word bank attends strongly to river. Its embedding moves towards the meaning riverside.",
 "In, he paid the money into the bank, the word bank attends to money and paid. Its embedding moves towards the meaning financial.",
 "The same word ends up with a different embedding in each sentence.",
 "Context decides meaning, and attention is the mechanism that brings the context in."],
 ch="Attention resolves ambiguity", head="The same word, two meanings",
 items=["'She sat on the bank of the river': bank looks at 'river'", "'He paid the money into the bank': bank looks at 'money'", "One word, two different embeddings", "Attention brings the context in"])
worked(4, "read the attention weights", "'The chef tasted the soup and said it needed salt.'", "For the word 'it', the model's attention weights are:\nchef 0.15     tasted 0.05     soup 0.70     salt 0.10",
 ["Let's work through an example. The sentence is: the chef tasted the soup, and said it needed salt.",
  "For the word it, the model's attention weights are: chef zero point one five, tasted zero point zero five, soup zero point seven, and salt zero point one."])
add("table", ["We check the weights, and then read what they tell us.",
 "First, do they add up to one? Zero point one five, plus zero point zero five, plus zero point seven, plus zero point one. Yes, exactly one.",
 "Second, which word gets the most attention? Soup, with zero point seven.",
 "So the model has decided that it refers to the soup, not to the chef.",
 "That is the correct reading. The soup needed salt."],
 ch="Step by step", head="Step by step: check the weights, find the largest", cols=["Word", "Attention weight", "Reading"], widths=[3.4, 3.8, 5.0],
 rows=[["chef", "0.15", ""], ["tasted", "0.05", ""], ["soup", "0.70", "largest: 'it' means the soup"], ["salt", "0.10", ""], ["Total", "1.00", "the weights always add up to 1"]])
tips(["Result: 'it' refers to 'soup' (weight 0.70)", "Tip: attention weights always add up to 1", "Tip: a high weight means 'this word matters for understanding that one'"],
 ["The result: it refers to the soup, with a weight of zero point seven.",
  "A tip. Attention weights always add up to one.",
  "Another tip. A high weight means: this word matters for understanding that one."])
mistakes(["Thinking attention means the model is 'concentrating' like a person", "Thinking the weights are written by programmers", "Thinking a transformer reads strictly one word at a time"],
 ["Three mistakes to avoid.", "First, thinking attention means the model concentrates like a person. It is a calculation of weights.",
  "Second, thinking the weights are written by programmers. They are computed by the network, using what it learned in training.",
  "Third, thinking a transformer reads strictly one word at a time. It looks at all the tokens together."])
practice("'The ball broke the window because it was fragile.'\nShould 'it' attend more to 'ball' or to 'window'? Why?",
 "'window': fragile things break, so 'it' is the window.",
 ["Your turn.", "The ball broke the window because it was fragile. Should the word it attend more to ball, or to window? And why?", "Pause and think.",
  "To window.", "Fragile things are the ones that break. So it means the window. A well-trained model has learned that pattern from millions of sentences."], a_at=3)

# ---------------- Lesson 5
section(5, "Large Language Models", "how they are trained, and where they fail",
 ["Lesson 5. Large language models.", "A large language model, or L L M, is a very big transformer, trained on a very large amount of text to predict the next token."], "Lesson 5: Large language models")
add("table", ["What does large mean? Three things are large.",
 "The training text. It runs to hundreds of billions of words: books, articles, websites and computer code. A person reading non-stop would need tens of thousands of years.",
 "The model itself. It has billions of parameters, sometimes hundreds of billions. In Unit 5, our network had seven.",
 "And the computing power. Training takes thousands of specialised chips, running for weeks or months."],
 ch="What 'large' means", head="What makes it 'large'?", cols=["What", "How large"], widths=[3.6, 8.6], last_hl=False,
 rows=[["Training text", "Hundreds of billions of words: books, articles, websites, code"], ["Parameters", "Billions, up to hundreds of billions"], ["Computing power", "Thousands of chips running for weeks or months"]])
add("flow", ["An L L M is built in stages.",
 "First, pretraining. The model reads the huge pile of text, and practises predicting the next token, trillions of times. The text itself supplies the answers, so no labels are needed. This is the self-supervised learning from Unit 4.",
 "Second, fine-tuning. The model is trained further on examples of good conversations, so that it behaves as a helpful assistant.",
 "Third, human feedback. People rate its answers, and it is adjusted towards the ones they prefer.",
 "Only then is it released for people to use."],
 ch="How an LLM is trained", head="How an LLM is built", steps=["Pretraining\npredict the next\ntoken on huge text", "Fine-tuning\nexamples of good\nconversations", "Human feedback\nratings of\nits answers", "Release"], wrap=17)
add("bullets", ["Something surprising happens during pretraining.",
 "To predict the next word well, across all kinds of text, the model has to pick up a great deal along the way.",
 "Grammar, because ungrammatical words are unlikely.",
 "Facts, because Paris is the likely word after the capital of France is.",
 "Even some reasoning, because the next line of a worked maths solution depends on the lines before it.",
 "Nobody taught it these things one by one. They came from one simple goal, repeated at an enormous scale."],
 ch="What pretraining teaches", head="One simple goal, many abilities",
 items=["Goal: predict the next token, on all kinds of text", "Grammar: ungrammatical words are unlikely", "Facts: 'Paris' follows 'the capital of France is'", "Some reasoning: each step depends on the steps before"], at=[0, 2, 3, 4])
add("bullets", ["When you use an L L M, three terms come up.",
 "The prompt is the text you give the model: your question, plus any instructions and documents.",
 "The context window is the maximum amount of text, counted in tokens, that the model can consider at one time. It includes your prompt and its own answer.",
 "Anything outside the context window does not exist for the model. It has no memory of it.",
 "And the training cut-off is the date when its training text ended. Unless it is given a search tool, it knows nothing after that date."],
 ch="Prompt, context window, cut-off", head="Three terms for using an LLM",
 items=["Prompt: the text you give the model", "Context window: the most tokens it can consider at once", "Outside the window, the text does not exist for the model", "Training cut-off: it knows nothing after that date"])
add("bullets", ["Now the most important limit. An L L M can state things that are false, fluently and confidently. This is called hallucination.",
 "Remember what the model does. It produces likely text, not checked facts.",
 "If you ask about something rare, or something that does not exist, it still produces a likely-sounding answer.",
 "It can invent a quotation, a book title, or a court case, complete with convincing details.",
 "So treat an L L M as a quick and well-read assistant, not as an authority. For anything that matters, check the answer against a reliable source."],
 ch="Hallucination", head="Hallucination: fluent, confident and wrong",
 items=["The model produces likely text, not checked facts", "Rare or non-existent topics still get an answer", "It can invent quotes, titles and references", "Check anything important against a reliable source"])
worked(5, "will it fit in the context window?", "A model has a context window of 8,000 tokens.", "You paste in a 4,500-word report and a question of 150 tokens.\nHow many tokens are left for the answer? About how many words is that?",
 ["Let's work through an example. A model has a context window of eight thousand tokens.",
  "You paste in a report of four thousand five hundred words, and a question of one hundred and fifty tokens. How many tokens are left for the answer? And about how many words is that?"])
add("table", ["We convert the words to tokens, and then subtract.",
 "The report. Four thousand five hundred words, divided by seventy-five, times one hundred. That is six thousand tokens.",
 "The question is one hundred and fifty tokens. So the prompt uses six thousand, one hundred and fifty.",
 "Left for the answer: eight thousand minus six thousand, one hundred and fifty. That is one thousand, eight hundred and fifty tokens.",
 "In words: one thousand eight hundred and fifty, times seventy-five, divided by one hundred. About one thousand four hundred words."],
 ch="Step by step", head="Step by step: convert, then subtract", cols=["Item", "Calculation", "Tokens"], widths=[3.6, 5.2, 3.4],
 rows=[["Report", "4,500 words ÷ 75 × 100", "6,000"], ["Question", "", "150"], ["Prompt in total", "6,000 + 150", "6,150"], ["Left for the answer", "8,000 − 6,150", "1,850"], ["In words", "1,850 × 75 ÷ 100", "about 1,400 words"]])
tips(["Result: 1,850 tokens left, about 1,400 words", "Tip: the window holds the prompt AND the answer", "Tip: in a long chat, the oldest messages can fall out of the window"],
 ["The result: one thousand eight hundred and fifty tokens are left, which is about one thousand four hundred words.",
  "A tip. The context window has to hold both your prompt and the model's answer.",
  "Another tip. In a very long chat, the oldest messages can fall out of the window. That is why a chatbot may forget what you said at the start."])
mistakes(["Trusting a fluent answer without checking it", "Thinking the model remembers earlier conversations by itself", "Assuming it knows about events after its training cut-off"],
 ["Three mistakes to avoid.", "First, trusting a fluent answer without checking it.",
  "Second, thinking the model remembers earlier conversations by itself. It sees only what is in its context window.",
  "Third, assuming it knows about recent events. Its knowledge stops at its training cut-off."])
practice("A model's context window is 4,000 tokens. Your prompt is 2,400 words.\nWill it fit, with room to answer?",
 "2,400 ÷ 75 × 100 = 3,200 tokens.   4,000 − 3,200 = 800 tokens left (about 600 words). It fits.",
 ["Your turn.", "A model's context window is four thousand tokens. Your prompt is two thousand four hundred words. Will it fit, with room to answer?", "Pause and work it out.",
  "Two thousand four hundred words is three thousand two hundred tokens.", "That leaves eight hundred tokens, about six hundred words, for the answer. So yes, it fits."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 6 together with one bigger example.", "We'll follow a chatbot, step by step, as it answers one short question."],
 ch="Putting Unit 6 together: how a chatbot answers", tag="Putting Unit 6 together", color="#ffd166", title="How a Chatbot Answers", sub="one question, every idea from this unit")
add("flow", ["Here is the problem. You type: what is the capital of France? A second later, the chatbot replies: the capital of France is Paris.",
 "Inside, four things happened. The text was cut into tokens.",
 "The tokens were turned into embeddings.",
 "Layers of attention worked out how the tokens relate.",
 "And the model produced a probability for every possible next token, chose one, and repeated. Let's go through them."],
 ch="The problem", head="The problem: 'What is the capital of France?'", steps=["1. Tokens", "2. Embeddings", "3. Attention", "4. Next-token\nprobabilities,\nrepeated"], note="Answer: 'The capital of France is Paris.'")
add("table", ["Step one. Tokens, from Lesson 2.",
 "The question is cut into seven tokens: what, is, the, capital, of, France, and the question mark.",
 "Each token has a number, its position in the model's vocabulary.",
 "And each number is swapped for its embedding, a long list of numbers that places the token on the map of meaning.",
 "At this point, France is close to Germany and Spain on the map, and capital is still ambiguous. It could mean a city, or money."],
 ch="Step 1: tokens and embeddings", head="Steps 1 and 2: tokens, then embeddings", cols=["Token", "What", "is", "the", "capital", "of", "France", "?"], widths=[2.6, 1.3, 1.1, 1.2, 1.7, 1.1, 1.7, 1.0], last_hl=False,
 rows=[["Position", "1", "2", "3", "4", "5", "6", "7"], ["Embedding", "[..]", "[..]", "[..]", "[..]", "[..]", "[..]", "[..]"]])
add("bullets", ["Step three. Attention, from Lesson 4.",
 "The token capital attends strongly to France. Now it clearly means a capital city, not money.",
 "The token France attends to capital. Its embedding moves towards: the thing about France we care about is its capital.",
 "The question mark and the word what tell the model that an answer is wanted.",
 "After dozens of layers, the embeddings together carry one clear idea: the user wants the capital city of France."],
 ch="Step 3: attention", head="Step 3: attention connects the tokens",
 items=["'capital' attends to 'France': a city, not money", "'France' attends to 'capital'", "'What' and '?' signal that an answer is wanted", "Result: 'the user wants the capital city of France'"])
add("table", ["Step four. Predict the next token, from Lesson 3. The model has already begun its answer with: the capital of France is.",
 "It gives a probability to every token in its vocabulary. Paris gets ninety-two percent.",
 "The token a gets three percent, as in: a city called Paris.",
 "Lyon gets one percent, and everything else shares the remaining four.",
 "Paris is chosen and added to the text. The loop runs again, and the most likely next token is a full stop. Then a special end token, and the answer is complete."],
 ch="Step 4: next-token probabilities", head="Step 4: 'The capital of France is ...'", cols=["Next token", "Probability"], widths=[5.0, 4.0], last_hl=False,
 rows=[["Paris", "92%"], ["a", "3%"], ["Lyon", "1%"], ["all other tokens", "4%"], ["Chosen", "Paris"]])
add("table", ["Step five. Now see how the same machine can go wrong, as in Lesson 5. Ask it: what is the capital of Atlantis?",
 "Atlantis is a legend. It has no capital. But the model still has to give a probability to every token.",
 "No single answer is strongly supported, so the probabilities are spread out. A well-trained model puts most weight on a reply such as: Atlantis is a legendary island.",
 "But there is still a real chance that it picks a name that merely sounds right, and then carries on describing a city that never existed.",
 "The machinery is identical in both cases. It produces likely text. Only in the first case does likely also mean true."],
 ch="Step 5: when it goes wrong", head="Step 5: 'The capital of Atlantis is ...'", cols=["Possible continuation", "Probability", "True?"], widths=[6.2, 3.0, 3.0], last_hl=False,
 rows=[["'Atlantis is a legendary island...'", "55%", "yes"], ["an invented city name", "30%", "no: a hallucination"], ["other", "15%", ""]])
add("table", ["Here are the key terms from this unit.",
 "A token is a piece of text: a word, part of a word, or punctuation.",
 "An embedding is a list of numbers that places a token on a map of meaning.",
 "A language model gives a probability to every possible next token.",
 "Attention lets each token draw meaning from the tokens that matter to it. A transformer is a network built from layers of attention.",
 "And a hallucination is a fluent, confident statement that is false."],
 ch="Key terms from Unit 6", head="Key terms from Unit 6", cols=["Term", "Meaning"], widths=[3.6, 8.6],
 rows=[["Token", "A piece of text: a word, part of a word, or punctuation"], ["Embedding", "Numbers that place a token on a map of meaning"], ["Language model", "Gives a probability to every possible next token"],
       ["Attention / transformer", "Tokens draw meaning from each other / layers of attention"], ["Context window", "The most tokens the model can consider at once"], ["Hallucination", "A fluent, confident statement that is false"]])
add("bullets", ["Here is Unit 6 in four lines.",
 "Text becomes tokens, and tokens become embeddings.",
 "A language model predicts the next token, again and again.",
 "Transformers use attention to bring in the context.",
 "Large language models learn a great deal from predicting text, but likely is not the same as true, so check what matters."],
 ch="Unit 6 in four lines", head="Unit 6 in four lines",
 items=["Text → tokens → embeddings", "A language model predicts the next token, repeatedly", "Transformers use attention to bring in context", "Likely is not the same as true: check what matters"])
practice("A model continues 'The sky is ...' with:  blue 70%,  clear 20%,  falling 10%.\nAt a very low temperature, what does it write? What changes at a high temperature?",
 "Low: almost always 'blue'.\nHigh: 'clear' and even 'falling' are chosen more often.",
 ["One last question for you.", "A model continues, the sky is, with these probabilities: blue seventy percent, clear twenty percent, falling ten percent. At a very low temperature, what does it write? And what changes at a high temperature?",
  "Pause and think.", "At a low temperature, it almost always writes blue.", "At a high temperature, clear, and even falling, are chosen more often. The writing becomes more varied, and less predictable."], a_at=3)
add("outro", ["That's Unit 6. You now know how a machine reads and writes language, one token at a time.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next up is Unit 7: generative AI."], next="Unit 7: Generative AI")

def ins(after_head, kind, say, ch, **k):
    i = next(j for j, x in enumerate(S) if x.get("head") == after_head)
    S.insert(i + 1, dict(kind=kind, say=say, ch=ch, **k))

ins("A toy map of meaning", "bullets", ["Embeddings capture more than groups. They also capture relationships.",
 "On the map, the step from man to woman points in a certain direction.",
 "The step from king to queen points in almost the same direction.",
 "So does the step from uncle to aunt. The direction itself has come to mean: the same thing, but female.",
 "Researchers found this in two thousand and thirteen, and it surprised them. Nobody had asked the model to learn it. It appeared because the words are used in matching ways."],
 "Directions carry meaning", head="Directions on the map carry meaning",
 items=["man → woman points in one direction", "king → queen points the same way", "uncle → aunt does too", "The direction means 'the same, but female'", "Nobody programmed this: it was learned from usage"])
ins("Temperature: how adventurous is the choice?", "bullets", ["Notice what the model is not doing in this loop.",
 "It is not searching the internet, unless it has been given a search tool.",
 "It is not copying sentences out of a database. Its training text is not stored inside it.",
 "What it keeps is its parameters: the weights you met in Unit 5. They hold patterns, not pages.",
 "So every answer is freshly written, token by token, from those patterns."],
 "What the model is not doing", head="What the model is not doing",
 items=["Not searching the internet (unless given a tool)", "Not copying from a stored database", "It keeps parameters, not pages", "Every answer is freshly written from learned patterns"])
ins("One simple goal, many abilities", "bullets", ["The same pretrained model can then do many different jobs, just by changing the prompt.",
 "Ask it to summarise, and it summarises. Ask it to translate, and it translates.",
 "Ask it to explain a piece of computer code, or to write some, and it does that too.",
 "Before L L Ms, each of these needed its own separately trained model.",
 "This is why they are called general-purpose models, and why they spread so quickly."],
 "One model, many tasks", head="One model, many tasks",
 items=["Summarise, translate, explain, write code", "The task is set by the prompt, not by retraining", "Before LLMs: one model per task", "Now: one general-purpose model"])
