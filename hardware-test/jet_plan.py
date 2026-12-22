# JET plan v2 (PULSE language: grille + readout + knob row); was proposal 3 "bobina": flanger as the original tape trick. Violet anodized reel = DELAY (turn it /
# drag it like a thumb on the flange), frosted windows show the white dot tape pack; L/R dot scopes (WIDTH).
# Frosted BYPASS. mm. python3 jet_plan.py
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 184, 110
DOT = dict(font="Doto", w=900)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="mknob" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#c4b4f7"/><stop offset=".6" stop-color="#7b5ce0"/><stop offset="1" stop-color="#3f2b8f"/></radialGradient>
<linearGradient id="frostV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6ddfc"/><stop offset="1" stop-color="#c4b3f3"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
a('<defs><linearGradient id="alu" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9d9d7"/><stop offset=".5" stop-color="#a9a9a7"/><stop offset="1" stop-color="#e2e2e0"/></linearGradient></defs>')
rr(-82, -48, 82, 48, 8.5, "url(#alu)", 'filter="url(#drop)"')
rr(-80, -46, 80, 46, 7, "#f3f3f1", 'stroke="#c9c9c7"')
# ---- PULSE-style perforated graphite grille, LEDs behind the holes: L (white) and R (red) sweeps ----
rr(-72, 8, 72, 38, 1.2, "#2a2b2e")
for c in range(56):
    x = -69.6 + c * 2.52
    l = round(5 + math.sin(c / 55 * 2 * math.pi * 1.5) * 4.5); r_ = round(5 + math.sin(c / 55 * 2 * math.pi * 1.5 + 1.6) * 4.5)
    for r in range(11):
        y = 10.4 + r * 2.52
        if r == l: circ(x, y, 0.85, "#fff", 'filter="url(#glow)"')
        elif r == r_: circ(x, y, 0.85, BRAND_RED, 'filter="url(#glow)"')
        else: circ(x, y, 0.85, "#111214")
t("L", -74.5, 30, 1.6, fill="#555"); t("R", -74.5, 14, 1.6, fill=BRAND_RED)
# ---- name + readout (as PULSE) ----
t("JET", -72, -2, 6, "start", **DOT); t("FLANGER  /  STEREO  /  JT-1", -72, -8, 1.7, "start", "#555")
rr(4, -6, 36, 4, 1.4, "#120f0e"); t("2.0 MS", 20, -2.4, 3.4, fill="#fff", **DOT)
for kx, lbl, on in ((52, "INV", False), (68, "MONO", False)):
    rr(kx - 6, -6, kx + 6, 4, 1.6, "#d71921" if on else "#5a5b5e", 'filter="url(#sh)" stroke="#1a1a1a" stroke-width=".4"')
    t(lbl, kx, -10.5, 1.6, fill="#555")
t("DELAY", 20, -10.5, 1.6, fill="#555")
# ---- knob row ----
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
for i, (l, c, v, n_) in enumerate((("RATE", "#e3e3e0", 0.05, N("0.02", "", "5")), ("DEPTH", "#cfcfcc", 0.7, N("0", "", "100")),
                                   ("DELAY", "url(#mknob)", 0.16, N("0.5", "", "10")), ("FEEDBK", "#0d0d0f", 0.82, N("-95", "0", "+95")),
                                   ("WIDTH", "#0d0d0f", 0.5, N("0", "", "180")), ("MIX", "#0d0d0f", 0.5, N("0", "", "100")))):
    knob(-58 + i * 21, -26, c, "#111" if c in ("#e3e3e0", "#cfcfcc") else "#fff", l, v, n_)
# ---- BYPASS (frosted, like PLAY/STOP column) ----
BX, BY = 68, -26
circ(BX, BY, 7.6, "url(#frostV)", 'filter="url(#sh)"')
for k in range(8): a_ = 2 * math.pi * k / 8; circ(BX + math.cos(a_) * 3.4, BY + math.sin(a_) * 3.4, 0.38, "#fff", 'filter="url(#glow)"')
t("BYPASS", BX, BY - 11, 1.7, fill="#555")
a("</svg>")
open("out/jet_plan.svg", "w").write("\n".join(o))
