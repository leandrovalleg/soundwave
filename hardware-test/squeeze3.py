# SQUEEZE — compressor (dynamics, orange) from squeeze_plan.py: centre GR meter, THRESHOLD / GAIN either side,
# ratio keys left, meter-source keys right in orange anodized metal, MIX knob.
# python squeeze3.py -- alu front|hero|layer_* SAMPLES PCT
import os, sys, math
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "squeeze3.py")))
sys.path.insert(0, HERE)
SRC = open(os.path.join(HERE, "pulse3.py")).read()
exec(SRC[:SRC.index("# ================= grille display")])
exec(open(os.path.join(HERE, "hwkit.py")).read())
ACC = lin(FAMILIES["dynamics"][1])
FACE_INK = mat("faceink", (0.62, 0.6, 0.58), rough=0.6)

# ---- identity ----
text("SQUEEZE", -92, 50, TOPZ + 0.01, 8.5, INK, "Doto.ttf", "LEFT")
text("COMPRESSOR  /  SQ-1", -92, 42.5, TOPZ + 0.01, 2.2, INK, al="LEFT")
prism("famline", rrect(30, 0.9, 0.3), TOPZ, TOPZ + 0.02, [plast("acc", ACC)], -77, 39.6)
prism("swdot", circ(0.9, 24), TOPZ, TOPZ + 0.02, [LED_R], -35, 51.5, smooth=False)

# ---- centre GR meter: big smoked window, printed dot arc + scale, lit red needle ----
VX, VY, VW, VH = 0, 22, 74, 40
window(VX, VY, VW, VH)
px, py, R = VX, VY - 15, 27
def ang(db): return math.radians(-48 + 96 * (1 - (-db / 20) ** 0.55))
FZ = T - 0.14
for i in range(41):
    th = math.radians(-48 + 96 * i / 40)
    prism("arcdot", circ(0.45, 16), FZ, FZ + 0.02, [LED_R if i > 33 else FACE_INK], px + math.sin(th) * R, py + math.cos(th) * R, smooth=False)
for db, s in [(-20, "20"), (-10, "10"), (-7, "7"), (-5, "5"), (-3, "3"), (-2, "2"), (-1, "1"), (0, "0")]:
    th = ang(db)
    tk = prism("vtick", [(-0.16, R + 1.4), (0.16, R + 1.4), (0.16, R + 3), (-0.16, R + 3)], FZ, FZ + 0.02, [FACE_INK], px, py, smooth=False)
    tk.rotation_euler.z = -th
    o = text(s, px + math.sin(th) * (R + 5.2), py + math.cos(th) * (R + 5.2), FZ, 2.0, FACE_INK); o.rotation_euler.z = -th
text("GAIN REDUCTION  dB", VX, VY - 6, FZ, 1.9, FACE_INK)
gr = ang(-6)
nd = prism("needle", [(-0.25, 0), (0.25, 0), (0.12, R + 2), (-0.12, R + 2)], FZ + 0.03, FZ + 0.08,
           [mat("needle", (0.05, 0, 0), emit=(1, 0.05, 0.03), es=25)], px, py, smooth=False)
nd.rotation_euler.z = -gr

# ---- main knobs with numbered 0-100 scales ----
def numbers(kx, ky):
    for i in range(11):
        tt = math.radians(-135 + 27 * i)
        o = text(str(i * 10), kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, TOPZ + 0.01, 1.9, INK); o.rotation_euler.z = -tt
knob(-58, 18, ACC, IW, "THRESHOLD", 15); numbers(-58, 18)
knob(58, 18, (0.86, 0.86, 0.84), INK, "GAIN", -54); numbers(58, 18)
for o in TEXTS[-24:]:                                   # main-knob names sit below the number ring
    if o.name in ("t_THRESHOLD", "t_GAIN"): o.location.y -= 2.8 * U

# ---- response block ----
knob(-12, -26, (0.33, 0.33, 0.35), IW, "ATTACK", -54)
knob(12, -26, (0.025, 0.025, 0.028), IW, "RELEASE", -14)
prism("rline", rrect(44, 0.25, 0.1), TOPZ, TOPZ + 0.01, [INK], 0, -44.5)
text("RESPONSE", 0, -47.5, TOPZ + 0.01, 2.0, INK)

# ---- ratio keys (left) and meter-source keys (right) ----
LIGHT = plast("keyl", (0.86, 0.86, 0.84), 0.45); LEG = mat("lk", (0.02, 0.02, 0.02), rough=0.7)
for i, r in enumerate(["2:1", "4:1", "8:1", "20:1"]):
    key(-84 + (i % 2) * 15, -16 - (i // 2) * 21, LIGHT, "", r, LEG, r == "4:1")
text("RATIO", -76.5, -47.5, TOPZ + 0.01, 2.0, INK)
METAL = anod("kmetal", ACC, 0.42)                     # the metal part: meter keys in orange anodized aluminium
for i, m in enumerate(["GR", "IN", "OUT"]):
    key(31 + i * 15, -37, METAL, "", m, IW, m == "GR")
text("METER", 46, -47.5, TOPZ + 0.01, 2.0, INK)

knob(84, -16, (0.86, 0.86, 0.84), INK, "MIX", 67)

BTN_MATS = []
HIDE = ("ind", "needle", "kled")
finish("squeeze3")
