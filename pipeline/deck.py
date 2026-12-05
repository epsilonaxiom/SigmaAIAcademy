"""Data-driven slide deck for Sigma AI Academy. Env: DECK (json of slides), TIMINGS, SLIDES=a:b (chunk)."""
import json, os, textwrap
import numpy as np
from manim import *
BG, ACC, ON, INK, MUTED, HL, RED, VIO = "#0f1729", "#4cc9f0", "#ffd166", "#f1f5f9", "#94a3b8", "#06d6a0", "#ef476f", "#a78bfa"
config.background_color = BG; config.frame_rate = 30
FONT = "DejaVu Sans"; MASCOT = "/mnt/project-files/branding/ai-academy/sigma_ai_academy_logo_800.png"; LOGO = "/mnt/project-files/branding/ai-academy/sigma_ai_academy_corner.png"
CHANNEL = "Sigma AI Academy"
PAL = [ACC, ON, HL, VIO, RED]
def txt(s, sc=0.6, c=INK, **k): return Text(s, font=FONT, color=c, **k).scale(sc)
def para(s, sc=0.55, c=INK, w=52, buff=0.14, **k):
    ls = []
    for part in s.split("\n"): ls += textwrap.wrap(part, w) or [""]
    return VGroup(*[txt(l, sc, c, **k) for l in ls]).arrange(DOWN, aligned_edge=LEFT, buff=buff)
def fitw(m, w):
    if m.width > w: m.scale_to_fit_width(w)
    return m
def fith(m, h):
    if m.height > h: m.scale_to_fit_height(h)
    return m
def chip(label, color=ACC, sc=0.5, w=24, pad=0.5):
    t = para(label, sc, INK, w); 
    for l in t: l.set_x(t.get_x())
    r = RoundedRectangle(corner_radius=0.18, width=t.width + pad * 1.4, height=t.height + pad, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.13)
    return VGroup(r, t.move_to(r))

class Deck(Scene):
    def construct(self):
        D = json.load(open(os.environ["DECK"])); T = json.load(open(os.environ["TIMINGS"]))
        cues = json.load(open(os.path.join(os.path.dirname(os.environ["TIMINGS"]), "cues.json")))
        a, b = [int(x) for x in os.environ.get("SLIDES", f"0:{len(D)}").split(":")]
        self.t_end = 0.0
        self.logo = ImageMobject(LOGO).scale_to_fit_height(0.95).to_corner(UR, buff=0.2); self.add(self.logo)
        for i in range(a, b):
            s = D[i]; self.dur = T[i]["duration"]; self.t0 = self.t_end; self.t_end += self.dur
            self.cue = [c[1] for c in cues if c[0] == i]
            self.add_sound(T[i]["file"])
            getattr(self, "k_" + s["kind"])(s)
            if s["kind"] != "outro":
                self.until(self.dur - 0.4)
                ms = [m for m in self.mobjects if m is not self.logo]
                if ms: self.play(*[FadeOut(m) for m in ms], run_time=0.4)
                self.until(self.dur)
            else: self.until(self.dur + 4.0)
    # --- timing helpers
    def until(self, t):
        rem = self.t0 + t - self.renderer.time
        if rem > 1 / 30: self.wait(rem)
        elif rem < -0.3: print(f"WARNING slide over by {-rem:.2f}s")
    def when(self, s, n, k):
        """seg-relative time at which item k of n appears"""
        if "at" in s: return self.cue[min(s["at"][k], len(self.cue) - 1)]
        S = len(self.cue); off = 1 if S > n else 0
        return self.cue[min(S - 1, off + (k * (S - off)) // max(1, n))]
    def reveal(self, s, items, anim=None, lead=0.15):
        for k, m in enumerate(items):
            self.until(max(0.0, self.when(s, len(items), k) - lead))
            self.play((anim or (lambda x: FadeIn(x, shift=UP * 0.15)))(m), run_time=0.5)
    def head(self, s):
        h = fitw(txt(s["head"], 0.8, ACC, weight=BOLD), 10.6).to_corner(UL, buff=0.55)
        ln = Line(h.get_corner(DL) + DOWN * 0.18, h.get_corner(DL) + DOWN * 0.18 + RIGHT * 2.2, color=ON, stroke_width=4)
        self.play(FadeIn(h, shift=RIGHT * 0.2), Create(ln), run_time=0.6)
        return h
    def place(self, g, maxw=12.6, maxh=5.3, y=-0.55, cap=1.3):
        g.scale(min(cap, maxw / g.width, maxh / g.height)); g.move_to([0, y, 0]); return g
    # --- slide kinds
    def k_intro(self, s):
        brand = txt(CHANNEL, 0.5, MUTED).to_edge(UP, buff=0.55)
        course = txt(s["course"], 0.7, ACC, weight=BOLD).next_to(brand, DOWN, buff=0.4)
        unit = fitw(txt(s["unit"], 1.05, INK, weight=BOLD), 11.5).next_to(course, DOWN, buff=0.3)
        bar = Line(LEFT * 4, RIGHT * 4, color=ON, stroke_width=3).next_to(unit, DOWN, buff=0.35)
        topics = VGroup(*[txt(t, 0.45, INK) for t in s["topics"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        m = ImageMobject(MASCOT).scale_to_fit_height(2.7)
        row = Group(m, topics).arrange(RIGHT, buff=0.9).next_to(bar, DOWN, buff=0.4)
        self.play(FadeIn(brand), FadeIn(course, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(unit), Create(bar), run_time=1.2)
        self.play(FadeIn(m, shift=RIGHT * 0.3), run_time=0.6)
        self.reveal(s, topics, lambda x: FadeIn(x, shift=LEFT * 0.2))
    def k_section(self, s):
        tag = chip(s["tag"], s.get("color", HL), 0.55, 40)
        t = fitw(txt(s["title"], 1.0, INK, weight=BOLD), 12)
        sub = fitw(txt(s.get("sub", ""), 0.55, ON), 12)
        g = VGroup(tag, t, sub).arrange(DOWN, buff=0.45)
        self.play(FadeIn(tag, scale=0.8), run_time=0.5); self.play(Write(t), run_time=0.9); self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.5)
    def k_bullets(self, s):
        self.head(s)
        rows = VGroup()
        for k, it in enumerate(s["items"]):
            dot = Dot(radius=0.11, color=PAL[k % len(PAL)])
            p = para(it, 0.58, INK, s.get("wrap", 50))
            dot.next_to(p[0], LEFT, buff=0.3)
            rows.add(VGroup(dot, p))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        self.place(rows)
        self.reveal(s, rows)
    def k_flow(self, s):
        self.head(s)
        cs = [chip(t, PAL[k % len(PAL)], 0.52, s.get("wrap", 14)) for k, t in enumerate(s["steps"])]
        g = VGroup()
        for k, c in enumerate(cs):
            if k: g.add(Arrow(ORIGIN, RIGHT * 0.9, color=MUTED, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.35))
            g.add(c)
        g.arrange(RIGHT, buff=0.22); self.place(g, 13.2, 3.4, 0.1 if s.get("note") else -0.4, cap=2.0)
        items = [VGroup(g[2 * k - 1], g[2 * k]) if k else g[0] for k in range(len(cs))]
        if s.get("note"):
            n = para(s["note"], 0.55, ON, 60); 
            for l in n: l.set_x(0)
            n.move_to([0, -2.7, 0]); items.append(n)
        self.reveal(s, items)
    def k_compare(self, s):
        self.head(s)
        cols = VGroup()
        for k, side in enumerate([s["left"], s["right"]]):
            if not isinstance(side, dict): side = dict(title=side[0], items=side[1])
            col = [HL, RED][k] if s.get("goodbad") else [ACC, ON][k]
            t = txt(side["title"], 0.62, col, weight=BOLD)
            its = VGroup(*[para("• " + x, 0.5, INK, 27) for x in side["items"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.34)
            body = VGroup(t, its).arrange(DOWN, buff=0.4)
            box = RoundedRectangle(corner_radius=0.2, width=6.1, height=max(3.6, body.height + 0.9), stroke_color=col, stroke_width=3, fill_color=col, fill_opacity=0.07)
            fitw(body, 5.5); body.move_to(box).align_to(box, UP).shift(DOWN * 0.35)
            cols.add(VGroup(box, t, its))
        cols[0][0].stretch_to_fit_height(max(cols[0][0].height, cols[1][0].height), about_edge=UP); cols[1][0].stretch_to_fit_height(cols[0][0].height, about_edge=UP)
        cols.arrange(RIGHT, buff=0.4, aligned_edge=UP); self.place(cols, 13.2, 5.4)
        self.play(FadeIn(cols[0][0]), FadeIn(cols[0][1]), FadeIn(cols[1][0]), FadeIn(cols[1][1]), run_time=0.6)
        items = list(cols[0][2]) + list(cols[1][2])
        self.reveal(s, items)
    def k_table(self, s):
        self.head(s)
        cols = s["cols"]; rows = s["rows"]; n = len(cols)
        W = s.get("widths", [12.2 / n] * n); wr = [int(w * 5.4) for w in W]
        hdr = [txt(c, 0.5, ON, weight=BOLD) for c in cols]
        cells = [[para(str(v), 0.46, HL if (j == n - 1 and s.get("last_hl", True)) else INK, wr[j]) for j, v in enumerate(r)] for r in rows]
        xs = []; x = -sum(W) / 2
        for w in W: xs.append(x + 0.15); x += w
        y = 2.0; g = VGroup(); rowgs = []
        for j, m in enumerate(hdr): fitw(m, W[j] - 0.3); m.move_to([xs[j], y, 0], aligned_edge=LEFT)
        y -= 0.42; rule = Line([-sum(W) / 2, y, 0], [sum(W) / 2, y, 0], color=MUTED, stroke_width=2); y -= 0.3
        g.add(*hdr, rule)
        for r in cells:
            h = max(c.height for c in r)
            for j, c in enumerate(r): c.move_to([xs[j], y, 0], aligned_edge=UL)
            y -= h + 0.34; rg = VGroup(*r); rowgs.append(rg); g.add(rg)
        sc = min(1.35, 5.3 / g.height, 13.3 / g.width); g.scale(sc).move_to([0, -0.6, 0])
        self.play(*[FadeIn(m) for m in hdr], Create(rule), run_time=0.6)
        self.reveal(s, rowgs)
    def k_graph(self, s):
        """nodes {name: [x, y]}, edges [[a, b, label?]], steps[i] applies at sentence i:
        {hl: [nodes], done: [nodes], edges: [[a, b]], show: [nodes], labels: {node: text}, note: text}"""
        self.head(s)
        yo = s.get("yoff", -0.3); sc = s.get("nsc", 1.0); R = 0.44 * sc
        P = {n: np.array([p[0], p[1] + yo, 0.0]) for n, p in s["nodes"].items()}
        lab0 = s.get("labels", {}); hide = set(s.get("hide", []))
        N = {}; E = {}
        for n, p in P.items():
            c = Circle(radius=R, stroke_color=MUTED, stroke_width=4, fill_color=BG, fill_opacity=1).move_to(p)
            ls = str(lab0.get(n, n)).split("\n")
            t = VGroup(*[txt(l, (0.55 if j == 0 else 0.36) * sc, INK if j == 0 else ON, weight=BOLD) for j, l in enumerate(ls)]).arrange(DOWN, buff=0.06)
            t = fitw(t, R * 1.6).move_to(p)
            N[n] = VGroup(c, t).set_z_index(2)
        for e in s["edges"]:
            a, b = e[0], e[1]; d = P[b] - P[a]; u = d / np.linalg.norm(d)
            ln = Line(P[a] + u * R, P[b] - u * R, color=MUTED, stroke_width=4)
            g = VGroup(ln)
            if len(e) > 2:
                nrm = np.array([-u[1], u[0], 0.0]); nrm = nrm if nrm[1] >= 0 else -nrm
                g.add(txt(str(e[2]), 0.45 * sc, ON, weight=BOLD).move_to((P[a] + P[b]) / 2 + nrm * 0.32))
            E[frozenset((a, b))] = g
        vis = lambda e: not (set(e) & hide)
        self.play(*[FadeIn(g) for k, g in E.items() if vis(k)], *[FadeIn(g) for n, g in N.items() if n not in hide], run_time=0.8)
        note = None
        for i, st in enumerate(s.get("steps", [])):
            if not st or i >= len(self.cue): continue
            self.until(max(0.0, self.cue[i] - 0.1)); an = []
            for n in st.get("show", []):
                hide.discard(n); an.append(FadeIn(N[n]))
            an += [FadeIn(g) for k, g in E.items() if set(k) & set(st.get("show", [])) and vis(k)]
            for n in st.get("hl", []): an.append(N[n][0].animate.set_stroke(ON, width=6).set_fill(ON, opacity=0.28))
            for n in st.get("done", []): an.append(N[n][0].animate.set_stroke(HL, width=6).set_fill(HL, opacity=0.28))
            for n in st.get("dim", []): an.append(N[n][0].animate.set_stroke(MUTED, width=4).set_fill(BG, opacity=1))
            for a, b in st.get("edges", []): an.append(E[frozenset((a, b))][0].animate.set_stroke(st.get("ecol", HL), width=8))
            for n, lb in st.get("labels", {}).items():
                nt = fitw(txt(str(lb), 0.55 * sc, ON, weight=BOLD), R * 1.6).move_to(P[n]).set_z_index(3)
                an.append(Transform(N[n][1], nt))
            if st.get("note"):
                nn = para(st["note"], 0.55, ON, 62)
                for l in nn: l.set_x(0)
                nn.move_to([0, s.get("note_y", -3.25), 0])
                an += ([FadeOut(note)] if note else []) + [FadeIn(nn)]; note = nn
            if an: self.play(*an, run_time=0.5)
    def k_plot(self, s):
        """xr/yr [min, max, tick]; curves [{f: "expr in x", label?, col?, dom?: [a, b]}]; points [{p: [x, y], label?, col?, dir?}];
        segs [{a, b, col?}]; steps[i] at sentence i: {curves: [idx], points: [idx], segs: [idx], note: text}; show0: {curves, points}"""
        import math
        self.head(s)
        xr, yr = s["xr"], s["yr"]
        ax = Axes(x_range=xr, y_range=yr, x_length=s.get("xl", 8.0), y_length=s.get("yl", 4.8), tips=False,
                  axis_config=dict(color=MUTED, stroke_width=3, include_numbers=False, tick_size=0.07))
        ax.move_to([s.get("x", -2.2), s.get("y", -0.65), 0])
        fmt = lambda v: str(int(round(v))) if abs(v - round(v)) < 1e-9 else f"{v:g}"
        deco = VGroup(); o = xr[0] <= 0 <= xr[1] and yr[0] <= 0 <= yr[1]
        xs = s.get("xticks", [round(float(v), 6) for v in np.arange(xr[0], xr[1] + 1e-9, xr[2])]); ys = s.get("yticks", [round(float(v), 6) for v in np.arange(yr[0], yr[1] + 1e-9, yr[2])])
        ybase = 0 if yr[0] <= 0 <= yr[1] else yr[0]; xbase = 0 if xr[0] <= 0 <= xr[1] else xr[0]
        for v in xs:
            if abs(v) < 1e-9 and o: continue
            deco.add(txt(fmt(v), 0.34, MUTED).next_to(ax.c2p(v, ybase), DOWN, buff=0.14))
        for v in ys:
            if abs(v) < 1e-9 and o: continue
            deco.add(txt(fmt(v), 0.34, MUTED).next_to(ax.c2p(xbase, v), LEFT, buff=0.14))
        if s.get("grid", True):
            for v in xs: deco.add(Line(ax.c2p(v, yr[0]), ax.c2p(v, yr[1]), color=MUTED, stroke_width=1, stroke_opacity=0.22))
            for v in ys: deco.add(Line(ax.c2p(xr[0], v), ax.c2p(xr[1], v), color=MUTED, stroke_width=1, stroke_opacity=0.22))
        if s.get("xlabel"): deco.add(txt(s["xlabel"], 0.4, INK).next_to(ax.c2p(xr[1], ybase), RIGHT, buff=0.15))
        if s.get("ylabel"): deco.add(txt(s["ylabel"], 0.4, INK).next_to(ax.c2p(xbase, yr[1]), UP, buff=0.12))
        env = lambda x: {"x": x, "np": np, "math": math}
        C = []; leg = VGroup()
        for k, c in enumerate(s.get("curves", [])):
            col = PAL[c.get("col", k) % len(PAL)]; d = c.get("dom", [xr[0], xr[1]])
            g = ax.plot(lambda x, f=c["f"]: float(eval(f, env(x))), x_range=[d[0], d[1], (d[1] - d[0]) / 200], color=col, stroke_width=5)
            lb = VGroup()
            if c.get("label"):
                lb = VGroup(Line(ORIGIN, RIGHT * 0.5, color=col, stroke_width=6), para(c["label"], 0.46, INK, 22)).arrange(RIGHT, buff=0.2); leg.add(lb)
            C.append((g, lb))
        leg.arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        if len(leg): fitw(leg, 4.0); leg.move_to([s.get("lx", 4.3), s.get("ly", 0.3), 0])
        Pm = []
        for k, p in enumerate(s.get("points", [])):
            col = PAL[p.get("col", 1) % len(PAL)]
            g = VGroup(Dot(ax.c2p(*p["p"]), radius=0.1, color=col).set_z_index(3))
            if p.get("label"): g.add(txt(p["label"], 0.38, col, weight=BOLD).next_to(g[0], {"U": UP, "D": DOWN, "L": LEFT, "R": RIGHT, "UR": UR, "UL": UL, "DR": DR, "DL": DL}[p.get("dir", "UR")], buff=0.1).set_z_index(3))
            Pm.append(g)
        Vm = []
        for v in s.get("vecs", []):
            col = PAL[v.get("col", 0) % len(PAL)]
            g = VGroup(Arrow(ax.c2p(*v.get("a", [0, 0])), ax.c2p(*v["b"]), buff=0, color=col, stroke_width=7, max_tip_length_to_length_ratio=0.12).set_z_index(2))
            if v.get("label"):
                mid = (np.array(ax.c2p(*v.get("a", [0, 0]))) + np.array(ax.c2p(*v["b"]))) / 2
                anchor = Dot(mid if v.get("mid") else ax.c2p(*v["b"]), radius=0.01).set_opacity(0)
                g.add(txt(v["label"], 0.42, col, weight=BOLD).next_to(anchor, {"U": UP, "D": DOWN, "L": LEFT, "R": RIGHT, "UR": UR, "UL": UL, "DR": DR, "DL": DL}[v.get("dir", "UR")], buff=0.3 if v.get("mid") else 0.14).set_z_index(3))
            Vm.append(g)
        Sg = [DashedLine(ax.c2p(*sg["a"]), ax.c2p(*sg["b"]), color=PAL[sg.get("col", 1) % len(PAL)], stroke_width=4, dash_length=0.1) for sg in s.get("segs", [])]
        self.play(Create(ax), FadeIn(deco), run_time=0.8)
        s0 = s.get("show0", {})
        an0 = [Create(C[k][0]) for k in s0.get("curves", [])] + [FadeIn(C[k][1]) for k in s0.get("curves", [])] + [FadeIn(Pm[k]) for k in s0.get("points", [])] + [FadeIn(Vm[k]) for k in s0.get("vecs", [])]
        if an0: self.play(*an0, run_time=0.8)
        note = None
        for i, st in enumerate(s.get("steps", [])):
            if not st or i >= len(self.cue): continue
            self.until(max(0.0, self.cue[i] - 0.1)); an = []
            for k in st.get("curves", []): an += [Create(C[k][0]), FadeIn(C[k][1])]
            for k in st.get("points", []): an.append(FadeIn(Pm[k], scale=1.3))
            for k in st.get("segs", []): an.append(Create(Sg[k]))
            for k in st.get("vecs", []): an += [GrowArrow(Vm[k][0])] + [FadeIn(m) for m in Vm[k][1:]]
            if st.get("note"):
                nn = para(st["note"], 0.5, ON, 24)
                fitw(nn, 4.0); nn.move_to([s.get("lx", 4.3), s.get("ny", -2.2), 0])
                an += ([FadeOut(note)] if note else []) + [FadeIn(nn)]; note = nn
            if an: self.play(*an, run_time=0.7)
    def k_chart(self, s):
        """chart: bar|scatter|line; xr/yr [min, max, tick]; cats [labels] (bar, at x=1..n); series [{y, x?, label?, col?}];
        vals: show values on bars; steps[i]: {series: [idx], note: text, hl: [bar idx], segs: [idx]}; segs [{a, b, col?}]"""
        self.head(s)
        xr, yr = s["xr"], s["yr"]; kind = s.get("chart", "bar")
        ax = Axes(x_range=xr, y_range=yr, x_length=s.get("xl", 8.0), y_length=s.get("yl", 4.6), tips=False,
                  axis_config=dict(color=MUTED, stroke_width=3, include_numbers=False, tick_size=0.07 if kind != "bar" else 0))
        ax.move_to([s.get("x", -2.2), s.get("y", -0.75), 0])
        fmt = lambda v: str(int(round(v))) if abs(v - round(v)) < 1e-9 else f"{v:g}"
        deco = VGroup()
        ys = [round(float(v), 6) for v in np.arange(yr[0], yr[1] + 1e-9, yr[2])]
        for v in ys:
            deco.add(txt(fmt(v), 0.32, MUTED).next_to(ax.c2p(xr[0], v), LEFT, buff=0.14))
            deco.add(Line(ax.c2p(xr[0], v), ax.c2p(xr[1], v), color=MUTED, stroke_width=1, stroke_opacity=0.22))
        if kind == "bar":
            for i, c in enumerate(s.get("cats", [])):
                deco.add(para(c, 0.32, MUTED, 14).next_to(ax.c2p(i + 1, yr[0]), DOWN, buff=0.14))
        else:
            for v in [round(float(v), 6) for v in np.arange(xr[0], xr[1] + 1e-9, xr[2])]:
                deco.add(txt(fmt(v), 0.32, MUTED).next_to(ax.c2p(v, yr[0]), DOWN, buff=0.14))
        if s.get("xlabel"): deco.add(txt(s["xlabel"], 0.36, INK).next_to(ax.c2p(xr[1], yr[0]), DOWN, buff=0.5).shift(LEFT * 0.6))
        if s.get("ylabel"): deco.add(txt(s["ylabel"], 0.36, INK).next_to(ax.c2p(xr[0], yr[1]), UP, buff=0.15))
        if s.get("cut"):  # zig-zag mark: the y axis does not start at zero
            p0 = np.array(ax.c2p(xr[0], yr[0])) + UP * 0.25
            deco.add(VMobject(color=RED, stroke_width=4).set_points_as_corners([p0 + LEFT * 0.15, p0 + UP * 0.08, p0 + DOWN * 0.08 + RIGHT * 0.0, p0 + RIGHT * 0.15 + UP * 0.04]))
        SE = []; leg = VGroup(); ns = len(s.get("series", []))
        for k, se in enumerate(s.get("series", [])):
            col = PAL[se.get("col", k) % len(PAL)]; g = VGroup()
            if kind == "bar":
                w = s.get("bw", 0.6) / max(1, ns); off = (k - (ns - 1) / 2) * w
                base = max(yr[0], 0) if yr[0] <= 0 else yr[0]
                for i, v in enumerate(se["y"]):
                    x0 = i + 1 + off - w / 2; x1 = x0 + w
                    r = Polygon(ax.c2p(x0, base), ax.c2p(x1, base), ax.c2p(x1, v), ax.c2p(x0, v), color=col, fill_color=col, fill_opacity=0.85, stroke_width=0)
                    bar = VGroup(r)
                    if s.get("vals"): bar.add(txt(se.get("fmt", "{:g}").format(v), 0.3, INK).next_to(ax.c2p(i + 1 + off, v), UP, buff=0.08))
                    g.add(bar)
            elif kind == "scatter":
                for x, y in zip(se["x"], se["y"]): g.add(Dot(ax.c2p(x, y), radius=se.get("r", 0.07), color=col, fill_opacity=0.9))
            else:
                pts = [ax.c2p(x, y) for x, y in zip(se["x"], se["y"])]
                g.add(VMobject(color=col, stroke_width=5).set_points_as_corners(pts))
                for p in pts: g.add(Dot(p, radius=0.06, color=col))
            SE.append(g)
            if se.get("label"): leg.add(VGroup(Square(0.22, color=col, fill_color=col, fill_opacity=1, stroke_width=0), para(se["label"], 0.42, INK, 22)).arrange(RIGHT, buff=0.2))
        leg.arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        if len(leg): fitw(leg, 3.6); leg.move_to([s.get("lx", 4.4), s.get("ly", 1.2), 0])
        Sg = [DashedLine(ax.c2p(*sg["a"]), ax.c2p(*sg["b"]), color=PAL[sg.get("col", 4) % len(PAL)], stroke_width=4, dash_length=0.1) for sg in s.get("segs", [])]
        self.play(Create(ax), FadeIn(deco), run_time=0.8)
        note = None; shown = set()
        def grow(k):
            if kind == "bar": return [GrowFromEdge(b[0], DOWN) for b in SE[k]] + [FadeIn(b[1]) for b in SE[k] if len(b) > 1]
            return [Create(SE[k])] if kind == "line" else [FadeIn(SE[k], lag_ratio=0.02)]
        for k in s.get("show0", []):
            self.play(*grow(k), *([FadeIn(leg[k])] if k < len(leg) else []), run_time=0.8); shown.add(k)
        for i, st in enumerate(s.get("steps", [])):
            if not st or i >= len(self.cue): continue
            self.until(max(0.0, self.cue[i] - 0.1)); an = []
            for k in st.get("series", []):
                if k not in shown: an += grow(k) + ([FadeIn(leg[k])] if k < len(leg) else []); shown.add(k)
            for j in st.get("hl", []):
                for g in SE:
                    if j < len(g): an.append(g[j][0].animate.set_stroke(ON, width=5))
            for k in st.get("segs", []): an.append(Create(Sg[k]))
            if st.get("note"):
                nn = para(st["note"], 0.46, ON, 24)
                fitw(nn, 3.8); nn.move_to([s.get("lx", 4.4), s.get("ny", -2.0), 0])
                an += ([FadeOut(note)] if note else []) + [FadeIn(nn)]; note = nn
            if an: self.play(*an, run_time=0.8)

    def k_matrix(self, s):
        """items: operator strings or {rows: [[..]], label?, hide?}; steps[i] at sentence i:
        {hl: [[m, r, c]], rows: [[m, r]], cols: [[m, c]], show: [[m, r, c]], showall: [m], note}"""
        self.head(s)
        G = VGroup(); M = []; BR = []; LB = VGroup()
        for it in s["items"]:
            if isinstance(it, str):
                G.add(txt(it, 0.9, ON, weight=BOLD)); continue
            rows = it["rows"]; nr, nc = len(rows), len(rows[0])
            cells = [[txt(str(v), 0.6, INK) for v in r] for r in rows]
            cw = max(c.width for r in cells for c in r) + 0.55; rh = 0.8
            body = VGroup()
            for i, r in enumerate(cells):
                for j, c in enumerate(r): c.move_to([j * cw, -i * rh, 0]); body.add(c)
            x0 = -cw / 2; x1 = x0 + nc * cw; y0 = rh / 2; y1 = y0 - nr * rh; k = 0.18
            br = VGroup(*[Line(a, b, color=MUTED, stroke_width=4) for a, b in [([x0 + k, y0, 0], [x0, y0, 0]), ([x0, y0, 0], [x0, y1, 0]), ([x0, y1, 0], [x0 + k, y1, 0]), ([x1 - k, y0, 0], [x1, y0, 0]), ([x1, y0, 0], [x1, y1, 0]), ([x1, y1, 0], [x1 - k, y1, 0])]])
            if it.get("hide"):
                for c in body: c.set_opacity(0)
            G.add(VGroup(br, body)); M.append(cells); BR.append((br, it.get("label")))
        G.arrange(RIGHT, buff=0.45)
        for br, lb in BR:
            if lb: LB.add(txt(lb, 0.42, MUTED).next_to(br, DOWN, buff=0.28))
        self.place(VGroup(G, LB), 12.4, 3.9, s.get("y", 0.0), cap=s.get("cap", 1.4))
        self.play(FadeIn(G), FadeIn(LB), run_time=0.7)
        note = None; prev = []
        for i, st in enumerate(s.get("steps", [])):
            if not st or i >= len(self.cue): continue
            self.until(max(0.0, self.cue[i] - 0.1))
            tg = [M[m][r][c] for m, r, c in st.get("hl", [])] + [c for m, r in st.get("rows", []) for c in M[m][r]] + [rw[c] for m, c in st.get("cols", []) for rw in M[m]]
            new = [M[m][r][c] for m, r, c in st.get("show", [])] + [c for m in st.get("showall", []) for rw in M[m] for c in rw]
            an = [c.animate.set_color(INK) for c in prev if c not in tg and c not in new]
            for c in new: c.set_color(HL)
            an += [c.animate.set_opacity(1) for c in new]
            an += [c.animate.set_color(ON) for c in tg if c not in new]; prev = [c for c in tg if c not in new]
            if st.get("note"):
                nn = para(st["note"], 0.55, ON, 62)
                for l in nn: l.set_x(0)
                nn.move_to([0, s.get("note_y", -3.0), 0])
                an += ([FadeOut(note)] if note else []) + [FadeIn(nn)]; note = nn
            if an: self.play(*an, run_time=0.5)
    def k_pixels(self, s):
        """images: [{px: 2D list of values 0..1 (or 0..vmax), label?}] drawn as grey pixel grids.
        Grouped in rows of s['per_row'] (default all); revealed one group per entry of s['at'] (or evenly).
        groups: optional list of index lists to reveal together; note: optional caption under the grid."""
        self.head(s)
        vmax = s.get("vmax", 1.0); cell = s.get("cell", 0.16); per = s.get("per_row", len(s["images"]))
        tiles = []
        for im in s["images"]:
            px = np.array(im["px"], dtype=float) / vmax; nr, nc = px.shape
            g = VGroup()
            for i in range(nr):
                for j in range(nc):
                    v = float(min(1, max(0, px[i, j])))
                    c = interpolate_color(ManimColor("#0a1020"), ManimColor(INK), v)
                    g.add(Square(cell, stroke_width=0, fill_color=c, fill_opacity=1).move_to([j * cell, -i * cell, 0]))
            fr = SurroundingRectangle(g, buff=0.03, color=MUTED, stroke_width=1.5)
            t = VGroup(fr, g)
            if im.get("label"): t.add(txt(im["label"], s.get("lsc", 0.38), im.get("lc", MUTED)).next_to(fr, DOWN, buff=0.14))
            tiles.append(t)
        rows = VGroup(*[VGroup(*tiles[k:k + per]).arrange(RIGHT, buff=s.get("gap", 0.35), aligned_edge=UP) for k in range(0, len(tiles), per)])
        rows.arrange(DOWN, buff=s.get("vgap", 0.4), aligned_edge=LEFT)
        allg = VGroup(rows)
        if s.get("note"):
            nn = para(s["note"], 0.5, ON, 64)
            for l in nn: l.set_x(0)
            allg.add(nn.next_to(rows, DOWN, buff=0.4))
        self.place(allg, 12.4, s.get("maxh", 5.4), s.get("y", -0.5), cap=s.get("cap", 1.3))
        groups = s.get("groups") or [[k] for k in range(len(tiles))]
        items = [VGroup(*[tiles[k] for k in grp]) for grp in groups]
        if s.get("note"):
            items.append(allg[-1])
            if "at" in s: s = dict(s, at=list(s["at"]) + [s.get("note_at", s["at"][-1] + 1)])
        self.reveal(s, items)
    def k_timeline(self, s):
        self.head(s)
        pts = s["points"]; n = len(pts)
        line = Line(LEFT * 6, RIGHT * 6, color=MUTED, stroke_width=4).shift(DOWN * 0.4)
        self.play(Create(line), run_time=0.6)
        items = []
        for k, (yr, lab) in enumerate(pts):
            x = -5.3 + 10.6 * k / max(1, n - 1); up = 1 if k % 2 == 0 else -1
            d = Dot([x, -0.4, 0], radius=0.14, color=PAL[k % len(PAL)])
            y = txt(str(yr), 0.55, PAL[k % len(PAL)], weight=BOLD).next_to(d, UP * up, buff=0.25)
            l = para(lab, 0.42, INK, 16); 
            for q in l: q.set_x(l.get_x())
            l.next_to(y, UP * up, buff=0.2)
            items.append(VGroup(d, y, l))
        self.reveal(s, items)
    def k_code(self, s):
        """code panel (+ optional output panel). steps[i] at sentence i: {hl:[line idx], out:n output lines shown, note:str}"""
        import re
        self.head(s)
        MONO = "DejaVu Sans Mono"; sc = s.get("csc", 0.5); STR = "#9be9a8"; KW = "#c4a7ff"; NUM = "#ffb86b"
        cw = Text("M" * 20, font=MONO).scale(sc).width / 20; lh = 0.80 * sc; ST = "(|gj "
        kw = re.compile(r"\b(def|for|in|if|elif|else|while|return|import|from|as|and|or|not|True|False|None|break|continue|with|class|try|except)\b")
        def line(l, col=INK, color=True):
            if not l.strip(): return VGroup()
            t2c = {}; n0 = len(ST)
            if color:
                spans = []; i = 0; q = None; cstart = None
                while i < len(l):
                    c = l[i]
                    if q:
                        if c == q: spans.append((qs, i + 1, STR)); q = None
                    elif c in "\"'": q = c; qs = i
                    elif c == "#": cstart = i; break
                    i += 1
                code_end = cstart if cstart is not None else len(l)
                def free(a, b): return all(not (x < b and a < y) for x, y, _ in spans)
                for m in kw.finditer(l[:code_end]):
                    if free(m.start(), m.end()): spans.append((m.start(), m.end(), KW))
                for m in re.finditer(r"(?<![\w.])\d+(\.\d+)?", l[:code_end]):
                    if free(m.start(), m.end()): spans.append((m.start(), m.end(), NUM))
                if cstart is not None: spans.append((cstart, len(l), MUTED))
                t2c = {f"[{a + n0}:{b + n0}]": c2 for a, b, c2 in spans}
            m = Text(ST + l, font=MONO, color=col, t2c=t2c).scale(sc)
            for g in m[:4]: g.set_opacity(0)
            return m
        def block(lines, col=INK, color=True):
            g = VGroup(); rows = []
            for i, l in enumerate(lines):
                m = line(l, col, color)
                if len(m): m.move_to([0, -i * lh, 0]); m.align_to([0, 0, 0], LEFT)
                rows.append(m); g.add(m)
            return g, rows
        code, crow = block(s["code"])
        outl = s.get("out") or []
        has_out = bool(outl)
        cwid = max(len(l) for l in s["code"]) * cw + 0.9
        pc = RoundedRectangle(corner_radius=0.15, width=max(cwid, s.get("minw", 5.5)), height=len(s["code"]) * lh + 0.6, stroke_color=ACC, stroke_width=2.5, fill_color="#0a1020", fill_opacity=1)
        code.move_to(pc).align_to(pc, LEFT).shift(RIGHT * (0.35 - 5 * cw))
        code.align_to(pc, UP).shift(DOWN * 0.3)
        left = VGroup(pc, code)
        grp = VGroup(left)
        if has_out:
            out, orow = block(outl, HL, False)
            owid = max(max(len(l) for l in outl) * cw + 0.9, 3.2)
            po = RoundedRectangle(corner_radius=0.15, width=owid, height=max(len(outl) * lh + 0.6, 1.2), stroke_color=HL, stroke_width=2.5, fill_color="#0a1020", fill_opacity=1)
            out.move_to(po).align_to(po, LEFT).shift(RIGHT * (0.35 - 5 * cw)); out.align_to(po, UP).shift(DOWN * 0.3)
            ol = txt("Output", 0.45, HL, weight=BOLD)
            right = VGroup(po, out)
            if s.get("stack") or (pc.width + po.width > 12.2 and not s.get("side")):
                grp = VGroup(left, right).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
            else:
                grp = VGroup(left, right).arrange(RIGHT, buff=0.5, aligned_edge=UP)
            ol.next_to(po, UP, buff=0.12).align_to(po, LEFT); grp.add(ol)
        self.place(grp, 12.6, s.get("maxh", 4.6), y=s.get("y", -0.3), cap=s.get("cap", 1.25))
        self.play(FadeIn(pc), FadeIn(code), run_time=0.6)
        if has_out: self.play(FadeIn(po), FadeIn(ol), run_time=0.4)
        band = None; note = None; shown = 0
        for i, st in enumerate(s.get("steps", [])):
            if st is None or i >= len(self.cue): continue
            self.until(max(0.0, self.cue[i] - 0.1)); an = []
            if "hl" in st:
                rs = [crow[j] for j in st["hl"] if len(crow[j])]
                if band is not None: an.append(FadeOut(band)); band = None
                if rs:
                    top = max(r.get_top()[1] for r in rs); bot = min(r.get_bottom()[1] for r in rs)
                    nb = Rectangle(width=pc.width - 0.12, height=top - bot + 0.02, stroke_width=0, fill_color=ON, fill_opacity=0.16).move_to([pc.get_x(), (top + bot) / 2, 0])
                    band = nb; an.append(FadeIn(nb))
            if has_out and st.get("out", shown) > shown:
                an += [FadeIn(orow[j], shift=RIGHT * 0.1) for j in range(shown, min(st["out"], len(orow))) if len(orow[j])]; shown = st["out"]
            if "note" in st:
                if note is not None: an.append(FadeOut(note))
                note = fitw(txt(st["note"], 0.5, ON), 12.4).move_to([0, -3.35, 0]); an.append(FadeIn(note))
            if an: self.play(*an, run_time=0.45)
        if has_out and not s.get("steps"):
            self.until(self.cue[min(1, len(self.cue) - 1)]); self.play(*[FadeIn(r) for r in orow if len(r)], run_time=0.5)
    def k_big(self, s):
        if s.get("head"): self.head(s)
        t = para(s["text"], s.get("sc", 0.9), ON, s.get("wrap", 46), weight=BOLD)
        for l in t: l.set_x(0)
        fitw(t, 12.4)
        items = [t]
        if s.get("sub"):
            sub = para(s["sub"], 0.55, INK, 60)
            for l in sub: l.set_x(0)
            VGroup(t, sub).arrange(DOWN, buff=0.7); items.append(sub)
        VGroup(*items).move_to([0, -0.3, 0])
        self.play(FadeIn(t, scale=0.9), run_time=0.7)
        if len(items) > 1:
            self.until(self.cue[min(s.get("sub_at", 1), len(self.cue) - 1)]); self.play(FadeIn(items[1], shift=UP * 0.2), run_time=0.5)
    def k_practice(self, s):
        tr = txt("Your turn", 0.85, ACC, weight=BOLD).to_corner(UL, buff=0.55)
        q = para(s["q"], 0.6, INK, 54); fitw(q, 12.4); q.move_to([0, 1.0, 0])
        lowq = bool(s.get("qcode"))
        if lowq:
            MONO = "DejaVu Sans Mono"; sc = s.get("csc", 0.5); lh = 0.80 * sc
            cw = Text("M" * 20, font=MONO).scale(sc).width / 20; rows = VGroup()
            for i, l in enumerate(s["qcode"]):
                m = Text("(|gj " + l, font=MONO, color=INK).scale(sc)
                for g in m[:4]: g.set_opacity(0)
                m.move_to([0, -i * lh, 0]); m.align_to([0, 0, 0], LEFT); rows.add(m)
            pc = RoundedRectangle(corner_radius=0.15, width=max(len(l) for l in s["qcode"]) * cw + 0.9, height=len(s["qcode"]) * lh + 0.6, stroke_color=ACC, stroke_width=2.5, fill_color="#0a1020", fill_opacity=1)
            rows.move_to(pc).align_to(pc, LEFT).shift(RIGHT * (0.35 - 5 * cw)); rows.align_to(pc, UP).shift(DOWN * 0.3)
            q = VGroup(q, VGroup(pc, rows)).arrange(DOWN, buff=0.3)
            if q.height > 3.5: q.scale_to_fit_height(3.5)
            q.move_to([0, 2.55 - q.height / 2, 0])
        self.play(FadeIn(tr), FadeIn(q), run_time=0.8)
        ai = s.get("a_at", len(self.cue) - 2 if len(self.cue) > 2 else len(self.cue) - 1)
        ta = self.cue[ai]
        pause = txt("⏸  Pause and try it", 0.55, MUTED).move_to([0, -1.6 if lowq else -0.9, 0])
        self.until(max(1.0, ta - 2.2)); self.play(FadeIn(pause), run_time=0.4)
        self.until(ta - 0.3)
        a = para(s["a"], 0.6, HL, 54); fitw(a, 12.4); a.move_to([0, -2.35 if lowq else -1.6, 0])
        self.play(FadeOut(pause), FadeIn(a, shift=UP * 0.2), run_time=0.6)
    def k_outro(self, s):
        top = txt("Thanks for watching!", 0.75, ON, weight=BOLD).move_to(UP * 2.75)
        vs = RoundedRectangle(width=4.65, height=2.62, corner_radius=0.12, stroke_color=MUTED, stroke_width=3).move_to([-2.3, -0.25, 0])
        vl = txt("Watch next", 0.5, INK, weight=BOLD).next_to(vs, UP, buff=0.25)
        nx = fitw(txt(s["next"], 0.42, MUTED), 5.2).next_to(vs, DOWN, buff=0.25)
        cs = Circle(radius=1.11, stroke_color="#e02424", stroke_width=5).move_to([4.3, -0.25, 0])
        sl = txt("SUBSCRIBE", 0.5, "#ff4d4d", weight=BOLD).next_to(cs, UP, buff=0.25)
        bl = txt("Sigma AI Academy", 0.42, MUTED).next_to(cs, DOWN, buff=0.25)
        self.play(FadeOut(self.logo), FadeIn(top), run_time=0.8)
        self.play(Create(vs), Create(cs), FadeIn(vl), FadeIn(sl), run_time=0.7)
        self.play(FadeIn(nx), FadeIn(bl), Indicate(cs, color="#ff4d4d", scale_factor=1.08), run_time=1.2)
