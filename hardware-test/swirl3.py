# SWIRL — chorus (mod family, violet), coords from swirl_plan.py (mm). Waveform-only dot screen,
# violet anodized RATE knob, frosted violet BYPASS with white dot swirl. python swirl3.py -- alu front|hero SAMPLES PCT
import os, sys, math
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "swirl3.py")))
sys.path.insert(0, HERE)
SRC = open(os.path.join(HERE, "pulse3.py")).read()
exec(SRC[:SRC.index("# ================= body")])
def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)
ACC = lin("#7b5ce0")
IW = mat("iw", (0.9, 0.9, 0.9), rough=0.5)
WHITE = plast("whitebody", (0.80, 0.80, 0.78), 0.55)
LED_DIM = mat("leddim", (0.02, 0.02, 0.022), rough=0.7)
LED_WH = mat("ledwh", (0.3, 0.3, 0.3), emit=(1, 0.93, 0.85), es=6)
LED_RD = mat("ledrd", (0.05, 0, 0), emit=(1, 0.0, 0.0), es=2.5)
T = 34; TOPZ = T
gbody = prism("body", rrect(148, 102, 6, 16), 0, T, [WHITE, POLISH], 0, 11, chamfer=0.7, cseg=3)
HOLES = bpy.data.collections.new("holes"); scn.collection.children.link(HOLES)
def recess(pts, x=0, y=0, z0=T - 3.0):
    h = prism("hole", pts, z0, T + 2, [], x, y, smooth=False)
    bpy.context.collection.objects.unlink(h); HOLES.objects.link(h); h.hide_render = True; h.hide_viewport = True
hb = gbody.modifiers.new("holes", "BOOLEAN"); hb.operand_type = "COLLECTION"; hb.collection = HOLES; hb.solver = "EXACT"
gbody.modifiers.move(len(gbody.modifiers) - 1, 0)
gbody.modifiers.new("tri", "TRIANGULATE"); gbody.modifiers.move(len(gbody.modifiers) - 1, 0)
def screw(sx, sy, z):
    prism("screw", circ(1.7, 32), z, z + 0.3, [CHROME], sx, sy, chamfer=0.15, cseg=2)
    for rot in (0, 90):
        c = prism("cross", [(-0.95, -0.17), (0.95, -0.17), (0.95, 0.17), (-0.95, 0.17)], z + 0.25, z + 0.32, [GASKET], sx, sy, smooth=False); c.rotation_euler.z = math.radians(rot)
for sx, sy in ((-70, 58), (70, 58), (-70, -36), (70, -36)): screw(sx, sy, T)
VFR = micro(mat("vfrost", (0.80, 0.72, 1.0), rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
BASE = mat("vbase", (0.85, 0.80, 0.95), rough=0.6, emit=(0.85, 0.78, 1.0), es=0.8)
WH = mat("whon", (1, 1, 1), emit=(1, 0.98, 0.95), es=5)
text("SWIRL", -64, 50, T + 0.01, 5.2, INK, "Doto.ttf", al="LEFT"); text("CHORUS  /  SW-1", -64, 45, T + 0.01, 1.7, INK, al="LEFT")
# waveform screen: two voices only (white + red)
prism("disp", rrect(132, 34, 1.6), T - 0.5, T + 0.1, [DISP], 0, 21, chamfer=0.2, cseg=2)
for c in range(63):
    x = -63.55 + c * 2.05; on = {}
    for ph, m in ((0, LED_WH), (1.3, LED_RD)):
        y = 21.2 + math.sin(c / 62 * 2 * math.pi * 2 + ph) * 13
        on[round((y - 6.6) / 2.05)] = m
    for r in range(16):
        prism("seg", circ(0.5 if r in on else 0.42, 12), T + 0.1, T + 0.3, [on.get(r, LED_DIM)], x, 6.6 + r * 2.05, smooth=False)
# BYPASS: frosted violet, white dot swirl inside
BX, BY = 57, 50
recess(circ(7.75, 128), BX, BY)
prism("btnbase", circ(7.7, 128), T - 2.9, T - 2.7, [BASE], BX, BY)
for k in range(11):
    a_ = k * 0.62; r_ = 0.8 + k * 0.33
    prism("icon", circ(0.38, 16), T + 1.15, T + 1.45, [WH], BX + math.cos(a_) * r_, BY + math.sin(a_) * r_)
prism("obtn", circ(7.6, 128), T - 2.0, T + 1.6, [VFR], BX, BY, chamfer=0.9, cseg=4)
text("BYPASS", BX - 11, BY - 0.6, T + 0.01, 1.7, INK, al="RIGHT")
exec(open(os.path.join(HERE, "hwkit.py")).read().split("def key(")[0].split("def knob(")[1].join(["def knob(", ""]))
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, T + 0.01, 1.9, INK); o.rotation_euler.z = -tt
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
LGT, BLK = (0.86, 0.86, 0.84), (0.025, 0.025, 0.028)
for kx, ky, col, ind, lbl, ang, nums, metal in ((-56, -12, ACC, IW, "RATE", -103, N("0.05", "", "5"), True),
                                                (-28, -12, LGT, INK, "DEPTH", -40, N("0", "", "100"), False),
                                                (0, -12, LGT, INK, "DELAY", -54, N("5", "", "30"), False),
                                                (28, -12, BLK, IW, "FEEDBK", -135, N("0", "", "50"), False),
                                                (56, -12, BLK, IW, "MIX", 0, N("0", "", "100"), False)):
    knob(kx, ky, col, ind, lbl, ang, metal=metal); numbers(kx, ky, nums)
    TEXTS[-1 - sum(1 for s in nums if s)].location.y -= 3.8 * U
for fx, fy in ((-66, 54), (66, 54), (-66, -32), (66, -32)):
    prism("foot", circ(4, 48), -0.9, 0.2, [RUB], fx, fy, chamfer=0.4, cseg=2)
REST = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "swirl3_")
REST = REST.replace("cam.data.lens = 120; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1120",
                    "cam.data.lens = 165; cam.location = (0, -0.013, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1400")
BTN_MATS = []
exec(REST)
