# SWIRL plan v2 (user ref: a DAW chorus panel, in our aesthetic): dot-matrix screen with ONLY the two
# voices' waveforms; physical frosted mode keys (CLASSIC / ENSEMBLE / VIBRATO -> new param at the final
# compile batch); violet anodized metal RATE knob; frosted BYPASS. mm. python3 swirl_plan.py
import math
SRCP = open("wall_plan.py").read()
exec(SRCP[:SRCP.index("a(f'<svg")])
W, H = 176, 140
ACC = "#7b5ce0"; DOT = dict(font="Doto", w=900)
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}">')
a('''<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="1" dy="2.5" stdDeviation="1.6" flood-opacity=".4"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity=".25"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="1.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="mknob" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#c4b4f7"/><stop offset=".6" stop-color="#7b5ce0"/><stop offset="1" stop-color="#3f2b8f"/></radialGradient>
<linearGradient id="frostV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6ddfc"/><stop offset="1" stop-color="#c4b3f3"/></linearGradient>
<linearGradient id="frostVon" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3eeff"/><stop offset="1" stop-color="#d9ccfb"/></linearGradient></defs>''')
a(f'<rect width="{W*S}" height="{H*S}" fill="#e6e6e4"/>')
rr(-74, -56, 74, 60, 7, "#f3f3f1", 'filter="url(#drop)" stroke="#d6d6d4"')
for sx, sy in ((-70, 56), (70, 56), (-70, -52), (70, -52)): screw(sx, sy)
# ---- waveform screen: two voices only ----
rr(-66, 12, 26, 52, 1.6, "#120f0e")
for c in range(44):
    x = -63.5 + c * 2.05
    for r in range(18):
        circ(x, 14.5 + r * 2.05, 0.42, "#2b2523")
    for ph, col in ((0, "#fff"), (1.3, BRAND_RED)):
        y = 32 + math.sin(c / 43 * 2 * math.pi * 1.5 + ph) * 15
        yr = 14.5 + round((y - 14.5) / 2.05) * 2.05
        circ(x, yr, 0.6, col, 'filter="url(#glow)"')
# ---- mode keys (physical, frosted, lit when active) ----
for k, (lbl, on) in enumerate((("CLASSIC", True), ("ENSEMBLE", False), ("VIBRATO", False))):
    x = -50.5 + k * 31
    rr(x - 13.5, -0.5, x + 13.5, 7.5, 1.6, "url(#frostVon)" if on else "url(#frostV)", 'filter="url(#sh)"')
    circ(x - 9.5, 3.5, 0.9, BRAND_RED if on else "#8a78c9", 'filter="url(#glow)"' if on else "")
    t(lbl, x + 1.5, 2.4, 2.0, fill="#3a2a70")
# ---- right column: name + bypass ----
t("SWIRL", 33, 47, 5.2, "start", **DOT); t("CHORUS  /  FX-6", 33, 42, 1.7, "start", "#555")
BX, BY = 50, 22
circ(BX, BY, 7.6, "url(#frostV)", 'filter="url(#sh)"')
for k in range(11): a_ = k * 0.62; r_ = 0.8 + k * 0.33; circ(BX + math.cos(a_) * r_, BY + math.sin(a_) * r_, 0.38, "#fff", 'filter="url(#glow)"')
t("BYPASS", BX, BY - 10, 1.7, fill="#555")
# ---- knob row ----
N = lambda a_, b_, c_: [a_, "", "", "", "", b_, "", "", "", "", c_]
for i, (l, c, v, n_) in enumerate((("RATE", "url(#mknob)", 0.3, N("0.1", "", "10")), ("DEPTH", "#e3e3e0", 0.75, N("0", "", "100")),
                                   ("DELAY", "#e3e3e0", 0.3, N("5", "", "30")), ("FEEDBACK", "#0d0d0f", 0.5, N("-90", "0", "+90")), ("MIX", "#0d0d0f", 0.8, N("0", "", "100")))):
    knob(-56 + i * 28, -26, c, "#111" if c == "#e3e3e0" else "#fff", l, v, n_)
a("</svg>")
open("out/swirl_plan.svg", "w").write("\n".join(o))
