# FLUX (dynamic EQ, one band): three shape proposals. python3 flux_shapes.py -> out/flux_shapes.svg
import math
SRCW = open("wall_shapes.py").read()
exec(SRCW[:SRCW.index("# ============ 1.")].replace("W, H = 900, 640", "W, H = 900, 560").replace('ACC = FAMILIES["dynamics"][1]', 'ACC = FAMILIES["eq"][1]'))
def spec(x0, y0, w, h, cut=0.55):                     # dot spectrum with the dynamic band pulled down (red)
    for i in range(40):
        p = i / 39; base = 0.55 + 0.25 * math.sin(p * 9) * math.exp(-p)
        dip = cut * math.exp(-((p - 0.6) / 0.07) ** 2); v = base - dip * 0.5
        hi = abs(p - 0.6) < 0.08; n = int(v * 8)
        for r in range(8):
            on = r < n; C(x0 + 6 + p * (w - 12), y0 + h - 5 - r * (h - 10) / 7, 1.5, (BRAND_RED if hi else "#f2ede8") if on else "#2b2523", 'filter="url(#g)"' if on else "")
def frostbtn(x, y, r=13, icon="phones"):
    C(x, y, r, "#fff4d0", 'filter="url(#s)"')
    a(f'<path d="M{x-6},{y+3} v-3 a6,6 0 0 1 12,0 v3" stroke="{BRAND_RED}" stroke-width="1.6" fill="none"/>'); R(x - 7.5, y + 1, 3, 5, 1, BRAND_RED); R(x + 4.5, y + 1, 3, 5, 1, BRAND_RED)
    T(x, y + r + 9, "LISTEN", 5.5, "#555")

# ============ 1. MAGNIFIER: wide body, spectrum window, big metal FREQ knob scanning under it
ox = 0; title(ox + 22, 28, "1", "LUPA", "barres la frecuencia bajo la ventana")
R(ox + 30, 80, 250, 300, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 45, 95, 220, 90, 6, "#120f0e"); spec(ox + 45, 95, 220, 90)
knob(ox + 155, 240, ACC, 22, "FREQ"); knob(ox + 90, 240, "#e3e3e0", 10, "Q"); knob(ox + 220, 240, "#55565a", 10, "THRESH")
for i, l in enumerate(("RATIO", "RANGE", "ATT", "REL")): knob(ox + 70 + i * 40, 320, "#0d0d0f" if i > 1 else "#e3e3e0", 8, l)
frostbtn(ox + 245, 330, 11)

# ============ 2. PILL: capsule silhouette, round end holds a round dot spectrum, straight end the controls
ox = 300; title(ox + 22, 28, "2", "CÁPSULA", "forma de píldora, ventana en el extremo")
R(ox + 20, 130, 270, 160, 80, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
C(ox + 100, 210, 62, "#120f0e")
for i in range(28):
    t_ = 2 * math.pi * i / 28; d = 0.4 * math.exp(-((i - 17) / 2.5) ** 2)
    for r in range(5):
        rr_ = 20 + r * 8; on = r < 5 - int(d * 8)
        C(ox + 100 + math.cos(t_) * rr_, 210 + math.sin(t_) * rr_, 1.3, (BRAND_RED if abs(i - 17) < 3 else "#f2ede8") if on else "#2b2523", 'filter="url(#g)"' if on else "")
knob(ox + 195, 175, ACC, 13, "FREQ"); knob(ox + 245, 175, "#e3e3e0", 9, "Q")
for i, l in enumerate(("THR", "RATIO", "RANGE")): knob(ox + 185 + i * 32, 240, "#55565a" if i == 0 else "#e3e3e0", 7, l)
frostbtn(ox + 262, 268, 8)

# ============ 3. TWO PLATES: band plate (yellow metal FREQ) sits on top of a dynamics plate, offset
ox = 600; title(ox + 22, 28, "3", "PLACAS", "placa de banda encima de la placa de dinámica")
R(ox + 30, 170, 250, 220, 12, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 60, 85, 200, 120, 12, "#2a2b2e", 'filter="url(#d)"')
R(ox + 72, 97, 176, 58, 5, "#120f0e"); spec(ox + 72, 97, 176, 58)
knob(ox + 105, 180, ACC, 12, None); knob(ox + 160, 180, "#e3e3e0", 8, None); T(ox + 105, 198, "FREQ", 5.5, "#ddd"); T(ox + 160, 198, "Q", 5.5, "#ddd")
for i, l in enumerate(("THRESH", "RATIO", "RANGE", "ATT", "REL")): knob(ox + 60 + i * 45, 290, "#55565a" if i == 0 else ("#0d0d0f" if i > 2 else "#e3e3e0"), 9, l)
frostbtn(ox + 230, 355, 11)
a("</svg>")
open("out/flux_shapes.svg", "w").write("\n".join(o))
