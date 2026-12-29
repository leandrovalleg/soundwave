# PRISM (6-band EQ): three shape proposals from real EQs. python3 prism_shapes.py -> out/prism_shapes.svg
import math
SRCW = open("wall_shapes.py").read()
exec(SRCW[:SRCW.index("# ============ 1.")].replace("W, H = 900, 640", "W, H = 900, 1000").replace('ACC = FAMILIES["dynamics"][1]', 'ACC = FAMILIES["eq"][1]'))
BANDS = ["LC", "LS", "B1", "B2", "HS", "HC"]
def curve(x0, y0, w, h, n=70):                     # dot EQ curve: low cut, bump, dip, high shelf up, high cut
    for i in range(n):
        p = i / (n - 1)
        g = -1.6 * math.exp(-p / 0.04) + 0.9 * math.exp(-((p - 0.3) / 0.07) ** 2) - 0.7 * math.exp(-((p - 0.6) / 0.05) ** 2) + 0.5 / (1 + math.exp(-(p - 0.8) * 30)) - 2 / (1 + math.exp(-(p - 0.97) * 60))
        hi = abs(p - 0.3) < 0.03 or abs(p - 0.6) < 0.03
        C(x0 + p * w, y0 + h / 2 - g * h * 0.28, 1.5 if hi else 1.1, BRAND_RED if hi else "#f2ede8", 'filter="url(#g)"')
    for k in range(5): a(f'<line x1="{x0}" y1="{y0 + k*h/4}" x2="{x0+w}" y2="{y0 + k*h/4}" stroke="#2b2523" stroke-width=".6" stroke-dasharray="1 3"/>')

# ============ 1. CONSOLE STRIP (SSL / Neve channel EQ): tall strip, one row per band, curve on top
ox = 0; title(ox + 22, 28, "1", "CANAL", "tira de consola, una fila por banda")
R(ox + 70, 70, 170, 400, 12, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 82, 84, 146, 56, 6, "#120f0e"); curve(ox + 88, 88, 134, 48)
T(ox + 155, 152, "PRISM", 12, "#111", font="Doto", w=900)
for k, b in enumerate(BANDS):
    y = 182 + k * 46; T(ox + 88, y, b, 6.5, "#555", "start")
    knob(ox + 135, y, ACC if b in ("B1", "B2") else "#e3e3e0", 8, None)
    if b not in ("LC", "HC"): knob(ox + 170, y, "#55565a", 8, None)
    if b in ("B1", "B2"): knob(ox + 205, y, "#0d0d0f", 7, None)
    if b in ("LC", "HC"): key(ox + 190, y, "#f4ecd0", "ON", True)
knob(ox + 155, 455, "#0d0d0f", 9, None)

# ============ 2. GRAPHIC-PARAMETRIC: gain faders sit right under the curve so the caps draw it physically
ox = 300; title(ox + 22, 28, "2", "FADERS", "las tapas de los faders dibujan la curva")
R(ox + 20, 70, 270, 330, 12, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 34, 84, 242, 70, 6, "#120f0e"); curve(ox + 40, 88, 230, 62)
gains = [None, 0.55, 0.75, 0.3, 0.62, None]
for k, (b, g) in enumerate(zip(BANDS, gains)):
    x = ox + 50 + k * 42
    T(x, 172, b, 6.5, "#555")
    if g is None:
        key(x, 200, "#f4ecd0", "ON", True); knob(x, 250, "#e3e3e0", 8, "FREQ")
    else:
        R(x - 2, 186, 4, 110, 2, "#1a1817"); y = 186 + 110 * (1 - g); R(x - 9, y - 6, 18, 12, 3, ACC, 'filter="url(#s)"')
        knob(x, 322, "#e3e3e0", 7, None)
        if b in ("B1", "B2"): knob(x, 358, "#0d0d0f", 6, None)
knob(ox + 260, 365, "#0d0d0f", 9, None); T(ox + 260, 385, "OUT", 6)

# ============ 3. TUBE PANEL (Pultec): wide low panel, big knobs in pairs, a triangular frosted "prism" lamp
ox = 600; title(ox + 22, 28, "3", "PANEL", "panel ancho con lámpara-prisma")
R(ox + 15, 150, 280, 220, 12, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
a(f'<path d="M{ox+60},{230} L{ox+95},{170} L{ox+130},{230} Z" fill="#f6eed2" stroke="#0002" filter="url(#s)"/>')
T(ox + 95, 245, "PRISM", 8, "#111", font="Doto", w=900)
R(ox + 150, 168, 130, 62, 6, "#120f0e"); curve(ox + 154, 172, 122, 54)
for k, b in enumerate(BANDS):
    x = ox + 45 + k * 44
    knob(x, 285, ACC if k in (2, 3) else "#e3e3e0", 11, b)
    knob(x, 335, "#55565a" if k not in (0, 5) else "#0d0d0f", 7, None)
for sx, sy in ((ox + 27, 162), (ox + 283, 162), (ox + 27, 358), (ox + 283, 358)): screw(sx, sy)
a("</svg>")
open("out/prism_shapes.svg", "w").write("\n".join(o))
