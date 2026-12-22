#!/usr/bin/env python3
"""Entry pickup v2 (Alex's): KNOCK-OFF NUB. Replaces pickup.py's bowl ladder, gate, receiver and cascade channel.

  fixed  HOPPER: two 2020s in the frame's plane, falling HOP_SLOPE to a gap at x = 0 (as before).
  fixed  CHUTE: a short ply chute from under the hopper's gap toward the rig (along +y), falling CHUTE_SLOPE, ending
         in the NUB: the last ball's seat, its side walls and end lip only LIP high: they hold a resting ball, and a
         knocked one hops them. The queue rests on the nub's ball. The nub sits at x = 0: the rig is vertical every time
         it passes, at its fastest, on every swing however small.
  rig    FINGER: the top jaw of a C-plate at x = 0 (in the y-z plane) sweeps over the nub's walls and hits the waiting
         ball at its equator; the nub passes through the C's mouth. Swinging +x it knocks the ball +x, swinging -x the
         next ball -x: 2 balls per period, one each way.
  rig    CUPS: one each side of the C-plate (its lower jaw is both cups' inner wall), passing UNDER the nub. The knocked
         ball drops into the cup ahead of the finger; the cup's floor is a valley (two planes) along x = +-LANE_X falling
         toward +y, out through a window in the PICKUP PLATE onto that lane's entry ramp. So +x knocks feed one lane and
         -x knocks the other: the splitter.
  rig    PICKUP PLATE (x-z) on standoffs from the F walls' M5s (x +-54, z 30 / 80): carries the C-plate and both cups.

Rig frame: x across the swing, y = lift y (frame side negative), z up from F's bottom. World = about the pivot.

    python3 marbles/clock/pickup2.py            # checks
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pickup as K  # noqa: E402  (hopper + frame helpers, lift entry geometry)

R, T = K.R, K.T
P = dict(K.P)
P.update(
    FRAME_GAP=120.2,          # F's frame-side face (its outer ply, lift y -5.26) -> the frame's front face (red team:
                              # this used to be measured from the lane face, y +2.63, while labelled as F's face)
    HOP_GAP=26.4,             # the hopper rails' inner ends apart = the chute's outside width (2R + 2 + 2T, +0.1):
                              # its walls' ears screw into the rails' end bores
    NUB_Y=-76.0,              # the nub ball's centre (lift y)
    LIP=0.0,                  # the nub's SIDE lips: none (knock_sim: 3 / 2 / 1 / 0.5 mm lips launch, misroute or lose
                              # balls at some swing; 0 never did). The end lip (toward the rig) stays 3 high.
    END_LIP=2 * K.T,          # the nub's end lip: TWO ply layers (the finger passes over it too)
    NUB_V=2.0,                # instead, the nub's floor is a shallow V across x (deg) that keeps the resting ball centred
    CHUTE_SLOPE=3.0,          # the chute falls toward the nub (deg). knock3d: at 5 deg the refilling ball arrived fast
                              # enough to hop a 3 mm lip; 3 deg + the 2-layer lip stops it; refill ~0.32 s
    CHUTE_WALL=14.0,          # the chute's side walls over its floor, between the hopper's front face and the nub
    CHUTE_WALL_GAP=2.0,       # ...and under the hopper's gap, where the hopper's last balls must lean on the gap ball
    CLR=3.0,                  # running clearance rig <-> fixed (vertical, at the crossing)
    CUP_WALL=22.0,            # the cups' walls over their floor (at the nub's y, valley line)
    NUB="2020",               # "2020": Alex's 2020 chute + ply end cap; "ply": the ply floor + V-notched lip
    SLOT_W=6.2,               # 2020's top slot opening (the ball rides its lips)
    CAP_H=11.0,               # the end cap over the 2020's top face: 2 over the ball's centre (9.01) so the ball meets a flat
                              # face (at 6 the queue pushed it 0.5-0.7 up onto the cap's edge, off its home: the crossbar
                              # then hit the next ball on the return pass, knock3d cycle 277 e 0.7); the T stem clears its top
    CHUTE_LEN=100.0,          # the 2020 chute (stock length), its front end at the nub
    CUP_FAR_M=30.0,           # the cups' far wall this far behind the nub ball (toward the frame). knock3d, 2020 nub:
                              # 12 lost 5/10 (the ball bounced over it), 30 + cups e <= 0.5: 10/10
    CUP_LINING="rubber",      # rubber/felt on the catch floors (e <= 0.3): REQUIRED at the max swing. knock3d full cycles
                              # (cut parts, cap 11): e 0.3 all 5 swings both balls; e 0.7 lost ball 1 at 610 (bounced up
                              # through the open top while the rig decelerates at 35 deg: outward pull 0.58 g)
    CUP_LEN=65.0,             # the catch reaches x = +-this (the lid keeps the knocked ball within x 25..55)
    NO_PLATE=True,            # no pickup plate: the catch floors run onto the lane ramps
    FUNNEL=True,              # each lane's catch: an outer wall angled from x CUP_LEN (far) to the ramp's outer edge, an
                              # inner wall on the ramp's inner edge (knock3d: without them the ball left at x 41-45 at
                              # 277/305, off the 26 ramp top). The sim then collides with the cut parts themselves.
    OUT_LIP_ANG=30.0,         # ...sloped DOWN toward the lane this much (an eave): flat, a ball landing on it from above
                              # rolled out over the wall (knock3d cycle, 610, crossbar +1.5)
    OUT_LIP_W=8.0,            # return lip along each outer wall's top, reaching this far inward (in a T rebate, so no
                              # higher than the walls): knock3d parts-sim, catch e 0.7 at 500 went over the outer wall
                              # without it (bounced to z 87), delivered with it
    EXIT_GAP=0.3,             # the catch floor's tip stops this short of the ramp's top end (same rig: no motion)
    HANGER_X=54.0,            # the hangers' M5s (F's frame-side M5s, x +-this, z HANGER_Z): standoffs to F
    HANGER_Z=(30.0, 80.0),
    E_WIRE=0.2,               # restitution of the sleeved (heat-shrink) T wire on the ball (knock3d)
    FINGER="T",               # Alex's horizontal 14ga wire T (crossbar between the nub ball and the next, stem along
                              # y); "ply": the C-plate's rubber-faced finger
    T_H=8.0,                  # the crossbar over the nub ball's centre. Red team: at 6, with the queue on its 3 deg slope
                              # against the cut cap (square to the beam), the drawn bar overlapped the next ball. At 8
                              # (bare wire) the bar's y window is 4.3 wide; derived() centres it (d["yb"]); 2.5 under
                              # the next ball's top, so it still holds the queue
    SLEEVE_R=1.3,             # the sleeved wire's radius (heat-shrink over 14ga): tooth + stem front only; crossbar BARE
    E_BARE=0.6,               # restitution of bare wire (crossbar, lid) on the ball
    T_HALF=15.0,              # the crossbar's half length
    HOOD=True,                # the LID: wires 1-2.5 over the waiting ball's top each side (a sloped hood pressed the
                              # waiting ball before the tooth came; flat, it only stops the pop): knock3d, with the T +
                              # sleeved tooth + compact catch, no plate: 10/10 onto the right ramp, 277..610, catch e
                              # 0.5 and 0.7
    HOOD_Y=(-79.0, -72.0),    # their y (within the nub ball's span, clear of the next ball's top)
    HOOD_Z1=R + 1.5 + 1.025,  # flat-ish: from 1 over the ball's top (by the tooth) to 1.5 over it (wire centre) at...
    HOOD_X1=45.0,             # ...at x = +-this
    DOOR_A=13.0,              # Alex's wood doors (FINGER "DOORS"): plate centres at x = -+ this (inner faces 2.2 off the
                              # waiting ball), hinged DOOR_AX over its centre, reaching DOOR_BELOW under it, DOOR_W wide
    DOOR_AX=20.0,
    DOOR_BELOW=3.0,           # bottom edge 6 over the 2020's top face
    DOOR_W=14.0,              # y: within the waiting ball's span, 1+ clear of the cap and of the next ball
    POCKET_A=16.0,            # Alex's ring snag: the two rings at x = -+ this (rig), folding inward only
    RING_AX=20.0,             # their hinge (top point) over the nub ball's centre: the hoop's bottom wire is level
                              # with the ball's centre (the cap's top is 3 under it)
    T_TOOTH=2.0,              # a tooth down from the stem to this under the nub ball's centre: pushes at the equator
                              # (knock3d: the bare stem at +6 squeezed the ball against the slot lip: pop 13-24 mm,
                              # landing 90-230 mm out, even sleeved)
    FINGER_PAD=True,          # felt / rubber on the finger's faces (knock_sim: an unpadded ply finger lost balls at the
                              # max swing; padded (e 0.3) + 110 cups landed every run, cups e 0.6 and 0.8)
    CUP_SLOPE_Y=10.0,         # cup floors fall toward the plate (deg)
    CUP_SLOPE_X=6.0,          # ...and toward the valley line at x = +-LANE_X (deg)
    LANE_X=27.0,
    WIN_W=2 * R + 5.0,        # = the entry ramp's inner width between its guards (lift_ends_parts GUARD_DX: 24.05;
                              # red team: it was 26, leaving a 1 mm end-grain step each side)               # the plate's window = the entry ramp's top (26 wide)
    FINGER_BELOW=1.0,         # the finger: from this under the nub ball's centre (clear of the 2-layer lip)...
    FINGER_ABOVE=9.0,         # ...to this over it (its face still spans the ball's equator)
    FINGER_TIP=4.0,           # its tip stops this short of the nub ball's centre (in -y): clear of the next ball
    PLATE_Z0=24.0,            # the pickup plate's bottom edge (rig z)
)


def derived(p=P):
    d = {}
    zr, yr = K.ramp_top(p)                                    # entry ramps' top floor (rig z) and its y
    d["ramp_z"], d["ramp_y"] = zr, yr
    d["plate_y1"] = yr - 1.5                                  # pickup plate's rear face (toward the column)
    d["plate_y0"] = d["plate_y1"] - T
    if p.get("FUNNEL"):                                       # no plate: the catch floor's tip butts the ramp's top end
        d["y_exit"], d["z_exit"] = yr - p["EXIT_GAP"], zr + 1.5
    else:
        d["y_exit"], d["z_exit"] = yr + 1.3, zr + 1.5         # cup floor's tip over the ramp's top end
    ty, tx = math.tan(math.radians(p["CUP_SLOPE_Y"])), math.tan(math.radians(p["CUP_SLOPE_X"]))
    d["floor"] = lambda x, y: d["z_exit"] + (d["y_exit"] - y) * ty + abs(abs(x) - p["LANE_X"]) * tx
    d["cup_far"] = p["NUB_Y"] - p["CUP_FAR_M"]                # cups' far wall (inner face)
    d["wall_top"] = d["floor"](p["LANE_X"], p["NUB_Y"]) + p["CUP_WALL"]
    # ONE flat ply floor, chute and nub alike, falling CHUTE_SLOPE toward the rig (+y) all the way to its front edge
    # (the end lip's back): its lowest point there clears the cups' walls by CLR
    d["nub_end"] = p["NUB_Y"] + R + 0.5                       # the end stop's inner face (the notch's deepest point)
    sl = math.tan(math.radians(p["CHUTE_SLOPE"]))
    if p["NUB"] == "2020":
        # Alex's: the chute IS a 2020 (its top slot carries the queue), the nub its front end, a ply cap screwed to its
        # end bore stops the ball. The ball rides the slot's lips (6.2 apart): its centre sits 9.01 over the top face,
        # i.e. 0.52 under where a flat floor would put it. Its bottom face (20 under the top) clears the cups by CLR.
        d["sink"] = R - math.sqrt(R * R - (p["SLOT_W"] / 2) ** 2)
        d["floor_front"] = d["nub_end"]                       # the 2020's front end face (the cap is in front of it)
        d["under_depth"] = 20.0                               # the fixed underside: 20 under the top face
        top_front = d["wall_top"] + p["CLR"] + 20.0
        d["nub_floor"] = top_front + (d["floor_front"] - p["NUB_Y"]) * sl - d["sink"]   # 'floor' the ball's bottom sees
    else:
        d["sink"] = 0.0
        d["floor_front"] = d["nub_end"] + T                   # the floor's front edge (under the lip piece)
        d["under_depth"] = T
        d["nub_floor"] = d["wall_top"] + p["CLR"] + T + (d["floor_front"] - p["NUB_Y"]) * sl   # floor top at the ball
    d["c"] = d["nub_floor"] + R                               # the nub ball's centre
    d["top_face"] = lambda y: d["chute_floor"](y) + d["sink"]  # the 2020's top face (= the ply floor's top)
    d["web_y0"] = d["nub_end"] + T + 2.0                      # the C-plate's web: clear of the lip
    d["fin_z0"], d["fin_z1"] = d["c"] - p["FINGER_BELOW"], d["c"] + p["FINGER_ABOVE"]
    d["fin_tip"] = p["NUB_Y"] - p["FINGER_TIP"]
    d["chute_in"] = R + 1.0                                   # chute / nub inner half width
    d["chute_floor"] = lambda y: d["nub_floor"] + (p["NUB_Y"] - y) * sl   # floor top (rig z), any y
    if p["NUB"] == "2020":
        # the queue as it really lies: on the slot lips, against the cap's face (square to the sloped beam), each ball
        # 2R further up the slope. (y, z) rig
        sl_ = math.radians(p["CHUTE_SLOPE"])
        up_, back_ = np.array([math.sin(sl_), math.cos(sl_)]), np.array([-math.cos(sl_), math.sin(sl_)])
        hc = math.sqrt(R * R - (p["SLOT_W"] / 2) ** 2)
        tf0 = d["chute_floor"](d["floor_front"]) + d["sink"]
        d["q"] = [np.array([d["floor_front"], tf0]) + up_ * hc + back_ * R + back_ * 2 * R * k for k in range(4)]
        zb_ = d["q"][0][1] + p["T_H"]
        rw_ = p["GATE_WIRE"] / 2
        ys_ = np.arange(d["q"][1][0], d["q"][0][0], 0.01)
        ok_ = [y for y in ys_ if all(math.hypot(y - q_[0], zb_ - q_[1]) >= R + rw_ for q_ in d["q"][:2])]
        d["yb_win"] = (min(ok_), max(ok_)) if ok_ else (float("nan"), float("nan"))
        d["yb"] = sum(d["yb_win"]) / 2                       # the crossbar's centre: mid-window
        d["zb"] = zb_
    # hopper (frame plane) at the chute's back end
    d["frame_y"] = -5.26 - p["FRAME_GAP"]
    d["hop_y"] = d["frame_y"] - 10.0
    d["chute_y0"] = d["frame_y"] - 20.0                       # the chute runs back to the hopper's back face
    d["hop_top0"] = d["chute_floor"](d["hop_y"]) + R + p["HOP_STEP"] - 9.0 - p["PEND_L"]   # world z
    d["hop_len"] = (p["FRAME_W"] - 40.0 - p["HOP_GAP"]) / 2
    d["hop_top"] = lambda x: d["hop_top0"] + max(0.0, abs(x) - p["HOP_GAP"] / 2) * math.tan(math.radians(p["HOP_SLOPE"]))
    d["xq"] = 0.0
    d["pivot_above_frame"] = 20.0 + p["FRAME_H"] + 20.0 + p["PIVOT_UP"]
    d["w"] = 2 * math.pi / p["PERIOD"]
    return d


def to_world(x, z, th, p=P):
    return K.to_world(x, z, th, p)


def checks(p=P, d=None):
    d = d or derived(p)
    out = {}
    th_max = math.asin(p["SWING_MAX"] / p["PEND_L"])
    half = d["chute_in"] + T                                  # the nub / chute's outer half width
    # 1. cups' wall tops (and the C-plate's lower jaw, same top) under the nub / chute, every angle
    worst = 1e9
    for th in np.linspace(-th_max, th_max, 2001):
        for x in np.linspace(-p["CUP_LEN"] - T, p["CUP_LEN"] + T, 89):
            xw, zw = to_world(x, d["wall_top"], th, p)
            if abs(xw) <= half:
                for y in (d["cup_far"] - T, p["NUB_Y"], d["nub_end"], d["floor_front"]):
                    fz = d["top_face"](y) - d["under_depth"] - p["PEND_L"]      # fixed underside (world)
                    worst = min(worst, fz - zw)
    out["cups under the nub/chute"] = worst
    # 2. the escapement (FINGER "T"): the crossbar between the waiting ball and the next, as the queue really lies (on
    # the slot lips, against the cut cap square to the sloped beam): its y window for bare wire, and the margin each
    # way from where it is placed; and the bar under the next ball's top (it must hold the queue)
    if p.get("FINGER") == "T" and "yb_win" in d:
        out["crossbar y window (bare wire), rig y"] = tuple(round(float(v), 2) for v in d["yb_win"])
        out["crossbar placement tolerance each way (mm)"] = (d["yb"] - d["yb_win"][0], d["yb_win"][1] - d["yb"])
        out["crossbar under the next ball's top (mm)"] = d["q"][1][1] + R - (d["zb"] + p["GATE_WIRE"] / 2)
        out["stem (sleeved) over the cap's top (mm)"] = (d["zb"] - p.get("SLEEVE_R", 1.025)) - (
            d["chute_floor"](d["floor_front"]) + d["sink"] + p["CAP_H"])
    else:
        worst = 1e9
        for th in np.linspace(-th_max, th_max, 2001):
            for x in (-T / 2, T / 2):
                xw, zw = to_world(x, d["fin_z0"], th, p)
                if abs(xw) <= half:
                    top = (p["CAP_H"] + d["sink"]) if p["NUB"] == "2020" else \
                        max(p["LIP"], p["END_LIP"], (d["chute_in"] + T) * math.tan(math.radians(p["NUB_V"])))
                    worst = min(worst, zw - (d["nub_floor"] + top - p["PEND_L"]))
        out["finger over the nub's walls"] = worst
    # 3. the hopper's last ball must reach the gap ball over the chute's walls under the gap (red team blocker)
    zg = d["chute_floor"](d["hop_y"]) + R                     # gap ball centre (rig z), at the hopper's centre line
    zh = zg + p["HOP_STEP"]                                   # hopper balls' centres
    xb = math.sqrt(max(0.0, (2 * R) ** 2 - p["HOP_STEP"] ** 2))   # where the hopper ball touches the gap ball
    wall_top = d["chute_floor"](d["hop_y"]) + p["CHUTE_WALL_GAP"]
    ci = d["chute_in"]
    lowest = min(zh - math.sqrt(max(0.0, R * R - (x - xb) ** 2)) for x in np.linspace(ci, ci + T, 7) if abs(x - xb) < R)
    out["hopper ball over the chute wall under the gap (z gap)"] = lowest - wall_top
    out["hopper ball's centre over its rail (x) when leaning"] = xb - p["HOP_GAP"] / 2
    # 4. knock speeds (finger at the crossing) and where the knocked ball drops into the cup
    rows = []
    for name in ("SWING_MIN", "SWING_NOM", "SWING_MAX"):
        th_a = math.asin(p[name] / p["PEND_L"])
        v = d["w"] * (p["PEND_L"] - d["c"]) * th_a
        rows.append((name, p[name], round(v / 1000, 3)))
    out["finger speed at the nub (m/s)"] = rows
    drop = d["c"] - (d["wall_top"] + R)                       # the ball's centre must fall this much to be inside
    t = math.sqrt(2 * drop / 9810.0)
    out["drop to below the cup's wall top (mm, s) [ignores the hop: see knock_sim.py]"] = (drop, t)
    land = []
    for u in (0.1, 0.2, 0.3, 0.5, 0.8, 1.0, 1.2):             # ball's speed relative to the finger after the hit (m/s)
        x = T / 2 + R + u * 1000 * t
        land.append((u, x, x + R <= p["CUP_LEN"]))
    out["knocked ball inside the cup at"] = land
    rc = math.sqrt(R * R - (p["SLOT_W"] / 2) ** 2)            # rolling on the slot's two lips: radius to the contact line
    a = 9810 * math.sin(math.radians(p["CHUTE_SLOPE"])) / (1 + 0.4 * (R / rc) ** 2)
    out["refill time (s)"] = math.sqrt(2 * 2 * R / a)
    out["half period (s)"] = p["PERIOD"] / 2
    return out, d


if __name__ == "__main__":
    out, d = checks()
    print(f"nub ball centre rig z {d['c']:.1f} (world {d['c'] - P['PEND_L']:.1f}), y {P['NUB_Y']}; cup wall tops z "
          f"{d['wall_top']:.1f}; plate y {d['plate_y0']:.2f}..{d['plate_y1']:.2f}; hopper top over the frame's bottom "
          f"{d['pivot_above_frame'] + d['hop_top0']:.0f}")
    for k, v in out.items():
        print(f"  {k}: {v}")
