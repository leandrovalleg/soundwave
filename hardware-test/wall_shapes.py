# WALL: four silhouette directions on one sheet (rough placement only). python3 wall_shapes.py -> out/wall_shapes.svg
import math
from colors import FAMILIES, BRAND_RED
ACC = FAMILIES["dynamics"][1]
o = []; a = o.append
PW, PH = 450, 300                                       # panel size px
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW*2}" height="{PH*2+40}" viewBox="0 0 {PW*2} {PH*2+40}">')
a('<defs><filter id="d"><feDropShadow dx="0" dy="4" stdDeviation="5" flood-opacity=".22"/></filter>'
  '<filter id="g"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
a(f'<rect width="{PW*2}" height="{PH*2+40}" fill="#e6e6e4"/>')
def T(x, y, s, size=11, fill="#111", anchor="middle", font="Space Mono", w=700):
    a(f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{w}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" dominant-baseline="central" letter-spacing=".6">{s}</text>')
def knob(x, y, col, r=11):
    a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="#0003"/><line x1="{x}" y1="{y}" x2="{x-4}" y2="{y-7}" stroke="{"#fff" if col != "#e3e3e0" else "#111"}" stroke-width="2.4" stroke-linecap="round"/>')
def key(x, y): a(f'<rect x="{x-11}" y="{y-11}" width="22" height="22" rx="4" fill="#ff8a33" stroke="#0004"/>')
def dots_v(x, y0, y1, lit, w=3):
    n = int((y1 - y0) / 6)
    for i in range(n):
        for k in range(w):
            on = i >= n - lit
            a(f'<rect x="{x + k*5 - 2}" y="{y1 - i*6 - 2}" width="4" height="4" rx=".8" fill="{BRAND_RED if on and i > n-4 else ("#f2ede8" if on else "#3a3330")}"/>')
def win(path): a(f'<path d="{path}" fill="#120f0e"/>')
def body(path): a(f'<path d="{path}" fill="#d4d5d7" filter="url(#d)"/>'); a(f'<path d="{path}" fill="#e9e9e7" transform="translate(0 0)" stroke="#c9cacc" stroke-width="2"/>')
def label(px, py, n, title, sub):
    T(px + 18, py + 22, n, 13, ACC, "start"); T(px + 40, py + 22, title, 12, "#111", "start"); T(px + 40, py + 38, sub, 9.5, "#666", "start", w=400)
def glass(x, y): T(x, y, "WALL", 15, "#111", "start", "Doto", 900)

# A — FLAT-TOP CAPSULE: a stadium sliced flat on top = the ceiling the limiter never crosses
px, py = 0, 0; label(px, py, "A", "CAPSULA CORTADA", "techo plano = el ceiling")
body(f"M{px+105},{py+95} L{px+345},{py+95} A118,118 0 0 1 {px+345},{py+270} L{px+105},{py+270} A118,118 0 0 1 {px+105},{py+95} Z".replace("A118,118 0 0 1", "A88,88 0 0 1"))
a(f'<line x1="{px+105}" y1="{py+95}" x2="{px+345}" y2="{py+95}" stroke="{BRAND_RED}" stroke-width="3"/>')
glass(px + 60, py + 120)
win(f"M{px+150},{py+140} h200 a12,12 0 0 1 0,24 h-200 a12,12 0 0 1 0,-24 Z")
for i in range(30): a(f'<rect x="{px+160+i*6.4}" y="{py+150}" width="4" height="4" fill="{BRAND_RED if i > 24 else ("#f2ede8" if i < 22 else "#3a3330")}"/>')
knob(px + 110, py + 215, ACC, 16); knob(px + 225, py + 215, "#e3e3e0"); knob(px + 300, py + 215, "#0d0d0f"); key(px + 360, py + 205)

# B — STANDING MONOLITH: the wall itself, upright; meters run its height
px, py = PW, 0; label(px, py, "B", "MONOLITO VERTICAL", "el muro de pie, medidores a lo alto")
body(f"M{px+170},{py+60} h110 a18,18 0 0 1 18,18 v200 a18,18 0 0 1 -18,18 h-110 a18,18 0 0 1 -18,-18 v-200 a18,18 0 0 1 18,-18 Z")
T(px + 225, py + 80, "WALL", 13, "#111", "middle", "Doto", 900)
win(f"M{px+180},{py+95} h90 v100 h-90 Z")
dots_v(px + 190, py + 100, py + 190, 12); dots_v(px + 235, py + 100, py + 190, 14)
knob(px + 200, py + 225, ACC, 14); knob(px + 252, py + 225, "#e3e3e0", 9); knob(px + 252, py + 258, "#0d0d0f", 9); key(px + 200, py + 262)

# C — TERRACE: a raised ridge across the back (the wall) holding the meter, low deck for the controls
px, py = 0, PH + 20; label(px, py, "C", "TERRAZA", "cresta elevada detras con el medidor")
body(f"M{px+50},{py+120} q0,-30 30,-30 h290 q30,0 30,30 v120 q0,22 -22,22 h-306 q-22,0 -22,-22 Z")
a(f'<path d="M{px+50},{py+150} h350" stroke="#bfc0c2" stroke-width="3"/>'); a(f'<path d="M{px+50},{py+153} h350" stroke="#ffffff" stroke-width="1.5"/>')
win(f"M{px+120},{py+102} h250 a8,8 0 0 1 0,16 h-250 a8,8 0 0 1 0,-16 Z")
for i in range(38): a(f'<rect x="{px+128+i*6.3}" y="{py+108}" width="4" height="4" fill="{BRAND_RED if i > 32 else ("#f2ede8" if i < 28 else "#3a3330")}"/>')
glass(px + 64, py + 110)
knob(px + 110, py + 205, ACC, 18); knob(px + 200, py + 205, "#e3e3e0"); knob(px + 260, py + 205, "#0d0d0f"); key(px + 330, py + 198); key(px + 360, py + 198)

# D — DAM / TRAPEZOID: wide base, leaning sides, flat crest
px, py = PW, PH + 20; label(px, py, "D", "PRESA", "trapecio: base ancha, cresta plana")
body(f"M{px+120},{py+80} h210 q14,0 18,14 l42,160 q4,16 -12,16 h-314 q-16,0 -12,-16 l42,-160 q4,-14 18,-14 Z")
T(px + 225, py + 100, "WALL", 13, "#111", "middle", "Doto", 900)
win(f"M{px+140},{py+118} h170 l6,30 h-182 Z")
for r in range(3):
    for i in range(26): a(f'<rect x="{px+142+i*6.6}" y="{py+124+r*7}" width="4" height="4" fill="{BRAND_RED if i > 21 else ("#f2ede8" if i < 18 - r*3 else "#3a3330")}"/>')
knob(px + 150, py + 215, "#e3e3e0"); knob(px + 225, py + 210, ACC, 18); knob(px + 300, py + 215, "#0d0d0f"); key(px + 120, py + 250); key(px + 330, py + 250)
a("</svg>")
open("out/wall_shapes.svg", "w").write("\n".join(o))
