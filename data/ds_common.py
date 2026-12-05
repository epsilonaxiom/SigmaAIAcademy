"""Data Science for AI (course 12). Code slides are plain Python (numpy, pandas, scikit-learn) and are
re-run by verify(). Chart slides (kind "chart") draw bar, scatter and line charts from numbers that the
data file computes with the same code shown on screen."""
from pe_common import helpers, verify, load_api, capture, SETUP, ASK, SAY, BASE, CHAT
COURSE = "Data Science for AI"
FOLDER = "data-science-for-ai"
UNITS = ["What Data Science Is and Why AI Needs It", "Loading and Exploring a Dataset", "Cleaning Messy Data",
         "Charts That Tell the Truth", "Summary Statistics and Patterns", "Correlation vs Causation",
         "Preparing Data for a Model", "A Complete Data Science Project"]
def run(lines):
    """Run code lines and return the globals, so chart slides use the real computed values."""
    g = {"__name__": "__main__"}
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()): exec("\n".join(lines), g)
    return g
def main(S, META):
    import sys
    import os, tempfile
    os.chdir(tempfile.mkdtemp())   # slides may write and read data files
    if "capture" in sys.argv: capture(S, META["slug"], redo=sys.argv[sys.argv.index("capture") + 1:])
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), s["head"], l)
        for x in s["say"]:
            if len(x.split()) < 7 and s["kind"] in ("bullets", "intro"): print("SHORT SENTENCE", s.get("head", s["kind"]), x)
