# SWIRL (chorus, mod family violet): three shape proposals. python3 swirl_shapes.py -> out/swirl_shapes.svg
import math
SRCW = open("wall_shapes.py").read()
exec(SRCW[:SRCW.index("# ============ 1.")].replace("W, H = 900, 640", "W, H = 900, 560").replace('ACC = FAMILIES["dynamics"][1]', 'ACC = FAMILIES["mod"][1]'))
FR = "#cdbdf5"; FRS = "#b19ded"; GL = 'filter="url(#g)"'
def frostbtn(x, y, r=10, lbl="BYPASS"):
    C(x, y, r, FR, 'filter="url(#s)"')
    for k in range(9): t_ = k / 8 * 2 * math.pi; C(x + math.cos(t_ * 0.9) * (1 + k * 0.45), y + math.sin(t_ * 0.9) * (1 + k * 0.45), 0.6, "#fff", GL)
    T(x, y + r + 9, lbl, 5.5, "#555")

# ============ 1. WHIRLPOOL: a big frosted violet disc with a dot spiral (rate spins it, depth opens it)
ox = 0; title(ox + 22, 28, "1", "REMOLINO", "disco translúcido con una espiral de puntos")
R(ox + 35, 100, 240, 290, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
C(ox + 155, 185, 66, FR, f'stroke="{FRS}"')
for k in range(70):
    t_ = k * 0.42; r_ = 6 + k * 0.82; C(ox + 155 + math.cos(t_) * r_, 185 + math.sin(t_) * r_, 1.2, "#fff", GL)
knob(ox + 75, 295, ACC, 13, "RATE"); knob(ox + 135, 295, "#e3e3e0", 9, "DEPTH"); knob(ox + 195, 295, "#e3e3e0", 9, "DELAY")
knob(ox + 75, 350, "#0d0d0f", 8, "FEEDBK"); knob(ox + 135, 350, "#0d0d0f", 8, "MIX"); frostbtn(ox + 240, 350, 10)

# ============ 2. VOICES: three translucent pills side by side, offset in height = detuned copies of the voice
ox = 300; title(ox + 22, 28, "2", "VOCES", "tres cápsulas translúcidas desfasadas")
R(ox + 35, 100, 240, 290, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
for k, dy in enumerate((0, -14, 8)):
    x = ox + 85 + k * 70
    R(x - 22, 125 + dy, 44, 120, 22, FR, f'stroke="{FRS}" filter="url(#s)"')
    for j in range(14):
        C(x + math.sin(j * 0.6 + k * 1.3) * 10, 135 + dy + j * 7.5, 1.2, "#fff", GL)
knob(ox + 75, 295, ACC, 13, "RATE"); knob(ox + 135, 295, "#e3e3e0", 9, "DEPTH"); knob(ox + 195, 295, "#e3e3e0", 9, "DELAY")
knob(ox + 75, 350, "#0d0d0f", 8, "FEEDBK"); knob(ox + 135, 350, "#0d0d0f", 8, "MIX"); frostbtn(ox + 240, 350, 10)

# ============ 3. TWIN: two overlapping frosted circles (dry + delayed voice); the overlap beats brighter
ox = 600; title(ox + 22, 28, "3", "GEMELOS", "dos círculos translúcidos que se solapan")
R(ox + 25, 120, 260, 250, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
C(ox + 120, 190, 50, FR, f'stroke="{FRS}" opacity=".85"'); C(ox + 190, 190, 50, FR, f'stroke="{FRS}" opacity=".85"')
for i in range(-6, 7):
    for j in range(-6, 7):
        x, y = ox + 155 + i * 7, 190 + j * 7
        d1 = math.hypot(x - ox - 120, y - 190) < 46; d2 = math.hypot(x - ox - 190, y - 190) < 46
        if d1 and d2: C(x, y, 1.3, "#fff", GL)
knob(ox + 70, 290, ACC, 13, "RATE")
for i, l in enumerate(("DEPTH", "DELAY", "FEEDBK", "MIX")): knob(ox + 120 + i * 42, 290, "#e3e3e0" if i < 2 else "#0d0d0f", 7, l)
frostbtn(ox + 245, 340, 9)
a("</svg>")
open("out/swirl_shapes.svg", "w").write("\n".join(o))
