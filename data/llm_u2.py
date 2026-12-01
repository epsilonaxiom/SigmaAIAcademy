from llm_common import COURSE, UNITS, helpers, verify
META = dict(
 slug="llm_u2", course=COURSE, unit_no=2, unit="Tokens and Tokenization", units=UNITS,
 title="Large Language Models, Unit 2: Tokens and Tokenization, Build a BPE Tokenizer in Python",
 summary="A language model never sees letters or words. It sees tokens. In this unit you learn what tokens are and build three tokenizers from scratch in plain Python. Start with a character tokenizer and a word tokenizer, and see exactly where each one fails. Then build the method that real language models use, byte-pair encoding: count neighboring pairs, merge the most common pair, and repeat, until useful pieces of words appear by themselves. Train it, use it to encode words it has never seen, decode the result back to text, and turn tokens into the ids a model reads. Finish with what tokens mean in practice: vocabulary size, context windows, and why models can stumble on spelling. Every lesson is followed by a step-by-step worked example with a trace table, tips and a practice question, and the video ends with a complete tokenizer class. Every program shown has been run, and its real output is on screen.",
 prev="Large Language Models, Unit 1: What Is a Language Model?", next="Large Language Models, Unit 3: A Neural Language Model",
 tags="tokenization, tokens, what is a token, byte pair encoding, BPE tokenizer, tokenizer from scratch, subword tokenization, LLM tokens, context window, vocabulary, encode decode, large language models, LLM course, how ChatGPT works, Python, Sigma AI Academy",
 hashtags="#LLM #Tokenization #AI",
 thumb=("LANGUAGE MODELS  ·  UNIT 2", "TOKENS", "& BPE", "build your own tokenizer"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.0); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
TEXT = ['text = ("the low tower is lower . "', '        "the new tower is newer . "', '        "the slow walker is slower . "', '        "the newest tower is the lowest .")']
SPLIT = ["def split(s):", '    return list("_" + s.replace(" ", "_"))']
PC = ["from collections import Counter", "def pair_counts(tokens):", "    pairs = zip(tokens, tokens[1:])", "    return Counter((a, b) for a, b in pairs", '                   if b[0] != "_")']
MERGE = ["def merge(tokens, pair):", "    a, b = pair", "    out, i = [], 0", "    while i < len(tokens):", "        if tokens[i:i + 2] == [a, b]:", "            out.append(a + b)", "            i += 2", "        else:", "            out.append(tokens[i])", "            i += 1", "    return out"]
TRAIN = ["def train(text, n):", "    tokens, merges = split(text), []", "    for step in range(n):", "        counts = pair_counts(tokens)", "        pair = counts.most_common(1)[0][0]", "        tokens = merge(tokens, pair)", "        merges.append(pair)", "    return merges"]
ENC = ["def encode(s, merges):", "    tokens = split(s)", "    for pair in merges:", "        tokens = merge(tokens, pair)", "    return tokens"]
DEC = ["def decode(tokens):", '    s = "".join(tokens)', '    return s.replace("_", " ")[1:]']
BPE = TEXT + SPLIT + PC + MERGE
ALL = BPE + TRAIN + ENC + DEC
CLS = ["class Tokenizer:", "    def __init__(self, text, n):", "        self.merges = train(text, n)", "        base = sorted(set(split(text)))", '        new = ["".join(p)', "               for p in self.merges]", "        self.vocab = base + new", "        self.ids = {t: i for i, t", "                    in enumerate(self.vocab)}"]
CLS2 = ["    def encode(self, s):", "        tokens = encode(s, self.merges)", "        return [self.ids[t] for t in tokens]", "    def decode(self, ids):", "        return decode([self.vocab[i]", "                       for i in ids])"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Large Language Models, Unit 2: tokens and tokenization.",
 "In Unit 1, our model worked with whole words. Real language models don't. They work with tokens: pieces of text that are often smaller than a word. In this unit, you'll see why, and you'll build the kind of tokenizer that real models use.",
 "First, why tokens?",
 "Then character and word tokenizers.",
 "The idea of byte pair encoding.",
 "Training a tokenizer.",
 "And using it: encode, decode, and ids.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 2: Tokens and Tokenization",
 topics=["1  Why tokens?", "2  Character and word tokenizers", "3  Byte-pair encoding: the idea", "4  Training a tokenizer", "5  Encode, decode and ids"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Why Tokens?", "what a language model really reads",
 ["Lesson 1. Why tokens?", "A neural network can't read letters. It can only work with numbers. So before any text reaches a language model, something has to turn it into numbers."], "Lesson 1: Why tokens?")
add("flow", ["That something is the tokenizer. Here is the path of a piece of text.",
 "Start with text.",
 "The tokenizer cuts it into tokens: small pieces of text.",
 "Each token is replaced by its id, a whole number.",
 "The model reads ids, and it writes ids. A final step turns the ids it wrote back into text."],
 ch="Text to ids", head="From text to numbers", steps=["Text", "Tokens:\npieces of text", "Ids:\nwhole numbers", "The\nmodel"], note="The model never sees letters, only ids", at=[1, 2, 3, 4, 4])
add("bullets", ["The big question is: how large should the pieces be?",
 "One choice is single characters. The vocabulary is tiny, but every sentence becomes a very long list.",
 "Another choice is whole words, as in Unit 1. The lists are short, but the vocabulary is huge, and any new word is a problem.",
 "Real models choose something in between: pieces of words. Common words stay whole. Rare words are built from smaller parts.",
 "In this unit, we'll build all three, and you'll see the trade for yourself."],
 ch="How big is a token?", head="How big should a token be?",
 items=["Characters: tiny vocabulary, long lists", "Words: short lists, huge vocabulary", "Pieces of words: the middle way", "Real models use pieces of words"])
add("table", ["Here is the trade, side by side.",
 "With characters, the vocabulary is about a hundred symbols, and nothing is ever unknown. But a sentence is a long list, and the model has to learn spelling from nothing.",
 "With words, the lists are short. But English alone has hundreds of thousands of words, and a new word, or a typing mistake, can't be represented at all.",
 "With pieces of words, a vocabulary of some tens of thousands of tokens can represent any text, with lists that are only a little longer than the list of words."],
 ch="The trade", head="The trade", cols=["Tokens are", "Vocabulary", "Length", "New words"], widths=[3.2, 3.2, 2.6, 3.2],
 rows=[["Characters", "About 100", "Very long", "No problem"], ["Words", "Hundreds of thousands", "Short", "Cannot be read"], ["Pieces of words", "Tens of thousands", "Medium", "Built from parts"]])
add("bullets", ["To give you a feel for real tokens, here is what the tokenizer of a large model typically does with English.",
 "A common word, such as the, or house, is a single token, usually together with the space in front of it.",
 "A longer or rarer word is cut into two, three or more pieces.",
 "As a rough guide, one hundred tokens of English is about seventy-five words. Other languages, and computer code, come out differently.",
 "And the vocabulary of such a tokenizer usually holds somewhere between thirty thousand and a few hundred thousand tokens."],
 ch="Real tokens", head="A feel for real tokens",
 items=["Common words: one token each", "Rare words: several pieces", "100 tokens is about 75 English words", "Vocabulary: tens of thousands of tokens"])
worked(1, "counting the pieces", "Take a small text of four sentences.\nCount its characters, its words,\nand the different ones of each.", "len, split, set",
 ["Let's work through an example. We'll take a small text of four sentences, and count its characters and its words.",
  "Then we'll count how many different ones there are of each."])
code("The text", ["Here is our text for this unit. Four sentences about towers and walkers. Notice the words: low, lower, lowest. New, newer, newest. Slow, slower. They share parts, and that will matter later.",
 "As characters, the text has one hundred and ten symbols, spaces included.",
 "But only fourteen different ones.",
 "As words, it has twenty-five items.",
 "And thirteen different ones. So the same text is a list of one hundred and ten, or a list of twenty-five, depending on what we call a token."],
 TEXT + ["print(len(text))", "print(len(set(text)))", "print(len(text.split()))", "print(len(set(text.split())))"],
 ["110", "14", "25", "13"],
 [{"hl": [0, 1, 2, 3]}, {"hl": [4], "out": 1}, {"hl": [5], "out": 2}, {"hl": [6], "out": 3}, {"hl": [7], "out": 4}], ch="The text", maxh=5.6)
add("table", ["Step by step.",
 "As characters: one hundred and ten tokens, from a vocabulary of fourteen.",
 "As words: twenty-five tokens, from a vocabulary of thirteen.",
 "In this tiny text, the two vocabularies happen to be about the same size. In real text, the word vocabulary explodes, while the character vocabulary stays where it is."],
 ch="Step by step", head="Step by step: one text, two ways", cols=["Tokens are", "Length of the text", "Vocabulary"], widths=[4.0, 4.4, 3.8],
 rows=[["Characters", "110", "14"], ["Words", "25", "13"]])
tips(["Result: 110 characters or 25 words", "Tip: models count in tokens, not words", "Tip: a tokenizer is chosen before training"],
 ["The result: the same text is one hundred and ten characters, or twenty-five words.",
  "A tip. Language models count everything in tokens, not in words: the length of your question, the length of the answer, and how much text they can look at.",
  "Another tip. The tokenizer is chosen before training, and it stays fixed. The model and its tokenizer belong together."])
mistakes(["Thinking a token is always a word", "Thinking the model sees letters", "Using one model's tokenizer with another"],
 ["Three mistakes to avoid.", "First, thinking that a token is always a word.",
  "Second, thinking that the model sees letters. It sees one number for each token.",
  "Third, using the tokenizer of one model with a different model. The ids would mean different things."])
practice("A text has 2,000 characters and 400 words.\nA tokenizer cuts it into pieces of words.\nRoughly how many tokens: 300, 500 or 2,500?",
 "About 500: a little more than the\nnumber of words, far fewer than characters.",
 ["Your turn.", "A text has two thousand characters, and four hundred words. A tokenizer cuts it into pieces of words. Roughly how many tokens will there be: three hundred, five hundred, or two thousand five hundred?", "Pause and think.",
  "About five hundred.", "Pieces of words give a little more than the number of words, and far fewer than the number of characters."], a_at=3)

# ---------------- Lesson 2
section(2, "Character and Word Tokenizers", "the two simple choices, and where they fail",
 ["Lesson 2. Character and word tokenizers.", "Let's build the two simple tokenizers. Each takes only a few lines, and each has one serious weakness."], "Lesson 2: Character and word tokenizers")
add("bullets", ["Every tokenizer has the same three parts.",
 "A vocabulary: the list of all its tokens.",
 "Encode: turn text into a list of ids, by looking up each token's position in the vocabulary.",
 "And decode: turn a list of ids back into text.",
 "A good tokenizer makes a round trip: encode, then decode, and you get back exactly the text you started with."],
 ch="Three parts", head="The three parts of a tokenizer",
 items=["Vocabulary: the list of tokens", "Encode: text to ids", "Decode: ids to text", "Round trip: decode(encode(text)) == text"])
code("A character tokenizer", ["The character tokenizer. Its vocabulary is the sorted set of characters in the text.",
 "C to i maps each character to its id.",
 "Encode the words, the tower: one id for each character, and one for the space.",
 "Nine ids, for two short words.",
 "And decoding gives the text back."],
 ["chars = sorted(set(text))", "ctoi = {c: i for i, c in enumerate(chars)}", 'ids = [ctoi[c] for c in "the tower"]', "print(ids)", 'print("".join(chars[i] for i in ids))'],
 ["[12, 4, 3, 0, 12, 9, 13, 3, 10]", "the tower"],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [2]}, {"hl": [3], "out": 1}, {"hl": [4], "out": 2}], ch="A character tokenizer", pre=TEXT)
code("The round trip", ["Let's check the round trip on the whole text.",
 "Encode every character.",
 "Decode the ids again.",
 "One hundred and ten ids, and the result is equal to the original text: True. Nothing was lost. But one hundred and ten numbers is a lot, for four short sentences."],
 ["ids = [ctoi[c] for c in text]", 'back = "".join(chars[i] for i in ids)', "print(len(ids), back == text)"],
 ["110 True"],
 [None, {"hl": [0]}, {"hl": [1]}, {"hl": [2], "out": 1}], ch="The round trip", pre=TEXT + ["chars = sorted(set(text))", "ctoi = {c: i for i, c in enumerate(chars)}"])
worked(2, "a word tokenizer, and its weakness", "Build a word tokenizer from the text.\nEncode 'the newest tower'.\nThen try a word that is not in the text.", "words, ids, and an unknown word",
 ["Let's work through an example. We'll build a word tokenizer from the text, and encode the words, the newest tower.",
  "Then we'll try a word that is not in the text."])
code("A word tokenizer", ["The word tokenizer is the one from Unit 1. Its vocabulary is the sorted set of words.",
 "W to i maps each word to its id.",
 "Encode, the newest tower: three words, so three ids. Short, and tidy.",
 "Now the word, slowest. Our text has slow, and slower, and it has newest and lowest. But it never has slowest.",
 "So the lookup fails. The word tokenizer has no way at all to write this word, even though every part of it is familiar."],
 ["words = sorted(set(text.split()))", "wtoi = {w: i for i, w in enumerate(words)}", 's = "the newest tower"', "print([wtoi[w] for w in s.split()])", "try:", '    print(wtoi["slowest"])', "except KeyError as err:", '    print("unknown word:", err)'],
 ["[10, 7, 11]", "unknown word: 'slowest'"],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [2, 3], "out": 1}, {"hl": [4, 5, 6, 7]}, {"hl": [4, 5, 6, 7], "out": 2}], ch="A word tokenizer", pre=TEXT, maxh=5.6)
add("bullets", ["What can a word tokenizer do with a word it doesn't know?",
 "The usual answer is a special token, often written U N K, for unknown. Every unknown word is replaced by it.",
 "But then the information is gone. Slowest, and elephant, and a misspelled name, all become the same token.",
 "And the model can never write a word outside its list.",
 "The character tokenizer doesn't have this problem. It can spell anything. So we want the short lists of words, and the open vocabulary of characters, at the same time."],
 ch="Unknown words", head="The unknown-word problem",
 items=["Unknown words become one token: UNK", "The information is lost", "The model can never write a new word", "We want: short lists and no unknowns"])
add("table", ["Step by step, for the two tokenizers.",
 "The tower, as characters: nine ids. As words: two.",
 "The word slowest, as characters: no problem, seven ids. As words: it can't be done.",
 "Each tokenizer is good where the other is weak."],
 ch="Step by step", head="Step by step: two tokenizers", cols=["Text", "Characters", "Words"], widths=[4.0, 4.0, 4.2],
 rows=[["the tower", "9 ids", "2 ids"], ["slowest", "7 ids", "Unknown word"]])
tips(["Result: both work, each has a weakness", "Tip: test a tokenizer on new words", "Tip: check the round trip"],
 ["The result: both tokenizers work, and each has a weakness.",
  "A tip. Always test a tokenizer on words that were not in its training text.",
  "Another tip. Check the round trip: decoding the encoded text should return it unchanged."])
mistakes(["Building the vocabulary from the test text", "Ignoring spaces and punctuation", "Treating UNK as harmless"],
 ["Three mistakes to avoid.", "First, building the vocabulary from the text you'll test on. Then you never see the unknown-word problem until real use.",
  "Second, ignoring spaces and punctuation. They carry meaning, and the model has to produce them.",
  "Third, treating the unknown token as harmless. Each one is a hole in what the model can read."])
practice("A character tokenizer is trained on\nEnglish text. Can it encode a name\nit has never seen, like 'Zorvath'?",
 "Yes, if it has seen each letter:\nit spells the name one character at a time.",
 ["Your turn.", "A character tokenizer is trained on English text. Can it encode a name that it has never seen, like Zorvath?", "Pause and think.",
  "Yes, as long as it has seen each letter.", "It spells the name, one character at a time. That is the strength of small tokens."], a_at=3)

# ---------------- Lesson 3
section(3, "Byte-Pair Encoding: The Idea", "let the text decide what the pieces are",
 ["Lesson 3. Byte pair encoding: the idea.", "We want pieces that are bigger than characters, and smaller than rare words. But which pieces? The neat answer is to let the text itself decide."], "Lesson 3: Byte-pair encoding: the idea")
add("bullets", ["The method is called byte pair encoding, or B P E. Tokenizers of this family are used by many large language models.",
 "Start with single characters as the tokens.",
 "Count every pair of neighboring tokens. Find the most common pair.",
 "Merge that pair into one new token, everywhere it appears.",
 "And repeat. Each round adds one token to the vocabulary. Frequent pairs of letters grow into frequent pieces, and frequent pieces grow into whole common words."],
 ch="The idea", head="Byte-pair encoding (BPE)",
 items=["Start with single characters", "Find the most common neighboring pair", "Merge it into one new token", "Repeat: one new token per round"])
add("flow", ["Here is one round, as a picture.",
 "The tokens so far.",
 "Count the pairs of neighbors.",
 "Take the most common pair.",
 "Merge it everywhere. Then go around again, with the new tokens."],
 ch="One round", head="One round of BPE", steps=["Tokens\nso far", "Count\nthe pairs", "Most common\npair", "Merge it\neverywhere"], note="Each round adds one token to the vocabulary", at=[1, 2, 3, 4, 4])
add("bullets", ["Where does the name come from? Byte pair encoding was invented in the nineteen nineties, as a way to compress files.",
 "A byte is the basic unit of a computer file. The method replaced the most common pair of bytes with a new, unused byte, again and again, and the file became shorter.",
 "Years later, researchers who worked on machine translation saw that the same trick solves the unknown-word problem.",
 "So a compression method became the standard way to cut up text for language models. A tokenizer is, in a sense, a compressor: it writes text with as few symbols as it can."],
 ch="Where the name comes from", head="Where the name comes from",
 items=["Invented for compressing files", "Replace the most common pair of bytes", "Later: reused for machine translation", "A tokenizer is a kind of compressor"])
code("Start from characters", ["The function split turns a text into a list of single characters.",
 "There is one detail. Every space is replaced by an underscore, and one more underscore is added at the front. So each word begins with an underscore. It marks the start of a word, and it lets us put the spaces back later.",
 "Our text becomes one hundred and eleven tokens.",
 "The first nine are: underscore, t, h, e, underscore, l, o, w, underscore."],
 SPLIT + ["tokens = split(text)", "print(len(tokens))", "print(tokens[:9])"],
 ["111", "['_', 't', 'h', 'e', '_', 'l', 'o', 'w', '_']"],
 [{"hl": [0, 1]}, {"hl": [1]}, {"hl": [2, 3], "out": 1}, {"hl": [4], "out": 2}], ch="Start from characters", pre=TEXT)
worked(3, "one round by hand", "Count the neighboring pairs in the text.\nFind the most common one, merge it,\nand see how the list of tokens changes.", "pair_counts, then merge",
 ["Let's work through an example. We'll count the neighboring pairs in the text, and find the most common one.",
  "Then we'll merge it, and see how the list of tokens changes."])
code("Count the pairs", ["The function pair counts zips the tokens with the same list, moved along by one, just like the pairs in Unit 1.",
 "A Counter counts each pair. There is one condition: we skip a pair if its second token begins with an underscore. That keeps a merge from joining the end of one word to the start of the next. Tokens stay inside words.",
 "The three most common pairs. Underscore then t: eight times. O then w: eight times. W then e: eight times.",
 "Those make sense. Our text is full of words that start with t, and of words like tower, lower and newer, which contain o w, or w e. When there is a tie, we take the pair that was seen first."],
 PC + ["counts = pair_counts(split(text))", "for pair, n in counts.most_common(3):", "    print(pair, n)"],
 ["('_', 't') 8", "('o', 'w') 8", "('w', 'e') 8"],
 [{"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6, 7], "out": 3}, {"hl": [5, 6, 7], "out": 3}], ch="Count the pairs", pre=TEXT + SPLIT, maxh=5.6)
code("Merge a pair", ["The function merge walks through the tokens.",
 "Wherever it finds the two tokens of the pair side by side, it adds them to the output as one joined token, and jumps ahead by two.",
 "Otherwise, it copies the token, and moves ahead by one.",
 "Merge the top pair, underscore and t. The list shrinks from one hundred and eleven tokens to one hundred and three.",
 "And the first tokens are now: underscore t, as a single token, then h, e, and so on. That was one round of byte pair encoding."],
 MERGE + ['tokens = merge(split(text), ("_", "t"))', "print(len(tokens))", "print(tokens[:6])"],
 ["103", "['_t', 'h', 'e', '_', 'l', 'o']"],
 [{"hl": [0, 1, 2, 3]}, {"hl": [4, 5, 6]}, {"hl": [7, 8, 9, 10]}, {"hl": [11, 12], "out": 1}, {"hl": [13], "out": 2}], ch="Merge a pair", pre=TEXT + SPLIT + PC, maxh=6.3, y=-0.65)
add("table", ["Step by step.",
 "We started with one hundred and eleven single characters, and a vocabulary of fourteen.",
 "The most common pair was underscore and t, eight times.",
 "After the merge, there are one hundred and three tokens.",
 "And the vocabulary has fifteen entries: the fourteen characters, and one new token."],
 ch="Step by step", head="Step by step: one round", cols=["", "Before", "After"], widths=[4.6, 3.8, 3.8],
 rows=[["Tokens in the text", "111", "103"], ["Vocabulary", "14", "15"], ["Merged pair", "_ and t (8 times)", "_t"]])
tips(["Result: one merge, 8 fewer tokens", "Tip: the marker keeps words apart", "Tip: frequent pairs are merged first"],
 ["The result: one merge, and eight fewer tokens.",
  "A tip. The underscore marker keeps words apart, and makes decoding possible.",
  "Another tip. The most frequent pairs are merged first, so the most useful pieces appear early."])
mistakes(["Merging across word boundaries", "Forgetting to jump two places", "Recounting pairs only once"],
 ["Three mistakes to avoid.", "First, merging across word boundaries. You would get strange tokens that glue two words together.",
  "Second, forgetting to jump ahead by two after a merge. The second token would be used twice.",
  "Third, counting the pairs only once at the start. After every merge, the pairs have changed, so they must be counted again."])
practice("The tokens are: a b a b c a b.\nWhich pair is merged first,\nand how many tokens are left?",
 "The pair (a, b): it appears 3 times.\nab ab c ab: 4 tokens.",
 ["Your turn.", "The tokens are: a, b, a, b, c, a, b. Which pair is merged first, and how many tokens are left?", "Pause and think.",
  "The pair a, b. It appears three times.", "After the merge, the list is: a b, a b, c, a b. Four tokens."], a_at=3)

# ---------------- Lesson 4
section(4, "Training a Tokenizer", "repeat the round, and keep the list of merges",
 ["Lesson 4. Training a tokenizer.", "One round is the whole idea. Training a tokenizer just means repeating that round, and writing down each merge in order."], "Lesson 4: Training a tokenizer")
add("bullets", ["Notice the word, training. A tokenizer learns from text, but there is no neural network here, and no gradient. It is counting, like the bigram model.",
 "What does it learn? A list of merges, in order. That list is the tokenizer.",
 "How many merges? That is your choice. It sets the size of the vocabulary: the number of characters, plus the number of merges.",
 "Few merges give small pieces, close to characters. Many merges give large pieces, close to whole words. Real tokenizers do tens of thousands of merges, on a huge amount of text."],
 ch="What training means", head="What does a tokenizer learn?",
 items=["Training here means counting", "It learns an ordered list of merges", "Vocabulary = characters + merges", "Few merges: small pieces. Many: large"])
code("train", ["Here is the training function.",
 "Start with the characters, and an empty list of merges.",
 "N times: count the pairs.",
 "Take the most common pair.",
 "Merge it in the tokens, and add it to the list.",
 "Return the list of merges. Eight lines, and that is a complete tokenizer trainer."],
 TRAIN, [],
 [None, {"hl": [1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [5, 6]}, {"hl": [7]}], ch="train", pre=BPE, maxh=5.6)
worked(4, "twenty-four merges", "Train on our text with 24 merges.\nLook at the merges in order, and at\nthe text when training is finished.", "train(text, 24)",
 ["Let's work through an example. We'll train on our text, with twenty-four merges.",
  "We'll look at the merges in order, and at what the text looks like when training is finished."])
code("The first merges", ["Train with twenty-four merges. To read them easily, join the two halves of each pair.",
 "The first six. Underscore t. O w. E r. Then underscore t h, and underscore t h e: the word the, built in three steps. And then l o w.",
 "The next six. Underscore i, and underscore i s: the word is. The full stop. Then underscore low: the word low. And then underscore tow, and underscore tower.",
 "Common words come out whole, because their letters were merged again and again. And notice that the pair w, e, was never merged, although it was near the top of the first count. Once o and w were joined, that pair no longer existed. This is why the pairs are counted again in every round."],
 ["merges = train(text, 24)", 'new = ["".join(p) for p in merges]', "print(new[:6])", "print(new[6:12])"],
 ["['_t', 'ow', 'er', '_th', '_the', 'low']", "['_i', '_is', '_.', '_low', '_tow', '_tower']"],
 [{"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [3], "out": 2}], ch="The first merges", pre=BPE + TRAIN)
code("The later merges", ["Now the last twelve merges.",
 "Underscore n, underscore n e, underscore new: the word new. Then underscore s, and underscore slow. And then e s.",
 "And here is the best one: e s t. That is the ending of newest and lowest. Nobody told the tokenizer about word endings. It found one, by counting.",
 "Then lower and newer become whole words, and the last three merges begin to build the word walker. The pieces that byte pair encoding finds are often the meaningful parts of words, like e r and e s t."],
 ["print(new[12:18])", "print(new[18:21])", "print(new[21:])"],
 ["['_n', '_ne', '_new', '_s', '_slow', 'es']", "['est', '_lower', '_newer']", "['_w', '_wa', '_wal']"],
 [None, {"hl": [0], "out": 1}, {"hl": [1], "out": 2}, {"hl": [2], "out": 3}], ch="The later merges", pre=BPE + TRAIN + ["merges = train(text, 24)", 'new = ["".join(p) for p in merges]'])
code("The text, as tokens", ["Let's see the training text after all twenty-four merges. Encode is the function for that, and we'll look at it closely in the next lesson.",
 "The text is now thirty tokens. It began as one hundred and eleven characters, and as words it would be twenty-five.",
 "The first five tokens: the, low, tower, is, lower. Each one is a whole word, with its leading marker.",
 "And part of the last sentence: the, new, e s t, tower. The word newest is two tokens: new, and e s t."],
 ["tokens = encode(text, merges)", "print(len(tokens))", "print(tokens[:5])", "print(tokens[21:25])"],
 ["30", "['_the', '_low', '_tower', '_is', '_lower']", "['_the', '_new', 'est', '_tower']"],
 [{"hl": [0]}, {"hl": [1], "out": 1}, {"hl": [2], "out": 2}, {"hl": [3], "out": 3}], ch="The text, as tokens", pre=ALL + ["merges = train(text, 24)"])
code("More merges, shorter text", ["How does the number of merges change the length of the text? Let's train three tokenizers, with eight, sixteen and twenty-four merges, and encode the text with each.",
 "With eight merges, the text is sixty-five tokens.",
 "With sixteen, forty-one.",
 "With twenty-four, thirty. Each merge removes a few tokens from the text, and the early merges remove the most, because the most frequent pairs go first."],
 ["for n in (8, 16, 24):", "    tokens = encode(text, train(text, n))", "    print(n, len(tokens))"],
 ["8 65", "16 41", "24 30"],
 [None, {"hl": [0, 1, 2], "out": 1}, {"hl": [0, 1, 2], "out": 2}, {"hl": [0, 1, 2], "out": 3}], ch="More merges, shorter text", pre=ALL)
add("table", ["Step by step.",
 "With no merges: one hundred and eleven tokens, and a vocabulary of fourteen.",
 "After eight merges: sixty-five tokens.",
 "After sixteen: forty-one.",
 "After twenty-four: thirty tokens, and a vocabulary of thirty-eight. Every merge makes the text shorter, and the vocabulary one larger. That is the trade from lesson 1, and now you control it with one number."],
 ch="Step by step", head="Step by step: merges and length", cols=["Merges", "Tokens in the text", "Vocabulary"], widths=[3.4, 4.8, 4.0],
 rows=[["0", "111", "14"], ["8", "65", "22"], ["16", "41", "30"], ["24", "30", "38"]])
tips(["Result: 24 merges, 30 tokens, vocabulary 38", "Tip: the order of the merges matters", "Tip: train on text like your real text"],
 ["The result: twenty-four merges, a text of thirty tokens, and a vocabulary of thirty-eight.",
  "A tip. The order of the merges matters. Keep the list exactly as it was learned.",
  "Another tip. Train the tokenizer on text that looks like the text you'll really use. A tokenizer trained on English will cut computer code into poor pieces."])
mistakes(["Expecting tokens to be dictionary words", "Changing the merges after training a model", "Using too few merges for real text"],
 ["Three mistakes to avoid.", "First, expecting every token to be a dictionary word, or a tidy syllable. Tokens are whatever was frequent.",
  "Second, changing the merges after a model has been trained with them. The model's ids would no longer mean the same thing.",
  "Third, using too few merges for real text. The lists become long, and the model has to work harder."])
practice("A BPE tokenizer starts with 100 characters\nand is trained with 900 merges.\nHow large is its vocabulary?",
 "1,000 tokens: 100 characters\nplus one new token per merge.",
 ["Your turn.", "A B P E tokenizer starts with one hundred characters, and is trained with nine hundred merges. How large is its vocabulary?", "Pause and think.",
  "One thousand tokens.", "The one hundred characters, plus one new token for each merge."], a_at=3)

# ---------------- Lesson 5
section(5, "Encode, Decode and Ids", "use the tokenizer on new text",
 ["Lesson 5. Encode, decode, and ids.", "A trained tokenizer is a list of merges. Now let's use it on text that it has never seen."], "Lesson 5: Encode, decode and ids")
add("bullets", ["To encode new text, we replay the training.",
 "Split the text into characters.",
 "Then apply every merge, in the order in which it was learned.",
 "To decode, join the tokens together, and turn the underscores back into spaces.",
 "And for the model, each token is replaced by its id: its position in the vocabulary."],
 ch="Using a tokenizer", head="Using a trained tokenizer",
 items=["Encode: split into characters", "Apply every merge, in order", "Decode: join, then restore the spaces", "Ids: positions in the vocabulary"])
code("encode and decode", ["Encode splits the text into characters.",
 "Then, for each learned pair, in order, it merges that pair.",
 "Decode joins the tokens into one string.",
 "It turns each underscore back into a space, and drops the first one, the space that we added at the front."],
 ENC + DEC, [],
 [{"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7]}], ch="encode and decode", pre=BPE + TRAIN, maxh=5.6)
worked(5, "a word it has never seen", "Encode 'the slowest walker' with the\ntrained tokenizer. Decode it again,\nand turn the tokens into ids.", "encode, decode, ids",
 ["Let's work through an example. We'll encode the words, the slowest walker, with our trained tokenizer. Remember that slowest is not in the training text.",
  "Then we'll decode it again, and turn the tokens into ids."])
code("Encode new text", ["Encode, the slowest walker.",
 "Six tokens. The. Slow. E s t. And then walker, in three pieces: w a l, k, and e r.",
 "Look at slowest. The word tokenizer failed on it. This tokenizer builds it from two pieces it knows: slow, and the ending e s t. No unknown token is needed.",
 "And decode returns exactly the text we started with. The round trip works."],
 ['tokens = encode("the slowest walker", merges)', "print(tokens)", "print(decode(tokens))"],
 ["['_the', '_slow', 'est', '_wal', 'k', 'er']", "the slowest walker"],
 [{"hl": [0]}, {"hl": [1], "out": 1}, {"hl": [1], "out": 1}, {"hl": [2], "out": 2}], ch="Encode new text", pre=ALL + ["merges = train(text, 24)"])
code("From tokens to ids", ["The vocabulary is the fourteen characters, followed by the twenty-four merged tokens, in the order they were learned.",
 "Thirty-eight tokens in all.",
 "The ids of our six tokens are their positions in that list.",
 "And this list of numbers is what the language model receives. Not letters, and not words: six whole numbers."],
 ["base = sorted(set(split(text)))", 'vocab = base + ["".join(p) for p in merges]', "print(len(vocab))", "ids = [vocab.index(t) for t in tokens]", "print(ids)"],
 ["38", "[18, 30, 32, 37, 6, 16]"],
 [{"hl": [0, 1]}, {"hl": [2], "out": 1}, {"hl": [3, 4], "out": 2}, {"hl": [3, 4], "out": 2}], ch="From tokens to ids", pre=ALL + ["merges = train(text, 24)", 'tokens = encode("the slowest walker", merges)'])
code("Fewer merges, smaller pieces", ["What if we had stopped training earlier? A slice of the list of merges is a smaller tokenizer.",
 "With only the first eight merges, the word slowest is six tokens: an underscore, s, low, e, s, and t. Small pieces, close to single letters.",
 "With all twenty-four, it is two tokens: slow, and e s t.",
 "So the same word can be many tokens, or few. It depends on how far the tokenizer was trained, and on how often its parts appeared in the training text."],
 ['print(encode("slowest", merges[:8]))', 'print(encode("slowest", merges))'],
 ["['_', 's', 'low', 'e', 's', 't']", "['_slow', 'est']"],
 [None, {"hl": [0], "out": 1}, {"hl": [1], "out": 2}, {"hl": [1], "out": 2}], ch="Fewer merges, smaller pieces", pre=ALL + ["merges = train(text, 24)"])
add("bullets", ["Now that you know what tokens are, some facts about large language models make sense.",
 "Their limits are measured in tokens. The context window, which is how much text the model can look at, is a number of tokens. So is the length of an answer.",
 "A common word is usually one token. A rare word, or a long number, is cut into several.",
 "And here is a famous weakness. Ask a model how many times a letter appears in a word, and it may get it wrong. You can see why: it never sees the letters. It sees an id for a piece like slow, and an id for a piece like e s t.",
 "Real tokenizers also add a few special tokens. One of them marks the end of a text, and that is how a model knows when to stop writing."],
 ch="Tokens in practice", head="Tokens in practice",
 items=["Context windows are counted in tokens", "Common words: one token. Rare: several", "The model sees ids, not letters", "Special tokens: for example, end of text"])
add("table", ["Step by step, for the words, the slowest walker.",
 "As characters: eighteen tokens.",
 "As words: it can't be encoded, because slowest is unknown.",
 "With byte pair encoding: six tokens, and nothing unknown. Short lists, and an open vocabulary. That was the goal."],
 ch="Step by step", head="Step by step: 'the slowest walker'", cols=["Tokenizer", "Tokens", "Result"], widths=[3.8, 2.6, 5.8],
 rows=[["Characters", "18", "Works, but long"], ["Words", "-", "Fails: unknown word"], ["BPE, 24 merges", "6", "the  slow  est  wal  k  er"]])
tips(["Result: 6 tokens, nothing unknown", "Tip: count tokens, not words, for limits", "Tip: look at the tokens when a model slips"],
 ["The result: six tokens, and nothing unknown.",
  "A tip. When a limit is given for a model, count tokens, not words.",
  "Another tip. When a model makes an odd mistake with spelling or with numbers, look at how the text was cut into tokens. The reason is often there."])
mistakes(["Applying merges in the wrong order", "Losing the spaces when decoding", "Assuming one word is one token"],
 ["Three mistakes to avoid.", "First, applying the merges in the wrong order. You would get different tokens from the ones the model was trained on.",
  "Second, losing the spaces when you decode.",
  "Third, assuming that one word is one token, when you estimate how long a text is for a model."])
practice("With our tokenizer, 'the' is one token.\n'walker' is three: wal, k, er.\nWhy the difference?",
 "'the' appears 5 times in the training text,\nso it was merged. 'walker' appears once.",
 ["Your turn.", "With our tokenizer, the word, the, is one token. The word, walker, is three. Why the difference?", "Pause and think.",
  "The word, the, appears five times in the training text, so its letters were merged early.", "Walker appears only once. Frequent words become single tokens, and rare words stay in pieces."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 2 together.", "Here is a complete tokenizer as one class: it trains, encodes to ids, and decodes back to text."],
 ch="Putting it all together: a complete tokenizer", tag="Putting it all together", color="#ffd166", title="A Complete Tokenizer", sub="train, encode, decode")
add("flow", ["Here is the plan.",
 "The helper functions: split, pair counts, merge, and train.",
 "The class, which trains and builds the vocabulary.",
 "Its two methods: encode, and decode.",
 "And a test, on text with a new word."],
 ch="The plan", head="The plan", steps=["1. The\nhelpers", "2. Train and\nvocabulary", "3. Encode\nand decode", "4. Test on\nnew text"], note="Text in, ids out, and back again", at=[1, 2, 3, 4, 4])
code("The complete program, part 1: helpers", ["Part one: the helpers from lessons 3 and 4.",
 "Split: text to characters, with the word marker.",
 "Pair counts: count the neighbors, inside words.",
 "And train: find the top pair, merge it, remember it, and repeat. Merge is the function from lesson 3, unchanged."],
 SPLIT + PC + TRAIN, [],
 [None, {"hl": [0, 1]}, {"hl": [2, 3, 4, 5, 6]}, {"hl": [7, 8, 9, 10, 11, 12, 13, 14]}], ch="Part 1: helpers", pre=MERGE, maxh=6.3, y=-0.65)
code("The complete program, part 2: the class", ["Part two: the class. When a Tokenizer is created, it is trained.",
 "It learns the merges from the text.",
 "It builds the vocabulary: the characters, and then the merged tokens.",
 "And it builds the map from each token to its id."],
 CLS, [],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [3, 4, 5, 6]}, {"hl": [7, 8]}], ch="Part 2: the class", pre=ALL, maxh=5.6)
code("The complete program, part 3: encode and decode", ["Part three: the two methods.",
 "Encode cuts the text into tokens with the learned merges, and returns their ids.",
 "Decode turns ids into tokens, and the tokens into text."],
 CLS2, [],
 [None, {"hl": [0, 1, 2]}, {"hl": [3, 4, 5]}], ch="Part 3: encode and decode", pre=ALL + CLS)
code("The complete program, part 4: use it", ["Part four: use it. Create a tokenizer from our text, with twenty-four merges.",
 "Its vocabulary has thirty-eight tokens.",
 "Encode a new sentence: the slowest walker is newer.",
 "It becomes nine ids.",
 "And decode gives the sentence back, letter for letter. This list of ids is exactly what we'll feed to a neural language model in the next unit."],
 ["tok = Tokenizer(text, 24)", "print(len(tok.vocab))", 's = "the slowest walker is newer ."', "ids = tok.encode(s)", "print(ids)", "print(tok.decode(ids))"],
 ["38", "[18, 30, 32, 37, 6, 16, 21, 34, 22]", "the slowest walker is newer ."],
 [{"hl": [0]}, {"hl": [1], "out": 1}, {"hl": [2, 3]}, {"hl": [4], "out": 2}, {"hl": [5], "out": 3}], ch="Part 4: use it", pre=ALL + CLS + CLS2)
add("table", ["How does our tokenizer compare with a real one? The method is the same. The scale is not.",
 "We trained on one hundred and ten characters. Real tokenizers are trained on a very large collection of text.",
 "We made twenty-four merges. Real ones make tens of thousands.",
 "We started from the fourteen characters in our text. Real ones start from bytes, the two hundred and fifty-six values that every computer file is made of. So any text at all, in any language, with any symbol, can be encoded. Nothing is ever unknown.",
 "And they add special tokens, such as the one for the end of a text."],
 ch="Ours and a real one", head="Our tokenizer and a real one", cols=["", "Ours", "A real tokenizer"], widths=[3.4, 3.6, 5.2],
 rows=[["Training text", "110 characters", "A very large collection"], ["Merges", "24", "Tens of thousands"], ["Starts from", "14 characters", "256 byte values"], ["Unknown text", "New letters fail", "Nothing is unknown"], ["Special tokens", "None", "End of text, and others"]])
add("bullets", ["Let's collect the unit in four lines.",
 "A model reads and writes ids, and a tokenizer translates between text and ids.",
 "Characters are too small, and words are too rigid. Pieces of words are the working answer.",
 "Byte pair encoding finds the pieces by merging the most common pair, again and again.",
 "And the size of the vocabulary is a choice, which trades the length of the lists against the number of tokens to learn."],
 ch="The unit in four lines", head="The unit in four lines",
 items=["Tokenizer: text to ids, and back", "Pieces of words: the working answer", "BPE: merge the most common pair, repeat", "Vocabulary size is a choice"])
practice("You train two BPE tokenizers on the same\ntext: one with 100 merges, one with 5,000.\nWhich gives longer lists of tokens?",
 "The one with 100 merges: its pieces\nare smaller, so it needs more of them.",
 ["One last question.", "You train two B P E tokenizers on the same text: one with one hundred merges, and one with five thousand. Which one gives longer lists of tokens?", "Pause and think.",
  "The one with one hundred merges.", "Its pieces are smaller, so it needs more of them to write the same text."], a_at=3)
add("outro", ["That's Unit 2. You've built a character tokenizer, a word tokenizer, and a byte pair encoding tokenizer, and you know what a language model really reads.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next, Unit 3: a neural language model. You'll give each token an embedding, let the model look at several tokens of context, and train it to write."], next="Next: Unit 3, A Neural Language Model")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
