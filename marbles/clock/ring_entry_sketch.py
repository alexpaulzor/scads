#!/usr/bin/env python3
"""Ring lift entry (2026-12-18): why the queue can't lean on the cup ball, and an M-tripped escapement.

Side view in the plane through the cup ball (x = cup), y front (-) .. back (+), z up; and the timing over M's stroke.

    python3 marbles/clock/ring_entry_sketch.py   # -> marbles/views/ring_entry_sketch.png
"""
import math
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, Polygon, Rectangle  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ring_lift_geom as G  # noqa: E402

W, P, S, B = 30.0, 30.0, 45.0, 15.0
RY = G.RHO + G.RW
STOP = RY + G.R + 1.0
CUP_Z = G.cradle(G.Lane(W), "F")[1]
SAFE = CUP_Z + G.R + 1 + G.RW          # M ring 0 must be above this while a ball rolls in
A = math.radians(8)


def ramp_z(y):
    return G.RW + (y - 12.0) * math.tan(A)


def main():
    fig, axs = plt.subplots(1, 2, figsize=(16, 7.5), gridspec_kw={"width_ratios": [1.6, 1]})
    ax = axs[0]
    # M ring 0's sweep (all heights it passes through, over its y extent)
    zb, zt = B - S / 2, B + S / 2
    ax.add_patch(Rectangle((-RY, zb - G.RW), 2 * RY, zt - zb + 2 * G.RW, fc="#f4a261", alpha=.18, ec="none"))
    ax.text(0, zt + 2.5, "M ring 0 sweeps here\n(|y| ≤ 11, z -7.5 .. 37.5)", ha="center", fontsize=8, color="#b5651d")
    ax.plot([-RY, RY], [zb, zb], color="#e76f51", lw=2.4)
    ax.plot([-RY, RY], [zt, zt], color="#e76f51", lw=2.4, alpha=.5)
    ax.plot([-RY, RY], [0, 0], color="#126782", lw=2.4)
    ax.text(-RY - 1, 0, "F ring 0\n(the cup)", ha="right", va="center", fontsize=8, color="#126782")
    ax.text(-RY - 1, zb, "M ring 0, lowest", ha="right", va="center", fontsize=8, color="#e76f51")
    ax.text(-RY - 1, zt, "highest", ha="right", va="center", fontsize=8, color="#e76f51")
    ax.add_patch(Circle((0, CUP_Z), G.R, fc="#dcdcdc", ec="k"))
    ax.text(0, CUP_Z, "ball 0", ha="center", va="center", fontsize=8)
    # the ramp
    ys = [12.0, 75.0]
    ax.plot(ys, [ramp_z(y) - G.RW for y in ys], color="#b5838d", lw=3)
    ax.text(60, ramp_z(60) - 4, "ramp from the back, 8°", fontsize=8, color="#8a5a64")
    # bad: a queue leaning on ball 0
    yb = 2 * G.R
    ax.add_patch(Circle((yb, ramp_z(yb) + G.R - G.RW), G.R, fc="none", ec="#c1121f", lw=1.2, ls="--"))
    ax.text(yb, ramp_z(yb) + 2 * G.R + 1, "leaning on ball 0:\ninside M ring 0's sweep", ha="center", fontsize=7.5, color="#c1121f")
    # good: held at the stop, ball 2 behind it
    y1, y2 = STOP + 0.5, STOP + 0.5 + 2 * G.R
    z1, z2 = ramp_z(y1) + G.R - G.RW, ramp_z(y2) + G.R - G.RW
    for y, z, n in ((y1, z1, "1"), (y2, z2, "2")):
        ax.add_patch(Circle((y, z), G.R, fc="#dcdcdc", ec="k"))
        ax.text(y, z, f"ball {n}", ha="center", va="center", fontsize=8)
    # escapement rocker: pivot above ball 1, finger A in front of ball 1, finger B between 1 and 2
    pv = (y1 + 2, z1 + 22)
    fa = (y1 - G.R - 0.8, z1 - 3)
    fb = (y1 + G.R + 0.2, z1 + 6)
    for f, lab in ((fa, "A: holds ball 1"), (fb, "B: up (open)")):
        ax.plot([pv[0], f[0]], [pv[1], f[1]], color="#264653", lw=3)
        ax.text(f[0] + (-1 if f is fa else 1), f[1] - 2.5, lab, fontsize=7.5, ha="right" if f is fa else "left", color="#264653")
    ax.add_patch(Circle(pv, 1.2, fc="#264653"))
    ax.plot([pv[0], pv[0] - 18], [pv[1], pv[1] + 3], color="#264653", lw=3)
    ax.text(pv[0] - 18, pv[1] + 5, "trip arm: a tab on M lifts it\nnear the top: A up, B down", fontsize=7.5, color="#264653")
    ax.axvline(STOP - G.R, color="#2a9d8f", lw=.8, ls=":")
    ax.text(STOP - G.R + 0.5, -14, f"stop: ball centre ≥ {STOP:.1f}", fontsize=7.5, color="#2a9d8f")
    ax.set_xlim(-32, 80)
    ax.set_ylim(-16, 52)
    ax.set_aspect("equal")
    ax.set_xlabel("y: front (-) .. back (+), through the cup")
    ax.set_ylabel("z (mm)")
    ax.set_title("Entry, side view through the cup: hold the queue out of M ring 0's sweep", fontsize=10)

    ax = axs[1]
    s = [-S / 2 + i * S / 200 for i in range(201)]
    ax.plot(s, [B + v for v in s], color="#e76f51", lw=2, label="M ring 0 height")
    ax.axhline(SAFE, color="#2a9d8f", ls="--", lw=1)
    ax.text(-22, SAFE + 1, f"safe for a ball to roll in above {SAFE:.1f}", fontsize=8, color="#2a9d8f")
    s_safe = SAFE - B
    ax.axvspan(s_safe, S / 2, color="#2a9d8f", alpha=.12)
    ax.axvline(-S / 2 + (2 * G.R + 0.05 - CUP_Z + CUP_Z), color=".6", lw=.6)
    ax.text(s_safe + 0.5, 0, f"release window:\ns ≥ {s_safe:.1f}\n(top {S / 2 - s_safe:.0f} of {S:.0f}, up and back)", fontsize=8)
    ax.set_xlabel("M's position s (mm)")
    ax.set_ylabel("z of M ring 0 (mm)")
    ax.set_title("When to let one ball go", fontsize=10)
    fig.suptitle("Ring lift entry: the waiting ball must stay ≥ 21.6 behind the slot plane; an escapement tripped by M "
                 "lets one go near the top (the roll takes ~0.2 s)", fontsize=11)
    fig.tight_layout()
    out = HERE.parent / "views" / "ring_entry_sketch.png"
    fig.savefig(out, dpi=105)
    print(out)


if __name__ == "__main__":
    main()
