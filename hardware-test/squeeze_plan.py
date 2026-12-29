# SQUEEZE plan: leveling-amp structure (centre VU, two main knobs either side) in the SoundWave system.
# Same body (200x124, glass top) and parts as PULSE/ECHO. python3 squeeze_plan.py -> out/squeeze_plan.svg
import math
from colors import FAMILIES, BRAND_RED
ACC = FAMILIES["dynamics"][1]
S, W, H = 4.5, 200, 124
X = lambda x: (x + W / 2) * S
Y = lambda y: (H / 2 - y) * S
o = []; a = o.append
def t(s, x, y, size, anchor="middle", fill="#111", font="Space Mono", w=700, rot=0):
    tr = f' transform="rotate({rot:.1f} {X(x):.1f} {Y(y):.1f})"' if rot else ""
    a(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" font-family="{font}" font-weight="{w}" font-size="{size*S:.1f}" text-anchor="{anchor}" dominant-baseline="central" fill="{fill}" letter-spacing=".5"{tr}>{s}</text>')
def rr(x0, y0, x1, y1, r, fill, extra=""):
    a(f'<rect x="{X(x0):.1f}" y="{Y(y1):.1f}" width="{(x1-x0)*S:.1f}" height="{(y1-y0)*S:.1f}" rx="{r*S:.1f}" fill="{fill}" {extra}/>')
def circ(x, y, r, fill, extra=""): a(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r*S:.1f}" fill="{fill}" {extra}/>')
def line(x0, y0, x1, y1, col, w): a(f'<line x1="{X(x0):.1f}" y1="{Y(y0):.1f}" x2="{X(x1):.1f}" y2="{Y(y1):.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')

def knob(x, y, col, ind, lbl, val, nums=None):           # PULSE knob: r 5.6 skirt, printed 270° scale
    for i in range(11):
        tt = math.radians(-135 + 27 * i); L = 1.3 if i % 5 == 0 else 0.7
        line(x + math.sin(tt) * 7.4, y + math.cos(tt) * 7.4, x + math.sin(tt) * (7.4 + L), y + math.cos(tt) * (7.4 + L), "#222", 1)
        if nums: t(nums[i], x + math.sin(tt) * 11, y + math.cos(tt) * 11, 1.9, rot=math.degrees(tt))
    circ(x, y, 5.6, col, 'filter="url(#sh)"'); circ(x, y, 5.25, col, 'stroke="#0002"')
    an = math.radians(-135 + 270 * val)
    line(x + math.sin(an) * 1.4, y + math.cos(an) * 1.4, x + math.sin(an) * 4.3, y + math.cos(an) * 4.3, ind, 2.6)
    t(lbl, x, y - (14 if nums else 11.2), 2.2)
def key(x, y, fill, legend, led=None, lbl=None, lfill="#222"):   # PULSE key: 11.5 mm
    rr(x - 6.1, y - 6.1, x + 6.1, y + 6.1, 2.2, "#111")
    rr(x - 5.75, y - 5.75, x + 5.75, y + 5.75, 1.9, fill, 'filter="url(#sh)"')
    t(legend, x, y, 2.3, fill=lfill)
    if led is not None: circ(x + 4.6, y + 7.6, 0.75, BRAND_RED if led else "#3a3a3a", 'filter="url(#glow)"' if led else "")
    if lbl: t(lbl, x, y - 8.7, 2.2)

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="face" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1514"/><stop offset="1" stop-color="#0b0909"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
rr(-100, -62, 100, 62, 9, "#d4d5d7"); rr(-98.7, -60.7, 98.7, 60.7, 7.7, "#e9e9e7")   # frame + glass

# identity (top-left), mode label top-right like the reference's two corners
t("SQUEEZE", -92, 50, 8.5, "start", font="Doto", w=900)
t("COMPRESSOR  /  SQ-1", -92, 42.5, 2.2, "start", "#444")
rr(-92, 39.2, -62, 40.1, 0.3, ACC)
circ(-35, 51.5, 0.9, BRAND_RED)

# ---- centre: gain-reduction VU (smoked window, our display part, big) ----
VX, VY, VW, VH = 0, 22, 74, 40
rr(VX - VW / 2 - 0.6, VY - VH / 2 - 0.6, VX + VW / 2 + 0.6, VY + VH / 2 + 0.6, 1.6, "#0a0a0a")
rr(VX - VW / 2, VY - VH / 2, VX + VW / 2, VY + VH / 2, 1.4, "url(#face)")
px, py, R = VX, VY - 15, 27                          # needle pivot below the window edge
scale = [(-20, "20"), (-10, "10"), (-7, "7"), (-5, "5"), (-3, "3"), (-2, "2"), (-1, "1"), (0, "0")]
def ang(db): return math.radians(-48 + 96 * (1 - (-db / 20) ** 0.55))   # gentle VU-ish law
for i in range(41):                                   # dot-matrix arc (LED language)
    th = math.radians(-48 + 96 * i / 40)
    circ(px + math.sin(th) * R, py + math.cos(th) * R, 0.45, BRAND_RED if i > 33 else "#6d6763")
for db, s in scale:
    th = ang(db)
    line(px + math.sin(th) * (R + 1.4), py + math.cos(th) * (R + 1.4), px + math.sin(th) * (R + 3), py + math.cos(th) * (R + 3), "#cfc9c4", 1.4)
    t(s, px + math.sin(th) * (R + 5.2), py + math.cos(th) * (R + 5.2), 2.0, fill="#cfc9c4", rot=math.degrees(th))
t("GAIN REDUCTION  dB", VX, VY - 6, 1.9, fill="#8f8984")
gr = ang(-6)                                          # needle at -6 dB
line(px, py, px + math.sin(gr) * (R + 2), py + math.cos(gr) * (R + 2), BRAND_RED, 2.2)
a(f'<g filter="url(#glow)">'); line(px + math.sin(gr) * 8, py + math.cos(gr) * 8, px + math.sin(gr) * (R + 2), py + math.cos(gr) * (R + 2), BRAND_RED, 1.2); a('</g>')

# ---- main knobs either side of the meter, with numbered scales ----
nums = [str(n) for n in range(0, 101, 10)]
knob(-58, 18, ACC, "#fff", "THRESHOLD", 0.55, nums)
knob(58, 18, "#e3e3e0", "#111", "GAIN", 0.3, nums)

# ---- response block under the meter ----
knob(-12, -26, "#55565a", "#fff", "ATTACK", 0.3)
knob(12, -26, "#0d0d0f", "#fff", "RELEASE", 0.45)
line(-22, -44.5, 22, -44.5, "#999", 1); t("RESPONSE", 0, -47.5, 2.0, fill="#666")

# ---- left: ratio keys (the mode corner) ----
for i, r in enumerate(["2:1", "4:1", "8:1", "20:1"]):
    key(-84 + (i % 2) * 15, -16 - (i // 2) * 21, "#f1f1ee", r, r == "4:1")
t("RATIO", -76.5, -47.5, 2.0, fill="#666")

# ---- right: output corner, MIX + meter source keys ----
knob(84, -16, "#e3e3e0", "#111", "MIX", 0.75)
for i, (m, on) in enumerate((("GR", True), ("IN", False), ("OUT", False))):
    key(46 + i * 15 - 15, -37, "#f1f1ee", m, on)
t("METER", 46, -47.5, 2.0, fill="#666")
a("</svg>")
open("out/squeeze_plan.svg", "w").write("\n".join(o))
