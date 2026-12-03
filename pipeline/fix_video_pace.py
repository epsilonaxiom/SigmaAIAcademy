"""fix_video.py <workdir>: re-voice sentences still faster than LIMIT chars/s in a rendered lesson (video.mp4 + audio/cues.json),
stretch the picture under each one to match, rewrite captions.srt and description chapter times. Writes video_raw.mp4 (no subs)."""
import json, sys, os, re, subprocess, soundfile as sf
from kokoro_onnx import Kokoro
W = sys.argv[1]; LIMIT = 18.8
K = Kokoro("/tmp/kokoro/kokoro-v1.0.onnx", "/tmp/kokoro/voices-v1.0.bin")
tim = json.load(open(f"{W}/audio/timings.json")); cues = json.load(open(f"{W}/audio/cues.json"))
off = [0.0]
for x in tim: off.append(off[-1] + x["duration"])
sents = [(off[s] + a, off[s] + b, txt) for s, a, b, txt in cues]
fast = [s for s in sents if len(s[2]) / (s[1] - s[0]) > LIMIT]
print("fast", len(fast))
if not fast: sys.exit(0)
tmp = f"{W}/vfix"; os.makedirs(tmp, exist_ok=True)
pieces, t = [], 0.0
for i, (s0, s1, text) in enumerate(fast):
    if s0 > t: pieces.append((t, s0, None))
    rate = len(text) / (s1 - s0)
    a, sr = K.create(text, voice="am_puck", speed=max(0.9, 16.5 / rate), lang="en-us")
    w = f"{tmp}/s{i}.wav"; sf.write(w, a, sr); r2 = len(text) / (len(a) / sr)
    if r2 > 17.5:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-af", f"atempo={max(0.85, 17.5 / r2):.4f}", w.replace('.wav', 't.wav')], check=True)
        w = w.replace('.wav', 't.wav'); a, sr = sf.read(w)
    pieces.append((s0, s1, (w, max(len(a) / sr, s1 - s0)))); t = s1
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{W}/video.mp4"]))
pieces.append((t, dur, None))
lst = []
for i, (r0, r1, new) in enumerate(pieces):
    o = f"{tmp}/p{i:03d}.mp4"; lst.append(o)
    enc = ["-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", o]
    if new is None:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{r0:.3f}", "-to", f"{r1:.3f}", "-i", f"{W}/video.mp4", "-map", "0:v", "-map", "0:a", *enc], check=True)
    else:
        w, d = new
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{r0:.3f}", "-to", f"{r1:.3f}", "-i", f"{W}/video.mp4", "-i", w,
                        "-filter_complex", f"[0:v]setpts=PTS*{d / (r1 - r0):.5f}[v];[1:a]apad,atrim=0:{d:.3f}[a]", "-map", "[v]", "-map", "[a]", "-t", f"{d:.3f}", *enc], check=True)
open(f"{tmp}/list.txt", "w").write("".join(f"file '{x}'\n" for x in lst))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy", f"{W}/video_raw.mp4"], check=True)
def mapt(x):
    out = 0.0
    for s0, s1, new in pieces:
        L = new[1] if new else s1 - s0
        if x >= s1: out += L
        else: return out + (x - s0) * L / (s1 - s0) if x > s0 else out
    return out
def ts(x): h, m, s = x.replace(",", ".").split(":"); return int(h) * 3600 + int(m) * 60 + float(s)
def fmt(x):
    h, m = divmod(int(x), 3600); m, s = divmod(m, 60); return f"{h:02d}:{m:02d}:{s:02d},{int(round((x - int(x)) * 1000)) % 1000:03d}"
out = []
for blk in open(f"{W}/captions.srt").read().strip().split("\n\n"):
    l = blk.split("\n"); a, b = [ts(x) for x in l[1].split(" --> ")]
    out.append(f"{l[0]}\n{fmt(mapt(a))} --> {fmt(mapt(b))}\n" + "\n".join(l[2:]))
open(f"{W}/captions.srt", "w").write("\n\n".join(out) + "\n")
def ch(m):
    x = int(m.group(1)) * 60 + int(m.group(2)); y = round(mapt(x)); return f"{y // 60}:{y % 60:02d}"
D = open(f"{W}/description.txt").read()
open(f"{W}/description.txt", "w").write("\n".join(re.sub(r"^(\d+):(\d\d)(?= )", ch, l) for l in D.split("\n")))
print("done", round(dur, 1), "->", round(mapt(dur), 1))
