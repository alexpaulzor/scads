#!/usr/bin/env python3
"""Column keepers (Alex, 2026-12-18): a ply3 plate flat across the front (and the back) of the three columns,
bolted to both F beams. Over M, a vertical SLOT_W slot as long as the stroke + the screw: one M5 through it into a
T-nut in M's slot rides up and down in it. The F bolts hold the plate; the M screw only keeps M in line (no load,
not tightened onto anything).

  Screw into M: through the plate and into the T-nut, short of the slot floor: T + engagement <= L <= T + DEPTH.
  F bolts: snug holes into T-nuts. Set the lane width with the gauge (W wide) before tightening them.
  Three keepers do any length (one per sheet in ringlift_sheet.py).

    python3 marbles/clock/keeper.py [--gcode]   # -> views/keeper.png, marbles/gcode/f<N>_keeper_*.nc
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
M5_SNUG = 5.2                   # F bolt holes
SLOT_W = 5.0                    # over M: the M5 screw's width
SLOT_MARGIN = 2.0
SCREW_L = 8.0                   # M5 x 8 into M
SLOT_L = RT.S + SLOT_W + SLOT_MARGIN
PLATE_H = SLOT_L + 16.0
BOLT_DZ = PLATE_H / 2 - 8.0
XM, XF = 0.0, 10.0 + RT.W + 10.0
F_OUT = XF + 10.0
N_KEEPERS = 3
WIN_MARGIN = 3.0
CLR_Z = 5.0


def gauge():
    """the lane width, to set each F before tightening (with a finger hole)"""
    return box(0, 0, RT.W, 30).difference(Point(RT.W / 2, 22).buffer(4, 32))


def plate():
    g = box(-F_OUT, -PLATE_H / 2, F_OUT, PLATE_H / 2)
    half = SLOT_L / 2 - SLOT_W / 2
    cuts = [box(XM - SLOT_W / 2, -half, XM + SLOT_W / 2, half)]
    cuts += [Point(0, sz * half).buffer(SLOT_W / 2, 32) for sz in (-1, 1)]
    for xc in (-XF, XF):
        for sz in (-1, 1):
            cuts.append(Point(xc, sz * BOLT_DZ).buffer(M5_SNUG / 2, 48))
    for sx in (-1, 1):
        a, b = sorted((sx * (10 + WIN_MARGIN), sx * (10 + RT.W - WIN_MARGIN)))
        cuts.append(box(a, -PLATE_H / 2 + 10, b, PLATE_H / 2 - 10))
    return g.difference(unary_union(cuts))


def z_window():
    """where keepers may go (world z, F ring 0 at 0, M mid-stroke): clear of the ring section's plates (out to
    y +-26), M's moving +-S/2"""
    _, (mz0, mz1, _) = RT.face_outlines(RT.m_rings(0.0))
    _, (fz0, fz1, _) = RT.face_outlines(RT.f_rings())
    return min(fz0, mz0 - RT.S / 2) - CLR_Z, max(fz1, mz1 + RT.S / 2) + CLR_Z


def checks():
    out = []
    out.append((SLOT_L - SLOT_W >= RT.S + SLOT_MARGIN - 1e-9,
                f"slot {SLOT_W} x {SLOT_L:.1f}: the screw travels {RT.S:.0f} (the stroke) with {SLOT_MARGIN / 2:.1f} spare each end"))
    out.append((T + 3.0 <= SCREW_L <= T + RT.DEPTH - 0.3, f"M5 x {SCREW_L:.0f} into M: {SCREW_L - T:.2f} past the plate "
                f"into the slot ({RT.DEPTH} deep), {T + RT.DEPTH - SCREW_L:.2f} short of the floor"))
    out.append((plate().geom_type == "Polygon", f"plate {2 * F_OUT:.0f} x {PLATE_H:.0f}, one piece"))
    lo, hi = z_window()
    out.append((True, f"keepers outside the ring section: a lower keeper's top at z <= {lo:.1f}, an upper keeper's "
                f"bottom at z >= {hi:.1f}; M's T-nut at the slot's middle with M at mid-stroke"))
    return out


def drawing(out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as MP, Rectangle
    fig, axs = plt.subplots(1, 2, figsize=(16, 7.5), gridspec_kw={"width_ratios": [1.25, 1]})
    ax = axs[0]
    beam = RT.beam_section()
    for xc in (-XF, XM, XF):
        g = beam
        xs, ys = g.exterior.xy
        ax.add_patch(MP(list(zip([x + xc for x in xs], ys)), fc="#c9ccd1", ec="k", lw=.6))
        ax.text(xc, 0, "M" if xc == XM else "F", ha="center", va="center", fontsize=10)
    for sy in (-1, 1):
        y0 = sy * 10
        a, b = sorted((y0, y0 + sy * T))
        ax.add_patch(Rectangle((-F_OUT, a), 2 * F_OUT, b - a, fc="#d4a373", ec="k", lw=.6, alpha=.9))
        for xc in (-XF, XF):
            ax.plot([xc, xc], [y0 - sy * 5, y0 + sy * (T + 3)], color="k", lw=1.6)
        ax.plot([0, 0], [y0 + sy * (T - SCREW_L), y0 + sy * T], color="#264653", lw=3.5)
        ax.add_patch(Rectangle((-4.25, min(y0 + sy * T, y0 + sy * (T + 3))), 8.5, 3, fc="#264653", ec="k", lw=.5))
    ax.annotate(f"M5 x {SCREW_L:.0f} in the {SLOT_W} slot, into a T-nut in M\n(not tightened onto anything)", (0, -14.5),
                (-62, -32), fontsize=8, arrowprops=dict(arrowstyle="-", lw=.5))
    ax.annotate("plate, bolted to both F", (30, -11.3), (20, -30), fontsize=8, arrowprops=dict(arrowstyle="-", lw=.5))
    ax.text(27, 3, f"lane {RT.W:.0f}\n(set with the gauge)", ha="center", fontsize=8)
    ax.set_xlim(-F_OUT - 6, F_OUT + 20)
    ax.set_ylim(-40, 40)
    ax.set_aspect("equal")
    ax.set_title("Section through a front and a back keeper, from above", fontsize=10)
    ax.grid(alpha=.25)
    ax = axs[1]
    p = plate()
    ax.fill(*p.exterior.xy, fc="#d4a373", ec="k", lw=.7)
    for r in p.interiors:
        ax.fill(*r.xy, fc="w", ec="k", lw=.6)
    for sz, lab in ((-1, "M lowest"), (1, "M highest")):
        ax.add_patch(plt.Circle((0, sz * RT.S / 2), 5, fc="#495057", alpha=.5))
        ax.text(7, sz * RT.S / 2, lab, fontsize=8, va="center")
    ax.set_aspect("equal")
    ax.set_title(f"Keeper plate {2 * F_OUT:.0f} x {PLATE_H:.0f} (x{N_KEEPERS}); slot {SLOT_W} x {SLOT_L:.1f}", fontsize=10)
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
        parts = {"plate": plate(), "gauge": gauge()}
        pdir = HERE.parent / "parts" / "keeper"
        for old in pdir.glob("*.json"):
            old.unlink()
        pdir.mkdir(parents=True, exist_ok=True)
        f = {k: quickplate.save_part(pdir / f"{k}.json", g, name=k) for k, g in parts.items()}
        n = N_KEEPERS
        files = [f["plate"]] * n + [f["gauge"]] * 2
        for p in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", "keeper", verbose=False):
            print(p)


if __name__ == "__main__":
    main()
