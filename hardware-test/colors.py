# SoundWave hardware colour system: one accent per plugin family. Neutrals for bodies, red for LEDs/brand.
# python3 colors.py -> out/color_system.svg (shared by plans and Blender models: import FAMILIES / PLUGIN_FAMILY)
FAMILIES = {   # key: (name ES, accent hex, plugins)
    "instrument": ("INSTRUMENTOS",       "#e0322b", ["PULSE", "TIDE"]),
    "dynamics":   ("DINÁMICA",           "#f2c22e", ["SQUEEZE", "WALL", "GATE"]),
    "eq":         ("EQ / FILTRO",        "#ff7a1a", ["PRISM", "FLUX"]),
    "drive":      ("SATURACIÓN / LO-FI", "#e2407e", ["GLOW", "CRUSH"]),
    "delay":      ("DELAY",              "#2f5fd8", ["ECHO"]),
    "space":      ("REVERB / ESPACIO",   "#14a5b4", ["SPACE", "ROOM"]),
    "mod":        ("MODULACIÓN",         "#7b5ce0", ["SWIRL", "JET", "ORBIT", "SWAY"]),
    "utility":    ("AFINACIÓN / UTIL.",  "#6cc04a", ["TUNE"]),
}
PLUGIN_FAMILY = {p: k for k, (_, _, ps) in FAMILIES.items() for p in ps}
BRAND_RED = "#d71921"                       # LEDs, displays, logo dot: identical on every device
BODIES = {"ALUMINIO": ("#c9cacc", "#111"), "BLANCO": ("#ececea", "#111"), "GRAFITO": ("#222326", "#ddd")}
assert len(PLUGIN_FAMILY) == 17, PLUGIN_FAMILY

if __name__ == "__main__":
    S = 900 / 300; o = []; a = o.append
    def t(s, x, y, size, fill="#111", anchor="start", font="Space Mono", w=700):
        a(f'<text x="{x*S:.1f}" y="{y*S:.1f}" font-family="{font}" font-weight="{w}" font-size="{size*S:.1f}" fill="{fill}" text-anchor="{anchor}" dominant-baseline="central" letter-spacing=".6">{s}</text>')
    H = 186
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{H*S:.0f}" viewBox="0 0 900 {H*S:.0f}">')
    a('<defs><filter id="sh"><feDropShadow dx="0" dy="1.5" stdDeviation="1.2" flood-opacity=".35"/></filter></defs>')
    a(f'<rect width="900" height="{H*S}" fill="#e9e9e7"/>')
    t("SOUNDWAVE", 10, 10, 6, font="Doto", w=900); t("SISTEMA DE COLOR / HARDWARE", 10, 17, 2.6, "#666")
    a(f'<circle cx="{63*S}" cy="{8.4*S}" r="{1.1*S}" fill="{BRAND_RED}"/>')
    t("LED / DISPLAY = ROJO SOUNDWAVE EN TODOS", 290, 10, 2.4, "#666", "end")
    t("CUERPOS: ALUMINIO · BLANCO · GRAFITO", 290, 15, 2.4, "#666", "end")
    for i, (k, (name, col, plugins)) in enumerate(FAMILIES.items()):
        cx, cy = 10 + (i % 4) * 71, 26 + (i // 4) * 79
        a(f'<rect x="{cx*S}" y="{cy*S}" width="{67*S}" height="{74*S}" rx="{3*S}" fill="#f6f6f5" stroke="#d4d4d2"/>')
        a(f'<rect x="{(cx+4)*S}" y="{(cy+4)*S}" width="{59*S}" height="{16*S}" rx="{1.6*S}" fill="{col}"/>')
        t(col.upper(), cx + 6, cy + 16.5, 2.2, "#fff")
        t(name, cx + 4, cy + 25, 2.6)
        for j, (bn, (bc, ink)) in enumerate(BODIES.items()):   # accent on each body finish
            bx = cx + 4 + j * 20
            a(f'<rect x="{bx*S}" y="{(cy+30)*S}" width="{18*S}" height="{22*S}" rx="{2*S}" fill="{bc}" stroke="#0002"/>')
            a(f'<rect x="{bx*S}" y="{(cy+30)*S}" width="{18*S}" height="{1*S}" fill="{col}"/>')        # pinstripe
            a(f'<circle cx="{(bx+6)*S}" cy="{(cy+39)*S}" r="{3.4*S}" fill="{col}" filter="url(#sh)"/>')  # knob cap
            a(f'<line x1="{(bx+6)*S}" y1="{(cy+39)*S}" x2="{(bx+6)*S}" y2="{(cy+36.4)*S}" stroke="#fff" stroke-width="1.6"/>')
            a(f'<rect x="{(bx+11.5)*S}" y="{(cy+35.5)*S}" width="{4.5*S}" height="{6.5*S}" rx=".8" fill="#f4f4f2" filter="url(#sh)"/>')  # keycap
            a(f'<rect x="{(bx+12.5)*S}" y="{(cy+36.3)*S}" width="{2.5*S}" height="{0.8*S}" fill="{col}"/>')
            a(f'<rect x="{(bx+3)*S}" y="{(cy+46)*S}" width="{12*S}" height="{1.2*S}" rx="2" fill="#000" opacity=".8"/>')  # fader slot
            a(f'<rect x="{(bx+8)*S}" y="{(cy+45.6)*S}" width="{1.6*S}" height="{2*S}" fill="{BRAND_RED}"/>')
            t(bn, bx + 9, cy + 54.5, 1.5, "#888", "middle")
        t(" · ".join(plugins), cx + 4, cy + 63, 2.3, col)
        t(f"{len(plugins)} PLUGIN" + ("S" if len(plugins) > 1 else ""), cx + 4, cy + 68.5, 1.8, "#999")
    a("</svg>")
    open("out/color_system.svg", "w").write("\n".join(o))
