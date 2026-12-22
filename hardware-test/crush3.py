# CRUSH — bitcrusher (drive family, pink) pixel design, coords from crush_plan.py; was: GATE — noise gate (dynamics, orange), proposal 1 "module stack" from wall_plan.py (mm, same coords):
# graphite grille block (meters behind holes) over a white body, orange anodized side fin with the LIMIT jewel,
# meter-source keys on the right edge. Shared knob/key parts. python gate3.py -- alu front|hero SAMPLES PCT
import os, sys, math
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "gate3.py")))
sys.path.insert(0, HERE)
SRC = open(os.path.join(HERE, "pulse3.py")).read()
exec(SRC[:SRC.index("# ================= body")])            # args, materials, helpers (prism, text, cutter...)
from colors import FAMILIES
def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)
ACC = lin("#e2407e")                       # yellow (user choice)
IW = mat("iw", (0.9, 0.9, 0.9), rough=0.5)
WHITE = plast("whitebody", (0.80, 0.80, 0.78), 0.55)
GRAPH = anod("graphite", (0.055, 0.056, 0.06), 0.45)
FIN = anod("fin", ACC, 0.42)
LED_DIM = mat("leddim", (0.02, 0.02, 0.022), rough=0.7)
LED_WH = mat("ledwh", (0.3, 0.3, 0.3), emit=(1, 0.93, 0.85), es=6)
LED_RD = mat("ledrd", (0.05, 0, 0), emit=(1, 0.0, 0.0), es=1.6)   # low strength keeps it red (AgX bleaches strong emission)
SEG_ON = mat("segon2", (0, 0, 0), emit=(1, 0.0, 0.0), es=2.5)


T = 34; TOPZ = T            # deep cube body (mm), coords from flux_plan.py
gbody = prism("body", rrect(124, 160, 6, 16), 0, T, [WHITE, POLISH], 0, -3, chamfer=0.7, cseg=3)
HOLES = bpy.data.collections.new("holes"); scn.collection.children.link(HOLES)
def recess(pts, x=0, y=0, z0=T - 3.0):
    h = prism("hole", pts, z0, T + 2, [], x, y, smooth=False)
    bpy.context.collection.objects.unlink(h); HOLES.objects.link(h); h.hide_render = True; h.hide_viewport = True
hb = gbody.modifiers.new("holes", "BOOLEAN"); hb.operand_type = "COLLECTION"; hb.collection = HOLES; hb.solver = "EXACT"
gbody.modifiers.move(len(gbody.modifiers) - 1, 0)
gbody.modifiers.new("tri", "TRIANGULATE"); gbody.modifiers.move(len(gbody.modifiers) - 1, 0)   # planar tris before the cut: no ngon shading streak
def screw(sx, sy, z):
    prism("screw", circ(1.7, 32), z, z + 0.3, [CHROME], sx, sy, chamfer=0.15, cseg=2)
    for rot in (0, 90):
        c = prism("cross", [(-0.95, -0.17), (0.95, -0.17), (0.95, 0.17), (-0.95, 0.17)], z + 0.25, z + 0.32, [GASKET], sx, sy, smooth=False); c.rotation_euler.z = math.radians(rot)
for sx, sy in ((-58, 73), (58, 73), (-58, -79), (58, -79)): screw(sx, sy, T)
HOT = mat("hot", (0.9, 0, 0), emit=(1, 0.0, 0.0), es=14)
PINKFR = micro(mat("pfrost", (1.0, 0.6, 0.7), rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
PXON = mat("pxon", (0.9, 0, 0), emit=(1, 0.0, 0.0), es=1.5)          # lit pixel: red light under the frost
PXOFF = mat("pxoff", (0.85, 0.7, 0.74), rough=0.6, emit=(1, 0.6, 0.7), es=0.6)
text("CRUSH", -44, 66, T + 0.01, 6, INK, "Doto.ttf", al="LEFT"); text("BIT CRUSHER  /  FX-3", -44, 60.5, T + 0.01, 1.8, INK, al="LEFT")
# 8x6 frosted pixel grid (JUCE redraws the quantized wave)
for c in range(8):
    v = round((math.sin((c + 0.5) / 8 * 2 * math.pi) * 0.5 + 0.5) * 5)
    for r in range(6):
        x, y = -38.5 + c * 11, r * 10.4
        recess(rrect(9.6, 9.3, 1.3), x, y)
        prism("pxbase", rrect(9.5, 9.2, 1.2), T - 2.9, T - 2.7, [PXON if r == v else PXOFF], x, y)
        if r == v:                                            # lit pixel = 3x3 red dots glowing inside (dot-matrix look)
            for i in (-2.6, 0, 2.6):
                for j in (-2.6, 0, 2.6): prism("pxdot", circ(0.75, 24), T + 1.15, T + 1.45, [HOT], x + i, y + j)
        prism("px", rrect(9.4, 9.1, 1.2), T - 2.0, T + 1.6, [PINKFR], x, y, chamfer=0.8, cseg=3)
# FILTER: frosted pink button, red dot staircase glowing inside
BX, BY = 36, -58
recess(circ(7.75, 128), BX, BY)
prism("btnbase", circ(7.7, 128), T - 2.9, T - 2.7, [PXOFF], BX, BY)
for k in range(9): prism("btnsym", circ(0.42, 24), T + 1.15, T + 1.45, [HOT], BX - 3.6 + k * 0.9, BY - 2.2 + (k // 2) * 1.1)
prism("obtn", circ(7.6, 128), T - 2.0, T + 1.6, [PINKFR], BX, BY, chamfer=0.9, cseg=4)
text("FILTER", BX, BY - 10, T + 0.01, 1.7, INK)
exec(open(os.path.join(HERE, "hwkit.py")).read().split("def key(")[0].split("def knob(")[1].join(["def knob(", ""]))   # knob part only
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, T + 0.01, 1.9, INK); o.rotation_euler.z = -tt
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
LGT, GRY, BLK = (0.86, 0.86, 0.84), (0.16, 0.16, 0.17), (0.025, 0.025, 0.028)
for kx, ky, col, ind, lbl, ang, nums in ((-36, -24, ACC, IW, "BITS", -27, N("1", "", "16")),
                                         (0, -24, LGT, INK, "RATE", 27, N("1K", "", "48K")),
                                         (36, -24, GRY, IW, "JITTER", -81, N("0", "", "100")),
                                         (-36, -58, BLK, IW, "MIX", 135, N("0", "", "100")),
                                         (-6, -58, BLK, IW, "OUTPUT", 0, N("-12", "0", "+12"))):
    knob(kx, ky, col, ind, lbl, ang, metal=(lbl == "BITS")); numbers(kx, ky, nums)
    TEXTS[-1 - sum(1 for s in nums if s)].location.y -= 3.8 * U
for fx, fy in ((-54, 69), (54, 69), (-54, -75), (54, -75)):
    prism("foot", circ(4, 48), -0.9, 0.2, [RUB], fx, fy, chamfer=0.4, cseg=2)

# ---- studio from pulse3 (portrait frame for the front shot) ----
REST = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "crush3_")
REST = REST.replace("cam.data.lens = 120; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1120",
                    "cam.data.lens = 160; cam.location = (0, -0.038, 0.95)\n    r.resolution_x, r.resolution_y = 1400, 1700")
BTN_MATS = []
exec(REST)
