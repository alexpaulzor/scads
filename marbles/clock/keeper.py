#!/usr/bin/env python3
"""Column keepers (Alex, 2026-12-18): a ply3 plate across the front (and one across the back) of the three columns,
bolted to both F beams, holding the lane widths and guiding M.

All pieces are cut in the plate's plane, so widths that locate things come from the laser, not from ply thickness.

  On M, a T guide, glued up as a stack through the plate's slot:
    A  shoe      SHOE_W x SHOE_L, rides in M's slot opening: holds M's x (0.1 a side in the 6.2 opening)
    B  bearing   BEAR_W x SHOE_L, between the plate and M's face, slides on the face beside the slot: holds M's y
    C  stem      SHOE_W x SHOE_L, fills the plate's slot
    D  head      HEAD_W x SHOE_L, on the plate's outer face
    B and D are wider than the slot, so the T is captured in the plate. The slot runs SIGHT longer than the stack at
    each end: you can see the shoe's ends in M's slot.
  On each F:
    pad  20 x PLATE_H, the same ply as B: holds the plate off the beam faces by one ply, so B just meets M's face.
         A tissue-paper shim under each pad gives M its running clearance.
    key  = A, glued under the pad between the two bolts, in F's slot opening: holds F's x.
  plate  2 x F_OUT x PLATE_H: the T slot at M, M5 holes into T-nuts in each F's slot, windows over the lanes.

A front and a back keeper together trap M in x and y. Two heights (below and above the ring section) stop it
tilting: 4 keepers.

    python3 marbles/clock/keeper.py   # -> marbles/gcode/f<N>_keeper_*.nc, views/keeper.png
"""
import sys
from pathlib import Path

from shapely.geometry import Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import ring_test as RT  # noqa: E402

T = RT.T
OPEN, LIP, DEPTH = RT.OPEN, RT.LIP, RT.DEPTH
SHOE_W = 6.0                    # 0.1 a side in the 6.2 opening (ASSUMED slot): sand to a sliding fit
SHOE_L = 30.0                   # along the beam: long, so the shoe can't rock
BEAR_W = 16.0                   # bearing B: on M's face from the opening's edge (3.1) out to 8
HEAD_W = 16.0
SLOT_CLR = 0.1
SIGHT = 6.0
M5_CLR = 5.4
PLATE_H = 60.0
BOLT_DZ = 22.0                  # F bolts at +-22 from the plate's middle, the key between them
XM, XF = 0.0, 10.0 + RT.W + 10.0
F_OUT = XF + 10.0
N_KEEPERS = 4
WIN_MARGIN = 3.0
CLR_Z = 5.0                     # keeper to the ring section's plates, along the beam


def shoe():
    return box(-SHOE_W / 2, -SHOE_L / 2, SHOE_W / 2, SHOE_L / 2)


def bearing():
    return box(-BEAR_W / 2, -SHOE_L / 2, BEAR_W / 2, SHOE_L / 2)


def head():
    return box(-HEAD_W / 2, -SHOE_L / 2, HEAD_W / 2, SHOE_L / 2)


def pad():
    g = box(-10, -PLATE_H / 2, 10, PLATE_H / 2)
    return g.difference(unary_union([Point(0, sz * BOLT_DZ).buffer(M5_CLR / 2, 48) for sz in (-1, 1)]))


def plate():
    g = box(-F_OUT, -PLATE_H / 2, F_OUT, PLATE_H / 2)
    cuts = [box(XM - SHOE_W / 2 - SLOT_CLR, -SHOE_L / 2 - SLOT_CLR - SIGHT, XM + SHOE_W / 2 + SLOT_CLR,
                SHOE_L / 2 + SLOT_CLR + SIGHT)]
    for xc in (-XF, XF):
        for sz in (-1, 1):
            cuts.append(Point(xc, sz * BOLT_DZ).buffer(M5_CLR / 2, 48))
    for sx in (-1, 1):
        a, b = sorted((sx * (10 + WIN_MARGIN), sx * (10 + RT.W - WIN_MARGIN)))
        cuts.append(box(a, -PLATE_H / 2 + 10, b, PLATE_H / 2 - 10))
    return g.difference(unary_union(cuts))


def z_window():
    """where keepers may go (world z; M's stroke middle s = 0): below and above the ring section's plates, which
    stick out to y +-26 (M's move +-S/2)"""
    _, (mz0, mz1, _) = RT.face_outlines(RT.m_rings(0.0))
    _, (fz0, fz1, _) = RT.face_outlines(RT.f_rings())
    below = min(fz0, mz0 - RT.S / 2) - CLR_Z
    above = max(fz1, mz1 + RT.S / 2) + CLR_Z
    return below, above


def checks():
    out = []
    out.append((OPEN - SHOE_W >= 0.1, f"shoe A {SHOE_W} wide in the {OPEN} opening: M's x held to +-{(OPEN - SHOE_W) / 2:.2f} "
                f"(two ply layers across the slot would give +-{(OPEN - 2 * T) / 2:.2f})"))
    out.append((T <= DEPTH - 0.5, f"A is {T} deep in the {DEPTH}-deep slot: on the lips ({LIP}) and {T - LIP:.2f} into "
                f"the cavity, {DEPTH - T:.2f} off the bottom"))
    out.append((BEAR_W / 2 > OPEN / 2 + 3.0 and BEAR_W / 2 <= 10.0 - 1.0,
                f"bearing B bears on M's face from {OPEN / 2:.1f} to {BEAR_W / 2:.1f} each side of the slot"))
    out.append((True, f"y: B ({T}) and the pads at F ({T}) are the same ply, so B just meets M's face; a 0.05-0.1 "
                "shim under each pad sets the running clearance (front + back)"))
    p = plate()
    out.append((p.geom_type == "Polygon", f"plate {2 * F_OUT:.0f} x {PLATE_H:.0f}, one piece"))
    lo, hi = z_window()
    out.append((True, f"keepers outside the ring section: top of a lower keeper at z <= {lo:.1f}, bottom of an upper "
                f"keeper at z >= {hi:.1f} (world z, ring F0 at 0, M mid-stroke); the shoe runs +-{RT.S / 2:.1f} on M, so "
                f"keep M's front/back slots clear of T-nuts over that (no corner brackets on M there)"))
    return out


def drawing(out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as MP
    fig, axs = plt.subplots(2, 1, figsize=(14, 11), gridspec_kw={"height_ratios": [1.15, 1]})
    # section through the keeper, looking down (x across, y front-back)
    ax = axs[0]
    beam = RT.beam_section()
    for xc in (-XF, XM, XF):
        for g in getattr(beam, "geoms", [beam]):
            xs, ys = g.exterior.xy
            ax.add_patch(MP(list(zip([x + xc for x in xs], ys)), fc="#c9ccd1", ec="k", lw=.6))
            for r in g.interiors:
                xs, ys = r.xy
                ax.add_patch(MP(list(zip([x + xc for x in xs], ys)), fc="w", ec="k", lw=.4))
        ax.text(xc, 0, "M (slides)" if xc == XM else "F", ha="center", va="center", fontsize=9)
    for sy in (-1, 1):                          # front (-y) and back (+y) keepers
        y0 = sy * 10
        def lay(x0, x1, k, col, label=None):
            a, b = sorted((y0 + sy * k * T, y0 + sy * (k + 1) * T))
            ax.add_patch(MP([(x0, a), (x1, a), (x1, b), (x0, b)], fc=col, ec="k", lw=.6))
            if label and sy < 0:
                ax.annotate(label, ((x0 + x1) / 2, (a + b) / 2), (x1 + 6 if x0 > -5 else x0 - 30, (a + b) / 2 - 8 - 4 * k),
                            fontsize=8, arrowprops=dict(arrowstyle="-", lw=.5))
        # A in M's slot (one ply inward from the face)
        lay(-SHOE_W / 2, SHOE_W / 2, -1, "#e9c46a", "A shoe (in M's slot): x")
        lay(-BEAR_W / 2, BEAR_W / 2, 0, "#f4a261", "B bearing (on M's face): y")
        lay(-SHOE_W / 2, SHOE_W / 2, 1, "#e9c46a", "C stem (in the plate's slot)")
        lay(-HEAD_W / 2, HEAD_W / 2, 2, "#e76f51", "D head")
        for xc in (-XF, XF):
            lay(xc - 10, xc + 10, 0, "#a3b18a", "pad" if xc > 0 else None)
            lay(xc - SHOE_W / 2, xc + SHOE_W / 2, -1, "#e9c46a", "key (= A, glued to the pad)" if xc > 0 else None)
        # the plate (with its slot at M)
        a, b = sorted((y0 + sy * T, y0 + sy * 2 * T))
        for x0, x1 in ((-F_OUT, -SHOE_W / 2 - SLOT_CLR), (SHOE_W / 2 + SLOT_CLR, F_OUT)):
            ax.add_patch(MP([(x0, a), (x1, a), (x1, b), (x0, b)], fc="#d4a373", ec="k", lw=.6, alpha=.85))
        ax.text(-F_OUT + 2, (a + b) / 2, "plate (front)" if sy < 0 else "plate (back)", fontsize=8, va="center")
        for xc in (-XF, XF):
            ax.plot([xc, xc], [y0 + sy * 2 * T + sy * 3, y0 - sy * 5], color="k", lw=1.4)
    ax.text(27, 0, f"lane {RT.W:.0f}", ha="center", fontsize=9)
    ax.text(-27, 0, f"lane {RT.W:.0f}", ha="center", fontsize=9)
    ax.set_xlim(-F_OUT - 6, F_OUT + 40)
    ax.set_ylim(-26, 26)
    ax.set_aspect("equal")
    ax.set_title("Section through a keeper pair, from above (front keeper at -y, back at +y). M5 bolts (black) into "
                 "T-nuts in each F's slot.", fontsize=10)
    ax.grid(alpha=.25)
    # the plate, flat
    ax = axs[1]
    p = plate()
    ax.fill(*p.exterior.xy, fc="#d4a373", ec="k", lw=.7)
    for r in p.interiors:
        ax.fill(*r.xy, fc="w", ec="k", lw=.6)
    ax.add_patch(MP([(-HEAD_W / 2, -SHOE_L / 2), (HEAD_W / 2, -SHOE_L / 2), (HEAD_W / 2, SHOE_L / 2),
                     (-HEAD_W / 2, SHOE_L / 2)], fc="#e76f51", ec="k", lw=.6, alpha=.6))
    ax.text(0, SHOE_L / 2 + 9.5, "head D over the slot;\nthe slot's ends show the shoe in M's slot", ha="center", fontsize=8)
    ax.text(27, 0, "window", ha="center", fontsize=8)
    ax.set_aspect("equal")
    ax.set_title(f"Keeper plate {2 * F_OUT:.0f} x {PLATE_H:.0f} from the front (x4: front and back, below and above the "
                 "ring section)", fontsize=10)
    ax.grid(alpha=.25)
    fig.tight_layout()
    fig.savefig(out, dpi=110)


def main():
    bad = False
    for ok, t in checks():
        print("OK  " if ok else "BAD ", t)
        bad |= not ok
    if bad:
        sys.exit(1)
    drawing(HERE.parent / "views" / "keeper.png")
    print(HERE.parent / "views" / "keeper.png")
    if "--gcode" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate
        parts = {"plate": plate(), "pad": pad(), "shoe": shoe(), "bearing": bearing(), "head": head()}
        pdir = HERE.parent / "parts" / "keeper"
        pdir.mkdir(parents=True, exist_ok=True)
        f = {k: quickplate.save_part(pdir / f"{k}.json", g, name=k) for k, g in parts.items()}
        n = N_KEEPERS
        files = [f["plate"]] * n + [f["pad"]] * 2 * n + [f["shoe"]] * (2 + 2) * n + [f["bearing"]] * n + [f["head"]] * n
        # shoe x4 per keeper: A and C at M, a key at each F
        for p in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", "keeper", verbose=False):
            print(p)


if __name__ == "__main__":
    main()
