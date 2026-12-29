# Rounded grouping pods (as on SWAY) injected into any 3D script without editing it, for a preview sheet.
# python pods.py NAME [SAMPLES PCT]  -> out/pods/NAME.png (restores the committed final front afterwards)
# Rects are (cx, cy, w, h) in mm, in each script's own coordinates.
import sys, os, subprocess
PODS = {
 "pulse3": [(-63.5, -33, 60, 46), (32, -30, 74, 40), (84, -31.5, 16, 46)],
 "squeeze3": [(-58, 19, 34, 38), (58, 19, 34, 38), (-72.5, -33, 34, 46), (0, -33, 52, 46), (72.5, -33, 34, 46)],
 "echo3": [(-45, -32, 92, 34), (43, -33, 48, 46), (84, -33, 18, 46)],
 "gate3": [(-19, -7.5, 30, 119), (18.5, -12.5, 30, 133)],
 "wall3": [(-15, -40, 40, 64), (22, -49, 28, 68)],
 "prism3": [(-90 + k * 29, -31, 26, 96) for k in range(6)] + [(89, -31, 26, 96)],
 "flux3": [(0, -5.5, 112, 33), (0, -40, 116, 32), (-26, -71, 56, 14)],
 "glow3": [(42, 9, 30, 64), (-1, -43, 124, 32)],
 "crush3": [(0, -26, 112, 32), (0, -60, 112, 32)],
 "space3": [(-38, 13, 30, 32), (0, -27, 118, 32), (0, -61, 118, 30)],
 "room3": [(-38, 5, 60, 60), (34, 15, 70, 74), (0, -42, 136, 32)],
 "swirl3": [(0, -14, 136, 32)],
 "jet3": [(3, -29, 148, 30), (40, -3.25, 76, 18.5)],
 "orbit3": [(36, 6, 56, 42), (-3, -36, 106, 32)],
}
CODE = '''
_PODM = mat("podm", (0.70, 0.70, 0.69), rough=0.5)
for _cx, _cy, _w, _h in PODS_:
    _pd = prism("pod", rrect(_w, _h, min(9, _w / 2 - 0.5, _h / 2 - 0.5), 16), TOPZ - 0.1, TOPZ + 0.004, [_PODM], _cx, _cy, smooth=False)
    for _c in [c for c in bpy.data.collections if c.name.startswith(("cutters", "holes"))]:
        _m = _pd.modifiers.new(_c.name, "BOOLEAN"); _m.operand_type = "COLLECTION"; _m.collection = _c; _m.solver = "EXACT"
'''
name = sys.argv[1]; smp = sys.argv[2] if len(sys.argv) > 2 else "16"; pct = sys.argv[3] if len(sys.argv) > 3 else "40"
FINAL = len(sys.argv) > 4 and sys.argv[4] in ("final", "hw")
VIEWS = ("hw", "hw_down", "hw_lit") if len(sys.argv) > 4 and sys.argv[4] == "hw" else ("front", "hero")   # hw: UI layer + JSON for the HW builds   # python pods.py NAME 48 100 final -> front + hero finals with pods, in place
src = open(name + ".py").read()
for mark in ("REST = SRC", "finish(", "# ================= studio"):
    i = src.find("\n" + mark)
    if i >= 0: break
src = src[:i] + "\nPODS_ = " + repr(PODS[name]) + CODE + src[i:]
open("_pods_tmp.py", "w").write(src)
for view in (VIEWS if FINAL else ("front",)):
    subprocess.run([".venv/bin/python", "-c", f"import sys;sys.argv=['x','--','alu','{view}','{smp}','{pct}'];__file__='{name}.py';exec(open('_pods_tmp.py').read())"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
if not FINAL:
    os.replace(f"out/{name}_alu_front.png", f"out/pods/{name}.png")
    subprocess.run(["git", "checkout", "--", f"out/{name}_alu_front.png"])
