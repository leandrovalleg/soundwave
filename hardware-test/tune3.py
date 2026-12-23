# TUNE — pitch correction, coords from tune_plan.py shifted y+1 (mm). PULSE language in red anodized aluminium:
# tray + top plate in red alu, printed darker pods (VOICE | SCALE | MIX + BYPASS / SPEED | AMOUNT / KEY piano),
# round dot-matrix cents meter in a polished alu bezel under a clear acrylic cover, three-octave piano with
# translucent naturals lit from below (scale white, root red) and graphite sharps. python tune3.py -- alu front|hero SAMPLES PCT
import os, sys, math
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "tune3.py")))
sys.path.insert(0, HERE)
SRC = open(os.path.join(HERE, "pulse3.py")).read()
exec(SRC[:SRC.index("# ================= body")])
FRAME = micro(mat("frame", (0.46, 0.012, 0.02), metal=1, rough=0.56), 4000, 0.05, 0.03)       # matte bead-blasted red alu (phone-frame finish)
GLASS = micro(mat("glass", (0.46, 0.010, 0.017), metal=1, rough=0.52), 5000, 0.04, 0.03)        # fine matte red alu top plate
INK = mat("ink", (0.92, 0.9, 0.88), rough=0.5)
IW = mat("iw", (0.9, 0.9, 0.9), rough=0.5)
B = SRC[SRC.index("# ================= body"):SRC.index("# antenna-style")]
B = B.replace("W, H, T, R = 200, 124, 22, 9", "W, H, T, R = 208, 118, 30, 8.5")
exec(B)
PODS = []
POD = micro(mat("pod", (0.30, 0.006, 0.01), metal=1, rough=0.58), 5000, 0.04, 0.03)
def pod(x0, y0, x1, y1):
    PODS.append(prism("pod", rrect(x1 - x0, y1 - y0, 9, 16), TOPZ - 0.1, TOPZ + 0.004, [POD], (x0 + x1) / 2, (y0 + y1) / 2, smooth=False))
LED_RO = mat("ledro", (0.3, 0.0, 0.0), emit=(1, 0.0, 0.0), es=4)
WH = mat("whon", (1, 1, 1), emit=(1, 0.98, 0.95), es=5)
# ---- header ----
text("TUNE", -92, 47, TOPZ + 0.01, 6, INK, "Doto.ttf", "LEFT")
text("PITCH CORRECTION  /  TN-1", -92, 41.5, TOPZ + 0.01, 1.7, INK, al="LEFT")
cutter(rrect(38.6, 10.6, 1.4), -73, 29)
prism("dispwell", rrect(38.6, 10.6, 1.4), T - 2.5, T - 0.6, [GASKET], -73, 29)
prism("disp", rrect(38, 10, 1.2), T - 0.8, T - 0.15, [DISP], -73, 29, chamfer=0.2, cseg=2)
text("C MAJOR", -73, 29, T - 0.14, 3.2, SEG_ON, "Doto.ttf")
# ---- square silicone keys ----
SILW = micro(mat("silw", (0.82, 0.82, 0.80), rough=0.6, sheen=0.4), 700, 0.2, 0.05)
def skey(x, y, lbl, m):
    cutter(rrect(9.9, 9.9, 2.0), x, y)
    prism("key", rrect(9.2, 9.2, 1.8), T - 2.0, T + 2.0, [m], x, y, chamfer=1.0, cseg=5)
    text(lbl, x, y - 7.6, TOPZ + 0.01, 1.5, INK)
pod(-44, 23, -4, 53)
for i, v in enumerate(("LOW", "MID", "HIGH")): skey(-36 + i * 12, 41, v, SILW if v == "MID" else SIL)
text("VOICE", -24, 26.5, TOPZ + 0.01, 1.8, INK)
# ---- knobs ----
exec(open(os.path.join(HERE, "hwkit.py")).read().split("def key(")[0].split("def knob(")[1].join(["def knob(", ""]))
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, TOPZ + 0.01, 1.9, INK); o.rotation_euler.z = -tt
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
LGT, BLK, SILV = (0.86, 0.86, 0.84), (0.025, 0.025, 0.028), (0.80, 0.80, 0.80)
pod(0, 23, 44, 53)
SX, SY = 22, 39
knob(SX, SY, BLK, IW, "", -100, ticks=[-140 + k * 40 for k in range(8)])
for k, lbl in enumerate(("CHROM", "MAJOR", "MINOR", "H.MIN", "PENT+", "PENT-", "BLUES", "DORIAN")):
    tt = math.radians(-140 + k * 40)
    text(lbl, SX + math.sin(tt) * 12.5, SY + math.cos(tt) * 12.5, TOPZ + 0.01, 1.3, INK)
text("SCALE", SX, 25.5, TOPZ + 0.01, 1.8, INK)
pod(48, 23, 90, 53)
knob(60, 41, BLK, IW, "", 135); numbers(60, 41, N("0", "", "100"))
text("MIX", 60, 26.5, TOPZ + 0.01, 1.8, INK)
pod(-90, -15, -32, 19)
knob(-61, 3, SILV, INK, "SPEED", -122, metal=True); numbers(-61, 3, N("0", "200", "400"))
TEXTS[-1 - 3].location.y -= 3.8 * U
pod(32, -15, 90, 19)
knob(61, 3, LGT, INK, "AMOUNT", 135); numbers(61, 3, N("0", "", "100"))
TEXTS[-1 - 2].location.y -= 3.8 * U
# ---- BYPASS: frosted clear round, red dot icon backlit ----
VFR = micro(mat("wfrost", (0.92, 0.90, 0.90), rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
BASE = mat("wbase", (0.9, 0.88, 0.88), rough=0.6, emit=(1, 0.95, 0.92), es=0.8)
RDOT = mat("rdot", (0.3, 0, 0), emit=(1, 0.02, 0.01), es=6)
BX, BY = 79, 40
cutter(circ(6.65, 128), BX, BY)
prism("btnbase", circ(6.6, 128), T - 2.9, T - 2.7, [BASE], BX, BY)
for k in range(7):
    u = k / 6; prism("icon", circ(0.36, 16), T + 1.15, T + 1.45, [RDOT], BX - 3.4 + u * 6.8, BY + (0 if u > 0.4 else (0.4 - u) * 5))
prism("obtn", circ(6.5, 128), T - 2.0, T + 1.6, [VFR], BX, BY, chamfer=0.9, cseg=4)
text("BYPASS", BX, 26.5, TOPZ + 0.01, 1.6, INK)
# ---- round dot-matrix cents meter: polished alu bezel, grille face, clear acrylic cover ----
MX, MY = 0, 0
WALU = micro(mat("walu", (0.82, 0.82, 0.81), metal=1, rough=0.22), 1600, 0.08, 0.04)
CLEAR = mat("acryl", (0.95, 0.95, 0.95), rough=0.03, trans=1.0, ior=1.49)
cutter(circ(19.75, 160), MX, MY)
prism("bezel", circ(19.6, 160), T - 3, T + 1.4, [WALU, POLISH], MX, MY, chamfer=0.6, cseg=3)
prism("face", circ(18.0, 160), T + 1.0, T + 1.45, [GRILLE], MX, MY)
FONT = [" ### ", "#   #", "#    ", "#    ", "#    ", "#   #", " ### "]
for c in range(-8, 9):
    for r_ in range(-8, 9):
        x, y = c * 1.85, r_ * 1.85
        if math.hypot(x, y) > 11.6: continue
        gc, gr_ = c + 2, 3 - r_
        on = 0 <= gc < 5 and 0 <= gr_ < 7 and FONT[gr_][gc] == "#"
        prism("mdot", circ(0.62, 16), T + 1.45, T + 1.5, [WH if on else LED_OFF], MX + x, MY + y + 0.6, smooth=False)
for i in range(41):
    c_ = -100 + i * 5; th = math.radians(-135 + 270 * i / 40)
    m = LED_RO if 0 <= c_ <= 15 else (WH if c_ == 0 else LED_OFF)
    prism("cdot", circ(0.72, 16), T + 1.45, T + 1.5, [m], MX + math.sin(th) * 14.6, MY + math.cos(th) * 14.6, smooth=False)
text("CENTS", MX, MY - 14.6, T + 1.5, 1.3, mat("cink", (0.4, 0.4, 0.42), rough=0.6))
prism("cover", circ(18.0, 160), T + 1.5, T + 3.0, [CLEAR], MX, MY, chamfer=1.2, cseg=5)
for c_ in (-100, -50, 0, 50, 100):
    th = math.radians(-135 + 270 * (c_ + 100) / 200)
    text(("+" if c_ > 0 else "") + str(c_), MX + math.sin(th) * 22.4, MY + math.cos(th) * 22.4, TOPZ + 0.01, 1.5, INK)
# ---- three-octave piano, hyper-real: glossy translucent naturals with rounded fronts lit softly from below,
# glossy black sharps with bevelled tops, keys running under a matte red alu back rail ----
pod(-90, -56, 90, -19)                      # 22 naturals (C..C) leave the same 6.4 mm margin on all four sides
KW, KH, KX0, KY0 = 7.6, 23.1, -83.6, -49.6
NK = 22
cutter(rrect(NK * KW + 0.8, KH + 0.8, 1.2), 0, KY0 + KH / 2)
FKEY = micro(mat("fkey", (0.93, 0.92, 0.90), rough=0.12, coat=1.0, coat_r=0.04, trans=0.55, ior=1.49), 900, 0.05, 0.02)
FKEYD = micro(mat("fkeyd", (0.30, 0.295, 0.29), rough=0.14, coat=1.0, coat_r=0.05, trans=0.25, ior=1.49), 900, 0.05, 0.02)   # pressed = just darker
LITW = mat("litw", (0.9, 0.9, 0.9), emit=(1, 0.96, 0.92), es=0.9)
EBONY = micro(mat("ebony", (0.012, 0.012, 0.014), rough=0.18, coat=1.0, coat_r=0.03), 900, 0.05, 0.02)
prism("keybed", rrect(NK * KW + 0.6, KH + 0.6, 1.0), T - 3.0, T - 2.8, [GASKET], 0, KY0 + KH / 2)
NAT = "C D E F G A B".split()
for k in range(NK):
    x = KX0 + (k + 0.5) * KW
    down = NAT[k % 7] == "C" and k < 21          # the selected KEY (C) sits pressed: darker and 0.8 mm lower
    if not down: prism("klit", rrect(KW - 1.6, KH - 3, 0.8), T - 2.75, T - 2.6, [LITW], x, KY0 + KH / 2 - 1)
    prism("nkey", rrect(KW - 0.7, KH, 0.6), T - 2.4, T + 1.2 - (0.8 if down else 0), [FKEYD if down else FKEY], x, KY0 + KH / 2, chamfer=0.9, cseg=6)
for o_ in range(3):
    for i in (0, 1, 3, 4, 5):
        x = KX0 + (o_ * 7 + i + 1) * KW
        prism("skey", rrect(4.4, 14.5, 0.5), T - 1.0, T + 3.6, [EBONY], x, KY0 + KH - 7.25 - 1.2, chamfer=1.1, cseg=6)
prism("rail", rrect(NK * KW + 3.0, 4.2, 1.2, 12), T - 0.5, T + 4.6, [FRAME], 0, KY0 + KH - 1.0, chamfer=0.7, cseg=4)
# ---- cut glass / pods / gasket through every opening ----
gb = glass.modifiers.new("cuts", "BOOLEAN"); gb.operand_type = "COLLECTION"; gb.collection = CUT; gb.solver = "EXACT"
glass.modifiers.move(len(glass.modifiers) - 1, 0)
for pd in PODS:
    pm = pd.modifiers.new("cuts", "BOOLEAN"); pm.operand_type = "COLLECTION"; pm.collection = CUT; pm.solver = "EXACT"
gs = gasket.modifiers.new("cuts", "BOOLEAN"); gs.operand_type = "COLLECTION"; gs.collection = CUT; gs.solver = "EXACT"
REST = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "tune3_")
REST = REST.replace("cam.data.lens = 120; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1120", "cam.data.lens = 118; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1060")
BTN_MATS = []
exec(REST)
