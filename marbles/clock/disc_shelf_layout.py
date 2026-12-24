#!/usr/bin/env python3
"""Layout of Alex's shelf hand-off lift (2026-12-24): discs alternate sides of the 2020, the 2020 strips the ball,
a shelf holds it, the next disc picks it up. Numbers from disc_shelf_mj.py. Drawing only."""
import math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon

T = 2.63; TD = 3 * T; RB = 19.05 / 2; RM = 85; XR = 30; XS = 10 + RB; GAP = 40
H = 2 * math.sqrt(RM ** 2 - (XR - XS) ** 2); ZS = H / 2
A_UP = math.degrees(math.pi - math.asin(H / 2 / RM))
discs = [(0, -1, "A"), (H, 1, "B"), (2 * H, -1, "C")]
col = {-1: "#e8c98a", 1: "#a9c8e8"}

fig, axs = plt.subplots(1, 2, figsize=(15, 11), gridspec_kw=dict(width_ratios=[1.3, 1]))
ax = axs[0]
ax.set_title(f"FRONT (looking along the rods): discs alternate sides of the 2020, {H:.0f} apart\n"
             "tan = near side (y-), blue = far side (y+). Ball path blue; red x = strip point on the 2020 face; magenta = shelf", fontsize=9)
for z, s, nm in discs:
    ax.add_patch(Circle((XR, z), 102.5, fc=col[s], ec="k", alpha=.45 if s > 0 else .6, zorder=1 if s > 0 else 2))
    ax.add_patch(Circle((XR, z), RM, fill=False, ec="0.4", ls=":", zorder=3))
    for k in range(8):
        a = math.radians(A_UP + 45 * k + (0 if s < 0 else 22.5))
        ax.add_patch(Circle((XR + RM * math.cos(a), z + RM * math.sin(a)), 6, fc="#555", zorder=3))
    ax.add_patch(Circle((XR, z), 4, fc="k", zorder=4))
    ax.add_patch(Rectangle((10, z - 21), 33.5, 42, fc="#888", ec="k", zorder=4))
    ax.text(XR + 40, z - 8, f"disc {nm}\n(SK8 on the 2020)", fontsize=7, zorder=5)
    th = [math.radians(t) for t in range(int(-A_UP), int(A_UP) + 1, 4)]
    ax.plot([XR + RM * math.cos(t) for t in th], [z + RM * math.sin(t) for t in th], "b-", lw=2.5, zorder=5)
for z in (-ZS, ZS, H + ZS):
    ax.plot(XS, z, "rx", ms=12, mew=3, zorder=6)
    ax.add_patch(Rectangle((10, z - RB - 1 - 4), 14, 4, fc="m", zorder=6))
    ax.add_patch(Circle((XS, z), RB, fc="#4682b4", ec="k", alpha=.6, zorder=6))
ax.add_patch(Rectangle((-10, -200), 20, 620, fc="0.75", ec="k", zorder=3)); ax.text(-9, 400, "2020\n(F)", fontsize=8, zorder=6)
ax.annotate("ball rides A up the far side, over the top,\nhits the 2020 here, drops on the shelf,\nrolls across to B, B carries it on",
            (XS, ZS), (60, ZS + 40), fontsize=7, arrowprops=dict(arrowstyle="->"), zorder=7)
ax.set_xlim(-90, 170); ax.set_ylim(-130, 2 * H + 120); ax.set_aspect("equal"); ax.grid(alpha=.3)

ax = axs[1]
ax.set_title("END (from +x, looking at the 2020's face): rods, discs either side,\nshelf across the gap, GT2 belts on the outer faces", fontsize=9)
ax.add_patch(Rectangle((-10, -200), 20, 620, fc="0.75", ec="k"))
for z, s, nm in discs:
    y0 = s * GAP / 2
    ax.add_patch(Rectangle((-50, z - 4), 100, 8, fc="#bbb", ec="k"))
    ax.add_patch(Rectangle((-7, z - 21), 14, 42, fc="#888", ec="k"))
    ax.add_patch(Rectangle((min(y0, y0 + s * TD), z - 102.5), TD, 205, fc=col[s], ec="k", alpha=.8))
    yp = y0 + s * TD
    ax.add_patch(Rectangle((min(yp, yp + s * 3 * T), z - 26), 3 * T, 52, fc="#d9a066", ec="k"))   # pulley: 3 plies, 80T ~ r25.5
    ax.text(s * 56 - (22 if s < 0 else 0), z + 30, f"{nm}", fontsize=10)
for z in (-ZS, ZS, H + ZS):
    ax.add_patch(Polygon([(-19.5, z - RB - 1 + 1.7), (19.5, z - RB - 1 - 1.7), (19.5, z - RB - 5 - 1.7), (-19.5, z - RB - 5 + 1.7)], fc="m"))
    ax.add_patch(Circle((-GAP / 2 + RB, z), RB, fc="#4682b4", ec="k", alpha=.5))
    ax.add_patch(Circle((GAP / 2 - RB, z), RB, fc="#4682b4", ec="k"))
    ax.annotate("", (GAP / 2 - RB - 3, z + 12), (-GAP / 2 + RB + 3, z + 12), arrowprops=dict(arrowstyle="->", color="b"))
for s in (-1, 1):
    yb = s * (GAP / 2 + TD + 1.5 * T + 2)
    ax.plot([yb, yb], [-120, 2 * H + 30], color="k", lw=2, ls="--")
ax.text(-65, -150, "belt loop per side (y-: A, C, E...; y+: B, D...)\nboth from one drive shaft below: same turn direction,\nhalf-magnet phase set by belt teeth", fontsize=7)
ax.text(-60, ZS + 25, "shelf tilts 5 deg toward B", fontsize=7, color="m")
ax.set_xlim(-75, 75); ax.set_ylim(-170, 2 * H + 120); ax.set_aspect("equal"); ax.grid(alpha=.3)
plt.tight_layout(); plt.savefig("../views/disc_shelf_layout.png", dpi=80)
print(f"stack pitch {H:.1f}, strip point x {XS:.1f} z {ZS:.1f} from the lower disc, strip angle {A_UP:.1f} deg")
