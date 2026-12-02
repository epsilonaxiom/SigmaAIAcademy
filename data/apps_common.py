"""Building AI Apps and Agents: course data + real-API output capture.
Slides that call the model carry api=True. Their output is captured ONCE from the real API
(capture mode) and stored in data/apps_api/<slug>.json, so the video shows real replies.
Only reply text, model names and stop reasons are ever printed; the key comes from
SIGMA_CLAUDE_KEY and is placed in ANTHROPIC_API_KEY inside this process only."""
import os, re, json, io, contextlib
from py_ai_common import helpers, verify as _verify
COURSE = "Building AI Apps and Agents"
UNITS = ["Your First AI App: Calling a Model", "Conversations and System Prompts", "Prompt Engineering for Apps",
         "Structured Output: Data, Not Just Text", "Tool Use: Letting the Model Call Functions",
         "Retrieval: Answering from Your Documents", "Building an Agent: The Agent Loop", "A Complete AI Agent Project"]
HERE = os.path.dirname(os.path.abspath(__file__))
BAD = re.compile(r"msg_[A-Za-z0-9]|req_[A-Za-z0-9]|sk-ant|request.id|organization|x-api-key", re.I)
def _path(slug): return os.path.join(HERE, "apps_api", f"{slug}.json")
def load_api(S, slug):
    """fill the 'out' of api slides from the stored real outputs"""
    c = json.load(open(_path(slug))) if os.path.exists(_path(slug)) else {}
    for s in S:
        if s.get("api") and s["head"] in c: s["out"] = c[s["head"]]
    return c
def capture(S, slug, redo=()):
    """run api slides that have no stored output (or are named in redo) against the real API"""
    os.makedirs(os.path.join(HERE, "apps_api"), exist_ok=True)
    c = json.load(open(_path(slug))) if os.path.exists(_path(slug)) else {}
    os.environ["ANTHROPIC_API_KEY"] = os.environ["SIGMA_CLAUDE_KEY"]
    for s in S:
        if not s.get("api") or (s["head"] in c and s["head"] not in redo): continue
        buf = io.StringIO(); g = {"__name__": "__main__"}
        try:
            with contextlib.redirect_stdout(buf): exec("\n".join(s.get("pre", []) + s["code"]), g)
        except Exception as e:
            print("ERROR in", s["head"], type(e).__name__); continue
        out = buf.getvalue().rstrip("\n").split("\n")
        assert not any(BAD.search(l) for l in out), "private field in output: " + s["head"]
        c[s["head"]] = out; s["out"] = out
        print("captured", s["head"], len(out), "lines")
    json.dump(c, open(_path(slug), "w"), indent=1, ensure_ascii=False)
def verify(S):
    """normal verify for plain-Python slides; api slides are checked for a stored output instead"""
    if os.environ.get("SIGMA_CLAUDE_KEY"): os.environ["ANTHROPIC_API_KEY"] = os.environ["SIGMA_CLAUDE_KEY"]
    miss = [s["head"] for s in S if s.get("api") and not s.get("out")]
    if miss: print("api slides without output:", miss)
    plain = [dict(s, run=False) if s.get("api") else s for s in S]
    return _verify(plain) + len(miss)
