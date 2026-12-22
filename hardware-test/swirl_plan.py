# SWIRL plan (proposal v4-3 "capstan"): tape chorus made physical. A frosted violet tape loop with white dots
# runs around a violet anodized metal capstan (= RATE, turn it; it wobbles the tape) and a white pinch roller.
# Rate readout, frosted BYPASS button with a white dot swirl icon. mm. python3 swirl_plan.py
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 170, 160
ACC = "#7b5ce0"; DOT = dict(font="Doto", w=900)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="mknob" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#c4b4f7"/><stop offset=".6" stop-color="#7b5ce0"/><stop offset="1" stop-color="#3f2b8f"/></radialGradient>
<radialGradient id="roll" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfcfcc"/></radialGradient>
<linearGradient id="frostV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6ddfc"/><stop offset="1" stop-color="#c4b3f3"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
rr(-70, -70, 70, 64, 7, "#f3f3f1", 'filter="url(#drop)" stroke="#d6d6d4"')
for sx, sy in ((-66, 60), (66, 60), (-66, -66), (66, -66)): screw(sx, sy)
t("SWIRL", -62, 54, 6, "start", **DOT); t("TAPE CHORUS  /  FX-6", -62, 48.5, 1.8, "start", "#555")
# ---- tape loop ----
CX, CY, L, R0 = 0, 20, 70, 20
def loop_pt(p, r):
    per = 2 * L + 2 * math.pi * r; s = p * per
    if s < L: return CX - L / 2 + s, CY + r
    s -= L
    if s < math.pi * r: a_ = s / r; return CX + L / 2 + math.sin(a_) * r, CY + math.cos(a_) * r
    s -= math.pi * r
    if s < L: return CX + L / 2 - s, CY - r
    s -= L; a_ = s / r; return CX - L / 2 - math.sin(a_) * r, CY - math.cos(a_) * r
rr(CX - L / 2 - R0 - 3.5, CY - R0 - 3.5, CX + L / 2 + R0 + 3.5, CY + R0 + 3.5, R0 + 3.5, "url(#frostV)", 'filter="url(#sh)"')
rr(CX - L / 2 - R0 + 3.5, CY - R0 + 3.5, CX + L / 2 + R0 - 3.5, CY + R0 - 3.5, R0 - 3.5, "#f3f3f1")
for k in range(64):
    x, y = loop_pt(k / 64, R0); circ(x, y, 0.55, "#fff", 'filter="url(#glow)"')
# capstan (RATE) and pinch roller pressing the tape
circ(-35, CY, 16.5, "#2a2b2e"); circ(-35, CY, 15.5, "url(#mknob)", 'filter="url(#sh)"')
for k in range(24):
    a_ = 2 * math.pi * k / 24; line(-35 + math.cos(a_) * 13.5, CY + math.sin(a_) * 13.5, -35 + math.cos(a_) * 15.5, CY + math.sin(a_) * 15.5, "#3f2b8f", 0.6)
circ(-35, CY, 3, "#d9d9d6"); line(-35, CY + 4.5, -35, CY + 12, "#fff", 2.4)
t("RATE", 0, CY - 1, 2.1); t("TAPE", 0, CY + 3, 1.6, fill="#888")
circ(35, CY, 16.5, "url(#roll)", 'filter="url(#sh)"'); circ(35, CY, 4, "#bdbdb9"); circ(35, CY, 1.3, "#888")
# ---- controls ----
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
for i, (l, c, v, n_) in enumerate((("DEPTH", "#e3e3e0", 0.5, N("0", "", "100")), ("DELAY", "#e3e3e0", 0.3, N("5", "", "30")), ("FEEDBK", "#0d0d0f", 0.2, N("0", "", "90")))):
    knob(-42 + i * 42, -18, c, "#111" if c == "#e3e3e0" else "#fff", l, v, n_)
knob(-42, -49, "#0d0d0f", "#fff", "MIX", 0.5, N("0", "", "100"))
rr(-24, -53.5, 22, -44.5, 1.4, "#120f0e"); t("RATE 0.8 HZ", -1, -50.1, 2.4, fill=BRAND_RED, **DOT)
BX, BY = 44, -49
circ(BX, BY, 7.6, "url(#frostV)", 'filter="url(#sh)"')
for k in range(11): a_ = k * 0.62; r_ = 0.8 + k * 0.33; circ(BX + math.cos(a_) * r_, BY + math.sin(a_) * r_, 0.38, "#fff", 'filter="url(#glow)"')
t("BYPASS", BX, BY - 10, 1.7, fill="#555")
a("</svg>")
open("out/swirl_plan.svg", "w").write("\n".join(o))
