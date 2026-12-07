#!/usr/bin/env python3
"""Parallel-link lift rig, sketch v2 (to scale, mm). The 1 m rig translates on two swing frames (front and back),
each = a top 8 mm shaft in pillow blocks + two side bars outside the rig + a bottom 8 mm shaft fixed to the rig by
a yoke. The rig never tilts: at both ends of the swing every sieve position gets the same outward pull.
M is driven by a lever fixed to the back swing frame's side bar at its lower joint (it turns +-th vs the rig).

ASSUMED (to confirm): rig mass 4 kg, links = 2020, pivots 30 below the frame top, frame inside width, yoke shape.
    python3 marbles/clock/parallel_link_rig.py      # -> marbles/views/parallel_link_rig.png"""
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon

G, T_PER = 9810.0, 2.0
L_SIMPLE = G * (T_PER / 2 / math.pi) ** 2          # 994: massless links
RIG_KG, LINK_KG = 4.0, 0.52                         # ASSUMED rig mass; 2020 x ~1.03 m per side bar
# 4 uniform bars pivoting at the top + the rig translating at their ends: L_eff = L (M + 4m/3) / (M + 2m)
L = L_SIMPLE * (RIG_KG + 2 * LINK_KG) / (RIG_KG + 4 * LINK_KG / 3)
FRAME = 1219.2
Z_PIV = FRAME - 30.0
A = 60.0                         # shafts at y = +-A (in front of / behind the rig stack, which spans y -12.6..22.6)
RIG_BOT = 30.0                   # rig bottom at rest
Z_LOW = Z_PIV - L                # lower shafts at rest
RIG, SWING, STROKE = 1000.0, 300.0, 34.0
th = math.asin(SWING / L)
rise = L * (1 - math.cos(th))
LEVER = STROKE / 2 / math.sin(th)
X_BAR = 76.0                     # side bars' centre plane (rig is 100 wide outside; 2020 bar; 12 clear)
Y0, Y1 = -10 - 2.63, 20 + 2.63   # rig stack front / back (from pendulum_bottom.py)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(16, 11), gridspec_kw={"width_ratios": [1.35, 1]})
# ---------------- side view (y-z, the swing plane) ----------------
for x0 in (-720, 720):
    pass
ax.add_patch(Rectangle((-720, FRAME - 20), 1440, 20, color="k")); ax.text(-715, FRAME + 8, 'frame top bar (48" frame)', fontsize=8)
ax.add_patch(Rectangle((-720, -20), 1440, 20, color="k"))
for ang, al in ((0, 1.0), (th, .22), (-th, .22)):
    dy, dz = L * math.sin(ang), L * (1 - math.cos(ang))
    zl = Z_LOW + dz
    zb = RIG_BOT + dz
    ax.add_patch(Rectangle((Y0 + dy, zb), Y1 - Y0, RIG, color="silver", ec="0.3", alpha=al))
    ax.add_patch(Polygon([(-A - 12 + dy, zl - 14), (A + 12 + dy, zl - 14), (A + 12 + dy, zl + 14), (-A - 12 + dy, zl + 14)],
                         color="peru", alpha=al * .9))                                   # yoke (side plate)
    for s in (-A, A):
        ax.plot([s, s + dy], [Z_PIV, zl], color="steelblue", lw=5, alpha=al, solid_capstyle="round")
        ax.add_patch(Circle((s + dy, zl), 5, color="k", alpha=al))
    # lever on the back bar (y = +A), fixed to the bar: horizontal toward the rig at rest, turns with the bar
    tip = (A + dy - LEVER * math.cos(ang), zl + LEVER * math.sin(ang))
    ax.plot([A + dy, tip[0]], [zl, tip[1]], color="crimson", lw=3, alpha=al)
    ax.plot([tip[0], tip[0]], [tip[1], tip[1] + 60], color="crimson", lw=1.5, ls="--", alpha=al)   # drop link up to M
for s in (-A, A):
    ax.add_patch(Rectangle((s - 16, Z_PIV - 13), 32, 26, color="0.25"))
    ax.add_patch(Circle((s, Z_PIV), 4, color="w"))
ax.annotate("top shafts, 8 mm, in pillow blocks on a plate\nunder the frame top bar (2 shafts, 120 apart)", (A + 16, Z_PIV), (110, Z_PIV - 110),
            arrowprops=dict(arrowstyle="->"), fontsize=8)
ax.annotate(f"side bars {L:.0f} pivot to pivot\n(front pair + back pair, outside the rig)", (A + 0.5 * L * math.sin(th), Z_PIV - L / 2),
            (230, Z_PIV - 380), arrowprops=dict(arrowstyle="->"), fontsize=8)
ax.annotate("bottom shafts, 8 mm, fixed in the yoke;\nthe bars turn on them (608s)", (-A, Z_LOW), (-700, Z_LOW + 230),
            arrowprops=dict(arrowstyle="->"), fontsize=8)
ax.annotate(f"M lever {LEVER:.1f}, fixed to the back bar;\ntip moves +-{STROKE / 2:g} up/down, {LEVER * (1 - math.cos(th)):.1f} sideways;\n"
            "drop link (dashed) up to M", (A - LEVER / 2, Z_LOW), (-700, Z_LOW - 75), arrowprops=dict(arrowstyle="->"), fontsize=8)
ax.annotate("rig: F + M + sieves (silver),\nnever tilts", (Y1, 600), (-700, 650), arrowprops=dict(arrowstyle="->"), fontsize=8)
ax.text(240, RIG_BOT + RIG + rise + 15 - 130, f"+{rise:.1f} at the ends", fontsize=8)
ax.set_aspect("equal"); ax.set_xlim(-720, 720); ax.set_ylim(-40, FRAME + 60)
ax.set_xlabel("y = swing"); ax.set_ylabel("z")
ax.set_title(f"Side view (swing plane): rest + both ends (+-{SWING:g}, bars +-{math.degrees(th):.2f} deg)")

# ---------------- front view (x-z, looking along the swing) ----------------
bx.add_patch(Rectangle((-160, FRAME - 20), 320, 20, color="k"))
bx.add_patch(Rectangle((-160, -20), 320, 20, color="k"))
bx.add_patch(Rectangle((-10, RIG_BOT), 20, RIG, color="0.75", ec="0.3")); bx.text(0, RIG_BOT + RIG + 10, "F", ha="center", fontsize=8)
for s in (-1, 1):
    bx.add_patch(Rectangle((s * 40 - 10, RIG_BOT + 40), 20, RIG - 40, color="0.85", ec="0.3"))
    bx.add_patch(Rectangle((s * X_BAR - 10, Z_LOW), 20, L, color="steelblue", alpha=.85))
    bx.add_patch(Rectangle((s * 62 - 1.5, Z_LOW - 25), 3, 70, color="peru"))           # yoke side plates
    bx.add_patch(Rectangle((s * X_BAR - 16, Z_PIV - 13), 32, 26, color="0.25"))
bx.plot([-X_BAR - 14, X_BAR + 14], [Z_PIV, Z_PIV], color="k", lw=3)
bx.plot([-X_BAR - 14, X_BAR + 14], [Z_LOW, Z_LOW], color="k", lw=3)
bx.text(0, Z_PIV + 18, "top shaft (one each for front and back pairs)", ha="center", fontsize=7)
bx.text(0, Z_LOW - 40, "bottom shaft passes in front of / behind the rig", ha="center", fontsize=7)
bx.text(-150, RIG_BOT + RIG / 2, "M", fontsize=8); bx.annotate("", (-40, RIG_BOT + RIG / 2), (-130, RIG_BOT + RIG / 2), arrowprops=dict(arrowstyle="->"))
bx.add_patch(Rectangle((-160, RIG_BOT + 5), 110, 25, color="tan", alpha=.6))
bx.text(-158, RIG_BOT + 34, "feed from behind (-x):\nkeep yoke + bars above it", fontsize=7)
bx.set_aspect("equal"); bx.set_xlim(-170, 170); bx.set_ylim(-40, FRAME + 60)
bx.set_xlabel("x = along the shafts"); bx.set_title("Front view (looking along the swing), at rest")
fig.suptitle(f"Parallel-link lift rig: links {L:.0f} for a {T_PER:g} s period (2020 bars, rig {RIG_KG:g} kg ASSUMED), "
             f"outward pull at the ends {(2 * math.pi / T_PER) ** 2 * SWING / G:.3f} g at every height", fontsize=11)
out = Path(__file__).resolve().parent.parent / "views" / "parallel_link_rig.png"
fig.tight_layout(); fig.savefig(out, dpi=105)
print(out, f"L {L:.1f} th {math.degrees(th):.2f} rise {rise:.1f} lever {LEVER:.1f} side {LEVER * (1 - math.cos(th)):.1f} "
      f"lower shafts z {Z_LOW:.1f} rig {RIG_BOT:.0f}..{RIG_BOT + RIG:.0f} top clear {Z_PIV - 13 - (RIG_BOT + RIG + rise):.1f}")
