from gen_common import COURSE, UNITS, helpers, verify, run, px
import os
META = dict(
 slug="gen_u6", course=COURSE, unit_no=6, unit="Generating Audio", units=UNITS,
 title="How AI Makes Sound and Music: Generate Audio in Python from Scratch | Generative AI Unit 6",
 summary="How does a computer make sound, and how can AI generate new music? In Unit 6 of the Generative AI course you turn numbers into sound you can hear: sample rates, sine waves, musical notes, and the harmonics and envelope that make a tone sound like a plucked string. You look inside sounds with the Fourier transform and the spectrogram, the picture of sound that many audio generators work on. Then you build a small music generator that learns from traditional tunes and composes new melodies, and measure how original they are. You hear every sound in the video, and the unit ends with how today's speech and music generators work, including the AI voice that narrates this course. Every lesson is followed by a step-by-step worked example with a results table, tips and a practice question, and the video ends with one complete program. Every program shown has been run, and the output on screen is its real output.",
 prev="Generative AI, Unit 5: Guided Generation: Labels and Prompts", next="Generative AI, Unit 7: Generating Video",
 tags="AI audio generation, AI music generation, generate music with Python, sound synthesis python, sample rate, sine wave, harmonics, Fourier transform, FFT, spectrogram, text to speech, markov chain music, n-gram, generative AI, Python, Sigma AI Academy",
 hashtags="#GenerativeAI #AIMusic #Python",
 thumb=("GENERATIVE AI  ·  UNIT 6", "AI MAKES", "MUSIC", "generating audio"),
)
S = []
add, section, worked, tips, mistakes, practice, code = helpers(S)
SND = "/tmp/ai/gen_u6/snd"; os.makedirs(SND, exist_ok=True)

IMP = ["import numpy as np"]
SR = ["sr = 16000"]
TONE = ["def tone(freq, dur):", "    t = np.arange(int(sr * dur)) / sr", "    return np.sin(2 * np.pi * freq * t)"]
SAVE = ["from scipy.io import wavfile", "def save(name, x):", "    x = x / np.abs(x).max()", "    pcm = (x * 32767).astype(np.int16)", "    wavfile.write(name, sr, pcm)"]
FREQ = ["def freq(note):", "    return 440 * 2 ** ((note - 69) / 12)"]
PLUCK = ["def pluck(f, dur):", "    t = np.arange(int(sr * dur)) / sr", "    x = sum(np.sin(2 * np.pi * f * k * t) / k", "            for k in (1, 2, 3, 4))", "    attack = np.minimum(t / 0.01, 1)", "    return x * attack * np.exp(-4 * t)"]
NOTE = ["NOTE = {\"G3\": 55, \"C\": 60, \"D\": 62, \"E\": 64,", "        \"F\": 65, \"G\": 67, \"A\": 69, \"B\": 71,", "        \"C5\": 72}"]
PLAY = ["def play(notes, dur=0.3):", "    parts = [pluck(freq(NOTE[n]), dur)", "             for n in notes]", "    return np.concatenate(parts)"]
SYN = IMP + SR + SAVE + FREQ + PLUCK + NOTE + PLAY
TUNES = ["TUNES = [", " \"C C G G A A G F F E E D D C G G F F E E D\"", " \" G G F F E E D C C G G A A G F F E E D D C\",",
         " \"E E F G G F E D C C D E E D D E E F G G F\"", " \" E D C C D E D C C\",",
         " \"E D C D E E E D D D E G G E D C D E E E E\"", " \" D D E D C\",",
         " \"C D E C C D E C E F G E F G G A G F E C G\"", " \" A G F E C C G3 C C G3 C\",",
         " \"E D C E D C C C C C D D D D E D C\",",
         " \"G A G F E F G D E F E F G G A G F E F G D\"", " \" G E C\",",
         " \"C C C D E E D E F G C5 C5 C5 G G G E E E\"", " \" C C C G F E D C\"]"]
LEARN = ["from collections import Counter, defaultdict", "def learn(tunes, k):", "    model = defaultdict(Counter)", "    for tune in tunes:", "        notes = tune.split() + [\">\"]", "        notes = [\"<\"] * k + notes", "        for i in range(k, len(notes)):",
         "            ctx = tuple(notes[i - k:i])", "            model[ctx][notes[i]] += 1", "    return model"]
COMPOSE = ["def compose(model, k, seed=0, most=40):", "    rng = np.random.default_rng(seed)", "    out = [\"<\"] * k", "    while len(out) < most + k:", "        nxt = model[tuple(out[-k:])]", "        options = list(nxt)",
           "        p = np.array(list(nxt.values()))", "        p = p / p.sum()", "        c = str(rng.choice(options, p=p))", "        if c == \">\":", "            break", "        out.append(c)", "    return out[k:]"]
COPIED = ["def copied(melody, tunes):", "    text = \" \" + \" | \".join(tunes) + \" \"", "    best, n = 0, len(melody)", "    for a in range(n):", "        for b in range(a + 1, n + 1):", "            part = \" \".join(melody[a:b])",
          "            if f\" {part} \" in text:", "                best = max(best, b - a)", "    return best"]
MUS = TUNES + LEARN + COMPOSE + COPIED

def _wav(name, lines):
    g = run(SYN + TONE + MUS + lines + [f'save("{SND}/{name}.wav", x)'])
    return f"{SND}/{name}.wav"
S_TONE = _wav("tone", ["x = tone(440, 1.5)"])
S_SCALE = _wav("scale", ["x = np.concatenate([tone(freq(n), 0.35) for n in (60, 62, 64, 65, 67, 69, 71, 72)])"])
S_PURE = _wav("pure", ["x = np.concatenate([tone(freq(NOTE[n]), 0.3) for n in 'C C G G A A G'.split()])"])
S_PLUCK = _wav("pluck", ["x = play('C C G G A A G'.split())"])
S_NEW = _wav("new2", ["m = learn(TUNES, 2)", "x = play(compose(m, 2, seed=3))"])
S_NEW1 = _wav("new1", ["m = learn(TUNES, 1)", "x = play(compose(m, 1, seed=3))"])

# ---------------- Hook
add("big", ["Listen to this.",
 "That melody has never existed before. A program you'll write in this video composed it, after studying seven traditional tunes, and then played it, by turning numbers into sound.",
 "No audio files, no instruments, no samples. Just numbers, a little maths, and a small generative model.",
 "You'll also see how the giant speech and music generators work, including the one making the voice you're listening to right now."],
 ch="What you'll build", text="A new melody, composed\nand played by code", sub="from numbers to sound", sound=[0, S_NEW])
add("intro", ["Welcome to Sigma AI Academy.",
 "This is Generative AI, Unit 6: generating audio.",
 "First, you'll see how sound becomes numbers.",
 "Then you'll learn about pitch and musical notes.",
 "Next, you'll make a tone sound like an instrument.",
 "Then you'll build a model that learns melodies and composes new ones.",
 "And how audio generation works in the real world.",
 "After each lesson, we work through an example together, step by step."],
 ch="Introduction", course=COURSE, unit="Unit 6: Generating Audio",
 topics=["1  Sound is numbers", "2  Pitch and notes", "3  Sounding like an instrument", "4  Learning melodies", "5  In the real world"], at=[2, 3, 4, 5, 6])

# ---------------- Lesson 1
section(1, "Sound Is Numbers", "samples, many thousands per second",
 ["Lesson 1. Sound is numbers.", "Before we can generate sound, we need to know what it is, to a computer."], "Lesson 1: Sound is numbers")
add("bullets", ["Sound is a wave of air pressure. A speaker makes it by pushing its cone forwards and backwards, very fast.",
 "A computer stores sound by measuring that position many times per second. Each measurement is called a sample. The number of samples per second is the sample rate.",
 "We'll use sixteen thousand samples per second, a common rate for speech. Music CDs use forty-four thousand one hundred.",
 "So one second of sound is just a list of sixteen thousand numbers, between minus one and one. Generating audio means choosing those numbers."],
 ch="Samples", head="Samples and the sample rate",
 items=["Sound: a wave of air pressure", "Sample: one measurement of the wave", "Sample rate: 16,000 per second here", "Generating audio: choosing the numbers"])
add("plot", ["Here's the simplest sound: a sine wave. This one repeats three times in the time shown.",
 "How often the wave repeats each second is its frequency, measured in hertz. A higher frequency sounds higher.",
 "And how tall it is, its amplitude, is how loud it sounds. This second wave has the same frequency, and half the height."],
 ch="A sine wave", head="A sine wave: frequency and amplitude", xr=[0, 1, 0.25], yr=[-1, 1, 0.5], xlabel="time", ylabel="",
 curves=[dict(f="math.sin(2*math.pi*3*x)", label="3 waves"), dict(f="0.5*math.sin(2*math.pi*3*x)", label="half as loud")],
 steps=[{"curves": [0]}, {}, {"curves": [1]}])
code("A tone", ["The code. The sample rate, sixteen thousand.",
 "The tone function: make the times of all the samples, the sample number divided by the sample rate,",
 "and return a sine wave at the given frequency. Two pi times frequency times time is the standard recipe.",
 "Make one and a half seconds at four hundred and forty hertz, and print how many samples it has, and the first five.",
 "Twenty-four thousand samples. And the first few climb from zero, the start of the first wave.",
 "Let's save it as a wave file, and listen.",
 "That's four hundred and forty hertz: the note A that orchestras tune to."],
 IMP + SR + TONE + ["x = tone(440, 1.5)", "print(len(x))", "print(x[:5].round(3))"],
 ["24000", "[0.    0.172 0.339 0.495 0.637]"],
 [{"hl": [1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [5, 6, 7]}, {"hl": [6, 7], "out": 2}, {"hl": [5]}, {"hl": [5]}], ch="A tone", sound=[5, S_TONE])
code("Saving a sound file", ["To hear our numbers, we save them as a WAV file with SciPy.",
 "Scale the wave so its loudest point is exactly one,",
 "convert to sixteen-bit whole numbers, the format of most sound files, from minus thirty-two thousand seven hundred and sixty-seven to the same plus,",
 "and write the file. Any music player can now play it."],
 SAVE, [], [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [3]}, {"hl": [4]}], ch="Saving a sound file", pre=IMP + SR)
worked(1, "how big is a song?", "A 3-minute song at 16,000 samples per\nsecond, 16 bits (2 bytes) per sample.\nHow many samples, and how many bytes?", "samples = rate x seconds",
 ["Let's work through an example. How many numbers does a generator have to produce for a whole song?",
  "Three minutes, at our sample rate, with two bytes for each sample."])
add("table", ["Step by step.",
 "Three minutes is one hundred and eighty seconds.",
 "Times sixteen thousand samples per second: two million, eight hundred and eighty thousand samples.",
 "Times two bytes: five million, seven hundred and sixty thousand bytes, about five point eight megabytes.",
 "And for stereo at CD quality, about eleven times more. That's why audio generators rarely choose every sample one at a time."],
 ch="Step by step", head="Step by step: the size of a song", cols=["Quantity", "Value"], widths=[6.0, 6.2],
 rows=[["Seconds", "180"], ["Samples: 180 x 16,000", "2,880,000"], ["Bytes: x 2", "5,760,000 (about 5.8 MB)"], ["CD-quality stereo", "about 11 times more"]])
code("Check in code", ["Check it. The number of samples,",
 "and the number of bytes.",
 "Two million eight hundred and eighty thousand, and five million seven hundred and sixty thousand. As we worked out."],
 ["n = 180 * sr", "print(n, n * 2)"], ["2880000 5760000"], [{"hl": [0]}, {"hl": [1]}, {"hl": [1], "out": 1}], ch="Check in code", pre=SR)
tips(["Result: 2.88 million samples, 5.76 MB", "Tip: sample rate sets the highest pitch", "Tip: keep samples between -1 and 1"],
 ["The result: almost three million samples, nearly six megabytes, for three minutes.",
  "A tip. The sample rate limits the highest pitch you can store: half the sample rate. Sixteen thousand samples per second can hold sounds up to eight thousand hertz, enough for speech.",
  "And keep samples between minus one and one. Anything beyond that gets clipped, and sounds harsh."])
practice("At 16,000 samples per second, how many\nsamples are in one wave of a 400 Hz\ntone?",
 "16,000 / 400 = 40 samples per wave.",
 ["Your turn.", "At sixteen thousand samples per second, how many samples are in one wave of a four hundred hertz tone?", "Pause and work it out.",
  "Sixteen thousand divided by four hundred.", "Forty samples per wave."], a_at=3)

# ---------------- Lesson 2
section(2, "Pitch and Notes", "from hertz to music",
 ["Lesson 2. Pitch and notes.", "Music uses a small set of frequencies, called notes, with a beautiful pattern."], "Lesson 2: Pitch and notes")
add("bullets", ["Double the frequency, and the note sounds the same, only higher. That's called an octave.",
 "Western music splits each octave into twelve equal steps, called semitones. Each step multiplies the frequency by the twelfth root of two, about one point zero six.",
 "To name notes, we'll use the numbering from MIDI, the standard for electronic instruments. Middle C is sixty, and the A at four hundred and forty hertz is sixty-nine.",
 "Then one formula gives the frequency of any note: four hundred and forty, times two to the power of the note minus sixty-nine, over twelve."],
 ch="Octaves and semitones", head="Octaves, semitones, and one formula",
 items=["Octave: double the frequency", "12 semitones per octave", "MIDI numbers: middle C = 60, A = 69", "f = 440 x 2^((note - 69) / 12)"])
code("The freq function", ["The formula, in code.",
 "Print the frequency of note sixty-nine, the A,",
 "note eighty-one, one octave, twelve semitones, higher,",
 "and middle C, sixty.",
 "Four hundred and forty, eight hundred and eighty: the octave doubles it. And middle C, about two hundred and sixty-one point six three."],
 FREQ + ["print(freq(69), freq(81))", "print(round(freq(60), 2))"], ["440.0 880.0", "261.63"],
 [{"hl": [0, 1]}, {"hl": [2]}, {"hl": [2]}, {"hl": [3]}, {"hl": [2, 3], "out": 2}], ch="The freq function")
add("bullets", ["Why do some notes sound good together?",
 "Two notes an octave apart have frequencies in the ratio two to one. Their waves line up every second cycle, and they blend smoothly.",
 "A C and the G above it are close to three to two. They line up often, and sound open and stable. That's why this pair is everywhere in music.",
 "Notes whose ratio is messy, like two neighbouring semitones, rarely line up, and sound tense. Music moves between tension and rest, and our melody model will learn some of that pattern from the tunes, without ever being told about ratios."],
 ch="Why notes agree", head="Why some notes sound good together",
 items=["Octave: 2 to 1, waves line up", "C and G: about 3 to 2, stable", "Neighbours: messy ratio, tense", "Music: tension, then rest"])
worked(2, "a major scale", "Find the frequencies of the C major\nscale: notes 60, 62, 64, 65, 67, 69,\n71 and 72. Then listen to it.", "freq(note) for each note",
 ["Worked example. The C major scale, do re mi, uses the white keys of a piano, from middle C up to the next C.",
  "In MIDI numbers, sixty, sixty-two, sixty-four, sixty-five, sixty-seven, sixty-nine, seventy-one, and seventy-two."])
code("The scale", ["The eight notes of the scale.",
 "Print each frequency, rounded to whole hertz.",
 "From two hundred and sixty-two up to five hundred and twenty-three: twice the first, an octave.",
 "Play each one for a third of a second, one after the other, and listen."],
 ["scale = [60, 62, 64, 65, 67, 69, 71, 72]", "print([round(freq(n)) for n in scale])", "x = np.concatenate([tone(freq(n), 0.35)", "                    for n in scale])"],
 ["[262, 294, 330, 349, 392, 440, 494, 523]"],
 [{"hl": [0]}, {"hl": [1]}, {"hl": [1], "out": 1}, {"hl": [2, 3]}], ch="The scale", pre=IMP + SR + TONE + FREQ, sound=[3, S_SCALE])
add("table", ["Step by step.",
 "Middle C, sixty: two hundred and sixty-two hertz.",
 "Two semitones up, D: two hundred and ninety-four. E: three hundred and thirty.",
 "F is only one semitone above E: three hundred and forty-nine. That's the pattern of a major scale: mostly whole steps, with two half steps.",
 "And the top C, seventy-two: five hundred and twenty-three, almost exactly twice the bottom C."],
 ch="Step by step", head="Step by step: the C major scale", cols=["Note", "MIDI", "Hz"], widths=[3.4, 3.6, 4.0],
 rows=[["C", "60", "262"], ["D, E", "62, 64", "294, 330"], ["F, G, A, B", "65, 67, 69, 71", "349, 392, 440, 494"], ["C (octave)", "72", "523"]])
tips(["Result: 262 Hz up to 523 Hz", "Tip: work in note numbers, not hertz", "Tip: an octave is 12 note numbers"],
 ["The result: the scale runs from two hundred and sixty-two to five hundred and twenty-three hertz, one octave.",
  "A tip. Work in note numbers, not hertz, when you write music in code. Adding twelve always means an octave higher.",
  "This is also how music generators often think: a melody is a sequence of note numbers, like a sentence is a sequence of words."])
practice("Which note number is one octave\nbelow middle C (60)? What is its\nfrequency?",
 "48: half of 261.63, about 130.8 Hz.",
 ["Your turn.", "Which note number is one octave below middle C, and what is its frequency?", "Pause and think.",
  "Sixty minus twelve: note forty-eight.", "Half of middle C's frequency: about one hundred and thirty point eight hertz."], a_at=3)

# ---------------- Lesson 3
section(3, "Sounding Like an Instrument", "harmonics and an envelope",
 ["Lesson 3. Sounding like an instrument.", "A pure sine wave sounds thin and electronic. Real instruments have two extra ingredients."], "Lesson 3: Sounding like an instrument")
code("A tune with pure tones", ["First, listen to the start of a traditional tune, the one known as Twinkle, Twinkle, Little Star, played with pure sine waves.",
 "Each note is a pure tone, for a third of a second.",
 "Listen."],
 ["notes = \"C C G G A A G\".split()", "x = np.concatenate([tone(freq(NOTE[n]), 0.3)", "                    for n in notes])"], [],
 [{"hl": [0]}, {"hl": [1, 2]}, {"hl": [1, 2]}], ch="Pure tones", pre=IMP + SR + TONE + FREQ + NOTE, sound=[2, S_PURE])
add("bullets", ["Correct notes, but it sounds like an old phone. Two things are missing.",
 "Harmonics. A real string doesn't vibrate at one frequency. It also vibrates at two, three, four times that frequency, more quietly. Those harmonics give an instrument its character.",
 "An envelope. A real note doesn't switch on and off. A plucked string starts with a sudden attack, and then fades away.",
 "Add both, and our tones start to sound like a plucked string."],
 ch="Two missing ingredients", head="Two missing ingredients",
 items=["Harmonics: 2, 3, 4 times the frequency", "They give an instrument its character", "Envelope: a quick attack, then a fade", "Both together: a plucked string"])
add("plot", ["Here's what the envelope does to a wave. In blue, the wave with harmonics added, at full strength the whole time.",
 "And in yellow, the same wave shaped by the envelope: it starts at full strength, and fades away, like a plucked string."],
 ch="The envelope", head="A wave with harmonics, shaped by an envelope", xr=[0, 1, 0.25], yr=[-1.5, 1.5, 0.5], xlabel="time",
 curves=[dict(f="(math.sin(2*math.pi*4*x)+math.sin(2*math.pi*8*x)/2+math.sin(2*math.pi*12*x)/3)/1.3", label="harmonics"), dict(f="math.exp(-3*x)*(math.sin(2*math.pi*4*x)+math.sin(2*math.pi*8*x)/2+math.sin(2*math.pi*12*x)/3)/1.3", label="with envelope", col=1)],
 steps=[{"curves": [0]}, {"curves": [1]}])
code("The pluck function", ["The code. The same times as before.",
 "Add four sine waves: the frequency, and two, three and four times it. Each harmonic is weaker: divided by its number.",
 "The attack: rise from zero to full in a hundredth of a second, so there's no click.",
 "And the fade: multiply by e to the minus four t. After one second, the note is down to about two percent."],
 PLUCK, [], [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [4]}, {"hl": [5]}], ch="The pluck function")
code("The play function", ["Now a helper to play a whole melody. Note names map to note numbers, for readability.",
 "Play turns each note name into its frequency, plucks it, and joins all the notes together.",
 "Listen to the same tune with plucked notes."],
 NOTE + PLAY + ["x = play(\"C C G G A A G\".split())"], [],
 [{"hl": [0, 1, 2]}, {"hl": [3, 4, 5, 6]}, {"hl": [7]}], ch="The play function", pre=IMP + SR + FREQ + PLUCK, sound=[2, S_PLUCK])
worked(3, "look inside a sound", "Use the Fourier transform to find the\nfrequencies inside a 440 Hz tone, and\ninside a plucked middle C.", "np.fft.rfft, rfftfreq",
 ["Worked example. Can we take a sound apart, and find the frequencies inside it?",
  "Yes, with the Fourier transform. It turns a list of samples into the strength of each frequency."])
code("The Fourier transform", ["One second of the four hundred and forty hertz tone. rfft gives the strength of each frequency, and rfftfreq says which frequency each entry is.",
 "Print the frequency with the largest strength.",
 "Four hundred and forty. The transform found our tone.",
 "Now a plucked middle C. Find the peaks: frequencies stronger than both neighbours, and at least a tenth as strong as the strongest. Print them.",
 "Two hundred and sixty-two, five hundred and twenty-three, seven hundred and eighty-five, and one thousand and forty-seven. The note, and exactly its three harmonics."],
 ["x = tone(440, 1.0)", "spec = np.abs(np.fft.rfft(x))", "hz = np.fft.rfftfreq(len(x), 1 / sr)", "print(hz[spec.argmax()])", "x = pluck(freq(60), 1.0)", "spec = np.abs(np.fft.rfft(x))", "mid = spec[1:-1]", "peak = (mid > spec[:-2]) & (mid >= spec[2:])", "peak &= mid > spec.max() / 10", "print(hz[1:-1][peak])"],
 ["440.0", "[ 262.  523.  785. 1047.]"], [{"hl": [0, 1, 2]}, {"hl": [3]}, {"hl": [3], "out": 1}, {"hl": [4, 5, 6, 7, 8, 9]}, {"hl": [9], "out": 2}], ch="The Fourier transform", pre=IMP + SR + TONE + FREQ + PLUCK)
add("table", ["Step by step.",
 "The pure tone has one strong frequency, four hundred and forty hertz.",
 "The plucked C has four: the note itself, two hundred and sixty-two,",
 "and its harmonics at two, three and four times that.",
 "So the Fourier transform shows exactly the recipe we used to build the sound. It's how audio software, and many audio generators, see sound."],
 ch="Step by step", head="Step by step: frequencies inside two sounds", cols=["Sound", "Strongest frequencies (Hz)"], widths=[4.0, 8.2],
 rows=[["Pure tone", "440"], ["Plucked C", "262 (the note)"], ["", "523, 785, 1047 (harmonics)"]])
tips(["Result: the transform finds the recipe", "Tip: harmonics make the character", "Tip: always add a short attack"],
 ["The result: the Fourier transform finds the note and its harmonics, exactly the recipe we used.",
  "A tip. A violin and a flute playing the same note differ mainly in the strengths of their harmonics, and in their envelopes.",
  "And always ramp a sound up over a few milliseconds. Starting at full strength makes an audible click."])
practice("A note's strongest frequencies are\n200, 400, 600 and 800 Hz. What note\nfrequency is being played?",
 "200 Hz: the others are its harmonics\n(2, 3 and 4 times 200).",
 ["Your turn.", "A sound's strongest frequencies are two hundred, four hundred, six hundred and eight hundred hertz. What note frequency is being played?", "Pause and think.",
  "Two hundred hertz.", "The others are its harmonics: two, three and four times two hundred."], a_at=3)

# ---------------- Lesson 4
section(4, "Learning Melodies", "a small model that composes",
 ["Lesson 4. Learning melodies.", "Now the generative part. A model that studies tunes, and composes new ones."], "Lesson 4: Learning melodies")
add("bullets", ["A melody is a sequence of notes, just as a sentence is a sequence of words. So we can borrow an idea from the language model course: predict the next note from the notes before it.",
 "Our training data: seven traditional tunes, all far too old to be under copyright, written as note names.",
 "The model counts, for every pair of notes, which note came next, and how often. That's called an n-gram model. With two notes of context, a trigram.",
 "To compose, start at the beginning, and keep drawing the next note at random, in proportion to those counts, until the model chooses to end."],
 ch="Notes are like words", head="Notes are like words",
 items=["Predict the next note from the ones before", "Data: 7 traditional tunes", "Count what follows each pair of notes", "Compose: draw notes in proportion"])
code("The training tunes", ["Here are the tunes. Each is a string of note names, split across two lines here only to fit on screen.",
 "The first is the tune you just heard. Then a theme from Beethoven's Ninth Symphony, and five more traditional tunes. One hundred and ninety-eight notes in all.",
 "It's a tiny dataset, and that will matter."],
 TUNES + ["print(sum(len(t.split()) for t in TUNES))"], ["198"],
 [{"hl": [1, 2]}, {"hl": list(range(3, 14))}, {"hl": [14], "out": 1}], ch="The training tunes", maxh=6.3, y=-0.65)
code("Learn", ["The learn function. k is how many notes of context to use.",
 "For each tune, add k start markers in front, and an end marker after.",
 "Then slide along the tune. For each position, the k notes before it are the context, and we count the note that follows.",
 "Return the table of counts."],
 LEARN, [], [{"hl": [1]}, {"hl": [3, 4, 5]}, {"hl": [6, 7, 8]}, {"hl": [9]}], ch="Learn")
code("Compose", ["To compose, start with k start markers.",
 "Look up the counts for the last k notes,",
 "and draw the next note at random, in proportion to the counts.",
 "If it's the end marker, stop. Otherwise, add the note and continue, up to forty notes.",
 "Return the melody, without the start markers."],
 COMPOSE, [], [{"hl": [0, 1, 2]}, {"hl": [3, 4]}, {"hl": [5, 6, 7, 8]}, {"hl": [9, 10, 11]}, {"hl": [12]}], ch="Compose", pre=IMP)
add("bullets", ["What does our model leave out?",
 "Rhythm. Every note lasts the same time. Real music has long and short notes, and a beat.",
 "Harmony. One note at a time, no chords underneath.",
 "Long-range structure. Real songs repeat whole phrases, and return to the start. A model that sees only the last two notes can't plan that far.",
 "Bigger music models handle all three, by using long contexts, like a large language model, and by learning from many thousands of pieces."],
 ch="What's missing", head="What our model leaves out",
 items=["Rhythm: every note the same length", "Harmony: no chords", "Structure: no repeated phrases", "Big models: long context, lots of music"])
worked(4, "how original is it?", "Compose a melody with 1 and 2 notes of\ncontext. Find the longest stretch copied\nfrom a training tune. Which is more new?", "learn, compose, copied",
 ["Worked example. Remember the third question from Unit 1: is it new? With so little data, our model might simply copy.",
  "We'll measure the longest stretch of notes that appears, in order, in one of the training tunes."])
code("Measure the copying", ["The copied function checks every stretch of the melody, and keeps the longest one found inside a training tune.",
 "For one and two notes of context, compose ten melodies each, and average their length, and their longest copied stretch.",
 "Run it.",
 "One note of context: melodies of about twenty-five notes, whose longest copied stretch is five notes on average.",
 "Two notes of context: about the same length, but the longest copied stretch grows to seven notes. More context makes the model follow its training tunes more closely."],
 COPIED + ["for k in (1, 2):", "    model = learn(TUNES, k)", "    ms = [compose(model, k, seed=s)", "          for s in range(10)]", "    n = np.mean([len(m) for m in ms])", "    c = [copied(m, TUNES) for m in ms]", "    print(k, n, np.mean(c))"],
 ["1 24.7 5.0", "2 24.4 7.0"], [{"hl": [0, 1, 2, 3, 4, 5, 6, 7, 8]}, {"hl": [9, 10, 11, 12, 13, 14]}, {"hl": [15]}, {"hl": [15], "out": 1}, {"hl": [15], "out": 2}], ch="Measure the copying", pre=IMP + MUS[:len(TUNES) + len(LEARN) + len(COMPOSE)], maxh=6.3, y=-0.65)
add("table", ["Step by step.",
 "With one note of context, the melodies average about twenty-five notes, and copy at most five in a row from a training tune.",
 "With two notes of context, they copy seven in a row on average. More of each melody is borrowed.",
 "So longer context sounds more like the training tunes, partly because it repeats them.",
 "That's the same trade-off we met with images: more structure, less novelty. Real music models handle it with far more data, so that even long contexts have many possible continuations."],
 ch="Step by step", head="Step by step: context against copying", cols=["Context", "Average length", "Longest copied"], widths=[3.4, 4.4, 4.4],
 rows=[["1 note", "24.7", "5.0"], ["2 notes", "24.4", "7.0"]])
code("Listen", ["Let's listen to one melody from each model, both with seed three. First, one note of context. It wanders for the full forty notes, so we print only the start.",
 "Listen.",
 "Now two notes of context. This is the melody from the start of the video.",
 "Listen."],
 ["m1 = compose(learn(TUNES, 1), 1, seed=3)", "m2 = compose(learn(TUNES, 2), 2, seed=3)", "print(\" \".join(m1[:12]), \"...\")", "print(\" \".join(m2))"],
 ["C C D C C G A A G G A G ...", "C C C G3 C C D E C C D E D C"], [{"hl": [0, 2], "out": 1}, {"hl": [0, 2], "out": 1}, {"hl": [1, 3], "out": 2}, {"hl": [1, 3], "out": 2}], ch="Listen", pre=IMP + MUS, sound=[1, S_NEW1])
add("big", ["And the two-note model's melody once more.",
 "It moves the way the training tunes move, in small steps that sound natural, and it ends on C, home, like most of them. But in its own order."],
 ch="The two-note melody", text="Two notes of context", sub="trained on 7 tunes, 190 notes", sound=[0, S_NEW])
tips(["Result: more context, more copying", "Tip: always check for copying", "Tip: small data, short context"],
 ["The result: more context gives more musical melodies, but with so few tunes, also more copying.",
  "A tip. Always check a generator for copying, whether it makes images, text or music. It's a question of quality, and of fairness to the people who made the training data.",
  "And with small data, keep the context short. The model can only be original where it has seen several choices."])
practice("Our two-note model sees the notes\n'G G'. In the data, they were followed\nby A, F and G. What can it play next?",
 "Only A, F or G, in proportion to how\noften each followed 'G G'.",
 ["Your turn.", "Our two-note model sees G G. In the data, those were followed by A, F and G. What can it play next?", "Pause and think.",
  "Only A, F or G.", "Each chosen in proportion to how often it followed G G in the training tunes. Never anything else."], a_at=3)

# ---------------- Lesson 5
section(5, "Audio Generation in the Real World", "spectrograms, tokens and voices",
 ["Lesson 5. Audio generation in the real world.", "Our melody model chooses notes. Real systems generate the sound itself. Here's how."], "Lesson 5: Audio generation in the real world")
add("bullets", ["The first approach: turn sound into a picture.",
 "Cut the sound into short overlapping slices, and take the Fourier transform of each one. Stack the results side by side: time across, frequency up, strength as brightness. That picture is a spectrogram.",
 "Now generating sound becomes generating an image, and you already know how: a diffusion model, guided by a prompt, as in Units 4 and 5.",
 "A second network, called a vocoder, then turns the generated spectrogram back into samples you can hear."],
 ch="Spectrograms", head="Approach 1: sound as a picture",
 items=["Slice the sound, Fourier transform each slice", "Time across, frequency up: a spectrogram", "Generate it with diffusion, guided by a prompt", "A vocoder turns it back into sound"])
code("A spectrogram", ["Here's a spectrogram in a few lines. Slices of five hundred and twelve samples, each starting two hundred and fifty-six after the last, so they overlap by half.",
 "Fourier transform every slice. The window, a smooth bump, softens the edges of each slice.",
 "Print the shape, for one second of our plucked C.",
 "Sixty-one slices in time, and two hundred and fifty-seven frequencies each. A small image of one second of sound."],
 ["x = pluck(freq(60), 1.0)", "n, hop = 512, 256", "starts = range(0, len(x) - n + 1, hop)", "win = np.hanning(n)", "rows = [np.abs(np.fft.rfft(win * x[s:s + n]))", "        for s in starts]", "spec = np.array(rows)", "print(spec.shape)"],
 ["(61, 257)"], [{"hl": [1, 2]}, {"hl": [3, 4, 5, 6]}, {"hl": [0, 7]}, {"hl": [7], "out": 1}], ch="A spectrogram", pre=IMP + SR + FREQ + PLUCK)
add("bullets", ["The second approach: turn sound into tokens, like words.",
 "A neural audio codec, a special kind of autoencoder from Unit 2, squeezes each fiftieth of a second of sound into a few whole numbers, called audio tokens.",
 "Then a language model, exactly like the ones in our language model course, predicts the next audio token, the way our melody model predicted the next note.",
 "The codec's decoder turns the tokens back into sound. Many of today's speech and music generators work this way."],
 ch="Audio tokens", head="Approach 2: sound as tokens",
 items=["An audio codec: an autoencoder for sound", "Sound becomes a few tokens per 1/50 s", "A language model predicts the next token", "The decoder turns tokens back into sound"])
add("bullets", ["And you've been listening to a generator for this whole course.",
 "The voice narrating this video is made by an open-source text-to-speech model. It reads the script, predicts how each sound should be spoken, and generates the samples, sixteen thousand of them and more every second.",
 "Text-to-speech uses the same ideas you've learned: an encoder for the text, a generator for the sound, and lots of training data from recorded speech.",
 "Which brings a real responsibility. A voice can be copied from a short recording. Responsible services ask for consent before cloning anyone's voice, and many label generated audio."],
 ch="The voice you're hearing", head="The voice you're hearing",
 items=["This narration: open-source text-to-speech", "Text encoder, sound generator, recorded speech", "Voices can be cloned from short clips", "Consent and labels matter"])
worked(5, "the size of a spectrogram", "One second at 16,000 samples per second,\nslices of 512 samples, a new slice every\n256. How many slices? How many values?", "(16000 - 512) / 256 + 1",
 ["Worked example. Let's check the spectrogram's shape by hand.",
  "And compare its size with the raw samples."])
add("table", ["Step by step.",
 "The last slice must start at or before sixteen thousand minus five hundred and twelve: fifteen thousand four hundred and eighty-eight.",
 "Divide by the hop of two hundred and fifty-six: sixty point five, so sixty whole steps after the first. Sixty-one slices.",
 "Each slice gives five hundred and twelve over two, plus one, two hundred and fifty-seven frequencies.",
 "Sixty-one times two hundred and fifty-seven: fifteen thousand six hundred and seventy-seven values. About as many as the samples themselves, but arranged so that the patterns of notes and voices are easy to see, and to generate."],
 ch="Step by step", head="Step by step: spectrogram size", cols=["Quantity", "Value"], widths=[6.6, 5.6],
 rows=[["Last start: 16000 - 512", "15488"], ["Slices: 15488 / 256 + 1", "61 (rounded down)"], ["Frequencies: 512 / 2 + 1", "257"], ["Values: 61 x 257", "15677"]])
tips(["Result: 61 slices, 257 frequencies", "Tip: spectrograms make sound visible", "Tip: tokens make sound speakable"],
 ["The result: sixty-one slices of two hundred and fifty-seven frequencies, matching our code.",
  "A tip. Spectrograms make sound visible, so image generators can work on it.",
  "And audio tokens make sound into a language, so language models can work on it. Most real systems use one of these two routes."])
add("bullets", ["How do you judge a sound generator? The same three questions as for images.",
 "Is it recognisable? Does a generated dog bark sound like a dog? Researchers often use a classifier, a judge, just like ours for digits.",
 "Is it realistic? A common measure compares statistics of real and generated sounds, the way our detective compared real and fake digits.",
 "And is it new? Music generators are checked for copying melodies or lyrics from their training data, exactly as we checked our melodies. In the end, people listening are still the best judges."],
 ch="Judging sound", head="Judging a sound generator",
 items=["Recognisable: does a judge agree?", "Realistic: compare statistics with real sound", "New: check for copying", "People listening: still the best judges"])
mistakes(["Samples beyond -1 to 1: clipping", "No attack ramp: clicks", "Too little data: copying"],
 ["Three common mistakes.",
  "Letting samples go beyond minus one to one. They get clipped, and the sound crackles.",
  "Starting a note at full strength. You hear a click. Add a short attack.",
  "And training a generator on too little data, then forgetting to check for copying."])
practice("Why might a sound generator work on\nspectrograms or tokens, rather than on\nraw samples one at a time?",
 "Raw audio has tens of thousands of\nsamples per second: far too many steps.",
 ["Your turn.", "Why might a generator work on spectrograms or tokens, rather than raw samples one at a time?", "Pause and think.",
  "Raw audio has tens of thousands of samples every second.", "Choosing them one at a time would be far too slow. Spectrograms and tokens are much more compact descriptions of the same sound."], a_at=3)

# ---------------- Capstone
add("section", ["Now let's put Unit 6 together.", "Here is the whole unit as one program: from seven old tunes to a new melody in a sound file."],
 ch="Putting it all together: the complete program", tag="Putting it all together", color="#ffd166", title="A Melody Generator", sub="tunes, model, synthesis, sound file")
add("flow", ["The program has four parts.",
 "Part one, the synthesizer: frequencies and plucked notes.",
 "Part two, the training tunes.",
 "Part three, the melody model.",
 "And part four composes, checks for copying, and writes a sound file."],
 ch="The plan", head="The plan", steps=["1 Synthesizer", "2 Tunes", "3 Model", "4 Compose\nand save"], note="One program, from old tunes to a new sound file", at=[1, 2, 3, 4, 4])
code("Part 1: the synthesizer", ["Part one. The sample rate, the save function for WAV files,",
 "the note frequencies,",
 "and the plucked note and the play function."],
 SYN, [], [{"hl": [0, 1, 2, 3, 4, 5, 6]}, {"hl": [7, 8, 9, 10, 11]}, {"hl": list(range(12, 22))}], ch="Part 1: the synthesizer", maxh=6.3, y=-0.65)
code("Part 2 and 3: tunes and model", ["Parts two and three. The tunes, as on screen before, and the learn and compose functions.",
 "Learn uses two notes of context. Compose draws one note at a time until the end marker."],
 LEARN + COMPOSE, [], [{"hl": list(range(10))}, {"hl": list(range(10, 23))}], ch="Part 2 and 3: tunes and model", pre=IMP, maxh=6.3, y=-0.65)
code("Part 4: compose and save", ["Part four. Learn from the tunes, with two notes of context, and compose with seed three.",
 "Print the melody, its length, and its longest copied stretch.",
 "Fourteen notes. The longest stretch borrowed from one tune is seven notes; the rest recombines the tunes in a new order.",
 "And save it. Here it is, one last time."],
 ["model = learn(TUNES, 2)", "melody = compose(model, 2, seed=3)", "print(\" \".join(melody))", "print(len(melody), copied(melody, TUNES))", "save(\"melody.wav\", play(melody))"],
 ["C C C G3 C C D E C C D E D C", "14 7"], [{"hl": [0, 1]}, {"hl": [2, 3]}, {"hl": [2, 3], "out": 2}, {"hl": [4]}], ch="Part 4: compose and save", pre=SYN + MUS, sound=[3, S_NEW])
add("table", ["Let's collect the whole unit in one table.",
 "Sound is a list of samples, sixteen thousand per second here.",
 "Notes follow one formula, and instruments add harmonics and an envelope.",
 "Our melody model predicts the next note from the last two, like a tiny language model.",
 "And real systems generate spectrograms with diffusion, or audio tokens with language models."],
 ch="The unit in one table", head="The unit in one table", cols=["Idea", "In one line"], widths=[4.0, 8.4],
 rows=[["Sound", "Samples: 16,000 per second"], ["Notes", "440 x 2^((n - 69) / 12), plus harmonics"], ["Our generator", "Next note from the last two"], ["Real systems", "Spectrogram diffusion, audio tokens"]])
practice("A video is a sequence of images. How\nmight you extend our image generators\nto make one?",
 "Generate all the frames together, so\nthey stay consistent: Unit 7.",
 ["One last question.", "A video is a sequence of images. How might you extend our image generators to make one?", "Pause and think.",
  "Generate the frames together, so that each one agrees with the ones around it.", "That's the big challenge of video, and it's Unit 7."], a_at=3)
add("outro", ["That's Unit 6. You've turned numbers into sound, built a plucked-string synthesizer, looked inside sounds with the Fourier transform, and composed new melodies with a model.",
 "If this helped, subscribe to Sigma AI Academy.",
 "In Unit 7, you'll generate video: moving pictures, where every frame has to agree with the next."], next="Next: Unit 7, Generating Video")

if __name__ == "__main__":
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "flow" and s.get("note"): assert len(s["at"]) == len(s["steps"]) + 1, s["head"]
        if s["kind"] == "code": assert len(s["steps"]) == len(s["say"]), s["head"]
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), l)
