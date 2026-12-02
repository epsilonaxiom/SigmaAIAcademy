from apps_common import COURSE, UNITS, helpers, verify, load_api, capture
META = dict(
 slug="apps_u1", course=COURSE, unit_no=1, unit=UNITS[0], units=UNITS,
 title="Building AI Apps and Agents, Unit 1: Your First AI App, Calling Claude from Python",
 summary="Start the Building AI Apps and Agents course here. An AI app is your own program that sends text to a large language model and uses the reply. In this unit you write your first one in Python with the Anthropic SDK and a real Claude model. Learn what happens on each request, set up the SDK and keep your API key out of your code, send your first message, and read the response: content blocks, thinking and text, the model name and the stop reason. See what max_tokens really limits, wrap everything in a reusable ask function, and handle the errors every real app meets. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program, a study helper. Every program shown was run against the real API, and the replies on screen are real replies.",
 prev="Large Language Models, Unit 8: A Complete Language Model Project", next="Building AI Apps and Agents, Unit 2: Conversations and System Prompts",
 tags="Claude API, Anthropic API, Anthropic Python SDK, build AI apps, AI app tutorial, call an LLM from Python, LLM API tutorial, API key environment variable, messages API, max_tokens, stop_reason, AI agents course, Python AI programming, generative AI apps, Sigma AI Academy",
 hashtags="#AI #ClaudeAPI #Python",
 thumb=("AI APPS & AGENTS  ·  UNIT 1", "FIRST", "AI APP", "call a model from code"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.4); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def api(*a, **k):
    k["api"] = True; code(*a, **k)

SETUP = ["import anthropic, textwrap", "client = anthropic.Anthropic()", 'MODEL = "claude-opus-5-5"']
FIRST = ["import anthropic, textwrap",
 "client = anthropic.Anthropic()",
 "response = client.messages.create(",
 '    model="claude-opus-5-5",',
 "    max_tokens=1000,",
 "    messages=[",
 '        {"role": "user",',
 '         "content": "Greet a new student "',
 '                    "in one short sentence."}',
 "    ],",
 ")",
 "for block in response.content:",
 '    if block.type == "text":',
 "        print(textwrap.fill(block.text, 44))"]
ASK = ["def ask(question, max_tokens=1000):",
 "    response = client.messages.create(",
 "        model=MODEL,",
 "        max_tokens=max_tokens,",
 '        messages=[{"role": "user",',
 '                   "content": question}],',
 "    )",
 "    parts = [b.text for b in response.content",
 '             if b.type == "text"]',
 '    return "".join(parts)']
SAFE = ["def safe_ask(question):",
 "    try:",
 "        return ask(question)",
 "    except anthropic.AuthenticationError:",
 '        return "Check your API key."',
 "    except anthropic.RateLimitError:",
 '        return "Too many requests. Wait."',
 "    except anthropic.APIConnectionError:",
 '        return "No connection to the API."',
 "    except anthropic.APIStatusError as e:",
 '        return f"API error {e.status_code}."']

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Building A I Apps and Agents, Unit 1: your first A I app.",
 "In the last course, you built a small language model yourself, and you saw how it predicts one token at a time. Large models work the same way, but they are far too big to train on a laptop. So in this course you'll use them the way real apps do: by calling a large model over the internet, from your own Python code. By the end of the course, you'll build agents: programs where the model decides which of your functions to call, step by step.",
 "We start today with what an A I app is.",
 "Then setting up: the S D K, and your A P I key.",
 "Your first request.",
 "Reading the response.",
 "And a reusable ask function, with error handling.",
 "After each lesson, we work through an example together, step by step. And every program in this video was run against the real A P I, so the replies you see are real replies."],
 ch="Introduction", course=COURSE, unit="Unit 1: Your First AI App",
 topics=["1  What an AI app is", "2  Setting up: the SDK and your API key", "3  Your first request", "4  Reading the response", "5  A reusable ask() function"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "What an AI App Is", "your code, a model, and a request",
 ["Lesson 1. What an A I app is.", "Before we write any code, let's get a clear picture of what actually happens when an app uses a large language model."], "Lesson 1: What an AI app is")
add("bullets", ["An A I app is an ordinary program that, at some point, sends text to a large language model, and does something useful with the reply.",
 "The model does not live inside your program. It runs on a provider's servers, on hardware far larger than any laptop.",
 "Your program reaches it through an A P I, an application programming interface. That is simply a fixed way for one program to send a request to another program, and get a response back.",
 "So your code stays in charge. It decides what to ask, when to ask, and what to do with the answer. The model only ever sees the text you send it."],
 ch="Your code and the model", head="What is an AI app?",
 items=["A normal program that sends text to a model", "The model runs on the provider's servers", "API: a fixed way to send a request", "Your code stays in charge"])
add("flow", ["Here is one request, from start to finish.",
 "Your program builds a request: which model to use, a limit on the length of the reply, and the messages.",
 "The request travels over the internet to the A P I, together with your key, which proves who is asking.",
 "On the server, the model reads the messages, and writes its reply one token at a time, exactly the loop you programmed in the last course.",
 "The response comes back to your program, which reads the text and uses it. Then the connection is done. The model keeps no memory of the request."],
 ch="One request, start to finish", head="One request, start to finish", steps=["Your code\nbuilds a request", "Sent to\nthe API", "The model\nwrites a reply", "Your code\nuses the reply"], note="Each request stands alone", at=[1, 2, 3, 4, 4])
add("bullets", ["Why would you build on someone else's model, instead of your own?",
 "Because training a large model takes enormous amounts of text, and thousands of processors running for weeks. Almost no app team does that.",
 "With an A P I, any program can use a strong model with a few lines of code. You pay a small amount for each piece of text, measured in tokens.",
 "And your skill moves somewhere new. Instead of training the model, you design what it is asked, you check what it gives back, and you connect it to the rest of your program. That is what this course teaches."],
 ch="Why use an API", head="Why build on a model through an API?",
 items=["Training a large model is very expensive", "An API gives you a strong model in a few lines", "You pay per token of text", "Your job: ask well, check, connect"])
add("table", ["In this course, we use Claude models from Anthropic, through the official Python library. Here are four words you'll need.",
 "The A P I is the service that receives requests and returns responses.",
 "The S D K, or software development kit, is a Python library that builds those requests for you, so you never write the raw web request by hand.",
 "The model is the specific language model that answers. Each model has a name, and in this course we'll mostly use Claude Opus five point five.",
 "And the A P I key is a secret string that identifies your account. Every request carries it, and every request is billed to it. So treat it like a password."],
 ch="Four words to know", head="Four words to know", cols=["Word", "Meaning"], widths=[3.4, 8.8],
 rows=[["API", "The service that answers requests"], ["SDK", "A library that builds the requests"], ["Model", "The language model that replies"], ["API key", "Your secret: who is asking, who pays"]])
add("table", ["Which model should an app use? Model families come in sizes, and the choice is a trade off.",
 "The largest models, such as Claude Opus, are the strongest. They handle hard reasoning, long documents and careful writing best.",
 "Middle sized models, such as Claude Sonnet, are fast and strong, a good choice for most everyday work.",
 "The smallest models, such as Claude Haiku, are the fastest and cheapest. They suit simple jobs done many times, like sorting short messages.",
 "In this course we use Claude Opus five point five for every example. In your own apps, start with a strong model, check that the results are good, and only then try a smaller one to save time and money."],
 ch="Choosing a model", head="Choosing a model", cols=["Size", "Example", "Best for"], widths=[2.6, 3.6, 6.0],
 rows=[["Large", "Claude Opus", "Hard reasoning, careful writing"], ["Medium", "Claude Sonnet", "Most everyday work"], ["Small", "Claude Haiku", "Simple jobs, done many times"]])
worked(1, "what goes into a request", "A homework helper must explain photosynthesis.\nList what the request needs, and what\nthe app will do with the reply.", "model, length limit, messages; then use the text",
 ["Let's work through an example, on paper first. A homework helper app must explain photosynthesis to a student.",
  "We'll list everything the request needs, and then what the app must do with the reply."])
add("table", ["Step by step.",
 "First, the model. We choose which model answers. A larger model is stronger. A smaller one is faster and costs less.",
 "Second, the length limit, called max tokens. It caps how much the model may write, and therefore how much one reply can cost.",
 "Third, the messages: the conversation so far. Here it is just one message, from the user: explain photosynthesis in two sentences for a student.",
 "And fourth, after the response arrives, the app takes the text out, and shows it on the screen. Four parts. Every request in this course is built on them."],
 ch="Step by step", head="Step by step: building the request", cols=["Part", "In the homework helper"], widths=[3.6, 8.6],
 rows=[["Model", "Which model answers"], ["max_tokens", "Cap on the reply's length and cost"], ["Messages", "User: explain photosynthesis..."], ["Use the reply", "Take out the text, show it"]])
tips(["Result: model, limit, messages, then use it", "Tip: the model only sees what you send", "Tip: each request costs a little"],
 ["The result: a request has a model, a length limit and messages, and the app uses the text that comes back.",
  "A tip. The model only sees what you send. If the student's name or the homework question isn't in the messages, the model doesn't know it.",
  "Another tip. Each request costs a little money, so an app should ask only for what it needs."])
mistakes(["Thinking the model runs on your computer", "Expecting it to remember the last request", "Sending more text than the task needs"],
 ["Three mistakes to avoid.", "First, thinking the model runs on your computer. It runs on the provider's servers. Your code only sends and receives text.",
  "Second, expecting the model to remember your last request. Each request stands alone. In Unit 2, we'll see how apps hold a conversation anyway.",
  "Third, sending far more text than the task needs. Every token you send is read, and paid for."])
practice("An app summarizes news articles.\nWhich of these lives on YOUR side:\nthe model, the article, the summary?",
 "The article and the summary.\nThe model runs on the provider's servers.",
 ["Your turn.", "An app summarizes news articles. Which of these lives on your side: the model, the article, or the summary?", "Pause and think.",
  "The article and the summary live in your program. You send the article, and you receive the summary.", "The model itself runs on the provider's servers."], a_at=3)

# ---------------- Lesson 2
section(2, "Setting Up", "the SDK and your API key",
 ["Lesson 2. Setting up.", "Two things are needed before the first request: the S D K, and an A P I key, stored safely."], "Lesson 2: Setting up")
add("bullets", ["First, install the S D K. In a terminal, run pip install anthropic. That is the official Python library.",
 "Second, get an A P I key. You create one in the Claude developer console, after signing up. The key is shown once, so copy it somewhere safe.",
 "Third, and this is the important part: never type the key into your code. Code gets shared, uploaded and shown on screen. A key inside it will leak.",
 "Instead, store the key in an environment variable, named A N T H R O P I C underscore A P I underscore K E Y. The S D K looks for that name automatically."],
 ch="Install and get a key", head="Setting up",
 items=["pip install anthropic", "Create an API key in the developer console", "Never put the key in your code", "Store it in ANTHROPIC_API_KEY"])
code("In a terminal", ["Here are the commands, typed in a terminal, not in Python.",
 "The first line installs the library.",
 "The second line stores the key in an environment variable, for this terminal session. On Windows, the command is set instead of export.",
 "Notice that the key on screen is a placeholder. Your real key goes there, in your own terminal, and nowhere else. On a server or in the cloud, you set the same variable in the settings, as a secret."],
 ["pip install anthropic", "export ANTHROPIC_API_KEY=your-key-here"], [],
 [None, {"hl": [0]}, {"hl": [1]}, {"hl": [1]}], ch="Install and store the key", run=False)
add("bullets", ["What does an environment variable actually do?",
 "It is a named value that belongs to the running program's environment, not to the code. The operating system hands it to your program when it starts.",
 "So the same code runs on your laptop with your key, and on a server with the server's key, without changing a single line.",
 "And if you share your code with a friend, or upload it, the key does not go with it. That is exactly what we want."],
 ch="Why an environment variable", head="Why an environment variable?",
 items=["A named value outside the code", "Given to the program when it starts", "Same code, different keys", "Share the code, not the key"])
worked(2, "checking the setup", "Check from Python that the SDK is installed\nand that the key variable is set,\nwithout ever printing the key.", "import, look up the name, print only yes or no",
 ["Let's work through an example. Before calling the model, we'll check from Python that the setup is right.",
  "And we'll do it without ever printing the key itself."])
code("Is the key set?", ["Import the os module. Os dot environ is a dictionary of all the environment variables.",
 "We ask only whether the name is in it. The answer is true: the variable is set.",
 "Next, we import the S D K and print its version, to confirm it is installed.",
 "Two point sixteen point zero. Your version may be newer, and that's fine.",
 "Notice what we did not do. We never printed the value of the key. A key printed on screen, in a log, or in a video, has to be thrown away and replaced."],
 ["import os", 'print("ANTHROPIC_API_KEY" in os.environ)', "import anthropic", "print(anthropic.__version__)"],
 ["True", "2.16.0"],
 [{"hl": [0]}, {"hl": [1], "out": 1}, {"hl": [2, 3]}, {"hl": [3], "out": 2}, {"hl": [1]}], ch="Is the key set?")
code("Creating the client", ["Now we create the client. The client is the object that sends all our requests.",
 "Anthropic, with no arguments, reads the key from the environment variable by itself.",
 "We also keep the model name in a variable called MODEL. If we want a different model later, we change one line.",
 "Printing the type of the client confirms that it was created. Nothing has been sent yet. Creating a client is free. Only requests are billed."],
 SETUP + ["print(type(client).__name__)"],
 ["Anthropic"],
 [{"hl": [1]}, {"hl": [1]}, {"hl": [2]}, {"hl": [3], "out": 1}], ch="Creating the client")
add("table", ["Step by step.",
 "Install the library, with pip install anthropic.",
 "Store the key in the environment variable, A N T H R O P I C underscore A P I underscore K E Y.",
 "Check that the variable is set, by printing only true or false.",
 "And create the client, which finds the key by itself. Now we are ready to send a request."],
 ch="Step by step", head="Step by step: the setup", cols=["Step", "How"], widths=[3.6, 8.6],
 rows=[["Install", "pip install anthropic"], ["Store the key", "ANTHROPIC_API_KEY, outside the code"], ["Check", '"ANTHROPIC_API_KEY" in os.environ'], ["Create client", "client = anthropic.Anthropic()"]])
tips(["Result: a client that finds the key itself", "Tip: print True or False, never the key", "Tip: keep the model name in one variable"],
 ["The result: a client that finds the key by itself.",
  "A tip. When you check a key, print only true or false. Never the key.",
  "Another tip. Keep the model name in one variable, at the top of your program."])
mistakes(["Pasting the key into the code", "Uploading a file that holds the key", "Printing the key to debug"],
 ["Three mistakes to avoid.", "First, pasting the key into the code, even just to test. That is how keys leak.",
  "Second, uploading a file that holds the key, for example to a public code repository. Automated bots search for exactly that.",
  "Third, printing the key to see if it is right. If a key is ever exposed, delete it in the console, and create a new one."])
practice("Your friend asks for your AI app's code.\nWhat do you send, and what do you\ntell them about the key?",
 "Send the code only. They create\ntheir own key and set ANTHROPIC_API_KEY.",
 ["Your turn.", "Your friend asks for your A I app's code. What do you send, and what do you tell them about the key?", "Pause and think.",
  "You send the code, and only the code.", "Your friend creates their own key, and stores it in their own environment variable. The code works for both of you, unchanged."], a_at=3)

# ---------------- Lesson 3
section(3, "Your First Request", "client.messages.create",
 ["Lesson 3. Your first request.", "Everything is ready. Let's send a real message to a real model."], "Lesson 3: Your first request")
add("bullets", ["Every request in this course goes through one method: client dot messages dot create.",
 "It needs three arguments. Model: the name of the model that should answer.",
 "Max tokens: the most tokens the model may produce for this reply.",
 "And messages: a list of messages. Each message is a dictionary with a role and some content. The role user means: this text comes from the person using the app."],
 ch="messages.create", head="One method: messages.create",
 items=["model: which model answers", "max_tokens: the most it may produce", "messages: a list of {role, content}", 'role "user": text from the person'])
worked(3, "a first message", "Send one message to Claude Opus 5.5:\nask it to greet a new student\nin one short sentence. Print the reply.", "create the client, call create, print the text",
 ["Let's work through an example. We'll send one message to Claude Opus five point five, asking it to greet a new student in one short sentence.",
  "Then we'll print the reply."])
api("The first request", ["Here is the complete program.",
 "We import the S D K, and textwrap, a standard module that wraps long lines of text so they fit on the screen.",
 "We create the client.",
 "Then the request. The model is Claude Opus five point five. Max tokens is one thousand, plenty for one sentence.",
 "Messages is a list with one message. The role is user, and the content is our instruction.",
 "The reply comes back as a list of blocks. We go through them, and print only the blocks of type text. We'll see why in the next lesson.",
 "And here is the reply: Welcome! We're so glad you're here, and we can't wait to get to know you! One short, friendly sentence, exactly as we asked. You have just called a large language model from your own code."],
 FIRST, [],
 [{"hl": list(range(14))}, {"hl": [0]}, {"hl": [1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6, 7, 8, 9]}, {"hl": [11, 12, 13]}, {"hl": [11, 12, 13], "out": 99}],
 ch="The first request", stack=True, maxh=6.4, y=-0.55)
api("Same question, new answer", ["Let's run the same request again, three times in a row, with a loop.",
 "Look at the three replies. Zero: welcome aboard! We're so glad you're here. One: the same words, but the exclamation mark has moved to the end. Two: the same as the first.",
 "The wording can change from run to run. Here the changes are tiny, because a short, precise instruction leaves little room. With an open question, the replies differ much more. That is not a bug. Just like the sampling you programmed in the last course, the model picks among likely tokens, so its text varies from run to run.",
 "So your app must never depend on the exact words of a reply. It should depend on what the reply means, and in later units we'll learn to ask for replies in a fixed format."],
 ["# client and MODEL as before", "for i in range(3):", "    response = client.messages.create(", "        model=MODEL, max_tokens=1000,", '        messages=[{"role": "user",',
  '                   "content": "Greet a new "', '                   "student in one short "', '                   "sentence."}])', "    for b in response.content:", '        if b.type == "text":', '            print(i, b.text)'], [],
 [{"hl": [1]}, {"hl": [1], "out": 99}, {"hl": [1], "out": 99}, {"hl": [1], "out": 99}], ch="Same question, new answer", stack=True, maxh=6.2, y=-0.55, pre=SETUP)
add("table", ["Step by step.",
 "We created the client, which read the key from the environment.",
 "We called messages dot create, with a model, a limit and one user message.",
 "The model wrote its reply on the server, and the S D K turned the response into a Python object.",
 "We printed only the text blocks. And when we asked again, the words changed, but the meaning stayed the same."],
 ch="Step by step", head="Step by step: the first request", cols=["Step", "What happened"], widths=[3.6, 8.6],
 rows=[["Client", "Read the key from the environment"], ["create()", "model, max_tokens, one user message"], ["Server", "The model wrote the reply"], ["Print", "Text blocks only; wording varies"]])
tips(["Result: a real reply in about 15 lines", "Tip: the same request gives new wording", "Tip: say what you want, including length"],
 ["The result: a real reply from a large model, in about fifteen lines of Python.",
  "A tip. The same request gives new wording each time. Build your app around the meaning, not the exact words.",
  "Another tip. Say exactly what you want, including the length. In one short sentence is a much better instruction than, say hello."])
mistakes(["Writing role 'human' instead of 'user'", "Forgetting max_tokens", "Expecting exactly the same reply twice"],
 ["Three mistakes to avoid.", "First, using a role that doesn't exist, such as human. The roles are user and assistant.",
  "Second, forgetting max tokens. It is required, and the request fails without it.",
  "Third, expecting the same reply twice. Even for the same request, the text will usually differ."])
practice("Change the first program so that\nit asks for a haiku about rain.\nWhich single line changes?",
 'The content line: "content":\n"Write a haiku about rain."',
 ["Your turn.", "Change the first program so that it asks for a haiku about rain. Which line has to change?", "Pause and think.",
  "Only the content of the message.", "The client, the model, the limit and the printing all stay the same. That is the shape of every request: only what you ask changes."], a_at=3)

# ---------------- Lesson 4
section(4, "Reading the Response", "blocks, stop reasons and max_tokens",
 ["Lesson 4. Reading the response.", "The response is more than a string of text. Let's open it up, and see what's inside."], "Lesson 4: Reading the response")
add("bullets", ["The response object has several fields. Here are the ones you'll use most.",
 "Content is a list of blocks. A text block holds words for your user. Some models also return a thinking block first: the model reasons before it answers, and that block is not meant for your user.",
 "Model tells you which model actually answered.",
 "Stop reason tells you why the model stopped writing. End turn means it finished naturally. Max tokens means it ran into your limit, and the reply may be cut off or even empty."],
 ch="Inside the response", head="Inside the response",
 items=["content: a list of blocks (thinking, text)", "model: which model answered", 'stop_reason: "end_turn" = finished', 'stop_reason: "max_tokens" = hit the limit'])
add("bullets", ["Tokens are also how an A P I measures cost, so it's worth a closer look.",
 "As you saw in the last course, a token is a piece of text, often a part of a word. A typical English word is a little more than one token.",
 "Each request is billed twice: for the tokens you send, which is everything in the messages, and for the tokens the model produces.",
 "The tokens the model produces include its thinking, even though your user never sees it. And produced tokens cost several times more than the ones you send.",
 "So short, precise instructions save money twice: there is less to read, and less to write."],
 ch="Tokens and cost", head="Tokens and cost",
 items=["A token: a piece of a word", "Billed: tokens you send", "Billed: tokens it produces, thinking too", "Precise instructions save money"])
worked(4, "looking inside a response", "Ask for three primary colors.\nPrint the model, the stop reason,\nand the type of every content block.", "model, stop_reason, block types",
 ["Let's work through an example. We'll ask for three primary colors.",
  "And this time, instead of just the text, we'll print the model, the stop reason, and the type of every block in the content."])
api("What came back", ["Here is the request. The question is: name three primary colors, in plain text, in one sentence.",
 "First, the model that answered: Claude Opus five point five, the one we asked for.",
 "Then the stop reason: end turn. The model finished on its own.",
 "And the types of the content blocks: a thinking block, and then a text block. The model reasoned first, and then answered. The thinking block is not meant for our user. That is exactly why we print only the text blocks.",
 "And finally the text itself: the three traditional primary colors are red, yellow, and blue. One sentence, plain text."],
 ["# client and MODEL as before", "response = client.messages.create(", "    model=MODEL, max_tokens=1000,", '    messages=[{"role": "user",', '               "content": "Name three "', '               "primary colors, in plain "', '               "text, in one sentence."}])',
  "print(response.model)", "print(response.stop_reason)", "print([b.type for b in response.content])", "for b in response.content:", '    if b.type == "text":', "        print(textwrap.fill(b.text, 44))"], [],
 [{"hl": [1, 2, 3, 4, 5, 6]}, {"hl": [7], "out": 1}, {"hl": [8], "out": 2}, {"hl": [9], "out": 3}, {"hl": [10, 11, 12], "out": 99}], ch="What came back", stack=True, maxh=6.3, y=-0.55, pre=SETUP)
api("When max_tokens is too small", ["Now let's see what max tokens really limits. Same kind of question, but max tokens is only forty.",
 "We print the stop reason, the block types, and how many characters of text came back.",
 "The stop reason is max tokens. The model hit our limit.",
 "The blocks: only a thinking block. And the text: zero characters.",
 "The model spent all forty tokens thinking, and never got to write a single word of the answer. Max tokens counts everything the model produces. If our app showed this reply, the user would see an empty screen."],
 ["# client and MODEL as before", "response = client.messages.create(", "    model=MODEL, max_tokens=40,", '    messages=[{"role": "user",', '               "content": "Describe the "', '               "ocean in 100 words."}])',
  "print(response.stop_reason)", "print([b.type for b in response.content])", "text = [b.text for b in response.content", '        if b.type == "text"]', 'print(len("".join(text)))'], [],
 [{"hl": [2]}, {"hl": [6, 7, 8, 9, 10]}, {"hl": [6], "out": 1}, {"hl": [7, 8, 9, 10], "out": 3}, {"hl": [2], "out": 3}], ch="When max_tokens is too small", side=True, maxh=6.2, y=-0.6, csc=0.8, pre=SETUP)
add("table", ["Step by step: the two responses side by side.",
 "With max tokens at one thousand, the stop reason was end turn.",
 "The content held a thinking block, and then a text block.",
 "With max tokens at forty, the stop reason was max tokens.",
 "And there was no text at all. The limit counts every token the model produces, its thinking included."],
 ch="Step by step", head="Step by step: two responses", cols=["", "max_tokens=1000", "max_tokens=40"], widths=[3.4, 4.4, 4.4],
 rows=[["stop_reason", "end_turn", "max_tokens"], ["blocks", "thinking, text", "thinking only"], ["text", "a full answer", "nothing"]])
tips(["Result: always check stop_reason", "Tip: print only the text blocks", "Tip: leave max_tokens generous"],
 ["The result: the stop reason tells you whether a reply is complete. Check it.",
  "A tip. Print only the text blocks. Never assume that the first block is the text.",
  "Another tip. Leave max tokens generous, and control the length of the answer in your instruction instead, for example, in two sentences."])
mistakes(["Using content[0].text blindly", "Ignoring stop_reason", "Setting max_tokens too low"],
 ["Three mistakes to avoid.", "First, reading content, index zero, dot text, blindly. When the first block is a thinking block, that breaks.",
  "Second, ignoring the stop reason, and showing a reply that was cut off.",
  "Third, setting max tokens very low to save money. The model may spend the whole budget thinking, and you get no answer at all."])
practice('A reply comes back with stop_reason\n"max_tokens". What do you do?',
 "Treat it as incomplete: raise max_tokens,\nor ask for a shorter answer, and retry.",
 ["Your turn.", "A reply comes back with the stop reason, max tokens. What should your app do?", "Pause and think.",
  "Treat the reply as incomplete. Don't show it as if it were finished.", "Raise max tokens, or ask for a shorter answer, and send the request again."], a_at=3)

# ---------------- Lesson 5
section(5, "A Reusable ask() Function", "one function, and errors handled",
 ["Lesson 5. A reusable ask function.", "Writing the whole request every time is tiring. Let's put it in one function, and make it safe."], "Lesson 5: A reusable ask() function")
add("bullets", ["Real apps call the model from many places. So we wrap the request in one function, called ask.",
 "It takes a question, and returns the reply as a plain string. The rest of the program never has to think about blocks.",
 "But calls over the internet can fail. The key can be wrong. You can send too many requests too fast, and get a rate limit. The connection can drop.",
 "The S D K turns each of these into a Python exception, with its own name, so your app can catch it, and react sensibly instead of crashing."],
 ch="Why a function", head="Why one ask() function?",
 items=["One place for every request", "Takes a question, returns a string", "Calls can fail: key, rate limit, network", "Each failure is a named exception"])
code("The ask function", ["Here is ask.",
 "It takes a question, and an optional max tokens, with a generous default of one thousand.",
 "Inside, it makes the same request as before, with the question as the one user message.",
 "Then it collects the text of every text block, and joins them into one string.",
 "Nothing is sent yet: this only defines the function. We'll use it in a moment."],
 SETUP + ASK, [],
 [{"hl": [3]}, {"hl": [3]}, {"hl": [4, 5, 6, 7, 8, 9]}, {"hl": [10, 11, 12]}, None], ch="The ask function", run=False, maxh=5.6)
worked(5, "ask() in a loop, and a failure", "Use ask() to explain three words\nin a few words each. Then make a\nrequest fail on purpose, and catch it.", "loop over the words; catch the exception",
 ["Let's work through an example. We'll use ask to explain three words, each in a few words.",
  "Then we'll make a request fail on purpose, and catch the error."])
api("Three words, one function", ["The words are: algorithm, dataset, and prompt.",
 "For each word, we build a question with an f string, and ask for an explanation in at most ten words, in plain text.",
 "Here are the answers. Algorithm: a finite sequence of precise steps for solving a problem. Dataset: a structured collection of related data, organized for analysis. Prompt: an instruction or cue that brings out a response. And then: also, punctual. Prompt has two meanings in English, and our question never said which one we meant, so the model covered both. It can only work with what we send.",
 "Three requests, and each one took a single line of code. That is the point of ask. And the lesson about prompt is worth keeping: say exactly what you mean."],
 ["# client and ask() as before", 'for w in ["algorithm", "dataset", "prompt"]:', '    q = f"Define {w} in at most ten words, "', '    q += "plain text."', '    print(w + ":")', '    print(textwrap.fill(ask(q), 44))'], [],
 [{"hl": [1]}, {"hl": [2, 3]}, {"hl": [4, 5], "out": 99}, {"hl": [4, 5], "out": 99}], ch="Three words, one function", stack=True, maxh=6.2, y=-0.55, pre=SETUP + ASK)
api("Catching an error", ["Now let's make a request fail on purpose. We create a second client, with a key that is clearly fake.",
 "We call the model inside try.",
 "The server rejects the key, and the S D K raises an authentication error.",
 "We catch it, and print a friendly message instead of crashing: check your A P I key.",
 "The second test uses our real client, but a model name that doesn't exist. That raises a not found error, with the status code, four oh four. Again, we catch it, and print just its name and code."],
 ["import anthropic", 'bad = anthropic.Anthropic(api_key="fake")', "try:", "    bad.messages.create(", '        model="claude-opus-5-5",', "        max_tokens=50,", '        messages=[{"role": "user",', '                   "content": "Hi"}])', "except anthropic.AuthenticationError:", '    print("Check your API key.")',
  "client = anthropic.Anthropic()", "try:", "    client.messages.create(", '        model="no-such-model", max_tokens=50,', '        messages=[{"role": "user",', '                   "content": "Hi"}])', "except anthropic.NotFoundError as e:", "    print(type(e).__name__, e.status_code)"], [],
 [{"hl": [1]}, {"hl": [2, 3, 4, 5, 6, 7]}, {"hl": [8]}, {"hl": [8, 9], "out": 1}, {"hl": [12, 13, 16, 17], "out": 2}], ch="Catching an error", side=True, maxh=6.5, y=-0.6, csc=0.7)
add("bullets", ["Before we make it safe, one important detail. The S D K already retries some failures for you.",
 "If the connection drops, or the server is busy, or you hit a rate limit, it waits a moment and tries again, twice by default, waiting a little longer each time.",
 "Only when those retries fail too does it raise the exception to your code.",
 "Other errors, like a wrong key or a bad model name, are not retried at all, because trying again would give the same answer. Those mean your code or your setup must change."],
 ch="Built-in retries", head="The SDK retries for you",
 items=["Some failures are retried automatically", "Network, busy server, rate limit: 2 retries", "Then the exception reaches your code", "Wrong key or model: no retry, fix it"])
code("A safe version", ["In a real app, we put the error handling into a second function, called safe ask.",
 "It tries ask. If the key is wrong, it returns a clear message.",
 "If there were too many requests, it says to wait. The S D K already retries a few times by itself before it gives up.",
 "If the network is down, it says so.",
 "And A P I status error catches every other error that the server reports, with its code. The order matters: the specific errors first, the general one last."],
 SAFE, [],
 [{"hl": [0]}, {"hl": [1, 2, 3, 4]}, {"hl": [5, 6]}, {"hl": [7, 8]}, {"hl": [9, 10]}], ch="A safe version", run=False, maxh=5.4)
add("table", ["Step by step.",
 "Ask builds the request, and returns only the text.",
 "In the loop, three questions became three requests, with one line each.",
 "A fake key raised an authentication error, and a wrong model name raised a not found error.",
 "And safe ask catches the common errors, specific ones first, and turns each into a clear message for the user."],
 ch="Step by step", head="Step by step: ask() and errors", cols=["Step", "Result"], widths=[3.6, 8.6],
 rows=[["ask()", "Request in, plain text out"], ["Loop", "3 questions, 3 requests"], ["Failures", "AuthenticationError, NotFoundError"], ["safe_ask()", "Specific errors first, clear messages"]])
tips(["Result: ask() plus safe_ask() for any app", "Tip: catch specific errors first", "Tip: show users a clear message"],
 ["The result: two small functions, ask and safe ask, that you can reuse in any app.",
  "A tip. Catch the specific errors first, and the general A P I status error last.",
  "Another tip. Show users a clear message they can act on. Never show them a raw error."])
mistakes(["A bare except that hides every bug", "Retrying forever in a loop", "Showing raw errors to users"],
 ["Three mistakes to avoid.", "First, a bare except, with no error name. It also hides your own bugs, such as a typo in a variable name.",
  "Second, retrying forever in a loop. If the key is wrong, no number of retries will help.",
  "Third, showing raw errors to users. They can contain details that are meant only for you."])
practice("ask() works, but a user sees\n'API error 529.' Is it the user's fault,\nthe code's, or the server's?",
 "The server's: 5xx codes mean the server\nhad a problem. Try again later.",
 ["Your turn.", "Your app shows a user: A P I error five two nine. Whose fault is it: the user's, the code's, or the server's?", "Pause and think.",
  "The server's. Status codes in the five hundreds mean the problem is on the server side. Five two nine means it is overloaded.", "The right reaction is to wait, and try again later. Codes in the four hundreds, like four oh one or four oh four, point to your request instead."], a_at=3)

# ---------------- Whole-unit example
STUDY = ["import anthropic, textwrap",
 "client = anthropic.Anthropic()",
 'MODEL = "claude-opus-5-5"',
 "",
 "def ask(question, max_tokens=1000):",
 "    response = client.messages.create(",
 "        model=MODEL, max_tokens=max_tokens,",
 '        messages=[{"role": "user",',
 '                   "content": question}])',
 '    if response.stop_reason == "max_tokens":',
 '        return "(reply cut off)"',
 "    parts = [b.text for b in response.content",
 '             if b.type == "text"]',
 '    return "".join(parts)',
 "",
 "def study_card(topic):",
 '    q = (f"Explain {topic} to a 15-year-old "',
 '         "in at most 25 words, plain text. "',
 '         "Then, on a new line starting with "',
 "         \"'Quiz:', ask one short question.\")",
 "    try:",
 "        return ask(q)",
 "    except anthropic.APIError as e:",
 '        return f"Error: {type(e).__name__}"',
 "",
 'for topic in ["gravity", "photosynthesis"]:',
 '    print("==", topic.upper(), "==")',
 '    for line in study_card(topic).split("\\n"):',
 "        if line.strip():",
 "            print(textwrap.fill(line, 44))"]
section("", "The Whole Unit", "a study helper program",
 ["The whole unit, in one program.", "We'll finish with a complete app that uses everything from this unit: the client, a request, reading the response, the stop reason, and error handling."], "The whole unit: a study helper")
add("bullets", ["Here is the task. A student types in topics they need to revise. For each topic, our app prints a study card.",
 "A study card has two parts: a short explanation that a fifteen year old can follow, and one quiz question.",
 "The app must check the stop reason, so that it never shows a cut-off reply as complete.",
 "And it must never crash because of an A P I error. It shows a short message instead, and carries on with the next topic."],
 ch="The task", head="The task: a study helper",
 items=["Input: a list of topics", "Output: a study card per topic", "Explanation (25 words) + one quiz question", "Check stop_reason; never crash"])
code("The study helper: the code", ['Here is the complete program, about thirty lines.', 'At the top: the client, and the model name, in one place.', 'Ask sends one request. If the stop reason is max tokens, it returns a clear note instead of a cut-off reply. Otherwise it joins the text blocks.', 'Study card builds the instruction. Notice how precise it is: who the reader is, the word limit, plain text, and an exact format for the quiz line.', "Any A P I error is caught. A P I error is the parent of all the S D K's errors, so one except covers them all, and the program carries on."],
 STUDY[:24], [],
 [{"hl": list(range(24))}, {"hl": [0, 1, 2]}, {"hl": [4, 5, 6, 7, 8, 9, 10, 11, 12, 13]}, {"hl": [15, 16, 17, 18, 19]}, {"hl": [20, 21, 22, 23]}],
 ch="The study helper", run=False, maxh=6.4, y=-0.55)
api("The study helper: the output", ['The main loop goes through the topics, prints a heading for each, and wraps every line of the card to fit the screen.', 'Here is the output. Gravity: the pull between objects with mass. More mass means a stronger pull, and so does being closer. Quiz: why does a dropped apple fall toward Earth? Photosynthesis: plants use sunlight, water and carbon dioxide to make their own food, and release oxygen. Quiz: what gas do plants release during photosynthesis?', 'Two topics, two complete study cards. Each explanation is short, and each quiz question is on its own line, starting with quiz, just as we asked.'],
 ["# client, ask() and study_card() as before"] + STUDY[24:], [],
 [{"hl": [2, 3, 4, 5, 6]}, {"hl": [2, 3, 4, 5, 6], "out": 99}, {"hl": [4], "out": 99}],
 ch="The study helper: the output", stack=True, maxh=6.4, y=-0.55, pre=STUDY[:24])
add("table", ["Let's connect the program to the lessons.",
 "The client, and the key from the environment: lesson 2.",
 "Messages dot create, with a model, a limit and a user message: lesson 3.",
 "Text blocks only, and the stop reason check: lesson 4.",
 "And ask, plus the caught A P I error: lesson 5. One unit, one working app."],
 ch="Where each part came from", head="Where each part came from", cols=["Part of the program", "Lesson"], widths=[8.6, 3.6],
 rows=[["Client, key from the environment", "2"], ["messages.create(model, max_tokens, ...)", "3"], ["Text blocks, stop_reason check", "4"], ["ask(), catching APIError", "5"]])
add("bullets", ["How could you grow this app?",
 "Read the topics from a file, or from the keyboard with input, instead of a fixed list.",
 "Save the study cards to a text file, so the student can print them.",
 "Ask for the quiz answer too, and let the student type an answer and check it.",
 "And in the next unit, you'll make the cards remember the conversation, so the student can ask follow-up questions."],
 ch="Going further", head="Going further",
 items=["Read topics from a file or input()", "Save the cards to a text file", "Let the student answer the quiz", "Next unit: follow-up questions"])
add("bullets", ["Let's collect the whole unit in four lines.",
 "An A I app is your program, sending text to a model through an A P I, and using the reply.",
 "Keep the key in an environment variable. Never in the code.",
 "Messages dot create needs a model, max tokens and messages. Print only the text blocks, and check the stop reason.",
 "And wrap requests in one function, and catch errors, specific ones first."],
 ch="The unit in four lines", head="The unit in four lines",
 items=["Your code + a model through an API", "The key lives in ANTHROPIC_API_KEY", "create(); text blocks; check stop_reason", "One ask() function; catch errors"])
practice("Your app must turn 500 customer emails\ninto one-line summaries. How many\nrequests, and what must you check?",
 "500 requests, one per email.\nCheck stop_reason and catch errors.",
 ["One last question.", "Your app must turn five hundred customer emails into one-line summaries. How many requests does it make, and what must it check each time?", "Pause and think.",
  "Five hundred requests, one per email, each through ask.", "And for each one, check the stop reason, and catch errors, so that one failed email doesn't stop the other four hundred and ninety-nine."], a_at=3)
add("outro", ["That's Unit 1. You called a large model from your own code, read its response, and built a small app that handles errors properly.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 2, you'll give your app a memory: conversations with several turns, and system prompts that set how the model behaves. See you there."], next="Next: Unit 2, Conversations and System Prompts")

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
