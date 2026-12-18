#!/usr/bin/env python3
"""Drawing of the strip around one ring: before (f12) and now, with the thin sections dimensioned.

    python3 marbles/clock/ring_test_strip_drawing.py   # -> marbles/views/ring_test_strip.png
"""
import importlib
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import ring_test as RT

OUT = Path(__file__).resolve().parent.parent / "views" / "ring_test_strip.png"


def outline(bridge, up, dn, cheek_up, cheek_top, ch_dz):
    RT.BRIDGE, RT.TAB_UP, RT.TAB_DN, RT.CHEEK_UP, RT.CHEEK_TOP, RT.CH_DZ = bridge, up, dn, cheek_up, cheek_top, ch_dz
    RT.RING_TAB_TOP = RT.NOTCH_TOP + bridge
    z0, z1, rr, locs = max(RT.segments(RT.f_rings()), key=lambda g: g[1] - g[0])
    return RT.strip_outline(z0, z1, rr, locs), rr[1] - z0


def main():
    cur = (RT.BRIDGE, RT.TAB_UP, RT.TAB_DN, RT.CHEEK_UP, RT.CHEEK_TOP, RT.CH_DZ)
    fig, axs = plt.subplots(1, 3, figsize=(17, 6.5))
    for ax, (title, prm) in zip(axs, (("f12: bridge 1.8, tab 6 long", (1.8, 3.0, 3.0, 0.0, 4.527, 0.0)),
                                      ("f13: bridge 4.0, square step", (4.0, 3.0, 6.0, 6.0, 3.4, 0.0)),
                                      (f"now (f14): bridge {cur[0]:.1f}, sloped step", cur))):
        g, r = outline(*prm)
        for p in getattr(g, "geoms", [g]):
            x, y = p.exterior.xy
            ax.fill([b - r for b in y], [a - RT.DEPTH for a in x], color="burlywood", ec="k", lw=1)
        ax.axhline(0, color="gray", ls="--", lw=0.8)
        ax.text(-14.5, 0.15, "beam face", color="gray", fontsize=8)
        ax.add_patch(plt.Circle((0, RT.XP), RT.RW, color="darkorange"))
        top = RT.RING_TAB_TOP
        nw = RT.NOTCH_W / 2
        ax.annotate("", (nw + 0.2, RT.NOTCH_TOP), (nw + 0.2, top), arrowprops=dict(arrowstyle="<->", lw=0.8))
        ax.text(nw + 0.4, (RT.NOTCH_TOP + top) / 2, f"bridge {top - RT.NOTCH_TOP:.1f}", fontsize=9, va="center")
        lo = -RT.TAB_DN
        ax.annotate("", (lo, RT.NOTCH_TOP - 0.6), (-nw, RT.NOTCH_TOP - 0.6), arrowprops=dict(arrowstyle="<->", lw=0.8))
        ax.text((lo - nw) / 2, RT.NOTCH_TOP - 1.3, f"cheek {RT.TAB_DN - nw:.2f}", fontsize=9, ha="center")
        hi = RT.TAB_UP + RT.CHEEK_UP
        ax.annotate("", (nw, 0.9), (hi, 0.9), arrowprops=dict(arrowstyle="<->", lw=0.8))
        ax.text((nw + hi) / 2, 1.2, f"cheek {hi - nw:.2f}", fontsize=9, ha="center")
        ax.set_title(f"{title}\nthinnest wood around the notch {RT.ligament(g, r):.2f}")
        ax.set_xlim(-15, 15)
        ax.set_ylim(-6.5, 8)
        ax.set_aspect("equal")
        ax.set_xlabel("along the beam (mm, 0 = ring)")
        ax.set_ylabel("proud of the beam face (mm)")
        ax.grid(alpha=0.3)
    outline(*cur)
    fig.suptitle("Strip around one ring (one ply layer; the ring wire in section, orange). Below 0 is in the slot.")
    fig.tight_layout()
    fig.savefig(OUT, dpi=110)
    print(OUT)


if __name__ == "__main__":
    main()
