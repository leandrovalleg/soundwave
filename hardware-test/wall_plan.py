# WALL plan v2: analog broadcast-limiter feel. Two edgewise meters (dot-matrix needles), jewel LIMIT lamp,
# metal bat toggle for the meter source, three numbered knobs. python3 wall_plan.py -> out/wall_plan.svg
import math
SRCP = open("squeeze_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])                      # helpers: t, rr, circ, line, knob, key
ACC = FAMILIES["dynamics"][1]
DOT = dict(font="Doto", w=900)

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="jewel" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffd2c8"/><stop offset=".35" stop-color="#ff3b22"/><stop offset="1" stop-color="#7a0a06"/></radialGradient>
<radialGradient id="chrome" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#b9babd"/><stop offset="1" stop-color="#77787c"/></radialGradient>
<linearGradient id="bat" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d8e92"/><stop offset=".5" stop-color="#f4f4f4"/><stop offset="1" stop-color="#8d8e92"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
rr(-100, -62, 100, 62, 9, "#d4d5d7"); rr(-98.7, -60.7, 98.7, 60.7, 7.7, "#e9e9e7")

# identity + ceiling display
t("WALL", -92, 50, 8.5, "start", font="Doto", w=900)
t("BRICKWALL LIMITER  /  WL-1", -92, 42.5, 2.2, "start", "#444")
rr(-92, 39.2, -62, 40.1, 0.3, ACC); circ(-55, 51.5, 0.9, BRAND_RED)
rr(49.4, 39.4, 88.6, 52.6, 1.6, "#0a0a0a"); rr(50, 40, 88, 52, 1.4, "#120f0e")
t("-0.3", 69, 46, 7.2, fill=BRAND_RED, **DOT); t("CEILING DB", 69, 36.5, 2.0, fill="#666")

# ---- two edgewise meters: long slot windows, printed scale, vertical needle of squares ----
def edgewise(y, name, scale, val, red_from):
    x0, x1 = -92, 38
    rr(x0 - 0.6, y - 7.6, x1 + 0.6, y + 7.6, 1.6, "#0a0a0a"); rr(x0, y - 7, x1, y + 7, 1.4, "#120f0e")
    rr(x0 + 1.2, y - 6.2, x1 - 1.2, y + 6.2, 1, "#1b1715")              # recessed scale plate
    t(name, x0 + 4, y, 2.2, "start", "#8f8984", **DOT)
    for i in range(61):                                                  # dotted baseline
        x = x0 + 18 + i * 1.75; circ(x, y - 3.4, 0.32, BRAND_RED if x >= red_from else "#5f5955")
    for x, s in scale:
        for k in range(3): circ(x, y - 2.2 + k * 0.8, 0.3, BRAND_RED if x >= red_from else "#9b9590")
        t(s, x, y + 2.6, 2.1, fill=BRAND_RED if x >= red_from else "#cfc9c4", **DOT)
    nx = x0 + 18 + val * 105
    for k in range(8): rr(nx - 0.45, y - 5.6 + k * 1.5, nx + 0.45, y - 4.8 + k * 1.5, 0.1, BRAND_RED, 'filter="url(#glow)"')
edgewise(22, "OUT", [(-74 + i * 17.5, s) for i, s in enumerate(["-30", "-20", "-12", "-6", "-3", "0", "+3"])], 0.74, 13)
edgewise(4, "GR", [(-74 + i * 17.5, s) for i, s in enumerate(["0", "1", "2", "3", "6", "10", "20"])], 0.33, 1e9)

# ---- jewel LIMIT lamp (chrome bezel) + metal bat toggle for meter source ----
circ(56, 13, 5.2, "url(#chrome)", 'filter="url(#sh)"'); circ(56, 13, 3.9, "#3a0604")
circ(56, 13, 3.6, "url(#jewel)", 'filter="url(#glow)"')
for k in range(6):                                                       # faceted lens
    th = k * math.pi / 3; line(56, 13, 56 + math.cos(th) * 3.3, 13 + math.sin(th) * 3.3, "#ffffff40", 0.8)
t("LIMIT", 56, 4.5, 2.2)
circ(80, 13, 3.6, "url(#chrome)", 'filter="url(#sh)"'); circ(80, 13, 2.2, "#9a9b9e")
a(f'<path d="M{X(79.2):.1f},{Y(13):.1f} L{X(78.6):.1f},{Y(22.5):.1f} Q{X(80):.1f},{Y(23.6):.1f} {X(81.4):.1f},{Y(22.5):.1f} L{X(80.8):.1f},{Y(13):.1f} Z" fill="url(#bat)" stroke="#666" stroke-width=".6" filter="url(#sh)"/>')
t("OUT", 80, 26.3, 2.0); t("IN", 80, 6.2, 2.0); t("METER", 88.5, 13, 1.8, "start")

# ---- three main knobs, numbered like the real thing ----
knob(-58, -30, ACC, "#fff", "INPUT GAIN", 0.25, ["0", "", "", "6", "", "12", "", "", "18", "", "24"])
knob(0, -30, "#e3e3e0", "#111", "CEILING", 0.97, ["-12", "", "-9", "", "-6", "", "-3", "", "-1", "", "0"])
knob(58, -30, "#0d0d0f", "#fff", "RELEASE", 0.35, ["1", "", "5", "", "20", "", "60", "", "150", "", "500"])
a("</svg>")
open("out/wall_plan.svg", "w").write("\n".join(o))
