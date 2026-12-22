# SWIRL (chorus, mod family violet) v2: three more elaborate proposals. python3 swirl_shapes.py -> out/swirl_shapes.svg
import math
SRCW = open("wall_shapes.py").read()
exec(SRCW[:SRCW.index("# ============ 1.")].replace("W, H = 900, 640", "W, H = 900, 560").replace('ACC = FAMILIES["dynamics"][1]', 'ACC = FAMILIES["mod"][1]'))
FR = "#cdbdf5"; FRS = "#b19ded"; GL = 'filter="url(#g)"'
def frostbtn(x, y, r=10, lbl="BYPASS"):
    C(x, y, r, FR, 'filter="url(#s)"')
    for k in range(9): t_ = k / 8 * 2 * math.pi; C(x + math.cos(t_ * 0.9) * (1 + k * 0.45), y + math.sin(t_ * 0.9) * (1 + k * 0.45), 0.6, "#fff", GL)
    T(x, y + r + 9, lbl, 5.5, "#555")
def rot(pts, cx, cy, ang):
    c, s = math.cos(ang), math.sin(ang); return [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in pts]
def poly(pts, fill, extra=""): a(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" {extra}/>')

# ============ 1. LAYERS: the body is a stack of frosted violet acrylic sheets, each one twisted a few degrees
# more (the voices, fanning out like a swirl); white top sheet carries the controls. DEPTH twists the fan.
ox = 0; title(ox + 22, 28, "1", "CAPAS", "láminas translúcidas giradas: cada una, una voz")
cx, cy = ox + 155, 245
base = [(cx - 115, cy - 125), (cx + 115, cy - 125), (cx + 115, cy + 125), (cx - 115, cy + 125)]
for k, ang in enumerate((-12, -8, -4)):
    poly(rot(base, cx, cy, math.radians(ang)), FR, f'stroke="{FRS}" opacity="{0.55 + k * 0.12}"')
    for i in range(9):                                   # each layer's edge glows with a dot row
        p = rot([(cx - 105 + i * 26, cy - 118)], cx, cy, math.radians(ang))[0]; C(p[0], p[1], 1.2, "#fff", GL)
R(cx - 115, cy - 125, 230, 250, 12, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
knob(cx - 55, cy - 60, ACC, 15, "RATE"); knob(cx + 5, cy - 60, "#e3e3e0", 10, "DEPTH"); knob(cx + 60, cy - 60, "#e3e3e0", 10, "DELAY")
knob(cx - 55, cy + 15, "#0d0d0f", 8, "FEEDBK"); knob(cx + 5, cy + 15, "#0d0d0f", 8, "MIX"); frostbtn(cx + 60, cy + 15, 10)
R(cx - 85, cy + 60, 170, 30, 5, "#120f0e")
for i in range(28): C(cx - 78 + i * 5.8, cy + 75 + math.sin(i * 0.5) * 7, 1.2, "#fff", GL)

# ============ 2. DRUM: a frosted violet cylinder lies in a slot across the cube, printed with a dot helix;
# it really spins with RATE (a mechanical LFO you can watch), like a tiny rotary speaker drum.
ox = 300; title(ox + 22, 28, "2", "TAMBOR", "cilindro translúcido que gira con el rate")
R(ox + 35, 100, 240, 290, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 50, 120, 210, 80, 10, "#2a2b2e")
a(f'<defs><linearGradient id="drum" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8c76d6"/><stop offset=".45" stop-color="#ddd2fb"/><stop offset="1" stop-color="#6f58c4"/></linearGradient></defs>')
R(ox + 58, 128, 194, 64, 30, "url(#drum)")
for i in range(26):
    for k in range(3):
        ph = i * 0.55 + k * 2.1; y = 160 + math.sin(ph) * 26
        if math.cos(ph) > -0.2: C(ox + 70 + i * 6.9, y, 1.3 * (0.6 + 0.4 * math.cos(ph)), "#fff", GL)
for x in (ox + 55, ox + 255): R(x - 4, 150, 8, 20, 2, ACC)
knob(ox + 80, 255, ACC, 14, "RATE"); knob(ox + 155, 255, "#e3e3e0", 10, "DEPTH"); knob(ox + 225, 255, "#e3e3e0", 10, "DELAY")
knob(ox + 80, 335, "#0d0d0f", 8, "FEEDBK"); knob(ox + 155, 335, "#0d0d0f", 8, "MIX"); frostbtn(ox + 230, 335, 10)

# ============ 3. BUCKETS: a serpentine channel milled into the cube, lined with tiny frosted cells (the
# bucket-brigade delay line of an analog chorus); a light packet travels through them, DELAY sets how far.
ox = 600; title(ox + 22, 28, "3", "CUBETAS", "canal serpenteante de celdas: la línea de retardo")
R(ox + 35, 100, 240, 290, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
path = []
for row in range(4):
    xs = range(8) if row % 2 == 0 else range(7, -1, -1)
    for c in xs: path.append((ox + 70 + c * 24, 130 + row * 30))
    if row < 3: path.append((ox + 70 + (7 if row % 2 == 0 else 0) * 24, 145 + row * 30))
a(f'<polyline points="{" ".join(f"{x},{y}" for x, y in path)}" fill="none" stroke="#2a2b2e" stroke-width="20" stroke-linejoin="round" stroke-linecap="round"/>')
for n, (x, y) in enumerate(path):
    lit = 9 <= n <= 15
    R(x - 7, y - 7, 14, 14, 3, "#f5f0ff" if lit else FR, GL if lit else "")
    if lit: C(x, y, 2, "#fff", GL)
knob(ox + 80, 270, ACC, 14, "RATE"); knob(ox + 155, 270, "#e3e3e0", 10, "DEPTH"); knob(ox + 225, 270, "#e3e3e0", 10, "DELAY")
knob(ox + 80, 345, "#0d0d0f", 8, "FEEDBK"); knob(ox + 155, 345, "#0d0d0f", 8, "MIX"); frostbtn(ox + 230, 345, 10)
a("</svg>")
open("out/swirl_shapes.svg", "w").write("\n".join(o))
