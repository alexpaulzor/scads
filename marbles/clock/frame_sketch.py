"""Quick sketch of Alex's folding prism frame (2026-12-28), my understanding, for confirmation.
python3 marbles/clock/frame_sketch.py -> marbles/views/frame_sketch.png"""
import math, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle

L = 1219.2; SPREAD = 900.0
H = math.sqrt(L**2 - (SPREAD / 2)**2); half = math.asin(SPREAD / 2 / L)
PIV = H - 40 - 30                      # pivot just under the 2040
fig, ax = plt.subplots(1, 3, figsize=(17, 7.5), gridspec_kw=dict(width_ratios=[1, 1.5, 0.9]))

# ---- end view (look along the top bar)
a = ax[0]; a.set_title(f"END VIEW (along the bar)\nspread {SPREAD:.0f} -> top {H:.0f} high", fontsize=10)
for s in (-1, 1):
    a.plot([0, s * SPREAD / 2], [H, 0], color="slategray", lw=6, solid_capstyle="butt")
    a.text(s * SPREAD / 4 + s * 170, H / 2, '48" x 48" panel\n(2 legs + bottom bar\n+ diagonal brace)', ha="center", fontsize=8, rotation=-s * math.degrees(math.atan2(H, SPREAD / 2)) + s * 90 - s * 90)
a.add_patch(Rectangle((-20, H - 20), 40, 20, color="dimgray")); a.text(-330, H - 10, "2040 top bar (end on,\nflat? 40 wide x 20 tall)", fontsize=8)
for s in (-1, 1): a.add_patch(Circle((s * 22, H + 3), 6, color="red"))
a.text(-330, H + 60, "hinge axes (M5), along the bar", color="red", fontsize=8)
a.plot([0, 0], [PIV, PIV - 1000], color="steelblue", lw=4); a.text(10, PIV - 600, "F (1 m 2020)\nseen edge-on:\nswings in/out\nof the page", fontsize=8, color="steelblue")
a.plot([-SPREAD / 2 - 50, SPREAD / 2 + 50], [0, 0], "k-", lw=1); a.text(0, -60, "floor (open side, width set by the hinge angle)", ha="center", fontsize=8)
d = 220; a.annotate("", (d * math.tan(half), H - d), (0, H - d), arrowprops=dict(arrowstyle="<->", color="purple"))
a.text(-330, H - d - 60, f"panels only ±{d*math.tan(half):.0f}\n{d:.0f} below the apex", fontsize=7, color="purple")
a.set_aspect("equal"); a.set_xlim(-750, 750); a.set_ylim(-120, H + 120); a.axis("off")

# ---- side view (look square at one panel)
a = ax[1]; a.set_title("SIDE VIEW (square to a panel; pendulum swings ALONG the bar, in this plane)\n(panel drawn foreshortened to its height)", fontsize=10)
a.add_patch(Rectangle((-L / 2, H - 40), L, 40, color="dimgray")); a.text(-L / 2, H + 15, '2040 top bar, 48"', fontsize=8)
for x in (-L / 2, L / 2 - 20): a.add_patch(Rectangle((x, 0), 20, H - 40, color="slategray"))
a.add_patch(Rectangle((-L / 2, 0), L, 20, color="slategray")); a.text(-L / 2 + 30, 30, 'bottom bar 48" (inside-corner brackets)', fontsize=8)
a.plot([-L / 2 + 10, L / 2 - 10], [H - 40, 20], color="darkorange", lw=3, ls="--")
a.text(-150, H / 2 + 120, "diagonal brace: pivots on the SAME\nhinge axis at the top, folds with the panel", color="darkorange", fontsize=8)
for x in (-L / 2 + 10, L / 2 - 10): a.add_patch(Circle((x, H + 3), 12, color="red"))
for th, c in ((-20, "lightsteelblue"), (0, "steelblue"), (20, "lightsteelblue")):
    t = math.radians(th); a.plot([0, 1000 * math.sin(t)], [PIV, PIV - 1000 * math.cos(t)], color=c, lw=4 if th == 0 else 2)
a.add_patch(Circle((0, PIV), 10, color="k")); a.text(20, PIV - 30, "pendulum pivot under the bar centre", fontsize=8)
for z, s in ((149, -1), (660, 1), (1171, -1)):
    if PIV - z > 0:
        a.plot([30 - 120, 30 + 266], [PIV - z, PIV - z], color="silver", lw=3)
a.text(320, PIV - 660, "lever arms (3-arm layout:\nthe bottom one is below the floor\nat this height: lift cap ~1.0-1.1 m)", fontsize=7)
a.text(380, PIV - 1000, "±20° swing: bottom moves ±342", fontsize=7, color="steelblue")
a.set_aspect("equal"); a.set_xlim(-L / 2 - 60, L / 2 + 60); a.set_ylim(-120, H + 120); a.axis("off")

# ---- hinge detail (my guess)
a = ax[2]; a.set_title("HINGE DETAIL (my guess, end view)\nleaf on the leg's FACE, flush with the leg's end", fontsize=10)
a.add_patch(Rectangle((-20, -20), 40, 20, fc="dimgray")); a.text(-12, -14, "2040", color="w", fontsize=8)
for s in (-1, 1):
    hx = s * 20; a.add_patch(Circle((hx, 3), 3, color="red"))
    ang = math.radians(-90 - s * math.degrees(half)) if False else None
    # leg hanging from the hinge, tilted outward by the half-angle
    dx, dy = s * math.sin(half), -math.cos(half)
    nx, ny = -dy * s, dx * s
    p0 = (hx + nx * 3, 3 + ny * 3)
    corners = [p0, (p0[0] + dx * 140, p0[1] + dy * 140), (p0[0] + dx * 140 + nx * 20, p0[1] + dy * 140 + ny * 20), (p0[0] + nx * 20, p0[1] + ny * 20)]
    a.add_patch(Polygon(corners, fc="slategray", alpha=.8))
    a.plot([hx, p0[0] + dx * 30], [3, p0[1] + dy * 30], color="gold", lw=3)
a.text(-60, -120, "gold = hinge leaf\nred = M5 axle\n(each leg's end flush\nwith the bar's top face)", fontsize=8)
a.set_aspect("equal"); a.set_xlim(-90, 90); a.set_ylim(-170, 40); a.axis("off")
fig.subplots_adjust(top=0.86, left=0.01, right=0.99, wspace=0.05); fig.savefig("/home/user/scads/marbles/views/frame_sketch.png", dpi=110)
