# JET — flanger (mod violet), reel design from jet_plan.py (mm). Violet anodized reel = DELAY with frosted
# windows over a white dot tape pack, L/R dot scopes, frosted BYPASS. python jet3.py -- alu front|hero SAMPLES PCT
import os, sys, math
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "jet3.py")))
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
gbody = prism("body", rrect(148, 126, 6, 16), 0, T, [WHITE, POLISH], 0, 3, chamfer=0.7, cseg=3)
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
for sx, sy in ((-70, 62), (70, 62), (-70, -56), (70, -56)): screw(sx, sy, T)
VFR = micro(mat("vfrost", (0.80, 0.72, 1.0), rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
BASE = mat("vbase", (0.85, 0.80, 0.95), rough=0.6, emit=(0.85, 0.78, 1.0), es=0.8)
WH = mat("whon", (1, 1, 1), emit=(1, 0.98, 0.95), es=5)
text("JET", -64, 54, T + 0.01, 5.2, INK, "Doto.ttf", al="LEFT"); text("FLANGER  /  JT-1", -64, 49, T + 0.01, 1.7, INK, al="LEFT")
# ---- reel (DELAY): metal disk with 3 real window cutouts, lit tape pack inside ----
RX, RY, RR = -30, 18, 26; K = RR / 30
WIN = collections_win = bpy.data.collections.new("win"); scn.collection.children.link(WIN)
def winpts(t0, ro, ri):
    p = [(math.cos(t0 - 0.62 + 1.24 * j / 12) * ro, math.sin(t0 - 0.62 + 1.24 * j / 12) * ro) for j in range(13)]
    return p + [(math.cos(t0 + 0.62 - 1.24 * j / 12) * ri, math.sin(t0 + 0.62 - 1.24 * j / 12) * ri) for j in range(13)]
AM = micro(mat("kn_jet", ACC, metal=1, rough=0.4), 1600, 0.08, 0.04)
cutter(circ(RR + 0.4, 128), RX, RY)
prism("reelwell", circ(RR + 0.35, 128), T - 2, T - 1.8, [GASKET], RX, RY)
reel = prism("reel", circ(RR, 160), T - 1.0, T + 4.5, [AM], RX, RY, chamfer=0.6, cseg=3)
for k in range(3):
    t0 = math.radians(90 + k * 120)
    h = prism("w", winpts(t0, 25 * K, 11 * K), T - 0.5, T + 6, [], RX, RY, smooth=False)
    bpy.context.collection.objects.unlink(h); WIN.objects.link(h); h.hide_render = True; h.hide_viewport = True
    prism("wbase", winpts(t0, 25 * K, 11 * K), T - 0.4, T - 0.2, [BASE], RX, RY, smooth=False)
    for rr_ in (14, 17, 20, 23):
        for j in range(5):
            tt = t0 - 0.4 + 0.8 * j / 4
            prism("tape", circ(0.5, 14), T + 2.6, T + 2.9, [WH], RX + math.cos(tt) * rr_ * K, RY + math.sin(tt) * rr_ * K)
    prism("wfrost", winpts(t0, 25 * K - 0.15, 11 * K + 0.15), T + 0.2, T + 4.3, [VFR], RX, RY, smooth=False)
wb = reel.modifiers.new("win", "BOOLEAN"); wb.operand_type = "COLLECTION"; wb.collection = WIN; wb.solver = "EXACT"
reel.modifiers.move(len(reel.modifiers) - 1, 0)
reel.modifiers.new("tri", "TRIANGULATE"); reel.modifiers.move(len(reel.modifiers) - 1, 0)
prism("hub", circ(7, 96), T + 4.5, T + 6.2, [mat("hubw", (0.86, 0.86, 0.84), rough=0.45)], RX, RY, chamfer=0.5, cseg=3)
prism("hubc", circ(2, 48), T + 6.2, T + 6.3, [CHROME], RX, RY)
prism("rind", [(-0.35, RR - 5.5), (0.35, RR - 5.5), (0.35, RR - 1.2), (-0.35, RR - 1.2)], T + 4.5, T + 4.53, [IW], RX, RY, smooth=False)
for k in range(11):
    tt = math.radians(-135 + 27 * k)
    tk = prism("tick", [(-0.2, RR + 2.5), (0.2, RR + 2.5), (0.2, RR + 4), (-0.2, RR + 4)], T, T + 0.01, [INK], RX, RY, smooth=False); tk.rotation_euler.z = -tt
text("0.5", RX - 24, RY - 24, T + 0.01, 1.9, INK); text("10 MS", RX + 25, RY - 24, T + 0.01, 1.9, INK); text("DELAY", RX, RY - RR - 5, T + 0.01, 2.1, INK)
# ---- L/R scopes ----
for s_, sy, ph in (("L", 30, 0), ("R", 7, 1.57)):
    prism("disp", rrect(52, 18, 1.4), T - 0.5, T + 0.1, [DISP], 40, sy, chamfer=0.2, cseg=2)
    for c in range(24):
        on = round(3.5 + math.sin(c / 23 * 2 * math.pi + ph) * 3.5)
        for r in range(8):
            prism("seg", circ(0.5 if r == on else 0.42, 12), T + 0.1, T + 0.3, [LED_WH if r == on else LED_DIM], 16.5 + c * 2.05, sy - 7.2 + r * 2.05, smooth=False)
    text(s_, 11.5, sy - 0.8, T + 0.01, 2.0, INK)
# BYPASS: frosted violet, white dot ring inside
BX, BY = 57, 54
recess(circ(7.75, 128), BX, BY)
prism("btnbase", circ(7.7, 128), T - 2.9, T - 2.7, [BASE], BX, BY)
for k in range(8):
    a_ = 2 * math.pi * k / 8
    prism("icon", circ(0.38, 16), T + 1.15, T + 1.45, [WH], BX + math.cos(a_) * 3.4, BY + math.sin(a_) * 3.4)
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
for kx, ky, col, ind, lbl, ang, nums, metal in ((-56, -32, LGT, INK, "RATE", -121, N("0.02", "", "5"), False),
                                                (-28, -32, LGT, INK, "DEPTH", 54, N("0", "", "100"), False),
                                                (0, -32, BLK, IW, "FEEDBK", 86, N("-95", "0", "+95"), False),
                                                (28, -32, BLK, IW, "WIDTH", 0, N("0", "", "180"), False),
                                                (56, -32, BLK, IW, "MIX", 0, N("0", "", "100"), False)):
    knob(kx, ky, col, ind, lbl, ang, metal=metal); numbers(kx, ky, nums)
    TEXTS[-1 - sum(1 for s in nums if s)].location.y -= 3.8 * U
for fx, fy in ((-66, 58), (66, 58), (-66, -52), (66, -52)):
    prism("foot", circ(4, 48), -0.9, 0.2, [RUB], fx, fy, chamfer=0.4, cseg=2)
REST = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "jet3_")
REST = REST.replace("cam.data.lens = 120; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1120",
                    "cam.data.lens = 160; cam.location = (0, -0.021, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1600")
BTN_MATS = []
exec(REST)
