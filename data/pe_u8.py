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
api("Fail, fix, pass", ["Here's a small study helper with three jobs: explain a topic, write a quiz, and summarize notes. And three tests that check every reply. The first version of the prompts: explain fails. Quiz fails. Summary fails. Zero of three.", "Then version two, the same three jobs, with better prompts. Explain passes. Quiz passes. Summary passes. Three of three.", "Same model, same tests. The only thing that changed was the prompts, and the tests prove it.",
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
add("bullets", ["Why keep prompts in a library at all?",
 "When the same job comes up again and again, like explaining a topic or summarizing notes, writing a fresh prompt each time means a different result each time.",
 "A library keeps your best prompt for each job, in one place, with a name. You reuse it, and improve it over time.",
 "Many chat tools have a version of this too: saved prompts, custom assistants, or project instructions. Our library is the same idea, in code."],
 ch="Why a library", head="Why a prompt library?",
 items=["Repeated jobs need repeatable prompts", "Best prompt per job, with a name", "Reuse and improve it", "Chat tools: saved prompts, assistants"])
add("table", ["Here is the plan for each job, and its test.",
 "Explain: a short explanation, at most sixty words, in plain text, so no headings.",
 "Quiz: three questions as JSON, with exactly the keys our program needs.",
 "Summary: exactly three lines, each starting with a dash, ready to paste into notes.",
 "Every test is something code can check: a count, a parse, or a pattern. No opinions needed."],
 ch="Jobs and tests", head="Each job and its test", cols=["Job", "A good reply...", "Unit"], widths=[2.6, 7.6, 2.0],
 rows=[["Explain", "≤ 60 words, no '#' headings", "2, 4"], ["Quiz", "JSON: 3 items, keys q/options/answer", "4, 6"], ["Summary", "Exactly 3 lines starting '- '", "4"]])
add("table", ["Here are four kinds of test that code can run on a reply.",
 "A count: the number of words, lines, items or sentences.",
 "A parse: does it read as JSON, or C S V, without an error?",
 "A pattern: does every line start with a dash? Is there no hash sign?",
 "And a contains check: does the reply include a required word, or a fact from the notes? Most useful tests are one of these four, or a mix."],
 ch="Kinds of test", head="Four kinds of test", cols=["Kind", "Example"], widths=[3.4, 8.8],
 rows=[["Count", "At most 60 words; exactly 3 lines"], ["Parse", "json.loads works; CSV reads"], ["Pattern", "Lines start with '- '; no '#'"], ["Contains", "Mentions 'chlorophyll'"]])
add("bullets", ["Tests also need test data: the inputs we'll use every time we run them.",
 "We'll use one topic, photosynthesis, and one short set of notes about plants. Keeping them the same makes every run a fair comparison.",
 "Choose test data that's typical of real use. A topic a twelve to fourteen year old would really study, and notes the length of real class notes.",
 "Later, you can add more topics, so you know the prompts work for history and maths too, not just biology."],
 ch="Test data", head="Choosing test data",
 items=["The same inputs every run", "Topic: photosynthesis", "Typical of real use", "Add more topics later"])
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
add("bullets", ["Notice that we called it LIB underscore V one: version one.",
 "Giving prompt libraries version numbers lets you compare them fairly: run the same tests on version one and version two, and see which is better.",
 "Keep the old version until the new one passes every test. If a change makes things worse, you can go straight back.",
 "Professional teams do exactly this: prompts are treated like code, with versions, tests, and a record of what changed."],
 ch="Versions", head="Prompts with version numbers",
 items=["LIB_V1, LIB_V2...", "Same tests, fair comparison", "Keep the old one until the new passes", "Prompts treated like code"])
add("bullets", ["Why does the helper have a system prompt, and also prompts for each job?",
 "The system prompt holds what's true for every job: who the helper serves, students aged twelve to fourteen.",
 "Each job's prompt holds what's specific to that job: the task, the format, and the length.",
 "That way, if the audience changes, say to younger students, you change one line, and every job follows."],
 ch="System and job prompts", head="System prompt and job prompts",
 items=["System: true for every job", "The audience: ages 12 to 14", "Job prompts: task, format, length", "Change the audience in one line"])
worked(2, "trying the first prompts", "Run the explain job once with the first\nlibrary, and look at the length and\nlayout.", "does it look right?",
 ["Let's work through an example. We'll run the explain job with the first library.",
  "And look at its length and its layout."])
api("First try", ["We run the explain job with the first library, and count the words: three hundred ninety six.", "Then we check for headings, the hash sign: true. The reply has headings.", "Here's the start of it: a big heading, photosynthesis, how plants make their own food, with two emojis, which our video shows as names. Then another heading: the big idea. It's a lovely page for a chat window. But it's far too long for our helper, and full of formatting."],
 ["# helper() and LIB_V1 as before", 'a = helper("explain", LIB_V1)', 'print(len(a.split()), "words")', 'print("headings:", "#" in a)', "show(a[:150])"], [],
 [{"hl": [1, 2], "out": 1}, {"hl": [3], "out": 2}, {"hl": [4], "out": 99}], ch="First try")
add("table", ["Step by step.", "Three hundred ninety six words, when we planned at most sixty.", "And headings, when we planned plain text.", "So it's a good reply, but not good for our app. The prompt never said what our app needs."],
 ch="Step by step", head="Step by step: the first explain prompt", cols=["Check", "Result"], widths=[7.0, 5.2],
 rows=[["Words", "396 (plan: at most 60)"], ["Headings?", "Yes (plan: none)"], ["Good for our app?", "No"]])
add("bullets", ["Is it bad that the first prompts don't fit? Not at all. It's normal, and it's useful.",
 "Nearly everyone writes the quick version first. The point of a test is to find out exactly how it falls short.",
 "Here, the explain prompt fell short in two measurable ways: length, and formatting. That tells us exactly what to add.",
 "Without tests, you'd only have a feeling that something's not quite right. With tests, you have a list."],
 ch="Normal and useful", head="Failing first is normal",
 items=["Everyone writes the quick version first", "Tests show exactly how it falls short", "Two measurable problems", "A feeling becomes a list"])
tips(["Result: a good reply, but not our reply", "Tip: start simple, then measure", "Tip: keep prompts in one library"],
 ["The result: a good reply in general, but not the reply our app needs. The model can't know our plan unless the prompt says it.",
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
add("bullets", ["Tests have a second benefit: they're a precise description of what you want.",
 "Anyone who reads t summary can see exactly what a good summary is: three lines, each starting with a dash. No guessing.",
 "That makes it easy to share the helper, or to come back to it months later, and remember why each prompt says what it says.",
 "And when you improve a prompt, the tests tell you right away whether you broke something else."],
 ch="Tests describe", head="Tests describe what you want",
 items=["A precise description of 'good'", "Anyone can read it", "Easy to share and revisit", "Catch what a change breaks"])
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
add("bullets", ["Good tests also cover edge cases: the unusual inputs where things go wrong.",
 "For our quiz test: an empty list, a list with four questions instead of three, or a question with a missing key.",
 "For the summary: a blank line at the end, or a dash with no space after it.",
 "You don't need every edge case. Pick the ones that real replies might actually produce, like the friendly sentence before the data."],
 ch="Edge cases", head="Edge cases",
 items=["Unusual inputs that break things", "Quiz: empty, 4 items, missing key", "Summary: blank line, no space", "Test what real replies might do"])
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
add("bullets", ["Here's how to read a failing test, step by step.",
 "First, print the reply that failed, in full. Don't guess what it said.",
 "Then compare it with the test: which rule did it break? Too long? Not JSON? An extra line?",
 "Finally, ask: what in the prompt allowed this? Usually it's a missing part, like no length, or no format. That missing part is your fix."],
 ch="Reading a failure", head="Reading a failing test",
 items=["Print the failing reply in full", "Which rule did it break?", "What in the prompt allowed it?", "The missing part is the fix"])
add("bullets", ["Before we run the tests, a word about the order of the work.",
 "We planned the tests first, wrote the quick prompts second, and only then improved the prompts. That order matters.",
 "If you write the tests after you've improved a prompt, it's tempting to write tests that the prompt already passes.",
 "Writing them first keeps you honest: the tests describe what you need, and the prompts have to meet them."],
 ch="Tests first", head="Why tests come first",
 items=["Plan tests, then prompts", "Tests written later tend to fit", "Tests first keeps you honest", "Prompts must meet the need"])
worked(4, "version 1 vs version 2", "Run the tests on the first library.\nFix each prompt using the five parts.\nRun the tests again.", "fail, fix, pass",
 ["Let's work through an example. We'll run the tests on the first library, and read the failures.",
  "Then we'll fix every prompt, with the parts of a good prompt from Unit 2, and the formats from Unit 4. And run the tests again."])
api("Version 1", ["We run all three tests on version one.", "Explain fails: too long, with headings. Quiz fails: write a quiz about photosynthesis didn't say JSON, so the reply isn't data our program can read.", "And summary fails: summarize gave its own layout, not exactly three dash lines. Zero of three passed. Every failure points to a missing part of the prompt."],
 ["# helper(), LIB_V1 and run_tests() as before", 'print(run_tests(LIB_V1), "of 3 passed")'], [],
 [{"hl": [1]}, {"hl": [1], "out": 2}, {"hl": [1], "out": 4}], ch="Version 1")
add("table", ["Here's how common test failures map to prompt fixes.",
 "Too long: add a number, in sentences or words.",
 "Headings or bold: ask for plain text.",
 "Not valid JSON: give the exact keys, and say, only the JSON, no code fences.",
 "And extra lines: say exactly how many lines, and, only those lines. Each fix is a part of a good prompt from Unit 2 or Unit 4."],
 ch="Failure to fix", head="From failure to fix", cols=["Failure", "Prompt fix"], widths=[4.2, 8.0],
 rows=[["Too long", "Add a number of sentences or words"], ["Headings, bold", "Ask for plain text"], ["Not valid JSON", "Exact keys; only JSON, no fences"], ["Extra lines", "Exactly N lines, only those"]])
code("Version 2", ["Here's version two. Explain now has a length in sentences and words, plain text, and an everyday example for the audience.",
 "Quiz asks for exactly three questions as JSON, with the exact keys, and, only the JSON, no code fences.",
 "And summary puts the notes inside tags, asks for exactly three lines starting with a dash, and only the three lines."],
 V2, [], [{"hl": [1, 2, 3]}, {"hl": [4, 5, 6, 7, 8]}, {"hl": [9, 10, 11, 12]}], ch="Version 2", run=False, maxh=6.4)
api("Version 2: the tests", ["Now we run the same tests on version two.", "Explain passes. Quiz passes. Summary passes.", "Three of three, with the same tests and the same model. Each fix came straight from the parts of a good prompt: a length, a format, and only the answer."],
 ["# helper(), LIB_V2 and run_tests() as before", 'print(run_tests(LIB_V2), "of 3 passed")'], [],
 [{"hl": [1]}, {"hl": [1], "out": 99}, {"hl": [1], "out": 99}], ch="Version 2: the tests")
add("table", ["Step by step.", "Explain failed in version one, and passed in version two, once we gave a length and asked for plain text.", "Quiz failed, and then passed, once we asked for exact JSON keys, with no fences.", "And summary failed, and then passed, once we asked for exactly three dash lines, and nothing else."],
 ch="Step by step", head="Step by step: what fixed each job", cols=["Job", "V1", "V2", "The fix"], widths=[2.4, 1.8, 1.8, 6.2],
 rows=[["Explain", "FAIL", "PASS", "Length + plain text"], ["Quiz", "FAIL", "PASS", "Exact JSON keys, no fences"], ["Summary", "FAIL", "PASS", "Exactly 3 '- ' lines"]])
add("bullets", ["Notice how we fixed the prompts: one fix for each failing job, each based on what its test checks.",
 "We didn't add extra rules just in case. Extra rules can conflict, and make prompts harder to read and improve.",
 "Each new sentence in version two answers a test: a length for the word count, plain text for the hash sign, exact keys for the JSON parse.",
 "When a prompt and its test line up like this, you always know why each sentence is there."],
 ch="Fixes match tests", head="Each fix answers a test",
 items=["One fix per failing job", "No rules 'just in case'", "Each sentence answers a test", "You know why every line is there"])
tips(["Result: every failure had a clear fix", "Tip: read the failing reply", "Tip: one change, then re-test"],
 ["The result: every failure had a clear cause, and a clear fix from earlier units.",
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
add("bullets", ["What does testing cost?",
 "Every test run sends a real request, so it uses tokens and takes a few seconds. Three jobs, three rounds, is nine requests.",
 "For a small library like ours, that's fine. For a big one, run a quick check after every small change, and the full rounds before you share or use it for real.",
 "It's still much cheaper than finding out a prompt fails after your friends or classmates are already using your helper."],
 ch="The cost of testing", head="What testing costs",
 items=["Each run is a real request", "3 jobs x 3 rounds = 9 requests", "Quick check often; full rounds before use", "Cheaper than failing in use"])
worked(5, "three rounds", "Run the version 2 tests three times,\nthen use the helper to summarize the\nnotes for real.", "reliable, then use it",
 ["Let's work through an example. We'll run the version two tests three times.",
  "Then we'll use the helper for real, to summarize our notes about plants."])
api("Three rounds", ["We run the tests three times, and add up the passes.", "Round one: explain, quiz and summary all pass. Round two: all pass. Round three: all pass.", "Nine of nine passed. Now we can call the library reliable, not lucky."],
 ["# helper(), LIB_V2 and run_tests() as before", "total = 0", "for r in range(3):", "    total += run_tests(LIB_V2)", 'print(total, "of 9 passed")'], [],
 [{"hl": [1, 2, 3]}, {"hl": [1, 2, 3, 4], "out": 9}, {"hl": [4], "out": 10}], ch="Three rounds", maxh=6.4)
api("Using the helper", ["Now let's use the helper for real, and summarize our notes about plants.", "Here's the summary. Plants make their own food in their leaves. They use sunlight, water and carbon dioxide, and give out oxygen. Chlorophyll is what makes leaves green.", "Three lines, each starting with a dash, and every fact comes from the notes. Ready to paste into your revision notes."],
 ["# helper() and LIB_V2 as before", 'show(helper("summary", LIB_V2))'], [],
 [{"hl": [1]}, {"hl": [1], "out": 99}, {"hl": [1], "out": 99}], ch="Using the helper")
add("table", ["Step by step.", "Nine of nine test runs passed across three rounds.", "The summary had exactly three dash lines.", "And every fact in it came from the notes, with nothing added. That's a helper you can trust, because you tested it."],
 ch="Step by step", head="Step by step: reliable?", cols=["Check", "Result"], widths=[7.0, 5.2],
 rows=[["Tests passed in 3 rounds", "9 of 9"], ["Summary: 3 dash lines?", "Yes"], ["Facts only from the notes?", "Yes"]])
add("bullets", ["One more check before you share the helper: try a different topic.",
 "Our tests used photosynthesis. Change TOPIC to the French Revolution, or fractions, and run the rounds again.",
 "If the prompts only work for one topic, they're not finished. Good prompts describe the job, not the example.",
 "And keep a few of these topics in your test data from now on, so every future change is tested on all of them."],
 ch="A new topic", head="Try a different topic",
 items=["Change TOPIC, run the rounds again", "History, maths, languages", "Good prompts describe the job", "Keep several topics in your tests"])
tips(["Result: a helper that passed every run", "Tip: run tests several times", "Tip: re-test after every change"],
 ["The result: a helper that passed every test, nine times out of nine.",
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
add("bullets", ["Where can you go from here?",
 "If you'd like to build apps with these skills, our course Building A I Apps and Agents shows how to give models tools, documents and memory.",
 "If you're curious how language models work inside, the Large Language Models course builds a small one from scratch.",
 "And if you're new to all of this, Intro to A I starts from the very beginning. All of them are on the channel, as full playlists."],
 ch="Where next", head="Where to go next",
 items=["Building AI Apps and Agents", "Large Language Models", "Intro to AI", "All on the channel as playlists"])
add("compare", ["Let's compare where you started, and where you are now.",
 "Before: one quick prompt, take whatever comes back, and hope it's right.",
 "Now: a clear prompt with the parts it needs, a reply in the shape you'll use, checked against sources and tests, and improved one step at a time.",
 "That's the difference between using A I tools, and using them well."],
 ch="Before and after", head="Before and after this course",
 left=("Before", ["One quick prompt", "Take what comes back", "Hope it's right"]), right=("Now", ["The right parts and shape", "Checked and tested", "Improved step by step"]), at=[1, 1, 1, 2, 2, 2])
add("bullets", ["Here's a project to try on your own, using the same method.",
 "Pick a job you do every week: planning your homework, writing a message to your team, or revising for a test.",
 "Write what a good result looks like, as tests: a count, a format, a pattern, or something it must contain.",
 "Then write a quick prompt, run the tests, fix what fails, and run them three times. You'll have a tested prompt of your own in under an hour."],
 ch="Your own project", head="A project of your own",
 items=["A job you do every week", "Write 'good' as tests", "Quick prompt, then fix", "Three rounds, then use it"])
add("table", ["Here's your prompt toolkit from the whole course, in one place.",
 "For any prompt: the five parts, task, role and audience, context, format and limits.",
 "For patterns: examples. For hard problems: steps. For big jobs: a plan first.",
 "For a usable reply: an exact length, layout and format.",
 "And for trust: grounding, checking, privacy, and tests."],
 ch="Your toolkit", head="Your prompt toolkit", cols=["Need", "Tool"], widths=[3.8, 8.4],
 rows=[["Any prompt", "Task, role, context, format, limits"], ["Patterns, steps, big jobs", "Examples, steps, plan first"], ["A usable reply", "Exact length, layout, format"], ["Trust", "Ground, check, protect, test"]])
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
