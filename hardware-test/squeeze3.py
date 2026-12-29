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
SCR_R = mat("scrr", (0.05, 0, 0), emit=(1, 0.05, 0.03), es=5)     # screen red: saturated, not white-hot
for i in range(25):
    th = math.radians(-48 + 96 * i / 24)
    prism("arcdot", rrect(0.8, 0.8, 0.1, 1), FZ, FZ + 0.02, [SCR_R if i > 20 else FACE_INK], px + math.sin(th) * R, py + math.cos(th) * R, smooth=False)
for db, s in [(-20, "20"), (-10, "10"), (-7, "7"), (-5, "5"), (-3, "3"), (-2, "2"), (-1, "1"), (0, "0")]:
    th = ang(db)
    for k in range(3):                                   # dotted tick
        prism("vtick", rrect(0.5, 0.5, 0.05, 1), FZ, FZ + 0.02, [SCR_R if db >= -1 else FACE_INK],
              px + math.sin(th) * (R + 1.6 + k * 0.75), py + math.cos(th) * (R + 1.6 + k * 0.75), smooth=False)
    o = text(s, px + math.sin(th) * (R + 5.4), py + math.cos(th) * (R + 5.4), FZ, 2.6, SCR_R if db >= -1 else FACE_INK, "Doto.ttf")
    o.rotation_euler.z = -th
text("GAIN REDUCTION DB", VX, VY - 6, FZ, 2.2, FACE_INK, "Doto.ttf")
gr = ang(-6)
NEEDLE = mat("needle", (0.05, 0, 0), emit=(1, 0.05, 0.03), es=9)
for k in range(15):                                      # needle as a row of lit squares
    rd = 8 + k * 1.5
    sq = prism("needle", rrect(0.75, 0.75, 0.08, 1), FZ + 0.03, FZ + 0.06, [NEEDLE], px + math.sin(gr) * rd, py + math.cos(gr) * rd, smooth=False)
    sq.rotation_euler.z = -gr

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
    key(-80 + (i % 2) * 15, -16 - (i // 2) * 21, LIGHT, "", r, LEG, r == "4:1")
text("RATIO", -72.5, -47.5, TOPZ + 0.01, 2.0, INK)
METAL = anod("kmetal", ACC, 0.42)                     # the metal part: meter keys in orange anodized aluminium
for i, m in enumerate(["GR", "IN", "OUT"]):                 # secondary: small row under MIX
    key(62.5 + i * 10, -42, METAL, "", m, IW, None, s=0.68)
    prism("kled", circ(0.75, 24), TOPZ, TOPZ + 0.03, [LED_R if m == "GR" else LED_OFF], 62.5 + i * 10, -47.6, smooth=False)
text("METER", 72.5, -51.5, TOPZ + 0.01, 2.0, INK)

knob(72.5, -20, (0.86, 0.86, 0.84), INK, "MIX", 67)

BTN_MATS = []
HIDE = ("ind", "needle", "kled")
finish("squeeze3")
