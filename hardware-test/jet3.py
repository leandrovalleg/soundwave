# JET — flanger (mod violet) v2 in PULSE language, coords from jet_plan.py (mm): alu tray + glass top,
# perforated grille with L (white) / R (red) sweep LEDs behind, DELAY readout, square INV/MONO keys,
# knob row with violet anodized DELAY, frosted round BYPASS. python jet3.py -- alu front|hero SAMPLES PCT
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
B = SRC[SRC.index("# ================= body"):SRC.index("# antenna-style")]
B = B.replace("W, H, T, R = 200, 124, 22, 9", "W, H, T, R = 164, 96, 30, 8.5")
exec(B)
# ---- grille (PULSE code, JET size) with L/R sweeps ----
G = SRC[SRC.index("# ================= grille display"):SRC.index("# LED field behind holes")]
G = G.replace("GX, GY, GW, GH = -6, 35, 176, 38", "GX, GY, GW, GH = 0, 23, 144, 30").replace("P, HR, HS = 3.0, 1.05, 16", "P, HR, HS = 2.6, 0.92, 16")
exec(G)
for c in range(COLS):
    l = round((ROWS - 1) / 2 + math.sin(c / (COLS - 1) * 2 * math.pi * 1.5) * (ROWS - 1) / 2 * 0.9)
    r_ = round((ROWS - 1) / 2 + math.sin(c / (COLS - 1) * 2 * math.pi * 1.5 + 1.6) * (ROWS - 1) / 2 * 0.9)
    for r, m in ((l, LED_W), (r_, LED_R)):
        lx, ly = GX - gw / 2 + P * (c + 0.5), GY - gh / 2 + P * (r + 0.5)
        prism("led", rrect(1.4, 1.4, 0.25, 2), T - 2.2, T - 1.7, [m], lx, ly, smooth=False)
text("L", -75.5, 30, TOPZ + 0.01, 1.6, INK); text("R", -75.5, 14, TOPZ + 0.01, 1.6, INK)
# ---- identity, DELAY readout (PULSE BPM window) ----
text("JET", -72, -2, TOPZ + 0.01, 6, INK, "Doto.ttf", "LEFT")
text("FLANGER  /  STEREO  /  JT-1", -72, -8, TOPZ + 0.01, 1.7, INK, al="LEFT")
cutter(rrect(32.6, 10.6, 1.4), 20, -1)
prism("dispwell", rrect(32.6, 10.6, 1.4), T - 2.5, T - 0.6, [GASKET], 20, -1)
prism("disp", rrect(32, 10, 1.2), T - 0.8, T - 0.15, [DISP], 20, -1, chamfer=0.2, cseg=2)
text("2.0 MS", 20, -1, T - 0.14, 4.6, SEG_ON, "Doto.ttf")
text("DELAY", 20, -10.5, TOPZ + 0.01, 1.6, INK)
# ---- square keys INV / MONO (PULSE pads) ----
for kx, lbl in ((52, "INV"), (68, "MONO")):
    cutter(rrect(12.8, 10.8, 2.3), kx, -1)
    prism("key", rrect(12, 10, 2.0), T - 2.0, T + 2.0, [SIL], kx, -1, chamfer=1.0, cseg=5)
    text(lbl, kx, -10.5, TOPZ + 0.01, 1.6, INK)
# ---- knob row (shared form), DELAY violet anodized ----
exec(open(os.path.join(HERE, "hwkit.py")).read().split("def key(")[0].split("def knob(")[1].join(["def knob(", ""]))
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, TOPZ + 0.01, 1.9, INK); o.rotation_euler.z = -tt
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
LGT, MID, BLK = (0.86, 0.86, 0.84), (0.62, 0.62, 0.60), (0.025, 0.025, 0.028)
for i, (col, ind, lbl, ang, nums, metal) in enumerate(((LGT, INK, "RATE", -121, N("0.02", "", "5"), False),
                                                     (MID, INK, "DEPTH", 54, N("0", "", "100"), False),
                                                     (ACC, IW, "DELAY", -92, N("0.5", "", "10"), True),
                                                     (BLK, IW, "FEEDBK", 86, N("-95", "0", "+95"), False),
                                                     (BLK, IW, "WIDTH", 0, N("0", "", "180"), False),
                                                     (BLK, IW, "MIX", 0, N("0", "", "100"), False))):
    kx = -58 + i * 21
    knob(kx, -26, col, ind, lbl, ang, metal=metal); numbers(kx, -26, nums)
    TEXTS[-1 - sum(1 for s in nums if s)].location.y -= 3.8 * U
# ---- BYPASS: frosted violet round, white dot ring backlit ----
VFR = micro(mat("vfrost", (0.80, 0.72, 1.0), rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
BASE = mat("vbase", (0.85, 0.80, 0.95), rough=0.6, emit=(0.85, 0.78, 1.0), es=0.8)
WH = mat("whon", (1, 1, 1), emit=(1, 0.98, 0.95), es=5)
BX, BY = 68, -26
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
REST = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "jet3_")
REST = REST.replace("cam.data.lens = 120; cam.location = (0, -0.035, 0.95)", "cam.data.lens = 140; cam.location = (0, -0.035, 0.95)")
BTN_MATS = []
exec(REST)
