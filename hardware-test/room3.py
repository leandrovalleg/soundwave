# ROOM — convolution reverb (space family, teal) selector design, coords from room_plan.py; was: GATE — noise gate (dynamics, orange), proposal 1 "module stack" from wall_plan.py (mm, same coords):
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
ACC = lin("#14a5b4")                       # yellow (user choice)
IW = mat("iw", (0.9, 0.9, 0.9), rough=0.5)
WHITE = plast("whitebody", (0.80, 0.80, 0.78), 0.55)
GRAPH = anod("graphite", (0.055, 0.056, 0.06), 0.45)
FIN = anod("fin", ACC, 0.42)
LED_DIM = mat("leddim", (0.02, 0.02, 0.022), rough=0.7)
LED_WH = mat("ledwh", (0.3, 0.3, 0.3), emit=(1, 0.93, 0.85), es=6)
LED_RD = mat("ledrd", (0.05, 0, 0), emit=(1, 0.0, 0.0), es=1.6)   # low strength keeps it red (AgX bleaches strong emission)
SEG_ON = mat("segon2", (0, 0, 0), emit=(1, 0.0, 0.0), es=2.5)


T = 34; TOPZ = T            # deep cube body (mm), coords from flux_plan.py
gbody = prism("body", rrect(148, 128, 6, 16), 0, T, [WHITE, POLISH], 0, -2, chamfer=0.7, cseg=3)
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
for sx, sy in ((-70, 58), (70, 58), (-70, -62), (70, -62)): screw(sx, sy, T)
TFR = micro(mat("tfrost", (0.62, 0.92, 0.95), rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
BASE = mat("tbase", (0.75, 0.85, 0.86), rough=0.6, emit=(0.8, 0.95, 1.0), es=0.8)
WH = mat("whon", (1, 1, 1), emit=(1, 0.98, 0.95), es=5)
ROOMLED = mat("roomled", (0.9, 0, 0), emit=(1, 0.0, 0.0), es=2.5)   # room plans are LED dots: active lit red, others dark
GREYINK = mat("greyink", (0.18, 0.18, 0.17), rough=0.6)
LED_GR = mat("ledgr", (0.05, 0.045, 0.04), emit=(1, 0.93, 0.85), es=0.25)
text("ROOM", -64, 50, T + 0.01, 6, INK, "Doto.ttf", al="LEFT"); text("CONVOLUTION  /  FX-5", -64, 44.5, T + 0.01, 1.8, INK, al="LEFT")
PLANS = {"ROOM": [(i, j) for i in range(4) for j in range(4) if i in (0, 3) or j in (0, 3)],
         "HALL": [(i, j) for i in range(7) for j in range(3) if i in (0, 6) or j in (0, 2)],
         "PLATE": [(i, 0) for i in range(7)] + [(i, 1) for i in range(7)],
         "FILE": [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (0, 1), (4, 1), (0, 2), (4, 2), (0, 3), (1, 3), (2, 3), (2, 2), (3, 2)]}
def plan(x, y, kind, m, z0, z1):
    pts = PLANS[kind]; mx = max(p[0] for p in pts); my = max(p[1] for p in pts)
    for i, j in pts: prism("pd", circ(0.45, 20), z0, z1, [m], x + (i - mx / 2) * 1.5, y + (j - my / 2) * 1.5)
# SPACE selector: room floor plans printed around it, active one in black
SX, SY = -38, 6
for k, kind in enumerate(("ROOM", "HALL", "PLATE", "FILE")):
    a_ = math.radians(-120 + k * 80); x = SX + math.sin(a_) * 21; y = SY + math.cos(a_) * 21; on = kind == "HALL"
    plan(x, y, kind, ROOMLED if on else LED_DIM, T - 0.1, T + 0.25); text(kind, x, y - 5.5, T + 0.01, 1.6, INK if on else GREYINK)
text("SPACE", SX, SY - 25, T + 0.01, 2.1, INK)
# IR screen
prism("disp", rrect(64, 36, 1.6), T - 0.5, T + 0.1, [DISP], 34, 30, chamfer=0.2, cseg=2)
for c in range(29):
    amp = 15 * math.exp(-c / 30 * 3.5) * (0.6 + 0.4 * abs(math.sin(c * 1.7)))
    for r in range(13):
        y = 14.5 + r * 2.6; on = abs(y - 30) <= amp
        prism("seg", rrect(1.1, 1.1, 0.2), T + 0.1, T + 0.3, [LED_WH if on else LED_DIM], 5 + c * 2.1, y, smooth=False)
text("HALL  2.4 S", 62, 44.2, T + 0.32, 2.2, SEG_ON, "Doto.ttf", al="RIGHT")
text("IR", 34, 7.5, T + 0.01, 1.6, INK)
# LOAD IR: frosted teal button, white dot folder glowing inside
BX, BY = 50, -8
recess(circ(7.75, 128), BX, BY)
prism("btnbase", circ(7.7, 128), T - 2.9, T - 2.7, [BASE], BX, BY)
plan(BX, BY - 0.6, "FILE", WH, T + 1.15, T + 1.45)
prism("obtn", circ(7.6, 128), T - 2.0, T + 1.6, [TFR], BX, BY, chamfer=0.9, cseg=4)
text("LOAD IR", BX, BY - 10, T + 0.01, 1.7, INK)
exec(open(os.path.join(HERE, "hwkit.py")).read().split("def key(")[0].split("def knob(")[1].join(["def knob(", ""]))   # knob part only
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, T + 0.01, 1.9, INK); o.rotation_euler.z = -tt
# selector body: the shared knob form in teal anodized metal, 4 detent ticks aimed at the rooms
cutter(circ(6.3, 64), SX, SY)
prism("seat", circ(6.25, 64), T - 2, T + 0.15, [CHROME], SX, SY, chamfer=0.15)
am = micro(mat("kn_space", ACC, metal=1, rough=0.4), 1600, 0.08, 0.04)
prism("skirt", knurl_pts(5.6, 0.22, 120), T + 0.15, T + 6.5, [am], SX, SY)
prism("cap", circ(5.25, 96), T + 6.5, T + 8.2, [am], SX, SY, chamfer=0.5, cseg=3)
i_ = prism("ind", [(-0.3, 1.4), (0.3, 1.4), (0.3, 4.3), (-0.3, 4.3)], T + 8.2, T + 8.23, [IW], SX, SY, smooth=False); i_.rotation_euler.z = math.radians(40)
for k in range(4):
    tk = prism("tick", [(-0.15, 7.4), (0.15, 7.4), (0.15, 9), (-0.15, 9)], T, T + 0.01, [INK], SX, SY, smooth=False); tk.rotation_euler.z = -math.radians(-120 + k * 80)
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
LGT, BLK = (0.86, 0.86, 0.84), (0.025, 0.025, 0.028)
for kx, ky, col, ind, lbl, ang, nums in ((-51, -40, LGT, INK, "PRE", -81, N("0", "", "200")),
                                         (-17, -40, LGT, INK, "LOW CUT", -54, N("20", "", "1K")),
                                         (17, -40, LGT, INK, "HIGH CUT", 54, N("2K", "", "20K")),
                                         (51, -40, BLK, IW, "MIX", -40, N("0", "", "100"))):
    knob(kx, ky, col, ind, lbl, ang); numbers(kx, ky, nums)
    TEXTS[-1 - sum(1 for s in nums if s)].location.y -= 3.8 * U
for fx, fy in ((-66, 54), (66, 54), (-66, -58), (66, -58)):
    prism("foot", circ(4, 48), -0.9, 0.2, [RUB], fx, fy, chamfer=0.4, cseg=2)

# ---- studio from pulse3 (portrait frame for the front shot) ----
REST = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "room3_")
REST = REST.replace("cam.data.lens = 120; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1120",
                    "cam.data.lens = 165; cam.location = (0, -0.037, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1600")
BTN_MATS = []
exec(REST)
