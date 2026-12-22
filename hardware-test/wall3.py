# WALL — limiter (dynamics, orange), proposal 1 "module stack" from wall_plan.py (mm, same coords):
# graphite grille block (meters behind holes) over a white body, orange anodized side fin with the LIMIT jewel,
# meter-source keys on the right edge. Shared knob/key parts. python wall3.py -- alu front|hero SAMPLES PCT
import os, sys, math
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "wall3.py")))
sys.path.insert(0, HERE)
SRC = open(os.path.join(HERE, "pulse3.py")).read()
exec(SRC[:SRC.index("# ================= body")])            # args, materials, helpers (prism, text, cutter...)
from colors import FAMILIES
def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)
ACC = lin("#f2c22e")                       # WALL and GATE: yellow (user choice), SQUEEZE stays family orange
IW = mat("iw", (0.9, 0.9, 0.9), rough=0.5)
WHITE = plast("whitebody", (0.80, 0.80, 0.78), 0.55)
GRAPH = anod("graphite", (0.055, 0.056, 0.06), 0.45)
FIN = anod("fin", ACC, 0.42)
LED_DIM = mat("leddim", (0.02, 0.02, 0.022), rough=0.7)
LED_WH = mat("ledwh", (0.3, 0.3, 0.3), emit=(1, 0.93, 0.85), es=6)
LED_RD = mat("ledrd", (0.05, 0, 0), emit=(1, 0.0, 0.0), es=1.6)   # low strength keeps it red (AgX bleaches strong emission)
SEG_ON = mat("segon2", (0, 0, 0), emit=(1, 0.0, 0.0), es=2.5)

def frost(name, tint): return micro(mat(name, tint, rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
BX0, BX1 = -40, 40
BT = 42                     # body height (mm): deep, cube-like
GT_ = 48                    # grille block height: stands taller than the body
T = BT; TOPZ = BT           # knob()/key() from hwkit sit on the body top

# ---- white body ----
body = prism("body", rrect(80, 98, 5, 16), 0, BT, [WHITE, POLISH], 0, -37, chamfer=0.6, cseg=2)
for sx, sy in ((BX0 + 4, 8), (BX1 - 4, 8), (BX0 + 4, -82), (BX1 - 4, -82)):
    prism("screw", circ(1.7, 32), BT, BT + 0.3, [CHROME], sx, sy, chamfer=0.15, cseg=2)
    for rot in (0, 90):
        c = prism("cross", [(-0.95, -0.17), (0.95, -0.17), (0.95, 0.17), (-0.95, 0.17)], BT + 0.25, BT + 0.32, [GASKET], sx, sy, smooth=False); c.rotation_euler.z = math.radians(rot)

# ---- graphite grille block with real holes, LED dies below ----
blk = prism("block", rrect(80, 62, 5, 16), 0, GT_, [GRAPH, POLISH], 0, 45, chamfer=0.6, cseg=2)
HOLES = bpy.data.collections.new("holes"); scn.collection.children.link(HOLES)
cols, rows, P = 12, 9, 5.5
GX0 = -P * (cols - 1) / 2                                   # centred grid, even margins
lvl = {1: 7, 2: 6, 5: 2, 6: 2, 9: 8, 10: 8}
for c in range(cols):
    for r in range(rows):
        x, y = GX0 + c * P, 25 + r * P
        h = prism("hole", circ(1.4, 32), GT_ - 3, GT_ + 2, [], x, y, smooth=False)
        bpy.context.collection.objects.unlink(h); HOLES.objects.link(h); h.hide_render = True; h.hide_viewport = True
        n = lvl.get(c, 0); gr = c in (5, 6)
        on = (r >= rows - n) if gr else (r < n)
        m = (LED_RD if gr or r >= 6 else LED_WH) if on else LED_DIM
        prism("die", circ(1.2, 24), GT_ - 2.9, GT_ - 2.6, [m], x, y, smooth=False)
hb = blk.modifiers.new("holes", "BOOLEAN"); hb.operand_type = "COLLECTION"; hb.collection = HOLES; hb.solver = "EXACT"
blk.modifiers.move(len(blk.modifiers) - 1, 0)
for x, s in ((GX0 + 1.5 * P, "IN"), (0, "GR"), (GX0 + 9.5 * P, "OUT")): text(s, x, 18.2, GT_ + 0.01, 1.9, IW)
for cx in (3.5, 7.5):
    prism("sep", rrect(0.25, 50, 0.1), GT_, GT_ + 0.01, [mat("sepm", (0.25, 0.25, 0.27), rough=0.6)], GX0 + cx * P, 47)

# ---- orange anodized fin behind the left edge, LIMIT jewel on it ----
fin_pts = [(-36, 62), (-52, 46), (-52, -70)] + [(-46 - 6 * math.cos(a), -70 - 6 * math.sin(a)) for a in [i * math.pi / 16 for i in range(1, 8)]] + [(-46, -76), (-36, -76)]
FZ = BT / 2 - 1.5
prism("fin", fin_pts, FZ, FZ + 3, [FIN, POLISH], chamfer=0.5, cseg=2)
prism("lbezel", circ(4.2, 96), FZ + 3, FZ + 4.6, [CHROME], -46, 8, chamfer=0.5, cseg=3)
JEWEL = mat("jewel", (0.55, 0.008, 0.006), rough=0.06, trans=0.25, ior=1.55, emit=(1, 0.0, 0.0), es=1.2)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=3.0 * U, location=(-46 * U, 8 * U, (FZ + 4.4) * U))
jw = bpy.context.object; jw.name = "jewel"; jw.scale.z = 0.55; jw.data.materials.append(JEWEL)
text("LIMIT", -46, 1.2, FZ + 3.01, 1.8, IW)

# ---- body face: identity, ceiling display, knobs ----
text("WALL", -33, 1, BT + 0.01, 8.5, INK, "Doto.ttf", "LEFT")
text("LIMITER  /  WL-1", -33, -6, BT + 0.01, 2.0, INK, al="LEFT")
prism("dispwell", rrect(40.6, 9.6, 1.4), BT - 0.5, BT + 0.05, [GASKET], -13.5, -15)
prism("disp", rrect(40, 9, 1.2), BT - 0.4, BT + 0.12, [DISP], -13.5, -15, chamfer=0.2, cseg=2)
text("-0.3", -13.5, -15, BT + 0.13, 5.6, SEG_ON, "Doto.ttf")
text("CEILING DB", -13.5, -22.6, BT + 0.01, 1.8, INK)

exec(open(os.path.join(HERE, "hwkit.py")).read().split("def key(")[0].split("def knob(")[1].join(["def knob(", ""]))   # knob part only
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, BT + 0.01, 1.9, INK); o.rotation_euler.z = -tt
for kx, ky, col, ind, lbl, ang, nums in ((-18, -50, ACC, IW, "INPUT", -68, ["0", "", "", "6", "", "12", "", "", "18", "", "24"]),
                                         (22, -30, (0.86, 0.86, 0.84), INK, "CEILING", 127, ["-12", "", "", "", "-6", "", "", "", "", "", "0"]),
                                         (22, -64, (0.025, 0.025, 0.028), IW, "RELEASE", -40, ["1", "", "", "", "", "60", "", "", "", "", "500"])):
    knob(kx, ky, col, ind, lbl, ang); numbers(kx, ky, nums)
    TEXTS[-1 - sum(1 for s in nums if s)].location.y -= 3.8 * U

# ---- meter-source keys on the right edge: our key, turned 90 deg ----
for k, (lbl, m, on) in enumerate((("OUT", frost("kout", (1.0, 0.62, 0.05)), True), ("IN", frost("kin", (0.92, 0.92, 0.92)), False))):   # translucent keys
    ky = 2 - k * 15
    kb = prism("edgekey", rrect(11.5, 11.5, 1.9), 0, 4.2, [m], chamfer=0.8, cseg=3)
    kb.rotation_euler = (0, math.radians(90), 0); kb.location = (BX1 * U, ky * U, BT / 2 * U)
    text(lbl, BX1 - 3.5, ky, BT + 0.01, 1.9, INK, al="RIGHT")
    prism("kled", circ(0.7, 24), BT, BT + 0.03, [LED_R if on else LED_OFF], BX1 - 2.2, ky + 4.4, smooth=False)
text("METER", BX1 - 3.5, -20, BT + 0.01, 1.7, INK, al="RIGHT")

# feet
for fx, fy in ((-30, 66), (30, 66), (-30, -80), (30, -80)):
    prism("foot", circ(4, 48), -0.9, 0.2, [RUB], fx, fy, chamfer=0.4, cseg=2)

# ---- studio from pulse3 (portrait frame for the front shot) ----
REST = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "wall3_")
REST = REST.replace("cam.data.lens = 120; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1120",
                    "cam.data.lens = 165; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1300, 1700")
BTN_MATS = []
exec(REST)
