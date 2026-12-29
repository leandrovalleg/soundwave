# ORBIT plan (phaser, mod violet) in PULSE language: square grille with phase notches orbiting,
# CENTRE readout, INV key (FEEDBK sign), violet metal CENTRE knob, frosted BYPASS. mm. python3 orbit_plan.py
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 166, 144
DOT = dict(font="Doto", w=900)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="mknob" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#c4b4f7"/><stop offset=".6" stop-color="#7b5ce0"/><stop offset="1" stop-color="#3f2b8f"/></radialGradient>
<linearGradient id="frostV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6ddfc"/><stop offset="1" stop-color="#c4b3f3"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
a('<defs><linearGradient id="alu" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9d9d7"/><stop offset=".5" stop-color="#a9a9a7"/><stop offset="1" stop-color="#e2e2e0"/></linearGradient></defs>')
rr(-72, -58, 72, 64, 8.5, "url(#alu)", 'filter="url(#drop)"')
rr(-70, -56, 70, 62, 7, "#f3f3f1", 'stroke="#c9c9c7"')
# ---- square PULSE grille on the left: phase notches orbit around a dot ring ----
GX, GY, P = -28, 20, 2.6; N_ = 23
rr(GX - N_ * P / 2, GY - N_ * P / 2, GX + N_ * P / 2, GY + N_ * P / 2, 1.2, "#2a2b2e")
for c in range(N_):
    for r in range(N_):
        x = GX - N_ * P / 2 + P * (c + 0.5); y = GY - N_ * P / 2 + P * (r + 0.5)
        d = math.hypot(x - GX, y - GY); ang = math.atan2(y - GY, x - GX)
        col = "#111214"; f = ""
        for R0 in (11, 20):
            if abs(d - R0) < 0.95:
                col = "#fff"; f = 'filter="url(#glow)"'
                if R0 == 20 and any(abs((ang - (k * 2 * math.pi / 4 + 0.6) + math.pi) % (2 * math.pi) - math.pi) < 0.2 for k in range(4)): col = BRAND_RED
                if R0 == 11 and any(abs((ang - (k * 2 * math.pi / 2 - 0.4) + math.pi) % (2 * math.pi) - math.pi) < 0.3 for k in range(2)): col = BRAND_RED
        if d < 1.5: col = "#fff"; f = 'filter="url(#glow)"'
        circ(x, y, 0.92, col, f)
# ---- right column: name, readout, key, bypass ----
t("ORBIT", 10, 44, 6, "start", **DOT); t("PHASER  /  OR-1", 10, 38, 1.7, "start", "#555")
rr(10, 18, 62, 30, 1.4, "#120f0e"); t("1.0 KHZ", 36, 21.8, 4, fill="#fff", **DOT); t("CENTRE", 36, 13.5, 1.6, fill="#555")
rr(10, -6, 24, 6, 1.6, "#5a5b5e", 'filter="url(#sh)" stroke="#1a1a1a" stroke-width=".4"'); t("INV", 17, -10.5, 1.6, fill="#555")
BX, BY = 50, 0
circ(BX, BY, 7.6, "url(#frostV)", 'filter="url(#sh)"')
for k in range(6): a_ = 2 * math.pi * k / 6; circ(BX + math.cos(a_) * 3.6, BY + math.sin(a_) * 3.6, 0.38, "#fff", 'filter="url(#glow)"')
circ(BX, BY, 0.5, "#fff", 'filter="url(#glow)"')
t("BYPASS", BX, BY - 11, 1.7, fill="#555")
# ---- RATE: brushed aluminium thumbwheel through a slot in the right edge (PULSE VOL wheel) ----
a('<defs><linearGradient id="whl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d8d8b"/><stop offset=".45" stop-color="#f4f4f2"/><stop offset="1" stop-color="#9a9a98"/></linearGradient></defs>')
rr(63, -42, 71, -14, 1.6, "#1c1d1f")
rr(64.5, -41, 74, -15, 1.4, "url(#whl)", 'filter="url(#sh)"')
for k in range(17): line(64.8, -40 + k * 1.5, 73.8, -40 + k * 1.5, "#7d7d7b", 0.25)
t("RATE", 61, -45.5, 1.6, "end", "#555"); t("0.4 HZ", 61, -28.5, 1.6, "end", "#555")
# ---- knob row ----
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
for i, (l, c, v, n_) in enumerate((("DEPTH", "#cfcfcc", 0.6, N("0", "", "100")),
                                   ("CENTRE", "url(#mknob)", 0.45, N("100", "1K", "8K")), ("FEEDBK", "#0d0d0f", 0.71, N("-95", "0", "+95")),
                                   ("MIX", "#0d0d0f", 0.5, N("0", "", "100")))):
    knob(-42 + i * 26, -32, c, "#111" if c in ("#e3e3e0", "#cfcfcc") else "#fff", l, v, n_)
a("</svg>")
open("out/orbit_plan.svg", "w").write("\n".join(o))
