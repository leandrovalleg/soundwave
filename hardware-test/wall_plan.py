# WALL plan v4 (proposal 1, "module stack"): graphite grille block over a white body, orange anodized side fin
# carrying the LIMIT lamp, meter-source keys mounted on the right edge. Units mm. python3 wall_plan.py
import math
from colors import FAMILIES, BRAND_RED
ACC = FAMILIES["dynamics"][1]
S, W, H = 5, 180, 190
X = lambda x: (x + W / 2) * S
Y = lambda y: (H / 2 - y) * S
o = []; a = o.append
def t(s, x, y, size, anchor="middle", fill="#111", font="Space Mono", w=700, rot=0):
    tr = f' transform="rotate({rot:.1f} {X(x):.1f} {Y(y):.1f})"' if rot else ""
    a(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" font-family="{font}" font-weight="{w}" font-size="{size*S:.1f}" text-anchor="{anchor}" dominant-baseline="central" fill="{fill}" letter-spacing=".5"{tr}>{s}</text>')
def rr(x0, y0, x1, y1, r, fill, extra=""):
    a(f'<rect x="{X(x0):.1f}" y="{Y(y1):.1f}" width="{(x1-x0)*S:.1f}" height="{(y1-y0)*S:.1f}" rx="{r*S:.1f}" fill="{fill}" {extra}/>')
def circ(x, y, r, fill, extra=""): a(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r*S:.1f}" fill="{fill}" {extra}/>')
def line(x0, y0, x1, y1, col, w): a(f'<line x1="{X(x0):.1f}" y1="{Y(y0):.1f}" x2="{X(x1):.1f}" y2="{Y(y1):.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
def screw(x, y):
    circ(x, y, 1.7, "#b9babd", 'stroke="#8a8b8e"'); line(x - 0.9, y, x + 0.9, y, "#555", 1); line(x, y - 0.9, x, y + 0.9, "#555", 1)
def knob(x, y, col, ind, lbl, val, nums):                 # the shared knob (r 5.6) + printed numbered scale
    for i in range(11):
        tt = math.radians(-135 + 27 * i); L = 1.3 if i % 5 == 0 else 0.7
        line(x + math.sin(tt) * 7.4, y + math.cos(tt) * 7.4, x + math.sin(tt) * (7.4 + L), y + math.cos(tt) * (7.4 + L), "#222", 1)
        if nums[i]: t(nums[i], x + math.sin(tt) * 11, y + math.cos(tt) * 11, 1.9, rot=math.degrees(tt))
    circ(x, y, 5.6, col, 'filter="url(#sh)"'); circ(x, y, 5.25, col, 'stroke="#0002"')
    an = math.radians(-135 + 270 * val)
    line(x + math.sin(an) * 1.4, y + math.cos(an) * 1.4, x + math.sin(an) * 4.3, y + math.cos(an) * 4.3, ind, 2.6)
    t(lbl, x, y - 15, 2.1)

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="jewel" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffd2c8"/><stop offset=".35" stop-color="#ff3b22"/><stop offset="1" stop-color="#7a0a06"/></radialGradient>
<radialGradient id="chrome" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#b9babd"/><stop offset="1" stop-color="#77787c"/></radialGradient>
<linearGradient id="fin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffa45a"/><stop offset=".5" stop-color="#ff7a1a"/><stop offset="1" stop-color="#c4560e"/></linearGradient>
<linearGradient id="gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5c5d61"/><stop offset="1" stop-color="#47484c"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')

BX0, BX1 = -40, 40
# ---- orange anodized fin behind the left edge, carries the LIMIT lamp ----
a(f'<path d="M{X(-36):.1f},{Y(62):.1f} L{X(-52):.1f},{Y(46):.1f} L{X(-52):.1f},{Y(-70):.1f} Q{X(-52):.1f},{Y(-76):.1f} {X(-46):.1f},{Y(-76):.1f} L{X(-36):.1f},{Y(-76):.1f} Z" fill="url(#fin)" filter="url(#drop)"/>')
circ(-46, 8, 4.2, "url(#chrome)", 'filter="url(#sh)"'); circ(-46, 8, 3.1, "#3a0604"); circ(-46, 8, 2.9, "url(#jewel)", 'filter="url(#glow)"')
t("LIMIT", -46, 1.2, 1.8, fill="#fff", rot=0)

# ---- graphite grille block: meters glow through the holes ----
GY0, GY1 = 14, 76
rr(BX0, GY0, BX1, GY1, 5, "url(#gr)", 'filter="url(#drop)"')
cols, rows, P = 12, 9, 6.0
lvl = {1: 7, 2: 6, 5: 2, 6: 2, 9: 8, 10: 8}               # IN L/R, GR (from top), OUT L/R
for c in range(cols):
    for r in range(rows):
        x, y = BX0 + 7 + c * P, GY0 + 11 + r * P
        n = lvl.get(c, 0); gr = c in (5, 6)
        on = (r >= rows - n) if gr else (r < n)
        col = (BRAND_RED if gr or r >= 6 else "#f2ede8") if on else "#1b1b1d"
        circ(x, y, 1.8, col, 'filter="url(#glow)"' if on else "")
for x, s in ((-30, "IN"), (0, "GR"), (24, "OUT")): t(s, x, GY0 + 3.6, 1.9, fill="#a9aaad")
for c in (3.5, 7.5): line(BX0 + 7 + c * P, GY0 + 6.5, BX0 + 7 + c * P, GY1 - 4, "#6a6b6f", 0.8)

# ---- white body ----
BY0, BY1 = -86, 12
rr(BX0, BY0, BX1, BY1, 5, "#f3f3f1", 'filter="url(#drop)" stroke="#d6d6d4"')
for sx, sy in ((BX0 + 4, BY1 - 4), (BX1 - 4, BY1 - 4), (BX0 + 4, BY0 + 4), (BX1 - 4, BY0 + 4)): screw(sx, sy)
t("WALL", -33, 1, 8.5, "start", font="Doto", w=900)
t("LIMITER  /  WL-1", -33, -6, 2.0, "start", "#555")
rr(-33.6, -19.6, 6.6, -10.4, 1.4, "#0a0a0a"); rr(-33, -19, 6, -11, 1.2, "#120f0e")
t("-0.3", -13.5, -15, 5.6, fill=BRAND_RED, font="Doto", w=900); t("CEILING DB", -13.5, -22.6, 1.8, fill="#666")
knob(-18, -50, ACC, "#fff", "INPUT", 0.25, ["0", "", "", "6", "", "12", "", "", "18", "", "24"])
knob(22, -30, "#e3e3e0", "#111", "CEILING", 0.97, ["-12", "", "", "", "-6", "", "", "", "", "", "0"])
knob(22, -64, "#0d0d0f", "#fff", "RELEASE", 0.35, ["1", "", "", "", "", "60", "", "", "", "", "500"])
# rr label tweak: release name would collide with the body edge -> print it above instead
# ---- meter-source keys on the right edge (our key, turned 90 deg: seen side-on) ----
for k, (lbl, on) in enumerate((("OUT", True), ("IN", False))):
    ky = 2 - k * 15
    rr(BX1 - 0.5, ky - 5.75, BX1 + 4.2, ky + 5.75, 1.6, ACC if on else "#e3e3e0", 'filter="url(#sh)"')
    t(lbl, BX1 - 3.5, ky, 1.9, "end", "#333")
    circ(BX1 - 2.2, ky + 4.4, 0.7, BRAND_RED if on else "#bbb", 'filter="url(#glow)"' if on else "")
t("METER", BX1 - 3.5, -20, 1.7, "end", "#666")
a("</svg>")
open("out/wall_plan.svg", "w").write("\n".join(o))
