# SQUEEZE — compressor, dynamics family (orange). Same body and parts as PULSE / ECHO.
# python squeeze3.py -- alu front|hero|layer_* SAMPLES PCT
import os, sys, math
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "squeeze3.py")))
sys.path.insert(0, HERE)
SRC = open(os.path.join(HERE, "pulse3.py")).read()
exec(SRC[:SRC.index("# ================= grille display")])
exec(open(os.path.join(HERE, "hwkit.py")).read())
ACC = lin(FAMILIES["dynamics"][1])

# ---- meter window: IN / GR / OUT LED bars, GR falls from the right like a classic comp ----
window(-6, 38, 176, 20)
text("IN", -88, 44.5, T - 0.14, 2.2, IW, al="LEFT")
text("GR", -88, 38, T - 0.14, 2.2, IW, al="LEFT")
text("OUT", -88, 31.5, T - 0.14, 2.2, IW, al="LEFT")
levels = {44.5: 30, 38: -9, 31.5: 27}          # lit segments (negative = from the right)
for row, n in levels.items():
    for i in range(36):
        x = -76 + i * 4.4
        on = (i < n) if n > 0 else (i >= 36 + n)
        m = (mat("seg%d_%d" % (row, i), (0.05, 0, 0), emit=(1, 0.07, 0.03), es=14) if on else LED_OFF)
        prism("seg", rrect(3.0, 2.0, 0.4, 3), T - 0.14, T - 0.12, [m], x, row, smooth=False)
for k, s in enumerate(["-30", "-20", "-10", "-6", "-3", "0"]):
    text(s, -76 + [0, 9, 18, 25, 30, 35][k] * 4.4, 51.5, TOPZ + 0.01, 2.0, INK)

# ---- identity + threshold display ----
text("SQUEEZE", -92, 14, TOPZ + 0.01, 10, INK, "Doto.ttf", "LEFT")
text("COMPRESSOR  /  PARALLEL  /  SQ-1", -92, 5.5, TOPZ + 0.01, 2.4, INK, al="LEFT")
prism("famline", rrect(30, 0.9, 0.3), TOPZ, TOPZ + 0.02, [plast("acc", ACC)], -77, 0.5)
window(50, 12, 40, 12)
text("-18", 50, 12, T - 0.14, 7.2, SEG_ON, "Doto.ttf")
text("DB", 73, 12, TOPZ + 0.01, 2.4, INK, al="LEFT")

# ---- knobs ----
for j, (lbl, col, ind, ang) in enumerate((("THRESHOLD", ACC, IW, -30), ("ATTACK", (0.33, 0.33, 0.35), IW, -60),
                                          ("RELEASE", (0.025, 0.025, 0.028), IW, -20), ("MIX", (0.86, 0.86, 0.84), INK, 135))):
    knob(-80 + j * 17.5, -30, col, ind, lbl, ang)

# ---- ratio keys (one active, like the classic button row) ----
LIGHT = plast("keyl", (0.86, 0.86, 0.84), 0.45); LEG = mat("lk", (0.02, 0.02, 0.02), rough=0.7)
for i, rt in enumerate(["2:1", "4:1", "8:1", "20:1"]):
    key(22 + i * 15, -30, LIGHT, "", rt, LEG, rt == "4:1")
text("RATIO", 44.5, -38.7, TOPZ + 0.01, 2.2, INK)
BTN_MATS = []

# ---- makeup gain on the same side wheel as PULSE, in the family orange ----
side_wheel(anod("worange", ACC, 0.45), "GAIN")

HIDE = ("ind", "seg", "t_-18", "kled")
finish("squeeze3")
