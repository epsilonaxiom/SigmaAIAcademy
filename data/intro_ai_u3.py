META = dict(
 slug="intro_ai_u3", course="Intro to AI", unit_no=3, unit="Knowledge, Logic and Uncertainty",
 title="How AI Reasons: Logic, Rules, Probability and Bayes' Rule Explained | Intro to AI Unit 3",
 summary="See how an AI can reason from what it knows. Learn how facts and rules are stored in a knowledge base, how logic combines statements with AND, OR, NOT and if-then, how expert systems chain rules to reach new conclusions, how probability measures uncertainty, and how Bayes' rule updates a belief when new evidence arrives. Every lesson is followed by a step-by-step worked example with tips and a practice question, and the video ends with one longer example that builds a small spam filter. No coding or advanced math needed.",
 prev="Intro to AI, Unit 2: Solving Problems with Search", next="Intro to AI, Unit 4: Machine Learning",
 tags="AI logic, knowledge representation, expert systems, inference, probability for AI, Bayes rule, Bayes theorem explained, intro to AI, artificial intelligence for beginners",
 hashtags="#AI #ArtificialIntelligence #BayesTheorem",
 thumb=("INTRO TO AI  ·  UNIT 3", "LOGIC", "RULES · PROBABILITY · BAYES", "how AI reasons"),
)
S = []
def add(kind, say, ch=None, **k): S.append(dict(kind=kind, say=say, ch=ch, **k))
def section(n, title, sub, say, ch): add("section", say, ch=ch, tag=f"Lesson {n}", title=title, sub=sub)
def worked(n, title, text, sub, say): add("big", say, ch=f"Worked example: {title}", head=f"Worked example {n}: {title}", text=text, sub=sub, sc=0.8)
def tips(items, say): add("bullets", say, ch="Result and tips", head="Result and tips", items=items)
def mistakes(items, say): add("bullets", say, ch="Common mistakes", head="Common mistakes to avoid", items=items)
def practice(q, a, say, **k): add("practice", say, ch="Your turn", q=q, a=a, **k)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Intro to AI, Unit 3: Knowledge, Logic and Uncertainty.",
 "In Unit 2, an AI searched for a route. In this unit, an AI thinks with what it knows.",
 "First, you'll see how knowledge is stored as facts and rules.",
 "Then you'll learn the logic that joins statements together: and, or, not, and if-then.",
 "You'll see how a program chains rules to reach new conclusions, the idea behind expert systems.",
 "Then we face the real world, where things are uncertain, and measure that with probability.",
 "And you'll learn Bayes' rule, the way to update a belief when new evidence arrives.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course="Intro to AI", unit="Unit 3: Knowledge, Logic and Uncertainty",
 topics=["1  Facts, rules and knowledge bases", "2  Logic: AND, OR, NOT, IF-THEN", "3  Inference and expert systems", "4  Probability: measuring uncertainty", "5  Bayes' rule: updating beliefs"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Facts, Rules and Knowledge Bases", "how an AI stores what it knows",
 ["Lesson 1. Facts, rules and knowledge bases.", "To reason about the world, an AI first needs some knowledge of it, written in a form a computer can use."], "Lesson 1: Facts, rules and knowledge bases")
add("bullets", ["Knowledge comes in two basic kinds.",
 "A fact is a statement that is simply true. For example: Tweety is a bird. Or: Paris is the capital of France.",
 "A rule connects facts. It says: if this is true, then that is true. For example: if something is a bird, then it has feathers.",
 "A collection of facts and rules is called a knowledge base.",
 "The key idea is that the knowledge is kept separate from the program that uses it. You can add a new rule without rewriting the program."],
 ch="Facts and rules", head="Two kinds of knowledge",
 items=["Fact: a statement that is true (Tweety is a bird)", "Rule: IF something is true THEN something else is true", "Knowledge base: a collection of facts and rules", "Knowledge is kept separate from the program that uses it"])
add("table", ["Here is a tiny knowledge base about animals.",
 "It holds two facts: Tweety is a bird, and Rex is a dog.",
 "And it holds two rules. If X is a bird, then X has feathers. And if X is a dog, then X is a mammal.",
 "The letter X is a placeholder. The rule works for any animal we put in its place.",
 "From just these four lines, a program can answer questions nobody typed in, such as: does Tweety have feathers?"],
 ch="A tiny knowledge base", head="A tiny knowledge base", cols=["Kind", "Statement"], widths=[2.6, 9.4], last_hl=False,
 rows=[["Fact", "Tweety is a bird"], ["Fact", "Rex is a dog"], ["Rule", "IF X is a bird THEN X has feathers"], ["Rule", "IF X is a dog THEN X is a mammal"]])
add("compare", ["Why not just write ordinary sentences? Because human language is full of traps for a computer.",
 "Ordinary language is ambiguous. I saw a man with a telescope. Who has the telescope?",
 "It leaves things out. We say birds fly, and silently skip penguins.",
 "And it is hard to check automatically.",
 "A formal representation has exactly one meaning for each statement.",
 "Everything needed must be written down.",
 "And a program can check it and combine it, step by step, with no guessing."],
 ch="Why a formal language", head="Why AI needs a formal language",
 left=dict(title="Everyday language", items=["Ambiguous: one sentence, many meanings", "Leaves things unsaid", "Hard for a program to check"]),
 right=dict(title="Formal representation", items=["One exact meaning", "Everything is written down", "A program can check and combine it"]))
add("bullets", ["Knowledge bases are all around you.",
 "A search engine keeps a knowledge graph: billions of facts, linking people, places and things.",
 "A tax program holds thousands of rules written by tax experts.",
 "A medical system stores facts about drugs, and rules about which drugs must not be mixed.",
 "In each case, experts supply the knowledge, and the program does the reasoning."],
 ch="Knowledge bases in real life", head="Knowledge bases in real life",
 items=["Search engines: knowledge graphs with billions of facts", "Tax software: thousands of expert-written rules", "Medicine: which drugs must not be combined", "Experts supply the knowledge; the program reasons"])
worked(1, "build a knowledge base", "Write a knowledge base for a library:\nwho may borrow which books?", "Members may borrow books. Reference books never leave the building.\nAna is a member. The atlas is a reference book.",
 ["Let's work through an example. We'll write a small knowledge base for a library.",
  "Members may borrow books. But reference books never leave the building. Ana is a member, and the atlas is a reference book."])
add("table", ["We sort each sentence into a fact or a rule.",
 "Ana is a member. That is a fact about one person.",
 "The atlas is a reference book. Another fact.",
 "Members may borrow books. That applies to everyone and everything, so it is a rule: if P is a member, and B is not a reference book, then P may borrow B.",
 "Notice we folded the exception into the rule. That is how we stop the atlas from leaving."],
 ch="Step by step", head="Step by step: sort into facts and rules", cols=["Sentence", "Kind", "Written formally"], widths=[3.9, 1.3, 7.0], last_hl=False,
 rows=[["Ana is a member", "Fact", "member(Ana)"], ["The atlas is a reference book", "Fact", "reference(atlas)"], ["Members borrow non-reference books", "Rule", "IF member(P) AND NOT reference(B) THEN may_borrow(P, B)"]])
tips(["Result: 2 facts and 1 rule answer 'May Ana borrow the atlas?' with No", "Tip: a statement about one named thing is a fact", "Tip: words like 'all', 'every' or 'whenever' signal a rule"],
 ["The result: two facts and one rule. Together they answer the question, may Ana borrow the atlas? The answer is no.",
  "A tip. A statement about one named thing is usually a fact.",
  "Another tip. Words like all, every, or whenever usually signal a rule."])
mistakes(["Hiding an exception in your head instead of writing it down", "Writing a rule for something that is true only once", "Using two different names for the same thing"],
 ["Three mistakes to avoid.", "First, keeping an exception in your head instead of writing it down. The computer knows only what is in the knowledge base.",
  "Second, writing a rule for something that is true only once. That is a fact.",
  "Third, using two names for the same thing, such as atlas in one place and map book in another. The program will treat them as different."])
practice("Fact or rule?\n(a) Every square has four sides.   (b) This shape is a square.",
 "(a) is a rule: IF X is a square THEN X has four sides.\n(b) is a fact about one shape.",
 ["Your turn.", "Fact or rule? A: every square has four sides. B: this shape is a square.", "Pause and decide.",
  "A is a rule, because it covers every square.", "B is a fact about one particular shape."], a_at=3)

# ---------------- Lesson 2
section(2, "Logic: AND, OR, NOT, IF-THEN", "joining statements together",
 ["Lesson 2. Logic.", "Logic is the grammar of reasoning. It tells us exactly when a combined statement is true."], "Lesson 2: Logic: AND, OR, NOT, IF-THEN")
add("bullets", ["Logic starts with propositions. A proposition is a statement that is either true or false.",
 "It is raining. That is a proposition.",
 "The door is locked. Also a proposition.",
 "A question, like is it raining, or a command, like close the door, is not a proposition, because it cannot be true or false.",
 "We often give each proposition a short letter, such as R for it is raining."],
 ch="Propositions", head="Propositions: statements that are true or false",
 items=["'It is raining' is a proposition", "'The door is locked' is a proposition", "Questions and commands are not", "Short names: R = it is raining"])
add("table", ["Three small words join propositions together.",
 "A and B is true only when both are true.",
 "A or B is true when at least one is true. In logic, or includes the case where both are true.",
 "Not A flips the value. If A is true, not A is false."],
 ch="AND, OR, NOT", head="The three connectives", cols=["Connective", "True when...", "Example"], widths=[2.6, 4.6, 5.0], last_hl=False,
 rows=[["A AND B", "both are true", "raining AND cold"], ["A OR B", "at least one is true", "raining OR snowing"], ["NOT A", "A is false", "NOT raining"]])
add("table", ["A truth table lists every possible case. Here it is for two propositions, A and B.",
 "When both are true, and is true, and or is true.",
 "When A is true and B is false, and is false, but or is still true.",
 "The same when A is false and B is true.",
 "When both are false, and is false, and or is false."],
 ch="Truth tables", head="Truth table: every possible case", cols=["A", "B", "A AND B", "A OR B"], widths=[2.4, 2.4, 3.4, 3.4], last_hl=False,
 rows=[["true", "true", "true", "true"], ["true", "false", "false", "true"], ["false", "true", "false", "true"], ["false", "false", "false", "false"]])
add("bullets", ["The fourth connective is if-then. It is the shape of every rule.",
 "If it is raining, then the ground is wet.",
 "The if part is called the condition. The then part is called the conclusion.",
 "An if-then statement makes a promise: whenever the condition is true, the conclusion is true as well.",
 "It says nothing about what happens when the condition is false. The ground can be wet for another reason, such as a sprinkler."],
 ch="IF-THEN", head="IF-THEN: the shape of a rule",
 items=["IF it is raining THEN the ground is wet", "IF part: the condition.   THEN part: the conclusion", "Promise: condition true means conclusion true", "It says nothing when the condition is false"])
add("bullets", ["Logic is not just theory. Every computer is built from it.",
 "Inside a processor chip are billions of tiny switches, grouped into logic gates: and gates, or gates and not gates.",
 "Every search filter you use is logic: shoes and size nine and not red.",
 "And every if statement in every program is an if-then rule.",
 "So when an AI reasons with logic, it is using the native language of the machine."],
 ch="Logic inside every computer", head="Logic is inside every computer",
 items=["Processor chips: billions of AND, OR and NOT gates", "Search filters: shoes AND size 9 AND NOT red", "Every 'if' in a program is an IF-THEN rule"])
worked(2, "evaluate a rule", "IF (door is open AND alarm is armed) OR smoke is detected\nTHEN the siren sounds", "Tonight: the door is open, the alarm is NOT armed, and there is no smoke.\nDoes the siren sound?",
 ["Let's work through an example. A home alarm has this rule. If the door is open and the alarm is armed, or smoke is detected, then the siren sounds.",
  "Tonight, the door is open, the alarm is not armed, and there is no smoke. Does the siren sound?"])
add("table", ["We work from the inside out.",
 "Door is open: true. Alarm is armed: false. Smoke: false.",
 "First the brackets. Door open and armed is true and false, which is false.",
 "Then the or. False or smoke is false or false, which is false.",
 "The condition is false, so the rule does not fire. The siren stays silent."],
 ch="Step by step", head="Step by step: work from the inside out", cols=["Step", "Expression", "Value"], widths=[1.8, 7.0, 3.4],
 rows=[["1", "open = true,  armed = false,  smoke = false", "given"], ["2", "open AND armed  =  true AND false", "false"], ["3", "false OR smoke  =  false OR false", "false"], ["4", "Condition is false, so the rule does not fire", "no siren"]])
tips(["Result: the siren does not sound", "Tip: brackets first, exactly as in arithmetic", "Tip: write true or false under each part before combining"],
 ["The result: the siren does not sound.",
  "A tip. Do the brackets first, exactly as you would in arithmetic.",
  "Another tip. Write true or false under each small part before you combine them. It prevents slips."])
mistakes(["Reading OR as 'one or the other, but not both'", "Running IF-THEN backwards: wet ground does not prove rain", "Forgetting that NOT applies only to what follows it"],
 ["Three mistakes to avoid.", "First, reading or as one or the other but not both. In logic, or is true when both are true.",
  "Second, running an if-then rule backwards. If it rains, the ground is wet. But wet ground does not prove it rained.",
  "Third, forgetting that not applies only to the thing right after it. Use brackets to make it cover more."])
practice("A = true,  B = false,  C = true.\nWhat is  (A OR B) AND NOT C ?",
 "A OR B = true.   NOT C = false.   true AND false = false.",
 ["Your turn.", "A is true, B is false, and C is true. What is: A or B, and not C?", "Pause and work it out.",
  "A or B is true. Not C is false.", "True and false gives false."], a_at=3)

# ---------------- Lesson 3
section(3, "Inference and Expert Systems", "getting new facts from old ones",
 ["Lesson 3. Inference and expert systems.", "A knowledge base becomes powerful when a program can draw new conclusions from it. That process is called inference."], "Lesson 3: Inference and expert systems")
add("flow", ["The most basic step of inference has three parts.",
 "We know a fact: Tweety is a bird.",
 "We know a rule: if X is a bird, then X has feathers.",
 "So we may conclude a new fact: Tweety has feathers.",
 "Nobody typed that fact in. The program worked it out. Logicians call this step modus ponens."],
 ch="One step of inference", head="One step of inference", steps=["Fact:\nTweety is a bird", "Rule:\nIF bird THEN feathers", "New fact:\nTweety has feathers"], note="The new fact was never typed in: the program derived it")
add("bullets", ["The real power comes from chaining. A new fact can trigger another rule, which gives another new fact.",
 "This is called forward chaining. Start from the facts, and keep firing rules until nothing new appears.",
 "The opposite is backward chaining. Start from a question, and work backwards to see which facts would prove it.",
 "Forward chaining suits monitoring: here is the data, what follows?",
 "Backward chaining suits diagnosis: is it this fault? What would I need to check?"],
 ch="Chaining rules", head="Chaining rules together",
 items=["Forward chaining: from facts, fire rules until nothing is new", "Backward chaining: from a question, work back to the facts", "Forward: 'here is the data, what follows?'", "Backward: 'is it this? what must I check?'"])
add("flow", ["A program built this way is called an expert system. It has three parts.",
 "The knowledge base holds the facts and rules, collected from human experts.",
 "The inference engine is the program that chains the rules.",
 "And the user interface asks questions and explains the answer.",
 "A big advantage: it can show exactly which rules it used. It can explain its reasoning."],
 ch="Expert systems", head="The three parts of an expert system", steps=["Knowledge base\nfacts and rules\nfrom experts", "Inference engine\nchains the rules", "User interface\nasks and explains"], note="It can show exactly which rules led to its answer")
add("bullets", ["Expert systems were the stars of AI in the nineteen seventies and eighties.",
 "A famous one, called MYCIN, recommended treatments for blood infections using about six hundred rules. In tests, it performed about as well as specialists.",
 "Another, called XCON, configured computer orders for a large computer maker and saved it millions of dollars a year.",
 "Today the same idea runs quietly inside tax software, loan checks, and airline pricing rules."],
 ch="Expert systems in history", head="Expert systems in history",
 items=["MYCIN (1970s): about 600 rules for blood infections", "In tests it performed about as well as specialists", "XCON (1980s): configured computer orders, saving millions", "Today: tax software, loan checks, pricing rules"])
add("compare", ["Rule-based AI has clear strengths, and clear limits.",
 "It can explain every conclusion.",
 "It behaves predictably. The same facts always give the same answer.",
 "And it needs no training data, only an expert.",
 "But every rule must be written by hand, which is slow and expensive.",
 "It breaks on cases nobody wrote a rule for.",
 "And it struggles with fuzzy things, like recognising a face. That gap is what machine learning fills, in Unit 4."],
 ch="Strengths and limits of rules", head="Strengths and limits of rule-based AI", goodbad=True,
 left=dict(title="Strengths", items=["Explains every conclusion", "Predictable", "Needs an expert, not data"]),
 right=dict(title="Limits", items=["Every rule is written by hand", "Fails on unforeseen cases", "Weak on fuzzy tasks like vision"]))
worked(3, "forward chaining", "Facts: it has feathers, it cannot fly, it swims.\nWhat animal is it?", "R1: IF feathers THEN bird\nR2: IF bird AND cannot fly AND swims THEN penguin\nR3: IF penguin THEN lives in the south",
 ["Let's work through an example. We know three facts about an animal: it has feathers, it cannot fly, and it swims.",
  "And we have three rules. Let's chain forward and see what we learn."])
add("table", ["We go round the rules again and again.",
 "Round one. Rule one needs feathers. We have that fact, so it fires. New fact: it is a bird.",
 "Round two. Rule two needs bird, cannot fly, and swims. Now all three are known, so it fires. New fact: it is a penguin.",
 "Round three. Rule three needs penguin. It fires. New fact: it lives in the south.",
 "Round four. No rule gives anything new, so we stop."],
 ch="Step by step", head="Step by step: fire rules until nothing is new", cols=["Round", "Rule that fires", "New fact"], widths=[1.8, 6.6, 3.8],
 rows=[["1", "R1: feathers → bird", "it is a bird"], ["2", "R2: bird, cannot fly, swims → penguin", "it is a penguin"], ["3", "R3: penguin → lives in the south", "lives in the south"], ["4", "nothing new", "stop"]])
tips(["Result: 3 starting facts became 6 facts", "Tip: R2 could not fire until R1 had added 'bird'", "Tip: stop when a full round adds nothing new"],
 ["The result: three starting facts became six.",
  "A tip. Notice that rule two could not fire in round one. It had to wait until rule one added the fact bird. Order sorts itself out when you keep going round.",
  "Another tip. Stop when a full round adds nothing new."])
mistakes(["Firing a rule when only some of its conditions are true", "Stopping after one round", "Trusting the conclusion when a starting fact is wrong"],
 ["Three mistakes to avoid.", "First, firing a rule when only some of its conditions are true. With and, you need them all.",
  "Second, stopping after one round. New facts can unlock more rules.",
  "Third, trusting the conclusion when a starting fact is wrong. Inference is only as good as the knowledge it starts from."])
practice("Facts: battery is dead.\nR1: IF battery dead THEN engine will not start.   R2: IF engine will not start THEN call for help.\nWhat can you conclude?",
 "R1 fires: the engine will not start.   Then R2 fires: call for help.",
 ["Your turn.", "The fact is: the battery is dead. Rule one: if the battery is dead, the engine will not start. Rule two: if the engine will not start, call for help. What can you conclude?",
  "Pause and chain the rules.", "Rule one fires: the engine will not start.", "Then rule two fires: call for help."], a_at=3)

# ---------------- Lesson 4
section(4, "Probability: Measuring Uncertainty", "when true and false are not enough",
 ["Lesson 4. Probability.", "Logic needs every fact to be simply true or false. The real world is rarely that tidy."], "Lesson 4: Probability: measuring uncertainty")
add("bullets", ["Think about a doctor. A patient has a cough.",
 "A logic rule would say: if cough, then cold. But a cough can also mean flu, an allergy, or just dust.",
 "Sensors are noisy. Information is missing. And many things in life are simply a matter of chance.",
 "So an AI needs a way to say probably, and to say how probably. That is what probability does."],
 ch="Why logic is not enough", head="Why logic is not enough",
 items=["A cough might mean a cold, flu, an allergy, or dust", "Sensors are noisy and information is missing", "AI needs to say 'probably', and how probably"])
add("table", ["A probability is a number between zero and one that measures how likely something is.",
 "Zero means impossible.",
 "One half means as likely as not, like heads on a fair coin.",
 "One means certain.",
 "We often write it as a percentage: zero point two is twenty percent."],
 ch="What probability means", head="Probability: a number from 0 to 1", cols=["Probability", "As a percentage", "Meaning"], widths=[3.2, 3.6, 5.4], last_hl=False,
 rows=[["0", "0%", "impossible"], ["0.2", "20%", "unlikely"], ["0.5", "50%", "as likely as not"], ["0.9", "90%", "very likely"], ["1", "100%", "certain"]])
add("bullets", ["Three simple rules do most of the work.",
 "Counting. When all outcomes are equally likely, probability is the number of ways it can happen, divided by the number of possible outcomes. Rolling an even number on a dice is three out of six, or one half.",
 "The not rule. The probability that something does not happen is one minus the probability that it does. If rain is thirty percent, no rain is seventy percent.",
 "The and rule. For two independent events, multiply. Two heads in a row is one half times one half, one quarter.",
 "Independent means that one event does not change the chance of the other."],
 ch="Three rules of probability", head="Three rules that do most of the work",
 items=["Counting: ways it can happen ÷ all possible outcomes", "NOT rule: P(not A) = 1 − P(A)", "AND rule (independent events): P(A and B) = P(A) × P(B)", "Independent: one event does not change the other"])
add("bullets", ["One more idea is the most important one for AI: conditional probability.",
 "It is the probability of something, given that we already know something else.",
 "The chance of rain on a random day might be twenty percent.",
 "But the chance of rain, given that the sky is full of dark clouds, is much higher.",
 "Evidence changes probabilities. Almost every modern AI system is, underneath, estimating a probability given some evidence."],
 ch="Conditional probability", head="Conditional probability: 'given that...'",
 items=["The probability of A, given that we know B", "P(rain) on a random day: 20%", "P(rain, given dark clouds): much higher", "Evidence changes probabilities"])
add("bullets", ["You meet AI probabilities every day.",
 "A weather app says seventy percent chance of rain.",
 "A spam filter decides an email is ninety-eight percent likely to be spam.",
 "A self-driving car estimates how likely it is that a shape ahead is a person.",
 "And a chatbot chooses each next word from a list of probabilities. You'll see that in Unit 6."],
 ch="Probability in everyday AI", head="Probability in everyday AI",
 items=["Weather apps: 70% chance of rain", "Spam filters: 98% likely to be spam", "Self-driving cars: how likely is that shape a person?", "Chatbots: a probability for every possible next word"])
worked(4, "probability from a table", "A shop records 200 visitors.\n50 of them bought something. Of those 50, 30 used a coupon.", "(a) What is the probability a visitor buys?\n(b) Given that a visitor bought, what is the probability they used a coupon?",
 ["Let's work through an example. A shop records two hundred visitors. Fifty of them bought something. And of those fifty, thirty used a coupon.",
  "What is the probability a visitor buys? And given that a visitor bought, what is the probability they used a coupon?"])
add("table", ["We count, then divide.",
 "Part A. Buyers divided by all visitors: fifty out of two hundred. That is zero point two five, or twenty-five percent.",
 "So the probability of not buying is one minus that: seventy-five percent.",
 "Part B. Now we look only at the fifty buyers. Thirty of them used a coupon. Thirty out of fifty is sixty percent.",
 "The word given shrank our world from two hundred visitors to just the fifty buyers."],
 ch="Step by step", head="Step by step: count, then divide", cols=["Question", "Calculation", "Answer"], widths=[4.6, 4.4, 3.2],
 rows=[["P(buys)", "50 ÷ 200", "0.25 = 25%"], ["P(does not buy)", "1 − 0.25", "0.75 = 75%"], ["P(coupon, given bought)", "30 ÷ 50", "0.60 = 60%"]])
tips(["Result: P(buys) = 25%,   P(coupon given bought) = 60%", "Tip: 'given' means 'look only at that group'", "Tip: check that every probability is between 0 and 1"],
 ["The result: a twenty-five percent chance of buying, and a sixty percent chance of a coupon, given a purchase.",
  "A tip. The word given means: look only at that group, and divide by its size.",
  "Another tip. Check that every probability you calculate is between zero and one. If not, something went wrong."])
mistakes(["Dividing by the wrong total", "Multiplying probabilities of events that are not independent", "Thinking a 90% forecast was 'wrong' when it did not happen"],
 ["Three mistakes to avoid.", "First, dividing by the wrong total. For a given question, divide by the size of the given group.",
  "Second, multiplying the probabilities of events that are not independent, like clouds and rain.",
  "Third, calling a ninety percent forecast wrong because the thing did not happen. One time in ten, it should not happen."])
practice("A bag holds 3 red and 7 blue marbles. You pick one without looking.\nWhat is P(red)?   What is P(not red)?",
 "P(red) = 3 ÷ 10 = 0.3.    P(not red) = 1 − 0.3 = 0.7.",
 ["Your turn.", "A bag holds three red and seven blue marbles. You pick one without looking. What is the probability of red? And of not red?",
  "Pause and work it out.", "Red is three out of ten: zero point three.", "Not red is one minus that: zero point seven."], a_at=3)

# ---------------- Lesson 5
section(5, "Bayes' Rule: Updating Beliefs", "how evidence should change your mind",
 ["Lesson 5. Bayes' rule.", "This is one of the most useful ideas in all of AI. It tells us exactly how much new evidence should change what we believe."], "Lesson 5: Bayes' rule: updating beliefs")
add("flow", ["Reasoning under uncertainty follows three steps.",
 "Start with a prior. That is what you believe before seeing any evidence.",
 "Then evidence arrives: a test result, a word in an email, a reading from a sensor.",
 "Combine them to get the posterior. That is your updated belief.",
 "And when more evidence arrives, today's posterior becomes tomorrow's prior."],
 ch="Prior, evidence, posterior", head="Prior, evidence, posterior", steps=["Prior\nbelief before\nthe evidence", "Evidence\na test, a word,\na sensor reading", "Posterior\nupdated belief"], note="The posterior becomes the prior for the next piece of evidence")
add("bullets", ["Bayes' rule says how to do the combining. In words, it asks one question.",
 "Out of all the times this evidence shows up, how often is my idea actually true?",
 "So we count two groups. Cases where the idea is true, and the evidence appears.",
 "And cases where the idea is false, but the evidence appears anyway.",
 "The posterior is the first group, divided by both groups together."],
 ch="Bayes' rule in words", head="Bayes' rule in words",
 items=["Of all the times the evidence appears, how often is the idea true?", "Group 1: idea true, and the evidence appears", "Group 2: idea false, but the evidence appears anyway", "Posterior = group 1 ÷ (group 1 + group 2)"])
worked(5, "a medical test", "1 person in 100 has a certain illness.\nThe test finds 90% of people who have it.\nBut 9% of healthy people also test positive.", "You test positive. What is the chance you have the illness?",
 ["Let's work through the classic example. One person in a hundred has a certain illness. The test finds ninety percent of the people who have it. But nine percent of healthy people also test positive.",
  "You test positive. What is the chance you actually have the illness? Most people guess about ninety percent. Let's count."])
add("table", ["The easiest way is to imagine a thousand people.",
 "One in a hundred is ill. So ten are ill, and nine hundred and ninety are healthy.",
 "Of the ten who are ill, ninety percent test positive. That is nine people.",
 "Of the nine hundred and ninety who are healthy, nine percent test positive. That is about eighty-nine people.",
 "So ninety-eight people test positive in total. Only nine of them are ill. Nine out of ninety-eight is about nine percent."],
 ch="Step by step", head="Step by step: imagine 1,000 people", cols=["Group", "How many", "Test positive"], widths=[4.4, 3.6, 4.2],
 rows=[["Ill  (1 in 100)", "10", "90% of 10 = 9"], ["Healthy", "990", "9% of 990 ≈ 89"], ["All positives", "", "9 + 89 = 98"], ["P(ill, given positive)", "9 ÷ 98", "≈ 9%"]])
tips(["Result: about 9%, not 90%", "Why: the illness is rare, so false alarms outnumber true cases", "Tip: turn percentages into counts of people, then divide"],
 ["The result: about nine percent, not ninety.",
  "Why so low? Because the illness is rare. There are so many healthy people that their few false alarms outnumber the true cases.",
  "The tip. Turn the percentages into counts of people. Then Bayes' rule is just one division."])
add("bullets", ["Notice what the evidence did. Before the test, your chance was one percent. After the positive test, it is nine percent.",
 "The belief went up nine times. The evidence mattered a lot. It just was not enough to make the illness likely.",
 "A second positive test would update it again, starting from nine percent, and push it to about fifty percent.",
 "This is how AI systems build confidence: one piece of evidence at a time."],
 ch="What the evidence did", head="What the evidence did",
 items=["Before the test: 1%.   After a positive test: 9%", "The belief rose nine times, but the illness is still unlikely", "A second positive test would lift it to about 50%", "Confidence is built one piece of evidence at a time"])
mistakes(["Ignoring the prior: how common the thing is to begin with", "Confusing P(positive given ill) with P(ill given positive)", "Forgetting the false alarms from the big healthy group"],
 ["Three mistakes to avoid.", "First, ignoring the prior. How common something is to begin with matters enormously.",
  "Second, confusing two different questions. The chance of a positive test given illness is ninety percent. The chance of illness given a positive test is nine percent.",
  "Third, forgetting the false alarms from the big healthy group."])
practice("Out of 100 days, 30 are rainy. The morning is cloudy on 27 of the rainy days\nand on 18 of the 70 dry days. This morning is cloudy. P(rain)?",
 "Cloudy mornings: 27 + 18 = 45.   Rainy ones: 27.   27 ÷ 45 = 60%.",
 ["Your turn.", "Out of a hundred days, thirty are rainy. The morning is cloudy on twenty-seven of the rainy days, and on eighteen of the seventy dry days. This morning is cloudy. What is the probability of rain?",
  "Pause and count.", "There are forty-five cloudy mornings, and twenty-seven of them are rainy.", "Twenty-seven out of forty-five is sixty percent. The clouds lifted the belief from thirty percent to sixty."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 3 together with one bigger example.", "We'll design a small spam filter that uses rules, logic and probability together."],
 ch="Putting Unit 3 together: a small spam filter", tag="Putting Unit 3 together", color="#ffd166", title="A Small Spam Filter", sub="one realistic problem, every idea from this unit")
add("bullets", ["Here is the problem. An email arrives. Should it go to the inbox, or to the spam folder?",
 "Some things we know for certain. Emails from people in your contacts are wanted.",
 "Other things are only clues. The word prize appears much more often in spam, but not only in spam.",
 "So we need both tools from this unit: rules for what is certain, and probability for what is not."],
 ch="The problem", head="The problem: inbox or spam?",
 items=["Certain knowledge: emails from your contacts are wanted", "Uncertain clues: words like 'prize' suggest spam", "We need rules for the certain part", "And probability for the uncertain part"])
add("table", ["Step one. Write the knowledge base, as in Lesson 1.",
 "Rule one. If the sender is in your contacts, then the email goes to the inbox.",
 "Rule two. If the sender is not in your contacts, and the spam probability is at least ninety percent, then it goes to the spam folder.",
 "Rule three. If the sender is not in your contacts, and the probability is below ninety percent, then it goes to the inbox with a warning.",
 "The rules use and, and not, from Lesson 2. And they leave one number to be worked out: the spam probability."],
 ch="Step 1: the rules", head="Step 1: write the rules", cols=["Rule", "IF...", "THEN..."], widths=[1.6, 7.0, 3.6], last_hl=False,
 rows=[["R1", "sender is in contacts", "inbox"], ["R2", "NOT in contacts AND P(spam) ≥ 90%", "spam folder"], ["R3", "NOT in contacts AND P(spam) < 90%", "inbox + warning"]])
add("table", ["Step two. Find the prior and the evidence, as in Lesson 4. We look at one hundred past emails from strangers.",
 "Twenty were spam, and eighty were normal. So the prior probability of spam is twenty percent.",
 "The word prize appeared in twelve of the twenty spam emails.",
 "It appeared in only four of the eighty normal emails."],
 ch="Step 2: the data", head="Step 2: count 100 past emails from strangers", cols=["", "Spam", "Normal", "Total"], widths=[4.4, 2.6, 2.6, 2.6],
 rows=[["All emails", "20", "80", "100"], ["Contain 'prize'", "12", "4", "16"], ["Contain 'prize' and a strange link", "9", "1", "10"]])
add("table", ["Step three. A new email from a stranger contains the word prize. Apply Bayes' rule, as in Lesson 5.",
 "Before reading it, the chance of spam is the prior: twenty out of a hundred, twenty percent.",
 "Sixteen past emails contained prize, and twelve of them were spam. Twelve out of sixteen is seventy-five percent.",
 "The email also has a link to a strange website. Ten past emails had both prize and a strange link, and nine of them were spam. Nine out of ten is ninety percent.",
 "Each piece of evidence moved the belief: twenty, then seventy-five, then ninety percent."],
 ch="Step 3: Bayes' rule", head="Step 3: update the belief with each clue", cols=["Evidence so far", "Spam ÷ all matching emails", "P(spam)"], widths=[4.6, 4.8, 2.8],
 rows=[["None (the prior)", "20 ÷ 100", "20%"], ["Contains 'prize'", "12 ÷ 16", "75%"], ["'prize' and a strange link", "9 ÷ 10", "90%"]])
add("flow", ["Step four. Run the inference, as in Lesson 3.",
 "The facts are: the sender is not in the contacts, and the spam probability is ninety percent.",
 "Rule one does not fire. Rule two needs not in contacts, and at least ninety percent. Both are true, so it fires.",
 "The conclusion: move the email to the spam folder.",
 "And the filter can explain itself: unknown sender, the word prize, and a strange link."],
 ch="Step 4: the decision", head="Step 4: chain the rules to a decision", steps=["Facts:\nNOT in contacts\nP(spam) = 90%", "R2 fires:\nNOT in contacts\nAND P ≥ 90%", "Decision:\nspam folder"], note="It can explain why: unknown sender, 'prize', strange link")
add("bullets", ["Real spam filters work on the same principle, at a much larger scale.",
 "They count thousands of words and clues, not two.",
 "They learn the counts from billions of emails, and update them every time you press report spam.",
 "And they still keep hard rules on top, such as never blocking your own contacts.",
 "Rules for what we know, and probability for what we don't. That combination runs through all of modern AI."],
 ch="How real spam filters do it", head="How real spam filters do it",
 items=["Thousands of words and clues, not two", "Counts learned from billions of emails", "Updated each time you press 'Report spam'", "Hard rules still sit on top of the probabilities"])
add("table", ["Here are the key terms from this unit.",
 "A knowledge base is a collection of facts and rules.",
 "A proposition is a statement that is true or false.",
 "Inference means deriving new facts from known facts and rules.",
 "A probability is a number from zero to one for how likely something is. A conditional probability is the probability given some evidence.",
 "And Bayes' rule turns a prior and some evidence into a posterior."],
 ch="Key terms from Unit 3", head="Key terms from Unit 3", cols=["Term", "Meaning"], widths=[3.8, 8.4],
 rows=[["Knowledge base", "A collection of facts and rules"], ["Proposition", "A statement that is true or false"], ["Inference", "Deriving new facts from known facts and rules"],
       ["Conditional probability", "The probability of A, given that we know B"], ["Bayes' rule", "Prior + evidence → posterior (updated belief)"]])
add("bullets", ["Here is Unit 3 in four lines.",
 "Store knowledge as facts and rules.",
 "Combine statements with and, or, not and if-then, and chain rules to infer new facts.",
 "Use probability when you cannot be certain.",
 "And use Bayes' rule to update a belief each time new evidence arrives."],
 ch="Unit 3 in four lines", head="Unit 3 in four lines",
 items=["Store knowledge as facts and rules", "Use logic and chain rules to infer new facts", "Use probability when you cannot be certain", "Use Bayes' rule to update beliefs with evidence"])
practice("Using the table of 100 emails: an email from a stranger does NOT contain 'prize'.\nWhat is P(spam)?",
 "Emails without 'prize': 100 − 16 = 84.   Spam among them: 20 − 12 = 8.   8 ÷ 84 ≈ 10%.",
 ["One last question for you.", "Use the table of one hundred emails. An email from a stranger does not contain the word prize. What is the probability it is spam?",
  "Pause and count.", "Eighty-four emails had no prize, and eight of those were spam.", "Eight out of eighty-four is about ten percent. The missing word lowered the belief from twenty percent to ten."], a_at=3)
add("outro", ["That's Unit 3. You now know how an AI reasons with rules, and how it handles uncertainty.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next up is Unit 4: machine learning."], next="Unit 4: Machine Learning")

# ---------------- extra slides, inserted after the slide with the given head
def ins(after_head, kind, say, ch, **k):
    i = next(j for j, x in enumerate(S) if x.get("head") == after_head)
    S.insert(i + 1, dict(kind=kind, say=say, ch=ch, **k))
ins("A tiny knowledge base", "table", ["Once the knowledge is stored, we can ask it questions. These are called queries.",
 "Is Rex a dog? Yes. That is a stored fact.",
 "Does Tweety have feathers? Yes. Tweety is a bird, and the rule says birds have feathers.",
 "Is Rex a mammal? Yes, by the second rule.",
 "Does Rex have feathers? The knowledge base cannot show it, so the answer is: not known. A careful system says not known, instead of guessing."],
 "Asking questions", head="Asking the knowledge base questions", cols=["Query", "Answer", "Why"], widths=[4.4, 2.4, 5.4], last_hl=False,
 rows=[["Is Rex a dog?", "yes", "stored fact"], ["Does Tweety have feathers?", "yes", "fact + bird rule"], ["Is Rex a mammal?", "yes", "fact + dog rule"], ["Does Rex have feathers?", "not known", "nothing proves it"]])
ins("IF-THEN: the shape of a rule", "table", ["There is one safe way to turn an if-then rule around.",
 "The rule says: if it is raining, then the ground is wet.",
 "Forwards: it is raining, so the ground is wet. That is valid.",
 "Backwards with not: the ground is not wet, so it is not raining. That is also valid. If it were raining, the ground would be wet.",
 "But the other two directions are traps. Wet ground does not prove rain. And no rain does not prove dry ground."],
 "What a rule lets you conclude", head="IF raining THEN wet: what can you conclude?", cols=["You know", "You conclude", "Valid?"], widths=[4.2, 4.8, 3.2], last_hl=False,
 rows=[["It is raining", "The ground is wet", "yes"], ["The ground is NOT wet", "It is NOT raining", "yes"], ["The ground is wet", "It is raining", "no"], ["It is NOT raining", "The ground is NOT wet", "no"]])
ins("Three rules that do most of the work", "bullets", ["Where do the numbers come from? There are three sources.",
 "From symmetry. A fair dice has six equal sides, so each has a probability of one sixth.",
 "From data. If it rained on seventy-three of the last three hundred and sixty-five days, we estimate the chance of rain as seventy-three out of three hundred and sixty-five, twenty percent.",
 "And from expert judgment, when there is no data. A doctor may estimate that a rare reaction happens in about one case in a thousand.",
 "AI systems mostly use the second source. They count, in very large amounts of data."],
 "Where probabilities come from", head="Where do the numbers come from?",
 items=["Symmetry: a fair dice gives 1/6 for each side", "Data: 73 rainy days out of 365 gives 20%", "Expert judgment: when there is no data", "AI systems mostly count, in very large amounts of data"])
ins("Bayes' rule in words", "bullets", ["This one rule is used across science and technology.",
 "Doctors use it to read test results, as you are about to see.",
 "Spam filters use it to weigh the words in an email.",
 "Robots and self-driving cars use it to combine noisy readings from many sensors into one best estimate of where they are.",
 "And search teams have used it to find lost ships and aircraft, updating a map of probabilities after every area they search."],
 "Where Bayes' rule is used", head="Where Bayes' rule is used",
 items=["Medicine: reading test results", "Spam filters: weighing the words in an email", "Robots and cars: combining noisy sensor readings", "Search and rescue: updating a map after each search"])
