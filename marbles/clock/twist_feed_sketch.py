#!/usr/bin/env python3
"""Alex's 'twisted rig' feeder (2026-12-22), drawn as understood: SCHEMATIC, not a model. Rig turned 90 deg about
vertical so the two lanes sit one behind the other ACROSS the swing (y); a fixed queue track under the swing's low
point runs across too, a ball under each lane's path; magnets on M's bottom (one per lane, or one two-pole magnet)
snag them at mid-swing; at the swing end where M is lowest a comb on F strips them; each rolls down its own channel
into its lane's entry cup; M rises and its bottom ring lifts it. -> views/twist_feed_sketch.png"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

R = 9.5
out = Path(__file__).resolve().parent.parent / "views" / "twist_feed_sketch.png"
fig = plt.figure(figsize=(18, 12))

# ---- 1. top view: before / after twist
a = fig.add_subplot(2, 3, 1)
for (cx, lab, lanes) in ((-70, "now", [(-27, 0), (27, 0)]), (70, "twisted 90 deg", [(0, -27), (0, 27)])):
    a.add_patch(Rectangle((cx - 45, -45), 90, 90, fc="none", ec="0.6", ls="--"))
    for lx, ly in lanes:
        a.add_patch(Circle((cx + lx, ly), 10, fc="none", ec="darkorange", lw=2))
        a.add_patch(Circle((cx + lx, ly), R, fc="steelblue", alpha=0.4))
    a.text(cx - 20, 50, lab, fontsize=9)
    a.annotate("", (cx + 40, -60), (cx - 40, -60), arrowprops=dict(arrowstyle="<->"))
    a.text(cx - 18, -72, "swing (x)", fontsize=8)
a.text(-118, -90, "now: both lanes ride the SAME line over the floor\ntwisted: each lane sweeps its own line",
       fontsize=8)
a.set_aspect("equal"); a.set_xlim(-125, 125); a.set_ylim(-100, 65); a.axis("off")
a.set_title("1. TOP view: twist the rig on its vertical axis", fontsize=10)

# ---- 2. top view of the bottom: queue across the swing, a ball under each lane's path
a = fig.add_subplot(2, 3, 2)
for ly in (-27, 27):
    a.add_patch(Rectangle((-150, ly - 10), 300, 20, fc="darkorange", alpha=0.08, ec="darkorange", ls=":"))
    a.text(-148, ly + 11, f"path of lane {'A' if ly < 0 else 'B'} (and its magnet)", fontsize=7, color="darkorange")
a.add_patch(Rectangle((-10, -45), 20, 130, fc="silver", ec="k", alpha=0.6))
for k, y in enumerate((-27, -27 + 19, -27 + 38, 27, 27 + 19, 27 + 38)):
    a.add_patch(Circle((0, y), R, fc="steelblue" if y in (-27, 27) else "lightsteelblue", ec="k"))
a.text(14, 75, "queue (fixed),\nfed from this end", fontsize=8)
a.annotate("", (0, -50), (0, 95), arrowprops=dict(arrowstyle="->", lw=1.5))
a.text(14, -40, "end stop under\nthe FAR lane", fontsize=8)
a.text(14, 0, "a ball sits under\nthe NEAR lane's path\n(just a queue member)", fontsize=8)
a.annotate("", (90, -70), (-90, -70), arrowprops=dict(arrowstyle="<->")); a.text(-25, -82, "swing (x)", fontsize=8)
a.set_aspect("equal"); a.set_xlim(-155, 155); a.set_ylim(-90, 100); a.axis("off")
a.set_title("2. TOP view at the floor: the queue runs ACROSS the swing", fontsize=10)

# ---- 3. timing: s and what happens
a = fig.add_subplot(2, 3, 3)
t = [i / 200 for i in range(201)]
a.plot(t, [math.sin(2 * math.pi * x) for x in t], "k", label="swing angle")
a.plot(t, [-math.sin(2 * math.pi * x) * 0.8 for x in t], "tab:orange", label="M relative to F (s)")
for tx, txt in ((0.0, "mid: magnets pass\nover the queue: GRAB"), (0.25, "swing end, M LOWEST:\ncomb strips, balls roll\nto the lane cups"),
                (0.5, "mid again: grab\n(or nothing to grab)"), (0.75, "other end: M rising,\nits ring lifts the balls")):
    a.axvline(tx, color="0.7", ls=":")
    a.text(tx + 0.01, 1.05 if tx in (0.0, 0.5) else -1.45, txt, fontsize=7)
a.set_ylim(-1.6, 1.6); a.legend(fontsize=7, loc="upper right"); a.set_xlabel("one cycle")
a.set_title("3. one cycle", fontsize=10)

# ---- 4. FRONT close-ups of the rig's bottom (looking along y), tilted as the swing tilts it
TH = math.asin(300 / 1050)
for k, (th, s, lab) in enumerate(((TH, -45, "swing end: M at its LOWEST (s -45)\nmagnets on the UPHILL side; M drops past the comb,\n"
                                    "which strips the ball; it rolls down the channel\ninto the lane's entry cup (F)"),
                                   (0.0, 0, "mid-swing (s 0): the magnet on M's bottom\nskims over the fixed queue and snags a ball"),
                                   (-TH, 45, "other end: M at its highest; on the way up\nM's bottom ring lifted the ball out of the\nentry cup into the lift"))):
    a = fig.add_subplot(2, 3, 4 + k)
    rot = lambda x, z: (x * math.cos(th) - z * math.sin(th), x * math.sin(th) + z * math.cos(th))
    P = lambda pts: [rot(*p) for p in pts]
    a.add_patch(Polygon(P([(-45, 0), (-20, 0), (-20, 140), (-45, 140)]), fc="burlywood", ec="k", alpha=0.7))
    a.text(*rot(-44, 120), "F", fontsize=10)
    a.add_patch(Polygon(P([(20, s + 15), (45, s + 15), (45, s + 160), (20, s + 160)]), fc="khaki", ec="k", alpha=0.7))
    a.text(*rot(30, s + 140), "M", fontsize=10)
    # F: entry cup (a ring at the lane) and the channel + comb below it
    a.add_patch(Polygon(P([(-20, 40), (8, 40), (8, 42), (-20, 42)]), fc="peru", ec="k"))
    a.text(*rot(-18, 45), "entry cup (F)", fontsize=7)
    a.add_patch(Polygon(P([(-20, 22), (36, -2), (36, 1), (-20, 25)]), fc="tan", ec="k"))
    a.text(*rot(-15, 12), "channel (F)", fontsize=7)
    a.add_patch(Polygon(P([(36, -2), (40, -2), (40, 12), (36, 12)]), fc="sienna", ec="k"))
    a.text(*rot(41, 2), "comb (F)", fontsize=7)
    # M: bottom ring + magnet arm reaching below
    a.add_patch(Polygon(P([(-6, s + 30), (20, s + 30), (20, s + 32), (-6, s + 32)]), fc="darkorange", ec="k"))
    a.add_patch(Polygon(P([(26, s + 15), (32, s + 15), (32, s - 8), (26, s - 8)]), fc="khaki", ec="k"))
    a.add_patch(Polygon(P([(24, s - 14), (34, s - 14), (34, s - 8), (24, s - 8)]), fc="dimgray", ec="k"))
    a.text(*rot(36, s - 14), "magnet (on M)", fontsize=7)
    if k == 1:
        a.add_patch(Circle(rot(29, s - 14 - R), R, fc="steelblue", ec="k"))
        a.add_patch(Rectangle((10, -60), 40, 14, fc="silver", ec="k")); a.text(10, -72, "queue end (fixed)", fontsize=7)
        a.add_patch(Circle((-5, -46 + R), R, fc="lightsteelblue", ec="k"))
    elif k == 0:
        a.add_patch(Circle(rot(-6, 41 + R), R, fc="steelblue", ec="k"))
        a.add_patch(Circle(rot(30, 12 + R), R, fc="steelblue", ec="k", alpha=0.3, ls="--"))
        a.annotate("", rot(-4, 34), rot(28, 18), arrowprops=dict(arrowstyle="->", color="steelblue", lw=2))
    else:
        a.add_patch(Circle(rot(7, s + 32 + R), R, fc="steelblue", ec="k"))
    a.set_aspect("equal"); a.set_xlim(-110, 110); a.set_ylim(-80, 170); a.axis("off")
    a.set_title(lab, fontsize=8)
fig.tight_layout()
fig.savefig(out, dpi=95)
print(out)
