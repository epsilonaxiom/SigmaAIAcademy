from apps_common import COURSE, UNITS, helpers, verify, load_api, capture
META = dict(
 slug="apps_u7", course=COURSE, unit_no=7, unit=UNITS[6], units=UNITS,
 title="Building AI Apps and Agents, Unit 7: The Agent Loop, Building Your First AI Agent with Claude",
 summary="Turn a model with tools into an agent that works toward a goal. In this unit you see, with real runs against Claude, the difference between a workflow, where your code fixes every step, and an agent, where the model decides the next step. Build an Agent class around the loop: call the model, run the tools it asks for, send the results back, and stop when it's done or when a step limit is reached. Then ask the agent to plan before it acts, watch the context grow step by step, and add guardrails: step limits, rules in code, and a person who approves big actions. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program, a school club-fair agent that books rooms, respects a teacher's decision and reports honestly. Every program shown was run against the real API, and the replies on screen are real replies.",
 prev="Building AI Apps and Agents, Unit 6: Retrieval: Answering from Your Documents", next="Building AI Apps and Agents, Unit 8: A Complete AI Agent Project",
 tags="AI agent tutorial, agent loop, build an AI agent, Claude API, Anthropic API, tool use, agentic AI, AI agent Python, planning, guardrails, human in the loop, AI apps course, AI agents course, Sigma AI Academy",
 hashtags="#AI #AIAgents #ClaudeAPI",
 thumb=("AI APPS & AGENTS  ·  UNIT 7", "AGENT", "LOOP", "your first agent"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
_code = code
def code(*a, **k):
    k.setdefault("maxh", 5.6); k.setdefault("y", -0.5); k.setdefault("csc", 0.6); _code(*a, **k)
def api(*a, **k):
    k["api"] = True; code(*a, **k)

SETUP = ["import anthropic, textwrap", "client = anthropic.Anthropic()", 'MODEL = "claude-opus-5-5"']
TEXT = ["def text_of(r):",
 '    return "".join(b.text for b in r.content',
 '                   if b.type == "text")',
 "",
 "def show(t):",
 "    print(textwrap.fill(t, 44))"]
WORLD = ['ROOMS = {"A1": 30, "B2": 12, "Lab": 20}',
 'BOOKED = {("A1", "Mon 15:00"): "Drama",',
 '          ("B2", "Tue 15:00"): "Chess"}',
 "",
 "def list_rooms():",
 '    seats = [f"{r} {n} seats" for r, n',
 "             in ROOMS.items()]",
 '    return ", ".join(seats)',
 "",
 "def is_free(room, slot):",
 "    if room not in ROOMS:",
 '        return "Error: no such room"',
 "    who = BOOKED.get((room, slot))",
 '    if who:',
 '        return "booked by " + who',
 '    return "free"',
 "",
 "def book(room, slot, club, size):",
 "    if room not in ROOMS:",
 '        return "Error: no such room"',
 "    if (room, slot) in BOOKED:",
 '        return "Error: already booked"',
 "    if size > ROOMS[room]:",
 '        return "Error: room too small"',
 "    BOOKED[(room, slot)] = club",
 '    return f"Booked {room} {slot} for {club}"']
TOOLDEF = ["def tool(name, desc, **props):",
 '    return {"name": name, "description": desc,',
 '            "input_schema": {"type": "object",',
 '                "properties": props,',
 '                "required": list(props)}}',
 "",
 'STR = {"type": "string"}',
 'INT = {"type": "integer"}',
 "TOOLS = [",
 ' tool("list_rooms", "All rooms and seats."),',
 ' tool("is_free", "Is a room free in a slot,"',
 '      " like Mon 15:00?", room=STR,',
 "      slot=STR),",
 ' tool("book", "Book a free room with enough "',
 '      "seats.", room=STR, slot=STR,',
 "      club=STR, size=INT)]",
 'FUNCS = {"list_rooms": list_rooms,',
 '         "is_free": is_free, "book": book}']
FLOW = ["def workflow(club, n, slot):",
 "    for room in ROOMS:",
 '        if (is_free(room, slot) == "free"',
 "                and ROOMS[room] >= n):",
 "            return book(room, slot, club, n)",
 '    return "No room found"',
 "",
 'print(workflow("Robotics", 18, "Mon 15:00"))',
 'print(workflow("Band", 40, "Mon 15:00"))']
AGENT = ["class Agent:",
 "    def __init__(self, system, max_steps=8):",
 "        self.system = system",
 "        self.max_steps = max_steps",
 "        self.trace = False",
 "",
 "    def run(self, goal):",
 '        msgs = [{"role": "user",',
 '                 "content": goal}]',
 "        for step in range(self.max_steps):",
 "            r = client.messages.create(",
 "                model=MODEL, max_tokens=4000,",
 "                system=self.system,",
 "                tools=TOOLS, messages=msgs)",
 "            if self.trace:",
 '                print("input tokens:",',
 "                      r.usage.input_tokens)",
 '            if r.stop_reason != "tool_use":',
 "                return text_of(r)",
 "            note = text_of(r)",
 "            if note:",
 '                show("# " + note)',
 '            msgs.append({"role": "assistant",',
 '                "content": r.content})',
 "            calls = [b for b in r.content",
 '                     if b.type == "tool_use"]',
 "            res = [self.act(b) for b in calls]",
 '            msgs.append({"role": "user",',
 '                         "content": res})',
 '        return "Stopped: step limit reached."']
ACT = ["    def approve(self, args):",
 "        return True",
 "",
 "    def act(self, b):",
 "        f = FUNCS.get(b.name)",
 "        if f is None:",
 '            out = "Error: unknown tool"',
 '        elif (b.name == "book" and',
 "                not self.approve(b.input)):",
 '            out = "Error: a teacher said no"',
 "        else:",
 "            out = f(**b.input)",
 '        vals = map(str, b.input.values())',
 '        args = ", ".join(vals)',
 '        print(f"> {b.name}({args})")',
 '        print("  ", out)',
 '        err = out.startswith("Error")',
 '        return {"type": "tool_result",',
 '                "tool_use_id": b.id,',
 '                "content": out,',
 '                "is_error": err}']
SYS = ['SYS = ("You run room bookings for a "',
 '       "school. Use the tools; never guess. "',
 '       "Plain text, at most 2 sentences.")']
PLAN = ['PLAN = (" Before any tool, write a plan "',
 '        "of at most 3 short numbered steps.")']
RUN1 = ["agent = Agent(SYS)",
 'goal = ("Book a room for the Robotics club, "',
 '        "18 students, Monday 15:00.")',
 "show(agent.run(goal))"]
RUN2 = ["agent = Agent(SYS + PLAN)",
 'goal = ("Book rooms on Tuesday at 15:00 "',
 '        "for Chess (10 students) and "',
 '        "Debate (25).")',
 "show(agent.run(goal))"]
RUN3 = ["agent = Agent(SYS)",
 "agent.trace = True",
 'goal = ("Find a free room on Wednesday "',
 '        "at 15:00 for the Art club, 25 "',
 '        "students, and book it.")',
 "show(agent.run(goal))"]
RUN4 = ["agent = Agent(SYS, max_steps=2)",
 'goal = ("Book rooms on Tuesday at 15:00 "',
 '        "for Chess (10 students) and "',
 '        "Debate (25).")',
 "show(agent.run(goal))"]
CAPA = ['TEACHER = {"Band": False}',
 "",
 "class SchoolAgent(Agent):",
 "    def approve(self, args):",
 '        if args["size"] <= 20:',
 "            return True",
 '        ok = TEACHER.get(args["club"], True)',
 '        print("   [teacher asked about",',
 '              args["club"] + ":",',
 '              "yes]" if ok else "no]")',
 "        return ok"]
CAPR = ["agent = SchoolAgent(SYS, max_steps=10)",
 'goal = ("Club fair, Thursday 15:00: book "',
 '        "rooms for Band (28 students), "',
 '        "Robotics (18) and Chess (10).")',
 "show(agent.run(goal))",
 'print({k[0]: v for k, v in BOOKED.items()',
 '       if k[1] == "Thu 15:00"})']

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Building A I Apps and Agents, Unit 7: the agent loop.",
 "In Unit 5, the model called our functions to answer one question. An agent goes further. You give it a goal, not a question, and it decides the steps: what to look up, what to do next, and when it's finished. Your code runs every step, keeps the rules, and can stop it at any time.",
 "First, what makes an agent, and when a plain workflow is enough.",
 "Then, the agent loop, as a class.",
 "Planning before acting.",
 "The context, and how it grows with every step.",
 "And guardrails: step limits, rules in code, and a person who approves.",
 "After each lesson, we work through an example together, step by step. And every program in this video was run against the real A P I, so the runs you see are real runs."],
 ch="Introduction", course=COURSE, unit="Unit 7: The Agent Loop",
 topics=["1  Workflows and agents", "2  The agent loop", "3  Plan, then act", "4  Context and memory", "5  Guardrails"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "Workflows and Agents", "who decides the next step?",
 ["Lesson 1. Workflows and agents.", "Both use code and tools. The difference is who decides what happens next."], "Lesson 1: Workflows and agents")
add("bullets", ["In a workflow, your code fixes the steps in advance. First do this, then that, then the other. A model might help inside a step, but the path is set.",
 "In an agent, the model chooses the next step each time, based on what it has seen so far. The path can be different for every goal.",
 "Workflows are predictable, cheap, and easy to test. Agents are flexible, and handle requests you didn't plan for.",
 "A good rule: use a workflow when you can write the steps down. Use an agent when you can't."],
 ch="Two designs", head="Workflow or agent?",
 items=["Workflow: your code fixes the steps", "Agent: the model picks the next step", "Workflows: predictable and cheap", "Agents: flexible, for open goals"])
add("table", ["Here are the parts every agent has.",
 "A goal, written in plain words, like: book a room for the Robotics club.",
 "Tools, so it can look things up and take actions, exactly like Unit 5.",
 "A loop, which keeps going: ask the model, run the tools, send back the results.",
 "And a way to stop: when the model says it's done, or when your code says: that's enough."],
 ch="Parts of an agent", head="The four parts of an agent", cols=["Part", "In our code"], widths=[3.6, 8.6],
 rows=[["Goal", "A request in plain words"], ["Tools", "list_rooms, is_free, book"], ["Loop", "Model, tools, results, repeat"], ["Stop", "Done, or a step limit"]])
code("Our school's rooms", ["For this unit, we'll use one small world: a school's rooms. Rooms holds three rooms and their seats. A one has thirty, B two has twelve, and the Lab has twenty.",
 "Booked holds two bookings: Drama has A one on Monday at fifteen hundred, and Chess has B two on Tuesday at fifteen hundred.",
 "List rooms returns each room with its seats, as text.",
 "Is free says free, or who has booked the room.",
 "And book checks three rules in code: the room exists, it isn't already booked, and it has enough seats. Only then does it add the booking."],
 WORLD, [], [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [4, 5, 6, 7]}, {"hl": list(range(9, 16))}, {"hl": list(range(17, 26))}],
 ch="Our school's rooms", run=False, maxh=6.6, y=-0.6)
worked(1, "a fixed workflow", "Write a workflow that books the first\nfree room with enough seats. Try\nRobotics (18) and Band (40).", "what a fixed path can and can't do",
 ["Let's work through an example. No model at all, just a workflow in plain Python.",
  "We'll see where it works, and where it runs out of ideas."])
code("A fixed workflow", ["Workflow takes a club, a number of students, and a time slot.",
 "It goes through the rooms in order. If a room is free and big enough, it books it, and returns the result.",
 "If no room fits, it says so.",
 "We try Robotics, eighteen students, Monday at fifteen hundred. And Band, forty students, at the same time.",
 "Here's the output. Robotics got the Lab. A one was taken by Drama, and B two is too small. And Band: no room found, because no room has forty seats."],
 ["# ROOMS, BOOKED, is_free, book as before"] + FLOW, ["Booked Lab Mon 15:00 for Robotics", "No room found"],
 [{"hl": [1]}, {"hl": [2, 3, 4, 5]}, {"hl": [6]}, {"hl": [8, 9]}, {"hl": [9], "out": 99}],
 ch="A fixed workflow", stack=True, maxh=5.0, pre=WORLD)
add("table", ["Step by step, for Robotics.",
 "A one: booked by Drama, so skip it.",
 "B two: free, but only twelve seats, so skip it.",
 "The Lab: free, with twenty seats. Book it.",
 "That's a perfectly good program, for exactly this request. But it can't read a request in plain words, book two clubs at once, or explain why Band got nothing. That's where an agent helps."],
 ch="Step by step", head="Step by step: the workflow", cols=["Room", "Free?", "Seats", "Result"], widths=[2.6, 4.0, 2.4, 3.2],
 rows=[["A1", "No: Drama", "30", "skip"], ["B2", "Yes", "12", "too small"], ["Lab", "Yes", "20", "book"]])
tips(["Result: workflows are great when steps are known", "Tip: start with a workflow", "Tip: use an agent for open-ended goals"],
 ["The result: when you know the steps, a workflow is simple, fast and reliable.",
  "A tip. Start with a workflow. Many problems that look like they need an agent don't.",
  "Another tip. Reach for an agent when requests vary a lot, need several decisions, or arrive in plain words."])
mistakes(["Building an agent for a fixed task", "Expecting a workflow to handle surprises", "Forgetting a way to stop"],
 ["Three mistakes to avoid.", "First, building an agent for a task with fixed steps. It's slower, costs more, and is harder to test.",
  "Second, expecting a workflow to handle requests nobody planned for.",
  "Third, designing any loop without a clear way to stop."])
practice("Which fits better?\nA) Email every parent the same reminder\nB) 'Sort out rooms for next week's clubs'",
 "A: workflow, fixed steps.\nB: agent, open-ended goal.",
 ["Your turn.", "Which fits better, a workflow or an agent? A: email every parent the same reminder. B: sort out rooms for next week's clubs.", "Pause and think.",
  "A is a workflow. The steps are fixed and known.", "B is a job for an agent. It needs to look around, make choices, and handle whatever it finds."], a_at=3)

# ---------------- Lesson 2
section(2, "The Agent Loop", "model, tools, results, repeat",
 ["Lesson 2. The agent loop.", "We'll wrap the loop from Unit 5 in a class, so any goal can use it."], "Lesson 2: The agent loop")
add("flow", ["Here's the loop at the heart of every agent.",
 "One. Send the goal and the conversation so far to the model, with the tools.",
 "Two. If the model is finished, return its answer.",
 "Three. Otherwise, run each tool it asked for, in your code.",
 "Four. Add the results to the conversation, and go round again. Until it's done, or a limit is reached."],
 ch="The loop", head="The agent loop",
 steps=["Model sees goal + history", "Finished? Return answer", "Run the requested tools", "Add results, repeat"], at=[1, 2, 3, 4], note=False)
code("The tools", ["The tool descriptions. Tool is a small helper that builds one description from a name, a sentence, and the inputs. Every input is required.",
 "STR and INT are the two input types we need.",
 "List rooms takes no inputs. Is free takes a room and a slot, like Mon fifteen hundred. Book takes a room, a slot, a club, and a size.",
 "And FUNCS maps each tool name to its Python function, as in Unit 5."],
 TOOLDEF, [], [{"hl": [0, 1, 2, 3, 4]}, {"hl": [6, 7]}, {"hl": list(range(8, 16))}, {"hl": [16, 17]}],
 ch="The tools", run=False, maxh=6.2, y=-0.55)
code("The Agent class", ["Here is the Agent class. It keeps a system prompt, a step limit, eight by default, and a trace switch we'll use in lesson 4.",
 "Run takes a goal. The conversation starts with it, as a user message.",
 "Then the loop, at most max steps times. Each step calls the model with the system prompt, the tools, and all the messages so far.",
 "If the stop reason isn't tool use, the model is finished, so we return its text.",
 "If the model wrote some text along with its tool calls, we show it, marked with a hash. That's the model thinking out loud.",
 "Then the usual: append the reply, run every tool call with act, and send the results back.",
 "And if the loop runs out, we return: stopped, step limit reached."],
 AGENT, [], [{"hl": [0, 1, 2, 3, 4]}, {"hl": [6, 7, 8]}, {"hl": [9, 10, 11, 12, 13]}, {"hl": [17, 18]}, {"hl": [19, 20, 21]}, {"hl": list(range(22, 29))}, {"hl": [29]}],
 ch="The Agent class", run=False, maxh=6.9, y=-0.62)
code("Acting on one call", ["The rest of the class. Approve says yes to everything for now. We'll change that in the final program.",
 "Act runs one tool call. It looks up the function. An unknown name becomes an error.",
 "A booking that isn't approved also becomes an error: a teacher said no.",
 "Otherwise it runs the real function.",
 "It prints the call and its result, so we can watch every step. And it returns a tool result, with the I D, the output, and is error."],
 ["# class Agent, continued"] + ACT, [], [{"hl": [1, 2]}, {"hl": [4, 5, 6, 7]}, {"hl": [8, 9, 10]}, {"hl": [11, 12]}, {"hl": list(range(13, 22))}],
 ch="Acting on one call", run=False, maxh=6.4, y=-0.55)
add("bullets", ["When is an agent finished? There are three ways a run can end.",
 "The normal way: the model stops asking for tools, and writes its answer. The stop reason is end turn.",
 "Some agents get a special finish tool instead, with fields like summary and success. That gives you a structured report, exactly like Unit 4.",
 "And the safety net: your code ends the run, because a step limit, a time limit, or a budget was reached. Whichever way it ends, log why."],
 ch="When it's done", head="How an agent run ends",
 items=["Normal: stop_reason end_turn", "Optional: a finish tool with a summary", "Safety net: limits in your code", "Always log why it ended"])
worked(2, "a first agent", "Give the agent a goal: book a room for\nthe Robotics club, 18 students, Monday\n15:00.", "the loop at work",
 ["Let's work through an example. The same booking as our workflow, but now as a goal in plain words.",
  "Watch which steps the model chooses."])
api("A first agent", ["The system prompt: you run room bookings for a school. Use the tools, never guess. Plain text, at most two sentences.",
 "We make an agent, and give it the goal: book a room for the Robotics club, eighteen students, Monday fifteen hundred.",
 "Here's the run. First, list rooms. Then a short note from the model: rooms with enough seats, A one and the Lab. Check both.",
 "It checks the Lab: free. It checks A one: booked by Drama. And it books the Lab for Robotics.",
 "The answer: I've booked the Lab, twenty seats, for the Robotics club's eighteen students on Monday at fifteen hundred. The other room big enough, A one, was already taken by Drama."],
 ["# world, tools and Agent as before"] + SYS + RUN1, [],
 [{"hl": [1, 2, 3]}, {"hl": [4, 5, 6, 7]}, {"hl": [7], "out": 4}, {"hl": [7], "out": 10}, {"hl": [7], "out": 99}],
 ch="A first agent", stack=True, maxh=6.2, y=-0.6, pre=SETUP + TEXT + WORLD + TOOLDEF + AGENT + ACT)
add("table", ["Step by step.",
 "Step one: the model asked for the list of rooms.",
 "Step two: it ruled out B two by itself, because twelve seats is too few, and checked the two rooms that could fit, in one step.",
 "Step three: it booked the Lab, and our book function checked every rule again.",
 "Step four: it reported, and explained why it didn't choose A one. The same result as our workflow, but this time nobody wrote the steps."],
 ch="Step by step", head="Step by step: four model calls", cols=["Step", "The model asked for", "Result"], widths=[1.8, 5.6, 4.8],
 rows=[["1", "list_rooms", "3 rooms"], ["2", "is_free Lab, is_free A1", "free; Drama"], ["3", "book Lab for Robotics", "Booked"], ["4", "nothing: it answered", "end_turn"]])
tips(["Result: the model chose the steps", "Tip: print every tool call", "Tip: keep the rules in the tools"],
 ["The result: the model chose the steps, and our code ran every one of them.",
  "A tip. Print or log every tool call. It's the only way to see what an agent actually did.",
  "Another tip. Keep the rules inside the tool functions, like the seat check in book. Then they hold, whatever the model decides."])
mistakes(["Returning only the final text", "No step limit", "Rules only in the prompt"],
 ["Three mistakes to avoid.", "First, keeping only the final answer, and throwing away the steps. When something goes wrong, you'll want them.",
  "Second, a loop with no step limit.",
  "Third, rules that live only in the prompt. Book must check the seats itself."])
practice("The model asks to book B2 for 18\nstudents. What happens, and who\ndecides?",
 "book() returns 'Error: room too small';\nthe code decides, the model adapts.",
 ["Your turn.", "The model asks to book B two, which has twelve seats, for eighteen students. What happens, and who decides?", "Pause and think.",
  "Our book function returns: Error, room too small. The rule is in code, so the code decides.", "The model reads the error, and tries a different room."], a_at=3)

# ---------------- Lesson 3
section(3, "Plan, Then Act", "think before the first tool",
 ["Lesson 3. Plan, then act.", "For goals with several parts, it helps to ask the agent for a plan first."], "Lesson 3: Plan, then act")
add("bullets", ["A goal with several parts, like booking rooms for two clubs, is easy to get half right.",
 "So we can ask the model to write a short plan before it uses any tool. A few numbered steps.",
 "The plan does two jobs. It helps the model work through the whole goal. And it shows you, the developer, what the agent intends, before anything happens.",
 "In a real app, you could even show the plan to a person, and ask: shall I go ahead?"],
 ch="Why plan", head="Why ask for a plan?",
 items=["Goals with several parts", "A short numbered plan first", "Helps the model; shows you its intent", "Can be approved before acting"])
add("bullets", ["Planning is one line in the system prompt. Plan says: before any tool, write a plan of at most three short numbered steps.",
 "We add it to our system prompt, with a plus, because both are just strings.",
 "Our Agent already shows any text the model writes alongside its tool calls, so the plan will appear in the log, marked with a hash.",
 "Short is important. A long plan costs tokens, and plans often change once the agent sees real data."],
 ch="Asking for a plan", head="Asking for a plan",
 items=["PLAN: one extra sentence", "Agent(SYS + PLAN)", "The plan appears as # text", "Keep plans short"])
worked(3, "two clubs at once", "Goal: book rooms on Tuesday at 15:00\nfor Chess (10 students) and Debate\n(25). Ask for a plan first.", "a plan, then the steps",
 ["Let's work through an example. Two clubs, one time slot, and a plan first.",
  "There's a small surprise hidden in the data. See if the agent spots it."])
api("Plan, then act", ["Plan is the extra sentence. We build the agent with the system prompt plus the plan.",
 "The goal: book rooms on Tuesday at fifteen hundred for Chess, ten students, and Debate, twenty five.",
 "Here's the start of the log. The plan: one, list the rooms and their seat counts. Two, check which rooms that fit each club are free on Tuesday at fifteen hundred. Three, book a room for each club.",
 "Then it follows the plan. List rooms. A one: free. B two: booked by Chess. And it books A one for Debate.",
 "The answer: I booked A one, thirty seats, for Debate on Tuesday at fifteen hundred. Chess already had B two booked at that time, so I didn't make a second booking for them."],
 ["# world, tools, Agent, SYS as before"] + PLAN + RUN2, [],
 [{"hl": [1, 2, 3]}, {"hl": [3, 4, 5, 6]}, {"hl": [7], "out": 4}, {"hl": [7], "out": 12}, {"hl": [7], "out": 99}],
 ch="Plan, then act", stack=True, maxh=6.2, y=-0.6, pre=SETUP + TEXT + WORLD + TOOLDEF + AGENT + ACT + SYS)
add("table", ["Step by step.",
 "First, the plan, as text, before any tool.",
 "Then it listed the rooms, and checked A one and B two.",
 "B two was booked by Chess. Our booking table already had Chess there at that time. The agent noticed, and didn't book a second room for them.",
 "And it booked A one for Debate, the only free room with enough seats. Two parts of the goal, both handled, one of them by noticing there was nothing to do."],
 ch="Step by step", head="Step by step: plan and act", cols=["Step", "What happened"], widths=[3.0, 9.2],
 rows=[["Plan", "3 numbered steps, as text"], ["Look", "list_rooms; A1 free; B2: Chess"], ["Decide", "Chess already has B2"], ["Act", "book A1 for Debate (25)"]])
tips(["Result: a visible plan, then action", "Tip: ask for short plans", "Tip: let the plan change"],
 ["The result: the agent showed its intent, then carried it out, and handled the surprise.",
  "A tip. Ask for short plans. Three steps is plenty for most goals.",
  "Another tip. Let the plan change. Real data often shows a better path, as it did here with Chess."])
mistakes(["Very long plans", "Treating the plan as a promise", "Hiding the plan from the logs"],
 ["Three mistakes to avoid.", "First, asking for long, detailed plans. They cost tokens and go stale quickly.",
  "Second, treating the plan as a promise. What matters is what the tools actually did.",
  "Third, throwing the plan away. Keep it in your logs, next to the tool calls."])
practice("Your agent's plan says '3. Book\nroom', but its log shows no book\ncall. What do you trust?",
 "The log of tool calls: it shows what\nreally happened.",
 ["Your turn.", "Your agent's plan says: three, book the room. But the log shows no book call at all. Which do you trust?", "Pause and think.",
  "The log of tool calls.", "A plan is only an intention. The log is what actually happened. Always check the actions, not the words."], a_at=3)

# ---------------- Lesson 4
section(4, "Context and Memory", "every step adds to the conversation",
 ["Lesson 4. Context and memory.", "An agent remembers by keeping the whole conversation. That has a cost."], "Lesson 4: Context and memory")
add("bullets", ["Our agent has no special memory. Each step, it sends the entire conversation again: the goal, every reply, and every tool result.",
 "That's how the model knows what it already did. It's also why each step gets a little bigger.",
 "The model has a limit on how much it can read at once, called the context window. And every token you send costs time and money.",
 "So a long-running agent must keep its context under control."],
 ch="The context", head="An agent's memory is its context",
 items=["Every step resends everything", "That's how it remembers", "Context window: a size limit", "Tokens cost time and money"])
worked(4, "watching the context grow", "Turn on trace, and give the agent a\nnew goal: a room on Wednesday at 15:00\nfor the Art club, 25 students.", "input tokens, step by step",
 ["Let's work through an example. We'll switch on the trace, so the agent prints how many input tokens each step sends.",
  "Those numbers come from the usage field of each real response."])
api("Watching the context grow", ["We set trace to true.",
 "The goal: find a free room on Wednesday at fifteen hundred for the Art club, twenty five students, and book it.",
 "Here's the log. Step one: six hundred thirty three input tokens. That's the system prompt, the tool descriptions, and the goal. The model asks for the rooms.",
 "Step two: six hundred ninety. It notes that only A one has enough seats, and checks it: free. Step three: seven hundred eighty four. It books A one.",
 "Step four: nine hundred twenty five tokens, and the answer: I booked room A one for the Art club on Wednesday at fifteen hundred. It has thirty seats and is the only room big enough for twenty five students, since B two has twelve seats and the Lab has twenty."],
 ["# world, tools, Agent, SYS as before"] + RUN3, [],
 [{"hl": [2]}, {"hl": [3, 4, 5, 6]}, {"hl": [6], "out": 4}, {"hl": [6], "out": 11}, {"hl": [6], "out": 99}],
 ch="Watching the context grow", stack=True, maxh=6.0, y=-0.6, pre=SETUP + TEXT + WORLD + TOOLDEF + AGENT + ACT + SYS)
add("table", ["Step by step, the input tokens.",
 "Six hundred thirty three at the start. Most of that is fixed: the system prompt and the tool descriptions.",
 "Then six hundred ninety, seven hundred eighty four, and nine hundred twenty five. Every step adds the last reply and the last tool result.",
 "Small numbers here, because our world is tiny. But an agent that reads long documents, or runs for fifty steps, can grow to tens of thousands of tokens per step."],
 ch="Step by step", head="Step by step: input tokens", cols=["Step", "Input tokens", "Added by"], widths=[2.0, 3.6, 6.6],
 rows=[["1", "633", "System, tools, goal"], ["2", "690", "+ list_rooms result"], ["3", "784", "+ note and is_free"], ["4", "925", "+ book result"]])
add("bullets", ["How do you keep an agent's context under control?",
 "Keep tool results short. Return the three useful lines, not the whole database. That's the single biggest win.",
 "Summarize. After many steps, replace old messages with a short summary of what's been done and what's left.",
 "And use outside memory: a notes file, or a database, that the agent reads and writes through tools, so it doesn't need to carry everything in the conversation."],
 ch="Managing context", head="Keeping the context small",
 items=["Short tool results", "Summarize old steps", "Outside memory through tools", "Watch usage.input_tokens"])
tips(["Result: you can measure context growth", "Tip: log usage on every step", "Tip: trim tool results first"],
 ["The result: you can see exactly how much the agent sends at every step.",
  "A tip. Log the usage numbers on every step, in every agent. They tell you about cost, speed, and when you're near the limit.",
  "Another tip. When context grows too fast, look at tool results first. They're usually the biggest part."])
mistakes(["Tools that return huge results", "Ignoring usage numbers", "Deleting history the model still needs"],
 ["Three mistakes to avoid.", "First, tools that return everything they can find.",
  "Second, never looking at the usage numbers, until the bill arrives.",
  "Third, trimming the conversation carelessly. If you drop a tool result the model still relies on, it may repeat work, or forget a booking it made."])
practice("Step 1 uses 600 input tokens. Each\nstep adds about 100. Roughly how many\ndoes step 21 use?",
 "About 600 + 20 x 100 = 2,600.",
 ["Your turn.", "Step one uses six hundred input tokens. Each step adds about a hundred. Roughly how many does step twenty one use?", "Pause and think.",
  "About two thousand six hundred.", "Six hundred, plus twenty steps of a hundred. And you pay for every step, so the total across all twenty one steps is much bigger."], a_at=3)

# ---------------- Lesson 5
section(5, "Guardrails", "limits, rules and people",
 ["Lesson 5. Guardrails.", "An agent acts on its own. So we decide, in code, how far it can go."], "Lesson 5: Guardrails")
add("bullets", ["Guardrails are the limits you put around an agent.",
 "A step limit, so it can't loop forever, or run up a bill.",
 "Rules in code, inside each tool, like the seat check in book. And tools with the least power they need.",
 "And people. For anything big, costly, or hard to undo, the agent must ask a person first, and accept a no."],
 ch="Kinds of guardrails", head="Guardrails for agents",
 items=["Step limits and budgets", "Rules inside the tools", "Least power for each tool", "People approve big actions"])
worked(5, "hitting the step limit", "Run the two-club goal again, but with\nmax_steps=2. What happens?", "a limit doing its job",
 ["Let's work through an example. The same two-club goal as lesson 3, but with a step limit of two.",
  "Two model calls is too few for this goal. Let's see what our code does."])
api("Hitting the step limit", ["We build the agent with max steps equal to two.",
 "The same goal: rooms on Tuesday at fifteen hundred for Chess and Debate.",
 "Here's the log. Step one: list rooms. Step two: it checks all three rooms at once. A one free, B two booked by Chess, the Lab free.",
 "And then our code stops it: stopped, step limit reached. No booking was made, and nothing was left half done, because the agent hadn't started to act yet."],
 ["# world, tools, Agent, SYS as before"] + RUN4, [],
 [{"hl": [1]}, {"hl": [2, 3, 4, 5]}, {"hl": [5], "out": 8}, {"hl": [5], "out": 99}],
 ch="Hitting the step limit", stack=True, maxh=5.4, pre=SETUP + TEXT + WORLD + TOOLDEF + AGENT + ACT + SYS)
add("table", ["Step by step.",
 "Step one: list rooms.",
 "Step two: three is free calls, in parallel.",
 "Then the limit. The loop ended before a third model call, and run returned our stop message.",
 "In a real app, you'd log this, and tell the user the request needs more steps, or a person. A limit that's too low is easy to raise. A loop with no limit is a real risk."],
 ch="Step by step", head="Step by step: the limit", cols=["Step", "What happened"], widths=[2.6, 9.6],
 rows=[["1", "list_rooms"], ["2", "is_free A1, B2, Lab"], ["Limit", "Stopped: step limit reached"], ["Booked", "Nothing"]])
add("bullets", ["Step limits are the simplest budget. Real apps often add more.",
 "A token budget: add up the input and output tokens from each response, and stop when the total passes a limit you choose.",
 "A time limit: stop if a run takes longer than, say, two minutes, so a user is never left waiting forever.",
 "And an action limit: at most a few bookings, emails or payments per run. Each limit is just an if statement in your loop, and each one makes the agent safer to leave running."],
 ch="Budgets", head="Budgets: tokens, time, actions",
 items=["Token budget from usage", "Time limit per run", "Limit on actions per run", "Each one: an if in the loop"])
add("bullets", ["How does a person approve an action?",
 "Before running a big action, the agent's code asks: may I book A one for the Band, twenty eight students? Yes or no.",
 "If the answer is yes, the tool runs. If it's no, the tool returns an error, like: a teacher said no. The model reads that, and must work around it, or report it.",
 "Our Agent already has an approve method for this. It says yes to everything. In the final program, we'll make it ask."],
 ch="Approval", head="A person in the loop",
 items=["Ask before big actions", "Yes: the tool runs", "No: an error the model must respect", "Agent.approve, ready to change"])
tips(["Result: the limit stopped the agent safely", "Tip: set limits on steps and spending", "Tip: approval for big actions"],
 ["The result: the step limit stopped the agent cleanly, before it did anything.",
  "A tip. Set limits on steps, and in real apps on spending too, and log whenever one is hit.",
  "Another tip. Put a person in the loop for anything big, costly, or hard to undo."])
mistakes(["No step limit", "Tools with too much power", "Letting the model override a 'no'"],
 ["Three mistakes to avoid.", "First, no step limit.",
  "Second, tools that can do far more than the job needs, like a tool that can delete any booking, when the agent only ever needs to add one.",
  "Third, letting a no be argued away. A refusal must be enforced in code, not just mentioned in the prompt."])
practice("An agent can send emails to parents.\nName two guardrails you'd add.",
 "e.g. a person approves each email;\na daily limit on emails sent.",
 ["Your turn.", "An agent can send emails to parents. Name two guardrails you would add.", "Pause and think.",
  "For example: a person approves each email before it's sent.", "And a limit in code on how many emails can go out in a day. Others are good too, like only sending to addresses in the school's own list."], a_at=3)

# ---------------- Whole-unit example
section("", "The Whole Unit", "a club-fair agent",
 ["The whole unit, in one program.", "We'll finish with an agent that books rooms for a club fair, with a teacher in the loop."], "The whole unit: a club-fair agent")
add("bullets", ["Here is the task. On Thursday at fifteen hundred, the school holds a club fair. Band has twenty eight students, Robotics eighteen, and Chess ten.",
 "The agent must book a room for each club, with enough seats.",
 "Any booking for more than twenty students needs a teacher's approval.",
 "And at the end it must report honestly: what's booked, and what isn't. We'll also print the real bookings from our data, to check its report."],
 ch="The task", head="The task: a club-fair agent",
 items=["Thursday 15:00: Band 28, Robotics 18, Chess 10", "Enough seats for each", "Over 20 students: teacher approves", "Honest report, checked in code"])
code("A teacher in the loop", ["Teacher holds the teacher's answers. In this demo they're written in advance, so the run is repeatable: the answer for Band is no.",
 "School agent is an Agent with a new approve method.",
 "Twenty students or fewer: approved straight away.",
 "Otherwise it asks the teacher, prints the question and the answer, and returns it. In a real app, this is where you'd show a button, or send a message, and wait."],
 CAPA, [], [{"hl": [0]}, {"hl": [2, 3]}, {"hl": [4, 5]}, {"hl": [6, 7, 8, 9, 10]}],
 ch="A teacher in the loop", run=False, maxh=5.0)
api("The club-fair agent: a run", ["We make a school agent, with a step limit of ten.",
 "The goal: club fair, Thursday fifteen hundred: book rooms for Band, twenty eight students, Robotics, eighteen, and Chess, ten.",
 "We show the answer, and then print the real Thursday bookings, straight from our data.",
 "Here's the log. List rooms. Then is free for A one, B two and the Lab, all free.",
 "Then three bookings in one step. Band in A one: the teacher is asked, and says no, so book returns, error, a teacher said no. Robotics in the Lab: booked. Chess in B two: booked.",
 "The report: for Thursday at fifteen hundred, I booked Robotics in the Lab and Chess in B two, but Band's booking for A one was refused, with the message: a teacher said no. A one is the only room with enough seats for twenty eight students, so Band has no room yet. You could ask the teacher about A one, or I can try another time.",
 "And the real bookings agree: Lab, Robotics. B two, Chess."],
 ["# Agent, SchoolAgent, tools as before"] + CAPR, [],
 [{"hl": [1]}, {"hl": [2, 3, 4]}, {"hl": [5, 6, 7]}, {"hl": [5], "out": 8}, {"hl": [5], "out": 15}, {"hl": [5], "out": 22}, {"hl": [7], "out": 99}],
 ch="The club-fair agent: a run", stack=True, maxh=6.8, y=-0.62, pre=SETUP + TEXT + WORLD + TOOLDEF + AGENT + ACT + SYS + CAPA)
add("table", ["Step by step.",
 "Step one: list rooms. Step two: three is free calls at once.",
 "Step three: three book calls at once. Our code asked the teacher about Band, the only club over twenty, and enforced the no.",
 "Robotics and Chess were booked, each in a room that fits.",
 "Step four: an honest report. It didn't pretend Band was booked, it didn't try to squeeze Band into a smaller room, and it suggested what to do next. And the real data matches the report."],
 ch="Step by step", head="Step by step: the club fair", cols=["Club", "Room", "Approval", "Result"], widths=[3.0, 2.4, 3.4, 3.4],
 rows=[["Band (28)", "A1", "Teacher: no", "Not booked"], ["Robotics (18)", "Lab", "Not needed", "Booked"], ["Chess (10)", "B2", "Not needed", "Booked"]])
add("bullets", ["What could still go wrong?",
 "The teacher's answers were written in advance. A real app must wait for a real person, perhaps for hours, and save the agent's progress meanwhile.",
 "The agent could book a room for the wrong club name, or a slot in the wrong format. Check those values in code, too.",
 "And nothing stops it from booking the same club twice at different times. If that matters, add the rule to book."],
 ch="What could go wrong", head="What could still go wrong?",
 items=["Real approvals take time", "Check names and slot formats", "Double bookings for one club", "Every rule you need, in code"])
add("table", ["Let's connect the program to the lessons.",
 "An open goal, in plain words, for three clubs: lesson 1.",
 "The Agent class, its loop, and act: lesson 2.",
 "Checking first, then acting, in sensible steps: lesson 3.",
 "The whole conversation carried from step to step: lesson 4.",
 "And a step limit, rules in book, and a teacher who can say no: lesson 5."],
 ch="Where each part came from", head="Where each part came from", cols=["Part of the program", "Lesson"], widths=[8.6, 3.6],
 rows=[["Open goal in plain words", "1"], ["Agent loop and act()", "2"], ["Check, then act", "3"], ["History carried each step", "4"], ["Limits, rules, approval", "5"]])
add("bullets", ["How do you test an agent? Not by one lucky run.",
 "Write a set of goals: easy ones, ones with surprises, like Chess already booked, and ones that can't be done, like forty students.",
 "For each goal, check the final state in code: which bookings exist. And check the tool log: no forbidden calls, and a sensible number of steps.",
 "Run the set again after every change to the prompt, the tools, or the model. Agents can change behaviour in surprising ways."],
 ch="Testing agents", head="Testing an agent",
 items=["A set of goals, easy to impossible", "Check the final state in code", "Check the tool log and step count", "Re-run after every change"])
add("bullets", ["How could you grow this agent?",
 "Add a cancel tool that can only cancel bookings this agent made, never anyone else's.",
 "Let it try other time slots when a room is full, and offer the choices to a person.",
 "Save each run's goal, tool log and result to a file, so you can review what it did yesterday.",
 "And in the next unit, we'll build a complete agent project from start to finish, using everything from this course."],
 ch="Going further", head="Going further",
 items=["A safe cancel tool", "Suggest other time slots", "Save every run to a log file", "Next unit: a complete project"])
add("bullets", ["Let's collect the whole unit in five lines.",
 "Use a workflow when you can write the steps down, and an agent when you can't.",
 "An agent is a loop: model, tools, results, repeat, until done or a limit.",
 "Asking for a short plan first helps with goals that have several parts.",
 "The context grows with every step, so keep tool results short, and watch the usage.",
 "And guardrails: step limits, rules in code, and people for big decisions."],
 ch="The unit in five lines", head="The unit in five lines",
 items=["Workflow if you can list the steps", "Loop: model, tools, results", "Short plan first", "Context grows: keep it small", "Limits, rules, people"])
practice("The teacher says no to Band. Should\nthe agent try to book Band into the\nLab (20 seats) instead?",
 "No: it's too small, and book() would\nrefuse anyway. Report it honestly.",
 ["One last question.", "The teacher says no to Band in A one. Should the agent try to book Band into the Lab, with twenty seats, instead?", "Pause and think.",
  "No. Twenty eight students won't fit in twenty seats, and our book function would refuse anyway.", "The right move is exactly what our agent did: report it honestly, and suggest asking the teacher, or another time."], a_at=3)
add("outro", ["That's Unit 7. You've built a real agent: a loop that lets the model choose its steps, while your code runs every action, keeps the rules, and can stop it.",
 "Try it yourself: add a cancel tool that only cancels bookings the agent made in this run, and give the agent a goal that needs it, like moving Chess to a bigger room.",
 "And notice how little code it took. The model brings the decisions. Your code brings the tools, the rules, and the limits.",
 "If this video helped you, subscribe to Sigma AI Academy.",
 "In Unit 8, the final unit, we put the whole course together, and build a complete A I agent project, from idea to a program you can run. See you there."], next="Next: Unit 8, A Complete Agent Project")

load_api(S, META["slug"])
if __name__ == "__main__":
    import sys
    if "capture" in sys.argv: capture(S, META["slug"], redo=sys.argv[sys.argv.index("capture") + 1:])
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), s["head"], l)
