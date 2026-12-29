# JET (flanger, mod violet): 3 shape proposals from real references. python3 jet_shapes.py
import math
SRCW = open("wall_shapes.py").read()
exec(SRCW[:SRCW.index("# ============ 1.")].replace("W, H = 900, 640", "W, H = 900, 560").replace('ACC = FAMILIES["dynamics"][1]', 'ACC = FAMILIES["mod"][1]'))
FR = "#cdbdf5"; GL = 'filter="url(#g)"'
def frostbtn(x, y, r=10, lbl="BYPASS"):
    C(x, y, r, FR, 'filter="url(#s)"')
    for k in range(8): t_ = 2 * math.pi * k / 8; C(x + math.cos(t_) * r * 0.45, y + math.sin(t_) * r * 0.45, 0.7, "#fff", GL)
    T(x, y + r + 9, lbl, 5.5, "#555")
def row(ox, y, labels, metal=0):
    n = len(labels)
    for i, l in enumerate(labels): knob(ox + 35 + 240 * (i + 0.5) / n, y, ACC if i == metal else ("#e3e3e0" if i < n / 2 else "#0d0d0f"), 8, l)
P = ("RATE", "DEPTH", "DELAY", "FEEDBK", "WIDTH", "MIX")

# 1. TURBINA: jet-engine intake. Big frosted violet round window, dot fan blades lit white; the blades spin with RATE.
ox = 0; title(ox + 22, 28, "1", "TURBINA", "toma de motor a reacción: aspas de puntos tras plástico")
R(ox + 35, 100, 240, 290, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
C(ox + 155, 190, 72, FR, 'filter="url(#s)"')
for b in range(12):
    for k in range(9):
        r_ = 14 + k * 6.5; t_ = 2 * math.pi * b / 12 + k * 0.09
        C(ox + 155 + math.cos(t_) * r_, 190 + math.sin(t_) * r_, 1.3, "#fff", GL)
C(ox + 155, 190, 10, ACC, 'filter="url(#s)"')
row(ox, 300, P[:3]); row(ox, 355, P[3:], metal=-1); frostbtn(ox + 255, 120, 8)

# 2. PEINE: the comb filter made visible. Wide dot screen of vertical bars with notches that sweep; DELAY metal knob.
ox = 300; title(ox + 22, 28, "2", "PEINE", "filtro peine: barras de puntos con muescas que barren")
R(ox + 35, 120, 240, 250, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 55, 150, 160, 90, 6, "#120f0e"); frostbtn(ox + 240, 175, 9)
for c in range(24):
    h = 0.5 + 0.5 * math.cos(c * 0.62)
    for r in range(12):
        on = r < h * 12
        C(ox + 64 + c * 6.3, 232 - r * 6.8, 1.4, ("#d71921" if h < 0.25 else "#fff") if on else "#2b2523", GL if on else "")
row(ox, 290, P[:3], metal=2); row(ox, 340, P[3:], metal=-1); R(ox + 55, 128, 200, 14, 0, "#f2f2f0")

# 3. BOBINA: real flanging was a thumb on a tape reel's flange. A violet metal reel (DELAY) you press/turn,
# frosted window over the tape pack; two dot readouts for L/R phase (WIDTH).
ox = 600; title(ox + 22, 28, "3", "BOBINA", "el dedo frenando la bobina (flanger original)")
R(ox + 35, 100, 240, 290, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
C(ox + 125, 190, 66, ACC, 'filter="url(#s)"')
for k in range(3):
    t_ = 2 * math.pi * k / 3 + 0.5
    a(f'<path d="M{ox+125},190 L{ox+125+math.cos(t_-0.45)*52},{190+math.sin(t_-0.45)*52} A52,52 0 0 1 {ox+125+math.cos(t_+0.45)*52},{190+math.sin(t_+0.45)*52} Z" fill="{FR}"/>')
C(ox + 125, 190, 14, "#e3e3e0"); C(ox + 125, 190, 4, "#888")
for s, y in (("L", 150), ("R", 230)):
    R(ox + 205, y - 14, 55, 28, 4, "#120f0e")
    for k in range(7): C(ox + 213 + k * 6.5, y + math.sin(k * 0.9 + (0 if s == "L" else 1.6)) * 8, 1.3, "#fff", GL)
row(ox, 300, P[:3], metal=-1); row(ox, 355, P[3:], metal=-1); frostbtn(ox + 232, 186, 8)
a("</svg>")
open("out/jet_shapes.svg", "w").write("\n".join(o))
