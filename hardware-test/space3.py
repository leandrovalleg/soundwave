# SPACE — algorithmic reverb (space family, teal) dome design, coords from space_plan.py; was: GATE — noise gate (dynamics, orange), proposal 1 "module stack" from wall_plan.py (mm, same coords):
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
ACC = lin("#14a5b4")                       # yellow (user choice)
IW = mat("iw", (0.9, 0.9, 0.9), rough=0.5)
WHITE = plast("whitebody", (0.80, 0.80, 0.78), 0.55)
GRAPH = anod("graphite", (0.055, 0.056, 0.06), 0.45)
FIN = anod("fin", ACC, 0.42)
LED_DIM = mat("leddim", (0.02, 0.02, 0.022), rough=0.7)
LED_WH = mat("ledwh", (0.3, 0.3, 0.3), emit=(1, 0.93, 0.85), es=6)
LED_RD = mat("ledrd", (0.05, 0, 0), emit=(1, 0.0, 0.0), es=1.6)   # low strength keeps it red (AgX bleaches strong emission)
SEG_ON = mat("segon2", (0, 0, 0), emit=(1, 0.0, 0.0), es=2.5)


T = 34; TOPZ = T            # deep cube body (mm), coords from flux_plan.py
gbody = prism("body", rrect(128, 144, 6, 16), 0, T, [WHITE, POLISH], 0, -6, chamfer=0.7, cseg=3)
HOLES = bpy.data.collections.new("holes"); scn.collection.children.link(HOLES)
def recess(pts, x=0, y=0, z0=T - 3.0):
    h = prism("hole", pts, z0, T + 2, [], x, y, smooth=False)
    bpy.context.collection.objects.unlink(h); HOLES.objects.link(h); h.hide_render = True; h.hide_viewport = True
hb = gbody.modifiers.new("holes", "BOOLEAN"); hb.operand_type = "COLLECTION"; hb.collection = HOLES; hb.solver = "EXACT"
gbody.modifiers.move(len(gbody.modifiers) - 1, 0)
gbody.modifiers.new("tri", "TRIANGULATE"); gbody.modifiers.move(len(gbody.modifiers) - 1, 0)   # planar tris before the cut: no ngon shading streak
def screw(sx, sy, z):
    prism("screw", circ(1.7, 32), z, z + 0.3, [CHROME], sx, sy, chamfer=0.15, cseg=2)
    for rot in (0, 90):
        c = prism("cross", [(-0.95, -0.17), (0.95, -0.17), (0.95, 0.17), (-0.95, 0.17)], z + 0.25, z + 0.32, [GASKET], sx, sy, smooth=False); c.rotation_euler.z = math.radians(rot)
for sx, sy in ((-60, 62), (60, 62), (-60, -74), (60, -74)): screw(sx, sy, T)
HOT = mat("hot", (0.9, 0, 0), emit=(1, 0.0, 0.0), es=14)
COOL = mat("cool", (0.1, 0.6, 0.66), emit=(0.08, 0.65, 0.72), es=2.5)
TFR = micro(mat("tfrost", (0.62, 0.92, 0.95), rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
BASE = mat("tbase", (0.75, 0.85, 0.86), rough=0.6, emit=(0.8, 0.95, 1.0), es=0.8)
text("SPACE", -56, 52, T + 0.01, 6, INK, "Doto.ttf", al="LEFT"); text("REVERB  /  SP-1", -56, 46.5, T + 0.01, 1.8, INK, al="LEFT")
# dome: frosted teal hemisphere seated in a tight pocket; dot rings ride just under its skin (JUCE spreads them with SIZE)
DX, DY, DR, DH = 24, 22, 34, 13
recess(circ(DR + 0.05, 192), DX, DY)
prism("dbase", circ(DR, 192), T - 2.9, T - 2.7, [BASE], DX, DY)
me = bpy.data.meshes.new("dome"); bm = bmesh.new()
bmesh.ops.create_uvsphere(bm, u_segments=128, v_segments=64, radius=1.0)
bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_inner=True)
bmesh.ops.scale(bm, vec=(DR * U, DR * U, DH * U), verts=bm.verts); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
bm.to_mesh(me); bm.free()
dome = bpy.data.objects.new("dome", me); bpy.context.collection.objects.link(dome)
dome.location = (DX * U, DY * U, (T - 2.6) * U); me.materials.append(TFR)
for p in me.polygons: p.use_smooth = True
sd = dome.modifiers.new("shell", "SOLIDIFY"); sd.thickness = 1.6 * U; sd.offset = -1   # hollow frosted shell: thick solid glass renders black
glow_ = dome.copy(); glow_.data = me.copy(); bpy.context.collection.objects.link(glow_)   # lit inner skin: backlight right under the frost
glow_.modifiers.clear(); glow_.scale = ((DR - 2.6) / DR, (DR - 2.6) / DR, (DH - 2.6) / DH)
glow_.data.materials[0] = mat("dlight", (0.7, 0.9, 0.92), rough=0.6, emit=(0.75, 0.95, 1.0), es=0.9)
RED_ON = mat("whon", (1, 1, 1), emit=(1, 0.98, 0.95), es=5)   # user: white dots glowing in the translucent teal dome
def surf(r): return T - 2.6 + DH * math.sqrt(max(0.0, 1 - (r / DR) ** 2))
def skin(r): return T - 2.6 + DH * math.sqrt(max(0.0, 1 - (r / DR) ** 2)) - 1.9
for ring in range(5):
    n = 10 + ring * 6; rr_ = 5 + ring * 6
    for k in range(n):
        t_ = 2 * math.pi * k / n; z = skin(rr_) + 0.6 if ring < 3 else skin(rr_)
        prism("ring", circ(0.7, 24), z - 0.3, z, [RED_ON if ring < 3 else COOL], DX + math.cos(t_) * rr_, DY + math.sin(t_) * rr_)
z = skin(0) + 0.6; prism("ring", circ(1.1, 32), z - 0.3, z, [RED_ON], DX, DY)
# DECAY readout
prism("disp", rrect(56, 9, 1.4), T - 0.5, T + 0.1, [DISP], 0, -59.5, chamfer=0.2, cseg=2)
text("DECAY 3.2 S", 0, -59.5 - 0.6, T + 0.12, 2.6, SEG_ON, "Doto.ttf")
# BYPASS: frosted teal button, red dot ripple glowing inside
BX, BY = 45, -60
recess(circ(7.75, 128), BX, BY)
prism("btnbase", circ(7.7, 128), T - 2.9, T - 2.7, [BASE], BX, BY)
for k, rr_ in enumerate((1.2, 2.6, 4.0)):
    for j in range(3 + k * 2):
        t_ = math.pi * (0.2 + 0.6 * j / (2 + k * 2))
        prism("btnsym", circ(0.42, 24), T + 1.15, T + 1.45, [RED_ON], BX + math.cos(t_) * rr_, BY - 2 + math.sin(t_) * rr_)
prism("obtn", circ(7.6, 128), T - 2.0, T + 1.6, [TFR], BX, BY, chamfer=0.9, cseg=4)
text("BYPASS", BX, BY - 10, T + 0.01, 1.7, INK)
exec(open(os.path.join(HERE, "hwkit.py")).read().split("def key(")[0].split("def knob(")[1].join(["def knob(", ""]))   # knob part only
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, T + 0.01, 1.9, INK); o.rotation_euler.z = -tt
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
LGT, BLK = (0.86, 0.86, 0.84), (0.025, 0.025, 0.028)
for kx, ky, col, ind, lbl, ang, nums in ((-38, 14, ACC, IW, "SIZE", 13, N("0", "", "100")),
                                         (-45, -26, LGT, INK, "DAMP", -27, N("0", "", "100")),
                                         (-15, -26, LGT, INK, "WIDTH", 81, N("0", "", "100")),
                                         (15, -26, BLK, IW, "PRE", -81, N("0", "", "200")),
                                         (45, -26, BLK, IW, "LOW CUT", -54, N("20", "", "1K")),
                                         (-45, -60, BLK, IW, "MIX", -40, N("0", "", "100"))):
    knob(kx, ky, col, ind, lbl, ang, metal=(lbl == "SIZE")); numbers(kx, ky, nums)
    TEXTS[-1 - sum(1 for s in nums if s)].location.y -= 3.8 * U
for fx, fy in ((-56, 58), (56, 58), (-56, -70), (56, -70)):
    prism("foot", circ(4, 48), -0.9, 0.2, [RUB], fx, fy, chamfer=0.4, cseg=2)

# ---- studio from pulse3 (portrait frame for the front shot) ----
REST = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "space3_")
REST = REST.replace("cam.data.lens = 120; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1120",
                    "cam.data.lens = 170; cam.location = (0, -0.041, 0.95)\n    r.resolution_x, r.resolution_y = 1600, 1700")
BTN_MATS = []
exec(REST)
