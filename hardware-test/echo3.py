# ECHO v4 — same body and components as PULSE (frame + glass, knob, 11.5 mm key, smoked window).
# Only layout, body finish and family colour change. python echo3.py -- alu front|hero SAMPLES PCT
import os, sys, math
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "echo3.py")))
sys.path.insert(0, HERE)
from colors import FAMILIES
SRC = open(os.path.join(HERE, "pulse3.py")).read()
exec(SRC[:SRC.index("# ================= grille display")])     # args, materials, helpers, body

def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)
ACC = lin(FAMILIES["delay"][1])
IW = mat("iw", (0.9, 0.9, 0.9), rough=0.5)

# ---- shared components (identical geometry to PULSE) ----
def knob(kx, ky, col, ind, lbl, ang):
    cutter(circ(6.3, 64), kx, ky)
    prism("seat", circ(6.25, 64), T - 2, T + 0.15, [CHROME], kx, ky, chamfer=0.15)
    am = micro(mat("kn_" + lbl, col, rough=0.42, coat=0.15, coat_r=0.3), 900, 0.1, 0.04)
    prism("skirt", knurl_pts(5.6, 0.22, 120), T + 0.15, T + 6.5, [am], kx, ky)
    prism("cap", circ(5.25, 96), T + 6.5, T + 8.2, [am], kx, ky, chamfer=0.5, cseg=3)
    i = prism("ind", [(-0.3, 1.4), (0.3, 1.4), (0.3, 4.3), (-0.3, 4.3)], T + 8.2, T + 8.23, [ind], kx, ky, smooth=False)
    i.rotation_euler.z = -math.radians(ang)
    for n in range(11):
        tt = math.radians(-135 + 27 * n); L = 1.3 if n in (0, 5, 10) else 0.7; rr = 7.4
        tk = prism("tick", [(-0.13, rr), (0.13, rr), (0.13, rr + L), (-0.13, rr + L)], TOPZ, TOPZ + 0.01, [INK], kx, ky, smooth=False)
        tk.rotation_euler.z = -tt
    text(lbl, kx, ky - 11.2, TOPZ + 0.01, 2.2, INK)

def key(x, y, m, lbl, legend=None, legend_m=None, led=None):
    cutter(rrect(12.2, 12.2, 2.2), x, y)
    prism("btn", rrect(11.5, 11.5, 1.9), T - 2, T + 1.6, [m], x, y, chamfer=0.8, cseg=3)
    prism("btnbase", rrect(11.3, 11.3, 1.8), T - 2.3, T - 2.1, [mat("diff", (0.9, 0.9, 0.9), rough=0.7)], x, y)
    if legend: text(legend, x, y, T + 1.62, 2.4, legend_m).name = "btnleg"   # moves with the key in layer_pressed
    if led is not None:
        prism("kled", circ(0.75, 24), TOPZ, TOPZ + 0.03, [LED_R if led else LED_OFF], x + 4.6, y + 7.6, smooth=False)
    if lbl: text(lbl, x, y - 8.7, TOPZ + 0.01, 2.2, INK)

def window(cx, cy, w, h):
    cutter(rrect(w + 0.6, h + 0.6, 1.4), cx, cy)
    prism("dispwell", rrect(w + 0.6, h + 0.6, 1.4), T - 2.5, T - 0.6, [GASKET], cx, cy)
    prism("disp", rrect(w, h, 1.2), T - 0.8, T - 0.15, [DISP], cx, cy, chamfer=0.2, cseg=2)

# ---- repeats window: echo taps decaying along the time line ----
window(-6, 38, 176, 20)
text("REPEATS", -92, 51.5, TOPZ + 0.01, 2.2, INK, al="LEFT")
text("1/8  ·  350 MS  ·  FB 40 %", 82, 51.5, TOPZ + 0.01, 2.2, INK, al="RIGHT")
for i in range(40):
    lx = -88 + i * 4.2
    amp = 0.6 ** (i // 5) if i % 5 == 0 else 0
    m = mat("tap%d" % i, (0.05, 0, 0), emit=(1, 0.07, 0.03), es=40 * max(amp, 0.05)) if amp else LED_OFF
    prism("tap", rrect(1.4, 2 + 13 * amp if amp else 1.4, 0.3, 3), T - 0.14, T - 0.12, [m], lx, 38, smooth=False)

# ---- identity + time display ----
text("ECHO", -92, 14, TOPZ + 0.01, 10, INK, "Doto.ttf", "LEFT")
text("TAPE-STYLE DELAY  /  STEREO  /  EC-1", -92, 5.5, TOPZ + 0.01, 2.4, INK, al="LEFT")
prism("famline", rrect(30, 0.9, 0.3), TOPZ, TOPZ + 0.02, [plast("acc", ACC)], -77, 0.5)
window(50, 12, 40, 12)
text("350", 50, 12, T - 0.14, 7.2, SEG_ON, "Doto.ttf")
text("MS", 73, 12, TOPZ + 0.01, 2.4, INK, al="LEFT")

# ---- knobs: same part as PULSE, family colour on the two main ones ----
GREY = (0.25, 0.25, 0.27)
for j, (lbl, col, ind, ang) in enumerate((("TIME", ACC, IW, 10), ("FEEDBACK", ACC, IW, 40),
                                          ("LOW CUT", (0.33, 0.33, 0.35), IW, -110), ("HIGH CUT", (0.025, 0.025, 0.028), IW, 90),
                                          ("MIX", (0.86, 0.86, 0.84), INK, -60))):
    knob(-80 + j * 17.5, -30, col, ind, lbl, ang)

# ---- keys: same part as PULSE ----
LIGHT = plast("keyl", (0.86, 0.86, 0.84), 0.45)
LEG = mat("lk", (0.02, 0.02, 0.02), rough=0.7)
for i, d in enumerate(["1/2", "1/4", "1/8", "1/8D", "1/8T", "1/16"]):
    on = d == "1/8"
    key(28 + (i % 3) * 15, -21 - (i // 3) * 21, LIGHT, "", d, LEG, on)
text("DIVISION", 43, -52.5, TOPZ + 0.01, 2.2, INK)
def frost(name, tint): return micro(mat(name, tint, rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
BTN_MATS = [frost("pp", (0.45, 0.6, 1.0)), frost("free", (0.62, 0.63, 0.66))]   # lit in layer_lit
key(84, -21, BTN_MATS[0], "PING-PONG", "P-P", IW)
key(84, -42, BTN_MATS[1], "FREE", "~", IW)

# ---- rest of PULSE: glass booleans, side I/O, feet, sanity, studio, render ----
REST = SRC[SRC.index("# ================= glass booleans"):]
REST = REST.replace('print("GRILLE"', '#print("GRILLE"').replace("pulse3_", "echo3_")
# layers: everything that changes is drawn by the plugin (taps, readouts, key LEDs, indicators)
REST = REST.replace('("ind", "t_120.0", "t_VOICE")', '("ind", "tap", "t_350", "t_1/8  ", "kled")')
REST = REST.replace("(1, 0.12, 0.08, 1) if k == 0", "(0.2, 0.4, 1, 1) if k == 0")
exec(REST)
