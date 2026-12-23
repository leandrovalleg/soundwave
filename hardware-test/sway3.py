# SWAY — auto-pan / tremolo (mod violet), coords from sway_plan.py shifted y+3 (mm), PULSE language: alu tray +
# glass, 3 printed pods: DEPTH + SHAPE keys + L/C/R LED bar | RATE + MODE keys | violet metal SYNC selector +
# readout + frosted BYPASS. python sway3.py -- alu front|hero SAMPLES PCT
import os, sys, math
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "sway3.py")))
sys.path.insert(0, HERE)
SRC = open(os.path.join(HERE, "pulse3.py")).read()
exec(SRC[:SRC.index("# ================= body")])
def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)
ACC = lin("#7b5ce0")
IW = mat("iw", (0.9, 0.9, 0.9), rough=0.5)
B = SRC[SRC.index("# ================= body"):SRC.index("# antenna-style")]
B = B.replace("W, H, T, R = 200, 124, 22, 9", "W, H, T, R = 208, 74, 30, 8.5")
exec(B)
# ---- grille (PULSE code, JET size) with L/R sweeps ----
G = SRC[SRC.index("# ================= grille display"):SRC.index("# LED field behind holes")]
G = G.replace("GX, GY, GW, GH = -6, 35, 176, 38", "GX, GY, GW, GH = -44, -19, 87.8, 7.98").replace("P, HR, HS = 3.0, 1.05, 16", "P, HR, HS = 2.66, 0.95, 16")
exec(G)
LED_RO = mat("ledro", (0.3, 0.0, 0.0), emit=(1, 0.0, 0.0), es=4)
LED_RD = mat("ledrd", (0.1, 0.0, 0.0), emit=(1, 0.0, 0.0), es=0.8)
for c, m in ((21, LED_RD), (22, LED_RO), (23, LED_RD)):
    prism("led", rrect(1.5, 1.5, 0.25, 2), T - 2.2, T - 1.7, [m], GX - gw / 2 + P * (c + 0.5), GY, smooth=False)
for lbl, x in (("L", -86), ("C", -44), ("R", -2)): text(lbl, x, -26.5, TOPZ + 0.01, 1.6, INK)
# ---- printed pods ----
PODS = []
POD = mat("pod", (0.70, 0.70, 0.69), rough=0.5)
for x0, x1 in ((-94, 6), (10, 50), (54, 98)):
    PODS.append(prism("pod", rrect(x1 - x0, 52, 9, 16), TOPZ - 0.1, TOPZ + 0.004, [POD], (x0 + x1) / 2, -6.5, smooth=False))
text("SWAY", -88, 25, TOPZ + 0.01, 5, INK, "Doto.ttf", "LEFT")
text("AUTO-PAN  /  TREMOLO  /  SY-1", -60, 24.4, TOPZ + 0.01, 1.7, INK, al="LEFT")
# ---- square keys with lit dot icons ----
DOTW = mat("dotw", (1, 1, 1), emit=(1, 0.98, 0.95), es=3)
def icon_pts(icon):
    p = []
    for k in range(7):
        u = k / 6; xx = -3.4 + u * 6.8
        if icon == "sin": p.append((xx, math.sin(u * 2 * math.pi) * 2, 0.36))
        elif icon == "tri": p.append((xx, (4 * u - 1 if u < 0.5 else 3 - 4 * u) * 2, 0.36))
        elif icon == "sq": p.append((xx, 2 if u < 0.5 else -2, 0.36))
        elif icon == "pan": p.append((xx, 0, 0.6 if k in (0, 6) else 0.36))
        elif icon == "trem": p += [(xx, -1.5 + j * 1.5, 0.36) for j in range(1 + (k % 2) * 2)]
    return p
def skey(x, y, lbl, on, icon):
    cutter(rrect(11.8, 9.8, 2.1), x, y)
    prism("key", rrect(11, 9, 1.8), T - 2.0, T + 2.0, [SIL_R if on else SIL], x, y, chamfer=1.0, cseg=5)
    for px, py, pr in icon_pts(icon): prism("kdot", circ(pr, 14), T + 1.98, T + 2.06, [DOTW], x + px, y + py)
    text(lbl, x, y - 8.5, TOPZ + 0.01, 1.5, INK)
for i, (ic, lbl) in enumerate((("sin", "SINE"), ("tri", "TRI"), ("sq", "SQUARE"))): skey(-46 + i * 15, 7, lbl, i == 0, ic)
text("SHAPE", -31, 14.5, TOPZ + 0.01, 1.5, INK)
for i, (lbl, ic) in enumerate((("PAN", "pan"), ("TREM", "trem"))): skey(22.5 + i * 15, -17, lbl, i == 0, ic)
# ---- knobs: DEPTH, RATE, SYNC (violet metal, 6 detents) ----
exec(open(os.path.join(HERE, "hwkit.py")).read().split("def key(")[0].split("def knob(")[1].join(["def knob(", ""]))
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, TOPZ + 0.01, 1.9, INK); o.rotation_euler.z = -tt
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
LGT, BLK = (0.86, 0.86, 0.84), (0.025, 0.025, 0.028)
for kx, ky, col, ind, lbl, ang, nums in ((-78, 5, BLK, IW, "DEPTH", 81, N("0", "", "100")), (30, 7, LGT, INK, "RATE", -108, N("0.05", "", "20"))):
    knob(kx, ky, col, ind, lbl, ang); numbers(kx, ky, nums)
    TEXTS[-1 - sum(1 for s in nums if s)].location.y -= 3.8 * U
SX, SY = 70, 6
knob(SX, SY, ACC, IW, "SYNC", 25, metal=True, ticks=[-125 + k * 50 for k in range(6)])
TEXTS[-1].location.y -= 2.5 * U
for k, lbl in enumerate(("FREE", "1/1", "1/2", "1/4", "1/8", "1/16")):
    tt = math.radians(-125 + k * 50)
    o = text(lbl, SX + math.sin(tt) * 12.2, SY + math.cos(tt) * 12.2, TOPZ + 0.01, 1.5, INK)
cutter(rrect(16.6, 7.6, 1.2), 68, -19.5)
prism("dispwell", rrect(16.6, 7.6, 1.2), T - 2.5, T - 0.6, [GASKET], 68, -19.5)
prism("disp", rrect(16, 7, 1.0), T - 0.8, T - 0.15, [DISP], 68, -19.5, chamfer=0.2, cseg=2)
text("1/4", 68, -19.5, T - 0.14, 3.4, SEG_ON, "Doto.ttf")
# ---- BYPASS: frosted violet round, white dot sine backlit ----
VFR = micro(mat("vfrost", (0.80, 0.72, 1.0), rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
BASE = mat("vbase", (0.85, 0.80, 0.95), rough=0.6, emit=(0.85, 0.78, 1.0), es=0.8)
WH = mat("whon", (1, 1, 1), emit=(1, 0.98, 0.95), es=5)
BX, BY = 89, -18
cutter(circ(6.65, 128), BX, BY)
prism("btnbase", circ(6.6, 128), T - 2.9, T - 2.7, [BASE], BX, BY)
for px, py, pr in icon_pts("sin"): prism("icon", circ(pr, 16), T + 1.15, T + 1.45, [WH], BX + px, BY + py)
prism("obtn", circ(6.5, 128), T - 2.0, T + 1.6, [VFR], BX, BY, chamfer=0.9, cseg=4)
text("BYPASS", BX, BY + 9.5, TOPZ + 0.01, 1.6, INK)
gb = glass.modifiers.new("cuts", "BOOLEAN"); gb.operand_type = "COLLECTION"; gb.collection = CUT; gb.solver = "EXACT"
glass.modifiers.move(len(glass.modifiers) - 1, 0)
for pd in PODS:
    pm = pd.modifiers.new("cuts", "BOOLEAN"); pm.operand_type = "COLLECTION"; pm.collection = CUT; pm.solver = "EXACT"
gs = gasket.modifiers.new("cuts", "BOOLEAN"); gs.operand_type = "COLLECTION"; gs.collection = CUT; gs.solver = "EXACT"
REST = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "sway3_")
REST = REST.replace("cam.data.lens = 120; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1120", "cam.data.lens = 140; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 900")
BTN_MATS = []
exec(REST)
