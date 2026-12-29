# ORBIT — phaser (mod violet), coords from orbit_plan.py shifted y-3 (mm), PULSE language: alu tray + glass,
# square grille with orbiting notches, CENTRE readout, INV key, violet metal CENTRE knob, brushed alu RATE
# thumbwheel through the right edge, frosted BYPASS. python orbit3.py -- alu front|hero SAMPLES PCT
import os, sys, math
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "orbit3.py")))
sys.path.insert(0, HERE)
SRC = open(os.path.join(HERE, "pulse3.py")).read()
exec(SRC[:SRC.index("# ================= body")])
def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)
ACC = lin("#7b5ce0")
IW = mat("iw", (0.9, 0.9, 0.9), rough=0.5)
B = SRC[SRC.index("# ================= body"):SRC.index("# antenna-style")]
B = B.replace("W, H, T, R = 200, 124, 22, 9", "W, H, T, R = 144, 122, 30, 8.5")
exec(B)
# ---- grille (PULSE code, JET size) with L/R sweeps ----
G = SRC[SRC.index("# ================= grille display"):SRC.index("# LED field behind holes")]
G = G.replace("GX, GY, GW, GH = -6, 35, 176, 38", "GX, GY, GW, GH = -28, 17, 59.8, 59.8").replace("P, HR, HS = 3.0, 1.05, 16", "P, HR, HS = 2.6, 0.92, 16")
exec(G)
LED_RO = mat("ledro", (0.3, 0.0, 0.0), emit=(1, 0.0, 0.0), es=4)
for c in range(COLS):
    for r in range(ROWS):
        x = -gw / 2 + P * (c + 0.5); y = -gh / 2 + P * (r + 0.5); d = math.hypot(x, y); ang = math.atan2(y, x); m = None
        def near(a0, w): return abs((ang - a0 + math.pi) % (2 * math.pi) - math.pi) < w
        if abs(d - 20) < 0.95: m = LED_RO if any(near(k * math.pi / 2 + 0.6, 0.32) for k in range(4)) else LED_W
        elif abs(d - 11) < 0.95: m = LED_RO if any(near(k * math.pi - 0.4, 0.5) for k in range(2)) else LED_W
        elif d < 1.5: m = LED_W
        if m: prism("led", rrect(1.4, 1.4, 0.25, 2), T - 2.2, T - 1.7, [m], GX + x, GY + y, smooth=False)
# ---- identity, CENTRE readout ----
text("ORBIT", 10, 41, TOPZ + 0.01, 6, INK, "Doto.ttf", "LEFT")
text("PHASER  /  OR-1", 10, 35, TOPZ + 0.01, 1.7, INK, al="LEFT")
cutter(rrect(52.6, 12.6, 1.4), 36, 21)
prism("dispwell", rrect(52.6, 12.6, 1.4), T - 2.5, T - 0.6, [GASKET], 36, 21)
prism("disp", rrect(52, 12, 1.2), T - 0.8, T - 0.15, [DISP], 36, 21, chamfer=0.2, cseg=2)
text("1.0 KHZ", 36, 21, T - 0.14, 5.0, SEG_ON, "Doto.ttf")
text("CENTRE", 36, 10.5, TOPZ + 0.01, 1.6, INK)
# ---- INV square key ----
cutter(rrect(14.8, 12.8, 2.3), 17, -3)
prism("key", rrect(14, 12, 2.0), T - 2.0, T + 2.0, [SIL], 17, -3, chamfer=1.0, cseg=5)
text("INV", 17, -13.5, TOPZ + 0.01, 1.6, INK)
# ---- knob row (shared form), CENTRE violet anodized ----
exec(open(os.path.join(HERE, "hwkit.py")).read().split("def key(")[0].split("def knob(")[1].join(["def knob(", ""]))
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, TOPZ + 0.01, 1.9, INK); o.rotation_euler.z = -tt
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
MID, BLK = (0.62, 0.62, 0.60), (0.025, 0.025, 0.028)
for i, (col, ind, lbl, ang, nums, metal) in enumerate(((MID, INK, "DEPTH", 27, N("0", "", "100"), False),
                                                     (ACC, IW, "CENTRE", -13, N("100", "1K", "8K"), True),
                                                     (BLK, IW, "FEEDBK", 57, N("-95", "0", "+95"), False),
                                                     (BLK, IW, "MIX", 0, N("0", "", "100"), False))):
    kx = -42 + i * 26
    knob(kx, -35, col, ind, lbl, ang, metal=metal); numbers(kx, -35, nums)
    TEXTS[-1 - sum(1 for s in nums if s)].location.y -= 3.8 * U
# ---- RATE: brushed aluminium thumbwheel through a slot in the right edge (PULSE VOL wheel) ----
WX, WY, WR = W / 2 - 5, -31, 12
cutter(rrect(7.4, 26.5, 1.5), WX, WY, z0=-5, z1=40)
fcut = frame.modifiers.new("slot", "BOOLEAN"); fcut.object = CUT.objects[-1]; fcut.solver = "EXACT"
frame.modifiers.move(len(frame.modifiers) - 1, 0)
WALU = micro(mat("walu", (0.82, 0.82, 0.81), metal=1, rough=0.28), 1600, 0.08, 0.04)
wh = prism("wheel", knurl_soft(WR, 0.3, 90), -3, 3, [WALU], chamfer=0.4)
wh.rotation_euler = (0, math.radians(90), 0); wh.location = (WX * U, WY * U, (T - 9) * U)
prism("wslotfloor", rrect(7.2, 26, 1.4), 2, 2.1, [GASKET], WX, WY)
text("RATE", WX - 7, WY - 17.5, TOPZ + 0.01, 1.6, INK, al="RIGHT")
text("0.4 HZ", WX - 7, WY, TOPZ + 0.01, 1.6, INK, al="RIGHT", live=True)
# ---- BYPASS: frosted violet round, white dot ring backlit ----
VFR = micro(mat("vfrost", (0.80, 0.72, 1.0), rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
BASE = mat("vbase", (0.85, 0.80, 0.95), rough=0.6, emit=(0.85, 0.78, 1.0), es=0.8)
WH = mat("whon", (1, 1, 1), emit=(1, 0.98, 0.95), es=5)
BX, BY = 50, -3
cutter(circ(7.75, 128), BX, BY)
prism("btnbase", circ(7.7, 128), T - 2.9, T - 2.7, [BASE], BX, BY)
for k in range(8):
    a_ = 2 * math.pi * k / 8
    prism("icon", circ(0.38, 16), T + 1.15, T + 1.45, [WH], BX + math.cos(a_) * 3.4, BY + math.sin(a_) * 3.4)
prism("obtn", circ(7.6, 128), T - 2.0, T + 1.6, [VFR], BX, BY, chamfer=0.9, cseg=4)
text("BYPASS", BX, BY - 11, TOPZ + 0.01, 1.7, INK)
gb = glass.modifiers.new("cuts", "BOOLEAN"); gb.operand_type = "COLLECTION"; gb.collection = CUT; gb.solver = "EXACT"
glass.modifiers.move(len(glass.modifiers) - 1, 0)
gs = gasket.modifiers.new("cuts", "BOOLEAN"); gs.operand_type = "COLLECTION"; gs.collection = CUT; gs.solver = "EXACT"
REST = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "orbit3_")
REST = REST.replace("cam.data.lens = 120; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1120", "cam.data.lens = 165; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1700, 1600")
BTN_MATS = []
exec(REST)
