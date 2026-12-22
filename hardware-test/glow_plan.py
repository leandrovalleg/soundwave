# GLOW plan (proposal 2 "furnace"): square cube, round frosted pink porthole where dot heat rings grow with DRIVE
# (inner rings red-hot, outer ones cool pink; JUCE lights rings by drive). Pink anodized metal DRIVE knob.
# Frosted BYPASS button with a backlit dot flame icon. mm. python3 glow_plan.py
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 180, 160
ACC = "#e2407e"; DOT = dict(font="Doto", w=900)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="mknob" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#f7a3c2"/><stop offset=".6" stop-color="#e2407e"/><stop offset="1" stop-color="#8a1c45"/></radialGradient>
<radialGradient id="port" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#ffd6e2"/><stop offset="1" stop-color="#f4bccd"/></radialGradient>
<linearGradient id="frostP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe6ee"/><stop offset="1" stop-color="#f3c6d4"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
rr(-66, -70, 66, 66, 7, "#f3f3f1", 'filter="url(#drop)" stroke="#d6d6d4"')
for sx, sy in ((-62, 62), (62, 62), (-62, -66), (62, -66)): screw(sx, sy)
# ---- porthole ----
PX, PY = -24, 22
circ(PX, PY, 33, "#d9d9d6"); circ(PX, PY, 31, "url(#port)")
for ring in range(5):
    n = 8 + ring * 7; rr_ = 5 + ring * 5.6
    for k in range(n):
        t_ = 2 * math.pi * (k + ring * 0.5) / n; hot = ring < 3
        circ(PX + math.cos(t_) * rr_, PY + math.sin(t_) * rr_, 0.75, BRAND_RED if hot else "#eaa4b9", 'filter="url(#glow)"' if hot else "")
circ(PX, PY, 1.2, BRAND_RED, 'filter="url(#glow)"')
t("HEAT", PX, PY - 37, 1.8, fill="#555")
# ---- name + right column ----
t("GLOW", 22, 54, 6, "start", **DOT); t("TUBE DRIVE  /  FX-2", 22, 48.5, 1.8, "start", "#555")
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
knob(42, 26, "url(#mknob)", "#fff", "DRIVE", 0.6, N("0", "", "10"))
knob(42, -6, "#e3e3e0", "#111", "WARMTH", 0.4, N("0", "", "10"))
# ---- bottom row ----
for i, (l, c, v, n_) in enumerate((("TONE", "#e3e3e0", 0.5, N("DARK", "", "BRIGHT")), ("MIX", "#0d0d0f", 1.0, N("0", "", "100")), ("OUTPUT", "#0d0d0f", 0.5, N("-12", "0", "+12")))):
    knob(-48 + i * 30, -42, c, "#111" if c == "#e3e3e0" else "#fff", l, v, n_)
BX, BY = 46, -42
circ(BX, BY, 7.6, "url(#frostP)", 'filter="url(#sh)"')
for x_, y_ in [(BX + dx * 1.1, BY - 2.6 + dy * 1.1) for dx, dy in ((0, 5), (-1, 4), (1, 4), (-1.5, 3), (0, 3), (1.5, 3), (-2, 2), (2, 2), (-2, 1), (0, 1.5), (2, 1), (-1, 0), (1, 0))]:
    circ(x_, y_, 0.38, BRAND_RED, 'filter="url(#glow)"')
t("BYPASS", BX, BY - 10, 1.7, fill="#555")
a("</svg>")
open("out/glow_plan.svg", "w").write("\n".join(o))
