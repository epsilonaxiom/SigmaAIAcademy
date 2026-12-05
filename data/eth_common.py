"""AI Ethics and Safety in Practice (course 11). Code slides are plain Python (numpy, pandas,
scikit-learn) and are re-run by verify(); slides marked api=True call Claude and are captured once
(pe_common.capture) into data/apps_api/eth_uN.json."""
from pe_common import helpers, verify, load_api, capture, SETUP, ASK, SAY, BASE, CHAT
COURSE = "AI Ethics and Safety in Practice"
FOLDER = "ai-ethics-and-safety"
UNITS = ["Why AI Ethics Matters: Real Cases", "Bias in Data and Models", "Fairness: Testing a Model on Different Groups",
         "Privacy: Personal Data and Anonymising", "Explainability: Why Did the Model Decide That?",
         "AI Mistakes, Hallucinations and Misinformation", "Safe AI Tools: Guardrails, Testing and Human Review",
         "A Complete Project: Auditing an AI System"]
def main(S, META):
    import sys
    if "capture" in sys.argv: capture(S, META["slug"], redo=sys.argv[sys.argv.index("capture") + 1:])
    verify(S); print(len(S), sum(len(' '.join(x['say']).split()) for x in S), len(META['title']))
    for s in S:
        if s["kind"] == "code":
            for l in s["code"] + s["out"]:
                if len(l) > 46: print("LONG", len(l), s["head"], l)
        for x in s["say"]:
            if len(x.split()) < 7 and s["kind"] in ("bullets", "intro"): print("SHORT SENTENCE", s.get("head", s["kind"]), x)
