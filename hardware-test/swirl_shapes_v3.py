# SWIRL (chorus, mod family violet) v3: three new directions. python3 swirl_shapes.py -> out/swirl_shapes.svg
import math
SRCW = open("wall_shapes.py").read()
exec(SRCW[:SRCW.index("# ============ 1.")].replace("W, H = 900, 640", "W, H = 900, 560").replace('ACC = FAMILIES["dynamics"][1]', 'ACC = FAMILIES["mod"][1]'))
FR = "#cdbdf5"; FRS = "#b19ded"; GL = 'filter="url(#g)"'
def frostbtn(x, y, r=10, lbl="BYPASS"):
    C(x, y, r, FR, 'filter="url(#s)"')
    for k in range(9): t_ = k / 8 * 2 * math.pi; C(x + math.cos(t_ * 0.9) * (1 + k * 0.45), y + math.sin(t_ * 0.9) * (1 + k * 0.45), 0.6, "#fff", GL)
    T(x, y + r + 9, lbl, 5.5, "#555")

# ============ 1. MOIRÉ: a square frosted window with two dot grids, one fixed and one that drifts and turns
# with the LFO: the interference pattern shimmers exactly like a chorus beating. Pure optics, no screen.
ox = 0; title(ox + 22, 28, "1", "MOIRÉ", "dos rejillas de puntos superpuestas que vibran")
R(ox + 35, 100, 240, 290, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 60, 118, 190, 150, 10, FR, f'stroke="{FRS}"')
a(f'<clipPath id="mo"><rect x="{ox+64}" y="122" width="182" height="142" rx="8"/></clipPath><g clip-path="url(#mo)">')
for i in range(-2, 34):
    for j in range(-2, 28):
        C(ox + 60 + i * 6, 118 + j * 6, 1.4, "#7b5ce0")
ang = math.radians(4)
for i in range(-6, 38):
    for j in range(-6, 32):
        x, y = i * 6, j * 6; xr = x * math.cos(ang) - y * math.sin(ang); yr = x * math.sin(ang) + y * math.cos(ang)
        C(ox + 60 + xr, 118 + yr, 1.4, "#fff", 'opacity=".9"')
a('</g>')
knob(ox + 80, 300, ACC, 13, "RATE"); knob(ox + 140, 300, "#e3e3e0", 9, "DEPTH"); knob(ox + 200, 300, "#e3e3e0", 9, "DELAY")
knob(ox + 80, 355, "#0d0d0f", 8, "FEEDBK"); knob(ox + 140, 355, "#0d0d0f", 8, "MIX"); frostbtn(ox + 225, 355, 10)

# ============ 2. ARCH: the cube has an arched top (a pendulum case); a frosted crescent window under the arch
# where a lit dot swings left-right with RATE, its trail fading behind (DEPTH = swing width).
ox = 300; title(ox + 22, 28, "2", "ARCO", "cuerpo con arco: un punto péndulo oscila dentro")
a(f'<path d="M{ox+35},390 L{ox+35},200 A120,120 0 0 1 {ox+275},200 L{ox+275},390 Z" fill="#f2f2f0" stroke="#d6d6d4" filter="url(#d)"/>')
a(f'<path d="M{ox+65},205 A90,90 0 0 1 {ox+245},205 L{ox+215},205 A60,60 0 0 0 {ox+95},205 Z" fill="{FR}" stroke="{FRS}"/>')
for k in range(23):
    t_ = math.radians(180 - k * (180 / 22))
    for rr_ in (66, 75, 84):
        x, y = ox + 155 + math.cos(t_) * rr_, 205 - math.sin(t_) * rr_; d = abs(k - 15)
        lit = d < 4; C(x, y, 1.3, "#fff" if lit else "#a993ea", f'{GL} opacity="{1 - d * 0.2:.2f}"' if lit else "")
line_ = lambda *a_: None
a(f'<line x1="{ox+155}" y1="205" x2="{ox+155+math.cos(math.radians(180-15*180/22))*58:.1f}" y2="{205-math.sin(math.radians(180-15*180/22))*58:.1f}" stroke="{ACC}" stroke-width="3" stroke-linecap="round"/>')
C(ox + 155, 205, 5, ACC, 'filter="url(#s)"')
knob(ox + 80, 270, ACC, 13, "RATE"); knob(ox + 155, 270, "#e3e3e0", 9, "DEPTH"); knob(ox + 230, 270, "#e3e3e0", 9, "DELAY")
knob(ox + 80, 345, "#0d0d0f", 8, "FEEDBK"); knob(ox + 155, 345, "#0d0d0f", 8, "MIX"); frostbtn(ox + 230, 345, 10)

# ============ 3. MIRROR: the cube is split by a polished violet metal spine (the doubling); left half dry,
# right half the chorused copy, controls mirrored; a frosted wave window crosses the spine and drifts.
ox = 600; title(ox + 22, 28, "3", "ESPEJO", "cuerpo partido por una espina de metal: el doble")
R(ox + 30, 110, 120, 270, 12, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"'); R(ox + 160, 110, 120, 270, 12, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 146, 100, 18, 290, 6, ACC, 'filter="url(#s)"')
R(ox + 50, 130, 210, 60, 10, FR, f'stroke="{FRS}"')
for i in range(34):
    x = ox + 58 + i * 6; y1 = 160 + math.sin(i * 0.4) * 16; y2 = 160 + math.sin(i * 0.4 + 0.7) * 16
    C(x, y1, 1.2, "#fff", GL)
    if x > ox + 155: C(x, y2, 1.2, "#ede6ff", GL)
knob(ox + 90, 240, ACC, 13, "RATE"); knob(ox + 220, 240, "#e3e3e0", 9, "DEPTH")
knob(ox + 90, 300, "#e3e3e0", 9, "DELAY"); knob(ox + 220, 300, "#0d0d0f", 8, "FEEDBK")
knob(ox + 90, 355, "#0d0d0f", 8, "MIX"); frostbtn(ox + 220, 355, 10)
a("</svg>")
open("out/swirl_shapes.svg", "w").write("\n".join(o))
