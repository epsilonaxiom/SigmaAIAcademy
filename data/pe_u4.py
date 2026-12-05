from pe_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, capture, SETUP, ASK, SAY, BASE
META = dict(
 slug="pe_u4", course=COURSE, unit_no=4, unit=UNITS[3], units=UNITS,
 title="Get AI Answers in the Exact Format You Need: Lists, Tables, CSV, JSON | Prompt Engineering Unit 4",
 summary="Learn to get AI replies in exactly the shape you can use, with real replies from Claude. You ask for an exact length and check it in code, get lists and tables that paste cleanly, set the reading level and the tone, ask for CSV and JSON data that a program can read, and remove the extra chatter around an answer. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a revision sheet maker that turns notes into a flashcard CSV file and checks every row. Every program shown was run against the real API, and the replies on screen are real replies.",
 prev="Prompt Engineering and Using AI Tools, Unit 3: Examples, Steps and Thinking", next="Prompt Engineering and Using AI Tools, Unit 5: Conversations: Refining Step by Step",
 tags="prompt engineering, AI output format, ChatGPT table prompt, AI JSON output, AI CSV, reading level prompt, tone of voice AI, prompt length control, AI for studying, prompt engineering for beginners, Sigma AI Academy",
 hashtags="#AI #PromptEngineering #AITools",
 thumb=("PROMPT ENGINEERING  ·  UNIT 4", "EXACT", "FORMAT", "lists, tables, CSV, JSON"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def api(*a, **k):
    k["api"] = True; k.setdefault("stack", True); k.setdefault("pre", BASE); code(*a, **k)
AB = "# ask() and show() as before"

# ---------------- Hook
api("Straight into a spreadsheet", ["Here's a request that goes straight into a program. List four planets with their number of moons, as C S V, with the header planet comma moons, and only the C S V.", "Then Python's csv module reads the reply, row by row. Mercury, zero moons. Venus, zero. Earth, one. Mars, two.", "Four rows read, with no copying, no cleaning, and no fixing by hand. The reply was data, in exactly the shape our code needed.",
 "In this video, you'll learn to ask for exactly the shape you need: the length, the layout, the level, the tone, and data that a program can read."],
 [AB, "import csv, io", 'a = ask("List 4 planets with their number "', '    "of moons as CSV with the header "', '    "planet,moons. Only the CSV.")',
  "rows = list(csv.DictReader(io.StringIO(a)))", "for r in rows:", '    print(r["planet"], "->", r["moons"])', 'print(len(rows), "rows read")'], [],
 [{"hl": [2, 3, 4]}, {"hl": [5, 6, 7, 8], "out": 99}, {"hl": [5, 6, 7, 8], "out": 99}, {}], ch="Straight into a spreadsheet", maxh=6.2)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Prompt Engineering and Using AI Tools, Unit 4: shaping the output.",
 "First, you'll ask for an exact length, and check it.",
 "Then you'll get lists and tables that paste cleanly into your notes.",
 "Next, you'll set the reading level and the tone of a reply.",
 "Then you'll ask for data, as CSV and JSON, that a program can read.",
 "And finally, you'll remove the extra chatter that often surrounds an answer.",
 "After each lesson, we work through an example together, step by step, with real replies."],
 ch="Introduction", course=COURSE, unit="Unit 4: Shaping the Output",
 topics=["1  Exact length", "2  Lists and tables", "3  Level and tone", "4  Data: CSV and JSON", "5  No extra chatter"], at=[2, 3, 4, 5, 6])

add("table", ["Before we start, here's the big idea of this unit: the right shape depends on where the answer is going.",
 "Into your notes? Short bullet points, or question and answer pairs.",
 "Onto a slide? A title of a few words, and three short points.",
 "Into a spreadsheet? C S V, with a header row.",
 "And into a program? JSON, with exact keys. Ask yourself where it's going, before you ask for anything."],
 ch="Where it's going", head="Where is the answer going?", cols=["Destination", "Best shape"], widths=[4.6, 7.6],
 rows=[["Your notes", "Bullets, or Q and A pairs"], ["A slide", "A short title, 3 points"], ["A spreadsheet", "CSV with a header"], ["A program", "JSON with exact keys"]])
# ---------------- Lesson 1
section(1, "Exact Length", "numbers, and a check",
 ["Lesson 1. Exact length.", "Short means different things to different people. Numbers don't."], "Lesson 1: Exact length")
add("bullets", ["To control length, give a number and a unit: three sentences, fifty words, five bullet points, or one paragraph.",
 "Sentences and bullet points are the easiest units for a model to hit exactly. Exact word counts are harder, because the model sees tokens, not words. Ask for at most a number of words, and expect it to land close.",
 "When length really matters, like a character limit for a post, check it yourself, or in code.",
 "And if a reply is too long, the fix is simple: ask it to shorten the reply to a number, and keep the most important point."],
 ch="Controlling length", head="Controlling length",
 items=["A number and a unit", "Sentences and bullets: easiest to hit", "Check limits that really matter", "Too long? Ask to shorten to a number"])
add("table", ["Which units of length can you rely on? Here's a rough guide.",
 "Sentences and bullet points are very reliable. Ask for three, and you'll almost always get three.",
 "Paragraphs are reliable too, though their size can vary a lot.",
 "Words are approximate: ask for at most fifty, and expect somewhere near it.",
 "And characters are the hardest, because the model sees tokens, not letters. For a character limit, always count."],
 ch="Units of length", head="Units of length", cols=["Unit", "How reliable?"], widths=[5.2, 7.0],
 rows=[["Sentences, bullet points", "Very reliable"], ["Paragraphs", "Reliable; size varies"], ["Words", "Approximate"], ["Characters", "Hardest: always count"]])
worked(1, "a bio under 40 words", "Ask for a short bio of Marie Curie in\nat most 40 words, and count the words\nin code, three times.", "check the length yourself",
 ["Let's work through an example. We'll ask for a short bio of the scientist Marie Curie, in at most forty words.",
  "Then we'll count the words in code. And we'll try three times, because, as we saw in Unit 1, replies vary."])
api("At most 40 words", ["The prompt: write a bio of Marie Curie in at most forty words, in plain text.", "We run it three times, and print the word count and the start of each reply. Thirty four words. Thirty nine words. And thirty nine words again.", "All three are under forty. Notice that two of them landed just under the limit. A model aims close to the number you give, so leave some room if the limit is strict."],
 [AB, 'p = ("Write a bio of Marie Curie in at "', '     "most 40 words, plain text.")', "for i in range(3):", "    a = ask(p)", '    print(len(a.split()), "words:",', "          a.split(\".\")[0][:30])"], [],
 [{"hl": [1, 2]}, {"hl": [3, 4, 5, 6], "out": 99}, {"hl": [3, 4, 5, 6], "out": 99}], ch="At most 40 words")
add("table", ["Step by step.", "Try one: thirty four words, under forty.", "Try two: thirty nine words, just under.", "Try three: thirty nine words again. Three out of three stayed under the limit, and we know it because we counted."],
 ch="Step by step", head="Step by step: did it stay under 40?", cols=["Try", "Words", "Under 40?"], widths=[3.0, 4.6, 4.6],
 rows=[["1", "34", "Yes"], ["2", "39", "Yes"], ["3", "39", "Yes"]])
add("bullets", ["What if a reply is too long? Here's how to shorten it well.",
 "Give a new number: cut this to twenty words. Don't just say shorter.",
 "Say what must stay: keep the dates and the main discovery.",
 "And say what can go: drop the background and the adjectives. With a number, the must keep list and the can drop list, the model rewrites the reply instead of chopping off the end."],
 ch="Shortening well", head="Shortening a reply well",
 items=["A new number, not 'shorter'", "What must stay", "What can go", "A rewrite, not a chop"])
tips(["Result: a clear number gives steady lengths", "Tip: sentences are easier than words", "Tip: check hard limits"],
 ["The result: with a clear number, the length was steady, and close to the limit, three times in a row.",
  "A tip. When you can, ask for sentences or bullet points instead of an exact number of words.",
  "Another tip. For a hard limit, like a two hundred character post, always check the length yourself."])
mistakes(["'Short', 'brief', 'a bit'", "Trusting exact word counts blindly", "Cutting a reply by hand"],
 ["Three mistakes to avoid.", "First, words like short, brief, or a bit, with no number.",
  "Second, trusting an exact word count without checking.",
  "Third, cutting a long reply by hand. Ask the model to shorten it to a number, keeping the main point: it rewrites instead of chopping."])
practice("You need a caption under 100\ncharacters. How do you ask, and check?",
 "Ask for one sentence under 100\ncharacters, then count with len(text).",
 ["Your turn.", "You need a caption under one hundred characters. How do you ask, and how do you check?", "Pause and think.",
  "Ask for one sentence of at most one hundred characters. Then check it, in code with len, or with a character counter.", "Ask clearly, then check."], a_at=3)

# ---------------- Lesson 2
section(2, "Lists and Tables", "layouts that paste cleanly",
 ["Lesson 2. Lists and tables.", "The right layout can make a reply twice as useful."], "Lesson 2: Lists and tables")
add("bullets", ["Use a numbered list for steps in order, and a bullet list for items in no particular order.",
 "Use a table when you compare several things on the same points. Name the columns yourself, so you get exactly the comparison you need.",
 "Most chat tools show tables nicely. If you paste into a plain text place, ask for a simple layout that still lines up, or for C S V, which we'll see in lesson four.",
 "And say how many: five steps, four rows, three columns. That keeps the answer complete, and short."],
 ch="Lists and tables", head="Lists and tables",
 items=["Numbered for order, bullets for sets", "Tables: name the columns yourself", "Plain text place? Ask for CSV", "Say how many rows or steps"])
add("compare", ["Numbered list or bullet points? It depends on order.",
 "Use a numbered list when the order matters: steps in a recipe, instructions for a game, or a plan for the week.",
 "Use bullet points when it doesn't: ideas for a project, items to pack, or reasons for a decision.",
 "And if you want the most important item first, say so: in order of importance."],
 ch="Numbers or bullets?", head="Numbered or bullets?",
 left=("Numbered", ["Steps in a recipe", "Game instructions", "A weekly plan"]), right=("Bullets", ["Project ideas", "Items to pack", "Reasons for a choice"]), at=[1, 1, 1, 2, 2, 2])
worked(2, "a comparison table", "Compare three ways to get to school:\nwalking, bus, bike. Ask for a table\nwith columns you choose.", "you choose the columns",
 ["Let's work through an example. A student compares three ways to get to school: walking, the bus, and a bike.",
  "We'll ask for a table, and choose the columns ourselves: time, cost, and exercise."])
api("A table with your columns", ["The prompt: compare walking, the bus and a bike for a three kilometre trip to school. Make a plain text table with the columns: way, time, cost, and exercise. Use short cells. Only the table.", "Here's the table. Walking takes thirty five to forty minutes, it's free, and it's moderate exercise. The bus takes fifteen to twenty five minutes, costs a daily fare, and gives little exercise. The bike takes ten to fifteen minutes, with a low upkeep cost, and good exercise.", "But look at the first and last lines: three backticks. That's a code fence. We said, only the table, but the model wrapped it in a fence to keep the columns lined up. In a chat tool that looks fine. Pasted elsewhere, you'd delete two lines, or ask for no fences."],
 [AB, 'show(ask("Compare walking, bus and bike "', '    "for a 3 km trip to school. Make a "', '    "plain-text table with the columns: "', '    "Way | Time | Cost | Exercise. Use "', '    "short cells. Only the table."))'], [],
 [{"hl": [1, 2, 3, 4, 5]}, {"hl": [1, 2, 3, 4, 5], "out": 99}, {"hl": [1, 2, 3, 4, 5], "out": 99}], ch="A table with your columns")
add("table", ["Step by step.", "Our four columns: yes, exactly as named.", "Three rows, one for each way to school: yes.", "Only the table: almost. It came inside a code fence. That's a good reminder to say, no code fences, when you'll paste the result."],
 ch="Step by step", head="Step by step: did we get our table?", cols=["Check", "Result"], widths=[7.0, 5.2],
 rows=[["Our 4 columns?", "Yes"], ["3 rows?", "Yes"], ["Only the table?", "Almost: in a code fence"]])
add("bullets", ["What about tables in places that don't show them?",
 "In a chat tool, a table looks neat. In a plain text message or an email, the lines and bars can get jumbled.",
 "For those places, ask for a simple list per item instead: Walk: thirty five to forty minutes, free, moderate exercise.",
 "And for a spreadsheet, ask for C S V. It's the most reliable table format of all, as you'll see in lesson four."],
 ch="Tables elsewhere", head="Tables outside a chat tool",
 items=["Chat tools show tables neatly", "Plain text can jumble them", "Ask for one line per item", "Spreadsheet? Ask for CSV"])
tips(["Result: the columns you chose", "Tip: name columns and rows", "Tip: short cells read best"],
 ["The result: exactly the comparison we wanted, in the columns we chose.",
  "A tip. Name the columns, and say which rows, so nothing is missing and nothing is extra.",
  "Another tip. Ask for short cells. Long sentences inside a table are hard to read."])
mistakes(["Letting it choose the columns", "A table for one item", "Long paragraphs in cells"],
 ["Three mistakes to avoid.", "First, letting the model choose the columns, and getting points you don't care about.",
  "Second, asking for a table when there is only one thing to describe.",
  "Third, long paragraphs inside table cells."])
practice("Which layout: (a) how to bake bread,\n(b) three phones compared on price,\nbattery and camera?",
 "(a) a numbered list of steps;\n(b) a table with those 3 columns.",
 ["Your turn.", "Which layout fits? How to bake bread. And three phones compared on price, battery, and camera.", "Pause and think.",
  "Baking bread is a numbered list, because the steps have an order. The phones are a table, with price, battery and camera as the columns.", "Order means a list. Comparison means a table."], a_at=3)

# ---------------- Lesson 3
section(3, "Level and Tone", "who it sounds like",
 ["Lesson 3. Level and tone.", "The same facts can sound like a textbook, a friend, or a news report."], "Lesson 3: Level and tone")
add("bullets", ["The reading level sets how hard the words and sentences are. Name an age or a school year: for an eight year old, or, for a first year university student.",
 "The tone sets how it sounds: friendly, formal, encouraging, funny, neutral or serious.",
 "Tone matters most when the text goes to someone else: an email to a teacher, a message to a team, or a note to a neighbour.",
 "If you have a sample of the tone you want, show it. As we saw in Unit 3, one example can carry a tone better than any adjective."],
 ch="Level and tone", head="Level and tone",
 items=["Level: name an age or a year", "Tone: friendly, formal, funny...", "Matters most for other readers", "A sample shows a tone best"])
add("table", ["Here's a guide to reading levels you can ask for.",
 "For an eight year old: short sentences, everyday words, and one picture to explain the idea.",
 "For a twelve year old: clear sentences, a few new words, each one explained.",
 "For a sixteen year old: the proper terms, with reasons and evidence.",
 "And for an expert: technical words, no basics, and straight to the details. Naming the reader gets you all of this in a few words."],
 ch="Reading levels", head="Reading levels", cols=["Reader", "What you get"], widths=[3.8, 8.4],
 rows=[["Age 8", "Short sentences, one picture"], ["Age 12", "New words, each explained"], ["Age 16", "Proper terms, reasons, evidence"], ["Expert", "Technical, no basics"]])
worked(3, "one message, three tones", "Rewrite 'The football match is\ncancelled because of rain' for a\nfriend, a formal email and a 6-year-old.", "same facts, three voices",
 ["Let's work through an example. One plain fact: the football match is cancelled because of rain.",
  "We'll rewrite it three times: for a friend, as a formal email line, and for a six year old."])
api("Three tones", ["The fact: the football match is cancelled because of rain. We loop over three readers.", "For a text to a friend: hey, the football match got rained off, so it's cancelled! With an umbrella emoji.", "For a formal email to parents: please be advised that today's football match has been cancelled due to inclement weather.", "And for a six year old: it's raining too much, so we can't play football today. Short, simple words, and no mention of inclement weather."],
 [AB, 'fact = ("The football match is "', '        "cancelled because of rain.")',
  "for who in [\"a text to a friend\",", '            "a formal email to parents",', '            "a 6-year-old"]:',
  '    show(ask(f"Rewrite as one sentence for "', '             f"{who}: {fact}"))'], [],
 [{"hl": [1, 2]}, {"hl": [3, 4, 5, 6, 7], "out": 99}, {"hl": [3, 4, 5, 6, 7], "out": 99}, {"hl": [3, 4, 5, 6, 7], "out": 99}], ch="Three tones")
add("table", ["Step by step.", "For a friend: casual words like rained off, an exclamation mark, and an emoji.", "For parents: formal phrases, like please be advised, and inclement weather.", "For a six year old: the simplest words, and the reason in plain language. Same fact, three voices."],
 ch="Step by step", head="Step by step: three voices", cols=["For", "What changed"], widths=[4.2, 8.0],
 rows=[["A friend", "'rained off', !, an emoji"], ["Formal email", "'please be advised', 'inclement'"], ["A 6-year-old", "Simplest words, plain reason"]])
add("bullets", ["When the tone really matters, show a sample.",
 "Paste a message you wrote that sounds exactly right, and say: write in the same tone as this sample.",
 "The model picks up the length of your sentences, your favourite words, your punctuation, and how formal you are.",
 "This is the same trick as the examples in Unit 3. A sample carries a tone better than any list of adjectives."],
 ch="A tone sample", head="Showing a tone sample",
 items=["Paste a message that sounds right", "'Same tone as this sample'", "Sentence length, words, punctuation", "Better than adjectives"])
tips(["Result: the reader sets the voice", "Tip: name the reader, not just the tone", "Tip: show a sample"],
 ["The result: naming the reader changed the words, the length, and even the punctuation.",
  "A tip. Name the reader, not just the tone. For my teacher, works better than, polite.",
  "Another tip. Show a sample when the tone really matters."])
mistakes(["'Make it sound better'", "Formal for a friend, casual for a teacher", "Losing facts while changing tone"],
 ["Three mistakes to avoid.", "First, asking it to sound better, with no idea of better for whom.",
  "Second, the wrong voice for the reader, like a formal letter to a friend.",
  "Third, losing facts while changing the tone. Check that the date, the time and the place are all still there."])
practice("Rewrite 'Homework is late because I\nwas ill' for your teacher. What\nshould your prompt say?",
 "'Rewrite as a polite, brief email to my\nteacher; keep the facts; apologise.'",
 ["Your turn.", "You want to tell your teacher: homework is late because I was ill. What should your prompt say?", "Pause and think.",
  "For example: rewrite this as a short, polite email to my teacher. Keep the facts, apologise once, and say when I'll hand it in.", "The reader, the tone, the length, and the facts to keep."], a_at=3)

# ---------------- Lesson 4
section(4, "Data: CSV and JSON", "output a program can read",
 ["Lesson 4. Data: C S V and JSON.", "Sometimes the reader isn't a person. It's a spreadsheet, or a program."], "Lesson 4: Data, CSV and JSON")
add("bullets", ["C S V means comma separated values: one row per line, with commas between the columns. Every spreadsheet can open it.",
 "JSON is a text format for data with names and values, like a Python dictionary. Programs use it everywhere.",
 "To get clean data, give the exact header or the exact keys, say, only the data, with no other text, and show one example row if it helps.",
 "Then read it with a real parser, like Python's csv or json modules. If the parse fails, you know at once, instead of finding a problem later."],
 ch="CSV and JSON", head="Data a program can read",
 items=["CSV: rows and commas, any spreadsheet", "JSON: names and values for programs", "Give the exact header or keys", "Parse it to check it"])
add("table", ["Here is how a prompt asks for each.",
 "For C S V, give the header line, like name comma age, and say, only the C S V.",
 "For JSON, give the keys and their types, like name as text, and age as a number.",
 "Some A P Is can even guarantee the shape, with structured outputs. For chat tools and simple scripts, a clear prompt and a parser check work well."],
 ch="Asking for data", head="How to ask for data", cols=["Format", "In the prompt"], widths=[2.6, 9.6],
 rows=[["CSV", "Header 'name,age'; only the CSV"], ["JSON", "Keys and types; only the JSON"], ["Both", "Then parse it to check"]])
add("bullets", ["What happens when the data doesn't parse? Don't fix it by hand. Fix the cause.",
 "Look at the raw reply. The usual causes are a friendly sentence before the data, code fences around it, or a missing comma or quote.",
 "Then tighten the prompt: only the JSON, no code fences, and show one example object with the exact keys.",
 "And in a program, catch the error, and ask again. A second try often works, and you can give up after two or three."],
 ch="When parsing fails", head="When the data doesn't parse",
 items=["Look at the raw reply", "Usual causes: chatter, fences, commas", "Tighten the prompt, add an example", "In code: catch the error and retry"])
worked(4, "a book list as JSON", "Ask for 3 classic children's books as\nJSON: title, author, year. Parse it\nwith json.loads and print each book.", "parse to check",
 ["Let's work through an example. We'll ask for three classic children's books, as a JSON list, with a title, an author, and a year.",
  "Then we'll parse it with Python's json module, and print each book."])
api("A JSON list", ["The prompt asks for three classic children's books as a JSON array of objects, with the keys title, author and year, where year is a number. Only the JSON, and no code fences.", "json dot loads turns the reply into a Python list of dictionaries. If the reply weren't valid JSON, this line would raise an error.", "It worked. Here are the books. Nineteen fifty two, Charlotte's Web, by E B White. Nineteen sixty three, Where the Wild Things Are, by Maurice Sendak.", "And nineteen forty seven, Goodnight Moon, by Margaret Wise Brown. Our code read every field by name."],
 [AB, "import json", 'a = ask("List 3 classic children\'s books "', '    "as a JSON array of objects with keys "', '    "title, author and year (a number). "',
  '    "Only the JSON, no code fences.")', "books = json.loads(a)", "for b in books:", '    print(b["year"], b["title"], "-",', '          b["author"])'], [],
 [{"hl": [2, 3, 4, 5]}, {"hl": [6]}, {"hl": [7, 8, 9], "out": 99}, {"hl": [7, 8, 9], "out": 99}], ch="A JSON list", maxh=6.2)
add("table", ["Step by step.", "json dot loads worked on the first try, so the reply was valid JSON, with no fences.", "Exactly three books, as we asked.", "And the year is a real number, so our code could sort the books by year, or do maths with it."],
 ch="Step by step", head="Step by step: clean data?", cols=["Check", "Result"], widths=[7.0, 5.2],
 rows=[["json.loads worked?", "Yes"], ["3 books?", "Yes"], ["Year is a number?", "Yes"]])
add("table", ["Let's look at one book from the reply, as JSON.",
 "The curly brackets hold one object: one book.",
 "Title is a key, and Charlotte's Web is its value, as text in quotes.",
 "Year is a key, and nineteen fifty two is its value, as a number with no quotes.",
 "And the square brackets around all three objects make a list. In Python, that's a list of dictionaries, which is exactly what our loop used."],
 ch="Reading JSON", head="Reading one JSON object", cols=["Part", "Meaning"], widths=[6.4, 5.8],
 rows=[["{ ... }", "One object: one book"], ["\"title\": \"Charlotte's Web\"", "Key and text value"], ["\"year\": 1952", "Key and number value"], ["[ {...}, {...}, {...} ]", "A list of three books"]])
tips(["Result: data your code can trust", "Tip: 'only the JSON, no code fences'", "Tip: always parse, never eyeball"],
 ["The result: the reply parsed on the first try, so our code could use every field.",
  "A tip. Say, only the JSON, no code fences. Chat tools like to wrap code in fences, the three backticks, which a parser won't accept.",
  "Another tip. Always parse the data in code. Don't trust it just because it looks right."])
mistakes(["Not giving exact keys", "Text before and after the data", "Not checking types"],
 ["Three mistakes to avoid.", "First, not giving the exact keys, and getting Title in one row and name in another.",
  "Second, allowing text before and after the data, which breaks the parser.",
  "Third, not checking types, like a year given as text instead of a number."])
practice("You want a shopping list for a\nspreadsheet. What do you ask for?",
 "'CSV with header item,quantity,price.\nOnly the CSV.' Then open it.",
 ["Your turn.", "You want a shopping list that goes into a spreadsheet. What do you ask for?", "Pause and think.",
  "C S V with the header: item, quantity, price. Only the C S V, with no other text.", "Then open it in the spreadsheet, or read it with the csv module, to check it."], a_at=3)

# ---------------- Lesson 5
section(5, "No Extra Chatter", "just the answer",
 ["Lesson 5. No extra chatter.", "Sure! Here's your answer! Hope this helps! Sometimes, that's in the way."], "Lesson 5: No extra chatter")
add("bullets", ["Chat models are trained to be friendly, so they often add a sentence before and after the real answer.",
 "In a chat, that's fine. When you paste the answer into a document, a slide, or a program, it's in the way.",
 "Three phrases help: only the answer. No introduction or closing. And, start directly with, followed by what should come first.",
 "And as always, a reason helps: this text goes straight onto a slide, so write nothing else."],
 ch="Chatter", head="Removing extra chatter",
 items=["Friendly openings and closings", "Fine in chat, a problem when pasted", "'Only the answer', 'start with...'", "Add the reason"])
add("table", ["Here are phrases that remove chatter, and when to use them.",
 "Only the answer: when you need a single value, like a title or a label.",
 "No introduction or closing: when you want the full text, but without the friendly wrapping.",
 "Start directly with: when the first words matter, like starting a letter with, Dear Ms Lee.",
 "And no code fences: when you'll paste code or data somewhere else."],
 ch="Chatter-free phrases", head="Phrases that remove chatter", cols=["Phrase", "Use when"], widths=[5.6, 6.6],
 rows=[["Only the answer", "You need one value"], ["No introduction or closing", "You want the text, unwrapped"], ["Start directly with...", "The first words matter"], ["No code fences", "You'll paste code or data"]])
worked(5, "a slide title", "Ask for a slide title about the moon\nlanding, first plainly, then with\n'only the title' and the reason.", "only what you need",
 ["Let's work through an example. We need a title for a slide about the first moon landing.",
  "First we'll ask plainly. Then we'll ask for only the title, and give the reason."])
api("Plain vs only the title", ["First, the plain request: give me a title for a slide about the first moon landing.", "The reply is forty words long. For a title! Most of it is options and friendly extras.", "Now the same request, plus the reason and the limit: it goes straight onto the slide, so reply with only the title, at most six words.", "Here's the reply: One Giant Leap, Apollo eleven. Five words, and nothing else."],
 [AB, 'a = ask("Give me a title for a slide "', '        "about the first moon landing.")', 'print(len(a.split()), "words in reply")',
  'b = ask("Give me a title for a slide "', '    "about the first moon landing. It goes "', '    "straight onto the slide, so reply with "', '    "only the title, at most 6 words.")', "print(b)"], [],
 [{"hl": [1, 2]}, {"hl": [3], "out": 1}, {"hl": [4, 5, 6, 7]}, {"hl": [8], "out": 2}], ch="Plain vs only the title", maxh=6.2)
add("table", ["Step by step.", "The plain request: forty words. The precise one: five.", "The plain reply needed editing before it could be used. The precise one could be pasted as it was.", "The difference was one sentence, saying where the text was going, and what to leave out."],
 ch="Step by step", head="Step by step: chatter removed", cols=["", "Plain", "Only the title"], widths=[3.0, 4.6, 4.6],
 rows=[["Words", "40", "5"], ["Ready to paste?", "No", "Yes"]])
add("bullets", ["Is the extra text ever useful? Yes, in a real chat.",
 "Notes like, here are a few options, or, you might also consider, can show you ideas you hadn't thought of.",
 "The forty word reply gave several title ideas. If you're still deciding, that's helpful.",
 "So use chatter-free prompts when you know what you want, and you'll paste the result. Use open prompts when you're still exploring."],
 ch="When extras help", head="When extras help",
 items=["Extras can show new ideas", "Options help when you're deciding", "Know what you want? Only the answer", "Exploring? Leave it open"])
tips(["Result: ready to paste", "Tip: say where the text goes", "Tip: give a maximum length too"],
 ["The result: a reply we could paste straight onto the slide.",
  "A tip. Say where the text is going. The model then knows that anything extra would end up there too.",
  "Another tip. Add a maximum length, so you don't get a title that's a whole sentence."])
mistakes(["Deleting chatter by hand every time", "'Be concise' instead of 'only X'", "Forgetting code fences"],
 ["Three mistakes to avoid.", "First, deleting the chatter by hand every time, instead of fixing the prompt once.",
  "Second, saying, be concise, when you mean, only the title.",
  "Third, forgetting that code and data often come wrapped in fences, the three backticks. Ask for none, if you'll paste them somewhere."])
practice("Write a prompt for an Instagram caption\nthat you will paste directly.",
 "'Write one caption, at most 15 words,\nthat I'll paste directly. Only the caption.'",
 ["Your turn.", "Write a prompt for a social media caption that you'll paste directly.", "Pause and think.",
  "For example: write one caption of at most fifteen words, about my new puppy. I'll paste it directly, so reply with only the caption.", "A length, a reason, and only the caption."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "a revision sheet maker",
 ["Now, let's put the whole unit together.", "We'll build a revision sheet maker, which turns class notes into a flashcard file."], "The whole unit: a revision sheet maker")
add("bullets", ["Here is the task. You have notes from a history lesson, and you want flashcards you can import into a flashcard app.",
 "Flashcard apps can import C S V files. So we'll ask for exactly five cards, as C S V, with the header question comma answer.",
 "Answers must be short, at most eight words, and at a level for a thirteen year old.",
 "Then our code checks every row: there must be five, and every answer must be short enough. Finally, it saves the file."],
 ch="The task", head="The task: a revision sheet maker",
 items=["History notes into flashcards", "5 cards as CSV: question,answer", "Short answers, for age 13", "Check every row, then save"])
NOTES = ['notes = ("The Romans built roads across "', '  "their empire to move armies fast. "', '  "Hadrian\'s Wall was built in 122 AD in "', '  "northern Britain. Latin was the "', '  "language of the Romans. Rome was ruled "', '  "by emperors after 27 BC. Aqueducts "', '  "carried water into cities.")']
MAKER = ["import csv, io", 'PROMPT = ("Make exactly 5 flashcards from "', '  "these notes for a 13-year-old, as CSV "', '  "with the header question,answer. "', '  "Answers at most 8 words. Quote any "', '  "field with a comma. Only the CSV, no "', '  "code fences.\\n\\n")',
 "def make_cards(notes):", "    a = ask(PROMPT + notes)", "    f = io.StringIO(a)", "    return list(csv.DictReader(f))"]
code("The maker: the code", ["Here are the notes: Roman roads, Hadrian's Wall, Latin, the emperors, and aqueducts.",
 "The prompt asks for exactly five flashcards, for a thirteen year old, as C S V with the header question comma answer.",
 "It sets the limits: answers at most eight words, quote any field that contains a comma, and only the C S V, with no fences.",
 "And make cards sends the prompt, and parses the reply with the csv module."],
 [AB] + NOTES[:2] + ['  "...")'] + MAKER, [],
 [{"hl": [1, 2, 3]}, {"hl": [5, 6, 7]}, {"hl": [8, 9, 10]}, {"hl": [11, 12, 13, 14]}], ch="The maker: the code", run=False, maxh=6.4)
api("The maker: the results", ["We call make cards with the notes, and get a list of cards back.", "For each card, we print the number of words in the answer, and the answer. To move armies fast: four words. In one twenty two A D, in northern Britain: six. Latin: one. Emperors: one. They carried water into cities: five.", "Then the check: there must be exactly five cards, and every answer must be eight words or fewer. The result: five short cards, true.", "Finally, we write the cards to a file called romans dot csv, with the csv module, ready to import into a flashcard app."],
 ["# ask(), notes and make_cards() as before", "cards = make_cards(notes)", "for c in cards:", '    n = len(c["answer"].split())',
  '    print(n, c["answer"])', 'ok = len(cards) == 5 and all(', '    len(c["answer"].split()) <= 8', '    for c in cards)', 'print("5 short cards:", ok)',
  'with open("romans.csv", "w", newline="") as f:', '    w = csv.DictWriter(f, ["question",', '                           "answer"])', "    w.writeheader(); w.writerows(cards)"], [],
 [{"hl": [1]}, {"hl": [2, 3, 4], "out": 5}, {"hl": [5, 6, 7, 8], "out": 6}, {"hl": [9, 10, 11, 12], "out": 6}], ch="The maker: the results", pre=BASE + NOTES + MAKER, maxh=6.4)
add("table", ["Let's read the results together.", "The reply parsed as C S V on the first try.", "There were exactly five cards, one for each fact in the notes.", "Every answer was eight words or fewer, the longest was six, and the file was saved. Notes in, flashcards out, with every row checked."],
 ch="Reading the results", head="Reading the results", cols=["Check", "Result"], widths=[7.0, 5.2],
 rows=[["Parsed as CSV?", "Yes"], ["Exactly 5 cards?", "Yes"], ["All answers 8 words or fewer?", "Yes (longest: 6)"], ["Saved to romans.csv?", "Yes"]], at=[1, 2, 3, 3])
add("bullets", ["Why does code do the checking here, and not the model?",
 "Because counting and parsing are jobs that code does perfectly, every time. The model is great with language, but it can miscount words, as we saw in lesson one.",
 "So we split the work: the model writes the cards, and the code checks the rules: the number of cards, and the length of each answer.",
 "Whenever a rule can be counted or parsed, let code check it. Save the model for the jobs that need language."],
 ch="Who checks?", head="Who does the checking?",
 items=["Code counts and parses perfectly", "Models can miscount", "Model writes; code checks the rules", "Countable rules belong to code"])
add("bullets", ["How do you get the file into a flashcard app?",
 "Most flashcard apps have an import option for C S V or text files, with one card per row.",
 "During the import, you match the columns: question goes to the front of the card, and answer to the back.",
 "Check the first few cards after importing. If a comma inside an answer split a card in two, that's why our prompt asked to quote any field with a comma."],
 ch="Importing the cards", head="Importing the cards",
 items=["Use the app's CSV import", "Question: front; answer: back", "Check the first few cards", "Quotes protect commas"])
add("bullets", ["How could you take this further?",
 "Read the notes from a text file, so you can use any lesson.",
 "If the check fails, ask again automatically, up to three times.",
 "And ask for a third column, a hint, for harder cards. In the next unit, you'll learn to improve a reply through a conversation, step by step."],
 ch="Going further", head="Going further",
 items=["Read notes from a file", "Retry when the check fails", "Add a hint column", "Next unit: refining step by step"])
add("table", ["Here's a quick reference for every format in this unit.",
 "For length: a number and a unit, like three sentences.",
 "For layout: numbered for order, bullets for sets, a table with named columns for comparisons.",
 "For level and tone: name the reader, or show a sample.",
 "For data: the exact header or keys, only the data, no fences. And for pasting: only the answer, and say where it's going."],
 ch="Quick reference", head="Formats: a quick reference", cols=["You want", "Ask for"], widths=[3.8, 8.4],
 rows=[["Length", "A number and a unit"], ["Layout", "Numbered, bullets, or a named table"], ["Level, tone", "Name the reader; show a sample"], ["Data", "Exact keys; only the data; no fences"], ["To paste", "Only the answer, and where it goes"]], at=[1, 2, 3, 4, 4])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Give a number for length, and check the limits that matter.",
 "Use lists for order, and tables with columns you choose for comparisons.",
 "Name the reader to set the level and the tone.",
 "For programs, ask for exact C S V or JSON, and parse it.",
 "And when you'll paste the answer, ask for only the answer, and say why."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["A number for length, then check", "Lists for order, tables to compare", "Name the reader for level and tone", "Exact CSV or JSON, then parse", "Only the answer, and why"])
practice("You want a week of dinner ideas in a\nspreadsheet. Write the prompt.",
 "'7 dinners as CSV, header day,meal,minutes,\nfor a family of 4. Only the CSV.'",
 ["One last question.", "You want a week of dinner ideas in a spreadsheet. Write the prompt.", "Pause and think.",
  "For example: seven dinner ideas for a family of four, as C S V with the header day, meal, minutes. Only the C S V.", "Then open it in a spreadsheet, and check there are seven rows."], a_at=3)
add("outro", ["That's Unit 4. You can now get the exact length, the right layout, the right voice, clean data, and only the answer, and check that you got it.",
 "Try it yourself: run the revision sheet maker on notes from one of your own lessons, and import the file into a flashcard app.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 5, conversations: how to improve a reply through follow ups, ask for feedback and a second draft, and know when to start a fresh chat. See you there."], next="Next: Unit 5, Conversations: Refining Step by Step")

load_api(S, META["slug"])
if __name__ == "__main__":
    import sys, os, tempfile
    os.chdir(tempfile.mkdtemp())
    if "capture" in sys.argv: capture(S, META["slug"], redo=sys.argv[sys.argv.index("capture") + 1:])
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), s["head"], l)
    todo = [s["head"] if "head" in s else s["kind"] for s in S if any("@@" in x for x in s["say"]) or "@@" in str(s.get("rows", ""))]
    if todo: print("TODO after capture:", todo)
