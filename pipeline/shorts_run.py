"""shorts_run.py [folder-filter]: cut every planned Short whose source exists and that is not built yet."""
import json, os, sys, subprocess, re
sys.path.insert(0, "/mnt/project-files/ai-channel/pipeline")
plan = json.load(open("/tmp/ai/shorts/plan.json"))
def ts(t): h, m, s = t.replace(",", ".").split(":"); return int(h) * 3600 + int(m) * 60 + float(s)
for p in plan:
    if len(sys.argv) > 1 and sys.argv[1] not in p["folder"]: continue
    name = f"{p['folder']}_u{p['unit']}_short"; out = f"/tmp/ai/shorts/{name}.mp4"
    if os.path.exists(out) or not os.path.exists(p["src"] + "/video.mp4"): continue
    cues = []
    for blk in open(p["src"] + "/captions.srt").read().strip().split("\n\n"):
        l = blk.split("\n"); a, b = [ts(x) for x in l[1].split(" --> ")]; cues.append((a, b, " ".join(l[2:])))
    st = [c for c in cues if c[0] >= p["t0"] - 0.8]; a = st[0][0] - 0.25
    ends = [c for c in cues if c[0] >= a and c[1] <= p["lim"] + 0.5 and re.search(r"[.?!]['\"]?$", c[2])]
    b = ends[-1][1] + 0.35
    if b - a < 25: print("TOO SHORT", name, b - a); continue
    subprocess.run(["python3", "/mnt/project-files/ai-channel/pipeline/shorts.py", p["src"], f"{a:.2f}", f"{b:.2f}", p["hook"], name], check=True)
    p["a"], p["b"] = round(a, 2), round(b, 2)
    json.dump(plan, open("/tmp/ai/shorts/plan.json", "w"), indent=1)
