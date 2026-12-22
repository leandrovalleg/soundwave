# WALL plan: mastering brickwall limiter. Hero = a wall of dot meters (IN L/R, GR, OUT L/R) with the ceiling line.
# Same body/parts as the rest. python3 wall_plan.py -> out/wall_plan.svg
import math
SRCP = open("squeeze_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])                      # helpers: t, rr, circ, line, knob, key
ACC = FAMILIES["dynamics"][1]

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#b8501a"/><stop offset=".5" stop-color="#ff9a4a"/><stop offset="1" stop-color="#b8501a"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
rr(-100, -62, 100, 62, 9, "#d4d5d7"); rr(-98.7, -60.7, 98.7, 60.7, 7.7, "#e9e9e7")

# identity
t("WALL", -92, 50, 8.5, "start", font="Doto", w=900)
t("BRICKWALL LIMITER  /  WL-1", -92, 42.5, 2.2, "start", "#444")
rr(-92, 39.2, -62, 40.1, 0.3, ACC); circ(-55, 51.5, 0.9, BRAND_RED)

# ---- the wall: 5 dot-meter columns in one smoked window ----
X0, X1, Y0, Y1 = -92, 22, -52, 33
rr(X0 - 0.6, Y0 - 0.6, X1 + 0.6, Y1 + 0.6, 1.6, "#0a0a0a"); rr(X0, Y0, X1, Y1, 1.4, "#120f0e")
ROWS, P = 26, 2.9
ry = lambda r: Y0 + 7 + r * P                            # row 0 = -48 dB ... row 25 = 0 dB
scale = {25: "0", 24: "1", 23: "2", 22: "3", 20: "6", 17: "9", 14: "12", 9: "18", 4: "24", 0: "48"}
for r, s in scale.items(): t(s, X0 + 5, ry(r), 2.1, fill="#8f8984", font="Doto", w=900)
cols = [("IN", -1, 22), ("", -1, 21), ("GR", 0, 6), ("OUT", 1, 24), ("", 1, 24)]
CX = [-72, -64, -45, -26, -18]
for (lbl, kind, lvl), cx in zip(cols, CX):
    for r in range(ROWS):
        if kind == 0:                                     # GR falls from the top, in red
            on = r >= ROWS - lvl; col = BRAND_RED if on else "#2b2523"
        else:
            on = r < lvl; col = (BRAND_RED if r >= 23 else "#f2ede8") if on else "#2b2523"
        for dx in (-2, 0, 2):
            rr(cx + dx - 0.75, ry(r) - 0.75, cx + dx + 0.75, ry(r) + 0.75, 0.15, col, 'filter="url(#glow)"' if on else "")
    if lbl: t(lbl, cx + (4 if kind else 0), Y0 + 2.8, 2.0, fill="#8f8984", font="Doto", w=900)
t("L  R", -68, Y0 + 2.8 - 0.01, 0.01, fill="#0000")
# ceiling line across OUT (dotted red at -0.3 dB)
for x in range(-30, -12, 2): circ(x, ry(24.7) + 1.6, 0.35, BRAND_RED)
t("CEIL", -9, ry(24.7) + 1.6, 1.8, "start", BRAND_RED, "Doto", 900)
t("GR", 4, ry(18), 2.0, fill="#8f8984", font="Doto", w=900)
t("2.4", 4, ry(15), 4.6, fill=BRAND_RED, font="Doto", w=900)
t("DB", 4, ry(12), 2.0, fill="#8f8984", font="Doto", w=900)

# ---- right column: ceiling display + knobs ----
rr(36 - 0.6, 33 - 0.6, 80 + 0.6, 47 + 0.6, 1.6, "#0a0a0a"); rr(36, 33, 80, 47, 1.4, "#120f0e")
t("-0.3", 58, 40, 7.2, fill=BRAND_RED, font="Doto", w=900)
t("CEILING  DB", 58, 29.5, 2.0, fill="#666")
knob(46, 4, "#e3e3e0", "#111", "CEILING", 0.97)
knob(72, 4, "#0d0d0f", "#fff", "RELEASE", 0.35)
# ---- input gain: drive the wall. Big orange knob, numbered ----
knob(58, -32, ACC, "#fff", "INPUT GAIN", 0.25, ["0", "", "", "6", "", "12", "", "", "18", "", "24"])
a("</svg>")
open("out/wall_plan.svg", "w").write("\n".join(o))
