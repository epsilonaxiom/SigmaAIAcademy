"""Re-voice rushed sentences inside a queued Short: slow the sentence to <=16.5 chars/s (floor 0.9) and stretch the video under it to match."""
import json, sys, os, re, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, "/home/user/sigmaaiacademy/pipeline")
from kokoro_onnx import Kokoro
import importlib.util
spec = importlib.util.spec_from_file_location("shorts", "/mnt/project-files/ai-channel/pipeline/shorts.py"); SH = importlib.util.module_from_spec(spec); spec.loader.exec_module(SH)
K = Kokoro("/tmp/kokoro/kokoro-v1.0.onnx", "/tmp/kokoro/voices-v1.0.bin")
RATE = 16.5
def ts(t): h, m, s = t.replace(",", ".").split(":"); return int(h) * 3600 + int(m) * 60 + float(s)
def fmt(x):
    h, m = divmod(int(x), 3600); m, s = divmod(m, 60); return f"{h:02d}:{m:02d}:{s:02d},{int(round((x - int(x)) * 1000)) % 1000:03d}"
def cues_of(path):
    out = []
    for blk in open(path).read().strip().split("\n\n"):
        l = blk.split("\n"); a, b = [ts(x) for x in l[1].split(" --> ")]; out.append([a, b, " ".join(l[2:])])
    return out
def sentences(cues):
    S = []
    for a, b, x in cues:
        r = len(x) / max(b - a, 1e-3)
        if S and abs(S[-1][1] - a) < 0.002 and abs(S[-1][3] - r) < 0.15: S[-1][1] = b; S[-1][2] += " " + x
        else: S.append([a, b, x, r])
    return S
def fix(p, spoken=None):
    name = f"{p['folder']}_u{p['unit']}_short"; A, B = p["a"], p["b"]
    cues = cues_of(p["src"] + "/captions.srt")
    fast = [s for s in sentences(cues) if A <= s[0] < B and s[3] >= 18.8]
    if not fast: return None
    tmp = f"/tmp/shfix/{name}"; os.makedirs(tmp, exist_ok=True)
    pieces, t = [], A
    for s in fast:
        if s[0] > t: pieces.append((t, s[0], None))
        text = (spoken or {}).get(s[2], s[2])
        a, sr = K.create(text, voice="am_puck", speed=1.0, lang="en-us")
        rate = len(text) / (len(a) / sr)
        if rate > RATE: a, sr = K.create(text, voice="am_puck", speed=max(0.9, RATE / rate), lang="en-us")
        w = f"{tmp}/s{len(pieces)}.wav"; sf.write(w, a, sr)
        rate = len(text) / (len(a) / sr)
        if rate > 17.5:   # Kokoro barely slows short lines; stretch the rest of the way (pitch kept)
            w2 = w.replace(".wav", "_t.wav")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-af", f"atempo={max(0.85, 17.5 / rate):.4f}", w2], check=True)
            a, sr = sf.read(w2); w = w2
        pieces.append((s[0], min(s[1], B), (w, len(a) / sr))); t = min(s[1], B)
    if t < B: pieces.append((t, B, None))
    inp = ["-ss", f"{A:.3f}", "-t", f"{B - A:.3f}", "-i", p["src"] + "/video.mp4"]; fc = []; cat = []; k = 1
    for i, (s0, s1, new) in enumerate(pieces):
        r0, r1 = s0 - A, s1 - A
        if new is None:
            fc.append(f"[0:v]trim={r0:.3f}:{r1:.3f},setpts=PTS-STARTPTS[v{i}]")
            fc.append(f"[0:a]atrim={r0:.3f}:{r1:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo[a{i}]")
        else:
            w, d = new; f = d / (r1 - r0); inp += ["-i", w]
            fc.append(f"[0:v]trim={r0:.3f}:{r1:.3f},setpts=(PTS-STARTPTS)*{f:.5f}[v{i}]")
            fc.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{d:.3f}[a{i}]"); k += 1
        cat.append(f"[v{i}][a{i}]")
    fc.append("".join(cat) + f"concat=n={len(pieces)}:v=1:a=1[v][a]")
    os.makedirs(f"{tmp}/src", exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-r", "30",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "aac", "-b:a", "192k", f"{tmp}/src/video.mp4"], check=True)
    # captions on the new timeline
    def mapt(x):
        out = 0.0
        for s0, s1, new in pieces:
            L = (new[1] if new else s1 - s0)
            if x >= s1: out += L
            else: return out + (x - s0) * L / (s1 - s0) if x > s0 else out
        return out
    keep = [c for c in cues if c[1] > A and c[0] < B]
    srt = "\n\n".join(f"{i + 1}\n{fmt(mapt(max(c[0], A)))} --> {fmt(mapt(min(c[1], B)))}\n{c[2]}" for i, c in enumerate(keep))
    open(f"{tmp}/src/captions.srt", "w").write(srt + "\n")
    dur = mapt(B)
    SH.main(f"{tmp}/src", "0", f"{dur:.2f}", p["hook"], name)
    return name, round(B - A, 1), round(dur, 1), [s[2][:40] for s in fast]
if __name__ == "__main__":
    plan = json.load(open("/home/user/sigmaaiacademy/pipeline/shorts_plan.json"))
    only = sys.argv[1:]
    for p in plan:
        tag = f"{p['folder']}_{p['unit']}"
        if only and tag not in only: continue
        r = fix(p)
        if r: print(r, flush=True)
