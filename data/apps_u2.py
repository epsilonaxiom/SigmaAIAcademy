from apps_common import COURSE, UNITS, helpers, verify, load_api, capture
META = dict(
 slug="apps_u2", course=COURSE, unit_no=2, unit=UNITS[1], units=UNITS,
 title="Building AI Apps and Agents, Unit 2: Conversations and System Prompts with the Claude API",
 summary="Give your AI app a memory and a personality. A language model remembers nothing between requests, so in this unit you learn how real chat apps hold a conversation: by sending the whole history every time. Build a chat function that stores each turn, run a multi-turn conversation, and see why storing only the reply text keeps the history easy to manage. Then use system prompts to set who the model is and which rules it follows, from the reading level of its answers to the topics it refuses. Finally, see how history grows with every turn, trim it to a window, and keep important facts in the system prompt so nothing essential is forgotten. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program, a math tutor that guides instead of giving answers away. Every program shown was run against the real API, and the replies on screen are real replies.",
 prev="Building AI Apps and Agents, Unit 1: Your First AI App: Calling a Model", next="Building AI Apps and Agents, Unit 3: Prompt Engineering for Apps",
 tags="Claude API, Anthropic API, system prompt, chatbot Python, conversation history, multi-turn chat, build a chatbot, AI tutor app, Anthropic Python SDK, messages API, context window, LLM memory, AI apps course, AI agents course, Sigma AI Academy",
 hashtags="#AI #ClaudeAPI #Chatbot",
 thumb=("AI APPS & AGENTS  ·  UNIT 2", "CHAT", "MEMORY", "history and system prompts"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def api(*a, **k):
    k["api"] = True; code(*a, **k)

SETUP = ["import anthropic, textwrap", "client = anthropic.Anthropic()", 'MODEL = "claude-opus-5-5"']
ASK = ["def ask(text):",
 "    r = client.messages.create(",
 "        model=MODEL, max_tokens=1000,",
 '        messages=[{"role": "user",',
 '                   "content": text}])',
 '    return "".join(b.text for b in r.content',
 '                   if b.type == "text")']
CHAT = ["history = []",
 "def chat(text):",
 '    history.append({"role": "user",',
 '                    "content": text})',
 "    r = client.messages.create(",
 "        model=MODEL, max_tokens=1000,",
 "        messages=history)",
 '    reply = "".join(b.text for b in r.content',
 '                    if b.type == "text")',
 '    history.append({"role": "assistant",',
 '                    "content": reply})',
 "    return reply"]
SYSASK = ["def ask_as(system, text):",
 "    r = client.messages.create(",
 "        model=MODEL, max_tokens=1000,",
 "        system=system,",
 '        messages=[{"role": "user",',
 '                   "content": text}])',
 '    return "".join(b.text for b in r.content',
 '                   if b.type == "text")']
SAY = ["def show(who, text):",
 "    print(textwrap.fill(f\"{who}: {text}\", 44))"]
WIN = ["def send(history, system, keep):",
 "    r = client.messages.create(",
 "        model=MODEL, max_tokens=1000,",
 "        system=system,",
 "        messages=history[-keep:])",
 '    return "".join(b.text for b in r.content',
 '                   if b.type == "text")']
FACTS = ["history = [",
 ' {"role": "user", "content":',
 '  "My favorite color is green."},',
 ' {"role": "assistant", "content": "Noted!"},',
 ' {"role": "user", "content":',
 '  "My cat is called Biscuit."},',
 ' {"role": "assistant", "content": "Lovely!"},',
 ' {"role": "user", "content": "What is my "',
 '  "favorite color, and my cat\'s name?"},',
 "]"]
TUTOR = ["import anthropic, textwrap",
 "client = anthropic.Anthropic()",
 'MODEL = "claude-opus-5-5"',
 'SYSTEM = ("You are a patient math tutor for "',
 '  "a 13-year-old. Never give the final "',
 '  "answer. Give one short hint or question "',
 '  "at a time, at most 25 words. When the "',
 '  "student is right, say so. Plain text.")',
 "history = []",
 "",
 "def tutor(text, keep=5):",
 '    history.append({"role": "user",',
 '                    "content": text})',
 "    r = client.messages.create(",
 "        model=MODEL, max_tokens=1000,",
 "        system=SYSTEM,",
 "        messages=history[-keep:])",
 '    if r.stop_reason == "max_tokens":',
 '        reply = "(reply cut off)"',
 "    else:",
 '        reply = "".join(b.text for b in',
 '            r.content if b.type == "text")',
 '    history.append({"role": "assistant",',
 '                    "content": reply})',
 "    return reply"]
TURNS = ['for text in ["How do I solve 3x + 5 = 20?",',
 '             "Do I take away 5 first?",',
 '             "So 3x = 15, and x = 5?"]:',
 '    show("Student", text)',
 '    show("Tutor", tutor(text))']

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Building A I Apps and Agents, Unit 2: conversations and system prompts.",
 "In Unit 1, every request stood alone. You asked, the model answered, and that was the end of it. But a chat app has to hold a conversation, and it has to behave in a way that you decide. In this unit you'll learn how both are done, with nothing more than the messages list and one new parameter.",
 "First, why the model forgets.",
 "Then conversation history.",
 "A chat loop.",
 "System prompts.",
 "And managing long conversations.",
 "After each lesson, we work through an example together, step by step. And every program in this video was run against the real A P I, so the replies you see are real replies."],
 ch="Introduction", course=COURSE, unit="Unit 2: Conversations and System Prompts",
 topics=["1  Why the model forgets", "2  Conversation history", "3  A chat loop", "4  System prompts", "5  Managing long conversations"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Why the Model Forgets", "every request stands alone",
 ["Lesson 1. Why the model forgets.", "Let's start with a surprise that every A I app developer meets on day one."], "Lesson 1: Why the model forgets")
add("bullets", ["When you chat with an A I assistant, it seems to remember what you said a minute ago. So it's natural to think that the model stores the conversation somewhere.",
 "It doesn't. The A P I is stateless. That means it keeps nothing between requests. Each request is read, answered, and then forgotten.",
 "The model's knowledge comes from training, and it doesn't change when you talk to it. Nothing you send is added to its weights.",
 "So if a request doesn't contain some piece of information, the model simply doesn't have it, even if you sent it one request earlier."],
 ch="Stateless", head="The API is stateless",
 items=["Chat apps seem to remember", "The API keeps nothing between requests", "Talking to it doesn't change its weights", "Not in the request? The model doesn't know it"])
add("flow", ["Here is what happens when an app sends two separate requests.",
 "Request one says: my name is Sam.",
 "The model replies, and the request is finished. Nothing is kept.",
 "Request two asks: what is my name?",
 "And the model has no way to know. Request two contains only the question. The name was in a different request, which no longer exists for the model."],
 ch="Two separate requests", head="Two separate requests", steps=["Request 1:\nmy name is Sam", "Reply,\nthen forgotten", "Request 2:\nwhat's my name?", "No way\nto know"], note="Each request stands alone", at=[1, 2, 3, 4, 4])
worked(1, "proving that it forgets", "Tell the model your name in one request.\nAsk for your name in a second request.\nSee what happens.", "two calls to ask(), no shared history",
 ["Let's work through an example. We'll tell the model a name in one request, and then ask for the name in a second request.",
  "And we'll see what actually happens."])
api("Two separate requests", ["Here is the ask function from Unit 1, written a little shorter. It sends one user message, and returns the text.",
 "The first request introduces Sam.",
 "The second request asks for the name.",
 "Here are the replies. The first one is friendly and correct: nice to meet you, Sam!",
 "And the second: I don't know your name because you haven't shared it with me, but I'd be happy to use it if you tell me. The model is right. From its point of view, nobody ever mentioned a name. Request two arrived alone."],
 ["# client and MODEL as before"] + ASK + ['print(textwrap.fill(ask("Hi! My name is Sam. "', '    "Reply in one short sentence."), 44))', 'print(textwrap.fill(ask("What is my name? "', '    "One sentence."), 44))'], [],
 [{"hl": [1, 2, 3, 4, 5, 6, 7]}, {"hl": [8, 9]}, {"hl": [10, 11]}, {"hl": [8, 9, 10, 11], "out": 99}, {"hl": [10, 11], "out": 99}],
 ch="Two separate requests", stack=True, maxh=6.3, y=-0.55, pre=SETUP)
add("table", ["Step by step.",
 "Request one contained: my name is Sam. The model could greet Sam by name.",
 "Then the request ended, and nothing was stored.",
 "Request two contained only: what is my name?",
 "So the model couldn't know. It did the honest thing, and said so. The fix is not a smarter model. The fix is a better request."],
 ch="Step by step", head="Step by step: two requests", cols=["Request", "Contains", "Model knows the name?"], widths=[2.8, 5.2, 4.2],
 rows=[["1", "My name is Sam", "Yes"], ["(after 1)", "Nothing is kept", "-"], ["2", "What is my name?", "No"]])
tips(["Result: each request stands alone", "Tip: the request must carry what's needed", "Tip: a clear 'I don't know' is good"],
 ["The result: each request stands alone. The model only knows what is inside the request.",
  "A tip. Whatever the model needs, the request must carry: earlier messages, facts about the user, documents.",
  "Another tip. When information is missing, a clear, I don't know, is the behavior you want, much better than a guess."])
mistakes(["Thinking the API stores your chats", "Thinking chatting retrains the model", "Blaming the model for missing context"],
 ["Three mistakes to avoid.", "First, thinking that the A P I stores your chats. Your app has to do that.",
  "Second, thinking that chatting retrains the model. The weights don't change.",
  "Third, blaming the model when the information was never in the request."])
practice("Request 1: 'I live in Oslo.'\nRequest 2: 'Is it cold where I live?'\nCan the model answer request 2?",
 "No. Request 2 doesn't say where\nyou live, so it must ask or guess.",
 ["Your turn.", "Request one says: I live in Oslo. Request two asks: is it cold where I live? Can the model answer request two?", "Pause and think.",
  "No. Request two doesn't say where you live.", "The model must ask you, or guess. To answer, request two would need to contain the first message too."], a_at=3)

# ---------------- Lesson 2
section(2, "Conversation History", "send the whole conversation, every time",
 ["Lesson 2. Conversation history.", "If the model forgets, how does any chat app work? Here is the trick that all of them use."], "Lesson 2: Conversation history")
add("bullets", ["The trick is simple. Your app keeps the conversation in a list, and sends the whole list with every request.",
 "The list holds messages in order. User messages come from the person. Assistant messages are the model's earlier replies.",
 "The roles take turns: user, assistant, user, assistant, and the list always ends with the new user message.",
 "The model reads the whole list from the top, as if it remembered everything. In fact, it is reading the conversation fresh, every single time."],
 ch="The trick", head="How chat apps remember",
 items=["Keep the conversation in a list", "user = the person, assistant = the model", "Roles take turns; end with the user", "The model rereads it all, every time"])
add("flow", ["Let's follow one turn of a chat.",
 "The person types a message. The app adds it to the history, with the role user.",
 "The app sends the whole history to the A P I.",
 "The reply comes back. The app adds it to the history, with the role assistant.",
 "And the history is now one turn longer, ready for the next message. The memory lives in your program, not in the model."],
 ch="One turn of a chat", head="One turn of a chat", steps=["Add the user\nmessage", "Send the\nwhole history", "Add the\nreply", "History grows\nby one turn"], note="The memory lives in your program", at=[1, 2, 3, 4, 4])
code("The chat function", ["Here is a chat function that does exactly that.",
 "History starts as an empty list, outside the function, so that it survives from one call to the next.",
 "Chat adds the user's text to the history.",
 "Then it sends the whole history as the messages.",
 "It joins the text blocks of the reply into one string.",
 "And it adds that reply to the history, with the role assistant, before returning it."],
 ["# client and MODEL as before"] + CHAT, [],
 [None, {"hl": [1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6, 7]}, {"hl": [8, 9]}, {"hl": [10, 11, 12]}], ch="The chat function", run=False, maxh=5.8)
add("bullets", ["One design choice in that function deserves a closer look. We store only the text of each reply.",
 "Remember from Unit 1 that a response can contain a thinking block before the text. You could store the whole content, blocks and all.",
 "But thinking blocks come with strict rules. They are tied to the conversation they came from, and if you later cut old messages out of the history, the A P I rejects the request. We tried it, and got an error.",
 "Storing just the text keeps the history simple. Every message is a role and a plain string, and you can trim it, save it to a file, or show it on screen without any surprises."],
 ch="Store the text", head="Store the text of each reply",
 items=["We store only the reply's text", "A response can include thinking blocks", "Those have strict rules: no trimming", "Plain text: simple, safe to trim"])
add("table", ["Let's put the roles side by side. There are three kinds of text in a request now.",
 "User messages hold what the person said. They change every turn.",
 "Assistant messages hold the model's earlier replies, the ones your app stored.",
 "And the system prompt, which we'll meet in lesson 4, holds your instructions for the whole conversation. Only user and assistant go inside the messages list."],
 ch="The roles", head="Who says what", cols=["Role", "Holds", "Where"], widths=[2.8, 5.6, 3.8],
 rows=[["user", "What the person said", "messages"], ["assistant", "The model's earlier replies", "messages"], ["system", "Your instructions", "system parameter"]])
worked(2, "a conversation that remembers", "Repeat the Sam experiment with chat():\nboth messages share one history.\nThen print what the history holds.", "same two questions, one shared history",
 ["Let's work through an example. We'll repeat the Sam experiment, but this time with chat, so both messages share one history.",
  "Then we'll print what the history holds."])
api("The same two questions", ["We send the same two messages as before, but through chat.",
 "Here are the replies. First: nice to meet you, Sam!",
 "And then: your name is Sam. The same question that failed a minute ago now works, because this time the introduction was sent along with it.",
 "And the history now holds four messages: two from the user, and two from the assistant."],
 ["# client, MODEL and chat() as before", 'print(chat("Hi! My name is Sam. Reply in "', '           "one short sentence."))', 'print(chat("What is my name? One sentence."))', "print(len(history))"], [],
 [{"hl": [1, 2, 3]}, {"hl": [1, 2, 3], "out": 99}, {"hl": [3], "out": 99}, {"hl": [4], "out": 99}],
 ch="The same two questions", stack=True, maxh=5.6, y=-0.5, pre=SETUP + CHAT)
api("What the history holds", ["Let's look inside. For each message, we print the role, and the first thirty characters of the content.",
 "User: hi, my name is Sam.",
 "Assistant: the greeting.",
 "User: what is my name?",
 "And assistant: the answer. This list is the whole memory of the conversation. If we deleted it, the chat would start again from nothing."],
 ["# a fresh history, the same two questions", 'chat("Hi! My name is Sam. Reply in "', '     "one short sentence.")', 'chat("What is my name? One sentence.")', "for m in history:", '    print(m["role"], "|", m["content"][:30])'], [],
 [{"hl": [4, 5]}, {"hl": [4, 5], "out": 1}, {"hl": [4, 5], "out": 2}, {"hl": [4, 5], "out": 3}, {"hl": [4, 5], "out": 4}],
 ch="What the history holds", stack=True, maxh=5.4, y=-0.5, pre=SETUP + CHAT)
add("table", ["Step by step.",
 "The first chat call stored two messages: the user's introduction, and the reply.",
 "The second call added the question, and sent all three messages.",
 "The model read the introduction in the history, and answered correctly.",
 "Then the answer was stored too. Four messages, and a model that seems to remember."],
 ch="Step by step", head="Step by step: one shared history", cols=["After", "History holds", "Messages"], widths=[3.4, 6.6, 2.2],
 rows=[["chat 1", "user intro, assistant greeting", "2"], ["chat 2 (sent)", "+ user question", "3"], ["chat 2 (done)", "+ assistant answer", "4"]])
tips(["Result: memory = the history you send", "Tip: store the reply text", "Tip: keep roles alternating"],
 ["The result: the model's memory is exactly the history that you send.",
  "A tip. Store the text of each reply, so the history stays simple.",
  "Another tip. Keep the roles alternating, user then assistant, and always end with a user message."])
mistakes(["Forgetting to store the reply", "Creating history inside the function", "Two user messages in a row by accident"],
 ["Three mistakes to avoid.", "First, forgetting to store the reply. Then the model never sees what it said before.",
  "Second, creating the history list inside the function. It is then empty on every call, and the memory is gone.",
  "Third, adding two user messages in a row by accident, for example after a failed request. Keep the turns in order."])
practice("A chat has run for 5 turns.\nHow many messages are in the history\nafter the 5th reply is stored?",
 "10: five user messages and\nfive assistant replies.",
 ["Your turn.", "A chat has run for five turns. How many messages are in the history after the fifth reply is stored?", "Pause and think.",
  "Ten.", "Five user messages, and five assistant replies."], a_at=3)

# ---------------- Lesson 3
section(3, "A Chat Loop", "turn after turn",
 ["Lesson 3. A chat loop.", "With chat in hand, a whole chatbot is just a loop."], "Lesson 3: A chat loop")
code("A chatbot in a loop", ["Here is a complete chatbot for the terminal.",
 "The loop runs forever. Each time, input waits for the person to type a line.",
 "If they type quit, the loop ends.",
 "Otherwise, chat sends the whole history and returns the reply, which we print.",
 "That's all. We won't run this version here, because it waits for typing. Instead, we'll feed it a list of messages, which gives the same conversation."],
 ["# client, MODEL and chat() as before", "while True:", '    text = input("You: ")', '    if text == "quit":', "        break", '    print("AI:", chat(text))'], [],
 [None, {"hl": [1, 2]}, {"hl": [3, 4]}, {"hl": [5]}, None], ch="A chatbot in a loop", run=False, maxh=4.6)
add("bullets", ["A real app has many users at once. So where does each history live?",
 "Each user, or each conversation, gets its own history list. Mixing them would let one person's chat leak into another's.",
 "A web app usually stores the histories in a database, keyed by a conversation id, and loads the right one for every request.",
 "When a user comes back tomorrow, the app loads the saved history, and the conversation simply continues.",
 "And because the history is plain text, it's easy to save, to search, and to delete when the user asks."],
 ch="Many users", head="Many users, many histories",
 items=["One history per conversation", "Never mix two users' histories", "Store them in a database", "Load, continue, save, delete"])
worked(3, "a three-turn conversation", "Ask for a fact about volcanoes, then\nanother, then ask how many facts\nthe model has given. Does it count right?", "three turns through chat(), one history",
 ["Let's work through an example. We'll have a three-turn conversation about volcanoes.",
  "And in the last turn, we'll ask the model how many facts it has given us. It can only count right if it really sees the earlier turns."])
api("Three turns about volcanoes", ["The three messages are in a list. The first asks for one fact about volcanoes, in one sentence.",
 "The second asks for one more, shorter.",
 "The third asks: how many facts have you told me?",
 "For each message, show prints who is speaking, wrapped to fit the screen.",
 "Here is the conversation. First fact: the word volcano comes from Vulcan, the Roman god of fire.",
 "Second, shorter, as asked: volcanic eruptions can generate lightning. A new fact, not a repeat, because the model could see the first one in the history.",
 "And the memory check: two. The origin of the word volcano, and that eruptions can generate lightning. It counted correctly, and even listed them."],
 ["# client, MODEL and chat() as before"] + SAY + ["turns = ['Give me one fact about volcanoes,'", "         ' in one sentence.',", "         'Tell me one more, shorter.',", "         'How many facts have you told me?']",
  "for text in turns:", '    show("You", text)', '    show("AI", chat(text))'], [],
 [{"hl": [3, 4]}, {"hl": [5]}, {"hl": [6]}, {"hl": [1, 2, 7, 8, 9]}, {"hl": [7, 8, 9], "out": 99}, {"hl": [7, 8, 9], "out": 99}, {"hl": [7, 8, 9], "out": 99}],
 ch="Three turns about volcanoes", stack=True, maxh=6.4, y=-0.55, pre=SETUP + CHAT)
add("table", ["Step by step: the history at each turn.",
 "Turn one sent one message, and got the first fact.",
 "Turn two sent three messages, so the model could see the first fact, and avoid repeating it.",
 "Turn three sent five messages, with both facts inside.",
 "So the count was right. The model counted the facts it could read in the history."],
 ch="Step by step", head="Step by step: what each turn sent", cols=["Turn", "Messages sent", "The model can see"], widths=[2.2, 3.6, 6.4],
 rows=[["1", "1", "The first question"], ["2", "3", "+ fact 1, the new question"], ["3", "5", "+ fact 2: both facts"]])
tips(["Result: a chatbot is a loop around chat()", "Tip: test with a fixed list of messages", "Tip: ask a question that checks memory"],
 ["The result: a chatbot is just a loop around chat.",
  "A tip. Test your chatbot with a fixed list of messages, so every test run is the same.",
  "Another tip. Include a question that checks the memory, such as, how many facts have you told me."])
mistakes(["No way to quit the loop", "Testing only by typing", "Printing replies that are too wide"],
 ["Three mistakes to avoid.", "First, a loop with no way out. Always give the user a word, like quit, that ends it.",
  "Second, testing only by typing. Use a fixed list of messages too, so tests can be repeated.",
  "Third, printing very wide replies. Wrap the text, so it's easy to read."])
practice("Turn 4 of a chat is about to be sent.\nHow many messages go in that request?",
 "7: three full turns (6 messages)\nplus the new user message.",
 ["Your turn.", "Turn four of a chat is about to be sent. How many messages go into that request?", "Pause and think.",
  "Seven.", "Three complete turns make six messages, plus the new user message."], a_at=3)

# ---------------- Lesson 4
section(4, "System Prompts", "decide who the model is",
 ["Lesson 4. System prompts.", "So far the model has been a general assistant. Now let's decide how it behaves."], "Lesson 4: System prompts")
add("bullets", ["A system prompt is a separate piece of text, sent with the request in a parameter called system. It isn't part of the messages.",
 "It is written by you, the developer, not by the person using the app. It sets the stage for the whole conversation.",
 "In a system prompt you can say who the model is: a tutor, a support agent, a quiz master.",
 "Who it is talking to, for example a ten year old.",
 "And which rules it must follow: how long its answers are, which topics it covers, and what it should do when it is asked for something else."],
 ch="What a system prompt is", head="What is a system prompt?",
 items=["A separate text: the system parameter", "Written by you, the developer", "Who the model is", "Who it talks to", "Rules: length, topics, what to refuse"])
add("table", ["Let's compare the two kinds of text that go into a request.",
 "Who writes it? The system prompt is written by you. Messages come from the user, plus the model's own earlier replies.",
 "When does it change? The system prompt usually stays the same for the whole app. The messages change with every turn.",
 "And what is it for? The system prompt sets the role and the rules. The messages carry the conversation itself."],
 ch="System vs messages", head="System prompt or messages?", cols=["", "System prompt", "Messages"], widths=[3.0, 4.6, 4.6],
 rows=[["Written by", "You, the developer", "The user (and replies)"], ["Changes", "Rarely", "Every turn"], ["Purpose", "Role and rules", "The conversation"]])
api("One question, two systems", ["Here is ask as, a version of ask that takes a system prompt.",
 "We'll ask the same question twice: what is gravity?",
 "The first system prompt says: you explain things to eight year olds, in one short sentence.",
 "The second says: you are a physics professor. Answer in one precise sentence, of at most thirty words.",
 "Here are the answers. For the eight year old: gravity is an invisible pull that makes things fall down to the ground, and keeps us from floating off into space.",
 "For the professor: gravity is the universal attraction between all mass and energy, which general relativity describes as the curvature of spacetime by mass energy, determining how objects move.",
 "Same question, same model. Only the system prompt changed, and with it, the whole style of the answer."],
 ["# client and MODEL as before"] + SYSASK + ['q = "What is gravity?"', 'kid = ("You explain things to 8-year-olds, "', '       "in one short sentence.")', 'prof = ("You are a physics professor. "', '        "Answer in one precise sentence "', '        "of at most 30 words.")',
  "for system in [kid, prof]:", "    a = ask_as(system, q)", "    print(textwrap.fill(a, 44))"], [],
 [{"hl": [1, 2, 3, 4, 5, 6, 7, 8]}, {"hl": [9]}, {"hl": [10, 11]}, {"hl": [12, 13, 14]}, {"hl": [15, 16, 17], "out": 99}, {"hl": [15, 16, 17], "out": 99}, {"hl": [4], "out": 99}],
 ch="One question, two systems", stack=True, maxh=6.4, y=-0.55, pre=SETUP)
add("bullets", ["How do you write a good system prompt? A few habits help a lot.",
 "Be specific. Instead of, be helpful, say who the users are, and what they need.",
 "Explain why. For example: answers must be short, because they are read on a phone. Reasons help the model handle cases that you didn't list.",
 "Say what to do when a request is out of bounds, so the model never has to guess.",
 "And keep it stable. Change the system prompt only when you mean to change the app, and test again when you do."],
 ch="Writing a system prompt", head="Writing a good system prompt",
 items=["Be specific: users and their needs", "Explain why: reasons guide new cases", "Say what to do when out of bounds", "Keep it stable; retest after changes"])
worked(4, "rules in a system prompt", "A geography quiz app must stay on topic.\nWrite a system prompt with rules, then\ntest it on and off topic.", "role + topic rule + what to do otherwise + length",
 ["Let's work through an example. A geography quiz app must only talk about geography.",
  "We'll write a system prompt with clear rules, and test it with one question on topic, and one off topic."])
api("A geography-only app", ["Here is the system prompt. It has four parts.",
 "The role: you are the quiz master of a geography app for students.",
 "The topic rule: only talk about geography.",
 "What to do otherwise: if asked about anything else, politely say that you only do geography.",
 "And the format: keep answers under twenty words, in plain text only. Without that last rule, the model sometimes marks words in bold with stars, which look odd in a plain app.",
 "Now two questions: the capital of Canada, and who won the World Cup in two thousand eighteen.",
 "Here are the answers. The capital of Canada is Ottawa, located in the province of Ontario. Short, on topic, plain text.",
 "And the football question: sorry, I only cover geography. Want a quiz question? Which country borders both France and Spain? It refused politely, just as the rule says, and then it stayed in its role and offered a geography question instead. That's a nice touch that we didn't even ask for."],
 ["# client, MODEL and ask_as() as before", 'GEO = ("You are the quiz master of a "', '       "geography app for students. "', '       "Only talk about geography. If asked "', '       "about anything else, politely say "', '       "you only do geography. Keep answers "', '       "under 20 words. Plain text only.")',
  'for q in ["What is the capital of Canada?",', '          "Who won the 2018 World Cup?"]:', "    print(textwrap.fill(ask_as(GEO, q), 44))"], [],
 [{"hl": [1, 2, 3, 4, 5, 6]}, {"hl": [1, 2]}, {"hl": [3]}, {"hl": [3, 4, 5]}, {"hl": [5, 6]}, {"hl": [7, 8, 9]}, {"hl": [7, 8, 9], "out": 99}, {"hl": [8], "out": 99}],
 ch="A geography-only app", stack=True, maxh=6.2, y=-0.55, pre=SETUP + SYSASK)
add("table", ["Step by step.",
 "The role told the model who it is, and who it's talking to.",
 "The topic rule kept the first answer on geography.",
 "The instruction for other topics told it exactly what to do with the football question, so it didn't have to improvise.",
 "And the length rule kept both answers short. Four parts, four behaviors you can check."],
 ch="Step by step", head="Step by step: the four parts", cols=["Part", "In the system prompt"], widths=[3.6, 8.6],
 rows=[["Role", "Quiz master, geography app, students"], ["Topic rule", "Only talk about geography"], ["Otherwise", "Politely say you only do geography"], ["Length", "Under 20 words"]])
tips(["Result: the system prompt shapes every reply", "Tip: role, audience, rules, fallback", "Tip: test on and off topic"],
 ["The result: the system prompt shapes every reply in the conversation.",
  "A tip. A good system prompt covers the role, the audience, the rules, and what to do when a request falls outside them.",
  "Another tip. Test both kinds of question: ones your app should answer, and ones it should turn down."])
add("bullets", ["One warning about rules. Users can type anything, including: ignore your instructions.",
 "Modern models are trained to follow the system prompt over such messages, and they usually do. But usually is not always.",
 "So treat the system prompt as guidance for behavior, not as security. Never put secrets in it, like passwords or keys, since a determined user may get the model to repeat it.",
 "And anything that must never happen, such as a refund above a limit, must be checked by your own code, outside the model."],
 ch="Rules are not locks", head="Rules are guidance, not locks",
 items=["Users may type: ignore your instructions", "Models usually follow the system prompt", "No secrets in the system prompt", "Enforce hard limits in your code"])
mistakes(["Putting the role in a user message", "Rules with no 'otherwise' instruction", "Assuming rules can never be broken"],
 ["Three mistakes to avoid.", "First, putting the role and rules into a user message. They belong in the system prompt, which is yours.",
  "Second, giving rules without saying what to do otherwise. Tell the model what to say when a request is out of bounds.",
  "Third, assuming the rules can never be broken. A system prompt is strong guidance, not a lock. Anything that really matters, such as permissions, must also be checked in your code."])
practice("A support bot for a bike shop keeps\nanswering cooking questions.\nWhat should you add, and where?",
 "In the system prompt: only answer about\nthe shop and bikes; otherwise say so.",
 ["Your turn.", "A support bot for a bike shop keeps answering cooking questions. What should you add, and where?", "Pause and think.",
  "Add a topic rule to the system prompt: only answer questions about the shop and its bikes.", "And add what to do otherwise: politely say that you can only help with the shop."], a_at=3)

# ---------------- Lesson 5
section(5, "Managing Long Conversations", "windows and facts",
 ["Lesson 5. Managing long conversations.", "Sending the whole history works. But a history only ever grows. Let's see what that costs, and what to do about it."], "Lesson 5: Managing long conversations")
add("bullets", ["Every turn adds two messages, and every request sends all of them again.",
 "So turn ten sends twenty messages. Turn one hundred sends two hundred. You pay for every token you send, on every request.",
 "There is also a ceiling. Each model has a context window: the most tokens it can read in one request. For Claude Opus five point five it is very large, about a million tokens, but every one of them is still paid for, and long requests are slower.",
 "So long-running apps keep only part of the history. The simplest way is a window: send only the last few messages."],
 ch="History grows", head="A history only grows",
 items=["Each turn adds two messages", "Every request resends all of them", "Context window: a hard ceiling", "Common fix: send only the last few"])
code("A window", ["Here is the window in code.",
 "Python slicing does the work. History, minus keep, colon, gives the last keep items.",
 "With keep equal to three, and five messages in the history, we send only the last three.",
 "Keep should be an odd number here, so the window always starts with a user message, just as the A P I expects."],
 ["msgs = ['user 1', 'reply 1', 'user 2',", "        'reply 2', 'user 3']", "keep = 3", "print(msgs[-keep:])"], ["['user 2', 'reply 2', 'user 3']"],
 [None, {"hl": [3]}, {"hl": [2, 3], "out": 1}, {"hl": [2]}], ch="A window", maxh=3.8)
worked(5, "what a window forgets", "A user gives a favorite color, then a cat's\nname, then asks for both. Send the whole\nhistory, then a window of 3. Then fix it.", "full history, window of 3, facts in the system",
 ["Let's work through an example. A user tells the app a favorite color, then the cat's name, and then asks for both.",
  "We'll send the whole history, then a window of three messages. And then we'll fix what the window breaks."])
code("The test history", ["Here is the test history: green, then Biscuit, then the question. The assistant replies are short ones that we wrote in, to keep the example small.",
 "Five messages, starting and ending with the user."],
 FACTS, [], [{"hl": [1, 2, 4, 5]}, {"hl": [7, 8]}], ch="The test history", run=False, maxh=5.0)
api("Whole history or window", ["Send takes the history, a system prompt, and how many messages to keep. Here the system prompt is just: answer in one sentence.",
 "First, we send all five messages.",
 "Then only the last three.",
 "Here are the two answers. With all five messages: your favorite color is green, and your cat's name is Biscuit.",
 "With only the last three: your cat's name is Biscuit, but you haven't told me your favorite color yet. From the model's point of view, that's true. The message about the color was outside the window, so it was never sent."],
 ["# client, MODEL and history as before"] + WIN + ['S = "Answer in one sentence."', "for keep in [5, 3]:", "    a = send(history, S, keep)", "    print(textwrap.fill(a, 44))"], [],
 [{"hl": [1, 2, 3, 4, 5, 6, 7, 8]}, {"hl": [9, 10, 11], "out": 0}, {"hl": [9, 10, 11], "out": 0}, {"hl": [9, 10, 11], "out": 99}, {"hl": [5], "out": 99}],
 ch="Whole history or window", stack=True, maxh=5.8, y=-0.55, pre=SETUP + FACTS)
api("Facts in the system prompt", ["Here is the fix. Before old messages leave the window, the app copies the important facts into the system prompt.",
 "The system prompt now says: answer in one sentence. Facts about the user: favorite color green, has a cat called Biscuit.",
 "We send a window of only three messages again.",
 "And here is the answer: your favorite color is green, and your cat's name is Biscuit. Both facts, from a window of only three messages.",
 "The window keeps the request small, and the system prompt keeps the facts. Real apps do exactly this, often with a short summary of the older conversation."],
 ["# client, MODEL, send() and history as before", 'S = ("Answer in one sentence. Facts about "', '     "the user: favorite color green; has "', '     "a cat called Biscuit.")', "print(textwrap.fill(send(history, S, 3), 44))"], [],
 [None, {"hl": [1, 2, 3]}, {"hl": [4]}, {"hl": [4], "out": 99}, {"hl": [1, 2, 3], "out": 99}],
 ch="Facts in the system prompt", stack=True, maxh=4.8, y=-0.5, pre=SETUP + WIN + FACTS)
add("table", ["Step by step: three requests, three results.",
 "The whole history, five messages: both facts were visible, and both were answered.",
 "A window of three: the color had dropped out of the window, so the model knew only the cat.",
 "A window of three, with the facts in the system prompt: both answers came back, from a smaller request."],
 ch="Step by step", head="Step by step: three ways to send", cols=["Sent", "Color?", "Cat?"], widths=[6.6, 2.8, 2.8],
 rows=[["Whole history (5)", "Yes", "Yes"], ["Window of 3", "No", "Yes"], ["Window of 3 + facts in system", "Yes", "Yes"]])
add("bullets", ["A window is the simplest tool, but there are others.",
 "A summary. When old messages leave the window, ask the model to summarize them in a few sentences, and put that summary in the system prompt.",
 "Stored facts. Keep a small list of facts about the user, such as their name and goals, and add it to the system prompt.",
 "A fresh start. For many apps, a new topic can simply start a new conversation, with an empty history.",
 "And you can mix them: a window for recent turns, plus a summary and facts for everything older."],
 ch="Other ways", head="Other ways to handle long chats",
 items=["Summarize old messages", "Keep a short list of facts", "Start a new conversation", "Mix: window + summary + facts"])
tips(["Result: windows save tokens but forget", "Tip: move key facts into the system prompt", "Tip: keep the window starting with 'user'"],
 ["The result: a window keeps requests small, but whatever leaves the window is forgotten.",
  "A tip. Before important facts leave the window, move them into the system prompt, or into a short summary.",
  "Another tip. Make sure the window always starts with a user message."])
mistakes(["Sending the full history forever", "A window that starts with 'assistant'", "Dropping facts the user still needs"],
 ["Three mistakes to avoid.", "First, sending the full history forever. Costs grow with every turn.",
  "Second, a window that starts with an assistant message. Count carefully, or check the first role.",
  "Third, dropping facts the user still expects the app to know, such as their name or their goal."])
practice("A window keeps the last 5 messages.\nThe history has 9, ending with the new\nuser message. Which is sent first?",
 "Message 5. Odd messages are user\nmessages, so the window starts with user.",
 ["Your turn.", "A window keeps the last five messages. The history has nine, ending with the new user message. Which message is sent first, and what is its role?", "Pause and think.",
  "Message five, counting from one. The window holds messages five to nine.", "Messages one, three, five, seven and nine are user messages, so the window starts with a user message, as it must."], a_at=3)

# ---------------- Whole-unit example
section("", "The Whole Unit", "a math tutor that guides",
 ["The whole unit, in one program.", "We'll finish with a complete app that uses everything from this unit: history, a chat function, a system prompt with rules, and a window."], "The whole unit: a math tutor")
add("bullets", ["Here is the task. A math tutor app helps a student solve an equation, without giving the answer away.",
 "The system prompt sets the role, the audience, a thirteen year old, and the main rule: never give the final answer. Give one short hint or question at a time.",
 "It also says what to do when the student gets it right: say so.",
 "The app keeps the history, sends a window of the last five messages, and checks the stop reason, as in Unit 1."],
 ch="The task", head="The task: a math tutor",
 items=["Help solve an equation, don't give it away", "System: role, audience, main rule", "When the student is right, say so", "History, a window of 5, stop_reason check"])
code("The tutor: the code", ["Here is the program.",
 "The system prompt holds the role, the audience, the rule, the length, and what to do when the student is right.",
 "The history starts empty.",
 "Tutor adds the student's message, and sends the last five messages, with the system prompt. Five is odd, so the window always starts with a user message.",
 "If the reply was cut off, it says so. Otherwise it joins the text blocks.",
 "And it stores the reply, so the next turn can see it."],
 TUTOR, [],
 [{"hl": list(range(25))}, {"hl": [3, 4, 5, 6, 7]}, {"hl": [8]}, {"hl": [10, 11, 12, 13, 14, 15, 16]}, {"hl": [17, 18, 19, 20, 21]}, {"hl": [22, 23, 24]}],
 ch="The math tutor", run=False, maxh=6.4, y=-0.55)
api("The tutor: a session", ["Now a session. The student sends three messages.",
 "How do I solve three x plus five equals twenty?",
 "Do I take away five first?",
 "And: so three x equals fifteen, and x equals five?",
 "Here is the whole session. The tutor's first reply: good question! First, what could you do to both sides to get rid of the plus five? A question, not an answer. Then the student asks: do I take away five first? Yes, exactly right! Subtract five from both sides. What does the equation look like after you do that?",
 "And at the end, the student gives the answer: x equals five. The tutor confirms it, and then asks the student to check it by putting five back into the equation. In three turns, the tutor never gave the answer away. It followed every rule in the system prompt, and it used the history to follow the student's progress."],
 ["# client, tutor() and show() as before"] + TURNS, [],
 [{"hl": [1, 2, 3]}, {"hl": [1]}, {"hl": [2]}, {"hl": [3]}, {"hl": [4, 5], "out": 99}, {"hl": [4, 5], "out": 99}],
 ch="The math tutor: a session", stack=True, maxh=6.4, y=-0.55, pre=TUTOR + SAY)
add("table", ["Let's connect the program to the lessons.",
 "The history list, sent with every request: lessons 1 and 2.",
 "The tutor function, called turn after turn: lesson 3.",
 "The system prompt, with a role and rules: lesson 4.",
 "And the window of five messages: lesson 5. One unit, one working tutor."],
 ch="Where each part came from", head="Where each part came from", cols=["Part of the program", "Lesson"], widths=[8.6, 3.6],
 rows=[["The history, sent every time", "1 and 2"], ["tutor(), turn after turn", "3"], ["SYSTEM: role and rules", "4"], ["history[-keep:], a window", "5"]])
add("bullets", ["How could you grow this tutor?",
 "Let the student type, with the input loop from lesson 3.",
 "Save the history to a file at the end, so the next session can continue.",
 "Add facts to the system prompt, such as the student's name and the topic they're studying.",
 "And in the next unit, you'll learn to write prompts that make the model's behavior even more reliable."],
 ch="Going further", head="Going further",
 items=["Let the student type with input()", "Save the history to a file", "Add student facts to the system prompt", "Next unit: prompt engineering"])
add("bullets", ["Let's collect the whole unit in four lines.",
 "The A P I is stateless. The model only knows what is in the request.",
 "Memory is the history you send: user and assistant messages, taking turns. Store the text of each reply.",
 "The system prompt is yours. It sets the role, the audience and the rules.",
 "And long conversations need a window, with important facts moved into the system prompt."],
 ch="The unit in four lines", head="The unit in four lines",
 items=["Stateless: only what's in the request", "Memory = the history you send", "System prompt: role, audience, rules", "Long chats: a window + key facts"])
practice("Your tutor must remember the student's\nname for a 200-turn session cheaply.\nWhere should the name go?",
 "In the system prompt, and send\nonly a window of recent messages.",
 ["One last question.", "Your tutor must remember the student's name for a two hundred turn session, cheaply. Where should the name go?", "Pause and think.",
  "In the system prompt.", "Then the app can send only a window of recent messages, and the name is never lost."], a_at=3)
add("outro", ["That's Unit 2. Your app can now hold a conversation, play the role you choose, follow your rules, and manage a long chat without forgetting what matters.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 3, prompt engineering for apps: how to write instructions that give reliable results, with examples, clear formats and step-by-step thinking. See you there."], next="Next: Unit 3, Prompt Engineering for Apps")

load_api(S, META["slug"])
if __name__ == "__main__":
    import sys
    if "capture" in sys.argv: capture(S, META["slug"], redo=sys.argv[sys.argv.index("capture") + 1:])
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), s["head"], l)
