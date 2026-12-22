# GATE — noise gate (dynamics, orange), proposal 1 "module stack" from wall_plan.py (mm, same coords):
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


T = 30; TOPZ = T            # deep strip body (mm)
GALU = micro(mat("galu", (0.80, 0.80, 0.80), metal=1, rough=0.3), 3000, 0.02, 0.01)   # smooth alu: no blotchy grain on a big face
prism("body", rrect(72, 190, 5, 16), 0, T, [WHITE, POLISH], 0, 0, chamfer=0.7, cseg=3)
# coloured I/O tabs poking out of the top edge
for x, w_, m, s in ((-17, 14, plast("tabin", ACC, 0.45), "IN"), (0, 14, plast("tabout", (0.05, 0.05, 0.055), 0.45), "OUT"), (19, 10, plast("tabsc", (0.05, 0.05, 0.055), 0.45), "SC")):
    prism("tab", rrect(w_, 12, 1.2), T - 14, T - 5, [m], x, 96, chamfer=0.4, cseg=2)
    text(s, x, 99.2, T - 4.99, 1.7, INK if s == "IN" else IW)
# name plate
NP = plast("plate", (0.86, 0.86, 0.84), 0.5)
prism("plate", rrect(62, 31, 2.4), T, T + 1.2, [NP, POLISH], 0, 73.5, chamfer=0.3, cseg=2)
def screw(sx, sy, z):
    prism("screw", circ(1.7, 32), z, z + 0.3, [CHROME], sx, sy, chamfer=0.15, cseg=2)
    for rot in (0, 90):
        c = prism("cross", [(-0.95, -0.17), (0.95, -0.17), (0.95, 0.17), (-0.95, 0.17)], z + 0.25, z + 0.32, [GASKET], sx, sy, smooth=False); c.rotation_euler.z = math.radians(rot)
for sx, sy in ((-28, 86), (28, 86), (-28, 61), (28, 61)): screw(sx, sy, T + 1.2)
for sx, sy in ((-32, -91), (32, -91)): screw(sx, sy, T)
text("GATE", -25, 78, T + 1.21, 8.5, INK, "Doto.ttf", "LEFT")
text("NOISE GATE  /  GT-1", -25, 69.5, T + 1.21, 1.9, INK, al="LEFT")
text("1 CH  -80 .. 0 DB", -25, 64.5, T + 1.21, 1.7, INK, al="LEFT")
# readout
prism("dispwell", rrect(26.2, 11.2, 1.4), T - 0.5, T + 0.05, [GASKET], 18.5, 47)
prism("disp", rrect(25, 10, 1.2), T - 0.4, T + 0.12, [DISP], 18.5, 47, chamfer=0.2, cseg=2)
text("-40", 18.5, 47, T + 0.13, 4.6, SEG_ON, "Doto.ttf")
# tall dot meter (JUCE animates level; bg = level 74 %, threshold 50 %)
MY0, MY1 = -84, 34
prism("meter", rrect(15, MY1 - MY0 + 6, 2), T - 0.5, T + 0.1, [DISP], 23.5, (MY0 + MY1) / 2, chamfer=0.2, cseg=2)
THR, LVL = MY0 + (MY1 - MY0) * 0.5, MY0 + (MY1 - MY0) * 0.74
LED_GR = mat("ledgr", (0.05, 0.045, 0.04), emit=(1, 0.93, 0.85), es=0.25)
n = 22
for r in range(n):
    y = MY0 + r * (MY1 - MY0) / (n - 1)
    for c in range(2):
        on = y <= LVL
        prism("seg", rrect(2.6, 2.6, 0.3), T + 0.1, T + 0.3, [(LED_WH if y > THR else LED_GR) if on else LED_DIM], 20.5 + c * 6, y, smooth=False)
for k in range(4): prism("thr", rrect(1.6, 0.7, 0.1), T + 0.1, T + 0.32, [LED_RD], 16.8 + k * 4, THR, smooth=False)
text("0", 33.4, MY1, T + 0.01, 1.6, INK, al="LEFT"); text("-80", 33.4, MY0, T + 0.01, 1.6, INK, al="LEFT")
text("THRESHOLD", 18.5, MY0 - 6.5, T + 0.01, 1.9, INK)
# THRESHOLD fader: dark slot + yellow anodized metal cap riding on it
prism("slot", rrect(2.4, MY1 - MY0, 1.2), T - 0.6, T + 0.02, [GASKET], 9, (MY0 + MY1) / 2)
cap = prism("fcap", rrect(12, 9, 1.6), T + 0.6, T + 7, [FIN, POLISH], 9, THR, chamfer=0.9, cseg=3)
for k in (-1.8, 0, 1.8): prism("groove", rrect(8, 0.45, 0.2), T + 6.95, T + 7.05, [GASKET], 9, THR + k, smooth=False)
# big round OPEN button: frosted translucent plastic (shared rule: every plugin has one) with a backlit icon:
# two gate posts with the signal dots passing between them
prism("orecess", circ(8.8, 128), T - 0.6, T + 0.05, [GASKET], -19, -62)
prism("btnbase", circ(7.4, 128), T - 0.5, T - 0.3, [mat("obase", (0.02, 0.02, 0.022), rough=0.6)], -19, -62)
ICON = mat("oicon", (1, 1, 1), emit=(1, 0.95, 0.88), es=8)
for dx in (-2.6, 2.6): prism("btnsym", rrect(0.9, 6.4, 0.3), T - 0.3, T + 0.1, [ICON], -19 + dx, -62)
for dx in (-4.2, -1.2, 1.2, 4.2): prism("btnsym", circ(0.55, 24), T - 0.3, T + 0.1, [ICON], -19 + dx, -62)
FR = micro(mat("ofrost", (1.0, 0.9, 0.62), rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
prism("obtn", circ(7.6, 128), T - 0.5, T + 2.6, [FR], -19, -62, chamfer=0.9, cseg=4)
# status lamps: frosted clear plastic caps over LEDs
FROST = micro(mat("sfrost", (0.9, 0.9, 0.9), rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
for k, (s, m) in enumerate((("SHUT", LED_RD), ("REL", LED_DIM), ("OPEN", LED_WH))):
    x = -27 + k * 8
    prism("sled", circ(1.3, 32), T - 0.3, T + 0.05, [m], x, -77, smooth=False)
    prism("scap", circ(1.9, 48), T, T + 1.3, [FROST], x, -77, chamfer=0.5, cseg=3)
    text(s, x, -81.4, T + 0.01, 1.5, INK)
exec(open(os.path.join(HERE, "hwkit.py")).read().split("def key(")[0].split("def knob(")[1].join(["def knob(", ""]))   # knob part only
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, T + 0.01, 1.9, INK); o.rotation_euler.z = -tt
for kx, ky, col, ind, lbl, ang, nums in ((-19, 36, (0.86, 0.86, 0.84), INK, "RATIO", -40, ["1", "", "", "", "", "10", "", "", "", "", "50"]),
                                         (-19, 4, (0.16, 0.16, 0.17), IW, "ATTACK", -80, ["0.1", "", "", "", "", "5", "", "", "", "", "50"]),
                                         (-19, -28, (0.025, 0.025, 0.028), IW, "RELEASE", -27, ["5", "", "", "", "", "150", "", "", "", "", "1K"])):
    knob(kx, ky, col, ind, lbl, ang); numbers(kx, ky, nums)
    TEXTS[-1 - sum(1 for s in nums if s)].location.y -= 3.8 * U

for fx, fy in ((-28, 85), (28, 85), (-28, -85), (28, -85)):
    prism("foot", circ(4, 48), -0.9, 0.2, [RUB], fx, fy, chamfer=0.4, cseg=2)

# ---- studio from pulse3 (portrait frame for the front shot) ----
REST = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "gate3_")
REST = REST.replace("cam.data.lens = 120; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1120",
                    "cam.data.lens = 132; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1300, 1700")
BTN_MATS = []
exec(REST)
