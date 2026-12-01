"""finalize.py <slug> : chapters, description.txt, metadata.json, thumbnail.png in /tmp/ai/<slug>/"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont
slug = sys.argv[1]; W = f"/tmp/ai/{slug}"
D = json.load(open(f"{W}/deck.json")); T = json.load(open(f"{W}/audio/timings.json")); M = json.load(open(f"{W}/meta.json"))
UNITS = ["What Is AI?", "Solving Problems with Search", "Knowledge, Logic and Uncertainty", "Machine Learning", "Neural Networks", "AI and Language", "Generative AI", "AI, Ethics and Society"]
t = 0.0; ch = []
for s, x in zip(D, T):
    if s.get("ch"): ch.append([t, s["ch"]])
    if s["kind"] == "outro": M["end_card_start"] = round(t, 2)
    t += x["duration"]
out = []
for k, (a, name) in enumerate(ch):
    if out and a - out[-1][0] < 10: continue   # a short title chapter absorbs the next sub-section
    out.append([a, name])
def ts(x): x = int(x); return f"{x // 60}:{x % 60:02d}"
lines = [M["summary"], "", f"Course: {M['course']} · Unit {M['unit_no']}: {M['unit']}", f"Previous: {M['prev']}", f"Next: {M['next']}", ""]
lines += [f"{ts(a)} {n}" for a, n in out]
UNITS = M.get("units", UNITS)
lines += ["", f"{M['course']}, the complete course ({len(UNITS)} units):"]
lines += [("▶ " if i + 1 == M["unit_no"] else "• ") + f"Unit {i + 1}: {u}" + ("  (you are here)" if i + 1 == M["unit_no"] else "") for i, u in enumerate(UNITS)]
lines += [f'Follow the whole course in order in the "{M["course"]} (Full Course)" playlist.', "",
          "Sigma AI Academy teaches artificial intelligence from the ground up: what AI is, how machine learning and neural networks work, large language models, and how to build with AI.", M["hashtags"]]
desc = "\n".join(lines).replace("<", "＜").replace(">", "＞")
assert len(M["title"]) <= 100 and len(desc) < 5000, (len(M["title"]), len(desc))
open(f"{W}/description.txt", "w").write(desc)
json.dump({"title": M["title"], "description": desc, "playlists": [f"{M['course']} (Full Course)"], "tags": M["tags"], "end_card_start": M.get("end_card_start"), "duration": round(t + 4, 1)}, open(f"{W}/metadata.json", "w"), indent=1, ensure_ascii=False)
# thumbnail
F = "/usr/share/fonts/truetype/dejavu/"; bold = lambda s: ImageFont.truetype(F + "DejaVuSans-Bold.ttf", s); reg = lambda s: ImageFont.truetype(F + "DejaVuSans.ttf", s)
tag, l1, l2, sub = M["thumb"]
im = Image.new("RGB", (1280, 720), "#0b0b1e"); d = ImageDraw.Draw(im)
for i in range(720):  # violet-to-cyan band on the right
    pass
g = Image.new("RGB", (1280, 720)); gd = ImageDraw.Draw(g)
for x in range(1280):
    f = x / 1279; gd.line([(x, 0), (x, 720)], fill=(int(139 + (34 - 139) * f), int(92 + (211 - 92) * f), int(246 + (238 - 246) * f)))
mask = Image.new("L", (1280, 720), 0); ImageDraw.Draw(mask).polygon([(860, 0), (1280, 0), (1280, 720), (720, 720)], fill=255)
im.paste(g, (0, 0), mask); d = ImageDraw.Draw(im)
logo = Image.open("/mnt/project-files/branding/ai-academy/sigma_ai_academy_logo_800.png").resize((380, 380), Image.LANCZOS); im.paste(logo, (850, 170), logo)
def fit(text, size, maxw):
    while d.textlength(text, font=bold(size)) > maxw: size -= 4
    return bold(size)
d.text((60, 60), tag, font=bold(38), fill="#22d3ee")
f1 = fit(l1, 170, 760); d.text((56, 150), l1, font=f1, fill="#ffffff")
f2 = fit(l2, 170, 760); d.text((56, 150 + f1.size + 20), l2, font=f2, fill="#fde68a")
d.text((60, 600), sub, font=reg(44), fill="#e2e8f0")
im.save(f"{W}/thumbnail.png")
print(desc); print(M.get("end_card_start"), round(t + 4, 1))
