from pe_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, capture, SETUP, ASK, SAY, BASE
META = dict(
 slug="pe_u2", course=COURSE, unit_no=2, unit=UNITS[1], units=UNITS,
 title="Turn Any Vague Prompt into a Great One: The 5 Parts of a Prompt | Prompt Engineering Unit 2",
 summary="Learn the five parts of a strong prompt and see, with real replies from Claude, how each one changes the answer. You give the model a clear task with one main job, a role and an audience, the context it can't guess, a format and length, and limits phrased as what to do. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a prompt ladder: one vague request improved one part at a time, with the real reply at every step. Every program shown was run against the real API, and the replies on screen are real replies.",
 prev="Prompt Engineering and Using AI Tools, Unit 1: How AI Chat Tools Work", next="Prompt Engineering and Using AI Tools, Unit 3: Examples, Steps and Thinking",
 tags="prompt engineering, how to write a good prompt, prompt structure, role prompting, prompt context, prompt format, AI prompts for students, ChatGPT prompts, Claude prompts, prompt engineering for beginners, Sigma AI Academy",
 hashtags="#AI #PromptEngineering #AITools",
 thumb=("PROMPT ENGINEERING  ·  UNIT 2", "5 PARTS", "PROMPT", "turn vague into great"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def api(*a, **k):
    k["api"] = True; k.setdefault("stack", True); k.setdefault("pre", BASE); code(*a, **k)
AB = "# ask() and show() as before"
def P(text):
    """a long prompt string as short code lines"""
    import textwrap
    parts = textwrap.wrap(text, 34, drop_whitespace=False)
    return ['p = (' + repr(parts[0])] + ['     ' + repr(x) for x in parts[1:-1]] + ['     ' + repr(parts[-1]) + ')'] if len(parts) > 1 else ['p = ' + repr(text)]

V0 = "Write about recycling."
V5 = ("You are a science teacher. Write a speech for a school assembly, for students aged 11 to 13, "
      "asking them to recycle more. Our school's recycling bins are often full of food waste, which ruins "
      "the paper inside. Write 4 short sentences that can be read aloud in 20 seconds, plain text. "
      "End with one simple action students can take today.")

# ---------------- Hook
api("Four words vs five parts", ["Here's a four word prompt: write about recycling. The reply is three hundred twenty nine words long: an essay, about recycling in general.", "Now the same job, with all five parts of a good prompt: a role, an audience, the real problem at this school, a length, and a clear ending. Here's the reply. Our recycling bins keep filling up with leftover food. That food soaks into the paper and ruins it.", "One soggy sandwich can spoil a whole bin of good paper. And it ends with one thing to do today. Short, specific, and ready to read out at an assembly.",
 "In this video, you'll learn the five parts that made the difference, and a checklist you can use on any prompt, in any A I tool."],
 [AB, 'a = ask("Write about recycling.")', 'print(len(a.split()), "words")', "# full: the same task, with all 5 parts", "show(ask(full))"], [],
 [{"hl": [1, 2], "out": 1}, {"hl": [3, 4], "out": 99}, {"hl": [3, 4], "out": 99}, {}], ch="Four words vs five parts", pre=BASE + [f"full = {V5!r}"])
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Prompt Engineering and Using AI Tools, Unit 2: the parts of a good prompt.",
 "First, you'll learn to state the task, with one clear main job.",
 "Then you'll give the model a role, and tell it who the answer is for.",
 "Next, you'll add the context that the model can't possibly guess.",
 "Then you'll ask for a format and a length, so you get something you can use.",
 "And finally, you'll set limits, and learn why saying what to do works better than saying what not to do.",
 "After each lesson, we work through an example together, step by step, with real replies."],
 ch="Introduction", course=COURSE, unit="Unit 2: The Parts of a Good Prompt",
 topics=["1  The task", "2  Role and audience", "3  Context", "4  Format and length", "5  Limits"], at=[2, 3, 4, 5, 6])
add("table", ["Here are the five parts, in one table. We'll go through them one lesson at a time.",
 "The task says what to do. The role and audience say who is speaking, and to whom.",
 "The context gives the facts the model can't know.",
 "The format says what the answer should look like, and how long it should be.",
 "And the limits say where the edges are. Not every prompt needs all five. But when a reply disappoints you, one of these is usually missing."],
 ch="The five parts", head="The five parts of a prompt", cols=["Part", "Answers the question"], widths=[3.8, 8.4],
 rows=[["Task", "What exactly should be done?"], ["Role and audience", "Who speaks, and to whom?"], ["Context", "What facts can't it guess?"], ["Format and length", "What should it look like?"], ["Limits", "Where are the edges?"]])

# ---------------- Lesson 1
section(1, "The Task", "one clear main job",
 ["Lesson 1. The task.", "Every prompt starts with a job. The clearer the job, the better the reply."], "Lesson 1: The task")
add("bullets", ["A good task starts with a strong action word: explain, summarize, compare, list, rewrite, check, or plan.",
 "Weak words like, help me with, or, write about, leave the real job unsaid. Help how? Write what?",
 "Give one main job per prompt. If you ask for a summary, a quiz and a poem all at once, each part tends to get less attention.",
 "And say what the result is for. Summarize this for my revision notes is a different job from summarize this for a news post."],
 ch="A clear task", head="A clear task",
 items=["Start with a strong action word", "'Help me with' hides the real job", "One main job per prompt", "Say what the result is for"])
add("compare", ["Here are three vague tasks, and a clear version of each.",
 "Help me with my essay, becomes: suggest three ways to make my essay's opening sentence stronger.",
 "Write about volcanoes, becomes: explain how a volcano erupts, as a numbered list of four steps.",
 "And do something with this data, becomes: find the month with the highest sales in this table."],
 ch="Vague to clear", head="Vague tasks, clear tasks",
 left=("Vague", ["Help me with my essay", "Write about volcanoes", "Do something with this data"]),
 right=("Clear", ["Suggest 3 stronger openings", "Explain an eruption in 4 steps", "Find the best sales month"]), at=[1, 2, 3, 1, 2, 3])
add("table", ["Here are some strong action words, and what each one asks for.",
 "Explain asks for how or why something works. Summarize asks for the main points, shorter than the original.",
 "Compare asks for similarities and differences, often best as a table. List asks for separate items, usually with a number.",
 "Rewrite keeps the meaning, and changes the style or the level. Check asks the model to look for mistakes, and to say what they are.",
 "And plan asks for steps in order, with times or dates. Pick the word that matches the job, and the reply starts in the right direction."],
 ch="Action words", head="Strong action words", cols=["Word", "Asks for"], widths=[3.2, 9.0],
 rows=[["Explain", "How or why something works"], ["Summarize", "The main points, shorter"], ["Compare", "Similarities and differences"], ["List", "Separate items, with a number"],
       ["Rewrite", "Same meaning, new style or level"], ["Check", "Mistakes, named one by one"], ["Plan", "Steps in order, with times"]], at=[1, 1, 2, 2, 3, 3, 4])
worked(1, "a vague task, a clear task", "Ask about a poem with 'help me with\nthis poem', then with one clear job:\nexplain one line's meaning.", "one clear main job",
 ["Let's work through an example. A student is reading a short poem, and is stuck on one line.",
  "First, we'll use a vague task. Then a clear one."])
POEM = ['poem = ("The lighthouse keeps its single "', '  "eye\\non ships it never gets to meet;"', '  "\\nit lights the way and stays "', '  "behind,\\na guard with stone instead "', '  "of feet.")']
api("Help me with this poem", ["Here's the poem: four lines about a lighthouse that keeps watch over ships, but never gets to meet them. And the vague prompt: help me with this poem.", "The reply is two hundred thirty three words, and it starts: this is a strong start. Here's what's working. The model thought we had written the poem, and wanted feedback. That's a fair guess, but it's the wrong job."],
 [AB] + POEM + ['a = ask("Help me with this poem.\\n" + poem)', 'print(len(a.split()), "words")', "show(a.split(\"\\n\")[0])"], [],
 [{"hl": [1, 2, 3, 4, 5]}, {"hl": [6, 7, 8], "out": 99}], ch="Help me with this poem")
api("One clear job", ["Now one clear job: explain what the last line of this poem means, in two sentences.", "Here's the reply. The last line casts the lighthouse as a guard, whose feet are its stone foundation. So it can watch over and protect ships, but never move or follow them.", "And then the meaning: the steadiness that makes it a reliable guide also keeps it rooted, and alone. Exactly the line we were stuck on, and nothing else."],
 ["# ask(), show() and poem as before", 'show(ask("Explain what the last line of "', '    "this poem means, in 2 sentences.\\n"', '    + poem))'], [],
 [{"hl": [1, 2, 3]}, {"hl": [1, 2, 3], "out": 99}, {"hl": [1, 2, 3], "out": 99}], ch="One clear job", pre=BASE + POEM)
add("table", ["Step by step.", "The vague prompt got two hundred thirty three words. The clear one got two sentences.", "The vague prompt answered a question we didn't ask: feedback on our writing.", "The clear prompt answered the real question. A strong action word, explain, and one target, the last line, made the difference."],
 ch="Step by step", head="Step by step: vague vs clear task", cols=["", "Help me with", "Explain the last line"], widths=[3.0, 4.6, 4.6],
 rows=[["Length", "233 words", "2 sentences"], ["Answered the real question?", "No: gave feedback", "Yes"]])
tips(["Result: a clear verb gets a focused reply", "Tip: name the one thing you're stuck on", "Tip: split big jobs into several prompts"],
 ["The result: a clear action word, and one main job, gets a focused reply.",
  "A tip. Name the exact thing you're stuck on: this line, this step, this paragraph.",
  "Another tip. For a big job, use several prompts, one after another. We'll practice that in Unit 5."])
mistakes(["'Help me with...' as the whole task", "Five jobs in one prompt", "Not saying what it's for"],
 ["Three mistakes to avoid.", "First, using help me with as the whole task.",
  "Second, packing five different jobs into one prompt.",
  "Third, not saying what the result is for, so the model has to guess the right level of detail."])
practice("Make this task clear:\n'Help me with fractions.'",
 "'Explain how to add 1/3 and 1/4, step\nby step, then give me one to try.'",
 ["Your turn.", "Make this task clear: help me with fractions.", "Pause and think.",
  "For example: explain how to add one third and one quarter, step by step, then give me one similar question to try.", "Now the job, the example and the next step are all clear."], a_at=3)

# ---------------- Lesson 2
section(2, "Role and Audience", "who speaks, and to whom",
 ["Lesson 2. Role and audience.", "The same facts can be explained in very different ways, depending on who speaks, and who listens."], "Lesson 2: Role and audience")
add("bullets", ["A role tells the model what kind of expert to be: a science teacher, a careful editor, a friendly coach, or a strict exam marker.",
 "A role brings a style and a focus with it. An editor looks for unclear sentences. An exam marker looks for missing steps.",
 "The audience tells the model who will read the answer: their age, what they already know, and why they're reading.",
 "Of the two, the audience usually matters more. Explain it to a ten year old changes the words, the examples and the length, all at once."],
 ch="Role and audience", head="Role and audience",
 items=["Role: what kind of expert to be", "A role brings a style and a focus", "Audience: who reads, what they know", "The audience often matters most"])
add("bullets", ["Which roles actually help? The ones that bring a clear way of working.",
 "A strict exam marker checks every step, and doesn't give easy marks. A friendly coach encourages, and suggests one next step at a time.",
 "A careful editor looks for unclear sentences, and leaves your ideas alone. A science teacher explains with examples, and checks understanding.",
 "Fancy titles add little. You are a world class genius doesn't tell the model how to work. A role with a job description does."],
 ch="Roles that help", head="Roles that help",
 items=["A role brings a way of working", "Exam marker, coach, editor, teacher", "Each one checks for different things", "Skip fancy titles; describe the job"])
worked(2, "one question, two audiences", "Explain what a vaccine does for a\n7-year-old, then for a medical student.\nSame question, two audiences.", "the audience changes everything",
 ["Let's work through an example. We'll ask what a vaccine does.",
  "Once for a seven year old, and once for a medical student. Both in two sentences."])
api("Two audiences", ["The question, q, is: explain what a vaccine does, in two sentences. Then we add an audience: for a seven year old, and for a medical student.", "We print the number of words, and the start of each reply. For the seven year old: fifty words. A vaccine is like a practice drill for your body. It shows your body's germ fighters a harmless picture of a germ.", "For the medical student: sixty words. A vaccine presents antigens from a pathogen, live attenuated, inactivated, subunit, toxoid, viral vector or m R N A.", "Almost the same length, and the same two sentences. But a completely different vocabulary, and a completely different picture."],
 [AB, 'q = ("Explain what a vaccine does, "', '     "in 2 sentences, ")', 'for who in ["for a 7-year-old.",', '            "for a medical student."]:', "    a = ask(q + who)", '    print(len(a.split()), "words:")', "    show(a[:130])"], [],
 [{"hl": [1, 2]}, {"hl": [3, 4, 5, 6, 7], "out": 99}, {"hl": [3, 4, 5, 6, 7], "out": 99}, {"hl": [3, 4, 5, 6, 7], "out": 99}], ch="Two audiences")
add("table", ["Step by step.", "For the seven year old, the key words were practice drill and germ fighters.", "For the medical student: antigens, pathogens and vaccine types.", "One picture is a game, and the other is the immune system itself. The audience changed everything except the facts."],
 ch="Step by step", head="Step by step: two audiences", cols=["", "7-year-old", "Medical student"], widths=[3.0, 4.6, 4.6],
 rows=[["Key words", "Drill, germ-fighters", "Antigens, pathogens"], ["Picture used", "A practice drill", "The immune system"]])
tips(["Result: the audience sets the level", "Tip: give an age or a level", "Tip: add a role for a point of view"],
 ["The result: the audience set the words, the level and the picture, all from one short phrase.",
  "A tip. Give a concrete age or level, like, a fourteen year old, or, someone who has never coded. That works better than, simple.",
  "Another tip. Add a role when you want a point of view, such as an exam marker who checks your answer."])
mistakes(["'Explain simply' with no audience", "A grand role, no real task", "Writing for yourself, not the reader"],
 ["Three mistakes to avoid.", "First, saying, explain simply, with no audience. Simple for whom?",
  "Second, a grand role, like, you are the world's best genius, with no real task. A role helps, but it can't replace a clear job.",
  "Third, forgetting the real reader. If the answer is for your little brother, say so, not your own level."])
practice("Add a role and an audience:\n'Check my answer to this physics problem.'",
 "'You are a strict exam marker. Check my\nanswer as you would for a 16-year-old.'",
 ["Your turn.", "Add a role and an audience to this prompt: check my answer to this physics problem.", "Pause and think.",
  "For example: you are a strict exam marker. Check my answer as you would for a sixteen year old's exam, and point out any missing steps.", "The role sets how strict to be, and the audience sets the level."], a_at=3)

# ---------------- Lesson 3
section(3, "Context", "the facts it can't guess",
 ["Lesson 3. Context.", "The model knows a lot about the world, and nothing about your situation."], "Lesson 3: Context")
add("bullets", ["Context is the background: the facts about your situation that the model can't possibly know.",
 "For a party plan, that's the number of guests, the budget, and that one friend can't eat nuts. For a study plan, it's the exam date, and the topics you find hard.",
 "Without context, the model fills the gaps with average guesses. You get a generic answer that fits nobody in particular.",
 "A good test: imagine giving the prompt to a smart stranger. What would they need to ask you before they could do a great job? Put those answers in."],
 ch="What is context?", head="What is context?",
 items=["Facts about your situation", "Numbers, dates, needs, limits", "Missing context means generic answers", "The smart stranger test"])
add("bullets", ["Where should context go in a prompt? A simple order works well.",
 "First, the background: who you are, and the situation. Then the facts: the numbers, the dates, and the materials, like your notes.",
 "Then the task itself, with the format and the limits.",
 "When you paste a long document, put it first, and put your question at the end. The model reads everything, but a request at the end is clear and easy to follow."],
 ch="Where context goes", head="Where context goes",
 items=["Background first: who and where", "Then the facts and materials", "Then the task, format and limits", "Long documents first, question last"])
worked(3, "planning with and without context", "Ask for a weekend study plan, then\nadd the facts: the test, the date,\nthe weak topic and the time free.", "the smart stranger test",
 ["Let's work through an example. A student wants a study plan for the weekend.",
  "We'll ask with no context first, and then with the facts a smart stranger would need."])
CTX = ['p = ("Make me a study plan for this "', '     "weekend. My biology test is on "', '     "Monday. I am fine on cells but weak "', '     "on genetics. I can study 2 hours on "', '     "Saturday and 1 hour on Sunday. "', '     "Plain text, at most 6 lines.")']
api("No context", ["First, with no context: make me a study plan for this weekend.", "The reply is three hundred forty two words, and starts with a big heading: weekend study plan. A general plan for any student, any subject."],
 [AB, 'a = ask("Make me a study plan for this "', '        "weekend.")', 'print(len(a.split()), "words")', "show(a.split(\"\\n\")[0])"], [],
 [{"hl": [1, 2]}, {"hl": [3, 4], "out": 99}], ch="No context")
api("With context", ["Now with the facts a smart stranger would need. The biology test is on Monday. I'm fine on cells, but weak on genetics. I can study two hours on Saturday, and one hour on Sunday. Plain text, at most six lines.", "Here's the plan. Saturday starts with the genetics basics, then Punnett squares, then a one page summary from memory.", "Sunday has mixed genetics practice, a quick cells refresher, and a final read of the summary sheet. The times add up to exactly two hours, and one hour."],
 [AB] + CTX + ["show(ask(p))"], [],
 [{"hl": [1, 2, 3, 4, 5, 6]}, {"hl": [7], "out": 99}, {"hl": [7], "out": 99}], ch="With context", maxh=6.2)
add("table", ["Step by step.", "Without context, the plan was about studying in general. With context, it was about genetics, with a short cells refresher.", "Without context, it couldn't know our time. With context, it fit two hours and one hour exactly.", "And only one of them is a plan you could follow this weekend."],
 ch="Step by step", head="Step by step: the effect of context", cols=["", "No context", "With context"], widths=[3.0, 4.6, 4.6],
 rows=[["Subject", "Any", "Genetics, then cells"], ["Fits the time?", "Unknown", "2 h + 1 h"], ["Usable today?", "Not really", "Yes"]])
tips(["Result: context turns generic into personal", "Tip: numbers, dates and needs", "Tip: the smart stranger test"],
 ["The result: context turned a generic plan into one that fits this student, this test, and this weekend.",
  "A tip. The most useful context is usually concrete: numbers, dates, names of topics, and special needs.",
  "Another tip. Use the smart stranger test before you press send."])
mistakes(["Assuming it knows your class or school", "Hiding the real constraint", "Pasting private details"],
 ["Three mistakes to avoid.", "First, assuming the model knows your class, your teacher or your school's rules.",
  "Second, hiding the real constraint, like only having one hour, and then being surprised by a three hour plan.",
  "Third, pasting private details that aren't needed: full names, addresses, passwords or other people's information. Give the facts that matter, not personal data."])
practice("You want gift ideas for your aunt.\nWhat context would help most?",
 "Her interests, your budget, the\noccasion, and what she already has.",
 ["Your turn.", "You want gift ideas for your aunt. What context would help the model most?", "Pause and think.",
  "Her interests, your budget, the occasion, and anything she already has, or doesn't like.", "With those four facts, the ideas stop being generic."], a_at=3)

# ---------------- Lesson 4
section(4, "Format and Length", "what the answer looks like",
 ["Lesson 4. Format and length.", "A great answer in the wrong shape is hard to use."], "Lesson 4: Format and length")
add("bullets", ["Format is the shape of the answer: a paragraph, a numbered list, a table, a set of flashcards, an email, or a single word.",
 "Length is how much: give a number, like three bullet points, fifty words, or one sentence. Words like short or brief mean different things to different people.",
 "Think about where the answer is going. Into your notes? A message to a friend? A slide? Ask for the shape that fits.",
 "And if you want plain text, with no headings or bold, say so. Chat tools often add them by default."],
 ch="Format and length", head="Format and length",
 items=["Format: the shape of the answer", "Length: give a number", "Ask for the shape you'll use", "Say 'plain text' if you want it"])
add("table", ["Here are some formats that work well, and when to use them.",
 "A numbered list, for steps you'll follow in order.",
 "A table, for comparing several things on the same points.",
 "Question and answer pairs, for flashcards and revision.",
 "And one line, for a single fact, a title, or a label."],
 ch="Useful formats", head="Useful formats", cols=["Format", "Best for"], widths=[4.4, 7.8],
 rows=[["Numbered list", "Steps to follow in order"], ["Table", "Comparing things on the same points"], ["Q and A pairs", "Flashcards and revision"], ["One line", "A fact, a title or a label"]])
add("bullets", ["One more thing about format: chat tools and plain text are different places.",
 "A chat tool turns symbols like hash signs and stars into headings and bold text. That looks good on screen.",
 "But paste that reply into a message, a form, or a program, and the symbols come with it.",
 "So if the text is going anywhere other than the chat window, ask for plain text, and say where it's going."],
 ch="Plain text", head="Formatting vs plain text",
 items=["Chat tools show headings and bold", "The symbols come with a paste", "Elsewhere? Ask for plain text", "Say where it's going"])
worked(4, "notes into flashcards", "Turn a short text about the water\ncycle into exactly 3 flashcards, in\na fixed Q: / A: format.", "a format you can use straight away",
 ["Let's work through an example. We have a short text about the water cycle.",
  "We'll ask for exactly three flashcards, each as a question line and an answer line."])
WATER = ['notes = ("Water evaporates from oceans when "', '  "the sun heats it. The vapour cools and "', '  "condenses into clouds. Water falls as "', '  "rain or snow, and flows back to the sea.")']
api("Three flashcards", ["Here are the notes about the water cycle: water evaporates, condenses into clouds, falls as rain or snow, and flows back to the sea.", "The prompt asks for exactly three flashcards. Each one is two lines: Q colon, and A colon, with a blank line between cards, and no other text.", "Here are the cards. What causes water to evaporate from the oceans? Heat from the sun. How do clouds form? Water vapour cools and condenses into clouds.", "And what happens to water after it falls as rain or snow? It flows back to the sea. Three cards, in our format, with nothing else."],
 [AB] + WATER + ['show(ask("Turn these notes into exactly 3 "', '    "flashcards. Format each as two lines: "', '    "Q: ... and A: ..., with a blank line "', '    "between cards. No other text.\\n\\n"', "    + notes))"], [],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5, 6, 7, 8, 9]}, {"hl": [5, 6, 7, 8, 9], "out": 99}, {"hl": [5, 6, 7, 8, 9], "out": 99}], ch="Three flashcards", maxh=6.2)
add("table", ["Step by step.", "Exactly three cards: yes.", "Every card has a Q line and an A line: yes.", "And no extra text before or after: yes. It's ready to paste into a flashcard app."],
 ch="Step by step", head="Step by step: did it follow the format?", cols=["Check", "Result"], widths=[7.0, 5.2],
 rows=[["Exactly 3 cards?", "Yes"], ["Q: and A: lines?", "Yes"], ["No extra text?", "Yes"]])
tips(["Result: a shape you can paste and use", "Tip: show the exact layout you want", "Tip: numbers beat 'short'"],
 ["The result: a precise format gave us cards we could paste straight into a flashcard app.",
  "A tip. Show the exact layout you want, like Q colon and A colon, rather than describing it.",
  "Another tip. Numbers beat words like short. Three cards, fifty words, one sentence."])
mistakes(["'Make it short'", "Forgetting where it's going", "Not saying 'no other text'"],
 ["Three mistakes to avoid.", "First, asking for short, instead of a number.",
  "Second, forgetting where the answer is going, and getting a long essay when you needed one line for a slide.",
  "Third, not saying, no other text, when you plan to paste the answer somewhere. Otherwise you may get a friendly sentence before and after."])
practice("Ask for a comparison of cats and dogs\nas pets in a useful format.",
 "'Compare cats and dogs as pets in a\ntable: cost, time needed, space needed.'",
 ["Your turn.", "Ask for a comparison of cats and dogs as pets, in a useful format.", "Pause and think.",
  "For example: compare cats and dogs as pets in a table, with rows for cost, time needed each day, and space needed.", "A table is the natural shape for comparing things on the same points."], a_at=3)

# ---------------- Lesson 5
section(5, "Limits", "say what to do",
 ["Lesson 5. Limits.", "Limits mark the edges of the job. How you phrase them matters."], "Lesson 5: Limits")
add("bullets", ["Limits are rules about what the answer must, or must not, contain: stay under a reading level, use only the text I gave you, don't give the final answer, or avoid technical words.",
 "Here's a useful trick. Say what to do, rather than only what not to do. Don't use jargon, works less well than, use everyday words a twelve year old knows.",
 "A positive instruction gives the model a target. A negative one only removes one wrong path, and leaves many others open.",
 "And keep limits few and important. Ten small rules compete with each other, and with the task."],
 ch="Setting limits", head="Setting limits",
 items=["Rules for what's in and what's out", "Say what to do, not only what not to do", "A target beats a ban", "Few, important limits"])
add("table", ["Here are some common don'ts, turned into dos.",
 "Don't be long, becomes: at most three sentences.",
 "Don't use jargon, becomes: use words a twelve year old knows.",
 "Don't make things up, becomes: use only the facts in my notes, and say, not in my notes, if something is missing.",
 "And don't give the answer, becomes: give one hint, as a question. Each do gives the model a clear target to aim at."],
 ch="Don'ts into dos", head="Don'ts into dos", cols=["Instead of", "Say"], widths=[4.6, 7.6],
 rows=[["Don't be long", "At most 3 sentences"], ["Don't use jargon", "Words a 12-year-old knows"], ["Don't make things up", "Only facts from my notes"], ["Don't give the answer", "One hint, as a question"]])
worked(5, "a hint, not the answer", "A tutor must help with 3x + 5 = 20\nwithout solving it. Try 'don't give\nthe answer', then a positive version.", "positive limits",
 ["Let's work through an example. A tutor must help with the equation three x plus five equals twenty, without solving it for the student.",
  "First, a negative limit: don't give the answer. Then a positive one: give exactly one hint, as a question."])
api("A negative limit", ["First, the negative limit: help me solve three x plus five equals twenty. Don't give me the answer.", "The reply is one hundred forty five words. It starts: let's work through it step by step. It never states the answer.", "But it lays out every step, with headings and bullet points: undo the plus five, then undo the times three, then check. The student only has to do the arithmetic. Most of the thinking was done for them."],
 [AB, 'a = ask("Help me solve 3x + 5 = 20. "', '        "Don\'t give me the answer.")', 'print(len(a.split()), "words")', "show(a.split(\"\\n\")[0])"], [],
 [{"hl": [1, 2]}, {"hl": [3, 4], "out": 99}, {"hl": [3, 4], "out": 99}], ch="A negative limit")
api("A positive limit", ["Now the positive limit: I'm solving three x plus five equals twenty. Give me exactly one hint, as a question, that helps me take the first step.", "Here's the reply: what could you do to both sides of the equation, to get the term with x by itself?", "One question. The student still has to think: subtract five from both sides. That's what a good tutor does."],
 [AB, 'show(ask("I am solving 3x + 5 = 20. "', '    "Give me exactly one hint, as a "', '    "question, that helps me take the "', '    "first step."))'], [],
 [{"hl": [1, 2, 3, 4]}, {"hl": [1, 2, 3, 4], "out": 99}, {"hl": [1, 2, 3, 4], "out": 99}], ch="A positive limit")
add("table", ["Step by step.", "The negative limit got one hundred forty five words. The positive one got one sentence.", "With only a ban, the model worked out the whole method, and left just the arithmetic.", "With a target, one hint as a question, the student still does the thinking."],
 ch="Step by step", head="Step by step: negative vs positive", cols=["", "Don't give the answer", "One hint, as a question"], widths=[3.0, 4.6, 4.6],
 rows=[["Length", "145 words", "1 question"], ["Student still thinks?", "Only arithmetic", "Yes"]])
tips(["Result: a target beats a ban", "Tip: turn every 'don't' into a 'do'", "Tip: keep only limits that matter"],
 ["The result: the ban stopped the answer, but not the over-helping. The target gave exactly the help we wanted.",
  "A tip. Turn every don't into a do. Instead of, don't be long, say, two sentences.",
  "Another tip. Keep only the limits that really matter, and give the reason for each one, as you'll see again later in the course."])
mistakes(["Only bans, no target", "Too many small rules", "Limits that fight the task"],
 ["Three mistakes to avoid.", "First, giving only bans, with no target.",
  "Second, piling up many small rules, until the important ones get lost.",
  "Third, limits that fight the task, like, explain photosynthesis in detail, in five words."])
practice("Rewrite as a positive limit:\n'Don't use complicated words.'",
 "'Use everyday words that a 10-year-old\nwould know.'",
 ["Your turn.", "Rewrite this as a positive limit: don't use complicated words.", "Pause and think.",
  "For example: use everyday words that a ten year old would know.", "Now the model has a target to aim for."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "a prompt ladder",
 ["Now, let's put the whole unit together.", "We'll climb a prompt ladder: one vague prompt, improved one part at a time."], "The whole unit: a prompt ladder")
add("bullets", ["Here is the task. A science teacher needs a short speech for a school assembly, to get students recycling more.",
 "We'll start with just: write about recycling.",
 "Then we'll add the five parts one at a time: the task, the role and audience, the context, the format and length, and the limits.",
 "At each step, we'll look at the real reply, and see what that one part changed."],
 ch="The task", head="The task: a prompt ladder",
 items=["An assembly speech about recycling", "Start: 'Write about recycling.'", "Add one part per step", "Watch what each part changes"])
LADDER = ["Write about recycling.",
 "Write a speech asking students to recycle more.",
 "You are a science teacher. Write a speech for a school assembly, for students aged 11 to 13, asking them to recycle more.",
 "You are a science teacher. Write a speech for a school assembly, for students aged 11 to 13, asking them to recycle more. Our school's recycling bins are often full of food waste, which ruins the paper inside.",
 "You are a science teacher. Write a speech for a school assembly, for students aged 11 to 13, asking them to recycle more. Our school's recycling bins are often full of food waste, which ruins the paper inside. Write 4 short sentences that can be read aloud in 20 seconds, plain text.",
 V5]
code("The ladder: the code", ["Here is the code. The ladder list holds six prompts, from the four word version, to the full prompt with all five parts.",
 "Each prompt adds one part to the one before: the task, then the role and audience, then the context, then the format and length, and finally the limit.",
 "For each prompt, we print its step number, the number of words in the reply, and the first line of the reply."],
 [AB, "ladder = [", ' "Write about recycling.",', ' "Write a speech asking students to "', ' "recycle more.",', " # ...three more steps...", " V5]  # all five parts",
  "for i, p in enumerate(ladder):", "    a = ask(p)", '    first = a.strip().split("\\n")[0]', '    print(i, len(a.split()), "words")', "    show(first[:130])"], [],
 [{"hl": [1, 2, 3, 4, 5, 6]}, {"hl": [3, 4, 5, 6]}, {"hl": [7, 8, 9, 10, 11]}], ch="The ladder: the code", run=False, maxh=6.2)
api("The ladder: the results", ["Here are the results. Step zero, write about recycling: three hundred sixty two words, starting with a big heading. An article, not a speech.", "Step one adds a clear task, a speech asking students to recycle more: four hundred sixty three words. Better aimed, but even longer.", "Steps two and three add the role and audience, and then the context. The replies are still over four hundred words, with headings. Look at step three's title, though: the banana peel problem. The context about food waste is now the center of the speech.", "Step four adds the format and length: four short sentences, read aloud in twenty seconds, plain text. Now it's seventy two words, and starts: our recycling bins can turn old paper into new paper, but only if we keep them clean.", "And step five adds the limit, end with one simple action. Fifty one words: good morning, everyone. Our recycling bins keep filling up with food scraps."],
 ["# ask(), show() and ladder as before", "for i, p in enumerate(ladder):", "    a = ask(p)", '    first = a.strip().split("\\n")[0]', '    print(i, len(a.split()), "words")', "    show(first[:130])"], [],
 [{"hl": [1, 2, 3, 4, 5], "out": n} for n in (2, 5, 10, 14, 18)], ch="The ladder: the results", pre=BASE + [f"ladder = {LADDER!r}"], maxh=6.4)
add("table", ["Let's read the ladder together.", "The first steps didn't make the reply shorter. The clear task, the role and the audience actually made it longer, because the model had more to say.", "The context changed what the speech was about: from recycling in general, to food in our bins.", "And the format and length turned it into something you could actually read at an assembly. Each part did a different job. That's why a strong prompt needs all five."],
 ch="Reading the ladder", head="Reading the ladder", cols=["Step", "Added", "Words"], widths=[1.6, 6.6, 4.0],
 rows=[["0", "Nothing", "362"], ["1", "A clear task", "463"], ["2", "Role and audience", "425"], ["3", "Context", "454"], ["4", "Format and length", "72"], ["5", "A limit: end with an action", "51"]], at=[1, 1, 1, 2, 3, 3])
add("bullets", ["What does the ladder teach us?",
 "First, adding parts doesn't always make a reply shorter or better on its own. The clear task and the audience made the speech longer, because the model had more ideas about what to say.",
 "Second, each part has its own job. The context changed what the speech was about. The format and length changed its size and its shape. The limit changed how it ends.",
 "And third, you can't judge a prompt from its first step. Keep adding the missing parts, and look at the real reply each time."],
 ch="What the ladder teaches", head="What the ladder teaches",
 items=["More parts can mean a longer reply", "Each part does its own job", "Context: what; format: shape", "Keep going until it fits"])
add("bullets", ["How could you take this further?",
 "Climb your own ladder with a real task from this week: homework, a message, or a plan.",
 "Add the parts in a different order, and see which one makes the biggest jump for your task.",
 "And keep the final prompt. A good prompt is worth saving and reusing. In the next unit, you'll add examples and step by step thinking."],
 ch="Going further", head="Going further",
 items=["Climb a ladder with your own task", "Try a different order", "Save prompts that work", "Next unit: examples and steps"])
add("big", ["Here's a template you can copy for almost any prompt.",
 "You are a role. Write a task, for an audience.",
 "Here is the context.",
 "Make it a format, of a length. And the limit, said as what to do.",
 "Fill in each blank, delete the ones you don't need, and you have a strong prompt in under a minute."],
 ch="A prompt template", head="A prompt template",
 text="You are [ROLE]. [TASK] for [AUDIENCE].\nContext: [FACTS IT CAN'T GUESS].\nFormat: [SHAPE], [LENGTH].\nLimit: [WHAT TO DO].", sub="fill in the blanks, delete what you don't need", sc=0.8)
add("table", ["Before we sum up, here is a checklist you can use before you press send.",
 "Does the task start with a clear action word, and have one main job?",
 "Does the model know who it is, and who the answer is for?",
 "Have you given the facts a smart stranger would ask for?",
 "Have you asked for a format and a number for the length?",
 "And are your limits few, important, and phrased as what to do?"],
 ch="A prompt checklist", head="A prompt checklist", cols=["Check", "Lesson"], widths=[9.4, 2.8],
 rows=[["Clear action word, one main job?", "1"], ["Role and audience?", "2"], ["Facts it can't guess?", "3"], ["Format and a number for length?", "4"], ["Few limits, phrased as 'do'?", "5"]])
add("bullets", ["Let's collect the whole unit in five lines.",
 "The task: a clear action word, and one main job.",
 "Role and audience: who speaks, and who listens.",
 "Context: the facts the model can't guess.",
 "Format and length: the shape you'll use, with a number.",
 "And limits: a few, phrased as what to do."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["Task: clear verb, one job", "Role and audience", "Context it can't guess", "Format and a number", "Limits phrased as 'do'"])
practice("Improve: 'Make a workout plan.'\nUse at least four of the five parts.",
 "'You are a coach. Make a 3-day home plan\nfor a 15-year-old beginner, no equipment,\n20 minutes a day, as a table.'",
 ["One last question.", "Improve this prompt, using at least four of the five parts: make a workout plan.", "Pause and think.",
  "For example: you are a fitness coach. Make a three day home workout plan for a fifteen year old beginner, with no equipment, twenty minutes a day, as a table.", "That's a role, an audience, context, a format and a length, and a limit."], a_at=3)
add("outro", ["That's Unit 2. You now know the five parts of a good prompt: the task, the role and audience, the context, the format and length, and the limits. And you've seen each one change a real reply.",
 "Try it yourself: take one vague prompt you use often, climb the ladder, and save the final version.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 3, examples, steps and thinking: how showing one example can beat a paragraph of instructions, and how asking the model to think step by step makes it more accurate. See you there."], next="Next: Unit 3, Examples, Steps and Thinking")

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
