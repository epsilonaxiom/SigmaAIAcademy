from pe_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, capture, SETUP, ASK, SAY, BASE, CHAT
META = dict(
 slug="pe_u6", course=COURSE, unit_no=6, unit=UNITS[5], units=UNITS,
 title="Use AI to Study Smarter, Write Better and Fix Code (the Right Way) | Prompt Engineering Unit 6",
 summary="Use AI tools to learn, write and code without letting them do your thinking for you, with real replies from Claude. You set up a tutor that asks you questions instead of giving answers, make quizzes as data and mark them in code, get writing help that fixes mistakes but keeps your own voice, have code explained line by line, and find and fix a bug, then run the fixed code to prove it works. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a study buddy that quizzes you on any topic, marks your answers and explains your mistakes. Every program shown was run against the real API, and the replies on screen are real replies.",
 prev="Prompt Engineering and Using AI Tools, Unit 5: Conversations: Refining Step by Step", next="Prompt Engineering and Using AI Tools, Unit 7: Checking AI Output: Mistakes and Safety",
 tags="AI for studying, AI tutor prompt, AI quiz generator, AI writing help, AI grammar check, explain code with AI, debug code with AI, AI for students, prompt engineering, ChatGPT for studying, Claude for students, Sigma AI Academy",
 hashtags="#AI #PromptEngineering #StudyWithAI",
 thumb=("PROMPT ENGINEERING  ·  UNIT 6", "STUDY", "WITH AI", "learn, write and code"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def api(*a, **k):
    k["api"] = True; k.setdefault("stack", True); k.setdefault("pre", BASE + CHAT); code(*a, **k)
AB = "# Chat, ask() and show() as before"

TUTOR = ['TUTOR = ("You are a patient tutor for a "', '  "13-year-old. Never give the final "', '  "answer. Ask one short guiding question "', '  "at a time, and praise correct steps.")']
BUG = ["def average(nums):", "    total = 0", "    for n in nums:", "        total += n", "    return total / len(nums) - 1"]
BUGS = ['code = """' + BUG[0]] + BUG[1:-1] + [BUG[-1] + '"""']
QUIZ = ["import json", 'QUIZ = ("Write 3 multiple-choice questions "', '  "about {} for a 13-year-old, as a JSON "', '  "list of objects with keys q, options "',
 '  "(4 short strings) and answer (0-3). "', '  "Only the JSON, no code fences.")', "def make_quiz(topic):", "    return json.loads(ask(QUIZ.format(topic)))"]

# ---------------- Hook
api("A tutor, not an answer machine", ["Here's a system prompt that turns a model into a tutor: a patient tutor for a thirteen year old. Never give the final answer. Ask one short guiding question at a time, and praise correct steps.", "Then a student types: solve two x plus six equals fourteen for me. Here's the reply. Let's work through it together, so you can solve it yourself! We want to get x all by itself.", "Right now, there's a plus six on the same side as the two x. What could you do to both sides of the equation to get rid of that plus six? No answer, just the next question.",
 "In this video, you'll learn to use A I as a tutor, a quiz maker, an editor that keeps your voice, and a coding helper whose fixes you check yourself."],
 [AB] + TUTOR + ["c = Chat(TUTOR)", 'show(c.say("Solve 2x + 6 = 14 for me."))'], [],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5, 6], "out": 99}, {"hl": [5, 6], "out": 99}, {}], ch="A tutor, not an answer machine")
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Prompt Engineering and Using AI Tools, Unit 6: using A I to learn, write and code.",
 "First, you'll set up a tutor that asks you questions, instead of giving answers.",
 "Then you'll make quizzes as data, and mark your answers in code.",
 "Next, you'll get writing help that fixes mistakes, but keeps your own voice.",
 "Then you'll have code explained to you, line by line.",
 "And finally, you'll find and fix a bug, and then run the fix to prove that it works.",
 "After each lesson, we work through an example together, step by step, with real replies."],
 ch="Introduction", course=COURSE, unit="Unit 6: Using AI to Learn, Write and Code",
 topics=["1  A tutor that asks", "2  Quizzes", "3  Writing help", "4  Explaining code", "5  Fixing a bug"], at=[2, 3, 4, 5, 6])

add("compare", ["Before we start, here's the line this whole unit is about.",
 "A I can do your thinking for you: write the essay, solve the problem, fix the code. You get the result, and learn nothing.",
 "Or it can make your thinking stronger: ask you questions, test you, point at your mistakes, and explain what you don't get.",
 "Same tool. The difference is entirely in how you prompt it."],
 ch="Two ways to use AI", head="Does it think for you, or with you?",
 left=("Thinks for you", ["Writes the essay", "Solves the problem", "You learn nothing"]), right=("Thinks with you", ["Asks you questions", "Tests and corrects you", "You get better"]), at=[1, 2, 3])
# ---------------- Lesson 1
section(1, "A Tutor That Asks", "learning, not copying",
 ["Lesson 1. A tutor that asks.", "If A I does your homework, it learns, and you don't."], "Lesson 1: A tutor that asks")
add("bullets", ["Getting an answer and learning something are different things. When you copy an answer, you skip the part where your brain does the work.",
 "A good tutor asks questions that lead you to the answer yourself. You can set up an A I tool to do exactly that, with a system prompt.",
 "The key rules: never give the final answer, ask one short question at a time, and tell me when a step is right.",
 "And when you're truly stuck, ask for a hint, not the solution. The struggle is where the learning happens."],
 ch="Learning, not copying", head="Learning, not copying",
 items=["Copying skips the learning", "A tutor leads with questions", "Rules: no final answer, one question", "Stuck? Ask for a hint"])
add("table", ["Here are some study prompts that keep you doing the thinking.",
 "Quiz me: ask me five questions on this topic, one at a time, and wait for my answer.",
 "Explain it back: I'll explain this idea in my own words. Tell me what I got wrong or left out.",
 "A hint: give me one hint for the next step, as a question.",
 "And a check: here's my answer and my working. Is each step right? Don't give me the answer if it's wrong."],
 ch="Study prompts", head="Study prompts that keep you thinking", cols=["Prompt", "What it does"], widths=[4.4, 7.8],
 rows=[["Quiz me, one at a time", "Active recall"], ["I'll explain it back", "Finds gaps in understanding"], ["One hint, as a question", "Keeps you solving"], ["Check my working", "Finds the wrong step"]])
worked(1, "a tutoring conversation", "Use the tutor system prompt and answer\nits questions for 2x + 6 = 14, with one\nwrong step on purpose.", "questions that lead you there",
 ["Let's work through an example. We'll use the tutor system prompt from the start of the video, with the equation two x plus six equals fourteen.",
  "We'll answer its questions, and make one mistake on purpose, to see how it responds."])
api("Tutoring", ["We start a chat with the tutor prompt, and ask for help with two x plus six equals fourteen. Then the student makes a mistake on purpose: I add six to both sides?", "Here's the tutor's reply. You're right that we need to do the same thing to both sides. But let's test adding six: two x plus six plus six gives two x plus twelve. The six didn't go away. It got bigger! What's the opposite of adding six?", "The student tries again: oh, subtract. Two x equals eight. And the tutor says: yes, exactly right! Subtracting six from both sides cancels the plus six, and fourteen minus six is eight.", "Then the next question: you're one step away. Two x means two times x. What's the opposite of multiplying by two? The student does every step. The tutor only asks."],
 ["# Chat, show() and TUTOR as before", "c = Chat(TUTOR)", 'c.say("Help me solve 2x + 6 = 14.")', 'show(c.say("I add 6 to both sides?"))', 'print()', 'show(c.say("Oh, subtract: 2x = 8."))'], [],
 [{"hl": [1, 2, 3]}, {"hl": [3], "out": 10}, {"hl": [5], "out": 16}, {"hl": [5], "out": 99}], ch="Tutoring", pre=BASE + CHAT + TUTOR, maxh=6.2)
add("table", ["Step by step.", "When the student said add six, the tutor didn't just say wrong. It tested the idea, and showed why it doesn't work.", "Then it asked a question that leads to the right step.", "When the student got it right, it praised the step, and asked the next question. Never the final answer."],
 ch="Step by step", head="Step by step: how the tutor responded", cols=["Student said", "Tutor did"], widths=[5.0, 7.2],
 rows=[["Add 6 to both sides?", "Tested it, asked a question"], ["Subtract: 2x = 8", "Praised it, asked the next step"]], at=[1, 3])
tips(["Result: you did the thinking", "Tip: put tutor rules in custom instructions", "Tip: explain your step in your own words"],
 ["The result: the tutor corrected the mistake with a question, and we did the thinking ourselves.",
  "A tip. Put tutor rules in your chat tool's custom instructions, or a study project, so every study chat works this way.",
  "Another tip. Explain each step in your own words. If you can't, that's exactly the step to ask about."])
mistakes(["Asking for the full solution", "Skipping the struggle", "Not checking with your notes"],
 ["Three mistakes to avoid.", "First, asking for the full solution, and calling it studying.",
  "Second, asking for a hint after ten seconds. Give yourself a real try first.",
  "Third, never checking with your notes or textbook. A tutor can make mistakes too."])
practice("Write a tutor rule for history essays\nthat keeps the writing yours.",
 "'Ask me questions about my argument and\nevidence. Never write sentences for me.'",
 ["Your turn.", "Write a tutor rule for history essays that keeps the writing yours.", "Pause and think.",
  "For example: ask me questions about my argument and my evidence, one at a time. Never write sentences for me.", "You get the thinking push, and the essay stays yours."], a_at=3)

# ---------------- Lesson 2
section(2, "Quizzes", "test yourself",
 ["Lesson 2. Quizzes.", "Testing yourself is one of the best ways to remember what you learn."], "Lesson 2: Quizzes")
add("bullets", ["Research on learning shows that trying to recall something, and checking it, builds memory far better than reading your notes again.",
 "A I can write practice questions on any topic, at your level, as many as you like.",
 "Ask for the questions as data, like the JSON from Unit 4. Then a short program can show the questions, collect your answers, and mark them.",
 "And always check the answer key against your notes. A wrong key teaches you the wrong thing."],
 ch="Why quizzes", head="Quizzes that teach",
 items=["Recall beats re-reading", "Questions on any topic, at your level", "Ask for JSON, mark in code", "Check the answer key"])
add("bullets", ["What makes a good practice question?",
 "It tests understanding, not just memory. Why does the moon have phases? is better than, how many phases are there?",
 "The wrong options should be believable, so you really have to think. Silly options make a quiz too easy.",
 "And it should match your level and your syllabus. Paste your topic list, or your notes, so the questions cover what you'll actually be tested on."],
 ch="Good questions", head="What makes a good question?",
 items=["Tests understanding, not just memory", "Believable wrong options", "Matches your level", "Matches your syllabus"])
worked(2, "a quiz as data", "Make 3 multiple-choice questions about\nthe solar system as JSON, then mark a\nset of answers in code.", "questions as data",
 ["Let's work through an example. We'll ask for three multiple choice questions about the solar system, as JSON.",
  "Then we'll mark a set of answers in code."])
code("The quiz maker", ["Here is the quiz maker. The prompt asks for three questions for a thirteen year old, as a JSON list.",
 "Each question has the question text, four short options, and the number of the right answer, from zero to three.",
 "And make quiz fills in the topic, asks, and parses the JSON."],
 ["# ask() as before"] + QUIZ, [], [{"hl": [1, 2]}, {"hl": [3, 4, 5]}, {"hl": [6, 7]}], ch="The quiz maker", run=False)
api("Marking answers", ["We make a quiz about the solar system. Then we pretend to be a student who guessed, with the answers zero, one and two.", "For each question, we print its start, and whether our answer was right, with the correct option. Which planet has the hottest average surface? No: Venus.", "What is the largest planet in our solar system? No: Jupiter. About how long does sunlight take to reach Earth? No: about eight minutes.", "Our guesses scored zero. But every correct answer in the key is right, which we checked against a textbook: Venus, Jupiter, and about eight minutes."],
 ["# make_quiz() as before", 'quiz = make_quiz("the solar system")', "mine = [0, 1, 2]  # my answers", "for q, m in zip(quiz, mine):", '    print(q["q"][:44])',
  '    ok = m == q["answer"]', '    right = q["options"][q["answer"]]', '    mark = "right!" if ok else "no:"', '    print("  ", mark, right)'], [],
 [{"hl": [1, 2]}, {"hl": [3, 4, 5, 6, 7, 8], "out": 2}, {"hl": [3, 4, 5, 6, 7, 8], "out": 6}, {"hl": [3, 4, 5, 6, 7, 8], "out": 6}], ch="Marking answers", pre=BASE + QUIZ, maxh=6.2)
add("table", ["Step by step.", "Hottest planet: Venus. That's correct. Venus is hotter than Mercury, because of its thick atmosphere.", "Largest planet: Jupiter. Correct.", "Sunlight's trip to Earth: about eight minutes. Correct. This time the key was right. Always check, because one day it won't be."],
 ch="Step by step", head="Step by step: the quiz", cols=["Question", "Key correct?"], widths=[8.6, 3.6],
 rows=[["Hottest planet: Venus", "Yes"], ["Largest planet: Jupiter", "Yes"], ["Sunlight: about 8 minutes", "Yes"]])
add("bullets", ["When should you quiz yourself?",
 "Right after a lesson, to see what stuck. A few days later, to fight forgetting. And the week before a test, focusing on the questions you got wrong.",
 "Spacing your practice out like this is one of the most reliable study methods known. It works much better than one long session the night before.",
 "A quiz maker makes this easy: new questions every time, on exactly the topics you need."],
 ch="When to quiz", head="When to quiz yourself",
 items=["Right after a lesson", "A few days later", "Before the test: your wrong ones", "Spaced practice beats cramming"])
tips(["Result: a quiz your code can mark", "Tip: check the key yourself", "Tip: quiz again a few days later"],
 ["The result: three questions, as data, that our code could show and mark.",
  "A tip. Check the answer key against your notes before you trust a score.",
  "Another tip. Quiz yourself again a few days later. Spacing out practice helps you remember for much longer."])
mistakes(["Re-reading instead of testing", "Trusting a wrong key", "Questions far too easy"],
 ["Three mistakes to avoid.", "First, re-reading your notes instead of testing yourself.",
  "Second, trusting an answer key you haven't checked.",
  "Third, questions that are far too easy. Ask for your level, or a little above it."])
practice("How would you make a quiz on only\nwhat's in your own class notes?",
 "Paste the notes in tags and say: 'Use\nonly facts from these notes.'",
 ["Your turn.", "How would you make a quiz on only what's in your own class notes?", "Pause and think.",
  "Paste the notes inside notes tags, and say: write questions using only facts from these notes.", "Then the quiz matches what your class actually covered."], a_at=3)

# ---------------- Lesson 3
section(3, "Writing Help", "keep your voice",
 ["Lesson 3. Writing help.", "There is a big difference between fixing your writing, and replacing it."], "Lesson 3: Writing help")
add("bullets", ["Ask a model to improve some writing, and it often rewrites everything in its own polished style. Then it isn't your writing any more.",
 "Instead, set narrow jobs: fix spelling and grammar only. Keep my words and sentences where they're correct.",
 "Ask for a list of the changes, so you can see each one and learn from it.",
 "And remember: many schools and competitions have rules about A I. Light editing may be fine where rewriting isn't. Check, and be honest about it."],
 ch="Keep your voice", head="Writing help that keeps your voice",
 items=["'Improve' often means 'replace'", "Narrow job: spelling and grammar only", "Ask for a list of changes", "Know the rules, and be honest"])
add("table", ["Here are some narrow writing jobs you can ask for, from lightest to heaviest.",
 "Spelling and grammar only: the lightest help. Your words stay.",
 "Point out unclear sentences, without fixing them: you do the fixing.",
 "Suggest a better structure, as a list: you move the paragraphs yourself.",
 "And a full rewrite: the heaviest. It's no longer your writing, so check whether it's even allowed."],
 ch="Narrow jobs", head="Writing help, light to heavy", cols=["Job", "Whose writing?"], widths=[7.4, 4.8],
 rows=[["Spelling and grammar only", "Yours"], ["Point out unclear sentences", "Yours"], ["Suggest a structure", "Mostly yours"], ["Full rewrite", "Not yours"]])
add("bullets", ["What about using A I to help you start, when you're staring at a blank page?",
 "Ask for questions, not sentences: what are five questions my essay about volcanoes could answer? Then choose the ones you care about.",
 "Or ask for a list of points for and against, and decide your own argument.",
 "That gets you moving, while every sentence in the essay is still yours."],
 ch="Getting started", head="Help with a blank page",
 items=["Ask for questions, not sentences", "Choose the ones you care about", "Points for and against", "Every sentence still yours"])
worked(3, "fix, don't rewrite", "Fix the mistakes in a short diary entry,\nkeeping the student's words, and list\nevery change.", "a list of changes you can learn from",
 ["Let's work through an example. Here's a short diary entry with a few mistakes.",
  "We'll ask for spelling and grammar fixes only, and a list of every change."])
DIARY = ['text = ("Yesterday me and my freind goes to "', '  "the beach. The water were freezing but "', '  "we swum anyway and it was awsome.")']
api("Fix, don't rewrite", ["Here's the diary entry: yesterday me and my freind goes to the beach. The water were freezing, but we swum anyway, and it was awsome.", "The prompt: fix only spelling and grammar. Keep my words and style. Then list each change as old, arrow, new.", "Here's the corrected entry: yesterday my friend and I went to the beach. The water was freezing, but we swam anyway, and it was awesome. The same words, the same style, the same story.", "And the list of changes: me and my became my friend and I. Freind became friend. Goes became went. Were became was. Swum became swam. And awsome became awesome. Six changes, each one a lesson."],
 [AB] + DIARY + ['show(ask("Fix only spelling and grammar. "', '    "Keep my words and style. Then list "', '    "each change as: old -> new.\\n" + text))'], [],
 [{"hl": [1, 2, 3]}, {"hl": [4, 5, 6]}, {"hl": [4, 5, 6], "out": 99}, {"hl": [4, 5, 6], "out": 99}], ch="Fix, don't rewrite", maxh=6.4)
add("table", ["Step by step.", "Two were spelling mistakes: freind, and awsome.", "Three were verb forms: goes to went, were to was, and swum to swam.", "And one was grammar: me and my friend, became my friend and I. Nothing else was touched."],
 ch="Step by step", head="Step by step: what changed", cols=["Old", "New", "Why"], widths=[3.6, 3.6, 5.0],
 rows=[["freind, awsome", "friend, awesome", "Spelling"], ["goes, were, swum", "went, was, swam", "Verb forms"], ["me and my friend", "my friend and I", "Grammar"]])
tips(["Result: your words, without the mistakes", "Tip: ask for the list of changes", "Tip: learn your common mistakes"],
 ["The result: the entry kept the student's words and style, with only the mistakes fixed.",
  "A tip. Always ask for the list of changes. That's where the learning is.",
  "Another tip. Notice your most common mistakes, and look for them yourself next time."])
mistakes(["'Make this better'", "Accepting changes you don't understand", "Hiding AI help where rules require it"],
 ["Three mistakes to avoid.", "First, asking it to make this better, and losing your own voice.",
  "Second, accepting a change you don't understand. Ask why.",
  "Third, hiding A I help where the rules say you must mention it."])
practice("You want help with a speech but want it\nto sound like you. What do you ask?",
 "'Suggest 3 places to make my speech\nclearer. Don't rewrite it.'",
 ["Your turn.", "You want help with a speech, but you want it to still sound like you. What do you ask?", "Pause and think.",
  "For example: suggest three places where my speech could be clearer, and say why. Don't rewrite it.", "You decide what to change, in your own words."], a_at=3)

# ---------------- Lesson 4
section(4, "Explaining Code", "line by line",
 ["Lesson 4. Explaining code.", "Reading other people's code is a skill. A I can be a patient guide."], "Lesson 4: Explaining code")
add("bullets", ["When you find code you don't understand, in a tutorial, or a project, you can ask a model to explain it.",
 "Ask for the level you need: explain it to a beginner who knows loops but not functions, for example.",
 "Line by line explanations are great for short code. For long code, ask for the big picture first, and then zoom in on the part you need.",
 "And test your understanding: predict what the code will print, then run it, and see if you were right."],
 ch="Explaining code", head="Getting code explained",
 items=["Paste the code you don't understand", "Say your level", "Short: line by line; long: big picture", "Predict, then run"])
add("bullets", ["A few more ways A I can help you read code.",
 "Ask what a single line does, when only one line is confusing. That's quicker than the whole program.",
 "Ask for an example input and output: show me what this function returns for three different inputs. Then run them, and check.",
 "And ask about errors: paste the error message and the line it points to, and ask what it means in plain words."],
 ch="More code help", head="More ways to read code",
 items=["Explain just one line", "Example inputs and outputs", "Then run them yourself", "Error messages in plain words"])
worked(4, "explain a function", "Ask for a line-by-line explanation of\na short function that counts vowels,\nfor a beginner.", "one comment per line",
 ["Let's work through an example. Here's a short function that counts the vowels in a word.",
  "We'll ask for a line by line explanation, for a beginner."])
VOW = ['code = """def vowels(word):', "    count = 0", "    for ch in word.lower():", '        if ch in "aeiou":', "            count += 1", '    return count"""']
api("Line by line", ["Here's the code. A function called vowels takes a word, sets a count to zero, loops over each letter in lowercase, and adds one for each vowel.", "The prompt: explain this Python code line by line, for a beginner, one short line each, numbered, in plain text.", "Here's the explanation. One: defines a function named vowels, that takes one input called word. Two: creates a variable called count, and sets it to zero. Three: converts the word to lowercase, and loops through it one character at a time.", "Four: checks whether the character is one of the vowels a, e, i, o or u. Five: if it is, adds one to count. And six: after the loop, sends back the total. One clear line for each line of code."],
 [AB] + VOW + ['show(ask("Explain this Python code line by "', '    "line for a beginner, one short line "', '    "each, numbered. Plain text.\\n" + code))'], [],
 [{"hl": [1, 2, 3, 4, 5, 6]}, {"hl": [7, 8, 9]}, {"hl": [7, 8, 9], "out": 99}, {"hl": [7, 8, 9], "out": 99}], ch="Line by line", maxh=6.4)
code("Predict, then run", ["Now, predict. How many vowels in Banana? And in Sky? Pause, and decide.",
 "Here's the run. Banana has three, the three a's. Sky has zero, because y isn't in our vowel list."],
 ["def vowels(word):", "    count = 0", "    for ch in word.lower():", '        if ch in "aeiou":', "            count += 1", "    return count",
  'print(vowels("Banana"))', 'print(vowels("Sky"))'], ["3", "0"], [{"hl": [6, 7]}, {"hl": [6, 7], "out": 2}], ch="Predict, then run")
add("table", ["Step by step. Now let's predict, then run.", "We predicted three for Banana, and the code returned three.", "We predicted zero for Sky, and got zero.", "When your predictions match, you've really understood the code, and not just read about it."],
 ch="Step by step", head="Step by step: predict, then run", cols=["Call", "Our prediction", "Real result"], widths=[4.4, 3.9, 3.9],
 rows=[["vowels(\"Banana\")", "3", "3"], ["vowels(\"Sky\")", "0", "0"]])
tips(["Result: every line made sense", "Tip: say what you already know", "Tip: predict, then run"],
 ["The result: a short, numbered explanation for every line.",
  "A tip. Say what you already know, so the explanation starts at the right place.",
  "Another tip. Predict the output before you run code. It's the fastest way to find out what you really understand."])
mistakes(["Pasting huge files", "Not running the code", "Pasting secrets"],
 ["Three mistakes to avoid.", "First, pasting a huge file, and asking what does this do.",
  "Second, reading an explanation without ever running the code.",
  "Third, pasting code that contains passwords or keys. Remove them first, every time."])
practice("Write a prompt to understand a 200-line\nprogram you found online.",
 "'Give me the big picture in 5 lines,\nthen explain the main function.'",
 ["Your turn.", "Write a prompt to understand a two hundred line program you found online.", "Pause and think.",
  "For example: give me the big picture of this program in five lines, then explain the main function line by line.", "Big picture first, then zoom in."], a_at=3)

# ---------------- Lesson 5
section(5, "Fixing a Bug", "then prove the fix",
 ["Lesson 5. Fixing a bug.", "A I is good at spotting bugs. You are responsible for checking the fix."], "Lesson 5: Fixing a bug")
add("bullets", ["When code gives the wrong answer, give the model three things: the code, what you expected, and what actually happened.",
 "Ask it to explain the cause before giving the fix. If you understand the cause, you'll avoid the same bug next time.",
 "Then never just trust the fix. Run it, with a test that would have caught the bug.",
 "That's the habit of real programmers: a fix isn't done until a test shows it works."],
 ch="Fixing bugs", head="Fixing bugs with AI",
 items=["Code + expected + actual", "Cause first, then the fix", "Run the fix with a test", "Not done until a test passes"])
add("flow", ["Here is the bug fixing loop, from start to finish.",
 "Describe the bug: the code, what you expected, and what you got.",
 "Ask for the cause first, so you understand it.",
 "Apply the fix yourself, so you see exactly what changed.",
 "And test it: run the case that failed, and a few more. Only a passing test ends the loop.",
 "If the test fails, go back to the start, with the new result."],
 ch="The bug loop", head="The bug-fixing loop",
 boxes=["Describe: code,\nexpected, actual", "Ask for\nthe cause", "Apply the\nfix yourself", "Run the\ntests"], steps=[1, 2, 3, 4], at=[1, 2, 3, 4, 5], note="Only a passing test ends the loop")
worked(5, "a wrong average", "average([2, 4, 6]) should be 4 but\nreturns 3.0. Ask for the cause and a\nfix, then run the fix ourselves.", "the test decides",
 ["Let's work through an example. Our average function should return four for two, four and six. It returns three.",
  "We'll ask for the cause and the fix, then run the fixed code with tests."])
code("The buggy code", ["Here's the function. It adds the numbers in a loop, and divides by the length.",
 "Let's run it. The average of two, four and six should be four. We get three point zero."],
 BUG + ["print(average([2, 4, 6]))"], ["3.0"], [{"hl": [0, 1, 2, 3, 4]}, {"hl": [5], "out": 1}], ch="The buggy code")
api("Cause and fix", ["We send the code, with what we expected and what happened: average of two, four and six should be four, but returns three point zero. Explain the cause in one sentence, then give only the fixed line.", "Here's the reply. The stray minus one is subtracted after the division: twelve divided by three, minus one, is three point zero. So it should simply be removed.", "And the fixed line: return total divided by the length of nums. It used backticks around the code in the sentence, but no code fences, as we asked. Now, we don't just trust it. We test it."],
 [AB] + BUGS + ['show(ask("average([2, 4, 6]) should be 4 "', '    "but returns 3.0. Explain the cause in "', '    "1 sentence, then give only the fixed "', '    "line, no code fences.\\n" + code))'], [],
 [{"hl": [1, 2, 3, 4, 5]}, {"hl": [6, 7, 8, 9], "out": 99}, {"hl": [6, 7, 8, 9], "out": 99}], ch="Cause and fix", maxh=6.4)
code("Prove the fix", ["Now we prove it. Here's the function with the fixed line: the total divided by the length, with no minus one.",
 "And three tests: two, four, six gives four. A single five gives five. And one and two give one point five.",
 "All three pass. Now the fix is done."],
 BUG[:-1] + ["    return total / len(nums)", "assert average([2, 4, 6]) == 4", "assert average([5]) == 5", "assert average([1, 2]) == 1.5", 'print("all tests pass")'],
 ["all tests pass"], [{"hl": [4]}, {"hl": [5, 6, 7]}, {"hl": [8], "out": 1}], ch="Prove the fix")
add("table", ["Step by step.", "The cause: a stray minus one after the division. Twelve divided by three is four, minus one is three.", "The fix: remove the minus one, and divide the total by the length.", "And the tests proved it, including a case the original test didn't cover."],
 ch="Step by step", head="Step by step: cause, fix, proof", cols=["Step", "Result"], widths=[3.4, 8.8],
 rows=[["Cause", "A stray - 1 after the division"], ["Fix", "return total / len(nums)"], ["Tests", "3 of 3 pass"]])
add("bullets", ["Why did we write three tests, when one would show the fix works?",
 "The first test is the case that failed: two, four, six. Of course it must pass now.",
 "The other two test different situations: a single number, and an answer that isn't a whole number. A fix that only works for one example isn't really a fix.",
 "When A I suggests a fix, think of one or two cases it might not have thought about, and test those too."],
 ch="Why three tests", head="Why three tests?",
 items=["Test 1: the case that failed", "Tests 2 and 3: different situations", "One example isn't enough", "Test what the AI didn't think of"])
tips(["Result: a fix you've proved", "Tip: expected vs actual", "Tip: add the test to your code"],
 ["The result: a fix we understand, and have proved with tests.",
  "A tip. Always say what you expected and what actually happened. That's the most useful clue.",
  "Another tip. Keep the tests in your code, so the same bug can never sneak back."])
mistakes(["'It doesn't work' with no details", "Pasting a fix without running it", "Fixing without understanding"],
 ["Three mistakes to avoid.", "First, saying, it doesn't work, with no details.",
  "Second, pasting a fix without running it.",
  "Third, accepting a fix you don't understand. Next time, you'll make the same bug."])
practice("Your loop prints 1 to 9 instead of\n1 to 10. What do you send the AI?",
 "The loop code, 'expected 1-10, got 1-9',\nand 'explain the cause first'.",
 ["Your turn.", "Your loop prints one to nine instead of one to ten. What do you send the A I?", "Pause and think.",
  "The loop code, plus: I expected one to ten, but got one to nine. Explain the cause first, then the fix.", "Then you run the fix, and check that ten is printed."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "a study buddy",
 ["Now, let's put the whole unit together.", "We'll build a study buddy that quizzes you, marks your answers, and explains your mistakes."], "The whole unit: a study buddy")
add("bullets", ["Here is the task. You give the study buddy a topic, and it makes a short quiz with the quiz maker from lesson two.",
 "You answer each question. Here, our answers are in a list, so that the run is repeatable.",
 "The code marks each answer, because marking is a job for code, not for the model.",
 "And for every wrong answer, the buddy asks the model for a short explanation in tutor style: why the right answer is right."],
 ch="The task", head="The task: a study buddy",
 items=["Topic in, quiz out", "Your answers in a list", "Code does the marking", "Short explanations for mistakes"])
BUDDY = ["def study(topic, mine):", "    quiz = make_quiz(topic)", "    score = 0", "    for q, m in zip(quiz, mine):", '        right = q["options"][q["answer"]]',
 '        if m == q["answer"]:', "            score += 1", "            continue", '        why = ask(f"Question: {q[\'q\']} "', '          f"Correct: {right}. In 1 short "', '          "sentence for a 13-year-old, "', '          "explain why it is correct.")',
 '        print("Q:", q["q"][:41])', "        show(why)", '    print("score:", score, "of", len(quiz))']
add("bullets", ["Notice how the work is split in the study buddy.",
 "The model writes the questions, and the explanations. Those are language jobs, and it's good at them.",
 "The code marks the answers, and keeps the score. Comparing two numbers is a job code never gets wrong.",
 "And you do the answering and the learning. That's the one part no tool should do for you."],
 ch="Who does what", head="Who does what?",
 items=["Model: questions and explanations", "Code: marking and scores", "You: answering and learning", "Each does what it's best at"])
code("The buddy: the code", ["Here is the study buddy. It makes a quiz on the topic, and starts the score at zero.",
 "For each question and your answer, it finds the right option. If you were right, it adds one point, and moves on.",
 "If you were wrong, it asks for a one sentence explanation of why the right answer is correct, for a thirteen year old.",
 "It prints the question and the explanation, and at the end, the score."],
 ["# make_quiz(), ask(), show() as before"] + BUDDY, [], [{"hl": [1, 2, 3]}, {"hl": [4, 5, 6, 7, 8]}, {"hl": [9, 10, 11, 12]}, {"hl": [13, 14, 15]}], ch="The buddy: the code", run=False, maxh=6.4)
api("The buddy: the results", ["We call study, with the topic the water cycle, and our answers: one, one and one.", "The first wrong answer: what is the main source of energy that drives the water cycle? The explanation: the Sun's heat makes water evaporate from oceans, lakes and plants into the air, which starts the whole cycle.", "The second wrong answer: what is the name for water released as vapor by plants? Transpiration: plants pull water up from their roots, and release it through tiny pores in their leaves, called stomata.", "And the score: one of three. Two mistakes, each with a short explanation at the right level, and the code did all the marking."],
 ["# study() as before", 'study("the water cycle", [1, 1, 1])'], [],
 [{"hl": [1]}, {"hl": [1], "out": 5}, {"hl": [1], "out": 10}, {"hl": [1], "out": 11}], ch="The buddy: the results", pre=BASE + QUIZ + BUDDY, maxh=6.4)
add("table", ["Let's read the results together.", "The quiz maker wrote three questions about the water cycle.", "The code marked our answers: one of three.", "And for each mistake, one sentence explaining why the right answer is right. That's how you learn from a wrong answer, instead of just seeing a score."],
 ch="Reading the results", head="Reading the results", cols=["Check", "Result"], widths=[7.0, 5.2],
 rows=[["Questions made", "3"], ["Score", "1 of 3"], ["Explanations", "2, one per mistake"]])
add("bullets", ["How could you take this further?",
 "Use input, so you type your answers for real.",
 "Feed in your own class notes, so the quiz only covers what you studied.",
 "And save your wrong questions to a file, to practice again in a few days. In the next unit, you'll learn how A I gets things wrong, and how to check it."],
 ch="Going further", head="Going further",
 items=["Type answers with input()", "Quiz from your own notes", "Save wrong questions to practice", "Next unit: checking AI output"])
add("table", ["Here's a summary of how to use A I for each kind of work, in a way that keeps you learning.",
 "Learning: a tutor that asks questions, and never gives the final answer.",
 "Revising: quizzes from your notes, marked in code, with the key checked.",
 "Writing: fixes only, with a list of changes, and your own voice kept.",
 "And code: explanations at your level, and fixes you prove with tests."],
 ch="Use it well", head="Using AI well, by task", cols=["Task", "Use AI to...", "You..."], widths=[2.6, 5.2, 4.4],
 rows=[["Learning", "Ask you questions", "Do the thinking"], ["Revising", "Write quizzes", "Answer and check"], ["Writing", "Fix and list changes", "Keep your voice"], ["Code", "Explain and suggest", "Test the fix"]])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Set up a tutor that asks questions, and never gives the final answer.",
 "Make quizzes as data, mark them in code, and check the key.",
 "Ask for fixes only, with a list of changes, to keep your voice.",
 "Get code explained at your level, then predict and run.",
 "And for bugs: cause first, then the fix, then a test that proves it."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["A tutor that asks", "Quizzes as data, marked in code", "Fixes only, with a list of changes", "Explain, predict, run", "Cause, fix, then test"])
practice("You have a test on Friday. Plan how\nyou'd use AI this week, honestly.",
 "Tutor chats on hard topics, quizzes\nfrom your notes, then check your answers.",
 ["One last question.", "You have a test on Friday. Plan how you'd use A I this week, in a way that really helps you learn.", "Pause and think.",
  "For example: tutor chats on your hardest topic, where it asks and you answer. Then daily quizzes made from your own notes.", "And check anything you're unsure of in your textbook. You do the thinking; A I does the asking."], a_at=3)
add("outro", ["That's Unit 6. You can now use A I as a tutor, a quiz maker, an editor that keeps your voice, and a coding helper whose fixes you prove yourself.",
 "Try it yourself: run the study buddy on a topic you're studying, and add your own notes to it.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 7, checking A I output: why models sometimes make things up, how to catch it, and how to stay safe with your private information. See you there."], next="Next: Unit 7, Checking AI Output: Mistakes and Safety")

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
