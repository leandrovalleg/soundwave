# FLUX — dynamic EQ (eq family, yellow) magnifier design; was: GATE — noise gate (dynamics, orange), proposal 1 "module stack" from wall_plan.py (mm, same coords):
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
ACC = lin("#f2c22e")                       # yellow (user choice)
IW = mat("iw", (0.9, 0.9, 0.9), rough=0.5)
WHITE = plast("whitebody", (0.80, 0.80, 0.78), 0.55)
GRAPH = anod("graphite", (0.055, 0.056, 0.06), 0.45)
FIN = anod("fin", ACC, 0.42)
LED_DIM = mat("leddim", (0.02, 0.02, 0.022), rough=0.7)
LED_WH = mat("ledwh", (0.3, 0.3, 0.3), emit=(1, 0.93, 0.85), es=6)
LED_RD = mat("ledrd", (0.05, 0, 0), emit=(1, 0.0, 0.0), es=1.6)   # low strength keeps it red (AgX bleaches strong emission)
SEG_ON = mat("segon2", (0, 0, 0), emit=(1, 0.0, 0.0), es=2.5)


T = 34; TOPZ = T            # deep cube body (mm), coords from flux_plan.py
gbody = prism("body", rrect(124, 156, 6, 16), 0, T, [WHITE, POLISH], 0, -4, chamfer=0.7, cseg=3)
HOLES = bpy.data.collections.new("holes"); scn.collection.children.link(HOLES)
def recess(pts, x=0, y=0, z0=T - 3.0):
    h = prism("hole", pts, z0, T + 2, [], x, y, smooth=False)
    bpy.context.collection.objects.unlink(h); HOLES.objects.link(h); h.hide_render = True; h.hide_viewport = True
hb = gbody.modifiers.new("holes", "BOOLEAN"); hb.operand_type = "COLLECTION"; hb.collection = HOLES; hb.solver = "EXACT"
gbody.modifiers.move(len(gbody.modifiers) - 1, 0)
def screw(sx, sy, z):
    prism("screw", circ(1.7, 32), z, z + 0.3, [CHROME], sx, sy, chamfer=0.15, cseg=2)
    for rot in (0, 90):
        c = prism("cross", [(-0.95, -0.17), (0.95, -0.17), (0.95, 0.17), (-0.95, 0.17)], z + 0.25, z + 0.32, [GASKET], sx, sy, smooth=False); c.rotation_euler.z = math.radians(rot)
for sx, sy in ((-58, 70), (58, 70), (-58, -78), (58, -78)): screw(sx, sy, T)
LED_GR = mat("ledgr", (0.05, 0.045, 0.04), emit=(1, 0.93, 0.85), es=0.25)
# spectrum window: dynamic band dips in red (JUCE animates)
prism("win", rrect(109.2, 39.2, 1.6), T - 0.5, T + 0.1, [DISP], 0, 45, chamfer=0.2, cseg=2)
FQ = 0.6
for i in range(44):
    p = i / 43; base = 0.6 + 0.22 * math.sin(p * 9) * math.exp(-p)
    v = base - 0.55 * math.exp(-((p - FQ) / 0.07) ** 2) * 0.55; hi = abs(p - FQ) < 0.08; n = int(v * 9)
    for r in range(9):
        on = r < n
        prism("seg", rrect(1.5, 1.5, 0.2), T + 0.1, T + 0.3, [(LED_RD if hi else LED_WH) if on else LED_DIM], -51 + p * 102, 29 + r * 3.6, smooth=False)
text("2.4 KHZ . CUT -6.0 DB", 34, 61, T + 0.12, 2.2, SEG_ON, "Doto.ttf")
text("FLUX", -48, 18, T + 0.01, 6, INK, "Doto.ttf", al="LEFT"); text("DYNAMIC EQ  /  FX-1", -48, 12, T + 0.01, 1.8, INK, al="LEFT")
# cut meter
prism("cutm", rrect(54, 8, 1.4), T - 0.5, T + 0.1, [DISP], -26, -69, chamfer=0.2, cseg=2)
for i in range(16): prism("seg", rrect(1.6, 1.6, 0.2), T + 0.1, T + 0.3, [LED_RD if i < 6 else LED_DIM], -50 + i * 3.2, -69, smooth=False)
text("CUT", -27, -76.5, T + 0.01, 1.8, INK)
# LISTEN: frosted translucent button in a tight pocket, dot-matrix headphone icon glowing below
BX, BY = 40, -68
recess(circ(7.75, 128), BX, BY)
prism("btnbase", circ(7.7, 128), T - 2.9, T - 2.7, [mat("obase", (0.8, 0.77, 0.68), rough=0.6, emit=(1, 0.85, 0.5), es=0.7)], BX, BY)
ICON = mat("oicon", (0.9, 0, 0), emit=(1, 0.0, 0.0), es=8)    # red glow inside the frost; moderate so AgX keeps it red
HALO = mat("ohalo", (0.3, 0, 0), emit=(1, 0.0, 0.0), es=2.5)   # red glow inside the yellow frost
DOTS = [(BX + 2.7 * math.cos(math.radians(d)), BY + 0.8 + 2.7 * math.sin(math.radians(d))) for d in range(180, -1, -30)]
DOTS += [(BX + dx, BY + dy) for dx in (-3.1, -2.1, 2.1, 3.1) for dy in (-0.2, -1.2)]
for x_, y_ in DOTS: prism("halo", circ(0.9, 24), T - 2.4, T - 2.2, [HALO], x_, y_)   # diffused red bloom
for x_, y_ in DOTS: prism("btnsym", circ(0.42, 24), T + 1.15, T + 1.45, [ICON], x_, y_)
FR = micro(mat("ofrost", (1.0, 0.8, 0.3), rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
prism("obtn", circ(7.6, 128), T - 2.0, T + 1.6, [FR], BX, BY, chamfer=0.9, cseg=4)
text("LISTEN", BX, -78, T + 0.01, 1.7, INK)
exec(open(os.path.join(HERE, "hwkit.py")).read().split("def key(")[0].split("def knob(")[1].join(["def knob(", ""]))   # knob part only
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, T + 0.01, 1.9, INK); o.rotation_euler.z = -tt
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
LGT, GRY, BLK = (0.86, 0.86, 0.84), (0.16, 0.16, 0.17), (0.025, 0.025, 0.028)
for kx, ky, col, ind, lbl, ang, nums in ((0, -4, ACC, IW, "FREQ", 27, N("20", "1K", "20K")),
                                         (-36, -4, LGT, INK, "Q", -27, N("0.3", "", "10")),
                                         (36, -4, GRY, IW, "THRESH", 0, N("-60", "-30", "0")),
                                         (-45, -38, LGT, INK, "RATIO", -54, N("1", "", "20")),
                                         (-15, -38, LGT, INK, "RANGE", 0, N("0", "", "-24")),
                                         (15, -38, BLK, IW, "ATTACK", -81, N("0.1", "", "100")),
                                         (45, -38, BLK, IW, "RELEASE", -27, N("10", "", "1K"))):
    knob(kx, ky, col, ind, lbl, ang, metal=(lbl == "FREQ")); numbers(kx, ky, nums)
    TEXTS[-1 - sum(1 for s in nums if s)].location.y -= 3.8 * U
for fx, fy in ((-54, 66), (54, 66), (-54, -74), (54, -74)):
    prism("foot", circ(4, 48), -0.9, 0.2, [RUB], fx, fy, chamfer=0.4, cseg=2)

# ---- studio from pulse3 (portrait frame for the front shot) ----
REST = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "flux3_")
REST = REST.replace("cam.data.lens = 120; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1120",
                    "cam.data.lens = 160; cam.location = (0, -0.039, 0.95)\n    r.resolution_x, r.resolution_y = 1400, 1700")
BTN_MATS = []
exec(REST)
