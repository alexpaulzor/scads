#!/usr/bin/env python3
"""Sketch (2026-12-17): an omega-shaped wire pawl (Alex's idea) hinged in a 2020 side slot.

The feet flare out behind the slot's lips (the hinge, bearing on the lips' backs), the neck passes the 6.2 opening,
the loop reaches into the lane. The loop is wider than the opening: folding up, it lands on the beam face, which is
the open stop. A ply plug pressed into the opening under the neck is the rest stop.

    python3 marbles/clock/wire_pawl_sketch.py   # prints the numbers, -> marbles/views/wire_pawl_concept.png
"""
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Arc, Circle, Rectangle  # noqa: E402

HERE = Path(__file__).resolve().parent
R = 19.05 / 2
WD = 2.05                    # 14ga galvanized
WR = WD / 2
OPEN, LIP, CAV_W, DEPTH = 6.2, 1.8, 11.0, 6.1     # typical 6 mm 2020 slot
X_T = -LIP - WR              # hinge axis (x from the face): the feet bear on the lips' backs under load
NECK = 1.9                   # neck legs' centrelines at +-NECK (outside 2*NECK + WD = 5.85 < 6.2)
FOOT = 4.4                   # feet reach +-FOOT (outer 2*(FOOT+WR) = 10.85 < cavity 11)
LOOP_R = 3.0                 # loop centreline radius (outer half-width 4.03 > the opening's 3.1: lands on the lips)
STOP = 82.0                  # wanted open stop (deg)
A_C = (-X_T - WR) / math.cos(math.radians(STOP))   # loop centre along the arm: its widest point meets the face at STOP
L_TIP = A_C + LOOP_R         # tip (centreline) along the arm
PLUG_TOP = -WR - 0.05        # lower plug's top (z from the axis): the neck rests on it


def numbers():
    reach = X_T + L_TIP                     # tip centreline, x from the face, at rest (0 deg)
    # a ball going by leans on the other beam (centre 10.475 from this face); its section 5 off centre (the pawl's
    # plane is 5 from the ball's in y) reaches 10.475 - 8.107 = 2.37 from this face
    near = (30 - R) - 10 - math.sqrt(R * R - 25)      # ball against F (x 30): 2.37 from M's face
    need = math.degrees(math.acos((near - WR - X_T) / L_TIP))
    com = (L_TIP * 0.55) * math.cos(math.radians(STOP))
    neck_len = A_C - math.sqrt(LOOP_R ** 2 - NECK ** 2)
    wire = 2 * (FOOT - NECK) + 2 * neck_len + LOOP_R * (2 * math.pi - 2 * math.asin(NECK / LOOP_R))
    mass = math.pi * WR ** 2 * wire * 7.85e-3
    sens = math.degrees((-X_T - WR) / A_C ** 2 / math.sin(math.radians(STOP)))
    return dict(reach=reach, need=need, com=com, neck_len=neck_len, wire=wire, mass=mass, sens=sens)


def omega_pts(n=200):
    """centreline of the omega in its own plane: a along the arm from the hinge axis, b across (y)"""
    a0 = A_C - math.sqrt(LOOP_R ** 2 - NECK ** 2)
    ph = math.asin(NECK / LOOP_R)
    left = [(0, -FOOT), (0, -NECK), (a0, -NECK)]
    arc = [(A_C - LOOP_R * math.cos(t), -LOOP_R * math.sin(t))
           for t in [ph + i * (2 * math.pi - 2 * ph) / n for i in range(n + 1)]]
    right = [(a0, NECK), (0, NECK), (0, FOOT)]
    return left + arc + right


def main():
    N = numbers()
    print(f"hinge {X_T:.3f} from the face; loop centre {A_C:.2f}, tip {L_TIP:.2f} along the arm; tip reaches "
          f"{N['reach']:.2f} past the face (ball centre {R:.2f})")
    print(f"open stop {STOP} deg (loop on the face; {N['sens']:.2f} deg per mm of bend error), a ball needs "
          f"{N['need']:.1f}; gravity lever at the stop {N['com']:.2f} mm")
    print(f"neck {N['neck_len']:.1f}, wire {N['wire']:.1f} mm per pawl, {N['mass']:.2f} g")
    fig, axs = plt.subplots(1, 3, figsize=(17, 7), gridspec_kw={"width_ratios": [1.05, 1.15, 0.8]})

    # ---- the flat shape (jig template), true size, with the pegs
    ax = axs[0]
    pts = omega_pts()
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color="#555", lw=WD * 4.2, solid_capstyle="round")
    for c, r, lab in (((A_C, 0), LOOP_R - WR, "loop peg"), ((-0.0, 0), NECK - WR, "")):
        if r > 0.3:
            ax.add_patch(Circle(c, r, fc="#d4a373", ec="k", lw=.6))
    ax.add_patch(Circle((A_C, 0), LOOP_R - WR, fc="#d4a373", ec="k", lw=.6))
    ax.text(A_C, 0, f"peg\nØ{2 * (LOOP_R - WR):.1f}", fontsize=7, ha="center", va="center")
    ax.add_patch(Rectangle((-4, -NECK + WR), 4 + N["neck_len"] - 0.5, 2 * (NECK - WR), fc="#d4a373", ec="k", lw=.6))
    ax.text(N["neck_len"] / 2, 0, f"spacer {2 * (NECK - WR):.2f}", fontsize=6.5, ha="center", va="center")
    for sy in (-1, 1):
        ax.add_patch(Circle((-WR - 0.9, sy * (NECK + WR + 0.9)), 0.9, fc="#7f8c8d", ec="k", lw=.6))
    def dim(p0, p1, t, off):
        ax.annotate("", p0, p1, arrowprops=dict(arrowstyle="<->", lw=.7))
        ax.text((p0[0] + p1[0]) / 2 + off[0], (p0[1] + p1[1]) / 2 + off[1], t, fontsize=7.5, ha="center", va="center")
    dim((0, -FOOT - 2.2), (L_TIP, -FOOT - 2.2), f"{L_TIP:.1f} hinge axis → tip (centrelines)", (0, -0.9))
    dim((-2.5, -FOOT), (-2.5, FOOT), f"feet {2 * FOOT:.1f}", (-2.2, 0))
    dim((A_C + LOOP_R + 2, -LOOP_R), (A_C + LOOP_R + 2, LOOP_R), f"loop {2 * LOOP_R:.0f}", (2.2, 0))
    dim((3.5, NECK + 2.2), (3.5, -NECK - 2.2), "", (0, 0))
    ax.text(3.5, NECK + 3.1, f"neck {2 * NECK:.1f} (c/l)", fontsize=7.5, ha="center")
    ax.text(-1.5, -FOOT - 0.2, "bend\npegs", fontsize=6.5, ha="right", va="top", color="#555")
    ax.set_xlim(-7, L_TIP + 6)
    ax.set_ylim(-9, 9)
    ax.set_aspect("equal")
    ax.set_title(f"The Ω, flat (a bending-jig template): 14ga, {N['wire']:.0f} mm of wire, {N['mass']:.1f} g", fontsize=9)
    ax.set_xlabel("along the pawl (mm)")

    # ---- section through the slot at the neck (x from M's face, z from the hinge)
    ax = axs[1]
    ax.add_patch(Rectangle((-10, -10), 10, 34, fc="#b8bcc2", ec="none"))
    ax.add_patch(Rectangle((-DEPTH, -10), DEPTH, 34, fc="white", ec="none"))
    ax.plot([0, 0], [-10, 24], color="k", lw=.8)
    ax.plot([-DEPTH, -DEPTH], [-10, 24], color="k", lw=.8)
    ax.plot([-LIP, -LIP], [-10, 24], color="0.5", lw=.6, ls="--")
    ax.text(-LIP / 2, 23.5, "lips\n(either\nside)", fontsize=6.5, ha="center", va="top", color="0.4")
    ax.add_patch(Rectangle((-2.63, PLUG_TOP - 6), 2.63, 6, fc="#d4a373", ec="k", lw=.6))
    ax.text(-2.8, PLUG_TOP - 3, "ply plug\n(rest stop)", fontsize=7, ha="right", va="center")
    ax.add_patch(Circle((X_T, 0), WR, fc="#555", ec="k", lw=.5))
    ax.text(X_T - 1.4, 1.6, "feet\n(hinge)", fontsize=7, ha="right", va="bottom")

    def side(th, **kw):
        t = math.radians(th)
        d = (math.cos(t), math.sin(t))
        ax.plot([X_T, X_T + d[0] * L_TIP], [0, d[1] * L_TIP], solid_capstyle="round", **kw)
        # the loop's widest point (it is 4 off the section plane: drawn as a dot)
        ax.add_patch(Circle((X_T + d[0] * A_C, d[1] * A_C), WR, fc=kw.get("color"), ec="k", lw=.4, alpha=kw.get("alpha", 1)))
    side(-0.0, color="#c9553b", lw=WD * 4.6)
    side(STOP, color="#c9553b", lw=WD * 4.6, alpha=.35)
    t = math.radians(STOP)
    ax.text(X_T + math.cos(t) * A_C + 1.2, math.sin(t) * A_C, f"open stop {STOP:.0f}°:\nthe loop's sides\nland on the face",
            fontsize=7, color="#c9553b", va="center")
    rs = math.sqrt(R * R - 25)
    tipx = X_T + L_TIP
    xc = R
    zc = math.sqrt((rs + WR) ** 2 - (xc - tipx) ** 2)
    ax.add_patch(Circle((xc, zc), rs, fc="#e6e6e6", ec="k", lw=1))
    ax.text(xc, zc, "ball", fontsize=8, ha="center", va="center")
    ax.set_xlim(-10, 22)
    ax.set_ylim(-10, 24)
    ax.set_aspect("equal")
    ax.set_title(f"Section at the neck: resting on the plug, tip {N['reach']:.1f} out from the face.\n"
                 f"A passing ball needs it at {N['need']:.0f}°; the stop is at {STOP:.0f}°", fontsize=9)
    ax.set_xlabel("x from M's side face (lane to the right)")
    ax.set_ylabel("z from the hinge")

    # ---- face view, folded to the stop (looking at the face from the lane)
    ax = axs[2]
    ax.add_patch(Rectangle((-10, -10), 20, 34, fc="#b8bcc2", ec="k", lw=.6))
    ax.add_patch(Rectangle((-OPEN / 2, -10), OPEN, 34, fc="white", ec="k", lw=.6))
    for sx in (-1, 1):
        ax.plot([sx * CAV_W / 2] * 2, [-10, 24], color="0.4", lw=.6, ls="--")
    ax.add_patch(Rectangle((-OPEN / 2 - .05, PLUG_TOP - 6), OPEN + .1, 6, fc="#d4a373", ec="k", lw=.6))
    zs = math.sin(math.radians(STOP))
    pts = [(b, a * zs) for a, b in omega_pts()]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color="#c9553b", lw=WD * 3.4, solid_capstyle="round")
    ax.plot([-FOOT, FOOT], [0, 0], color="#c9553b", lw=WD * 3.4, alpha=.45)
    ax.text(0, -1.6, "feet behind the lips", fontsize=6.5, ha="center", va="top")
    ax.text(0, A_C * zs, "loop on\nthe face", fontsize=6.5, ha="center", va="center")
    ax.set_xlim(-10, 10)
    ax.set_ylim(-10, 24)
    ax.set_aspect("equal")
    ax.set_title("The face, from the lane, folded to the stop:\nneck in the opening, loop resting on the lips", fontsize=9)
    ax.set_xlabel("y (across the slot)")
    fig.suptitle("Ω wire pawl in a 2020 side slot (typical 6 mm slot drawn). Same plan as the T-pawl sketch: "
                 "M's in M's slot (y 0), F's in F's (y 10)", fontsize=11)
    fig.tight_layout()
    out = HERE.parent / "views" / "wire_pawl_concept.png"
    fig.savefig(out, dpi=110)
    print(out)


if __name__ == "__main__":
    main()
