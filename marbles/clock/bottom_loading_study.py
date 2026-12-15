#!/usr/bin/env python3
"""Bottom-loading options for the pendulum lift (2026-12-15 study, see BOTTOM_LOADING.md): side sections (y-z) through
the right lane (x = +20) at M's LOWEST point, z = 0 at station 0 (the centre of the ball in M's lowest hole, which the
entry must fill). Ghosted: things at other x (M's beam and the KP08 at x 0, the shaft, F's beam at x 30..50).

    python3 marbles/clock/bottom_loading_study.py      # -> marbles/views/bottom_loading_options.png
"""
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, Polygon, Rectangle  # noqa: E402

HERE = Path(__file__).resolve().parent
T, BALL, HOLE = 2.63, 19.05, 21.2
R, HR = BALL / 2, HOLE / 2
SP, KP_H, KP_BASE, KP_BORE_UP, KP_L, KP_HOUSE_R = 5.0, 29.0, 5.0, 27.5, 55.0, 14.0
KP_BOTTOM = -1.5                      # KP08 base bottom, relative to M's beam bottom (lower T-nut flush)
LAND = 10.0                           # tray slope into the hole (deg)


def rect(ax, y0, y1, z0, z1, col, a=1.0, ls="-", lab=None, hatch=None):
    ax.add_patch(Rectangle((y0, z0), y1 - y0, z1 - z0, fc=col, ec="black", lw=0.6, alpha=a, ls=ls, hatch=hatch))
    if lab:
        ax.text((y0 + y1) / 2, z1 + 1.5, lab, ha="center", va="bottom", fontsize=7)


def plate_with_hole(ax, y0, z0, z1, hole_z, col, lab=None, hole=HR, slot_up=0.0, a=1.0):
    """a ply plate (y0..y0+T) from z0 to z1 with an opening hole_z-hole .. hole_z+hole+slot_up"""
    lo, hi = hole_z - hole, hole_z + hole + slot_up
    if z0 < lo:
        rect(ax, y0, y0 + T, z0, lo, col, a)
    if hi < z1:
        rect(ax, y0, y0 + T, hi, z1, col, a)
    if lab:
        ax.text(y0 + T / 2, z1 + 1.5, lab, ha="center", va="bottom", fontsize=7, rotation=90)


def tray(ax, side, y_face, z_floor, length=55.0):
    """the tray's floor: from the plate face outward, rising LAND deg; a ball queued on it"""
    s = 1 if side > 0 else -1
    y1 = y_face + s * length
    zf1 = z_floor + length * math.tan(math.radians(LAND))
    ax.add_patch(Polygon([(y_face, z_floor), (y1, zf1), (y1, zf1 - 4), (y_face, z_floor - 4)], fc="#e9c46a", ec="black", lw=0.6))
    yq = y_face + s * (R + 1 + 22)
    ax.add_patch(Circle((yq, z_floor + (yq - y_face) * s * math.tan(math.radians(LAND)) + R), R, fc="#cfd8e3", ec="#555", lw=0.6))


def scene(ax, title, st_above_beam, side, f_keeper_slot=False, notes=(), kp_up=0.0):
    beam = -st_above_beam                  # M's beam bottom (z), station 0 = 0
    # M's beam (x 0, ghost) and the KP08 on its -y face (x 0, ghost), the shaft heading -y
    rect(ax, -10, 10, beam, 95, "#9db4c0", 0.25, "--", "M beam (x 0)")
    kb = beam + KP_BOTTOM + kp_up
    rect(ax, -10 - T - SP - KP_BASE, -10 - T - SP, kb, kb + KP_L, "#555", 0.45, "--")
    bore = kb + KP_BORE_UP
    yb = -10 - T - SP - (KP_H - (KP_H - 15))     # bore 15 off the base face
    yb = -10 - T - SP - 15.0
    ax.add_patch(Circle((yb, bore), KP_HOUSE_R, fc="#555", ec="black", lw=0.6, alpha=0.45, ls="--"))
    ax.text(yb, bore + KP_HOUSE_R + 1.5, "KP08 (x 0)", ha="center", fontsize=7)
    ax.add_patch(Rectangle((yb - 45, bore - 4), 45, 8, fc="silver", ec="black", lw=0.5, alpha=0.6, ls="--"))
    ax.text(yb - 47, bore + 5, "shaft (over the LEFT lane only)", fontsize=6, ha="left")
    # F's beam (x 30..50, ghost)
    rect(ax, 0, 20, -60, 95, "#c9c9c9", 0.18, "--")
    ax.text(10, -58, "F beam (x 30..50)\nbottom: shelf rails, z ?", ha="center", fontsize=6)
    # the four plates at the lane (x 20)
    plate_with_hole(ax, -10 - T, -30, 95, 0, "#f4a3c0", "M keeper", hole=HR)          # moves with M: hole always at its M hole
    plate_with_hole(ax, -T, -30, 95, 0, "#b5838d", "F sieve", hole=HR, slot_up=0)       # F's opening at station 0 (as today)
    plate_with_hole(ax, 10, -30, 95, 0, "#9db4c0", "M sieve", hole=HR)
    plate_with_hole(ax, 20, -30, 95, 0, "#a8dadc", "F keeper", hole=HR if f_keeper_slot else 0.0,
                    slot_up=14.0 if f_keeper_slot else 0.0)
    ax.add_patch(Circle((5, 0), R, fc="#4a90d9", ec="black", lw=0.6))
    ax.text(5, -R - 4, "station 0", ha="center", fontsize=7)
    if side < 0:
        tray(ax, -1, -10 - T - 1, -R)
    else:
        tray(ax, +1, 20 + T, -R)
    ax.set_xlim(-75, 80); ax.set_ylim(-62, 100); ax.set_aspect("equal")
    ax.set_title(title, fontsize=10)
    ax.set_xlabel("y  (−: M keeper side · +: F keeper side)", fontsize=8)
    for i, n in enumerate(notes):
        ax.text(-73, 96 - 6 * i, n, fontsize=7, va="top")


def main():
    fig, axs = plt.subplots(1, 3, figsize=(18, 7.5))
    scene(axs[0], "TODAY: station 0 is 15 above M's beam bottom\n→ the KP08 and its shaft sit beside the balls",
          15.0, -1, notes=["tray must split around the KP08 and", "dodge the shaft (rig_bottom v3)"])
    scene(axs[1], "A-up: the KP08 bolted 20 higher on M (beam, plates unchanged)\n→ one straight tray under it, M keeper side",
          15.0, -1, kp_up=20.0, notes=["ball top 17 under the shaft", "tray (+12 ridge) 1 under the KP08 base",
                                       "tray keeps 1 off the moving M keeper", "SK8 moves 20 up the link"])
    scene(axs[2], "B: entry through F's keeper (fixed), +y side\nKP08 untouched; F keeper gets a slot at station 0",
          15.0, +1, f_keeper_slot=True, notes=["tray bolts straight onto F's keeper", "ball waits in the slot against",
                                                 "M's sieve; drops in at M-lowest"])
    fig.tight_layout()
    out = HERE.parent / "views" / "bottom_loading_options.png"
    fig.savefig(out, dpi=110)
    print(out)


if __name__ == "__main__":
    main()
