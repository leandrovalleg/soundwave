# PRISM plan (proposal 3 "panel", Pultec-like): wide low panel, one column per band, dot EQ curve window,
# frosted triangular PRISM lamp = the translucent icon button (ACTIVE / bypass). mm. python3 prism_plan.py
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 224, 172
ACC = "#f2c22e"; DOT = dict(font="Doto", w=900)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="frost" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#f1e6c4"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
P = lambda pts: " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts)
rr(-106, -84, 106, 60, 6, "#f3f3f1", 'filter="url(#drop)" stroke="#d6d6d4"')
for sx, sy in ((-102, 56), (102, 56), (-102, -80), (102, -80)): screw(sx, sy)
# ---- frosted prism lamp (ACTIVE): triangle with backlit spectrum rays ----
a(f'<polygon points="{P([(-90, 26), (-62, 26), (-76, 51)])}" fill="#2a2620"/>')
a(f'<polygon points="{P([(-89, 27), (-63, 27), (-76, 50)])}" fill="url(#frost)" stroke="#0002" filter="url(#sh)"/>')
for k in range(5):                                   # light in from the left, fanned out to the right: dots
    for i in range(4):
        yy = 34 + (k - 2) * (0.5 + i * 0.45); rr(-81.5 + i * 2.4 - 0.4, yy - 0.4, -81.5 + i * 2.4 + 0.4, yy + 0.4, 0.1, BRAND_RED if k == 2 else "#c9a640")
t("ACTIVE", -76, 21.5, 1.8, fill="#555")
t("PRISM", -56, 44, 7, "start", **DOT); t("6-BAND EQ  /  PR-1", -56, 36.5, 1.9, "start", "#555")
# ---- curve window ----
rr(-12.6, 21.4, 98.6, 54.6, 1.6, "#0a0a0a"); rr(-12, 22, 98, 54, 1.4, "#120f0e")
for k in range(5): line(-10, 26 + k * 6.5, 96, 26 + k * 6.5, "#2b2523", 0.5)
for i in range(80):
    p = i / 79
    g = -1.6 * math.exp(-p / 0.04) + 0.9 * math.exp(-((p - 0.3) / 0.07) ** 2) - 0.7 * math.exp(-((p - 0.6) / 0.05) ** 2) + 0.5 / (1 + math.exp(-(p - 0.8) * 30)) - 2 / (1 + math.exp(-(p - 0.97) * 60))
    hi = abs(p - 0.3) < 0.025
    x, y = -9 + p * 104, 39 + g * 7
    rr(x - 0.45, y - 0.45, x + 0.45, y + 0.45, 0.1, BRAND_RED if hi else "#f2ede8", 'filter="url(#glow)"')
t("B1  ·  320 HZ  ·  +4.5 DB  ·  Q 1.2", 43, 24.6, 1.6, fill=BRAND_RED, **DOT)
# ---- band columns ----
F = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
cols = [("LOW CUT", "lc"), ("LOW", "ls"), ("BELL 1", "b1"), ("BELL 2", "b2"), ("HIGH", "hs"), ("HIGH CUT", "hc")]
for k, (name, b) in enumerate(cols):
    x = -90 + k * 29
    t(name, x, 13, 1.9, fill="#555")
    bell = b in ("b1", "b2")
    knob(x, -2, ACC if bell else "#e3e3e0", "#111", "FREQ", [0.2, 0.3, 0.35, 0.6, 0.8, 0.9][k],
         F("20", "200", "2K") if k < 2 else (F("20", "1K", "20K") if bell else F("1K", "5K", "20K")))
    if b in ("lc", "hc"):
        rr(x - 4.8, -33.8, x + 4.8, -26.2, 1.2, "url(#frost)", 'filter="url(#sh)" stroke="#0002"'); t("ON", x, -30, 1.7, fill=BRAND_RED)
        circ(x + 3.6, -24, 0.6, BRAND_RED)
    else:
        knob(x, -32, "#55565a", "#fff", "GAIN", [0, 0.6, 0.7, 0.35, 0.62, 0][k], F("-18", "0", "+18"))
    if bell: knob(x, -62, "#0d0d0f", "#fff", "Q", 0.4, F("0.3", "", "10"))
knob(89, -32, "#0d0d0f", "#fff", "OUTPUT", 0.5, F("-12", "0", "+12"))
a("</svg>")
open("out/prism_plan.svg", "w").write("\n".join(o))
