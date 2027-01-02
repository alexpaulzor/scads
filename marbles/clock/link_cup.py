#!/usr/bin/env python3
"""Magnet carrier for one #40 link, 3 plies (Alex's layout, 2027-01-02):
    chain -> link plate -> wood 0 -> magnet on its steel bracket -> wood 1 -> wood 2
No window, no recess plies. Front view: x along the chain, y = 0 the chain's pin line, -y = OUTSIDE the loop.
  wood 0  75 x 45 T: a 24 wide tab carries the two M3.0 on the 12.7 pitch; the body starts below the neighbouring links
  wood 1  75 x 30 solid; wood 2  75 x 30 with the cup(s). Both stop below the chain screws, whose heads stay in the open.
  The magnet bracket's own 51.8 hole pair takes the two M3s that hold the sandwich: below the chain line, heads in the open.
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
HW, TAB, TOP, SH, BOT, FIL = 37.5, 12.0, 7.5, -7.5, -37.5, 3.0
CY = (SH+BOT)/2                                       # cup and magnet centre
HY = CY+4.7                                           # bracket hole line (magnet centre 4.7 outside it: A 3.1-4.3, B 6.2)
CH, BR = [(-P/2, 0.0), (P/2, 0.0)], [(-25.9, HY), (25.9, HY)]
LOW = [(-HW+7.5, BOT+7.5), (HW-7.5, BOT+7.5)]          # spare corner holes
CUPS = {"W2a": [(0.0, CY)], "W2b": [(-RB, CY), (RB, CY)]}
HEAD_R, HEAD_H, NUT_R, NUT = 2.85, 1.65, 3.2, 2.4
PLATE_FACE, PIN_END, CLIP_END, PH2 = 7.3, 8.25, 9.95, 6.0   # from the chain's centreplane (ANSI nominals, as sprocket_parts.py)


def hs(p, d): return unary_union([Point(q).buffer(d/2, 64) for q in p])
def tee():
    g = unary_union([box(-TAB, SH-1, TAB, TOP), box(-HW, BOT, HW, SH)])
    for s in (-1, 1):                                  # fillets in the two inside corners
        g = g.union(box(min(s*TAB, s*(TAB+FIL)), SH, max(s*TAB, s*(TAB+FIL)), SH+FIL).difference(Point(s*(TAB+FIL), SH+FIL).buffer(FIL, 64)))
    return g.buffer(0)
body = box(-HW, BOT, HW, SH)
PARTS = {"W0": tee().difference(hs(CH+BR+LOW, M3)), "W1": body.difference(hs(BR+LOW, M3)),
         "W2a": body.difference(unary_union([hs(BR+LOW, M3), hs(CUPS["W2a"], CUP)])), "W2b": body.difference(unary_union([hs(BR+LOW, M3), hs(CUPS["W2b"], CUP)]))}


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
    for n, g in PARTS.items(): b = g.bounds; o.append((g.is_valid and g.geom_type == "Polygon", f"{n}: one piece, {b[2]-b[0]:.0f} x {b[3]-b[1]:.0f}"))
    for n, hl in (("W0", [(p, M3) for p in CH+BR+LOW]), ("W2a", [(p, M3) for p in BR+LOW]+[(p, CUP) for p in CUPS["W2a"]]), ("W2b", [(p, M3) for p in BR+LOW]+[(p, CUP) for p in CUPS["W2b"]])):
        out = Polygon(PARTS[n].exterior); w = min(math.dist(a, c)-da/2-dc/2 for i, (a, da) in enumerate(hl) for c, dc in hl[:i]); e = min(out.exterior.distance(Point(p))-d/2 for p, d in hl)
        o.append((w >= WOOD and e >= WOOD, f"{n}: least wood between holes {w:.1f}, to an edge {e:.1f}"))
    for nm, r in (("straight", None), ("on the 68T", CL.pr(68)), ("on the 26T", CL.pr(26))):   # a 15T leaves 0.0 to the next plates: 26T is the smallest
        _, links, pins = chain(r); w0 = PARTS["W0"]
        a = min(w0.distance(Point(p)) for p in pins)-2.5; b = min(w0.distance(l) for l in links); c = min(Point(q).distance(l) for q in BR+LOW for l in chain(r)[1]+[LineString(CH).buffer(PH2)])-HEAD_R
        o.append((min(a, b, c) > 0, f"chain {nm}: wood 0 clears the neighbours' pin ends by {a:.1f} and their plates by {b:.1f}; magnet-bolt heads clear the chain by {c:.1f}"))
    o.append((-HEAD_R-SH > 1, f"chain-screw heads (on wood 0's front) clear woods 1, 2 by {-HEAD_R-SH:.1f}"))
    sink = RB-math.sqrt(RB**2-36); o.append((sink < T, f"ball sinks {sink:.2f} in wood 2; ball to magnet {2*T-sink:.2f} (same as f77)"))
    o.append((min(math.dist(a, b) for c in CUPS.values() for a in c for b in BR+LOW)-RB-NUT_R > 0, f"front nuts clear a seated ball by {min(math.dist(a, b) for c in CUPS.values() for a in c for b in BR+LOW)-RB-NUT_R:.1f}"))
    far = T+2*PLATE_FACE
    o.append((True, f"chain screw: wood 0 + link = {far:.1f}: M3 x 25 leaves {25-far:.1f} (nyloc 4.0), tail {25-T-PLATE_FACE:.1f} from the chain's centreplane"))
    for m in (4, 6, 8): L = T+m+2*T+NUT; o.append((True, f"magnet bolt with magnet + bracket {m} thick: {L:.1f} needed -> M3 x {20 if L <= 20 else 25}"))
    for n, g in zip("AB", brackets()):
        ov = {"top": g.bounds[3]-SH, "bottom": BOT-g.bounds[1], "left": -HW-g.bounds[0], "right": g.bounds[2]-HW}; o.append((True, f"bracket {n} sticks out past woods 1, 2 by: " + ", ".join(f"{k} {v:.1f}" for k, v in ov.items() if v > 0.05)))
    return o


def draw():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle
    from bucket_wheel import VIEWS
    W, D = "#e3c492", "#5c3b17"; fig, axs = plt.subplots(2, 3, figsize=(18, 9.6)); axs = axs.flat
    def pl(a, g, al=1, z=3): a.fill(*g.exterior.xy, fc=W, ec=D, alpha=al, zorder=z); [a.fill(*i.xy, fc="w", ec=D, lw=.9, zorder=z+.5) for i in g.interiors]
    def ch(a, z):
        p, l, _ = chain(); [a.fill(*q.exterior.xy, fc="#cfd4da", ec="#555", lw=.9, zorder=z) for q in l+[LineString(CH).buffer(PH2)]]; [a.add_patch(Circle(q, 2, fc="#888", ec="#444", zorder=z+.2)) for q in p]
    for a, n, t in ((axs[0], "W0", "Wood 0: 75 x 45, next to the chain"), (axs[1], "W1", "Wood 1: 75 x 30"), (axs[2], "W2a", "Wood 2: one ball"), (axs[3], "W2b", "Wood 2: two balls (alternative)")):
        if n == "W0": ch(a, 1)
        pl(a, PARTS[n], .9 if n == "W0" else 1); a.set_title(t, fontsize=13, loc="left")
        for c in CUPS.get(n, []): a.add_patch(Circle(c, RB, fill=False, ec="#2c4a63", zorder=6))
        if n == "W0":
            for g, c in zip(brackets(), ("#2b6cb0", "#b83280")): a.plot(*g.exterior.xy, color=c, lw=1.2, ls="--", zorder=6)
            a.text(-37, -50, "bracket A", color="#2b6cb0", fontsize=10); a.text(18, -50, "bracket B", color="#b83280", fontsize=10)
    a = axs[4]; ch(a, 1); pl(a, PARTS["W0"], 1, 2); pl(a, PARTS["W1"], 1, 3); pl(a, PARTS["W2a"], 1, 4); [a.add_patch(Circle(q, HEAD_R, fc="#c0392b", zorder=8)) for q in CH]; [a.add_patch(Circle(q, NUT_R, fc="#555", zorder=8)) for q in BR]; a.add_patch(Circle((0, CY), RB, fc="#5b8db8", ec="#2c4a63", zorder=9)); a.set_title("Assembled, from the ball side", fontsize=13, loc="left")
    for a in list(axs)[:5]: a.set_xlim(-60, 60); a.set_ylim(-55, 14)
    a = axs[5]; a.set_title("From the end of the chain", fontsize=13, loc="left"); mg = 4.0; br = 2.0
    def R(x, w, y0, y1, c, z=3): a.add_patch(Rectangle((x, y0), w, y1-y0, fc=c, ec="k", lw=.8, zorder=z))
    for s in (1, -1): R(5.8 if s > 0 else -7.3, 1.5, -6, 6, "#9aa3ad"); R(4.2 if s > 0 else -5.7, 1.5, -6, 6, "#cfd4da")
    R(-4, 8, -4, 4, "#dfe3e7"); f = PLATE_FACE; R(f, T, BOT, TOP, W); R(f+T, br, -36, -9, "#8d99a6"); R(f+T+br, mg, CY-7.5, CY+7.5, "#444"); x1 = f+T+br+mg
    R(x1, T, BOT, SH, W); R(x1+T, T, BOT, CY-6, W); R(x1+T, T, CY+6, SH, W); a.add_patch(Circle((x1+2*T+math.sqrt(RB**2-36), CY), RB, fc="#5b8db8", ec="#2c4a63", zorder=2))
    R(f+T-25, 25, -1.5, 1.5, "#c0392b", 2); R(f+T, HEAD_H, -HEAD_R, HEAD_R, "#c0392b", 5); R(-7.3-4, 4, -2.75, 2.75, "#e8a79f", 5)
    R(f-HEAD_H, HEAD_H, HY-HEAD_R, HY+HEAD_R, "#555", 5); R(f, 20, HY-1.5, HY+1.5, "#777", 6); R(f+T+br, NUT, HY-2.75, HY+2.75, "#222", 7); R(x1+2*T, NUT, HY-2.75, HY+2.75, "#222", 7)
    for xy, to, s in (((0, 6), (-6, 13), "chain"), ((f+1.3, 7), (10, 14), "wood 0"), ((x1+1, SH), (21, 3), "wood 1"), ((x1+4, SH), (29, -2), "wood 2"), ((f+T+1, -35), (-10, -40), "steel bracket"), ((f+T+br+2, CY-5), (-14, -31), "magnet"), ((f+T+br+1.2, HY+2.7), (-20, -13), "nut: clamps the\nbracket to wood 0"), ((f-HEAD_H, HY-2), (-20, -23), "head, below the chain")): a.annotate(s, xy, to, fontsize=10, zorder=12, arrowprops=dict(arrowstyle="-", lw=.8), bbox=dict(fc="white", ec="none", pad=1))
    a.set_xlim(-24, 42); a.set_ylim(-43, 17)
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
        for n, g in PARTS.items():
            f = quickplate.save_part(d/f"link_{n}.json", g, name=f"link_{n}", validate=False)
            for p in quickplate.plate([f], (300, 290), "ply3", HERE.parent/"gcode", f"link_{n}", verbose=False): print(f"{p.name}: ~{ala_carte.cut_time(p):.1f} min")
