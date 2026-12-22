# WALL: three proposals built on the user's references (modular mic: stacked blocks + side fin + edge buttons;
# CD sampler: portrait plate, big round hero overhanging, segment readouts, screw clusters).
# python3 wall_shapes.py -> out/wall_shapes.svg
import math
from colors import FAMILIES, BRAND_RED
ACC = FAMILIES["dynamics"][1]
o = []; a = o.append
W, H = 900, 640
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a('''<defs><filter id="d" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="5" stdDeviation="6" flood-opacity=".22"/></filter>
<filter id="s"><feDropShadow dx=".6" dy="1.4" stdDeviation="1" flood-opacity=".35"/></filter>
<filter id="g"><feGaussianBlur stdDeviation="1.3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="disc" cx=".42" cy=".38" r=".75"><stop offset="0" stop-color="#ffb06a"/><stop offset=".55" stop-color="#ff7a1a"/><stop offset="1" stop-color="#b9500f"/></radialGradient>
<radialGradient id="jw" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffd2c8"/><stop offset=".35" stop-color="#ff3b22"/><stop offset="1" stop-color="#7a0a06"/></radialGradient>
<linearGradient id="fin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff9a4a"/><stop offset="1" stop-color="#d9600f"/></linearGradient></defs>''')
a(f'<rect width="{W}" height="{H}" fill="#e6e6e4"/>')
def T(x, y, s, size=9, fill="#111", anchor="middle", font="Space Mono", w=700, rot=0):
    tr = f' transform="rotate({rot} {x} {y})"' if rot else ""
    a(f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{w}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" dominant-baseline="central" letter-spacing=".5"{tr}>{s}</text>')
def R(x, y, w, h, r, fill, extra=""): a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>')
def C(x, y, r, fill, extra=""): a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>')
def screw(x, y): C(x, y, 3.2, "#b9babd", 'stroke="#8a8b8e"'); a(f'<path d="M{x-1.8},{y} h3.6 M{x},{y-1.8} v3.6" stroke="#555" stroke-width=".9"/>')
def knob(x, y, col, r=10, lbl=None):
    for i in range(11):
        t = math.radians(-135 + 27 * i); a(f'<line x1="{x+math.sin(t)*(r+3)}" y1="{y-math.cos(t)*(r+3)}" x2="{x+math.sin(t)*(r+5.5)}" y2="{y-math.cos(t)*(r+5.5)}" stroke="#333" stroke-width=".8"/>')
    C(x, y, r, col, 'filter="url(#s)" stroke="#0002"')
    a(f'<line x1="{x}" y1="{y}" x2="{x-r*0.45}" y2="{y-r*0.7}" stroke="{"#111" if col in ("#e3e3e0",) else "#fff"}" stroke-width="2.2" stroke-linecap="round"/>')
    if lbl: T(x, y + r + 12, lbl, 6.5)
def key(x, y, fill="#f1f1ee", leg="", led=None, lf="#222"):
    R(x - 10, y - 10, 20, 20, 3.5, fill, 'filter="url(#s)" stroke="#0003"'); T(x, y, leg, 6, lf)
    if led is not None: C(x + 8, y - 14, 1.4, BRAND_RED if led else "#555")
def seg(x, y, w, txt, cap):
    R(x, y, w, 16, 2, "#120f0e"); T(x + w / 2, y + 8, txt, 10, BRAND_RED, font="Doto", w=900); T(x + w / 2, y - 7, cap, 5.5, "#555")
def title(x, y, n, name, sub):
    T(x, y, n, 13, ACC, "start"); T(x + 18, y, name, 11.5, "#111", "start"); T(x + 18, y + 15, sub, 7.5, "#666", "start", w=400)

# ============ 1. MODULE STACK (from the mic): grille block over a white body, orange side fin, edge keys ============
ox = 0; title(ox + 22, 28, "1", "MODULO APILADO", "bloque rejilla + cuerpo, aleta lateral")
# fin behind, left
a(f'<path d="M{ox+92},{140} L{ox+58},{168} L{ox+58},{318} Q{ox+58},{330} {ox+70},{330} L{ox+96},{330} Z" fill="url(#fin)" filter="url(#d)"/>')
C(ox + 74, 250, 7.5, "#b9babd", 'filter="url(#s)"'); C(ox + 74, 250, 5.5, "url(#jw)", 'filter="url(#g)"'); T(ox + 74, 266, "LIMIT", 5.5, "#fff")
# grille block (graphite, meters glow through holes)
R(ox + 88, 110, 150, 150, 10, "#56575b", 'filter="url(#d)"')
for c in range(12):
    for r in range(12):
        x, y = ox + 100 + c * 11.5, 122 + r * 11.5
        lvlL, lvlR = 8, 9
        on = (c in (2, 3) and r >= 12 - lvlL) or (c in (8, 9) and r >= 12 - lvlR) or (c in (5, 6) and r < 3)
        col = (BRAND_RED if (r < 3 and c in (5, 6)) or (on and r < 5) else "#f2ede8") if on else "#1d1d1f"
        C(x, y, 3.6, col, 'filter="url(#g)"' if on else "")
T(ox + 128, 272, "IN", 5.5, "#666"); T(ox + 163, 272, "GR", 5.5, "#666"); T(ox + 198, 272, "OUT", 5.5, "#666")
# white body below, screws in corners
R(ox + 88, 262, 150, 205, 10, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
for sx, sy in ((ox + 98, 272), (ox + 228, 272), (ox + 98, 457), (ox + 228, 457)): screw(sx, sy)
T(ox + 104, 300, "WALL", 18, "#111", "start", "Doto", 900); T(ox + 104, 318, "LIMITER / WL-1", 6, "#555", "start")
seg(ox + 104, 340, 70, "-0.3", "CEILING")
knob(ox + 125, 405, ACC, 15, "INPUT"); knob(ox + 195, 395, "#e3e3e0", 9, "CEIL"); knob(ox + 195, 438, "#0d0d0f", 9, "REL")
# edge keys on the right side (like the mic's side buttons)
R(ox + 238, 300, 9, 22, 3, ACC, 'filter="url(#s)"'); R(ox + 238, 330, 9, 22, 3, "#e3e3e0", 'filter="url(#s)"')
T(ox + 262, 311, "OUT", 5.5, "#555"); T(ox + 260, 341, "IN", 5.5, "#555")

# ============ 2. DISC PLATE (from the CD sampler): portrait plate, orange GR platter overhanging ============
ox = 300; title(ox + 22, 28, "2", "PLATO", "placa vertical, disco GR que sobresale")
R(ox + 55, 80, 190, 400, 8, "#cfd0d2", 'filter="url(#d)"'); R(ox + 57, 82, 186, 396, 7, "#e4e5e6")
for sx, sy in ((ox + 66, 92), (ox + 76, 92), (ox + 66, 102), (ox + 224, 92), (ox + 234, 92), (ox + 234, 102)): screw(sx, sy)
# platter: orange anodized disc partly outside the plate, dot ring = GR, spins with gain reduction
C(ox + 178, 190, 82, "#1a1a1a", 'filter="url(#d)"'); C(ox + 178, 190, 78, "url(#disc)")
for i in range(48):
    t = 2 * math.pi * i / 48; lit = i < 8
    C(ox + 178 + math.sin(t) * 64, 190 - math.cos(t) * 64, 2.1, BRAND_RED if lit else "#ffd2b0", 'filter="url(#g)"' if lit else "")
C(ox + 178, 190, 20, "#e9e9e7", 'stroke="#b9babd" stroke-width="3"'); C(ox + 178, 190, 6, "#56575b")
T(ox + 178, 140, "GAIN REDUCTION", 5.5, "#fff")
T(ox + 70, 128, "WALL", 15, "#111", "start", "Doto", 900, rot=-90) if False else T(ox + 72, 290, "WALL", 16, "#111", "start", "Doto", 900)
T(ox + 72, 306, "LIMITER / WL-1", 6, "#555", "start")
seg(ox + 70, 335, 50, "-12", "IN"); seg(ox + 125, 335, 50, "2.4", "GR"); seg(ox + 180, 335, 50, "-0.3", "OUT")
knob(ox + 95, 400, ACC, 14, "INPUT"); knob(ox + 155, 400, "#e3e3e0", 10, "CEILING"); knob(ox + 210, 400, "#0d0d0f", 10, "RELEASE")
key(ox + 95, 452, "#f1f1ee", "OUT", True); key(ox + 122, 452, "#f1f1ee", "IN", False)
C(ox + 210, 452, 8, "#b9babd", 'filter="url(#s)"'); C(ox + 210, 452, 6, "url(#jw)", 'filter="url(#g)"'); T(ox + 180, 452, "LIMIT", 5.5)

# ============ 3. OFFSET SLABS (mic block logic, landscape): graphite meter slab riding on a white base ============
ox = 600; title(ox + 22, 28, "3", "LOSAS DESPLAZADAS", "losa grafito sobre base blanca")
R(ox + 28, 200, 250, 250, 12, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')                       # white base
R(ox + 78, 120, 210, 150, 12, "#2a2b2e", 'filter="url(#d)"')                                         # graphite slab, offset up-right
for r in range(3):
    for i in range(28):
        lit = i < [22, 19, 24][r]
        R(ox + 96 + i * 6.4, 150 + r * 12, 4.2, 6, 1, (BRAND_RED if i > 22 else "#f2ede8") if lit else "#3a3a3d", 'filter="url(#g)"' if lit else "")
T(ox + 92, 140, "IN", 5.5, "#888", "end"); T(ox + 92, 152, "", 5); T(ox + 92, 166, "GR", 5.5, "#888", "end")
seg(ox + 96, 205, 70, "-0.3", "CEILING")
T(ox + 182, 213, "WALL", 18, "#e9e9e7", "start", "Doto", 900)
for sx, sy in ((ox + 88, 130), (ox + 278, 130), (ox + 88, 260), (ox + 278, 260)): screw(sx, sy)
knob(ox + 75, 330, ACC, 17, "INPUT GAIN"); knob(ox + 150, 320, "#e3e3e0", 10, "CEILING"); knob(ox + 205, 320, "#0d0d0f", 10, "RELEASE")
key(ox + 150, 395, "#ff8a33", "OUT", True, "#fff"); key(ox + 178, 395, "#ff8a33", "IN", False, "#fff")
C(ox + 235, 395, 8, "#b9babd", 'filter="url(#s)"'); C(ox + 235, 395, 6, "url(#jw)", 'filter="url(#g)"'); T(ox + 235, 413, "LIMIT", 5.5)
T(ox + 40, 435, "LIMITER / WL-1", 6, "#555", "start")
a("</svg>")
open("out/wall_shapes.svg", "w").write("\n".join(o))
