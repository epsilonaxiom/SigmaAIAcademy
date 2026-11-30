META = dict(
 slug="intro_ai_u7", course="Intro to AI", unit_no=7, unit="Generative AI",
 title="Generative AI Explained: Image Generation, Prompting and Using AI Well | Intro to AI Unit 7",
 summary="Learn what generative AI is and how to use it well. See how generative models differ from the classifiers of earlier units, how diffusion models turn random noise into a picture, how to write a clear prompt, how giving a model sources and tools makes its answers more reliable, and where generative AI is strong, where it is weak, and how to check its work. Every lesson is followed by a step-by-step worked example with tips and a practice question, and the video ends with one longer example that plans a real task from prompt to checked result. No coding or advanced math needed.",
 prev="Intro to AI, Unit 6: AI and Language", next="Intro to AI, Unit 8: AI, Ethics and Society",
 tags="generative AI explained, how AI image generation works, diffusion models explained, prompt engineering for beginners, how to write a prompt, retrieval augmented generation, RAG explained, intro to AI, artificial intelligence for beginners",
 hashtags="#GenerativeAI #AI #PromptEngineering",
 thumb=("INTRO TO AI  ·  UNIT 7", "GENERATIVE", "AI", "images, prompts, checking"),
)
S = []
def add(kind, say, ch=None, **k): S.append(dict(kind=kind, say=say, ch=ch, **k))
def section(n, title, sub, say, ch): add("section", say, ch=ch, tag=f"Lesson {n}", title=title, sub=sub)
def worked(n, title, text, sub, say): add("big", say, ch=f"Worked example: {title}", head=f"Worked example {n}: {title}", text=text, sub=sub, sc=0.8)
def tips(items, say): add("bullets", say, ch="Result and tips", head="Result and tips", items=items)
def mistakes(items, say): add("bullets", say, ch="Common mistakes", head="Common mistakes to avoid", items=items)
def practice(q, a, say, **k): add("practice", say, ch="Your turn", q=q, a=a, **k)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Intro to AI, Unit 7: Generative AI.",
 "AI can now write text, draw pictures, compose music and produce video. In this unit, you'll learn how, and how to use it well.",
 "First, you'll see what makes a model generative, and what it can create.",
 "Then you'll learn how an image generator turns random noise into a picture.",
 "You'll learn how to write a prompt that gets a useful result.",
 "You'll see how sources and tools make a model's answers more reliable.",
 "And you'll learn where generative AI is strong, where it is weak, and how to check its work.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course="Intro to AI", unit="Unit 7: Generative AI",
 topics=["1  What generative AI is", "2  How images are generated", "3  Writing good prompts", "4  Sources and tools", "5  Strengths, limits and checking"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "What Generative AI Is", "models that create, not just label",
 ["Lesson 1. What generative AI is.", "Most of the models in this course so far gave a short answer: a label or a number. Generative models produce something new."], "Lesson 1: What generative AI is")
add("compare", ["Compare two kinds of model.",
 "A classifier takes something large, like a photo, and gives back something small: the label, cat.",
 "A predictor does the same with numbers: a house goes in, a price comes out.",
 "These are sometimes called discriminative models. They decide between options.",
 "A generative model goes the other way. Something small goes in: a short request, such as, a cat in a spacesuit.",
 "Something large comes out: a whole image, with a million pixels.",
 "The model has to fill in an enormous amount of detail that you never specified."],
 ch="Classifiers and generators", head="Two directions",
 left=dict(title="Classify or predict", items=["Input: large (a photo)", "Output: small (a label)", "'Is this a cat?'"]),
 right=dict(title="Generate", items=["Input: small (a request)", "Output: large (an image)", "'Draw a cat in a spacesuit'"]))
add("table", ["Generative AI now covers many kinds of content.",
 "Text: answers, essays, summaries and translations, from the large language models of Unit 6.",
 "Images: pictures in any style, from a written description.",
 "Audio: realistic speech in any voice, and music.",
 "Video: short clips from a description.",
 "And computer code, which is one of its most widely used forms. Models that handle several of these at once are called multimodal."],
 ch="What can be generated", head="What can be generated", cols=["Type", "Examples"], widths=[3.0, 9.0], last_hl=False,
 rows=[["Text", "Answers, essays, summaries, translations"], ["Images", "Pictures in any style from a description"], ["Audio", "Speech in any voice, music"], ["Video", "Short clips from a description"], ["Code", "Programs, and explanations of programs"]])
add("bullets", ["How can a model create something new? The idea is the same for every type.",
 "During training, the model sees a huge number of examples, and learns the patterns in them.",
 "For text, which words follow which. For images, how fur, light and shadow look.",
 "To generate, it produces a new sample that follows those patterns.",
 "The result is new. It is not a copy of any one training example. But it is built entirely from what the examples had in common."],
 ch="Learn patterns, then sample", head="The shared idea: learn the patterns, then sample",
 items=["Training: learn the patterns in millions of examples", "Text: which words follow which", "Images: how fur, light and shadow look", "Generating: produce a new sample that fits the patterns"])
add("bullets", ["One consequence is worth knowing from the start. Generation involves chance.",
 "In Unit 6, the next token was chosen using probabilities. Image models start from random noise.",
 "So if you give the same request twice, you get two different results.",
 "That is useful. You can ask again, and pick the version you like best.",
 "But it also means a generative model is not a calculator. It does not give one fixed, guaranteed answer."],
 ch="Generation involves chance", head="Same request, different results",
 items=["Generation uses randomness", "The same request gives a different result each time", "Useful: ask again and choose the best", "But not a calculator: no single guaranteed answer"])
worked(1, "generative or not?", "Five AI systems. Which ones are generative?", "(a) A spam filter          (b) A chatbot that writes emails\n(c) A tool that turns 'a red bicycle' into a picture\n(d) A model that predicts tomorrow's temperature\n(e) A voice that reads your text aloud",
 ["Let's work through an example. Here are five A I systems. Which ones are generative?",
  "A spam filter. A chatbot that writes emails. A tool that turns the words, a red bicycle, into a picture. A model that predicts tomorrow's temperature. And a voice that reads your text aloud."])
add("table", ["For each one, we ask: is the output a label or number, or is it new content?",
 "The spam filter outputs a label: spam, or not spam. Not generative.",
 "The email chatbot outputs new text. Generative.",
 "The picture tool outputs a new image. Generative.",
 "The temperature model outputs one number. Not generative.",
 "The reading voice outputs new audio: speech that was never recorded. Generative."],
 ch="Step by step", head="Step by step: label, number, or new content?", cols=["System", "Output", "Generative?"], widths=[5.2, 4.0, 3.0],
 rows=[["Spam filter", "A label", "No"], ["Email chatbot", "New text", "Yes"], ["Text-to-picture tool", "A new image", "Yes"], ["Temperature model", "One number", "No"], ["Reading voice", "New audio", "Yes"]])
tips(["Result: (b), (c) and (e) are generative", "Tip: generative means the output is new content", "Tip: small input and large output is a strong sign"],
 ["The result: the chatbot, the picture tool and the voice are generative.",
  "A tip. Generative means the output is new content: text, an image, audio, video or code.",
  "Another tip. A small input and a large output is a strong sign of a generative model."])
mistakes(["Thinking generative AI copies and pastes from its training data", "Thinking all AI is generative", "Expecting the same output every time"],
 ["Three mistakes to avoid.", "First, thinking generative A I copies and pastes from its training data. It produces new samples from learned patterns.",
  "Second, thinking all A I is generative. Most A I in daily use still classifies and predicts.",
  "Third, expecting the same output every time."])
practice("A phone app removes the background from a photo\nand fills the gap with new scenery. Is that generative AI?",
 "Yes: the new scenery is content that did not exist before.",
 ["Your turn.", "A phone app removes the background from a photo, and fills the gap with new scenery. Is that generative A I?", "Pause and think.",
  "Yes.", "The new scenery is content that did not exist before. The app generated it."], a_at=3)

# ---------------- Lesson 2
section(2, "How Images Are Generated", "from random noise to a picture",
 ["Lesson 2. How images are generated.", "Most image generators today use a method called diffusion. It is built on a clever trick: learn to remove noise."], "Lesson 2: How images are generated")
add("bullets", ["First, recall what an image is to a computer, from Unit 5.",
 "It is a grid of pixels, and every pixel is a few numbers that give its colour.",
 "A small picture, one thousand pixels wide and one thousand high, has a million pixels.",
 "So generating an image means choosing millions of numbers, so that together they look like something.",
 "Pure random numbers look like the static on an old television. We call that noise."],
 ch="An image is numbers", head="An image is a grid of numbers",
 items=["An image is a grid of pixels", "Each pixel is a few numbers for its colour", "1,000 × 1,000 pixels = 1,000,000 pixels", "Random numbers look like TV static: noise"])
add("flow", ["Here is the trick used in training. Take a real photo.",
 "Add a little random noise to it. It looks slightly grainy.",
 "Add more, and more, in many small steps.",
 "In the end, nothing of the photo is left. It is pure noise.",
 "Destroying a picture like this is easy. The model's job is to learn the reverse."],
 ch="Training: adding noise", head="Training, part 1: destroy pictures with noise", steps=["Real\nphoto", "A little\nnoise", "More\nnoise", "Pure\nnoise"], note="Done to millions of pictures, in many small steps")
add("bullets", ["At each step, the network is shown a noisy picture and asked one question: what noise was added?",
 "At first, its guesses are bad. But we know the true answer, because we added the noise ourselves.",
 "So we can measure the error, and adjust the weights with gradient descent, exactly as in Unit 5.",
 "After seeing millions of pictures, the network becomes very good at spotting noise, and removing a little of it.",
 "To do that well, it has had to learn what real pictures look like."],
 ch="Training: learning to remove noise", head="Training, part 2: learn to remove a little noise",
 items=["Question: 'what noise was added to this picture?'", "We know the true answer, so we can measure the error", "Adjust the weights with gradient descent (Unit 5)", "Result: a network that can clean up a noisy picture"])
add("flow", ["Now, generation. We run the process backwards.",
 "Start with pure random noise. No photo at all.",
 "Ask the network to remove a little noise. Faint shapes appear.",
 "Repeat, perhaps thirty or fifty times. The shapes sharpen into objects.",
 "At the end, a clean picture remains: one that never existed before. This step-by-step cleaning is called diffusion."],
 ch="Generating: removing noise", head="Generating: start from noise, clean it step by step", steps=["Pure\nnoise", "Faint\nshapes", "Clear\nobjects", "Finished\nimage"], note="30 to 50 small denoising steps")
add("bullets", ["Where does your description come in? It guides every step.",
 "Your words are turned into embeddings, as in Unit 6.",
 "At each cleaning step, the network is given those embeddings as well as the noisy picture.",
 "So it removes noise in the direction of, a cat in a spacesuit, and not in the direction of, a bowl of fruit.",
 "And because the starting noise is random, each run gives a different cat."],
 ch="How the text guides the image", head="Your description guides every step",
 items=["Your words become embeddings (Unit 6)", "The network sees them at every denoising step", "It cleans towards 'a cat in a spacesuit'", "Different starting noise gives a different picture"])
worked(2, "count the work", "A picture of 1,000 × 1,000 pixels.\n3 colour numbers per pixel.  40 denoising steps.", "(a) How many numbers are in the finished image?\n(b) How many number updates does the whole run make?",
 ["Let's work through an example. An image generator makes a picture of one thousand by one thousand pixels. Each pixel has three colour numbers. It uses forty denoising steps.",
  "How many numbers are in the finished image? And how many number updates does the whole run make?"])
add("table", ["We multiply, one step at a time.",
 "Pixels. One thousand times one thousand is one million.",
 "Numbers in the image. One million pixels, times three colours, is three million.",
 "Updates. Every step adjusts every number. Three million, times forty steps, is one hundred and twenty million.",
 "That is why image generation needs powerful chips, and why it takes a few seconds, not an instant."],
 ch="Step by step", head="Step by step: multiply", cols=["Quantity", "Calculation", "Result"], widths=[4.4, 4.6, 3.2],
 rows=[["Pixels", "1,000 × 1,000", "1,000,000"], ["Numbers in the image", "1,000,000 × 3", "3,000,000"], ["Updates in the run", "3,000,000 × 40", "120,000,000"]])
tips(["Result: 3 million numbers, 120 million updates", "Tip: more steps usually means more detail, and more time", "Real systems save work by denoising a smaller, compressed version"],
 ["The result: three million numbers, and one hundred and twenty million updates.",
  "A tip. More steps usually means more detail, and more time.",
  "And a note. Real systems save work by denoising a smaller, compressed version of the picture, and then enlarging it at the end."])
mistakes(["Thinking the model searches the web for a matching photo", "Thinking it glues together pieces of training images", "Thinking the image appears in a single step"],
 ["Three mistakes to avoid.", "First, thinking the model searches the web for a matching photo. It does not search.",
  "Second, thinking it glues together pieces of training images. It builds each picture from noise, using learned patterns.",
  "Third, thinking the image appears in a single step. It emerges gradually, over many steps."])
practice("A generator uses 25 steps and takes 5 seconds.\nAbout how long would 100 steps take?",
 "100 is 4 × 25, so about 4 × 5 = 20 seconds.",
 ["Your turn.", "A generator uses twenty-five steps, and takes five seconds. About how long would one hundred steps take?", "Pause and work it out.",
  "One hundred is four times twenty-five.", "So it takes about four times as long: twenty seconds."], a_at=3)

# ---------------- Lesson 3
section(3, "Writing Good Prompts", "how to ask, so that you get what you need",
 ["Lesson 3. Writing good prompts.", "The prompt is the only thing the model knows about what you want. A clear prompt is the biggest single improvement you can make."], "Lesson 3: Writing good prompts")
add("compare", ["Compare two prompts for the same job.",
 "The vague prompt says: write about photosynthesis.",
 "The model has to guess the length, the level and the purpose.",
 "So it returns something generic, which probably does not fit.",
 "The clear prompt says: explain photosynthesis to a twelve-year-old, in one hundred words, with one everyday comparison.",
 "Now the audience, the length and the style are all fixed.",
 "The model has not become smarter. It has simply been told what you need."],
 ch="Vague and clear prompts", head="The same job, two prompts",
 left=dict(title="Vague", items=["'Write about photosynthesis'", "Length? Level? Purpose?", "Result: generic"]),
 right=dict(title="Clear", items=["'Explain photosynthesis to a 12-year-old, in 100 words, with one everyday comparison'", "Audience, length and style are fixed", "Result: usable"]))
add("table", ["A good prompt usually has four parts.",
 "The task: what exactly you want done. Summarise, explain, compare, rewrite.",
 "The context: who it is for, and why. Give any background the model cannot know.",
 "The format: how the answer should look. A length, a list, a table, a tone.",
 "And examples: one or two samples of what a good answer looks like. Examples are often the most powerful part."],
 ch="Four parts of a prompt", head="Four parts of a good prompt", cols=["Part", "Question it answers", "Example"], widths=[2.4, 4.4, 5.6], last_hl=False,
 rows=[["Task", "What should be done?", "'Summarise this article'"], ["Context", "For whom, and why?", "'for a parent with no science background'"], ["Format", "What should it look like?", "'in 5 bullet points'"], ["Examples", "What does good look like?", "'like this sample: ...'"]])
add("bullets", ["Think of the model as a very capable new colleague who knows nothing about your situation.",
 "They are clever and well read, but they have just walked in the door.",
 "They don't know your audience, your deadline, or what you tried already.",
 "If you would need to explain something to that person, you need to put it in the prompt.",
 "A useful test: could a human stranger do this job well, from your prompt alone?"],
 ch="The new colleague test", head="The 'new colleague' test",
 items=["Imagine a capable colleague who has just arrived", "They know nothing about your situation", "What you would tell them goes in the prompt", "Test: could a stranger do the job from this prompt alone?"])
add("flow", ["Prompting is rarely right the first time. Treat it as a conversation.",
 "Write a first prompt.",
 "Read the result carefully.",
 "Notice what is wrong: too long, too formal, a point missing.",
 "Then say so, and ask again. For example: shorter, and add an example about plants.",
 "Two or three rounds usually beat one long, perfect prompt."],
 ch="Iterating on a prompt", head="Prompting is a loop", steps=["Write a\nprompt", "Read the\nresult", "Spot what\nis wrong", "Refine and\nask again"], note="Two or three rounds usually beat one 'perfect' prompt")
add("bullets", ["Two more techniques help with harder tasks.",
 "First, ask the model to work step by step. For a calculation or a plan, reasoning written out in steps is more often correct, and easier for you to check.",
 "Second, break a big job into smaller ones. Ask for an outline first. Then ask for each section.",
 "And for images, describe four things: the subject, the setting, the style, and the lighting or mood."],
 ch="Step by step, and smaller jobs", head="Two more techniques",
 items=["Ask for step-by-step working on hard problems", "Break a big job into smaller prompts", "Outline first, then each section", "Images: subject, setting, style, lighting"])
worked(3, "improve a prompt", "A student types:   'Help me with my history essay.'", "Rewrite it using the four parts:\ntask, context, format, examples.",
 ["Let's work through an example. A student types: help me with my history essay.",
  "Let's rewrite it, using the four parts: task, context, format and examples."])
add("table", ["We add one part at a time.",
 "Task. What help, exactly? Suggest three improvements to my introduction.",
 "Context. The essay is for a year ten class, on the causes of the First World War, and the teacher wants a clear argument.",
 "Format. Give each suggestion as one sentence, followed by a rewritten example.",
 "Examples. The student pastes in the introduction itself, so the model has the real text to work on.",
 "The new prompt is longer, but every added line removes a guess."],
 ch="Step by step", head="Step by step: add the four parts", cols=["Part", "What the student adds"], widths=[2.6, 9.8],
 rows=[["Task", "'Suggest three improvements to my introduction.'"], ["Context", "'Year 10 essay on the causes of the First World War; the teacher wants a clear argument.'"], ["Format", "'One sentence per suggestion, then a rewritten example.'"], ["Examples", "The introduction itself, pasted in"]])
tips(["Result: a specific task, with audience, format and the real text", "Tip: include the material you want worked on", "Tip: asking for feedback teaches you more than asking for the essay"],
 ["The result: a specific task, with the audience, the format, and the real text.",
  "A tip. Always include the material you want worked on. The model cannot see your screen.",
  "Another tip. Asking for feedback on your own writing teaches you more than asking for a finished essay."])
mistakes(["Writing a one-line prompt and blaming the model", "Leaving out who the answer is for", "Accepting the first result without refining"],
 ["Three mistakes to avoid.", "First, writing a one-line prompt and blaming the model for a generic answer.",
  "Second, leaving out who the answer is for.",
  "Third, accepting the first result without refining it."])
practice("Which part is missing from this prompt?\n'Summarise the attached report for our new interns.'",
 "Format: how long, and in what form? (For example: 'in 5 bullet points'.)",
 ["Your turn.", "Which part is missing from this prompt? Summarise the attached report for our new interns.", "Pause and think.",
  "The task is there, and so is the context.", "The format is missing. How long, and in what form? For example: in five bullet points."], a_at=3)

# ---------------- Lesson 4
section(4, "Sources and Tools", "making answers more reliable",
 ["Lesson 4. Sources and tools.", "In Unit 6, you saw that a language model can state false things confidently. Two additions reduce that problem a great deal: sources and tools."], "Lesson 4: Sources and tools")
add("bullets", ["Recall the three limits of a language model working alone.",
 "It can hallucinate: produce a likely-sounding statement that is false.",
 "It has a training cut-off, so it does not know recent events.",
 "And it has never seen your private information: your notes, your company's files, today's timetable.",
 "All three have the same cause. The model is answering from memory, and its memory is imperfect and out of date."],
 ch="Three limits of answering from memory", head="The problem: answering from memory",
 items=["Hallucination: likely-sounding but false", "Training cut-off: no recent events", "No access to your private documents", "Cause: the model is answering from memory"])
add("compare", ["The fix is the one you would use yourself.",
 "A closed-book exam tests your memory.",
 "You may misremember a date, and write it down anyway.",
 "That is a model answering from its parameters.",
 "In an open-book exam, the page is in front of you.",
 "You read the relevant passage, and base your answer on it.",
 "A model can do the same, if we put the right text in its context window."],
 ch="Closed book and open book", head="Closed book or open book?",
 left=dict(title="Closed book", items=["Answer from memory", "May misremember", "The model alone"]),
 right=dict(title="Open book", items=["Answer from the page in front of you", "Can quote and point to the source", "The model plus documents"]))
add("flow", ["This is called retrieval-augmented generation, or rag for short. It has four steps.",
 "You ask a question.",
 "A search step retrieves the passages most relevant to it. It often uses embeddings, to find text that is close in meaning.",
 "Those passages are added to the prompt, along with your question.",
 "The model writes its answer from the passages, and can cite them.",
 "Chatbots that search the web, or answer from a company's documents, work this way."],
 ch="Retrieval-augmented generation", head="Retrieval-augmented generation (RAG)", steps=["Your\nquestion", "Retrieve\nrelevant\npassages", "Add them\nto the\nprompt", "Answer from\nthe passages,\nwith citations"], wrap=14)
add("table", ["The second addition is tools. A model can be allowed to call other programs.",
 "A calculator, for exact arithmetic. Language models are unreliable with long sums.",
 "A search engine, for current information.",
 "A code runner, to analyse a data file, or draw a chart.",
 "Or a calendar, an email system, or a database.",
 "The model decides which tool is needed, writes the request, and reads the result. A model that plans and carries out several such steps on its own is called an agent."],
 ch="Tools", head="Tools: let the model call other programs", cols=["Tool", "What it adds"], widths=[3.4, 8.8], last_hl=False,
 rows=[["Calculator", "Exact arithmetic"], ["Search engine", "Current information"], ["Code runner", "Data analysis and charts"], ["Calendar, email, database", "Access to real systems"], ["Agent", "A model that plans and uses tools over several steps"]])
add("bullets", ["Sources and tools help a lot, but they do not make a model perfect.",
 "The search step can retrieve the wrong passage, or a poor-quality web page.",
 "The model can misread a correct source, or blend it with something from memory.",
 "And a citation can be attached to a claim that the source does not actually support.",
 "So the habit that matters is simple. When an answer cites a source, open the source, and check that it says what the answer claims."],
 ch="Limits of sources and tools", head="Better, not perfect",
 items=["Retrieval can find the wrong or a poor source", "The model can misread a correct source", "A citation may not support the claim", "Habit: open the source and check"])
worked(4, "memory, source or tool?", "Four questions for a chatbot.\nMemory, a source, or a tool?", "(a) What is the capital of Japan?\n(b) What is 48,713 × 9,264?\n(c) What did our school's newsletter say last week?\n(d) Who won yesterday's match?",
 ["Let's work through an example. Here are four questions for a chatbot. What does it need for each: memory alone, a source, or a tool?",
  "What is the capital of Japan? What is forty-eight thousand, seven hundred and thirteen, times nine thousand, two hundred and sixty-four? What did our school's newsletter say last week? And who won yesterday's match?"])
add("table", ["For each question we ask: is the answer common, stable knowledge? If not, what is missing?",
 "The capital of Japan is common and stable. Memory is enough.",
 "The large multiplication needs exact arithmetic. That calls for a calculator tool.",
 "The school newsletter is private and recent. The model needs it as a source, in its context window.",
 "Yesterday's match is after the training cut-off. That needs a search tool."],
 ch="Step by step", head="Step by step: what is missing?", cols=["Question", "Why", "Needs"], widths=[4.6, 4.6, 3.2],
 rows=[["Capital of Japan?", "Common, stable knowledge", "Memory"], ["48,713 × 9,264?", "Exact arithmetic", "Calculator tool"], ["School newsletter?", "Private and recent", "The document as a source"], ["Yesterday's match?", "After the training cut-off", "Search tool"]])
tips(["Result: memory, calculator, source, search", "Tip: recent, private or exact? Do not rely on memory", "Tip: paste the document in, and ask the model to quote from it"],
 ["The result: memory, a calculator, a source, and a search.",
  "A tip. If a question is recent, private or needs exactness, do not rely on the model's memory.",
  "Another tip. Paste the document into the prompt, and ask the model to quote the lines it used."])
mistakes(["Assuming every chatbot can search the web", "Trusting a citation without opening it", "Asking about a private document the model has never seen"],
 ["Three mistakes to avoid.", "First, assuming every chatbot can search the web. Some can, and some cannot.",
  "Second, trusting a citation without opening it.",
  "Third, asking about a private document that the model has never been shown."])
practice("You ask a chatbot with no tools: 'What is the weather in Paris right now?'\nWhat should a good answer say?",
 "That it cannot know: it has no live data.\nA confident forecast would be a hallucination.",
 ["Your turn.", "You ask a chatbot that has no tools: what is the weather in Paris right now? What should a good answer say?", "Pause and think.",
  "It should say that it cannot know, because it has no live data.", "If it gives a confident forecast anyway, that is a hallucination."], a_at=3)

# ---------------- Lesson 5
section(5, "Strengths, Limits and Checking", "when to use it, and how to verify it",
 ["Lesson 5. Strengths, limits and checking.", "Generative A I is a powerful tool with a particular shape. Knowing that shape tells you when to rely on it, and when to be careful."], "Lesson 5: Strengths, limits and checking")
add("compare", ["Start with the strengths, and the weaknesses.",
 "It is strong at first drafts: getting something on the page, quickly.",
 "It is strong at rewording, summarising and translating text that you supply.",
 "And at brainstorming, explaining a topic in several ways, and writing routine code.",
 "It is weak with exact facts, figures, dates and quotations, when working from memory.",
 "It is weak at long chains of precise reasoning, and at counting.",
 "And it knows nothing that is very recent, very local, or private to you."],
 ch="Strengths and weaknesses", head="Where it is strong, and where it is weak", goodbad=True,
 left=dict(title="Strong", items=["First drafts", "Rewording, summarising, translating", "Brainstorming, explaining, routine code"]),
 right=dict(title="Weak", items=["Exact facts, dates and quotations from memory", "Long, precise reasoning and counting", "Recent, local or private information"]))
add("bullets", ["There is a simple way to decide how much checking a task needs. Ask two questions.",
 "First: how much does an error matter? A birthday poem with a clumsy line does no harm. A wrong medicine dose can.",
 "Second: how easily can I check the result? You can see at once whether a poem is good. You cannot see at a glance whether a legal reference is real.",
 "Low stakes and easy to check: use it freely.",
 "High stakes and hard to check: use it only as a starting point, and verify everything with a reliable source or an expert."],
 ch="How much to check", head="Two questions before you rely on it",
 items=["1. How much does an error matter?", "2. How easily can I check the result?", "Low stakes, easy to check: use freely", "High stakes, hard to check: verify everything"])
add("table", ["Here is a practical checklist for checking an output.",
 "Facts and figures: confirm each important one in a reliable source.",
 "Quotations and references: find the original. Invented references are a classic hallucination.",
 "Calculations: redo them yourself, or with a calculator.",
 "Code: run it, and test it.",
 "And for everything: read it all, and ask whether it actually answers your question."],
 ch="A checking checklist", head="A checklist for checking", cols=["What", "How to check"], widths=[4.0, 8.2], last_hl=False,
 rows=[["Facts and figures", "Confirm in a reliable source"], ["Quotations and references", "Find the original"], ["Calculations", "Redo them, or use a calculator"], ["Code", "Run it and test it"], ["Everything", "Read it all: does it answer the question?"]])
add("bullets", ["Generated content also raises wider issues.",
 "Bias. The training data reflects the world's imbalances, and the output can repeat them. Ask for a picture of a doctor, and you may get the same kind of person every time.",
 "Ownership. Models learn from the work of writers and artists, and the rules about that are still being argued over.",
 "And fake content. Realistic images, voices and video of events that never happened are called deepfakes.",
 "We look at all of these properly in Unit 8."],
 ch="Wider issues", head="Wider issues with generated content",
 items=["Bias: output can repeat imbalances in the data", "Ownership: who owns the training work and the output?", "Deepfakes: realistic fakes of real people and events", "More on all of these in Unit 8"])
add("bullets", ["Finally, you remain responsible for what you use.",
 "If you send a generated email, it is your email. If you hand in generated work, it is your name on it.",
 "So be honest about it. Follow the rules of your school or workplace on when A I may be used, and say when you have used it.",
 "Do not paste private or confidential information into a tool unless you know how it will be handled.",
 "And keep learning the skill yourself. A I is most useful to people who can tell whether its answer is any good."],
 ch="You stay responsible", head="You stay responsible",
 items=["What you send or hand in is yours", "Follow the rules, and say when you used AI", "Keep private information out of prompts", "Keep your own skills: you must be able to judge the answer"])
worked(5, "how much checking?", "Four tasks. How much does an error matter?\nHow easy is the result to check?", "(a) Ideas for a party theme\n(b) A summary of an article you have read\n(c) The dose of a medicine\n(d) Historical dates for an essay",
 ["Let's work through an example. Here are four tasks. For each one, how much does an error matter, and how easy is the result to check?",
  "Ideas for a party theme. A summary of an article you have read. The dose of a medicine. And historical dates for an essay."])
add("table", ["We answer the two questions for each task.",
 "Party ideas. An error hardly matters, and you can judge the ideas at once. Use it freely.",
 "A summary of an article you have read. A moderate risk, and easy to check, because you know the article. Use it, and read the result.",
 "A medicine dose. An error could be dangerous, and you cannot check it yourself. Do not rely on A I. Ask a pharmacist or a doctor.",
 "Dates for an essay. An error costs marks, and dates are easy to look up. Use it, and verify every date."],
 ch="Step by step", head="Step by step: stakes, then checking", cols=["Task", "If wrong?", "Easy to check?", "Decision"], widths=[3.4, 2.6, 2.8, 3.8],
 rows=[["Party ideas", "No harm", "Yes", "Use freely"], ["Summary of a read article", "Minor", "Yes", "Use, then read it"], ["Medicine dose", "Dangerous", "No", "Ask a professional"], ["Dates for an essay", "Lost marks", "Yes", "Use, verify each date"]])
tips(["Result: free use, light check, do not rely, verify each fact", "Tip: the higher the stakes, the more you check", "Tip: if you cannot check it, do not depend on it"],
 ["The result: use freely, check lightly, do not rely on it, and verify each fact.",
  "A tip. The higher the stakes, the more you check.",
  "Another tip. If you cannot check an answer, do not depend on it."])
mistakes(["Treating a confident tone as a sign of accuracy", "Copying references without finding the originals", "Using AI for a decision that needs a qualified person"],
 ["Three mistakes to avoid.", "First, treating a confident tone as a sign of accuracy. The tone is always confident.",
  "Second, copying references without finding the originals.",
  "Third, using A I alone for a decision that needs a qualified person."])
practice("An AI gives you a quotation 'from Einstein' for your presentation.\nWhat should you do before using it?",
 "Find the original source. If you cannot find it, do not use the quotation.",
 ["Your turn.", "An A I gives you a quotation, said to be from Einstein, for your presentation. What should you do before using it?", "Pause and think.",
  "Find the original source.", "If you cannot find it, do not use the quotation. Invented quotations are one of the most common hallucinations."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 7 together with one bigger example.", "We'll plan a real task from start to finish: from the first prompt to a checked result."],
 ch="Putting Unit 7 together: a study guide", tag="Putting Unit 7 together", color="#ffd166", title="Making a Study Guide with AI", sub="from the first prompt to a checked result")
add("flow", ["Here is the problem. Maya has a biology test on cell division in three days. She has twelve pages of class notes, and wants a one-page study guide, with a diagram.",
 "We'll go through five steps. Decide what A I should do.",
 "Write the prompt, and give it the source.",
 "Refine the result.",
 "Generate the diagram. And finally, check everything."],
 ch="The problem", head="The problem: a one-page study guide in three days", steps=["1. Choose\nthe task", "2. Prompt\n+ source", "3. Refine", "4. Diagram\n5. Check"], note="12 pages of notes  →  1 page, with a diagram")
add("table", ["Step one. Decide what A I should do, from Lessons 1 and 5.",
 "Summarising twelve pages into one is rewording text that Maya supplies. That is a strength.",
 "Writing practice questions is also a strength.",
 "But stating biology facts from memory is a weakness, and the stakes are her test mark.",
 "So the plan is: the model works only from her notes, and she checks the result against them."],
 ch="Step 1: choose the task", head="Step 1: what should the AI do?", cols=["Job", "Strength or weakness?", "Plan"], widths=[4.2, 4.0, 4.2], last_hl=False,
 rows=[["Summarise her notes", "Strength", "Yes"], ["Write practice questions", "Strength", "Yes"], ["Biology facts from memory", "Weakness", "No: use the notes only"]])
add("table", ["Step two. Write the prompt, from Lessons 3 and 4.",
 "Task: make a study guide on cell division.",
 "Context: for a year nine student, for a test in three days.",
 "Format: one page, with headings, key terms in bold, and five practice questions at the end.",
 "Source: use only the notes pasted below, and tell me if something important seems to be missing. Then she pastes in all twelve pages. This is the open-book approach."],
 ch="Step 2: the prompt and the source", head="Step 2: the prompt", cols=["Part", "What Maya writes"], widths=[2.6, 9.8],
 rows=[["Task", "'Make a study guide on cell division.'"], ["Context", "'For a Year 9 student with a test in three days.'"], ["Format", "'One page, headings, key terms in bold, five practice questions.'"], ["Source", "'Use only the notes below.' + the 12 pages"]])
add("bullets", ["Step three. Refine, from Lesson 3.",
 "The first result is good, but it runs to two pages, and the section on the stages of mitosis is a wall of text.",
 "Maya replies: cut this to one page, and turn the stages of mitosis into a table with one line for each stage.",
 "The second version fits. One more request: make question five harder.",
 "Three rounds, a few minutes, and the guide has the shape she wanted."],
 ch="Step 3: refine", head="Step 3: refine in rounds",
 items=["Round 1: good, but two pages and one dense section", "Reply: 'One page. Put the stages of mitosis in a table.'", "Round 2: fits", "Round 3: 'Make question 5 harder.'"])
add("bullets", ["Step four. The diagram, from Lesson 2.",
 "Maya asks an image generator for: a simple, labelled diagram of the stages of mitosis, flat colours, white background.",
 "The picture looks clean and professional. But look closely at the labels.",
 "Two are misspelled, and one arrow points to the wrong stage. Image models are much better at the look of a diagram than at its correctness.",
 "So she uses the picture without its labels, and writes the labels herself, from her notes."],
 ch="Step 4: the diagram", head="Step 4: generate the diagram, then look closely",
 items=["Prompt: subject, style, background", "Looks professional at first glance", "But: misspelled labels, one arrow wrong", "Fix: keep the picture, write the labels herself"])
add("table", ["Step five. Check, from Lesson 5.",
 "Maya compares every key term and every stage with her notes. One definition has been shortened so much that it is now wrong. She fixes it.",
 "She answers the five practice questions herself, and then checks the model's answers against the notes.",
 "And when her teacher asks, she says plainly that she used A I to condense her own notes.",
 "The result is a one-page guide, in about twenty minutes, that she understands, and can trust."],
 ch="Step 5: check", head="Step 5: check everything", cols=["Check", "What she found"], widths=[5.4, 6.8],
 rows=[["Terms and stages against the notes", "One definition over-shortened: fixed"], ["Practice answers against the notes", "All correct"], ["Diagram labels", "Rewritten by hand"], ["Honesty", "Tells her teacher how she used AI"]])
add("table", ["Here are the key terms from this unit.",
 "Generative A I creates new content: text, images, audio, video or code.",
 "Diffusion generates an image by removing noise, step by step.",
 "A prompt is the request you give a model. A good one has a task, context, a format and examples.",
 "Retrieval-augmented generation gives the model relevant sources to answer from.",
 "A tool is another program the model can call. And a deepfake is a realistic fake of a real person or event."],
 ch="Key terms from Unit 7", head="Key terms from Unit 7", cols=["Term", "Meaning"], widths=[3.6, 8.6],
 rows=[["Generative AI", "Creates new text, images, audio, video or code"], ["Diffusion", "Generates an image by removing noise step by step"], ["Prompt", "Your request: task, context, format, examples"],
       ["RAG", "Retrieve sources first, then answer from them"], ["Tool / agent", "A program the model can call / a model that uses tools in steps"], ["Deepfake", "A realistic fake of a real person or event"]])
add("bullets", ["Here is Unit 7 in four lines.",
 "Generative models learn patterns, and sample new content from them.",
 "Image generators start from noise, and clean it step by step, guided by your words.",
 "A clear prompt, with task, context, format and examples, beats a clever model with a vague one.",
 "Give the model sources, and check its work in proportion to the stakes."],
 ch="Unit 7 in four lines", head="Unit 7 in four lines",
 items=["Generative models learn patterns, then sample new content", "Images: start from noise, denoise step by step", "Clear prompt: task, context, format, examples", "Give sources, and check in proportion to the stakes"])
practice("You need a cover image and three exact statistics for a report.\nWhich should you ask a generative AI for, and what must you check?",
 "The image: check that it looks right and has no odd details.\nThe statistics: get them from the original source, not from memory.",
 ["One last question for you.", "You need a cover image, and three exact statistics, for a report. Which should you ask a generative A I for, and what must you check?",
  "Pause and think.", "The image is a good use. Check that it looks right, and has no odd details.", "The statistics are not. Get them from the original source, not from the model's memory."], a_at=3)
add("outro", ["That's Unit 7. You now know how generative A I works, how to ask it well, and how to check what it gives you.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next up is Unit 8, the last unit of this course: A I, ethics and society."], next="Unit 8: AI, Ethics and Society")

def ins(after_head, kind, say, ch, **k):
    i = next(j for j, x in enumerate(S) if x.get("head") == after_head)
    S.insert(i + 1, dict(kind=kind, say=say, ch=ch, **k))

ins("Your description guides every step", "bullets", ["The same idea of guided generation reaches beyond single pictures.",
 "Video generators produce many frames at once, and must keep them consistent, so that a face in frame one is the same face in frame fifty.",
 "Music and speech generators work on sound, which is also just a long list of numbers.",
 "And image editors use it to change one part of a photo: you mark a region, describe what you want there, and only that region is regenerated.",
 "The data changes, but the recipe is familiar: learn the patterns from examples, then generate something new that fits them."],
 "Beyond single images", head="Beyond single images",
 items=["Video: many frames that must stay consistent", "Speech and music: sound is also a list of numbers", "Editing: regenerate only a marked region", "Same recipe: learn the patterns, then generate"])
ins("Two more techniques", "bullets", ["It also helps to say what you do not want, and to give the model a way out.",
 "If you don't want jargon, say: avoid technical terms.",
 "If you want only what is in your document, say: use only the text below.",
 "And tell it what to do when it is unsure. For example: if the notes do not contain the answer, say so, instead of guessing.",
 "That one sentence removes a great many invented answers."],
 "Limits and a way out", head="Say what to avoid, and give a way out",
 items=["'Avoid technical terms'", "'Use only the text below'", "'If the answer is not in the notes, say so'", "Permission to say 'I don't know' reduces invented answers"])
