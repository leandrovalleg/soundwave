# ROOM (convolution reverb, space family teal): three shape proposals. python3 room_shapes.py -> out/room_shapes.svg
import math
SRCW = open("wall_shapes.py").read()
exec(SRCW[:SRCW.index("# ============ 1.")].replace("W, H = 900, 640", "W, H = 900, 560").replace('ACC = FAMILIES["dynamics"][1]', 'ACC = FAMILIES["space"][1]'))
FR = "#d8f1f3"; FRS = "#b5dfe3"
def frostbtn(x, y, r=10, lbl="LOAD IR"):
    C(x, y, r, FR, 'filter="url(#s)"')
    for dx, dy in ((-3, -2), (-1.5, -2), (0, -2), (1.5, -2), (3, -2), (-3, 0), (3, 0), (-3, 2), (3, 2), (-3, -4), (-1.5, -4), (1.5, 2), (0, 2), (-1.5, 2)):
        C(x + dx, y + dy, 0.6, "#fff", 'filter="url(#g)"')
    T(x, y + r + 9, lbl, 5.5, "#555")
def ir(x0, y0, w, h):                                  # impulse response as dot decay
    for c in range(int(w / 5)):
        amp = (h / 2 - 3) * math.exp(-c / (w / 5) * 4) * (0.6 + 0.4 * abs(math.sin(c * 1.7)))
        for r in range(int(h / 5)):
            y = y0 + 2.5 + r * 5; on = abs(y - y0 - h / 2) <= amp
            C(x0 + 2.5 + c * 5, y, 1.2, "#fff" if on else "#2b2523", 'filter="url(#g)"' if on else "")
def plan(x, y, kind, s=1.0):                           # tiny room floor plans drawn in dots
    pts = {"ROOM": [(i, j) for i in range(4) for j in range(4) if i in (0, 3) or j in (0, 3)],
           "HALL": [(i, j) for i in range(7) for j in range(3) if i in (0, 6) or j in (0, 2)],
           "PLATE": [(i, 1) for i in range(7)],
           "FILE": [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (0, 1), (4, 1), (0, 2), (4, 2), (0, 3), (1, 3), (2, 3), (2, 2)]}[kind]
    mx = max(p[0] for p in pts); my = max(p[1] for p in pts)
    for i, j in pts: C(x + (i - mx / 2) * 3 * s, y + (j - my / 2) * 3 * s, 0.9 * s, "#fff", 'filter="url(#g)"')

# ============ 1. FLOOR PLANS: four big frosted keys, each one a room drawn in dots (the SPACE choice)
ox = 0; title(ox + 22, 28, "1", "PLANOS", "cuatro teclas translúcidas: cada una, una sala")
R(ox + 35, 100, 240, 290, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
for k, kind in enumerate(("ROOM", "HALL", "PLATE", "FILE")):
    x = ox + 60 + k * 54; on = k == 1
    R(x, 120, 46, 46, 8, "#a9dfe5" if on else FR, f'stroke="{FRS}" filter="url(#s)"'); plan(x + 23, 143, kind); T(x + 23, 180, kind, 5, "#555")
R(ox + 55, 200, 200, 50, 6, "#120f0e"); ir(ox + 55, 200, 200, 50)
knob(ox + 80, 290, ACC, 13, "PRE"); knob(ox + 140, 290, "#e3e3e0", 9, "LOW CUT"); knob(ox + 200, 290, "#e3e3e0", 9, "HIGH CUT")
knob(ox + 80, 350, "#0d0d0f", 9, "MIX"); frostbtn(ox + 225, 350, 10)

# ============ 2. ROTARY: big teal metal selector (same knob form) with the 4 rooms around it in dots
ox = 300; title(ox + 22, 28, "2", "SELECTOR", "selector de metal con las salas alrededor")
R(ox + 30, 110, 250, 260, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
C(ox + 110, 200, 30, ACC, 'filter="url(#s)"'); R(ox + 108, 172, 4, 16, 2, "#fff")
for k, kind in enumerate(("ROOM", "HALL", "PLATE", "FILE")):
    t_ = math.radians(-135 + k * 90); x = ox + 110 + math.sin(t_) * 50; y = 200 - math.cos(t_) * 50
    plan(x, y, kind, 0.9); T(x, y + 14, kind, 5, "#555")
R(ox + 185, 140, 80, 46, 6, "#120f0e"); ir(ox + 185, 140, 80, 46)
for i, l in enumerate(("PRE", "LOW CUT", "HIGH CUT", "MIX")): knob(ox + 65 + i * 50, 320, "#e3e3e0" if i < 3 else "#0d0d0f", 7, l)
frostbtn(ox + 235, 230, 10)

# ============ 3. TWO ROOMS: the body is two volumes, a small cube (room) attached to a long hall; IR runs across
ox = 600; title(ox + 22, 28, "3", "DOS SALAS", "un cubo pequeño pegado a una sala alargada")
R(ox + 25, 170, 260, 180, 12, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 175, 95, 110, 110, 12, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
for k, kind in enumerate(("ROOM", "HALL", "PLATE", "FILE")):
    x = ox + 188 + (k % 2) * 46; y = 108 + (k // 2) * 46; on = k == 1
    R(x, y, 38, 38, 7, "#a9dfe5" if on else FR, f'stroke="{FRS}"'); plan(x + 19, y + 19, kind, 0.8)
R(ox + 40, 215, 125, 40, 6, "#120f0e"); ir(ox + 40, 215, 125, 40)
for i, l in enumerate(("PRE", "LOW CUT", "HIGH CUT", "MIX")): knob(ox + 60 + i * 50, 300, "#e3e3e0" if i < 3 else "#0d0d0f", 7, l)
frostbtn(ox + 250, 250, 9)
a("</svg>")
open("out/room_shapes.svg", "w").write("\n".join(o))
