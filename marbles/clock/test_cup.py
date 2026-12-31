#!/usr/bin/env python3
"""One magnet TEST CUP on the end of the 1 m 2020 pendulum (Alex /makeit 2026-12-31): does a cup grab 19.05 balls out of
a loose bag at swing speed? Two swappable faces: one ball, or two. Footprint = the chain cup's 80 x 40.
Cup plies: x along the 80 side, origin = cup/magnet centre. On the pendulum the 80 side lies ACROSS the beam, along the
swing, as a chain cup lies when it passes under the bottom sprocket (red team M1). Stack, back to front:
  K  carrier x2, 80 x 80 (its own frame: u UP the beam, v across): 2 x M5.0 into the 2020's slot, cup past the beam's end
  W  window  x3 (4 cut), 80 x 40: closed frame round the magnet; ALSO the grinding gauge. Pack card behind the bracket so
     the magnet is pressed onto S (red team B1: otherwise it floats and the pull roughly halves)
  S  solid   x1: magnet face against it
  C1 / C2 face x1: one 12.0 cup in the middle, or two 12.0 cups 19.05 apart along the swing
M3s run through everything: 4 corners + 2 through the bracket's own 51.8 hole pair.
    python3 marbles/clock/test_cup.py [--alacarte]"""
import math, sys
from pathlib import Path
from shapely.geometry import Point, Polygon, box
from shapely.affinity import rotate, translate
from shapely.ops import unary_union
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import endcap2 as E

T, M3, M5, CUP, RB, WOOD = 2.63, 3.0, 5.0, 12.0, 19.05/2, 3.5
L, W = 80.0, 40.0
IN3 = 7.5                                             # M3 pattern: half a 1515 in from the edge
CORNER = [(sx*(L/2-IN3), sy*(W/2-IN3)) for sx in (-1, 1) for sy in (-1, 1)]
MID = [(L/2-IN3, 0), (-(L/2-IN3), 0), (0, W/2-IN3), (0, -(W/2-IN3))]
HOLE_Y = 4.7                                          # bracket hole line above the magnet centre (A 3.1-4.3, B 6.2)
BR = [(-E.SPAN/2, HOLE_Y), (E.SPAN/2, HOLE_Y)]
WINDOW = Polygon([(35, -2.5), (35, 2.5), (22, 15), (-22, 15), (-35, 2.5), (-35, -2.5), (-22, -15), (22, -15)])
def turn(p): return (p[1], -p[0])                     # cup ply frame -> carrier frame (bracket hole line toward the beam)
KX = (-20.0, 60.0); KW = 80.0; BEAM_END = 21.0
K5 = [(30.0, 0.0), (50.0, 0.0), (50.0, 30.0), (50.0, -30.0)]
K3 = [turn(p) for p in CORNER+MID+BR]
CUPS = {"C1": [(0.0, 0.0)], "C2": [(-RB, 0.0), (RB, 0.0)]}


def hs(p, d): return [Point(q).buffer(d/2, 64) for q in p]
def plate(cut): return box(-L/2, -W/2, L/2, W/2).difference(unary_union(cut))
PARTS = {
    "K": box(KX[0], -KW/2, KX[1], KW/2).difference(unary_union(hs(K3, M3)+hs(K5, M5))),
    "W": plate(hs(CORNER, M3)+[WINDOW]),
    "S": plate(hs(CORNER+MID+BR, M3)),
    "C1": plate(hs(CORNER+MID+BR, M3)+hs(CUPS["C1"], CUP)),
    "C2": plate(hs(CORNER+MID+BR, M3)+hs(CUPS["C2"], CUP))}
QTY = {"K": 2, "W": 4, "S": 1, "C1": 1, "C2": 1}


def brackets():
    """A and B outlines in this frame (from the photo traces in endcap2), magnet centre near the origin"""
    m = E.HOLE_MID; out = []
    for g in E.brackets()[:2]:
        g = rotate(translate(g, -m[0], -m[1]), -E.ROT-90, origin=(0, 0)); out.append(translate(g, 0, HOLE_Y))
    return out


def checks():
    o = []; sink = RB-math.sqrt(RB**2-(CUP/2)**2)
    for n, g in PARTS.items(): o.append((g.is_valid and g.geom_type == "Polygon", f"{n}: one valid piece {g.bounds[2]-g.bounds[0]:.0f} x {g.bounds[3]-g.bounds[1]:.0f}"))
    for n, hl in (("K", [(p, M3) for p in K3]+[(p, M5) for p in K5]), ("S", [(p, M3) for p in CORNER+MID+BR]),
                  ("C1", [(p, M3) for p in CORNER+MID+BR]+[(p, CUP) for p in CUPS["C1"]]), ("C2", [(p, M3) for p in CORNER+MID+BR]+[(p, CUP) for p in CUPS["C2"]])):
        w = min(math.dist(a, b)-da/2-db/2 for i, (a, da) in enumerate(hl) for b, db in hl[:i])
        g = PARTS[n].bounds; e = min(min(a[0]-g[0], g[2]-a[0], a[1]-g[1], g[3]-a[1])-d/2 for a, d in hl)
        o.append((w >= WOOD and e >= WOOD, f"{n}: least wood between holes {w:.2f}, to an edge {e:.2f}"))
    w = min(WINDOW.distance(Point(p)) for p in CORNER)-M3/2; e = min(L/2-35, W/2-15)
    o.append((w >= WOOD and e >= WOOD, f"W: window to corner M3s {w:.2f}, to the edge {e:.2f}"))
    st = min(WINDOW.exterior.distance(Point(p)) for p in BR)
    o.append((st-2.5 >= 2, f"bracket hole centre to the window edge {st:.2f}: {st-2.5:.2f} steel left outside a 5.0 bracket hole"))
    o.append((sink < T, f"ball sinks {sink:.2f} into the {T} cup ply; ball to magnet {T-sink+T:.2f} with S, {T-sink:.2f} without (f77: 2 plies)"))
    head = min(math.dist(a, b) for c in CUPS.values() for a in c for b in CORNER+BR)-2.85-RB
    o.append((head > 0, f"M3 button heads clear a seated ball by {head:.2f} or more"))
    s = (2+3+2)*T; o.append((s+2.4 <= 25, f"stack 2K + 3W + S + C = {s:.2f}: M3 x 25 leaves {25-s:.2f} for the nut"))
    o.append((K5[0][0]-BEAM_END-5.5 > 0 and K5[0][0]-4.75-W/2 > 0, f"first M5: T-nut {K5[0][0]-BEAM_END-5.5:.1f} inside the beam end, head {K5[0][0]-4.75-W/2:.2f} clear of the stack"))
    for n, g in zip("AB", brackets()):
        o.append((True, f"bracket {n}: {100*g.difference(WINDOW).area/g.area:.0f} % of the traced outline is outside the window (to grind off)"))
    o.append((True, f"cup centre {1000+BEAM_END:.0f} and lowest edge {1000+BEAM_END-KX[0]:.0f} below the beam's top end"))
    o.append((True, "pull-back (mm, sideways at the cup) for 1.06 m/s = 1.06 x period / 6.283: " + ", ".join(f"{t:.1f} s -> {1060*t/2/math.pi:.0f}" for t in (1.6, 1.7, 1.8, 1.9, 2.0))))
    return o


def draw(path):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle
    fig, axs = plt.subplots(2, 3, figsize=(17, 9)); axs = axs.flat
    note = {"K": "carrier, cut 2", "W": "window + grinding gauge, cut 4, use 3", "S": "solid, cut 1", "C1": "one-ball face, cut 1", "C2": "two-ball face, cut 1"}
    for a, (n, g) in zip(axs, PARTS.items()):
        a.fill(*g.exterior.xy, fc="#e3c492", ec="#5c3b17")
        for i in g.interiors: a.fill(*i.xy, fc="w", ec="#5c3b17")
        b = g.bounds; a.set_title(f"{n}  {b[2]-b[0]:.0f} x {b[3]-b[1]:.0f}  {note[n]}", fontsize=12, loc="left"); a.set_aspect("equal"); a.axis("off")
        if n == "K": a.add_patch(Rectangle((BEAM_END, -10), 50, 20, fill=False, ec="#7f8b99", ls="--")); a.add_patch(Rectangle((-20, -40), 40, 80, fill=False, ec="#2b6cb0", ls=":")); a.text(33, 12, "2020 behind", fontsize=9, color="#555"); a.text(-19, -47, "cup goes here", fontsize=9, color="#2b6cb0")
        if n == "W":
            for m, br, c in zip("AB", brackets(), ("#2b6cb0", "#b83280")): a.plot(*br.exterior.xy, color=c, lw=1.2, ls="--"); a.text(-39 if m == "A" else 10, -33, f"bracket {m}", color=c, fontsize=9)
        for c in CUPS.get(n, []): a.add_patch(Circle(c, RB, fill=False, ec="#2c4a63"))
    a = axs[5]; y = 0; a.set_title("Stack from the edge (beam to the right = up)", fontsize=12, loc="left")
    a.add_patch(Rectangle((BEAM_END, -20), 65, 20, fc="#aab2bb", ec="k")); a.text(36, -12, "2020 pendulum")
    for n, k, segs in (("K", 2, [(-20, 60)]), ("W", 3, [(-20, -15), (15, 20)]), ("S", 1, [(-20, 20)]), ("C", 1, [(-20, -6), (6, 20)])):
        y0 = y
        for _ in range(k):
            for x0, x1 in segs: a.add_patch(Rectangle((x0, y), x1-x0, T, fc="#e3c492", ec="k", lw=.6))
            y += T
        a.text(-23 - (5 if n == "S" else 0), (y0+y)/2, n, va="center", ha="right")
    f = 5*T; a.add_patch(Rectangle((-7.5, f-4), 15, 4, fc="#444")); a.add_patch(Rectangle((-14, f-6), 28, 2, fc="#8d99a6")); a.add_patch(Rectangle((-14, 2*T), 28, f-6-2*T, fc="#c8931a"))
    a.annotate("card packing", (-12, 2*T+.9), (-42, -12), fontsize=9, arrowprops=dict(arrowstyle="-")); a.annotate("magnet on its bracket\n(thickness sketched)", (6, f-2), (30, 24), fontsize=9, arrowprops=dict(arrowstyle="-"))
    a.add_patch(Circle((0, 7*T+math.sqrt(RB**2-36)), RB, fc="#5b8db8", ec="#2c4a63")); a.set_xlim(-45, 90); a.set_ylim(-25, 42); a.set_aspect("equal"); a.axis("off")
    fig.tight_layout(); fig.savefig(path, dpi=100)


def scad(path):
    y, s = 0, "// magnet test cup, generated by test_cup.py. face: \"C1\" or \"C2\"; explode in mm\nface = \"C1\"; explode = 0; $fn = 64;\n"
    for n, g in PARTS.items():
        rings = [list(g.exterior.coords)[:-1]]+[list(i.coords)[:-1] for i in g.interiors]; pts, paths = [], []
        for r in rings: paths.append(list(range(len(pts), len(pts)+len(r)))); pts += [[round(c, 3) for c in p] for p in r]
        s += f"module {n}() linear_extrude({T}) polygon({pts}, {paths});\n"
    s += f"module at(i) translate([0, 0, i*({T}+explode)]) children();\ncolor(\"burlywood\") {{ at(0) K(); at(1) K(); at(2) rotate(-90) W(); at(3) rotate(-90) W(); at(4) rotate(-90) W(); at(5) rotate(-90) S(); at(6) rotate(-90) if (face == \"C1\") C1(); else C2(); }}\n"
    s += f"color(\"silver\") translate([{BEAM_END}, -10, -20]) cube([120, 20, 20]);\n"
    Path(path).write_text(s)


if __name__ == "__main__":
    bad = False
    for ok, t in checks(): print("OK  " if ok else "BAD ", t); bad |= not ok
    draw(HERE.parent/"views"/"test_cup.png"); scad(HERE/"test_cup.scad")
    if bad: sys.exit(1)
    if "--alacarte" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate, ala_carte
        out = HERE.parent/"parts"/"test_cup"; out.mkdir(parents=True, exist_ok=True)
        for n, g in PARTS.items():
            f = quickplate.save_part(out/f"cup_{n}.json", g, name=f"cup_{n}", validate=False)
            for p in quickplate.plate([f], (300, 290), "ply3", HERE.parent/"gcode", f"cup_{n}", verbose=False): print(f"{p.name} ({len(p.name)} ch): ~{ala_carte.cut_time(p):.1f} min, cut {QTY[n]}")
