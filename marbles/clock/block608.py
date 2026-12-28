#!/usr/bin/env python3
"""Wooden 608 pillow blocks for the top/bottom lever arms on a 1 m x 2020 F (Alex 2026-12-28, rev 2). Fixed 608s, no swivel.

The blocks bolt flat to F's two y faces (the faces square to the axle), one block per face, so the bearings straddle F.
No inside cap layers (Alex): the seat plies lie straight on F.

  A "flush":  axis 21 from F's centreline, so the 608 (OD 22) sits flush with F's +x edge and the 8 rod runs right
              across F's +x face (7 clear). Per face: seat · seat · cap. Per arm: 4 seat + 2 cap, 2 x 608.
  B "packed": axis 30 (the design pivot). SPACER plies fill the 20 between the two plates beside F, so one 22.2 bore runs
              through the whole block and 608s pack it end to end. Stack: cap · 2 seat · 7 spacer · 2 seat · cap
              = bore 28.93 for 4 x 608 (28.0; the caps flex 0.93). Per arm: 4 seat + 2 cap + 7 spacer, 4 x 608.
              The 7 spacers are 18.41 against F's 20: put ~1.6 of washers on each through-bolt or the plates bend in.

Holes: M5.0, 10 in from every edge; the column on F's centreline (x 0) bolts into F's slot. The other holes are
near the bearing on purpose: bolts there clamp the caps onto the 608 (no far row). A hole that would land on the
seat is left out.
    python3 marbles/clock/block608.py [--alacarte]"""
import math, sys
from pathlib import Path
from shapely.geometry import Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
T = 2.63; M5 = 5.0; BEAR = 22.2; RACE = 14.0; ROD = 8.0; WOOD = 4.0; IN = 10.0
F_HALF = 10.0; F_CLR = 0.5
VAR = {  # name: (axis x, plate x0, x1, z half)
    "A": (21.0, -10.0, 40.0, 30.0),
    "B": (30.0, -10.0, 50.0, 30.0),
}
N_SPACER = 7


def holes(v):
    ax, x0, x1, zh = VAR[v]
    xs, zs = (x0 + IN, (x0 + x1) / 2, x1 - IN), (-zh + IN, 0.0, zh - IN)
    pts = [(x, z) for x in xs for z in zs if (x in (xs[0], xs[2])) or (z != 0.0)]   # corners + edge midpoints
    pts = [p for p in pts if not (p[0] == xs[1] and p[1] == 0.0)]
    keep = [p for p in pts if math.dist(p, (ax, 0)) - M5 / 2 - BEAR / 2 >= WOOD]
    return keep, [p for p in pts if p not in keep]


def plate(v, bore):
    ax, x0, x1, zh = VAR[v]
    return box(x0, -zh, x1, zh).difference(unary_union([Point(ax, 0).buffer(bore / 2, 128)] + [Point(p).buffer(M5 / 2, 64) for p in holes(v)[0]]))


def spacer():
    ax, x0, x1, zh = VAR["B"]
    hs = [p for p in holes("B")[0] if p[0] - M5 / 2 - (F_HALF + F_CLR) >= WOOD]
    return box(F_HALF + F_CLR, -zh, x1, zh).difference(unary_union([Point(ax, 0).buffer(BEAR / 2, 128)] + [Point(p).buffer(M5 / 2, 64) for p in hs])), hs


def parts():
    return {"b608a_seat": (plate("A", BEAR), 4, "A flush: seat ply (2 per face)"),
            "b608a_cap": (plate("A", RACE), 2, "A flush: outer cap (1 per face)"),
            "b608b_seat": (plate("B", BEAR), 4, "B packed: seat ply (2 per face)"),
            "b608b_cap": (plate("B", RACE), 2, "B packed: outer cap (1 per face)"),
            "b608b_spacer": (spacer()[0], N_SPACER, "B packed: spacer beside F (fills the 20 between the plates)")}


def checks():
    out = []
    for v in VAR:
        ax, x0, x1, zh = VAR[v]; hs, dropped = holes(v)
        w, h = x1 - x0, 2 * zh
        out.append((w % 50 == 0 or w % 20 == 0, f"{v}: plate {w:.0f} x {h:.0f}"))
        out.append((h % 20 == 0 or h % 50 == 0, f"{v}: height {h:.0f} = 3 x 2020"))
        intoF = [p for p in hs if p[0] == 0.0]
        out.append((len(intoF) == 3, f"{v}: {len(intoF)} M5.0 on F's slot line"))
        out.append((min(math.dist(p, (ax, 0)) - M5 / 2 - BEAR / 2 for p in hs) >= WOOD, f"{v}: hole-to-seat wood {min(math.dist(p, (ax, 0)) - M5 / 2 - BEAR / 2 for p in hs):.1f}; dropped {dropped}"))
        out.append((x1 - ax - BEAR / 2 >= WOOD, f"{v}: seat-to-edge wood {x1 - ax - BEAR / 2:.1f}"))
        near = max(math.dist(p, (ax, 0)) for p in hs if p[0] != 0.0)
        out.append((near <= 26, f"{v}: clamp bolts beside the bearing, farthest {near:.1f} from the axis (no far row)"))
        out.append((ax - ROD / 2 - F_HALF >= 5, f"{v}: rod clears F's +x face by {ax - ROD / 2 - F_HALF:.1f}"))
    ax = VAR["A"][0]
    out.append((ax - BEAR / 2 >= F_HALF - 0.5, f"A: 608 rim at x {ax - 11:.1f} = flush with F's edge (x 10; the 2020's rounded corner clears the 1.74 that pokes inward)"))
    sp, hs = spacer()
    out.append((VAR["B"][0] - BEAR / 2 - (F_HALF + F_CLR) >= WOOD, f"B spacer: seat-to-F-side wood {VAR['B'][0] - BEAR / 2 - F_HALF - F_CLR:.1f}, {F_CLR} off F's face, {len(hs)} through-bolts"))
    bore = 4 * T + N_SPACER * T
    out.append((4 * 7.0 <= bore <= 4 * 7.0 + 1.0, f"B bore {bore:.2f} for 4 x 608 (28): caps flex {bore - 28:.2f}"))
    out.append((N_SPACER * T <= 2 * F_HALF, f"B spacers {N_SPACER * T:.2f} vs F 20: shim {2 * F_HALF - N_SPACER * T:.2f} on the through-bolts"))
    out.append((2 * T < 7.0, f"A seat {2 * T:.2f}: the 608 pokes {7 - 2 * T:.2f} inward beside F (no inside cap, per Alex)"))
    return out


def draw(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    prt = parts()
    fig, axs = plt.subplots(2, 3, figsize=(15, 10))
    for a, nm in zip(axs.flat, ["b608a_seat", "b608a_cap", None, "b608b_seat", "b608b_cap", "b608b_spacer"]):
        if nm is None:
            continue
        g, k, d = prt[nm]
        a.fill(*g.exterior.xy, fc="burlywood", ec="k")
        for i in g.interiors: a.fill(*i.xy, fc="w", ec="k")
        a.axvspan(-10, 10, color="lightsteelblue", alpha=.4, zorder=0); a.text(-9, -29, "F (2020)", fontsize=7)
        mnx, mny, mxx, mxy = g.bounds
        a.set_title(f"{nm} x{k} per arm: {mxx - mnx:.1f} x {mxy - mny:.0f}\n{d}", fontsize=9)
        a.set_aspect("equal"); a.set_xlim(-15, 55); a.set_ylim(-35, 35); a.grid(alpha=.3)
    a = axs[0, 2]; a.set_title("SECTIONS through the axis (looking down F)\nA flush (left), B packed (right)", fontsize=9)
    for ox, v in ((0, "A"), (70, "B")):
        ax = VAR[v][0] + ox
        a.add_patch(plt.Rectangle((ox - 10, -10), 20, 20, fc="lightsteelblue"))
        for s in (-1, 1):
            lay = [("burlywood", 0), ("burlywood", 1), ("saddlebrown", 2)]
            for c, k in lay:
                y = 10 + k * T if s > 0 else -10 - (k + 1) * T
                a.add_patch(plt.Rectangle((ox - 10, y), VAR[v][2] + 10, T, fc=c, ec="k", lw=.3))
        if v == "B":
            a.add_patch(plt.Rectangle((ox + 10.5, -N_SPACER * T / 2), VAR[v][2] - 10.5, N_SPACER * T, fc="tan", ec="k", lw=.3))
            ys = [-14.47 + 7 * k for k in range(4)]
        else:
            ys = [-10 - 2 * T - (7 - 2 * T) / 2 + 0, 10 + (2 * T - 7) / 2]
            ys = [-10 - 2 * T + (2 * T - 7) / 2 * 0 - (7 - 2 * T), 10 - (7 - 2 * T)]
        for y in ys:
            a.add_patch(plt.Rectangle((ax - 11, y), 22, 7, fc="silver", ec="k", lw=.5))
        a.add_patch(plt.Rectangle((ax - 4, -30), 8, 60, fc="gainsboro", ec="k", alpha=.7))
        a.text(ox - 10, -38, f"{v}: axis {VAR[v][0]:.0f}", fontsize=8)
    a.text(-12, 33, "608 silver, seat tan, cap brown, spacer beside F", fontsize=7)
    a.set_aspect("equal"); a.set_xlim(-15, 125); a.set_ylim(-42, 40)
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
