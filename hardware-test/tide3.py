# TIDE — wavetable synth (dynamics, orange), proposal 1 "module stack" from wall_plan.py (mm, same coords):
# graphite grille block (meters behind holes) over a white body, orange anodized side fin with the LIMIT jewel,
# meter-source keys on the right edge. Shared knob/key parts. python tide3.py -- alu front|hero SAMPLES PCT
import os, sys, math
HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "tide3.py")))
sys.path.insert(0, HERE)
SRC = open(os.path.join(HERE, "pulse3.py")).read()
exec(SRC[:SRC.index("# ================= body")])            # args, materials, helpers (prism, text, cutter...)
from colors import FAMILIES
def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)
ACC = lin("#e0322b")                       # instrument red
IW = mat("iw", (0.9, 0.9, 0.9), rough=0.5)
WHITE = plast("whitebody", (0.80, 0.80, 0.78), 0.55)
GRAPH = anod("graphite", (0.055, 0.056, 0.06), 0.45)
FIN = anod("fin", ACC, 0.42)
LED_DIM = mat("leddim", (0.02, 0.02, 0.022), rough=0.7)
LED_WH = mat("ledwh", (0.3, 0.3, 0.3), emit=(1, 0.93, 0.85), es=6)
LED_RD = mat("ledrd", (0.05, 0, 0), emit=(1, 0.0, 0.0), es=1.6)   # low strength keeps it red (AgX bleaches strong emission)
SEG_ON = mat("segon2", (0, 0, 0), emit=(1, 0.0, 0.0), es=2.5)

def frost(name, tint): return micro(mat(name, tint, rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)
def frost(name, tint): return micro(mat(name, tint, rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)

T = 30; TOPZ = T
Y0, Y1 = -86, 78
LGT = (0.86, 0.86, 0.84); GRY = (0.16, 0.16, 0.17); BLK = (0.025, 0.025, 0.028)
GR_TAB = plast("tabg", (0.05, 0.05, 0.055), 0.45); RD_TAB = plast("tabr", ACC, 0.45)
NP = plast("plate", (0.84, 0.84, 0.82), 0.5)
CAPM = anod("capred", ACC, 0.42)                             # red anodized metal: the POSITION fader caps
ENVCAP = plast("envcap", (0.80, 0.80, 0.78), 0.45)
def screw(sx, sy, z):
    prism("screw", circ(1.7, 32), z, z + 0.3, [CHROME], sx, sy, chamfer=0.15, cseg=2)
    for rot in (0, 90):
        c = prism("cross", [(-0.95, -0.17), (0.95, -0.17), (0.95, 0.17), (-0.95, 0.17)], z + 0.25, z + 0.32, [GASKET], sx, sy, smooth=False); c.rotation_euler.z = math.radians(rot)
def strip(x0, w, name, tab, num):
    prism("tab", rrect(10, 12, 1.2), T - 14, T - 5, [tab], x0 + 10, Y1 + 1, chamfer=0.4, cseg=2)
    bd = prism("body", rrect(w, Y1 - Y0, 4, 16), 0, T, [WHITE, POLISH], x0 + w / 2, (Y0 + Y1) / 2, chamfer=0.6, cseg=2)
    prism("plate", rrect(w - 6, 13, 1.6), T, T + 1.0, [NP, POLISH], x0 + w / 2, 68.5, chamfer=0.25, cseg=2)
    text(name, x0 + 5.5, 68.5, T + 1.01, 4.2, INK, "Doto.ttf", "LEFT"); text(num, x0 + w - 5.5, 68.5, T + 1.01, 1.8, INK, al="RIGHT")
    screw(x0 + 3.6, Y0 + 3.6, T); screw(x0 + w - 3.6, Y0 + 3.6, T)
    for fx in (x0 + 8, x0 + w - 8):
        for fy in (Y0 + 8, Y1 - 8): prism("foot", circ(3, 32), -0.9, 0.2, [RUB], fx, fy, chamfer=0.3, cseg=2)
    return bd
KEYLIT = mat("keylit", (0.05, 0, 0), emit=(1, 0.03, 0.02), es=3)
KEYOFF = mat("keyoff", (0.03, 0.03, 0.03), rough=0.6)
def fkey(x, y, s, on=False, w=7.4):                          # frosted translucent key, backlit red when on
    prism("btnbase", rrect(w - 1, 6.6, 0.8), T - 0.6, T - 0.4, [KEYLIT if on else KEYOFF], x, y)
    prism("fkey", rrect(w, 7.6, 1.2), T - 0.5, T + 2.2, [frost("fk" + ("on" if on else ""), (1.0, 0.45, 0.4) if on else (0.92, 0.92, 0.92))], x, y, chamfer=0.6, cseg=3)
    text(s, x, y, T + 2.21, 1.6, mat("kred", RED, rough=0.5) if on else INK)
def fader(x, y0, y1, v, m, cw=10, ch=7, h=7):
    prism("slot", rrect(2.2, y1 - y0, 1.1), T - 0.6, T + 0.02, [GASKET], x, (y0 + y1) / 2)
    y = y0 + (y1 - y0) * v
    prism("fcap", rrect(cw, ch, 1.3), T + 0.6, T + h, [m, POLISH], x, y, chamfer=0.7, cseg=3)
    prism("groove", rrect(cw - 3, 0.45, 0.2), T + h - 0.05, T + h + 0.05, [GASKET], x, y, smooth=False)
def screen(x0, y0, x1, y1):
    prism("swell", rrect(x1 - x0 + 1, y1 - y0 + 1, 1.4), T - 0.5, T + 0.05, [GASKET], (x0 + x1) / 2, (y0 + y1) / 2)
    prism("screen", rrect(x1 - x0, y1 - y0, 1.2), T - 0.4, T + 0.1, [DISP], (x0 + x1) / 2, (y0 + y1) / 2, chamfer=0.2, cseg=2)
def dot(x, y, on, red=False, s=0.9):
    prism("tap", rrect(s, s, 0.15), T + 0.1, T + 0.22, [(LED_RD if red else LED_WH) if on else LED_DIM], x, y, smooth=False)
LED_WH = mat("ledwh2", (0.3, 0.3, 0.3), emit=(1, 0.93, 0.85), es=3)
def wavescreen(x0, y0, x1, y1, pos, bank):
    screen(x0, y0, x1, y1); rows = 6
    for r in range(rows):
        m = r / (rows - 1); by = y0 + 3 + r * (y1 - y0 - 6) / rows; bx = x0 + 2 + r * 1.2
        for i in range(24):
            p = i / 23; sw = (2 * p - 1) if bank == 0 else (1 if p < 0.5 else -1) * (1 - m) + m * math.sin(6 * math.pi * p) * 0.6
            v = (1 - m) * math.sin(2 * math.pi * p) + m * sw if bank == 0 else sw
            cur = abs(m - pos) < 0.11
            if cur or i % 2 == 0: dot(bx + p * (x1 - x0 - 10), by + 2.4 + v * 2.0, True, cur)
exec(open(os.path.join(HERE, "hwkit.py")).read().split("def key(")[0].split("def knob(")[1].join(["def knob(", ""]))   # knob part only
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, T + 0.01, 1.9, INK); o.rotation_euler.z = -tt

xs = []; x = -180
for w_ in (46, 46, 40, 46, 76, 46, 40): xs.append(x); x += w_ + 3
def numbers(kx, ky, labels):
    for i, s in enumerate(labels):
        if not s: continue
        tt = math.radians(-135 + 27 * i)
        o = text(s, kx + math.sin(tt) * 11, ky + math.cos(tt) * 11, T + 0.01, 1.9, INK); o.rotation_euler.z = -tt
def K(kx, ky, col, lbl, val, nums=None, metal=False):
    knob(kx, ky, col, INK if col == LGT else IW, lbl, -135 + 270 * val, metal)
    if nums:
        numbers(kx, ky, nums); TEXTS[-1 - sum(1 for s in nums if s)].location.y -= 3.8 * U
# OSC A / B
for k, (lbl, bank, pos, semi) in enumerate((("OSC A", 0, 0.6, 0.5), ("OSC B", 2, 0.3, 0.62))):
    x0 = xs[k]; strip(x0, 46, lbl, RD_TAB, f"0{k+1}")
    wavescreen(x0 + 4, 40, x0 + 42, 57, pos, bank)
    for i, s in enumerate("BHVCD"): fkey(x0 + 6.2 + i * 8.4, 32, s, i == bank)
    K(x0 + 23, 2, ACC, "POSITION", pos, ["0", "", "", "", "", "", "", "", "", "", "1"], metal=True)   # red anodized metal
    K(x0 + 12, -40, LGT, "LEVEL", 0.8)
    K(x0 + 34, -40, GRY, "SEMI", semi, ["-24", "", "", "", "", "", "", "", "", "", "+24"])
# VOICE
x0 = xs[2]; strip(x0, 40, "VOICE", GR_TAB, "03"); cx = x0 + 20
screen(x0 + 6, 44, x0 + 34, 56); text("UNI 4", cx, 50, T + 0.11, 3.2, SEG_ON, "Doto.ttf")
for j, (l, c, v) in enumerate((("UNISON", LGT, 0.4), ("DETUNE", LGT, 0.3), ("SPREAD", GRY, 0.6), ("NOISE", BLK, 0.1))):
    K(cx, 28 - j * 26, c, l, v)
# FILTER
x0 = xs[3]; strip(x0, 46, "FILTER", GR_TAB, "04"); cx = x0 + 23
for i, s in enumerate(("LP", "BP", "HP")): fkey(cx - 11 + i * 11, 54, s, i == 0, 9.6)
screen(x0 + 4, 36, x0 + 42, 47)
for i in range(30):
    p = i / 29; g = 1 / (1 + (p / 0.55) ** 8) + 0.5 * math.exp(-((p - 0.55) / 0.05) ** 2)
    dot(x0 + 6 + p * 34, 38 + min(g, 1.4) * 5.6, True, i in (15, 16, 17))
K(cx, 16, ACC, "CUTOFF", 0.55, ["20", "", "", "", "", "1K", "", "", "", "", "20K"])
K(cx - 11, -22, LGT, "RES", 0.3); K(cx + 11, -22, GRY, "ENV", 0.6)
K(cx, -56, BLK, "KEY TRK", 0.5)
# ENV: amp + filter ADSR as knob rows, each with its dot envelope
x0 = xs[4]; strip(x0, 76, "ENV", GR_TAB, "05")
for h, (name, vals) in enumerate((("AMP", (0.05, 0.4, 0.8, 0.35)), ("FILTER", (0.1, 0.5, 0.3, 0.4)))):
    hx = x0 + 3 + h * 36
    screen(hx + 1, 42, hx + 34, 56); a_, d_, s_, r_ = vals
    pts = [(0, 0), (a_ * 8 + 1, 1), (a_ * 8 + 1 + d_ * 9, s_), (23, s_), (23 + r_ * 10, 0)]
    for i in range(30):
        u = i / 29 * pts[-1][0]
        for (u0, v0), (u1, v1) in zip(pts, pts[1:]):
            if u0 <= u <= u1: v = v0 + (v1 - v0) * (u - u0) / max(u1 - u0, 1e-6); break
        dot(hx + 3 + u, 44 + v * 9.5, True, h == 0)
for r, (name, vals, col) in enumerate((("AMP", (0.05, 0.4, 0.8, 0.35), LGT), ("FILTER", (0.1, 0.5, 0.3, 0.4), GRY))):
    y = 14 - r * 48
    text(name, x0 + 38, y + 14, T + 0.01, 1.8, INK)
    for i, (l, v) in enumerate(zip("ADSR", vals)): K(x0 + 11.5 + i * 17.7, y, col, l, v)
# LFO
x0 = xs[5]; strip(x0, 46, "LFO", GR_TAB, "06"); cx = x0 + 23
for i, s in enumerate(("SIN", "TRI", "SAW", "SQR", "RND")): fkey(x0 + 6.2 + i * 8.4, 54, s, i == 0)
K(cx, 30, ACC, "RATE", 0.45, ["0.1", "", "", "", "", "2", "", "", "", "", "20"])
K(cx - 11, -2, LGT, "> POS", 0.6); K(cx + 11, -2, LGT, "> CUT", 0.3)
screen(x0 + 4, -30, x0 + 42, -20); text("PITCH", cx, -25, T + 0.11, 3.0, SEG_ON, "Doto.ttf")
fkey(x0 + 8, -38, "<"); fkey(x0 + 38, -38, ">"); text("ROUTE", cx, -38, T + 0.01, 1.8, INK)
K(cx, -60, BLK, "AMOUNT", 0.5)
# OUT
x0 = xs[6]; obody = strip(x0, 40, "OUT", GR_TAB, "07"); cx = x0 + 20
screen(cx - 7, 4, cx + 7, 57)
for r in range(16):
    for c in range(2): dot(cx - 2.5 + c * 5, 7 + r * 3.2, r < 11, False, 1.6)
K(cx, -16, ACC, "VOLUME", 0.7, ["-INF", "", "", "", "", "-12", "", "", "", "", "0"])
# AUDITION: frosted round button with a backlit sine icon (shared rule)
HOLES = bpy.data.collections.new("holes"); scn.collection.children.link(HOLES)
h_ = prism("hole", circ(7.75, 128), T - 3.0, T + 2, [], cx, -58, smooth=False)
bpy.context.collection.objects.unlink(h_); HOLES.objects.link(h_); h_.hide_render = True; h_.hide_viewport = True
hb = obody.modifiers.new("holes", "BOOLEAN"); hb.operand_type = "COLLECTION"; hb.collection = HOLES; hb.solver = "EXACT"
obody.modifiers.move(len(obody.modifiers) - 1, 0)
prism("btnbase", circ(7.7, 128), T - 2.9, T - 2.7, [mat("obase", (0.8, 0.7, 0.68), rough=0.6, emit=(1, 0.6, 0.55), es=0.5)], cx, -58)
ICON = mat("oicon", (0.05, 0, 0), emit=(1, 0.0, 0.0), es=10)
for i in range(13):
    p = i / 12; prism("btnsym", rrect(0.9, 0.9, 0.15), T - 2.7, T - 2.3, [ICON], cx - 4.8 + p * 9.6, -58 + math.sin(2 * math.pi * p) * 2.2, smooth=False)
prism("obtn", circ(7.6, 128), T - 2.0, T + 2.6, [frost("ofrost", (1.0, 0.55, 0.5))], cx, -58, chamfer=0.9, cseg=4)
text("AUDITION", cx, -70.5, T + 0.01, 1.8, INK)

# ---- studio from pulse3 (portrait frame for the front shot) ----
REST = SRC[SRC.index("# ================= studio"):].replace("pulse3_", "tide3_")
REST = REST.replace("cam.data.lens = 120; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 1800, 1120",
                    "cam.data.lens = 75; cam.location = (0, -0.035, 0.95)\n    r.resolution_x, r.resolution_y = 2000, 1100").replace("cam.data.lens = 90;", "cam.data.lens = 58;")
BTN_MATS = []
exec(REST)
