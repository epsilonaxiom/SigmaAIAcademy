"""thumb2.py : click-focused thumbnails (big 2-line hook left, topic picture right, small logo).
python3 thumb2.py <spec.json> <out.png>   spec = {"l1","l2","chip","art", optional "accent"}
Drawn at 2x and downscaled for smooth edges."""
import json, sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2; WW, HH = 1280 * S, 720 * S
FI = "/usr/share/fonts/opentype/inter/"
def font(n, size): return ImageFont.truetype(FI + n, int(size * S))
BLACK = "InterDisplay-Black.otf"; BOLD = "Inter-ExtraBold.otf"
CY, VI, YE, PK, GR, WH = (34, 211, 238), (167, 139, 250), (253, 224, 71), (244, 114, 182), (74, 222, 128), (248, 250, 252)
BG = (8, 10, 28)
P = lambda x, y: (x * S, y * S)

def glow(im, cx, cy, r, col, a=110):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], fill=col + (a,))
    g = g.filter(ImageFilter.GaussianBlur(90 * S)); im.alpha_composite(g)

def line(d, pts, col, w=10): d.line([P(*p) for p in pts], fill=col, width=w * S, joint="curve")
def dot(d, x, y, r, col, out=None, w=6):
    d.ellipse([P(x - r, y - r), P(x + r, y + r)], fill=col, outline=out, width=w * S if out else 0)
def box(d, x0, y0, x1, y1, col, fill=None, w=8, r=26):
    d.rounded_rectangle([P(x0, y0), P(x1, y1)], radius=r * S, outline=col, fill=fill, width=w * S)
def txt(d, x, y, s, size, col, f=BOLD, anchor="mm"): d.text(P(x, y), s, font=font(f, size), fill=col, anchor=anchor)

# ---------- topic pictures, drawn in the box x 700..1230, y 110..670 ----------
def art_question(d):   # AI chip with a big question mark
    box(d, 790, 200, 1130, 540, CY, fill=(14, 22, 48), w=12, r=40)
    for k in range(5):
        y = 245 + k * 62
        line(d, [(740, y), (790, y)], CY, 8); line(d, [(1130, y), (1220, y)], CY, 8)
        x = 835 + k * 62
        line(d, [(x, 110), (x, 200)], CY, 8); line(d, [(x, 540), (x, 630)], CY, 8)
    txt(d, 960, 370, "?", 260, YE, BLACK)
def art_tree(d):       # search tree with the found path lit
    pts = {0: (960, 160), 1: (830, 320), 2: (1090, 320), 3: (760, 480), 4: (900, 480), 5: (1030, 480), 6: (1160, 480), 7: (1100, 620)}
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6), (6, 7)]; path = {(0, 2), (2, 6), (6, 7)}
    for a, b in edges: line(d, [pts[a], pts[b]], YE if (a, b) in path else (90, 100, 140), 12 if (a, b) in path else 8)
    for k, (x, y) in pts.items():
        on = k in (0, 2, 6, 7); dot(d, x, y, 40 if k != 7 else 48, YE if k == 7 else (CY if on else (40, 48, 80)), WH if on else (120, 130, 170))
    txt(d, 1100, 622, "GOAL", 22, BG)
def art_bayes(d):      # probability bars before / after evidence
    vals = [(0.30, 0.82), (0.55, 0.12), (0.15, 0.06)]
    for k, (a, b) in enumerate(vals):
        x = 760 + k * 160
        d.rectangle([P(x, 600 - 420 * a), P(x + 55, 600)], fill=(90, 100, 140))
        d.rectangle([P(x + 62, 600 - 420 * b), P(x + 117, 600)], fill=YE if k == 0 else CY)
    line(d, [(730, 604), (1230, 604)], WH, 6)
    txt(d, 980, 140, "P(A | B)", 72, WH, BLACK)
def art_scatter(d):    # points and a learned line
    rnd = random.Random(4)
    for k in range(26):
        x = 740 + k * 18 + rnd.uniform(-8, 8); y = 600 - (x - 740) * 0.82 + rnd.uniform(-70, 70)
        dot(d, x, y, 15, PK if k % 3 else CY)
    line(d, [(720, 625), (1220, 215)], YE, 14)
    line(d, [(720, 640), (1230, 640)], WH, 5); line(d, [(720, 640), (720, 130)], WH, 5)
def art_network(d):    # layered neural network
    layers = [[260, 400, 540], [190, 310, 430, 550], [190, 310, 430, 550], [330, 470]]
    xs = [760, 900, 1040, 1180]; hot = {(0, 1, 1), (1, 1, 2), (2, 2, 0)}
    for i in range(3):
        for a, ya in enumerate(layers[i]):
            for b, yb in enumerate(layers[i + 1]):
                h = (i, a, b) in hot; line(d, [(xs[i], ya), (xs[i + 1], yb)], YE if h else (70, 80, 130), 9 if h else 4)
    for i, L in enumerate(layers):
        for y in L: dot(d, xs[i], y, 34, (CY if i in (0, 3) else VI), WH, 5)
def art_chat(d):       # chat bubbles split into tokens
    box(d, 720, 150, 1150, 290, WH, fill=(30, 40, 80), w=8, r=40)
    for k, (w_, c) in enumerate([(120, CY), (90, YE), (150, PK)]):
        x0 = 750 + sum([120, 90, 150][:k]) + 12 * k; d.rounded_rectangle([P(x0, 190), P(x0 + w_, 250)], radius=14 * S, fill=c)
    box(d, 800, 340, 1230, 600, CY, fill=(14, 40, 60), w=8, r=40)
    for r_ in range(3):
        for k in range(4):
            x0 = 830 + k * 95; y0 = 375 + r_ * 70; d.rounded_rectangle([P(x0, y0), P(x0 + 80, y0 + 48)], radius=12 * S, fill=[CY, VI, YE, GR][(k + r_) % 4])
def art_noise(d):      # noise turning into a picture (pixel grids)
    rnd = random.Random(2)
    smile = ["..####..", ".#....#.", "#.#..#.#", "#......#", "#.#..#.#", "#..##..#", ".#....#.", "..####.."]
    for g, (x0, mix) in enumerate([(745, 1.0), (908, 0.5), (1071, 0.0)]):
        for r_ in range(8):
            for c in range(8):
                t = 0.9 if smile[r_][c] == "#" else 0.1
                v = mix * rnd.random() + (1 - mix) * t; col = tuple(int(BG[i] + (YE[i] - BG[i]) * v) for i in range(3))
                d.rectangle([P(x0 + c * 19, 300 + r_ * 19), P(x0 + c * 19 + 17, 300 + r_ * 19 + 17)], fill=col)
    txt(d, 985, 520, "noise  →  image", 44, WH)

THREE = ["..####..", ".#....#.", "......#.", "...###..", "......#.", "......#.", ".#....#.", "..####.."]
def grid(d, x0, y0, pat, cell=19, soft=0.0, seed=3):
    rnd = random.Random(seed)
    for r_ in range(8):
        for c in range(8):
            t = 0.95 if pat[r_][c] == "#" else 0.06
            v = (1 - soft) * t + soft * (0.35 + 0.3 * rnd.random()) * (1 if t > 0.5 else 0.4)
            col = tuple(int(BG[i] + (YE[i] - BG[i]) * v) for i in range(3))
            d.rectangle([P(x0 + c * cell, y0 + r_ * cell), P(x0 + c * cell + cell - 2, y0 + r_ * cell + cell - 2)], fill=col)
def art_squeeze(d):    # image -> 8 numbers -> image
    grid(d, 720, 300, THREE)
    line(d, [(885, 376), (930, 376)], WH, 8)
    for k in range(8): d.rectangle([P(950, 262 + k * 30), P(1010, 262 + k * 30 + 24)], fill=CY if k % 3 else VI)
    line(d, [(1030, 376), (1075, 376)], WH, 8)
    grid(d, 1085, 300, THREE, soft=0.25)
    txt(d, 980, 560, "64  →  8  →  64", 44, WH)
def art_cloud(d):      # random codes from a bell-curve cloud -> new digits
    rnd = random.Random(5)
    for k in range(5, 0, -1):
        r = 34 * k; c = tuple(int(BG[i] + (VI[i] - BG[i]) * (0.25 + 0.12 * (5 - k))) for i in range(3))
        d.ellipse([P(860 - r, 380 - r), P(860 + r, 380 + r)], fill=c)
    for _ in range(26):
        a = rnd.gauss(0, 55); b = rnd.gauss(0, 55); dot(d, 860 + a, 380 + b, 7, WH)
    line(d, [(1000, 380), (1050, 380)], WH, 8)
    grid(d, 1065, 300, THREE)
    txt(d, 960, 580, "random  →  new digit", 44, WH)

def art_denoise(d):    # static -> digit in steps
    for g, soft in enumerate([1.0, 0.6, 0.25, 0.0]):
        rnd = random.Random(7)
        x0 = 712 + g * 132
        for r_ in range(8):
            for c in range(8):
                t = 0.95 if THREE[r_][c] == "#" else 0.06
                v = (1 - soft) * t + soft * rnd.random()
                col = tuple(int(BG[i] + (YE[i] - BG[i]) * v) for i in range(3))
                d.rectangle([P(x0 + c * 15, 310 + r_ * 15), P(x0 + c * 15 + 13, 310 + r_ * 15 + 13)], fill=col)
    txt(d, 970, 520, "static  →  digit", 44, WH)
def art_guide(d):      # prompt -> digit
    box(d, 720, 250, 1210, 330, CY, w=5, r=20)
    txt(d, 740, 290, '"draw a three"', 40, WH, anchor="lm")
    line(d, [(965, 345), (965, 395)], WH, 8)
    grid(d, 890, 410, THREE)
def art_film(d):       # film strip: a digit sliding down across frames
    x0, y0 = 700, 220
    d.rectangle([P(x0 - 20, y0 - 50), P(x0 + 4 * 135 + 10, y0 + 260)], fill=(30, 34, 52))
    for k in range(13):
        for yy in (y0 - 38, y0 + 228):
            d.rectangle([P(x0 - 5 + k * 42, yy), P(x0 + 17 + k * 42, yy + 18)], fill=BG)
    for f in range(4):
        fx = x0 + f * 135
        d.rectangle([P(fx, y0), P(fx + 120, y0 + 165)], fill=BG)
        for r_ in range(8):
            for c in range(8):
                if THREE[r_][c] == "#":
                    d.rectangle([P(fx + 4 + c * 14, y0 + 4 + (r_ + f) * 14), P(fx + 16 + c * 14, y0 + 16 + (r_ + f) * 14)], fill=YE)
    txt(d, 970, 545, "frame 1  →  frame 4", 44, WH)
def art_project(d):    # checklist: plan, data, train, test, ship
    for i, (s, col) in enumerate((("Plan", CY), ("Data", CY), ("Train", YE), ("Test", YE), ("Ship", PK))):
        y = 200 + i * 82
        box(d, 760, y, 820, y + 60, col, w=6, r=12)
        line(d, [(772, y + 30), (788, y + 46), (810, y + 14)], col, 8)
        txt(d, 850, y + 30, s, 50, WH, anchor="lm")
def art_wave(d):       # sound wave turning into notes
    import math
    pts = [(700 + i * 4, 300 + 90 * math.sin(i / 9) * math.exp(-i / 160)) for i in range(130)]
    line(d, pts, CY, 9)
    for k, (x, y) in enumerate(((960, 420), (1050, 380), (1140, 330))):
        d.ellipse([P(x - 30, y - 22), P(x + 30, y + 22)], fill=YE)
        line(d, [(x + 26, y), (x + 26, y - 150)], YE, 9)
    line(d, [(1076, 230), (1166, 180)], YE, 12)
    txt(d, 960, 545, "numbers  →  music", 44, WH)
def art_scale(d):      # balance scale
    line(d, [(970, 180), (970, 600)], WH, 14); line(d, [(860, 610), (1080, 610)], WH, 16)
    line(d, [(770, 250), (1170, 210)], YE, 14)
    for x, y, col in ((770, 250, PK), (1170, 210, CY)):
        line(d, [(x, y), (x - 70, y + 170)], (180, 190, 220), 5); line(d, [(x, y), (x + 70, y + 170)], (180, 190, 220), 5)
        d.chord([P(x - 95, y + 110), P(x + 95, y + 230)], 0, 180, fill=col)
    dot(d, 970, 180, 24, YE)

def art_parts(d):      # the five parts of a prompt
    for i, (s, col) in enumerate((("Task", CY), ("Role", CY), ("Context", YE), ("Format", YE), ("Limits", PK))):
        y = 200 + i * 82
        box(d, 760, y, 820, y + 60, col, w=6, r=12)
        line(d, [(772, y + 30), (788, y + 46), (810, y + 14)], col, 8)
        txt(d, 850, y + 30, s, 50, WH, anchor="lm")
def art_factcheck(d):  # claims checked: two true, one false
    for i, (s, ok) in enumerate((("Claim 1", True), ("Claim 2", True), ("Claim 3", False))):
        y = 230 + i * 120; col = GR if ok else PK
        box(d, 800, y, 1160, y + 84, (120, 130, 170), w=4, r=14)
        txt(d, 830, y + 42, s, 46, WH, anchor="lm")
        if ok: line(d, [(1080, y + 42), (1100, y + 62), (1135, y + 22)], col, 10)
        else: line(d, [(1085, y + 22), (1130, y + 62)], col, 10); line(d, [(1130, y + 22), (1085, y + 62)], col, 10)

CODE = {
 "var": [[("name ", WH), ("= ", PK), ('"Ada"', GR)], [("age ", WH), ("= ", PK), ("16", YE)], [("print", CY), ("(name, age)", WH)]],
 "loop": [[("for ", VI), ("i ", WH), ("in ", VI), ("range", CY), ("(3):", WH)], [("  if ", VI), ("i > 1:", WH)], [("    print", CY), ("(i)", WH)]],
 "func": [[("def ", VI), ("add", YE), ("(a, b):", WH)], [("  return ", VI), ("a + b", WH)], [("add", YE), ("(2, 3)", WH)]],
 "app": [[("reply ", WH), ("= ", PK), ("ask", YE), ("(", WH)], [('  "Hi, AI!"', GR)], [(")", WH)], [("print", CY), ("(reply)", WH)]],
}
def art_code_var(d): art_code(d, CODE["var"])
def art_code_loop(d): art_code(d, CODE["loop"])
def art_code_func(d): art_code(d, CODE["func"])
def art_code_app(d): art_code(d, CODE["app"])
def art_code(d, lines=None):   # code editor window
    box(d, 720, 150, 1230, 610, CY, fill=(14, 20, 44), w=8, r=28)
    for k, c in enumerate((PK, YE, GR)): dot(d, 760 + k * 40, 190, 12, c)
    rows = lines or [[("def ", VI), ("learn", YE), ("(data):", WH)], [("  for ", VI), ("x ", WH), ("in ", VI), ("data:", WH)], [("    w ", WH), ("-= ", PK), ("lr", CY), ("*g", WH)], [("  return ", VI), ("w", YE)]]
    for r_, row in enumerate(rows):
        x = 760; y = 270 + r_ * 80
        for t, c in row:
            d.text(P(x, y), t, font=font("Inter-Bold.otf", 46), fill=c, anchor="lm"); x += d.textlength(t, font=font("Inter-Bold.otf", 46)) / S
def art_table(d):    # data table
    box(d, 720, 170, 1230, 600, CY, fill=(14, 20, 44), w=8, r=20)
    for c in range(1, 4): line(d, [(720 + c * 127, 170), (720 + c * 127, 600)], (70, 80, 130), 4)
    for r_ in range(1, 6): line(d, [(720, 170 + r_ * 72), (1230, 170 + r_ * 72)], (70, 80, 130), 4)
    d.rectangle([P(724, 174), P(1226, 240)], fill=(40, 60, 120))
    for r_ in range(6):
        for c in range(4):
            col = [CY, YE, PK, GR][c] if r_ else WH
            d.rounded_rectangle([P(745 + c * 127, 192 + r_ * 72), P(745 + c * 127 + (80 if r_ else 70), 218 + r_ * 72)], radius=8 * S, fill=col)
def art_matrix(d):
    txt(d, 735, 380, "[", 330, WH, "Inter-Thin.otf"); txt(d, 1215, 380, "]", 330, WH, "Inter-Thin.otf")
    vals = [["2", "0", "1"], ["1", "3", "0"], ["0", "1", "4"]]
    for r_ in range(3):
        for c in range(3): txt(d, 840 + c * 130, 250 + r_ * 130, vals[r_][c], 90, YE if r_ == c else CY, BLACK)
def art_vectors(d):
    line(d, [(760, 600), (1220, 600)], (120, 130, 170), 5); line(d, [(760, 600), (760, 150)], (120, 130, 170), 5)
    for (x, y), c in (((1150, 230), YE), ((1180, 470), CY), ((900, 170), PK)):
        line(d, [(760, 600), (x, y)], c, 14); dot(d, x, y, 22, c)
    d.arc([P(860, 470), P(1000, 610)], 300, 350, fill=WH, width=6 * S)
def art_descent(d):   # loss valley, ball rolling down to the minimum
    yv = lambda x: 600 - min(400, 0.0058 * (x - 1000) ** 2)
    line(d, [(x, yv(x)) for x in range(740, 1250, 8)], CY, 12)
    for k, x in enumerate((770, 840, 900)):
        dot(d, x, yv(x) - (32 if k == 2 else 22), 32 if k == 2 else 18, YE if k == 2 else (150, 140, 60))
    line(d, [(935, yv(935) - 60), (975, yv(975) - 40)], YE, 8)
    dot(d, 1000, 600, 14, GR); txt(d, 1000, 645, "min loss", 36, GR)
def art_bell(d):
    pts = [(x, 600 - 400 * math.exp(-((x - 975) / 120) ** 2 / 2)) for x in range(730, 1230, 6)]
    d.polygon([P(*p) for p in pts] + [P(1224, 600), P(730, 600)], fill=(40, 60, 130))
    line(d, pts, YE, 12); line(d, [(720, 604), (1230, 604)], WH, 6); line(d, [(975, 600), (975, 200)], PK, 6)
def art_sigmoid(d):
    pts = [(x, 600 - 380 / (1 + math.exp(-(x - 975) / 45))) for x in range(730, 1230, 6)]
    line(d, [(720, 410), (1230, 410)], (90, 100, 140), 4); line(d, [(975, 160), (975, 640)], (90, 100, 140), 4)
    line(d, pts, YE, 14); txt(d, 1110, 560, "σ(z)", 70, CY, BLACK)
def art_confusion(d):
    cells = [(GR, "TP"), (PK, "FP"), (PK, "FN"), (GR, "TN")]
    for k, (c, t) in enumerate(cells):
        x0 = 760 + (k % 2) * 220; y0 = 180 + (k // 2) * 220
        d.rounded_rectangle([P(x0, y0), P(x0 + 200, y0 + 200)], radius=24 * S, fill=c); txt(d, x0 + 100, y0 + 100, t, 80, BG, BLACK)
def art_overfit(d):
    rnd = random.Random(5); xs = list(range(760, 1220, 46))
    ys = [560 - 0.55 * (x - 760) + rnd.uniform(-90, 90) for x in xs]
    line(d, [(x, y) for x, y in zip(xs, ys)], PK, 8)
    line(d, [(740, 570), (1220, 310)], YE, 14)
    for x, y in zip(xs, ys): dot(d, x, y, 16, CY)
def art_dtree(d):
    box(d, 880, 150, 1080, 230, YE, fill=(60, 55, 20), w=6, r=20); txt(d, 980, 190, "x < 3?", 40, YE)
    for x0, c, t in ((740, CY, "yes"), (1020, PK, "no")):
        line(d, [(980, 230), (x0 + 100, 330)], WH, 6); box(d, x0, 330, x0 + 200, 410, c, fill=(20, 40, 70), w=6, r=20)
    for k, x in enumerate((760, 900, 1040, 1180)):
        line(d, [(840 + 280 * (k // 2), 410), (x, 520)], (150, 160, 200), 5); dot(d, x, 550, 32, [GR, PK, CY, YE][k])
def art_clusters(d):
    rnd = random.Random(7)
    for (cx, cy), c in (((850, 280), CY), ((1120, 300), PK), ((990, 520), YE)):
        for _ in range(14): dot(d, cx + rnd.gauss(0, 45), cy + rnd.gauss(0, 40), 14, c)
        d.ellipse([P(cx - 110, cy - 100), P(cx + 110, cy + 100)], outline=c, width=5 * S)
def art_kernel(d):
    for r_ in range(6):
        for c in range(6):
            v = random.Random(r_ * 6 + c).random(); col = tuple(int(30 + 120 * v) for _ in range(3))
            d.rectangle([P(740 + c * 60, 170 + r_ * 60), P(740 + c * 60 + 56, 170 + r_ * 60 + 56)], fill=col)
    d.rectangle([P(800, 230), P(976, 406)], outline=YE, width=10 * S)
    line(d, [(976, 318), (1110, 318)], YE, 8); box(d, 1110, 260, 1226, 376, CY, fill=(20, 60, 90), w=8, r=10)
def art_attention(d):
    words = ["the", "cat", "sat", "down"]
    for i, w in enumerate(words):
        box(d, 740 + i * 125, 170, 850 + i * 125, 240, CY, fill=(14, 40, 60), w=5, r=16); txt(d, 795 + i * 125, 205, w, 34, WH)
        box(d, 740 + i * 125, 520, 850 + i * 125, 590, VI, fill=(40, 30, 80), w=5, r=16); txt(d, 795 + i * 125, 555, w, 34, WH)
    for i in range(4):
        for j in range(4):
            w_ = 12 if (i, j) in ((2, 1), (1, 1), (3, 2)) else 3
            line(d, [(795 + i * 125, 520), (795 + j * 125, 240)], YE if w_ > 5 else (90, 100, 150), w_)
def art_dial(d):     # temperature dial
    d.arc([P(760, 200), P(1200, 640)], 180, 360, fill=CY, width=26 * S)
    d.arc([P(760, 200), P(1200, 640)], 300, 360, fill=PK, width=26 * S)
    line(d, [(980, 420), (1110, 290)], YE, 14); dot(d, 980, 420, 30, YE)
    txt(d, 980, 530, "T = 0.7", 64, WH, BLACK)
def art_loop(d):     # agent loop
    d.arc([P(750, 170), P(1150, 590)], 200, 340, fill=CY, width=16 * S); d.arc([P(750, 170), P(1150, 590)], 20, 160, fill=VI, width=16 * S)
    for (x, y), t, c in (((950, 170), "THINK", YE), ((1110, 380), "ACT", PK), ((950, 590), "OBSERVE", GR), ((750, 380), "", CY)):
        if t: d.rounded_rectangle([P(x - 120, y - 40), P(x + 120, y + 40)], radius=20 * S, fill=c); txt(d, x, y, t, 38, BG, BLACK)
def art_docs(d):
    for k in range(3):
        x0 = 740 + k * 40; y0 = 170 + k * 40
        box(d, x0, y0, x0 + 280, y0 + 360, WH, fill=(20, 28, 60), w=6, r=18)
    for r_ in range(6): line(d, [(840, 300 + r_ * 45), (1060, 300 + r_ * 45)], (150, 160, 200), 8)
    d.ellipse([P(1010, 360), P(1180, 530)], outline=YE, width=16 * S); line(d, [(1160, 510), (1230, 590)], YE, 22)
def art_braces(d):
    txt(d, 790, 380, "{", 320, YE, BLACK); txt(d, 1170, 380, "}", 320, YE, BLACK)
    for k, (t, c) in enumerate((('"name": "Ada"', CY), ('"score": 92', PK))): txt(d, 980, 330 + k * 90, t, 40, c)
def art_tool(d):     # function call / wrench
    box(d, 730, 230, 1010, 520, CY, fill=(14, 40, 60), w=8, r=30); txt(d, 870, 375, "f(x)", 100, CY, BLACK)
    line(d, [(1020, 375), (1100, 375)], YE, 10)
    dot(d, 1160, 375, 70, YE); txt(d, 1160, 375, "✓", 80, BG, "Inter-Black.otf") if False else txt(d, 1160, 378, "OK", 50, BG, BLACK)
def art_trophy(d):   # complete project
    d.chord([P(830, 140), P(1130, 460)], 0, 180, fill=YE)
    d.rectangle([P(830, 140), P(1130, 300)], fill=YE)
    line(d, [(980, 460), (980, 540)], YE, 30); d.rounded_rectangle([P(880, 540), P(1080, 600)], radius=12 * S, fill=YE)
    d.arc([P(760, 180), P(880, 340)], 90, 270, fill=YE, width=16 * S); d.arc([P(1080, 180), P(1200, 340)], 270, 90, fill=YE, width=16 * S)
    txt(d, 980, 310, "✓", 140, BG, "Inter-Black.otf")
def art_gpt(d):      # transformer stack
    for k in range(4):
        y0 = 520 - k * 100; box(d, 780, y0, 1180, y0 + 76, [CY, VI, PK, YE][k], fill=(20, 28, 60), w=8, r=20)
        txt(d, 980, y0 + 38, ["embed", "attention", "attention", "next token"][k], 38, WH)
    line(d, [(980, 200), (980, 140)], YE, 10); txt(d, 980, 120, "GPT", 50, YE, BLACK)

def art_spam(d):       # inbox: two messages, one stamped SPAM, one OK
    RD = (248, 113, 113)
    for k, (col, lab, y) in enumerate([(RD, "SPAM", 170), (GR, "OK", 420)]):
        box(d, 730, y, 1210, y + 190, col, fill=(20, 28, 60), w=10, r=30)
        for j, wdt in enumerate([300, 240, 270]):
            d.rounded_rectangle([P(770, y + 40 + j * 45), P(770 + wdt, y + 64 + j * 45)], radius=10 * S, fill=(120, 130, 170))
        d.rounded_rectangle([P(1095 - len(lab) * 26, y + 60), P(1185, y + 130)], radius=18 * S, fill=col)
        txt(d, 1140 - len(lab) * 13, y + 95, lab, 44, BG, BLACK)

def art_digit(d):      # hand-drawn 3 -> "3"
    grid(d, 735, 250, THREE, cell=34)
    line(d, [(1025, 386), (1085, 386)], WH, 10); line(d, [(1065, 366), (1088, 386), (1065, 406)], WH, 10)
    box(d, 1100, 300, 1220, 470, GR, fill=(20, 28, 60), w=10, r=26)
    txt(d, 1160, 385, "3", 120, GR, BLACK)
def star(d, cx, cy, r, col):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        pts.append(P(cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col)
def art_movies(d):     # three film cards with star ratings, one marked "for you"
    for k, (col, n) in enumerate([(VI, 3), (CY, 2), (YE, 5)]):
        x = 735 + k * 165
        box(d, x, 240, x + 145, 450, col, fill=(20, 28, 60), w=8, r=22)
        d.polygon([P(x + 55, 305), P(x + 55, 385), P(x + 105, 345)], fill=col)
        for j in range(5): star(d, x + 18 + j * 27, 485, 13, YE if j < n else (70, 80, 120))
    d.rounded_rectangle([P(1060, 525), P(1215, 590)], radius=20 * S, fill=YE)
    txt(d, 1137, 557, "FOR YOU", 34, BG, BLACK)
def face(d, cx, cy, r, col, happy):
    d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=col, width=12 * S)
    dot(d, cx - r * 0.35, cy - r * 0.25, r * 0.1, col); dot(d, cx + r * 0.35, cy - r * 0.25, r * 0.1, col)
    if happy: d.arc([P(cx - r * 0.5, cy - r * 0.2), P(cx + r * 0.5, cy + r * 0.55)], 20, 160, fill=col, width=12 * S)
    else: d.arc([P(cx - r * 0.5, cy + r * 0.25), P(cx + r * 0.5, cy + r * 0.95)], 200, 340, fill=col, width=12 * S)
def art_mood(d):       # review card, then a happy and an unhappy face
    box(d, 730, 170, 1210, 330, WH, fill=(20, 28, 60), w=6, r=26)
    txt(d, 760, 225, '"Not bad at all,', 42, WH, anchor="lm"); txt(d, 760, 280, ' I like it!"', 42, WH, anchor="lm")
    face(d, 860, 480, 95, GR, True); face(d, 1080, 480, 95, (248, 113, 113), False)

ART = {k[4:]: v for k, v in globals().items() if k.startswith("art_")}

def make(spec, out):
    im = Image.new("RGBA", (WW, HH), BG + (255,))
    acc = tuple(spec.get("accent", YE))
    glow(im, 970, 380, 330, (60, 70, 200), 150); glow(im, 200, 600, 260, (120, 60, 200), 70)
    d = ImageDraw.Draw(im)
    ART[spec["art"]](d)
    # chip
    chip = spec["chip"]; f = font(BOLD, 30); w = d.textlength(chip, font=f) / S
    d.rounded_rectangle([P(56, 52), P(56 + w + 44, 104)], radius=26 * S, fill=CY); d.text(P(78, 78), chip, font=f, fill=BG, anchor="lm")
    # hook text, two lines, as large as fits in 620 px
    def fit(s, size):
        while d.textlength(s, font=font(BLACK, size)) / S > 600: size -= 4
        return size
    sz = min(fit(spec["l1"], 190), fit(spec["l2"], 190))
    y1 = 330 - sz * 0.55; y2 = y1 + sz * 1.02
    for s, y, col in ((spec["l1"], y1, WH), (spec["l2"], y2, acc)):
        d.text(P(62, y + 6), s, font=font(BLACK, sz), fill=(0, 0, 0), anchor="lm")
        d.text(P(56, y), s, font=font(BLACK, sz), fill=col, anchor="lm")
    if spec.get("sub"): d.text(P(60, 640), spec["sub"], font=font(BOLD, 40), fill=(203, 213, 225), anchor="lm")
    logo = Image.open("/mnt/project-files/branding/ai-academy/sigma_ai_academy_logo_800.png").convert("RGBA").resize((120 * S, 120 * S), Image.LANCZOS)
    im.alpha_composite(logo, (1140 * S, 18 * S))
    im.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out)

if __name__ == "__main__":
    make(json.load(open(sys.argv[1])), sys.argv[2])
