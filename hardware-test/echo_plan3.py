# ECHO v3 plan: wedge desk with wooden cheeks, two-tone plate, LED-slot faders, keycaps. python3 echo_plan3.py
import math
from colors import FAMILIES, BRAND_RED
ACC = FAMILIES["delay"][1]
S, W, H = 4.5, 200, 124
X = lambda x: (x + W / 2) * S
Y = lambda y: (H / 2 - y) * S
o = []; a = o.append
def t(s, x, y, size, anchor="middle", fill="#111", font="Space Mono", w=700, rot=0):
    tr = f' transform="rotate({rot} {X(x):.1f} {Y(y):.1f})"' if rot else ""
    a(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" font-family="{font}" font-weight="{w}" font-size="{size*S:.1f}" text-anchor="{anchor}" dominant-baseline="central" fill="{fill}" letter-spacing=".5"{tr}>{s}</text>')
def rr(x0, y0, x1, y1, r, fill, extra=""):
    a(f'<rect x="{X(x0):.1f}" y="{Y(y1):.1f}" width="{(x1-x0)*S:.1f}" height="{(y1-y0)*S:.1f}" rx="{r*S:.1f}" fill="{fill}" {extra}/>')
def circ(x, y, r, fill, extra=""): a(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r*S:.1f}" fill="{fill}" {extra}/>')

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1.5" dy="3" stdDeviation="2" flood-opacity=".45"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="oak" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#b8834f"/><stop offset=".5" stop-color="#d4a46e"/><stop offset="1" stop-color="#b07a46"/></linearGradient>
<linearGradient id="al" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dcdddf"/><stop offset="1" stop-color="#c4c5c8"/></linearGradient>
<linearGradient id="key" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e4e4e1"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')

# wooden cheeks + aluminium top plate
rr(-100, -62, -91, 62, 3, "url(#oak)"); rr(91, -62, 100, 62, 3, "url(#oak)")
for x0 in (-99, -96, -93.5, 93, 95.5, 98):
    a(f'<line x1="{X(x0)}" y1="{Y(60)}" x2="{X(x0+0.6)}" y2="{Y(-60)}" stroke="#8a5a30" stroke-opacity=".35" stroke-width="1"/>')
rr(-91, -62, 91, 62, 1.5, "url(#al)")
for sx, sy in ((-86, 56), (86, 56), (-86, -56), (86, -56)):
    circ(sx, sy, 1.8, "#9a9b9e", 'stroke="#0003"'); a(f'<path d="M{X(sx-1)},{Y(sy)} h{2*S} M{X(sx)},{Y(sy-1)} v{2*S}" stroke="#555" stroke-width="1.2"/>')

# rear rail: I/O jacks + family-coloured knurled knobs (filter)
for k, lbl in enumerate(("IN", "OUT")):
    jx = -70 + k * 14; circ(jx, 53, 3, "#b9babd", 'stroke="#777" filter="url(#sh)"'); circ(jx, 53, 1.4, "#111"); t(lbl, jx, 47.5, 1.8)
for k, (lbl, ang) in enumerate((("LOW CUT", -50), ("HIGH CUT", 70))):
    kx = 18 + k * 20
    for i in range(9):
        tt = math.radians(-135 + 270 * i / 8)
        a(f'<line x1="{X(kx+math.sin(tt)*5.6):.1f}" y1="{Y(53+math.cos(tt)*5.6):.1f}" x2="{X(kx+math.sin(tt)*6.8):.1f}" y2="{Y(53+math.cos(tt)*6.8):.1f}" stroke="#333" stroke-width=".8"/>')
    circ(kx, 53, 4.2, ACC, 'filter="url(#sh)"')
    for q in range(0, 360, 15):
        tq = math.radians(q); a(f'<line x1="{X(kx+math.sin(tq)*3.6):.1f}" y1="{Y(53+math.cos(tq)*3.6):.1f}" x2="{X(kx+math.sin(tq)*4.2):.1f}" y2="{Y(53+math.cos(tq)*4.2):.1f}" stroke="#0004" stroke-width=".8"/>')
    an = math.radians(ang); a(f'<line x1="{X(kx)}" y1="{Y(53)}" x2="{X(kx+math.sin(an)*3)}" y2="{Y(53+math.cos(an)*3)}" stroke="#fff" stroke-width="2" stroke-linecap="round"/>')
    t(lbl, kx, 45.5, 1.8)

# black inset panel with family pinstripe
rr(-86, -54, 46, 41, 2.5, "#141415")
rr(-86, 39.6, 46, 41, 0.4, ACC)

# echo-tap LED strip (the display): repeats decaying in time
t("REPEATS", -80, 34.5, 1.8, "start", "#8a8a88")
for i in range(28):
    lx = -56 + i * 3.6
    rr(lx - 1.1, 33.6, lx + 1.1, 35.4, 0.3, "#2a0c0c")
taps = [0, 5, 10, 15, 20, 25]
for n, tp in enumerate(taps):
    lx = -56 + tp * 3.6; al = 0.85 ** (n * 1.5)
    rr(lx - 1.1, 33.6, lx + 1.1, 35.4, 0.3, BRAND_RED, f'opacity="{al:.2f}" filter="url(#glow)"')

# keys column: ping-pong / mono / free (keycaps with LED)
def key(x, y, w, h, fill, legend, led=None, lfill="#111"):
    rr(x - w / 2 - 0.6, y - h / 2 - 0.6, x + w / 2 + 0.6, y + h / 2 + 0.6, 1.4, "#000")
    rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 1.3, fill, 'filter="url(#sh)"')
    t(legend, x, y, 1.9, fill=lfill)
    if led is not None: rr(x - 1.6, y + h / 2 + 1.8, x + 1.6, y + h / 2 + 2.8, 0.3, BRAND_RED if led else "#3a1212", 'filter="url(#glow)"' if led else "")
key(-78, 16, 10, 10, ACC, "P-P", True, "#fff"); key(-66, 16, 10, 10, "#262628", "MONO", False, "#bbb")
key(-78, -12, 10, 10, "#262628", "FREE", False, "#bbb"); key(-66, -12, 10, 10, ACC, "SYNC", True, "#fff")
t("STEREO", -72, 6, 1.7, fill="#8a8a88"); t("TIME MODE", -72, -22, 1.7, fill="#8a8a88")

# three LED-slot faders: TIME, FEEDBACK, MIX
for k, (lbl, val, txt) in enumerate((("TIME", 0.42, "350 MS"), ("FEEDBACK", 0.55, "40 %"), ("MIX", 0.25, "25 %"))):
    fy = 18 - k * 23
    t(lbl, -54, fy + 5.2, 2.0, "start", "#d0d0ce"); t(txt, 40, fy + 5.2, 2.6, "end", BRAND_RED, "Doto", 900)
    rr(-54, fy - 1.3, 40, fy + 1.3, 1.2, "#000", 'stroke="#2b2b2d"')
    rr(-53, fy - 0.45, -53 + 92 * val, fy + 0.45, 0.4, BRAND_RED, 'opacity=".85" filter="url(#glow)"')    # lit travel
    for i in range(11): a(f'<line x1="{X(-54+9.4*i)}" y1="{Y(fy-3)}" x2="{X(-54+9.4*i)}" y2="{Y(fy-4.2)}" stroke="#55555a" stroke-width="1"/>')
    cx = -54 + 94 * val
    rr(cx - 3, fy - 4.2, cx + 3, fy + 4.2, 1, ACC, 'filter="url(#sh)"'); rr(cx - 0.4, fy - 3.4, cx + 0.4, fy + 3.4, 0.2, "#fff")

# right: SYNC division keycaps (2 x 3), active one lit
divs = ["1/2", "1/4", "1/8", "1/8D", "1/8T", "1/16"]
t("DIVISION", 70, 33, 1.9, fill="#333")
for i, d in enumerate(divs):
    kx, ky = 58 + (i % 3) * 12.5, 20 - (i // 3) * 15
    active = d == "1/8"
    rr(kx - 5.4, ky - 5.4, kx + 5.4, ky + 5.4, 1.4, "#9fa0a3")
    rr(kx - 5, ky - 5, kx + 5, ky + 5, 1.3, "url(#key)", 'filter="url(#sh)"')
    t(d, kx, ky, 2.1, fill=ACC if active else "#222")
    rr(kx - 1.6, ky + 6.6, kx + 1.6, ky + 7.4, 0.3, BRAND_RED if active else "#c9a9a9", 'filter="url(#glow)"' if active else "")

# identity
t("ECHO", 54, -28, 8, "start", "#111", "Doto", 900)
t("TAPE-STYLE DELAY / EC-1", 54, -36, 1.8, "start", "#555")
rr(54, -41.4, 88, -40.6, 0.3, ACC)
circ(86, -28, 0.9, BRAND_RED)
a("</svg>")
open("out/echo_plan3.svg", "w").write("\n".join(o))
