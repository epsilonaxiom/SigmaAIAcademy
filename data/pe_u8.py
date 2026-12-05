from pe_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, capture, SETUP, ASK, SAY, BASE, CHAT
META = dict(
 slug="pe_u8", course=COURSE, unit_no=8, unit=UNITS[7], units=UNITS,
 title="Build a Prompt Library That Passes Its Own Tests: Final Project | Prompt Engineering Unit 8",
 summary="Put the whole course together in one complete project: a study helper with a small library of prompts and tests that prove every prompt works, with real replies from Claude. You plan three jobs (explain a topic, write a quiz, summarize notes) with a test for each, write first versions of the prompts, write the tests in Python and test the tests, run them and watch the first prompts fail, fix each prompt with the parts of a good prompt, and run everything three times to check it is reliable before you use it. Every step is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a review of the whole course. Every program shown was run against the real API, and the replies on screen are real replies.",
 prev="Prompt Engineering and Using AI Tools, Unit 7: Checking AI Output: Mistakes and Safety", next="",
 tags="prompt engineering project, prompt library, testing prompts, prompt evaluation, AI study helper, prompt engineering course, prompt engineering for beginners, Claude API Python, AI tools project, Sigma AI Academy",
 hashtags="#AI #PromptEngineering #AIProjects",
 thumb=("PROMPT ENGINEERING  ·  UNIT 8", "TESTED", "PROMPTS", "a prompt library that works"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def api(*a, **k):
    k["api"] = True; k.setdefault("stack", True); k.setdefault("pre", BASE + ALL); code(*a, **k)

SYS = ['SYSTEM = ("You are a study helper for "', '  "students aged 12 to 14.")']
DATA = ['TOPIC = "photosynthesis"', 'NOTES = ("Plants make food in their leaves. "', '  "They use sunlight, water and carbon "', '  "dioxide. They give out oxygen. "', '  "Chlorophyll makes leaves green.")']
V1 = ["LIB_V1 = {", ' "explain": "Explain {topic}.",', ' "quiz": "Write a quiz about {topic}.",', ' "summary": "Summarize: {notes}"}']
V2 = ["LIB_V2 = {", ' "explain": ("Explain {topic} in at most "', '   "3 sentences and 60 words, plain "', '   "text, with one everyday example."),',
 ' "quiz": ("Write 3 multiple-choice "', '   "questions about {topic} as a JSON "', '   "list with keys q, options (4 "', '   "strings) and answer (0-3). Only the "', '   "JSON, no code fences."),',
 ' "summary": ("Summarize the notes in "', '   "<notes> as exactly 3 lines, each "', '   "starting with \'- \'. Only the 3 "', '   "lines.\\n<notes>{notes}</notes>")}']
HELP = ["def helper(job, lib):", "    p = lib[job].format(topic=TOPIC,", "                        notes=NOTES)", "    return ask(p, SYSTEM)"]
TESTS = ["import json", "def t_explain(a):", '    short = len(a.split()) <= 60', '    return short and "#" not in a', "def t_quiz(a):", "    try:", "        q = json.loads(a)", "    except ValueError:",
 "        return False", "    return len(q) == 3 and all(", '        set(x) == {"q", "options", "answer"}', "        for x in q)", "def t_summary(a):", '    lines = a.strip().split("\\n")',
 "    return len(lines) == 3 and all(", '        l.startswith("- ") for l in lines)']
RUN = ["TESTS = {\"explain\": t_explain, \"quiz\": t_quiz,", '         "summary": t_summary}', "def run_tests(lib):", "    passed = 0", "    for job, test in TESTS.items():",
 "        ok = test(helper(job, lib))", "        passed += ok", '        print(job, "PASS" if ok else "FAIL")', "    return passed"]
ALL = SYS + DATA + V1 + V2 + HELP + TESTS + RUN

# ---------------- Hook
api("Fail, fix, pass", ["@@hook 1", "@@hook 2", "@@hook 3",
 "In this video, you'll build that prompt library and its tests from scratch, using everything from the whole course."],
 ["# prompts, helper() and tests as before", 'print("v1:", run_tests(LIB_V1), "of 3")', 'print("v2:", run_tests(LIB_V2), "of 3")'], [],
 [{"hl": [1], "out": 4}, {"hl": [2], "out": 8}, {"hl": [2], "out": 8}, {}], ch="Fail, fix, pass")
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Prompt Engineering and Using AI Tools, Unit 8: a complete prompt engineering project.",
 "First, you'll plan a study helper, with three jobs and a test for each.",
 "Then you'll write the first version of each prompt, and try it.",
 "Next, you'll write the tests in Python, and test the tests.",
 "Then you'll run the tests, watch prompts fail, fix them, and run the tests again.",
 "And finally, you'll check that the helper is reliable, and use it for real.",
 "Every step uses ideas from earlier units, and every reply on screen is a real reply."],
 ch="Introduction", course=COURSE, unit="Unit 8: A Complete Prompt Engineering Project",
 topics=["1  Plan the helper", "2  First prompts", "3  Tests in code", "4  Fail, fix, pass", "5  Reliable, then use it"], at=[2, 3, 4, 5, 6])

# ---------------- Step 1
section(1, "Plan the Helper", "jobs, users and tests",
 ["Step 1. Plan the helper.", "Before writing a single prompt, decide what good looks like."], "Step 1: Plan the helper")
add("bullets", ["Our goal in one sentence: a study helper for students aged twelve to fourteen, that explains a topic, writes a quiz, and summarizes notes, reliably.",
 "Reliably is the key word. It's easy to write a prompt that works once. A good prompt works every time, for any topic.",
 "So for each job, we decide in advance what a good reply must look like. That becomes a test that code can check.",
 "This is how professionals build A I features: a library of prompts, kept in one place, and a set of tests that runs after every change."],
 ch="The goal", head="The goal",
 items=["A study helper for ages 12 to 14", "Three jobs: explain, quiz, summarize", "Decide what 'good' looks like first", "A prompt library plus tests"])
add("table", ["Here is the plan for each job, and its test.",
 "Explain: a short explanation, at most sixty words, in plain text, so no headings.",
 "Quiz: three questions as JSON, with exactly the keys our program needs.",
 "Summary: exactly three lines, each starting with a dash, ready to paste into notes.",
 "Every test is something code can check: a count, a parse, or a pattern. No opinions needed."],
 ch="Jobs and tests", head="Each job and its test", cols=["Job", "A good reply...", "Unit"], widths=[2.6, 7.6, 2.0],
 rows=[["Explain", "≤ 60 words, no '#' headings", "2, 4"], ["Quiz", "JSON: 3 items, keys q/options/answer", "4, 6"], ["Summary", "Exactly 3 lines starting '- '", "4"]])
worked(1, "a test you can check", "Which of these can code check?\n(a) 'is it interesting?'\n(b) 'at most 60 words'", "tests code can run",
 ["Let's work through a quick example. Which of these can code check: is the explanation interesting? Or, is it at most sixty words?",
  "Only the second. Code can count words. It can't judge interesting. So our tests measure things that can be counted or parsed."])
add("table", ["Step by step.", "Interesting is a matter of opinion. Code can't check it.",
 "At most sixty words is a count. One line of Python checks it.",
 "Valid JSON is a parse. Python's json module either reads it, or raises an error. So we build every test from counts, parses and patterns."],
 ch="Step by step", head="Step by step: checkable or not?", cols=["Check", "Code can check?"], widths=[7.4, 4.8],
 rows=[["Is it interesting?", "No"], ["At most 60 words?", "Yes: a count"], ["Valid JSON?", "Yes: a parse"], ["Lines start with '- '?", "Yes: a pattern"]])
tips(["Result: a plan with a test for every job", "Tip: decide 'good' before writing", "Tip: counts, parses and patterns"],
 ["The result: three jobs, and a clear test for each one.",
  "A tip. Decide what good looks like before you write a prompt. Otherwise, you'll judge each reply by how you feel that day.",
  "Another tip. Build tests from counts, parses and patterns, which code can check exactly."])
mistakes(["No tests at all", "Tests code can't check", "Too many jobs at once"],
 ["Three mistakes to avoid.", "First, no tests at all: just reading a few replies, and hoping.",
  "Second, tests based on opinions, which code can't check.",
  "Third, too many jobs at once. Start with three, and make them solid."])
practice("Add a fourth job: 'flashcards'. Write\na test code can check.",
 "'Valid CSV, header question,answer,\nexactly 5 rows, answers ≤ 8 words.'",
 ["Your turn.", "Add a fourth job to the helper: flashcards. Write a test that code can check.", "Pause and think.",
  "For example: the reply parses as C S V with the header question comma answer, has exactly five rows, and every answer is eight words or fewer.", "Exactly the revision sheet maker from Unit 4."], a_at=3)

# ---------------- Step 2
section(2, "First Prompts", "quick versions to start",
 ["Step 2. First prompts.", "Let's write the quick versions most people would write first."], "Step 2: First prompts")
code("The first library", ["Here's the setup. The system prompt says who the helper serves: students aged twelve to fourteen.",
 "Our test data: the topic photosynthesis, and some short notes about plants.",
 "And the first prompt library, a dictionary from job names to prompts. Explain topic. Write a quiz about topic. Summarize, notes. Short, and vague.",
 "The helper function fills in the topic and the notes, and sends the prompt with the system prompt."],
 SYS + DATA[:2] + ['  "...")'] + V1 + HELP, [], [{"hl": [0, 1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6, 7, 8]}, {"hl": [9, 10, 11, 12]}], ch="The first library", run=False, maxh=6.4)
worked(2, "trying the first prompts", "Run the explain job once with the first\nlibrary, and look at the length and\nlayout.", "does it look right?",
 ["Let's work through an example. We'll run the explain job with the first library.",
  "And look at its length and its layout."])
api("First try", ["@@ft 1", "@@ft 2", "@@ft 3"],
 ["# helper() and LIB_V1 as before", 'a = helper("explain", LIB_V1)', 'print(len(a.split()), "words")', 'print("headings:", "#" in a)', "show(a[:150])"], [],
 [{"hl": [1, 2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4], "out": 99}], ch="First try")
add("table", ["Step by step.", "@@fttab 1", "@@fttab 2", "@@fttab 3"],
 ch="Step by step", head="Step by step: the first explain prompt", cols=["Check", "Result"], widths=[7.0, 5.2],
 rows=[["Words", "@@"], ["Headings?", "@@"], ["Good for our app?", "@@"]])
tips(["Result: a good reply, but not our reply", "Tip: start simple, then measure", "Tip: keep prompts in one library"],
 ["@@ft result",
  "A tip. It's fine to start simple. The tests will tell you exactly what to fix.",
  "Another tip. Keep all your prompts in one library, like this dictionary, so you can find, test and improve them in one place."])
mistakes(["Judging by one quick look", "Prompts scattered through code", "Fixing before measuring"],
 ["Three mistakes to avoid.", "First, judging a prompt by one quick look.",
  "Second, prompts scattered all through your code, so nobody can find them to fix them.",
  "Third, fixing before measuring. Run the tests first, so you know what's actually wrong."])
practice("Why keep the prompts in a dictionary\ninstead of inside each function?",
 "One place to read, test and improve;\nswap a whole library in one line.",
 ["Your turn.", "Why keep the prompts in a dictionary, instead of writing each one inside its own function?", "Pause and think.",
  "All the prompts are in one place, so they're easy to read, test and improve.", "And you can swap a whole library, version one for version two, in one line, as you'll see next."], a_at=3)

# ---------------- Step 3
section(3, "Tests in Code", "and testing the tests",
 ["Step 3. Tests in code.", "Now we turn our plan into Python."], "Step 3: Tests in code")
code("The tests", ["Here are the three tests. Each one takes a reply, and returns true or false.",
 "Test explain: at most sixty words, and no hash sign, which is how headings are written in markdown.",
 "Test quiz: the reply must parse as JSON. If it doesn't, the test fails. Then there must be three items, each with exactly the keys q, options and answer.",
 "Test summary: exactly three lines, each starting with a dash and a space."],
 TESTS, [], [{"hl": [1, 4, 12]}, {"hl": [1, 2, 3]}, {"hl": [4, 5, 6, 7, 8, 9, 10, 11]}, {"hl": [12, 13, 14, 15]}], ch="The tests", run=False, maxh=6.4)
worked(3, "testing the tests", "Before trusting the tests, feed them\nreplies we wrote by hand: one good and\none bad for each job.", "a test must fail when it should",
 ["Let's work through an example. A test that always says pass is worse than no test. So we test the tests.",
  "We'll give each test a good reply and a bad reply, written by hand, and make sure it gives the right verdict."])
code("Testing the tests", ["Here are hand written replies. A short plain explanation, and one with a heading.",
 "A valid quiz with one question, which should fail because we need three. And some text that isn't JSON at all.",
 "And two summaries: three dash lines, which should pass, and two lines, which should fail.",
 "The results: true, false; false, false; true, false. Every test passed the good reply, and caught the bad one. Now we can trust them."],
 ["# the three tests as before", 'print(t_explain("Plants use light."),', '      t_explain("# Plants\\nUse light."))',
  "one = ('[{\"q\": \"?\", \"options\": [],'", "       ' \"answer\": 0}]')", 'print(t_quiz(one), t_quiz("Sure! Here"))',
  'print(t_summary("- a\\n- b\\n- c"),', '      t_summary("- a\\n- b"))'],
 ["True False", "False False", "True False"], [{"hl": [1, 2], "out": 1}, {"hl": [3, 4, 5], "out": 2}, {"hl": [6, 7], "out": 3}, {"hl": [1, 2, 3, 4, 5, 6, 7], "out": 3}],
 ch="Testing the tests", pre=TESTS)
add("table", ["Step by step.", "The explain test passed the short plain reply, and failed the one with a heading.",
 "The quiz test failed a quiz with only one question, and failed text that isn't JSON.",
 "And the summary test passed three dash lines, and failed two. Six verdicts, all correct."],
 ch="Step by step", head="Step by step: the tests' verdicts", cols=["Test", "Good reply", "Bad reply"], widths=[3.4, 4.4, 4.4],
 rows=[["Explain", "True", "False"], ["Quiz", "False (1 question)", "False (not JSON)"], ["Summary", "True", "False"]])
tips(["Result: tests we can trust", "Tip: every test needs a bad case", "Tip: keep the hand-made cases"],
 ["The result: every test gives the right verdict, so we can trust it on real replies.",
  "A tip. Every test needs at least one bad case that it must catch.",
  "Another tip. Keep the hand made cases in your project, and run them whenever you change a test."])
mistakes(["Tests that always pass", "Never trying a bad case", "Tests that crash on bad input"],
 ["Three mistakes to avoid.", "First, tests that always pass, which give false confidence.",
  "Second, never trying a bad case.",
  "Third, tests that crash on bad input. Our quiz test catches the JSON error and returns false, instead of crashing."])
practice("Write a bad reply that the summary\ntest must catch, other than 2 lines.",
 "'Here is your summary:\\n- a\\n- b\\n- c'\n(4 lines, the first has no dash).",
 ["Your turn.", "Write a bad reply that the summary test must catch, other than two lines.", "Pause and think.",
  "For example: here is your summary, followed by three dash lines. That's four lines, and the first one has no dash, so the test fails.", "Exactly the extra chatter from Unit 4."], a_at=3)

# ---------------- Step 4
section(4, "Fail, Fix, Pass", "one change at a time",
 ["Step 4. Fail, fix, pass.", "Now the real test: our first prompts, against our tests."], "Step 4: Fail, fix, pass")
code("The test runner", ["Here's the runner. The tests dictionary links each job to its test.",
 "Run tests takes a prompt library. For each job, it gets a reply from the helper, runs the test, and prints pass or fail.",
 "And it returns the number of jobs that passed."],
 RUN, [], [{"hl": [0, 1]}, {"hl": [2, 4, 5, 6, 7]}, {"hl": [3, 8]}], ch="The test runner", run=False)
worked(4, "version 1 vs version 2", "Run the tests on the first library.\nFix each prompt using the five parts.\nRun the tests again.", "fail, fix, pass",
 ["Let's work through an example. We'll run the tests on the first library, and read the failures.",
  "Then we'll fix every prompt, with the parts of a good prompt from Unit 2, and the formats from Unit 4. And run the tests again."])
api("Version 1", ["@@v1 1", "@@v1 2", "@@v1 3"],
 ["# helper(), LIB_V1 and run_tests() as before", 'print(run_tests(LIB_V1), "of 3 passed")'], [],
 [{"hl": [1]}, {"hl": [1], "out": 99}, {"hl": [1], "out": 99}], ch="Version 1")
code("Version 2", ["Here's version two. Explain now has a length in sentences and words, plain text, and an everyday example for the audience.",
 "Quiz asks for exactly three questions as JSON, with the exact keys, and, only the JSON, no code fences.",
 "And summary puts the notes inside tags, asks for exactly three lines starting with a dash, and only the three lines."],
 V2, [], [{"hl": [1, 2, 3]}, {"hl": [4, 5, 6, 7, 8]}, {"hl": [9, 10, 11, 12]}], ch="Version 2", run=False, maxh=6.4)
api("Version 2: the tests", ["@@v2 1", "@@v2 2", "@@v2 3"],
 ["# helper(), LIB_V2 and run_tests() as before", 'print(run_tests(LIB_V2), "of 3 passed")'], [],
 [{"hl": [1]}, {"hl": [1], "out": 99}, {"hl": [1], "out": 99}], ch="Version 2: the tests")
add("table", ["Step by step.", "@@vtab 1", "@@vtab 2", "@@vtab 3"],
 ch="Step by step", head="Step by step: what fixed each job", cols=["Job", "V1", "V2", "The fix"], widths=[2.4, 1.8, 1.8, 6.2],
 rows=[["Explain", "@@", "@@", "Length + plain text"], ["Quiz", "@@", "@@", "Exact JSON keys, no fences"], ["Summary", "@@", "@@", "Exactly 3 '- ' lines"]])
tips(["Result: every failure had a clear fix", "Tip: read the failing reply", "Tip: one change, then re-test"],
 ["@@v result",
  "A tip. When a test fails, read the failing reply. It shows exactly which part of the prompt was missing.",
  "Another tip. Change one thing, then re-test. Here we fixed three different prompts, one change each."])
mistakes(["Changing the test to make it pass", "Fixing several things in one prompt blindly", "Not re-running after a fix"],
 ["Three mistakes to avoid.", "First, changing the test to make it pass, instead of fixing the prompt.",
  "Second, changing several things in one prompt at once, so you don't know which one helped.",
  "Third, not re-running the tests after a fix."])
practice("The quiz test fails because the reply\nstarts with ```json. What do you fix?",
 "The prompt: add 'Only the JSON, no code\nfences', then re-run the tests.",
 ["Your turn.", "The quiz test fails because the reply starts with three backticks and the word json. What do you fix?", "Pause and think.",
  "The prompt. Add: only the JSON, with no code fences. Then run the tests again.", "Not the test. The test was right: that reply isn't valid JSON."], a_at=3)

# ---------------- Step 5
section(5, "Reliable, Then Use It", "pass every time",
 ["Step 5. Reliable, then use it.", "One pass might be luck. Let's check."], "Step 5: Reliable, then use it")
add("bullets", ["Remember Unit 1: replies vary. A prompt that passes once might fail next time.",
 "So before we call the library done, we run all the tests several times. Here, three rounds, so nine test runs in total.",
 "If anything fails even once, we read that reply, and make the prompt clearer.",
 "Only then do we use the helper for real. And whenever we change a prompt later, we run the tests again."],
 ch="Reliability", head="Reliable, not lucky",
 items=["Replies vary", "Three rounds: nine test runs", "Any failure: read it and fix", "Re-test after every change"])
worked(5, "three rounds", "Run the version 2 tests three times,\nthen use the helper to summarize the\nnotes for real.", "reliable, then use it",
 ["Let's work through an example. We'll run the version two tests three times.",
  "Then we'll use the helper for real, to summarize our notes about plants."])
api("Three rounds", ["@@r3 1", "@@r3 2", "@@r3 3"],
 ["# helper(), LIB_V2 and run_tests() as before", "total = 0", "for r in range(3):", "    total += run_tests(LIB_V2)", 'print(total, "of 9 passed")'], [],
 [{"hl": [1, 2, 3]}, {"hl": [1, 2, 3, 4], "out": 99}, {"hl": [4], "out": 99}], ch="Three rounds", maxh=6.4)
api("Using the helper", ["@@use 1", "@@use 2", "@@use 3"],
 ["# helper() and LIB_V2 as before", 'print(helper("summary", LIB_V2))'], [],
 [{"hl": [1]}, {"hl": [1], "out": 99}, {"hl": [1], "out": 99}], ch="Using the helper")
add("table", ["Step by step.", "@@r3tab 1", "@@r3tab 2", "@@r3tab 3"],
 ch="Step by step", head="Step by step: reliable?", cols=["Check", "Result"], widths=[7.0, 5.2],
 rows=[["Tests passed in 3 rounds", "@@"], ["Summary: 3 dash lines?", "@@"], ["Facts only from the notes?", "@@"]])
tips(["Result: a helper that passed every run", "Tip: run tests several times", "Tip: re-test after every change"],
 ["@@r3 result",
  "A tip. Run tests several times before you trust a prompt, and more times for important jobs.",
  "Another tip. Re-run the tests after every change to a prompt, and after any change of model."])
mistakes(["One lucky pass", "Never re-testing", "Forgetting a new model needs re-testing"],
 ["Three mistakes to avoid.", "First, trusting one lucky pass.",
  "Second, never re-testing after small changes.",
  "Third, forgetting that a new model can behave differently. When you switch models, run the tests again."])
practice("Your helper passed 8 of 9 test runs.\nWhat do you do?",
 "Read the failing reply, make that\nprompt clearer, re-run all rounds.",
 ["Your turn.", "Your helper passed eight of nine test runs. What do you do?", "Pause and think.",
  "Find and read the one failing reply, make that prompt clearer, and run all three rounds again.", "Eight of nine means it can fail for a real user, too."], a_at=3)

# ---------------- Course review
section("", "The Whole Course", "prompt engineering in eight lines",
 ["Now, let's look back at the whole course.", "Eight units, and one way of working."], "The whole course")
add("table", ["Here is the course, one line per unit.",
 "Unit one: a model writes one piece at a time, and only knows what's in the prompt. Unit two: the five parts, task, role and audience, context, format and limits.",
 "Unit three: examples, steps, letting it ask you, and plan then do. Unit four: exact length, layouts, tone, and data a program can read.",
 "Unit five: follow ups, feedback, second drafts, and starting fresh. Unit six: learning, writing and code, with you doing the thinking.",
 "Unit seven: checking facts, grounding, privacy, and hidden instructions. And unit eight: a prompt library with tests."],
 ch="The course", head="The whole course", cols=["Unit", "Big idea"], widths=[1.6, 10.6],
 rows=[["1", "It writes piece by piece; knows only the prompt"], ["2", "Task, role, context, format, limits"], ["3", "Examples, steps, questions, plans"], ["4", "Length, layout, tone, data"],
       ["5", "Follow-ups, feedback, fresh starts"], ["6", "Learn, write and code: you think"], ["7", "Check, ground, protect"], ["8", "Prompts with tests"]], at=[1, 1, 2, 2, 3, 3, 4, 4])
add("bullets", ["If you remember just one thing, remember this way of working.",
 "Say clearly what you want, with the parts of a good prompt.",
 "Decide in advance what a good reply looks like.",
 "Check the reply, with your own eyes, with real sources, and with code when you can.",
 "And improve one thing at a time, until it works every time."],
 ch="One way of working", head="One way of working",
 items=["Say clearly what you want", "Decide what 'good' looks like", "Check it", "Improve one thing at a time"])
practice("Plan a prompt + test for a job you do\neach week with AI.",
 "e.g. 'Weekly plan as a 7-row table';\ntest: 7 rows, every day named.",
 ["One last question.", "Plan a prompt and a test for a job you do every week with A I.", "Pause and think.",
  "For example: a weekly study plan as a table with seven rows, one per day. The test: there are seven rows, and every day of the week is named.", "Write it, test it, and keep it in your own prompt library."], a_at=3)
add("outro", ["That's Unit 8, and the end of Prompt Engineering and Using AI Tools. You can now write clear prompts, shape the replies, use A I to learn and create while doing your own thinking, check what it tells you, and build prompts that pass their own tests.",
 "Try it yourself: add the flashcard job to the study helper, write its test, and make it pass three rounds in a row.",
 "If this course helped you, subscribe to Sigma AI Academy, and share it with someone who uses A I tools every day.",
 "There are more courses on the channel, from your first steps in A I to building your own apps and agents. Thanks for learning with us, and see you in the next one."], next="Thanks for watching")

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
