META = dict(
 slug="intro_ai_u5", course="Intro to AI", unit_no=5, unit="Neural Networks",
 title="Neural Networks Explained for Beginners: Neurons, Layers and Deep Learning | Intro to AI Unit 5",
 summary="Open up the technology behind modern AI. Learn what an artificial neuron is, how weights, a bias and an activation turn inputs into an output, how neurons are arranged in layers, how a network learns by adjusting its weights with gradient descent and backpropagation, what makes deep learning deep, and where neural networks are strong and where they fail. Every lesson is followed by a step-by-step worked example with tips and a practice question, and the video ends with one longer example that runs and trains a small network by hand. No coding or advanced math needed.",
 prev="Intro to AI, Unit 4: Machine Learning", next="Intro to AI, Unit 6: AI and Language",
 tags="neural networks explained, neural network for beginners, deep learning explained, artificial neuron, weights and biases, backpropagation, gradient descent, intro to AI, artificial intelligence for beginners",
 hashtags="#AI #NeuralNetworks #DeepLearning",
 thumb=("INTRO TO AI  ·  UNIT 5", "NEURAL", "NETWORKS", "neurons, layers, deep learning"),
)
S = []
def add(kind, say, ch=None, **k): S.append(dict(kind=kind, say=say, ch=ch, **k))
def section(n, title, sub, say, ch): add("section", say, ch=ch, tag=f"Lesson {n}", title=title, sub=sub)
def worked(n, title, text, sub, say): add("big", say, ch=f"Worked example: {title}", head=f"Worked example {n}: {title}", text=text, sub=sub, sc=0.8)
def tips(items, say): add("bullets", say, ch="Result and tips", head="Result and tips", items=items)
def mistakes(items, say): add("bullets", say, ch="Common mistakes", head="Common mistakes to avoid", items=items)
def practice(q, a, say, **k): add("practice", say, ch="Your turn", q=q, a=a, **k)

add("intro", ["Welcome to Sigma AI Academy.",
 "This is Intro to AI, Unit 5: Neural Networks.",
 "Neural networks are the engine inside image recognition, voice assistants and chatbots. In this unit, we open the engine up.",
 "First, you'll meet the artificial neuron, the small unit everything is built from.",
 "Then you'll see how neurons are arranged in layers to form a network.",
 "You'll learn how a network learns, by adjusting its weights a little at a time.",
 "You'll find out what makes deep learning deep, and why it took off.",
 "And you'll see where neural networks are strong, and where they fail.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course="Intro to AI", unit="Unit 5: Neural Networks",
 topics=["1  The artificial neuron", "2  Layers and networks", "3  How a network learns", "4  Deep learning", "5  Strengths and limits"], at=[3, 4, 5, 6, 7])

# ---------------- Lesson 1
section(1, "The Artificial Neuron", "inputs, weights, bias and activation",
 ["Lesson 1. The artificial neuron.", "A neural network is built from one simple unit, repeated many times. Understand that unit, and you understand the idea of the whole thing."], "Lesson 1: The artificial neuron")
add("bullets", ["The idea was borrowed, loosely, from the brain.",
 "Your brain has about eighty-six billion nerve cells, called neurons. Each one receives signals from other neurons, and if the signals are strong enough, it sends a signal of its own.",
 "An artificial neuron copies only that outline. It takes in some numbers, combines them, and sends out one number.",
 "It is a small piece of arithmetic, not a living cell. The brain was the inspiration, not the blueprint."],
 ch="Inspired by the brain", head="Inspired by the brain, loosely",
 items=["The brain: about 86 billion neurons passing signals", "Artificial neuron: numbers in, one number out", "It is arithmetic, not biology", "The brain was the inspiration, not the blueprint"])
NEU = dict(nodes={"i1": [-4.6, 1.7], "i2": [-4.6, 0], "i3": [-4.6, -1.7], "n": [0, 0], "o": [4.6, 0]},
           edges=[["i1", "n", "w1"], ["i2", "n", "w2"], ["i3", "n", "w3"], ["n", "o"]],
           labels={"i1": "x1", "i2": "x2", "i3": "x3", "n": "Σ", "o": "out"}, nsc=1.2)
add("graph", ["Here is one artificial neuron.",
 "On the left are its inputs. Each input is a number.",
 "Each connection has a weight. The weight says how much that input matters, and in which direction. A big weight means very important. A negative weight means the input counts against.",
 "The neuron multiplies each input by its weight, adds the results together, and then adds one more number, called the bias.",
 "Finally, the total goes through an activation function, which decides the output."],
 ch="Inside one neuron", head="Inside one neuron", **NEU,
 steps=[None, {"hl": ["i1", "i2", "i3"], "note": "Inputs: numbers coming in"}, {"edges": [["i1", "n"], ["i2", "n"], ["i3", "n"]], "ecol": "#ffd166", "note": "Weights: how much each input matters"},
        {"hl": ["n"], "note": "Sum = x1 × w1 + x2 × w2 + x3 × w3 + bias"}, {"done": ["o"], "edges": [["n", "o"]], "note": "Output = activation(sum)"}])
add("table", ["The activation function turns the sum into the neuron's output. Here are three common ones.",
 "The step function is the simplest. If the sum is above zero, the output is one. Otherwise it is zero. The neuron either fires, or it does not.",
 "ReLU keeps positive sums as they are, and turns negative sums into zero. It is the most used activation today.",
 "The sigmoid squeezes any sum into a number between zero and one. That is handy when we want a probability."],
 ch="Activation functions", head="Activation functions", cols=["Name", "What it does", "Sum = −2", "Sum = 3"], widths=[2.2, 5.6, 2.2, 2.2], last_hl=False,
 rows=[["Step", "1 if the sum is above 0, else 0", "0", "1"], ["ReLU", "Keeps positives, turns negatives into 0", "0", "3"], ["Sigmoid", "Squeezes the sum to between 0 and 1", "0.12", "0.95"]])
add("bullets", ["Where is the knowledge in a neuron? In its weights and its bias.",
 "Change the weights, and the same neuron makes a different decision.",
 "The bias shifts how easily the neuron fires. A very negative bias makes it hard to activate. A positive bias makes it easy.",
 "Together, weights and biases are the parameters, the numbers that training adjusts, exactly as in Unit 4.",
 "Nobody types these numbers in. The network learns them."],
 ch="Weights and bias hold the knowledge", head="The knowledge is in the weights",
 items=["Different weights give a different decision", "Bias: how easily the neuron fires", "Weights and biases are the parameters", "Nobody types them in: they are learned"])
worked(1, "run one neuron", "A neuron decides: should I go for a run?", "Inputs (1 = yes, 0 = no): sunny, tired, friend is coming.\nWeights: 3, −2, 2.   Bias: −2.   Activation: step.",
 ["Let's work through an example. A neuron decides whether I go for a run. It has three inputs: is it sunny, am I tired, and is a friend coming. One means yes, and zero means no.",
  "The weights are three, minus two, and two. The bias is minus two. And the activation is the step function. Today it is sunny, I am tired, and no friend is coming."])
add("table", ["We multiply, add, and then apply the activation.",
 "Sunny is one, times the weight three, gives three.",
 "Tired is one, times minus two, gives minus two.",
 "Friend coming is zero, times two, gives zero.",
 "Add them: three, minus two, plus zero, is one. Then add the bias, minus two. The sum is minus one.",
 "The step function gives zero for a sum that is not above zero. The neuron does not fire. No run today."],
 ch="Step by step", head="Step by step: multiply, add, activate", cols=["Input", "Value", "Weight", "Value × weight"], widths=[3.6, 2.2, 2.2, 4.2],
 rows=[["Sunny", "1", "3", "3"], ["Tired", "1", "−2", "−2"], ["Friend coming", "0", "2", "0"], ["Add the bias (−2)", "", "", "3 − 2 + 0 − 2 = −1"], ["Step activation", "", "", "−1 is not above 0: output 0"]])
tips(["Result: output 0, so no run today", "The weights tell a story: sun matters most, tiredness counts against", "Tip: do not forget the bias before the activation"],
 ["The result: the output is zero. No run today.",
  "Notice that the weights tell a story. Sun matters most. Being tired counts against. A friend helps.",
  "The tip. Do not forget to add the bias before you apply the activation."])
mistakes(["Adding the inputs without multiplying by the weights", "Forgetting the bias", "Thinking a neuron 'understands' anything: it only does arithmetic"],
 ["Three mistakes to avoid.", "First, adding the inputs without multiplying by their weights.",
  "Second, forgetting the bias.",
  "Third, thinking a single neuron understands anything. It multiplies and adds. The intelligence comes from many of them working together."])
practice("Same neuron (weights 3, −2, 2; bias −2). Today: sunny = 1, tired = 1,\nand a friend IS coming = 1. What is the output?",
 "Sum = 3 − 2 + 2 − 2 = 1.   1 is above 0, so the output is 1: go for a run.",
 ["Your turn.", "It is the same neuron. Today it is sunny, I am tired, and this time a friend is coming. What is the output?", "Pause and work it out.",
  "Three, minus two, plus two, minus two, is one.", "One is above zero, so the output is one. The friend tipped the decision: go for a run."], a_at=3)

# ---------------- Lesson 2
section(2, "Layers and Networks", "connecting neurons together",
 ["Lesson 2. Layers and networks.", "One neuron can only make a very simple decision. The power comes from connecting many neurons, in layers."], "Lesson 2: Layers and networks")
add("flow", ["A neural network is organised into three kinds of layers.",
 "The input layer receives the data. For a photo, that is one number for every pixel.",
 "The hidden layers do the work in the middle. Each neuron takes the outputs of the layer before it, and passes its own output forward.",
 "The output layer gives the answer. For example, one neuron for each possible category.",
 "They are called hidden layers simply because we do not see their values directly. We see only the input and the output."],
 ch="Three kinds of layers", head="Three kinds of layers", steps=["Input layer\nreceives the data", "Hidden layers\ndo the work\nin the middle", "Output layer\ngives the answer"], note="Hidden: we see only what goes in and what comes out")
add("bullets", ["Running data through the network is called a forward pass.",
 "Numbers enter at the input layer.",
 "The first hidden layer computes its outputs, exactly as a single neuron does.",
 "Those outputs become the inputs of the next layer, and so on, layer by layer.",
 "At the end, the output layer produces the prediction. A forward pass is just a long chain of multiply, add, activate."],
 ch="The forward pass", head="The forward pass",
 items=["Numbers enter at the input layer", "Each layer computes its outputs", "Those outputs feed the next layer", "The output layer gives the prediction", "It is a chain of: multiply, add, activate"])
add("bullets", ["Why do layers help? Because each layer can build on the one before.",
 "One neuron can only draw a single straight boundary between yes and no.",
 "A hidden layer combines several such boundaries into shapes.",
 "And another layer combines the shapes into still more complex patterns.",
 "With enough neurons, a network can approximate almost any pattern that links inputs to outputs. That flexibility is its great strength."],
 ch="Why layers help", head="Why layers help",
 items=["One neuron: a single straight boundary", "A hidden layer: boundaries combined into shapes", "More layers: shapes combined into complex patterns", "Enough neurons can approximate almost any pattern"])
add("table", ["Let's see the layers for a classic task: recognising a handwritten digit in a small image, twenty-eight pixels by twenty-eight.",
 "The input layer has seven hundred and eighty-four neurons, one for each pixel's brightness.",
 "A hidden layer might have one hundred neurons.",
 "And the output layer has ten neurons, one for each digit from zero to nine. The neuron with the highest output is the network's answer."],
 ch="Example: reading a digit", head="Example: a network that reads handwritten digits", cols=["Layer", "Neurons", "What they hold"], widths=[3.0, 2.6, 6.6], last_hl=False,
 rows=[["Input", "784", "Brightness of each pixel (28 × 28)"], ["Hidden", "100", "Patterns the network found useful"], ["Output", "10", "A score for each digit, 0 to 9"]])
NET = dict(nodes={"x1": [-4.6, 1.4], "x2": [-4.6, -1.4], "h1": [0, 1.4], "h2": [0, -1.4], "y": [4.6, 0]},
           edges=[["x1", "h1"], ["x2", "h1"], ["x1", "h2"], ["x2", "h2"], ["h1", "y"], ["h2", "y"]], nsc=1.2)
worked(2, "a forward pass", "A network with 2 inputs, 2 hidden neurons and 1 output.\nInputs: 2 and 1. Activation: ReLU.", "h1 = ReLU(1 × x1 + 1 × x2 − 1)        h2 = ReLU(2 × x1 − 3 × x2 + 0)\noutput = 1 × h1 + 2 × h2 − 1",
 ["Let's work through an example. This small network has two inputs, two hidden neurons, and one output. The inputs are two and one.",
  "The hidden neurons use ReLU, which turns negative sums into zero. The formulas show each neuron's weights and bias. Let's run the forward pass."])
add("graph", ["Here is the network. The inputs, two and one, sit on the left.",
 "The first hidden neuron: one times two, plus one times one, minus one. That is two. ReLU keeps it, because it is positive.",
 "The second hidden neuron: two times two, minus three times one, plus zero. That is one. ReLU keeps that too.",
 "The output neuron takes the two hidden values: one times two, plus two times one, minus one.",
 "That is three. The forward pass is complete, and the network's output is three."],
 ch="Step by step", head="Step by step: layer by layer", labels={"x1": "2", "x2": "1", "h1": "h1", "h2": "h2", "y": "out"}, **NET,
 steps=[{"hl": ["x1", "x2"], "note": "Inputs: x1 = 2, x2 = 1"}, {"done": ["h1"], "labels": {"h1": "2"}, "edges": [["x1", "h1"], ["x2", "h1"]], "note": "h1 = ReLU(1 × 2 + 1 × 1 − 1) = 2"},
        {"done": ["h2"], "labels": {"h2": "1"}, "edges": [["x1", "h2"], ["x2", "h2"]], "note": "h2 = ReLU(2 × 2 − 3 × 1 + 0) = 1"},
        {"hl": ["y"], "edges": [["h1", "y"], ["h2", "y"]], "note": "output = 1 × 2 + 2 × 1 − 1"}, {"done": ["y"], "labels": {"y": "3"}, "note": "output = 3"}])
tips(["Result: the output is 3", "Tip: finish one whole layer before starting the next", "Tip: the hidden outputs, not the original inputs, feed the output layer"],
 ["The result: the output is three.",
  "A tip. Finish one whole layer before you start the next.",
  "Another tip. The output neuron uses the hidden values, two and one. It never sees the original inputs directly."])
mistakes(["Feeding the original inputs into the output layer", "Forgetting to apply the activation in the hidden layer", "Mixing up which weight belongs to which connection"],
 ["Three mistakes to avoid.", "First, feeding the original inputs straight into the output layer.",
  "Second, forgetting the activation in the hidden layer. If a hidden sum is negative, ReLU makes it zero.",
  "Third, mixing up which weight belongs to which connection. Label them before you start."])
practice("Same network, new inputs: x1 = 1, x2 = 2.\nh1 = ReLU(x1 + x2 − 1),  h2 = ReLU(2 × x1 − 3 × x2),  output = h1 + 2 × h2 − 1.",
 "h1 = ReLU(2) = 2.   h2 = ReLU(−4) = 0.   output = 2 + 0 − 1 = 1.",
 ["Your turn.", "Use the same network with new inputs: x one is one, and x two is two. What is the output?", "Pause and run the forward pass.",
  "The first hidden neuron gives two. The second gives minus four, which ReLU turns into zero.", "So the output is two, plus zero, minus one. The answer is one."], a_at=3)

# ---------------- Lesson 3
section(3, "How a Network Learns", "loss, gradient descent and backpropagation",
 ["Lesson 3. How a network learns.", "A new network starts with random weights, so its first answers are nonsense. Learning means improving those weights, a little at a time."], "Lesson 3: How a network learns")
add("flow", ["Training repeats one loop, again and again.",
 "Forward pass. Give the network a training example, and let it make a prediction.",
 "Measure the loss. The loss is a number that says how wrong the prediction was. Zero means perfect.",
 "Backward pass. Work out how each weight contributed to the error.",
 "Update. Nudge every weight a tiny bit in the direction that reduces the loss. Then take the next example, and repeat."],
 ch="The training loop", head="The training loop", steps=["Forward pass\nmake a prediction", "Loss\nhow wrong was it?", "Backward pass\nwhich weights\ncaused the error?", "Update\nnudge the weights"], note="Repeat for every example, many times over")
add("bullets", ["The method for nudging the weights is called gradient descent. Here is a picture for it.",
 "Imagine standing on a foggy hillside, and you want to reach the bottom of the valley. You cannot see far.",
 "So you feel which way the ground slopes down under your feet, and take a small step that way. Then you do it again.",
 "The height of the hill is the loss. Your position is the set of weights. The slope is called the gradient.",
 "Step by step, downhill, the loss gets smaller."],
 ch="Gradient descent", head="Gradient descent: walking downhill in fog",
 items=["You want the bottom of the valley but cannot see far", "Feel the slope, take a small step downhill, repeat", "Height = loss.   Position = the weights.   Slope = gradient", "Each step makes the loss a little smaller"])
add("bullets", ["A network has many layers. How do we find the slope for a weight buried deep inside?",
 "The answer is an algorithm called backpropagation.",
 "It starts from the error at the output, and passes blame backwards through the network, layer by layer.",
 "Each weight receives a share of the blame, according to how much it contributed to the error.",
 "Backpropagation was made popular in nineteen eighty-six, and it is still how nearly every neural network is trained today."],
 ch="Backpropagation", head="Backpropagation: passing the blame backwards",
 items=["Start from the error at the output", "Pass blame backwards, layer by layer", "Each weight gets a share according to its contribution", "Popularised in 1986; still used almost everywhere"])
add("table", ["The size of each step is set by a number called the learning rate. Choosing it is a balancing act.",
 "If the learning rate is too small, training crawls. It might take days to get anywhere.",
 "If it is too large, the steps overshoot the valley, and the loss bounces around, or even grows.",
 "A good learning rate makes the loss fall quickly and smoothly.",
 "Going once through all the training examples is called an epoch. Training usually takes many epochs."],
 ch="Learning rate and epochs", head="The learning rate: how big is each step?", cols=["Learning rate", "What happens"], widths=[3.4, 8.8], last_hl=False,
 rows=[["Too small", "Tiny steps: training crawls"], ["Too large", "Overshoots the valley: the loss bounces or grows"], ["Just right", "The loss falls quickly and smoothly"], ["Epoch", "One full pass through all the training examples"]])
worked(3, "three steps of learning", "A tiny model with one weight:  prediction = w × 2.\nThe right answer is 10. Start with w = 3.", "Update rule:  new w = old w + learning rate × error × input\nLearning rate = 0.1.   Error = right answer − prediction.",
 ["Let's work through an example. A tiny model has just one weight. Its prediction is the weight times the input, and the input is two. The right answer is ten. We start with a weight of three.",
  "The update rule is: new weight equals old weight, plus the learning rate, times the error, times the input. The learning rate is zero point one."])
add("table", ["Let's take three steps and watch the error.",
 "Step one. The weight is three, so the prediction is six. The error is ten minus six, which is four. The update is zero point one, times four, times two: zero point eight. The new weight is three point eight.",
 "Step two. The prediction is seven point six. The error is two point four. The new weight is four point two eight.",
 "Step three. The prediction is eight point five six. The error is one point four four.",
 "The error went from four, to two point four, to one point four four. Each step moves the weight closer to five, the perfect value."],
 ch="Step by step", head="Step by step: watch the error shrink", cols=["Step", "w", "Prediction (w × 2)", "Error (10 − prediction)", "New w"], widths=[1.4, 1.8, 3.2, 3.6, 2.2],
 rows=[["1", "3", "6", "4", "3.8"], ["2", "3.8", "7.6", "2.4", "4.28"], ["3", "4.28", "8.56", "1.44", "4.57"]])
tips(["Result: the error fell from 4 to 2.4 to 1.44", "The weight is heading for 5, where the prediction is exactly 10", "Tip: a bigger error gives a bigger correction"],
 ["The result: the error fell from four, to two point four, to one point four four.",
  "The weight is heading towards five, where the prediction would be exactly ten.",
  "The tip. Notice that a bigger error gives a bigger correction. As the model gets close, its steps get gentler."])
mistakes(["Expecting one update to fix the model", "Choosing a learning rate that is far too large", "Thinking the network is told the right weights: it only gets the error"],
 ["Three mistakes to avoid.", "First, expecting one update to fix the model. Learning takes thousands or millions of small steps.",
  "Second, choosing a learning rate that is far too large. The model will overshoot and never settle.",
  "Third, thinking the network is told the right weights. It is told only how wrong it was. It finds the weights by itself."])
practice("Prediction = w × 3. Right answer: 12. Current w = 2. Learning rate 0.1.\nUse: new w = old w + rate × error × input.",
 "Prediction = 6.   Error = 12 − 6 = 6.   New w = 2 + 0.1 × 6 × 3 = 3.8.",
 ["Your turn.", "The prediction is the weight times three. The right answer is twelve. The current weight is two, and the learning rate is zero point one. What is the new weight?",
  "Pause and work it out.", "The prediction is six, so the error is six.", "The update is zero point one, times six, times three: one point eight. The new weight is three point eight."], a_at=3)

# ---------------- Lesson 4
section(4, "Deep Learning", "many layers, and why it took off",
 ["Lesson 4. Deep learning.", "Deep learning simply means using neural networks with many hidden layers. The word deep refers to the number of layers."], "Lesson 4: Deep learning")
add("flow", ["Why are many layers so useful? Because the network builds understanding in stages. Take a network that recognises faces.",
 "The first layers respond to simple things: edges, and patches of light and dark.",
 "The middle layers combine the edges into parts, such as eyes, noses and mouths.",
 "The last layers combine the parts into whole faces.",
 "Nobody programmed these stages. The network discovered them during training, because they were useful for getting the answer right."],
 ch="Learning in stages", head="Deep networks learn in stages", steps=["Early layers\nedges, light\nand dark", "Middle layers\neyes, noses,\nmouths", "Late layers\nwhole faces"], note="The network discovers these features by itself")
add("compare", ["This is the big change from older machine learning.",
 "Before deep learning, engineers designed the features by hand. To detect faces, they wrote code to measure edges and shapes.",
 "It took years of expert work for each new problem.",
 "And the results were limited by human ideas of what mattered.",
 "With deep learning, the raw data goes straight in: pixels, sound or text.",
 "The network learns its own features.",
 "And with enough data, those learned features beat the hand-made ones."],
 ch="Hand-made or learned features", head="Features: hand-made or learned?",
 left=dict(title="Older machine learning", items=["Engineers design the features", "Years of expert work per problem", "Limited by human ideas"]),
 right=dict(title="Deep learning", items=["Raw pixels, sound or text go in", "The network learns its own features", "With enough data, learned features win"]))
add("bullets", ["Neural networks were invented in the nineteen fifties. Why did deep learning take off only after two thousand and twelve? Three things came together.",
 "Data. The internet produced millions of labelled photos, and billions of pages of text.",
 "Computing power. Graphics chips, called GPUs, turned out to be ideal for the huge number of multiplications a network needs.",
 "And better methods, such as the ReLU activation, that made deep networks trainable.",
 "In two thousand and twelve, a deep network called AlexNet won a major image recognition contest. It cut the error rate from about twenty-six percent to about fifteen. The field changed almost overnight."],
 ch="Why deep learning took off", head="Why deep learning took off after 2012",
 items=["Data: millions of labelled photos, billions of pages of text", "Computing power: GPUs", "Better methods: such as ReLU", "2012: AlexNet cut image errors from about 26% to about 15%"])
add("table", ["Different kinds of data use different designs of network. You will hear three names often.",
 "Convolutional networks are built for images. They slide small pattern detectors across the picture.",
 "Recurrent networks were built for sequences, such as sound, reading one step at a time.",
 "And transformers, introduced in two thousand and seventeen, handle language by letting every word look at every other word. They power today's chatbots, and we meet them in Unit 6."],
 ch="Types of network", head="Three designs you will hear about", cols=["Design", "Built for", "Key idea"], widths=[3.4, 2.8, 6.0], last_hl=False,
 rows=[["Convolutional (CNN)", "Images", "Slide small pattern detectors across the picture"], ["Recurrent (RNN)", "Sequences", "Read one step at a time, keeping a memory"], ["Transformer", "Language", "Every word looks at every other word"]])
worked(4, "count the parameters", "The digit-reading network:\n784 inputs, 100 hidden neurons, 10 outputs.", "Every neuron connects to every neuron in the next layer.\nHow many weights and biases must be learned?",
 ["Let's work through an example. Take the digit-reading network: seven hundred and eighty-four inputs, one hundred hidden neurons, and ten outputs.",
  "Every neuron connects to every neuron in the next layer. How many weights and biases must be learned?"])
add("table", ["We count each layer of connections.",
 "From the input layer to the hidden layer, there are seven hundred and eighty-four times one hundred weights. That is seventy-eight thousand, four hundred.",
 "Each of the hundred hidden neurons has one bias. That is another hundred.",
 "From the hidden layer to the output layer: one hundred times ten is one thousand weights. Plus ten biases.",
 "The total is seventy-nine thousand, five hundred and ten parameters, in what counts as a tiny network."],
 ch="Step by step", head="Step by step: count each layer", cols=["Part", "Calculation", "Parameters"], widths=[4.6, 4.2, 3.4],
 rows=[["Input → hidden weights", "784 × 100", "78,400"], ["Hidden biases", "100", "100"], ["Hidden → output weights", "100 × 10", "1,000"], ["Output biases", "10", "10"], ["Total", "", "79,510"]])
tips(["Result: 79,510 parameters in a tiny network", "Large language models have hundreds of billions", "Tip: weights between two layers = neurons in one × neurons in the other"],
 ["The result: seventy-nine thousand, five hundred and ten parameters.",
  "And that is tiny. Large language models have hundreds of billions.",
  "The tip. The number of weights between two layers is the number of neurons in one, times the number in the other."])
mistakes(["Thinking 'deep' means 'understands deeply'", "Assuming more layers is always better", "Forgetting the biases when counting parameters"],
 ["Three mistakes to avoid.", "First, thinking deep means the network understands deeply. It only means many layers.",
  "Second, assuming more layers is always better. A bigger network needs more data, and can overfit, as you saw in Unit 4.",
  "Third, forgetting the biases when you count parameters."])
practice("A network has 10 inputs, 5 hidden neurons and 2 outputs.\nHow many parameters (weights and biases)?",
 "10 × 5 + 5 = 55.   5 × 2 + 2 = 12.   Total: 67.",
 ["Your turn.", "A network has ten inputs, five hidden neurons, and two outputs. How many parameters does it have?", "Pause and count.",
  "Ten times five is fifty weights, plus five biases: fifty-five. Then five times two is ten weights, plus two biases: twelve.", "The total is sixty-seven."], a_at=3)

# ---------------- Lesson 5
section(5, "Strengths and Limits", "what neural networks can and cannot do",
 ["Lesson 5. Strengths and limits.", "Neural networks are powerful, but they are not magic. A good engineer knows both sides."], "Lesson 5: Strengths and limits")
add("bullets", ["First, the strengths.",
 "Neural networks are excellent with messy, natural data: images, speech and text. These were the hardest problems for older methods.",
 "They learn their own features, so no expert has to design them.",
 "They keep improving as you add more data and more computing power.",
 "And one design can be reused for many tasks. A network trained on general images can be adapted to medical scans with far less new data."],
 ch="Strengths", head="Strengths",
 items=["Excellent with images, speech and text", "They learn their own features", "They keep improving with more data and computing power", "One trained network can be adapted to new tasks"])
add("bullets", ["Now the limits. There are four big ones.",
 "They are hungry. They need a great deal of data, and a great deal of computing power and electricity.",
 "They are black boxes. With millions of weights, it is very hard to explain why the network gave a particular answer.",
 "They can be confidently wrong. A network gives an answer even for things it has never seen, and it does not say: I don't know.",
 "And they can be fooled. Tiny changes to an image, invisible to a person, can make a network see a completely different object."],
 ch="Limits", head="Limits",
 items=["Hungry: lots of data, computing power and electricity", "Black box: hard to explain an answer", "Confidently wrong on things it has never seen", "Can be fooled by tiny, invisible changes"])
add("compare", ["So when should you use a neural network, and when a simpler model, like the line from Unit 4?",
 "Use a neural network when the data is images, sound or language.",
 "When you have a large amount of data.",
 "And when top accuracy matters more than explanation.",
 "Use a simpler model when the data is a small table of numbers.",
 "When you have only a few hundred examples.",
 "Or when you must explain every decision, for example to a customer or a court."],
 ch="Neural network or simpler model", head="Neural network or a simpler model?",
 left=dict(title="Use a neural network when...", items=["The data is images, sound or language", "You have lots of data", "Accuracy matters more than explanation"]),
 right=dict(title="Use a simpler model when...", items=["The data is a small table of numbers", "You have few examples", "Every decision must be explained"]))
worked(5, "choose the right tool", "Four projects. Neural network, or a simpler model?", "(a) Turn speech into text     (b) Predict rent from size, with 200 examples\n(c) Spot defects in 100,000 labelled product photos\n(d) Approve loans, where the law requires an explanation",
 ["Let's work through an example. Here are four projects. For each one: a neural network, or a simpler model?",
  "Turn speech into text. Predict rent from size, with two hundred examples. Spot defects in a hundred thousand labelled product photos. And approve loans, where the law requires an explanation."])
add("table", ["For each project we ask three questions. What kind of data is it? How much is there? And do we need to explain the answer?",
 "Speech to text. The data is sound, and there is plenty of it. A neural network.",
 "Rent from size. A small table and two hundred examples. A simple model, like a line.",
 "Defects in photos. Images, and a hundred thousand labelled examples. A neural network.",
 "Loan approval. The decision must be explained by law. A simpler, explainable model is the safer choice."],
 ch="Step by step", head="Step by step: data type, data size, explanation", cols=["Project", "Key fact", "Choice"], widths=[3.6, 5.0, 3.6],
 rows=[["Speech to text", "Sound, lots of data", "Neural network"], ["Rent from size", "Small table, 200 examples", "Simple model"], ["Defects in photos", "Images, 100,000 examples", "Neural network"], ["Loan approval", "Explanation required by law", "Simple model"]])
tips(["Result: network, simple, network, simple", "Tip: start with the simplest model that could work", "Tip: a neural network must earn its extra cost"],
 ["The result: neural network, simple model, neural network, simple model.",
  "A tip. Always start with the simplest model that could work.",
  "Another tip. A neural network costs more to build, to run and to explain. It has to earn that cost with clearly better results."])
mistakes(["Using a neural network because it sounds impressive", "Trusting a confident answer on unfamiliar input", "Assuming the network reasons the way a person does"],
 ["Three mistakes to avoid.", "First, using a neural network because it sounds impressive.",
  "Second, trusting a confident answer on input unlike anything in the training data.",
  "Third, assuming the network reasons the way a person does. It matches patterns. It can be right for reasons you would never guess, and wrong for the same."])
practice("A hospital has 300 patient records in a table and must explain\neach prediction to doctors. Neural network or simpler model?",
 "A simpler model: little data, a table of numbers,\nand explanations are required.",
 ["Your turn.", "A hospital has three hundred patient records in a table, and must explain each prediction to doctors. A neural network, or a simpler model?",
  "Pause and decide.", "A simpler model.", "There is little data, it is a table of numbers, and explanations are required. All three point the same way."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 5 together with one bigger example.", "We'll run a small neural network by hand, catch it making a mistake, and see how training fixes it."],
 ch="Putting Unit 5 together: will the student pass?", tag="Putting Unit 5 together", color="#ffd166", title="Will the Student Pass?", sub="one small network, every idea from this unit")
CAP = dict(nodes={"s": [-4.6, 1.4], "z": [-4.6, -1.4], "h1": [0, 1.4], "h2": [0, -1.4], "y": [4.6, 0]},
           edges=[["s", "h1"], ["z", "h2"], ["h1", "y"], ["h2", "y"]], nsc=1.25)
add("bullets", ["Here is the problem. A school wants to predict whether a student will pass an exam.",
 "There are two inputs: the hours the student studied, and the hours they slept the night before.",
 "The network has two hidden neurons and one output neuron.",
 "If the output is above zero, the network predicts pass. Otherwise, it predicts fail.",
 "The weights you are about to see came from training on last year's students."],
 ch="The problem", head="The problem: predict pass or fail",
 items=["Inputs: hours studied, hours slept", "2 hidden neurons, 1 output neuron", "Output above 0: pass.   Otherwise: fail", "The weights were learned from last year's students"])
add("table", ["Step one. Look at each neuron, as in Lesson 1.",
 "The first hidden neuron takes the study hours and subtracts three. ReLU makes it zero for anyone who studied three hours or less. We can think of it as a prepared detector.",
 "The second hidden neuron takes the sleep hours and subtracts six. It is a rested detector.",
 "The output neuron takes two times prepared, plus one times rested, minus three.",
 "So being prepared counts twice as much as being rested. The network found that pattern in the data."],
 ch="Step 1: the neurons", head="Step 1: what each neuron computes", cols=["Neuron", "Formula", "Think of it as"], widths=[2.4, 6.0, 3.8], last_hl=False,
 rows=[["h1", "ReLU(study hours − 3)", "'prepared'"], ["h2", "ReLU(sleep hours − 6)", "'rested'"], ["Output", "2 × h1 + 1 × h2 − 3", "above 0 means pass"]])
add("graph", ["Step two. Run a forward pass, as in Lesson 2. Ana studied five hours, and slept eight.",
 "Prepared: five minus three is two.",
 "Rested: eight minus six is two.",
 "Output: two times two, plus one times two, minus three. That is three.",
 "Three is above zero. The network predicts that Ana will pass."],
 ch="Step 2: a forward pass", head="Step 2: forward pass for Ana (study 5, sleep 8)", labels={"s": "5", "z": "8", "h1": "h1", "h2": "h2", "y": "out"}, **CAP,
 steps=[{"hl": ["s", "z"], "note": "Inputs: study = 5, sleep = 8"}, {"done": ["h1"], "labels": {"h1": "2"}, "edges": [["s", "h1"]], "note": "h1 = ReLU(5 − 3) = 2"},
        {"done": ["h2"], "labels": {"h2": "2"}, "edges": [["z", "h2"]], "note": "h2 = ReLU(8 − 6) = 2"},
        {"hl": ["y"], "edges": [["h1", "y"], ["h2", "y"]], "note": "output = 2 × 2 + 1 × 2 − 3 = 3"}, {"done": ["y"], "labels": {"y": "3"}, "note": "3 is above 0: predict PASS"}])
add("table", ["Step three. Find a mistake. Ben studied four hours and slept five. In real life, Ben passed.",
 "Prepared: four minus three is one.",
 "Rested: five minus six is minus one, and ReLU turns that into zero.",
 "Output: two times one, plus zero, minus three. That is minus one.",
 "Minus one is not above zero, so the network predicts fail. But Ben passed. The network is wrong, and that gives us an error to learn from."],
 ch="Step 3: a mistake", head="Step 3: forward pass for Ben (study 4, sleep 5)", cols=["Neuron", "Calculation", "Value"], widths=[2.6, 6.2, 3.4],
 rows=[["h1 (prepared)", "ReLU(4 − 3)", "1"], ["h2 (rested)", "ReLU(5 − 6) = ReLU(−1)", "0"], ["Output", "2 × 1 + 1 × 0 − 3", "−1"], ["Prediction", "−1 is not above 0", "FAIL  (but Ben passed)"]])
add("table", ["Step four. Learn from the mistake, as in Lesson 3.",
 "The output was too low. Backpropagation passes the blame backwards. The prepared neuron was active, so its weight gets a share of the blame. The rested neuron gave zero, so its weight is left alone.",
 "A small update raises the prepared weight from two to two point five, and the output bias from minus three to minus two point five.",
 "Run Ben again. Two point five times one, minus two point five, is zero. Still not above zero, but closer. One more update like this, and Ben is predicted to pass.",
 "And Ana? Her output is now four and a half. Still a pass. One example nudged the network without breaking the others."],
 ch="Step 4: learn from it", head="Step 4: one update, then try again", cols=["", "Before the update", "After the update"], widths=[4.2, 4.0, 4.0],
 rows=[["Weight on h1 (prepared)", "2", "2.5"], ["Output bias", "−3", "−2.5"], ["Ben's output", "−1", "0  (closer)"], ["Ana's output", "3", "4.5  (still a pass)"]])
add("bullets", ["Step five. Test it, and know its limits, as in Lesson 5.",
 "After training on all of last year's students, we test on twenty students the network has never seen. It gets eighteen right. That is ninety percent.",
 "But it knows only two things about each student. It knows nothing about illness, exam nerves, or how hard the exam is.",
 "With so few inputs and such a small table of data, a simple model would do about as well, and be easier to explain.",
 "The real point of this example is the method. Chatbots and image recognisers do exactly this, with billions of weights instead of seven."],
 ch="Step 5: test and limits", head="Step 5: test it, and know its limits",
 items=["Test on 20 unseen students: 18 correct, 90%", "It knows only study and sleep hours", "For data this small, a simple model would do as well", "Big networks work the same way, with billions of weights"])
add("table", ["Here are the key terms from this unit.",
 "A neuron multiplies its inputs by weights, adds a bias, and applies an activation.",
 "A layer is a group of neurons. A forward pass runs data through the layers to get a prediction.",
 "The loss measures how wrong the prediction is.",
 "Gradient descent nudges the weights to reduce the loss, and backpropagation works out each weight's share of the blame.",
 "And deep learning means neural networks with many layers."],
 ch="Key terms from Unit 5", head="Key terms from Unit 5", cols=["Term", "Meaning"], widths=[3.8, 8.4],
 rows=[["Neuron", "Inputs × weights, plus a bias, then an activation"], ["Forward pass", "Running data through the layers to a prediction"], ["Loss", "A number for how wrong the prediction is"],
       ["Gradient descent", "Nudging the weights to reduce the loss"], ["Backpropagation", "Working out each weight's share of the blame"], ["Deep learning", "Neural networks with many layers"]])
add("bullets", ["Here is Unit 5 in four lines.",
 "A neuron multiplies, adds and activates.",
 "Neurons are stacked in layers, and a forward pass turns inputs into a prediction.",
 "A network learns by measuring its error and nudging its weights, again and again.",
 "Deep networks are powerful with images, sound and text, but they are hungry, hard to explain, and sometimes confidently wrong."],
 ch="Unit 5 in four lines", head="Unit 5 in four lines",
 items=["A neuron multiplies, adds and activates", "Layers of neurons turn inputs into a prediction", "Learning: measure the error, nudge the weights, repeat", "Powerful, but hungry, hard to explain, sometimes wrong"])
practice("Original network: h1 = ReLU(study − 3), h2 = ReLU(sleep − 6), output = 2 × h1 + h2 − 3.\nCara studied 6 hours and slept 4. Pass or fail?",
 "h1 = 3.   h2 = ReLU(−2) = 0.   Output = 6 + 0 − 3 = 3.   Above 0: pass.",
 ["One last question for you.", "Use the original network. Cara studied six hours, and slept four. Does the network predict pass or fail?",
  "Pause and run the forward pass.", "Prepared is three. Rested is minus two, which ReLU turns into zero.", "The output is six, plus zero, minus three. That is three, which is above zero. The network predicts pass."], a_at=3)
add("outro", ["That's Unit 5. You now know what is inside a neural network, and how it learns.",
 "If this helped, subscribe to Sigma AI Academy.",
 "Next up is Unit 6: AI and language."], next="Unit 6: AI and Language")

# ---------------- extra slides
def ins(after_head, kind, say, ch, **k):
    i = next(j for j, x in enumerate(S) if x.get("head") == after_head)
    S.insert(i + 1, dict(kind=kind, say=say, ch=ch, **k))
ins("The learning rate: how big is each step?", "bullets", ["One practical detail. Networks rarely learn from one example at a time, or from all the data at once.",
 "Instead, the training data is cut into small groups called batches, often thirty-two or sixty-four examples each.",
 "The network makes predictions for the whole batch, averages the error, and then makes one update.",
 "Batches make training faster, because a GPU can process the whole batch at once.",
 "And they make it steadier, because one odd example cannot pull the weights too far."],
 "Batches", head="Learning in batches",
 items=["Data is cut into batches of, say, 32 or 64 examples", "One update per batch, using the average error", "Faster: a GPU handles a whole batch at once", "Steadier: one odd example cannot pull too far"])
ins("Limits", "bullets", ["Here is a well-known cautionary tale.",
 "In one experiment, researchers trained a model to tell wolves from husky dogs. It scored well.",
 "Then they looked at what it was using. It was not looking at the animals. It was looking at the background.",
 "Most of the wolf photos had snow in them. The model had learned: snow means wolf.",
 "A network takes whatever shortcut the data allows. That is why testing on truly different data, and looking inside when we can, matters so much."],
 "A cautionary tale: wolves and snow", head="A cautionary tale: wolves and snow",
 items=["A model learned to tell wolves from huskies", "It scored well, but it was looking at the background", "Most wolf photos had snow: 'snow means wolf'", "Networks take whatever shortcut the data allows"])
