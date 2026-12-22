# WALL plan v3: own silhouette. A slab fused with a big round "dial" lobe: INPUT GAIN sits at the centre of a
# ring of dots that IS the gain-reduction meter (lit from 12 o'clock). Same knob/key parts as every device.
# python3 wall_plan.py -> out/wall_plan.svg
import math
SRCP = open("squeeze_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])                      # helpers: t, rr, circ, line, knob, key
ACC = FAMILIES["dynamics"][1]
DOT = dict(font="Doto", w=900)

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="drop"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-opacity=".25"/></filter>
<radialGradient id="jewel" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffd2c8"/><stop offset=".35" stop-color="#ff3b22"/><stop offset="1" stop-color="#7a0a06"/></radialGradient>
<radialGradient id="chrome" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#b9babd"/><stop offset="1" stop-color="#77787c"/></radialGradient>
<linearGradient id="bat" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffb27a"/><stop offset=".5" stop-color="#ff7a1a"/><stop offset="1" stop-color="#b8501a"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')

# ---- silhouette: slab (left) fused with a round lobe (right) ----
CX, CY, CR = 46, 0, 52
def body(inset, fill, extra=""):
    a(f'<g {extra}>')
    rr(-99 + inset, -50 + inset, 30, 50 - inset, 12 - inset, fill)
    circ(CX, CY, CR - inset, fill)
    a('</g>')
body(0, "#d4d5d7", 'filter="url(#drop)"'); body(1.3, "#e9e9e7")
a(f'<path d="M{X(14):.1f},{Y(48.7):.1f} Q{X(22):.1f},{Y(48.7):.1f} {X(26):.1f},{Y(52.6):.1f}" stroke="#d4d5d7" stroke-width="1" fill="none"/>')   # fillet hint

# ---- lobe: GR ring around INPUT GAIN ----
RING, N = 39, 60
for i in range(N):
    th = 2 * math.pi * i / N
    lit = i < 9                                                   # 2.4 dB of reduction, clockwise from 12
    x, y = CX + math.sin(th) * RING, CY + math.cos(th) * RING
    rr(x - 0.7, y - 0.7, x + 0.7, y + 0.7, 0.15, BRAND_RED if lit else "#b9b6b2", 'filter="url(#glow)"' if lit else "")
for v, s in [(0, "0"), (5, "1"), (10, "2"), (15, "3"), (25, "6"), (35, "10"), (48, "20")]:
    th = 2 * math.pi * v / N
    t(s, CX + math.sin(th) * (RING + 5), CY + math.cos(th) * (RING + 5), 2.4, fill="#555", rot=math.degrees(th), **DOT)
t("GAIN REDUCTION", CX, CY + RING - 6, 1.9, fill="#777")
knob(CX, CY, ACC, "#fff", "INPUT GAIN", 0.25, ["0", "", "", "6", "", "12", "", "", "18", "", "24"])
rr(CX - 11, CY - 30, CX + 11, CY - 22, 4, "#120f0e")                # pill readout
t("2.4", CX, CY - 26, 4.6, fill=BRAND_RED, **DOT)

# ---- slab: identity, ceiling pill display, OUT edgewise pill, lamp, metal keys, knobs ----
t("WALL", -90, 40, 8.5, "start", **DOT)
t("BRICKWALL LIMITER  /  WL-1", -90, 32.5, 2.2, "start", "#444")
rr(-90, 29.2, -60, 30.1, 0.3, ACC)
rr(-48, 34, -12, 46, 6, "#120f0e"); t("-0.3", -30, 40, 6.4, fill=BRAND_RED, **DOT); t("CEILING DB", -30, 30.5, 1.9, fill="#666")
# OUT meter: pill-shaped edgewise window
rr(-90, 8, -12, 20, 6, "#120f0e")
t("OUT", -85, 14, 2.0, "start", "#8f8984", **DOT)
for i in range(36):
    x = -76 + i * 1.75; circ(x, 11.6, 0.32, BRAND_RED if x >= -24 else "#5f5955")
for k, s in enumerate(["-24", "-12", "-6", "-3", "0"]):
    x = -76 + k * 14.5; t(s, x, 16.4, 1.9, fill=BRAND_RED if x >= -24 else "#cfc9c4", **DOT)
for k in range(6): rr(-31.4, 9.6 + k * 1.6, -30.6, 10.4 + k * 1.6, 0.1, BRAND_RED, 'filter="url(#glow)"')
# lamp + metal keys
circ(-84, -8, 5.2, "url(#chrome)", 'filter="url(#sh)"'); circ(-84, -8, 3.9, "#3a0604"); circ(-84, -8, 3.6, "url(#jewel)", 'filter="url(#glow)"')
t("LIMIT", -84, -16.5, 2.0)
key(-64, -8, "url(#bat)", "OUT", True); key(-49, -8, "url(#bat)", "IN", False)
t("METER", -56.5, -16.5, 2.0, fill="#666")
knob(-80, -32, "#e3e3e0", "#111", "CEILING", 0.97, ["-12", "", "", "", "-6", "", "", "", "-1", "", "0"])
knob(-46, -32, "#0d0d0f", "#fff", "RELEASE", 0.35, ["1", "", "", "", "20", "", "", "", "150", "", "500"])
a("</svg>")
open("out/wall_plan.svg", "w").write("\n".join(o))
