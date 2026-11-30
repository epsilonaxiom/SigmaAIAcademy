META = dict(
 slug="intro_ai_u8", course="Intro to AI", unit_no=8, unit="AI, Ethics and Society",
 title="AI Ethics Explained: Bias, Privacy, Deepfakes, Jobs and AI Safety | Intro to AI Unit 8",
 summary="The final unit of Intro to AI looks at how AI affects people. Learn how bias gets into AI systems and how to measure it, what happens to your data and how to protect your privacy, how to spot deepfakes and misinformation, how AI changes jobs task by task, and who is responsible when AI goes wrong, including how new laws sort AI systems by risk. Every lesson is followed by a step-by-step worked example with tips and a practice question, and the video ends with one longer example that reviews a real AI proposal from every angle. No coding or advanced math needed.",
 prev="Intro to AI, Unit 7: Generative AI", next="This is the final unit of Intro to AI",
 tags="AI ethics explained, bias in AI, algorithmic fairness, AI and privacy, deepfakes explained, AI and jobs, AI safety, AI regulation, EU AI Act, responsible AI, intro to AI, artificial intelligence for beginners",
 hashtags="#AIEthics #AI #ResponsibleAI",
 thumb=("INTRO TO AI  ·  UNIT 8", "AI, ETHICS", "AND SOCIETY", "bias, privacy, deepfakes, jobs"),
)
S = []
def add(kind, say, ch=None, **k): S.append(dict(kind=kind, say=say, ch=ch, **k))
def section(n, title, sub, say, ch): add("section", say, ch=ch, tag=f"Lesson {n}", title=title, sub=sub)
def worked(n, title, text, sub, say): add("big", say, ch=f"Worked example: {title}", head=f"Worked example {n}: {title}", text=text, sub=sub, sc=0.8)
def tips(items, say): add("bullets", say, ch="Result and tips", head="Result and tips", items=items)
def mistakes(items, say): add("bullets", say, ch="Common mistakes", head="Common mistakes to avoid", items=items)
def practice(q, a, say, **k): add("practice", say, ch="Your turn", q=q, a=a, **k)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Intro to AI, Unit 8: AI, Ethics and Society. It is the final unit of the course.",
 "So far, you've learned how A I works. Now we ask how it affects people, and how to use it responsibly.",
 "First, you'll see how bias gets into A I systems, and how to measure it.",
 "Then you'll learn what happens to your data, and how to protect your privacy.",
 "You'll learn how to spot deepfakes and misinformation.",
 "You'll see how A I changes work, one task at a time.",
 "And you'll learn who is responsible when A I goes wrong, and how new laws deal with it.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course="Intro to AI", unit="Unit 8: AI, Ethics and Society",
 topics=["1  Bias and fairness", "2  Privacy and data", "3  Deepfakes and misinformation", "4  AI and work", "5  Safety, rules and responsibility"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Bias and Fairness", "when a system works better for some people than for others",
 ["Lesson 1. Bias and fairness.", "An A I system is biased when it works systematically better for some groups of people than for others."], "Lesson 1: Bias and fairness")
add("bullets", ["You might expect a computer to be neutral. But remember Unit 4.",
 "A machine learning model learns from examples, and it learns whatever patterns the examples contain.",
 "The examples come from the real world, and are collected and labelled by people.",
 "If the data is unbalanced, or reflects unfair decisions made in the past, the model learns that too.",
 "It then repeats the pattern, quickly, at scale, and with an air of objectivity."],
 ch="Why AI is not automatically neutral", head="Why a model is not automatically neutral",
 items=["A model learns the patterns in its examples", "Examples come from the real world, chosen by people", "Unbalanced or unfair data gives an unfair model", "The model repeats the pattern at scale"])
add("table", ["Bias gets in through three main doors.",
 "The first is unrepresentative data. If a face recognition system is trained mostly on lighter-skinned faces, it makes more errors on darker-skinned faces. Studies have measured exactly this.",
 "The second is historical data. If a company's past hiring favoured men, a model trained on those decisions learns to favour men.",
 "The third is the choice of target. If we measure health need by past spending on care, we underestimate the needs of people who had less access to care."],
 ch="Three sources of bias", head="Three ways bias gets in", cols=["Source", "Example"], widths=[4.0, 8.4], last_hl=False,
 rows=[["Unrepresentative data", "Face recognition trained mostly on lighter-skinned faces"], ["Historical data", "A hiring model trained on past decisions that favoured men"], ["A poor choice of target", "Using past spending on care to measure health need"]])
add("bullets", ["Notice that leaving out the sensitive feature does not solve the problem.",
 "Suppose we remove gender from the hiring data. The model can still find proxies: other features that are closely linked to it.",
 "A first name. A hobby. A gap in a career.",
 "A postcode can stand in for income, or for ethnic background.",
 "So fairness cannot be assumed. It has to be measured."],
 ch="Proxies", head="Removing a feature is not enough: proxies",
 items=["A proxy is a feature closely linked to a sensitive one", "First name, hobbies, career gaps can reveal gender", "A postcode can stand in for income or background", "Fairness has to be measured, not assumed"])
add("flow", ["How do we measure it? By testing the system separately on each group.",
 "Split the test data by group.",
 "Calculate the error rate for each group, as you did in Unit 4.",
 "Compare the rates. A large gap is a warning sign.",
 "Then fix the cause: collect more data for the group that is poorly served, rebalance the training, or decide not to use the system for that purpose."],
 ch="Measuring fairness", head="How to check a system for bias", steps=["Split the\ntest data\nby group", "Error rate\nfor each\ngroup", "Compare\nthe rates", "Fix the\ncause"], wrap=12)
worked(1, "check a face-unlock system", "A phone's face unlock is tested on two groups.", "Group A: 1,000 attempts, 20 failures.\nGroup B: 200 attempts, 30 failures.\nIs the system fair to both groups?",
 ["Let's work through an example. A phone's face unlock is tested on two groups of users.",
  "Group A made one thousand attempts, with twenty failures. Group B made two hundred attempts, with thirty failures. Is the system fair to both groups?"])
add("table", ["We calculate the error rate for each group, and then overall.",
 "Group A. Twenty out of one thousand is two percent.",
 "Group B. Thirty out of two hundred is fifteen percent.",
 "Overall. Fifty failures out of one thousand two hundred attempts is about four percent.",
 "The overall figure looks fine. But group B is locked out more than seven times as often as group A. Notice also that group B is much smaller in the test, which is a hint about the training data."],
 ch="Step by step", head="Step by step: error rate for each group", cols=["Group", "Failures ÷ attempts", "Error rate"], widths=[3.4, 5.0, 3.6],
 rows=[["A", "20 ÷ 1,000", "2%"], ["B", "30 ÷ 200", "15%"], ["Overall", "50 ÷ 1,200", "about 4%"], ["Gap", "15% compared with 2%", "over 7 times higher"]])
tips(["Result: not fair. Group B fails 15% of the time, group A 2%", "Tip: an overall average can hide a large gap", "Tip: always ask 'accurate for whom?'"],
 ["The result: the system is not fair. Group B fails fifteen percent of the time, and group A only two percent.",
  "A tip. An overall average can hide a large gap between groups.",
  "Another tip. When someone quotes an accuracy figure, ask: accurate for whom?"])
mistakes(["Assuming a computer must be neutral", "Checking only the overall accuracy", "Thinking that removing a sensitive feature removes bias"],
 ["Three mistakes to avoid.", "First, assuming a computer must be neutral.",
  "Second, checking only the overall accuracy.",
  "Third, thinking that removing a sensitive feature removes the bias. Proxies remain."])
practice("A speech recogniser makes errors on 5 of 100 sentences from\nnative speakers, and 12 of 50 from non-native speakers. Compare the error rates.",
 "5 ÷ 100 = 5%.   12 ÷ 50 = 24%.   Almost 5 times higher: a clear gap.",
 ["Your turn.", "A speech recogniser makes errors on five of one hundred sentences from native speakers, and on twelve of fifty sentences from non-native speakers. Compare the error rates.", "Pause and work it out.",
  "Five out of one hundred is five percent. Twelve out of fifty is twenty-four percent.", "That is almost five times higher. A clear gap."], a_at=3)

# ---------------- Lesson 2
section(2, "Privacy and Data", "what happens to information about you",
 ["Lesson 2. Privacy and data.", "A I runs on data, and much of that data is about people. So A I raises old questions about privacy with new force."], "Lesson 2: Privacy and data")
add("table", ["Personal data enters A I systems in three ways.",
 "First, in training. Models are trained on huge collections of text and images, some of which were written by, or show, real people.",
 "Second, in use. What you type into a chatbot, or say to a voice assistant, is sent to a company's computers, and may be stored.",
 "Third, by inference. A system can work out things you never told it. Your shopping can reveal a pregnancy. Your location history can reveal where you live and work."],
 ch="Three ways data enters AI", head="How your data meets AI", cols=["When", "What happens"], widths=[3.0, 9.4], last_hl=False,
 rows=[["In training", "Models learn from text and images that include real people"], ["In use", "What you type or say is sent to a company and may be stored"], ["By inference", "A system works out things you never told it"]])
add("bullets", ["The third one deserves a closer look, because it is special to A I.",
 "Machine learning is very good at finding patterns. That is its purpose.",
 "So harmless-looking data can be combined into something sensitive.",
 "The pages you like can predict your political views. The way you type can identify you.",
 "This means privacy is not only about what you choose to share. It is also about what can be worked out from it."],
 ch="Inference", head="Inference: learning what you never said",
 items=["Machine learning finds patterns: that is its purpose", "Harmless data can combine into something sensitive", "Likes can predict views; typing style can identify you", "Privacy includes what can be worked out about you"])
add("bullets", ["Good practice, and in many countries the law, rests on a few principles.",
 "Consent: people should know what is collected, and agree to it.",
 "Purpose: data collected for one reason should not quietly be used for another.",
 "Minimisation: collect only what is needed, and keep it only as long as needed.",
 "And security: protect it from theft and leaks. Europe's data protection law, the G D P R, is the best-known example, and gives people the right to see and delete their data."],
 ch="Principles of data protection", head="Four principles of data protection",
 items=["Consent: know what is collected, and agree", "Purpose: no quiet reuse for something else", "Minimisation: collect only what is needed", "Security: protect it from theft and leaks"])
add("bullets", ["Here is what that means for you, when you use an A I tool.",
 "Before you paste something in, ask: would I be comfortable if this were stored, or read by a person at the company?",
 "Never enter passwords, bank details or identity numbers.",
 "Be careful with other people's information: a friend's medical problem, a customer list, a classmate's work.",
 "And look at the settings. Many tools let you switch off the use of your conversations for training."],
 ch="Protecting your privacy", head="Protecting privacy when you use AI tools",
 items=["Ask: would I be comfortable if this were stored?", "Never: passwords, bank details, identity numbers", "Take care with other people's information", "Check the settings: you can often opt out of training"])
worked(2, "safe to paste?", "You are using a public chatbot.\nWhich of these is it sensible to paste in?", "(a) A paragraph from a published news article\n(b) Your own essay draft\n(c) A spreadsheet of customers' names and addresses\n(d) A friend's private message about their health",
 ["Let's work through an example. You are using a public chatbot. Which of these is it sensible to paste in?",
  "A paragraph from a published news article. Your own essay draft. A spreadsheet of customers' names and addresses. And a friend's private message about their health."])
add("table", ["For each one we ask two questions. Whose information is it? And how sensitive is it?",
 "The news article is already public. Fine.",
 "The essay draft is your own, and not sensitive. Fine.",
 "The customer spreadsheet is other people's personal data, held by your employer. Do not paste it. Doing so may even break the law.",
 "The friend's message is someone else's, and health information is highly sensitive. Do not paste it. If you need advice, describe the situation in general terms, with no names."],
 ch="Step by step", head="Step by step: whose is it, and how sensitive?", cols=["Item", "Whose?", "Sensitive?", "Paste?"], widths=[4.0, 3.2, 2.8, 2.4],
 rows=[["News article", "Public", "No", "Yes"], ["Your essay draft", "Yours", "No", "Yes"], ["Customer list", "Other people's", "Yes", "No"], ["Friend's health message", "Your friend's", "Very", "No"]])
tips(["Result: (a) and (b) yes; (c) and (d) no", "Tip: other people's data is not yours to share", "Tip: remove names and details, and describe the situation in general terms"],
 ["The result: the article and the essay, yes. The customer list and the friend's message, no.",
  "A tip. Other people's data is not yours to share.",
  "Another tip. You can often get the help you need by removing names and details, and describing the situation in general terms."])
mistakes(["Treating a chatbot like a private diary", "Thinking privacy only covers what you choose to share", "Sharing other people's details without asking them"],
 ["Three mistakes to avoid.", "First, treating a chatbot like a private diary.",
  "Second, thinking privacy only covers what you choose to share. Inference goes further.",
  "Third, sharing other people's details without asking them."])
practice("A fitness app wants your step count, your heart rate,\nand your full contact list. Which request breaks the 'minimisation' principle?",
 "The contact list: a fitness app does not need it to do its job.",
 ["Your turn.", "A fitness app wants your step count, your heart rate, and your full contact list. Which request breaks the minimisation principle?", "Pause and think.",
  "The contact list.", "A fitness app does not need it to do its job."], a_at=3)

# ---------------- Lesson 3
section(3, "Deepfakes and Misinformation", "when seeing is no longer believing",
 ["Lesson 3. Deepfakes and misinformation.", "In Unit 7, you saw that A I can generate realistic text, images, voices and video. That power can also be used to deceive."], "Lesson 3: Deepfakes and misinformation")
add("bullets", ["Let's define the terms.",
 "Misinformation is false or misleading information, whoever made it and for whatever reason.",
 "A deepfake is a realistic image, voice or video, created or altered by A I, that shows a real person saying or doing something they never said or did.",
 "Faking photos is not new. What is new is that it is now cheap, fast, and needs no special skill.",
 "A voice can be copied from a few seconds of audio. A convincing picture takes seconds to make."],
 ch="Definitions", head="Misinformation and deepfakes",
 items=["Misinformation: false or misleading information", "Deepfake: a realistic AI fake of a real person", "Fakes are not new, but now they are cheap and fast", "A voice can be copied from a few seconds of audio"])
add("table", ["The harms come in several forms.",
 "Fraud. A cloned voice phones a relative, or an employee, and asks urgently for money.",
 "Reputation. Fake images or video are used to humiliate or bully someone.",
 "Politics. A fake clip of a candidate appears just before an election, too late to be corrected.",
 "And doubt. Once people know fakes exist, a real recording can be dismissed as fake. Trust in all evidence falls."],
 ch="Harms", head="Four kinds of harm", cols=["Harm", "Example"], widths=[3.0, 9.4], last_hl=False,
 rows=[["Fraud", "A cloned voice asks a relative urgently for money"], ["Reputation", "Fake images used to humiliate or bully"], ["Politics", "A fake clip of a candidate just before an election"], ["Doubt", "Real recordings dismissed as fake"]])
add("bullets", ["Can't we just look closely, and spot the fake?",
 "A few years ago, yes. Hands had six fingers. Text in the background was gibberish.",
 "Those flaws are disappearing fast. Careful looking is no longer a reliable test, and it will get harder.",
 "So the question to ask is changing.",
 "Not: does this look real? But: where did this come from, and who else confirms it?"],
 ch="Why looking closely is not enough", head="Why 'look closely' no longer works",
 items=["Early fakes had obvious flaws", "The flaws are disappearing fast", "Old question: 'does this look real?'", "New question: 'where is it from, and who confirms it?'"])
add("flow", ["Here is a four-step check for anything surprising that you see online.",
 "Stop. Strong emotion, such as anger or shock, is a signal to slow down, not to share.",
 "Check the source. Who posted it first? Is it an account or a site with a track record?",
 "Look for confirmation. If it were true, reliable news organisations would be reporting it too.",
 "And trace it. A reverse image search can show where a picture really came from, and when."],
 ch="Four checks", head="Four checks before you believe or share", steps=["Stop:\nstrong emotion\nis a warning", "Source:\nwho posted\nit first?", "Confirm:\nwho else\nreports it?", "Trace:\nreverse image\nsearch"], wrap=15)
add("bullets", ["Technology and rules are also part of the answer.",
 "Some A I tools add an invisible watermark to what they generate, so that it can be detected later.",
 "Cameras and editing software are starting to attach signed records of where an image came from, and how it was changed.",
 "Platforms increasingly require A I-generated content to be labelled.",
 "None of these is complete. For now, your own habits are the strongest protection. And for phone calls asking for money, agree a family code word, or hang up and call back on a number you know."],
 ch="Technical and social defences", head="Other defences",
 items=["Watermarks in generated content", "Signed records of an image's origin and edits", "Labels on AI-generated content", "For urgent calls: hang up and call back on a known number"])
worked(3, "check a viral image", "A dramatic photo appears in your feed:\na famous landmark on fire. It has 50,000 shares.", "The account was created last week.\nNo news site mentions a fire.\nShould you share it?",
 ["Let's work through an example. A dramatic photo appears in your feed. It shows a famous landmark on fire, and it has fifty thousand shares.",
  "The account that posted it was created last week. No news site mentions a fire. Should you share it?"])
add("table", ["We apply the four checks.",
 "Stop. The picture is shocking. That is the signal to slow down.",
 "Source. The account is one week old, with no history. That is a bad sign.",
 "Confirmation. A fire at a famous landmark would be reported everywhere within minutes. Nobody is reporting it. That is a very bad sign.",
 "Trace. A reverse image search finds no earlier copy, and no photographer. So the conclusion: almost certainly fake. Do not share it."],
 ch="Step by step", head="Step by step: the four checks", cols=["Check", "What we find", "Verdict"], widths=[2.8, 6.4, 3.0],
 rows=[["Stop", "Shocking image", "Slow down"], ["Source", "Account one week old, no history", "Bad sign"], ["Confirm", "No news organisation reports a fire", "Very bad sign"], ["Trace", "No earlier copy, no photographer", "Bad sign"], ["Decision", "Almost certainly fake", "Do not share"]])
tips(["Result: do not share it", "Tip: a share count is not evidence", "Tip: big events are confirmed quickly by many independent sources"],
 ["The result: do not share it.",
  "A tip. The number of shares is not evidence. False stories often spread faster than true ones.",
  "Another tip. Big events are confirmed quickly, by many independent sources. If there is silence, be suspicious."])
mistakes(["Trusting something because it looks real", "Sharing first and checking later", "Deciding that nothing can be trusted any more"],
 ["Three mistakes to avoid.", "First, trusting something because it looks real.",
  "Second, sharing first, and checking later.",
  "Third, the opposite error: deciding that nothing can be trusted any more. Reliable sources still exist, and checking still works."])
practice("You get a voice message that sounds exactly like a relative:\n'I'm in trouble, send money now, don't call me back.' What should you do?",
 "Do not send money. Call them back on the number you already have.",
 ["Your turn.", "You get a voice message that sounds exactly like a relative. It says: I'm in trouble, send money now, and don't call me back. What should you do?", "Pause and think.",
  "Do not send money.", "Call them back, on the number you already have. Urgency, and a request not to check, are the marks of a scam."], a_at=3)

# ---------------- Lesson 4
section(4, "AI and Work", "jobs are bundles of tasks",
 ["Lesson 4. A I and work.", "Will A I take people's jobs? The honest answer is more interesting than yes or no."], "Lesson 4: AI and work")
add("bullets", ["The most useful idea is this: a job is a bundle of tasks.",
 "A nurse takes measurements, gives medicines, writes up notes, comforts patients, and spots when something is wrong.",
 "A I does not replace a job in one piece. It automates or speeds up particular tasks.",
 "Writing up notes may be done largely by A I. Comforting a frightened patient will not.",
 "So the better question is not, which jobs will go? It is, which tasks will change, and what will people do with the time?"],
 ch="Jobs are bundles of tasks", head="A job is a bundle of tasks",
 items=["A nurse: measure, medicate, write notes, comfort, notice", "AI changes tasks, not whole jobs at once", "Notes: largely automatable. Comfort: not", "Ask: which tasks will change?"])
add("compare", ["Which tasks are most affected?",
 "Tasks that are routine and follow a pattern.",
 "Tasks done entirely on a screen, with text, numbers or images.",
 "And tasks where a first draft is useful, and errors are easy to catch.",
 "Tasks are less affected when they need hands and movement in a messy, real place, like plumbing.",
 "When they depend on trust and human relationships, like teaching a class or caring for a patient.",
 "Or when someone must take responsibility for a serious decision."],
 ch="Which tasks are affected", head="Which tasks are affected most?",
 left=dict(title="More affected", items=["Routine, pattern-following", "Entirely on a screen", "A first draft helps; errors are easy to catch"]),
 right=dict(title="Less affected", items=["Physical work in messy, real places", "Trust and human relationships", "Responsibility for serious decisions"]))
add("bullets", ["History gives some perspective.",
 "Cash machines were expected to end the job of bank teller. For decades, the number of tellers did not fall. Branches became cheaper to run, banks opened more of them, and tellers moved to advising customers.",
 "Spreadsheets removed much of the work of book-keeping clerks, and created far more work for analysts.",
 "But the changes were real, and painful for some. New jobs are not always in the same place, or for the same people.",
 "So the fair summary is: some jobs shrink, many change, and new ones appear. Nobody knows the exact balance."],
 ch="Lessons from history", head="What history suggests",
 items=["Cash machines changed the bank teller's job, slowly", "Spreadsheets: fewer clerks, more analysts", "Change is real and uneven", "Some jobs shrink, many change, new ones appear"])
add("bullets", ["What can you do about it? Four things are worth building.",
 "Learn to use A I tools well. This course is a start. People who can direct and check A I are more valuable than people who cannot.",
 "Keep real knowledge of your subject. You cannot check an answer in a field you don't understand.",
 "Build the human skills: explaining, listening, working in a team, judging what matters.",
 "And keep learning. The tools will change again, so the habit of learning matters more than any single tool."],
 ch="Skills that last", head="Skills that keep their value",
 items=["Using AI tools well: directing and checking", "Real knowledge of your subject", "Human skills: explaining, listening, judging", "The habit of learning"])
worked(4, "a teacher's week", "A teacher works 40 hours a week:\nteaching 18,  planning 10,  marking quizzes 8,  meeting parents 4.", "AI tools save 30% of planning time and 50% of quiz marking,\nand nothing on teaching or meetings.\nHow many hours are saved? What share of the week?",
 ["Let's work through an example. A teacher works forty hours a week. Eighteen hours of teaching, ten of planning, eight of marking quizzes, and four of meeting parents.",
  "A I tools save thirty percent of the planning time, and fifty percent of the quiz marking, and nothing on teaching or meetings. How many hours are saved? And what share of the week is that?"])
add("table", ["We take one task at a time.",
 "Teaching. Eighteen hours, nothing saved.",
 "Planning. Thirty percent of ten hours is three hours saved.",
 "Marking quizzes. Fifty percent of eight hours is four hours saved.",
 "Meeting parents. Four hours, nothing saved.",
 "In total, seven hours are saved, out of forty. That is seventeen and a half percent of the week."],
 ch="Step by step", head="Step by step: one task at a time", cols=["Task", "Hours", "Saving", "Hours saved"], widths=[3.8, 2.2, 3.0, 3.2],
 rows=[["Teaching", "18", "0%", "0"], ["Planning", "10", "30%", "3"], ["Marking quizzes", "8", "50%", "4"], ["Meeting parents", "4", "0%", "0"], ["Total", "40", "7 ÷ 40", "7 hours = 17.5%"]])
tips(["Result: 7 hours saved, 17.5% of the week", "The job is changed, not replaced", "Tip: analyse a job task by task, not as a whole"],
 ["The result: seven hours saved, which is seventeen and a half percent of the week.",
  "Notice what that means. The job is changed, not replaced. The teacher still has to check the plans and the marks, and the seven hours can go to students who need help.",
  "The tip. Analyse a job task by task, not as a whole."])
mistakes(["Asking only 'will this job disappear?'", "Assuming time saved means a job lost", "Thinking no skills are worth learning any more"],
 ["Three mistakes to avoid.", "First, asking only whether a job will disappear.",
  "Second, assuming that time saved means a job lost.",
  "Third, thinking that no skills are worth learning any more. Knowledge and judgement matter more, not less."])
practice("Which task in a doctor's day is AI most likely to speed up:\n(a) examining a patient, (b) writing up notes, (c) giving bad news?",
 "(b): routine, on a screen, and easy for the doctor to check.",
 ["Your turn.", "Which task in a doctor's day is A I most likely to speed up: examining a patient, writing up notes, or giving bad news?", "Pause and think.",
  "Writing up notes.", "It is routine, done on a screen, and easy for the doctor to check."], a_at=3)

# ---------------- Lesson 5
section(5, "Safety, Rules and Responsibility", "who answers when AI goes wrong?",
 ["Lesson 5. Safety, rules and responsibility.", "A I systems make mistakes. The question is how we limit the harm, and who answers for it."], "Lesson 5: Safety, rules and responsibility")
add("bullets", ["Start with a principle. An A I system is a tool. It cannot be held responsible.",
 "Responsibility stays with people and organisations.",
 "The developer, who built and tested the system.",
 "The organisation that chose to use it for a particular purpose.",
 "And the person who acts on its output. The computer said so, is never a complete answer."],
 ch="Accountability", head="Accountability: people answer, not the tool",
 items=["An AI system cannot be held responsible", "The developer who built and tested it", "The organisation that chose to use it", "The person who acts on its output"])
add("table", ["Trustworthy systems are usually built around four practices.",
 "Testing before release, including on the groups and situations where failure is most likely.",
 "Transparency. People should be told when they are dealing with an A I, and when it has affected a decision about them.",
 "Human oversight. For serious decisions, a person with the knowledge and the authority to overrule the system must be involved.",
 "And a way to appeal. If a decision goes against you, you should be able to ask for an explanation, and a human review."],
 ch="Four practices", head="Four practices for trustworthy AI", cols=["Practice", "What it means"], widths=[3.6, 8.8], last_hl=False,
 rows=[["Testing", "Tried before release, including on likely failures"], ["Transparency", "People are told when AI is involved"], ["Human oversight", "A person can overrule the system"], ["Appeal", "You can ask for an explanation and a human review"]])
add("bullets", ["One problem makes all of this harder. Large neural networks are difficult to explain.",
 "In Unit 3, a rule-based system could show exactly which rules led to its answer.",
 "A neural network has billions of weights, and no single one means anything on its own. This is called the black box problem.",
 "Researchers are making progress on looking inside these models, but the work is far from finished.",
 "So for decisions that seriously affect people, a simpler model that can be explained is sometimes the better choice."],
 ch="The black box problem", head="The black box problem",
 items=["Rule-based systems can show their reasoning", "Neural networks: billions of weights, hard to explain", "Research on looking inside models is under way", "For serious decisions, explainable can beat accurate"])
add("table", ["Governments have begun to pass laws. The European Union's A I Act, passed in two thousand and twenty-four, sorts systems by risk.",
 "Unacceptable risk: banned. For example, governments scoring citizens on their behaviour.",
 "High risk: allowed, with strict duties to test, document and keep a human in charge. For example, systems used in hiring, education, medicine or policing.",
 "Limited risk: must be transparent. A chatbot has to say that it is a machine, and deepfakes have to be labelled.",
 "Minimal risk: no special rules. Spam filters, and A I in video games. Other countries are taking different routes, but the idea of matching the rules to the risk is widely shared."],
 ch="Rules by risk level", head="Rules matched to risk: the EU AI Act", cols=["Risk level", "Rule", "Example"], widths=[2.8, 4.4, 5.2], last_hl=False,
 rows=[["Unacceptable", "Banned", "Governments scoring citizens' behaviour"], ["High", "Strict duties, human in charge", "Hiring, education, medicine, policing"], ["Limited", "Must be transparent", "Chatbots, labelled deepfakes"], ["Minimal", "No special rules", "Spam filters, video games"]])
add("bullets", ["Finally, a look further ahead.",
 "A I systems are becoming more capable, and are being given more independence, as agents that act for us.",
 "A field called A I safety studies how to make sure that such systems do what people actually intend, and keep doing so as they become more powerful.",
 "The difficulty has a name: the alignment problem. A system pursues the goal it was given, which may not be quite the goal we meant.",
 "Experts disagree about how large the long-term risks are. But there is wide agreement that capability and safety have to advance together."],
 ch="AI safety and alignment", head="Looking ahead: AI safety",
 items=["Systems are gaining capability and independence", "AI safety: do systems do what people intend?", "The alignment problem: the given goal vs the meant goal", "Capability and safety must advance together"])
worked(5, "sort by risk", "Four AI systems. Which risk level is each one?", "(a) A spam filter\n(b) A customer-service chatbot\n(c) Software that ranks job applicants\n(d) A government system that scores citizens' behaviour",
 ["Let's work through an example. Here are four A I systems. Which risk level does each one belong to?",
  "A spam filter. A customer-service chatbot. Software that ranks job applicants. And a government system that scores citizens' behaviour."])
add("table", ["For each one we ask: how seriously can it affect a person's life?",
 "A spam filter. At worst, an email goes to the wrong folder. Minimal risk, and no special rules.",
 "A customer-service chatbot. People could be misled about who they are talking to. Limited risk. It must say that it is an A I.",
 "Ranking job applicants. It affects someone's livelihood, and you saw in Lesson 1 how bias gets in. High risk. It must be tested, documented, and overseen by a person.",
 "Scoring citizens' behaviour. It threatens basic rights. Unacceptable risk. Banned."],
 ch="Step by step", head="Step by step: how seriously can it affect a life?", cols=["System", "Possible harm", "Risk level"], widths=[4.0, 5.0, 3.2],
 rows=[["Spam filter", "An email in the wrong folder", "Minimal"], ["Service chatbot", "Misled about talking to a machine", "Limited"], ["Ranking job applicants", "Unfair loss of a livelihood", "High"], ["Scoring citizens", "A threat to basic rights", "Unacceptable"]])
tips(["Result: minimal, limited, high, unacceptable", "Tip: the greater the possible harm, the stricter the rules", "Tip: the same technology can sit at different levels, depending on its use"],
 ["The result: minimal, limited, high and unacceptable.",
  "A tip. The greater the possible harm to a person, the stricter the rules.",
  "Another tip. The same technology can sit at different levels, depending on how it is used. Face recognition to unlock your own phone is one thing. Face recognition to track people in the street is another."])
mistakes(["Blaming 'the algorithm' as if no person were responsible", "Thinking all AI needs the same rules", "Leaving a serious decision entirely to a system"],
 ["Three mistakes to avoid.", "First, blaming the algorithm, as if no person were responsible.",
  "Second, thinking all A I needs the same rules.",
  "Third, leaving a serious decision entirely to a system, with no human who can overrule it."])
practice("A bank uses AI to decide who gets a loan. A customer is refused.\nName two things the customer should be able to ask for.",
 "An explanation of the decision, and a review by a person.",
 ["Your turn.", "A bank uses A I to decide who gets a loan. A customer is refused. Name two things the customer should be able to ask for.", "Pause and think.",
  "An explanation of the decision.", "And a review by a person. Those are transparency, and the right to appeal."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 8 together with one bigger example.", "We'll review a real proposal from every angle in this unit."],
 ch="Putting Unit 8 together: reviewing a proposal", tag="Putting Unit 8 together", color="#ffd166", title="Reviewing an AI Proposal", sub="one system, five questions")
add("flow", ["Here is the problem. A school wants to buy an A I system that predicts which students are at risk of failing, so that teachers can offer help early. It would be trained on five years of the school's records.",
 "You are on the committee that must decide. We'll ask five questions. Is it fair?",
 "Is the data handled properly?",
 "Who is affected, and how seriously?",
 "And who is in charge, and can decisions be challenged? Then we'll decide."],
 ch="The problem", head="The problem: an 'at risk of failing' predictor", steps=["1. Fair?", "2. Data?", "3. Stakes?", "4. Oversight?\n5. Decide"], note="Trained on five years of school records")
add("table", ["Question one. Is it fair? From Lesson 1.",
 "The supplier reports that the system is ninety percent accurate overall. We ask: accurate for whom?",
 "Tested by group, it wrongly flags four percent of students in general, but sixteen percent of students who joined the school recently from abroad.",
 "Their early marks were low while they were learning the language, and the model has learned that pattern from the historical data.",
 "So before any use, this gap has to be fixed, and the system re-tested."],
 ch="Question 1: fairness", head="Question 1: is it fair?", cols=["Group", "Wrongly flagged"], widths=[7.0, 4.0],
 rows=[["All students", "4%"], ["Students who recently joined from abroad", "16%"], ["Gap", "4 times higher"]])
add("bullets", ["Question two. Is the data handled properly? From Lesson 2.",
 "The system wants marks and attendance. That fits the purpose.",
 "It also wants home postcode, and family income. Those are not needed to offer extra help, and they are proxies for background.",
 "So we apply minimisation: marks and attendance only.",
 "And we require consent and security. Families are told what is used, and the records stay on the school's own systems."],
 ch="Question 2: data", head="Question 2: is the data handled properly?",
 items=["Marks and attendance: fit the purpose", "Postcode and family income: not needed, and proxies", "Minimise: marks and attendance only", "Tell families; keep records on school systems"])
add("bullets", ["Question three. Who is affected, and how seriously? From Lessons 4 and 5.",
 "Education is on the high-risk list. A label of, at risk, can change how a student is treated, and how they see themselves.",
 "Used well, the flag leads to an offer of extra help. That is a benefit.",
 "Used badly, it leads to lower expectations, or to being moved to an easier class. That is a harm.",
 "So the same prediction can help or hurt. Everything depends on what people do with it."],
 ch="Question 3: stakes", head="Question 3: who is affected, and how seriously?",
 items=["Education: a high-risk use", "A label can change how a student is treated", "Used well: an early offer of help", "Used badly: lower expectations"])
add("table", ["Question four. Who is in charge, and can decisions be challenged? From Lesson 5.",
 "Human oversight. The system only suggests. A teacher who knows the student decides whether to act.",
 "Transparency. Students and parents are told that the system exists, and when it has flagged them.",
 "Appeal. A family can ask why, and can ask for the flag to be removed.",
 "Accountability. A named member of staff is responsible, and reviews the error rates by group every term."],
 ch="Question 4: oversight", head="Question 4: who is in charge?", cols=["Practice", "In this school"], widths=[3.6, 8.8],
 rows=[["Human oversight", "The system suggests; a teacher decides"], ["Transparency", "Families are told when a student is flagged"], ["Appeal", "A family can ask why, and have a flag removed"], ["Accountability", "A named person reviews error rates every term"]])
add("bullets", ["Question five. The decision.",
 "The committee does not say a simple yes or no. It says: yes, with conditions.",
 "Fix the gap for students who recently arrived, and re-test. Use marks and attendance only.",
 "Use the flag only to offer help, never to limit a student's choices. Keep a teacher in charge, tell families, and review it every term.",
 "That is what responsible use of A I usually looks like. Not a ban, and not blind trust, but clear conditions, and people who remain accountable."],
 ch="Question 5: the decision", head="Question 5: the decision",
 items=["Yes, with conditions", "Fix the fairness gap and re-test; minimal data", "Use only to offer help; a teacher decides", "Tell families; review every term"])
add("table", ["Here are the key terms from this unit.",
 "Bias: a system works systematically better for some groups than for others.",
 "A proxy: a feature that stands in for a sensitive one.",
 "Data minimisation: collect only what is needed.",
 "A deepfake: a realistic A I fake of a real person.",
 "Human oversight: a person can overrule the system. And the alignment problem: making sure a system pursues the goal we actually meant."],
 ch="Key terms from Unit 8", head="Key terms from Unit 8", cols=["Term", "Meaning"], widths=[3.6, 8.6],
 rows=[["Bias", "Works systematically better for some groups than others"], ["Proxy", "A feature that stands in for a sensitive one"], ["Data minimisation", "Collect only what is needed"],
       ["Deepfake", "A realistic AI fake of a real person"], ["Human oversight", "A person can overrule the system"], ["Alignment problem", "Making a system pursue the goal we actually meant"]])
add("bullets", ["Here is Unit 8 in four lines.",
 "A I learns from data, so it can repeat the unfairness in that data. Measure it, group by group.",
 "Protect personal data, and check before you believe or share.",
 "A I changes tasks more than it replaces whole jobs.",
 "People stay responsible. The greater the possible harm, the stronger the safeguards must be."],
 ch="Unit 8 in four lines", head="Unit 8 in four lines",
 items=["Measure fairness group by group", "Protect data; check before you believe or share", "AI changes tasks more than whole jobs", "People stay responsible; safeguards match the risk"])
practice("A city wants AI cameras that fine drivers automatically.\nName one fairness check and one safeguard you would ask for.",
 "Fairness: compare error rates across vehicle types, areas and lighting.\nSafeguard: a person reviews each fine, and drivers can appeal.",
 ["One last question for you.", "A city wants A I cameras that fine drivers automatically. Name one fairness check, and one safeguard, that you would ask for.",
  "Pause and think.", "For fairness, compare the error rates across different vehicles, areas and lighting conditions.", "As a safeguard, a person reviews each fine, and drivers can appeal."], a_at=3)
add("table", ["That completes Intro to A I. Here is the whole course on one page.",
 "Units 1 to 3: what A I is, how it searches for solutions, and how it reasons with logic and probability.",
 "Units 4 and 5: how machines learn from data, and how neural networks work.",
 "Units 6 and 7: how A I handles language, and how generative A I creates text and images.",
 "And Unit 8: how to use all of it fairly, safely and responsibly. You now have a solid map of the whole field."],
 ch="The whole course on one page", head="Intro to AI: the whole course", cols=["Units", "What you learned"], widths=[2.4, 10.0], last_hl=False,
 rows=[["1 to 3", "What AI is; search; logic and probability"], ["4 and 5", "Machine learning; neural networks"], ["6 and 7", "AI and language; generative AI"], ["8", "Ethics, society and responsible use"]])
add("outro", ["Congratulations. You have finished Intro to A I.",
 "For more courses like this one, subscribe to Sigma AI Academy.",
 "Thanks for learning with us."], next="Intro to AI: full course")
