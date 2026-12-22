# GATE plan v3: tall narrow aluminium strip (mixer-channel logic): coloured I/O tabs on the top edge, name plate,
# a knob column, and a long THRESHOLD fader with a yellow metal cap running beside a tall dot level meter, so the
# cap sits exactly on the threshold line. Big OPEN lamp. mm. python3 gate_plan.py
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 180, 206
DOT = dict(font="Doto", w=900)
ALU, ALU_D = "#c9cbce", "#b4b7ba"

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="alu" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#bfc2c5"/><stop offset=".5" stop-color="#d3d5d7"/><stop offset="1" stop-color="#bcbfc2"/></linearGradient>
<linearGradient id="cap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe08a"/><stop offset=".5" stop-color="#f2c22e"/><stop offset="1" stop-color="#9c760a"/></linearGradient>
<radialGradient id="jo" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#ece6dc"/><stop offset="1" stop-color="#8a847c"/></radialGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')

# top-edge I/O tabs (behind the body)
for x, w, col, s in ((-24, 14, "#f2c22e", "IN"), (-7, 14, "#dcdcda", "OUT"), (14, 10, "#dcdcda", "SC")):
    rr(x, 92, x + w, 99, 1.2, col, 'stroke="#0002"'); t(s, x + w / 2, 96.6, 1.7, fill="#222")
# body
rr(-36, -95, 36, 95, 5, "url(#alu)", 'filter="url(#drop)" stroke="#9fa2a5"')
# name plate
rr(-31, 58, 31, 89, 2.4, "#ecebe8", 'stroke="#0002" filter="url(#sh)"')
for sx, sy in ((-28, 86), (28, 86), (-28, 61), (28, 61)): screw(sx, sy)
t("GATE", -25, 78, 8.5, "start", **DOT)
t("NOISE GATE  /  GT-1", -25, 69.5, 1.9, "start", "#555")
t("1 CH  ·  -80 .. 0 DB", -25, 64.5, 1.7, "start", "#888")

# ---- right column: readout, tall dot meter, threshold fader ----
rr(5.4, 41.4, 31.6, 52.6, 1.4, "#0a0a0a"); rr(6, 42, 31, 52, 1.2, "#120f0e")
t("-40", 18.5, 47, 4.6, fill=BRAND_RED, **DOT)
MY0, MY1 = -84, 34                                         # meter span; also the fader travel
rr(16, MY0 - 3, 31, MY1 + 3, 2, "#120f0e")
THR = MY0 + (MY1 - MY0) * 0.5                              # -40 dB
LVL = MY0 + (MY1 - MY0) * 0.74                             # input level
n = 22
for r in range(n):
    y = MY0 + r * (MY1 - MY0) / (n - 1)
    for c in range(2):
        x = 20.5 + c * 6; on = y <= LVL
        col = ("#f2ede8" if y > THR else "#6b625d") if on else "#2b2523"
        rr(x - 1.3, y - 1.3, x + 1.3, y + 1.3, 0.3, col, 'filter="url(#glow)"' if on and y > THR else "")
for k in range(4): rr(16 + k * 4, THR - 0.35, 17.6 + k * 4, THR + 0.35, 0.1, BRAND_RED)
rr(7.8, MY0, 10.2, MY1, 1.2, "#1a1817")                    # slot
rr(3, THR - 4.5, 15, THR + 4.5, 1.4, "url(#cap)", 'filter="url(#sh)"')     # yellow anodized metal cap
for k in (-1.8, 0, 1.8): line(5, THR + k, 13, THR + k, "#8a6a08", 0.8)
t("THRESHOLD", 18.5, MY0 - 6.5, 1.9)
for y, s in ((MY1, "0"), (MY0, "-80")): t(s, 33.6, y, 1.6, "start", "#333")

# ---- left column: knobs + big OPEN lamp ----
knob(-19, 30, "#e3e3e0", "#111", "RATIO", 0.35, ["1", "", "", "", "", "10", "", "", "", "", "50"])
knob(-19, 2, "#55565a", "#fff", "ATTACK", 0.2, ["0.1", "", "", "", "", "5", "", "", "", "", "50"])
knob(-19, -26, "#0d0d0f", "#fff", "RELEASE", 0.4, ["5", "", "", "", "", "150", "", "", "", "", "1K"])
circ(-19, -62, 8.6, "#a9acaf", 'filter="url(#sh)"'); circ(-19, -62, 7.2, "url(#jo)", 'filter="url(#glow)"')
t("OPEN", -19, -62, 2.0, fill="#6a645c", **DOT)
for k, s in enumerate(("SHUT", "REL", "OPEN")):            # three small status dots under the lamp
    x = -27 + k * 8; circ(x, -77, 1.1, BRAND_RED if s == "SHUT" else ("#f2ede8" if s == "OPEN" else "#3a3633"))
    t(s, x, -80.6, 1.5, fill="#333")
for sx, sy in ((-32, -91), (32, -91)): screw(sx, sy)
a("</svg>")
open("out/gate_plan.svg", "w").write("\n".join(o))
