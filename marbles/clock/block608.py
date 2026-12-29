#!/usr/bin/env python3
"""Wooden 608 pillow blocks for the top/bottom lever arms on a 1 m x 2020 F (Alex 2026-12-28, rev 3). Fixed 608s, no swivel.
Plates bolt flat to F's two y faces (square to the axle), so the bearings straddle F. No inside caps.

  FLUSH (Alex): the 8 rod runs NEARLY FLUSH along F's +x face (axis 15.5: rod 1.5 off the face, so the 608's turning inner race clears F). Each 608 sits in its
      plate's seat plies, half over F, so F's own face holds it out against the outer cap.
      Per face: seat · seat · cap (or 3 seats if the cap won't flex the 1.74: see checks). Per arm 4 seat + 2 cap, 2 x 608.
  PACKED (Alex): axis 21, so the 608s sit BETWEEN the two plates in F's 20, their rims against F's +x face (F holds them
      on that side). Each plate is a cap ply (14 bore holds the outer race). Between the 608s: 3 ring spacers
      (outer race, 7.89 + 2 x 7 = 21.89 in F's 20 -> each cap flexes ~0.95, like the 2-hub stack).
      Optional C-shaped cradle plies on the side away from F (7 fill the 20) hold the 608s radially there.
      Per arm 2 cap (+1 more each side for stiffness, optional) + 3 ring + 0..7 cradle, 2 x 608.

Holes M5.0, 10 in from the edges (corners + edge midpoints). The ones on F's centreline (x 0) go into F's slot; the
others sit right beside the bearing so the bolts clamp the cap onto it. A hole that would land on the bore is left out.
    python3 marbles/clock/block608.py [--alacarte]"""
import math, sys
from pathlib import Path
from shapely.geometry import Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
T = 2.63; M5 = 5.0; BEAR = 22.2; BEAR_OD = 22.0; RACE = 14.0; ROD = 8.0; WOOD = 4.0; IN = 10.0
F_HALF = 10.0; F_CORNER = 1.5            # 2020 corner round (approx.): the flat face ends ~1.5 short of the edge
INNER_RACE_R = 6.05                      # 608 inner-race land (~12.1 OD): turns with the rod
AX_FLUSH = F_HALF + ROD / 2 + 1.5        # 15.5: rod 1.5 off F, so the inner race clears F's flat face by ~1
AX_PACK = F_HALF + BEAR_OD / 2           # 21.0: rim on F's +x face
ZH = 30.0
PL = {"flush": (-10.0, 40.0, AX_FLUSH), "pack": (-10.0, 40.0, AX_PACK)}
N_RING = 3; N_CRADLE = 7


def holes(x0, x1, ax, bore):
    xs, zs = (x0 + IN, (x0 + x1) / 2, x1 - IN), (-ZH + IN, 0.0, ZH - IN)
    pts = [(x, z) for x in xs for z in zs if not (x == xs[1] and z == 0.0)]
    keep = [p for p in pts if math.dist(p, (ax, 0)) - M5 / 2 - bore / 2 >= WOOD]
    return keep, [p for p in pts if p not in keep]


def plate(v, bore, hole_bore=None):
    x0, x1, ax = PL[v]
    hs = holes(x0, x1, ax, hole_bore or bore)[0]
    return box(x0, -ZH, x1, ZH).difference(unary_union([Point(ax, 0).buffer(bore / 2, 128)] + [Point(p).buffer(M5 / 2, 64) for p in hs]))


def with_washer(g, v):
    """Alex: the 22.2 dropout becomes a free 22.2/8 washer (cut before the bore: middle-out order). The bore circle is
    and the washer edge are 2 cuts 0.3 apart (21.6/8 washer): ~2 s more."""
    from shapely.geometry import MultiPolygon
    ax = PL[v][2]
    return MultiPolygon([g, Point(ax, 0).buffer(BEAR / 2 - 0.3, 128).difference(Point(ax, 0).buffer(ROD / 2, 64))])   # 0.3 gap: closer and the plater merges it into the plate (filled bore!)


def ring():
    return Point(0, 0).buffer(BEAR_OD / 2, 128).difference(Point(0, 0).buffer(RACE / 2, 96))


def cradle():
    x0, x1, ax = PL["pack"]
    hs = [p for p in holes(x0, x1, ax, RACE)[0] if p[0] - M5 / 2 - (F_HALF + 0.5) >= WOOD and math.dist(p, (ax, 0)) - M5 / 2 - BEAR / 2 >= WOOD]
    return box(F_HALF + 0.5, -ZH, x1, ZH).difference(unary_union([Point(ax, 0).buffer(BEAR / 2, 128)] + [Point(p).buffer(M5 / 2, 64) for p in hs])), hs


def parts():
    return {"b608f_seat": (with_washer(plate("flush", BEAR), "flush"), 4, "FLUSH seat ply (2 per face)"),
            "b608f_cap": (plate("flush", RACE, BEAR), 2, "FLUSH outer cap (1 per face)"),
            "b608p_cap": (plate("pack", RACE), 2, "PACKED plate = cap (1-2 per face)"),
            "b608p_cradle": (cradle()[0], N_CRADLE, "PACKED cradle beside F, optional (holds the 608s on the side away from F)")}


def checks():
    out = []
    for v, bore in (("flush", BEAR), ("pack", RACE)):
        x0, x1, ax = PL[v]; hs, dr = holes(x0, x1, ax, bore)
        w = x1 - x0
        out.append((w % 20 == 0 or w % 50 == 0, f"{v}: plate {w:.0f} x {2 * ZH:.0f} (beam multiples)"))
        intoF = [p for p in hs if p[0] == 0.0]
        out.append((len(intoF) >= 2, f"{v}: {len(intoF)} M5.0 into F's slot {intoF}"))
        out.append((min(math.dist(p, (ax, 0)) - M5 / 2 - bore / 2 for p in hs) >= WOOD, f"{v}: hole-to-bore wood {min(math.dist(p, (ax, 0)) - M5 / 2 - bore / 2 for p in hs):.1f}; left out {dr}"))
        cl = [math.dist(p, (ax, 0)) for p in hs if p[0] != 0.0]
        out.append((max(cl) <= 26, f"{v}: clamp bolts (not into F) at most {max(cl):.1f} from the axis (no far row)"))
    # flush
    ax = AX_FLUSH
    out.append((PL["flush"][1] - ax - BEAR / 2 >= WOOD, f"flush: seat-to-edge wood {PL['flush'][1] - ax - BEAR / 2:.1f}"))
    out.append((ax - ROD / 2 - F_HALF > 0, f"flush: rod {ax - ROD / 2 - F_HALF:.1f} off F's +x face"))
    out.append((ax - BEAR_OD / 2 < F_HALF - 3, f"flush: 608 overlaps F's face by {F_HALF - (ax - BEAR_OD / 2):.1f} -> F holds it out against the cap"))
    ir = ax - INNER_RACE_R
    out.append((ir >= F_HALF - F_CORNER + 0.5, f"flush: inner race (turns) reaches x {ir:.2f}; F's flat face ends ~{F_HALF - F_CORNER:.1f} (corner round): clears by {ir - (F_HALF - F_CORNER):.2f}: check on your beam"))
    out.append((True, f"flush: 2 seats {2 * T:.2f} -> cap flexes {7 - 2 * T:.2f} (F is rigid on the inside); 3 seats {3 * T:.2f} -> {3 * T - 7:.2f} loose. Same parts either way"))
    # pack
    ax = AX_PACK
    out.append((abs(ax - BEAR_OD / 2 - F_HALF) < 1e-9, f"pack: 608 rim on F's +x face (axis {ax:.1f})"))
    st = 2 * 7.0 + N_RING * T
    out.append((0 < st - 2 * F_HALF < 2.5, f"pack: (rings not cut, Alex) 2 x 608 + {N_RING} rings = {st:.2f} in F's 20 -> caps flex {(st - 20) / 2:.2f} each"))
    out.append((BEAR_OD / 2 - RACE / 2 >= WOOD, f"pack: ring {RACE:.0f}/{BEAR_OD:.1f}, wall {BEAR_OD / 2 - RACE / 2:.1f}"))
    cr, chs = cradle()
    out.append((N_CRADLE * T <= 2 * F_HALF, f"pack: {N_CRADLE} cradles {N_CRADLE * T:.2f} (optional), {len(chs)} through-bolts {chs}; open toward F"))
    out.append((PL["pack"][1] - ax - BEAR / 2 >= WOOD, f"pack: cradle bore-to-edge wood {PL['pack'][1] - ax - BEAR / 2:.1f}"))
    out.append((True, "flush seat: the 22.2 dropout is a free 21.6/8 washer. It touches BOTH races of a 608, so don't put it against a bearing (drag); use it as a rod spacer elsewhere"))
    return out


def draw(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    prt = parts()
    fig, axs = plt.subplots(2, 3, figsize=(15, 10))
    order = ["b608f_seat", "b608f_cap", None, "b608p_cap", None, "b608p_cradle"]
    for a, nm in zip(axs.flat, order):
        if nm is None:
            continue
        g, k, d = prt[nm]
        for gg in getattr(g, "geoms", [g]):
            a.fill(*gg.exterior.xy, fc="burlywood", ec="k")
            for i in gg.interiors: a.fill(*i.xy, fc="w", ec="k")
        if True:
            a.axvspan(-10, 10, color="lightsteelblue", alpha=.4, zorder=0); a.text(-9, -29, "F (2020)", fontsize=7)
            a.set_xlim(-15, 45); a.set_ylim(-35, 35)
        else:
            a.set_xlim(-20, 20); a.set_ylim(-20, 20)
        mnx, mny, mxx, mxy = g.bounds
        a.set_title(f"{nm} x{k} per arm: {mxx - mnx:.1f} x {mxy - mny:.1f}\n{d}", fontsize=9)
        a.set_aspect("equal"); a.grid(alpha=.3)
    a = axs[0, 2]; a.set_title("SECTIONS through the axis (looking down F)\nFLUSH (left), PACKED (right)", fontsize=9)
    for ox, v in ((0, "flush"), (60, "pack")):
        x0, x1, ax = PL[v]; ax += ox
        a.add_patch(plt.Rectangle((ox - 10, -10), 20, 20, fc="lightsteelblue"))
        lay = [("burlywood", 0), ("burlywood", 1), ("saddlebrown", 2)] if v == "flush" else [("saddlebrown", 0)]
        for s in (-1, 1):
            for c, k in lay:
                y = 10 + k * T if s > 0 else -10 - (k + 1) * T
                a.add_patch(plt.Rectangle((ox + x0, y), x1 - x0, T, fc=c, ec="k", lw=.3))
        if v == "flush":
            for y in (10, -17):          # F's face holds the 608 out; the cap flexes
                a.add_patch(plt.Rectangle((ax - 11, y), 22, 7, fc="silver", ec="k", lw=.5))
        else:
            a.add_patch(plt.Rectangle((ox + 10.5, -9.2), x1 - 10.5, 18.4, fc="tan", ec="k", lw=.3, alpha=.6))
            st = 14 + N_RING * T; y = -10
            for h, c in ((7, "silver"), (N_RING * T, "peru"), (7, "silver")):
                a.add_patch(plt.Rectangle((ax - 11, y), 22, h * 20 / st, fc=c, ec="k", lw=.5)); y += h * 20 / st
        a.add_patch(plt.Rectangle((ax - 4, -28), 8, 56, fc="gainsboro", ec="k", alpha=.7))
        a.text(ox - 10, -35, f"{v}: axis {PL[v][2]:.1f}", fontsize=8)
    a.text(-12, 30, "608 silver, seat tan, cap brown, rings peru,\ncradle (optional) pale; y up the page", fontsize=7)
    a.set_aspect("equal"); a.set_xlim(-15, 105); a.set_ylim(-40, 38)
    fig.tight_layout(); fig.savefig(path, dpi=95)


if __name__ == "__main__":
    bad = False
    for ok, t in checks():
        print("OK  " if ok else "BAD ", t); bad |= not ok
    draw(HERE.parent / "views" / "block608.png")
    if bad:
        sys.exit(1)
    if "--alacarte" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate, ala_carte
        out = HERE.parent / "parts" / "block608"; out.mkdir(parents=True, exist_ok=True)
        for nm, (g, _, _) in parts().items():
            f = quickplate.save_part(out / f"{nm}.json", g, name=nm)
            for pl in quickplate.plate([f], (300, 290), "ply3", HERE.parent / "gcode", nm, verbose=False):
                print(f"{pl.name} ({len(pl.name)} ch): ~{ala_carte.cut_time(pl):.1f} min")
