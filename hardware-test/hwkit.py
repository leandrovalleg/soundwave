# Shared hardware parts: identical geometry on every SoundWave device. exec()'d after pulse3.py's body section.
from colors import FAMILIES
def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)
IW = mat("iw", (0.9, 0.9, 0.9), rough=0.5)

# ---- shared components (identical geometry to PULSE) ----
def knob(kx, ky, col, ind, lbl, ang, metal=False, ticks=None):   # metal=True: same form in anodized metal; ticks: detent angles (deg) instead of the 11-step scale
    cutter(circ(6.3, 64), kx, ky)
    prism("seat", circ(6.25, 64), T - 2, T + 0.15, [CHROME], kx, ky, chamfer=0.15)
    am = micro(mat("kn_" + lbl, col, metal=1, rough=0.4), 1600, 0.08, 0.04) if metal else micro(mat("kn_" + lbl, col, rough=0.42, coat=0.15, coat_r=0.3), 900, 0.1, 0.04)
    prism("skirt", knurl_pts(5.6, 0.22, 120), T + 0.15, T + 6.5, [am], kx, ky)
    prism("cap", circ(5.25, 96), T + 6.5, T + 8.2, [am], kx, ky, chamfer=0.5, cseg=3)
    i = prism("ind", [(-0.3, 1.4), (0.3, 1.4), (0.3, 4.3), (-0.3, 4.3)], T + 8.2, T + 8.23, [ind], kx, ky, smooth=False)
    i.rotation_euler.z = -math.radians(ang)
    for n, a_ in enumerate(ticks if ticks else [-135 + 27 * n for n in range(11)]):
        tt = math.radians(a_); L = 1.3 if ticks or n in (0, 5, 10) else 0.7; rr = 7.4
        tk = prism("tick", [(-0.13, rr), (0.13, rr), (0.13, rr + L), (-0.13, rr + L)], TOPZ, TOPZ + 0.01, [INK], kx, ky, smooth=False)
        tk.rotation_euler.z = -tt
    text(lbl, kx, ky - 11.2, TOPZ + 0.01, 2.2, INK)

def key(x, y, m, lbl, legend=None, legend_m=None, led=None, s=1.0):   # s scales the key (small secondary keys)
    cutter(rrect(12.2 * s, 12.2 * s, 2.2 * s), x, y)
    prism("btn", rrect(11.5 * s, 11.5 * s, 1.9 * s), T - 2, T + 1.6, [m], x, y, chamfer=0.8 * s, cseg=3)
    prism("btnbase", rrect(11.3 * s, 11.3 * s, 1.8 * s), T - 2.3, T - 2.1, [mat("diff", (0.9, 0.9, 0.9), rough=0.7)], x, y)
    if legend: text(legend, x, y, T + 1.62, 2.4 * s, legend_m).name = "btnleg"   # moves with the key in layer_pressed
    if led is not None:
        prism("kled", circ(0.75, 24), TOPZ, TOPZ + 0.03, [LED_R if led else LED_OFF], x + 4.6 * s, y + 7.6 * s, smooth=False)
    if lbl: text(lbl, x, y - 8.7 * s, TOPZ + 0.01, 2.2, INK)

def window(cx, cy, w, h):
    cutter(rrect(w + 0.6, h + 0.6, 1.4), cx, cy)
    prism("dispwell", rrect(w + 0.6, h + 0.6, 1.4), T - 2.5, T - 0.6, [GASKET], cx, cy)
    prism("disp", rrect(w, h, 1.2), T - 0.8, T - 0.15, [DISP], cx, cy, chamfer=0.2, cseg=2)

def frost(name, tint): return micro(mat(name, tint, rough=0.38, trans=1.0, ior=1.49), 600, 0.15, 0.05)

def side_wheel(m, lbl, WX=W / 2 - 5, WY=-2.5, WR=12):     # same part as PULSE's volume wheel
    cutter(rrect(7.4, 26.5, 1.5), WX, WY, z0=-5, z1=40)
    fc = frame.modifiers.new("slot", "BOOLEAN"); fc.object = CUT.objects[-1]; fc.solver = "EXACT"
    frame.modifiers.move(len(frame.modifiers) - 1, 0)
    wh = prism("wheel", knurl_soft(WR, 0.3, 90), -3, 3, [m], chamfer=0.4)
    wh.rotation_euler = (0, math.radians(90), 0); wh.location = (WX * U, WY * U, (T - 9) * U)
    prism("wslotfloor", rrect(7.2, 26, 1.4), 2, 2.1, [GASKET], WX, WY)
    text(lbl, WX, WY + 15.5, TOPZ + 0.01, 2.0, INK)

def finish(name):   # rest of PULSE: glass booleans, side I/O, feet, sanity, studio, render
    REST = SRC[SRC.index("# ================= glass booleans"):]
    REST = REST.replace('print("GRILLE"', '#print("GRILLE"').replace("pulse3_", name + "_")
    REST = REST.replace('("ind", "t_120.0", "t_VOICE")', 'HIDE')
    exec(REST, globals())
