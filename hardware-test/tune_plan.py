# TUNE plan (pitch correction): the whole body in red anodized aluminium, controls in corporate white/black/graphite in PULSE language: dot-matrix pitch graph (white = input pitch,
# red = corrected, dim rows = scale notes), KEY as a one-octave piano of square keys, SCALE 8-detent selector,
# VOICE keys, red anodized metal SPEED knob, AMOUNT, MIX, frosted BYPASS. Real params from plugins/Tune.cpp. mm.
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 216, 128
DOT = dict(font="Doto", w=900)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="mknob" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ff9a8c"/><stop offset=".55" stop-color="#c8121b"/><stop offset="1" stop-color="#5e0609"/></radialGradient>
<linearGradient id="frostG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1efee"/><stop offset="1" stop-color="#d9d6d5"/></linearGradient>
<linearGradient id="alu" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9d9d7"/><stop offset=".5" stop-color="#a9a9a7"/><stop offset="1" stop-color="#e2e2e0"/></linearGradient>
<linearGradient id="rface" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2232b"/><stop offset=".5" stop-color="#c4121b"/><stop offset="1" stop-color="#d71921"/></linearGradient>
<linearGradient id="rframe" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff5a52"/><stop offset=".5" stop-color="#9a0b12"/><stop offset="1" stop-color="#e4333a"/></linearGradient>
<radialGradient id="chrome" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#c3c4c7"/><stop offset="1" stop-color="#7d7e82"/></radialGradient>
<linearGradient id="frostW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e2dfde"/></linearGradient>
<linearGradient id="ralu" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff6a5e"/><stop offset=".45" stop-color="#c8121b"/><stop offset=".7" stop-color="#e8443c"/><stop offset="1" stop-color="#8a0a10"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
rr(-104, -60, 104, 58, 8.5, "url(#rframe)", 'filter="url(#drop)"')
rr(-102, -58, 102, 56, 7, "url(#rface)", 'stroke="#8a0a10"')
for sx, sy in ((-97, 51), (97, 51), (-97, -53), (97, -53)): screw(sx, sy)
def pod(x0, y0, x1, y1): rr(x0, y0, x1, y1, 9, "#b3121a", 'stroke="#9a0d14" stroke-width=".5"')
def key(x, y, lbl, col, led=None, s=1.0):
    rr(x - 4.6 * s, y - 4.6 * s, x + 4.6 * s, y + 4.6 * s, 1.5, col, 'filter="url(#sh)" stroke="#1a1a1a" stroke-width=".4"')
    if led is not None: circ(x + 3.4, y + 6.4, 0.5, "#fff" if led else "#6a0a0e", 'filter="url(#glow)"' if led else "")
    if lbl: t(lbl, x, y - 7.6, 1.5, fill="#555")
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
# ---- header: name + KEY/SCALE readout ----
t("TUNE", -92, 43, 6, "start", **DOT); t("PITCH CORRECTION  /  TN-1", -92, 37.5, 1.7, "start", "#555")
rr(-92, 18, -52, 29, 1.4, "#120f0e"); t("C MAJOR", -72, 21.6, 3.6, fill="#fff", **DOT); t("KEY  /  SCALE", -72, 14, 1.6, fill="#555")
# ---- pitch graph grille: columns = time, rows = pitch ----
GX0, GY0, P, C, R = -44.2, 16, 2.6, 52, 14
rr(GX0, GY0, GX0 + C * P, GY0 + R * P, 1.2, "#2a2b2e")
scale_rows = (1, 3, 5, 6, 8, 10, 12)                     # C major degrees as rows (bottom = C)
target = [3] * 12 + [5] * 14 + [8] * 14 + [6] * 12
for c in range(C):
    inp = target[c] + 1.1 * math.sin(c * 0.5) * math.exp(-(c % 14) / 6)    # wobbly sung pitch
    for r in range(R):
        x = GX0 + P * (c + 0.5); y = GY0 + P * (r + 0.5); col = "#111214"; f = ""
        if r in scale_rows and c % 2 == 0: col = "#3a1210"
        if abs(r - inp) < 0.5: col = "#fff"; f = 'filter="url(#glow)"'
        if r == target[c] and c > 2: col = BRAND_RED; f = 'filter="url(#glow)"'
        circ(x, y, 0.92, col, f)
t("IN", GX0 + C * P - 14, GY0 - 4, 1.5, fill="#555"); circ(GX0 + C * P - 17, GY0 - 3.5, 0.7, "#fff", 'stroke="#999" stroke-width=".2"')
t("OUT", GX0 + C * P - 3, GY0 - 4, 1.5, fill="#555"); circ(GX0 + C * P - 7.5, GY0 - 3.5, 0.7, BRAND_RED, 'stroke="#fff" stroke-width=".35"')
# ---- pod 1: KEY as one octave of square keys (LED = note in scale) ----
pod(-92, -52, -12, 6)
names = "C D E F G A B".split()
for i, n in enumerate(names): key(-85 + i * 10.8, -34, n, "#0d0d0f" if n == "C" else "#f1f1ef", led=True)
for i, n in ((0, "C#"), (1, "D#"), (3, "F#"), (4, "G#"), (5, "A#")): key(-85 + (i + 0.5) * 10.8, -13, n, "#3a3b3e", led=False)
t("KEY", -52, -49, 1.8)
# ---- pod 2: SCALE selector (8 detents) + VOICE keys ----
pod(-8, -52, 42, 6)
SX, SY = 17, -8
for k, lbl in enumerate(("CHROM", "MAJOR", "MINOR", "H.MIN", "PENT+", "PENT-", "BLUES", "DORIAN")):
    tt = math.radians(-140 + k * 40)
    line(SX + math.sin(tt) * 7.4, SY + math.cos(tt) * 7.4, SX + math.sin(tt) * 9, SY + math.cos(tt) * 9, "#fff", 0.4)
    t(lbl, SX + math.sin(tt) * 13, SY + math.cos(tt) * 13 - 0.7, 1.4, fill="#fff" if k == 1 else "#ff9a92")
circ(SX, SY, 5.6, "#0d0d0f", 'filter="url(#sh)"')
tt = math.radians(-100); line(SX + math.sin(tt) * 1.4, SY + math.cos(tt) * 1.4, SX + math.sin(tt) * 4.3, SY + math.cos(tt) * 4.3, "#fff", 0.9)
t("SCALE", SX, SY - 17, 2.0)
for i, v in enumerate(("LOW", "MID", "HIGH")): key(3 + i * 14, -38, v, "#f1f1ef" if v == "MID" else "#3a3b3e")
t("VOICE", 17, -49, 1.8)
# ---- pod 3: SPEED (green metal), AMOUNT, MIX, BYPASS ----
pod(46, -52, 92, 6)
knob(58, -5, "url(#chrome)", "#111", "SPEED", 0.05, N("0", "200", "400"))
knob(81, -5, "#e3e3e0", "#111", "AMOUNT", 1.0, N("0", "", "100"))
knob(58, -34, "#0d0d0f", "#fff", "MIX", 1.0, N("0", "", "100"))
BX, BY = 81, -32
circ(BX, BY, 6.5, "url(#frostW)", 'filter="url(#sh)"')
for k in range(7): u = k / 6; circ(BX - 3.4 + u * 6.8, BY + (0 if u > 0.4 else (0.4 - u) * 5), 0.36, BRAND_RED, 'filter="url(#glow)"')
t("BYPASS", BX, BY - 10.5, 1.6, fill="#555")
a("</svg>")
o = [l.replace('fill="#111"', 'fill="#fff"').replace('fill="#555"', 'fill="#ffd6d2"').replace('stroke="#222"', 'stroke="#fff"') for l in o]   # ink on red
open("out/tune_plan.svg", "w").write("\n".join(o))
