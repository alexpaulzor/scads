#!/usr/bin/env python3
"""Chain + sprocket drive for the lever lift (Alex 2026-12-26 /makeit). Pure geometry/kinematics, F's frame.
- The #40 chain is held by the FRAME along a line at radius RHO_L from the pendulum pivot.
- Seen from F, that line slides past at RHO_L * theta_dot, so a sprocket of pitch radius r_s anywhere on F turns at
    GAIN = RHO_L / r_s  (deg of sprocket per deg of swing).
  The sprocket's own height on F doesn't matter. Only the chain line's height and the tooth count do.
- U wrap: two 15T idlers on F, tops at the line, sit on either side of the 26T; the chain dips under the 26T between
  them (180 deg of wrap on the 26T, 90 on each idler).
- The 26T is bolted rigidly to the top arm (no end stops).
REV 2 (red team M5): the chain is TAUT, so the spans are straight, not on the arc.
  - Left end bolted rigidly to the frame; the right end on a spring preloaded above the drive's tension difference
    (~25 N); it only takes up length (<= 7 mm).
  - The idlers sit on the circle RHO_L + r_i, +-20 deg either side of the 26T's radial line.
  - chain_kin.py gives the real turn vs swing: RHO_L 250 -> +91.4 / -85.4 deg at -+20 (176.8 total; gain ~4.3, slightly
    non-linear).
  - Sim with that table + pendulum-frame accelerations (red team 2 fixed the swing sign; chain_grid_signfix.txt):
    - rho 238-254 grid: rho 246 is clean for swings of 18..23 deg (17 and 24 lost);
    - F0 8 N also 18..23 (chain_f0_signfix.txt), F0 2 N only 20: the magnets need >= ~4 N.
    python3 marbles/clock/chain_drive_layout.py"""
import math
import sprocket_parts as S
import sprocket_parts as SP

SW_NOM = 20.0
WIN = (19.5, 23.0); G_SIM = 4.15                     # sim window at gain 4.15
GAIN = G_SIM * (sum(WIN) / 2) / SW_NOM
RS, RI = S.pr(S.N_BIG), S.pr(S.N_ID)
RHO_L = 246.0                                         # tuned: sim window 18..23 deg at F0 4-8 (chain_grid_signfix.txt)
LEG = 30.0                                           # idler centres above the 26T's centre... (see below)
XP = 30.0
DA = 20.0                                            # idler centres +- this many deg from the 26T's radial line, on r RHO_L + r_i
H_ARM = RHO_L + RI + LEG                             # 26T (= top arm pivot) depth below the pendulum pivot
_as = math.atan2(XP, H_ARM)
IDL = [((RHO_L + RI) * math.sin(_as + sg * math.radians(DA)), -(RHO_L + RI) * math.cos(_as + sg * math.radians(DA))) for sg in (-1, 1)]
R_CUP = math.hypot(269.0, 11.0)                      # arm pivot -> cup with the KP08 shimmed to 29 (sprocket_parts)
ZS = math.sqrt(R_CUP ** 2 - 49.5 ** 2)
PITCH = 2 * ZS - 12


def main():
    import chain_kin as CK
    S, cs, anchors = CK.layout(RHO_L, H_ARM, DA, 60.0)
    print(f"26T pitch r {RS:.2f}, 15T pitch r {RI:.2f}; chain line (frame) r {RHO_L:.1f} from the pendulum pivot")
    print(f"26T (= top arm pivot) at x {XP}, {H_ARM:.1f} below; idlers at " + ", ".join(f"({c[0]:.1f}, {c[1]:.1f})" for c in cs) + f" (r {RHO_L + RI:.1f}, +-{DA} deg)")
    need = SP.od_r(SP.N_BIG) + SP.od_r(SP.N_ID) + 2
    dmin = min(math.hypot(c[0] - S[0], c[1] - S[1]) for c in cs)
    print(f"26T-idler centre distance {dmin:.1f}; tooth tips need {need:.1f}: {'OK' if dmin >= need else 'CLASH'}")
    print("anchors (frame): " + ", ".join(f"({a[0]:.1f}, {a[1]:.1f})" for a in anchors) + "  left = rigid bolt, right = preloaded spring (>= 25 N)")
    for th in (-23, -20, -18, 0, 18, 20, 22):
        (_, ph, dl, w), = CK.turn([th], RHO_L, H_ARM, DA, 60.0)
        print(f"  swing {th:+4d}: arm turn {ph:+6.1f}  spring {dl:+5.1f}  wraps {w[0]:.0f}/{w[1]:.0f}/{w[2]:.0f}")
    lift = (H_ARM + PITCH + ZS) - (H_ARM - ZS)
    print(f"top arm: strip {ZS - H_ARM:+.1f} vs the pivot (catch ~12 lower); lower arm pivot {H_ARM + PITCH:.1f} below; hopper {H_ARM + PITCH + ZS:.1f} below")
    print(f"lift hopper -> top drop {lift:.0f} (2 arms, pitch {PITCH:.1f})")
    draw(lift, S, cs, anchors)


def draw(lift, S, cs, anchors):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import chain_kin as CK
    fig, ax = plt.subplots(figsize=(9, 8))
    ax.add_patch(plt.Rectangle((-10, -H_ARM - 120), 20, H_ARM + 200, fc="0.8", ec="k")); ax.text(-8, 60, "F", fontsize=9)
    ax.plot(0, 0, "ko"); ax.text(4, 6, "pendulum pivot", fontsize=7)
    a = [math.radians(t) for t in range(-70, 71)]
    ax.plot([RHO_L * math.sin(t) for t in a], [-RHO_L * math.cos(t) for t in a], color="0.6", ls=":")
    ax.add_patch(plt.Circle(S, RS, fill=False, ec="#8b5a2b", lw=2)); ax.text(S[0] - 22, S[1] - 6, "26T\n(top arm\npivot)", fontsize=7)
    for c in cs:
        ax.add_patch(plt.Circle(c, RI, fill=False, ec="#b07040", lw=2))
    # actual taut path at rest
    AL, AR = anchors
    t1 = CK.tangent_pt_circle(AL, cs[0], RI, True)
    p1a, ps_in = CK.tangent_circles(cs[0], RI, True, S, RS, False)
    ps_out, p2a = CK.tangent_circles(S, RS, False, cs[1], RI, True)
    t2 = CK.tangent_pt_circle(AR, cs[1], RI, False)
    for q0, q1 in ((AL, t1), (p1a, ps_in), (ps_out, p2a), (t2, AR)):
        ax.plot([q0[0], q1[0]], [q0[1], q1[1]], "k-", lw=1.5)
    for C, r, qa, qb, cw in ((cs[0], RI, t1, p1a, True), (S, RS, ps_in, ps_out, False), (cs[1], RI, p2a, t2, True)):
        a0, a1 = CK.ang_on(C, qa), CK.ang_on(C, qb)
        dd = ((a0 - a1) if cw else (a1 - a0)) % (2 * math.pi)
        ts = [a0 - (dd * i / 40 if cw else -dd * i / 40) for i in range(41)]
        ax.plot([C[0] + r * math.cos(t) for t in ts], [C[1] + r * math.sin(t) for t in ts], "k-", lw=1.5)
    ax.plot(*AL, "ks", ms=8); ax.text(AL[0] - 50, AL[1] + 10, "chain end:\nrigid bolt", fontsize=7)
    ax.plot(*AR, "rs", ms=8); ax.text(AR[0] - 20, AR[1] + 10, "chain end:\nspring >= 25 N", fontsize=7, color="r")
    ax.set_title(f"Chain drive, U wrap, taut (F's frame, pendulum at rest; chain line r {RHO_L:.0f} dotted).\n"
                 f"26T + 2 x 15T idlers ride on F; the chain ends are on the frame. Arm turn ~177 deg over +-20; lift {lift:.0f} (2 arms).", fontsize=8)
    ax.set_aspect("equal"); ax.set_xlim(-260, 280); ax.set_ylim(-H_ARM - 110, 80); ax.grid(alpha=.3)
    fig.tight_layout(); fig.savefig("../views/chain_drive_layout.png", dpi=90)


if __name__ == "__main__":
    import sprocket_parts as SP
    main()
