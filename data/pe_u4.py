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
api("Straight into a spreadsheet", ["@@hook 1", "@@hook 2", "@@hook 3",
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

# ---------------- Lesson 1
section(1, "Exact Length", "numbers, and a check",
 ["Lesson 1. Exact length.", "Short means different things to different people. Numbers don't."], "Lesson 1: Exact length")
add("bullets", ["To control length, give a number and a unit: three sentences, fifty words, five bullet points, or one paragraph.",
 "Sentences and bullet points are the easiest units for a model to hit exactly. Exact word counts are harder, because the model sees tokens, not words. Ask for at most a number of words, and expect it to land close.",
 "When length really matters, like a character limit for a post, check it yourself, or in code.",
 "And if a reply is too long, the fix is simple: ask it to shorten the reply to a number, and keep the most important point."],
 ch="Controlling length", head="Controlling length",
 items=["A number and a unit", "Sentences and bullets: easiest to hit", "Check limits that really matter", "Too long? Ask to shorten to a number"])
worked(1, "a bio under 40 words", "Ask for a short bio of Marie Curie in\nat most 40 words, and count the words\nin code, three times.", "check the length yourself",
 ["Let's work through an example. We'll ask for a short bio of the scientist Marie Curie, in at most forty words.",
  "Then we'll count the words in code. And we'll try three times, because, as we saw in Unit 1, replies vary."])
api("At most 40 words", ["@@len 1", "@@len 2", "@@len 3"],
 [AB, 'p = ("Write a bio of Marie Curie in at "', '     "most 40 words, plain text.")', "for i in range(3):", "    a = ask(p)", '    print(len(a.split()), "words:",', "          a.split(\".\")[0][:30])"], [],
 [{"hl": [1, 2]}, {"hl": [3, 4, 5, 6], "out": 99}, {"hl": [3, 4, 5, 6], "out": 99}], ch="At most 40 words")
add("table", ["Step by step.", "@@lentab 1", "@@lentab 2", "@@lentab 3"],
 ch="Step by step", head="Step by step: did it stay under 40?", cols=["Try", "Words", "Under 40?"], widths=[3.0, 4.6, 4.6],
 rows=[["1", "@@", "@@"], ["2", "@@", "@@"], ["3", "@@", "@@"]])
tips(["Result: a clear number gives steady lengths", "Tip: sentences are easier than words", "Tip: check hard limits"],
 ["@@len result",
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
worked(2, "a comparison table", "Compare three ways to get to school:\nwalking, bus, bike. Ask for a table\nwith columns you choose.", "you choose the columns",
 ["Let's work through an example. A student compares three ways to get to school: walking, the bus, and a bike.",
  "We'll ask for a table, and choose the columns ourselves: time, cost, and exercise."])
api("A table with your columns", ["@@tab 1", "@@tab 2", "@@tab 3"],
 [AB, 'show(ask("Compare walking, bus and bike "', '    "for a 3 km trip to school. Make a "', '    "plain-text table with the columns: "', '    "Way | Time | Cost | Exercise. Use "', '    "short cells. Only the table."))'], [],
 [{"hl": [1, 2, 3, 4, 5]}, {"hl": [1, 2, 3, 4, 5], "out": 99}, {"hl": [1, 2, 3, 4, 5], "out": 99}], ch="A table with your columns")
add("table", ["Step by step.", "@@tabtab 1", "@@tabtab 2", "@@tabtab 3"],
 ch="Step by step", head="Step by step: did we get our table?", cols=["Check", "Result"], widths=[7.0, 5.2],
 rows=[["Our 4 columns?", "@@"], ["3 rows?", "@@"], ["Only the table?", "@@"]])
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
worked(3, "one message, three tones", "Rewrite 'The football match is\ncancelled because of rain' for a\nfriend, a formal email and a 6-year-old.", "same facts, three voices",
 ["Let's work through an example. One plain fact: the football match is cancelled because of rain.",
  "We'll rewrite it three times: for a friend, as a formal email line, and for a six year old."])
api("Three tones", ["@@tone 1", "@@tone 2", "@@tone 3", "@@tone 4"],
 [AB, 'fact = ("The football match is "', '        "cancelled because of rain.")',
  "for who in [\"a text to a friend\",", '            "a formal email to parents",', '            "a 6-year-old"]:',
  '    print(ask(f"Rewrite as one sentence for "', '              f"{who}: {fact}"))'], [],
 [{"hl": [1, 2]}, {"hl": [3, 4, 5, 6, 7], "out": 99}, {"hl": [3, 4, 5, 6, 7], "out": 99}, {"hl": [3, 4, 5, 6, 7], "out": 99}], ch="Three tones")
add("table", ["Step by step.", "@@tonetab 1", "@@tonetab 2", "@@tonetab 3"],
 ch="Step by step", head="Step by step: three voices", cols=["For", "What changed"], widths=[4.2, 8.0],
 rows=[["A friend", "@@"], ["Formal email", "@@"], ["A 6-year-old", "@@"]])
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
worked(4, "a book list as JSON", "Ask for 3 classic children's books as\nJSON: title, author, year. Parse it\nwith json.loads and print each book.", "parse to check",
 ["Let's work through an example. We'll ask for three classic children's books, as a JSON list, with a title, an author, and a year.",
  "Then we'll parse it with Python's json module, and print each book."])
api("A JSON list", ["@@js 1", "@@js 2", "@@js 3", "@@js 4"],
 [AB, "import json", 'a = ask("List 3 classic children\'s books "', '    "as a JSON array of objects with keys "', '    "title, author and year (a number). "',
  '    "Only the JSON, no code fences.")', "books = json.loads(a)", "for b in books:", '    print(b["year"], b["title"], "-",', '          b["author"])'], [],
 [{"hl": [2, 3, 4, 5]}, {"hl": [6]}, {"hl": [7, 8, 9], "out": 99}, {"hl": [7, 8, 9], "out": 99}], ch="A JSON list", maxh=6.2)
add("table", ["Step by step.", "@@jstab 1", "@@jstab 2", "@@jstab 3"],
 ch="Step by step", head="Step by step: clean data?", cols=["Check", "Result"], widths=[7.0, 5.2],
 rows=[["json.loads worked?", "@@"], ["3 books?", "@@"], ["Year is a number?", "@@"]])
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
worked(5, "a slide title", "Ask for a slide title about the moon\nlanding, first plainly, then with\n'only the title' and the reason.", "only what you need",
 ["Let's work through an example. We need a title for a slide about the first moon landing.",
  "First we'll ask plainly. Then we'll ask for only the title, and give the reason."])
api("Plain vs only the title", ["@@ch 1", "@@ch 2", "@@ch 3", "@@ch 4"],
 [AB, 'a = ask("Give me a title for a slide "', '        "about the first moon landing.")', 'print(len(a.split()), "words in reply")',
  'b = ask("Give me a title for a slide "', '    "about the first moon landing. It goes "', '    "straight onto the slide, so reply with "', '    "only the title, at most 6 words.")', "print(b)"], [],
 [{"hl": [1, 2, 3], "out": 1}, {"hl": [1, 2, 3], "out": 1}, {"hl": [4, 5, 6, 7, 8], "out": 99}, {"hl": [4, 5, 6, 7, 8], "out": 99}], ch="Plain vs only the title", maxh=6.2)
add("table", ["Step by step.", "@@chtab 1", "@@chtab 2", "@@chtab 3"],
 ch="Step by step", head="Step by step: chatter removed", cols=["", "Plain", "Only the title"], widths=[3.0, 4.6, 4.6],
 rows=[["Words", "@@", "@@"], ["Ready to paste?", "@@", "@@"]])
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
api("The maker: the results", ["@@mk 1", "@@mk 2", "@@mk 3", "@@mk 4"],
 ["# ask(), notes and make_cards() as before", "cards = make_cards(notes)", "for c in cards:", '    n = len(c["answer"].split())',
  '    print(n, c["answer"])', 'ok = len(cards) == 5 and all(', '    len(c["answer"].split()) <= 8', '    for c in cards)', 'print("5 short cards:", ok)',
  'with open("romans.csv", "w", newline="") as f:', '    w = csv.DictWriter(f, ["question",', '                           "answer"])', "    w.writeheader(); w.writerows(cards)"], [],
 [{"hl": [1]}, {"hl": [2, 3, 4], "out": 99}, {"hl": [5, 6, 7, 8], "out": 99}, {"hl": [9, 10, 11, 12]}], ch="The maker: the results", pre=BASE + NOTES + MAKER, maxh=6.4)
add("table", ["Let's read the results together.", "@@mktab 1", "@@mktab 2", "@@mktab 3"],
 ch="Reading the results", head="Reading the results", cols=["Check", "Result"], widths=[7.0, 5.2],
 rows=[["Parsed as CSV?", "@@"], ["Exactly 5 cards?", "@@"], ["All answers 8 words or fewer?", "@@"], ["Saved to romans.csv?", "@@"]])
add("bullets", ["How could you take this further?",
 "Read the notes from a text file, so you can use any lesson.",
 "If the check fails, ask again automatically, up to three times.",
 "And ask for a third column, a hint, for harder cards. In the next unit, you'll learn to improve a reply through a conversation, step by step."],
 ch="Going further", head="Going further",
 items=["Read notes from a file", "Retry when the check fails", "Add a hint column", "Next unit: refining step by step"])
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
