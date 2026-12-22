# GATE plan v2, from real gates (Drawmer DS201: threshold + traffic-light status, above/below-threshold graphics)
# mixed with mixer-style analog parts (EP-136 faders): long-throw THRESHOLD fader with a yellow metal cap
# beside a dot level meter; the cap is the line where the gate opens. mm. python3 gate_plan.py
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 180, 112
ACC = "#f2c22e"
DOT = dict(font="Doto", w=900)

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="cap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe08a"/><stop offset=".5" stop-color="#f2c22e"/><stop offset="1" stop-color="#9c760a"/></linearGradient>
<radialGradient id="jr" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#5a2a28"/><stop offset="1" stop-color="#2a1010"/></radialGradient>
<radialGradient id="jo" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#e9e4dc"/><stop offset="1" stop-color="#8a847c"/></radialGradient>
<radialGradient id="jy" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#6a5a2a"/><stop offset="1" stop-color="#2a2410"/></radialGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')

rr(-86, -46, 86, 46, 6, "#f3f3f1", 'filter="url(#drop)" stroke="#d6d6d4"')
for sx, sy in ((-82, 42), (82, 42), (-82, -42), (82, -42)): screw(sx, sy)

# ---- level meter (2 dot columns) + threshold fader ----
rr(-79, -37, -58, 37, 2, "#120f0e")
THR_Y, LVL_Y = 0, 14                                       # threshold (-40 dB) and current input level
for r in range(15):
    y = -32 + r * 64 / 14
    for c in range(2):
        x = -73 + c * 9; on = y <= LVL_Y
        col = ("#f2ede8" if y > THR_Y else "#6b625d") if on else "#2b2523"   # above threshold = passes (bright)
        rr(x - 1.4, y - 1.4, x + 1.4, y + 1.4, 0.3, col, 'filter="url(#glow)"' if on and y > THR_Y else "")
for k in range(6): rr(-79 + k * 3.8, THR_Y - 0.35, -77.6 + k * 3.8, THR_Y + 0.35, 0.1, BRAND_RED)
rr(-52.2, -34, -49.8, 34, 1.2, "#1a1817")                  # fader slot
for k, s in enumerate(["0", "-20", "-40", "-60", "-80"]):
    y = 32 - k * 16; line(-46.5, y, -44.5, y, "#333", 1.2); t(s, -43.5, y, 1.8, "start", "#333")
rr(-57, THR_Y - 4, -45, THR_Y + 4, 1.4, "url(#cap)", 'filter="url(#sh)"')     # yellow anodized metal cap
for k in (-1.6, 0, 1.6): line(-55, THR_Y + k, -47, THR_Y + k, "#8a6a08", 0.8)
t("THRESHOLD", -63, -41, 2.0)

# ---- identity + readout ----
t("GATE", -32, 32, 8, "start", **DOT)
t("NOISE GATE  /  GT-1", -32, 24.5, 1.9, "start", "#555")
rr(-32.6, 3.4, 12.6, 14.6, 1.4, "#0a0a0a"); rr(-32, 4, 12, 14, 1.2, "#120f0e")
t("-40", -14, 9, 5.4, fill=BRAND_RED, **DOT); t("DB", 5, 9, 2.2, fill=BRAND_RED, **DOT)
t("THRESHOLD", -10, 0, 1.7, fill="#666")
# ---- status: three jewel lamps (shut / release / open) on a graphite strip ----
rr(24, 2, 80, 20, 3, "#2a2b2e")
for x, g, s in ((36, "jr", "SHUT"), (52, "jy", "REL"), (68, "jo", "OPEN")):
    circ(x, 13, 4.4, "#c9cacd", 'filter="url(#sh)"'); circ(x, 13, 3.4, f"url(#{g})", 'filter="url(#glow)"' if g == "jo" else "")
    t(s, x, 5.6, 1.7, fill="#cfcfcf")
t("STATUS", 52, 24, 1.7, fill="#666")

# ---- ratio + time knobs ----
knob(-16, -26, "#e3e3e0", "#111", "RATIO", 0.35, ["1", "", "", "", "", "10", "", "", "", "", "50"])
knob(22, -26, "#55565a", "#fff", "ATTACK", 0.2, ["0.1", "", "", "", "", "5", "", "", "", "", "50"])
knob(60, -26, "#0d0d0f", "#fff", "RELEASE", 0.4, ["5", "", "", "", "", "150", "", "", "", "", "1K"])
a("</svg>")
open("out/gate_plan.svg", "w").write("\n".join(o))
