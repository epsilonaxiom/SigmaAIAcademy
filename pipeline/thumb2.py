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
def art_scale(d):      # balance scale
    line(d, [(970, 180), (970, 600)], WH, 14); line(d, [(860, 610), (1080, 610)], WH, 16)
    line(d, [(770, 250), (1170, 210)], YE, 14)
    for x, y, col in ((770, 250, PK), (1170, 210, CY)):
        line(d, [(x, y), (x - 70, y + 170)], (180, 190, 220), 5); line(d, [(x, y), (x + 70, y + 170)], (180, 190, 220), 5)
        d.chord([P(x - 95, y + 110), P(x + 95, y + 230)], 0, 180, fill=col)
    dot(d, 970, 180, 24, YE)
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
