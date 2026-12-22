# FLUX plan (proposal 1 "magnifier"): wide spectrum window of dots on top, the dynamic band dips in red under it;
# yellow anodized metal FREQ knob (same form) scans the band; dynamics row; cut meter; frosted LISTEN button
# with a backlit headphone icon (real function: solo the band). mm. python3 flux_plan.py
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 180, 172
ACC = "#f2c22e"; DOT = dict(font="Doto", w=900)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="mknob" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#fbe08a"/><stop offset=".6" stop-color="#f2c22e"/><stop offset="1" stop-color="#9c760a"/></radialGradient>
<linearGradient id="frostY" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6dc"/><stop offset="1" stop-color="#efdca4"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
rr(-62, -82, 62, 74, 6, "#f3f3f1", 'filter="url(#drop)" stroke="#d6d6d4"')
for sx, sy in ((-58, 70), (58, 70), (-58, -78), (58, -78)): screw(sx, sy)
def dot(x, y, col, glow=False, s=0.9): rr(x - s / 2, y - s / 2, x + s / 2, y + s / 2, 0.15, col, 'filter="url(#glow)"' if glow else "")
# ---- spectrum window ----
rr(-54.6, 25.4, 54.6, 64.6, 1.6, "#0a0a0a"); rr(-54, 26, 54, 64, 1.4, "#120f0e")
t("FLUX", -50, 68.5, 2.4, "start", **DOT) if False else None
FQ = 0.6
for i in range(44):
    p = i / 43; base = 0.6 + 0.22 * math.sin(p * 9) * math.exp(-p)
    dip = 0.55 * math.exp(-((p - FQ) / 0.07) ** 2); v = base - dip * 0.55
    hi = abs(p - FQ) < 0.08; n = int(v * 9)
    for r in range(9):
        on = r < n; dot(-51 + p * 102, 29 + r * 3.6, (BRAND_RED if hi else "#f2ede8") if on else "#2b2523", on, 1.5)
t("2.4 KHZ  .  CUT -6.0 DB", 34, 61, 1.7, fill=BRAND_RED, **DOT)
t("FLUX", -48, 18, 6, "start", **DOT); t("DYNAMIC EQ  /  FX-1", -48, 12, 1.8, "start", "#555")
# ---- band row ----
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
knob(0, -4, "url(#mknob)", "#fff", "FREQ", FQ, N("20", "1K", "20K"))
knob(-36, -4, "#e3e3e0", "#111", "Q", 0.4, N("0.3", "", "10"))
knob(36, -4, "#55565a", "#fff", "THRESH", 0.5, N("-60", "-30", "0"))
# ---- dynamics row ----
for i, (l, c, v, n_) in enumerate((("RATIO", "#e3e3e0", 0.3, N("1", "", "20")), ("RANGE", "#e3e3e0", 0.5, N("0", "", "-24")),
                                   ("ATTACK", "#0d0d0f", 0.2, N("0.1", "", "100")), ("RELEASE", "#0d0d0f", 0.4, N("10", "", "1K")))):
    knob(-45 + i * 30, -38, c, "#111" if c == "#e3e3e0" else "#fff", l, v, n_)
# ---- cut meter + LISTEN ----
rr(-53, -73, 1, -65, 1.4, "#120f0e")
for i in range(16): dot(-50 + i * 3.2, -69, BRAND_RED if i < 6 else "#2b2523", i < 6, 1.6)
t("CUT", -27, -76.5, 1.8, fill="#555")
circ(40, -68, 7.6, "url(#frostY)", 'filter="url(#sh)"')
ICON = [(40 + 2.7 * math.cos(math.radians(d)), -67.2 + 2.7 * math.sin(math.radians(d))) for d in range(180, -1, -30)]   # headband
ICON += [(x_, y_) for x_ in (36.9, 37.9, 42.1, 43.1) for y_ in (-68.2, -69.2)]                               # ear cups
for x_, y_ in ICON: circ(x_, y_, 0.38, BRAND_RED, 'filter="url(#glow)"')
t("LISTEN", 40, -78, 1.7, fill="#555")
a("</svg>")
open("out/flux_plan.svg", "w").write("\n".join(o))
