# SWAY plan (auto-pan / tremolo, mod violet) in PULSE language: wide grille with the LFO shape, square
# SHAPE / MODE keys (real choice params), violet metal SYNC selector, RATE, DEPTH, readout, frosted BYPASS. mm.
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 196, 112
DOT = dict(font="Doto", w=900)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="mknob" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#c4b4f7"/><stop offset=".6" stop-color="#7b5ce0"/><stop offset="1" stop-color="#3f2b8f"/></radialGradient>
<linearGradient id="frostV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6ddfc"/><stop offset="1" stop-color="#c4b3f3"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
a('<defs><linearGradient id="alu" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9d9d7"/><stop offset=".5" stop-color="#a9a9a7"/><stop offset="1" stop-color="#e2e2e0"/></linearGradient></defs>')
rr(-92, -50, 92, 50, 8.5, "url(#alu)", 'filter="url(#drop)"')
rr(-90, -48, 90, 48, 7, "#f3f3f1", 'stroke="#c9c9c7"')
# ---- wide PULSE grille: the LFO shape as dots, playhead column in red ----
P = 2.6; COLS, ROWS = 64, 9; GX, GY = 0, 31
gw, gh = COLS * P, ROWS * P
rr(GX - gw / 2, GY - gh / 2, GX + gw / 2, GY + gh / 2, 1.2, "#2a2b2e")
for c in range(COLS):
    v = round((ROWS - 1) / 2 + math.sin(c / COLS * 2 * math.pi * 3) * (ROWS - 1) / 2)
    for r in range(ROWS):
        x = GX - gw / 2 + P * (c + 0.5); y = GY - gh / 2 + P * (r + 0.5)
        on = r == v or (c == 22 and r <= v)
        col = (BRAND_RED if c == 22 else "#fff") if on else "#111214"
        circ(x, y, 0.92, col, 'filter="url(#glow)"' if on else "")
t("L", -84, 37, 1.6, fill="#555"); t("R", -84, 23, 1.6, fill="#555")
# ---- identity ----
t("SWAY", -82, 6, 6, "start", **DOT); t("AUTO-PAN  /  TREMOLO  /  SY-1", -82, 0, 1.7, "start", "#555")
# ---- square keys: SHAPE (3) with dot icons, MODE (2) ----
def key(x, y, lbl, on, icon=None):
    rr(x - 6, y - 5, x + 6, y + 5, 1.6, "#5a5b5e" if not on else "#d71921", 'filter="url(#sh)" stroke="#1a1a1a" stroke-width=".4"')
    if icon:
        for k in range(7):
            u = k / 6; yy = {"sin": math.sin(u * 2 * math.pi), "tri": 1 - 4 * abs(u - 0.5) if False else (4 * u - 1 if u < 0.5 else 3 - 4 * u), "sq": 1 if u < 0.5 else -1, "pan": 0, "trem": 0}[icon]
            if icon == "pan": circ(x - 3.6 + u * 7.2, y, 0.38 if 0 < k < 6 else 0.6, "#fff", 'filter="url(#glow)"')
            elif icon == "trem":
                for j in range(1 + (k % 2) * 2): circ(x - 3.6 + u * 7.2, y - 1.6 + j * 1.6, 0.38, "#fff", 'filter="url(#glow)"')
            else: circ(x - 3.6 + u * 7.2, y + yy * 2.2, 0.38, "#fff", 'filter="url(#glow)"')
    t(lbl, x, y - 9.5, 1.6, fill="#555")
for i, (ic, lbl) in enumerate((("sin", "SINE"), ("tri", "TRI"), ("sq", "SQUARE"))): key(4 + i * 15, 3, lbl, i == 0, ic)
t("SHAPE", 19, 11, 1.6, fill="#555")
for i, (lbl, ic) in enumerate((("PAN", "pan"), ("TREM", "trem"))): key(60 + i * 15, 3, lbl, i == 0, ic)
t("MODE", 67.5, 11, 1.6, fill="#555")
# ---- bottom row: SYNC selector (violet metal, 6 detents), RATE, DEPTH, readout, BYPASS ----
SX, SY = -64, -30
for k, lbl in enumerate(("FREE", "1/1", "1/2", "1/4", "1/8", "1/16")):
    tt = math.radians(-125 + k * 50)
    line(SX + math.sin(tt) * 7.4, SY + math.cos(tt) * 7.4, SX + math.sin(tt) * 9, SY + math.cos(tt) * 9, "#111", 0.4)
    t(lbl, SX + math.sin(tt) * 12.5, SY + math.cos(tt) * 12.5 - 0.7, 1.7, fill="#111" if k == 3 else "#888")
circ(SX, SY, 6.2, "url(#mknob)", 'filter="url(#sh)"')
tt = math.radians(-125 + 3 * 50); line(SX + math.sin(tt) * 1.5, SY + math.cos(tt) * 1.5, SX + math.sin(tt) * 5, SY + math.cos(tt) * 5, "#fff", 0.9)
t("SYNC", SX, SY - 10.5, 2.1)
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
knob(-30, -30, "#e3e3e0", "#111", "RATE", 0.1, N("0.05", "", "20"))
knob(-4, -30, "#0d0d0f", "#fff", "DEPTH", 0.8, N("0", "", "100"))
rr(18, -35, 50, -25, 1.4, "#120f0e"); t("1/4", 34, -31.4, 4, fill="#fff", **DOT); t("RATE", 34, -39.5, 1.6, fill="#555")
BX, BY = 72, -30
circ(BX, BY, 7.6, "url(#frostV)", 'filter="url(#sh)"')
for k in range(7): u = k / 6; circ(BX - 3.6 + u * 7.2, BY + math.sin(u * 2 * math.pi) * 2.2, 0.38, "#fff", 'filter="url(#glow)"')
t("BYPASS", BX, BY - 11, 1.7, fill="#555")
a("</svg>")
open("out/sway_plan.svg", "w").write("\n".join(o))
