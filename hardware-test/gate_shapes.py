# GATE: three shape proposals from the references (mic modules, CD-sampler disc, stacked blocks).
# python3 gate_shapes.py -> out/gate_shapes.svg
import math
SRCW = open("wall_shapes.py").read()
exec(SRCW[:SRCW.index("# ============ 1.")])      # sheet + helpers: T, R, C, screw, knob, key, seg, title

# ============ 1. SHUTTER: two white halves with a vertical slit; the dot "door" opens with the signal ============
ox = 0; title(ox + 22, 28, "1", "PERSIANA", "dos mitades y una rendija que se abre")
R(ox + 60, 110, 86, 330, 10, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 154, 110, 86, 330, 10, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
R(ox + 140, 130, 20, 220, 6, "#120f0e")                                         # the slit
for r in range(22):
    open_ = 6 <= r <= 15
    for k in (0, 1):
        C(ox + 146 + k * 8, 140 + r * 9.6, 2.4, (BRAND_RED if r in (6, 15) else "#f2ede8") if open_ else "#2b2523", 'filter="url(#g)"' if open_ else "")
for sx, sy in ((ox + 70, 120), (ox + 136, 120), (ox + 164, 120), (ox + 230, 120), (ox + 70, 430), (ox + 136, 430), (ox + 164, 430), (ox + 230, 430)): screw(sx, sy)
T(ox + 72, 150, "GATE", 15, "#111", "start", "Doto", 900); T(ox + 72, 166, "NOISE GATE / GT-1", 5.5, "#555", "start")
seg(ox + 72, 195, 60, "-40", "THRESHOLD")
knob(ox + 103, 290, ACC, 15, "THRESHOLD"); knob(ox + 103, 380, "#e3e3e0", 10, "RATIO")
knob(ox + 197, 200, "#55565a", 10, "ATTACK"); knob(ox + 197, 290, "#0d0d0f", 10, "RELEASE")
key(ox + 197, 380, "#ff8a33", "OPEN", True, "#fff")
R(ox + 48, 250, 12, 60, 4, "url(#fin)", 'filter="url(#s)"')                       # metal side handle (pull to open)

# ============ 2. RING GATE (CD disc logic): round puck, a ring of dots that closes like an iris ============
ox = 300; title(ox + 22, 28, "2", "IRIS", "disco con anillo que abre y cierra")
C(ox + 150, 230, 112, "#d4d5d7", 'filter="url(#d)"'); C(ox + 150, 230, 108, "#f2f2f0")
R(ox + 70, 320, 160, 140, 14, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
C(ox + 150, 230, 108, "#f2f2f0")
C(ox + 150, 230, 78, "#120f0e")
for i in range(40):
    t = 2 * math.pi * i / 40; lit = i < 26
    C(ox + 150 + math.sin(t) * 66, 230 - math.cos(t) * 66, 2.6, (BRAND_RED if i > 22 else "#f2ede8") if lit else "#2b2523", 'filter="url(#g)"' if lit else "")
for i in range(8):                                                               # iris blades hint
    t = 2 * math.pi * i / 8; a(f'<line x1="{ox+150+math.sin(t)*22}" y1="{230-math.cos(t)*22}" x2="{ox+150+math.sin(t+0.6)*52}" y2="{230-math.cos(t+0.6)*52}" stroke="#3a3330" stroke-width="2"/>')
C(ox + 150, 230, 22, "url(#disc)", 'filter="url(#s)"'); T(ox + 150, 230, "OPEN", 6, "#fff")
T(ox + 150, 140, "GATE", 13, "#111", "middle", "Doto", 900)
knob(ox + 105, 395, ACC, 15, "THRESHOLD"); knob(ox + 165, 385, "#e3e3e0", 9, "RATIO")
knob(ox + 205, 365, "#55565a", 8, "ATT"); knob(ox + 205, 420, "#0d0d0f", 8, "REL")
for sx, sy in ((ox + 80, 450), (ox + 220, 450)): screw(sx, sy)

# ============ 3. STEP BLOCKS (mic stack logic): three blocks stepping down, like a gate opening in stages ============
ox = 600; title(ox + 22, 28, "3", "ESCALONES", "tres bloques que bajan como una compuerta")
R(ox + 40, 110, 230, 110, 10, "#2a2b2e", 'filter="url(#d)"')
R(ox + 60, 225, 210, 110, 10, "#56575b", 'filter="url(#d)"')
R(ox + 80, 340, 190, 120, 10, "#f2f2f0", 'filter="url(#d)" stroke="#d6d6d4"')
for r in range(3):
    for i in range(30):
        lit = (i < [26, 18, 10][r]); R(ox + 58 + i * 7, 135 + r * 14, 4.5, 8, 1, (BRAND_RED if i > 23 else "#f2ede8") if lit else "#3a3a3d", 'filter="url(#g)"' if lit else "")
T(ox + 58, 192, "IN  /  GATE  /  OUT", 6, "#888", "start")
T(ox + 78, 255, "GATE", 15, "#e9e9e7", "start", "Doto", 900); seg(ox + 180, 245, 70, "-40", "THRESHOLD")
knob(ox + 120, 300, ACC, 13, None); T(ox + 150, 300, "THRESHOLD", 6, "#ddd", "start")
knob(ox + 115, 405, "#e3e3e0", 10, "RATIO"); knob(ox + 170, 405, "#55565a", 10, "ATTACK"); knob(ox + 225, 405, "#0d0d0f", 10, "RELEASE")
for sx, sy in ((ox + 50, 120), (ox + 260, 120), (ox + 70, 235), (ox + 260, 235), (ox + 90, 350), (ox + 260, 350)): screw(sx, sy)
a("</svg>")
open("out/gate_shapes.svg", "w").write("\n".join(o))
