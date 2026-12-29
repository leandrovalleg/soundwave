# PULSE v3 — precision-built object (unibody frame + glass top). python pulse3.py -- THEME SHOT SAMPLES PCT
import bpy, bmesh, sys, math, os
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
THEME = a[0] if len(a) > 0 else "alu"
SHOT = a[1] if len(a) > 1 else "front"
SAMPLES = int(a[2]) if len(a) > 2 else 64
PCT = int(a[3]) if len(a) > 3 else 100
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "pulse3.py")))
FONTS = os.path.join(HERE, "..", "fonts")
OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
U = 0.001

# ================= materials =================
def mat(name, col, metal=0.0, rough=0.4, emit=None, es=0.0, coat=0.0, coat_r=0.1, sheen=0.0, ior=1.5, trans=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    b.inputs["IOR"].default_value = ior
    if coat: b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = coat_r
    if sheen: b.inputs["Sheen Weight"].default_value = sheen
    if trans: b.inputs["Transmission Weight"].default_value = trans
    if emit: b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = es
    return m

def micro(m, scale=1200, strength=0.12, rvar=0.06):
    """Bead-blast / frosted micro texture: bump + roughness variation."""
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = 6
    bm = nt.nodes.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = strength; bm.inputs["Distance"].default_value = 0.00005
    nt.links.new(n.outputs["Fac"], bm.inputs["Height"]); nt.links.new(bm.outputs["Normal"], b.inputs["Normal"])
    r0 = b.inputs["Roughness"].default_value
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = r0 - rvar; mr.inputs["To Max"].default_value = r0 + rvar
    n2 = nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 40
    nt.links.new(n2.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs["Result"], b.inputs["Roughness"])
    return m

RED = (0.62, 0.012, 0.018)
if THEME == "graphite":
    FRAME = micro(mat("frame", (0.10, 0.10, 0.11), metal=1, rough=0.38))
    GLASS = micro(mat("glass", (0.025, 0.025, 0.028), rough=0.3, coat=0.4, coat_r=0.25), 2500, 0.05, 0.03)
    INK = mat("ink", (0.75, 0.75, 0.73), rough=0.5)
    FLOOR = (0.16, 0.16, 0.17)
    KN = [(0.75, 0.75, 0.75), (0.25, 0.25, 0.27), (0.03, 0.03, 0.035), RED]
else:
    FRAME = micro(mat("frame", (0.80, 0.80, 0.80), metal=1, rough=0.33))
    GLASS = micro(mat("glass", (0.83, 0.83, 0.81), rough=0.33, coat=0.35, coat_r=0.25), 2500, 0.05, 0.03)
    INK = mat("ink", (0.012, 0.012, 0.014), rough=0.8)
    FLOOR = (0.60, 0.60, 0.60)
    KN = [(0.86, 0.86, 0.84), (0.33, 0.33, 0.35), (0.025, 0.025, 0.028), RED]
POLISH = mat("polish", (0.92, 0.92, 0.92), metal=1, rough=0.06)
GRILLE = micro(mat("grille", (0.05, 0.05, 0.055), metal=1, rough=0.42), 2000, 0.1, 0.05)
PCB = mat("pcb", (0.008, 0.008, 0.01), rough=0.6)
LED_R = mat("ledr", (0.2, 0.0, 0.0), emit=(1, 0.06, 0.03), es=55)
LED_W = mat("ledw", (0.3, 0.3, 0.3), emit=(1, 0.93, 0.85), es=22)
LED_OFF = mat("ledoff", (0.02, 0.018, 0.016), rough=0.85)
SIL = micro(mat("sil", (0.045, 0.045, 0.05), rough=0.62, sheen=0.4), 700, 0.2, 0.05)
SIL_R = micro(mat("silr", RED, rough=0.55, sheen=0.05), 700, 0.2, 0.05)
DISP = mat("disp", (0.004, 0.0, 0.0), rough=0.04, coat=1, coat_r=0.02)
SEG_ON = mat("segon", (0, 0, 0), emit=(1, 0.07, 0.03), es=30)
GASKET = mat("gasket", (0.006, 0.006, 0.006), rough=0.8)
CHROME = mat("chrome", (0.9, 0.9, 0.9), metal=1, rough=0.12)
RUB = micro(mat("rub", (0.03, 0.03, 0.03), rough=0.85), 500, 0.3, 0.05)
ANT = mat("antenna", (0.5, 0.5, 0.5) if THEME == "alu" else (0.08, 0.08, 0.09), rough=0.5)
def anod(name, col, rough=0.36): return micro(mat(name, col, metal=1, rough=rough), 1600, 0.08, 0.04)
def plast(name, col, rough=0.5): return micro(mat(name, col, rough=rough, coat=0.1, coat_r=0.35), 900, 0.12, 0.05)

# ================= geometry helpers =================
def rrect(w, h, r, seg=10):
    pts = []
    for cx, cy, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        for i in range(seg + 1):
            t = math.radians(a0 + 90 * i / seg); pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    return pts

def prism(name, pts, z0, z1, mats, x=0, y=0, chamfer=0.0, cseg=1, smooth=True):
    """Extrude a 2D outline (mm) into a solid. chamfer>0 -> bevel; mats[1] (if any) goes on bevel faces."""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    vs = [bm.verts.new((px * U, py * U, z0 * U)) for px, py in pts]
    f = bm.faces.new(vs)
    ext = bmesh.ops.extrude_face_region(bm, geom=[f])
    top = [e for e in ext["geom"] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=top, vec=(0, 0, (z1 - z0) * U))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    o.location = (x * U, y * U, 0)
    for m in mats: me.materials.append(m)
    for p in me.polygons: p.use_smooth = smooth
    if chamfer:
        bv = o.modifiers.new("ch", "BEVEL"); bv.width = chamfer * U; bv.segments = cseg
        bv.limit_method = "ANGLE"; bv.angle_limit = math.radians(40); bv.harden_normals = True
        if len(mats) > 1: bv.material = 1
    return o

def knurl_pts(r, depth, n):
    return [((r - (depth if i % 2 else 0)) * math.cos(2 * math.pi * i / n), (r - (depth if i % 2 else 0)) * math.sin(2 * math.pi * i / n)) for i in range(n)]

def knurl_soft(r, depth, ridges, n=1440):   # rounded ridges (sine profile): no razor edges to sparkle on metal
    return [((r - depth * (0.5 + 0.5 * math.cos(ridges * 2 * math.pi * i / n))) * math.cos(2 * math.pi * i / n),
             (r - depth * (0.5 + 0.5 * math.cos(ridges * 2 * math.pi * i / n))) * math.sin(2 * math.pi * i / n)) for i in range(n)]

def circ(r, n=64): return [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)) for i in range(n)]

TEXTS = []
def text(s, x, y, z, size, m, font="SpaceMono-Bold.ttf", al="CENTER", live=False):
    if SHOT.startswith("hw") and not m.name.startswith("segon"):   # plugin UI: printed labels / scale numbers readable on screen
        size *= 1.35 if size <= 2.0 else 1.45 if size <= 2.6 else 1.0
    cu = bpy.data.curves.new("t", "FONT"); cu.body = s; cu.size = size * U
    cu.font = bpy.data.fonts.load(os.path.join(FONTS, font), check_existing=True)
    cu.align_x = al; cu.align_y = "CENTER"
    o = bpy.data.objects.new(("live_" if live else "t_") + s, cu); bpy.context.collection.objects.link(o)   # live: value printed by the UI
    o.location = (x * U, y * U, z * U); cu.materials.append(m); TEXTS.append(o)
    return o

CUT = bpy.data.collections.new("cutters"); scn.collection.children.link(CUT)
def cutter(pts, x, y, z0=10, z1=40):
    o = prism("cut", pts, z0, z1, [], x, y, smooth=False)
    bpy.context.collection.objects.unlink(o); CUT.objects.link(o); o.hide_render = True; o.hide_viewport = True
    return o

# ================= body =================
W, H, T, R = 200, 124, 22, 9
GT = 1.2            # glass thickness
TOPZ = T            # glass top
frame = prism("frame", rrect(W, H, R, 16), 0, T - GT + 0.25, [FRAME, POLISH], chamfer=0.7, cseg=1)
glass = prism("glass", rrect(W - 2.6, H - 2.6, R - 1.3, 16), T - GT, T, [GLASS], chamfer=0.25, cseg=2)
gasket = prism("gasket", rrect(W - 2.4, H - 2.4, R - 1.2, 16), T - GT - 0.2, T - GT + 0.05, [GASKET])
# frame is a tray: pocket under the glass so LEDs / pads / knobs live in real depth
pk = prism("pocket", rrect(W - 5, H - 5, R - 2.5, 16), T - 7, T + 5, [], smooth=False); pk.hide_render = True; pk.hide_viewport = True
fp = frame.modifiers.new("pocket", "BOOLEAN"); fp.object = pk; fp.solver = "EXACT"; frame.modifiers.move(len(frame.modifiers) - 1, 0)
# under-glass cavity floor (seen through gaps)
prism("cav", rrect(W - 6, H - 6, R - 3), T - 7, T - 6.9, [PCB])

# antenna-style insulation bands on the long sides
for sx in (-1, 1):
    for sy in (-1, 1):
        b = prism("ant", [(-0.4, -T / 2 + 1.5), (0.4, -T / 2 + 1.5), (0.4, T / 2 - 1.5), (-0.4, T / 2 - 1.5)], 0, 0.06, [ANT], smooth=False)
        b.rotation_euler = (math.radians(90), 0, 0); b.location = (sx * (W / 2 - 30) * U, sy * (H / 2 + 0.01) * U, (T - GT) / 2 * U)

# ================= grille display =================
GX, GY, GW, GH = -6, 35, 176, 38
P, HR, HS = 3.0, 1.05, 16
COLS, ROWS = int(GW // P), int(GH // P)
gw, gh = COLS * P, ROWS * P
def grille_mesh():
    me = bpy.data.meshes.new("grille"); bm = bmesh.new()
    def sq(t):  # ray from cell center to square boundary
        c, s = math.cos(t), math.sin(t); k = (P / 2) / max(abs(c), abs(s)); return (c * k, s * k)
    for ci in range(COLS):
        for ri in range(ROWS):
            cx, cy = -gw / 2 + P * (ci + 0.5), -gh / 2 + P * (ri + 0.5)
            inner, outer = [], []
            for k in range(HS):
                t = 2 * math.pi * k / HS + math.pi / 4
                inner.append(bm.verts.new(((cx + HR * math.cos(t)) * U, (cy + HR * math.sin(t)) * U, 0)))
                ox, oy = sq(t); outer.append(bm.verts.new(((cx + ox) * U, (cy + oy) * U, 0)))
            for k in range(HS):
                bm.faces.new((outer[k], outer[(k + 1) % HS], inner[(k + 1) % HS], inner[k]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=0.00001)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("grille", me); bpy.context.collection.objects.link(o)
    so = o.modifiers.new("s", "SOLIDIFY"); so.thickness = 0.8 * U; so.offset = -1
    bv = o.modifiers.new("b", "BEVEL"); bv.width = 0.12 * U; bv.segments = 1; bv.limit_method = "ANGLE"; bv.angle_limit = math.radians(50)
    me.materials.append(GRILLE)
    return o
gr = grille_mesh(); gr.location = (GX * U, GY * U, (T - 0.35) * U)
cutter(rrect(gw + 0.4, gh + 0.4, 1.2), GX, GY)
# grille side walls (bezel lip) down into the cavity
prism("ledboard", rrect(gw + 0.4, gh + 0.4, 1.2), T - 2.5, T - 2.25, [PCB], GX, GY)
# LED field behind holes: lit pattern = 16-step sequencer + level meters
pat = ["x...x...x...x...", "....x.......x...", "..x...x...x...x.", "x.x.x.x.x.x.x.x.",
       "..............x.", "......x.....x...", "...x.......x....", ".x.....x..x....."]
lit = {}
for s in range(16):
    for v in range(8):
        if pat[v][s] == "x": lit[(9 + s * 3, ROWS - 3 - v)] = "r" if s == 4 else "w"
    lit.setdefault((9 + s * 3, 0), "dim")  # step ruler
lit[(9 + 4 * 3, 0)] = "r"
for v, h in enumerate([4, 2, 3, 1, 0, 2, 0, 3]):
    for c in range(h): lit[(1 + c, ROWS - 3 - v)] = "r"
for (c, r), k in lit.items():
    lx, ly = GX - gw / 2 + P * (c + 0.5), GY - gh / 2 + P * (r + 0.5)
    prism("led", rrect(1.6, 1.6, 0.25, 2), T - 2.2, T - 1.7, [LED_R if k == "r" else LED_W if k == "w" else LED_OFF], lx, ly, smooth=False)

# ================= identity & display =================
text("PULSE", -92, 6.5, TOPZ + 0.01, 10, INK, "Doto.ttf", "LEFT")
text("DRUM SYNTH  /  8 VOICES  /  PL-1", -92, -1.5, TOPZ + 0.01, 2.4, INK, al="LEFT")
prism("swdot", circ(0.9, 24), TOPZ, TOPZ + 0.02, [LED_R], -48, 9.5, smooth=False)
# BPM window: recessed smoked glass
cutter(rrect(40.6, 12.6, 1.4), 46, 4)
prism("dispwell", rrect(40.6, 12.6, 1.4), T - 2.5, T - 0.6, [GASKET], 46, 4)
prism("disp", rrect(40, 12, 1.2), T - 0.8, T - 0.15, [DISP], 46, 4, chamfer=0.2, cseg=2)
text("120.0", 46, 4, T - 0.14, 7.2, SEG_ON, "Doto.ttf")
text("BPM", 46 + 23, 4, TOPZ + 0.01, 2.4, INK, al="LEFT")

# ================= pads =================
names = ["KICK", "SNARE", "CLAP", "C.HAT", "O.HAT", "TOM", "RIM", "PERC"]
for i, nm in enumerate(names):
    cx, cy = -82 + (i % 4) * 18.5, -20 - (i // 4) * 22
    cutter(rrect(15.8, 15.8, 2.9), cx, cy)
    prism("pad", rrect(15, 15, 2.5), T - 2.0, T + 2.0, [SIL_R if i == 0 else SIL], cx, cy, chamfer=1.1, cseg=5)
    text(nm, cx - 7.5, cy - 10.6, TOPZ + 0.01, 2.2, INK, al="LEFT")
    text("%02d" % (i + 1), cx + 7.5, cy - 10.6, TOPZ + 0.01, 2.2, INK, al="RIGHT")

# ================= knobs: machined, knurled skirt, polished chamfer =================
text("VOICE 01 / KICK", 0, -14.5, TOPZ + 0.01, 2.2, INK, al="LEFT")
for j, (lbl, ang) in enumerate(zip(["TUNE", "DECAY", "TONE", "LEVEL"], [-40, 70, 20, 110])):
    kx, ky = 6 + j * 17.5, -30
    cutter(circ(6.3, 64), kx, ky)
    prism("seat", circ(6.25, 64), T - 2, T + 0.15, [CHROME], kx, ky, chamfer=0.15)
    am = micro(mat("kn%d" % j, KN[j], rough=0.42, coat=0.15, coat_r=0.3), 900, 0.1, 0.04)  # moulded plastic
    prism("skirt", knurl_pts(5.6, 0.22, 120), T + 0.15, T + 6.5, [am], kx, ky)
    prism("cap", circ(5.25, 96), T + 6.5, T + 8.2, [am], kx, ky, chamfer=0.5, cseg=3)
    t = math.radians(ang)
    ind = prism("ind", [(-0.3, 1.4), (0.3, 1.4), (0.3, 4.3), (-0.3, 4.3)], T + 8.2, T + 8.23,
                [INK if j in (0, 1) else mat("iw", (0.9, 0.9, 0.9), rough=0.5)], kx, ky, smooth=False)
    ind.rotation_euler.z = -t
    for i in range(11):  # printed scale
        tt = math.radians(-135 + 27 * i); L = 1.3 if i in (0, 5, 10) else 0.7; rr = 7.4
        tk = prism("tick", [(-0.13, rr), (0.13, rr), (0.13, rr + L), (-0.13, rr + L)], TOPZ, TOPZ + 0.01, [INK], kx, ky, smooth=False)
        tk.rotation_euler.z = -tt
    text(lbl, kx, ky - 11.2, TOPZ + 0.01, 2.2, INK)

# ================= transport buttons =================
# frosted translucent pads (MIDI-controller style) with a backlit symbol inside
def frost(name, tint): return micro(mat(name, tint, rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
SYM_OFF = mat("symoff", (0.75, 0.75, 0.75), rough=0.6)
TRI = [(-2.0, -2.4), (2.6, 0.0), (-2.0, 2.4)]
SQR = [(-2.1, -2.1), (2.1, -2.1), (2.1, 2.1), (-2.1, 2.1)]
BTN_MATS = []
for k, (lbl, tint, sym) in enumerate((("PLAY", (1.0, 0.06, 0.05), TRI), ("STOP", (0.62, 0.63, 0.66), SQR))):
    by = -21 - k * 21
    m = frost("btn%d" % k, tint); BTN_MATS.append(m)
    cutter(rrect(12.2, 12.2, 2.2), 84, by)
    prism("btn", rrect(11.5, 11.5, 1.9), T - 2, T + 1.6, [m], 84, by, chamfer=0.8, cseg=3)
    prism("btnsym", sym, T - 0.6, T - 0.3, [SYM_OFF], 84, by, smooth=False)
    prism("btnbase", rrect(11.3, 11.3, 1.8), T - 2.3, T - 2.1, [mat("diff", (0.9, 0.9, 0.9), rough=0.7)], 84, by)
    text(lbl, 84, by - 8.7, TOPZ + 0.01, 2.2, INK)
prism("runled", circ(0.75, 24), TOPZ, TOPZ + 0.03, [LED_R], 90, -11.5, smooth=False)
text("RUN", 88, -11.5, TOPZ + 0.01, 2.0, INK, al="RIGHT")

# ================= side volume wheel (through a slot) =================
WX, WY, WR = W / 2 - 5, -2.5, 12
cutter(rrect(7.4, 26.5, 1.5), WX, WY, z0=-5, z1=40)
fcut = frame.modifiers.new("slot", "BOOLEAN"); fcut.object = CUT.objects[-1]; fcut.solver = "EXACT"
frame.modifiers.move(len(frame.modifiers) - 1, 0)
wh = prism("wheel", knurl_soft(WR, 0.3, 90), -3, 3, [anod("wred", RED, 0.45)], chamfer=0.4)
wh.rotation_euler = (0, math.radians(90), 0); wh.location = (WX * U, WY * U, (T - 9) * U)
prism("wslotfloor", rrect(7.2, 26, 1.4), 2, 2.1, [GASKET], WX, WY)
text("VOL", WX, WY + 15.5, TOPZ + 0.01, 2.0, INK)

# ================= glass booleans (one collection) =================
gb = glass.modifiers.new("cuts", "BOOLEAN"); gb.operand_type = "COLLECTION"; gb.collection = CUT; gb.solver = "EXACT"
glass.modifiers.move(len(glass.modifiers) - 1, 0)
gs = gasket.modifiers.new("cuts", "BOOLEAN"); gs.operand_type = "COLLECTION"; gs.collection = CUT; gs.solver = "EXACT"

# ================= side I/O (right face) =================
for k in range(2):
    jy = 30 - k * 11
    for r, z, m in ((3.3, 0.0, CHROME), (1.75, 0.05, GASKET)):
        j = prism("jack", circ(r, 48), 0, 0.5 + z, [m])
        j.rotation_euler = (0, math.radians(90), 0); j.location = ((W / 2 - 0.3) * U, jy * U, 10 * U)
usb = prism("usb", rrect(9, 3.3, 1.6, 8), 0, 0.6, [GASKET])
usb.rotation_euler = (0, math.radians(90), math.radians(0)); usb.location = ((W / 2 - 0.35) * U, 45 * U, 10 * U)
usb.rotation_euler = (math.radians(90), math.radians(90), 0)

# feet
for fx in (-1, 1):
    for fy in (-1, 1):
        prism("foot", circ(5, 48), -0.9, 0.2, [RUB], fx * (W / 2 - 16), fy * (H / 2 - 14), chamfer=0.4, cseg=2)

# ================= sanity: every printed label sits on the glass =================
bpy.context.view_layer.update()
print("GRILLE", len(gr.data.vertices), len(gr.data.polygons), gr.data.polygons[0].normal[:] if gr.data.polygons else None)
for o in TEXTS:
    bb = [o.matrix_world @ Vector(c) for c in o.bound_box]
    xs = [v.x / U for v in bb]; ys = [v.y / U for v in bb]
    assert min(xs) > -W / 2 + 3 and max(xs) < W / 2 - 3 and min(ys) > -H / 2 + 3 and max(ys) < H / 2 - 3, \
        f"label off the device: {o.name} x[{min(xs):.1f},{max(xs):.1f}] y[{min(ys):.1f},{max(ys):.1f}]"

# ================= studio =================
w = bpy.data.worlds.new("w"); scn.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (*FLOOR, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.05
# seamless cyc: floor curving up behind
bm = bmesh.new()
for i in range(25):
    t = i / 24 * math.pi / 2; y = 0.6 + 0.4 * math.sin(t) if i else 0.6; z = 0.4 * (1 - math.cos(t))
    y = 0.6 + 0.4 * math.sin(t)
    bm.verts.new((-2, y, z)); bm.verts.new((2, y, z))
bm.verts.new((-2, -2, 0)); bm.verts.new((2, -2, 0))
bm.verts.ensure_lookup_table(); vs = bm.verts
bm.faces.new((vs[50], vs[51], vs[1], vs[0]))
for i in range(24): bm.faces.new((vs[2 * i], vs[2 * i + 1], vs[2 * i + 3], vs[2 * i + 2]))
me = bpy.data.meshes.new("cyc"); bm.to_mesh(me); bm.free()
cyc = bpy.data.objects.new("cyc", me); scn.collection.objects.link(cyc)
me.materials.append(micro(mat("floor", FLOOR, rough=0.75), 200, 0.05, 0.05))
for p in me.polygons: p.use_smooth = True

bpy.ops.object.empty_add(location=(0, 0, 0.012)); tgt = bpy.context.object
def light(loc, sx, sy, energy, col=(1, 1, 1), shape="RECTANGLE"):
    bpy.ops.object.light_add(type="AREA", location=loc); l = bpy.context.object
    l.data.shape = shape; l.data.size = sx; l.data.size_y = sy; l.data.energy = energy; l.data.color = col
    c = l.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    return l
light((-0.35, 0.30, 0.65), 0.45, 0.45, 9)                    # key softbox, top-left
light((-0.55, -0.05, 0.12), 0.9, 0.05, 6, (1, 0.98, 0.95))   # strip: draws the chamfer highlight (left)
light((0.55, 0.15, 0.14), 0.9, 0.05, 4, (0.95, 0.97, 1))     # strip: right
light((0.0, -0.6, 0.35), 0.8, 0.3, 1.5)                      # soft front fill

bpy.ops.object.camera_add(); cam = bpy.context.object; scn.camera = cam
cc = cam.constraints.new("TRACK_TO"); cc.target = tgt; cc.track_axis = "TRACK_NEGATIVE_Z"; cc.up_axis = "UP_Y"
r = scn.render
if SHOT == "front":
    cam.data.lens = 120; cam.location = (0, -0.035, 0.95)
    r.resolution_x, r.resolution_y = 1800, 1120
elif SHOT == "hero":
    cam.data.lens = 90; cam.location = (0.30, -0.52, 0.36)
    cam.data.dof.use_dof = True; cam.data.dof.focus_object = tgt; cam.data.dof.aperture_fstop = 7
    r.resolution_x, r.resolution_y = 1800, 1200
elif SHOT == "macro":
    tgt.location = (0.03, -0.03, 0.025)
    cam.data.lens = 100; cam.location = (0.15, -0.20, 0.13)
    cam.data.dof.use_dof = True; cam.data.dof.focus_object = tgt; cam.data.dof.aperture_fstop = 3.5
    r.resolution_x, r.resolution_y = 1800, 1200
elif SHOT.startswith("layer"):
    # exact mm->px mapping for the plugin: 216 mm across 1800 px (900 px @1x), centred on the device
    cam.data.type = "ORTHO"; cam.data.ortho_scale = 216 * U
    cc.mute = True; cam.location = (0, 0, 0.6); cam.rotation_euler = (0, 0, 0)
    r.resolution_x, r.resolution_y = 1800, 1120
    for o in scn.objects:
        n = o.name
        if n.startswith(("led", "runled")) and not n.startswith("ledboard") and o.type == "MESH":
            o.hide_render = True  # every hole identical; the plugin lights them
        if n.startswith(("ind", "t_120.0", "t_VOICE")): o.hide_render = True
        if SHOT == "layer_lit" and n.startswith("btnsym"):
            o.data.materials.clear(); o.data.materials.append(mat("symon" + n, RED if n == "btnsym" else (1, 1, 1), emit=(1, 0.03, 0.02) if n == "btnsym" else (1, 0.95, 0.9), es=6 if n == "btnsym" else 30))
        if SHOT == "layer_pressed" and n.startswith(("pad", "btn")) and not n.startswith("padx"):
            o.location.z -= 1.2 * U
if SHOT == "layer_lit":
    for k, m in enumerate(BTN_MATS):
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Emission Color"].default_value = (1, 0.03, 0.02, 1) if k == 0 else (1, 1, 1, 1); b.inputs["Emission Strength"].default_value = 0.5 if k == 0 else 1.5
if SHOT.startswith("hw"):     # hw = UI background; hw_down = every key pressed; hw_lit = every key in its "on" colour
    # UI layer for the JUCE HW editors: top-down ortho framing the device at 8 px/mm (2x), transparent film,
    # live-drawn parts hidden (knob indicators, readout text), selected-key red neutralised; geometry to JSON.
    import json
    HWNAME = "pulse3_"[:-1]
    PXMM = 8.0
    devs = [o for o in scn.objects if o.type == "MESH" and o.name != "cyc" and not o.hide_render]
    xs, ys = [], []
    for o in devs:
        for v in o.bound_box:
            w_ = o.matrix_world @ Vector(v); xs.append(w_.x / U); ys.append(w_.y / U)
    x0, x1, y0, y1 = min(xs) - 3, max(xs) + 3, min(ys) - 3, max(ys) + 3
    cxm, cym, wm, hm = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    cam.data.type = "ORTHO"; cam.data.ortho_scale = max(wm, hm) * U
    cc.mute = True; cam.location = (cxm * U, cym * U, 0.6); cam.rotation_euler = (0, 0, 0); cam.data.dof.use_dof = False
    x0, x1, y0, y1 = x0 + 2.4, x1 - 2.4, y0 + 2.4, y1 - 2.4    # framed tight to the body (0.6 mm): the floor shows only at the rounded corners
    cxm, cym, wm, hm = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    cam.data.ortho_scale = max(wm, hm) * U; cam.location = (cxm * U, cym * U, 0.6)
    PXMM = 3 * min(5.0, 1100 / wm, 700 / hm)               # 1x editor fits ~1100 x 700 (1366x768 screens), image at 3x for enlarging
    r.resolution_x, r.resolution_y = int(round(wm * PXMM)), int(round(hm * PXMM))
    def mname(o): return o.data.materials[0].name if getattr(o.data, "materials", None) and len(o.data.materials) else ""
    texts = [o for o in scn.objects if o.type == "FONT"]
    def near(x, y, dmin, dmax):          # printed name centred under the part
        best = None
        for t_ in texts:
            tx, ty = t_.location.x / U, t_.location.y / U
            if abs(tx - x) < 1.0 and dmin <= y - ty <= dmax and any(ch.isalpha() for ch in t_.data.body):
                if best is None or y - ty < best[0]: best = (y - ty, t_.data.body)
        return best[1] if best else ""
    J = {"name": HWNAME, "pxmm": PXMM / 3, "cx": cxm, "cy": cym, "w": wm, "h": hm, "knobs": [], "keys": [], "texts": []}
    for o in scn.objects:
        if o.name.startswith("ind") and o.type == "MESH":
            x, y = o.location.x / U, o.location.y / U
            J["knobs"].append({"x": x, "y": y, "dark": mname(o).startswith("ink"), "label": near(x, y, 10, 16)})
            o.hide_render = True
    KEYS = ("btn", "key", "pad", "obtn", "fkey", "nkey", "skey")
    SIL_N = next((m for m in bpy.data.materials if m.name == "sil"), None)
    for o in scn.objects:
        if o.type == "MESH" and o.name.split(".")[0] in KEYS and not o.hide_render:
            bx = [(o.matrix_world @ Vector(v)) for v in o.bound_box]
            kx0, kx1 = min(v.x for v in bx) / U, max(v.x for v in bx) / U; ky0, ky1 = min(v.y for v in bx) / U, max(v.y for v in bx) / U
            x, y = (kx0 + kx1) / 2, (ky0 + ky1) / 2
            leg = ""
            for t_ in texts:
                if abs(t_.location.x / U - x) < (kx1 - kx0) / 2 and abs(t_.location.y / U - y) < (ky1 - ky0) / 2 and t_.location.z / U > T: leg = t_.data.body
            red = mname(o).startswith("silr")
            J["keys"].append({"x": x, "y": y, "w": kx1 - kx0, "h": ky1 - ky0, "round": o.name.startswith("obtn"), "red": red,
                              "kind": o.name.split(".")[0], "legend": leg, "label": near(x, y, 4, 12)})
            if red and SIL_N: o.data.materials[0] = SIL_N
    for t_ in texts:
        mats = t_.data.materials
        live = t_.name.startswith("live_")
        if live or (mats and mats[0].name.startswith("segon")):
            J["texts"].append({"text": t_.data.body, "x": t_.location.x / U, "y": t_.location.y / U, "size": t_.data.size / U,
                               "font": os.path.basename(t_.data.font.filepath), "ink": live, "align": t_.data.align_x})
            t_.hide_render = True
    # screen dots / LEDs: drawn live by the editor (animated), so hidden here; colour = how the render lit them
    DOTN = ("led", "runled", "tap", "seg", "thr", "heat", "pxdot", "pxbase", "ring", "needle", "mdot", "cdot", "die")
    J["dots"] = []
    for o in scn.objects:
        if o.type == "MESH" and o.name.split(".")[0] in DOTN and not o.hide_render:
            bx = [(o.matrix_world @ Vector(v)) for v in o.bound_box]
            dx0, dx1 = min(v.x for v in bx) / U, max(v.x for v in bx) / U; dy0, dy1 = min(v.y for v in bx) / U, max(v.y for v in bx) / U
            col = None
            if o.data.materials and o.data.materials[0] and o.data.materials[0].node_tree:
                b_ = o.data.materials[0].node_tree.nodes.get("Principled BSDF")
                if b_ and b_.inputs["Emission Strength"].default_value > 0.5:
                    c_ = b_.inputs["Emission Color"].default_value; col = [round(c_[0], 3), round(c_[1], 3), round(c_[2], 3)]
            J["dots"].append({"n": o.name.split(".")[0], "x": round((dx0 + dx1) / 2, 3), "y": round((dy0 + dy1) / 2, 3),
                              "w": round(dx1 - dx0, 3), "h": round(dy1 - dy0, 3), "c": col})
            o.hide_render = True
    if "COLS" in globals() and "gw" in globals():   # PULSE-language grille: every hole, for patterns that light any of them
        J["grille"] = {"x": GX, "y": GY, "p": P, "cols": COLS, "rows": ROWS}
    if SHOT == "hw": json.dump(J, open(os.path.join(OUT, HWNAME + "_hw.json"), "w"), indent=1)
    keyobjs = [o for o in scn.objects if o.type == "MESH" and o.name.split(".")[0] in KEYS and not o.hide_render]
    boxes = []
    for o in keyobjs:
        bx = [(o.matrix_world @ Vector(v)) / U for v in o.bound_box]
        boxes.append((min(v.x for v in bx), max(v.x for v in bx), min(v.y for v in bx), max(v.y for v in bx), o))
    def on_key(o):                        # legends / icons / bases that ride on a key
        bx = [(o.matrix_world @ Vector(v)) / U for v in o.bound_box] if o.type == "MESH" else [o.location / U]
        x, y = sum(v.x for v in bx) / len(bx), sum(v.y for v in bx) / len(bx)
        return any(b[0] - 0.3 < x < b[1] + 0.3 and b[2] - 0.3 < y < b[3] + 0.3 and (max(v.x for v in bx) - min(v.x for v in bx)) <= (b[1] - b[0]) + 1 for b in boxes)
    riders = [o for o in scn.objects if o not in keyobjs and o.type in ("MESH", "FONT") and o.name.split(".")[0] in ("btnleg", "kdot", "icon", "btnsym", "t_" + "") or
              (o.type == "FONT" and o.location.z / U > T + 0.5)]
    riders = [o for o in riders if on_key(o)]
    if SHOT == "hw_down":
        for o in keyobjs + riders: o.location.z -= 1.2 * U
    if SHOT == "hw_lit":
        LIT_R = mat("litkey", (0.62, 0.012, 0.018), rough=0.5, emit=(1, 0.06, 0.03), es=0.6)
        for o in keyobjs:
            m0 = o.data.materials[0] if o.data.materials else None
            if m0 is None: continue
            b_ = m0.node_tree.nodes.get("Principled BSDF") if m0.node_tree else None
            frosted = b_ is not None and b_.inputs["Transmission Weight"].default_value > 0.5
            if frosted:                       # translucent caps glow from below
                m1 = m0.copy(); b1 = m1.node_tree.nodes.get("Principled BSDF")
                b1.inputs["Emission Color"].default_value = (1, 0.12, 0.06, 1); b1.inputs["Emission Strength"].default_value = 1.2
                o.data.materials[0] = m1
            else:
                o.data.materials[0] = SIL_R if "SIL_R" in globals() else LIT_R
        for o in scn.objects:
            if o.name.startswith("kled") and o.type == "MESH": o.data.materials[0] = LED_R
r.resolution_percentage = PCT
r.engine = "CYCLES"; scn.cycles.device = "CPU"; scn.cycles.samples = SAMPLES
scn.cycles.use_denoising = True; scn.cycles.max_bounces = 8
scn.cycles.sample_clamp_indirect = 3   # kills fireflies on metal
scn.view_settings.view_transform = "AgX"; scn.view_settings.look = "AgX - Medium High Contrast"
r.filepath = os.path.join(OUT, f"pulse3_{THEME}_{SHOT}.png")
bpy.ops.render.render(write_still=True)
