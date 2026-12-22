# ROOM plan (proposal 2 "selector"): teal anodized metal SPACE selector (same knob form) with the four rooms
# drawn around it as dot floor plans (active one lit); impulse-response dot screen; frosted LOAD IR button
# (real function: load a custom IR file) with a dot folder icon. mm. python3 room_plan.py
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 176, 150
ACC = "#14a5b4"; DOT = dict(font="Doto", w=900)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="mknob" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#8fdde5"/><stop offset=".6" stop-color="#14a5b4"/><stop offset="1" stop-color="#0a5960"/></radialGradient>
<linearGradient id="frostT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6f7f9"/><stop offset="1" stop-color="#bfe3e7"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
rr(-74, -66, 74, 62, 7, "#f3f3f1", 'filter="url(#drop)" stroke="#d6d6d4"')
for sx, sy in ((-70, 58), (70, 58), (-70, -62), (70, -62)): screw(sx, sy)
t("ROOM", -64, 50, 6, "start", **DOT); t("CONVOLUTION  /  FX-5", -64, 44.5, 1.8, "start", "#555")
PLANS = {"ROOM": [(i, j) for i in range(4) for j in range(4) if i in (0, 3) or j in (0, 3)],
         "HALL": [(i, j) for i in range(7) for j in range(3) if i in (0, 6) or j in (0, 2)],
         "PLATE": [(i, 0) for i in range(7)] + [(i, 1) for i in range(7)],
         "FILE": [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (0, 1), (4, 1), (0, 2), (4, 2), (0, 3), (1, 3), (2, 3), (2, 2), (3, 2)]}
def plan(x, y, kind, col, glow=False):
    pts = PLANS[kind]; mx = max(p[0] for p in pts); my = max(p[1] for p in pts)
    for i, j in pts: circ(x + (i - mx / 2) * 1.5, y + (j - my / 2) * 1.5, 0.45, col, 'filter="url(#glow)"' if glow else "")
# ---- selector ----
SX, SY = -38, 6
for k, kind in enumerate(("ROOM", "HALL", "PLATE", "FILE")):
    a_ = math.radians(-120 + k * 80); x = SX + math.sin(a_) * 21; y = SY + math.cos(a_) * 21
    on = kind == "HALL"; plan(x, y, kind, "#111" if on else "#9a9a96"); t(kind, x, y - 5.5, 1.6, fill="#111" if on else "#888")
for k in range(4):                                     # 4 detent ticks aimed at the rooms
    a_ = math.radians(-120 + k * 80); line(SX + math.sin(a_) * 7.4, SY + math.cos(a_) * 7.4, SX + math.sin(a_) * 9, SY + math.cos(a_) * 9, "#222", 1.4)
circ(SX, SY, 5.6, "url(#mknob)", 'filter="url(#sh)"'); circ(SX, SY, 5.25, "url(#mknob)", 'stroke="#0002"')
an = math.radians(-40); line(SX + math.sin(an) * 1.4, SY + math.cos(an) * 1.4, SX + math.sin(an) * 4.3, SY + math.cos(an) * 4.3, "#fff", 2.6)
t("SPACE", SX, SY - 25, 2.1, fill="#111")
# ---- IR screen ----
rr(2, 12, 66, 48, 1.6, "#120f0e")
for c in range(29):
    amp = 15 * math.exp(-c / 30 * 3.5) * (0.6 + 0.4 * abs(math.sin(c * 1.7)))
    for r in range(13):
        y = 14.5 + r * 2.6; on = abs(y - 30) <= amp
        circ(5 + c * 2.1, y, 0.55, "#fff" if on else "#2b2523", 'filter="url(#glow)"' if on else "")
t("HALL  2.4 S", 62, 44.2, 2.2, "end", fill=BRAND_RED, **DOT)
# ---- LOAD IR ----
BX, BY = 50, -8
circ(BX, BY, 7.6, "url(#frostT)", 'filter="url(#sh)"')
plan(BX, BY - 0.6, "FILE", "#fff", True)
t("LOAD IR", BX, BY - 10, 1.7, fill="#555")
t("IR", 34, 7.5, 1.6, fill="#555")
# ---- knob row ----
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
for i, (l, c, v, n_) in enumerate((("PRE", "#e3e3e0", 0.2, N("0", "", "200")), ("LOW CUT", "#e3e3e0", 0.3, N("20", "", "1K")),
                                   ("HIGH CUT", "#e3e3e0", 0.7, N("2K", "", "20K")), ("MIX", "#0d0d0f", 0.35, N("0", "", "100")))):
    knob(-51 + i * 34, -40, c, "#111" if c == "#e3e3e0" else "#fff", l, v, n_)
a("</svg>")
open("out/room_plan.svg", "w").write("\n".join(o))
