# PRISM — 6-band EQ (dynamics, orange), proposal 1 "module stack" from wall_plan.py (mm, same coords):
# graphite grille block (meters behind holes) over a white body, orange anodized side fin with the LIMIT jewel,
# meter-source keys on the right edge. Shared knob/key parts. python prism3.py -- alu front|hero SAMPLES PCT
import os, sys, math
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "prism3.py")))
sys.path.insert(0, HERE)
SRC = open(os.path.join(HERE, "pulse3.py")).read()
exec(SRC[:SRC.index("# ================= body")])            # args, materials, helpers (prism, text, cutter...)
from colors import FAMILIES
def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)
ACC = lin("#f2c22e")                       # eq yellow
IW = mat("iw", (0.9, 0.9, 0.9), rough=0.5)
WHITE = plast("whitebody", (0.80, 0.80, 0.78), 0.55)
GRAPH = anod("graphite", (0.055, 0.056, 0.06), 0.45)
FIN = anod("fin", ACC, 0.42)
LED_DIM = mat("leddim", (0.02, 0.02, 0.022), rough=0.7)
LED_WH = mat("ledwh", (0.3, 0.3, 0.3), emit=(1, 0.93, 0.85), es=6)
LED_RD = mat("ledrd", (0.05, 0, 0), emit=(1, 0.0, 0.0), es=1.6)   # low strength keeps it red (AgX bleaches strong emission)
SEG_ON = mat("segon2", (0, 0, 0), emit=(1, 0.0, 0.0), es=2.5)

def frost(name, tint): return micro(mat(name, tint, rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)

def frost(name, tint): return micro(mat(name, tint, rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
T = 34; TOPZ = T
LGT = (0.86, 0.86, 0.84); GRY = (0.16, 0.16, 0.17); BLK = (0.025, 0.025, 0.028)
body = prism("body", rrect(212, 144, 6, 16), 0, T, [WHITE, POLISH], 0, -12, chamfer=0.7, cseg=3)
HOLES = bpy.data.collections.new("holes"); scn.collection.children.link(HOLES)
def recess(pts, x=0, y=0, z0=T - 3.0):                       # real pocket in the body so backlit parts can sit below the surface
    h = prism("hole", pts, z0, T + 2, [], x, y, smooth=False)
    bpy.context.collection.objects.unlink(h); HOLES.objects.link(h); h.hide_render = True; h.hide_viewport = True
hb = body.modifiers.new("holes", "BOOLEAN"); hb.operand_type = "COLLECTION"; hb.collection = HOLES; hb.solver = "EXACT"
body.modifiers.move(len(body.modifiers) - 1, 0)
def screw(sx, sy, z):
    prism("screw", circ(1.7, 32), z, z + 0.3, [CHROME], sx, sy, chamfer=0.15, cseg=2)
    for rot in (0, 90):
        c = prism("cross", [(-0.95, -0.17), (0.95, -0.17), (0.95, 0.17), (-0.95, 0.17)], z + 0.25, z + 0.32, [GASKET], sx, sy, smooth=False); c.rotation_euler.z = math.radians(rot)
for sx, sy in ((-102, 56), (102, 56), (-102, -80), (102, -80)): screw(sx, sy, T)
for fx, fy in ((-92, 48), (92, 48), (-92, -72), (92, -72)): prism("foot", circ(4, 48), -0.9, 0.2, [RUB], fx, fy, chamfer=0.4, cseg=2)
# ---- frosted triangular PRISM lamp (ACTIVE button): light enters, fans out as dots; red ray glows ----
TRI = [(-90, 26), (-62, 26), (-76, 51)]
recess([(-90.4, 25.6), (-61.6, 25.6), (-76, 51.5)])          # tight pocket: the shape itself is the edge, no dark ring
prism("btnbase", TRI, T - 2.9, T - 2.7, [mat("tbase", (0.8, 0.77, 0.68), rough=0.6, emit=(1, 0.72, 0.1), es=2.5)], smooth=False)   # warm backlight behind the frost
RAY = mat("ray", (0.05, 0, 0), emit=(1, 0.0, 0.0), es=30)
WARM = mat("warm", (0.35, 0.28, 0.1), emit=(1, 0.75, 0.3), es=0.6)
for k, cx_ in enumerate((-82, -79, -76, -73, -70)):          # vertical dot columns that follow the prism outline
    ymax = 51 - abs(cx_ + 76) / 14 * 25 - 3.5
    y = 29.5
    while y <= ymax:
        prism("btnsym", rrect(0.9, 0.9, 0.15), T - 2.7, T - 2.3, [RAY if k == 2 else WARM], cx_, y, smooth=False); y += 2.2
prism("btnprism", TRI, T - 2.0, T + 3.2, [frost("tfrost", (1.0, 0.68, 0.04))], chamfer=0.9, cseg=4)
text("ACTIVE", -76, 21.5, T + 0.01, 1.8, INK)
text("PRISM", -56, 44, T + 0.01, 7, INK, "Doto.ttf", "LEFT")
text("6-BAND EQ  /  PR-1", -56, 36.5, T + 0.01, 1.9, INK, al="LEFT")
# ---- curve window ----
prism("swell", rrect(111.2, 33.2, 1.6), T - 0.5, T + 0.05, [GASKET], 43, 38)
prism("screen", rrect(110, 32, 1.4), T - 0.4, T + 0.1, [DISP], 43, 38, chamfer=0.2, cseg=2)
LED_WH = mat("ledwh2", (0.3, 0.3, 0.3), emit=(1, 0.93, 0.85), es=3)
GRID = mat("grid", (0.04, 0.035, 0.033), rough=0.6)
for i in range(80):
    p = i / 79
    g = -1.6 * math.exp(-p / 0.04) + 0.9 * math.exp(-((p - 0.3) / 0.07) ** 2) - 0.7 * math.exp(-((p - 0.6) / 0.05) ** 2) + 0.5 / (1 + math.exp(-(p - 0.8) * 30)) - 2 / (1 + math.exp(-(p - 0.97) * 60))
    prism("tap", rrect(0.9, 0.9, 0.15), T + 0.1, T + 0.25, [LED_RD if abs(p - 0.3) < 0.025 else LED_WH], -9 + p * 104, 39 + g * 7, smooth=False)
text("B1  .  320 HZ  .  +4.5 DB  .  Q 1.2", 43, 24.6, T + 0.11, 1.6, SEG_ON, "Doto.ttf")
exec(open(os.path.join(HERE, "hwkit.py")).read().split("def key(")[0].split("def knob(")[1].join(["def knob(", ""]))   # knob part only
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, T + 0.01, 1.9, INK); o.rotation_euler.z = -tt

def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, T + 0.01, 1.9, INK); o.rotation_euler.z = -tt
def K(kx, ky, col, lbl, val, nums):
    knob(kx, ky, col, INK if col in (LGT, ACC) else IW, lbl, -135 + 270 * val)
    numbers(kx, ky, nums); TEXTS[-1 - sum(1 for s in nums if s)].location.y -= 3.8 * U
F = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
KEYLIT = mat("keylit", (0.05, 0, 0), emit=(1, 0.0, 0.0), es=3)
cols = [("LOW CUT", "lc"), ("LOW", "ls"), ("BELL 1", "b1"), ("BELL 2", "b2"), ("HIGH", "hs"), ("HIGH CUT", "hc")]
for k, (name, b) in enumerate(cols):
    x = -90 + k * 29; bell = b in ("b1", "b2")
    text(name, x, 13, T + 0.01, 1.9, INK)
    K(x, -2, ACC if bell else LGT, "FREQ", [0.2, 0.3, 0.35, 0.6, 0.8, 0.9][k], F("20", "200", "2K") if k < 2 else (F("20", "1K", "20K") if bell else F("1K", "5K", "20K")))
    if b in ("lc", "hc"):
        prism("btnbase", rrect(8.6, 6.6, 0.8), T - 0.6, T - 0.4, [KEYLIT], x, -30)
        prism("fkey", rrect(9.6, 7.6, 1.2), T - 0.5, T + 2.2, [frost("fkon", (1.0, 0.55, 0.5))], x, -30, chamfer=0.6, cseg=3)
        text("ON", x, -30, T + 2.21, 1.7, mat("kred", RED, rough=0.5))
    else:
        K(x, -32, GRY, "GAIN", [0, 0.6, 0.7, 0.35, 0.62, 0][k], F("-18", "0", "+18"))
    if bell: K(x, -62, BLK, "Q", 0.4, F("0.3", "", "10"))
K(89, -32, BLK, "OUTPUT", 0.5, F("-12", "0", "+12"))

# ---- studio from pulse3 (portrait frame for the front shot) ----
REST = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "prism3_")
REST = REST.replace("cam.data.lens = 120; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1120",
                    "cam.data.lens = 112; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1300")
BTN_MATS = []
exec(REST)
