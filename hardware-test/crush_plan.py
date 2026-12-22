# CRUSH plan (proposal 2 "pixel"): an 8x6 grid of big frosted square pixels draws the signal at low resolution
# (lit pixels glow red under the frost; JUCE redraws with bits/rate). Pink anodized metal BITS knob.
# Frosted FILTER button (post filter on/off) with a dot staircase icon. mm. python3 crush_plan.py
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 170, 180
ACC = "#e2407e"; DOT = dict(font="Doto", w=900)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="mknob" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#f7a3c2"/><stop offset=".6" stop-color="#e2407e"/><stop offset="1" stop-color="#8a1c45"/></radialGradient>
<linearGradient id="frostP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe6ee"/><stop offset="1" stop-color="#f3c6d4"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
rr(-62, -83, 62, 77, 7, "#f3f3f1", 'filter="url(#drop)" stroke="#d6d6d4"')
for sx, sy in ((-58, 73), (58, 73), (-58, -79), (58, -79)): screw(sx, sy)
t("CRUSH", -44, 66, 6, "start", **DOT); t("BIT CRUSHER  /  FX-3", -44, 60.5, 1.8, "start", "#555")
# ---- pixel grid ----
for c in range(8):
    v = round((math.sin((c + 0.5) / 8 * 2 * math.pi) * 0.5 + 0.5) * 5)
    for r in range(6):
        x, y = -38.5 + c * 11, 0 + r * 10.4; on = r == v
        rr(x - 4.75, y - 4.6, x + 4.75, y + 4.6, 1.2, "#ff3b3b" if on else "url(#frostP)", 'filter="url(#glow)"' if on else 'filter="url(#sh)"')
# ---- knobs ----
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
knob(-36, -24, "url(#mknob)", "#fff", "BITS", 0.4, N("1", "", "16"))
knob(0, -24, "#e3e3e0", "#111", "RATE", 0.6, N("1K", "", "48K"))
knob(36, -24, "#55565a", "#fff", "JITTER", 0.2, N("0", "", "100"))
knob(-36, -58, "#0d0d0f", "#fff", "MIX", 1.0, N("0", "", "100"))
knob(-6, -58, "#0d0d0f", "#fff", "OUTPUT", 0.5, N("-12", "0", "+12"))
BX, BY = 36, -58
circ(BX, BY, 7.6, "url(#frostP)", 'filter="url(#sh)"')
for k in range(9): circ(BX - 3.6 + k * 0.9, BY - 2.2 + (k // 2) * 1.1, 0.38, BRAND_RED, 'filter="url(#glow)"')
t("FILTER", BX, BY - 10, 1.7, fill="#555")
a("</svg>")
open("out/crush_plan.svg", "w").write("\n".join(o))
