#!/usr/bin/env python3
"""Section through the side feed (y-z at x = xq, rig hanging straight): hopper 2020 + keepers, side-feed rails, the
queue at the bowl's bottom, the ladder, its back plate, the gate (fold 0) and the rig's spine/receiver.
-> views/pickup_section.png"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pickup as K  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, Polygon as MP, Rectangle  # noqa: E402

p = K.P
d = K.derived(p)
R, T = K.R, K.T
fig, ax = plt.subplots(figsize=(13, 7.5))
fy, ht = d["frame_y"], d["hop_top0"]
# hopper rail (2020) cut at its inner end, keepers
# (the 2020s and the front keeper end at the gap: drawn dashed, they are just beside this section)
ax.add_patch(Rectangle((fy - 20, ht - 20), 20, 20, fc="none", ec="gray", lw=0.8, ls="--"))
ax.add_patch(Rectangle((fy, ht - 20), T, 20 + p["KEEP_H"], fc="none", ec="#b08a4e", lw=0.8, ls="--"))
ax.add_patch(Rectangle((fy - 20 - T, ht - 20), T, 20 + p["KEEP_H"], fc="#c9a76e", ec="k", lw=0.6))
ax.text(fy - 10, ht - 23, "hopper 2020s + front keeper\n(dashed: they stop at the gap);\nback keeper bridges the gap", ha="center", va="top", fontsize=7)
# the wire work at x = xq: side-feed wire, its cross wire + post, the feed cradle, the ladder's rail wires; an arm (dashed:
# it is at another x)
W = K.wire_parts(p, d)
for pl in W["feed"][:1] + W["feed_cross"] + W["feed_post"]:
    ax.plot([q[1] for q in pl], [q[2] for q in pl], color="#777", lw=2.2)
c = W["cradles"][-1]
ax.plot([q[1] for q in c], [q[2] for q in c], color="#d08a3a", lw=3)
arm = W["arms"][1]
ax.plot([q[1] for q in arm], [q[2] - K.track_center_z(arm[0][0], p, d) + K.track_center_z(d["xq"], p, d) for q in arm],
        color="#9a6a3a", lw=1.5, ls="--")
zt = K.track_center_z(d["xq"], p, d)
for yy in (p["TRACK_Y"] - p["RAIL_GAP"] / 2, p["TRACK_Y"] + p["RAIL_GAP"] / 2):
    ax.add_patch(Circle((yy, zt - d["rail_lift"]), p["GATE_WIRE"] / 2, fc="#888", ec="k"))
ax.text(-128, d["feed_zat"](-128) - 14, "side-feed wires (x2, 14 apart, straight),\nback ends looped on the back keeper;\n"
        "cross wire + post to the feed cradle's far tip", fontsize=8, ha="center")
ax.text(-113, zt - 22, "arm (another x, dashed):\nback to the hopper's front slot", fontsize=7, color="#9a6a3a", ha="center")
# balls: the queue at the bowl's bottom (its first ball), the feed line, one hopper ball beside the gap
ax.add_patch(Circle((p["TRACK_Y"], zt), R, fc="#4a86c8", ec="k", lw=0.6))
ax.text(p["TRACK_Y"], zt + R + 2, "queue at the\nbowl's bottom", ha="center", fontsize=8)
for (x, y, z) in K.hopper_balls(p, d):
    if abs(x - d["xq"]) < 1:
        ax.add_patch(Circle((y, z), R, fc="#7aa7d8", ec="k", lw=0.6))
    elif abs(x - d["xq"]) < p["HOP_GAP"] / 2 + R + 1:
        ax.add_patch(Circle((y, z), R, fc="none", ec="#4a86c8", lw=1.0, ls="--"))
ax.text(d["hop_y"], d["hop_top0"] + 9 + R + 3, "hopper lines (dashed: just beside\nthe gap) lean on the gap ball", ha="center", fontsize=8)
# the gate (fold 0, gate over x = xq), spine + doubler, receiver (rig upright: world z = rig z - PEND_L)
gw = K.gate_wire(p, d, 0.0)
ax.plot([g_[1] for g_ in gw], [g_[2] + d["pin_z"] - p["PEND_L"] for g_ in gw], color="darkorange", lw=2.5, label="gate wire (fold 0)")
ax.add_patch(Rectangle((d["spine_y1"] - T, d["recv_exit_z"] - 20 - p["PEND_L"]), T, d["pin_z"] + 10 - d["recv_exit_z"] + 20,
                       fc="olivedrab", ec="k", lw=0.6))
ax.text(d["spine_y1"] + 4, d["pin_z"] - p["PEND_L"] + 4, "spine + doubler\n(rig)", fontsize=8)
zr = lambda y: d["recv_z0"] + (y - d["recv_y0"]) * -math.tan(math.radians(p["RECV_SLOPE"])) - p["PEND_L"]
ax.add_patch(MP([(d["recv_y0"], zr(d["recv_y0"])), (d["recv_exit_y"], zr(d["recv_exit_y"])),
                 (d["recv_exit_y"], zr(d["recv_exit_y"]) + 3), (d["recv_y0"], zr(d["recv_y0"]) + 3)], fc="yellowgreen", ec="k", lw=0.6))
ax.text(d["recv_y0"] + 2, zr(d["recv_y0"]) - 8, "receiver (rig) passes under the ladder", fontsize=8)
ax.annotate("", xy=(-60, zt - 70), xytext=(fy + 2, zt - 70), arrowprops=dict(arrowstyle="<->", lw=0.7))
ax.text((fy - 60) / 2, zt - 76, f"frame front face -> F's face: {d['frame_gap']:.1f} (derived)", ha="center", fontsize=8)
ax.axvline(2.63, color="burlywood", lw=3)
ax.text(4, zt + 40, "F walls (lift)", fontsize=8, rotation=90)
ax.set_xlim(fy - 32, 10)
ax.text(d["hop_y"] - 8, ht - 60, f"hopper ball line = the feed's 2nd ball: y {d['hop_y']:.1f}", ha="center", fontsize=7, color="#245")
ax.set_ylim(zt - 85, d["pin_z"] - p["PEND_L"] + 22)
ax.set_aspect("equal")
ax.set_xlabel("y (lift y, mm): frame side <- -> viewer side")
ax.set_ylabel("z about the pivot (mm)")
ax.set_title(f"Section through the side feed (x = {d['xq']:.1f}): hopper -> gap ball -> feed rails -> queue at the bowl's bottom "
             f"(QUEUE {p['QUEUE']}: the feed sits {abs(d['xq']):.1f} off the bottom so exactly {p['QUEUE']} balls drop before it is held)",
             fontsize=9)
fig.tight_layout()
fig.savefig(HERE.parent / "views" / "pickup_section.png", dpi=100)
print(HERE.parent / "views" / "pickup_section.png")
