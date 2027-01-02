#!/usr/bin/env python3
"""Magnet carrier for one #40 link: ONE shape, cut TWICE (Alex flipped it, 2027-01-02):
    chain -> link plate -> wood A -> wood B -> magnet facing back at the chain, on its bracket. No rear layer.
    The balls sit on wood A's chain side, straight outside the chain and in the same plane as it.
Front view: x along the chain, y = 0 the pin line, -y = OUTSIDE the loop. Every hole through every layer.
  body     just the hull of 6 mm of wood round the cups and R6 round the 2 magnet screws (Alex: no bigger than it must be)
  tab      the link plate's own outline (radius 6 round each pin); the inside corners follow the next links, 0.7 off them
  2 cups   12.0, 19.05 apart; a ball sits on wood A's rim and never reaches wood B
  screws   M3 on the 12.7 pitch: heads on wood B, in the open above the magnet
           M3 through the bracket's own 51.8 hole pair, below the chain line
    python3 marbles/clock/link_cup.py [--alacarte]"""
import math, sys
from pathlib import Path
import numpy as np
from shapely.geometry import Point, Polygon, LineString, box
from shapely.affinity import rotate, translate
from shapely.ops import unary_union
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
T, M3, CUP, RB, P, WOOD = 2.63, 3.0, 12.0, 19.05/2, 12.7, 4.0
PH2 = 6.0                                             # half a #40 link plate's height = its end radius
TAB = P/2+PH2
RI = 1.5*P-TAB                                        # inside corners: centred on the next pin, 0.7 off its link plate
BUF = 6.0
HY = -14.3                                            # magnet screws: as near the chain as the hull clears the next links
CY = HY-4.7                                           # cups = magnet centre (4.7 outside the bracket's hole line: A 3.1-4.3, B 6.2)
CH, BR = [(-P/2, 0.0), (P/2, 0.0)], [(-25.9, HY), (25.9, HY)]
CUPS = [(-RB, CY), (RB, CY)]
HEAD_R, HEAD_H, NUT_R, NUT = 2.85, 1.65, 3.2, 2.4
PLATE_FACE, PIN_END, CLIP_END = 7.3, 8.25, 9.95   # from the chain's centreplane (ANSI nominals, as sprocket_parts.py)


def hs(p, d): return unary_union([Point(q).buffer(d/2, 64) for q in p])
def shape():
    hull = unary_union([Point(c).buffer(CUP/2+BUF, 96) for c in CUPS]+[Point(q).buffer(BUF, 96) for q in BR]).convex_hull
    neck = unary_union([LineString(CH).buffer(PH2, 96), box(-TAB, CY, TAB, 0)])
    N, S = np.array([1.5*P, 0.0]), np.array(BR[1]); d = S-N; L = np.hypot(*d); d = d/L; c = (RI+BUF)/L     # one line tangent to the next link's
    nrm = d*c+np.array([d[1], -d[0]])*math.sqrt(1-c*c)                                                    # clearance circle and to the screw boss
    a1 = math.atan2(nrm[1], nrm[0]) % (2*math.pi); arc = [N+RI*np.array([math.cos(a), math.sin(a)]) for a in np.linspace(math.pi, a1, 60)]
    flank = Polygon([(0, 0)]+[tuple(q) for q in arc]+[tuple(S-BUF*nrm), tuple(S), (0, CY)]); mirror = Polygon([(-x, y) for x, y in flank.exterior.coords])
    return unary_union([hull, neck, flank.buffer(1e-6), mirror.buffer(1e-6)])


OUT = Polygon(shape().exterior)
PART = OUT.difference(unary_union([hs(CH+BR, M3), hs(CUPS, CUP)]))


def brackets():
    import endcap2 as E
    m = E.HOLE_MID; return [translate(rotate(translate(g, -m[0], -m[1]), -E.ROT-90, origin=(0, 0)), 0, HY) for g in E.brackets()[:2]]


def chain(r=None, n=4):
    """(pin centres, outer-plate outlines) of the links either side, straight or wrapped round radius r (centre at +y)"""
    pins = []
    for k in range(-n, n+2):
        s = (k-.5)*P
        if r is None: pins.append((s, 0.0))
        else: a = 2*math.asin(P/2/r)*(k-.5); c = math.sqrt(r*r-P*P/4); pins.append((r*math.sin(a), c-r*math.cos(a)))
    links = [LineString([pins[i], pins[i+1]]).buffer(PH2) for i in range(0, len(pins)-1) if (i-n) % 2 == 0 and i != n]
    return pins, links, [p for i, p in enumerate(pins) if i not in (n, n+1)]


def checks():
    import chain_loop as CL
    o = []
    g = PART; b = g.bounds; o.append((g.is_valid and g.geom_type == "Polygon", f"one piece, {b[2]-b[0]:.1f} x {b[3]-b[1]:.1f}; tab R{PH2:.1f}, inside corners R{RI:.1f}; {g.area/100:.1f} cm2 (the 75 x 45 one was 23.6)"))
    hl = [(p, M3) for p in CH+BR]+[(p, CUP) for p in CUPS]; w = min(math.dist(a, c)-da/2-dc/2 for i, (a, da) in enumerate(hl) for c, dc in hl[:i]); e = min(OUT.exterior.distance(Point(p))-d/2 for p, d in hl)
    o.append((w >= WOOD and e >= WOOD, f"least wood between holes {w:.1f}, to an edge {e:.1f}"))
    o.append((PART.symmetric_difference(rotate(PART, 0).__class__([(-x, y) for x, y in PART.exterior.coords], [[(-x, y) for x, y in i.coords] for i in PART.interiors])).area < .05, "left and right match: any layer can be flipped"))
    for nm, r in (("straight", None), ("on the 68T", CL.pr(68)), ("on the 26T", CL.pr(26))):   # a 15T leaves 0.0 to the next plates: 26T is the smallest
        _, links, pins = chain(r); w0 = PART
        a = min(w0.distance(Point(p)) for p in pins)-2.5; b = min(w0.distance(l) for l in links); c = min(Point(q).distance(l) for q in BR for l in chain(r)[1]+[LineString(CH).buffer(PH2)])-HEAD_R
        o.append((min(a, c) > .5 and b > -.5, f"chain {nm}: wood A clears the neighbours' pin ends by {a:.1f} and their plates by {b:.1f}; magnet-bolt heads clear the chain by {c:.1f}"))
    sink = RB-math.sqrt(RB**2-36); bc = PLATE_FACE-(RB-sink)
    o.append((sink < T, f"ball sinks {sink:.2f} into wood A's {T}; ball to magnet face {2*T-sink:.2f} if the magnet touches wood B (same as f77)"))
    o.append((abs(bc) < 1, f"ball centre is {abs(bc):.2f} off the chain's centreplane; ball spans {bc-RB:+.1f} .. {bc+RB:+.1f}, chain pins +-{PIN_END}"))
    for nm, r in (("straight", None), ("on the 68T", CL.pr(68)), ("on the 26T", CL.pr(26))):
        m = min(Point(c).distance(l) for c in CUPS for l in chain(r)[1]+[LineString(CH).buffer(PH2)])-RB; o.append((m > 1, f"chain {nm}: balls clear the link plates by {m:.1f}"))
    o.append((min(math.dist(a, b) for a in CUPS for b in BR)-RB-HEAD_R > 0, f"screw heads beside the balls clear them by {min(math.dist(a, b) for a in CUPS for b in BR)-RB-HEAD_R:.1f}"))
    need = 2*T+2*PLATE_FACE+4.0; o.append((need <= 25, f"chain screw: 2 woods + link + nyloc = {need:.1f}: M3 x 25; far tail {25-2*T-PLATE_FACE:.1f} from the centreplane"))
    for m in (4, 6, 8): x = PLATE_FACE+2*T+m+NUT; o.append((True, f"magnet + bracket {m} thick: wood side reaches {x:.1f} from the chain's centreplane (screw {2*T+m+NUT:.1f} long at least)"))
    for n, g in zip("AB", brackets()): d = g.difference(OUT); o.append((True, f"bracket {n}: sticks out past the wood by up to {max(OUT.distance(Point(q)) for q in g.exterior.coords):.1f} ({100*d.area/g.area:.0f} % of its outline)"))
    A = brackets()[0]; o.append((A.bounds[3] < -HEAD_R, f"bracket A's top edge (untrimmed) clears the chain-screw heads by {-HEAD_R-A.bounds[3]:.1f}"))
    return o


def draw():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle
    from bucket_wheel import VIEWS
    W, D = "#e3c492", "#5c3b17"; fig, axs = plt.subplots(2, 2, figsize=(15, 10.5)); axs = list(axs.flat)
    def pl(a, g, al=1, z=3): a.fill(*g.exterior.xy, fc=W, ec=D, alpha=al, zorder=z); [a.fill(*i.xy, fc="w", ec=D, lw=.9, zorder=z+.5) for i in g.interiors]
    def ch(a, z):
        p, l, _ = chain(); [a.fill(*q.exterior.xy, fc="#cfd4da", ec="#555", lw=.9, zorder=z) for q in l+[LineString(CH).buffer(PH2)]]; [a.add_patch(Circle(q, 2, fc="#888", ec="#444", zorder=z+.2)) for q in p]
    a = axs[0]; pl(a, PART); a.set_title("The one shape, cut 2: {:.0f} x {:.0f}".format(OUT.bounds[2]-OUT.bounds[0], OUT.bounds[3]-OUT.bounds[1]), fontsize=14, loc="left")
    a = axs[1]; ch(a, 1); pl(a, PART, .85); a.set_title("Wood A on the chain, with your two brackets", fontsize=14, loc="left")
    for g, c, n, x in zip(brackets(), ("#2b6cb0", "#b83280"), "AB", (-37, 20)): a.plot(*g.exterior.xy, color=c, lw=1.2, ls="--", zorder=6); a.text(x, -50, f"bracket {n}", color=c, fontsize=11)
    a = axs[2]; pl(a, PART, 1, 1); [a.add_patch(Circle(q, RB, fc="#5b8db8", ec="#2c4a63", zorder=3)) for q in CUPS]; [a.add_patch(Circle(q, HEAD_R, fc="#555", zorder=3)) for q in BR]; ch(a, 5); [a.add_patch(Circle(q, 3, fc="#c0392b", zorder=8)) for q in CH]; a.set_title("Assembled, from the chain side", fontsize=14, loc="left")
    for a in axs[:3]: a.set_xlim(-60, 60); a.set_ylim(-55, 14)
    a = axs[3]; a.set_title("From the end of the chain", fontsize=14, loc="left"); mg, br = 4.0, 2.0
    def R(x, w, y0, y1, c, z=3): a.add_patch(Rectangle((x, y0), w, y1-y0, fc=c, ec="k", lw=.8, zorder=z))
    for s in (1, -1): R(5.8 if s > 0 else -7.3, 1.5, -6, 6, "#9aa3ad"); R(4.2 if s > 0 else -5.7, 1.5, -6, 6, "#cfd4da")
    R(-4, 8, -4, 4, "#dfe3e7"); f = PLATE_FACE; lo = OUT.bounds[1]; x1 = f+2*T
    for x in (f, f+T): R(x, T, CY+6, PH2, W); R(x, T, lo, CY-6, W)
    R(x1, mg, CY-7.5, CY+7.5, "#444"); R(x1+mg, br, lo+1, -6, "#8d99a6"); a.add_patch(Circle((f-math.sqrt(RB**2-36), CY), RB, fc="#5b8db8", ec="#2c4a63", zorder=2)); a.plot([0, 0], [-40, 12], color="#888", lw=1, ls=":", zorder=9)
    R(x1-25, 25, -1.5, 1.5, "#c0392b", 4); R(x1, HEAD_H, -HEAD_R, HEAD_R, "#c0392b", 5); R(-f-4, 4, -2.75, 2.75, "#e8a79f", 5)
    R(f-HEAD_H, HEAD_H, HY-HEAD_R, HY+HEAD_R, "#555", 1.5); R(f, 2*T+mg+br+NUT+1, HY-1.5, HY+1.5, "#777", 6); R(x1, NUT, HY-2.75, HY+2.75, "#222", 7); R(x1+mg+br, NUT, HY-2.75, HY+2.75, "#222", 7)
    for xy, to, s in (((-2, 6), (-14, 13), "chain"), ((f+1.3, 6), (4, 15), "wood A"), ((f+T+1.3, 6), (16, 14), "wood B"), ((x1+mg+1, lo+2), (24, -38), "steel bracket"), ((x1+2, CY-6), (26, -29), "magnet, facing\nthe chain"), ((x1+1.2, HY+2.7), (24, -4), "nut: holds the bracket\noff the wood"), ((-9, CY), (-27, -24), "ball, centred\non the chain")): a.annotate(s, xy, to, fontsize=10.5, zorder=12, arrowprops=dict(arrowstyle="-", lw=.8), bbox=dict(fc="white", ec="none", pad=1))
    a.set_xlim(-28, 46); a.set_ylim(-45, 18)
    for a in axs: a.set_aspect("equal"); a.axis("off")
    fig.tight_layout(); fig.savefig(VIEWS/"link_cup.png", dpi=90)


if __name__ == "__main__":
    bad = False
    for ok, t in checks(): print("OK  " if ok else "BAD ", t); bad |= not ok
    draw()
    if bad: sys.exit(1)
    if "--alacarte" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate, ala_carte
        d = HERE.parent/"parts"/"link_cup"; d.mkdir(parents=True, exist_ok=True)
        f = quickplate.save_part(d/"link_cup.json", PART, name="link_cup", validate=False)
        for n in (1, 2):
            for p in quickplate.plate([f]*n, (300, 290), "ply3", HERE.parent/"gcode", f"linkcup_x{n}", rot_step=180, verbose=False): print(f"{p.name}: ~{ala_carte.cut_time(p):.1f} min")
