# Flat vector plan of PULSE, same layout (mm) as pulse.py. python3 plan.py [alu|graphite]
import sys, math, random
THEME = sys.argv[1] if len(sys.argv) > 1 else "alu"
S, W, H = 3, 300, 186
RED = "#d71921"
if THEME == "graphite":
    body, body2, ink, pad, caps, lcd = "#2b2c2e", "#222325", "#c9c9c6", "#1c1c1d", ["#d8d8d4", "#4a4a4d", "#8b8d91", RED], "#0b0b0c"
else:
    body, body2, ink, pad, caps, lcd = "#d9d9d6", "#c9c9c6", "#111", "#ecece9", ["#f2f2ef", "#76787c", "#1a1a1c", RED], "#0b0b0c"

X = lambda x: (x + W / 2) * S
Y = lambda y: (H / 2 - y) * S
out = []
a = out.append
def txt(s, x, y, size, anchor="middle", font="Space Mono", weight=700, fill=None, rot=0):
    tr = f' transform="rotate({rot} {X(x)} {Y(y)})"' if rot else ""
    a(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" font-family="{font}" font-weight="{weight}" font-size="{size*S:.1f}" '
      f'text-anchor="{anchor}" dominant-baseline="central" fill="{fill or ink}" letter-spacing="0.4"{tr}>{s}</text>')

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a(f'''<defs>
<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{body}"/><stop offset="1" stop-color="{body2}"/></linearGradient>
<pattern id="br" width="900" height="2" patternUnits="userSpaceOnUse"><rect width="900" height="1" fill="#fff" opacity=".05"/></pattern>
<radialGradient id="kn"><stop offset=".7" stop-color="#000" stop-opacity=".0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></radialGradient>
<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="1.6" flood-opacity=".35"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>''')
a(f'<rect width="{W*S}" height="{H*S}" rx="{4*S}" fill="url(#g)"/><rect width="{W*S}" height="{H*S}" rx="{4*S}" fill="url(#br)"/>')
a(f'<rect x="1.5" y="1.5" width="{W*S-3}" height="{H*S-3}" rx="{4*S}" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1.5"/>')
for sx in (-1, 1):
    for sy in (-1, 1):
        cx, cy = X(sx * (W / 2 - 7)), Y(sy * (H / 2 - 7))
        a(f'<circle cx="{cx}" cy="{cy}" r="{1.8*S}" fill="#9a9a98" stroke="#0003"/><rect x="{cx-3.6}" y="{cy-0.7}" width="7.2" height="1.4" fill="{ink}" opacity=".7"/>')

Y0 = H / 2 - 22
txt("PULSE", -W / 2 + 14, Y0, 11, "start", "Doto", 900)
txt("SOUNDWAVE / DRUM MACHINE / 8 VOICES", -W / 2 + 14, Y0 - 11, 3.2, "start")

# screen
SX, SY, SW, SH = 28, Y0 - 4, 100, 26
a(f'<rect x="{X(SX-SW/2-2)}" y="{Y(SY+SH/2+2)}" width="{(SW+4)*S}" height="{(SH+4)*S}" rx="{1.5*S}" fill="#050505"/>')
a(f'<rect x="{X(SX-SW/2)}" y="{Y(SY+SH/2)}" width="{SW*S}" height="{SH*S}" fill="{lcd}"/>')
pattern = ["x...x...x...x...", "....x.......x...", "..x...x...x...x.", "x.x.x.x.x.x.x.x.",
           "..............x.", "......x.....x...", "...x.......x....", ".x.....x..x....."]
COLS, ROWS = 44, 10
p = SW / (COLS + 1)
for c in range(COLS):
    for r in range(ROWS):
        px, py = SX - SW / 2 + p * (c + 1), SY - SH / 2 + SH / (ROWS + 1) * (r + 1)
        on = None
        if 0 <= r - 1 < 8 and 4 <= c < 36 and (c - 4) % 2 == 0 and pattern[7 - (r - 1)][(c - 4) // 2] == "x":
            on = RED if (c - 4) // 2 == 4 else "#fff"
        if c < 3 and 3 <= r <= 6: on = RED
        a(f'<circle class="dot" data-c="{c}" data-r="{r}" cx="{X(px):.1f}" cy="{Y(py):.1f}" r="{p*0.32*S:.2f}" fill="{on or "#1d1a1a"}"{" filter=\"url(#glow)\"" if on else ""}/>')
for k, s in enumerate(("120.0 BPM", "SEQ  A-01", "SWING 54%")):
    a(f'<g id="info{k}">'); txt(s, SX + SW / 2 + 6, SY + 7 - 8 * k, 4, "start"); a('</g>')

def knob(x, y, r, cap, ang, kid=""):
    for i in range(11):
        t = math.radians(-135 + 27 * i); rr = r + 2.4; L = 1.4 if i % 5 == 0 else 0.9
        a(f'<line x1="{X(x+math.sin(t)*rr):.1f}" y1="{Y(y+math.cos(t)*rr):.1f}" x2="{X(x+math.sin(t)*(rr+L)):.1f}" '
          f'y2="{Y(y+math.cos(t)*(rr+L)):.1f}" stroke="{ink}" stroke-width="1"/>')
    a(f'<g filter="url(#sh)"><circle cx="{X(x)}" cy="{Y(y)}" r="{r*S}" fill="#bdbdba"/>'
      + "".join(f'<line x1="{X(x+math.sin(math.radians(q))*r*0.9):.1f}" y1="{Y(y+math.cos(math.radians(q))*r*0.9):.1f}" '
                f'x2="{X(x+math.sin(math.radians(q))*r):.1f}" y2="{Y(y+math.cos(math.radians(q))*r):.1f}" stroke="#0002" stroke-width=".8"/>'
                for q in range(0, 360, 12))
      + f'<circle cx="{X(x)}" cy="{Y(y)}" r="{r*0.86*S}" fill="{cap}"/><circle cx="{X(x)}" cy="{Y(y)}" r="{r*0.86*S}" fill="url(#kn)" opacity=".5"/></g>')
    ic = "#111" if cap in (caps[0], RED) else "#eee"
    a(f'<g class="knob" data-k="{kid}" data-a="{ang:.0f}" data-cx="{X(x)}" data-cy="{Y(y)}" transform="rotate({ang:.0f} {X(x)} {Y(y)})" style="cursor:ns-resize">'
      f'<circle cx="{X(x)}" cy="{Y(y)}" r="{r*S}" fill="transparent"/>'
      f'<line x1="{X(x)}" y1="{Y(y+r*0.15):.1f}" x2="{X(x)}" y2="{Y(y+r*0.78):.1f}" stroke="{ic}" stroke-width="2" stroke-linecap="round"/></g>')

names = ["KICK", "SNARE", "CLAP", "C.HAT", "O.HAT", "TOM", "RIM", "PERC"]
X0, DX, rows_y = -W / 2 + 26, 29.5, [32, 12, -8, -28]
random.seed(7)
for i, nm in enumerate(names):
    x = X0 + DX * i
    for j, py in enumerate(rows_y):
        knob(x, py, 5.2, caps[j], random.uniform(-110, 110), f"{i},{j}")
    col = RED if i == 0 else pad
    a(f'<rect x="{X(x-11)}" y="{Y(-49)}" width="{22*S}" height="{22*S}" rx="{1.6*S}" fill="{col}" filter="url(#sh)" class="pad" data-p="{i}" style="cursor:pointer"/>')
    a(f'<rect pointer-events="none" x="{X(x-11)+1}" y="{Y(-49)+1}" width="{22*S-2}" height="{11*S}" rx="{1.6*S}" fill="#fff" opacity=".12"/>')
    txt(str(i + 1), x - 8.5, -51.5, 3, "start", fill="#fff" if i == 0 else ink)
    txt(nm, x, -75.5, 3.4)
for j, py in enumerate(rows_y):
    txt(["TUNE", "DECAY", "TONE", "LEVEL"][j], -W / 2 + 9, py, 2.6, rot=-90)
a(f'<line x1="{X(X0-DX/2+4)}" y1="{Y(44)}" x2="{X(X0-DX/2+4)}" y2="{Y(-82)}" stroke="{ink}" stroke-opacity=".4"/>')

MX = W / 2 - 34
a(f'<line x1="{X(MX-16)}" y1="{Y(42)}" x2="{X(MX-16)}" y2="{Y(-58)}" stroke="{ink}" stroke-opacity=".4"/>')
knob(MX, 22, 9, caps[0], 60, "vol"); txt("VOLUME", MX, 8, 3.4)
for k, (lbl, col) in enumerate((("PLAY", RED), ("STOP", pad))):
    bx = MX - 7 + 14 * k
    a(f'<circle cx="{X(bx)}" cy="{Y(-30)}" r="{5*S}" fill="{col}" filter="url(#sh)"/>'); txt(lbl, bx, -40, 3)

a(f'<rect x="0" y="{Y(H/2-15)}" width="3" height="{(H-30)*S}" fill="{RED}"/>')
a("</svg>")
open(f"out/plan_{THEME}.svg", "w").write("\n".join(out))
