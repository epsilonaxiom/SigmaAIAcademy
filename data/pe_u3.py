from pe_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, capture, SETUP, ASK, SAY, BASE
META = dict(
 slug="pe_u3", course=COURSE, unit_no=3, unit=UNITS[2], units=UNITS,
 title="Make AI Copy Your Style and Think Step by Step: Few-Shot Prompting | Prompt Engineering Unit 3",
 summary="Learn the prompting techniques that make AI replies more accurate and more consistent, with real replies from Claude. You show one example so the model copies a pattern, choose several varied examples, ask the model to think step by step before it answers, let the model ask you questions before it starts, and split a big job into a plan and then the work. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a style copier that learns your way of writing from three examples. Every program shown was run against the real API, and the replies on screen are real replies.",
 prev="Prompt Engineering and Using AI Tools, Unit 2: The Parts of a Good Prompt", next="Prompt Engineering and Using AI Tools, Unit 4: Shaping the Output",
 tags="few-shot prompting, one-shot prompting, chain of thought prompting, step by step prompting, prompt engineering examples, AI writing style, prompt chaining, clarifying questions prompt, prompt engineering for beginners, Claude prompts, Sigma AI Academy",
 hashtags="#AI #PromptEngineering #AITools",
 thumb=("PROMPT ENGINEERING  ·  UNIT 3", "SHOW", "DON'T TELL", "examples beat instructions"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def api(*a, **k):
    k["api"] = True; k.setdefault("stack", True); k.setdefault("pre", BASE); code(*a, **k)
AB = "# ask() and show() as before"

ONE = ['EX = ("Turn a word into a riddle.\\n"', '  "Word: rain\\n"', '  "Riddle: I fall all day but never "', '  "get hurt. What am I?\\n")']
STYLE = ['EX = """Rewrite each note in my style.', "", "Note: The meeting is moved to Friday.", "Mine: Heads up! Meeting's now Friday.",
 "Note: Please bring your laptop.", "Mine: Laptop with you, please!", "Note: The report is due tomorrow.", 'Mine: Report due tomorrow. Nearly there!"""']

# ---------------- Hook
api("One example, exact pattern", ["@@hook 1", "@@hook 2", "@@hook 3",
 "In this video, you'll learn when to show instead of tell, how to make a model think before it answers, and how to split a big job so each part gets done well."],
 [AB] + ONE + ['print(ask(EX + "Word: sun\\nRiddle:"))', 'print(ask(EX + "Word: snow\\nRiddle:"))'], [],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5, 6], "out": 99}, {"hl": [5, 6], "out": 99}, {}], ch="One example, exact pattern", pre=BASE + ONE)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Prompt Engineering and Using AI Tools, Unit 3: examples, steps and thinking.",
 "First, you'll see how one example can beat a paragraph of instructions.",
 "Then you'll learn to choose several examples that are varied and fair.",
 "Next, you'll ask the model to think step by step, and see why that makes it more accurate.",
 "Then you'll let the model ask you questions, before it starts the job.",
 "And finally, you'll split a big job into a plan, and then the work.",
 "After each lesson, we work through an example together, step by step, with real replies."],
 ch="Introduction", course=COURSE, unit="Unit 3: Examples, Steps and Thinking",
 topics=["1  One example", "2  Several examples", "3  Think step by step", "4  Let it ask you", "5  Plan, then do"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "One Example", "show, don't tell",
 ["Lesson 1. One example.", "Some patterns are hard to describe, and easy to show."], "Lesson 1: One example")
add("bullets", ["When you describe a format in words, the model has to imagine what you mean. When you show one example, it can copy it.",
 "This is called one shot prompting: one example of the input, and the output you want.",
 "Examples carry many details at once: the length, the tone, the punctuation, the layout, even the use of emojis. Describing all of that would take a paragraph.",
 "End your prompt where the model should continue. If the example ends with, Riddle colon, then the new item should end with, Riddle colon, too."],
 ch="Why examples work", head="Why examples work",
 items=["Words describe; examples show", "One shot: one input and output", "An example carries many details", "End where the model should continue"])
worked(1, "describe vs show", "Ask for a book title in a fun pattern:\nfirst by describing the pattern, then\nby showing one example.", "one shot",
 ["Let's work through an example. We want silly book titles in a fixed pattern: a title, then a made up author whose name is a pun.",
  "First we'll describe the pattern in words. Then we'll show one example instead."])
api("Describing the pattern", ["@@d1 1", "@@d1 2", "@@d1 3"],
 [AB, 'show(ask("Write one joke book title about "', '    "sleep, with a made-up author whose "', '    "name is a pun on the topic."))'], [],
 [{"hl": [1, 2, 3]}, {"hl": [1, 2, 3], "out": 99}, {"hl": [1, 2, 3], "out": 99}], ch="Describing the pattern")
BOOK = ['EX = ("Topic: the weather\\n"', '  "Book: Will It Rain? by Clowdy Skies\\n"', '  "Topic: sleep\\nBook:")']
api("Showing one example", ["@@d2 1", "@@d2 2", "@@d2 3"],
 [AB] + BOOK + ["print(ask(EX))"], [],
 [{"hl": [1, 2]}, {"hl": [3, 4], "out": 99}, {"hl": [3, 4], "out": 99}], ch="Showing one example")
add("table", ["Step by step.", "@@d1tab 1", "@@d1tab 2", "@@d1tab 3"],
 ch="Step by step", head="Step by step: describe vs show", cols=["", "Described", "Shown"], widths=[3.0, 4.6, 4.6],
 rows=[["Layout", "@@", "@@"], ["Extra text", "@@", "@@"]])
tips(["Result: an example sets the exact layout", "Tip: end where the reply should start", "Tip: make the example as good as you want back"],
 ["The result: one example set the exact layout, with nothing extra.",
  "A tip. End the prompt exactly where the reply should start, like, Book colon.",
  "Another tip. Make your example as good as the result you want. The model copies the quality, not just the shape."])
mistakes(["A sloppy example", "An example on the same topic as the task", "Describing what one example would show"],
 ["Three mistakes to avoid.", "First, a sloppy example, with typos or a weak joke. The model copies those too.",
  "Second, an example on the same topic as the real task. The model may simply repeat it.",
  "Third, writing a long description when one example would show it all."])
practice("You want product names in the style\n'ZoomBoots - shoes that think fast'.\nHow would you prompt it?",
 "Show that one example, then 'Product:\nbackpack', and end with 'Name:'.",
 ["Your turn.", "You want product names in a style like: ZoomBoots, shoes that think fast. How would you prompt it?", "Pause and think.",
  "Show that example with its product, shoes, then give the new product, a backpack, and end with, Name colon.", "The model fills in the same pattern for the new product."], a_at=3)

# ---------------- Lesson 2
section(2, "Several Examples", "varied, fair and consistent",
 ["Lesson 2. Several examples.", "One example sets a pattern. Several examples teach a rule."], "Lesson 2: Several examples")
add("bullets", ["With two to five examples, the model can see what changes and what stays the same. This is called few shot prompting.",
 "Make the examples varied. If all your examples are short and happy, the model may think every answer should be short and happy.",
 "Make them fair. When you sort things into groups, include an example of every group, including the tricky cases.",
 "And make them consistent. Every example should follow exactly the same layout, so the model has no doubt about the pattern."],
 ch="Few-shot", head="Few-shot prompting",
 items=["2 to 5 examples teach a rule", "Varied: different lengths and moods", "Fair: every group, tricky cases too", "Consistent: one exact layout"])
worked(2, "sorting with examples", "Sort four school messages into\nURGENT, NORMAL or FYI: first with no\nexamples, then with three varied ones.", "few-shot",
 ["Let's work through an example. A student wants their school messages sorted into urgent, normal, or F Y I, meaning just for information.",
  "We'll try with no examples, and then with three varied examples."])
MSGS = ["msgs = [", '  "Bus 12 is cancelled tomorrow morning.",', '  "The library has new graphic novels.",', '  "Your science project is due in 2 weeks.",', '  "Signed form due today or miss the trip."]']
api("No examples", ["@@s0 1", "@@s0 2", "@@s0 3"],
 [AB] + MSGS + ["for m in msgs:", '    a = ask("Label this school message "', '        "URGENT, NORMAL or FYI: " + m)', "    print(a.strip().split(\"\\n\")[0][:40])"], [],
 [{"hl": [1, 2, 3, 4, 5]}, {"hl": [6, 7, 8, 9], "out": 99}, {"hl": [6, 7, 8, 9], "out": 99}], ch="No examples", maxh=6.2)
FEWX = ['FEW = """Label each school message.', "Answer with the label only.", "Message: Exam room changed, today 9am.", "Label: URGENT",
 "Message: Choir practice is on Thursdays.", "Label: NORMAL", "Message: The cafe has a new menu.", 'Label: FYI"""']
api("Three examples", ["@@s1 1", "@@s1 2", "@@s1 3"],
 ["# ask() and msgs as before"] + FEWX + ["for m in msgs:", '    print(ask(FEW + "\\nMessage: " + m', '              + "\\nLabel:"))'], [],
 [{"hl": [1, 2, 3, 4, 5, 6, 7, 8]}, {"hl": [9, 10, 11], "out": 99}, {"hl": [9, 10, 11], "out": 99}], ch="Three examples", pre=BASE + MSGS, maxh=6.2)
add("table", ["Step by step.", "@@s1tab 1", "@@s1tab 2", "@@s1tab 3"],
 ch="Step by step", head="Step by step: labels with and without examples", cols=["Message", "No examples", "3 examples"], widths=[5.0, 3.6, 3.6],
 rows=[["Bus 12 cancelled", "@@", "@@"], ["New graphic novels", "@@", "@@"], ["Project due in 2 weeks", "@@", "@@"], ["Signed form today", "@@", "@@"]])
tips(["Result: examples make answers consistent", "Tip: one example per group", "Tip: include a tricky case"],
 ["@@few result",
  "A tip. Include at least one example for every group.",
  "Another tip. Include a tricky case, such as a message that sounds urgent but isn't, so the model learns where the line is."])
mistakes(["All examples look alike", "Missing a group", "Examples with different layouts"],
 ["Three mistakes to avoid.", "First, examples that all look alike, so the model copies their length or mood instead of the rule.",
  "Second, leaving out a group, so the model rarely chooses it.",
  "Third, examples with slightly different layouts, which leaves the model unsure which one to follow."])
practice("You label movie reviews as GOOD, BAD\nor MIXED. Which examples should you\ninclude?",
 "One of each label, of different lengths,\nincluding a tricky 'MIXED' review.",
 ["Your turn.", "You label movie reviews as good, bad, or mixed. Which examples should you include?", "Pause and think.",
  "One example of each label, with different lengths, and at least one tricky mixed review, like great acting, but a boring ending.", "That covers every group, and shows where the line is."], a_at=3)

# ---------------- Lesson 3
section(3, "Think Step by Step", "reasoning before the answer",
 ["Lesson 3. Think step by step.", "For problems with several steps, how the model gets there matters."], "Lesson 3: Think step by step")
add("bullets", ["A model writes one piece at a time. If it writes the final answer first, it has to get it right without working anything out.",
 "When you ask it to think step by step first, the working becomes part of the text, and each step can build on the one before. That's like doing the problem on paper instead of in your head.",
 "Many modern models, including the one we're using, can also think privately before they reply. Asking for the steps still helps, because you can read and check them.",
 "Use it for math, logic, planning and anything with several steps. For a simple fact or a creative job, it only adds length."],
 ch="Why steps help", head="Why thinking step by step helps",
 items=["Answer first means no working", "Steps become text that later steps use", "You can read and check the steps", "Use it for multi-step problems"])
worked(3, "a tricky word problem", "Ask a multi-step problem about a school\ntrip, and ask for the working in short\nnumbered steps, then a final line.", "visible steps you can check",
 ["Let's work through an example. A school trip has a few costs to combine.",
  "We'll ask for short, numbered steps, and then one final answer line, so we can check every step."])
TRIP = ['q = ("A trip costs $240 for the bus, "', '     "split among 30 students, plus $6 "', '     "each for lunch. 4 students get free "', '     "lunch. What does the class pay in "', '     "total, and per paying-lunch student?")']
api("Steps you can check", ["@@m 1", "@@m 2", "@@m 3", "@@m 4"],
 [AB] + TRIP + ['show(ask(q + " Think step by step in short "', '    "numbered steps, then end with: "', '    "Answer: ..."))'], [],
 [{"hl": [1, 2, 3, 4, 5]}, {"hl": [6, 7, 8]}, {"hl": [6, 7, 8], "out": 99}, {"hl": [6, 7, 8], "out": 99}], ch="Steps you can check", maxh=6.4)
add("table", ["Step by step, let's check the model's working ourselves.", "The bus costs two hundred forty dollars, for the whole class.",
 "Lunch is six dollars for twenty six students, because four get free lunch. That's one hundred fifty six dollars.",
 "So the total is two hundred forty plus one hundred fifty six, which is three hundred ninety six dollars.", "@@mtab"],
 ch="Step by step", head="Step by step: check the working", cols=["Step", "Working", "Result"], widths=[3.0, 5.6, 3.6],
 rows=[["Bus", "$240 for the class", "$240"], ["Lunch", "26 \u00d7 $6", "$156"], ["Total", "$240 + $156", "$396"], ["Model said", "", "@@"]])
tips(["Result: visible steps you can check", "Tip: ask for a final 'Answer:' line", "Tip: check the steps, not just the answer"],
 ["The result: the steps were short and visible, so we could check each one.",
  "A tip. Ask for a final answer line, so the answer is easy to find.",
  "Another tip. Check the steps, not just the answer. A wrong step is the most common way a confident answer goes wrong."])
mistakes(["Steps for simple facts", "Skipping the check", "Asking for 'just the answer' on hard problems"],
 ["Three mistakes to avoid.", "First, asking for steps on simple facts or creative jobs, where they only add length.",
  "Second, skipping the check, because the steps look convincing.",
  "Third, asking for just the answer on a hard, multi step problem."])
practice("Which needs 'think step by step':\n(a) a poem about rain, (b) the cheapest\nphone plan for 3 people over 2 years?",
 "(b): it has several steps of arithmetic\nand comparison you'll want to check.",
 ["Your turn.", "Which prompt needs, think step by step? A poem about rain, or finding the cheapest phone plan for three people over two years?", "Pause and think.",
  "The phone plan. It has several steps of arithmetic and comparison, and you'll want to check each one.", "The poem doesn't need steps at all."], a_at=3)

# ---------------- Lesson 4
section(4, "Let It Ask You", "questions before answers",
 ["Lesson 4. Let it ask you.", "Sometimes you don't know what context the model needs. So let it tell you."], "Lesson 4: Let it ask you")
add("bullets", ["In Unit 2, we used the smart stranger test: give the facts a stranger would ask for. But sometimes you can't predict those questions.",
 "So turn it around. Ask the model to ask you questions first, before it starts the job.",
 "A good phrase is: before you start, ask me up to three questions you need answered to do this well.",
 "This works especially well for plans, advice, and anything personal, where the right answer depends on details only you know."],
 ch="Questions first", head="Let the model ask questions",
 items=["You can't always predict what's needed", "Ask it to ask you first", "'Ask me up to 3 questions'", "Great for plans and advice"])
worked(4, "a birthday plan", "Ask for help planning a birthday party,\nand tell the model to ask up to three\nquestions before it plans anything.", "questions before answers",
 ["Let's work through an example. We'll ask for help planning a birthday party.",
  "But first, we'll ask the model to ask us up to three questions."])
api("Questions first", ["@@q 1", "@@q 2", "@@q 3"],
 [AB, 'show(ask("Help me plan a birthday party "', '    "for my little sister. Before you "', '    "plan anything, ask me up to 3 short "', '    "questions you need answered. Only "', '    "ask the questions."))'], [],
 [{"hl": [1, 2, 3, 4, 5]}, {"hl": [1, 2, 3, 4, 5], "out": 99}, {"hl": [1, 2, 3, 4, 5], "out": 99}], ch="Questions first")
add("table", ["Step by step.", "@@qtab 1", "@@qtab 2", "@@qtab 3"],
 ch="Step by step", head="Step by step: what it asked", cols=["Question", "Why it matters"], widths=[6.4, 5.8],
 rows=[["@@", "@@"], ["@@", "@@"], ["@@", "@@"]])
tips(["Result: it found the missing context", "Tip: limit the number of questions", "Tip: answer in one message"],
 ["The result: the model found the missing context for us, and asked for it.",
  "A tip. Limit the number of questions, to three for example, or you may get a long survey.",
  "Another tip. Answer all the questions in one message, then let it do the job."])
mistakes(["Never letting it ask", "Answering only some questions", "Asking it to ask on simple tasks"],
 ["Three mistakes to avoid.", "First, never letting the model ask, and then blaming it for guessing.",
  "Second, answering only some of its questions, so it still has to guess the rest.",
  "Third, asking for questions on simple tasks, where they just slow you down."])
practice("Write a prompt for help choosing a\nlaptop that lets the model ask first.",
 "'Help me choose a laptop. First ask me\nup to 3 questions, then recommend.'",
 ["Your turn.", "Write a prompt for help choosing a laptop, that lets the model ask first.", "Pause and think.",
  "For example: help me choose a laptop. Before you recommend anything, ask me up to three questions about what I need.", "It will probably ask about your budget, and what you'll use it for."], a_at=3)

# ---------------- Lesson 5
section(5, "Plan, Then Do", "split a big job",
 ["Lesson 5. Plan, then do.", "Big jobs come out better in parts."], "Lesson 5: Plan, then do")
add("bullets", ["When one prompt asks for a whole long piece of work, quality often drops in the middle and at the end.",
 "Instead, split it. First, ask for a plan: an outline, a list of sections, or the steps. Check it, and fix it.",
 "Then ask for each part, one at a time, with the plan included, so every part fits the whole.",
 "This is called prompt chaining: the output of one prompt becomes part of the input to the next. You stay in control at every step."],
 ch="Prompt chaining", head="Plan, then do",
 items=["Long one-shot jobs lose quality", "Step 1: ask for a plan, check it", "Step 2: do each part with the plan", "The output of one prompt feeds the next"])
add("flow", ["Here is the flow.", "Ask for a short plan.", "Read it, and change anything you don't want.", "Ask for part one, including the plan.", "And repeat for each part, until the whole job is done.", "You check the direction early, before any long writing happens."],
 ch="The flow", head="Prompt chaining",
 boxes=["Ask for\na plan", "Check and\nfix it", "Write part 1\nwith the plan", "Repeat for\neach part"], steps=[1, 2, 3, 4], at=[1, 2, 3, 4, 5], note="Check the direction before the long writing")
worked(5, "a short story in two steps", "Ask for a 3-part outline of a short\nstory, then write only part 1 using\nthat outline.", "the output of one prompt feeds the next",
 ["Let's work through an example. We'll write a very short story about a robot who's afraid of the dark.",
  "First, a three part outline. Then, part one only, with the outline included."])
api("Step 1: the plan", ["@@p1 1", "@@p1 2", "@@p1 3"],
 [AB, 'plan = ask("Outline a 3-part story for "', '    "kids about a robot who is afraid of "', '    "the dark. One line per part, numbered, "', '    "no other text.")', "show(plan)"], [],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5], "out": 99}, {"hl": [5], "out": 99}], ch="Step 1: the plan", save="plan")
api("Step 2: part 1", ["@@p2 1", "@@p2 2", "@@p2 3"],
 ["# ask(), show() and plan as before", 'show(ask("Here is a story outline:\\n" + plan', '    + "\\nWrite only part 1, in 3 short "', '    "sentences for kids, plain text."))'], [],
 [{"hl": [1, 2, 3]}, {"hl": [1, 2, 3], "out": 99}, {"hl": [1, 2, 3], "out": 99}], ch="Step 2: part 1", carry="plan")
add("table", ["Step by step.", "@@ptab 1", "@@ptab 2", "@@ptab 3"],
 ch="Step by step", head="Step by step: plan, then do", cols=["Step", "What we got"], widths=[3.6, 8.6],
 rows=[["Plan", "@@"], ["Part 1", "@@"]])
tips(["Result: each part follows the plan", "Tip: fix the plan before writing", "Tip: include the plan every time"],
 ["The result: part one followed the plan exactly, and stayed short and focused.",
  "A tip. Fix the plan before any long writing. Changing an outline takes seconds. Rewriting a whole story takes much longer.",
  "Another tip. Include the plan in every later prompt, so each part fits the whole."])
mistakes(["One giant prompt for a long job", "Skipping the check of the plan", "Forgetting the plan in later prompts"],
 ["Three mistakes to avoid.", "First, one giant prompt for a long job.",
  "Second, skipping the check of the plan, so a weak idea becomes a long weak piece.",
  "Third, forgetting to include the plan in later prompts, so the parts don't fit together."])
practice("You need a 5-slide presentation on\nsolar power. How would you split it?",
 "Ask for a 5-line slide plan, fix it,\nthen write each slide with the plan.",
 ["Your turn.", "You need a five slide presentation on solar power. How would you split the job?", "Pause and think.",
  "First ask for a plan, one line per slide. Fix it. Then ask for each slide's text, one at a time, including the plan.", "You control the story before any slide is written."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "a style copier",
 ["Now, let's put the whole unit together.", "We'll build a style copier, which rewrites plain notes in your own way of writing."], "The whole unit: a style copier")
add("bullets", ["Here is the task. You write short messages to your group project team, and you have your own style: friendly, short, often with an exclamation mark.",
 "Describing a style is hard. Showing it is easy. So we'll use three varied examples of plain notes, and how you'd write them.",
 "Then the copier rewrites new notes in the same style.",
 "And we'll add a check step: the model rates whether each rewrite kept every fact."],
 ch="The task", head="The task: a style copier",
 items=["Your own short, friendly style", "Show it with 3 varied examples", "Rewrite new notes in that style", "Check: were all facts kept?"])
code("The copier: the code", ["Here is the code. EX holds three examples: a plain note, and your version of it.",
 "They're varied: a change of plan, a request, and a deadline.",
 "The copy function adds a new note, and ends with, Mine colon, so the model continues the pattern.",
 "And the check function asks a separate question: does the rewrite keep every fact from the note? Answer yes or no."],
 [AB] + STYLE + ["def copy(note):", '    return ask(EX + f"\\nNote: {note}\\nMine:")', "def check(note, new):",
  '    q = f"Note: {note}\\nRewrite: {new}\\n"', '    return ask(q + "Does the rewrite keep "', '      "every fact in the note? Answer YES "', '      "or NO only.")'], [],
 [{"hl": [1, 2, 3, 4, 5, 6, 7, 8]}, {"hl": [3, 5, 7]}, {"hl": [9, 10]}, {"hl": [11, 12, 13, 14, 15]}], ch="The copier: the code", run=False, maxh=6.4)
COPYDEF = STYLE + ["def copy(note):", '    return ask(EX + f"\\nNote: {note}\\nMine:")', "def check(note, new):",
  '    q = f"Note: {note}\\nRewrite: {new}\\n"', '    return ask(q + "Does the rewrite keep "', '      "every fact in the note? Answer YES "', '      "or NO only.")']
api("The copier: the results", ["@@cp 1", "@@cp 2", "@@cp 3", "@@cp 4"],
 ["# ask(), copy() and check() as before", "notes = [", ' "The library closes early at 3pm today.",', ' "We need two more slides by Monday.",',
  ' "Sara will present the first part."]', "for n in notes:", "    new = copy(n).strip()", "    print(new)", '    print("  facts kept:", check(n, new))'], [],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5, 6, 7], "out": 99}, {"hl": [8], "out": 99}, {"hl": [5, 6, 7, 8], "out": 99}], ch="The copier: the results", pre=BASE + COPYDEF, maxh=6.2)
add("table", ["Let's read the results together.", "@@cptab 1", "@@cptab 2", "@@cptab 3"],
 ch="Reading the results", head="Reading the results", cols=["Note", "Rewrite", "Facts kept"], widths=[4.2, 5.6, 2.4],
 rows=[["Library closes at 3pm", "@@", "@@"], ["Two more slides by Monday", "@@", "@@"], ["Sara presents part 1", "@@", "@@"]])
add("bullets", ["How could you take this further?",
 "Use your own real messages as the three examples.",
 "Add a fourth example for a case the copier gets wrong.",
 "And if a check ever says no, rewrite that note again automatically. In the next unit, you'll learn to shape the output exactly: lists, tables, lengths and tone."],
 ch="Going further", head="Going further",
 items=["Use your own real messages", "Add an example for a hard case", "Retry when the check says NO", "Next unit: shaping the output"])
add("bullets", ["Let's collect the whole unit in five lines.",
 "One example can show a pattern better than a paragraph.",
 "Several examples should be varied, fair and consistent.",
 "For multi-step problems, ask for steps you can check.",
 "When you're unsure what's needed, let the model ask you first.",
 "And for big jobs, plan first, then do each part with the plan."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["One example shows a pattern", "Several: varied, fair, consistent", "Steps you can check", "Let it ask you first", "Plan, then do"])
practice("A friend wants emails rewritten in\ntheir style, and the facts checked.\nWhich techniques from this unit help?",
 "3 varied examples of their style, a\nseparate check prompt for the facts.",
 ["One last question.", "A friend wants their emails rewritten in their own style, with every fact checked. Which techniques from this unit help?", "Pause and think.",
  "Three varied examples of their style, and a separate check prompt that asks whether every fact was kept.", "Exactly the style copier you just built."], a_at=3)
add("outro", ["That's Unit 3. You can now show instead of tell, choose good examples, get working you can check, let the model ask you questions, and split big jobs into a plan and the parts.",
 "Try it yourself: build your own style copier with three of your real messages, and test it on three new notes.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 4, shaping the output: exact lengths, lists, tables, reading levels and tone, and getting results you can paste straight into a document, a spreadsheet or a slide. See you there."], next="Next: Unit 4, Shaping the Output")

load_api(S, META["slug"])
if __name__ == "__main__":
    import sys
    if "capture" in sys.argv: capture(S, META["slug"], redo=sys.argv[sys.argv.index("capture") + 1:])
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), s["head"], l)
    todo = [s["head"] if "head" in s else s["kind"] for s in S if any("@@" in x for x in s["say"]) or "@@" in str(s.get("rows", ""))]
    if todo: print("TODO after capture:", todo)
