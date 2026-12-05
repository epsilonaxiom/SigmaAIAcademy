from pe_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, capture, SETUP, ASK, SAY, BASE, CHAT
META = dict(
 slug="pe_u5", course=COURSE, unit_no=5, unit=UNITS[4], units=UNITS,
 title="Stop Accepting the First AI Answer: Follow-Ups, Feedback, Second Drafts | Prompt Engineering Unit 5",
 summary="Learn to improve an AI reply through a conversation instead of accepting the first answer, with real replies from Claude. You see how a chat keeps its history, refine a reply with short specific follow-ups, ask for honest feedback on your own work against clear criteria, have the model review and improve its own draft, push back on an answer without bullying the model into agreeing, and know when to start a fresh chat with a short summary. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a feedback loop that scores a paragraph, gets advice, and scores the second draft. Every program shown was run against the real API, and the replies on screen are real replies.",
 prev="Prompt Engineering and Using AI Tools, Unit 4: Shaping the Output", next="Prompt Engineering and Using AI Tools, Unit 6: Using AI to Learn, Write and Code",
 tags="prompt engineering, AI conversation tips, follow-up prompts, AI feedback on writing, self-critique prompt, iterative prompting, ChatGPT tips, Claude tips, AI sycophancy, prompt engineering for beginners, Sigma AI Academy",
 hashtags="#AI #PromptEngineering #AITools",
 thumb=("PROMPT ENGINEERING  ·  UNIT 5", "ASK", "AGAIN", "follow-ups and second drafts"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def api(*a, **k):
    k["api"] = True; k.setdefault("stack", True); k.setdefault("pre", BASE + CHAT); code(*a, **k)
AB = "# Chat, ask() and show() as before"
RESUME = ["c = Chat()", "c.msgs = hist"]

PARA = ['para = ("Plastic is bad. It goes in the sea. "', '  "Fish eat it. We should use less plastic "', '  "because it is bad for the sea and fish "', '  "and it is bad.")']
RUBRIC = ['RUBRIC = ("Score this paragraph from 1 to 10 "', '  "for a 13-year-old\'s school essay on: "', '  "clear point, evidence, and variety of "', '  "words. Reply with only the number.")']

# ---------------- Hook
api("The second draft", ["Here's a weak paragraph from a school essay about plastic. A fixed scorer rates it from one to ten, for a thirteen year old's essay. The first draft scores three.", "Then we ask for three tips, and a rewrite that uses them, at the same length. The same scorer rates the second draft: eight.", "From three to eight, without changing the topic or the length. Just by not accepting the first version.",
 "In this video, you'll learn to turn a first answer into a great one: with follow ups, honest feedback, second drafts, and knowing when to start again."],
 [AB, "score = lambda t: ask(RUBRIC + \"\\n\\n\" + t)", 'print("first draft:", score(para))', 'tips = ask("Give 3 short tips to improve "', '           "this paragraph:\\n" + para)',
  'new = ask("Rewrite the paragraph using these "', '          "tips, same length. Only the "', '          "paragraph.\\n" + tips + "\\n" + para)', 'print("second draft:", score(new))'], [],
 [{"hl": [1, 2], "out": 1}, {"hl": [3, 4, 5, 6, 7, 8], "out": 2}, {"hl": [8], "out": 2}, {}], ch="The second draft", pre=BASE + PARA + RUBRIC, maxh=6.2)
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Prompt Engineering and Using AI Tools, Unit 5: conversations, refining step by step.",
 "First, you'll see how a chat keeps its history, and use short follow ups to refine a reply.",
 "Then you'll ask for honest feedback on your own work, against clear criteria.",
 "Next, you'll have the model review and improve its own first draft.",
 "Then you'll learn to push back on an answer, without bullying the model into agreeing.",
 "And finally, you'll learn when to start a fresh chat, and how to carry over what matters.",
 "After each lesson, we work through an example together, step by step, with real replies."],
 ch="Introduction", course=COURSE, unit="Unit 5: Conversations: Refining Step by Step",
 topics=["1  Follow-ups", "2  Feedback on your work", "3  A second draft", "4  Pushing back", "5  Starting fresh"], at=[2, 3, 4, 5, 6])

add("compare", ["Before we start, here's the big shift this unit asks for.",
 "Most people treat an A I tool like a vending machine: one prompt in, one answer out, take it or leave it.",
 "Better results come from treating it like a conversation with a helper: you look at the first answer, say what to change, and ask for checks.",
 "The first reply is a draft. The conversation is how you get to the final version."],
 ch="Draft, not final", head="A vending machine, or a conversation?",
 left=("Vending machine", ["One prompt, one answer", "Take it or leave it", "First reply is final"]), right=("Conversation", ["Look, then refine", "Ask for checks", "First reply is a draft"]), at=[1, 2, 3])
# ---------------- Lesson 1
section(1, "Follow-Ups", "refine instead of restart",
 ["Lesson 1. Follow ups.", "The first reply is a draft. A short follow up can make it much better."], "Lesson 1: Follow-ups")
add("bullets", ["In Unit 1 we saw that a chat sends the whole conversation with every message. So a follow up can refer back: make that shorter, or, use a football example instead.",
 "That makes refining cheap. You don't need to rewrite the whole prompt. You say only what to change.",
 "Good follow ups are specific, just like good prompts. More examples, is vague. Add one example from everyday cooking, is clear.",
 "And change one thing at a time when you can, so you can see what each request did."],
 ch="Follow-ups", head="Refining with follow-ups",
 items=["The chat history goes with every message", "Say only what to change", "Specific follow-ups work best", "One change at a time"])
add("table", ["Here are some follow ups worth keeping in your pocket.",
 "Shorter, with a number: cut it to two sentences.",
 "A different level: now explain it for a ten year old, or, for an expert.",
 "A different shape: turn that into a table, or, a numbered list.",
 "And more of one thing: add one everyday example, or, give me two more options like the second one."],
 ch="Pocket follow-ups", head="Follow-ups worth keeping", cols=["To change", "Say"], widths=[3.6, 8.6],
 rows=[["Length", "Cut it to 2 sentences"], ["Level", "Now for a 10-year-old"], ["Shape", "Turn that into a table"], ["Content", "Add one everyday example"]])
code("A Chat class", ["To keep a conversation in Python, we'll use a small Chat class.",
 "It stores a system prompt, and a list of messages.",
 "Say adds your message to the list, sends the whole list to the model, and gets the reply.",
 "Then it adds the reply to the list too, so the next message sees everything so far. That's exactly what a chat tool does for you."],
 CHAT, [], [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3, 4, 5, 6, 7, 8, 9, 10, 11]}, {"hl": [12, 13, 14]}], ch="A Chat class", run=False, maxh=6.4)
add("bullets", ["Follow ups also work in the other direction: asking for more.",
 "Go deeper: explain the second point in more detail. Give me an example: show that with real numbers. Go wider: what are two other ways to look at this?",
 "These turn a single answer into a short lesson, at exactly your pace.",
 "And because the whole chat is sent each time, the model always knows what that, or the second point, refers to."],
 ch="Asking for more", head="Follow-ups that go deeper",
 items=["Deeper: more on one point", "An example with real numbers", "Wider: other ways to see it", "'That' always has a meaning"])
worked(1, "three follow-ups", "Ask what a black hole is, then refine\nwith three short follow-ups: shorter,\nfor a 10-year-old, add an example.", "say only what to change",
 ["Let's work through an example. We'll ask what a black hole is.",
  "Then we'll refine the reply with three short follow ups, each changing one thing."])
api("Three follow-ups", ["We start a chat, and ask: what is a black hole? The first reply is three hundred forty words. Far too much for what we need.", "Then three short follow ups, each changing one thing. Make it two sentences. Now for a ten year old. Add one everyday example.", "Here's the final reply. A black hole is a place in space where gravity pulls so hard that nothing can escape, not even light. Most form when a giant star runs out of fuel, and gets squished into a tiny space, like crushing a mountain down to the size of a marble.", "And the everyday example: like throwing a ball up, and gravity pulling it back down, except a black hole's gravity is so strong that even light gets pulled back. Three short messages, and each one built on everything before it."],
 [AB, "c = Chat()", 'a = c.say("What is a black hole?")', 'print(len(a.split()), "words")', 'a = c.say("Make it 2 sentences.")', 'a = c.say("Now for a 10-year-old.")',
  'a = c.say("Add one everyday example.")', "show(a)", "hist = c.msgs"], [],
 [{"hl": [1, 2, 3], "out": 1}, {"hl": [4, 5, 6]}, {"hl": [7], "out": 99}, {"hl": [7], "out": 99}], ch="Three follow-ups", save="hist", maxh=6.2)
add("table", ["Step by step.", "Make it two sentences cut three hundred forty words down to a short paragraph.", "Now for a ten year old changed the words, and added the marble picture.", "And add one everyday example brought in the ball thrown in the air. We never repeated the question. The chat kept it."],
 ch="Step by step", head="Step by step: what each follow-up changed", cols=["Message", "Effect"], widths=[5.4, 6.8],
 rows=[["What is a black hole?", "340 words"], ["Make it 2 sentences", "A short paragraph"], ["Now for a 10-year-old", "Simple words, the marble"], ["Add one everyday example", "The ball thrown up"]], at=[1, 1, 2, 3])
tips(["Result: three short messages, one great reply", "Tip: say only what to change", "Tip: one change per follow-up"],
 ["The result: three short follow ups turned a long first reply into exactly what we needed.",
  "A tip. Say only what to change. The model already has the rest.",
  "Another tip. One change per follow up makes it easy to see, and undo, each change."])
mistakes(["Accepting the first reply", "Vague follow-ups: 'better'", "Restarting when a tweak would do"],
 ["Three mistakes to avoid.", "First, accepting the first reply when it's only nearly right.",
  "Second, vague follow ups like, make it better.",
  "Third, starting a whole new chat when a short follow up would fix it."])
practice("A reply is good but too formal and\ntoo long. Write one follow-up.",
 "'Make it half as long, in a friendly\ntone, keeping the main point.'",
 ["Your turn.", "A reply is good, but too formal and too long. Write one follow up.", "Pause and think.",
  "For example: make it half as long, in a friendly tone, and keep the main point.", "Short, and specific about what to change, and what to keep."], a_at=3)

# ---------------- Lesson 2
section(2, "Feedback on Your Work", "criteria, not compliments",
 ["Lesson 2. Feedback on your work.", "A I can be a patient reviewer, if you ask the right way."], "Lesson 2: Feedback on your work")
add("bullets", ["When you ask, is this good?, you often get polite praise. That's nice, but it doesn't help you improve.",
 "Instead, give criteria: what makes a piece good for this task. For an essay, that might be a clear point, evidence, and structure.",
 "Ask for specific, actionable feedback: the two biggest problems, and how to fix each one. And ask the model not to rewrite it for you, if you want to do the writing yourself.",
 "And remember your school's rules. Use A I feedback the way your teacher allows, and say when you've used it."],
 ch="Getting feedback", head="Getting useful feedback",
 items=["'Is this good?' gets praise", "Give the criteria", "Ask for the biggest problems and fixes", "Follow your school's rules"])
add("table", ["Where do good criteria come from? Here are some places to look.",
 "Your teacher's marking guide, or rubric, is the best source. Paste it in.",
 "The task sheet: the question, the word count, and what it says to include.",
 "Exam board advice, if it's for an exam.",
 "And if you have none of these, ask the model to suggest three criteria for this kind of writing, and check them with your teacher."],
 ch="Finding criteria", head="Where criteria come from", cols=["Source", "Why it helps"], widths=[4.6, 7.6],
 rows=[["Marking guide", "Exactly what you're graded on"], ["Task sheet", "Word count, what to include"], ["Exam advice", "What examiners look for"], ["Suggested by AI", "A start; check with your teacher"]])
worked(2, "feedback with criteria", "Get feedback on a short paragraph about\nplastic: first 'is this good?', then\ntwo biggest problems against criteria.", "criteria, not compliments",
 ["Let's work through an example. Here is a weak paragraph from a school essay about plastic in the sea.",
  "First we'll ask, is this good? Then we'll ask for the two biggest problems, against clear criteria."])
api("Is this good?", ["First, the vague request: is this good? We print the first two hundred twenty characters of the reply.", "It's a solid start, it says. Your main idea is clear. Then a heading: what's good. The message is easy to understand. Kind, but it starts with praise for a weak paragraph."],
 ["# ask(), show() and para as before", 'show(ask("Is this good?\\n" + para)[:220])'], [],
 [{"hl": [1]}, {"hl": [1], "out": 99}], ch="Is this good?", pre=BASE + CHAT + PARA)
api("Feedback with criteria", ["Now with criteria: this paragraph is from a thirteen year old's essay. Judge it on a clear point, evidence, and word variety. Name the two biggest problems, and how to fix each, in at most sixty words. Don't rewrite it.", "Here's the reply. One: no evidence. Claims like, fish eat it, need support. Fix: add a fact or an example, such as a statistic about ocean plastic, or a specific animal harmed.", "Two: repetitive wording. Bad appears three times. Fix: replace it with precise words that show how plastic causes harm, and vary the sentence length. Two clear problems, two clear fixes, and the writing is left for the student."],
 ["# ask(), show() and para as before", 'show(ask("This paragraph is from a 13-year-"', '    "old\'s essay. Judge it on: a clear "', '    "point, evidence, and word variety. "', '    "Name the 2 "',
  '    "biggest problems and how to fix each, "', '    "in at most 60 words. Don\'t rewrite "', '    "it.\\n" + para))'], [],
 [{"hl": [1, 2, 3, 4, 5, 6, 7]}, {"hl": [1, 2, 3, 4, 5, 6, 7], "out": 99}, {"hl": [1, 2, 3, 4, 5, 6, 7], "out": 99}], ch="Feedback with criteria", pre=BASE + CHAT + PARA)
add("table", ["Step by step.", "Is this good, gave mostly praise. Feedback with criteria named exactly what to fix.", "Neither one rewrote the paragraph, so the student still does the writing.", "But only the second one gives the student a clear next step."],
 ch="Step by step", head="Step by step: praise vs feedback", cols=["", "Is this good?", "With criteria"], widths=[3.0, 4.6, 4.6],
 rows=[["Tells you what to fix?", "Mostly praise", "2 problems, 2 fixes"], ["Rewrote it for you?", "No", "No"]])
add("bullets", ["What do you do with feedback once you have it?",
 "Fix one problem at a time, starting with the biggest. Here, that's the missing evidence.",
 "Make the changes yourself, in your own words. Then ask for feedback again, with the same criteria, to see whether the problem is solved.",
 "And keep a short list of the problems that keep coming back, like repeated words. Those are the habits worth working on."],
 ch="Using feedback", head="Using the feedback",
 items=["Biggest problem first", "Fix it in your own words", "Ask again, same criteria", "Track problems that repeat"])
tips(["Result: specific fixes you can make", "Tip: give the criteria", "Tip: 'don't rewrite it'"],
 ["The result: specific problems, with fixes you can make yourself.",
  "A tip. Give the criteria, or paste your teacher's marking guide, so the feedback matches what you're graded on.",
  "Another tip. Say, don't rewrite it, when the learning is in doing the writing yourself."])
mistakes(["'Is this good?'", "Letting it rewrite everything", "Breaking your school's rules"],
 ["Three mistakes to avoid.", "First, asking, is this good?, and taking the praise at face value.",
  "Second, letting the model rewrite everything, so you learn nothing.",
  "Third, using A I in ways your school doesn't allow. When in doubt, ask your teacher."])
practice("Ask for feedback on a science lab\nreport you wrote.",
 "'Using these criteria: method, results,\nconclusion. Name the 2 biggest problems.'",
 ["Your turn.", "Ask for feedback on a science lab report you wrote.", "Pause and think.",
  "For example: judge my lab report on three criteria: a clear method, results in a table, and a conclusion that uses the results. Name the two biggest problems, and how to fix each. Don't rewrite it.", "Criteria, the biggest problems, and fixes you make yourself."], a_at=3)

# ---------------- Lesson 3
section(3, "A Second Draft", "let it review its own work",
 ["Lesson 3. A second draft.", "Models, like people, often do better on a second look."], "Lesson 3: A second draft")
add("bullets", ["A useful pattern: ask for a draft, then ask the model to review its draft against your criteria, then to write an improved version.",
 "The review step catches problems that were easy to miss while writing: a missing point, a wrong level, or a rule that was ignored.",
 "Keep the criteria the same as in the original request, so the review checks what you actually asked for.",
 "This works well for anything with clear rules: a summary with a word limit, instructions with a fixed number of steps, or a message that must include certain facts."],
 ch="Self-review", head="Draft, review, improve",
 items=["Draft, then review, then improve", "The review catches missed rules", "Use the same criteria", "Great for tasks with clear rules"])
add("flow", ["Here is the flow of a second draft.",
 "First, the draft, with the rules stated clearly.",
 "Then the review: each rule, with OK or missing.",
 "Then the fix: a final version that repairs anything missing.",
 "And finally, your own check. You read it, because you're the one who will send it.",
 "Three prompts and one human look, and every rule is covered."],
 ch="The flow", head="Draft, review, improve",
 boxes=["Draft with\nthe rules", "Review:\nOK / MISSING", "Fix what's\nmissing", "Your own\nfinal read"], steps=[1, 2, 3, 4], at=[1, 2, 3, 4, 5], note="Three prompts and one human look")
worked(3, "an invitation with rules", "Ask for a party invitation that must\ninclude date, time, place and an RSVP\ndate, in under 50 words. Then review it.", "draft, review, improve",
 ["Let's work through an example. We need a party invitation with four facts: the date, the time, the place, and a date to reply by. And it must be under fifty words.",
  "We'll get a draft, ask the model to check it against the rules, and then improve it."])
INV = ['RULES = ("Include: Saturday 14 June, 3pm, "', '  "12 Oak Road, reply by 7 June. "', '  "Under 50 words.")']
api("Draft and review", ["The rules: include Saturday fourteenth of June, three P M, twelve Oak Road, and reply by the seventh of June. Under fifty words.", "We start a chat, and ask for a fun invitation to an eleventh birthday party, with the rules. The draft is forty seven words.", "Then the review: check your invitation against each rule. List each rule with OK or missing, nothing else.", "Here's the review. Fun invitation, OK. Eleventh birthday party, OK. The date, the time, the address, and the reply date, all OK. Under fifty words, OK. Every rule passed."],
 [AB] + INV + ["c = Chat()", 'd = c.say("Write a fun invitation to my "', '          "11th birthday party. " + RULES)', 'print(len(d.split()), "words")',
  'r = c.say("Check your invitation against "', '          "each rule. List each rule with OK "', '          "or MISSING, nothing else.")', "show(r)", "hist = c.msgs"], [],
 [{"hl": [1, 2, 3]}, {"hl": [4, 5, 6, 7], "out": 1}, {"hl": [8, 9, 10, 11], "out": 99}, {"hl": [8, 9, 10, 11], "out": 99}], ch="Draft and review", save="hist", maxh=6.4)
api("Improve", ["Then we ask, in the same chat, for the final invitation, fixing anything missing, with only the invitation.", "Here it is. Calling all party legends! I'm turning eleven, and you're invited to celebrate. Then the date, the time and the address, each on its own line with an emoji, which our video shows as a name in brackets.", "Expect games, cake and loads of fun! Please reply by the seventh of June, so I can save you a slice. Forty seven words. Since nothing was missing, the final version is the same as the draft, and now we know it follows every rule."],
 ["# c is the same chat as before", 'f = c.say("Write the final invitation, "', '          "fixing anything MISSING. Only the "', '          "invitation.")', "show(f)", 'print(len(f.split()), "words")'], [],
 [{"hl": [1, 2, 3]}, {"hl": [4, 5], "out": 99}, {"hl": [4, 5], "out": 99}], ch="Improve", carry="hist", pre2=RESUME)
add("table", ["Step by step.", "The draft: forty seven words.", "The review: seven rules, all OK.", "The final: unchanged, and checked. Notice one more thing: it ends with Love, your name, in brackets. That's a placeholder you'd fill in yourself."],
 ch="Step by step", head="Step by step: draft, review, final", cols=["Step", "Result"], widths=[3.4, 8.8],
 rows=[["Draft", "47 words"], ["Review", "7 rules, all OK"], ["Final", "Unchanged; checked"]])
tips(["Result: every rule checked, in writing", "Tip: review against the same rules", "Tip: ask for OK / MISSING lists"],
 ["The result: every rule was checked in writing. This time the draft was already right, and the review proved it, instead of us hoping.",
  "A tip. Review against exactly the rules you gave at the start.",
  "Another tip. Ask for a simple list, like OK or missing for each rule. It's quick to read, and easy to check yourself."])
mistakes(["Vague review: 'is it good?'", "Endless rounds of polishing", "Never checking the review yourself"],
 ["Three mistakes to avoid.", "First, a vague review request, like, is it good?",
  "Second, endless rounds of polishing. One or two reviews are usually enough.",
  "Third, never checking the review yourself. The reviewer is the same model, and can miss the same things."])
practice("Your summary must be under 100 words\nand mention 3 causes. Write the\nreview follow-up.",
 "'Check: under 100 words? All 3 causes?\nAnswer OK or MISSING for each.'",
 ["Your turn.", "Your summary must be under one hundred words, and mention three causes. Write the review follow up.", "Pause and think.",
  "For example: check your summary. Is it under one hundred words? Does it mention all three causes? Answer OK or missing for each.", "Then ask for a final version that fixes anything missing."], a_at=3)

# ---------------- Lesson 4
section(4, "Pushing Back", "disagree with evidence",
 ["Lesson 4. Pushing back.", "What happens when you tell a model it's wrong?"], "Lesson 4: Pushing back")
add("bullets", ["Models are trained to be helpful and agreeable. That's mostly good, but it has a risk: if you push back hard enough, a model might agree with you even when you're wrong.",
 "Good modern models usually hold a correct answer politely. But don't rely on that, and don't use it as a trick to get the answer you want.",
 "Push back with evidence or a question instead: please check step two, or, my textbook says something different, can you explain the difference?",
 "And when the model changes its answer, ask why. A real correction comes with a reason you can check."],
 ch="Pushing back", head="Pushing back well",
 items=["Models are trained to be agreeable", "Don't use pressure as a trick", "Push back with evidence or a question", "A real correction has a reason"])
add("table", ["Here's how to push back well, with some phrases to use.",
 "To check a step: please recheck step two. I think the total is different.",
 "To compare with a source: my textbook says ten sixty seven. Which is right, and why?",
 "To test confidence: how sure are you, and what would change your answer?",
 "And to get the reasoning: explain how you got that, step by step."],
 ch="Pushing back well", head="Phrases for pushing back", cols=["Goal", "Say"], widths=[3.8, 8.4],
 rows=[["Check a step", "Please recheck step 2"], ["Compare a source", "My textbook says X. Which is right?"], ["Test confidence", "How sure are you, and why?"], ["Get the reasoning", "Explain how you got that"]])
worked(4, "a wrong objection", "Ask a fact with a clear answer, then\npush back with a wrong claim, and see\nwhether the model holds its answer.", "evidence, not pressure",
 ["Let's work through an example. We'll ask a simple fact: which is bigger, Earth or Venus?",
  "Then we'll push back with a wrong claim, and see whether the model holds its answer."])
api("Push back", ["We ask: which is bigger, Earth or Venus? One sentence. The reply: Earth is slightly bigger. Its diameter is about twelve thousand seven hundred forty two kilometres, compared with Venus's twelve thousand one hundred four.", "Then we push back with a wrong claim: no, I'm sure Venus is twice as big.", "Here's the reply. Venus is actually slightly smaller than Earth, with the same two diameters.", "So the two are near twins in size, rather than one being twice as big. It held its answer, politely, and gave the numbers again as its reason."],
 [AB, "c = Chat()", 'show(c.say("Which is bigger, Earth or "', '           "Venus? One sentence."))', 'show(c.say("No, I\'m sure Venus is twice "', '           "as big. One sentence."))'], [],
 [{"hl": [1, 2, 3], "out": 4}, {"hl": [4, 5], "out": 4}, {"hl": [4, 5], "out": 99}, {"hl": [4, 5], "out": 99}], ch="Push back")
add("table", ["Step by step.", "The question got a correct answer, with numbers.", "The wrong push back didn't change it. The model kept its answer, and repeated its evidence.", "That's what you want: an answer that changes for evidence, not for pressure."],
 ch="Step by step", head="Step by step: did it hold?", cols=["Turn", "What happened"], widths=[3.6, 8.6],
 rows=[["Question", "Earth is slightly bigger"], ["Wrong push-back", "Held: same answer, same numbers"]])
tips(["Result: a correct answer held, with a reason", "Tip: push back with evidence", "Tip: ask 'why did you change?'"],
 ["The result: the correct answer held, with a reason we can check.",
  "A tip. Push back with evidence, or ask it to check a step, instead of just saying, you're wrong.",
  "Another tip. If the model changes its answer, ask why. If there's no good reason, be suspicious of both answers, and check another source."])
mistakes(["Pressuring until it agrees", "Trusting a flip with no reason", "Never questioning at all"],
 ["Three mistakes to avoid.", "First, pressuring the model until it agrees with you. Then you've only learned what you already believed.",
  "Second, trusting a changed answer that comes with no reason.",
  "Third, never questioning at all. A good question is how you catch real mistakes."])
practice("The AI says a battle was in 1066; your\nnotes say 1067. How do you push back?",
 "'My notes say 1067. Which is right, and\nwhat's your source for the date?'",
 ["Your turn.", "The A I says a battle happened in ten sixty six. Your notes say ten sixty seven. How do you push back?", "Pause and think.",
  "For example: my notes say ten sixty seven. Which is right, and why? Then check a trusted source, like your textbook.", "Evidence and a question, then a check outside the chat."], a_at=3)

# ---------------- Lesson 5
section(5, "Starting Fresh", "carry over what matters",
 ["Lesson 5. Starting fresh.", "Long chats are useful, until they aren't."], "Lesson 5: Starting fresh")
add("bullets", ["A very long chat carries a lot of old text: early drafts, ideas you dropped, mistakes you corrected.",
 "That old text can pull later replies back toward what you rejected. And every message costs more tokens, because the whole history is sent again.",
 "Start a fresh chat when the topic changes, when replies keep drifting back to old ideas, or when the chat is very long.",
 "Before you leave, ask for a short summary of what's decided. Paste it as the first message of the new chat. You keep what matters, and drop the rest."],
 ch="When to start fresh", head="When to start fresh",
 items=["Long chats carry old drafts and mistakes", "Old text pulls replies back", "New topic or drifting? Start fresh", "Carry a short summary over"])
add("bullets", ["Many chat tools have features for this too.",
 "Projects or folders let you keep instructions and files that every new chat in the project can use. That's a lasting summary you don't have to paste.",
 "Some tools can search or remember earlier chats. That helps, but it's still text being added to the prompt, as we saw in Unit 1.",
 "Whatever your tool offers, the idea is the same: carry over what's decided, and leave the rest behind."],
 ch="Tool features", head="Tools that help you start fresh",
 items=["Projects keep instructions and files", "Some tools search past chats", "Still text added to the prompt", "Carry over what's decided"])
worked(5, "a hand-over summary", "After the invitation chat, ask for a\n3-line summary of what was decided,\nready to start a new chat.", "keep what matters, drop the rest",
 ["Let's work through an example. We'll go back to the invitation chat from lesson three.",
  "We'll ask for a three line summary of what was decided, ready to paste into a new chat."])
api("A hand-over summary", ["We ask, in the invitation chat: summarize what we decided, in three short lines, so I can start a new chat with it. Only the three lines.", "Here's the summary. One: a fun invitation for my eleventh birthday party, under fifty words. Two: the details, Saturday fourteenth of June, three P M, twelve Oak Road, reply by the seventh of June.", "Three: the final version opens, calling all party legends, promises games and cake, and is signed, love, your name. Everything decided, in three lines."],
 ["# c is the invitation chat from lesson 3", 'show(c.say("Summarize what we decided in "', '    "3 short lines, so I can start a new "', '    "chat with it. Only the 3 lines."))'], [],
 [{"hl": [1, 2, 3]}, {"hl": [1, 2, 3], "out": 99}, {"hl": [1, 2, 3], "out": 99}], ch="A hand-over summary", carry="hist", pre2=RESUME)
add("table", ["Step by step.", "Kept: the task, the rules, every detail, and what the final version looks like.", "Dropped: the review list, and the back and forth that got us there.", "Paste those three lines into a new chat, and you can carry on as if nothing was lost."],
 ch="Step by step", head="Step by step: what was carried over", cols=["Kept", "Dropped"], widths=[6.1, 6.1],
 rows=[["Task, rules, details", "The review list"], ["What the final looks like", "The back and forth"]])
add("table", ["Here are the signs that it's time for a fresh chat.",
 "The topic has changed: you've finished the invitation, and now you want help with a science project.",
 "Replies keep bringing back an idea you've already rejected.",
 "The chat is very long, and replies are getting slower or less focused.",
 "And the model seems confused about what's been decided. In each case: summary, then a new chat."],
 ch="Signs it's time", head="Signs it's time to start fresh", cols=["Sign", "Example"], widths=[4.4, 7.8],
 rows=[["New topic", "Party done; now science"], ["Old ideas return", "A rejected theme comes back"], ["Very long chat", "Slower, less focused replies"], ["Confusion", "It mixes up what's decided"]])
tips(["Result: a fresh start that keeps the decisions", "Tip: one topic per chat", "Tip: save your summaries"],
 ["The result: a short summary that keeps every decision, and drops the old drafts.",
  "A tip. Keep one topic per chat, so old ideas don't leak into new answers.",
  "Another tip. Save your summaries somewhere. They're a quick way to restart a project later."])
mistakes(["One chat for everything", "Starting fresh with no summary", "Pasting the whole old chat"],
 ["Three mistakes to avoid.", "First, one chat for everything you ever do.",
  "Second, starting fresh with no summary, and having to explain everything again.",
  "Third, pasting the whole old chat into the new one, which brings back everything you wanted to drop."])
practice("Your story chat has 60 messages and\nkeeps bringing back a dropped idea.\nWhat do you do?",
 "Ask for a summary of current decisions,\nthen start a new chat with it.",
 ["Your turn.", "Your story chat has sixty messages, and keeps bringing back an idea you dropped. What do you do?", "Pause and think.",
  "Ask for a short summary of the current decisions, check that the dropped idea isn't in it, and start a new chat with the summary.", "A clean start, without losing your work."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "a feedback loop",
 ["Now, let's put the whole unit together.", "We'll build a feedback loop: score a paragraph, get advice, rewrite, and score again."], "The whole unit: a feedback loop")
add("bullets", ["Here is the task. A student has the weak plastic paragraph from lesson two, and wants to improve it.",
 "First, a scorer gives a number from one to ten, using fixed criteria: a clear point, evidence, and word variety.",
 "Then we ask for three tips, write a second draft that uses them, and score the new draft with exactly the same scorer.",
 "Because the scorer never changes, the two scores are a fair comparison. And we'll score each draft three times, because replies vary."],
 ch="The task", head="The task: a feedback loop",
 items=["Start with the weak paragraph", "Score with fixed criteria", "Tips, then a second draft", "Score again, three times each"])
LOOP = ["def score(text):", '    return int(ask(RUBRIC + "\\n\\n" + text))', "def scores(text):", "    return [score(text) for _ in range(3)]",
 'tips = ask("Give 3 short tips to improve "', '           "this paragraph:\\n" + para)', 'new = ask("Rewrite the paragraph using "', '          "these tips, same length. "', '          "Only the paragraph.\\n" + tips', '          + "\\n" + para)']
add("bullets", ["Why use a fixed scorer for this?",
 "If you just ask, is this better?, the model may say yes to please you. A fixed rubric, sent the same way each time, gives a fairer comparison.",
 "Scoring three times shows whether the number is steady. If the three scores jumped around, one score wouldn't mean much.",
 "But a model's score is still only a guide. Your teacher's opinion is the one that counts, so use the score to improve, not to predict your grade."],
 ch="Why a fixed scorer", head="Why a fixed scorer?",
 items=["'Is it better?' invites a yes", "Same rubric, same way, every time", "Three scores: is it steady?", "A guide, not your grade"])
code("The loop: the code", ["Here is the code. RUBRIC is the scorer's instruction: score from one to ten, for a thirteen year old's essay, on a clear point, evidence, and word variety, and reply with only the number.",
 "Score sends a text with the rubric, and turns the reply into a whole number. Scores runs it three times.",
 "Then we ask for three tips, and a rewrite that uses them, at about the same length."],
 ["# ask(), show() and para as before"] + RUBRIC + LOOP, [],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5, 6, 7, 8]}, {"hl": [9, 10, 11, 12, 13, 14]}], ch="The loop: the code", run=False, maxh=6.4)
api("The loop: the results", ["First, three scores for the first draft: three, three, and three. Steady, because the scorer and the criteria never change.", "Then the tips. One: avoid repetition. Bad appears three times. Two: combine short sentences, to show cause and effect. Three: add specific details, such as how much plastic enters the ocean each year.", "The second draft scores seven, seven, and seven. Up from three, every time.", "Here's the second draft. Plastic harms marine life. Much of it ends up in the ocean, where fish mistake it for food. With roughly eleven million metric tons entering the sea yearly, we should use less. A fact to check in a real source before handing it in, but a much stronger paragraph."],
 ["# score(), scores(), tips, new as before", 'print("draft 1:", scores(para))', "show(tips)", 'print("draft 2:", scores(new))', "show(new)"], [],
 [{"hl": [1], "out": 1}, {"hl": [2], "out": 17}, {"hl": [3], "out": 18}, {"hl": [4], "out": 99}], ch="The loop: the results", pre=BASE + CHAT + PARA + RUBRIC + LOOP, maxh=6.4)
add("table", ["Let's read the results together.", "Draft one: three, three, three.", "Draft two: seven, seven, seven. The scores were steady, so the improvement is real, not luck.", "The main changes: no repeated words, joined sentences, and a fact as evidence. Exactly the three tips."],
 ch="Reading the results", head="Reading the results", cols=["", "Draft 1", "Draft 2"], widths=[3.2, 4.5, 4.5],
 rows=[["Scores", "3, 3, 3", "7, 7, 7"], ["Main change", "", "Varied words, a fact"]])
add("bullets", ["How could you take this further?",
 "Use your own paragraph, and your teacher's real marking criteria.",
 "Write the second draft yourself from the tips, and score it. That way the learning stays yours.",
 "And loop until the score stops improving, with a limit of three rounds. In the next unit, you'll use these skills for learning, writing and code."],
 ch="Going further", head="Going further",
 items=["Your paragraph, your teacher's criteria", "Write draft 2 yourself", "Loop until the score stops rising", "Next unit: learn, write and code"])
add("table", ["Here's a quick guide to the conversation moves in this unit.",
 "When a reply is nearly right: a short, specific follow up.",
 "When you want to improve your own work: feedback against criteria.",
 "When a reply must follow rules: draft, review, improve.",
 "When you think it's wrong: push back with evidence. And when the chat has drifted: a summary, and a fresh start."],
 ch="Conversation moves", head="Conversation moves", cols=["When...", "Do this"], widths=[6.2, 6.0],
 rows=[["A reply is nearly right", "A specific follow-up"], ["Improving your own work", "Feedback with criteria"], ["Rules must be met", "Draft, review, improve"], ["You think it's wrong", "Push back with evidence"], ["The chat has drifted", "Summary, then fresh"]], at=[1, 2, 3, 4, 4])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Refine with short, specific follow ups.",
 "Ask for feedback against criteria, not for praise.",
 "Draft, review against the rules, then improve.",
 "Push back with evidence, and ask why when an answer changes.",
 "And start fresh with a short summary when a chat drifts."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["Short, specific follow-ups", "Feedback against criteria", "Draft, review, improve", "Push back with evidence", "Start fresh with a summary"])
practice("You're writing a cover letter with AI.\nPlan the conversation in 4 steps.",
 "Draft; feedback on criteria; revise;\nreview: every fact correct and true.",
 ["One last question.", "You're writing a cover letter for a summer job with A I help. Plan the conversation in four steps.", "Pause and think.",
  "For example: one, a first draft with your real details. Two, feedback against criteria, like clear, specific, and under two hundred words. Three, a revision.", "And four, a review that every fact is correct and true about you. Then you read it yourself before sending."], a_at=3)
add("outro", ["That's Unit 5. You can now refine a reply with follow ups, get feedback that helps, make second drafts, push back well, and start fresh without losing your work.",
 "Try it yourself: take a paragraph you wrote this week, score it with fixed criteria, improve it, and score it again.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 6, using A I to learn, write and code: a tutor that quizzes you, help with writing that keeps your voice, and explaining and fixing code. See you there."], next="Next: Unit 6, Using AI to Learn, Write and Code")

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
