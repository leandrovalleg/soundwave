# ECHO v3 — wedge desk, two-tone plate, LED-slot faders, keycaps. Family colour: delay (cobalt).
# Reuses pulse3.py's materials/helpers and studio. python echo3.py -- alu front|hero SAMPLES PCT
import os, sys, math
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "echo3.py")))
sys.path.insert(0, HERE)
from colors import FAMILIES
SRC = open(os.path.join(HERE, "pulse3.py")).read()
exec(SRC[:SRC.index("# ================= body")])          # args, materials, rrect/prism/text helpers

def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)
ACC = lin(FAMILIES["delay"][1])
COB = plast("cobalt", ACC, 0.45)
DARKP = plast("darkp", (0.025, 0.025, 0.028), 0.5)
KEYW = plast("keyw", (0.86, 0.86, 0.84), 0.45)
BLACKAL = anod("blackal", (0.012, 0.012, 0.014), 0.42)
PLATE = micro(mat("plate", (0.72, 0.72, 0.73), metal=1, rough=0.36))
LED_DIM = mat("leddim", (0.06, 0.008, 0.008), rough=0.3)
INKW = mat("inkw", (0.8, 0.8, 0.78), rough=0.6)

W, H, R = 200, 124, 7
FRONT, BACK = 16, 32                              # wedge heights (mm)
TILT = math.atan((BACK - FRONT) / H)
T = 0                                             # local top of the plate (assembly coords)

# ---------------- wedge enclosure ----------------
bm = bmesh.new()
pts = rrect(W, H, R, 16)
bot = [bm.verts.new((x * U, y * U, 0)) for x, y in pts]
f = bm.faces.new(bot)
ext = bmesh.ops.extrude_face_region(bm, geom=[f])
bmesh.ops.translate(bm, verts=[v for v in ext["geom"] if isinstance(v, bmesh.types.BMVert)], vec=(0, 0, 60 * U))
cut_z = (FRONT + BACK) / 2 - 1.6                  # plate sits on top of the cut
n = Vector((0, -math.sin(TILT), math.cos(TILT)))
r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, cut_z * U), plane_no=n, clear_outer=True)
bmesh.ops.holes_fill(bm, edges=[e for e in r["geom_cut"] if isinstance(e, bmesh.types.BMEdge)])
bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
me = bpy.data.meshes.new("body"); bm.to_mesh(me); bm.free()
body = bpy.data.objects.new("body", me); bpy.context.collection.objects.link(body)
me.materials.append(FRAME); me.materials.append(POLISH)
for p in me.polygons: p.use_smooth = True
bv = body.modifiers.new("ch", "BEVEL"); bv.width = 0.8 * U; bv.segments = 1; bv.limit_method = "ANGLE"; bv.angle_limit = math.radians(40); bv.harden_normals = True; bv.material = 1

# ---------------- top assembly (built flat, then tilted) ----------------
before = set(bpy.data.objects)
prism("plate", rrect(W - 2.4, H - 2.4, R - 1.2, 16), -1.6, 0, [PLATE], chamfer=0.3, cseg=2)
prism("gap", rrect(W - 2.0, H - 2.0, R - 1.0, 16), -1.75, -1.0, [GASKET])
# black inset panel + cobalt pinstripe
PX0, PX1, PY0, PY1 = -86, 46, -54, 41
pcx, pcy = (PX0 + PX1) / 2, (PY0 + PY1) / 2
prism("panel", rrect(PX1 - PX0, PY1 - PY0, 2.5), -0.6, 0.15, [BLACKAL], pcx, pcy, chamfer=0.25, cseg=2)
prism("stripe", rrect(PX1 - PX0 - 0.6, 1.4, 0.3), 0.15, 0.18, [COB], pcx, PY1 - 0.7)
# screws
for sx, sy in ((-86, 56), (86, 56), (-86, -56), (86, -56)):
    prism("screw", circ(1.8, 32), 0, 0.35, [CHROME], sx, sy, chamfer=0.2, cseg=2)
    for rot in (0, 90):
        c = prism("cross", [(-1.0, -0.18), (1.0, -0.18), (1.0, 0.18), (-1.0, 0.18)], 0.3, 0.37, [GASKET], sx, sy, smooth=False); c.rotation_euler.z = math.radians(rot)

# rear rail: jacks + cobalt knurled filter knobs
for k, lbl in enumerate(("IN", "OUT")):
    jx = -70 + k * 14
    prism("jnut", [(math.cos(math.pi * i / 3) * 3.4, math.sin(math.pi * i / 3) * 3.4) for i in range(6)], 0, 1.2, [CHROME], jx, 53, chamfer=0.25)
    prism("jhole", circ(1.5, 32), 1.2, 1.25, [GASKET], jx, 53)
    text(lbl, jx, 47.5, 0.01, 2.0, INK)
for k, (lbl, ang) in enumerate((("LOW CUT", -50), ("HIGH CUT", 70))):
    kx = 18 + k * 20
    prism("kskirt", knurl_pts(4.3, 0.2, 90), 0, 6, [COB], kx, 53)
    prism("kcap", circ(4.0, 64), 6, 7.2, [COB], kx, 53, chamfer=0.45, cseg=3)
    ind = prism("kind", [(-0.3, 0.8), (0.3, 0.8), (0.3, 3.2), (-0.3, 3.2)], 7.2, 7.23, [INKW], kx, 53, smooth=False); ind.rotation_euler.z = -math.radians(ang)
    for i in range(9):
        tt = math.radians(-135 + 270 * i / 8)
        tk = prism("tick", [(-0.12, 5.4), (0.12, 5.4), (0.12, 6.5), (-0.12, 6.5)], 0, 0.01, [INK], kx, 53, smooth=False); tk.rotation_euler.z = -tt
    text(lbl, kx, 45.5, 0.01, 2.0, INK)

# repeats LED strip on the panel
text("REPEATS", -80, 34.5, 0.16, 1.9, INKW, al="LEFT")
taps = {0: 1.0, 5: 0.6, 10: 0.36, 15: 0.2, 20: 0.11, 25: 0.06}
for i in range(28):
    lx = -56 + i * 3.6
    m = mat("tap%d" % i, (0.05, 0, 0), emit=(1, 0.07, 0.04), es=40 * taps[i]) if i in taps else LED_DIM
    prism("tapled", rrect(2.2, 1.6, 0.3, 3), 0.1, 0.25, [m], lx, 34.5, smooth=False)

# keycaps with LEDs
def keycap(x, y, m, legend, ink, led=None, w=10):
    prism("keywell", rrect(w + 1.4, w + 1.4, 1.8), -0.5, 0.16, [GASKET], x, y)
    prism("key", rrect(w, w, 1.6), 0.16, 5.0, [m], x, y, chamfer=1.2, cseg=4)
    text(legend, x, y, 5.02, 1.9, ink)
    if led is not None:
        prism("kled", rrect(3.2, 1.0, 0.3, 3), 0.1, 0.3, [LED_R if led else LED_DIM], x, y + w / 2 + 2.3, smooth=False)
keycap(-78, 16, COB, "P-P", INKW, True); keycap(-66, 16, DARKP, "MONO", INKW, False)
keycap(-78, -12, DARKP, "FREE", INKW, False); keycap(-66, -12, COB, "SYNC", INKW, True)
text("STEREO", -72, 6, 0.16, 1.7, INKW); text("TIME MODE", -72, -22, 0.16, 1.7, INKW)

# LED-slot faders
for k, (lbl, val, txt) in enumerate((("TIME", 0.42, "350 MS"), ("FEEDBACK", 0.55, "40 %"), ("MIX", 0.25, "25 %"))):
    fy = 18 - k * 23
    text(lbl, -54, fy + 5.2, 0.16, 2.0, INKW, al="LEFT")
    text(txt, 40, fy + 5.2, 0.16, 2.8, SEG_ON, "Doto.ttf", al="RIGHT")
    prism("slot", rrect(94, 2.6, 1.2), -0.8, 0.16, [GASKET], -7, fy)
    lw = 92 * val
    prism("slotled", rrect(lw, 0.9, 0.4, 3), -0.5, -0.35, [LED_R], -53 + lw / 2, fy, smooth=False)
    for i in range(11):
        prism("ftick", [(-0.12, -0.6), (0.12, -0.6), (0.12, 0.6), (-0.12, 0.6)], 0.15, 0.16, [INKW], -54 + 9.4 * i, fy - 3.6, smooth=False)
    cx = -54 + 94 * val
    prism("fcap", rrect(6, 8.4, 1.1), 0.4, 6.4, [COB], cx, fy, chamfer=0.9, cseg=3)
    prism("fline", rrect(0.7, 6.4, 0.3), 6.4, 6.43, [INKW], cx, fy, smooth=False)

# division keycaps
text("DIVISION", 70, 33, 0.01, 2.0, INK)
for i, d in enumerate(["1/2", "1/4", "1/8", "1/8D", "1/8T", "1/16"]):
    kx, ky = 58 + (i % 3) * 12.5, 20 - (i // 3) * 15
    on = d == "1/8"
    keycap(kx, ky, KEYW, d, COB if on else INK, on)

# identity
text("ECHO", 54, -28, 0.01, 8.5, INK, "Doto.ttf", "LEFT")
text("TAPE-STYLE DELAY / EC-1", 54, -36, 0.01, 1.9, INK, al="LEFT")
prism("idline", rrect(34, 0.8, 0.3), 0, 0.03, [COB], 71, -41)
prism("iddot", circ(0.9, 24), 0, 0.03, [LED_R], 86, -28, smooth=False)

# tilt the whole top onto the wedge
bpy.ops.object.empty_add(location=(0, 0, cut_z * U + 1.6 * U)); pivot = bpy.context.object
for o in set(bpy.data.objects) - before:
    if o.parent is None and o is not pivot: o.parent = pivot
pivot.rotation_euler.x = TILT

# feet
for fx in (-1, 1):
    for fy in (-1, 1):
        prism("foot", circ(5, 48), -0.9, 0.2, [RUB], fx * (W / 2 - 16), fy * (H / 2 - 14), chamfer=0.4, cseg=2)

TEXTS = []                                        # labels are checked by eye on this one (tilted parent)
S2 = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "echo3_")
S2 = S2.replace("tgt = bpy.context.object", "tgt = bpy.context.object; tgt.location.z = 0.024")
exec(S2)
