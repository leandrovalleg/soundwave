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
ACC = lin("#f2c22e")                       # WALL and GATE: yellow (user choice), SQUEEZE stays family orange
IW = mat("iw", (0.9, 0.9, 0.9), rough=0.5)
WHITE = plast("whitebody", (0.80, 0.80, 0.78), 0.55)
GRAPH = anod("graphite", (0.055, 0.056, 0.06), 0.45)
FIN = anod("fin", ACC, 0.42)
LED_DIM = mat("leddim", (0.02, 0.02, 0.022), rough=0.7)
LED_WH = mat("ledwh", (0.3, 0.3, 0.3), emit=(1, 0.93, 0.85), es=6)
LED_RD = mat("ledrd", (0.05, 0, 0), emit=(1, 0.0, 0.0), es=1.6)   # low strength keeps it red (AgX bleaches strong emission)
SEG_ON = mat("segon2", (0, 0, 0), emit=(1, 0.0, 0.0), es=2.5)


DT, MT = 16, 20             # disc height, control module height
T = MT; TOPZ = MT
DX, DY, DR = 0, 24, 52
# ---- white disc with a round recessed dot window ----
disc = prism("disc", circ(DR, 192), 0, DT, [WHITE, POLISH], DX, DY, chamfer=0.6, cseg=2)
WIN = bpy.data.collections.new("win"); scn.collection.children.link(WIN)
wc = prism("wincut", circ(38.6, 192), 12.5, DT + 2, [], DX, DY, smooth=False)
bpy.context.collection.objects.unlink(wc); WIN.objects.link(wc); wc.hide_render = True; wc.hide_viewport = True
wb = disc.modifiers.new("win", "BOOLEAN"); wb.operand_type = "COLLECTION"; wb.collection = WIN; wb.solver = "EXACT"
disc.modifiers.move(len(disc.modifiers) - 1, 0)
prism("winfloor", circ(38.6, 192), 12.4, 12.6, [DISP], DX, DY, smooth=False)
for k in range(4):
    th = math.radians(45 + 90 * k); sx, sy = DX + math.sin(th) * 45.5, DY + math.cos(th) * 45.5
    prism("screw", circ(1.7, 32), DT, DT + 0.3, [CHROME], sx, sy, chamfer=0.15, cseg=2)
    for rot in (0, 90):
        c = prism("cross", [(-0.95, -0.17), (0.95, -0.17), (0.95, 0.17), (-0.95, 0.17)], DT + 0.25, DT + 0.32, [GASKET], sx, sy, smooth=False); c.rotation_euler.z = math.radians(rot)
# iris rings: lit from the centre outwards with the open amount (JUCE animates; bg shows 2 of 4 open)
OPEN = 0.62
rings = [(32, 44), (26.5, 36), (21, 28), (15.5, 20)]
for j, (rad, n) in enumerate(rings):
    on = j >= len(rings) - round(OPEN * len(rings))
    for i in range(n):
        th = 2 * math.pi * i / n + j * 0.08
        o = prism("tap", rrect(1.3, 1.3, 0.2), 12.6, 12.85, [LED_WH if on else LED_DIM], DX + math.sin(th) * rad, DY + math.cos(th) * rad, smooth=False)
        o.rotation_euler.z = -th
# yellow anodized OPEN dome on a chrome bezel in the centre
prism("dbezel", circ(9.5, 128), 12.6, 15.2, [CHROME], DX, DY, chamfer=0.5, cseg=3)
bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=8.2 * U, location=(DX * U, DY * U, 14.6 * U))
dm = bpy.context.object; dm.name = "dome"; dm.scale.z = 0.42; dm.data.materials.append(mat("domey", ACC, rough=0.25, coat=1, coat_r=0.05, emit=ACC, es=0.8))   # lit indicator; bpy.ops.object.shade_smooth()
text("OPEN", DX, DY, 18.08, 2.2, mat("domeink", (0.18, 0.13, 0.0), rough=0.5), "Doto.ttf")

# ---- control module in front of the disc ----
prism("module", rrect(104, 62, 6, 16), 0, MT, [WHITE, POLISH], 0, -55, chamfer=0.6, cseg=2)
for sx, sy in ((-48, -28), (48, -28), (-48, -82), (48, -82)):
    prism("screw", circ(1.7, 32), MT, MT + 0.3, [CHROME], sx, sy, chamfer=0.15, cseg=2)
    for rot in (0, 90):
        c = prism("cross", [(-0.95, -0.17), (0.95, -0.17), (0.95, 0.17), (-0.95, 0.17)], MT + 0.25, MT + 0.32, [GASKET], sx, sy, smooth=False); c.rotation_euler.z = math.radians(rot)
text("GATE", -44, -33, MT + 0.01, 7, INK, "Doto.ttf", "LEFT")
text("NOISE GATE  /  GT-1", -44, -39.5, MT + 0.01, 1.9, INK, al="LEFT")
prism("dispwell", rrect(31.2, 9.2, 1.4), MT - 0.5, MT + 0.05, [GASKET], 29, -34)
prism("disp", rrect(30, 8, 1.2), MT - 0.4, MT + 0.12, [DISP], 29, -34, chamfer=0.2, cseg=2)
text("-40", 29, -34, MT + 0.13, 5.2, SEG_ON, "Doto.ttf")
text("THRESHOLD DB", 29, -41.6, MT + 0.01, 1.7, INK)
exec(open(os.path.join(HERE, "hwkit.py")).read().split("def key(")[0].split("def knob(")[1].join(["def knob(", ""]))   # knob part only
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, MT + 0.01, 1.9, INK); o.rotation_euler.z = -tt
for kx, ky, col, ind, lbl, ang, nums in ((-30, -64, ACC, INK, "THRESHOLD", 0, ["-80", "", "", "", "-40", "", "", "", "-10", "", "0"]),
                                         (-2, -62, (0.86, 0.86, 0.84), INK, "RATIO", -40, None),
                                         (20, -62, (0.16, 0.16, 0.17), IW, "ATTACK", -80, None),
                                         (42, -62, (0.025, 0.025, 0.028), IW, "RELEASE", -27, None)):
    knob(kx, ky, col, ind, lbl, ang)
    if nums:
        numbers(kx, ky, nums); TEXTS[-1 - sum(1 for s in nums if s)].location.y -= 3.8 * U

# feet
for fx, fy in ((-30, 60), (30, 60), (-40, -80), (40, -80)):
    prism("foot", circ(4, 48), -0.9, 0.2, [RUB], fx, fy, chamfer=0.4, cseg=2)

# ---- studio from pulse3 (portrait frame for the front shot) ----
REST = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "gate3_")
REST = REST.replace("cam.data.lens = 120; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1120",
                    "cam.data.lens = 165; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1300, 1700")
BTN_MATS = []
exec(REST)
