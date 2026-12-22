# GATE plan (proposal 2 "iris"): white disc with a round smoked window; rings of dots close like an iris when
# the gate shuts. Yellow anodized OPEN dome in the centre. Control module below. mm. python3 gate_plan.py
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])                       # helpers: t, rr, circ, line, screw, knob (numbered)
ACC = FAMILIES["dynamics"][1]
DOT = dict(font="Doto", w=900)
def small_knob(x, y, col, ind, lbl, val):                  # same knob part, ticks only
    for i in range(11):
        tt = math.radians(-135 + 27 * i); L = 1.3 if i % 5 == 0 else 0.7
        line(x + math.sin(tt) * 7.4, y + math.cos(tt) * 7.4, x + math.sin(tt) * (7.4 + L), y + math.cos(tt) * (7.4 + L), "#222", 1)
    circ(x, y, 5.6, col, 'filter="url(#sh)"'); circ(x, y, 5.25, col, 'stroke="#0002"')
    an = math.radians(-135 + 270 * val)
    line(x + math.sin(an) * 1.4, y + math.cos(an) * 1.4, x + math.sin(an) * 4.3, y + math.cos(an) * 4.3, ind, 2.6)
    t(lbl, x, y - 11.5, 2.0)

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="dome" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#fff2b8"/><stop offset=".5" stop-color="#f2c22e"/><stop offset="1" stop-color="#a87f0c"/></radialGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')

# ---- disc ----
DX, DY, DR = 0, 24, 52
circ(DX, DY, DR, "#f3f3f1", 'filter="url(#drop)" stroke="#d6d6d4"')
for k in range(4):                                         # screws on the disc rim
    th = math.radians(45 + 90 * k); screw(DX + math.sin(th) * (DR - 6.5), DY + math.cos(th) * (DR - 6.5))
circ(DX, DY, 38.6, "#0a0a0a"); circ(DX, DY, 38, "#120f0e")
OPEN = 0.62                                                # how open the gate is (0 shut .. 1 wide)
rings = [(32, 44), (26.5, 36), (21, 28), (15.5, 20)]           # radius, dots
for j, (rad, n) in enumerate(rings):
    lit_ring = (len(rings) - j) / len(rings) <= OPEN + 0.01 or j == len(rings) - 1
    for i in range(n):
        th = 2 * math.pi * i / n + j * 0.08
        on = j >= len(rings) - round(OPEN * len(rings))
        col = "#f2ede8" if on else "#2b2523"
        if j == 0 and on: col = BRAND_RED                   # outer ring = threshold edge
        x, y = DX + math.sin(th) * rad, DY + math.cos(th) * rad
        rr(x - 0.65, y - 0.65, x + 0.65, y + 0.65, 0.15, col, 'filter="url(#glow)"' if on else "")
# yellow anodized OPEN dome (indicator)
circ(DX, DY, 9.5, "#b9babd", 'filter="url(#sh)"'); circ(DX, DY, 8.2, "url(#dome)", 'filter="url(#glow)"')
t("OPEN", DX, DY, 2.2, fill="#5a4300", **DOT)

# ---- control module ----
MX0, MX1, MY0, MY1 = -52, 52, -86, -24
rr(MX0, MY0, MX1, MY1, 6, "#f3f3f1", 'filter="url(#drop)" stroke="#d6d6d4"')
for sx, sy in ((MX0 + 4, MY1 - 4), (MX1 - 4, MY1 - 4), (MX0 + 4, MY0 + 4), (MX1 - 4, MY0 + 4)): screw(sx, sy)
t("GATE", -44, -33, 7, "start", **DOT)
t("NOISE GATE  /  GT-1", -44, -39.5, 1.9, "start", "#555")
rr(13.4, -38.6, 44.6, -29.4, 1.4, "#0a0a0a"); rr(14, -38, 44, -30, 1.2, "#120f0e")
t("-40", 29, -34, 5.2, fill=BRAND_RED, **DOT); t("THRESHOLD DB", 29, -41.6, 1.7, fill="#666")
knob(-30, -64, ACC, "#111", "THRESHOLD", 0.5, ["-80", "", "", "", "-40", "", "", "", "-10", "", "0"])
small_knob(-2, -62, "#e3e3e0", "#111", "RATIO", 0.35)
small_knob(20, -62, "#55565a", "#fff", "ATTACK", 0.2)
small_knob(42, -62, "#0d0d0f", "#fff", "RELEASE", 0.4)
a("</svg>")
open("out/gate_plan.svg", "w").write("\n".join(o))
