#!/usr/bin/env python3
"""Sketch (Alex 2026-12-24): doors made of two edge-on ply tines on a 14ga wire axle, spacer bar between, washers
outside, held by side plates; F's and M's doors the same width, offset sideways so the tines pass each other.
Lane frame: x across (ball column x 27), y from F's wall face (2.63) to M's wall face (30), z up."""
import math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, Arc

R, T, WASH = 19.05 / 2, 2.63, 0.8
GAP = 14.0                         # between a door's tines (inner faces): ball sits 47 deg deep across the lane
OFF = T + 1.4                      # M's door shifted this far in x from F's
XF = 27.0                          # F door centre; M door centre XF + OFF
Y_FAX, Y_MAX = 2.63 + 4.0, 30.0 - 4.0   # axles 4 off each wall face
L = 15.5                           # tine reach from its axle
fig, axs = plt.subplots(1, 2, figsize=(15, 7.5))

ax = axs[0]
ax.set_title("PLAN (x-y): F door (tan) on F's wall, M door (orange) on M's wall,\nsame width, offset %.1f so the tines pass" % OFF, fontsize=10)
ax.add_patch(Rectangle((0, -3), 60, 5.63, fc="#eedd99", ec="k")); ax.text(2, -1.5, "F wall", fontsize=8)
ax.add_patch(Rectangle((0, 30), 60, 5.26, fc="#eedd99", ec="k")); ax.text(2, 32, "M wall", fontsize=8)
for xc, y0, sgn, col, nm in ((XF, Y_FAX, 1, "#d2b48c", "F"), (XF + OFF, Y_MAX, -1, "#e8913a", "M")):
    for sx in (-1, 1):
        x0 = xc + sx * GAP / 2 - (T if sx < 0 else 0)
        ax.add_patch(Rectangle((x0, min(y0 - 2.5 * sgn, y0 + L * sgn)), T, L + 2.5, fc=col, ec="k"))
        xw = x0 - WASH if sx < 0 else x0 + T
        ax.add_patch(Rectangle((xw, y0 - 3.5), WASH, 7, fc="#999", ec="k", lw=.5))
        xs = xw - T - 0.3 if sx < 0 else xw + WASH + 0.3
        ax.add_patch(Rectangle((xs, y0 - 4 if sgn > 0 else y0 - 3), T, 7, fc="#8c6d46", ec="k"))
    ax.add_patch(Rectangle((xc - GAP / 2, y0 + sgn * 1.0 - (3 if sgn < 0 else 0)), GAP, 3, fc=col, ec="k", alpha=.7))
    ax.plot([xc - GAP / 2 - 8, xc + GAP / 2 + 8], [y0, y0], "k-", lw=2)
    ax.text(xc, y0 + sgn * 6, f"{nm} door", ha="center", fontsize=8)
ax.add_patch(Circle((XF, 16.3), R, fill=False, ec="b", lw=1.5, ls="--"))
ax.text(XF, 16.3, "ball on F", ha="center", color="b", fontsize=7)
ax.add_patch(Circle((XF + OFF, 16.3), R, fill=False, ec="r", lw=1, ls=":"))
ax.text(XF + OFF, 9, "ball on M", ha="center", color="r", fontsize=7)
ax.text(30, -8, "black line = 14ga wire axle; grey = washers; brown = side plates holding the axle", ha="center", fontsize=8)
ax.set_xlim(5, 55); ax.set_ylim(-10, 38); ax.set_aspect("equal"); ax.grid(alpha=.3)

ax = axs[1]
ax.set_title("SIDE (y-z) of F's door: one tine, level and folded 72 deg.\nThe ball only cuts a r=%.1f slice at the tine's plane" % math.sqrt(R ** 2 - (GAP / 2 + T / 2) ** 2), fontsize=10)
ax.add_patch(Rectangle((-3, -30), 5.63, 70, fc="#eedd99", ec="k"))
yb = 16.3
rs = math.sqrt(R ** 2 - (GAP / 2 + T / 2) ** 2)
zc = math.sqrt(R ** 2 - (GAP / 2) ** 2)             # ball centre above the tines' top edges
def tine(phi):
    pts = [(0, -2.5), (L, -2.5), (L, 0.0), (yb - Y_FAX + 4, 0.0), (yb - Y_FAX, -1.2), (yb - Y_FAX - 4, 0.0), (0, 0.0)]
    pts = [(-3.0, -2.5)] + pts[1:] + [(-3.0, 0.0)]
    c, s = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    return [(Y_FAX + y * c - z * s, y * s + z * c) for y, z in pts]
ax.add_patch(Polygon(tine(0), closed=True, fc="#d2b48c", ec="k"))
ax.add_patch(Polygon(tine(72), closed=True, fc="#d2b48c", ec="k", alpha=.4))
ax.add_patch(Circle((Y_FAX, 0), 1.03, fc="k"))
ax.add_patch(Circle((yb, zc), rs, fill=False, ec="b", lw=1.5)); ax.text(yb + 5, zc + 2, "ball slice at the tine", color="b", fontsize=7)
ax.add_patch(Circle((yb, zc), R, fill=False, ec="b", lw=.6, ls=":"))
ax.add_patch(Arc((Y_FAX, 0), 2 * (L - 1.5), 2 * (L - 1.5), theta1=0, theta2=72, color="m", lw=3))
ax.text(Y_FAX + 4, 14, "outer tine's tab rides this arc slot\nin the side plate: ends = level and 72 deg", color="m", fontsize=7)
ax.plot([Y_FAX + 10 - 4.7, Y_FAX + 10 - 4.7], [-25, 40], "b:", lw=.8); ax.plot([yb + rs, yb + rs], [-25, 40], "b:", lw=.8)
ax.text(yb, -20, "band the ball sweeps\nat the tine's plane", color="b", fontsize=7, ha="center")
ax.set_xlim(-5, 35); ax.set_ylim(-25, 30); ax.set_aspect("equal"); ax.grid(alpha=.3)
plt.tight_layout(); plt.savefig("../views/tine_door_sketch.png", dpi=95)
