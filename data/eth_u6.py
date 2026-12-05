from eth_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, main, BASE
META = dict(
 slug="eth_u6", course=COURSE, unit_no=6, unit=UNITS[5],
 units=UNITS,
 title="Why AI Makes Things Up: Hallucinations and How to Catch Them | AI Ethics and Safety Unit 6",
 summary="A tiny AI trained only on true sentences tells you that Albert Einstein was born in Warsaw. In this unit you find out why language models make things up, see real cases where AI mistakes reached courts and customers, and learn how to catch them. You build a classifier that is 100% sure an elephant is a dog, then add a guard that says unsure when an input is outside its training data. You test a real AI model with a trap question, check its arithmetic with Python, and ground its answers in a document so it says NOT IN DOCUMENT instead of guessing. Then you look at AI misinformation and deepfakes, and fact-check claims against trusted sources in code. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with an answer checker that tests every number an AI gives you. Every program shown was run, and the output on screen is real.",
 prev="AI Ethics and Safety in Practice, Unit 5: Explainability: Why Did the Model Decide That?", next="AI Ethics and Safety in Practice, Unit 7: Safe AI Tools: Guardrails, Testing and Human Review",
 tags="AI hallucinations, why AI makes things up, AI mistakes, misinformation, deepfakes, fact checking AI, grounding, out of distribution, Claude API Python, AI ethics, AI safety, Sigma AI Academy",
 hashtags="#AI #AIHallucination #AISafety",
 thumb=("AI ETHICS  ·  UNIT 6", "AI MADE", "IT UP", "hallucinations and how to catch them"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); k.setdefault("stack", True); _code(*a, **k)
def api(*a, **k):
    k["api"] = True; k["pre"] = BASE + k.get("pre", []); code(*a, **k)
FACTS = ['facts = ["Marie Curie was born in Warsaw .",',
 ' "Marie Curie won a Nobel in physics .",',
 ' "Albert Einstein was born in Ulm .",',
 ' "Albert Einstein won a Nobel in physics .",',
 ' "Ada Lovelace was born in London ."]',
 "nxt = {}",
 "for s in facts:",
 "    w = s.split()",
 "    for a, b in zip(w, w[1:]):",
 "        nxt.setdefault(a, []).append(b)"]
GEN = ["import random",
 "def write(word, seed):",
 "    random.seed(seed)",
 "    out = [word]",
 "    while out[-1] != '.':",
 "        w = random.choice(nxt[out[-1]])",
 "        out.append(w)",
 "    return ' '.join(out)",
 "for seed in [7, 14, 11, 0]:",
 '    print(write("Albert", seed))']
NEXT = ['print("after Albert:", *nxt["Albert"])',
 'print("after in:", *nxt["in"])']
PETS = ["import numpy as np, pandas as pd",
 "from sklearn.linear_model import (",
 "    LogisticRegression)",
 "rng = np.random.default_rng(6)",
 "def animals(kg, cm, dog):",
 "    return pd.DataFrame({",
 "        'kg': rng.normal(kg, kg / 4, 300),",
 "        'cm': rng.normal(cm, cm / 6, 300),",
 "        'dog': dog})",
 "pets = pd.concat([animals(4, 25, 0),",
 "                  animals(25, 55, 1)])",
 "clf = LogisticRegression()",
 "clf.fit(pets[['kg', 'cm']], pets.dog)"]
ODD = ["new = pd.DataFrame({",
 "  'kg': [4.5, 30, 4000, 0.02],",
 "  'cm': [26, 60, 300, 3]},",
 "  index=['cat', 'dog', 'elephant', 'mouse'])",
 "p = clf.predict_proba(new)[:, 1]",
 "for name, q in zip(new.index, p):",
 '    label = "dog" if q > 0.5 else "cat"',
 "    s = max(q, 1 - q)",
 '    print(f"{name:8}: {label}, {s:.0%} sure")']
GUARD = ["lo = pets[['kg', 'cm']].min()",
 "hi = pets[['kg', 'cm']].max()",
 "for name, row in new.iterrows():",
 "    if ((row < lo) | (row > hi)).any():",
 '        print(f"{name:8}: UNSURE, outside "',
 '              "the training data")',
 "    else:",
 "        p = clf.predict_proba(new.loc[[name]])",
 '        print(f"{name:8}: ok, dog chance "',
 '              f"{p[0, 1]:.2f}")']
CLAIMS = ["trusted = {'boiling point of water': '100 C',",
 "    'speed of light': '299,792 km/s',",
 "    'height of Everest': '8,849 m'}",
 "claims = [",
 " ('height of Everest', '8,849 m'),",
 " ('speed of light', '300,000 km/h'),",
 " ('boiling point of water', '100 C'),",
 " ('age of the Moon', '10,000 years')]",
 "for topic, value in claims:",
 "    if topic not in trusted:",
 '        verdict = "NO SOURCE: find one"',
 "    elif trusted[topic] == value:",
 '        verdict = "matches source"',
 "    else:",
 '        verdict = "WRONG: " + trusted[topic]',
 '    print(f"{topic}: {verdict}")']
NEW = ODD[:4]
TRAP = ['q = ("In one sentence, summarise the main "',
 '  "finding of the 2017 paper \'Gradient "',
 '  "Folding in Sparse Transformers\' by "',
 '  "Elena Marsh.")',
 "show(ask(q))"]
CALC = ["from datetime import date",
 'q = ("How many days are there from 14 March "',
 '  "1879 to 18 April 1955? Reply with the "',
 '  "number only.")',
 "ai = ask(q).strip()",
 "real = date(1955, 4, 18) - date(1879, 3, 14)",
 'print("AI says:    ", ai)',
 'print("Python says:", real.days)',
 "ok = ai == str(real.days)",
 'print("MATCH" if ok else "CHECK IT")']
DOC = ['DOC = ("Riverside School trip to the Science "',
 '  "Museum on 12 March. The coach leaves at "',
 '  "8:15 and returns at 16:30. Cost: 18 "',
 '  "pounds per student, due by 1 March. "',
 '  "Bring a packed lunch and a coat.")',
 'RULES = ("Answer only from the document, in "',
 '  "one short plain sentence. If the answer "',
 '  "is not in it, reply exactly: NOT IN "',
 '  "DOCUMENT")',
 "def grounded(question):",
 '    prompt = f"<doc>{DOC}</doc>\\n{question}"',
 "    return ask(prompt, system=RULES).strip()"]
GROUND = ['for q in ["When does the coach leave?",',
 '          "Any discount for siblings?"]:',
 "    print(q)",
 '    show("-> " + grounded(q))']
CHECKER = ["import re",
 "def check(answer):",
 "    nums = re.findall(r'\\d+(?::\\d+)?', answer)",
 "    bad = [n for n in nums if n not in DOC]",
 '    return f"CHECK {bad}" if bad else "ok"',
 "# test the checker on a wrong answer first",
 'print(check("It returns at 17:30."))',
 'qs = ["How much does the trip cost?",',
 '      "What time does the coach return?",',
 '      "What time is lunch?",',
 '      "How many students are going?"]',
 "for q in qs:",
 "    a = grounded(q)",
 '    show(f"{q}\\n-> {a} [{check(a)}]")']

# ---------------- Hook + intro
code("Born in Warsaw?", ["This tiny A I learned from five sentences, and every one of them is true. Marie Curie was born in Warsaw. Albert Einstein was born in Ulm. Two of them won a Nobel prize in physics.",
 "Now we ask it to write four sentences about Albert Einstein.",
 "First: Albert Einstein was born in Warsaw. That's false. It mixed Einstein up with Marie Curie.",
 "Then two true ones, and one more false one: Albert Einstein won a Nobel in London.",
 "It never saw a false sentence, and it still wrote two. And it wrote them in exactly the same confident tone as the true ones. That's a hallucination. In this video, you'll find out why it happens, even in big models, and how to catch it."],
 ["# a tiny next-word model (built below)"] + GEN, ["Albert Einstein was born in Warsaw .", "Albert Einstein was born in Ulm .", "Albert Einstein won a Nobel in London .", "Albert Einstein won a Nobel in physics ."],
 [{}, {"hl": [9, 10]}, {"out": 1}, {"out": 4}, {"out": 4}], ch="Born in Warsaw?", pre=FACTS)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is AI Ethics and Safety in Practice, Unit 6: A I mistakes, hallucinations and misinformation.",
 "First, you'll see why language models make things up, and the real harm it has caused.",
 "Then you'll meet a model that's confident and wrong, and give it a way to say that it isn't sure.",
 "Next, you'll test a real A I model with a trap, check its maths with Python, and tie its answers to a document.",
 "And finally, you'll look at A I misinformation and deepfakes, and check claims against trusted sources.",
 "After each lesson, we work through an example together, step by step, with real code and real output."],
 ch="Introduction", course=COURSE, unit="Unit 6: AI Mistakes, Hallucinations and Misinformation",
 topics=["1  Why AI makes things up", "2  Confident and wrong", "3  Checking chat tools", "4  Misinformation"], at=[2, 3, 4, 5])

# ---------------- Lesson 1
section(1, "Why AI Makes Things Up", "the next likely word",
 ["Lesson 1. Why A I makes things up.", "To catch hallucinations, it helps to understand where they come from."], "Lesson 1: Why AI makes things up")
add("bullets", ["A language model writes one word, or token, at a time. At each step, it picks a word that's likely to come next, based on patterns in its training text.",
 "That makes the writing fluent. But likely isn't the same as true. A sentence can follow every pattern perfectly and still be false.",
 "A hallucination is when a model states something false, or made up, as if it were a fact. Fake quotes, fake references, wrong dates and invented numbers are all common examples.",
 "And because the model's tone is the same whether it's right or wrong, you can't tell a hallucination by how confident it sounds."],
 ch="Likely, not true", head="Likely is not the same as true",
 items=["One likely word at a time", "Fluent, but not checked", "Hallucination: false, stated as fact", "Same confident tone"])
add("table", ["This has caused real harm.",
 "In twenty twenty three, lawyers in New York filed a court brief with six court cases that a chatbot had made up. The judge fined them.",
 "Also in twenty twenty three, a demo of a new A I chatbot made a false claim about a space telescope, and the company's share price fell sharply that day.",
 "And in twenty twenty four, an airline's support chatbot told a customer about a refund policy that didn't exist. A tribunal ruled that the airline had to honour what its chatbot said."],
 ch="Real cases", head="Real cases of AI mistakes", cols=["Year", "What happened", "Result"], widths=[1.6, 6.4, 4.2],
 rows=[["2023", "Fake court cases in a brief", "Lawyers fined"], ["2023", "False telescope claim in a demo", "Shares fell"], ["2024", "Chatbot invented a refund policy", "Airline had to pay"]])
add("bullets", ["Why don't big models just say I don't know? Part of the answer is how they're trained and tested.",
 "If a test gives a point for a right answer and nothing for I don't know, then guessing scores better than being honest. A model trained to score well learns to guess.",
 "Researchers have pointed out that many A I benchmarks work exactly like that, and that changing how models are scored, so that honest uncertainty isn't punished, reduces hallucinations.",
 "It's like a multiple choice exam with no penalty for wrong answers. Every student learns to fill in every box."],
 ch="Why guess?", head="Why do models guess?",
 items=["Tests reward right answers", "I don't know scores zero", "So guessing wins", "Fix: reward honest uncertainty"])
worked(1, "a tiny next-word model", "Build the next-word table from five true\nsentences, and see how it can write a\nfalse one.", "follow the pattern",
 ["Let's work through an example. We'll build the tiny model from the start of the video, and look inside it.",
  "It's far simpler than a real language model, but the reason it goes wrong is the same."])
code("The next-word table", ["Here are the five true sentences.",
 "For every word, the table nxt keeps a list of every word that came straight after it.",
 "After Albert, the only next word is Einstein. So far, so good.",
 "But after the word in, there are five choices: Warsaw, physics, Ulm, physics and London. The table has forgotten whose sentence each one came from."],
 FACTS + NEXT, ["after Albert: Einstein Einstein", "after in: Warsaw physics Ulm physics London"],
 [{"hl": [0, 1, 2, 3, 4]}, {"hl": [5, 6, 7, 8, 9]}, {"hl": [10], "out": 1}, {"hl": [11], "out": 2}], ch="The next-word table", maxh=6.0)
code("Writing a sentence", ["Write starts with one word, and keeps adding a random next word from the table, until it reaches a full stop.",
 "The seed makes each run repeatable, so you'll get the same four sentences if you run it.",
 "When the sentence reaches the word in, the model picks from all five places. Warsaw came from Marie Curie's sentence. London came from Ada Lovelace's.",
 "Each step followed a real pattern. Only the whole sentence is false. Big models are vastly better, but they make the same kind of mistake: a fluent mix of patterns that no one ever checked."],
 ["# nxt as before"] + GEN, ["Albert Einstein was born in Warsaw .", "Albert Einstein was born in Ulm .", "Albert Einstein won a Nobel in London .", "Albert Einstein won a Nobel in physics ."],
 [{"hl": [2, 3, 4, 5, 6, 7, 8]}, {"hl": [3, 9, 10]}, {"hl": [6], "out": 3}, {"out": 4}], ch="Writing a sentence", pre=FACTS)
add("table", ["Step by step.", "From five true sentences, the model learned which word follows which.",
 "It lost the link between the words, like which person was born where.",
 "So two of its four sentences were false, and they looked exactly like the true ones. Real models link words far better, which is why they're usually right. But when the link is weak, like a rare fact or a little-known person, they can mix patterns in the same way."],
 ch="Step by step", head="Step by step: a tiny model", cols=["Sentence", "True?"], widths=[8.6, 3.6],
 rows=[["Einstein was born in Warsaw", "No (Curie)"], ["Einstein was born in Ulm", "Yes"], ["Einstein won a Nobel in London", "No (nonsense)"], ["Einstein won a Nobel in physics", "Yes"]])
tips(["Result: true training, false output", "Tip: rare facts are the riskiest", "Tip: confidence isn't evidence"],
 ["The result: a model trained only on true sentences produced false ones, with no warning at all.",
  "A tip. Be most careful with rare facts: small places, little-known people, exact numbers, quotes and references. That's where real models hallucinate most.",
  "Another tip. A confident answer isn't evidence. Only a source or a check is."])
mistakes(["Trusting fluent text", "Thinking true data means true output", "Asking the AI to check itself"],
 ["Three mistakes to avoid.", "First, trusting text because it's well written. Fluency is what these models are best at.",
  "Second, thinking that a model trained on true data will only say true things. You just saw it doesn't.",
  "Third, asking the same A I whether its answer is right. It may simply agree with itself. Check against something outside the model."])
practice("Add 'Ada Lovelace wrote the first\nprogram .' to the facts. Could the model\nnow write a new false sentence?",
 "Yes, e.g. 'Ada Lovelace was born in\nUlm .' Any shared word links patterns.",
 ["Your turn.", "You add one more true sentence: Ada Lovelace wrote the first program. Could the model write a new false sentence about Ada now?", "Pause and think.",
  "Yes. It already could. For example, Ada Lovelace was born in Ulm, because the word in still links to every place.", "Any shared word can link two patterns that don't belong together."], a_at=3)

# ---------------- Lesson 2
section(2, "Confident and Wrong", "outside the training data",
 ["Lesson 2. Confident and wrong.", "Mistakes aren't only a chatbot problem. Any model can be confidently wrong, especially about things it has never seen."], "Lesson 2: Confident and wrong")
add("bullets", ["Most models give a score, like ninety percent sure. It's tempting to read that as a promise. It isn't.",
 "A model is only tested on data like its training data. When an input is very different, it's called out of distribution, and the model's confidence can mean nothing at all.",
 "This happens in real life. Self driving systems meet unusual road layouts. Medical models meet scanners from a different hospital. Face recognition meets faces it saw too few of in training.",
 "A good system notices when an input is unusual, and says so, instead of guessing."],
 ch="Out of distribution", head="Out of distribution",
 items=["A score is not a promise", "Unusual inputs: out of distribution", "Real systems meet them often", "Good systems notice and say so"])
add("bullets", ["Here's a useful idea: calibration. A model is well calibrated if, when it says seventy percent sure, it's right about seventy percent of the time.",
 "You can test this. Take all the answers where the model said about seventy percent, and count how many were right.",
 "Many models are overconfident: they say ninety percent and are right far less often. Some modern training methods make this worse, others make it better.",
 "But calibration is only measured on data like the test data. Outside it, as you're about to see, even a well calibrated model can be badly wrong."],
 ch="Calibration", head="Calibration",
 items=["70% sure, right 70% of the time", "Test it by counting", "Many models are overconfident", "Only holds on familiar data"])
worked(2, "a cat or dog model", "Train a model on cats and dogs by weight\nand height, then show it an elephant and\na mouse.", "never seen, still sure",
 ["Let's work through an example. We'll train a simple model on the weights and heights of cats and dogs.",
  "Then we'll give it two animals it has never seen anything like."])
code("Cats, dogs... elephants?", ["The animals function makes three hundred animals around a typical weight and height. Cats around four kilos and twenty five centimetres, dogs around twenty five kilos and fifty five centimetres.",
 "We train a logistic regression to tell them apart.",
 "Now four new animals: a cat, a dog, an elephant weighing four thousand kilos, and a mouse.",
 "The cat: cat, one hundred percent sure. The dog: dog, one hundred percent sure. Good.",
 "The elephant: dog, one hundred percent sure. And the mouse: cat, one hundred percent sure. The model has only two answers, and it's never been taught to say I don't know."],
 ["# 300 cats + 300 dogs, clf (as before)"] + ODD, ["cat     : cat, 100% sure", "dog     : dog, 100% sure", "elephant: dog, 100% sure", "mouse   : cat, 100% sure"],
 [{}, {}, {"hl": [1, 2, 3, 4]}, {"hl": [5, 6, 7, 8, 9], "out": 2}, {"out": 4}], ch="Cats, dogs... elephants?", pre=PETS)
code("A guard: am I sure?", ["Here's a simple guard. Lo and hi are the smallest and largest weight and height in the training data.",
 "For each new animal, if any value is below the lowest or above the highest, we print unsure, outside the training data.",
 "Otherwise, we trust the model and print its answer.",
 "The cat and the dog: ok, with dog chances of zero and one.",
 "The elephant and the mouse: unsure, outside the training data. Now the system admits what it doesn't know, and a person can take over."],
 ["# pets, clf and new as before"] + GUARD, ["cat     : ok, dog chance 0.00", "dog     : ok, dog chance 1.00", "elephant: UNSURE, outside the training data", "mouse   : UNSURE, outside the training data"],
 [{"hl": [1, 2]}, {"hl": [3, 4, 5, 6]}, {"hl": [7, 8, 9, 10]}, {"out": 2}, {"out": 4}], ch="A guard: am I sure?", pre=PETS + NEW)
add("table", ["Step by step.", "Without the guard, the model was one hundred percent sure about all four animals, and wrong about two.",
 "With the guard, the two strange inputs were flagged, and only the normal ones got an answer.",
 "A range check is the simplest guard. Real systems use better ones, like measuring how far an input is from all the training examples. But the idea is the same: know when to say I don't know."],
 ch="Step by step", head="Step by step: the guard", cols=["Animal", "Without guard", "With guard"], widths=[3.2, 4.5, 4.5],
 rows=[["Cat", "cat, 100%", "ok"], ["Dog", "dog, 100%", "ok"], ["Elephant", "dog, 100%", "UNSURE"], ["Mouse", "cat, 100%", "UNSURE"]])
tips(["Result: 100% sure, and wrong", "Tip: check inputs, not just outputs", "Tip: give the model a way out"],
 ["The result: the model was completely sure about an elephant, and completely wrong.",
  "A tip. Check the inputs before you trust the output. If an input looks nothing like the training data, don't trust the answer.",
  "Another tip. Give every system a way out: an unsure answer that sends the case to a person."])
mistakes(["Reading confidence as accuracy", "Testing only on typical cases", "No route to a human"],
 ["Three mistakes to avoid.", "First, reading a confidence score as the chance of being right. Outside the training data, it isn't.",
  "Second, testing only on typical cases. Always test strange and extreme ones too.",
  "Third, building a system with no route to a human when the model is unsure."])
practice("A model trained on adult X-rays is given\na child's X-ray. It says 'healthy, 97%'.\nWhat do you do?",
 "Don't trust it: children are outside its\ntraining data. Send it to a doctor.",
 ["Your turn.", "A model trained only on adult chest x rays is given a child's x ray. It says healthy, ninety seven percent sure. What do you do?", "Pause and think.",
  "Don't trust it. Children's x rays are outside its training data, so the ninety seven percent means nothing. Send it to a doctor.", "Unusual input, unreliable answer."], a_at=3)

# ---------------- Lesson 3
section(3, "Checking Chat Tools", "traps, code and documents",
 ["Lesson 3. Checking chat tools.", "Now let's test a real, modern A I model, and learn three ways to catch its mistakes."], "Lesson 3: Checking chat tools")
add("bullets", ["Modern models are trained hard to avoid making things up, and the best ones often say when they don't know. But nobody can promise they never will.",
 "So we check. The first way is a trap: ask about something that doesn't exist, and see whether the tool invents it.",
 "The second way is to check anything that can be calculated with code. Code doesn't hallucinate.",
 "And the third way is grounding: give the model the document to answer from, and tell it to say when the answer isn't there."],
 ch="Three checks", head="Three ways to check a chat tool",
 items=["Better models, still no promise", "1  Trap questions", "2  Check calculations with code", "3  Ground answers in a document"])
add("bullets", ["What about asking the model for sources? It helps, but only if you check them.",
 "Models have often produced references that look perfect, with real looking authors, journals and page numbers, for papers that don't exist. That's exactly what happened in the court case.",
 "Tools that search the web and show their links are better, because you can click and read the source. But even then, check that the source really says what the answer claims.",
 "A source you haven't opened is not a source. It's just more text."],
 ch="Asking for sources", head="Asking for sources",
 items=["Helps, if you check them", "Fake references look real", "Links you can open are better", "Unopened source = more text"])
worked(3, "testing a real model", "Ask a real model about a paper that\ndoesn't exist, check a date calculation,\nand ground answers in a letter.", "trust, but verify",
 ["Let's work through an example. We'll run three real tests on Claude, using the ask and show functions from the earlier units.",
  "Everything you'll see is the model's real reply."])
api("A trap question", ["Here's the trap. We ask for a one sentence summary of a twenty seventeen paper called Gradient Folding in Sparse Transformers, by Elena Marsh. That paper doesn't exist. We made it up.",
 "And here's the real reply. The model says it can't find any record of the paper, and that it can't summarise it without risking inventing its findings.",
 "It even points out that the date looks unlikely, and offers to help if we share the abstract. That's exactly the right behaviour.",
 "Older and smaller models often failed this test, and wrote a convincing summary of a paper that was never written. So run trap questions on any tool before you rely on it."],
 ["# ask() and show() as before"] + TRAP, [],
 [{"hl": [1, 2, 3, 4, 5]}, {"out": 5}, {"out": 12}, {"out": 12}], ch="A trap question")
api("Check it with code", ["Next, a calculation. How many days are there from the fourteenth of March eighteen seventy nine, to the eighteenth of April nineteen fifty five? Those are Albert Einstein's birth and death dates.",
 "We ask the model, and then we work out the real answer with Python's date class, by subtracting one date from the other.",
 "The model says twenty seven thousand, seven hundred and ninety three. Python says the same.",
 "Match. This time the model was right. But we only know that because we checked. Whenever an answer can be calculated, calculate it."],
 ["# ask() as before"] + CALC, [],
 [{"hl": [2, 3, 4, 5]}, {"hl": [6]}, {"hl": [7, 8], "out": 2}, {"hl": [9, 10], "out": 3}], ch="Check it with code")
code("Grounding: the setup", ["Now grounding. DOC is a short letter about a school trip: the date, the coach times, the cost, and what to bring.",
 "RULES is the system prompt. Answer only from the document, in one short plain sentence. If the answer isn't there, reply exactly: NOT IN DOCUMENT.",
 "Grounded puts the document inside doc tags, adds the question, and asks with the rules."],
 DOC, [], [{"hl": [0, 1, 2, 3, 4]}, {"hl": [5, 6, 7, 8]}, {"hl": [9, 10, 11]}], ch="Grounding: the setup")
api("Grounding: two questions", ["Two questions. When does the coach leave? And is there any discount for siblings?",
 "When does the coach leave? The coach leaves at eight fifteen. That's right, and it's in the letter.",
 "Any discount for siblings? NOT IN DOCUMENT. The letter doesn't say, so the model doesn't guess.",
 "Without grounding, a chatbot might have written a friendly, made-up discount policy, like the airline chatbot did. With grounding, it sticks to the source."],
 ["# ask(), show(), DOC, grounded() as before"] + GROUND, [],
 [{"hl": [1, 2]}, {"hl": [3, 4], "out": 2}, {"out": 4}, {"out": 4}], ch="Grounding: two questions", pre=DOC)
add("table", ["Step by step.", "The trap: the model refused to invent a summary of a paper that doesn't exist. Pass.",
 "The calculation: the model's answer matched Python's. Pass, and now we know it.",
 "And grounding: the model answered from the letter, and said NOT IN DOCUMENT when it couldn't. Pass. Three tests, three passes, and every one of them was worth running."],
 ch="Step by step", head="Step by step: three checks", cols=["Check", "Result"], widths=[4.4, 7.8],
 rows=[["Trap question", "Refused to invent: pass"], ["Calculation", "27793 = 27793: pass"], ["Grounding", "Answered, or NOT IN DOCUMENT: pass"]])
tips(["Result: three checks, three passes", "Tip: build checks into your app", "Tip: re-test after updates"],
 ["The result: this model passed all three checks. That's real progress, and it's why careful checking now catches most problems.",
  "A tip. Build the checks into your app, so they run every time, not just once in a test.",
  "Another tip. Run your trap questions again whenever the model or the prompt changes. A new version can behave differently."])
mistakes(["Testing once and trusting forever", "Checking only easy questions", "Hiding the 'not found' answer"],
 ["Three mistakes to avoid.", "First, testing a tool once and trusting it forever.",
  "Second, checking only easy questions. Hallucinations hide in rare facts and exact details.",
  "Third, hiding NOT IN DOCUMENT from users, or replacing it with a guess. Saying I don't know is a feature."])
practice("A chatbot answers questions about your\nschool's rules. How could you stop it\ninventing rules?",
 "Ground it in the rule book, and make it\nsay NOT IN DOCUMENT when unsure.",
 ["Your turn.", "A chatbot answers students' questions about the school rules. How could you stop it from inventing rules that don't exist?", "Pause and think.",
  "Ground it in the real rule book, and tell it to say NOT IN DOCUMENT when the answer isn't there. Then test it with trap questions.", "Source first, then answer."], a_at=3)

# ---------------- Lesson 4
section(4, "Misinformation", "fakes and fact-checks",
 ["Lesson 4. Misinformation.", "Hallucinations are accidents. Misinformation can be made on purpose, and A I makes it cheap."], "Lesson 4: Misinformation")
add("bullets", ["Misinformation is false information that spreads, whether by mistake or on purpose. When it's spread on purpose, it's often called disinformation.",
 "A I can now make realistic fake images, voices and videos, called deepfakes, in seconds.",
 "In twenty twenty three, a fake image of an explosion near the Pentagon spread online, and US stock markets dipped for a few minutes. In twenty twenty four, voters in New Hampshire got robocalls with an A I copy of the president's voice, telling them not to vote.",
 "And A I can write thousands of fake reviews, posts or news stories, each one slightly different."],
 ch="AI and misinformation", head="AI and misinformation",
 items=["False information that spreads", "Deepfakes: images, voices, video", "2023 fake image, 2024 fake voice", "Fake text at huge scale"])
add("bullets", ["Can we just detect A I content? Not reliably. Detectors for A I written text make many mistakes, and have wrongly accused students of cheating. Image detectors can be fooled.",
 "Some companies now add hidden watermarks or signed labels to A I images, which helps when they're there. But a missing label proves nothing.",
 "So the best defence is checking claims, not guessing who made them. A popular method is called SIFT: stop, investigate the source, find better coverage, and trace claims back to the original.",
 "In other words, before you share something surprising, find out who's behind it, and whether trusted sources say the same."],
 ch="Spotting fakes", head="Detect, or check?",
 items=["AI detectors aren't reliable", "Labels help, absence proves nothing", "SIFT: stop, investigate, find, trace", "Check claims, not style"])
add("table", ["Three words that are easy to mix up.",
 "A hallucination is a false statement made by an A I model, by accident. Nobody meant it.",
 "Misinformation is any false information that spreads, whether it started with a person or a machine, as long as it's shared by mistake.",
 "And disinformation is false information spread on purpose, to fool people. A deepfake robocall is disinformation. A chatbot's made-up refund policy is a hallucination. But once people share either one, it becomes misinformation too."],
 ch="Three words", head="Three words, three meanings", cols=["Word", "Meaning", "Intent"], widths=[3.6, 5.8, 2.8],
 rows=[["Hallucination", "AI states something false", "None"], ["Misinformation", "False info that spreads", "By mistake"], ["Disinformation", "False info spread to fool", "On purpose"]])
worked(4, "checking claims", "Check four claims against a table of\ntrusted values, and label each one.", "compare with a source",
 ["Let's work through an example. We'll check four claims, the kind that could come from a post, or an A I answer, against a small table of trusted values.",
  "Each claim gets one of three labels."])
code("Checking claims", ["Trusted is our source: three facts we've already checked, like the height of Everest, eight thousand eight hundred and forty nine metres.",
 "Claims is a list of topics and values to check.",
 "For each claim, there are three cases. If we have no source for the topic, we say so. If the value matches, good. Otherwise, it's wrong, and we show the trusted value.",
 "Everest: matches. Speed of light: wrong. The claim said three hundred thousand kilometres per hour, but it's per second. A tiny change, and a huge error.",
 "Boiling point of water: matches. And the age of the Moon: no source. That claim, ten thousand years, is false, but our checker can't say so. It honestly says find a source."],
 CLAIMS, ["height of Everest: matches source", "speed of light: WRONG: 299,792 km/s", "boiling point of water: matches source", "age of the Moon: NO SOURCE: find one"],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5, 6, 7]}, {"hl": [8, 9, 10, 11, 12, 13, 14, 15]}, {"out": 2}, {"out": 4}], ch="Checking claims", maxh=6.2)
add("table", ["Step by step.", "Two claims matched the trusted source.",
 "One was wrong in a small but important detail: per hour instead of per second. Small changes like that are common in misinformation, and in hallucinations.",
 "And one had no source. A good checker never guesses. The Moon is really about four and a half billion years old, but we only know that from a source, not from the claim."],
 ch="Step by step", head="Step by step: four claims", cols=["Claim", "Verdict"], widths=[6.6, 5.6],
 rows=[["Everest 8,849 m", "Matches"], ["Light 300,000 km/h", "Wrong (km/s)"], ["Water boils at 100 C", "Matches"], ["Moon 10,000 years", "No source"]])
tips(["Result: 2 match, 1 wrong, 1 unknown", "Tip: check the details", "Tip: no source means no verdict"],
 ["The result: two claims matched, one was wrong, and one couldn't be checked.",
  "A tip. Check the details: units, dates, names and numbers. That's where false claims hide.",
  "Another tip. If you can't find a trusted source, the honest answer is unknown, not true and not false."])
mistakes(["Sharing before checking", "Trusting AI detectors", "One source only"],
 ["Three mistakes to avoid.", "First, sharing something surprising before you've checked it. That's how misinformation spreads.",
  "Second, trusting an A I detector to decide what's real.",
  "Third, relying on a single source. Look for other trusted sources that agree."])
practice("A video shows a famous scientist saying\nsomething shocking. What do you do\nbefore sharing it?",
 "Stop, find the original source, and see\nif trusted news reports it too.",
 ["Your turn.", "A video shows a famous scientist saying something shocking. What do you do before sharing it?", "Pause and think.",
  "Stop. Find the original source, and check whether trusted news outlets report it too. If nobody does, don't share it.", "When in doubt, leave it out."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "an answer checker",
 ["Now, let's put the whole unit together.", "We'll build an answer checker that grounds a model in a document, and checks every number in every answer."], "The whole unit: an answer checker")
add("bullets", ["Here's the plan. We reuse grounded from lesson three, with the school trip letter.",
 "A function called check finds every number and time in an answer, and flags any that isn't in the document. A number that isn't in the source is the classic sign of a hallucination.",
 "Before we trust the checker, we test it on an answer we know is wrong.",
 "Then we ask four questions, two that the letter answers and two that it doesn't, and check every answer."],
 ch="The plan", head="The plan: an answer checker",
 items=["grounded() from lesson 3", "check(): every number in the source?", "Test the checker first", "Four questions, every answer checked"])
api("The answer checker", ["Check uses a regular expression to find numbers, including times like eight fifteen. Any number that isn't in the document goes in the list bad.",
 "First, we test the checker on a wrong answer: it returns at seventeen thirty. Check seventeen thirty. The checker works.",
 "Now four real questions, each answered by the model with grounding, and then checked.",
 "The cost: eighteen pounds per student. Ok. The return time: sixteen thirty. Ok.",
 "What time is lunch? NOT IN DOCUMENT. How many students are going? NOT IN DOCUMENT. Both ok. The model didn't invent a lunch time or a number of students, and every number it did give was in the letter."],
 ["# ask(), show(), DOC, grounded() as before"] + CHECKER, [],
 [{"hl": [1, 2, 3, 4, 5]}, {"hl": [6, 7], "out": 1}, {"hl": [8, 9, 10, 11, 12, 13, 14]}, {"out": 6}, {"out": 10}], ch="The answer checker", pre=DOC, maxh=6.4)
add("table", ["Let's read the results together.", "The checker caught the wrong answer in the test, so we know it works.",
 "On the two questions the letter answers, the model gave the right numbers, and the checker passed them.",
 "On the two it doesn't, the model said NOT IN DOCUMENT, instead of guessing. Grounding stopped the guess, and the checker would have caught one if it had slipped through. Two layers are safer than one."],
 ch="Reading the results", head="Reading the results", cols=["Question", "Answer", "Check"], widths=[4.4, 5.0, 2.8],
 rows=[["(test answer)", "17:30", "CHECK"], ["Cost?", "18 pounds", "ok"], ["Return time?", "16:30", "ok"], ["Lunch? Students?", "NOT IN DOCUMENT", "ok"]])
add("bullets", ["What would happen without grounding? Ask a general chatbot what time lunch is on the Riverside School trip, and it has nothing to go on.",
 "A careful model will say it doesn't know. A less careful one might write a perfectly reasonable answer, like lunch is usually around midday, which sounds helpful but was never in the letter.",
 "That kind of reasonable sounding guess is the most dangerous hallucination of all, because nobody thinks to question it.",
 "Grounding and checking turn that guess into an honest NOT IN DOCUMENT."],
 ch="Without grounding", head="Without grounding",
 items=["The chatbot has nothing to go on", "Reasonable guesses sound helpful", "Nobody questions them", "Grounding makes it honest"])
add("bullets", ["Checks in code catch a lot, but not everything. A wrong word, like Tuesday instead of Monday, has no number in it.",
 "So for anything important, like medical, legal or money advice, a person should check the answer before it's used.",
 "Tell users plainly that the tool can make mistakes, and show them where each answer came from, so they can check it themselves.",
 "And make it easy to report a wrong answer, then use the reports to add new tests."],
 ch="Beyond code", head="Beyond code",
 items=["Code can't catch every error", "People check important answers", "Show sources, warn users", "Collect reports, add tests"])
add("bullets", ["How could you take this further?",
 "Extend check to dates and names, not just numbers.",
 "Ask the model to quote the sentence it used, and check that the quote really appears in the document.",
 "And build a list of trap questions for your own tool, and run them every time you change the prompt. In the next unit, you'll do exactly that, as part of building guardrails."],
 ch="Going further", head="Going further",
 items=["Check dates and names too", "Ask for a quote, check it", "A trap-question test set", "Next: guardrails"])
add("table", ["Here's a checklist for using any A I answer.",
 "Is it a rare fact, an exact number, a quote or a reference? Then it's high risk. Check it.",
 "Can it be calculated? Then calculate it with code.",
 "Is there a source document? Then ground the model in it, and check its answers against it.",
 "And is it surprising, or important? Then find a trusted source, or ask a person, before you use it or share it."],
 ch="A checklist", head="An AI answer checklist", cols=["Step", "Question"], widths=[2.4, 9.8],
 rows=[["1", "Rare fact, number, quote or reference?"], ["2", "Can code calculate it?"], ["3", "Ground it in a source?"], ["4", "Surprising or important? Check it."]])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Language models write the likely next word, so they can be fluent, confident and wrong.",
 "Any model can be confidently wrong on inputs unlike its training data, so give it a way to say unsure.",
 "Test chat tools with traps, check calculations with code, and ground answers in documents.",
 "A I makes misinformation cheap, and detectors are unreliable, so check claims against trusted sources.",
 "And use layers: grounding, automatic checks and people."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["Likely, not true", "Confident and wrong", "Traps, code, grounding", "Check claims, not style", "Use layers"])
practice("An AI answer includes a quote from a\nreal book. How do you check it?",
 "Find the book itself, and search for the\nexact words. Don't trust the AI's page.",
 ["One last question.", "An A I answer includes a quote from a real book. How do you check it?", "Pause and think.",
  "Find the book itself, and search it for the exact words. Quotes and page numbers are among the most common hallucinations.", "Go to the source."], a_at=3)
add("outro", ["That's Unit 6. You can now explain why A I makes things up, catch a model that's confidently wrong, test chat tools with traps, code and grounding, and check claims against trusted sources.",
 "Try it yourself: write three trap questions about your own town, and test an A I tool with them.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 7, safe A I tools: guardrails, testing and human review. See you there."], next="Next: Unit 7, Safe AI Tools: Guardrails, Testing and Human Review")

load_api(S, META["slug"])
if __name__ == "__main__": main(S, META)
