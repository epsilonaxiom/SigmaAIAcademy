"""Prompt Engineering and Using AI Tools (course 10).
Real replies: slides with api=True are captured once from the real API (apps_common.capture),
stored in data/apps_api/pe_uN.json. Narration about a reply is written AFTER capture."""
from apps_common import helpers, verify, load_api, capture
COURSE = "Prompt Engineering and Using AI Tools"
FOLDER = "prompt-engineering"
UNITS = ["How AI Chat Tools Work", "The Parts of a Good Prompt", "Examples, Steps and Thinking",
         "Shaping the Output", "Conversations: Refining Step by Step", "Using AI to Learn, Write and Code",
         "Checking AI Output: Mistakes and Safety", "A Complete Prompt Engineering Project"]
# Shared on-screen helper code (viewers use ANTHROPIC_API_KEY; capture maps it from SIGMA_CLAUDE_KEY)
SETUP = ["import anthropic, textwrap", "client = anthropic.Anthropic()", 'MODEL = "claude-opus-5-5"']
ASK = ["def ask(text, system=\"\"):",
 "    r = client.messages.create(",
 "        model=MODEL, max_tokens=1000,",
 "        system=system,",
 '        messages=[{"role": "user",',
 '                   "content": text}])',
 '    return "".join(b.text for b in r.content',
 '                   if b.type == "text")']
SAY = ["def show(text):", "    for p in text.split(\"\\n\"):", "        print(textwrap.fill(p, 44))"]
BASE = SETUP + ASK + SAY

# capture with carried variables: a slide with save="name" stores that variable's value after it runs;
# a later slide with carry="name" gets `name = <stored value>` added to its hidden pre lines.
import os as _os, io as _io, json as _json, contextlib as _cl
from apps_common import _path, BAD
def capture(S, slug, redo=()):
    _os.makedirs(_os.path.dirname(_path(slug)), exist_ok=True)
    c = _json.load(open(_path(slug))) if _os.path.exists(_path(slug)) else {}
    _os.environ["ANTHROPIC_API_KEY"] = _os.environ["SIGMA_CLAUDE_KEY"]
    vars_ = c.setdefault("__vars__", {})
    for s in S:
        if not s.get("api") or (s["head"] in c and s["head"] not in redo): continue
        pre = list(s.get("pre", []))
        if s.get("carry"):
            if s["carry"] not in vars_: print("SKIP (no carried value)", s["head"]); continue
            pre.append(f"{s['carry']} = {vars_[s['carry']]!r}")
            pre += s.get("pre2", [])
        buf = _io.StringIO(); g = {"__name__": "__main__"}
        try:
            with _cl.redirect_stdout(buf): exec("\n".join(pre + s["code"]), g)
        except Exception as e:
            print("ERROR in", s["head"], type(e).__name__); continue
        out = buf.getvalue().rstrip("\n").split("\n")
        assert not any(BAD.search(l) for l in out), "private field in output: " + s["head"]
        c[s["head"]] = out; s["out"] = out
        if s.get("save"): vars_[s["save"]] = g[s["save"]]
        print("captured", s["head"], len(out), "lines")
    _json.dump(c, open(_path(slug), "w"), indent=1, ensure_ascii=False)

CHAT = ["class Chat:", '    def __init__(self, system=""):', "        self.system, self.msgs = system, []",
 "    def say(self, text):", '        self.msgs.append({"role": "user",', '                          "content": text})',
 "        r = client.messages.create(", "            model=MODEL, max_tokens=1000,", "            system=self.system,",
 "            messages=self.msgs)", '        a = "".join(b.text for b in r.content', '                    if b.type == "text")',
 '        self.msgs.append({"role": "assistant",', '                          "content": a})', "        return a"]

# The video font can't draw emoji, so show each one as a short [name] tag on screen (the stored reply is unchanged).
import unicodedata as _ud
from apps_common import load_api as _load_api
def _emo(line):
    out = []
    for ch in line:
        o = ord(ch)
        if o == 0xFE0F or o == 0x200D: continue
        if o >= 0x1F000 or (0x2600 <= o <= 0x26FF and ch not in "\u2605\u2606\u2601\u2602\u2610\u2611\u2612") or o in (0x23F0, 0x23F3, 0x231A, 0x231B, 0x2B50, 0x2B55, 0x2705, 0x274C, 0x274E, 0x2728, 0x2753, 0x2757, 0x2764):
            out.append("[" + _ud.name(ch, "emoji").lower() + "]")
        else: out.append(ch)
    return "".join(out)
def load_api(S, slug):
    c = _load_api(S, slug)
    for s in S:
        if s.get("api") and s.get("out"): s["out"] = [_emo(l) for l in s["out"]]
    return c
