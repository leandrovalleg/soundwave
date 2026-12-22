# SWIRL (chorus, mod family violet) v4: mechanical pieces (user pick), no faders. python3 swirl_shapes.py
import math
SRCW = open("wall_shapes.py").read()
exec(SRCW[:SRCW.index("# ============ 1.")].replace("W, H = 900, 640", "W, H = 900, 560").replace('ACC = FAMILIES["dynamics"][1]', 'ACC = FAMILIES["mod"][1]'))
FR = "#cdbdf5"; FRS = "#b19ded"; GL = 'filter="url(#g)"'
def frostbtn(x, y, r=10, lbl="BYPASS"):
    C(x, y, r, FR, 'filter="url(#s)"')
    for k in range(9): t_ = k / 8 * 2 * math.pi; C(x + math.cos(t_ * 0.9) * (1 + k * 0.45), y + math.sin(t_ * 0.9) * (1 + k * 0.45), 0.6, "#fff", GL)
    T(x, y + r + 9, lbl, 5.5, "#555")
a('''<defs><linearGradient id="wh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4b3596"/><stop offset=".5" stop-color="#a48ef0"/><stop offset="1" stop-color="#4b3596"/></linearGradient>
<radialGradient id="pl" cx=".45" cy=".4" r=".6"><stop offset="0" stop-color="#b9a6f5"/><stop offset="1" stop-color="#6a52c9"/></radialGradient></defs>''')

# ============ 1. THUMBWHEEL: a big knurled violet metal wheel half-sunk in the top edge, rolled with the thumb
# (RATE), dot scale printed on its rim; detented like a mod wheel turned sideways.
ox = 0; title(ox + 22, 28, "1", "RUEDA", "rueda de metal moleteada que asoma por el canto")
R(ox + 35, 140, 240, 250, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 85, 108, 140, 60, 10, "url(#wh)", 'filter="url(#s)"')
for i in range(36): R(ox + 88 + i * 3.8, 110, 1.4, 56, 0.5, "#3a2878", 'opacity=".55"')
R(ox + 80, 140, 150, 14, 4, "#2a2b2e")
for i in range(9): C(ox + 100 + i * 14, 175, 1.4, "#fff" if i == 4 else "#b19ded", GL if i == 4 else "")
T(ox + 155, 192, "RATE", 6, "#111")
knob(ox + 80, 250, "#e3e3e0", 10, "DEPTH"); knob(ox + 155, 250, "#e3e3e0", 10, "DELAY"); knob(ox + 230, 250, "#0d0d0f", 10, "FEEDBK")
knob(ox + 80, 330, "#0d0d0f", 9, "MIX"); frostbtn(ox + 230, 330, 11)
R(ox + 115, 315, 80, 30, 5, "#120f0e")
for i in range(14): C(ox + 121 + i * 5.2, 330 + math.sin(i * 0.8) * 8, 1.1, "#fff", GL)

# ============ 2. STROBE PLATTER: a violet metal platter sits proud of the cube and really spins with RATE;
# its rim carries rows of strobe dots (like a turntable) seen through a frosted hood -> wow = chorus.
ox = 300; title(ox + 22, 28, "2", "PLATO", "plato giratorio con puntos estroboscópicos")
R(ox + 35, 100, 240, 290, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
C(ox + 155, 195, 76, "#2a2b2e")
C(ox + 155, 195, 70, "url(#pl)", 'filter="url(#s)"')
for ring, n in ((64, 60), (58, 50), (52, 42)):
    for k in range(n):
        t_ = 2 * math.pi * k / n; C(ox + 155 + math.cos(t_) * ring, 195 + math.sin(t_) * ring, 1.2, "#fff", GL if ring == 64 else 'opacity=".7"')
C(ox + 155, 195, 9, "#e3e3e0", 'filter="url(#s)"'); C(ox + 155, 195, 2, "#555")
a(f'<path d="M{ox+215},140 A80,80 0 0 1 {ox+235},180 L{ox+222},185 A66,66 0 0 0 {ox+205},150 Z" fill="{FR}" opacity=".85"/>')
T(ox + 245, 140, "RATE", 5.5, "#111")
for i, l in enumerate(("DEPTH", "DELAY", "FEEDBK", "MIX")): knob(ox + 70 + i * 50, 320, "#e3e3e0" if i < 2 else "#0d0d0f", 8, l)
frostbtn(ox + 255, 370, 8)

# ============ 3. CAPSTAN: tape chorus made physical: a violet metal capstan + white pinch roller grip a
# frosted translucent tape loop with dots; the capstan wobbles with RATE/DEPTH and the dots on the tape drift.
ox = 600; title(ox + 22, 28, "3", "CABRESTANTE", "cinta translúcida movida por un cabrestante")
R(ox + 35, 100, 240, 290, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 55, 125, 200, 90, 45, "none", f'stroke="{FR}" stroke-width="16"')
for k in range(46):
    p = k / 46
    if p < 0.25: x, y = ox + 100 + p / 0.25 * 110, 125
    elif p < 0.5: t_ = (p - 0.25) / 0.25 * math.pi; x, y = ox + 210 + math.sin(t_) * 45, 170 - math.cos(t_) * 45
    elif p < 0.75: x, y = ox + 210 - (p - 0.5) / 0.25 * 110, 215
    else: t_ = (p - 0.75) / 0.25 * math.pi; x, y = ox + 100 - math.sin(t_) * 45, 170 + math.cos(t_) * 45
    C(x, y, 1.2, "#fff", GL)
C(ox + 100, 170, 16, ACC, 'filter="url(#s)"'); C(ox + 100, 170, 4, "#3a2878")
C(ox + 210, 170, 22, "#e3e3e0", 'filter="url(#s)"'); C(ox + 210, 170, 6, "#bbb")
T(ox + 100, 198, "RATE", 5, "#111")
knob(ox + 80, 275, "#e3e3e0", 10, "DEPTH"); knob(ox + 155, 275, "#e3e3e0", 10, "DELAY"); knob(ox + 230, 275, "#0d0d0f", 10, "FEEDBK")
knob(ox + 80, 350, "#0d0d0f", 9, "MIX"); frostbtn(ox + 230, 350, 11)
a("</svg>")
open("out/swirl_shapes.svg", "w").write("\n".join(o))
