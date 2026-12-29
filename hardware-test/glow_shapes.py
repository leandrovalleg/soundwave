# GLOW (tube saturation, drive family pink): three shape proposals. python3 glow_shapes.py -> out/glow_shapes.svg
import math
SRCW = open("wall_shapes.py").read()
exec(SRCW[:SRCW.index("# ============ 1.")].replace("W, H = 900, 640", "W, H = 900, 560").replace('ACC = FAMILIES["dynamics"][1]', 'ACC = FAMILIES["drive"][1]'))
def frostbtn(x, y, r=11, lbl="BYPASS"):
    C(x, y, r, "#ffdbe7", 'filter="url(#s)"')
    for k in range(5): C(x - 4 + k * 2, y + 2 - 4 * math.sin(k / 4 * math.pi), 0.9, BRAND_RED, 'filter="url(#g)"')
    T(x, y + r + 9, lbl, 5.5, "#555")
def filament(cx, y0, y1, w):                       # dot-matrix filament glowing inside a frosted tube
    for r in range(int((y1 - y0) / 5)):
        for c in range(int(w / 5)):
            x = cx - w / 2 + 2.5 + c * 5; y = y0 + 2.5 + r * 5
            hot = abs(x - cx) < 6 and r % 2 == 0
            C(x, y, 1.3, BRAND_RED if hot else "#f4c8d4", 'filter="url(#g)"' if hot else "")

# ============ 1. VALVE: tall frosted tube window in a white tower, drive knob in pink metal
ox = 0; title(ox + 22, 28, "1", "VÁLVULA", "ventana de tubo translúcida con filamento a puntos")
R(ox + 85, 70, 140, 330, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 125, 85, 60, 120, 30, "#fbe3ea", 'stroke="#f0c4d2"'); filament(ox + 155, 100, 195, 40)
knob(ox + 155, 250, ACC, 20, "DRIVE")
for i, l in enumerate(("WARMTH", "TONE")): knob(ox + 120 + i * 70, 315, "#e3e3e0", 9, l)
for i, l in enumerate(("MIX", "OUTPUT")): knob(ox + 120 + i * 70, 365, "#0d0d0f", 9, l)
frostbtn(ox + 155, 395 - 5, 0) if False else None

# ============ 2. FURNACE: square cube with round frosted porthole; heat rings of dots grow with drive
ox = 300; title(ox + 22, 28, "2", "HORNO", "mirilla redonda: el calor crece con el drive")
R(ox + 30, 90, 250, 250, 16, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
C(ox + 110, 175, 56, "#fbe3ea", 'stroke="#f0c4d2"')
for ring in range(4):
    n = 8 + ring * 6
    for k in range(n):
        t_ = 2 * math.pi * k / n; rr_ = 10 + ring * 11; hot = ring < 2
        C(ox + 110 + math.cos(t_) * rr_, 175 + math.sin(t_) * rr_, 1.4, BRAND_RED if hot else "#f4c8d4", 'filter="url(#g)"' if hot else "")
knob(ox + 225, 150, ACC, 16, "DRIVE"); knob(ox + 225, 215, "#e3e3e0", 9, "WARMTH")
for i, l in enumerate(("TONE", "MIX", "OUTPUT")): knob(ox + 75 + i * 50, 290, "#e3e3e0" if i == 0 else "#0d0d0f", 8, l)
frostbtn(ox + 245, 290, 9)

# ============ 3. HEATSINK: wide low body with pink anodized fins (real: heat sink), dot glow strip under them
ox = 600; title(ox + 22, 28, "3", "DISIPADOR", "aletas de metal rosa sobre una franja que brilla")
R(ox + 25, 130, 260, 200, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 40, 145, 230, 50, 6, "#fbe3ea", 'stroke="#f0c4d2"')
for c in range(44):
    hot = 14 < c < 30
    C(ox + 46 + c * 5, 170, 1.4, BRAND_RED if hot else "#f4c8d4", 'filter="url(#g)"' if hot else "")
for k in range(9): R(ox + 52 + k * 25, 140, 6, 60, 2, ACC, 'filter="url(#s)"')
knob(ox + 90, 250, ACC, 15, "DRIVE")
for i, l in enumerate(("WARMTH", "TONE", "MIX", "OUT")): knob(ox + 140 + i * 32, 250, "#e3e3e0" if i < 2 else "#0d0d0f", 7, l)
frostbtn(ox + 250, 305, 9)
a("</svg>")
open("out/glow_shapes.svg", "w").write("\n".join(o))
