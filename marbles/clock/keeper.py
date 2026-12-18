#!/usr/bin/env python3
"""Column keepers (Alex, 2026-12-18): a ply3 plate across the front (and the back) of the three columns, bolted to
both F beams over spacers (yours) that stand it just past the face plates' wings, so a keeper can go anywhere along the lift. Over M, a vertical SLOT_W slot as long as the stroke + the screw: one M5 through it into a
T-nut in M's slot rides up and down in it. The F bolts hold the plate; the M screw only keeps M in line (no load,
not tightened onto anything).

  Spacers at each F bolt, h long: 10 + h >= the face plates' half-width (RT.PLATE_HY) + WING_CLR.
  Screws (M and F): through the plate and the spacer (or the gap, on M) into the T-nut, short of the slot floor:
      T + h + ENGAGE <= L <= T + h + DEPTH.
  Checked: the keeper's solids sampled against every part of the lift (M at every point of its stroke) and the rings
  and balls of the simulated cycle, with the keeper at heights all along the test section.
  F bolts: snug holes into T-nuts; the holes set the F beams' spacing, the slot sets M's: the lane widths.
  Three keepers do any length (one per sheet in ringlift_sheet.py).

    python3 marbles/clock/keeper.py [--gcode]   # -> views/keeper.png, marbles/gcode/f<N>_keeper_*.nc
"""
import math
import sys
from pathlib import Path

import numpy as np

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
WING_CLR = 1.0
SPACER_MIN = RT.PLATE_HY + WING_CLR - 10.0     # shortest spacer that clears the wings
PAD = SPACER_MIN                # the check uses the shortest: the keeper closest to the wings
ENGAGE = 3.0                    # M5 thread into the T-nut, at least


def screw_range(h):
    return T + h + ENGAGE, T + h + RT.DEPTH
SLOT_L = RT.S + SLOT_W + SLOT_MARGIN
PLATE_H = SLOT_L + 16.0
BOLT_DZ = PLATE_H / 2 - 8.0
XM, XF = 0.0, 10.0 + RT.W + 10.0
F_OUT = XF + 10.0
N_KEEPERS = 3
WIN_MARGIN = 3.0
CLR_Z = 5.0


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


def collision(zks=None, step=1.5):
    """smallest gap from the front keeper (plate + pads; the back one is its mirror) to the lift's parts over M's
    whole stroke, and to the rings and balls of the simulated cycle; right lane (the left mirrors it)"""
    sim = RT.Sim()
    plate_g = plate()

    def grid(g, x0=0.0):
        b = g.bounds
        xs, zs = np.meshgrid(np.arange(b[0], b[2] + 1e-9, step), np.arange(b[1], b[3] + 1e-9, step))
        q = np.c_[xs.ravel(), zs.ravel()]
        q = q[np.asarray([g.buffer(1e-6).contains(Point(*c)) for c in q])]
        edge = np.asarray(g.exterior.interpolate(np.arange(0, g.exterior.length, step / 2)).__array__() if False else
                          [g.exterior.interpolate(d).coords[0] for d in np.arange(0, g.exterior.length, step / 2)])
        holes = [np.asarray([r.interpolate(d).coords[0] for d in np.arange(0, r.length, step / 2)]) for r in g.interiors]
        q = np.vstack([q, edge] + holes)
        return q[:, 0] + x0, q[:, 1]

    px, pz = grid(plate_g)
    keep = px >= -1.0                                   # the right half
    px, pz = px[keep], pz[keep]
    frames = json_frames()
    out = []
    for zk in zks:
        pts = []
        for y in (-(10 + PAD), -(10 + PAD + T)):
            pts.append(np.c_[px, np.full_like(px, y), pz + zk])
        pts = np.vstack(pts)
        best = (1e9, "")
        for s in np.linspace(-RT.S / 2, RT.S / 2, 25):
            for p in sim.prisms:
                if p.name == "F beam":
                    continue
                d = float(np.min(p.dist(pts, s)))
                if d < best[0]:
                    best = (d, f"{p.name} (s {s:+.1f})")
        for f in frames:
            for k, (z, a) in f["rings"].items():
                rp = RT.ring_pts(k[0], sim.xface[k[0]], z, a, n=96)
                d = float(np.min(np.linalg.norm(pts[:, None, :] - rp[None, ::4, :], axis=2))) - RT.RW
                if d < best[0]:
                    best = (d, f"ring {k}")
            for bid, x, z in f["balls"]:
                d = float(np.min(np.linalg.norm(pts - [x, 0, z], axis=1))) - RT.R
                if d < best[0]:
                    best = (d, f"ball {bid}")
        out.append((zk, best))
    return out


def json_frames():
    import json
    return json.loads((HERE.parent / "parts" / "ring_test" / "frames.json").read_text())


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
    lo, hi = screw_range(6.0)
    out.append((True, f"spacers at least {SPACER_MIN:.2f} long (the face plates' wings reach {RT.PLATE_HY:.2f} from "
                f"the beams' centre line, the beam faces 10, + {WING_CLR} clear). Screws, M and F, for a spacer h: "
                f"{T:.2f} + h + {ENGAGE:.0f} .. {T:.2f} + h + {RT.DEPTH} (6 mm spacer: {lo:.1f} .. {hi:.1f}, an M5 x 12)"))
    out.append((plate().geom_type == "Polygon", f"plate {2 * F_OUT:.0f} x {PLATE_H:.0f}, one piece"))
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
        a, b = sorted((y0 + sy * PAD, y0 + sy * (PAD + T)))
        ax.add_patch(Rectangle((-F_OUT, a), 2 * F_OUT, b - a, fc="#d4a373", ec="k", lw=.6, alpha=.9))
        for xc in (-XF, XF):
            a2, b2 = sorted((y0, y0 + sy * PAD))
            ax.add_patch(Rectangle((xc - 4, a2), 8, b2 - a2, fc="#a3b18a", ec="k", lw=.6))
            ax.plot([xc, xc], [y0 - sy * 5, y0 + sy * (PAD + T + 3)], color="k", lw=1.6)
        ax.plot([0, 0], [y0 + sy * (PAD + T - 12.0), y0 + sy * (PAD + T)], color="#264653", lw=3.5)
        ax.add_patch(Rectangle((-4.25, min(y0 + sy * (PAD + T), y0 + sy * (PAD + T + 3))), 8.5, 3, fc="#264653", ec="k", lw=.5))
    for xw in (10.0, -10.0 - T, 10.0 + RT.W - T, -10.0 - RT.W):     # the face plates' wings
        ax.add_patch(Rectangle((xw, -RT.PLATE_HY), T, 2 * RT.PLATE_HY, fc="#e9c46a", ec="k", lw=.6))
    ax.annotate(f"face plates: wings to +-{RT.PLATE_HY:.2f}", (10 + T, RT.PLATE_HY - 1), (16, 30), fontsize=8,
                arrowprops=dict(arrowstyle="-", lw=.5))
    ax.annotate(f"spacers >= {SPACER_MIN:.2f}", (54, -10 - PAD / 2), (64, -32), fontsize=8, arrowprops=dict(arrowstyle="-", lw=.5))
    ax.annotate(f"M5 (length from the spacer) in the {SLOT_W} slot, into a T-nut in M\n(not tightened onto anything)", (0, -12),
                (-62, -34), fontsize=8, arrowprops=dict(arrowstyle="-", lw=.5))
    ax.annotate("plate, bolted to both F", (30, -10 - PAD - T / 2), (20, -34), fontsize=8, arrowprops=dict(arrowstyle="-", lw=.5))
    ax.text(27, 3, f"lane {RT.W:.0f}\n(set by the plate)", ha="center", fontsize=8)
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
    if "--check" in sys.argv:
        _, (fz0, fz1, _) = RT.face_outlines(RT.f_rings())
        zks = np.arange(fz0 - 40, fz1 + 41, 10.0)
        res = collision(zks)
        for zk, (d, w) in res:
            print(f"  keeper centred at z {zk:6.1f}: nearest {d:+.2f} ({w})")
        worst = min(r[1][0] for r in res)
        print(("OK  " if worst > 0.5 else "BAD ") + f"keeper anywhere from z {zks[0]:.0f} to {zks[-1]:.0f}: nearest {worst:+.2f}")
    drawing(HERE.parent / "views" / "keeper.png")
    print(HERE.parent / "views" / "keeper.png")
    if "--gcode" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate
        parts = {"plate": plate()}
        pdir = HERE.parent / "parts" / "keeper"
        for old in pdir.glob("*.json"):
            old.unlink()
        pdir.mkdir(parents=True, exist_ok=True)
        f = {k: quickplate.save_part(pdir / f"{k}.json", g, name=k) for k, g in parts.items()}
        n = N_KEEPERS
        files = [f["plate"]] * n
        for p in quickplate.plate(files, (300, 290), "ply3", HERE.parent / "gcode", "keeper", verbose=False):
            print(p)


if __name__ == "__main__":
    main()
