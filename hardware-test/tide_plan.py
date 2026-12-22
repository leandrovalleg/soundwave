# TIDE plan (proposal 2 "strips"): one white module per section, joined like a rack, cube depth.
# OSC A/B carry the metal part: red anodized POSITION knobs (same knob form). No faders. Frosted keys for every choice.
# mm. python3 tide_plan.py && node snap2.js tide_plan 950 1830
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 366, 190
ACC = "#e0322b"
DOT = dict(font="Doto", w=900)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="cap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f58a84"/><stop offset=".5" stop-color="#e0322b"/><stop offset="1" stop-color="#7a120e"/></linearGradient>
<radialGradient id="mknob" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#f58a84"/><stop offset=".6" stop-color="#e0322b"/><stop offset="1" stop-color="#7a120e"/></radialGradient><linearGradient id="frost" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".95"/><stop offset="1" stop-color="#d9dad8" stop-opacity=".95"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
Y0, Y1 = -86, 78
def strip(x0, w, name, tabcol, num):
    rr(x0 + 5, Y1 - 2, x0 + 15, Y1 + 5, 1, tabcol, 'stroke="#0002"')
    rr(x0, Y0, x0 + w, Y1, 4, "#f3f3f1", 'filter="url(#drop)" stroke="#d6d6d4"')
    rr(x0 + 3, 62, x0 + w - 3, 75, 1.6, "#e6e6e3", 'stroke="#0001"')
    t(name, x0 + 5.5, 69.5, 4.2, "start", **DOT); t(num, x0 + w - 5.5, 69.5, 1.8, "end", "#888")
    screw(x0 + 3.6, Y0 + 3.6); screw(x0 + w - 3.6, Y0 + 3.6)
def fkey(x, y, s, on=False, w=7.6):                         # frosted translucent key, backlit when on
    rr(x - w / 2, y - 3.8, x + w / 2, y + 3.8, 1.2, "#f4cfcb" if on else "url(#frost)", 'filter="url(#sh)" stroke="#0002"')
    t(s, x, y, 1.6, fill=BRAND_RED if on else "#555")
def fader(x, y0, y1, v, cap="url(#cap)", cw=10, ch=7):
    rr(x - 1.1, y0, x + 1.1, y1, 1.1, "#1a1817"); y = y0 + (y1 - y0) * v
    rr(x - cw / 2, y - ch / 2, x + cw / 2, y + ch / 2, 1.3, cap, 'filter="url(#sh)"')
    line(x - cw / 2 + 1.5, y, x + cw / 2 - 1.5, y, "#0005", 0.8)
def screen(x0, y0, x1, y1): rr(x0 - 0.5, y0 - 0.5, x1 + 0.5, y1 + 0.5, 1.4, "#0a0a0a"); rr(x0, y0, x1, y1, 1.2, "#120f0e")
def dot(x, y, on, red=False):
    rr(x - 0.45, y - 0.45, x + 0.45, y + 0.45, 0.1, (BRAND_RED if red else "#f2ede8") if on else "#2b2523", 'filter="url(#glow)"' if on else "")
def wavescreen(x0, y0, x1, y1, pos, bank):                  # dot waterfall: frames of the table, current frame red
    screen(x0, y0, x1, y1); rows = 6
    for r in range(rows):
        m = r / (rows - 1); by = y0 + 3 + r * (y1 - y0 - 6) / rows; bx = x0 + 2 + r * 1.2
        for i in range(24):
            p = i / 23; sw = (2 * p - 1) if bank == 0 else (1 if p < 0.5 else -1) * (1 - m) + m * math.sin(6 * math.pi * p) * 0.6
            v = (1 - m) * math.sin(2 * math.pi * p) + m * sw if bank == 0 else sw
            cur = abs(m - pos) < 0.11
            dot(bx + p * (x1 - x0 - 10), by + 2.4 + v * 2.0, True if cur else (i % 2 == 0), cur)
K = lambda n: [""] * 11 if n is None else n
xs = []; x = -180
for w_ in (46, 46, 40, 46, 76, 46, 40): xs.append(x); x += w_ + 3

# ---- OSC A / OSC B ----
for k, (lbl, bank, pos, semi) in enumerate((("OSC A", 0, 0.6, 0.5), ("OSC B", 2, 0.3, 0.62))):
    x0 = xs[k]; strip(x0, 46, lbl, ACC, f"0{k+1}"); cx = x0 + 23
    wavescreen(x0 + 4, 40, x0 + 42, 57, pos, bank)
    for i, s in enumerate("BHVCD"): fkey(x0 + 6.2 + i * 8.4, 32, s, i == bank, 7.4)
    knob(x0 + 23, 2, "url(#mknob)", "#fff", "POSITION", pos, K(["0", "", "", "", "", "", "", "", "", "", "1"]))   # red anodized metal
    knob(x0 + 12, -40, "#e3e3e0", "#111", "LEVEL", 0.8, K(None))
    knob(x0 + 34, -40, "#55565a", "#fff", "SEMI", semi, K(["-24", "", "", "", "", "", "", "", "", "", "+24"]))
    knob(x0 + 31, -58, "#0d0d0f", "#fff", "FINE", 0.5, K(None)) if False else None
# ---- VOICE: unison, detune, spread, noise, volume ----
x0 = xs[2]; strip(x0, 40, "VOICE", "#3a3b3e", "03"); cx = x0 + 20
screen(x0 + 6, 44, x0 + 34, 56); t("UNI 4", cx, 50, 3.2, fill=BRAND_RED, **DOT)
for j, (l, c, v) in enumerate((("UNISON", "#e3e3e0", 0.4), ("DETUNE", "#e3e3e0", 0.3), ("SPREAD", "#55565a", 0.6), ("NOISE", "#0d0d0f", 0.1))):
    knob(cx, 28 - j * 26, c, "#111" if c == "#e3e3e0" else "#fff", l, v, K(None))
knob(cx, -76 + 0, ACC, "#fff", "", 0.7, K(None)) if False else None
# ---- FILTER ----
x0 = xs[3]; strip(x0, 46, "FILTER", "#3a3b3e", "04"); cx = x0 + 23
for i, s in enumerate(("LP", "BP", "HP")): fkey(cx - 11 + i * 11, 54, s, i == 0, 9.6)
screen(x0 + 4, 36, x0 + 42, 47)
for i in range(30):                                          # dot response curve (low pass + resonance bump)
    p = i / 29; g = 1 / (1 + (p / 0.55) ** 8) + 0.5 * math.exp(-((p - 0.55) / 0.05) ** 2)
    dot(x0 + 6 + p * 34, 38 + min(g, 1.4) * 5.6, True, i in (15, 16, 17))
knob(cx, 16, ACC, "#fff", "CUTOFF", 0.55, K(["20", "", "", "", "", "1K", "", "", "", "", "20K"]))
knob(cx - 11, -22, "#e3e3e0", "#111", "RES", 0.3, K(None)); knob(cx + 11, -22, "#55565a", "#fff", "ENV", 0.6, K(None))
knob(cx, -56, "#0d0d0f", "#fff", "KEY TRK", 0.5, K(None))
# ---- ENV: amp + filter ADSR as knob rows, each with its dot envelope ----
x0 = xs[4]; strip(x0, 76, "ENV", "#3a3b3e", "05")
for h, (name, vals) in enumerate((("AMP", (0.05, 0.4, 0.8, 0.35)), ("FILTER", (0.1, 0.5, 0.3, 0.4)))):
    hx = x0 + 3 + h * 36
    screen(hx + 1, 42, hx + 34, 56); a_, d_, s_, r_ = vals
    pts = [(0, 0), (a_ * 8 + 1, 1), (a_ * 8 + 1 + d_ * 9, s_), (23, s_), (23 + r_ * 10, 0)]
    for i in range(30):
        u = i / 29 * pts[-1][0]
        for (u0, v0), (u1, v1) in zip(pts, pts[1:]):
            if u0 <= u <= u1: v = v0 + (v1 - v0) * (u - u0) / max(u1 - u0, 1e-6); break
        dot(hx + 3 + u, 44 + v * 9.5, True, h == 0)
for r, (name, vals, col) in enumerate((("AMP", (0.05, 0.4, 0.8, 0.35), "#e3e3e0"), ("FILTER", (0.1, 0.5, 0.3, 0.4), "#55565a"))):
    y = 14 - r * 48
    t(name, x0 + 38, y + 14, 1.8, fill="#555")
    for i, (l, v) in enumerate(zip("ADSR", vals)):
        knob(x0 + 11.5 + i * 17.7, y, col, "#111" if r == 0 else "#fff", l, v, K(None))
# ---- LFO ----
x0 = xs[5]; strip(x0, 46, "LFO", "#3a3b3e", "06"); cx = x0 + 23
for i, s in enumerate(("SIN", "TRI", "SAW", "SQR", "RND")): fkey(x0 + 6.2 + i * 8.4, 54, s, i == 0, 7.4)
knob(cx, 30, ACC, "#fff", "RATE", 0.45, K(["0.1", "", "", "", "", "2", "", "", "", "", "20"]))
knob(cx - 11, -2, "#e3e3e0", "#111", "> POS", 0.6, K(None)); knob(cx + 11, -2, "#e3e3e0", "#111", "> CUT", 0.3, K(None))
screen(x0 + 4, -30, x0 + 42, -20); t("PITCH", cx, -25, 3.0, fill=BRAND_RED, **DOT)
fkey(x0 + 8, -38, "<"); fkey(x0 + 38, -38, ">"); t("ROUTE", cx, -38, 1.8, fill="#555")
knob(cx, -60, "#0d0d0f", "#fff", "AMOUNT", 0.5, K(None))
# ---- OUT: level meter, VOLUME, frosted round AUDITION button (backlit wave icon) ----
x0 = xs[6]; strip(x0, 40, "OUT", "#3a3b3e", "07"); cx = x0 + 20
screen(cx - 7, 4, cx + 7, 57)
for r in range(16):
    for c in range(2):
        y = 7 + r * 3.2; dot(cx - 2.5 + c * 5, y, r < 11, r >= 13 and r < 11)
knob(cx, -16, ACC, "#fff", "VOLUME", 0.7, K(["-INF", "", "", "", "", "-12", "", "", "", "", "0"]))
circ(cx, -58, 9.2, "#1a1817"); circ(cx, -58, 8, "#f6dcd8", 'filter="url(#sh)" stroke="#0002"')
for i in range(13):                                          # icon: sine of dots, lit red through the frost
    p = i / 12; dot(cx - 4.8 + p * 9.6, -58 + math.sin(2 * math.pi * p) * 2.2, True, True)
t("AUDITION", cx, -70.5, 1.8, fill="#555")
a("</svg>")
open("out/tide_plan.svg", "w").write("\n".join(o))
