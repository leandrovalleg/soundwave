# SPACE plan (proposal 1 "dome", user edit: dome to the right, name to the left): a frosted teal hemisphere
# rises from the cube; dot rings inside spread with SIZE (inner red = early energy, outer cool = tail).
# Teal anodized metal SIZE knob. Decay readout. Frosted BYPASS button, dot ripple icon. mm. python3 space_plan.py
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 170, 170
ACC = "#14a5b4"; DOT = dict(font="Doto", w=900)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="mknob" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#8fdde5"/><stop offset=".6" stop-color="#14a5b4"/><stop offset="1" stop-color="#0a5960"/></radialGradient>
<radialGradient id="dome" cx=".38" cy=".32" r=".75"><stop offset="0" stop-color="#f4fcfd"/><stop offset=".7" stop-color="#d3eef1"/><stop offset="1" stop-color="#a9d9de"/></radialGradient>
<linearGradient id="frostT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6f7f9"/><stop offset="1" stop-color="#bfe3e7"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
rr(-64, -78, 64, 66, 7, "#f3f3f1", 'filter="url(#drop)" stroke="#d6d6d4"')
for sx, sy in ((-60, 62), (60, 62), (-60, -74), (60, -74)): screw(sx, sy)
# ---- name left, dome right ----
t("SPACE", -56, 52, 6, "start", **DOT); t("REVERB  /  SP-1", -56, 46.5, 1.8, "start", "#555")
DX, DY = 24, 22
circ(DX, DY, 34, "url(#dome)", 'filter="url(#sh)"')
for ring in range(5):
    n = 10 + ring * 6; rr_ = 5 + ring * 6
    for k in range(n):
        t_ = 2 * math.pi * k / n; hot = ring < 3
        circ(DX + math.cos(t_) * rr_, DY + math.sin(t_) * rr_, 0.7, BRAND_RED if hot else "#7fbfc6", 'filter="url(#glow)"' if hot else "")
circ(DX, DY, 1.1, BRAND_RED, 'filter="url(#glow)"')
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
knob(-38, 14, "url(#mknob)", "#fff", "SIZE", 0.55, N("0", "", "100"))
# ---- rows ----
for i, (l, c, v, n_) in enumerate((("DAMP", "#e3e3e0", 0.4, N("0", "", "100")), ("WIDTH", "#e3e3e0", 0.8, N("0", "", "100")),
                                   ("PRE", "#0d0d0f", 0.2, N("0", "", "200")), ("LOW CUT", "#0d0d0f", 0.3, N("20", "", "1K")))):
    knob(-45 + i * 30, -26, c, "#111" if c == "#e3e3e0" else "#fff", l, v, n_)
knob(-45, -60, "#0d0d0f", "#fff", "MIX", 0.35, N("0", "", "100"))
rr(-28, -64, 28, -55, 1.4, "#120f0e"); t("DECAY 3.2 S", 0, -60.6, 2.6, fill=BRAND_RED, **DOT)
BX, BY = 45, -60
circ(BX, BY, 7.6, "url(#frostT)", 'filter="url(#sh)"')
for k, rr_ in enumerate((1.2, 2.6, 4.0)):
    for j in range(3 + k * 2):
        t_ = math.pi * (0.2 + 0.6 * j / (2 + k * 2)); circ(BX + math.cos(t_) * rr_, BY - 2 + math.sin(t_) * rr_, 0.38, BRAND_RED, 'filter="url(#glow)"')
t("BYPASS", BX, BY - 10, 1.7, fill="#555")
a("</svg>")
open("out/space_plan.svg", "w").write("\n".join(o))
