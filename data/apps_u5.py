from apps_common import COURSE, UNITS, helpers, verify, load_api, capture
META = dict(
 slug="apps_u5", course=COURSE, unit_no=5, unit=UNITS[4], units=UNITS,
 title="Building AI Apps and Agents, Unit 5: Tool Use, Letting Claude Call Your Python Functions",
 summary="Let the model use your code. A language model can't see your data or today's stock, but it can ask your program to run a function and use the result. In this unit you see, with real replies from Claude, the whole tool use cycle: describe a tool with a name, a description and an input schema, read the tool_use block the model sends back, run your own Python function, and return a tool_result so the model can answer. Then give the model several tools and let it choose, handle several calls and several rounds, report errors with is_error, and keep actions safe with checks and human approval. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program, a school library assistant that searches the catalog and reserves an available book. Every program shown was run against the real API, and the replies on screen are real replies.",
 prev="Building AI Apps and Agents, Unit 4: Structured Output: Data, Not Just Text", next="Building AI Apps and Agents, Unit 6: Retrieval: Answering from Your Documents",
 tags="Claude tool use, function calling, Claude API tools, tool_use, tool_result, Anthropic API, AI agents tools, LLM function calling Python, Python AI app, Anthropic Python SDK, AI apps course, AI agents course, Sigma AI Academy",
 hashtags="#AI #ClaudeAPI #AIAgents",
 thumb=("AI APPS & AGENTS  ·  UNIT 5", "TOOL", "USE", "the model calls your code"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def api(*a, **k):
    k["api"] = True; code(*a, **k)

SETUP = ["import anthropic, textwrap", "client = anthropic.Anthropic()", 'MODEL = "claude-opus-5-5"']
SYS = ['SYS = "Plain text. At most 2 sentences."']
TEXT = ["def text_of(r):",
 '    return "".join(b.text for b in r.content',
 '                   if b.type == "text")']
NOTOOL = ['q = ("How many notebooks does our school "',
 '     "shop have in stock right now?")',
 "r = client.messages.create(",
 "    model=MODEL, max_tokens=1000,",
 "    system=SYS,",
 '    messages=[{"role": "user", "content": q}])',
 "print(textwrap.fill(text_of(r), 44))"]
QQ = ['q = ("How many notebooks does our school "', '     "shop have in stock right now?")']
STOCKF = ['STOCK = {"pencil": 120, "notebook": 8,',
 '         "ruler": 0}',
 "",
 "def get_stock(item):",
 "    n = STOCK.get(item)",
 "    if n is None:",
 '        return "Error: no such item"',
 "    return str(n)"]
STOCKT = ["STOCK_TOOL = {",
 '  "name": "get_stock",',
 '  "description": ("How many of an item "',
 '      "the school shop has in stock."),',
 '  "input_schema": {',
 '    "type": "object",',
 '    "properties": {',
 '      "item": {"type": "string",',
 '        "description": "singular noun"}},',
 '    "required": ["item"]}}']
CALL1 = ["r = client.messages.create(",
 "    model=MODEL, max_tokens=1000,",
 "    system=SYS, tools=[STOCK_TOOL],",
 '    messages=[{"role": "user", "content": q}])',
 "print(r.stop_reason)",
 "for b in r.content:",
 '    if b.type == "tool_use":',
 "        print(b.name, b.input)"]
ROUND = ['msgs = [{"role": "user", "content": q}]',
 "r = client.messages.create(",
 "    model=MODEL, max_tokens=1000,",
 "    system=SYS, tools=[STOCK_TOOL],",
 "    messages=msgs)",
 'msgs.append({"role": "assistant",',
 '             "content": r.content})',
 "results = []",
 "for b in r.content:",
 '    if b.type == "tool_use":',
 '        out = get_stock(b.input["item"])',
 '        results.append({"type": "tool_result",',
 '            "tool_use_id": b.id,',
 '            "content": out})',
 'msgs.append({"role": "user",',
 '             "content": results})',
 "r = client.messages.create(",
 "    model=MODEL, max_tokens=1000,",
 "    system=SYS, tools=[STOCK_TOOL],",
 "    messages=msgs)",
 "print(r.stop_reason)",
 "print(textwrap.fill(text_of(r), 44))"]
PRICEF = ['PRICE = {"pencil": 0.5, "notebook": 2.25,',
 '         "ruler": 1.2}',
 "",
 "def get_price(item):",
 "    p = PRICE.get(item)",
 "    if p is None:",
 '        return "Error: no such item"',
 '    return f"${p:.2f}"',
 "",
 "PRICE_TOOL = {",
 '  "name": "get_price",',
 '  "description": "Price of one item.",',
 '  "input_schema": {',
 '    "type": "object",',
 '    "properties": {',
 '      "item": {"type": "string"}},',
 '    "required": ["item"]}}',
 "TOOLS = [STOCK_TOOL, PRICE_TOOL]"]
RUNT = ['FUNCS = {"get_stock": get_stock,',
 '         "get_price": get_price}',
 "",
 "def run_tool(b):",
 "    f = FUNCS.get(b.name)",
 "    if f is None:",
 '        return "Error: unknown tool", True',
 "    out = f(**b.input)",
 '    return out, out.startswith("Error")']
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
 '            print(">", b.name, b.input)',
 '            res.append({"type": "tool_result",',
 '                "tool_use_id": b.id,',
 '                "content": out,',
 '                "is_error": err})',
 '        msgs.append({"role": "user",',
 '                     "content": res})',
 '    return "Stopped: too many rounds."']
Q2 = ['q = ("I need 10 notebooks and a ruler. "',
 '     "Can I get them, and what would it "',
 '     "cost?")',
 "print(textwrap.fill(ask(q), 44))"]
Q3 = ['q = "Do you sell glue sticks? How much?"',
 "print(textwrap.fill(ask(q), 44))"]
LIB = ["import anthropic, json, textwrap",
 "client = anthropic.Anthropic()",
 'MODEL = "claude-opus-5-5"',
 "BOOKS = [",
 ' {"id": 1, "title": "Volcano Science",',
 '  "topic": "volcanoes", "copies": 0},',
 ' {"id": 2, "title": "Fire Mountains",',
 '  "topic": "volcanoes", "copies": 2},',
 ' {"id": 3, "title": "Ocean Giants",',
 '  "topic": "oceans", "copies": 1}]',
 "RESERVED = []",
 "",
 "def search_books(topic):",
 "    hits = [b for b in BOOKS",
 '            if topic.lower() in b["topic"]]',
 "    return json.dumps(hits)",
 "",
 "def reserve(book_id, student):",
 "    book = next((b for b in BOOKS",
 '                 if b["id"] == book_id), None)',
 '    if book is None or book["copies"] == 0:',
 '        return "Error: not available"',
 '    book["copies"] -= 1',
 '    RESERVED.append((student, book["title"]))',
 '    return "Reserved: " + book["title"]']
LIBT = ["TOOLS = [",
 ' {"name": "search_books",',
 '  "description": ("Find library books on "',
 '     "a topic. Returns id, title, copies."),',
 '  "input_schema": {"type": "object",',
 '   "properties": {',
 '     "topic": {"type": "string"}},',
 '   "required": ["topic"]}},',
 ' {"name": "reserve",',
 '  "description": ("Reserve one copy of a "',
 '     "book for a student. Only for books "',
 '     "with copies > 0."),',
 '  "input_schema": {"type": "object",',
 '   "properties": {',
 '     "book_id": {"type": "integer"},',
 '     "student": {"type": "string"}},',
 '   "required": ["book_id", "student"]}}]',
 'FUNCS = {"search_books": search_books,',
 '         "reserve": reserve}',
 'SYS = ("You help students at a school "',
 '       "library. Plain text, 2 sentences.")']
LRUN = ['q = ("I\'m Leo. I need a book about "',
 '     "volcanoes for my science project. "',
 '     "Please reserve one that\'s available.")',
 "print(textwrap.fill(ask(q), 44))",
 "print(RESERVED)"]

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Building A I Apps and Agents, Unit 5: tool use.",
 "A language model knows a lot, but it only knows what was in its training data and in your prompt. It can't see your shop's stock, your school's library, or today's weather. Tool use changes that. You describe functions to the model, and when it needs one, it asks your program to run it. Your code stays in control, and the model gets real, fresh facts.",
 "First, why a model needs tools.",
 "Then, how to describe a tool.",
 "The full round trip: tool use, then tool result.",
 "Several tools, several calls, and several rounds.",
 "And errors and safety, because tools can do real things.",
 "After each lesson, we work through an example together, step by step. And every program in this video was run against the real A P I, so the replies you see are real replies."],
 ch="Introduction", course=COURSE, unit="Unit 5: Tool Use",
 topics=["1  Why models need tools", "2  Describing a tool", "3  The round trip", "4  Several tools and rounds", "5  Errors and safety"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Why Models Need Tools", "facts the model can't know",
 ["Lesson 1. Why models need tools.", "Let's start with a question the model simply can't answer on its own."], "Lesson 1: Why models need tools")
add("bullets", ["A model's knowledge comes from training, which stopped at some date. It has never seen your private data.",
 "So it can't know live facts, like stock levels, prices, or the time right now.",
 "It also can't take actions. It can't save a file, send a message, or reserve a book. It can only write text.",
 "Tools solve both problems. A tool is a function in your program that the model is allowed to ask for. The model decides when it needs it, and your code actually runs it."],
 ch="What models can't do", head="What a model can't do alone",
 items=["See your private data", "Know live facts: stock, prices, time", "Take actions in the world", "Tools: functions the model can request"])
add("flow", ["Here is the whole cycle, which we'll build in this unit.",
 "One. You send a question, together with descriptions of your tools.",
 "Two. The model replies with a tool use request: the name of a tool, and its inputs.",
 "Three. Your code runs the real function.",
 "Four. You send the result back, and the model writes the final answer."],
 ch="The cycle", head="The tool use cycle",
 steps=["Question + tool descriptions", "Model: tool_use request", "Your code runs it", "tool_result, then the answer"], at=[1, 2, 3, 4], note=False)
add("table", ["What kinds of tools do apps use? Three big families.",
 "Lookup tools read data: stock levels, a student's timetable, a product page, the weather.",
 "Calculation tools do exact work that a model might get slightly wrong: big sums, dates, unit conversions.",
 "And action tools change something: reserve a book, add a calendar event, send a message. These need the most care, as we'll see in lesson 5."],
 ch="Kinds of tools", head="Three kinds of tools", cols=["Kind", "Examples"], widths=[3.6, 8.6],
 rows=[["Lookup", "Stock, timetable, weather, prices"], ["Calculation", "Exact sums, dates, conversions"], ["Action", "Reserve, add event, send message"]])
worked(1, "a question with no tool", "Ask how many notebooks the school shop\nhas in stock, with no tools at all.", "what the model says without data",
 ["Let's work through an example. We'll ask about the school shop's stock, without giving the model any tools.",
  "Watch what an honest model does when it doesn't have the data."])
api("No tools", ["Text of is a small helper that joins the text blocks of a reply. And SYS asks for plain text, in at most two sentences.",
 "The question: how many notebooks does our school shop have in stock right now?",
 "We send it with no tools.",
 "Here's the reply. I don't have access to your school shop's inventory, so I can't tell you how many notebooks are in stock. The shop staff or your school office should be able to give you a current count."],
 ["# client, MODEL and textwrap as before"] + SYS + TEXT + NOTOOL, [],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8, 9, 10]}, {"hl": [11], "out": 99}],
 ch="No tools", stack=True, maxh=5.8, pre=SETUP)
add("table", ["Step by step.",
 "The model knew what we were asking.",
 "But it had no way to see the shop's data, and it said so, instead of inventing a number.",
 "That's good behavior. And it's exactly the gap a tool fills."],
 ch="Step by step", head="Step by step: no data, no answer", cols=["Question", "Without tools"], widths=[6.0, 6.2],
 rows=[["Understood the question?", "Yes"], ["Knew the stock?", "No: no access"], ["Made up a number?", "No"]])
tips(["Result: some facts need your program", "Tip: tools for live or private data", "Tip: tools for actions"],
 ["The result: some facts can only come from your program.",
  "A tip. Use a tool whenever the answer depends on live or private data.",
  "Another tip. Use a tool whenever the app must do something, not just say something."])
mistakes(["Pasting all your data into every prompt", "Expecting the model to know live facts", "Thinking the model runs your code"],
 ["Three mistakes to avoid.", "First, pasting all your data into every prompt. It's slow and costly, and it doesn't scale. Tools fetch just what's needed.",
  "Second, expecting the model to know live facts from training.",
  "Third, thinking the model runs your code. It never does. It only asks. Your program decides whether, and how, to run anything."])
practice("Which of these needs a tool?\nA) Explain photosynthesis\nB) Today's lunch menu at your school",
 "B: it's live, local data.\nA is general knowledge.",
 ["Your turn.", "Which one needs a tool? A: explain photosynthesis. Or B: today's lunch menu at your school.", "Pause and think.",
  "B.", "Today's menu is live, local data that the model has never seen. Photosynthesis is general knowledge from training."], a_at=3)

# ---------------- Lesson 2
section(2, "Describing a Tool", "name, description, input schema",
 ["Lesson 2. Describing a tool.", "The model can't read your Python code. It only sees the description you give it."], "Lesson 2: Describing a tool")
add("bullets", ["A tool description has three parts.",
 "A name, which your code will use to find the right function.",
 "A description, in plain words: what the tool does, and when to use it. This is the most important part, because it's how the model decides.",
 "And an input schema. That's a JSON schema, exactly like Unit 4, describing the inputs the tool needs."],
 ch="Three parts", head="A tool has three parts",
 items=["name: how your code finds it", "description: what and when", "input_schema: a JSON schema", "You pass a list of them as tools="])
code("The function", ["First, the real function. Stock is a small dictionary: one hundred twenty pencils, eight notebooks, and zero rulers.",
 "Get stock looks up an item. If the item isn't there, it returns an error message. Otherwise it returns the number, as a string, because tool results are sent as text."],
 STOCKF, [], [{"hl": [0, 1]}, {"hl": [3, 4, 5, 6, 7]}], ch="The function", run=False, stack=True)
code("The tool description", ["And here is its description for the model. The name is get stock.",
 "The description says: how many of an item the school shop has in stock.",
 "The input schema says the tool takes an object, with one property, item, a string. Its own description adds: a singular noun, so the model sends notebook, not notebooks.",
 "And item is required."],
 STOCKT, [], [{"hl": [1]}, {"hl": [2, 3]}, {"hl": [4, 5, 6, 7, 8]}, {"hl": [9]}], ch="The tool description", run=False, stack=True)
add("bullets", ["What makes a good tool description? Think about how the model chooses.",
 "It reads the user's request, then every tool's description, and asks itself: does one of these help?",
 "So say clearly what the tool returns, and when it is the right one to use, especially if two tools sound alike.",
 "And keep each tool focused on one job. Two small, clear tools are easier to choose between than one big tool with many options."],
 ch="Good descriptions", head="Writing good descriptions",
 items=["Say what the tool returns", "Say when to use it", "Tell similar tools apart", "One job per tool"])
add("bullets", ["One more option, connected to Unit 4: strict tool use.",
 "If you add strict, true, to a tool, the A P I guarantees that the inputs the model sends match your input schema exactly. The right keys, the right types, nothing extra.",
 "For that, the schema must set additional properties to false, just like the structured output schemas in Unit 4.",
 "It's a good habit for any tool where a wrong type could cause trouble, like an integer I D that arrives as text."],
 ch="Strict tool use", head="strict: true for exact inputs",
 items=["Add 'strict': True to a tool", "Inputs always match the schema", "Needs additionalProperties: false", "Useful when types really matter"])
worked(2, "the model asks for a tool", "Ask the same stock question, this time\nwith tools=[STOCK_TOOL]. Print the\nstop reason and the tool request.", "the first half of the cycle",
 ["Let's work through an example. The same question, but now the model knows about get stock.",
  "We'll look at exactly what comes back."])
api("Asking with a tool", ["We pass tools equals a list with our stock tool.",
 "Then we print the stop reason.",
 "And for each block in the reply, if it's a tool use block, we print its name and its input.",
 "Here's the result. The stop reason is tool use.",
 "And the request: get stock, with item notebook."],
 ["# client, MODEL, SYS, q, STOCK_TOOL"] + CALL1, [],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5]}, {"hl": [6, 7, 8]}, {"hl": [5], "out": 1}, {"hl": [8], "out": 99}],
 ch="Asking with a tool", stack=True, maxh=5.4, pre=SETUP + SYS + QQ + STOCKT)
add("table", ["Step by step.",
 "The stop reason is tool use. That means: I'm not finished, I need a tool first.",
 "The tool use block names the tool, get stock.",
 "And the input is item, notebook. Singular, as our description asked.",
 "Notice what didn't happen: nothing ran yet. The model only asked."],
 ch="Step by step", head="Step by step: the request", cols=["Part", "Value"], widths=[5.4, 6.8],
 rows=[["stop_reason", "tool_use"], ["Tool name", "get_stock"], ["Input", "{'item': 'notebook'}"], ["Anything run yet?", "No: the model only asked"]])
tips(["Result: the model asks, with exact inputs", "Tip: write descriptions for a newcomer", "Tip: describe each input, with examples"],
 ["The result: the model asks for a tool, with inputs that match the schema.",
  "A tip. Write each description as if for a new colleague: what the tool does, and when to use it.",
  "Another tip. Describe each input too, with a format or an example, like singular noun."])
mistakes(["Vague names like 'tool1'", "Descriptions that don't say when to use it", "Forgetting 'required'"],
 ["Three mistakes to avoid.", "First, vague names, like tool one. The name is part of the description.",
  "Second, descriptions that say what a tool is, but not when to use it.",
  "Third, forgetting required. Then the model may call the tool with no inputs at all."])
practice("Describe a tool that returns today's\nweather for a city. What inputs?",
 "name: get_weather; input: city (string),\nrequired; description says when to use it.",
 ["Your turn.", "You want a tool that returns today's weather for a city. What would you put in its description?", "Pause and think.",
  "Name: get weather. Description: today's weather for a city, use it when the user asks about current weather.", "And one required input, city, a string."], a_at=3)

# ---------------- Lesson 3
section(3, "The Round Trip", "tool_use, then tool_result",
 ["Lesson 3. The round trip.", "Now let's finish the cycle: run the function, send the result back, and get the answer."], "Lesson 3: The round trip")
add("bullets", ["To finish the cycle, you send a second request. It contains the whole conversation so far.",
 "First the user's question. Then the assistant's reply, exactly as it came back, including its tool use block.",
 "Then a new user message containing a tool result block. It has the tool use I D, which links the result to the request, and the content, the function's output.",
 "The model reads the result, and writes its answer."],
 ch="The second request", head="Sending the result back",
 items=["Resend the whole conversation", "Include the assistant reply as it was", "Add a tool_result with the tool_use_id", "The model then answers"])
add("table", ["Here's what the conversation looks like by the end, message by message.",
 "First, the user's question, as plain text.",
 "Second, the assistant's reply, which holds the tool use block, with its I D, name and input.",
 "Third, a user message again. But this one holds a tool result block, not text typed by a person.",
 "So tool results travel in user messages, because they come from your side of the conversation."],
 ch="The messages", head="The conversation, message by message", cols=["Role", "Content"], widths=[3.4, 8.8],
 rows=[["user", "The question (text)"], ["assistant", "tool_use: id, name, input"], ["user", "tool_result: tool_use_id, content"], ["assistant", "The final answer (text)"]])
worked(3, "notebooks in stock", "Run get_stock for the model's request\nand send the result back, to get the\nfinal answer.", "the full cycle, in code",
 ["Let's work through an example. The complete round trip, in one program.",
  "Two requests to the model, and one function call in between."])
api("The full round trip", ["Msgs starts with the question. The first request sends it, with the stock tool.",
 "We append the assistant's reply to msgs, exactly as it came back.",
 "For each tool use block, we call our real get stock function with the item.",
 "And we build a tool result, with the same I D, and the output.",
 "The results go back as a new user message.",
 "Then the second request, with the whole conversation.",
 "Here's the result. The second reply has stop reason end turn. The model is finished.",
 "And the answer: the school shop has eight notebooks in stock right now. That number came from our dictionary, through our function."],
 ["# client, MODEL, SYS, q, get_stock, tool"] + ROUND, [],
 [{"hl": [1, 2, 3, 4, 5]}, {"hl": [6, 7]}, {"hl": [9, 10, 11]}, {"hl": [12, 13, 14]}, {"hl": [15, 16]}, {"hl": [17, 18, 19, 20]}, {"hl": [21], "out": 1}, {"hl": [22], "out": 99}],
 ch="The full round trip", stack=True, maxh=6.6, y=-0.6, pre=SETUP + SYS + TEXT + QQ + STOCKF + STOCKT)
add("table", ["Step by step. Two requests, one function call.",
 "Request one: the question went in, and a tool use request came out: get stock, notebook.",
 "Our code ran get stock, which returned eight.",
 "Request two: the conversation plus the tool result went in, and the final answer came out, with stop reason end turn."],
 ch="Step by step", head="Step by step: the round trip", cols=["Step", "In", "Out"], widths=[2.6, 4.6, 5.0],
 rows=[["Request 1", "Question + tool", "tool_use: notebook"], ["Your code", "get_stock('notebook')", "'8'"], ["Request 2", "History + tool_result", "end_turn: the answer"]])
add("bullets", ["A detail worth knowing: what should a tool return?",
 "Tool results are sent as text. A number, a short sentence, or JSON text for anything with structure, like a list of books.",
 "Keep results small and focused. Return the three matching books, not the whole catalog. Everything you return is read by the model, and costs tokens.",
 "And make results clear on their own. Eight is fine for a stock count. For anything complex, label the values, so the model can't mix them up."],
 ch="What tools return", head="What should a tool return?",
 items=["Text: a number, a sentence, or JSON", "Small and focused results", "Everything returned costs tokens", "Label complex values"])
tips(["Result: answers based on real data", "Tip: always match tool_use_id", "Tip: send the assistant reply unchanged"],
 ["The result: an answer based on real data from your program.",
  "A tip. Always copy the tool use I D into the tool result. That's how the model matches them.",
  "Another tip. Send the assistant's reply back unchanged, including any thinking blocks. Don't rebuild or trim it."])
mistakes(["Sending the result without the request", "Mismatched or missing IDs", "Forgetting tools= on the second request"],
 ["Three mistakes to avoid.", "First, sending the tool result without the assistant message that requested it. The A P I rejects that.",
  "Second, a missing or mismatched tool use I D.",
  "Third, leaving out the tools on the second request. The model needs them to understand the conversation, and to ask for more."])
practice("After your tool_result, the reply has\nstop_reason 'tool_use' again. Why?",
 "The model needs another tool call.\nRun it and send that result too.",
 ["Your turn.", "You sent a tool result, and the next reply has stop reason tool use, again. What does that mean?", "Pause and think.",
  "The model needs another tool call before it can answer.", "So you run that one too, and send another result. That's the idea behind the next lesson."], a_at=3)

# ---------------- Lesson 4
section(4, "Several Tools and Rounds", "let the model choose",
 ["Lesson 4. Several tools, and several rounds.", "Real apps have more than one tool, and some questions need more than one step."], "Lesson 4: Several tools and rounds")
add("bullets", ["You can pass a list of many tools. The model reads every description, and picks what it needs.",
 "In one reply it may ask for several tool calls at once. You run them all, and send all the results back together, in one user message.",
 "Sometimes it needs a second round, because the first results raise a new question.",
 "So instead of exactly two requests, your code repeats: send, run the tools, send the results, until the stop reason is no longer tool use. With a limit on rounds, for safety."],
 ch="Many tools", head="Many tools, many calls",
 items=["Pass a list of tools", "Several tool_use blocks in one reply", "All results in one user message", "Repeat until no more tool_use"])
code("A second tool", ["Here's a second tool. Price is a dictionary of prices, and get price returns the price as dollars and cents, or an error.",
 "The tool description is shorter, because it's simple: price of one item, with one required input.",
 "And tools is now a list of both."],
 PRICEF, [], [{"hl": [0, 1, 3, 4, 5, 6, 7]}, {"hl": list(range(9, 17))}, {"hl": [17]}], ch="A second tool", run=False, stack=True, maxh=5.8)
code("Running any tool", ["Funcs maps each tool name to its Python function.",
 "Run tool takes a tool use block. If the name is unknown, it returns an error.",
 "Otherwise it calls the function with the inputs, using two stars to pass them as keyword arguments.",
 "It returns the output, and whether it's an error, which is true when the text starts with Error."],
 RUNT, [], [{"hl": [0, 1]}, {"hl": [3, 4, 5, 6]}, {"hl": [7]}, {"hl": [8]}], ch="Running any tool", run=False, stack=True)
code("The ask loop", ["And here's ask, which handles any number of rounds.",
 "It loops at most five times.",
 "Each time, it sends the conversation with all the tools. If the stop reason isn't tool use, the model is finished, so we return its text.",
 "Otherwise, we append the reply, run every tool use block, and print a log line for each one, so we can watch.",
 "Each result carries the I D, the output, and is error.",
 "All results go back in one user message, and the loop goes round again.",
 "If five rounds aren't enough, we stop, rather than looping forever."],
 ["# client, MODEL, SYS, TOOLS, run_tool"] + ASKT, [],
 [{"hl": [1, 2]}, {"hl": [3]}, {"hl": [4, 5, 6, 7, 8, 9]}, {"hl": [10, 11, 12, 13, 14, 15, 16]}, {"hl": [17, 18, 19, 20]}, {"hl": [21, 22]}, {"hl": [23]}],
 ch="The ask loop", run=False, maxh=6.6, y=-0.6)
add("bullets", ["Notice two different patterns.",
 "Parallel calls: when the model already knows everything it needs to ask, it requests several tools in one reply. That's fast, because it's one round.",
 "Sequential calls: when one answer decides the next question, the model must wait. First search for a book, then reserve the one that's free.",
 "Our ask loop handles both patterns, so you don't need to know in advance which one the model will use."],
 ch="Parallel or sequential", head="Parallel and sequential calls",
 items=["Parallel: several calls in one reply", "Sequential: one result decides the next", "One loop handles both", "Fewer rounds, faster answers"])
worked(4, "notebooks and a ruler", "Ask: I need 10 notebooks and a ruler.\nCan I get them, and what would it cost?", "stock and price, together",
 ["Let's work through an example. A question that needs both tools: stock, and price, for two items.",
  "The log lines will show us exactly what the model asked for."])
api("Two tools at work", ["The question: I need ten notebooks and a ruler. Can I get them, and what would it cost?",
 "We call ask, and print the wrapped answer.",
 "First, the log. Four calls, all in one reply: get stock for notebook, get stock for ruler, get price for notebook, and get price for ruler.",
 "And the answer. No, you can't get the full order: the shop has only eight notebooks, at two dollars twenty five each, eighteen dollars for all eight, and no rulers in stock. If everything had been available, the whole order would have cost twenty three dollars seventy. Every number there came from our tools, and the model did the arithmetic."],
 ["# everything above, as before"] + Q2, [],
 [{"hl": [1, 2, 3]}, {"hl": [4]}, {"hl": [4], "out": 4}, {"hl": [4], "out": 99}],
 ch="Two tools at work", stack=True, maxh=5.6, pre=SETUP + SYS + TEXT + STOCKF + STOCKT + PRICEF + RUNT + ASKT)
add("table", ["Step by step.",
 "In its first reply, the model asked for four tool calls at once: the stock and the price of both items.",
 "Our loop ran all four, and sent the four results back together.",
 "Then the model combined the four results: only eight notebooks, no rulers, and the prices to work out both totals. One round was enough, because it could ask for everything at once."],
 ch="Step by step", head="Step by step: four calls, one round", cols=["Call", "Result"], widths=[6.6, 5.6],
 rows=[["get_stock notebook", "8"], ["get_stock ruler", "0"], ["get_price notebook", "$2.25"], ["get_price ruler", "$1.20"]])
tips(["Result: the model plans which tools to use", "Tip: send all results in one message", "Tip: always cap the number of rounds"],
 ["The result: the model plans which tools it needs, and asks for them.",
  "A tip. When a reply has several tool calls, send all the results together, in one user message.",
  "Another tip. Always cap the number of rounds, so a confused conversation can't run forever, or run up a bill."])
mistakes(["Handling only the first tool_use block", "One message per result", "Looping with no limit"],
 ["Three mistakes to avoid.", "First, handling only the first tool use block, and ignoring the others.",
  "Second, sending each result in its own user message. Put them all in one.",
  "Third, a loop with no limit."])
practice("A reply has 3 tool_use blocks.\nHow many user messages do you send?",
 "One: a single user message with\nall 3 tool_result blocks.",
 ["Your turn.", "A reply has three tool use blocks. How many user messages do you send back?", "Pause and think.",
  "One.", "A single user message containing all three tool results, each with its own I D."], a_at=3)

# ---------------- Lesson 5
section(5, "Errors and Safety", "tools can do real things",
 ["Lesson 5. Errors, and safety.", "Tools connect the model to the real world. So they need to fail politely, and act carefully."], "Lesson 5: Errors and safety")
add("bullets", ["Tools fail. An item doesn't exist, a service is down, an input makes no sense.",
 "Don't crash, and don't hide it. Send a tool result with is error set to true, and a clear message.",
 "The model reads the error, and can try something else, or explain the problem to the user.",
 "And because the inputs come from the model, check them in your function, the same way you'd check input typed by a user."],
 ch="When tools fail", head="When a tool fails",
 items=["Return is_error: true, with a message", "Never crash the whole app", "The model can adapt or explain", "Validate inputs in your function"])
worked(5, "an item the shop doesn't sell", "Ask about glue sticks, which aren't in\nthe shop's data. Watch the error travel\nback to the model.", "a polite failure",
 ["Let's work through an example. Glue sticks aren't in our shop's data at all.",
  "Let's see what the model does with the error."])
api("A tool error", ["The question: do you sell glue sticks? How much?",
 "Here's the log. First, get stock and get price for glue stick. Both returned errors. So, in a second round, the model tried again with a simpler name: glue. Those failed too.",
 "And the answer. I couldn't find glue sticks in the school shop's system, and searching for plain glue found nothing either, so it looks like the shop doesn't sell them. It's worth asking at the shop in case they're listed under another name."],
 ["# everything above, as before"] + Q3, [],
 [{"hl": [1, 2]}, {"hl": [2], "out": 4}, {"hl": [2], "out": 99}],
 ch="A tool error", stack=True, maxh=5.0, pre=SETUP + SYS + TEXT + STOCKF + STOCKT + PRICEF + RUNT + ASKT)
add("table", ["Step by step.",
 "In round one, the model asked for the stock and price of glue stick. Our functions returned Error: no such item, marked as errors.",
 "In round two, it tried the simpler name glue. Two more errors.",
 "The model adapted. It tried a simpler name in a second round. And when that failed too, it didn't invent a price. It told the user honestly, and suggested asking at the shop."],
 ch="Step by step", head="Step by step: the error path", cols=["Step", "What happened"], widths=[4.2, 8.0],
 rows=[["Round 1", "glue stick: 2 errors"], ["Round 2", "glue: 2 errors"], ["Model answered", "Not sold here; no price made up"]])
add("bullets", ["Tools that take actions need more care than tools that read data.",
 "Give each tool the least power it needs. A reserve tool should reserve one book, not edit the whole catalog.",
 "Check the rules in code, inside the function. Our reserve function will refuse a book with no copies, whatever the model asks.",
 "And for anything costly or hard to undo, like paying, deleting, or sending a message, ask a person to approve it first."],
 ch="Safe actions", head="Keeping actions safe",
 items=["Least power for each tool", "Enforce rules inside the function", "Human approval for big actions", "Log every call"])
add("bullets", ["How does human approval work in practice?",
 "The action tool doesn't act straight away. It shows the person exactly what will happen: reserve Fire Mountains for Leo. Yes or no?",
 "If the person says yes, the function goes ahead. If not, it returns a result like: the user declined.",
 "The model reads that, and tells the user what happened. The person always has the final word on anything that matters."],
 ch="Human approval", head="Human approval, step by step",
 items=["Show exactly what will happen", "Yes: the function acts", "No: return 'the user declined'", "The person has the final word"])
add("bullets", ["Finally, log every tool call.",
 "Our ask loop printed a line for each call. In a real app, write the same thing to a log file: the time, the tool name, the inputs, and whether it worked.",
 "When something goes wrong, the log tells you whether the model asked for the wrong thing, or your function did the wrong thing.",
 "And for action tools, the log is a record of everything your app actually did."],
 ch="Logging", head="Log every tool call",
 items=["Time, tool, inputs, result", "Find whose mistake it was", "A record of every action", "Never log secrets or keys"])
tips(["Result: failures the model can work with", "Tip: clear error messages", "Tip: rules in code, not just in the prompt"],
 ["The result: failures that the model can understand, and work around.",
  "A tip. Make error messages clear, like no such item, so the model can explain them.",
  "Another tip. Put important rules in code, inside the tool. A prompt can be argued with. An if statement can't."])
mistakes(["Raising an exception out of the loop", "Trusting tool inputs blindly", "Letting a tool do more than it should"],
 ["Three mistakes to avoid.", "First, letting an exception escape and crash the app, instead of returning an error result.",
  "Second, trusting tool inputs blindly. They came from a model, which read text from a user.",
  "Third, a tool with more power than it needs."])
practice("A tool deletes a student's account.\nWhat safety step should you add?",
 "Ask a person to confirm before it\nruns, and check the ID in code.",
 ["Your turn.", "A tool deletes a student's account. What safety step should you add?", "Pause and think.",
  "Ask a person to confirm before it runs.", "And check in code that the account I D is valid, and that the user is allowed to delete it."], a_at=3)

# ---------------- Whole-unit example
section("", "The Whole Unit", "a library assistant",
 ["The whole unit, in one program.", "We'll finish with a library assistant that can search the catalog and reserve a book."], "The whole unit: a library assistant")
add("bullets", ["Here is the task. A school library wants an assistant that students can ask in plain words.",
 "It has two tools. Search books finds books on a topic, with how many copies are free. Reserve reserves one copy for a student.",
 "The reserve function must refuse a book with no free copies, whatever the model asks.",
 "And the program shows every tool call, and the final list of reservations."],
 ch="The task", head="The task: a library assistant",
 items=["Two tools: search_books, reserve", "Search returns id, title, copies", "reserve refuses books with 0 copies", "Log calls; show reservations"])
code("The library: data and functions", ["Here's the data. Three books. Volcano Science has zero copies free. Fire Mountains has two. Ocean Giants has one.",
 "Search books returns the books whose topic contains the search word, as JSON text.",
 "Reserve finds the book by its I D. If it doesn't exist, or has no copies, it returns an error. That rule lives in code.",
 "Otherwise it takes one copy, records the reservation, and confirms."],
 LIB, [], [{"hl": list(range(3, 11))}, {"hl": [12, 13, 14, 15]}, {"hl": [17, 18, 19, 20, 21]}, {"hl": [22, 23, 24]}],
 ch="The library assistant", run=False, maxh=6.5, y=-0.55)
code("The library: tools", ["Now the tool descriptions. Search books: find library books on a topic, returning the I D, title, and copies. One input, topic.",
 "Reserve: reserve one copy of a book for a student, only for books with copies greater than zero. Two inputs: book I D, an integer, and student, a string.",
 "Funcs maps the names to the functions, and the system prompt says the assistant helps students at a school library. Run tool and ask are the same as in lesson 4."],
 LIBT, [], [{"hl": list(range(1, 8))}, {"hl": list(range(8, 17))}, {"hl": [17, 18, 19, 20]}],
 ch="The library assistant: tools", run=False, maxh=6.5, y=-0.55)
api("The library: a run", ["The request: I'm Leo. I need a book about volcanoes for my science project. Please reserve one that's available.",
 "We print the answer, and then the list of reservations.",
 "Here's the log. First, search books, with topic volcanoes. Then, in a second round, reserve, with book I D two, for student Leo.",
 "The answer. Leo, I reserved a copy of Fire Mountains for you, and it's about volcanoes, so it should help with your science project. I didn't pick Volcano Science because it has no copies available right now.",
 "And the reservations list really changed: Leo, Fire Mountains. The model read the search results, skipped the book with no copies, and reserved the right one."],
 ["# library, tools, run_tool, ask"] + LRUN, [],
 [{"hl": [1, 2, 3]}, {"hl": [4, 5]}, {"hl": [4], "out": 2}, {"hl": [4], "out": 7}, {"hl": [5], "out": 99}],
 ch="The library assistant: a run", stack=True, maxh=5.6, pre=LIB + LIBT + TEXT + RUNT[3:] + ASKT)
add("bullets", ["Before we connect the parts, what could still go wrong?",
 "A student might ask to reserve every volcano book for a whole class. Should one student hold many copies? Our function doesn't say. Add a limit in code.",
 "Someone might claim to be another student. A real app would know who is signed in, and pass that name to the tool, instead of trusting the model.",
 "And search only matches topics. A student asking for lava or eruptions finds nothing. Better search is exactly what the next unit is about."],
 ch="What could go wrong", head="What could still go wrong?",
 items=["Too many reservations: add a limit", "Identity: use the signed-in user", "Search only matches topic words", "Better search: next unit"])
add("table", ["Let's connect the program to the lessons.",
 "The model needs live library data it could never know: lesson 1.",
 "Each tool has a name, a description and an input schema: lesson 2.",
 "Tool use, then tool result, with matching I Ds: lesson 3.",
 "Two tools, chosen by the model over more than one round: lesson 4.",
 "And reserve enforces the copies rule in code, with errors reported back: lesson 5."],
 ch="Where each part came from", head="Where each part came from", cols=["Part of the program", "Lesson"], widths=[8.6, 3.6],
 rows=[["Live library data", "1"], ["Tool descriptions + schemas", "2"], ["tool_use and tool_result", "3"], ["Two tools, several rounds", "4"], ["Copies rule in code, errors", "5"]])
add("bullets", ["One more habit, from Units 3 and 4: test it.",
 "Test each tool function on its own first, with normal inputs and bad ones. That's ordinary Python testing, and it needs no model at all.",
 "Then test whole conversations: a normal request, a book with no copies, a topic with no books, and a request that breaks the rules.",
 "For each one, check the log of tool calls, not just the final answer. The log shows whether the model used the tools the way you intended."],
 ch="Testing tools", head="Testing a tool-using app",
 items=["Test each function on its own", "Test whole conversations", "Include the rule-breaking cases", "Check the tool log, not just the answer"])
add("bullets", ["How could you grow this assistant?",
 "Add a tool that cancels a reservation, but only for the student who made it.",
 "Ask the student to confirm before reserving, by returning a question instead of acting at once.",
 "Read the catalog from a real file or database instead of a list.",
 "And in the next unit, retrieval: letting the model answer from your own documents, like the library's rules and guides."],
 ch="Going further", head="Going further",
 items=["A cancel tool, with an ownership check", "Confirm before reserving", "A real catalog file or database", "Next unit: retrieval"])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Tools give the model live data and the power to act, through your code.",
 "Each tool has a name, a description, and an input schema.",
 "The model asks with tool use. Your code runs the function and returns a tool result.",
 "Loop until the stop reason isn't tool use, with a limit.",
 "And report errors, check inputs, and keep the rules in code."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["Tools: live data and actions", "name + description + input_schema", "tool_use, then tool_result", "Loop until done, with a limit", "Errors, checks, rules in code"])
practice("A homework app should add tasks to a\nstudent's calendar. Which tools would\nyou give it, and what rule in code?",
 "list_events and add_event; add_event\nchecks the date is in the future.",
 ["One last question.", "A homework app should add tasks to a student's calendar. Which tools would you give it, and what rule would you enforce in code?", "Pause and think.",
  "For example: list events, to see what's already planned, and add event, to add a task.", "And add event checks in code that the date is valid and in the future, before it adds anything."], a_at=3)
add("outro", ["That's Unit 5. Your app can now let the model call your own functions: describe tools, run them on request, send the results back, and keep every action under your control.",
 "Try it yourself: add a third tool to the school shop, like one that lists every item in stock, and see when the model chooses it. Then ask a question that needs all three tools, and watch the log to see how many rounds it takes.",
 "And notice what you've built. A program where the model decides what to look up, and your code decides what is allowed. That split, the model plans and the code controls, is the heart of every A I agent.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 6, retrieval: answering questions from your own documents, by finding the right passages and handing them to the model. See you there."], next="Next: Unit 6, Retrieval")

load_api(S, META["slug"])
if __name__ == "__main__":
    import sys
    if "capture" in sys.argv: capture(S, META["slug"], redo=sys.argv[sys.argv.index("capture") + 1:])
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), s["head"], l)
