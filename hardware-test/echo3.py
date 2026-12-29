# ECHO v4 — same body and components as PULSE (frame + glass, knob, 11.5 mm key, smoked window).
# Only layout, body finish and family colour change. python echo3.py -- alu front|hero SAMPLES PCT
import os, sys, math
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "echo3.py")))
sys.path.insert(0, HERE)
from colors import FAMILIES
SRC = open(os.path.join(HERE, "pulse3.py")).read()
exec(SRC[:SRC.index("# ================= grille display")])     # args, materials, helpers, body

exec(open(os.path.join(HERE, "hwkit.py")).read())
ACC = lin(FAMILIES["delay"][1])

# ---- repeats window: echo taps decaying along the time line ----
window(-6, 38, 176, 20)
text("REPEATS", -92, 51.5, TOPZ + 0.01, 2.2, INK, al="LEFT")
text("1/8  ·  350 MS  ·  FB 40 %", 82, 51.5, TOPZ + 0.01, 2.2, INK, al="RIGHT")
for i in range(40):
    lx = -88 + i * 4.2
    amp = 0.6 ** (i // 5) if i % 5 == 0 else 0
    m = mat("tap%d" % i, (0.05, 0, 0), emit=(1, 0.07, 0.03), es=12 * max(amp, 0.15)) if amp else LED_OFF
    n = max(1, round((2 + 13 * amp) / 2)) if amp else 1          # a column of square dots, not a bar
    for k in range(n):
        prism("tap", rrect(1.3, 1.3, 0.12, 1), T - 0.14, T - 0.12, [m], lx, 38 + (k - (n - 1) / 2) * 2.0, smooth=False)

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
BTN_MATS = [frost("pp", (0.45, 0.6, 1.0)), frost("free", (0.62, 0.63, 0.66))]   # lit in layer_lit
key(84, -21, BTN_MATS[0], "PING-PONG", "P-P", IW)
key(84, -42, BTN_MATS[1], "FREE", "~", IW)

HIDE = ("ind", "tap", "t_350", "t_1/8  ", "kled")   # drawn by the plugin
SRC = SRC.replace("(1, 0.03, 0.02, 1) if k == 0", "(0.2, 0.4, 1, 1) if k == 0")
finish("echo3")
