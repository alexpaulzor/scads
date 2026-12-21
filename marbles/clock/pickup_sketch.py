#!/usr/bin/env python3
"""Entry pickup, concept sketch (2026-12-21): balls waiting on a FIXED track at the bottom of the swing get onto the rig.

Concept B3 (Alex's gate ring, with the hand-off solved): the rig carries a C-shaped "straddle" round a fixed rail track:
  * upper jaw: a ring hanging as a one-way gate. Swinging out it pushes the waiting balls along the track, which
    rises at its end (follows the swing arc, then climbs above it); swinging back it folds up and skips over them.
  * lower jaw: a receiver tray that runs UNDER the track (the track is held from the plywood side only). Balls pushed
    off the track's end drop a few mm onto it; it moves with the gate, so a ball lands with ~no speed relative to it.
    It slopes across the swing (toward the rig) into the rig's feed channel.
The track's end sits inside the smallest working swing so every swing pushes; the waiting balls are pushed every
cycle (the queue length on the track = balls per push).

    python3 marbles/clock/pickup_sketch.py      # -> marbles/views/pickup_sketch.png (+ numbers printed)
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle, Polygon, Rectangle  # noqa: E402

HERE = Path(__file__).resolve().parent
L_PEND, R_PICK, T_PER = 1050.0, 1000.0, 2.05        # pendulum (pivot to the rig's bottom), pickup radius, period
W = 2 * math.pi / T_PER
SWINGS = {"smallest working (stroke 58)": 277.0, "nominal (stroke 64)": 305.0, "maximum (stroke 128)": 610.0}
X_END = 230.0                                       # the track's end (world x at the pickup radius)
R = 19.05 / 2


def amp_at_r(a_bottom):
    return math.asin(a_bottom / L_PEND)


def numbers():
    rows = []
    for name, a in SWINGS.items():
        th = amp_at_r(a)
        a_r = R_PICK * math.sin(th)
        th_e = math.asin(X_END / R_PICK)
        v = W * R_PICK * math.sqrt(max(0.0, th ** 2 - th_e ** 2))          # small-angle SHM in angle
        t_beyond = 2 / W * math.acos(min(1.0, th_e / th))
        rows.append((name, a, a_r, v, t_beyond))
    return rows


def main():
    rows = numbers()
    fig = plt.figure(figsize=(16, 10))
    a = fig.add_subplot(2, 1, 1)
    # the pickup point's arc, the track (concentric, then rising), the straddle at three moments
    th = np.linspace(-0.62, 0.62, 400)
    a.plot(R_PICK * np.sin(th), R_PICK * (1 - np.cos(th)), color="#bbb", lw=1, label="path of the gate's foot")
    xs = np.linspace(120, X_END, 50)
    base = R_PICK * (1 - np.cos(np.arcsin(xs / R_PICK)))
    rise = np.clip((xs - (X_END - 40)) / 40, 0, 1) ** 2 * 8.0          # last 40 mm climbs 8 above the arc
    a.plot(xs, base + rise, color="#a0522d", lw=4, label="fixed track (rails), held from the plywood side")
    for k, xb in enumerate((150, 175, 200)):
        zb = R_PICK * (1 - math.cos(math.asin(xb / R_PICK))) + R
        a.add_patch(Circle((xb, zb), R, fc="#6fa8dc", ec="k"))
    for xg, lab in ((120, "swinging out: gate pushes"), (X_END + 25, "past the end: balls on the receiver")):
        t = math.asin(xg / R_PICK)
        zg = R_PICK * (1 - math.cos(t))
        a.plot([xg - 22, xg - 22], [zg - 2, zg + 22], color="darkorange", lw=3)
        a.add_patch(Rectangle((xg - 22, zg - 14), 70, 4, angle=math.degrees(t), fc="#8fce00", ec="k"))
        a.text(xg - 30, zg + 26, lab, fontsize=8)
    a.set_xlim(-60, 330)
    a.set_ylim(-20, 90)
    a.set_aspect("equal")
    a.set_xlabel("x along the swing at the pickup (mm; 0 under the pivot)")
    a.set_ylabel("z (mm)")
    a.legend(fontsize=8, loc="upper left")
    a.set_title("Pickup B3, side view: orange = the gate ring (one-way; folds up on the swing back), green = the "
                "receiver jaw that runs under the track", fontsize=10)
    b = fig.add_subplot(2, 2, 3)
    b.add_patch(Rectangle((-30, -6), 6, 6, fc="#a0522d"))
    b.add_patch(Rectangle((-12, -6), 6, 6, fc="#a0522d"))
    b.add_patch(Rectangle((-60, -12), 30, 4, fc="#a0522d", alpha=.6))
    b.text(-62, -18, "track held from\nthe plywood side", fontsize=8)
    b.add_patch(Circle((-18, 4.5), R, fc="#6fa8dc", ec="k"))
    b.add_patch(Polygon([(-40, -16), (10, -10), (10, -13), (-40, -19)], fc="#8fce00", ec="k"))
    b.text(-38, -26, "receiver jaw (rig), sloped toward the rig", fontsize=8)
    b.plot([-18, -18], [14, 30], color="darkorange", lw=3)
    b.plot([-18, 15, 15], [30, 30, -13], color="k", lw=2)
    b.text(16, 10, "C-frame\non the rig", fontsize=8)
    b.set_xlim(-70, 40)
    b.set_ylim(-35, 40)
    b.set_aspect("equal")
    b.set_xlabel("y across the swing (mm; plywood to the left)")
    b.set_title("End view: the straddle round the fixed track", fontsize=10)
    c = fig.add_subplot(2, 2, 4)
    c.axis("off")
    lines = [f"Track end at x = {X_END:.0f} mm on a {R_PICK:.0f} mm radius; period {T_PER} s (assumed simple pendulum).", "",
             "swing (rig bottom, each side)   at the pickup   gate speed at the end   time past the end"]
    for name, a_b, a_r, v, t in rows:
        lines.append(f"{name:28s} +-{a_b:4.0f}       +-{a_r:4.0f}        {v * 1000 / 1000:5.0f} mm/s         {t:4.2f} s")
    lines += ["", "A ball pushed off the end drops ~5 mm onto the receiver (0.03 s) moving with it.",
              "At maximum swing the gate meets resting balls at ~1.6 m/s: balls get knocked ahead;",
              "the track's rising end slows them and the receiver must reach ~60 mm past the end."]
    c.text(0, 1, "\n".join(lines), va="top", family="monospace", fontsize=9)
    fig.tight_layout()
    out = HERE.parent / "views" / "pickup_sketch.png"
    fig.savefig(out, dpi=95)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
