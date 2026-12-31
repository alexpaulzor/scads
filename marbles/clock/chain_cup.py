#!/usr/bin/env python3
"""Magnet CHAIN CUP (Alex 2026-12-31): bolts to one #40 link with 2 x M3 on the 12.7 pitch, in place of two pins that share
an outer plate. The first one is also the pickup test piece; Alex sorts out what holds it. No test-only parts.
Two swappable faces: one ball, or two.
Frame: x along the chain, y across, origin = cup/magnet centre = the link's centre. Stack, chain side to ball side:
  K  back    x1: 2 x M3.0 at +-6.35 (chain), heads INSIDE the window, SPACER nuts behind
  W  window  x3 (4 cut): closed frame round the magnet; ALSO the grinding gauge
  S  solid   x1: magnet face pressed against it (the 2 chain-screw heads + card behind the bracket do the pressing)
  C1 / C2 face x1: one 12.0 cup in the middle, or two 12.0 cups 19.05 apart along the chain
6 stack M3s (4 corners + 2 through the bracket's 51.8 hole pair): heads on the chain side, nuts on the ball side.
    python3 marbles/clock/chain_cup.py [--alacarte]"""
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
PITCH = 12.7
CH = [(-PITCH/2, 0.0), (PITCH/2, 0.0)]                # chain screws
# #40 chain, half widths from its centreplane (sprocket_parts.py / MAKEIT_3ARM; plate face from ANSI nominals = ESTIMATE)
PLATE_FACE, PIN_END, CLIP_END, PLATE_H2 = 7.3, 8.25, 9.95, 6.0
NUT, NYLOC, HEAD = 2.4, 4.0, 1.65
SPACER = 2*NUT                                        # two M3 nuts between K and the link plate
CUPS = {"C1": [(0.0, 0.0)], "C2": [(-RB, 0.0), (RB, 0.0)]}


def hs(p, d): return [Point(q).buffer(d/2, 64) for q in p]
def plate(cut): return box(-L/2, -W/2, L/2, W/2).difference(unary_union(cut))
PARTS = {
    "K": plate(hs(CORNER+MID+BR+CH, M3)),
    "W": plate(hs(CORNER, M3)+[WINDOW]),
    "S": plate(hs(CORNER+MID+BR, M3)),
    "C1": plate(hs(CORNER+MID+BR, M3)+hs(CUPS["C1"], CUP)),
    "C2": plate(hs(CORNER+MID+BR, M3)+hs(CUPS["C2"], CUP))}
QTY = {"K": 1, "W": 4, "S": 1, "C1": 1, "C2": 1}


def brackets():
    """A and B outlines in this frame (from the photo traces in endcap2), magnet centre near the origin"""
    m = E.HOLE_MID; out = []
    for g in E.brackets()[:2]:
        g = rotate(translate(g, -m[0], -m[1]), -E.ROT-90, origin=(0, 0)); out.append(translate(g, 0, HOLE_Y))
    return out


def checks():
    o = []; sink = RB-math.sqrt(RB**2-(CUP/2)**2)
    for n, g in PARTS.items(): o.append((g.is_valid and g.geom_type == "Polygon", f"{n}: one valid piece {g.bounds[2]-g.bounds[0]:.0f} x {g.bounds[3]-g.bounds[1]:.0f}"))
    for n, hl in (("K", [(p, M3) for p in CORNER+MID+BR+CH]), ("S", [(p, M3) for p in CORNER+MID+BR]),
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
    s = (1+3+2)*T
    for k, l in ((3, 20), (4, 25)): t = (3+k)*T; o.append((l-t >= NUT, f"stack K + {k}W + S + C = {t:.2f}: M3 x {l} leaves {l-t:.2f} for a plain nut"))
    back = PLATE_FACE+SPACER
    o.append((back-HEAD > CLIP_END, f"K's back sits {back:.1f} from the chain's centreplane: stack-screw heads reach {back-HEAD:.2f}, past pins ({PIN_END}) and clip-link pins ({CLIP_END})"))
    need = T+SPACER+2*PLATE_FACE+NYLOC
    o.append((need <= 30, f"chain screw: K {T} + spacer nuts {SPACER} + link {2*PLATE_FACE:.1f} + nyloc {NYLOC} = {need:.1f}: M3 x 30, {30-need:.1f} over"))
    o.append((3*T > HEAD, f"window depth {3*T:.2f} less the {HEAD} chain-screw heads = {3*T-HEAD:.2f} for magnet + bracket ({4*T-HEAD:.2f} with the 4th W)"))
    import chain_loop as CL
    for nm, R in (("26T", CL.pr(26)), ("68T", CL.pr(68))):
        a = math.degrees(8*PITCH/R); q = translate(box(-L/2, -W/2, L/2, W/2), 0, R)
        o.append((q.distance(rotate(q, -a, origin=(0, 0))) > 0, f"cups every 8 links on the {nm}: {q.distance(rotate(q, -a, origin=(0, 0))):.1f} between neighbours"))
        o.append((True, f"  {nm}: cap-bolt heads reach {2*T+2.75:.1f} from the centreplane (2 tooth plies + cap + M5 button); K's screw heads are {back-HEAD-(2*T+2.75):.1f} further out"))
    for n, g in zip("AB", brackets()):
        o.append((True, f"bracket {n}: {100*g.difference(WINDOW).area/g.area:.0f} % of the traced outline is outside the window (to grind off)"))
    o.append((True, "pull-back (mm, sideways at the cup) for 1.06 m/s = 1.06 x period / 6.283: " + ", ".join(f"{t:.1f} s -> {1060*t/2/math.pi:.0f}" for t in (1.6, 1.7, 1.8, 1.9, 2.0))))
    return o


def draw(path):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle
    fig, axs = plt.subplots(2, 3, figsize=(17, 9)); axs = axs.flat
    note = {"K": "back, bolts to the chain, cut 1", "W": "window + grinding gauge, cut 4, use 3", "S": "solid, cut 1", "C1": "one-ball face, cut 1", "C2": "two-ball face, cut 1"}
    for a, (n, g) in zip(axs, PARTS.items()):
        a.fill(*g.exterior.xy, fc="#e3c492", ec="#5c3b17")
        for i in g.interiors: a.fill(*i.xy, fc="w", ec="#5c3b17")
        b = g.bounds; a.set_title(f"{n}  {b[2]-b[0]:.0f} x {b[3]-b[1]:.0f}  {note[n]}", fontsize=12, loc="left"); a.set_aspect("equal"); a.axis("off")
        if n == "K":
            for q in CH: a.add_patch(Circle(q, 3.1, fill=False, ec="#c0392b"))
            a.annotate("12.7 apart:\none #40 link", (0, -2), (-13, -34), fontsize=10, color="#c0392b", arrowprops=dict(arrowstyle="-", color="#c0392b"))
        if n == "W":
            for m, br, c in zip("AB", brackets(), ("#2b6cb0", "#b83280")): a.plot(*br.exterior.xy, color=c, lw=1.2, ls="--"); a.text(-39 if m == "A" else 10, -33, f"bracket {m}", color=c, fontsize=9)
        for c in CUPS.get(n, []): a.add_patch(Circle(c, RB, fill=False, ec="#2c4a63"))
    a = axs[5]; a.set_title("From the edge (chain runs left-right)", fontsize=12, loc="left"); b = PLATE_FACE+SPACER
    for k in range(-3, 3):
        o_ = k % 2 != 0; x = (k+.5)*PITCH; f0 = (PLATE_FACE-1.5) if o_ else PLATE_FACE-3.1
        for sg in (1, -1): a.add_patch(Rectangle((x-6, f0 if sg > 0 else -f0-1.5), PITCH+12, 1.5, fc="#9aa3ad", ec="k", lw=.5))
    for k in range(-2, 4): x = (k-.5)*PITCH; a.add_patch(Rectangle((x-3.97, -3.97), 7.94, 7.94, fc="#cfd4da", ec="k", lw=.5))
    for x in (-PITCH/2, PITCH/2):
        a.add_patch(Rectangle((x-1.5, b+T-30), 3, 30, fc="#c0392b")); a.add_patch(Rectangle((x-2.85, b+T), 5.7, HEAD, fc="#c0392b"))
        for q in (0, 1): a.add_patch(Rectangle((x-2.75, PLATE_FACE+q*NUT), 5.5, NUT, fc="#e8a79f", ec="k", lw=.5))
        a.add_patch(Rectangle((x-2.75, -PLATE_FACE-NYLOC), 5.5, NYLOC, fc="#e8a79f", ec="k", lw=.5))
    y = b
    for n, k, segs in (("K", 1, [(-40, 40)]), ("W", 3, [(-40, -35), (35, 40)]), ("S", 1, [(-40, 40)]), ("C", 1, [(-40, -6), (6, 40)])):
        y0 = y
        for _ in range(k):
            for x0, x1 in segs: a.add_patch(Rectangle((x0, y), x1-x0, T, fc="#e3c492", ec="k", lw=.6, zorder=1 if n == "K" else 2))
            y += T
        a.text(-43 - (6 if n == "S" else 0), (y0+y)/2, n, va="center", ha="right")
    f = b+4*T; a.add_patch(Rectangle((-22, f-4), 44, 4, fc="#444")); a.add_patch(Rectangle((-32, f-6), 64, 2, fc="#8d99a6")); a.text(-20, f-3.3, "magnet (sketched)", color="w", fontsize=8)
    a.add_patch(Circle((0, b+6*T+math.sqrt(RB**2-36)), RB, fc="#5b8db8", ec="#2c4a63"))
    a.text(24, -14, "2 x M3 x 30\nin place of pins", color="#c0392b", fontsize=10); a.set_xlim(-55, 62); a.set_ylim(-20, 50); a.set_aspect("equal"); a.axis("off")
    fig.tight_layout(); fig.savefig(path, dpi=100)


def scad(path):
    y, s = 0, "// magnet chain cup, generated by chain_cup.py. face: \"C1\" or \"C2\"; explode in mm\nface = \"C1\"; explode = 0; $fn = 64;\n"
    for n, g in PARTS.items():
        rings = [list(g.exterior.coords)[:-1]]+[list(i.coords)[:-1] for i in g.interiors]; pts, paths = [], []
        for r in rings: paths.append(list(range(len(pts), len(pts)+len(r)))); pts += [[round(c, 3) for c in p] for p in r]
        s += f"module {n}() linear_extrude({T}) polygon({pts}, {paths});\n"
    s += f"module at(i) translate([0, 0, i*({T}+explode)]) children();\ncolor(\"burlywood\") {{ at(0) K(); at(1) W(); at(2) W(); at(3) W(); at(4) S(); at(5) if (face == \"C1\") C1(); else C2(); }}\n"
    s += f"color(\"firebrick\") for (x = [-{PITCH/2}, {PITCH/2}]) translate([x, 0, {T}-30]) cylinder(d = 3, h = 30);\n"
    Path(path).write_text(s)


if __name__ == "__main__":
    bad = False
    for ok, t in checks(): print("OK  " if ok else "BAD ", t); bad |= not ok
    draw(HERE.parent/"views"/"chain_cup.png"); scad(HERE/"chain_cup.scad")
    if bad: sys.exit(1)
    if "--alacarte" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate, ala_carte
        out = HERE.parent/"parts"/"chain_cup"; out.mkdir(parents=True, exist_ok=True)
        for n, g in PARTS.items():
            f = quickplate.save_part(out/f"cup_{n}.json", g, name=f"cup_{n}", validate=False)
            for p in quickplate.plate([f], (300, 290), "ply3", HERE.parent/"gcode", f"cup_{n}", verbose=False): print(f"{p.name} ({len(p.name)} ch): ~{ala_carte.cut_time(p):.1f} min, cut {QTY[n]}")
