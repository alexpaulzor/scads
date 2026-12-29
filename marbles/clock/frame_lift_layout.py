"""2-arm lift under the folding frame, driven by a frame-fixed 68T at the pendulum pivot + a 15T on each arm
(one chain loop on F, chain_loop.py). Alex 2026-12-29. Side view (the swing plane), world frame, at three swings.
    python3 marbles/clock/frame_lift_layout.py [XP]"""
import math, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon
sys.path.insert(0, str(Path(__file__).parent))
import chain_loop as CL

XP = float(sys.argv[1]) if len(sys.argv) > 1 else 15.5      # flush 608 block
R, G, SW = 266.0, 68 / 15, 20.0
LEG, SPREAD = 1219.2, 900.0
APEX = math.sqrt(LEG ** 2 - (SPREAD / 2) ** 2)
PIV = APEX - 70.0                                             # pivot just under the 2040
phi = math.acos((XP + 19.5) / R); zs = R * math.sin(phi); pitch = 2 * zs - 12
DT = 185.0; DB = DT + pitch
PSI_TOP = 180 - math.degrees(phi) - math.degrees(33 / R); PSI_BOT = 180 + math.degrees(phi) + 0.13
MID = (PSI_TOP + PSI_BOT) / 2
IDL = (-60.0, -260.0)
R68, R15 = CL.pr(68), CL.pr(15)
SP = [("68T", (0, 0), R68, -1), ("B", (XP, -DB), R15, -1), ("I", IDL, R15, -1), ("T", (XP, -DT), R15, 1)]
spans, wraps, L = CL.loop(SP)
PICK = DB + zs; DROP = zs - 12 - DT


def W(p, th):
    t = math.radians(th); x, z = p
    return np.array([x * math.cos(t) - z * math.sin(t), PIV + x * math.sin(t) + z * math.cos(t)])


fig, axs = plt.subplots(1, 3, figsize=(18, 9.5), sharey=True)
for a, th in zip(axs, (-SW, 0.0, SW)):
    # frame (side view: the panel's legs at the bar ends are far off; show the bar, floor, pivot)
    a.add_patch(Rectangle((-610, APEX - 20), 1220, 20, fc="dimgray")); a.text(-600, APEX + 10, '2040 top bar (48")', fontsize=7)
    a.axhline(0, color="k", lw=1); a.text(-600, 10, f"floor (spread {SPREAD:.0f} -> bar top {APEX:.0f})", fontsize=7)
    # frame 68T (does not turn), chain loop (moves with F)
    a.add_patch(Circle((0, PIV), R68 + 3.6, fc="peru", alpha=.35, ec="saddlebrown"))
    for nm, c, r, d in SP[1:]:
        a.add_patch(Circle(W(c, th), r + 3.6, fc="peru" if nm != "I" else "khaki", ec="saddlebrown"))
    pts = []
    for i, (nm, c, r, d) in enumerate(SP):
        pin, pout = spans[i - 1][1], spans[i][0]
        a0 = math.atan2(pin[1] - c[1], pin[0] - c[0]); w = math.radians(wraps[nm]) * d
        pts += [np.array(c) + r * np.array([math.cos(a0 + w * k / 30), math.sin(a0 + w * k / 30)]) for k in range(31)]
    pts.append(pts[0]); P_ = np.array([W(p, th) for p in pts]); a.plot(P_[:, 0], P_[:, 1], color="k", lw=1.2)
    # F
    fb = [W(q, th) for q in ((-10, 0), (10, 0), (10, -1000), (-10, -1000))]
    a.add_patch(Polygon(fb, fc="lightsteelblue", ec="slategray"))
    # arms: top (y-) psi_t = MID - G*th ; bottom (y+) mirror
    for nm, dep, psi, col in (("top", DT, MID - G * th, "silver"), ("bottom", DB, MID + G * th, "darkgray")):
        pv = (XP, -dep); cup = (XP + R * math.cos(math.radians(psi)), -dep + R * math.sin(math.radians(psi)))
        back = (XP - 81 * math.cos(math.radians(psi)), -dep - 81 * math.sin(math.radians(psi)))
        p0, p1 = W(back, th), W((XP + 319 * math.cos(math.radians(psi)), -dep + 319 * math.sin(math.radians(psi))), th)
        a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=col, lw=5, solid_capstyle="butt")
        a.add_patch(Circle(W(cup, th), 9.5, color="steelblue"))
        cc = W(pv, th); a.add_patch(Circle(cc, R, fill=False, ls=":", ec=col, lw=.8))
    # shelf (on F, -x side) and hopper; catch zone (frame)
    sh = W((-19.5, -DB + zs - 12), th); a.add_patch(Rectangle((sh[0] - 15, sh[1] - 12), 30, 4, fc="olivedrab"))
    hp = W((-19.5, -PICK), th); a.add_patch(Rectangle((hp[0] - 35, hp[1] - 13), 70, 6, fc="gold"))
    a.add_patch(Rectangle((2, PIV + DROP - 20), 20, 40, fc="orange", alpha=.35))
    a.set_title(f"swing {th:+.0f} deg", fontsize=10)
    a.set_aspect("equal"); a.set_xlim(-620, 620); a.set_ylim(-40, APEX + 80)
_n = [
    f"arm pivots {XP:.1f} off F (flush 608 block)",
    f"R {R:.0f}, pitch {pitch:.1f}: top arm {DT:.0f} below the pivot, bottom {DB:.1f}",
    f"top drop {DROP:+.0f} (frame catch, orange) ... pickup -{PICK:.0f}: LIFT {2 * pitch:.0f}",
    f"needs pivot >= {PICK + 60:.0f} above the floor -> spread <= {2 * math.sqrt(LEG ** 2 - (PICK + 60 + 70) ** 2):.0f}",
    f"68T fixed to the frame at the pivot; 15T on each arm; G = 68/15 = {G:.2f}",
    f"chain loop {L:.0f} mm = {L / 12.7:.0f} pitches; wraps " + ", ".join(f"{k} {v:.0f}" for k, v in wraps.items()),
    f"idler I at {IDL} (slot it: chain tensioner)",
    "planes: top arm y-, bottom arm y+, chain + 68T + idler y ~+60 (beside the bar; overlaps in this view are in different planes)"]
fig.text(0.01, 0.01, "\n".join("   |   ".join(_n[i:i + 3]) for i in range(0, len(_n), 3)), fontsize=8, va="bottom")
fig.tight_layout(rect=(0, 0.06, 1, 1)); fig.savefig(Path(__file__).parent.parent / "views" / "frame_lift_layout.png", dpi=90)
print(f"XP {XP}: pitch {pitch:.1f} DT {DT} DB {DB:.1f} drop {DROP:+.1f} pickup -{PICK:.1f} lift {2 * pitch:.1f}; pivot height {PIV:.0f} (spread {SPREAD:.0f}); "
      f"needs >= {PICK + 60:.0f}; wraps {wraps}; loop {L:.0f} ({L / 12.7:.1f} p)")
