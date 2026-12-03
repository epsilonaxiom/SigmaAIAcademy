"""shorts_plan.py: pick one 35-58 s self-contained window per published video from its chapters + captions."""
import json, re, sys
R = "/home/user/sigmaaiacademy"
IDS = {
 "intro-to-ai": "qxAH9QmXDsc qg7HXcx59qM vpDp7cSoLz4 gs6bvRR36Wk rkZi0EOt3Hs L0Jx5lbv7eM EXWzNzZ3CAU b_nKL1sJTAQ",
 "python-for-ai": "OcM3kqhq2E8 aqp2-q507sM ABj2js9pPXE asXn5IiQJvU Fz6RBjllSo8 B1DyRT509LY JOaFZ5m_rV8 gv4CjfJN7Ds",
 "math-for-ai": "EtOAD6pyoCc GrBZ3Tg0wtk vH_JZ4a22fs 547Ri-Z8nwY 5mmbWzfBPS0 vHUYkDPpkCU NJmmZkaZf98 tmxMQDwd6qc",
 "machine-learning-foundations": "RqEELqcoNtQ rSD5YfLlviY OR2pMgf9Y7Y _CB27znc1GA utiSNFglQ4o ecYojIPB9a4 V4y7wgta98c scium3aR4tc",
 "deep-learning-and-neural-networks": "8-lRuHOnH6g 1sLhACgYzoQ HCEbxyEtT9I NQ0IgnFGEiY R1WQ4bX_mTE SYDoSAe6pH4 yBDzTgLtNlo iwifMoHmEtU",
 "large-language-models": "H5BtoyvgZko MfAGSvuM1Qw yXtdUuGYmrc -blHMH1tiH4 -hQx1Tl9NgE emNhz_kj3hQ xOhr40neIds 81LfmkoPl8E",
 "building-ai-apps-and-agents": "S9nS-vvOZLg WFK_HR62P4M 2jInN6sdhd8 zQ7PV2gSamU vdyAjY3NkFM vqV3lZ6w4aM XI3RMXrPERo 0_A2aqv-yy8",
 "generative-ai": "APpVza_QDWI",
}
COURSE = {"intro-to-ai": "Intro to AI", "python-for-ai": "Python for AI", "math-for-ai": "Math for AI", "machine-learning-foundations": "Machine Learning",
          "deep-learning-and-neural-networks": "Deep Learning", "large-language-models": "Large Language Models", "building-ai-apps-and-agents": "AI Apps and Agents", "generative-ai": "Generative AI"}
def ts(t): h, m, s = t.replace(",", ".").split(":"); return int(h) * 3600 + int(m) * 60 + float(s)
def src(f, n):
    if f == "building-ai-apps-and-agents": return f"/tmp/ai/apps_src/unit-{n}"
    return f"{R}/{f}/unit-{n}"
def desc(f, n):
    if f == "building-ai-apps-and-agents": return open(f"/mnt/project-files/ai-channel/final/apps_u{n}/description.txt").read()
    return open(f"{R}/{f}/unit-{n}/description.txt").read()
SKIP = re.compile(r"Introduction|Worked example|Step by step|Result|Common mistakes|Your turn|Putting|Part \d|Lesson \d+:", re.I)
plan = []
for f, ids in IDS.items():
    for n, vid in enumerate(ids.split(), 1):
        if (f, n) in (("intro-to-ai", 1), ("intro-to-ai", 4)): continue
        D = desc(f, n)
        ch = [(int(m.group(1)) * 60 + int(m.group(2)), m.group(3).strip()) for m in re.finditer(r"^(\d+):(\d\d) (.+)$", D, re.M)]
        # windows from content sub-chapters in lessons 1..2 (before the 2nd lesson's worked example)
        best = None
        for i, (t, name) in enumerate(ch):
            if SKIP.search(name) or t < 20: continue
            nxt = [c for c in ch[i + 1:] if re.search(r"Worked example|Lesson \d+:", c[1])]
            stop = nxt[0][0] if nxt else t + 58
            end_lim = min(t + 58, stop)
            if end_lim - t < 30: continue
            best = (t, end_lim, name, i); break
        if not best: print("NO WINDOW", f, n); continue
        plan.append({"folder": f, "unit": n, "vid": vid, "chapter": best[2], "t0": best[0], "lim": best[1], "src": src(f, n), "course": COURSE[f]})
json.dump(plan, open("/tmp/ai/shorts/plan.json", "w"), indent=1)
for p in plan: print(p["folder"][:12], p["unit"], p["t0"], p["lim"] - p["t0"], p["chapter"])
