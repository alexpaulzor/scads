#!/usr/bin/env python3
"""Pawl lift (2026-12-17 concept): the geometry, worked out once, checked, drawn as a cycle, and handed to
pawl_lift.scad as an include.

Two lanes, the gaps between M (x -10..10) and the F beams (|x| 30..50), centred x = +-20. Every ball leans on M's
front plates (y = -10) and on M's side face; pawls come from M's plates (front) and from F's liners (back), each
reaching PAST the ball's centre line, so a ball needs no back wall to stay on a pawl. M's pawls sit at the lane's
outer side (|x| 26.5), F's at the inner side (|x| 13.5), so they never meet. Gravity pawls (ply3 on a 14ga pin):
a ball pushes a pawl up into its wall going by, a ball's weight presses it onto its stop.

    python3 marbles/clock/pawl_lift_geom.py   # prints the checks, writes pawl_lift_params.scad and
                                              # marbles/views/pawl_lift_cycle.png
"""
import math
from pathlib import Path

from shapely import affinity
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
T = 2.63
R = 19.05 / 2
P = 30.0
# beams (2020): M x -10..10, y -10..10; F |x| 30..50, y 0..20
M_FACE_Y = -10.0                    # M's front plates: face (on M), pin, back layers going -y
F_FACE_Y = 20.0 - 3 * T             # F's liners (between the F beams, behind M): face, pin, spacer, then F's backing
M_PIN_Y = M_FACE_Y - 1.5 * T        # pins sit mid pin-layer
F_PIN_Y = F_FACE_Y + 1.5 * T
LANE_X = 20.0
M_PAWL_DX = 6.5                     # M pawls at |x| 26.5 (outer), F pawls at |x| 13.5 (inner)
F_PAWL_DX = -6.5
BALL_Y = M_FACE_Y + R               # every ball leans on M's front plates
TIP_Y_M = 2.0                       # pawl tips reach past the ball centre line (y -0.475)
TIP_Y_F = 0.11
PIN_D = 2.05                        # 14ga galvanized
ARM = 16.5                          # pin -> tip centre
HUB_R, TIP_R = 3.0, 1.5
A_LIM = 88.0                        # the slots let a pawl open this far (CoM still on the lane side)
MARGIN = 3.0                        # wanted clearance at each hand-off
STROKE = 40.0                       # target; the window is printed


def pawl_local(a_deg):
    """pawl outline in (u, v): u from the pin toward the lane, v up; arm at a_deg above horizontal"""
    g = unary_union([Point(0, 0).buffer(HUB_R, 48), Point(ARM, 0).buffer(TIP_R, 32)]).convex_hull
    return affinity.rotate(g, a_deg, origin=(0, 0))


A0 = math.degrees(math.acos((TIP_Y_M - M_PIN_Y) / ARM))         # rest angle (same for F: same reach)
assert abs((F_PIN_Y - TIP_Y_F) - (TIP_Y_M - M_PIN_Y)) < 0.05
TIP_UP = ARM * math.sin(math.radians(A0))                         # tip above pin at rest


def slice_r(dx):
    """the ball's section in a pawl's plane: radius at the pawl face nearest the ball centre"""
    d = max(abs(dx) - T / 2, 0)
    return math.sqrt(R * R - d * d)


RM, RF = slice_r(M_PAWL_DX), slice_r(F_PAWL_DX)


def pawl_yz(side, z_tip, a):
    """pawl outline in the lane's (y, z) for side 'M' or 'F', tip-at-rest height z_tip, opened to angle a"""
    g = pawl_local(a)
    zp = z_tip - TIP_UP
    if side == "M":
        return affinity.translate(g, M_PIN_Y, zp)
    return affinity.translate(affinity.scale(g, -1, 1, origin=(0, 0)), F_PIN_Y, zp)


def disc(zc, r):
    return Point(BALL_Y, zc).buffer(r, 64)


def rest_on(side, z_tip):
    """ball centre height when resting on that pawl (pawl at rest)"""
    poly, r = pawl_yz(side, z_tip, A0), (RM if side == "M" else RF)
    lo, hi = z_tip - 30, z_tip + 30
    for _ in range(60):
        mid = (lo + hi) / 2
        if disc(mid, r).intersects(poly):
            lo = mid
        else:
            hi = mid
    return hi


ZC_M = rest_on("M", 0.0)          # ball centre above an M tip it rests on
ZC_F = rest_on("F", 0.0)


def gap(side, z_tip, zc):
    """clearance between a resting pawl and a ball (centre zc) in that pawl's plane"""
    return pawl_yz(side, z_tip, A0).distance(disc(zc, RM if side == "M" else RF))


def window(b):
    """for M tips at 30k + b + s: the stroke limits (low, high) that keep MARGIN at every hand-off"""
    lo_top = lo_bot = None
    # top: ball on M tip (z = b + S/2) clears F tip 30 at rest; and stays MARGIN under F tip 60
    for S10 in range(200, 800):
        S = S10 / 10
        zt = b + S / 2
        ok_up = gap("F", 30, zt + ZC_M) >= MARGIN and zt + ZC_M > 30
        ok_dn = gap("M", b - S / 2, ZC_F) >= MARGIN and b - S / 2 < ZC_F
        if ok_up and ok_dn and lo_top is None:
            lo_top = S
        no_double = gap("M", b - S / 2, ZC_F - 30) >= MARGIN and gap("F", 60, zt + ZC_M) >= MARGIN
        if lo_top is not None and not no_double:
            lo_bot = S - 0.1
            break
    return lo_top, lo_bot


def open_angle(side, z_tip, balls):
    """smallest angle >= A0 at which the pawl clears every ball (centres zc)"""
    r = RM if side == "M" else RF
    ds = [disc(z, r) for z in balls]
    a = A0
    while a <= 95:
        p = pawl_yz(side, z_tip, a)
        if not any(p.intersection(d).area > 1e-3 for d in ds):
            return a
        a += 0.5
    return a


def com_lever(a):
    c = pawl_local(a).centroid
    return c.x          # + : on the lane side of the pin -> gravity closes it


def slots():
    """each layer's slot (v range about the pin) so the pawl swings A0..A_LIM; the face layer's bottom is the stop"""
    sweep = unary_union([pawl_local(a) for a in [A0 + i * (A_LIM - A0) / 40 for i in range(41)]])
    out = {}
    for name, u0 in (("face", 1.5 * T - T / 2 - T / 2), ("pin", -T / 2), ("back", -1.5 * T - T / 2)):
        # bands in u: pin layer -T/2..T/2; face T/2..1.5T; back -1.5T..-T/2
        u0 = {"face": T / 2, "pin": -T / 2, "back": -1.5 * T}[name]
        band = Polygon([(u0, -40), (u0 + T, -40), (u0 + T, 40), (u0, 40)])
        s = sweep.intersection(band).bounds
        out[name] = (s[1], s[3])
    rest = pawl_local(A0).intersection(Polygon([(T / 2, -40), (1.5 * T, -40), (1.5 * T, 40), (T / 2, 40)])).bounds
    out["stop"] = rest[1]       # the face layer's slot bottom: the resting pawl lies on it
    return out


def main():
    print(f"pawl: arm {ARM}, rest {A0:.1f} deg (tip {TIP_UP:.2f} above pin); ball slice r M {RM:.2f} F {RF:.2f}")
    print(f"ball centre above a tip it rests on: M {ZC_M:.2f}, F {ZC_F:.2f}")
    # M tip offset b: symmetric hand-offs -> M top over F (k+1) equals F over M at bottom
    best = None
    for b10 in range(100, 220):
        b = b10 / 10
        lo, hi = window(b)
        if lo and hi and (best is None or (hi - lo) > best[2] - best[1]):
            best = (b, lo, hi)
    B, S_LO, S_HI = best
    print(f"M tips at 30k + {B:.1f} + s;  stroke window {S_LO:.1f} .. {S_HI:.1f} (margin {MARGIN} at every hand-off);"
          f" target {STROKE}")
    assert S_LO <= STROKE <= S_HI
    # how far pawls must open: ball passing an F pawl going up (M carries), an M pawl going down
    need_f = max(open_angle("F", 30, [z]) for z in [30 - 12 + i * 0.5 for i in range(60)])
    need_m = max(open_angle("M", 0, [z]) for z in [ZC_F - 30 + i * 0.5 for i in range(80)])
    print(f"pawls must open to: F {need_f:.1f} deg, M {need_m:.1f} deg (slots allow {A_LIM}); CoM lever there "
          f"F {com_lever(need_f):.2f} M {com_lever(need_m):.2f} mm (>0 closes by gravity)")
    assert need_f < A_LIM and need_m < A_LIM and com_lever(max(need_f, need_m)) > 0.3
    sl = slots()
    print("slots (v about the pin): " + ", ".join(f"{k} {v[0]:.2f}..{v[1]:.2f}" if k != "stop" else f"stop {v:.2f}"
                                               for k, v in sl.items()))
    # support angle (from vertical) of a ball on each pawl, in 3D
    for side, dx, ty in (("M", M_PAWL_DX, TIP_Y_M), ("F", F_PAWL_DX, TIP_Y_F)):
        h = math.hypot(dx, ty - BALL_Y)
        print(f"ball on {side} pawl: tip {h:.2f} off the centre line -> {math.degrees(math.asin(h / (R + TIP_R))):.0f} deg"
              f" from vertical (45 max)")
    # tilt the swing can apply before a ball rolls off its pawl's tip toward M's plate: it leans on M anyway
    (HERE / "pawl_lift_params.scad").write_text(
        "// written by pawl_lift_geom.py: do not edit\n"
        f"T = {T}; R = {R}; P = {P};\n"
        f"M_FACE_Y = {M_FACE_Y}; F_FACE_Y = {F_FACE_Y:.4f}; M_PIN_Y = {M_PIN_Y:.4f}; F_PIN_Y = {F_PIN_Y:.4f};\n"
        f"M_PAWL_DX = {M_PAWL_DX}; F_PAWL_DX = {F_PAWL_DX}; BALL_Y = {BALL_Y:.4f}; LANE_X = {LANE_X};\n"
        f"ARM = {ARM}; HUB_R = {HUB_R}; TIP_R = {TIP_R}; PIN_D = {PIN_D}; A0 = {A0:.3f}; TIP_UP = {TIP_UP:.4f};\n"
        f"A_LIM = {A_LIM}; ZC_M = {ZC_M:.4f}; ZC_F = {ZC_F:.4f}; M_B = {B:.2f}; STROKE = {STROKE};\n"
        f"S_LO = {S_LO}; S_HI = {S_HI};\n"
        f"SLOT_FACE = [{sl['face'][0]:.3f}, {sl['face'][1]:.3f}]; SLOT_PIN = [{sl['pin'][0]:.3f}, {sl['pin'][1]:.3f}];"
        f" SLOT_BACK = [{sl['back'][0]:.3f}, {sl['back'][1]:.3f}]; STOP_V = {sl['stop']:.3f};\n")
    draw_cycle(B)


def draw_cycle(B):
    """the lane section (x = lane centre) over one cycle: balls, pawls (M's and F's, projected), walls"""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    S = STROKE
    F_TIPS = [30, 60, 90]
    ENTRY_ZC = 6.0
    frames = [("M lowest", -S / 2, "up"), ("M rising", 0, "up"), ("M highest", S / 2, "up"),
              ("M falling", 0, "down"), ("M lowest again", -S / 2, "down")]
    fig, axs = plt.subplots(1, len(frames), figsize=(3.2 * len(frames), 8.6), sharey=True)
    for ax, (name, s, phase) in zip(axs, frames):
        m_tips = [k * P + B + s for k in range(4)]
        # balls: ball k starts the cycle on F tip k (k=0: the entry floor); on the way up it rides M tip k
        balls = []
        for k in range(4):
            on_f = ENTRY_ZC if k == 0 else F_TIPS[k - 1] + ZC_F
            on_m = m_tips[k] + ZC_M
            if phase == "up":
                zc = max(on_f, on_m)
            else:   # coming down after the top: each ball moved up one, now on F tip k+1 (ball 3 has left)
                if k == 3:
                    continue
                zc = max(F_TIPS[k] + ZC_F, m_tips[k + 1] + ZC_M if False else -99)
            balls.append(zc)
        if phase == "down":
            balls = [ENTRY_ZC] + balls      # a new ball waits on the entry floor
        # walls
        ax.add_patch(plt.Rectangle((M_FACE_Y - 3 * T, -40 + s), 3 * T, 175, fc="#f4a261", ec="k", lw=.6))
        ax.add_patch(plt.Rectangle((F_FACE_Y, 18), 3 * T, 100, fc="#8ecae6", ec="k", lw=.6))
        ax.add_patch(plt.Rectangle((20, 18), T, 100, fc="#219ebc", ec="k", lw=.6))
        ax.plot([-10, 10, 10, -10, -10], [-40 + s, -40 + s, 135 + s, 135 + s, -40 + s], color="#e76f51", lw=.8, ls="--")
        # entry floor and ramp, exit shelf + deflector (schematic)
        ax.plot([-9.5, 22.6, 40], [ENTRY_ZC - R, ENTRY_ZC - R + 23 * math.tan(math.radians(8)), 6], color="#6d597a", lw=2)
        ax.plot([9.6, 40], [118, 112], color="#6d597a", lw=2)
        ax.plot([-9.5, 8], [135, 152.5], color="#6d597a", lw=2)
        for zt in m_tips:
            a = open_angle("M", zt, balls)
            ax.add_patch(plt.Polygon(list(pawl_yz("M", zt, a).exterior.coords), fc="#e76f51", ec="k", lw=.5))
        for zt in F_TIPS:
            a = open_angle("F", zt, balls)
            ax.add_patch(plt.Polygon(list(pawl_yz("F", zt, a).exterior.coords), fc="#126782", ec="k", lw=.5))
        for i, zc in enumerate(balls):
            ax.add_patch(plt.Circle((BALL_Y, zc), R, fc="#d9d9d9", ec="k", lw=.8))
        ax.set_title(f"{name}\ns = {s:+.0f}", fontsize=10)
        ax.set_xlim(-22, 42)
        ax.set_ylim(-35, 160)
        ax.set_aspect("equal")
        ax.set_xlabel("y (front ← → back)", fontsize=8)
        ax.tick_params(labelsize=7)
    axs[0].set_ylabel("z (mm)")
    fig.suptitle(f"Pawl lift, one lane, section at the lane centre (pawls projected). Stroke {S:.0f}: "
                 "each ball climbs one position per cycle. Orange = M (moves), blue = F (fixed).", fontsize=11)
    fig.tight_layout()
    out = HERE.parent / "views" / "pawl_lift_cycle.png"
    fig.savefig(out, dpi=110)
    print(out)


if __name__ == "__main__":
    main()
