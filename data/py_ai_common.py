COURSE = "Python Programming for AI"
UNITS = ["Getting Started with Python", "Decisions and Loops", "Lists and Dictionaries", "Functions and Modules", "Working with Text and Files", "NumPy: Fast Math with Arrays", "Pandas: Exploring Data", "Your First Machine Learning Model"]
def helpers(S):
    def add(kind, say, ch=None, **k): S.append(dict(kind=kind, say=say, ch=ch, **k))
    def section(n, title, sub, say, ch): add("section", say, ch=ch, tag=f"Lesson {n}", title=title, sub=sub)
    def worked(n, title, text, sub, say): add("big", say, ch=f"Worked example: {title}", head=f"Worked example {n}: {title}", text=text, sub=sub, sc=0.8)
    def tips(items, say): add("bullets", say, ch="Result and tips", head="Result and tips", items=items)
    def mistakes(items, say): add("bullets", say, ch="Common mistakes", head="Common mistakes to avoid", items=items)
    def practice(q, a, say, **k): add("practice", say, ch="Your turn", q=q, a=a, **k)
    def code(head, say, code, out=None, steps=None, ch=None, **k): add("code", say, ch=ch, head=head, code=code, out=out or [], steps=steps or [], **k)
    return add, section, worked, tips, mistakes, practice, code
def verify(S):
    """run every code slide that has output and compare with the 'out' shown on screen"""
    import io, contextlib, builtins
    bad = 0
    for s in S:
        if s["kind"] != "code" or s.get("run") is False: continue
        assert len(s["steps"]) in (0, len(s["say"])), ("steps/say mismatch", s["head"], len(s["steps"]), len(s["say"]))
        for st in s["steps"]:
            if st and "hl" in st: assert all(0 <= j < len(s["code"]) for j in st["hl"]), s["head"]
        feed = list(s.get("stdin", [])); buf = io.StringIO()
        def fake_input(prompt=""):
            v = feed.pop(0); print(prompt + v); return v
        g = {"input": fake_input, "__name__": "__main__"}
        try:
            with contextlib.redirect_stdout(buf): exec("\n".join(s.get("pre", []) + s["code"]), g)
            got = buf.getvalue().rstrip("\n").split("\n") if buf.getvalue() else []
        except Exception as e:
            got = [f"{type(e).__name__}: {e}"] if s.get("err") else ["!!", repr(e)]
            got = buf.getvalue().rstrip("\n").split("\n") + got if buf.getvalue() else got
        if s.get("expand"): got = [g.expandtabs(8) for g in got]
        if got != s["out"]: bad += 1; print("MISMATCH", s["head"], "\n  got ", got, "\n  want", s["out"])
    print("verify:", "OK" if not bad else f"{bad} mismatches")
    return bad
