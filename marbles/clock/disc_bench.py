#!/usr/bin/env python3
"""Two-disc bench test for the magnet-disc lift (Alex 2026-12-24). Layout drawing + the numbers the sim uses.
Frame: x across, y out of the beam's front face toward the viewer, z up. A 2020 stands vertical at x -10..10,
y -10..10. Two SK8s on its +x face (M5 + T-nuts in that face's slot), 200 apart; 8 mm rods along y; each disc is a
3-ply sandwich round a 608 bearing, so the rod stays still and the disc turns. Discs are spur gears (m 2.5, 80 teeth,
pitch 200), coplanar, meshing half-way between the rods. Balls ride on the discs' front faces, held by hard-drive
magnets in pockets behind the front ply. A stripper arm clamps on the upper rod's front end (the rods don't turn) and
reaches back to the mesh point."""
import math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon

T = 2.63
B = dict(MOD=2.5, TEETH=80, PLIES=3, BEAR=(22.0, 7.0, 8.0), SK8=dict(H=33.5, h=20.0, W=42.0, HOLES=32.0, THK=14.0),
         ROD=100.0, GAP_BEAM=5.0, RM=85.0, NMAG=8, MAG=(44.0, 19.0, 5.0), R_BALL=19.05 / 2)
PD = B["MOD"] * B["TEETH"]
R = PD / 2
XC = 10 + B["SK8"]["h"]                  # rod axis: SK8's shaft height off the beam's +x face
Y_DISC0 = 10 + B["GAP_BEAM"]             # disc back face
Y_FACE = Y_DISC0 + B["PLIES"] * T        # disc front face (balls ride here)
ZA, ZB = 0.0, PD                         # rods

if __name__ == "__main__":
    fig, axs = plt.subplots(1, 2, figsize=(15, 10), gridspec_kw=dict(width_ratios=[1.6, 1]))
    ax = axs[0]
    ax.set_title("FRONT (from the viewer): two geared discs on SK8s, ball path (blue), stripper (magenta)", fontsize=10)
    ax.add_patch(Rectangle((-10, -150), 20, 500, fc="0.8", ec="k")); ax.text(-9, 320, "2020", fontsize=8)
    for z, turn, side in ((ZA, "CCW", 1), (ZB, "CW", -1)):
        ax.add_patch(Circle((XC, z), R + B["MOD"], fc="#e8c98a", ec="k", alpha=.8))
        ax.add_patch(Circle((XC, z), R, fill=False, ec="#8b5a2b", ls=":"))
        ax.add_patch(Circle((XC, z), 11, fc="w", ec="k")); ax.add_patch(Circle((XC, z), 4, fc="k"))
        ax.add_patch(Rectangle((10, z - 21), 6, 42, fc="#888", ec="k"))
        for i in range(B["NMAG"]):
            a = math.radians(360 / B["NMAG"] * i + 90)
            L, W = B["MAG"][0] / 2, B["MAG"][1] / 2
            t, r = (-math.sin(a), math.cos(a)), (math.cos(a), math.sin(a))
            cx, cz = XC + B["RM"] * r[0], z + B["RM"] * r[1]
            ax.add_patch(Polygon([(cx + sl * L * t[0] + sw * W * r[0], cz + sl * L * t[1] + sw * W * r[1])
                                  for sl, sw in ((1, 1), (-1, 1), (-1, -1), (1, -1))], fc="#555", alpha=.8))
        ax.text(XC - 30, z - 60, f"turns {turn}", fontsize=8)
    th = [math.radians(t) for t in range(-90, 91, 5)]
    ax.plot([XC + B["RM"] * math.cos(t) for t in th], [ZA + B["RM"] * math.sin(t) for t in th], "b-", lw=2.5)
    th2 = [math.radians(t) for t in range(270, 89, -5)]
    ax.plot([XC + B["RM"] * math.cos(t) for t in th2], [ZB + B["RM"] * math.sin(t) for t in th2], "b-", lw=2.5)
    ax.add_patch(Circle((XC, ZA + B["RM"]), B["R_BALL"], fc="#4682b4", ec="k"))
    ax.add_patch(Polygon([(XC + 5, ZA + 70), (XC + 30, ZA + 96), (XC + 30, ZA + 86), (XC + 5, ZA + 62)], fc="m"))
    ax.plot([XC, XC + 18], [ZB, ZA + 80], color="m", lw=3, alpha=.5)
    ax.text(XC + 35, ZA + 60, "hand-off: A's magnet at its top, B's at its bottom,\n30 apart; the stripper ramp tip stops the ball\nfollowing A down", fontsize=7, color="m")
    ax.text(XC + 60, ZA - 70, "hand crank: an M5 bolt\nin disc A's face", fontsize=7)
    ax.set_xlim(-60, 160); ax.set_ylim(-120, 320); ax.set_aspect("equal"); ax.grid(alpha=.3)

    ax = axs[1]
    ax.set_title("SIDE (from +x): beam, SK8, rod, 3-ply disc on a 608, ball", fontsize=10)
    ax.add_patch(Rectangle((-10, -150), 20, 500, fc="0.8", ec="k"))
    for z in (ZA, ZB):
        ax.add_patch(Rectangle((-B["SK8"]["THK"] / 2, z - 21), B["SK8"]["THK"], 42, fc="#888", ec="k"))
        ax.add_patch(Rectangle((-B["SK8"]["THK"] / 2, z - 4), B["ROD"], 8, fc="#bbb", ec="k"))
        for k in range(B["PLIES"]):
            ax.add_patch(Rectangle((Y_DISC0 + k * T, z - R - 2.5), T, PD + 5, fc="#e8c98a", ec="k", lw=.5))
        ax.add_patch(Rectangle((Y_DISC0 + 0.4, z - 11), 7, 22, fc="#666", ec="k"))
    ax.add_patch(Rectangle((Y_DISC0, ZA + B["RM"] - 9.5), 2 * T, 19, fc="#555"))
    ax.add_patch(Circle((Y_FACE + B["R_BALL"], ZA + B["RM"]), B["R_BALL"], fc="#4682b4", ec="k"))
    ax.plot([Y_FACE + 2 * B["R_BALL"] + 5, Y_FACE + 2 * B["R_BALL"] + 5, Y_FACE + 3], [ZB, ZA + 92, ZA + 92], color="m", lw=3)
    ax.text(Y_FACE + 25, ZB - 40, "stripper arm\n(on B's rod end)", fontsize=7, color="m")
    ax.text(Y_DISC0 - 2, ZA - R - 15, f"disc: back ply + bearing ply (pockets for the\nmagnet) + front ply (ball face), {B['PLIES'] * T:.2f}", fontsize=7)
    ax.set_xlim(-20, 110); ax.set_ylim(-120, 320); ax.set_aspect("equal"); ax.grid(alpha=.3)
    plt.tight_layout(); plt.savefig("../views/disc_bench_layout.png", dpi=90)
    print(f"pitch {PD}, rod axis x {XC}, disc face y {Y_FACE:.2f}, mesh at z {(ZA + ZB) / 2}")
