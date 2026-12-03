# Cut a vertical Short (1080x1920) from a published lesson video.
# Usage: python shorts.py <repo folder> <start s> <end s> "<HOOK LINE 1|HOOK LINE 2>" <out name>
# Output: /mnt/project-files/physics-channel/shorts/<out name>.mp4 (+ .txt with title/description)
import sys, os, re, subprocess, json
from PIL import Image, ImageDraw, ImageFont

REPO = "/home/user/sigmaaiacademy"
OUT = "/tmp/ai/shorts"
B = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
W, H, VY, VH = 1080, 1920, 600, 608

def ts(t):
    h, m, s = t.replace(",", ".").split(":"); return int(h) * 3600 + int(m) * 60 + float(s)
def ass_t(x):
    return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"

def main(folder, a, b, hook, name):
    a, b = float(a), float(b); os.makedirs(OUT, exist_ok=True); tmp = f"/tmp/sh/{name}"; os.makedirs(tmp, exist_ok=True)
    base = folder if folder.startswith("/") else f"{REPO}/{folder}"; src = f"{base}/video.mp4"
    # background colour from the video itself
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a + 8), "-i", src, "-frames:v", "1", f"{tmp}/f.png"], check=True)
    bg = Image.open(f"{tmp}/f.png").convert("RGB").getpixel((20, 1000))
    im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
    lines = hook.split("|"); size = 120
    while max(ImageFont.truetype(B, size).getlength(l) for l in lines) > 980: size -= 4
    f = ImageFont.truetype(B, size); y = VY - 70 - len(lines) * int(size * 1.2)
    for i, l in enumerate(lines):
        d.text((W // 2, y), l, font=f, fill="#f8fafc" if i == 0 else "#ffd166", anchor="ma"); y += int(size * 1.2)
    d.rounded_rectangle([90, 1610, 990, 1730], radius=60, fill="#ffd166")
    d.text((W // 2, 1670), "FULL LESSON ON OUR CHANNEL", font=ImageFont.truetype(B, 46), fill="#0b1220", anchor="mm")
    d.text((W // 2, 1780), "Sigma AI Academy", font=ImageFont.truetype(B, 44), fill="#94a3b8", anchor="mm")
    im.save(f"{tmp}/bg.png")
    # captions -> ASS
    ev = []
    for blk in open(f"{base}/captions.srt").read().strip().split("\n\n"):
        l = blk.split("\n"); t0, t1 = [ts(x) for x in l[1].split(" --> ")]
        if t1 <= a or t0 >= b: continue
        txt = " ".join(l[2:]); words = txt.split(); rows = []; cur = ""
        for w in words:
            if len(cur) + len(w) + 1 > 27 and cur: rows.append(cur); cur = w
            else: cur = (cur + " " + w).strip()
        rows.append(cur)
        ev.append(f"Dialogue: 0,{ass_t(max(t0 - a, 0))},{ass_t(min(t1, b) - a)},C,,0,0,0,,{chr(92) + 'N'}".join([""]) or "")
        ev[-1] = f"Dialogue: 0,{ass_t(max(t0 - a, 0))},{ass_t(min(t1, b) - a)},C,,0,0,0,," + "\\N".join(rows)
    ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV
Style: C,DejaVu Sans,58,&H00FAFAF8,&H00201209,&H00000000,1,1,3,0,8,40,40,{VY + VH + 50}

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ev) + "\n"
    open(f"{tmp}/c.ass", "w").write(ass)
    dur = b - a
    vf = (f"[1:v]scale={W}:{VH}[v];[0:v][v]overlay=0:{VY}[o];[o]subtitles={tmp}/c.ass,format=yuv420p[out];"
          f"[1:a]afade=t=in:d=0.15,afade=t=out:st={dur - 0.4}:d=0.4[a]")
    out = f"{OUT}/{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", str(dur), "-i", f"{tmp}/bg.png",
                    "-ss", str(a), "-t", str(dur), "-i", src, "-filter_complex", vf, "-map", "[out]", "-map", "[a]",
                    "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-shortest", out], check=True)
    print(out, dur)

if __name__ == "__main__":
    main(*sys.argv[1:6])
