#!/usr/bin/env python3
"""Drawing of one face along the beam: the strip pieces (in the slot), where the face plate covers the slot (the only
thing that holds a strip piece in), and at each screw the T-nut and how much plate covers each strip end.

    python3 marbles/clock/ring_test_joint_drawing.py   # -> marbles/views/ring_test_joints.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from shapely.geometry import LineString

import ring_test as RT

OUT = Path(__file__).resolve().parent.parent / "views" / "ring_test_joints.png"


def main():
    rings = RT.f_rings()
    strips, (pz0, pz1, plate) = RT.face_outlines(rings)
    fig, axs = plt.subplots(2, 1, figsize=(19, 8.5), gridspec_kw={"height_ratios": [1.2, 1]})
    # two plates end to end: the same plate and the same 2-ring strip repeat; one end piece at each end of the face
    L = pz1 - pz0
    kinds = {n: g for n, g, _ in RT.strip_kinds(rings)}
    starts = [z0 for z0, _, _ in strips]
    two = [(starts[0], kinds["strip_1_bottom"])] + [(starts[1] + k * RT.P * 2, kinds["strip_2"]) for k in range(3)] \
        + [(starts[2] + L, kinds["strip_1_top"])]
    strips2 = [(z0, None, g) for z0, g in two]
    rings2 = list(rings) + [r + L for r in rings]
    for ax, (lo, hi), title in ((axs[0], (pz0 - 3, pz1 + L + 3), "Two face plates along the beam (identical; the middle strip bridges the joint)"),
                                (axs[1], (RT.joints(rings)[0] - 26, RT.joints(rings)[0] + 26), "At a screw, close")):
        # plate cover over the slot centre line (both plates)
        line = LineString([(0, 0), (0, pz1 - pz0)])
        cov = line.intersection(plate)
        for off in (0.0, L):
            for seg in getattr(cov, "geoms", [cov]):
                a, b = seg.coords[0][1] + pz0 + off, seg.coords[-1][1] + pz0 + off
                ax.add_patch(Rectangle((a, 0), b - a, RT.T, fc="#d4a373", ec="k", lw=.5))
        ax.axvline(pz1, color="#c1121f", lw=.8, ls=":")
        ax.text(pz1 + 1, RT.T + 3.2, "plate joint", color="#c1121f", fontsize=7.5)
        ax.text(lo + 1, RT.T + 0.4, "face plate over the slot (holds the strips in)", fontsize=8)
        for (z0, z1, so), col in zip(strips2, ("#a3b18a", "#e9c46a", "#f4a261", "#e9c46a", "#a3b18a")):
            for g in getattr(so, "geoms", [so]):
                xs, ys = g.exterior.xy
                ax.fill([y + z0 for y in ys], [x - RT.DEPTH for x in xs], fc=col, ec="k", lw=.6, alpha=.9)
        ax.axhline(0, color="gray", lw=.6, ls="--")
        up, dn = RT.tnut_gap()
        for zj in RT.joints(rings) + [z + L for z in RT.joints(rings)]:
            ax.add_patch(Rectangle((zj - (RT.NUT_L - RT.HOLE_OFFSET), -RT.DEPTH + 0.3), RT.NUT_L, 3.8, fc="#6c757d",
                                   ec="k", lw=.6))
            ax.plot([zj, zj], [-RT.DEPTH + 0.3, RT.T + 2.7], color="k", lw=2.2)
            ax.add_patch(Rectangle((zj - RT.HEAD_D / 2, RT.T), RT.HEAD_D, 2.75, fc="#264653", ec="k", lw=.5))
            c = RT.strip_cover()
            for z_end, sgn in ((zj + up, 1), (zj - dn, -1)):
                a, b = sorted((z_end, z_end + sgn * c))
                ax.annotate("", (a, -RT.DEPTH - 1.2), (b, -RT.DEPTH - 1.2), arrowprops=dict(arrowstyle="<->", lw=.8))
                ax.text((a + b) / 2, -RT.DEPTH - 2.8, f"{c:.1f} under\nthe plate", ha="center", fontsize=7.5)
        for r in rings2:
            ax.add_patch(plt.Circle((r, RT.XP), RT.RW, color="darkorange"))
        ax.set_xlim(lo, hi)
        ax.set_ylim(-RT.DEPTH - 5, RT.T + 8)
        ax.set_aspect("equal")
        ax.set_title(f"{title}: strips (green / yellow pieces) in the slot below the face (dashed), plate (tan) on "
                     f"it; T-nut (grey) {RT.NUT_L:.0f} long, hole {RT.HOLE_OFFSET} from its end, short side up",
                     fontsize=9)
        ax.set_xlabel("along the beam (mm)")
    fig.tight_layout()
    fig.savefig(OUT, dpi=110)
    print(OUT)


if __name__ == "__main__":
    main()
