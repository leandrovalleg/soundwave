# SWAY plan v2 (user ref: a rhythmic auto-panner's 3-pod layout, in our aesthetic): pod 1 DEPTH + SHAPE keys +
# L/C/R dot position bar, pod 2 RATE + MODE keys, pod 3 violet metal SYNC selector + readout + frosted BYPASS. mm.
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 216, 84
DOT = dict(font="Doto", w=900)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="mknob" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#c4b4f7"/><stop offset=".6" stop-color="#7b5ce0"/><stop offset="1" stop-color="#3f2b8f"/></radialGradient>
<linearGradient id="frostV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6ddfc"/><stop offset="1" stop-color="#c4b3f3"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
a('<defs><linearGradient id="alu" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9d9d7"/><stop offset=".5" stop-color="#a9a9a7"/><stop offset="1" stop-color="#e2e2e0"/></linearGradient></defs>')
rr(-104, -40, 104, 34, 8.5, "url(#alu)", 'filter="url(#drop)"')
rr(-102, -38, 102, 32, 7, "#f3f3f1", 'stroke="#c9c9c7"')
for sx, sy in ((-97, 27), (97, 27), (-97, -33), (97, -33)): screw(sx, sy)
t("SWAY", -88, 22, 5, "start", **DOT); t("AUTO-PAN  /  TREMOLO  /  SY-1", -60, 21.4, 1.7, "start", "#555")
def pod(x0, y0, x1, y1): rr(x0, y0, x1, y1, 9, "#e9e9e7", 'stroke="#d2d2d0" stroke-width=".5"')
def key(x, y, lbl, on, icon=None):
    rr(x - 5.5, y - 4.5, x + 5.5, y + 4.5, 1.6, "#d71921" if on else "#5a5b5e", 'filter="url(#sh)" stroke="#1a1a1a" stroke-width=".4"')
    for k in range(7):
        u = k / 6; xx = x - 3.4 + u * 6.8
        if icon == "sin": circ(xx, y + math.sin(u * 2 * math.pi) * 2, 0.36, "#fff", 'filter="url(#glow)"')
        elif icon == "tri": circ(xx, y + (4 * u - 1 if u < 0.5 else 3 - 4 * u) * 2, 0.36, "#fff", 'filter="url(#glow)"')
        elif icon == "sq": circ(xx, y + (2 if u < 0.5 else -2), 0.36, "#fff", 'filter="url(#glow)"')
        elif icon == "pan": circ(xx, y, 0.6 if k in (0, 6) else 0.36, "#fff", 'filter="url(#glow)"')
        elif icon == "trem":
            for j in range(1 + (k % 2) * 2): circ(xx, y - 1.5 + j * 1.5, 0.36, "#fff", 'filter="url(#glow)"')
    t(lbl, x, y - 8.5, 1.5, fill="#555")
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
# ---- pod 1: movement — DEPTH + SHAPE keys + L/C/R dot bar (PanMan's position meter) ----
pod(-94, -32, 6, 16)
knob(-78, 2, "#0d0d0f", "#fff", "DEPTH", 0.8, N("0", "", "100"))
for i, (ic, lbl) in enumerate((("sin", "SINE"), ("tri", "TRI"), ("sq", "SQUARE"))): key(-46 + i * 15, 4, lbl, i == 0, ic)
t("SHAPE", -31, 11.5, 1.5, fill="#555")
rr(-88, -26, 0, -18, 1.2, "#2a2b2e")
for c in range(33):
    x = -86.3 + c * 2.66; d = abs(c - 22)
    circ(x, -22, 0.95, BRAND_RED if d == 0 else ("#7a1210" if d == 1 else "#111214"), 'filter="url(#glow)"' if d == 0 else "")
t("L", -86, -29.5, 1.6, fill="#555"); t("C", -44, -29.5, 1.6, fill="#555"); t("R", -2, -29.5, 1.6, fill="#555")
# ---- pod 2: time — RATE + MODE keys ----
pod(10, -32, 52, 16)
knob(31, 4, "#e3e3e0", "#111", "RATE", 0.1, N("0.05", "", "20"))
for i, (lbl, ic) in enumerate((("PAN", "pan"), ("TREM", "trem"))): key(23.5 + i * 15, -20, lbl, i == 0, ic)
# ---- pod 3: SYNC selector (violet metal) + readout + BYPASS ----
pod(56, -32, 96, 16)
SX, SY = 68, 2
for k, lbl in enumerate(("FREE", "1/1", "1/2", "1/4", "1/8", "1/16")):
    tt = math.radians(-125 + k * 50)
    line(SX + math.sin(tt) * 7.4, SY + math.cos(tt) * 7.4, SX + math.sin(tt) * 9, SY + math.cos(tt) * 9, "#111", 0.4)
    t(lbl, SX + math.sin(tt) * 12, SY + math.cos(tt) * 12 - 0.7, 1.5, fill="#111" if k == 3 else "#888")
circ(SX, SY, 6.2, "url(#mknob)", 'filter="url(#sh)"')
tt = math.radians(25); line(SX + math.sin(tt) * 1.5, SY + math.cos(tt) * 1.5, SX + math.sin(tt) * 5, SY + math.cos(tt) * 5, "#fff", 0.9)
t("SYNC", SX, SY - 11, 2.0)
rr(60, -26, 76, -19, 1.2, "#120f0e"); t("1/4", 68, -23.6, 3, fill="#fff", **DOT)
BX, BY = 87, -12
circ(BX, BY, 7, "url(#frostV)", 'filter="url(#sh)"')
for k in range(7): u = k / 6; circ(BX - 3.4 + u * 6.8, BY + math.sin(u * 2 * math.pi) * 2, 0.36, "#fff", 'filter="url(#glow)"')
t("BYPASS", BX, BY - 10.5, 1.6, fill="#555")
a("</svg>")
open("out/sway_plan.svg", "w").write("\n".join(o))
