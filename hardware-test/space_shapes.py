# SPACE (algorithmic reverb, space family teal): three shape proposals. python3 space_shapes.py -> out/space_shapes.svg
import math
SRCW = open("wall_shapes.py").read()
exec(SRCW[:SRCW.index("# ============ 1.")].replace("W, H = 900, 640", "W, H = 900, 560").replace('ACC = FAMILIES["dynamics"][1]', 'ACC = FAMILIES["space"][1]'))
FR = "#d8f1f3"; FRS = "#b5dfe3"
def frostbtn(x, y, r=10, lbl="BYPASS"):
    C(x, y, r, FR, 'filter="url(#s)"')
    for k, rr_ in enumerate((1.5, 3.5, 5.5)):
        for j in range(5 + k * 3):
            t_ = math.pi * (0.15 + 0.7 * j / (4 + k * 3)); C(x + math.cos(t_) * rr_, y + 2 - math.sin(t_) * rr_, 0.75, BRAND_RED, 'filter="url(#g)"')
    T(x, y + r + 9, lbl, 5.5, "#555")

# ============ 1. DOME: a frosted hemisphere rises from the cube; dot rings inside spread out with SIZE
ox = 0; title(ox + 22, 28, "1", "CÚPULA", "cúpula translúcida: los anillos crecen con el tamaño")
R(ox + 35, 110, 240, 270, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
C(ox + 155, 190, 62, FR, f'stroke="{FRS}" filter="url(#s)"')
for ring in range(5):
    n = 10 + ring * 6
    for k in range(n):
        t_ = 2 * math.pi * k / n; rr_ = 9 + ring * 10.5; hot = ring < 3
        C(ox + 155 + math.cos(t_) * rr_, 190 + math.sin(t_) * rr_, 1.3 if hot else 1.1, BRAND_RED if hot else "#8fc7cd", 'filter="url(#g)"' if hot else "")
knob(ox + 75, 290, ACC, 14, "SIZE"); knob(ox + 135, 290, "#e3e3e0", 9, "DAMP"); knob(ox + 190, 290, "#e3e3e0", 9, "WIDTH")
for i, l in enumerate(("PRE", "LOW CUT", "MIX")): knob(ox + 75 + i * 60, 345, "#0d0d0f", 7, l)
frostbtn(ox + 248, 345, 9)

# ============ 2. POOL: wide low body, oval frosted window; ripples of dots decay from left to right (the tail)
ox = 300; title(ox + 22, 28, "2", "ESTANQUE", "ventana ovalada: la cola se apaga hacia la derecha")
R(ox + 20, 130, 270, 210, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
a(f'<ellipse cx="{ox+155}" cy="190" rx="118" ry="40" fill="{FR}" stroke="{FRS}"/>')
for c in range(36):
    x = ox + 45 + c * 6.3; amp = 28 * math.exp(-c / 12)
    for r in range(7):
        y = 190 + (r - 3) * 9; on = abs(r - 3) * 9 <= amp
        if ((x - ox - 155) / 118) ** 2 + ((y - 190) / 40) ** 2 < 0.9:
            C(x, y, 1.2, BRAND_RED if on and c < 14 else ("#8fc7cd" if on else "#cfe7ea"), 'filter="url(#g)"' if on and c < 14 else "")
knob(ox + 60, 270, ACC, 13, "SIZE")
for i, l in enumerate(("DAMP", "WIDTH", "PRE", "LOW CUT", "MIX")): knob(ox + 105 + i * 33, 270, "#e3e3e0" if i < 2 else "#0d0d0f", 7, l)
frostbtn(ox + 255, 315, 8)

# ============ 3. TERRACES: stepped translucent plates, each step = later reflection, fading in depth
ox = 600; title(ox + 22, 28, "3", "TERRAZAS", "placas translúcidas escalonadas: cada una, un rebote")
R(ox + 35, 100, 240, 290, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
for k in range(5):
    w = 200 - k * 34; R(ox + 155 - w / 2, 115 + k * 22, w, 18, 5, FR, f'stroke="{FRS}" filter="url(#s)"')
    for j in range(int(w / 8)):
        C(ox + 155 - w / 2 + 6 + j * 8, 124 + k * 22, 1.2, BRAND_RED if k < 2 else "#8fc7cd", 'filter="url(#g)"' if k < 2 else "")
knob(ox + 75, 270, ACC, 14, "SIZE"); knob(ox + 135, 270, "#e3e3e0", 9, "DAMP"); knob(ox + 190, 270, "#e3e3e0", 9, "WIDTH")
for i, l in enumerate(("PRE", "LOW CUT", "MIX")): knob(ox + 75 + i * 60, 330, "#0d0d0f", 7, l)
frostbtn(ox + 248, 330, 9)
a("</svg>")
open("out/space_shapes.svg", "w").write("\n".join(o))
