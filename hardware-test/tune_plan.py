# TUNE plan v2 (Auto-Tune-style structure): red anodized body; top strip VOICE / SCALE / MIX / BYPASS; centre round
# cents meter under a translucent dome with the note letter, flanked by SPEED and AMOUNT; translucent lit KEY keyboard.
# Real params only (plugins/Tune.cpp): key, scale, speed 0-400 ms, amount, range LOW/MID/HIGH, mix. Controls white/black/graphite in PULSE language: dot-matrix pitch graph (white = input pitch,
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
def key(x, y, lbl, col):
    rr(x - 4.6, y - 4.6, x + 4.6, y + 4.6, 1.5, col, 'filter="url(#sh)" stroke="#1a1a1a" stroke-width=".4"')
    if lbl: t(lbl, x, y - 7.6, 1.5, fill="#555")
def tkey(x, y, lbl, glow):                     # translucent frosted key, lit from below
    col = {"root": "url(#lit_r)", "on": "url(#lit_w)", "off": "url(#frost_off)"}[glow]
    rr(x - 4.6, y - 4.6, x + 4.6, y + 4.6, 1.5, col, 'filter="url(#sh)" stroke="#ffffff66" stroke-width=".4"')
    if glow != "off": rr(x - 4.6, y - 4.6, x + 4.6, y + 4.6, 1.5, "none", 'stroke="%s" stroke-width="1.2" opacity=".5" filter="url(#glow)"' % ("#ff3b30" if glow == "root" else "#fff"))
    if lbl: t(lbl, x, y - 7.6, 1.5, fill="#555")
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
a('<defs><radialGradient id="lit_w" cx=".5" cy=".5" r=".7"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#f0e6e4"/></radialGradient>'
  '<radialGradient id="lit_r" cx=".5" cy=".5" r=".7"><stop offset="0" stop-color="#ffd7d2"/><stop offset=".6" stop-color="#ff4a3d"/><stop offset="1" stop-color="#d71921"/></radialGradient>'
  '<linearGradient id="frost_off" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9b8b6" stop-opacity=".75"/><stop offset="1" stop-color="#c98a88" stop-opacity=".75"/></linearGradient>'
  '<radialGradient id="dome" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff" stop-opacity=".35"/><stop offset=".5" stop-color="#ffffff" stop-opacity=".06"/><stop offset="1" stop-color="#ffffff" stop-opacity=".18"/></radialGradient></defs>')
# ---- top strip: name, VOICE, SCALE, MIX, BYPASS ----
t("TUNE", -92, 46, 6, "start", **DOT); t("PITCH CORRECTION  /  TN-1", -92, 40.5, 1.7, "start", "#555")
rr(-92, 23, -54, 33, 1.4, "#120f0e"); t("C MAJOR", -73, 26.4, 3.2, fill="#fff", **DOT)
pod(-44, 22, -4, 52)
for i, v in enumerate(("LOW", "MID", "HIGH")): key(-36 + i * 12, 40, v, "#f1f1ef" if v == "MID" else "#3a3b3e")
t("VOICE", -24, 25.5, 1.8)
pod(0, 22, 44, 52)
SX, SY = 22, 38
for k, lbl in enumerate(("CHROM", "MAJOR", "MINOR", "H.MIN", "PENT+", "PENT-", "BLUES", "DORIAN")):
    tt = math.radians(-140 + k * 40)
    line(SX + math.sin(tt) * 7.4, SY + math.cos(tt) * 7.4, SX + math.sin(tt) * 9, SY + math.cos(tt) * 9, "#fff", 0.4)
    t(lbl, SX + math.sin(tt) * 12.5, SY + math.cos(tt) * 12.5 - 0.6, 1.3, fill="#fff" if k == 1 else "#ff9a92")
circ(SX, SY, 5.6, "#0d0d0f", 'filter="url(#sh)"')
tt = math.radians(-100); line(SX + math.sin(tt) * 1.4, SY + math.cos(tt) * 1.4, SX + math.sin(tt) * 4.3, SY + math.cos(tt) * 4.3, "#fff", 0.9)
t("SCALE", SX, 24.5, 1.8)
pod(48, 22, 90, 52)
knob(60, 40, "#0d0d0f", "#fff", "", 1.0, N("0", "", "100")); t("MIX", 60, 25.5, 1.8)
BX, BY = 79, 39
circ(BX, BY, 6.5, "url(#frostW)", 'filter="url(#sh)"')
for k in range(7): u = k / 6; circ(BX - 3.4 + u * 6.8, BY + (0 if u > 0.4 else (0.4 - u) * 5), 0.36, BRAND_RED, 'filter="url(#glow)"')
t("BYPASS", BX, 25.5, 1.6, fill="#555")
# ---- centre: round dot-matrix meter (PULSE grille) in an alu bezel: cents ring + note letter in lit dots ----
MX, MY, MR = 0, -1, 17
circ(MX, MY, MR + 2.6, "url(#alu)", 'filter="url(#sh)"')
circ(MX, MY, MR + 1.2, "#2a2b2e")
FONT = {"C": [" ### ", "#   #", "#    ", "#    ", "#    ", "#   #", " ### "]}
P_ = 1.85
for c in range(-8, 9):
    for r in range(-8, 9):
        x, y = c * P_, r * P_
        if math.hypot(x, y) > 11.6: continue
        col, f = "#111214", ""
        gc, gr = c + 2, 3 - r
        if 0 <= gc < 5 and 0 <= gr < 7 and FONT["C"][gr][gc] == "#": col, f = "#fff", 'filter="url(#glow)"'
        circ(MX + x, MY + y + 0.6, 0.62, col, f)
for i in range(41):
    c_ = -100 + i * 5; th = math.radians(-135 + 270 * i / 40)
    on = 0 <= c_ <= 15
    col = BRAND_RED if on else ("#fff" if c_ == 0 else "#111214")
    circ(MX + math.sin(th) * 14.6, MY + math.cos(th) * 14.6, 0.72, col, 'filter="url(#glow)"' if on or c_ == 0 else "")
for c_ in (-100, -50, 0, 50, 100):
    th = math.radians(-135 + 270 * (c_ + 100) / 200)
    t(("+" if c_ > 0 else "") + str(c_), MX + math.sin(th) * (MR + 5.4), MY + math.cos(th) * (MR + 5.4) - 0.6, 1.5, fill="#fff")
t("CENTS", MX, MY - 14.6, 1.3, fill="#8a8a8d")
circ(MX, MY, MR + 1.2, "url(#dome)", 'stroke="#ffffff40" stroke-width=".3"')          # clear acrylic window over the grille
pod(-90, -18, -32, 18)
knob(-61, 2, "url(#chrome)", "#111", "SPEED", 0.05, N("0", "200", "400"))
pod(32, -18, 90, 18)
knob(61, 2, "#f1f1ef", "#111", "AMOUNT", 1.0, N("0", "", "100"))
# ---- bottom: two-octave piano, translucent naturals lit from below (scale = white, root = red), graphite sharps ----
pod(-90, -56, 90, -24)
KW, KH, KX0, KY0 = 7.6, 24, -79.8, -54.5
nat = "C D E F G A B".split()
for o_ in range(3):
    for i, n in enumerate(nat):
        x = KX0 + (o_ * 7 + i) * KW
        g = "url(#lit_r)" if n == "C" else "url(#lit_w)"
        rr(x + 0.25, KY0, x + KW - 0.25, KY0 + KH, 1.2, g, 'filter="url(#sh)" stroke="#ffffff88" stroke-width=".3"')
        if n == "C": rr(x + 0.25, KY0, x + KW - 0.25, KY0 + KH, 1.2, "none", 'stroke="#ff3b30" stroke-width="1.2" opacity=".55" filter="url(#glow)"')
        t(n, x + KW / 2, KY0 + 2.2, 1.4, fill="#d71921" if n != "C" else "#fff")
    for i in (0, 1, 3, 4, 5):
        x = KX0 + (o_ * 7 + i + 1) * KW
        rr(x - 2.3, KY0 + KH - 14.5, x + 2.3, KY0 + KH, 0.8, "#2c2d30", 'filter="url(#sh)" stroke="#111" stroke-width=".3"')
t("KEY", 0, -28.2, 1.6)
a("</svg>")
o = [l.replace('fill="#111"', 'fill="#fff"').replace('fill="#555"', 'fill="#ffd6d2"').replace('stroke="#222"', 'stroke="#fff"') for l in o]   # ink on red
open("out/tune_plan.svg", "w").write("\n".join(o))
