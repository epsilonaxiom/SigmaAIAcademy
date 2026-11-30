META = dict(
 slug="intro_ai_u2", course="Intro to AI", unit_no=2, unit="Solving Problems with Search",
 title="How AI Solves Problems: Search, BFS, DFS, A* and Minimax Explained | Intro to AI Unit 2",
 summary="See how an AI plans a route, solves a puzzle or picks a move in a game. Learn to describe any problem with states, actions and goals, how search trees grow, how breadth-first and depth-first search explore them, how heuristics and A* search find the best path faster, and how minimax chooses moves in two-player games. Every lesson is followed by a step-by-step worked example with tips and a practice question, and the video ends with one longer example that plans the fastest route across a city. No coding or advanced math needed.",
 prev="Intro to AI, Unit 1: What Is AI?", next="Intro to AI, Unit 3: Knowledge, Logic and Uncertainty",
 tags="AI search algorithms, breadth first search, depth first search, A star search, heuristics, minimax, search trees, intro to AI, artificial intelligence for beginners",
 hashtags="#AI #ArtificialIntelligence #SearchAlgorithms",
 thumb=("INTRO TO AI  ·  UNIT 2", "SEARCH", "BFS · A* · MINIMAX", "how AI plans and plays"),
)
S = []
def add(kind, say, ch=None, **k): S.append(dict(kind=kind, say=say, ch=ch, **k))
def section(n, title, sub, say, ch): add("section", say, ch=ch, tag=f"Lesson {n}", title=title, sub=sub)
def worked(n, title, text, sub, say): add("big", say, ch=f"Worked example: {title}", head=f"Worked example {n}: {title}", text=text, sub=sub, sc=0.8)
def tips(items, say): add("bullets", say, ch="Result and tips", head="Result and tips", items=items)
def mistakes(items, say): add("bullets", say, ch="Common mistakes", head="Common mistakes to avoid", items=items)
def practice(q, a, say, **k): add("practice", say, ch="Your turn", q=q, a=a, **k)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Intro to AI, Unit 2: Solving Problems with Search.",
 "How does a map app find your route, and how does a computer choose a chess move? Both use search.",
 "First, you'll learn to describe any problem with states, actions and a goal.",
 "Then you'll see how the choices form a search tree, and why that tree grows so fast.",
 "You'll learn two basic ways to explore it: breadth-first search and depth-first search.",
 "You'll make search smarter with heuristics and the A star algorithm.",
 "And you'll see how a computer plays games with minimax.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course="Intro to AI", unit="Unit 2: Solving Problems with Search",
 topics=["1  States, actions and goals", "2  Search trees", "3  Breadth-first and depth-first search", "4  Heuristics and A* search", "5  Playing games: minimax"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "States, Actions and Goals", "how to describe a problem so a computer can solve it",
 ["Lesson 1. States, actions and goals.", "Before a computer can solve a problem, we have to describe the problem in a very exact way."], "Lesson 1: States, actions and goals")
add("bullets", ["Every search problem has the same four parts.",
 "A state is a snapshot of the situation right now. In a route problem, the state is the place where you are.",
 "The start state is where you begin.",
 "Actions are the moves you are allowed to make. Each action takes you from one state to another.",
 "And the goal is the state you want to reach. Solving the problem means finding a chain of actions from the start to the goal."],
 ch="The four parts of a search problem", head="The four parts of a search problem",
 items=["State: a snapshot of the situation right now", "Start state: where you begin", "Actions: the moves allowed from each state", "Goal: the state you want to reach"])
add("table", ["Let's see the four parts in three different problems.",
 "In route finding, the state is your location. The actions are the roads you can take. The goal is your destination.",
 "In a sliding tile puzzle, the state is the position of every tile. The action is sliding one tile into the gap. The goal is the tiles in order.",
 "In a maze, the state is the square you are standing on. The actions are steps up, down, left or right. And the goal is the exit."],
 ch="Three problems, same four parts", head="Three problems, same four parts", cols=["Problem", "State", "Actions", "Goal"], widths=[2.6, 3.4, 3.4, 2.8], last_hl=False,
 rows=[["Route finding", "Your location", "Take a road", "The destination"], ["Sliding puzzle", "Where every tile is", "Slide a tile into the gap", "Tiles in order"], ["Maze", "The square you are on", "Step up, down, left, right", "The exit"]])
add("bullets", ["All the states together are called the state space. And state spaces get big very quickly.",
 "A small three by three sliding puzzle has about one hundred and eighty thousand reachable states.",
 "The four by four version has about ten trillion.",
 "And a Rubik's cube has about forty-three quintillion. That is forty-three followed by eighteen zeros.",
 "So a computer cannot just list every state. It needs a clever way to search."],
 ch="The state space", head="The state space: every possible state",
 items=["3 × 3 sliding puzzle: about 180,000 states", "4 × 4 sliding puzzle: about 10 trillion states", "Rubik's cube: about 43 quintillion states", "Too many to list, so we need to search cleverly"])
add("bullets", ["A good description leaves out everything that does not matter. This is called abstraction.",
 "For a route, the state does not include the weather, the colour of your car, or the song on the radio.",
 "It keeps only what affects the solution: where you are.",
 "A smaller description means fewer states, and a faster search."],
 ch="Abstraction", head="Abstraction: keep only what matters",
 items=["Leave out details that do not change the answer", "Keep what the actions depend on", "Fewer details means fewer states and a faster search"])
worked(1, "the river puzzle", "A farmer must take a wolf, a goat\nand a cabbage across a river", "The boat holds the farmer and one item.\nAlone together, the wolf eats the goat, and the goat eats the cabbage.",
 ["Let's work through an example. A farmer must take a wolf, a goat and a cabbage across a river. The boat holds the farmer and one item.",
  "If they are left alone, the wolf eats the goat, and the goat eats the cabbage. Let's describe this as a search problem."])
add("table", ["We fill in the four parts, plus the rule.",
 "The state is which bank each of the four is on: the farmer, the wolf, the goat and the cabbage.",
 "The start state is all four on the left bank.",
 "The actions are: the farmer crosses alone, or the farmer crosses with one item.",
 "The goal is all four on the right bank.",
 "And the rule removes unsafe states. The wolf and goat, or the goat and cabbage, can never be left without the farmer."],
 ch="Step by step", head="Step by step: fill in the four parts", cols=["Part", "In the river puzzle"], widths=[2.8, 9.4],
 rows=[["State", "Which bank each of the four is on"], ["Start", "Farmer, wolf, goat and cabbage all on the left bank"], ["Actions", "Farmer crosses alone, or with one item"],
       ["Goal", "All four on the right bank"], ["Rule", "Never leave wolf + goat or goat + cabbage alone"]])
tips(["Result: 16 possible states, only 10 are safe, and 7 crossings solve it", "Tip: write the state as a short list of facts", "Tip: rules remove states; they are not extra actions"],
 ["Here is the result. Four things, each on one of two banks, gives sixteen possible states. Only ten are safe. And the shortest solution takes seven crossings.",
  "A tip. Write the state as a short list of facts, like farmer left, goat right.",
  "Another tip. Rules do not add actions. They remove states you are not allowed to enter."])
mistakes(["Putting useless details into the state", "Forgetting an action, so the solution can never be found", "Describing the goal vaguely: a computer needs an exact test"],
 ["Three mistakes to avoid.", "First, putting useless details into the state. Every extra detail multiplies the number of states.",
  "Second, forgetting an action. If a needed move is missing, no search can ever find the solution.",
  "Third, describing the goal vaguely. A computer needs an exact test for whether a state is the goal."])
practice("A robot vacuum must clean two rooms, A and B.\nWhat should the state include?",
 "Where the robot is, and whether each room is clean or dirty.\nThat gives 2 × 2 × 2 = 8 states.",
 ["Your turn.", "A robot vacuum must clean two rooms, A and B. What should the state include?", "Pause and think.",
  "The state needs the robot's location, and whether each room is clean or dirty.", "Two locations, times two, times two, gives eight states."], a_at=3)

# ---------------- Lesson 2
section(2, "Search Trees", "every choice makes a new branch",
 ["Lesson 2. Search trees.", "Once a problem is described, the computer explores it by building a tree of choices."], "Lesson 2: Search trees")
TREE = dict(nodes={"S": [0, 2.0], "A": [-3.2, 0.3], "B": [3.2, 0.3], "C": [-4.8, -1.5], "D": [-1.6, -1.5], "E": [1.6, -1.5], "F": [4.8, -1.5]},
            edges=[["S", "A"], ["S", "B"], ["A", "C"], ["A", "D"], ["B", "E"], ["B", "F"]])
add("graph", ["Here is how a search tree grows.",
 "The start state sits at the top. It is called the root.",
 "Each action from the start leads to a new state, drawn as a branch going down. Here there are two actions.",
 "From each of those states, we branch again. Now there are four states on the next level.",
 "Each circle is called a node. The number of levels below the root is called the depth."],
 ch="How a search tree grows", head="How a search tree grows", hide=["A", "B", "C", "D", "E", "F"], **TREE,
 steps=[None, {"hl": ["S"], "note": "Root: the start state"}, {"show": ["A", "B"], "note": "Depth 1: one action from the start"},
        {"show": ["C", "D", "E", "F"], "note": "Depth 2: two actions from the start"}, {"note": "Each circle is a node. Depth = number of actions from the root."}])
add("table", ["The number of branches from each node is called the branching factor. It decides how fast the tree grows.",
 "With three choices at every step, depth one has three nodes.",
 "Depth two has three times three, which is nine.",
 "Depth four has eighty-one.",
 "And depth ten has more than fifty-nine thousand. Every extra level multiplies the size by three."],
 ch="Branching factor", head="Branching factor 3: how fast the tree grows", cols=["Depth", "Calculation", "Nodes at that depth"], widths=[2.6, 5.2, 4.4],
 rows=[["1", "3", "3"], ["2", "3 × 3", "9"], ["4", "3 × 3 × 3 × 3", "81"], ["10", "3 multiplied by itself 10 times", "59,049"]])
add("bullets", ["This fast growth has a name: the combinatorial explosion.",
 "Chess has about thirty-five possible moves in a typical position.",
 "Looking just four moves ahead already means about one and a half million positions.",
 "Looking ten moves ahead means millions of billions.",
 "So the big question of this unit is not whether to search. It is which nodes to look at first."],
 ch="The combinatorial explosion", head="The combinatorial explosion",
 items=["Chess: about 35 moves in a typical position", "4 moves ahead: about 1.5 million positions", "10 moves ahead: millions of billions", "The real question: which nodes do we look at first?"])
add("bullets", ["Two words describe how a search keeps track of its work.",
 "The frontier is the list of nodes we have found, but not yet explored. It is the edge of what we know.",
 "The explored set is the list of states we have already visited.",
 "Checking the explored set stops the search from going in circles, such as driving from A to B and straight back to A."],
 ch="Frontier and explored set", head="Two lists every search keeps",
 items=["Frontier: nodes found but not yet explored", "Explored set: states already visited", "The explored set stops the search going in circles"])
worked(2, "how big is the tree?", "A puzzle has 4 possible moves at every step.\nThe solution is 5 moves deep.", "How many nodes are at depth 5?\nHow long would checking them take?",
 ["Let's work through an example. A puzzle has four possible moves at every step, and the solution is five moves deep.",
  "How many nodes are there at depth five? And how long would it take to check them?"])
add("table", ["We multiply by four at every level.",
 "Depth one: four nodes.",
 "Depth two: four times four, sixteen.",
 "Depth three: sixty-four.",
 "Depth four: two hundred and fifty-six.",
 "Depth five: one thousand and twenty-four."],
 ch="Step by step", head="Step by step: multiply by 4 each level", cols=["Depth", "Calculation", "Nodes"], widths=[3.0, 5.2, 4.0],
 rows=[["1", "4", "4"], ["2", "4 × 4", "16"], ["3", "16 × 4", "64"], ["4", "64 × 4", "256"], ["5", "256 × 4", "1,024"]])
tips(["Result: 1,024 nodes at depth 5, easy for a computer", "But at depth 20 the same puzzle has over a trillion", "Tip: nodes at depth d = branching factor multiplied d times"],
 ["The result: one thousand and twenty-four nodes at depth five. A computer checks that in a blink.",
  "But the same puzzle at depth twenty has more than a trillion nodes at that level. Depth matters far more than you expect.",
  "The tip. To count the nodes at a depth, multiply the branching factor by itself that many times."])
mistakes(["Adding instead of multiplying the branches", "Confusing the tree with the map: one place can appear many times in the tree", "Assuming a faster computer fixes the explosion"],
 ["Three mistakes to avoid.", "First, adding instead of multiplying. Three choices over four steps is three times three times three times three, not three plus three plus three plus three.",
  "Second, confusing the tree with the map. The same place can appear many times in the tree, once for every route that reaches it.",
  "Third, assuming a faster computer fixes the explosion. A computer twice as fast only gets a tiny bit deeper."])
practice("A tree has branching factor 2.\nHow many nodes are at depth 6?",
 "2 × 2 × 2 × 2 × 2 × 2 = 64 nodes.",
 ["Your turn.", "A tree has a branching factor of two. How many nodes are at depth six?", "Pause and work it out.",
  "Multiply two by itself six times.", "The answer is sixty-four nodes."], a_at=3)

# ---------------- Lesson 3
section(3, "Breadth-First and Depth-First Search", "two ways to explore the same tree",
 ["Lesson 3. Breadth-first and depth-first search.", "These are the two most basic search methods. They differ in just one thing: which node on the frontier they explore next."], "Lesson 3: Breadth-first and depth-first search")
G2 = dict(nodes={"S": [-5.2, 0], "A": [-2.6, 1.5], "C": [0, 1.5], "D": [2.6, 1.5], "G": [5.2, 0], "B": [0, -1.5]},
          edges=[["S", "A"], ["S", "B"], ["A", "C"], ["C", "D"], ["D", "G"], ["B", "G"]])
add("compare", ["Here is the idea of each one.",
 "Breadth-first search explores level by level. It looks at everything one step away, then everything two steps away, and so on.",
 "Its frontier works like a queue at a shop. The node that has waited longest goes first.",
 "It always finds a path with the fewest steps.",
 "Depth-first search dives down one branch as far as it can, before it tries another.",
 "Its frontier works like a stack of plates. The newest node goes first.",
 "It uses much less memory, but the path it finds can be long."],
 ch="The two ideas", head="Two ways to explore",
 left=dict(title="Breadth-first (BFS)", items=["Explores level by level", "Frontier is a queue: oldest first", "Finds the fewest-steps path"]),
 right=dict(title="Depth-first (DFS)", items=["Dives down one branch first", "Frontier is a stack: newest first", "Little memory, but paths can be long"]))
add("graph", ["Let's watch breadth-first search on this small map. We start at S and want to reach G.",
 "First it explores S, and finds its neighbours, A and B. They join the queue.",
 "A has waited longest, so it goes next. Exploring A finds C.",
 "Next in the queue is B. Exploring B finds G, the goal.",
 "The path is S, B, G: just two steps. Breadth-first search found the shortest route."],
 ch="BFS on a map", head="Breadth-first search on a map", **G2,
 steps=[{"hl": ["S"], "note": "Frontier (queue): S"}, {"done": ["S"], "hl": ["A", "B"], "edges": [["S", "A"], ["S", "B"]], "ecol": "#94a3b8", "note": "Explore S.   Frontier: A, B"},
        {"done": ["A"], "hl": ["C"], "note": "Explore A.   Frontier: B, C"}, {"done": ["B"], "hl": ["G"], "note": "Explore B.   G found!"},
        {"done": ["G"], "edges": [["S", "B"], ["B", "G"]], "note": "Path: S → B → G   (2 steps, the fewest possible)"}])
add("graph", ["Now depth-first search on the same map, trying neighbours in alphabetical order.",
 "It explores S, and then dives into A straight away.",
 "From A it goes deeper to C, and then deeper again to D.",
 "From D it reaches G, the goal.",
 "The path is S, A, C, D, G: four steps. It found a path, but not the shortest one."],
 ch="DFS on the same map", head="Depth-first search on the same map", **G2,
 steps=[{"hl": ["S"], "note": "Frontier (stack): S"}, {"done": ["S", "A"], "edges": [["S", "A"]], "note": "Explore S, then dive to A"},
        {"done": ["C", "D"], "edges": [["A", "C"], ["C", "D"]], "note": "Keep going deeper: C, then D"}, {"done": ["G"], "edges": [["D", "G"]], "note": "G found!"},
        {"note": "Path: S → A → C → D → G   (4 steps, not the shortest)"}])
add("table", ["So which one should you use? It depends on the problem.",
 "Breadth-first search always finds the fewest steps, but it must remember a whole level of the tree, so it needs a lot of memory.",
 "Depth-first search needs very little memory, but it gives no promise about path length, and in an endless space it can get lost down one branch.",
 "Use breadth-first when the solution is near the start. Use depth-first when memory is tight, or when any solution will do."],
 ch="Which one to use", head="BFS or DFS: which one to use", cols=["", "Breadth-first", "Depth-first"], widths=[3.2, 4.5, 4.5], last_hl=False,
 rows=[["Path found", "Fewest steps, always", "Any path, maybe long"], ["Memory", "A lot: a whole level", "Little: one branch"], ["Best when", "The goal is near the start", "Memory is tight, or any solution will do"]])
worked(3, "trace BFS by hand", "Run breadth-first search from S to G", "Keep a queue. Explore the oldest node first.\nNeighbours are added in alphabetical order.",
 ["Let's work through an example. We'll run breadth-first search by hand, on the same map, and write down the queue at every step.",
  "The rule is simple. Take the node at the front of the queue, explore it, and add its new neighbours to the back."])
add("table", ["Here is the trace.",
 "Step one. We take S from the queue. Its neighbours are A and B. The queue is now A, B.",
 "Step two. We take A. Its new neighbour is C. The queue is now B, C.",
 "Step three. We take B. Its new neighbour is G, and G is the goal. We stop.",
 "To read the path, we walk backwards. G came from B, and B came from S."],
 ch="Step by step", head="Step by step: the queue at every step", cols=["Step", "Explore", "New neighbours", "Queue after"], widths=[1.8, 2.6, 3.8, 4.0],
 rows=[["1", "S", "A, B", "A, B"], ["2", "A", "C", "B, C"], ["3", "B", "G (goal!)", "stop"], ["Path", "S → B → G", "walk backwards from G", "2 steps"]])
tips(["Result: S → B → G, after exploring only 3 nodes", "Tip: remember each node's parent, so you can read the path backwards", "Tip: never add a state that is already explored or already waiting"],
 ["The result: the path S, B, G, found after exploring only three nodes.",
  "A tip. Remember each node's parent, the node it was found from. That is how you read the path backwards at the end.",
  "Another tip. Never add a state that has already been explored, or is already waiting in the queue."])
mistakes(["Taking the newest node in BFS: that turns it into DFS", "Thinking DFS is wrong because its path is longer", "Forgetting the explored set and looping forever"],
 ["Three mistakes to avoid.", "First, taking the newest node in breadth-first search. That quietly turns it into depth-first search.",
  "Second, thinking depth-first search is wrong because its path is longer. It solves a different need: low memory.",
  "Third, forgetting the explored set. Without it, the search can loop forever between two states."])
practice("A maze solution is 3 steps from the start,\nbut some corridors are 500 steps long. BFS or DFS?",
 "BFS. It checks everything within 3 steps first.\nDFS might walk 500 steps down a dead end.",
 ["Your turn.", "A maze solution is three steps from the start, but some corridors are five hundred steps long. Would you use breadth-first or depth-first search?",
  "Pause and decide.", "Breadth-first. It checks everything within three steps before going further.", "Depth-first might walk five hundred steps down a dead end before it comes back."], a_at=3)

# ---------------- Lesson 4
section(4, "Heuristics and A* Search", "searching with a sense of direction",
 ["Lesson 4. Heuristics and A star search.", "Breadth-first and depth-first search are blind. They have no idea where the goal is. Now we give the search a sense of direction."], "Lesson 4: Heuristics and A* search")
add("bullets", ["A heuristic is a quick estimate of how far a state is from the goal.",
 "For routes, a good heuristic is the straight-line distance to the destination. It is easy to compute, even though real roads are longer.",
 "For a sliding puzzle, a simple heuristic is the number of tiles in the wrong place.",
 "A heuristic is not the true answer. It is an educated guess that tells the search which way looks promising."],
 ch="What a heuristic is", head="Heuristic: a quick estimate of distance to the goal",
 items=["Routes: straight-line distance to the destination", "Sliding puzzle: number of tiles in the wrong place", "Not the true answer: an educated guess"])
add("bullets", ["A star search gives every node on the frontier a score, using three numbers.",
 "The letter g is the cost so far: the real distance from the start to this node.",
 "The letter h is the heuristic: the estimated distance from this node to the goal.",
 "And f is g plus h: the estimated total length of a route through this node.",
 "A star always explores the node with the smallest f. In other words, the route that looks shortest overall."],
 ch="The A* score: f = g + h", head="A* search: f = g + h",
 items=["g: real cost from the start to this node", "h: estimated cost from this node to the goal", "f = g + h: estimated total cost through this node", "Always explore the node with the smallest f"])
add("compare", ["Why add g and h together? Compare A star with a simpler idea, greedy search.",
 "Greedy search looks only at h. It always runs towards whatever looks closest to the goal.",
 "It is fast, but it ignores how far it has already travelled.",
 "So it can be lured down a route that starts well and ends badly.",
 "A star counts both the road behind and the road ahead.",
 "It explores a few more nodes than greedy search.",
 "But if the heuristic never overestimates, A star is guaranteed to find the cheapest path."],
 ch="Greedy search and A*", head="Greedy search and A*",
 left=dict(title="Greedy: uses h only", items=["Runs towards what looks closest", "Ignores the distance already travelled", "Can end up on a longer route"]),
 right=dict(title="A*: uses g + h", items=["Counts the road behind and ahead", "Explores a few more nodes", "Finds the cheapest path, if h never overestimates"]))
add("bullets", ["That condition has a name. A heuristic that never overestimates is called admissible.",
 "Straight-line distance is admissible, because no road can be shorter than a straight line.",
 "If a heuristic overestimates, A star may skip the best route, thinking it is worse than it is.",
 "And the closer the estimate is to the truth, the fewer nodes A star has to explore."],
 ch="Admissible heuristics", head="A good heuristic never overestimates",
 items=["Admissible: the estimate is never more than the true cost", "Straight-line distance is admissible", "A closer estimate means fewer nodes explored"])
G4 = dict(nodes={"S": [-5.2, 0], "A": [-0.8, 1.7], "B": [-2.6, -1.6], "C": [2.0, -1.6], "G": [5.2, 0]},
          edges=[["S", "A", "4"], ["S", "B", "2"], ["A", "G", "5"], ["B", "C", "3"], ["C", "G", "2"]],
          labels={"S": "S\nh=6", "A": "A\nh=4", "B": "B\nh=5", "C": "C\nh=2", "G": "G\nh=0"}, nsc=1.35)
worked(4, "run A* by hand", "Find the cheapest route from S to G", "Road lengths are in kilometres.\nh is the straight-line estimate to G:   S 6,  A 4,  B 5,  C 2,  G 0",
 ["Let's work through an example. We want the cheapest route from S to G on a small road map.",
  "The numbers on the roads are kilometres. And h is the straight-line estimate from each town to G."])
add("graph", ["Here is the map. Each town shows its estimate h.",
 "We explore S. Town A gets g four, plus h four: f is eight. Town B gets g two, plus h five: f is seven.",
 "B has the smaller f, so we explore B. That reaches C, with g five, plus h two: f is seven.",
 "The frontier now holds A with eight and C with seven. We explore C. That reaches G, with g seven, plus h zero: f is seven.",
 "G has the smallest f, and it is the goal. The cheapest route is S, B, C, G: seven kilometres. Town A was never explored."],
 ch="Step by step", head="Step by step: always explore the smallest f", **G4,
 steps=[{"hl": ["S"], "note": "Start at S"}, {"done": ["S"], "hl": ["A", "B"], "note": "A: f = 4 + 4 = 8        B: f = 2 + 5 = 7"},
        {"done": ["B"], "hl": ["C"], "edges": [["S", "B"]], "note": "Explore B.   C: f = 5 + 2 = 7"}, {"done": ["C"], "hl": ["G"], "edges": [["B", "C"]], "note": "Explore C.   G: f = 7 + 0 = 7"},
        {"done": ["G"], "edges": [["C", "G"]], "note": "Route: S → B → C → G = 7 km.   A was never explored."}])
tips(["Result: S → B → C → G, 7 km (the other route, S → A → G, is 9 km)", "Greedy search would pick A first (h = 4) and end with 9 km", "Tip: g is measured along the roads you took; h is only an estimate"],
 ["The result: S, B, C, G, at seven kilometres. The other route, through A, is nine.",
  "Notice that greedy search would have picked A first, because A looks closer to the goal. It would have ended with the nine kilometre route.",
  "The tip. Keep g and h separate in your head. g is measured along the roads you actually took. h is only an estimate."])
mistakes(["Choosing by h alone: that is greedy search, not A*", "Adding the heuristics along the path instead of the road costs", "Using a heuristic that overestimates"],
 ["Three mistakes to avoid.", "First, choosing the next node by h alone. That is greedy search, not A star.",
  "Second, adding up the heuristics along the path. g is the sum of the road costs, never the sum of the estimates.",
  "Third, using a heuristic that overestimates. Then A star can miss the best route."])
practice("On the frontier:  P with g = 6, h = 3   and   Q with g = 4, h = 4.\nWhich one does A* explore next?",
 "Q.   f(P) = 6 + 3 = 9,   f(Q) = 4 + 4 = 8.   The smaller f goes first.",
 ["Your turn.", "The frontier holds two nodes. P has g six and h three. Q has g four and h four. Which one does A star explore next?",
  "Pause and work out f for each.", "P has f nine, and Q has f eight.", "So A star explores Q, the one with the smaller f."], a_at=3)

# ---------------- Lesson 5
section(5, "Playing Games: Minimax", "search when someone is playing against you",
 ["Lesson 5. Playing games with minimax.", "So far, nothing was working against us. In a game, there is an opponent who wants us to lose."], "Lesson 5: Playing games with minimax")
add("bullets", ["A game can be drawn as a tree too. It is called a game tree.",
 "The root is the current position. Each branch is a legal move.",
 "The levels alternate. On one level it is my move, and on the next it is my opponent's.",
 "At the bottom, each final position gets a score: high if it is good for me, low if it is good for my opponent.",
 "I am called MAX, because I want the highest score. My opponent is called MIN, because they want the lowest."],
 ch="Game trees", head="Game trees: MAX against MIN",
 items=["Root: the current position; branches: legal moves", "Levels alternate: my move, then my opponent's", "Final positions get a score: high is good for me", "I am MAX; my opponent is MIN"])
add("bullets", ["The minimax rule is one sentence: assume your opponent plays their best move.",
 "At a MIN level, the opponent will choose the lowest score, so that level is worth the minimum of its branches.",
 "At a MAX level, I choose the highest score, so that level is worth the maximum.",
 "We fill in the scores from the bottom of the tree up to the top. Then, at the root, I simply take the best move."],
 ch="The minimax rule", head="The minimax rule",
 items=["Assume the opponent plays their best move", "MIN level: take the lowest score below", "MAX level: take the highest score below", "Work from the bottom of the tree up to the root"])
GT = dict(nodes={"R": [0, 2.1], "A": [-4.2, 0.4], "B": [0, 0.4], "C": [4.2, 0.4],
                 "a1": [-5.4, -1.5], "a2": [-4.2, -1.5], "a3": [-3.0, -1.5], "b1": [-1.2, -1.5], "b2": [0, -1.5], "b3": [1.2, -1.5], "c1": [3.0, -1.5], "c2": [4.2, -1.5], "c3": [5.4, -1.5]},
          edges=[["R", "A"], ["R", "B"], ["R", "C"], ["A", "a1"], ["A", "a2"], ["A", "a3"], ["B", "b1"], ["B", "b2"], ["B", "b3"], ["C", "c1"], ["C", "c2"], ["C", "c3"]],
          labels={"R": "MAX", "a1": "4", "a2": "9", "a3": "6", "b1": "2", "b2": "7", "b3": "8", "c1": "10", "c2": "3", "c3": "5"}, yoff=0.1)
worked(5, "minimax on a small tree", "I can play move A, B or C.\nThen my opponent replies.", "The numbers at the bottom are my final scores.\nWhich move should I choose?",
 ["Let's work through an example. I can play move A, B or C. After each one, my opponent has three replies.",
  "The numbers at the bottom are my final scores. Which move should I choose?"])
add("graph", ["Here is the tree. I am MAX at the top, and my opponent, MIN, chooses in the middle.",
 "Look at move A. My opponent picks the lowest of four, nine and six. So A is worth four.",
 "Look at move B. The lowest of two, seven and eight is two. So B is worth two.",
 "Look at move C. It has a ten, which looks tempting. But my opponent would pick three. So C is worth only three.",
 "Now it is my turn. The highest of four, two and three is four. So I should play move A."],
 ch="Step by step", head="Step by step: scores move up the tree", **GT,
 steps=[{"note": "Top: my move (MAX).   Middle: my opponent's reply (MIN)."}, {"hl": ["A"], "labels": {"A": "4"}, "note": "A = min(4, 9, 6) = 4"},
        {"hl": ["B"], "labels": {"B": "2"}, "note": "B = min(2, 7, 8) = 2"}, {"hl": ["C"], "labels": {"C": "3"}, "note": "C = min(10, 3, 5) = 3"},
        {"done": ["R", "A"], "labels": {"R": "4"}, "edges": [["R", "A"]], "note": "Root = max(4, 2, 3) = 4.   Play move A."}])
tips(["Result: play A, with a guaranteed score of at least 4", "Tip: do not chase the biggest number; the opponent will not allow it", "Tip: always fill the tree from the bottom up"],
 ["The result: play move A. It guarantees me a score of at least four, whatever my opponent does.",
  "A tip. Do not chase the biggest number on the board. The ten under move C will never happen, because my opponent will not allow it.",
  "Another tip. Always fill the tree from the bottom up."])
add("bullets", ["Real games are far too big to search to the end. So game programs add two ideas.",
 "First, they stop at a fixed depth, and use an evaluation function to score the position. In chess, that could count the value of the pieces.",
 "Second, they use pruning. They skip branches that cannot possibly change the decision.",
 "With both ideas, Deep Blue searched about two hundred million chess positions every second, as we saw in Unit 1."],
 ch="Minimax in real games", head="Minimax in real games",
 items=["Too big to search to the end", "Stop at a depth and score the position with an evaluation function", "Pruning: skip branches that cannot change the decision", "Deep Blue searched about 200 million positions a second"])
mistakes(["Picking the move with the biggest single score", "Taking the maximum at the opponent's level", "Assuming the opponent will make a mistake"],
 ["Three mistakes to avoid.", "First, picking the move with the biggest single score underneath it.",
  "Second, taking the maximum at the opponent's level. On their turn, it is always the minimum.",
  "Third, assuming the opponent will make a mistake. Minimax plans for their best play. If they do slip, you simply do even better."])
practice("Move X leads to scores 5 and 1. Move Y leads to scores 3 and 4.\nThe opponent picks the reply. Which move is better?",
 "Y.   X = min(5, 1) = 1.   Y = min(3, 4) = 3.   max(1, 3) = 3.",
 ["Your turn.", "Move X leads to scores five and one. Move Y leads to scores three and four. The opponent picks the reply. Which move is better for me?",
  "Pause and apply minimax.", "X is worth the minimum of five and one, which is one. Y is worth the minimum of three and four, which is three.", "Three beats one, so move Y is better."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 2 together with one bigger example.", "We'll plan a delivery route across a small city, using everything from this unit."],
 ch="Putting Unit 2 together: the fastest delivery route", tag="Putting Unit 2 together", color="#ffd166", title="The Fastest Delivery Route", sub="one realistic problem, every idea from this unit")
CITY = dict(nodes={"H": [-5.4, 0.2], "P": [-1.8, 1.8], "M": [-3.2, -1.6], "S": [0.2, -0.5], "L": [2.8, -1.5], "T": [5.4, 0.4]},
            edges=[["H", "P", "4"], ["H", "M", "3"], ["P", "T", "9"], ["M", "S", "3"], ["S", "L", "2"], ["L", "T", "2"], ["P", "S", "4"]])
add("graph", ["Here is the problem. A delivery rider is at home, marked H, and must reach the train station, marked T.",
 "The other places are the park, the mall, the school and the library.",
 "The number on each road is the travel time in minutes.",
 "We want the fastest route. And we want to find it without checking every possible route."],
 ch="The problem", head="The problem: from Home (H) to the Station (T)", **CITY,
 steps=[{"hl": ["H", "T"], "note": "H = Home (start)        T = Station (goal)"}, {"note": "P = Park    M = Mall    S = School    L = Library"},
        {"note": "Numbers on the roads: minutes of travel"}, {"note": "Goal: the fastest route from H to T"}])
add("table", ["Step one. Describe it as a search problem, as in Lesson 1.",
 "The state is the place where the rider is. There are six states.",
 "The start state is home.",
 "The actions are: ride along one road to a neighbouring place.",
 "The goal is the station. And the cost of a route is its total minutes."],
 ch="Step 1: describe the problem", head="Step 1: states, actions and goal", cols=["Part", "In the delivery problem"], widths=[2.8, 9.4],
 rows=[["State", "The place where the rider is (6 states)"], ["Start", "Home (H)"], ["Actions", "Ride one road to a neighbouring place"], ["Goal and cost", "Reach the station (T); cost = total minutes"]])
add("graph", ["Step two. Try breadth-first search, from Lesson 3.",
 "It explores home, and finds the park and the mall.",
 "It explores the park next, and finds the station straight away.",
 "So breadth-first search answers: home, park, station. That is the fewest roads, just two. But it takes four plus nine, thirteen minutes.",
 "Fewest roads is not the same as fastest. To use the minutes, we need A star."],
 ch="Step 2: breadth-first search", head="Step 2: breadth-first search finds the fewest roads", **CITY,
 steps=[{"hl": ["H"], "note": "Frontier: H"}, {"done": ["H"], "hl": ["P", "M"], "note": "Explore H.   Frontier: M, P"}, {"done": ["P"], "hl": ["T"], "note": "Explore P.   T found!"},
        {"edges": [["H", "P"], ["P", "T"]], "ecol": "#ef476f", "note": "H → P → T:   2 roads, but 4 + 9 = 13 minutes"}, {"note": "Fewest roads is not the same as fastest"}])
add("table", ["Step three. Run A star, from Lesson 4. Our heuristic is the straight-line time to the station: home eight, park six, mall six, school four, library two.",
 "Explore home. The park gets four plus six, ten. The mall gets three plus six, nine.",
 "Explore the mall, the smallest. The school gets six plus four, ten.",
 "The park and the school are tied at ten. Explore the park. The station gets thirteen plus zero, thirteen.",
 "Explore the school. The library gets eight plus two, ten.",
 "Explore the library. Now the station can be reached in ten, which beats thirteen. The station is the smallest, and it is the goal."],
 ch="Step 3: A* search", head="Step 3: A* search   (h:  H 8,  P 6,  M 6,  S 4,  L 2,  T 0)", cols=["Explore", "New scores: g + h = f", "Frontier after"], widths=[2.0, 6.8, 3.6],
 rows=[["H", "P: 4 + 6 = 10,   M: 3 + 6 = 9", "M 9,  P 10"], ["M", "S: 6 + 4 = 10", "P 10,  S 10"], ["P", "T: 13 + 0 = 13", "S 10,  T 13"],
       ["S", "L: 8 + 2 = 10", "L 10,  T 13"], ["L", "T: 10 + 0 = 10  (beats 13)", "T 10  → goal"]])
add("graph", ["Step four. Read the answer.",
 "A star's route is home, mall, school, library, station.",
 "It uses four roads instead of two. But it takes three plus three plus two plus two: ten minutes.",
 "That is three minutes faster than the breadth-first route, and A star is guaranteed that nothing faster exists."],
 ch="Step 4: the answer", head="Step 4: the fastest route", **CITY,
 steps=[{"hl": ["H", "T"]}, {"done": ["H", "M", "S", "L", "T"], "edges": [["H", "M"], ["M", "S"], ["S", "L"], ["L", "T"]], "note": "H → M → S → L → T"},
        {"note": "3 + 3 + 2 + 2 = 10 minutes   (4 roads)"}, {"note": "3 minutes faster than H → P → T, and nothing faster exists"}])
add("table", ["Here are the key terms from this unit.",
 "A state is a snapshot of the situation. The state space is every possible state.",
 "The frontier is the set of nodes found but not yet explored.",
 "Breadth-first search explores the oldest node first. Depth-first search explores the newest.",
 "A heuristic estimates the distance to the goal. A star explores the smallest g plus h.",
 "And minimax picks the move that is best for me, assuming my opponent plays their best."],
 ch="Key terms from Unit 2", head="Key terms from Unit 2", cols=["Term", "Meaning"], widths=[3.6, 8.6],
 rows=[["State / state space", "A snapshot of the situation / every possible state"], ["Frontier", "Nodes found but not yet explored"], ["BFS / DFS", "Explore the oldest node first / the newest node first"],
       ["Heuristic / A*", "Estimate of distance to the goal / explore the smallest g + h"], ["Minimax", "Best move for me, assuming the opponent's best reply"]])
add("bullets", ["Here is Unit 2 in four lines.",
 "Describe the problem with states, actions and a goal.",
 "The choices form a tree that grows explosively, so the order of exploring matters.",
 "Breadth-first and depth-first search are blind. A star uses a heuristic to head towards the goal.",
 "And in games, minimax searches the tree while assuming the opponent plays well."],
 ch="Unit 2 in four lines", head="Unit 2 in four lines",
 items=["Describe the problem: states, actions, goal", "Search trees explode, so the order of exploring matters", "BFS and DFS are blind; A* uses a heuristic", "Minimax: search a game assuming the opponent plays well"])
practice("In the city map, the road Park → Station is rebuilt and now takes 5 minutes.\nWhat is the fastest route now?",
 "H → P → T:  4 + 5 = 9 minutes.   That beats the 10 minute route.",
 ["One last question for you.", "In the city map, the road from the park to the station is rebuilt, and now takes five minutes instead of nine. What is the fastest route now?",
  "Pause and work it out.", "Home, park, station now takes four plus five: nine minutes.", "That beats the ten minute route, so the answer changes."], a_at=3)
add("outro", ["That's Unit 2. You now know how AI plans routes, solves puzzles and plays games by searching.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next up is Unit 3: knowledge, logic and uncertainty."], next="Unit 3: Knowledge, Logic and Uncertainty")

# ---------------- extra slides, inserted after the slide with the given head
def ins(after_head, kind, say, ch, **k):
    i = next(j for j, x in enumerate(S) if x.get("head") == after_head)
    S.insert(i + 1, dict(kind=kind, say=say, ch=ch, **k))
ins("Three problems, same four parts", "bullets", ["So what does a solution look like? A solution is a path.",
 "It is a list of actions that leads from the start state to the goal state.",
 "Many problems also have a path cost. Each action costs something, such as minutes, kilometres or money.",
 "Any path to the goal is a solution. The path with the lowest total cost is called the optimal solution.",
 "Keep that difference in mind. Some search methods find a solution. Others promise the optimal one."],
 "Solutions and path cost", head="A solution is a path",
 items=["Solution: a list of actions from the start to the goal", "Path cost: the total cost of those actions", "Optimal solution: the path with the lowest cost", "Some methods find a solution; others promise the best one"])
ins("The combinatorial explosion", "table", ["Let's turn that into time. Imagine a computer that checks one million nodes every second, on a tree with ten choices at each step.",
 "At depth six, there are one million nodes. That takes one second.",
 "At depth nine, there are a billion. That takes about seventeen minutes.",
 "At depth twelve, it takes more than eleven days.",
 "And at depth fifteen, it takes about thirty-two years. Just three more steps turned days into decades."],
 "How long would it take?", head="Checking 1 million nodes a second (10 choices per step)", cols=["Depth", "Nodes", "Time needed"], widths=[2.6, 5.0, 4.6],
 rows=[["6", "1 million", "1 second"], ["9", "1 billion", "about 17 minutes"], ["12", "1 trillion", "about 11.5 days"], ["15", "1,000 trillion", "about 32 years"]])
ins("BFS or DFS: which one to use", "bullets", ["Both methods are used all the time in real software.",
 "A web crawler uses breadth-first search to visit pages close to its starting page before pages far away.",
 "A social network uses it to find how many friends of friends connect two people.",
 "Depth-first search is used to solve mazes and puzzles like sudoku, where the program tries a choice, and steps back when it gets stuck. That stepping back is called backtracking.",
 "And there is a clever mix called iterative deepening. It runs depth-first search to depth one, then depth two, then depth three, and so on. It keeps the low memory of depth-first search, and still finds the fewest steps."],
 "Where BFS and DFS are used", head="Where they are used",
 items=["BFS: web crawlers visiting nearby pages first", "BFS: friends-of-friends links in a social network", "DFS: mazes and sudoku, with backtracking", "Iterative deepening: DFS to depth 1, 2, 3, ... gets the best of both"])
ins("A good heuristic never overestimates", "bullets", ["A star is one of the most widely used algorithms in AI.",
 "Navigation apps use A star, and faster relatives of it, to plan routes across millions of road junctions.",
 "Video games use it to move characters around walls and obstacles.",
 "Warehouse robots use it to plan paths between shelves without bumping into each other.",
 "In every case the idea is the same: the cost so far, plus a sensible estimate of the cost to go."],
 "Where A* is used", head="Where A* is used",
 items=["Navigation apps: routes across millions of junctions", "Video games: moving characters around obstacles", "Warehouse robots: paths between shelves", "Always the same idea: cost so far + estimated cost to go"])
ins("Minimax in real games", "bullets", ["Tic-tac-toe shows what minimax can do when the tree is small enough.",
 "There are two hundred and fifty-five thousand, one hundred and sixty-eight possible games of tic-tac-toe. A computer can search every one of them.",
 "So a minimax player sees every game to the end before making its first move.",
 "The result: it never loses. If both sides play perfectly, every game ends in a draw.",
 "Chess is different only in size. It has more possible games than there are atoms in the universe, so the search has to stop early and estimate."],
 "Tic-tac-toe: a solved game", head="Tic-tac-toe: small enough to search completely",
 items=["255,168 possible games: a computer can check them all", "A minimax player sees every game to the end", "It never loses; perfect play always ends in a draw", "Chess is the same idea, but far too big to finish"])
ins("Step 4: the fastest route", "bullets", ["A real map app solves this same problem, at a much larger scale.",
 "A country's road map has millions of junctions, so the state space is huge.",
 "The cost of each road is not fixed. Live traffic changes the minutes, so the app searches again as conditions change.",
 "And the app works out shortcuts in advance, so each search finishes in a fraction of a second.",
 "But underneath, it is the search you just did by hand: states, actions, costs and a good heuristic."],
 "From our map to a real map app", head="From our map to a real map app",
 items=["Millions of junctions instead of six", "Live traffic changes the road costs", "Shortcuts are worked out in advance for speed", "Underneath: states, actions, costs and a heuristic"])
