# TIDE (wavetable synth): three shape proposals. python3 tide_shapes.py -> out/tide_shapes.svg
import math
SRCW = open("wall_shapes.py").read()
exec(SRCW[:SRCW.index("# ============ 1.")].replace("W, H = 900, 640", "W, H = 900, 1000").replace('ACC = FAMILIES["dynamics"][1]', 'ACC = FAMILIES["instrument"][1]'))

def wave(x0, y0, w, h, rows, frames=True):            # dot waterfall: stacked frames morphing sine -> saw
    for r in range(rows):
        m = r / (rows - 1); oy = y0 + h - 14 - r * (h - 28) / rows; ox = x0 + 14 + r * 6
        for i in range(0, 36):
            p = i / 35; v = (1 - m) * math.sin(2 * math.pi * p) + m * (2 * (p % 1) - 1)
            hi = r == rows // 2
            C(ox + p * (w - 40 - rows * 6), oy - v * 9, 1.3 if hi else 0.9, BRAND_RED if hi else ("#f2ede8" if frames else "#5a524d"), 'filter="url(#g)"' if hi else "")

# ============ 1. WAVE DESK: wide desk, waterfall window in the middle, two oscillators either side
oy = 0; title(22, oy + 28, "1", "PUPITRE", "ventana cascada en el centro, osciladores a cada lado")
R(60, oy + 70, 780, 230, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(300, oy + 90, 300, 120, 8, "#120f0e"); wave(300, oy + 90, 300, 120, 9)
T(450, oy + 222, "BASIC  ·  POS 0.60  ·  UNI 4", 6, "#555")
for side, x0, lbl in ((0, 80, "OSC A"), (1, 620, "OSC B")):
    T(x0 + 100, oy + 92, lbl, 7, "#111")
    knob(x0 + 100, oy + 140, ACC if side == 0 else "#e3e3e0", 20, "POSITION")
    for k in range(5): key(x0 + 20 + k * 40, oy + 200, "#f1f1ee", "BHVCD"[k], k == (0 if side == 0 else 2))
for i, (l, c) in enumerate((("CUT", "#e3e3e0"), ("RES", "#e3e3e0"), ("ENV", "#55565a"), ("A", "#0d0d0f"), ("D", "#0d0d0f"), ("S", "#0d0d0f"), ("R", "#0d0d0f"), ("LFO", "#55565a"), ("AMT", "#55565a"), ("VOL", ACC))):
    knob(140 + i * 66, oy + 262, c, 9, l)
for sx, sy in ((72, oy + 82), (828, oy + 82), (72, oy + 288), (828, oy + 288)): screw(sx, sy)

# ============ 2. STRIP RACK: GATE-style strips side by side, one per section, with I/O tabs
oy = 330; title(22, oy + 28, "2", "TIRAS", "un módulo por sección, unidos como un rack")
names = ["OSC A", "OSC B", "NOISE", "FILTER", "ENV", "LFO"]
for k, n in enumerate(names):
    x = 70 + k * 128
    R(x + 20, oy + 62, 30, 12, 2, ACC if k < 2 else "#3a3b3e")
    R(x, oy + 70, 120, 240, 8, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
    R(x + 10, oy + 82, 100, 30, 3, "#e3e3e0"); T(x + 60, oy + 97, n, 9, "#111", font="Doto", w=900)
    if k < 2:
        R(x + 10, oy + 120, 100, 40, 4, "#120f0e"); wave(x + 4, oy + 120, 130, 40, 4)
    for j in range(3 if k >= 2 else 2):
        knob(x + 60, oy + (160 if k >= 2 else 185) + j * 36, ACC if (k == 3 and j == 0) else "#e3e3e0", 10, None)
    R(x + 55, oy + 272, 10, 28, 4, "#1a1817"); R(x + 48, oy + 280, 24, 10, 2, ACC if k < 2 else "#c9cacd")
    screw(x + 10, oy + 300); screw(x + 110, oy + 300)

# ============ 3. RIBBON: wide body, long touch ribbon for wavetable position under a dot morph display
oy = 660; title(22, oy + 28, "3", "CINTA", "deslizas el dedo por la tabla de ondas")
R(60, oy + 70, 780, 240, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(90, oy + 90, 720, 70, 8, "#120f0e"); wave(80, oy + 90, 760, 70, 5)
R(90, oy + 172, 720, 18, 9, "#2a2b2e"); R(90 + 720 * 0.6 - 14, oy + 172, 28, 18, 9, ACC, 'filter="url(#s)"')
T(450, oy + 202, "POSITION  —  TOUCH STRIP", 6, "#555")
for k in range(5): key(120 + k * 34, oy + 240, "#f4dcda" if k == 0 else "#ecebe8", "BHVCD"[k], k == 0)
T(188, oy + 268, "TABLE", 6, "#555")
for i, (l, c) in enumerate((("CUT", ACC), ("RES", "#e3e3e0"), ("ENV", "#55565a"), ("ATT", "#0d0d0f"), ("REL", "#0d0d0f"), ("LFO", "#55565a"), ("VOL", "#e3e3e0"))):
    knob(330 + i * 70, oy + 250, c, 11, l)
for sx, sy in ((72, oy + 82), (828, oy + 82), (72, oy + 298), (828, oy + 298)): screw(sx, sy)
a("</svg>")
open("out/tide_shapes.svg", "w").write("\n".join(o))
