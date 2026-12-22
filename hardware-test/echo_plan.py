# Flat vector plan of ECHO (tape delay). mm layout shared with the Blender model. python3 echo_plan.py
import math
S, W, H = 4.5, 200, 124          # 1 mm = 4.5 px -> 900 x 558
RED, INK, BODY, FRAME = "#d71921", "#d9d9d6", "#1e1f21", "#b9babc"
X = lambda x: (x + W / 2) * S
Y = lambda y: (H / 2 - y) * S
o = []; a = o.append
def t(s, x, y, size, anchor="middle", font="Space Mono", fill=INK, weight=700):
    a(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" font-family="{font}" font-weight="{weight}" font-size="{size*S:.1f}" text-anchor="{anchor}" dominant-baseline="central" fill="{fill}" letter-spacing=".5">{s}</text>')
def circle(x, y, r, fill, extra=""): a(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r*S:.1f}" fill="{fill}" {extra}/>')

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="2" dy="4" stdDeviation="3" flood-opacity=".5"/></filter>
<radialGradient id="pack"><stop offset=".25" stop-color="#2a2420"/><stop offset="1" stop-color="#1a1512"/></radialGradient>
<linearGradient id="al" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e4e5e6"/><stop offset=".5" stop-color="#a9abae"/><stop offset="1" stop-color="#d0d1d3"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" rx="{9*S}" fill="{FRAME}"/>')
a(f'<rect x="{1.3*S}" y="{1.3*S}" width="{(W-2.6)*S}" height="{(H-2.6)*S}" rx="{7.7*S}" fill="{BODY}"/>')

# ---- tape loop window (smoked acrylic) ----
WX0, WX1, WY0, WY1 = -90, 62, -8, 57
a(f'<rect x="{X(WX0)}" y="{Y(WY1)}" width="{(WX1-WX0)*S}" height="{(WY1-WY0)*S}" rx="{3*S}" fill="#0b0b0c" stroke="#3a3b3e" stroke-width="2"/>')
a(f'<rect x="{X(WX0+2)}" y="{Y(WY1-2)}" width="{(WX1-WX0-4)*S}" height="{(WY1-WY0-4)*S}" rx="{2.2*S}" fill="#141416"/>')
# endless loop: stadium path
LX0, LX1, LYt, LYb = -64, 38, 46, 9
r = (LYt - LYb) / 2
a(f'<path d="M{X(LX0)},{Y(LYt)} L{X(LX1)},{Y(LYt)} A{r*S},{r*S} 0 0 1 {X(LX1)},{Y(LYb)} L{X(LX0)},{Y(LYb)} A{r*S},{r*S} 0 0 1 {X(LX0)},{Y(LYt)} Z" fill="none" stroke="#4a3426" stroke-width="{2.6*S:.1f}"/>')
a(f'<path d="M{X(LX0)},{Y(LYt)} L{X(LX1)},{Y(LYt)}" stroke="#6b4c38" stroke-width="1" opacity=".6"/>')
for cx in (LX0, LX1):  # tape rollers at each end
    circle(cx, (LYt + LYb) / 2, r - 1.6, "url(#al)", 'filter="url(#sh)"'); circle(cx, (LYt + LYb) / 2, 2.2, "#222")
# capstan + rubber pinch roller under the bottom run
circle(52, LYb - 0.5, 1.6, "#ddd"); circle(52, LYb - 5.2, 3.6, "#0a0a0a", 'stroke="#333"')
# heads under the bottom run: erase, record, 4 playback
heads = [("E", -50), ("R", -38), ("1", -22), ("2", -8), ("3", 6), ("4", 20)]
for i, (lbl, hx) in enumerate(heads):
    active = lbl == "3"
    a(f'<rect x="{X(hx-4.2)}" y="{Y(LYb-1.2)}" width="{8.4*S}" height="{7*S}" rx="{1.4*S}" fill="url(#al)" filter="url(#sh)"/>')
    a(f'<rect x="{X(hx-0.8)}" y="{Y(LYb-1.2)}" width="{1.6*S}" height="{2.2*S}" fill="{RED if active else "#333"}"' + (' style="filter:drop-shadow(0 0 6px #ff2a1a)"' if active else '') + '/>')
    t(lbl, hx, LYb - 11, 2.0, fill=RED if active else "#8a8a88")
# identity + display, right of the window
t("ECHO", 78, 50, 7.2, "middle", "Doto", INK, 900)
t("TAPE LOOP", 78, 43.5, 1.9, fill="#9a9a98"); t("DELAY / EC-1", 78, 40.5, 1.9, fill="#9a9a98")
a(f'<rect x="{X(67)}" y="{Y(33)}" width="{22*S}" height="{11*S}" rx="{1.2*S}" fill="#070000"/>')
t("350", 78, 27.5, 6, font="Doto", fill="#ff3a22", weight=900)
t("MS", 78, 19.5, 2.0); circle(78, 4, 0.9, RED); t("MOTOR", 78, 0.5, 1.7, fill="#9a9a98")

# ---- controls ----
def knob(x, y, r, cap, ang, lbl, ticks=11):
    for i in range(ticks):
        tt = math.radians(-135 + 270 * i / (ticks - 1)); L = 1.4
        a(f'<line x1="{X(x+math.sin(tt)*(r+1.8)):.1f}" y1="{Y(y+math.cos(tt)*(r+1.8)):.1f}" x2="{X(x+math.sin(tt)*(r+1.8+L)):.1f}" y2="{Y(y+math.cos(tt)*(r+1.8+L)):.1f}" stroke="{INK}" stroke-width="1"/>')
    circle(x, y, r, cap, 'filter="url(#sh)"')
    an = math.radians(ang); ic = "#111" if cap != "#141415" else "#eee"
    a(f'<line x1="{X(x+math.sin(an)*r*.25):.1f}" y1="{Y(y+math.cos(an)*r*.25):.1f}" x2="{X(x+math.sin(an)*r*.8):.1f}" y2="{Y(y+math.cos(an)*r*.8):.1f}" stroke="{ic}" stroke-width="2.4" stroke-linecap="round"/>')
    t(lbl, x, y - r - 5.2, 2.2)

# SYNC selector: 7 detents with printed positions
sx, sy = -78, -36
opts = ["FREE", "1/2", "1/4", "1/8", "1/8D", "1/8T", "1/16"]
for i, s in enumerate(opts):
    tt = math.radians(-120 + 240 * i / 6)
    t(s, sx + math.sin(tt) * 13.5, sy + math.cos(tt) * 12, 1.9, fill=RED if i == 3 else INK)
circle(sx, sy, 8, "#3a3b3e", 'filter="url(#sh)"')
a(f'<rect x="{X(sx-1.6)}" y="{Y(sy+8)}" width="{3.2*S}" height="{16*S}" rx="{1.4*S}" fill="#d9d9d6" transform="rotate({-120+240*3/6} {X(sx)} {Y(sy)})"/>')
t("SYNC / HEAD", sx, sy - 14.5, 2.2)
knob(-48, -36, 10, "#e9e9e6", 40, "TIME / SPEED")
knob(-20, -36, 8, RED, 10, "FEEDBACK")
knob(4, -36, 5.5, "#6c6d70", -60, "LOW CUT", 9)
knob(22, -36, 5.5, "#6c6d70", 80, "HIGH CUT", 9)

# MIX fader
a(f'<rect x="{X(38)}" y="{Y(-30.6)}" width="{50*S}" height="{1.6*S}" rx="{0.8*S}" fill="#000"/>')
for i in range(11): a(f'<line x1="{X(40+4.6*i)}" y1="{Y(-26)}" x2="{X(40+4.6*i)}" y2="{Y(-27.6)}" stroke="{INK}" stroke-width="1"/>')
a(f'<rect x="{X(48)}" y="{Y(-25)}" width="{7*S}" height="{11.5*S}" rx="{1.2*S}" fill="#e9e9e6" filter="url(#sh)"/>')
a(f'<line x1="{X(51.5)}" y1="{Y(-26)}" x2="{X(51.5)}" y2="{Y(-35.5)}" stroke="#111" stroke-width="2"/>')
t("DRY", 40, -38.5, 1.9); t("MIX", 63, -38.5, 2.2); t("WET", 86, -38.5, 1.9)

# PING-PONG toggle + L/R LEDs
a(f'<circle cx="{X(46)}" cy="{Y(-50)}" r="{3.4*S}" fill="url(#al)" filter="url(#sh)"/>')
a(f'<rect x="{X(45)}" y="{Y(-45)}" width="{2*S}" height="{5*S}" rx="{1*S}" fill="#eee" stroke="#888"/>')
t("PING-PONG", 54, -48, 2.0, "start"); t("MONO", 54, -52.3, 2.0, "start", fill="#888")
circle(80, -50, 1.1, RED, 'filter="url(#sh)"'); t("L", 80, -53.5, 1.8)
circle(86, -50, 1.1, "#3a1010"); t("R", 86, -53.5, 1.8)

# identity

a("</svg>")
open("out/echo_plan2.svg", "w").write("\n".join(o))
