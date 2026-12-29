# CRUSH (bitcrusher, drive family pink): three shape proposals. python3 crush_shapes.py -> out/crush_shapes.svg
import math
SRCW = open("wall_shapes.py").read()
exec(SRCW[:SRCW.index("# ============ 1.")].replace("W, H = 900, 640", "W, H = 900, 560").replace('ACC = FAMILIES["dynamics"][1]', 'ACC = FAMILIES["drive"][1]'))
def frostbtn(x, y, r=10, lbl="FILTER"):
    C(x, y, r, "#ffdbe7", 'filter="url(#s)"')
    for k in range(7): C(x - 4.5 + k * 1.5, y - 2 + (3 if k < 3 else 3 - (k - 2) * 1.2), 0.8, BRAND_RED, 'filter="url(#g)"')
    T(x, y + r + 9, lbl, 5.5, "#555")
def stairs(x0, y0, w, h, steps=8):                  # quantized sine as dot staircase
    for c in range(int(w / 5)):
        p = c / (w / 5); v = round((math.sin(p * 2 * math.pi) * 0.5 + 0.5) * (steps - 1)) / (steps - 1)
        for r in range(int(h / 5)):
            on = abs(r - v * (h / 5 - 1)) < 0.6
            C(x0 + 2.5 + c * 5, y0 + h - 2.5 - r * 5, 1.3, BRAND_RED if on else "#2b2523", 'filter="url(#g)"' if on else "")

# ============ 1. STAIRS: the body's top edge is quantized into steps, dot staircase screen
ox = 0; title(ox + 22, 28, "1", "ESCALERA", "el perfil del cuerpo está cuantizado")
pts = [(30, 380), (280, 380)]; x = 280; y = 140
for k in range(6): pts += [(x, y + k * 0), ]
a(f'<path d="M30,380 L280,380 L280,120 L240,120 L240,135 L200,135 L200,150 L160,150 L160,165 L120,165 L120,180 L30,180 Z" transform="translate({ox},0)" fill="#f2f2f0" stroke="#d6d6d4" filter="url(#d)"/>')
R(ox + 45, 195, 220, 60, 6, "#120f0e"); stairs(ox + 45, 195, 220, 60)
knob(ox + 80, 295, ACC, 15, "BITS"); knob(ox + 150, 295, "#e3e3e0", 11, "RATE"); knob(ox + 220, 295, "#55565a", 9, "JITTER")
for i, l in enumerate(("MIX", "OUT")): knob(ox + 70 + i * 55, 350, "#0d0d0f", 7, l)
frostbtn(ox + 235, 350, 9)

# ============ 2. PIXEL: big grid of frosted square pixels, the sound drawn at low resolution
ox = 300; title(ox + 22, 28, "2", "PÍXEL", "rejilla de píxeles translúcidos grandes")
R(ox + 35, 90, 240, 290, 12, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
for c in range(8):
    v = round((math.sin(c / 8 * 2 * math.pi) * 0.5 + 0.5) * 5)
    for r in range(6):
        on = r == v
        R(ox + 55 + c * 25, 230 - r * 24, 21, 20, 3, "#ff9db8" if on else "#fbe3ea", 'filter="url(#g)"' if on else 'stroke="#f0c4d2"')
knob(ox + 85, 290, ACC, 14, "BITS"); knob(ox + 155, 290, "#e3e3e0", 10, "RATE"); knob(ox + 225, 290, "#55565a", 9, "JITTER")
for i, l in enumerate(("MIX", "OUT")): knob(ox + 75 + i * 55, 345, "#0d0d0f", 7, l)
frostbtn(ox + 235, 345, 9)

# ============ 3. REGISTER: a row of 16 bit lamps behind a metal bar, unused bits go dark
ox = 600; title(ox + 22, 28, "3", "REGISTRO", "una lámpara por bit: los que recortas se apagan")
R(ox + 25, 130, 260, 230, 12, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 40, 145, 230, 42, 6, ACC, 'filter="url(#s)"')
for b in range(16):
    on = b < 6
    C(ox + 54 + b * 13.5, 160, 4.5, "#ffdbe7" if on else "#3a2a30", 'filter="url(#g)"' if on else ""); T(ox + 54 + b * 13.5, 180, str(16 - b), 4.5, "#fff")
knob(ox + 80, 240, ACC, 14, "BITS"); knob(ox + 155, 240, "#e3e3e0", 10, "RATE"); knob(ox + 230, 240, "#55565a", 9, "JITTER")
for i, l in enumerate(("MIX", "OUT")): knob(ox + 70 + i * 55, 310, "#0d0d0f", 7, l)
frostbtn(ox + 240, 310, 9)
a("</svg>")
open("out/crush_shapes.svg", "w").write("\n".join(o))
