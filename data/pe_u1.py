from pe_common import COURSE, UNITS, FOLDER, helpers, verify, load_api, capture, SETUP, ASK, SAY, BASE
META = dict(
 slug="pe_u1", course=COURSE, unit_no=1, unit=UNITS[0], units=UNITS,
 title="How ChatGPT-Style AI Tools Really Work: Prompts, Tokens, Memory | Prompt Engineering Unit 1",
 summary="Find out what really happens when you type a prompt into an AI chat tool, and why the same question can get a weak answer or a brilliant one. You see, with real replies from Claude, that a language model writes one small piece of text at a time, how text is split into tokens and why that matters, why the same prompt can give different replies, what a model does not know (today's news, your last chat, what it was never told), and how a system prompt works like the settings of a chat tool. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with a small prompt tester that compares two prompts on the same task. Every program shown was run against the real API, and the replies on screen are real replies.",
 prev="AI Projects for Beginners, Unit 8: Your Own AI App, Start to Finish", next="Prompt Engineering and Using AI Tools, Unit 2: The Parts of a Good Prompt",
 tags="prompt engineering, prompt engineering for beginners, how AI chatbots work, how ChatGPT works, Claude AI, tokens explained, large language model explained, system prompt, AI tools tutorial, write better prompts, Sigma AI Academy",
 hashtags="#AI #PromptEngineering #AITools",
 thumb=("PROMPT ENGINEERING  ·  UNIT 1", "HOW AI", "CHATS", "what happens to your prompt"),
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
api("Two prompts, one task", ["Here's the same job, asked two ways. First: explain gravity. The reply is four hundred forty one words long. It's probably accurate, but who is it for, and where would you even start reading?", "Now: explain gravity to a ten year old, in two sentences, using a football. Here's the reply. When you kick a football high into the air, it always comes back down, because the Earth pulls everything toward it, like an invisible magnet.", "Two sentences, at the right level, with the football in them. Same model, same topic. The only thing that changed was the prompt.",
 "In this video, you'll find out what actually happens to your words inside an AI chat tool, and why knowing that makes every prompt you write better."],
 [AB, 'a = ask("Explain gravity.")', 'print(len(a.split()), "words")',
  'show(ask("Explain gravity to a 10-year-old "', '         "in 2 sentences, using a football."))'], [],
 [{"hl": [1, 2], "out": 1}, {"hl": [3, 4], "out": 99}, {"hl": [3, 4], "out": 99}, {}], ch="Two prompts, one task")
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Prompt Engineering and Using AI Tools, Unit 1: how AI chat tools work.",
 "First, you'll see what a language model really does when it writes a reply.",
 "Then you'll learn how your text is split into small pieces called tokens.",
 "Next, you'll find out why the same prompt can give a different reply each time.",
 "Then you'll learn what a model does not know, and cannot remember.",
 "And finally, you'll meet the system prompt, which works like the settings of a chat tool.",
 "After each lesson, we work through an example together, step by step. Every program in this video was run against the real model, so every reply you see is a real reply."],
 ch="Introduction", course=COURSE, unit="Unit 1: How AI Chat Tools Work",
 topics=["1  One piece at a time", "2  Tokens", "3  Different every time", "4  What a model doesn't know", "5  The system prompt"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "One Piece at a Time", "what a language model does",
 ["Lesson 1. One piece at a time.", "Before you can write great prompts, it helps to know what the thing on the other side actually does."], "Lesson 1: One piece at a time")
add("bullets", ["An AI chat tool is built around a large language model. That's a program trained on a huge amount of text, so that it becomes very good at one job: continuing text.",
 "Given some text, it picks a likely next piece. Then it adds that piece to the text, and picks the next one, and the next, until the reply is finished.",
 "That sounds simple, but to continue text well, the model had to learn a lot: grammar, facts, how arguments work, how code works, and how people explain things.",
 "The important part for us is this. Everything the model writes is shaped by the text it was given. And the biggest part of that text, the part you control, is your prompt."],
 ch="What a language model does", head="What a language model does",
 items=["Trained on a huge amount of text", "Writes one small piece at a time", "Learned facts, grammar, reasoning", "Your prompt shapes every piece"])
add("flow", ["Here is what happens when you press send in a chat tool.",
 "First, your message is added to the conversation so far, along with any hidden instructions from the app.",
 "Then all of that text is split into tokens, the small pieces the model reads.",
 "The model then picks a next token, adds it, and repeats, many times a second.",
 "And the tokens are turned back into text, and shown to you as the reply. That's why you often see a reply appear word by word.",
 "So a chat tool doesn't look up an answer in a database. It writes a new answer, piece by piece, every time."],
 ch="Pressing send", head="What happens when you press send",
 boxes=["Your message\n+ the chat so far", "Split into\ntokens", "Pick the next\ntoken, repeat", "Text appears\nas the reply"],
 steps=[1, 2, 3, 4], at=[1, 2, 3, 4, 5], note="A new answer is written every time")
add("bullets", ["To try prompts with real replies, we'll use a few lines of Python. You don't need to be a programmer to follow along: every program is short, and we read each line together.",
 "Anthropic is the company that makes the Claude models. Its Python library sends a prompt to a model, and returns the reply.",
 "The library reads your secret key from a setting called A N T H R O P I C underscore A P I underscore K E Y. Never type a key into your code, and never share it.",
 "If you'd rather not write code at all, every prompt in this course also works when you paste it into a chat tool. The code just lets us show the real reply, and repeat a test exactly."],
 ch="Our tool", head="How we'll try prompts",
 items=["A few short lines of Python", "Anthropic's library sends the prompt", "The key stays in a setting, never in code", "Every prompt also works in a chat tool"])
code("The ask function", ["Here is the setup we'll use in every unit. We import the library, create a client, and name the model: Claude Opus five point five.",
 "The ask function sends one message. It takes your text, and an optional system prompt, which we'll meet in lesson five.",
 "The reply comes back in blocks. We keep only the text blocks, and join them into one string.",
 "And show prints a reply wrapped to a narrow width, so that it fits on screen."],
 BASE, [], [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5, 6, 7, 8]}, {"hl": [9, 10]}, {"hl": [11, 12, 13]}], ch="The ask function", run=False, maxh=6.0)
worked(1, "a continuation", "Give the model the start of a sentence\nand ask it to continue with one word.\nThen with a longer start.", "the text so far shapes the next piece",
 ["Let's work through an example. We'll give the model the start of a sentence, and ask it for just the next word.",
  "Then we'll give it a longer start, and see how the extra words change what comes next."])
api("The next word", ["The rule says: reply with one word only. Then we ask it to continue: I opened the. The model says: door. With nothing else to go on, that's the most likely next word.", "Now a longer start: it was raining, so I opened the. This time, the model says: umbrella.", "The extra words, it was raining, changed what was most likely to come next. That's what happens in every reply. Each new piece depends on all the text before it, and that includes your prompt."],
 [AB, 'rule = "Reply with one word only. "', 'print(ask(rule + "Continue: I opened the"))', 'print(ask(rule + "Continue: It was raining, "', '          "so I opened the"))'], [],
 [{"hl": [1, 2], "out": 1}, {"hl": [3, 4], "out": 2}, {"hl": [3, 4], "out": 2}], ch="The next word")
add("table", ["Step by step.", "With just, I opened the, the likely next word was door.", "With the reason, it was raining, the next word became umbrella.", "Same model, same rule. The context made the difference."],
 ch="Step by step", head="Step by step: more text, better guesses", cols=["Start of the sentence", "Next word"], widths=[7.6, 4.6],
 rows=[["I opened the", "door"], ["It was raining, so I opened the", "umbrella"]])
tips(["Result: context changes the next word", "Tip: put the important facts in the prompt", "Tip: the model can't read your mind"],
 ["The result: the words before decide the words after. More useful context means better guesses.",
  "A tip. Put the important facts in the prompt. The model can only use what it is given, plus what it learned in training.",
  "Another tip. Remember that the model can't read your mind. Anything you assume, but don't write, is missing for it."])
mistakes(["Thinking it looks up a stored answer", "Short prompts for complex jobs", "Believing it 'knows' your situation"],
 ["Three mistakes to avoid.", "First, thinking the tool looks up a stored answer. It writes a new one every time.",
  "Second, using a five word prompt for a job that needs a paragraph of explanation.",
  "Third, believing the model knows your situation: your class, your teacher, your project. It doesn't, until you tell it."])
practice("Which prompt gives the model more to\nwork with: 'Write a poem' or 'Write a\n4-line poem about my dog, who hates baths'?",
 "The second: it sets the topic, the length\nand a detail to build the poem around.",
 ["Your turn.", "Which prompt gives the model more to work with? Write a poem. Or: write a four line poem about my dog, who hates baths.", "Pause and think.",
  "The second one. It sets the topic, the length, and a funny detail to build the whole poem around.", "Every detail you add is one less thing the model has to guess."], a_at=3)

# ---------------- Lesson 2
section(2, "Tokens", "the pieces a model reads",
 ["Lesson 2. Tokens.", "A model doesn't read letters or whole words. It reads tokens."], "Lesson 2: Tokens")
add("bullets", ["A token is a small piece of text. Common words are often one token each. Longer or rarer words are split into several pieces.",
 "Spaces and punctuation are part of tokens too, and so are numbers, which are often split into short groups of digits.",
 "Why should a prompt writer care? Because tools count everything in tokens. The limit on how much text a model can read at once is measured in tokens, and so is the price of using a model through its A P I.",
 "And because a model sees pieces, not letters, jobs like counting the letters in a word can be surprisingly hard for it."],
 ch="What is a token?", head="What is a token?",
 items=["A small piece of text", "Common words: often one token", "Limits and prices are in tokens", "Letter-level jobs can be hard"])
add("table", ["Here are a few rough rules of thumb for English text.",
 "One token is about four characters, or about three quarters of a word.",
 "So a hundred tokens is about seventy five words.",
 "A page of a book is roughly five hundred tokens.",
 "And other languages, and code, often need more tokens for the same meaning. These are rough numbers, and every model family counts a little differently."],
 ch="Rules of thumb", head="Tokens: rules of thumb", cols=["Text", "About"], widths=[7.0, 5.2],
 rows=[["1 token", "4 characters"], ["100 tokens", "75 words"], ["1 page of a book", "500 tokens"], ["Other languages, code", "Often more"]])
add("bullets", ["Tokens also set the size of a model's context window. That's the most text it can read at once: your prompt, any files you attach, the whole conversation so far, and the reply it writes.",
 "Modern context windows are very large, often hundreds of thousands of tokens. That's several long books. So for most everyday chats, you won't hit the limit.",
 "But a bigger prompt isn't always a better prompt. When the important instruction is buried in pages of extra text, it's easier for it to get less attention.",
 "So a good habit is to give the model what it needs, and to put your main request where it's easy to find, often at the very end, after any long documents."],
 ch="The context window", head="The context window",
 items=["The most text a model reads at once", "Often hundreds of thousands of tokens", "Bigger isn't always better", "Long documents first, request last"])
worked(2, "counting tokens", "Ask the API how many tokens a few\nshort texts use, without generating\nany reply.", "count_tokens",
 ["Let's work through an example. The A P I can count the tokens in a message without writing any reply.",
  "We'll count a few short texts, and compare."])
api("Counting tokens", ["The tokens function asks the A P I to count the tokens in a message. It returns the number of input tokens, and no reply is written at all.", "Here are the counts. Hi uses eleven tokens. And, hi there, how are you, uses seventeen.", "The long word, antidisestablishmentarianism, uses nineteen. That's one word, split into many pieces.", "And ten digits use twelve. But why would Hi use eleven tokens? Because every message comes with a small fixed overhead, the wrapping that marks who is speaking. Take that away, and Hi is about one token."],
 ["# client and MODEL as before", "def tokens(text):", "    r = client.messages.count_tokens(", "        model=MODEL, messages=[{",
  '            "role": "user", "content": text}])', "    return r.input_tokens", "for t in [\"Hi\", \"Hi there, how are you?\",",
  '          "antidisestablishmentarianism",', '          "1234567890"]:', "    print(tokens(t), t)"], [],
 [{"hl": [1, 2, 3, 4, 5]}, {"hl": [6, 7, 8, 9], "out": 99}, {"hl": [9], "out": 99}, {"hl": [9], "out": 99}], ch="Counting tokens", pre=SETUP)
add("table", ["Step by step.", "Hi there, how are you, is five short words: about seven tokens once you take away the overhead.", "The one long word costs about nine, more than the whole friendly sentence.", "And the ten digits cost just a couple. Rare, long words are expensive, and common words are cheap."],
 ch="Step by step", head="Step by step: token counts", cols=["Text", "Tokens"], widths=[8.6, 3.6],
 rows=[["Hi", "11"], ["Hi there, how are you?", "17"], ["antidisestablishmentarianism", "19"], ["1234567890", "12"]], at=[0, 1, 2, 3])
tips(["Result: counts include a small overhead", "Tip: long chats use more tokens", "Tip: paste only what's needed"],
 ["The result: every message has a small fixed overhead, and a rare, long word can cost more tokens than a whole short sentence.",
  "A tip. Every message in a chat is sent again with each new reply, so a very long chat uses more and more tokens, and can reach the limit.",
  "Another tip. Paste only the part of a document that matters for your question. It's cheaper, and the model focuses better."])
mistakes(["Pasting whole books 'just in case'", "Asking a model to count letters", "Ignoring the length limit"],
 ["Three mistakes to avoid.", "First, pasting a whole book just in case. Give the part that matters.",
  "Second, trusting a model to count letters in a word. It sees tokens, not letters, so check that kind of answer yourself.",
  "Third, ignoring the length limit. When a chat gets very long, start a new one with a short summary of what matters."])
practice("Roughly how many tokens is a 300-word\nEnglish essay?",
 "About 400 tokens (300 words ÷ 0.75).",
 ["Your turn.", "Roughly how many tokens is a three hundred word English essay?", "Pause and think.",
  "About four hundred tokens. A token is about three quarters of a word, so three hundred divided by three quarters is four hundred.", "Rough numbers like this are all you need to plan a prompt."], a_at=3)

# ---------------- Lesson 3
section(3, "Different Every Time", "why replies vary",
 ["Lesson 3. Different every time.", "Ask the same question twice, and you may get two different answers. That isn't a bug."], "Lesson 3: Different every time")
add("bullets", ["When the model picks the next token, it doesn't always take the single most likely one. It chooses among likely tokens, with some randomness.",
 "That randomness is what makes replies feel natural and varied, instead of the same robotic sentence every time.",
 "So asking again is a real tool. If a reply misses the point, you can simply try again, and get a fresh attempt.",
 "But it also means one good reply doesn't prove a prompt is good. A careful prompt writer tries a prompt several times before trusting it."],
 ch="Why replies vary", head="Why replies vary",
 items=["The next token is chosen with some randomness", "Varied, natural replies", "Asking again gives a fresh attempt", "Test a prompt more than once"])
add("compare", ["So when is variety good, and when is it a problem?",
 "Variety is great for creative jobs: names, story ideas, titles, ways to start an essay. Each new try gives you more options.",
 "It's a problem when you need one right answer: a fact, a calculation, a label. There, you want the same answer every time.",
 "For those jobs, a clear and specific prompt is what makes the answer steady. You'll learn how in the next units."],
 ch="Good or bad?", head="Is variety good or bad?",
 left=("Good for", ["Names and titles", "Story ideas", "Brainstorming"]), right=("A problem for", ["Facts", "Calculations", "Labels and yes/no"]), at=[1, 2, 3])
add("bullets", ["How can you use variety on purpose? Here are three good habits.",
 "When you want ideas, ask for several at once, and ask for them to be different from each other. You can even say how: one funny, one serious, one surprising.",
 "When you want one reliable answer, make the prompt so clear that there's only one sensible reply. We'll practice that in the next units.",
 "And when a reply surprises you, try the same prompt again before you change it. That tells you whether the problem was bad luck, or the prompt."],
 ch="Using variety", head="Using variety on purpose",
 items=["Ideas: ask for several, all different", "Say how they should differ", "One answer: make the prompt clear", "Surprised? Try again before changing"])
worked(3, "same prompt, three times", "Ask for a pet goldfish name three\ntimes with the same prompt. Then ask\nonce for five names in a list.", "variety as a feature",
 ["Let's work through an example. We'll ask for a name for a pet goldfish, three times, with exactly the same prompt.",
  "Then we'll use the variety on purpose, and ask for five ideas at once."])
api("Three tries", ["The prompt: suggest a name for a pet goldfish. Reply with the name only. We send it three times, in a loop.", "Here are the results. Bubbles. Bubbles. And Bubbles. The same name, three times!", "So replies don't always vary. When one answer is much more likely than all the others, a model will often give it every time. Variety shows up when many answers are equally good, and, as you'll see next, when you ask for it."],
 [AB, 'p = ("Suggest a name for a pet goldfish. "', '     "Reply with the name only.")', "for i in range(3):", "    print(ask(p))"], [],
 [{"hl": [1, 2]}, {"hl": [3, 4], "out": 99}, {"hl": [3, 4], "out": 99}], ch="Three tries")
api("Five at once", ["Now we ask once, for five different names, one per line, with names only.", "Here they are: Bubbles, Finnegan, Goldie, Nemo, and Sunny.", "Five different ideas from one prompt, and Bubbles is still the first. If you want choices, ask for choices."],
 [AB, 'show(ask("Suggest five different names "', '          "for a pet goldfish, one per line, "', '          "names only."))'], [],
 [{"hl": [1, 2, 3]}, {"hl": [1, 2, 3], "out": 99}, {"hl": [1, 2, 3], "out": 99}], ch="Five at once")
add("table", ["Step by step.", "Asking the same thing three times gave the same name, three times.", "Asking once for five different names gave five.", "So the way to get variety is to ask for it, in one prompt, where the model can make sure every idea is different."],
 ch="Step by step", head="Step by step: variety on purpose", cols=["Prompt", "What came back"], widths=[5.4, 6.8],
 rows=[["Same prompt, 3 tries", "Bubbles, 3 times"], ["5 names in one prompt", "5 different names"]])
tips(["Result: ask for options when you want choice", "Tip: try a prompt 3 times before trusting it", "Tip: regenerate a weak reply"],
 ["The result: when you want choices, ask for several options in one prompt. You get variety you can compare side by side.",
  "A tip. Before you trust a prompt for something important, try it at least three times.",
  "Another tip. If a reply is weak, regenerating it is a perfectly good first move. If it's still weak, improve the prompt."])
mistakes(["Judging a prompt by one reply", "Asking again forever instead of fixing it", "Expecting identical wording"],
 ["Three mistakes to avoid.", "First, judging a prompt by one lucky, or unlucky, reply.",
  "Second, pressing regenerate over and over, instead of fixing what the prompt leaves unclear.",
  "Third, expecting the exact same words each time. Ask for the same meaning and format, not the same sentence."])
practice("You need ten ideas for a school club\nname. Better: ask ten times, or once?",
 "Once, for ten different ideas in a list:\nyou can compare them, with no repeats.",
 ["Your turn.", "You need ten ideas for a school club name. Is it better to ask ten times, or once?", "Pause and think.",
  "Once, asking for ten different ideas in a list.", "The model can make sure they're all different, and you can compare them side by side."], a_at=3)

# ---------------- Lesson 4
section(4, "What a Model Doesn't Know", "training, memory and the present",
 ["Lesson 4. What a model doesn't know.", "A model knows a lot, but there are three important gaps."], "Lesson 4: What a model doesn't know")
add("bullets", ["The first gap is time. A model learned from text up to a certain date, called its training cutoff. It doesn't know what happened after that, unless the tool gives it a search or tells it.",
 "The second gap is memory. Each request starts fresh. The model only sees the text that is sent with this request. A chat tool feels like it remembers because it sends the whole conversation again every time.",
 "The third gap is you. The model doesn't know your name, your school, your files, or your plans, unless they are in the prompt.",
 "Some chat tools add features on top, like web search, saved memories or uploaded files. But underneath, they all work by putting more text into the prompt."],
 ch="Three gaps", head="Three gaps in what a model knows",
 items=["Time: nothing after its training cutoff", "Memory: each request starts fresh", "You: only what's in the prompt", "Tool features add text to the prompt"])
add("bullets", ["Many chat tools add features to fill these gaps. It helps to know what each one really does.",
 "Web search finds pages, and puts the text it found into the prompt. The answer is only as good as the pages it found, so look at the sources it shows.",
 "Saved memory stores short notes about you, and adds them to future chats. You can usually read and delete them in the settings.",
 "And uploaded files are read, and their text is added to the prompt. In every case, it's more text in the prompt. The model itself hasn't changed."],
 ch="Tool features", head="What chat-tool features really do",
 items=["Web search: found text added to the prompt", "Check the sources it shows", "Saved memory: notes added to new chats", "Files: their text is added too"])
worked(4, "two separate requests", "Tell the model a name in one request.\nAsk for the name in a second request.\nThen send both messages together.", "memory lives in the messages",
 ["Let's work through an example. In one request, we'll tell the model our name.",
  "In a second, separate request, we'll ask what our name is. Then we'll send the conversation together, the way a chat tool does."])
api("Two separate requests", ["First request: hi, my name is Sam. The model replies: hi Sam, nice to meet you! What can I help you with today?", "Then a second, separate request: what is my name? The reply: I don't know your name. You haven't mentioned it in our conversation.", "For the model, the second request was a brand new conversation. The first one was gone. Nothing was remembered between them."],
 [AB, 'show(ask("Hi! My name is Sam."))', 'show(ask("What is my name?"))'], [],
 [{"hl": [1], "out": 2}, {"hl": [2], "out": 7}, {"hl": [2], "out": 7}], ch="Two separate requests")
api("One conversation", ["Now we send the conversation the way a chat tool does: our first message, the model's reply, hi Sam, and then our question, all in one list.", "The reply: your name is Sam!", "The model didn't remember anything. It read the name in the messages we sent. That's how memory works in every chat tool."],
 ["# client, MODEL and show() as before", "chat = [", '  {"role": "user",', '   "content": "Hi! My name is Sam."},',
  '  {"role": "assistant",', '   "content": "Hi Sam!"},', '  {"role": "user",', '   "content": "What is my name?"}]',
  "r = client.messages.create(model=MODEL,", "    max_tokens=1000, messages=chat)",
  'show("".join(b.text for b in r.content', '              if b.type == "text"))'], [],
 [{"hl": [1, 2, 3, 4, 5, 6, 7]}, {"hl": [8, 9, 10, 11], "out": 99}, {"hl": [8, 9, 10, 11], "out": 99}], ch="One conversation", maxh=6.2)
add("table", ["Step by step.", "When we sent only the question, the model had no way to know.", "When we sent the whole conversation, it found the name in the text.", "A model's memory is just text that gets sent again."],
 ch="Step by step", head="Step by step: where memory lives", cols=["What was sent", "Knew the name?"], widths=[8.0, 4.2],
 rows=[["Only 'What is my name?'", "No"], ["The whole conversation", "Yes: Sam"]])
tips(["Result: memory is the text that gets sent", "Tip: restate key facts in a new chat", "Tip: give dates and news yourself"],
 ["The result: a model's memory is simply the text that gets sent with the request.",
  "A tip. When you start a new chat, restate the key facts: who you are, what you're working on, and what you've decided so far.",
  "Another tip. For anything recent, like today's date, a new rule, or current news, give it to the model yourself, or use a tool with search, and check the source."])
mistakes(["Assuming it remembers last week's chat", "Trusting recent facts without a source", "Mixing many topics in one huge chat"],
 ["Three mistakes to avoid.", "First, assuming the model remembers last week's chat, when you are in a brand new one.",
  "Second, trusting recent facts without a source. The model may not know, and may still sound sure.",
  "Third, mixing many topics in one huge chat. Old, unrelated text can pull later answers off course. Start fresh when the topic changes."])
practice("You start a new chat for help with\nyour science project. What should your\nfirst message include?",
 "The topic, your grade, the deadline,\nwhat's done so far and what you need now.",
 ["Your turn.", "You start a new chat to get help with your science project. What should your first message include?", "Pause and think.",
  "The topic, your grade level, the deadline, what you've done so far, and exactly what you need help with now.", "Then the model starts with the same picture you have."], a_at=3)

# ---------------- Lesson 5
section(5, "The System Prompt", "the settings behind a chat tool",
 ["Lesson 5. The system prompt.", "Every chat tool has instructions that you usually never see."], "Lesson 5: The system prompt")
add("bullets", ["A system prompt is a set of instructions that sits before the conversation. It tells the model what role to play, and how to behave, for the whole chat.",
 "Apps use it to set things like: you are a friendly tutor, answer briefly, and never give away the answer to a homework question.",
 "Many chat tools let you write your own, under names like custom instructions, a project's instructions, or a custom assistant. It's the same idea.",
 "A good system prompt saves you from repeating yourself. Write your preferences once, and every reply follows them."],
 ch="What is a system prompt?", head="What is a system prompt?",
 items=["Instructions before the conversation", "Sets the role and the rules", "'Custom instructions' in chat tools", "Write preferences once"])
add("table", ["Here is what usually goes in a system prompt, and what goes in your message.",
 "The role: who the model should be, such as a patient tutor or a careful editor.",
 "The audience: who the replies are for.",
 "The style: the length, the tone, and the format of replies.",
 "And the task itself, this question, this text, goes in your message, because it changes every time."],
 ch="System or message?", head="System prompt or message?", cols=["Part", "Where", "Example"], widths=[2.8, 2.8, 6.6],
 rows=[["Role", "System", "A patient science tutor"], ["Audience", "System", "Students aged 12 to 14"], ["Style", "System", "Two short sentences, plain text"], ["Task", "Message", "Why is the sky blue?"]])
add("bullets", ["Here's how to write your own custom instructions, if your tool has them.",
 "Start with who you are: your age or school year, and what you're learning. That sets the level of every reply.",
 "Then how you like answers: short or detailed, with examples or without, in plain text or with headings.",
 "And keep it short. A few clear sentences work better than a long list of rules. You can always change them later, if replies aren't quite right."],
 ch="Your own settings", head="Writing your custom instructions",
 items=["Who you are: age, school year, subjects", "How you like answers", "Short and clear", "Adjust when replies aren't right"])
worked(5, "one question, two settings", "Ask why the sky is blue with no system\nprompt, then with a tutor system prompt\nfor 12-year-olds.", "same question, different settings",
 ["Let's work through an example. We'll ask the same question twice: why is the sky blue?",
  "Once with no system prompt, and once with a system prompt for a patient tutor."])
api("No system prompt", ["With no system prompt, the reply is two hundred ninety words long.", "Here's its first paragraph: Rayleigh scattering, and how sunlight interacts with the gases in Earth's atmosphere, with bold text for a chat screen. It's correct, but heavy going for a younger student."],
 [AB, 'a = ask("Why is the sky blue?")', 'print(len(a.split()), "words")', "show(a.split(\"\\n\")[0])"], [],
 [{"hl": [1, 2], "out": 1}, {"hl": [3], "out": 99}], ch="No system prompt")
api("A tutor system prompt", ["Now the tutor system prompt: a patient science tutor for students aged twelve to fourteen. Answer in two short sentences, in plain text, with one everyday example.", "Here's the reply. Sunlight contains all colors, and the tiny gas molecules in the air scatter the short blue waves much more than red or yellow, so blue reaches your eyes from every direction.", "Then the everyday example: a red shirt splashed with water. Two sentences, plain text, and no bold. They're long sentences, though. If we wanted them shorter, we'd add a number of words. Still, one system prompt changed the length, the level and the style."],
 [AB, 'TUTOR = ("You are a patient science tutor "', '  "for students aged 12 to 14. Answer in "', '  "two short sentences, in plain text, "', '  "with one everyday example.")',
  'show(ask("Why is the sky blue?", TUTOR))'], [],
 [{"hl": [1, 2, 3, 4]}, {"hl": [5], "out": 99}, {"hl": [5], "out": 99}], ch="A tutor system prompt")
add("table", ["Step by step.", "Without settings, we got a long, technical answer.", "With the tutor prompt, two sentences.", "In plain text, with an everyday picture, made for a twelve year old."],
 ch="Step by step", head="Step by step: the effect of a system prompt", cols=["", "No system prompt", "Tutor prompt"], widths=[3.0, 4.6, 4.6],
 rows=[["Length", "290 words", "2 sentences"], ["Style", "Bold, technical", "Plain, everyday example"]])
tips(["Result: same model, very different replies", "Tip: set your custom instructions once", "Tip: role + audience + style"],
 ["The result: the same model, with the same question, gave very different replies. Only the instructions changed.",
  "A tip. If your chat tool has custom instructions, fill them in once: your level, your interests, and how long you like replies to be.",
  "Another tip. A strong system prompt usually has three parts: a role, an audience, and a style."])
mistakes(["Putting the task in custom instructions", "A role with no audience or style", "Conflicting system and message"],
 ["Three mistakes to avoid.", "First, putting a one-off task in your custom instructions, where it then affects every future chat.",
  "Second, giving only a role, like, you are an expert, with no audience and no style. Expert at what, for whom?",
  "Third, a message that contradicts the system prompt. If the system says two sentences, and your message asks for an essay, the result is hard to predict."])
practice("Write a one-sentence system prompt for\na tool that helps you practice Spanish.",
 "'You are a friendly Spanish tutor for a\nbeginner: reply in simple Spanish, then\nin English, and correct one mistake.'",
 ["Your turn.", "Write a one sentence system prompt for a tool that helps you practice Spanish.", "Pause and think.",
  "For example: you are a friendly Spanish tutor for a beginner. Reply in simple Spanish, then give the English, and gently correct one mistake each time.", "It has a role, an audience, and a style."], a_at=3)

# ---------------- Whole unit
section("", "The Whole Unit", "a prompt tester",
 ["Now, let's put the whole unit together.", "We'll build a small prompt tester that runs two prompts on the same task, and compares the replies."], "The whole unit: a prompt tester")
add("bullets", ["Here's the idea. When you're not sure which prompt is better, don't guess. Run both, and look at the results side by side.",
 "Our tester takes a list of prompts. For each one, it gets a reply, counts the words, and prints the first part of the reply.",
 "We'll test a real task: getting help to start a history essay about the printing press.",
 "One prompt is vague. The other uses what we learned: the audience, the length, and what we actually need."],
 ch="The task", head="The task: a prompt tester",
 items=["Don't guess which prompt is better", "Run both and compare", "Task: start a history essay", "Vague vs. specific"])
code("The tester: the code", ["Here is the tester. The prompts list holds two prompts for the same task.",
 "The first one is vague: help me with my essay about the printing press.",
 "The second one says who we are, what we need, and the form of the answer: I'm fourteen, give me three possible opening sentences, each under twenty five words.",
 "For each prompt, we get a reply, and print the number of words, followed by the first two hundred characters of the reply."],
 [AB, "prompts = [", ' "Help me with my essay about the "', ' "printing press.",', ' "I am 14 and writing a history essay "',
  ' "about the printing press. Give me 3 "', ' "possible opening sentences, each "', ' "under 25 words, numbered."]',
  "for p in prompts:", "    a = ask(p)", '    print(len(a.split()), "words:")', "    show(a[:200])", '    print("-" * 44)'], [],
 [{"hl": [1]}, {"hl": [2, 3]}, {"hl": [4, 5, 6, 7]}, {"hl": [8, 9, 10, 11, 12]}], ch="The tester: the code", run=False, maxh=6.2)
api("The tester: the results", ["Here are the results. The vague prompt got a reply of two hundred thirty one words. And look at how it starts: it asks us questions. What's the assignment? Where are you in the process?", "That's actually sensible. Without more context, the model couldn't really help, so it asked. But it means another round of messages before we get anything useful.", "The specific prompt got sixty words: three numbered opening sentences. The first one: around fourteen forty, a German goldsmith named Johannes Gutenberg built a machine that would change how the world shared ideas forever.", "That's exactly what we asked for, ready to use. We only print the first two hundred characters of each reply here, but the word counts tell the story."],
 ["# ask(), show(), prompts as before", "for p in prompts:", "    a = ask(p)", '    print(len(a.split()), "words:")', "    show(a[:200])", '    print("-" * 44)'], [],
 [{"hl": [1, 2, 3, 4], "out": 8}, {"hl": [1, 2, 3, 4], "out": 8}, {"hl": [1, 2, 3, 4], "out": 99}, {"hl": [1, 2, 3, 4], "out": 99}],
 ch="The tester: the results", pre=BASE + ["prompts = [", ' "Help me with my essay about the "', ' "printing press.",', ' "I am 14 and writing a history essay "',
  ' "about the printing press. Give me 3 "', ' "possible opening sentences, each "', ' "under 25 words, numbered."]'], maxh=6.2)
add("table", ["Let's read the results together.", "The vague prompt: two hundred thirty one words, mostly questions back to us.", "The specific prompt: sixty words, and every one of them useful.", "The model was the same. Our prompt did the work."],
 ch="Reading the results", head="Reading the results", cols=["", "Vague", "Specific"], widths=[3.2, 4.5, 4.5],
 rows=[["Words", "231", "60"], ["Useful right away?", "No: it asked questions", "Yes: 3 openings"]])
add("bullets", ["How could you take this further?",
 "Add a third prompt, and see if you can beat the second one.",
 "Run each prompt three times, because, as we saw in lesson three, one reply proves very little.",
 "And add a system prompt to the tester, so you can compare settings as well as messages. In the next unit, you'll learn exactly which parts make a prompt strong."],
 ch="Going further", head="Going further",
 items=["Add a third prompt", "Run each prompt 3 times", "Compare system prompts too", "Next unit: the parts of a good prompt"])
add("bullets", ["Let's collect the whole unit in five lines.",
 "A model writes a reply one small piece at a time, shaped by the text you give it.",
 "It reads tokens, which set the limits and the price.",
 "Replies vary, so test a prompt more than once, and ask for options when you want choice.",
 "It knows nothing after its cutoff, nothing from other chats, and nothing about you that isn't in the prompt.",
 "And a system prompt sets the role, the audience and the style for a whole chat."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["One piece at a time, shaped by your text", "Tokens set limits and price", "Replies vary: test more than once", "It only knows what's in the prompt", "System prompt: role, audience, style"])
practice("A friend says: 'The AI gave a bad\nanswer, so AI is useless for this.'\nWhat would you suggest?",
 "Add context and a clear format, try\nseveral times, and compare the replies.",
 ["One last question.", "A friend says: the A I gave me a bad answer, so A I is useless for this job. What would you suggest?", "Pause and think.",
  "Add the missing context, ask for a clear format and length, and try a few times.", "Then compare the replies. Often the prompt, not the model, was the problem."], a_at=3)
add("outro", ["That's Unit 1. You now know what really happens to your prompt: the model reads tokens, writes a new reply piece by piece, varies a little each time, and only knows what it's given.",
 "Try it yourself: take a question you asked an A I tool this week, write a better version with the audience, the length and the format, and compare the two replies.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 2, the parts of a good prompt: the role, the task, the context, the format and the limits, and a simple checklist that turns any vague request into a strong one. See you there."], next="Next: Unit 2, The Parts of a Good Prompt")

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
