# JET plan (proposal 3 "bobina"): flanger as the original tape trick. Violet anodized reel = DELAY (turn it /
# drag it like a thumb on the flange), frosted windows show the white dot tape pack; L/R dot scopes (WIDTH).
# Frosted BYPASS. mm. python3 jet_plan.py
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 176, 150
DOT = dict(font="Doto", w=900)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="mknob" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#c4b4f7"/><stop offset=".6" stop-color="#7b5ce0"/><stop offset="1" stop-color="#3f2b8f"/></radialGradient>
<linearGradient id="frostV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6ddfc"/><stop offset="1" stop-color="#c4b3f3"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
rr(-74, -60, 74, 66, 7, "#f3f3f1", 'filter="url(#drop)" stroke="#d6d6d4"')
for sx, sy in ((-70, 62), (70, 62), (-70, -56), (70, -56)): screw(sx, sy)
t("JET", -64, 54, 5.2, "start", **DOT); t("FLANGER  /  JT-1", -64, 49, 1.7, "start", "#555")
BX, BY = 57, 54
circ(BX, BY, 7.6, "url(#frostV)", 'filter="url(#sh)"')
for k in range(8): a_ = 2 * math.pi * k / 8; circ(BX + math.cos(a_) * 3.4, BY + math.sin(a_) * 3.4, 0.38, "#fff", 'filter="url(#glow)"')
t("BYPASS", BX - 11, BY - 0.6, 1.7, "end", "#555")
# ---- reel (DELAY) ----
RX, RY, RR = -30, 18, 26; K = RR / 30
circ(RX, RY, RR + 1, "#2a2b2e"); circ(RX, RY, RR, "url(#mknob)", 'filter="url(#sh)"')
for k in range(3):
    t0 = math.radians(90 + k * 120); p = []
    for j in range(13):
        tt = t0 - 0.62 + 1.24 * j / 12; p.append((RX + math.cos(tt) * 25 * K, RY + math.sin(tt) * 25 * K))
    for j in range(13):
        tt = t0 + 0.62 - 1.24 * j / 12; p.append((RX + math.cos(tt) * 11 * K, RY + math.sin(tt) * 11 * K))
    a('<path d="M' + " L".join(f"{(x + W/2)*S:.1f},{(H/2 - y)*S:.1f}" for x, y in p) + 'Z" fill="url(#frostV)"/>')
    for rr_ in (14 * K, 17 * K, 20 * K, 23 * K):
        for j in range(5):
            tt = t0 - 0.4 + 0.8 * j / 4; circ(RX + math.cos(tt) * rr_, RY + math.sin(tt) * rr_, 0.5, "#fff", 'filter="url(#glow)"')
circ(RX, RY, 7, "#e3e3e0", 'filter="url(#sh)"'); circ(RX, RY, 2, "#888")
line(RX, RY + RR - 1, RX, RY + RR - 6, "#fff", 1.4)
for k in range(11):
    tt = math.radians(-135 + 27 * k); line(RX + math.sin(tt) * (RR + 2.5), RY + math.cos(tt) * (RR + 2.5), RX + math.sin(tt) * (RR + 4), RY + math.cos(tt) * (RR + 4), "#111", 0.4)
t("0.5", RX - 24, RY - 24, 1.9); t("10 MS", RX + 25, RY - 24, 1.9); t("DELAY", RX, RY - RR - 5, 2.1)
# ---- L/R scopes (WIDTH = phase between them) ----
for s, sy, ph in (("L", 30, 0), ("R", 7, 1.57)):
    rr(14, sy - 9, 66, sy + 9, 1.4, "#120f0e")
    for c in range(24):
        for r in range(8):
            x = 16.5 + c * 2.05; y = sy - 7.2 + r * 2.05
            on = r == round(3.5 + math.sin(c / 23 * 2 * math.pi + ph) * 3.5)
            circ(x, y, 0.55 if on else 0.42, "#fff" if on else "#2b2523", 'filter="url(#glow)"' if on else "")
    t(s, 11.5, sy - 0.8, 2.0)
# ---- knob row ----
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
for i, (l, c, v, n_) in enumerate((("RATE", "#e3e3e0", 0.05, N("0.02", "", "5")), ("DEPTH", "#e3e3e0", 0.7, N("0", "", "100")),
                                   ("FEEDBK", "#0d0d0f", 0.82, N("-95", "0", "+95")), ("WIDTH", "#0d0d0f", 0.5, N("0", "", "180")), ("MIX", "#0d0d0f", 0.5, N("0", "", "100")))):
    knob(-56 + i * 28, -32, c, "#111" if c == "#e3e3e0" else "#fff", l, v, n_)
a("</svg>")
open("out/jet_plan.svg", "w").write("\n".join(o))
