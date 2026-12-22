# WALL — brickwall limiter (dynamics, orange) from wall_plan.py: two edgewise dot meters, jewel LIMIT lamp,
# meter-source keys in orange anodized metal, three numbered knobs. python wall3.py -- alu front|hero|layer_* SAMPLES PCT
import os, sys, math
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "wall3.py")))
sys.path.insert(0, HERE)
SRC = open(os.path.join(HERE, "pulse3.py")).read()
exec(SRC[:SRC.index("# ================= grille display")])
exec(open(os.path.join(HERE, "hwkit.py")).read())
ACC = lin(FAMILIES["dynamics"][1])
FACE_INK = mat("faceink", (0.62, 0.6, 0.58), rough=0.6)
SCR_R = mat("scrr", (0.05, 0, 0), emit=(1, 0.05, 0.03), es=5)
NEEDLE = mat("needle", (0.05, 0, 0), emit=(1, 0.05, 0.03), es=9)
FZ = T - 0.14

# ---- identity + ceiling display ----
text("WALL", -92, 50, TOPZ + 0.01, 8.5, INK, "Doto.ttf", "LEFT")
text("BRICKWALL LIMITER  /  WL-1", -92, 42.5, TOPZ + 0.01, 2.2, INK, al="LEFT")
prism("famline", rrect(30, 0.9, 0.3), TOPZ, TOPZ + 0.02, [plast("acc", ACC)], -77, 39.6)
prism("swdot", circ(0.9, 24), TOPZ, TOPZ + 0.02, [LED_R], -55, 51.5, smooth=False)
window(69, 46, 38, 12)
text("-0.3", 69, 46, FZ, 7.2, SEG_ON, "Doto.ttf")
text("CEILING DB", 69, 36.5, TOPZ + 0.01, 2.0, INK)

# ---- edgewise meters ----
def edgewise(y, name, scale, val, red_from):
    window(-27, y, 130, 14)
    text(name, -88, y, FZ, 2.2, FACE_INK, "Doto.ttf", "LEFT")
    for i in range(61):
        x = -74 + i * 1.75
        prism("edot", circ(0.32, 12), FZ, FZ + 0.02, [SCR_R if x >= red_from else FACE_INK], x, y - 3.4, smooth=False)
    for x, s in scale:
        for k in range(3):
            prism("etick", circ(0.3, 12), FZ, FZ + 0.02, [SCR_R if x >= red_from else FACE_INK], x, y - 2.2 + k * 0.8, smooth=False)
        text(s, x, y + 2.6, FZ, 2.1, SCR_R if x >= red_from else FACE_INK, "Doto.ttf")
    nx = -74 + val * 105
    for k in range(8):
        prism("needle", rrect(0.9, 0.8, 0.1, 1), FZ + 0.03, FZ + 0.06, [NEEDLE], nx, y - 5.2 + k * 1.5, smooth=False)
edgewise(22, "OUT", [(-74 + i * 17.5, s) for i, s in enumerate(["-30", "-20", "-12", "-6", "-3", "0", "+3"])], 0.74, 13)
edgewise(4, "GR", [(-74 + i * 17.5, s) for i, s in enumerate(["0", "1", "2", "3", "6", "10", "20"])], 0.33, 1e9)

# ---- jewel LIMIT lamp: chrome bezel + faceted red dome ----
LX, LY = 58, 13
cutter(circ(5.3, 64), LX, LY)
prism("lbezel", circ(5.2, 96), T - 1, T + 1.2, [CHROME], LX, LY, chamfer=0.6, cseg=3)
prism("lseat", circ(3.9, 64), T + 1.2, T + 1.25, [GASKET], LX, LY)
JEWEL = mat("jewel", (0.55, 0.008, 0.006), rough=0.06, trans=0.25, ior=1.55, emit=(1, 0.04, 0.02), es=4)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=3.6 * U, location=(LX * U, LY * U, (T + 1.0) * U))
jw = bpy.context.object; jw.name = "jewel"; jw.scale.z = 0.55; jw.data.materials.append(JEWEL)  # flat facets = cut glass
text("LIMIT", LX, 4.5, TOPZ + 0.01, 2.2, INK)

# ---- meter-source keys: our key in orange anodized metal ----
METAL = anod("kmetal", ACC, 0.42)
key(80, 22, METAL, "", "OUT", IW, True)
key(80, 3, METAL, "", "IN", IW, False)
text("METER", 80, -6.2, TOPZ + 0.01, 2.0, INK)

# ---- three numbered knobs ----
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, TOPZ + 0.01, 1.9, INK); o.rotation_euler.z = -tt
for kx, col, ind, lbl, ang, nums in ((-58, ACC, IW, "INPUT GAIN", -68, ["0", "", "", "6", "", "12", "", "", "18", "", "24"]),
                                      (0, (0.86, 0.86, 0.84), INK, "CEILING", 127, ["-12", "", "-9", "", "-6", "", "-3", "", "-1", "", "0"]),
                                      (58, (0.025, 0.025, 0.028), IW, "RELEASE", -40, ["1", "", "5", "", "20", "", "60", "", "150", "", "500"])):
    knob(kx, -30, col, ind, lbl, ang); numbers(kx, -30, nums)
    TEXTS[-1 - sum(1 for s in nums if s)].location.y -= 2.8 * U    # knob name below the number ring

BTN_MATS = []
HIDE = ("ind", "needle", "kled", "t_-0.3")
finish("wall3")
