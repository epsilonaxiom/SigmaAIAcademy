from apps_common import COURSE, UNITS, helpers, verify, load_api, capture
META = dict(
 slug="apps_u6", course=COURSE, unit_no=6, unit=UNITS[5], units=UNITS,
 title="Building AI Apps and Agents, Unit 6: Retrieval, Answering from Your Own Documents with Claude",
 summary="Make the model answer from your documents, not from memory. In this unit you see, with real replies from Claude, why a model can't know your school handbook or your company's rules, and how retrieval fixes it: split documents into short passages, find the passages that match a question, and hand only those to the model. Build a simple keyword search in plain Python, then write grounded prompts that put passages inside document tags, ask for citations, and allow the model to say it doesn't know. Then turn search into a tool, so the model decides what to look up, and check the citations in code. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program, a school handbook assistant that answers questions with checked citations. Every program shown was run against the real API, and the replies on screen are real replies.",
 prev="Building AI Apps and Agents, Unit 5: Tool Use: Letting the Model Call Functions", next="Building AI Apps and Agents, Unit 7: Building an Agent: The Agent Loop",
 tags="retrieval augmented generation, RAG tutorial, RAG with Claude, Claude API, Anthropic API, grounded answers, citations, document search Python, chunking documents, AI apps course, AI agents course, Python AI app, Sigma AI Academy",
 hashtags="#AI #RAG #ClaudeAPI",
 thumb=("AI APPS & AGENTS  ·  UNIT 6", "ASK", "YOUR DOCS", "retrieval, step by step"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def api(*a, **k):
    k["api"] = True; code(*a, **k)

SETUP = ["import anthropic, textwrap, re", "client = anthropic.Anthropic()", 'MODEL = "claude-opus-5-5"']
TEXT = ["def text_of(r):",
 '    return "".join(b.text for b in r.content',
 '                   if b.type == "text")']
DOCS = ["DOCS = {",
 ' "D1": "Lunch is served from 12:10 to 12:50 "',
 '       "in the main hall. Students may bring "',
 '       "food from home.",',
 ' "D2": "Phones must be switched off and kept "',
 '       "in lockers during lessons. They may "',
 '       "be used at lunch.",',
 ' "D3": "If you are absent, a parent must "',
 '       "email the office before 9:00 on the "',
 '       "same day.",',
 ' "D4": "Library books can be borrowed for "',
 '       "two weeks and renewed once at the "',
 '       "front desk.",',
 ' "D5": "Homework is due at the start of the "',
 '       "lesson. Late homework loses 10 "',
 '       "percent per day.",',
 ' "D6": "The science lab is open after school "',
 '       "on Tuesdays and Thursdays until "',
 '       "16:30.",',
 ' "D7": "Lost items are kept at reception for "',
 '       "one month, then given to charity.",',
 ' "D8": "School trips need a signed "',
 '       "permission form, returned at least "',
 '       "five days before the trip."}']
NORAG = ['q = ("How long can I borrow library books "',
 '     "at my school?")',
 "r = client.messages.create(",
 "    model=MODEL, max_tokens=1000,",
 '    system="Plain text. At most 2 sentences.",',
 '    messages=[{"role": "user", "content": q}])',
 "print(textwrap.fill(text_of(r), 44))"]
CHUNK = ['text = ("Lunch is at 12:10. Bring a water "',
 '        "bottle. Phones stay in lockers. "',
 '        "Phones may be used at lunch.")',
 'parts = [p.strip() + "." for p in',
 '         text.split(".") if p.strip()]',
 "for i, p in enumerate(parts, 1):",
 '    print(f"C{i}:", p)']
SEARCH = ["def words(text):",
 '    return set(re.findall(r"[a-z]+",',
 "                          text.lower()))",
 "",
 'STOP = {"the", "a", "is", "to", "of", "and",',
 '        "in", "can", "i", "my", "what", "do",',
 '        "how", "when", "at", "for", "be"}',
 "",
 "def search(question, k=2):",
 "    q = words(question) - STOP",
 "    scored = []",
 "    for doc_id, text in DOCS.items():",
 "        score = len(q & words(text))",
 "        scored.append((score, doc_id))",
 "    scored.sort(reverse=True)",
 "    return [d for s, d in scored[:k] if s > 0]"]
TRYS = ['print(search("When is lunch served?"))',
 'print(search("Can I use my phone at lunch?"))',
 'print(search("Where is the swimming pool?"))']
ANSWER = ['SYS = ("Answer only from the documents. "',
 '       "Cite the doc id in brackets, like "',
 '       "[D3]. If the answer is not in the "',
 '       "documents, say you don\'t know. Plain "',
 '       "text, at most 2 sentences.")',
 "",
 "def answer(question):",
 "    ids = search(question)",
 '    docs = "\\n".join(',
 '        f\'<doc id="{i}">{DOCS[i]}</doc>\'',
 "        for i in ids)",
 '    msg = docs + "\\n\\nQuestion: " + question',
 "    r = client.messages.create(",
 "        model=MODEL, max_tokens=1000,",
 "        system=SYS,",
 '        messages=[{"role": "user",',
 '                   "content": msg}])',
 "    return text_of(r)"]
ASKS = ['qs = ["How long can I borrow books?",',
 '      "What colour is the school uniform?"]',
 "for q in qs:",
 '    print("Q:", q)',
 "    print(textwrap.fill(answer(q), 44))"]
TOOLS = ["def search_handbook(query):",
 "    ids = search(query, k=3)",
 '    if not ids: return "No matching passages."',
 '    return "\\n".join(',
 '        f\'<doc id="{i}">{DOCS[i]}</doc>\'',
 "        for i in ids)",
 "",
 "TOOLS = [{",
 '  "name": "search_handbook",',
 '  "description": ("Keyword search in the "',
 '     "school handbook. Use short queries; "',
 '     "search again for each separate topic."),',
 '  "input_schema": {"type": "object",',
 '    "properties": {',
 '      "query": {"type": "string"}},',
 '    "required": ["query"]}}]',
 'FUNCS = {"search_handbook": search_handbook}',
 'SYS = ("Use the handbook only. Cite doc "',
 '       "ids like [D3]. Plain text, at most "',
 '       "2 sentences.")']
RUNT = ["def run_tool(b):",
 "    f = FUNCS.get(b.name)",
 "    if f is None:",
 '        return "Error: unknown tool", True',
 "    return f(**b.input), False"]
ASKT = ["def ask(q):",
 '    msgs = [{"role": "user", "content": q}]',
 "    for _ in range(5):",
 "        r = client.messages.create(",
 "            model=MODEL, max_tokens=2000,",
 "            system=SYS, tools=TOOLS,",
 "            messages=msgs)",
 '        if r.stop_reason != "tool_use":',
 "            return text_of(r)",
 '        msgs.append({"role": "assistant",',
 '                     "content": r.content})',
 "        res = []",
 "        for b in r.content:",
 '            if b.type != "tool_use": continue',
 "            out, err = run_tool(b)",
 '            print("> search:", b.input["query"])',
 '            res.append({"type": "tool_result",',
 '                "tool_use_id": b.id,',
 '                "content": out,',
 '                "is_error": err})',
 '        msgs.append({"role": "user",',
 '                     "content": res})',
 '    return "Stopped: too many rounds."']
Q5 = ['q = ("I was ill today, and my homework "',
 '     "was due today. What should I do?")',
 "print(textwrap.fill(ask(q), 44))"]
CHECKF = ["def check(reply):",
 '    cited = set(re.findall(r"\\[(D\\d+)\\]",',
 "                           reply))",
 "    bad = cited - set(DOCS)",
 "    if not cited:",
 '        return "no citation"',
 '    return "bad: " + str(bad) if bad else "ok"']
CHECKT = ['print(check("Lunch starts at 12:10 [D1]."))',
 'print(check("Ask the head teacher [D9]."))',
 'print(check("Probably at 3 pm."))']
STEM = ["def words(text):",
 "    out = set()",
 '    for w in re.findall(r"[a-z]+",',
 "                        text.lower()):",
 '        for end in ("ing", "ed", "s"):',
 "            if (w.endswith(end) and",
 "                    len(w) > len(end) + 2):",
 "                w = w[:-len(end)]",
 "                break",
 "        out.add(w)",
 "    return out"]
STEMT = ['print(sorted(words("Phones are used")))',
 'print(sorted(words("I borrowed two books")))']
CHECK = ["for q in [",
 '    "Can I keep my phone during class?",',
 '    "Who is the head teacher?"]:',
 "    a = ask(q)",
 '    print("Q:", q, "|", check(a))',
 "    print(textwrap.fill(a, 44))"]

HB = ["# the handbook passages, as before"] + DOCS
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Building A I Apps and Agents, Unit 6: retrieval.",
 "A model has read a huge amount of text, but it has never read your school handbook, your company's policies, or your own notes. And you can't paste every document into every prompt. Retrieval solves this. Your program finds the few passages that match a question, and hands only those to the model, which answers from them, and says where each fact came from.",
 "First, why the model needs your documents.",
 "Then, how to split documents into passages.",
 "How to find the passages that match a question.",
 "How to write a grounded prompt, with citations.",
 "And how to turn search into a tool, and check the citations in code.",
 "After each lesson, we work through an example together, step by step. And every program in this video was run against the real A P I, so the replies you see are real replies."],
 ch="Introduction", course=COURSE, unit="Unit 6: Retrieval",
 topics=["1  Why the model needs your documents", "2  Splitting into passages", "3  Finding the right passages", "4  Grounded answers and citations", "5  Search as a tool"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Why the Model Needs Your Documents", "it has never read them",
 ["Lesson 1. Why the model needs your documents.", "Let's start by asking a question about one particular school."], "Lesson 1: Why the model needs your documents")
add("bullets", ["A model learns from public text, up to the date its training stopped.",
 "So it knows what libraries usually do. But it has never seen your school's own rules, your shop's price list, or the notes from last week's meeting.",
 "If you ask about them anyway, a careful model says it doesn't know. A careless prompt can push it to guess something that merely sounds right.",
 "Retrieval means: find the right text in your own documents, and put it in front of the model, at the moment you ask."],
 ch="What the model hasn't read", head="What the model has never read",
 items=["Training stops at a date", "It never saw your private documents", "Guessing sounds right but may be wrong", "Retrieval: bring the text to the model"])
add("bullets", ["Why not just paste every document into the prompt?",
 "For a short handbook, that can work. But real collections are long: hundreds of pages of policies, or years of notes.",
 "Every token you send costs time and money, on every single question. And a model answers best when the relevant passage isn't buried among thousands of others.",
 "So we send only what matters for this question. That's the idea of retrieval: search first, then ask."],
 ch="Why not paste everything", head="Why not paste everything?",
 items=["Fine for a few short pages", "Real collections are long", "Every token costs, every time", "Search first, then ask"])
add("flow", ["Here is the whole pipeline, which we'll build in this unit.",
 "One. Split your documents into short passages, each with an I D.",
 "Two. When a question arrives, search the passages, and keep the best few.",
 "Three. Put those passages in the prompt, with the question.",
 "Four. The model answers from them, and cites the passage I Ds."],
 ch="The pipeline", head="The retrieval pipeline",
 steps=["Split into passages", "Search for the question", "Passages + question", "Answer with citations"], at=[1, 2, 3, 4], note=False)
worked(1, "a question about one school", "Ask how long students can borrow\nlibrary books at 'my school', with\nno documents at all.", "what the model says without your data",
 ["Let's work through an example. A question about the rules of one particular school.",
  "We give the model no documents at all."])
api("No documents", ["Text of is our helper from earlier units. It joins the text blocks of a reply.",
 "The question: how long can I borrow library books at my school?",
 "We send it with a short system prompt: plain text, at most two sentences.",
 "Here's the reply. I don't know your school's specific policy, but loan periods are commonly two to three weeks, with renewals often allowed. Check your library's website, your student handbook, or the due date on your receipt, or ask a librarian."],
 ["# client, MODEL and textwrap as before"] + TEXT + NORAG, [],
 [{"hl": [1, 2, 3]}, {"hl": [4, 5]}, {"hl": [6, 7, 8, 9]}, {"hl": [10], "out": 99}],
 ch="No documents", stack=True, maxh=5.4, pre=SETUP)
add("table", ["Step by step.",
 "The model understood the question perfectly well.",
 "But it couldn't know this school's rule, because that rule is written in a document it has never seen.",
 "It didn't pretend, either. It gave a general range, clearly labelled as common practice, and pointed to the student handbook. Which is exactly what's missing: the right passage from that handbook."],
 ch="Step by step", head="Step by step: no documents", cols=["Question", "Without documents"], widths=[6.0, 6.2],
 rows=[["Understood the question?", "Yes"], ["Knew this school's rule?", "No"], ["What it gave instead", "A general range: 2-3 weeks"], ["What's missing?", "The handbook passage"]])
tips(["Result: private facts need your documents", "Tip: notice questions about 'my' or 'our'", "Tip: send only what's relevant"],
 ["The result: facts about your own organization must come from your own documents.",
  "A tip. Questions with my, our, or this, like my school or our policy, are often a sign you need retrieval.",
  "Another tip. Send only the passages that matter. It's cheaper, faster, and usually more accurate."])
mistakes(["Expecting the model to know private rules", "Pasting every document every time", "Prompts that push the model to guess"],
 ["Three mistakes to avoid.", "First, expecting the model to know your private rules from training.",
  "Second, pasting every document into every prompt. It works for a page or two, and then it doesn't.",
  "Third, prompts like: just give me a number. They push the model to guess, instead of admitting what it can't know."])
practice("Which needs retrieval?\nA) What is a library?\nB) What is our library's late fee?",
 "B: it's in your own documents.\nA is general knowledge.",
 ["Your turn.", "Which question needs retrieval? A: what is a library? Or B: what is our library's late fee?", "Pause and think.",
  "B.", "Our library's late fee is written in your own documents. What a library is, is general knowledge the model already has."], a_at=3)

# ---------------- Lesson 2
section(2, "Splitting into Passages", "small pieces with IDs",
 ["Lesson 2. Splitting documents into passages.", "Before you can search, you need pieces small enough to send."], "Lesson 2: Splitting into passages")
add("bullets", ["We split each document into short passages, often called chunks.",
 "Each passage should make sense on its own: one rule, one paragraph, or one section.",
 "Each passage gets an I D, so the model can cite it, and so your code can look it up again.",
 "Too long, and you send text nobody needed. Too short, and a rule gets cut in half, and loses its meaning."],
 ch="Passages", head="Passages, also called chunks",
 items=["Split documents into short passages", "Each one makes sense on its own", "Each one gets an ID", "Not too long, not too short"])
add("table", ["There are a few common ways to split.",
 "By sentence: simple, but a single sentence may lack context.",
 "By paragraph or section: usually the best start, because writers already group one idea per paragraph.",
 "By size, with overlap: for long, unstructured text, take pieces of a few hundred words, each overlapping the last a little, so no idea is cut off."],
 ch="Ways to split", head="Ways to split a document", cols=["Method", "Good for"], widths=[4.6, 7.6],
 rows=[["Sentence", "Very short facts"], ["Paragraph / section", "Most documents: start here"], ["Fixed size + overlap", "Long text with no structure"]])
worked(2, "splitting a short notice", "Split a four-sentence school notice into\nnumbered passages, one per sentence.", "the simplest chunker",
 ["Let's work through an example. A tiny chunker, in plain Python, with no model at all.",
  "We'll split a short notice into one passage per sentence."])
code("A tiny chunker", ["The text is a short notice. Lunch is at twelve ten. Bring a water bottle. Phones stay in lockers. Phones may be used at lunch.",
 "We split it at every full stop, strip the spaces, skip empty pieces, and put the full stop back.",
 "Then we print each passage with an I D: C one, C two, and so on.",
 "Here's the output. Four passages, each with its own I D."],
 CHUNK, ["C1: Lunch is at 12:10.", "C2: Bring a water bottle.", "C3: Phones stay in lockers.", "C4: Phones may be used at lunch."],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6]}, {"hl": [6], "out": 99}], ch="A tiny chunker", stack=True)
add("table", ["Step by step.",
 "The split made four pieces. Each one is a complete sentence.",
 "But look at passages three and four. Phones stay in lockers, and phones may be used at lunch. Separately, each tells only half of the phone rule.",
 "That's the risk of splitting too small. A paragraph-sized passage would keep the whole rule together."],
 ch="Step by step", head="Step by step: four passages", cols=["Passage", "Complete on its own?"], widths=[6.6, 5.6],
 rows=[["C1 Lunch is at 12:10.", "Yes"], ["C2 Bring a water bottle.", "Yes"], ["C3 Phones stay in lockers.", "Half a rule"], ["C4 Phones ... at lunch.", "Half a rule"]])
code("Our school handbook", ["So for the rest of this unit, we'll use a small handbook, already split into eight passages, one rule each.",
 "DOCS is a dictionary from I D to text. D one is about lunch. D two keeps the whole phone rule together: in lockers during lessons, but allowed at lunch.",
 "D three is absences, D four library books, D five homework, D six the science lab, D seven lost property, and D eight school trips.",
 "A real handbook might have hundreds of passages. The code that follows works the same way."],
 DOCS, [], [{"hl": [0]}, {"hl": [1, 2, 3, 4, 5, 6]}, {"hl": list(range(7, 24))}, {"hl": [0]}], ch="Our school handbook", run=False, maxh=6.6, y=-0.6)
tips(["Result: passages small enough to send", "Tip: split along headings and paragraphs", "Tip: keep a source and ID with each one"],
 ["The result: passages small enough to send, and complete enough to make sense.",
  "A tip. Split along the structure the writer already made: headings and paragraphs.",
  "Another tip. Keep the I D, and the document name, with every passage, so answers can point back to the source."])
mistakes(["Cutting a rule in half", "Passages so long they bury the answer", "Losing track of where a passage came from"],
 ["Three mistakes to avoid.", "First, cutting a rule in half, as we just saw with the phones.",
  "Second, passages so long that the one useful sentence is buried.",
  "Third, losing the source. If you can't say where a passage came from, nobody can check the answer."])
practice("A rule says: 'Phones go in lockers.\nThey may be used at lunch.' One\npassage or two?",
 "One: both sentences are one rule,\nand each half misleads on its own.",
 ["Your turn.", "A rule says: phones go in lockers. They may be used at lunch. Should that be one passage, or two?", "Pause and think.",
  "One.", "Both sentences are one rule. Split them, and each half could give a misleading answer."], a_at=3)

# ---------------- Lesson 3
section(3, "Finding the Right Passages", "a simple keyword search",
 ["Lesson 3. Finding the right passages.", "Now, given a question, which passages should we send?"], "Lesson 3: Finding the right passages")
add("bullets", ["The simplest search is keyword overlap.",
 "Turn the question into a set of words, and drop little words like the, is and my, which appear everywhere. These are called stop words.",
 "For each passage, count how many question words it shares.",
 "Sort by that score, and keep the top few. That's it. No model needed for this step."],
 ch="Keyword search", head="Keyword search in four steps",
 items=["Question to a set of words", "Drop stop words", "Score: shared words per passage", "Keep the top k"])
code("The search function", ["Words turns any text into a set of lowercase words, using a regular expression that keeps only letters.",
 "Stop is our small set of stop words.",
 "Search takes the question's words, minus the stop words.",
 "For each passage, the score is the size of the overlap: the ampersand means set intersection.",
 "Then we sort, best first, and return up to k I Ds, but only passages with a score above zero."],
 SEARCH, [], [{"hl": [0, 1, 2]}, {"hl": [4, 5, 6]}, {"hl": [8, 9]}, {"hl": [10, 11, 12, 13]}, {"hl": [14, 15]}], ch="The search function", run=False, maxh=6.2, y=-0.55)
worked(3, "three questions", "Search the handbook for three questions,\nincluding one it can't answer.", "what keyword search finds",
 ["Let's work through an example. Three questions, straight into our search function.",
  "Still no model. This is ordinary Python."])
code("Searching the handbook", ["First: when is lunch served?",
 "Second: can I use my phone at lunch?",
 "Third: where is the swimming pool?",
 "Here's the output. Lunch finds D one first, then D two, which also mentions lunch. The phone question finds D two first, then D one. And the swimming pool finds nothing at all: an empty list."],
 ["# DOCS, words, STOP, search as before"] + TRYS, ["['D1', 'D2']", "['D2', 'D1']", "[]"],
 [{"hl": [1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [3], "out": 99}], ch="Searching the handbook", stack=True, maxh=4.6, pre=["import re"] + DOCS + SEARCH)
add("table", ["Step by step, with the shared words.",
 "Lunch, served: D one shares both. D two shares lunch.",
 "Phone, use, lunch: D two shares phone? Not quite. D two says phones, with an s, and used, with a d. It only matched on lunch, plus be, which is a stop word. So it tied with D one, and won the tie on its I D.",
 "Swimming, pool: no passage shares a word, so we return nothing, and that's honest."],
 ch="Step by step", head="Step by step: shared words", cols=["Question", "Top passages", "Matched on"], widths=[4.4, 3.4, 4.4],
 rows=[["When is lunch served?", "D1, D2", "lunch, served"], ["Use my phone at lunch?", "D2, D1", "lunch only"], ["Swimming pool?", "none", "nothing"]])
add("bullets", ["That phone result shows the weakness of keyword search.",
 "It matches exact words. Phone doesn't match phones, borrow doesn't match borrowed, and ill doesn't match absent.",
 "Simple fixes help: lowercase everything, trim endings like s and ed, and add synonyms you know your users type.",
 "The bigger fix is meaning-based search, which the next slide explains."],
 ch="Limits of keywords", head="Where keyword search fails",
 items=["Exact words only", "phone ≠ phones, ill ≠ absent", "Fixes: trim endings, add synonyms", "Bigger fix: search by meaning"])
add("bullets", ["Search by meaning uses an embedding model. It turns each passage, and each question, into a list of numbers, a vector.",
 "Texts with similar meanings get vectors that point in similar directions. So ill and absent end up close together, even though they share no letters.",
 "You compute the passage vectors once, and store them. Each question needs just one new vector, and a quick comparison.",
 "Many apps combine both: keywords for exact names and numbers, and meaning for everything else. The rest of the pipeline stays exactly the same."],
 ch="Search by meaning", head="Search by meaning: embeddings",
 items=["Text to a vector of numbers", "Similar meaning, similar direction", "Store passage vectors once", "Often combined with keywords"])
add("bullets", ["How many passages should you send? That number is usually called k.",
 "Too few, and the one passage that answers the question may be just below the cut.",
 "Too many, and you pay for text nobody needed, and the right passage gets crowded by near misses.",
 "A good start is three to five short passages. Then test with real questions: if the right passage is often found in sixth or seventh place, raise k, or improve the search."],
 ch="How many passages", head="How many passages? Choosing k",
 items=["k: how many passages to send", "Too few: the answer may be cut", "Too many: cost and clutter", "Start with 3 to 5, then test"])
tips(["Result: the best few passages, by score", "Tip: return nothing rather than junk", "Tip: test search on its own first"],
 ["The result: a ranked list of the most promising passages.",
  "A tip. If nothing matches, return nothing. Sending unrelated passages invites a confused answer.",
  "Another tip. Test search on its own, before any model is involved. If the right passage isn't found, no prompt can fix that."])
mistakes(["Forgetting to drop stop words", "Sending too many passages", "Blaming the model for a search miss"],
 ["Three mistakes to avoid.", "First, forgetting stop words. Then every passage with the word the looks relevant.",
  "Second, sending too many passages, just in case.",
  "Third, blaming the model, when really the search never found the right passage."])
practice("A student asks 'Can I renew a book?'\nWhich passage should search find,\nand on which word?",
 "D4, the library rule. It shares\n'renewed'? No: only 'book' vs 'books'.\nTrim endings to match it.",
 ["Your turn.", "A student asks: can I renew a book? Which passage should search find? And would our keyword search find it?", "Pause and think.",
  "It should find D four, the library rule.", "But our search would miss it. D four says renewed and books, and the question says renew and book. Trimming endings like s and ed would fix it."], a_at=3)

# ---------------- Lesson 4
section(4, "Grounded Answers and Citations", "answer only from the passages",
 ["Lesson 4. Grounded answers, with citations.", "Now we hand the passages to the model, and tell it exactly how to use them."], "Lesson 4: Grounded answers and citations")
add("bullets", ["A grounded prompt has four parts.",
 "The passages, each inside a doc tag with its I D. Tags, as in Unit 3, keep the documents clearly apart from your instructions.",
 "An instruction to answer only from those passages, and to cite the I D of every passage it used.",
 "And permission to say: I don't know. Without that, a model may fill the gap from general knowledge, and it may sound confident."],
 ch="A grounded prompt", head="A grounded prompt",
 items=["Passages in <doc id=...> tags", "Answer only from them", "Cite the IDs used", "Allow 'I don't know'"])
code("The answer function", ["The system prompt: answer only from the documents. Cite the doc I D in brackets, like D three. If the answer isn't in the documents, say you don't know.",
 "Answer first calls our search.",
 "Then it wraps each passage in a doc tag, with its I D, one per line.",
 "The prompt is the documents, a blank line, and the question.",
 "And we send it, with the system prompt, and return the text."],
 ["# DOCS, search and text_of as before"] + ANSWER, [], [{"hl": [1, 2, 3, 4, 5]}, {"hl": [7, 8]}, {"hl": [9, 10, 11]}, {"hl": [12]}, {"hl": [13, 14, 15, 16, 17, 18]}],
 ch="The answer function", run=False, maxh=6.2, y=-0.55)
worked(4, "one answer, one gap", "Ask two questions: one the handbook\nanswers, and one it doesn't.", "grounded answers in action",
 ["Let's work through an example. Two questions through our answer function.",
  "One the handbook covers, and one it doesn't."])
api("Grounded answers", ["The first question: how long can I borrow books?",
 "The second: what colour is the school uniform?",
 "For each one, we print the question and the wrapped answer.",
 "First answer. You can borrow library books for two weeks, D four. You can renew them once at the front desk, D four.",
 "Second answer. I don't know, because neither document mentions the school uniform or its colour. They only cover trip permission forms, D eight, and science lab hours, D six."],
 ["# DOCS, search, text_of, answer"] + ASKS, [],
 [{"hl": [1]}, {"hl": [2]}, {"hl": [3, 4, 5]}, {"hl": [5], "out": 4}, {"hl": [5], "out": 99}],
 ch="Grounded answers", stack=True, maxh=5.0, pre=SETUP + TEXT + DOCS + SEARCH + ANSWER)
add("table", ["Step by step.",
 "How long can I borrow books? Search sent only D four, on the word books. The answer gave two weeks, renewable once, and cited D four for both facts.",
 "The uniform question matched D eight and D six, but only through the word school. The model read them, saw that neither was about uniforms, and said it didn't know. It even told us which passages it had been given.",
 "Both answers are useful. One gives the fact with its source. The other admits the gap, instead of inventing a uniform colour."],
 ch="Step by step", head="Step by step: grounded answers", cols=["Question", "Passages sent", "Answer"], widths=[4.4, 3.4, 4.4],
 rows=[["Borrow books?", "D4", "2 weeks, renew once [D4]"], ["Uniform colour?", "D8, D6", "I don't know"]])
add("bullets", ["Why do citations matter so much?",
 "A reader can check any claim, by opening the passage it cites.",
 "Your code can check them too, as we'll do at the end of this unit: every cited I D must be one that was actually sent.",
 "And when an answer is wrong, the citation tells you where to look: was the passage wrong, was search wrong, or did the model misread it?"],
 ch="Why citations", head="Why citations matter",
 items=["Readers can check claims", "Code can check the IDs", "Debugging: search, data or model?", "Trust you can verify"])
tips(["Result: answers tied to sources", "Tip: put documents before the question", "Tip: always allow 'I don't know'"],
 ["The result: answers tied to the exact passages they came from.",
  "A tip. Put the documents first and the question last. Models handle long documents best that way.",
  "Another tip. Always give the model permission to say it doesn't know. It's the single most important line in a grounded prompt."])
mistakes(["Mixing documents into the instructions", "No citation format", "Forbidding 'I don't know'"],
 ["Three mistakes to avoid.", "First, pasting documents straight into your instructions, with no tags. A document could even contain text that looks like an instruction.",
  "Second, asking for sources, but not saying in what format. Then your code can't check them.",
  "Third, demanding an answer every time. That's how you get confident guesses."])
practice("Search found nothing for a question.\nShould you still call the model?\nWhat should the app say?",
 "You can skip the call: reply that the\nhandbook doesn't cover it.",
 ["Your turn.", "Search found no passages at all for a question. Should you still call the model? And what should the app say?", "Pause and think.",
  "You can skip the model call entirely, which saves time and money.", "Your code can reply directly: the handbook doesn't seem to cover that, please ask the office."], a_at=3)

# ---------------- Lesson 5
section(5, "Search as a Tool", "let the model decide what to look up",
 ["Lesson 5. Search as a tool.", "So far, our code searched with the user's exact words. What if the model searched for itself?"], "Lesson 5: Search as a tool")
add("bullets", ["Our answer function searches once, with the user's own words. That's a problem when the words don't match the document.",
 "With tool use from Unit 5, we can give the model a search tool instead.",
 "Then the model writes its own queries. It can rephrase, use the words a handbook would use, or search twice for a question with two parts.",
 "Our code still runs every search, and decides what text the model sees. This is often called agentic retrieval."],
 ch="Why a search tool", head="Why give the model a search tool?",
 items=["One search with the user's words is fragile", "The model writes its own queries", "It can search more than once", "Your code still runs every search"])
code("The search tool", ["Search handbook wraps our search, with k equals three. If nothing matches, it says so. Otherwise it returns the passages in doc tags.",
 "The tool description says it's a keyword search, and asks for short queries, and a separate search for each topic. That tells the model how our search works.",
 "One required input: query.",
 "And the system prompt: use the handbook only, and cite doc I Ds like D three."],
 TOOLS, [], [{"hl": [0, 1, 2, 3, 4, 5]}, {"hl": [7, 8, 9, 10, 11]}, {"hl": [12, 13, 14, 15]}, {"hl": [16, 17, 18, 19]}],
 ch="The search tool", run=False, maxh=6.4, y=-0.55)
add("bullets", ["The rest is the same code as Unit 5.",
 "Run tool looks up the function by name, and returns its output, with an error flag.",
 "Ask loops: send the conversation with the tools, run any tool calls, send the results back, and stop when the model has finished, or after five rounds.",
 "And it prints a log line for every search, so we can see exactly what the model looked up."],
 ch="Same loop as Unit 5", head="The same loop as Unit 5",
 items=["run_tool: name to function", "ask: up to 5 rounds", "All results in one message", "A log line for every search"])
worked(5, "ill on homework day", "Ask: 'I was ill today, and my homework\nwas due today. What should I do?'", "a question with two parts",
 ["Let's work through an example. A worried student, with a question that has two parts.",
  "Notice that the word ill appears nowhere in our handbook."])
api("The model searches", ["The question: I was ill today, and my homework was due today. What should I do?",
 "We call ask, and print the wrapped answer.",
 "Here's the log. Six searches: late homework illness, absence missed work, extension, sick note, absent, and medical. The model kept rephrasing, trying the kind of words a handbook would use.",
 "And the answer. Because you were absent today, a parent needs to email the school office before nine, the same day, D three, so do that now if it hasn't been done. Hand in your homework as soon as possible, because late work loses ten percent per day, D five. And the handbook doesn't say anything about extensions, so ask your teacher whether the penalty can be waived."],
 ["# search_handbook, TOOLS, run_tool, ask"] + Q5, [],
 [{"hl": [1, 2]}, {"hl": [3]}, {"hl": [3], "out": 6}, {"hl": [3], "out": 99}],
 ch="The model searches", stack=True, maxh=6.4, y=-0.6, pre=SETUP + TEXT + DOCS + SEARCH + TOOLS + RUNT + ASKT)
add("table", ["Step by step.",
 "The first search, late homework illness, found D five, the homework rule, on the words late and homework.",
 "The word ill appears nowhere in the handbook. Absence missed work found nothing, because our search needs exact words. Then the model tried absent, which found D three, the absence rule.",
 "Extension, sick note and medical found nothing. So the model combined D three and D five, and honestly said the handbook doesn't cover extensions. A single search with the student's own words would have found only the homework rule."],
 ch="Step by step", head="Step by step: the model's searches", cols=["Search", "Found"], widths=[6.4, 5.8],
 rows=[["late homework illness", "D5"], ["absence missed work", "nothing"], ["absent", "D3"], ["extension, sick note, medical", "nothing"]])
tips(["Result: the model finds what one search missed", "Tip: describe how your search works", "Tip: log every query"],
 ["The result: the model found passages that a single search with the user's words would have missed.",
  "A tip. Tell the model how your search works in the tool description, like keyword search, use short queries.",
  "Another tip. Log every query. The log shows how users phrase things, and which searches find nothing."])
mistakes(["Letting the model see the whole database", "No round limit", "Trusting citations without checking"],
 ["Three mistakes to avoid.", "First, a tool that returns everything. Return a few passages, not the whole database.",
  "Second, no limit on rounds. A model that keeps searching should eventually stop and answer.",
  "Third, trusting citations without checking them. That's our final program."])
practice("When is one fixed search better than\na search tool?",
 "Simple, predictable questions: it's\nfaster and cheaper, with fewer calls.",
 ["Your turn.", "When would one fixed search, like our answer function, be better than a search tool?", "Pause and think.",
  "When questions are simple and predictable, like a search box over product names.", "One search and one model call is faster and cheaper than a loop with several rounds."], a_at=3)

# ---------------- Whole-unit example
section("", "The Whole Unit", "a handbook assistant",
 ["The whole unit, in one program.", "We'll finish with a handbook assistant whose citations are checked in code."], "The whole unit: a handbook assistant")
add("bullets", ["Here is the task. A school wants an assistant that answers questions about its handbook.",
 "It must answer only from the handbook, cite a passage for every answer, and say so when the handbook doesn't cover something.",
 "The model searches with a tool, as in lesson 5, and our search must handle word endings like phone and phones.",
 "And our code checks every answer: did it cite something, and does every cited I D really exist?"],
 ch="The task", head="The task: a handbook assistant",
 items=["Answer only from the handbook", "Cite a passage every time", "Say when it isn't covered", "Better search; check citations in code"])
code("Checking citations", ["Check finds every I D in square brackets, like D one, with a regular expression.",
 "Bad is the set of cited I Ds that don't exist in our handbook.",
 "No citation at all gives one message. Bad I Ds give another. Otherwise, ok.",
 "Let's test it with three made-up replies, before any model is involved.",
 "Here's the output. A real I D: ok. D nine, which doesn't exist: bad. And a reply with no citation at all: no citation."],
 ["# DOCS as before", "import re"] + CHECKF + [""] + CHECKT, ["ok", "bad: {'D9'}", "no citation"],
 [{"hl": [2, 3, 4]}, {"hl": [5]}, {"hl": [6, 7, 8]}, {"hl": [10, 11, 12]}, {"hl": [12], "out": 99}],
 ch="The handbook assistant", stack=True, maxh=5.6, pre=DOCS)
add("table", ["Before the final run, a confession. When we first tested this assistant, one question failed.",
 "We asked: can I keep my phone during class? The model searched seven times: phone class, cell phone, electronic devices, and more.",
 "Every search came back empty. So it answered honestly: it couldn't find a rule, and suggested asking a teacher. And our check said: no citation.",
 "But the rule is right there, in D two. The problem was our search. The handbook says phones, with an s, and our keyword search never matched phone to phones."],
 ch="A failed test", head="A test that failed", cols=["What happened", "Detail"], widths=[5.0, 7.2],
 rows=[["Question", "Can I keep my phone during class?"], ["Searches", "7, all empty"], ["Answer", "Honest: no rule found"], ["Real cause", "phone vs phones in D2"]])
code("Trimming word endings", ["So we improve words. For each word, we check three endings: i n g, e d, and s.",
 "If the word ends with one, and is long enough that something meaningful is left, we trim the ending, and stop checking.",
 "Then we add the trimmed word to the set.",
 "Two quick tests.",
 "Here's the output. Phones are used gives: are, phone, used. And I borrowed two books gives: book, borrow, i, two. Used stays used, because trimming it would leave too little. Now phone matches phones, and borrow matches borrowed."],
 ["import re"] + STEM + [""] + STEMT, ["['are', 'phone', 'used']", "['book', 'borrow', 'i', 'two']"],
 [{"hl": [2, 3, 4, 5]}, {"hl": [6, 7, 8, 9]}, {"hl": [10, 11]}, {"hl": [13, 14]}, {"hl": [14], "out": 99}],
 ch="Trimming word endings", stack=True, maxh=5.8)
api("The handbook assistant", ["Now the real run, with the improved search. The phone question that failed, and a question the handbook can't answer.",
 "Each goes through ask, then check, and we print the question, the check result, and the wrapped answer.",
 "First question. One search, phone class, which now matches phones. The check says ok. The answer: no, you can't keep it with you during class. Phones have to be switched off and left in your locker during lessons, D two. You're allowed to use it at lunch, D two.",
 "Second question. Six searches: head teacher, headteacher, principal, staff contacts, leadership team, and head. All empty. The check says no citation. And the answer says it couldn't find the head teacher's name in the handbook, and that the school office or website should be able to tell you."],
 ["# DOCS, better search, tools, ask, check"] + CHECK, [],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5, 6]}, {"hl": [6], "out": 6}, {"hl": [6], "out": 99}],
 ch="The handbook assistant: a run", stack=True, maxh=6.2, y=-0.6, pre=SETUP + TEXT + DOCS + STEM + SEARCH[3:] + TOOLS + RUNT + ASKT + CHECKF)
add("table", ["Step by step.",
 "The phone question, which failed before, now needs just one search, because phone matches phones. It cites D two, which exists, so the check says ok.",
 "The head teacher question: six different searches, all empty, and an answer with no citation.",
 "And no citation, together with an honest I don't know, is exactly the right result. The model didn't borrow a name from general knowledge. Your app can show that answer as it is."],
 ch="Step by step", head="Step by step: two questions", cols=["Question", "Searches", "Check"], widths=[5.6, 3.2, 3.4],
 rows=[["Phone during class?", "1", "ok"], ["Head teacher?", "6, all empty", "no citation"]])
add("bullets", ["What should the app do with each check result?",
 "Ok: show the answer, with the cited passages underneath, so the student can read the original rule.",
 "Bad I D: never show it as it is. Ask the model again, or fall back to a safe reply.",
 "No citation: that's fine when the answer is I don't know. Otherwise, treat it like a bad I D. And a stricter check could also confirm that each cited passage was actually returned by a search in this conversation."],
 ch="Acting on the check", head="Acting on the check",
 items=["ok: show answer + passages", "bad ID: retry or safe reply", "no citation: fine only for 'I don't know'", "Stricter: cited IDs were searched"])
add("table", ["Let's connect the program to the lessons.",
 "The handbook holds facts the model could never know: lesson 1.",
 "It's split into passages, one rule each, with I Ds: lesson 2.",
 "Keyword search finds the best passages: lesson 3.",
 "Doc tags, citations, and permission to say I don't know: lesson 4.",
 "And the model searches with a tool, while our code checks its citations: lesson 5."],
 ch="Where each part came from", head="Where each part came from", cols=["Part of the program", "Lesson"], widths=[8.6, 3.6],
 rows=[["Private handbook facts", "1"], ["Passages with IDs", "2"], ["Keyword search", "3"], ["Doc tags, citations, 'don't know'", "4"], ["Search tool + citation check", "5"]])
add("bullets", ["How do you test a retrieval app? In two layers.",
 "First, test search alone. Write questions, each with the passage that should be found, and check it's in the top few. No model needed, so it's fast and free.",
 "Then test answers: questions the documents cover, questions they don't, and questions with two parts. Check every citation, and that uncovered questions get I don't know.",
 "Run both every time you change the passages, the search, or the prompt."],
 ch="Testing retrieval", head="Testing a retrieval app",
 items=["Test search alone: right passage found?", "Test answers: covered and uncovered", "Check every citation", "Re-run after every change"])
add("bullets", ["How could you grow this assistant?",
 "Load the handbook from real files, split by heading, with the file name in each I D.",
 "Trim word endings, or add meaning-based search, so ill finds absent.",
 "Show the cited passages under each answer.",
 "And in the next unit, we'll take the loop you've been using, and turn it into a real agent: one that plans, takes several steps, and works toward a goal."],
 ch="Going further", head="Going further",
 items=["Real files, split by heading", "Better search: endings, meaning", "Show cited passages", "Next unit: the agent loop"])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Models don't know your documents, so bring the text to them.",
 "Split documents into passages that make sense alone, each with an I D.",
 "Search for the best few passages, and send nothing rather than junk.",
 "Ground the prompt: doc tags, answer only from them, cite I Ds, allow I don't know.",
 "And let the model search with a tool, while your code checks every citation."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["Bring your text to the model", "Passages with IDs", "Search: best few, or none", "Tags, citations, 'don't know'", "Search tool + checked citations"])
practice("Your assistant cites [D4] for a lunch\nquestion. The check says ok. Is the\nanswer right?",
 "Not necessarily: D4 exists, but it's\nabout books. Check what was searched.",
 ["One last question.", "Your assistant answers a lunch question, and cites D four. Our check says ok. Is the answer right?", "Pause and think.",
  "Not necessarily. D four exists, so the check passes, but it's about library books, not lunch.", "That's why a stricter check compares the citation with the passages actually returned for this question, and why people should be able to read the source."], a_at=3)
add("outro", ["That's Unit 6. Your app can now answer from your own documents: split them into passages, search for the right ones, ground the prompt, and check the citations.",
 "Try it yourself: add three rules from your own school or club to the handbook, and ask questions about them. Then find a question that keyword search misses, and fix it by trimming word endings, or adding a synonym.",
 "And notice the pattern again. The model decides what to search for, and your code decides what it can see, and checks what it says.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 7, the agent loop: turning everything so far into an agent that plans, takes several steps, and works toward a goal. See you there."], next="Next: Unit 7, The Agent Loop")

load_api(S, META["slug"])
if __name__ == "__main__":
    import sys
    if "capture" in sys.argv: capture(S, META["slug"], redo=sys.argv[sys.argv.index("capture") + 1:])
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), s["head"], l)
