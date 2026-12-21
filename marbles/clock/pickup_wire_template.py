#!/usr/bin/env python3
"""Bending templates for the pickup's fixed wire work (14ga, Alex's ring-rail kit) -> views/pickup_wire_template.png
(overview with every length and angle) and views/pickup_rail_1to1.svg (the rail's side view at 1:1, to print/etch and
bend on).

  rails (x2, identical): straight segments, a BEND_R bend at every vertex (one at the bowl's bottom: the V the queue
                         settles in); stations marked for the cradles and the arms
  cradles               : lift rings clipped to CRADLE_DEG about their bottom; the rails soldered INSIDE at +-RAIL_GAP/2
  arms                  : example last mile (Alex shapes these to suit): from a cradle's far tip back to the hopper's
                          front slot, a loop round an M5 under a keeper screw
  side feed             : two straight wires, a cross wire under their front ends, a post down to the feed cradle's tip
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pickup as K  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Arc, Circle  # noqa: E402

p = K.P
d = K.derived(p)
W = K.wire_parts(p, d)
R, rw = K.R, p["GATE_WIRE"] / 2
verts = W["_verts"]
n = len(verts) - 1
dth = math.degrees(d["lad_dth"])
br = p["BEND_R"]
t = br * math.tan(d["lad_dth"] / 2)                   # each bend eats this much of both neighbouring straights
arc = br * d["lad_dth"]
segs = [math.dist(verts[i], verts[i + 1]) for i in range(n)]
straights = [L - (t if i > 0 else 0) - (t if i < n - 1 else 0) for i, L in enumerate(segs)]
cut = sum(straights) + (n - 1) * arc
fig = plt.figure(figsize=(17, 11))
# ---- rail side view
ax = fig.add_axes([0.04, 0.55, 0.92, 0.38])
xs_, zs_ = zip(*W["_side"])
z0 = min(zs_)
ax.plot(xs_, [z - z0 for z in zs_], color="#555", lw=2.2)
pos = 0.0
for i, (x, z) in enumerate(verts):
    ax.plot(x, z - z0, "o", color="k", ms=3)
    if 0 < i < n:
        ax.annotate(f"bend {dth:.1f} deg\non R{br:.0f}", (x, z - z0), xytext=(0, -26), textcoords="offset points",
                    ha="center", fontsize=8, color="#a33")
for i in range(n):
    (xa, za), (xb, zb) = verts[i], verts[i + 1]
    ax.annotate(f"straight {straights[i]:.1f}", ((xa + xb) / 2, (za + zb) / 2 - z0), xytext=(0, 9), textcoords="offset points",
                ha="center", fontsize=8)
for c in W["cradles"]:
    x = c[len(c) // 2][0]
    zc = K.track_center_z(x, p, d) - d["rail_lift"] - z0
    ax.plot([x, x], [zc - 8, zc + 3], color="#d08a3a", lw=3, alpha=0.8)
for k in p["ARM_VERTS"]:
    x = verts[n // 2 + k][0]
    ax.text(x, K.track_center_z(x, p, d) - d["rail_lift"] - z0 + 6, "arm", ha="center", fontsize=8, color="#9a6a3a")
xb_ = verts[n // 2][0]
ax.text(xb_, -9, "V: the bowl's bottom\n(the queue settles here)", ha="center", va="top", fontsize=8)
ax.text(d["xq"], 14, "feed cradle", ha="center", fontsize=8, color="#d08a3a")
ax.text(verts[-1][0], verts[-1][1] - z0 + 6, "hand-off end:\ncut square, file smooth", ha="right", fontsize=8)
ax.text(verts[0][0], verts[0][1] - z0 + 6, "back end", ha="left", fontsize=8)
ax.set_aspect("equal")
ax.set_title(f"LADDER RAIL x2 (identical), 14ga, side view (true shape; z from its lowest point). Cut {cut:.0f} mm "
             f"(+ trimming). {n} straights, {n - 1} bends of {dth:.1f} deg on the R{br:.0f} jig; vertices "
             f"{segs[0]:.1f} apart along the chord. Orange: cradle stations. Lay the two {p['RAIL_GAP']:.0f} apart "
             f"(centres).", fontsize=10)
ax.set_xlabel("x along the frame (mm, 0 = under the pivot)")
ax.grid(alpha=0.3)
# ---- cradle
ax2 = fig.add_axes([0.04, 0.06, 0.28, 0.4])
rr = p["RING_D"] / 2
half = p["CRADLE_DEG"] / 2
ax2.add_patch(Circle((0, 0), rr, fc="none", ec="#ccc", lw=1, ls="--"))
ax2.add_patch(Arc((0, 0), 2 * rr, 2 * rr, theta1=-90 - half, theta2=-90 + half, color="#d08a3a", lw=4))
yr = p["RAIL_GAP"] / 2
for sy in (-1, 1):
    ax2.add_patch(Circle((sy * yr, -d["ring_h"]), rw, fc="#888", ec="k"))
zb = -d["ring_h"] + d["rail_lift"]
ax2.add_patch(Circle((0, zb), R, fc="#4a86c8", ec="k", alpha=0.35))
tipy, tipz = rr * math.sin(math.radians(half)), -rr * math.cos(math.radians(half))
for sy in (-1, 1):
    ax2.plot([sy * tipy], [tipz], "kx")
ax2.annotate(f"cut here: {90 - half:.0f} deg below the ring's\nequator each side ({p['CRADLE_DEG']:.0f} deg kept,"
             f"\ntips {2 * tipy:.1f} apart)", (tipy, tipz), xytext=(4, 14), textcoords="offset points", fontsize=8)
ax2.annotate(f"rails soldered INSIDE,\ncentres {p['RAIL_GAP']:.0f} apart,\n{d['ring_h']:.2f} under the ring's centre",
             (yr, -d["ring_h"]), xytext=(10, -40), textcoords="offset points", fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.5))
ax2.text(0, zb + R + 1.5, f"ball (centre {d['rail_lift']:.2f} over the rails)", ha="center", fontsize=8)
ax2.set_xlim(-16, 22)
ax2.set_ylim(-14, zb + R + 5)
ax2.set_aspect("equal")
ax2.set_title(f"CRADLE x{len(W['cradles'])}: a lift ring (D{p['RING_D']:.0f}) clipped, seen along the track\n"
              f"(a half ring's tips would come within reach of the gate's bar)", fontsize=9)
ax2.grid(alpha=0.3)
# ---- feed + arm, seen along x (y-z)
ax3 = fig.add_axes([0.37, 0.06, 0.6, 0.4])
for pl in W["feed"][:1] + W["feed_cross"] + W["feed_post"]:
    ax3.plot([q[1] for q in pl], [q[2] for q in pl], color="#777", lw=2.2)
arm = W["arms"][1]
ax3.plot([q[1] for q in arm], [q[2] for q in arm], color="#9a6a3a", lw=2)
c = W["cradles"][-1]
ax3.plot([q[1] for q in c], [q[2] for q in c], color="#d08a3a", lw=3)
ax3.axvspan(d["frame_y"] - 20, d["frame_y"], color="#ccc", alpha=0.5)
ax3.text(d["frame_y"] - 10, d["hop_top0"] + 4, "hopper 2020", ha="center", fontsize=8)
ax3.axvline(d["wall_y"], color="#d9b77e", lw=3)
ax3.text(d["wall_y"] + 1, d["hop_top0"] - 30, "front keeper", fontsize=8, rotation=90)
fy0, fy1 = W["feed"][0][0], W["feed"][0][1]
Lf = math.dist(fy0[1:], fy1[1:])
ax3.text((fy0[1] + fy1[1]) / 2, (fy0[2] + fy1[2]) / 2 + 3, f"side feed x2: straight {Lf:.0f}, falling {p['FEED_SLOPE']:.0f} deg\n"
         f"{p['RAIL_GAP']:.0f} apart (x = {d['xq'] - 7:.1f} / {d['xq'] + 7:.1f}); back ends looped on the back keeper",
         ha="center", fontsize=8)
ax3.text(W["feed_cross"][0][0][1] + 2, W["feed_cross"][0][0][2] - 6, "cross wire under the front ends\n+ post to the feed cradle's far tip",
         fontsize=8)
ax3.text(arm[1][1], arm[1][2] + 2, "arm (example): far tip -> back level past the\nreceiver's edge -> to the hopper's front slot, loop on an M5",
         fontsize=8, color="#9a6a3a")
ax3.set_aspect("equal")
ax3.set_xlabel("y (lift y, mm): frame side <- -> rig")
ax3.set_title("SIDE FEED + ARM, seen along the track (x)", fontsize=9)
ax3.grid(alpha=0.3)
out = HERE.parent / "views" / "pickup_wire_template.png"
fig.savefig(out, dpi=90)
# ---- 1:1 svg of the rail (print / etch, bend on it)
svg = HERE.parent / "views" / "pickup_rail_1to1.svg"
xmin = min(xs_)
pts = " ".join(f"{x - xmin + 10:.2f},{(max(zs_) - z) + 10:.2f}" for x, z in zip(xs_, zs_))
marks = "".join(f'<circle cx="{x - xmin + 10:.2f}" cy="{max(zs_) - z + 10:.2f}" r="1.2" fill="red"/>' for x, z in verts)
wmm, hmm = max(xs_) - xmin + 20, max(zs_) - min(zs_) + 30
svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{wmm:.1f}mm" height="{hmm:.1f}mm" viewBox="0 0 {wmm:.1f} {hmm:.1f}">'
               f'<polyline points="{pts}" fill="none" stroke="black" stroke-width="2.05" stroke-opacity="0.35"/>{marks}'
               f'<text x="10" y="{hmm - 3:.1f}" font-size="4">pickup ladder rail, 1:1, 14ga centre line; red = vertex (bend on R{br:.0f}); '
               f'cut {cut:.0f}</text></svg>')
print(out, svg, f"cut {cut:.1f}, straights {[round(v, 1) for v in straights]}, bend {dth:.2f} deg")
