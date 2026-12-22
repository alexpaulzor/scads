#!/usr/bin/env python3
"""Entry pickup: balls waiting on a FIXED track get onto the swinging rig (concept B3, Alex's gate ring + a receiver).

Rig frame (mm): x across the swing (0 = the rig's centre line), y = lift y (plywood side negative), z up from F's bottom
end; the pivot is PEND_L above F's bottom. World = rig turned by theta about the pivot (axis along y).

  fixed  LADDER: two rail plates (x-z profiles, RAIL_GAP apart) + cross pieces at their bottoms, held only from the
         plywood side by a BACK plate. The ball rolls on the rails' top edges. Profile along x (world): a DIP where
         QUEUE balls wait, then the PUSH run (concentric with the gate's arc), then a RISE that lifts the balls
         over the END, inside the smallest working swing.
  fixed  FEED: the return track runs beside the ladder (plywood side) and tips its front ball into the dip from the side,
         so only the dip's balls are on the gate's line (metering: QUEUE per push).
  rig    C-FRAME at the rig's centre line, plywood side: a SPINE (x-z plate) on standoffs from both F walls' M5s, the
         RECEIVER tray running under the ladder, the cascade CHANNEL on the spine's lane side.
  rig    GATE: one bent 14ga wire hung from the spine only: an axle along y through the spine + a bearing doubler, a leg
         down beside the track (rig side), a bar across the track under the balls' centres. Nothing on the far side,
         where the side feed's ball waits. Outside the doubler the wire turns down into a crank whose tip runs in an arc
         slot: its start is the stop, so swinging +x the bar pushes the dip's balls along and off the end; swinging -x
         it folds up (free, 0..GATE_FOLD) over the next balls. (A ring can't hinge here: its hinge line would lie in its
         own plane, so the plate it hangs through would be cut into an island by its sweep.)
  rig    RECEIVER: catches the balls pushed off the end (it moves with the gate: ~no relative speed), slopes across the
         swing to the rig side, into a ridge SPLITTER that drops each ball toward one lane's entry ramp.

    python3 marbles/clock/pickup.py            # checks + views/pickup_*.png + pickup.scad
    python3 marbles/clock/pickup.py --anim     # + views/pickup.gif
    python3 marbles/clock/pickup.py --gcode    # + G-code
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import lift_ends_parts as LP  # noqa: E402
import wall_test as W  # noqa: E402

R = W.R
T = W.T
P = dict(                     # every number here is a parameter; the defaults are what the drawings show
    PEND_L=1050.0,            # pivot to F's bottom end
    PERIOD=2.05,
    SWING_MIN=277.0, SWING_NOM=305.0, SWING_MAX=450.0,   # at F's bottom end, each side. Link offset E 200 (lift_ends):
                                                          # stroke 105 / 116 / 172. The lift works 100..180 (MuJoCo on
                                                          # the as-built walls, correct tilt); past ~470 it throws balls
                                                          # back at the top. pickup2 was checked to 610 (a superset)
    # FRAME (nothing mounts to the wall): 2020 verticals FRAME_H long at the sides, a 2020 across under their bottoms,
    # a 2040 laid flat on their tops (overhanging 20 toward the rig); SK8s on it carry the pivot shaft (along y).
    FEED_K=1,                 # balls on the side feed in front of the hopper gap's ball. This SETS the frame gap: the
                              # hopper's centre line must be exactly a ball pitch (or K) behind the feed's front ball so
                              # the hopper's lines lean on the gap ball along x (else they keep dropping into the gap)
    BP_OFF=7.0,               # the ladder's back plate this far behind the far rail (the receiver passes under it)
    FRAME_W=1219.2, FRAME_H=1219.2,
    PIVOT_UP=20.0,            # the pivot shaft's axis over the 2040's top face (SK8)
    QUEUE=2,                  # balls per push (two lanes: 1 each): the side feed sits (QUEUE-1)*R off the bowl's bottom
    # HOPPER: two 2020 rails in the frame's plane between the verticals, each falling HOP_SLOPE toward the middle, ply
    # keepers on both side faces. A ball dropped anywhere along the frame's width rolls (on the top slot's lips) to the
    # middle gap, drops onto the side feed's rails there and rolls forward onto the ladder's bowl.
    HOP_SLOPE=1.0,            # deg (17 mm per m; rolling on the anodised slot lips needs far less)
    HOP_GAP=23.0,             # between the two rails' inner ends: one ball drops through onto the feed rails
    HOP_STEP=3.0,             # the hopper's last ball sits this much over the gap ball (it leans on it, then follows)
    KEEP_H=16.0,              # keepers over the 2020's top face (the ball's centre is 9.0 over it)
    FEED_SLOPE=10.0,          # the side feed's rails fall this much toward the ladder (deg)
    END_FRAC=0.85,            # the ladder's end at this fraction of the smallest working swing (at its radius)
    # LADDER: an arc concentric with the pivot = a BOWL whose bottom is x = 0: the waiting balls sit at the bottom with no
    # stop (and no stop could survive the gate's push stroke); a ball the gate leaves part way rolls back and settles
    # there. It reaches as far back (-x) as the end is high, so nothing can roll off the back.
    BACK_FRAC=1.0,            # the ladder's back end at this fraction of its front end's x (mirror)
    RISE=0.0, RISE_LEN=40.0,  # a rise over the gate's arc in the last RISE_LEN. 0: the arc is concentric with the pivot,
                              # a bowl, so a ball left part way rolls back to the dip anyway; and any rise brings the
                              # rails up into the gate's bar (checked: 'bar over the rails')
    DIP=0.0,                  # a dip in the bowl's bottom (0: the bowl's own curvature holds the queue)
    # LADDER (wire, Alex's ring-rail kit): two 14ga rails RAIL_GAP apart, each the same side-view polyline of LAD_SEGS
    # straight segments per side with BEND_R bends at the vertices (one vertex at x = 0: the bowl's bottom is a V so
    # the queue always settles there). The vertices sit low enough that every straight touches the ideal arc at its
    # middle: the rails are never ABOVE the arc (the gate's bar runs on it). CRADLES: lift rings (RING_D) clipped to
    # CRADLE_DEG of arc about their bottom, hanging across the track, the rails soldered inside them; one at every
    # vertex and one under the feed. ARMS (Alex's last mile): a wire soldered to the far side of some cradles, back to the
    # hopper's front slot (a loop under a keeper screw).
    RAIL_GAP=14.0,            # rail wires' centre lines apart (ball centre 7.91 over them)
    LAD_SEGS=3,               # straight segments each side of the bottom
    BEND_R=60.0,              # bending jig at the vertices (15 / 30 / 45 / 60 available)
    RING_D=20.0,              # the lift's rings (wire centreline)
    CRADLE_DEG=150.0,         # arc kept, centred on the ring's bottom (a half ring's tips would touch the gate's bar)
    ARM_VERTS=(-2, 1, 3),     # cradles (vertex index, 0 = bottom) that get an arm to the hopper
    TRACK_Y=-96.0,            # ball centre line y (lift y)
    PICK_ABOVE=6.0,           # the receiver's exit floor this far over the channel's floor at its high end
    RECV_SLOPE=12.0,          # the receiver tray's slope toward the rig (deg)
    RECV_AHEAD=82.0,          # receiver reaches this far ahead (+x) of the gate
    RECV_BEHIND=-12.0,        # negative: the receiver starts 12 AHEAD of the gate (clear of the arm's tower)
    # GATE: one bent 14ga wire hung from the spine only (nothing on the far side, where the side feed's ball waits):
    # axle stub along y through the spine + a bearing doubler; a leg down at the near side; a bar across the track
    # (pushes the balls); outside the doubler a crank down whose tip sits in an arc slot = the fold stop
    GATE_AX=18.0,             # axle over the balls' centres (push run)
    GATE_DROP=2.0,            # the bar's centre under the balls' centres
    GATE_LEG=11.0,            # the leg's centre line from the track's centre line (toward the rig; ball R 9.525)
    GATE_TIP=6.0,             # the bar ends this far past the track's centre line (toward the wall)
    GATE_FOLD=84.0,           # the arc slot lets it fold 0..this (deg, its bar swinging up toward +x)
    GATE_WIRE=2.05,           # 14ga as the lift's parts are sized
    CRANK=7.0,                # crank: axle to the tip's centre
    CLR=1.5,                  # running clearance rig part <-> fixed part
    STANDOFF_X=54.0,          # the C-frame's standoffs: on the F walls' M5s (x = +-54, z 30 and 80)
    U_C=50.0,                 # the C-frame's (gate's) rig x
    LANE_X=27.0,              # the lanes' (entry ramps') rig x = +-
    CH_Y=-68.0,               # the cascade channel's centre line (lift y), between the C-frame and the ramps' tops
    CH_SLOPE_X=15.0,          # channel falls toward -x (more than the swing tilts the rig's bottom; see notes)
    CH_SLOPE_Y=8.0,           # ...and toward +y, so balls ride its lane-side wall and leave by its openings
    CH_DROP=6.0,              # channel floor over the entry ramp's top floor at the last (-x) opening
    CH_X0=-45.0,              # the channel's closed -x end
)


def ramp_top(p=P):
    """rig z of the entry ramps' top floor, and its y (from lift_ends_parts)"""
    c = LP.entry_geometry()[0]
    y = LP.Y_BASE - LP.RAMP_LEN
    return LP.ramp_line(c, y), y


def derived(p=P):
    d = {}
    zr, yr = ramp_top(p)
    d["ramp_top_z"], d["ramp_top_y"] = zr, yr
    # receiver: its exit (rig side, y = ramp top's y - 2) PICK_ABOVE over the ramp top; slopes down toward +y
    # cascade channel (rig): its floor along its lane-side wall falls toward -x; openings at x = +-LANE_X
    tx, ty = math.tan(math.radians(p["CH_SLOPE_X"])), math.tan(math.radians(p["CH_SLOPE_Y"]))
    d["ch_w"] = 2 * R + 3.0
    d["ch_z_lane"] = lambda x: zr + p["CH_DROP"] + (x + p["LANE_X"]) * tx                 # floor at the +y wall
    d["ch_x1"] = p["U_C"] + p["RECV_AHEAD"]
    d["ch_ty"] = ty
    # receiver: its exit edge (rig side) over the channel's plywood-side wall (= the spine, lowered there)
    d["spine_y1"] = p["CH_Y"] - d["ch_w"] / 2                                               # spine's lane face
    d["recv_exit_y"] = d["spine_y1"] + 2.0
    d["recv_exit_z"] = d["ch_z_lane"](d["ch_x1"]) + d["ch_w"] * ty + p["PICK_ABOVE"]       # over the channel's top end
    d["recv_y0"] = p["TRACK_Y"] - p["RAIL_GAP"] / 2 - 6.0                  # its far edge, under the far rail
    d["recv_z0"] = d["recv_exit_z"] + (d["recv_exit_y"] - d["recv_y0"]) * math.tan(math.radians(p["RECV_SLOPE"]))
    # ladder (wire): ball centre over the rail wires' centres, the cradle ring's centre over them, the cradle's bottom
    rw_ = p["GATE_WIRE"] / 2
    lift = math.sqrt((R + rw_) ** 2 - (p["RAIL_GAP"] / 2) ** 2)
    d["rail_lift"] = lift
    d["ring_h"] = math.sqrt((p["RING_D"] / 2 - 2 * rw_) ** 2 - (p["RAIL_GAP"] / 2) ** 2)    # ring centre over rail centres
    d["lad_depth"] = lift - d["ring_h"] + p["RING_D"] / 2 + rw_                             # ball centre -> cradle bottom
    tip = math.radians(p["CRADLE_DEG"] / 2)
    d["tip"] = (p["RING_D"] / 2 * math.sin(tip), -lift + d["ring_h"] - p["RING_D"] / 2 * math.cos(tip))  # (y, z) about the ball
    # its lowest part (the cradles at the vertices: sag under the arc) CLR over the receiver's far edge
    u = max(abs(p["RECV_AHEAD"]), abs(p["RECV_BEHIND"])) + abs(p["U_C"])  # a flat tray leaves the arc by u^2/2r
    sag = 0.0
    for _ in range(3):                                                      # sag depends (weakly) on the radius
        d["ladder_bot_z"] = d["recv_z0"] + 3.0 + p["CLR"] + p["DIP"] + u * u / (2 * (p["PEND_L"] - d["recv_z0"]))
        d["ball_z"] = d["ladder_bot_z"] + d["lad_depth"] + sag              # ball centre on the ideal arc (rig z)
        d["r_ball"] = math.hypot(p["PEND_L"] - d["ball_z"], p["U_C"])       # the bar's ball contact circles the pivot on
                                                                            # this radius (the gate is U_C off the rig's axis)
        th_min_ = math.asin(p["SWING_MIN"] / p["PEND_L"])
        x_end_ = p["U_C"] + p["END_FRAC"] * d["r_ball"] * math.sin(th_min_)
        dth = math.asin(x_end_ / d["r_ball"]) / p["LAD_SEGS"]
        sag = d["r_ball"] * (1 / math.cos(dth / 2) - 1)
    d["lad_dth"], d["sag"] = dth, sag
    d["lad_rv"] = d["r_ball"] / math.cos(dth / 2)                           # ball-centre vertices on this radius
    d["pin_z"] = d["ball_z"] + p["GATE_AX"]                                 # the gate's axle (rig z)
    d["gate_h"] = p["GATE_AX"] + p["GATE_DROP"]                              # axle to the bar
    rw = p["GATE_WIRE"] / 2
    # the fold that lifts the bar over a waiting ball (+1): bar z = axle - h cos(fold)
    d["fold_need"] = math.degrees(math.acos(min(1.0, (p["GATE_AX"] - R - 1 - rw) / d["gate_h"])))
    th_min = math.asin(p["SWING_MIN"] / p["PEND_L"])
    d["x_end"] = p["U_C"] + p["END_FRAC"] * d["r_ball"] * math.sin(th_min)
    d["x_push0"] = -p["BACK_FRAC"] * d["x_end"] + 50.0                     # (parts start 50 before x_push0)
    d["x_back"] = -d["lad_rv"] * math.sin(P_SEGS(p) * d["lad_dth"])         # the ladder's ends: its end vertices
    d["x_end"] = -d["x_back"]
    d["x_dip"] = (p["QUEUE"] - 1) * R                                        # the queue: QUEUE balls around the bottom
    d["xq"] = d["x_dip"] - (p["QUEUE"] - 1) * 2 * R                          # the side feed's x
    d["bp_rear"] = p["TRACK_Y"] - p["RAIL_GAP"] / 2 - T / 2 - p["BP_OFF"] - T  # the ladder's back plate, rear face
    d["pivot_above_frame"] = 20.0 + p["FRAME_H"] + 20.0 + p["PIVOT_UP"]      # pivot over the frame's bottom edge
    # side feed: its front ball leans on the queue's ball (6 over it); the feed rails run back, rising FEED_SLOPE, to
    # the hopper's back keeper; the hopper gap's ball sits on them under the hopper's centre line
    d["feed_y1"] = p["TRACK_Y"] - math.sqrt((2 * R) ** 2 - 36.0)
    d["feed_z1"] = track_center_z(d["xq"], p, d) + 6.0                      # world z (about the pivot): 6 over the queue ball
    d["hop_y"] = d["feed_y1"] - p["FEED_K"] * 2 * R * math.cos(math.radians(p["FEED_SLOPE"]))   # hopper centre line
    d["frame_y"] = d["hop_y"] + 10.0                                         # verticals' (and the hopper's) front face
    d["frame_gap"] = 2.63 - d["frame_y"]                                     # F's frame-side face -> frame front face
    d["feed_zat"] = lambda y: d["feed_z1"] + (d["feed_y1"] - y) * math.tan(math.radians(p["FEED_SLOPE"]))
    d["hop_top0"] = d["feed_zat"](d["hop_y"]) + p["HOP_STEP"] - 9.0          # 2020 top at the inner ends (world z)
    d["hop_len"] = (p["FRAME_W"] - 40.0 - p["HOP_GAP"]) / 2                  # each rail, verticals' inner faces to the gap
    d["hop_top"] = lambda x: d["hop_top0"] + max(0.0, abs(x - d["xq"]) - p["HOP_GAP"] / 2) * math.tan(math.radians(p["HOP_SLOPE"]))
    d["wall_y"] = d["frame_y"] + T                                           # the hopper's front keeper's front face
    d["spacer"] = d["bp_rear"] - d["wall_y"]                                 # back plate -> keeper: M5 + spacer tubes
    return d


def track_center_z(x_world, p, d):
    """the ball centre's world height along the ladder (world z measured up from the pivot, so negative)"""
    # the polyline through the vertices (k * dth on radius lad_rv), its end segments extended
    n, dth, rv = P_SEGS(p), d["lad_dth"], d["lad_rv"]
    vx = [rv * math.sin(k * dth) for k in range(-n, n + 1)]
    vz = [-rv * math.cos(k * dth) for k in range(-n, n + 1)]
    i = min(max(np.searchsorted(vx, x_world) - 1, 0), len(vx) - 2)
    base = vz[i] + (vz[i + 1] - vz[i]) * (x_world - vx[i]) / (vx[i + 1] - vx[i])
    rise = p["RISE"] * max(0.0, min(1.0, (x_world - (d["x_end"] - p["RISE_LEN"])) / p["RISE_LEN"])) ** 2
    dip = -p["DIP"] * max(0.0, 1 - abs(x_world - d["x_dip"]) / (p["QUEUE"] * R + 6))
    return base + rise + dip


def P_SEGS(p):
    return int(p["LAD_SEGS"])


def lad_vertices(p, d):
    """the ball-centre polyline's vertices (world x, z), bottom included"""
    n = P_SEGS(p)
    return [(d["lad_rv"] * math.sin(k * d["lad_dth"]), -d["lad_rv"] * math.cos(k * d["lad_dth"])) for k in range(-n, n + 1)]


def to_world(xr, zr, th, p):
    """rig (x, z from F's bottom) -> world (x, z from the pivot), rig turned th (rad, + = bottom toward +x)"""
    zz = zr - p["PEND_L"]
    return xr * math.cos(th) - zz * math.sin(th), xr * math.sin(th) + zz * math.cos(th)


def xrail_z(p, d):
    """XRAIL's centre (world z about the pivot): 10 over the back plate's level bottom, 30 under the lowest rail bottom"""
    xs = np.linspace(d["x_push0"] - 50, d["x_end"], 90)
    return min(track_center_z(x, p, d) for x in xs) - d["rail_lift"] - p["RAIL_H"] - 30 + 10.0


def gate_wire(p, d, fold):
    """the gate's wire centre line (rig x about U_C, lift y, z about the axle), folded `fold` deg (+ = bar up toward +x)"""
    rw = p["GATE_WIRE"] / 2
    ty, h = p["TRACK_Y"], d["gate_h"]
    y_out = d["spine_y1"] + T + rw                                    # the crank runs down the doubler's outer face
    pts = [(0, ty - p["GATE_TIP"], -h), (0, ty + p["GATE_LEG"], -h), (0, ty + p["GATE_LEG"], 0), (0, y_out, 0),
           (0, y_out, -p["CRANK"]), (0, d["spine_y1"] + 0.3, -p["CRANK"])]
    f = math.radians(fold)
    return [(-z * math.sin(f), y, z * math.cos(f)) for _, y, z in pts]


def seg_dist(a, b, c):
    a, b, c = (np.asarray(v, float) for v in (a, b, c))
    ab = b - a
    t = max(0.0, min(1.0, float(np.dot(c - a, ab) / np.dot(ab, ab))))
    return float(np.linalg.norm(a + t * ab - c))


def checks(p=P):
    """the rig's parts against the fixed ladder over every swing angle up to the maximum: receiver under the ladder,
    gate pin arm over it; and the timing/speeds of the hand-off"""
    d = derived(p)
    xs = np.linspace(d["x_push0"] - 40, d["x_end"], 200)
    lad_bot = [(x, track_center_z(x, p, d) - d["lad_depth"]) for x in xs]
    lad_top = [(x, track_center_z(x, p, d) + R) for x in xs]               # balls on it
    th_max = math.asin(p["SWING_MAX"] / p["PEND_L"])
    worst_recv, worst_arm = 1e9, 1e9
    for th in np.linspace(-th_max, th_max, 721):
        # receiver top surface near its far edge (rig z recv_z0 + 3), over x_rig in [-BEHIND, AHEAD]
        for xr in np.linspace(p["U_C"] - p["RECV_BEHIND"], p["U_C"] + p["RECV_AHEAD"], 23):
            xw, zw = to_world(xr, d["recv_z0"] + 3.0, th, p)
            if xs[0] <= xw <= xs[-1]:
                zl = np.interp(xw, [a for a, _ in lad_bot], [b for _, b in lad_bot])
                worst_recv = min(worst_recv, zl - zw)
    # the gate (hanging, fold 0) against the side feed's waiting ball (it leans on the dip's first ball), every angle
    xq = d["x_dip"] - (p["QUEUE"] - 1) * 2 * R
    zq = track_center_z(xq, p, d) + 6.0
    yq = p["TRACK_Y"] - math.sqrt((2 * R) ** 2 - 6.0 ** 2)
    wire = gate_wire(p, d, 0.0)
    for th in np.linspace(-th_max, th_max, 1441):
        ww = [to_world(p["U_C"] + x, d["pin_z"] + z, th, p) + (y,) for x, y, z in wire]
        ww = [(a_, c_, b_) for a_, b_, c_ in ww]                              # (x, y, z) world
        dd = min(seg_dist(ww[i], ww[i + 1], (xq, yq, zq)) for i in range(len(ww) - 1)) - R - p["GATE_WIRE"] / 2
        worst_arm = min(worst_arm, dd)
    # the gate's bar (fold 0) over the rails' top edges wherever it passes over the ladder
    worst_bar = 1e9
    zb = d["pin_z"] - d["gate_h"] - p["GATE_WIRE"] / 2
    for th in np.linspace(-th_max, th_max, 1441):
        xw, zw = to_world(p["U_C"], zb, th, p)
        if d["x_push0"] - 40 <= xw <= d["x_end"]:
            tc = track_center_z(xw, p, d)
            worst_bar = min(worst_bar, zw - (tc - d["rail_lift"] + p["GATE_WIRE"] / 2),       # rail wires' tops
                            zw - (tc + d["tip"][1] + p["GATE_WIRE"] / 2))                   # cradle tips' tops
    d["bar_over_rails"] = worst_bar
    w = 2 * math.pi / p["PERIOD"]
    rows = []
    for name in ("SWING_MIN", "SWING_NOM", "SWING_MAX"):
        th_a = math.asin(p[name] / p["PEND_L"])
        th_e = math.asin((d["x_end"] - p["U_C"]) / d["r_ball"])
        v = w * d["r_ball"] * math.sqrt(max(0, th_a ** 2 - th_e ** 2))
        t = 2 / w * math.acos(min(1, th_e / th_a))
        rows.append((name, p[name], v, t))
    return d, worst_recv, worst_arm, rows


def main():
    d, wr, wa, rows = checks()
    print(json.dumps({k: round(v, 2) for k, v in d.items() if isinstance(v, (int, float))}, indent=0))
    print(f"receiver under the ladder: worst gap {wr:.2f} mm (all swings to the maximum)")
    print(f"gate vs the side feed's waiting ball: worst gap {wa:.2f} mm")
    print(f"gate's bar over the ladder's rails: worst gap {d['bar_over_rails']:.2f} mm; fold to pass over a ball "
          f"{d['fold_need']:.1f} deg (slot allows {P['GATE_FOLD']:.0f})")
    hz = lambda z: d["pivot_above_frame"] + z
    print(f"hopper: 2 x 2020 {d['hop_len']:.1f} long between the verticals, {P['HOP_GAP']:.0f} gap at x {d['xq']:.1f}; top face "
          f"{hz(d['hop_top0']):.0f} over the frame's bottom edge at the gap, {hz(d['hop_top'](P['FRAME_W'] / 2 - 20)):.0f} at "
          f"the verticals ({P['HOP_SLOPE']:.1f} deg); "
          f"ladder: wire rails, {P_SEGS(P) * 2} straights, bends {math.degrees(d['lad_dth']):.1f} deg on R{P['BEND_R']:.0f}, sag {d['sag']:.2f}; "
          f"frame front face -> F's frame-side face {d['frame_gap']:.1f} mm (set by FEED_K)")
    for r in rows:
        print(f"{r[0]:10s} +-{r[1]:.0f}: gate at the end {r[2]:.0f} mm/s, past the end {r[3]:.2f} s")


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------- SCAD + scripted animation
def hopper_balls(p, d, n_left=3, n_right=5):
    """balls waiting in the side feed and the hopper (world): the feed's line from the front (leaning on the queue) back
    under the gap, then the hopper's two lines leaning on the gap ball"""
    out = []
    y, z = d["feed_y1"], d["feed_z1"]
    s, c = math.sin(math.radians(p["FEED_SLOPE"])), math.cos(math.radians(p["FEED_SLOPE"]))
    while y > d["hop_y"] - 2:
        out.append((d["xq"], y, z))
        y, z = y - 2 * R * c, z + 2 * R * s
    g = out[-1]
    for sx, n in ((-1, n_left), (1, n_right)):
        for k in range(n):
            x = d["xq"] + sx * (p["HOP_GAP"] / 2 + R + 2 * R * k)
            out.append((x, d["hop_y"], d["hop_top"](x) + 9.0))
    return out


def frame_hopper_scad(p, d):
    """SCAD modules: frame() (2020 verticals, the 2020 under them, the 2040 on top, SK8s, the pivot shaft) and hopper()
    (two sloped 2020s in the frame's plane with ply keepers, the back keeper bridging the gap)"""
    W, H = p["FRAME_W"], p["FRAME_H"]
    zb = -d["pivot_above_frame"]
    fy = d["frame_y"]
    G, xq, kh = p["HOP_GAP"], d["xq"], p["KEEP_H"]
    L = ["module frame() {",
         f"  color(\"#222\") translate([{-W / 2:.1f}, {fy - 20:.2f}, {zb:.1f}]) cube([{W:.1f}, 20, 20]);",
         f"  for (s = [-1, 1]) color(\"#222\") translate([s > 0 ? {W / 2 - 20:.1f} : {-W / 2:.1f}, {fy - 20:.2f}, {zb + 20:.1f}]) cube([20, 20, {H:.1f}]);",
         f"  color(\"#222\") translate([{-W / 2:.1f}, {fy - 20:.2f}, {zb + 20 + H:.1f}]) cube([{W:.1f}, 40, 20]);",
         f"  for (y = [{fy - 10:.1f}, {fy + 10:.1f}]) color(\"silver\") translate([-21, y - 7, {zb + 40 + H:.1f}]) cube([42, 14, 26]);",
         f"  color(\"lightgray\") translate([0, {fy - 20:.1f}, 0]) rotate([-90, 0, 0]) cylinder(r = 4, h = {60 - fy:.1f}, $fn = 16);",
         "}",
         "module sloped(x0, x1, z0, z1, y0, dy, h) { hull() { translate([x0, y0, z0]) cube([0.01, dy, h]); "
         "translate([x1, y0, z1]) cube([0.01, dy, h]); } }",
         "module hopper() {"]
    for sx in (-1, 1):
        xi, xo = xq + sx * G / 2, xq + sx * (G / 2 + d["hop_len"])
        zi, zo = d["hop_top"](xi), d["hop_top"](xo)
        a, b = (xi, xo) if sx > 0 else (xo, xi)
        za, zb_ = (zi, zo) if sx > 0 else (zo, zi)
        L += [f"  color(\"silver\") sloped({a:.1f}, {b:.1f}, {za - 20:.2f}, {zb_ - 20:.2f}, {fy - 20:.2f}, 20, 20);",
              f"  color(\"#d9b77e\") sloped({a:.1f}, {b:.1f}, {za - 20:.2f}, {zb_ - 20:.2f}, {fy:.2f}, {T}, {20 + kh});",
              f"  color(\"#d9b77e\") sloped({a:.1f}, {b:.1f}, {za - 20:.2f}, {zb_ - 20:.2f}, {fy - 20 - T:.2f}, {T}, {20 + kh});"]
    L += [f"  color(\"#c9a76e\") translate([{xq - G / 2 - 15:.1f}, {fy - 20 - T:.2f}, {d['hop_top0'] - 20:.2f}]) cube([{G + 30:.1f}, {T}, {20 + kh}]);",
          "}"]
    return L


def fillet(pts, r, n=8):
    """a 2D polyline with each interior corner replaced by an arc of radius r (the bending jig)"""
    out = [pts[0]]
    for i in range(1, len(pts) - 1):
        a, b, c = (np.array(v, float) for v in (pts[i - 1], pts[i], pts[i + 1]))
        u, v = (a - b) / np.linalg.norm(a - b), (c - b) / np.linalg.norm(c - b)
        ang = math.acos(max(-1.0, min(1.0, float(np.dot(u, v)))))
        t = r / math.tan(ang / 2)
        p0, p1 = b + u * t, b + v * t
        bis = (u + v) / np.linalg.norm(u + v)
        ctr = b + bis * r / math.sin(ang / 2)
        a0, a1 = math.atan2(*(p0 - ctr)[::-1]), math.atan2(*(p1 - ctr)[::-1])
        if a1 - a0 > math.pi:
            a1 -= 2 * math.pi
        if a0 - a1 > math.pi:
            a1 += 2 * math.pi
        out += [tuple(ctr + r * np.array([math.cos(a0 + (a1 - a0) * k / n), math.sin(a0 + (a1 - a0) * k / n)])) for k in range(n + 1)]
    out.append(pts[-1])
    return out


def wire_parts(p=P, d=None):
    """the fixed wire work, world coordinates (x, y, z about the pivot): rails (2 identical side views), cradles (clipped
    rings), arms to the hopper (examples of Alex's last mile), the side feed (2 straight wires + a cross wire under their
    front ends, soldered to the feed cradle's far tip). Returns dict name -> list of 3D polylines, plus the rail's 2D
    side view (x, z of its centre line, vertices) for the template."""
    d = d or derived(p)
    rw = p["GATE_WIRE"] / 2
    verts = [(x, z - d["rail_lift"]) for x, z in lad_vertices(p, d)]       # rail centre line, sharp corners
    side = fillet(verts, p["BEND_R"])
    out = {"rails": [[(x, p["TRACK_Y"] + sy * p["RAIL_GAP"] / 2, z) for x, z in side] for sy in (-1, 1)]}
    # cradles: at every vertex but the bottom, and one under the feed (it carries the feed's front)
    cx = [x for k, (x, _) in enumerate(lad_vertices(p, d)) if k != P_SEGS(p)] + [d["xq"]]
    half = math.radians(p["CRADLE_DEG"] / 2)
    cr = []
    for x in cx:
        zc = track_center_z(x, p, d) - d["rail_lift"] + d["ring_h"]
        cr.append([(x, p["TRACK_Y"] + p["RING_D"] / 2 * math.sin(a), zc - p["RING_D"] / 2 * math.cos(a))
                   for a in np.linspace(-half, half, 25)])
    out["cradles"] = cr
    # arms: from a cradle's far tip straight back (level) past the receiver's far edge, then to the hopper's front
    # slot line at the front keeper's face, ending in a loop (an M5 under a keeper screw)
    arms = []
    verts_all = lad_vertices(p, d)
    for k in p["ARM_VERTS"]:
        x = verts_all[P_SEGS(p) + k][0]
        ty, tz = p["TRACK_Y"] - d["tip"][0], track_center_z(x, p, d) + d["tip"][1]
        zs = d["hop_top"](x) - 10.0
        yk = d["wall_y"] + rw
        arm = [(x, ty - rw, tz), (x, d["recv_y0"] - 4, tz), (x, yk + 6, zs), (x, yk, zs)]
        loop = [(x + 4.5 * math.sin(a), yk, zs + 4.5 - 4.5 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 17)]
        arms.append(arm + [(x, yk, zs - 0.0)] + loop)
    out["arms"] = arms
    # side feed: two straight wires along y at xq -+ 7 (FEED_SLOPE), from the hopper's back keeper to just short of the
    # gate's bar; a cross wire under their front ends (soldered to both and to the feed cradle's far tip)
    ye = p["TRACK_Y"] - p["RAIL_GAP"] / 2 - 2 * rw - 1.6 - 1.5            # the bar's tip + CLR
    yw = d["frame_y"] - 20.0 - T - 2.0
    fz = lambda y: d["feed_zat"](y) - d["rail_lift"]
    out["feed"] = [[(d["xq"] + sx * p["RAIL_GAP"] / 2, yw, fz(yw)), (d["xq"] + sx * p["RAIL_GAP"] / 2, ye, fz(ye))] for sx in (-1, 1)]
    out["feed_cross"] = [[(d["xq"] - p["RAIL_GAP"] / 2 - 3, ye + 0.5, fz(ye) - 2 * rw), (d["xq"] + p["RAIL_GAP"] / 2 + 3, ye + 0.5, fz(ye) - 2 * rw)]]
    out["feed_post"] = [[(d["xq"], ye + 0.5, fz(ye) - 2 * rw), (d["xq"], p["TRACK_Y"] - d["tip"][0], track_center_z(d["xq"], p, d) + d["tip"][1])]]
    out["_side"], out["_verts"], out["_ye"] = side, verts, ye
    return out


def wires_scad(p, d):
    W = wire_parts(p, d)
    rw = p["GATE_WIRE"] / 2
    L = [f"module wpath(pts) {{ for (i = [0 : len(pts) - 2]) hull() {{ translate(pts[i]) sphere({rw:.3f}, $fn = 8); "
         f"translate(pts[i + 1]) sphere({rw:.3f}, $fn = 8); }} }}", "module wires() {"]
    col = {"rails": "#b8b8c0", "cradles": "#d08a3a", "arms": "#9a6a3a", "feed": "#b8b8c0", "feed_cross": "#9a6a3a",
           "feed_post": "#9a6a3a"}
    for k, c in col.items():
        for pl in W[k]:
            L.append(f"  color(\"{c}\") wpath([" + ",".join(f"[{a:.2f},{b:.2f},{z:.2f}]" for a, b, z in pl) + "]);")
    L.append("}")
    return L


def scad_text(p=P):
    d = derived(p)
    xq = d["xq"]
    yr0, yr1 = p["TRACK_Y"] - p["RAIL_GAP"] / 2, p["TRACK_Y"] + p["RAIL_GAP"] / 2
    yf = p["TRACK_Y"] - p["RAIL_GAP"] / 2 - 2 * R - 6
    pl = lambda pts: "[" + ",".join(f"[{x:.2f},{z:.2f}]" for x, z in pts) + "]"
    zf = lambda z: z - p["PEND_L"]                                           # rig z -> about the pivot
    L = [f"// entry pickup, generated by pickup.py. Do not edit.",
         "TH = 0; GATE = 0; BR = []; BF = []; HIDE_WALL = 1; $fn = 24;",
         f"R = {R}; PL = {p['PEND_L']}; T = {T};",
         "module xz(pts, paths, y0, y1, c) { color(c) translate([0, y1, 0]) rotate([90, 0, 0]) linear_extrude(y1 - y0) polygon(pts, paths); }",
         "module yz(pts, paths, x0, x1, c) { color(c) translate([x0, 0, 0]) rotate([90, 0, 90]) linear_extrude(x1 - x0) polygon(pts, paths); }",
         *frame_hopper_scad(p, d),
         *wires_scad(p, d),
         "module fixed() {",
         "  wires();",
         "  frame(); hopper();",
         "  for (b = BF) color(\"steelblue\") translate(b) sphere(R);",
         "}",
         "module rig() {",
         # lift bottom: F walls (plywood-side faces at y -5.26), M beam, entry ramps (boxes)
         f"  for (s = [-1, 1]) color(\"burlywood\") translate([s > 0 ? 6 : -64, -5.26, {zf(0):.1f}]) cube([58, 5.26, 300]);",
         f"  color(\"silver\") translate([-10, -10, {zf(-30):.1f}]) cube([20, 40, 330]);",
         f"  for (s = [-1, 1]) color(\"teal\") translate([s * 27 - 13, {LP.Y_BASE - LP.RAMP_LEN:.1f}, {zf(25):.1f}]) "
         f"cube([26, {LP.RAMP_LEN:.1f}, 50]);",
         # C-frame: spine (x-z, the channel's plywood-side wall), standoffs onto the F walls' M5s
         f"  color(\"olivedrab\") translate([{p['CH_X0'] - 5:.1f}, {d['spine_y1'] - T:.2f}, {zf(d['ramp_top_z'] - 15):.1f}]) "
         f"cube([{d['ch_x1'] - p['CH_X0'] + 10:.1f}, T, {d['pin_z'] + 10 - d['ramp_top_z'] + 15:.1f}]);",
         f"  for (s = [-1, 1], z = [30, 80]) color(\"gray\") translate([s * {p['STANDOFF_X']:.1f}, -5.26, {zf(0):.1f} + z]) "
         f"rotate([90, 0, 0]) cylinder(d = 8, h = {-(d['spine_y1'] - T) - 5.26:.1f});",
         # cascade channel: floor (falls toward -x and toward +y), lane-side wall with openings at +-LANE_X
         f"  color(\"khaki\") multmatrix([[1,0,0,0],[0,1,0,0],[{math.tan(math.radians(p['CH_SLOPE_X'])):.4f},{-d['ch_ty']:.4f},1,0]]) "
         f"translate([{p['CH_X0']:.1f}, {p['CH_Y'] - d['ch_w'] / 2:.2f}, {zf(d['ch_z_lane'](0)) + (p['CH_Y'] + d['ch_w'] / 2) * d['ch_ty'] - 3:.2f}]) "
         f"cube([{d['ch_x1'] - p['CH_X0']:.1f}, {d['ch_w']:.2f}, 3]);",
         f"  color(\"khaki\") difference() {{ translate([{p['CH_X0']:.1f}, {p['CH_Y'] + d['ch_w'] / 2:.2f}, {zf(d['ch_z_lane'](p['CH_X0']) - 3):.1f}]) "
         f"cube([{d['ch_x1'] - p['CH_X0']:.1f}, T, {d['ch_z_lane'](d['ch_x1']) - d['ch_z_lane'](p['CH_X0']) + 2 * R + 6:.1f}]); "
         f"for (s = [-1, 1]) translate([s * {p['LANE_X']:.1f} - {R + 1.5:.1f}, {p['CH_Y']:.1f}, -2000]) cube([{2 * R + 3:.1f}, 30, 4000]); }}",
         # receiver tray (sloped toward +y) and its front wall
         f"  color(\"yellowgreen\") multmatrix([[1,0,0,0],[0,1,0,0],[0,{-math.tan(math.radians(p['RECV_SLOPE'])):.4f},1,0]]) "
         f"translate([{p['U_C'] - p['RECV_BEHIND']:.1f}, {d['recv_y0']:.2f}, {zf(d['recv_z0']) + d['recv_y0'] * math.tan(math.radians(p['RECV_SLOPE'])):.2f}]) "
         f"cube([{p['RECV_BEHIND'] + p['RECV_AHEAD']:.1f}, {d['recv_exit_y'] - d['recv_y0']:.2f}, 3]);",
         f"  color(\"yellowgreen\") translate([{p['U_C'] + p['RECV_AHEAD'] - T:.1f}, {d['recv_y0']:.2f}, {zf(d['recv_z0']):.1f}]) "
         f"cube([T, {d['recv_exit_y'] - d['recv_y0']:.2f}, {2 * R + 8:.1f}]);",
         # bearing doubler on the spine's channel side; the gate: one bent wire, folded GATE deg about its axle (along y)
         f"  color(\"darkolivegreen\") translate([{p['U_C'] - 12:.1f}, {d['spine_y1']:.2f}, {zf(d['pin_z']) - 12.5:.1f}]) cube([24, T, 22.5]);",
         f"  translate([{p['U_C']:.1f}, 0, {zf(d['pin_z']):.1f}]) rotate([0, -GATE, 0]) color(\"darkorange\") {{",
         ]
    gw = gate_wire(p, d, 0.0)
    for i in range(len(gw) - 1):
        L.append(f"    hull() {{ translate([{gw[i][0]:.2f}, {gw[i][1]:.2f}, {gw[i][2]:.2f}]) sphere({p['GATE_WIRE'] / 2:.3f}, $fn = 8); "
                 f"translate([{gw[i + 1][0]:.2f}, {gw[i + 1][1]:.2f}, {gw[i + 1][2]:.2f}]) sphere({p['GATE_WIRE'] / 2:.3f}, $fn = 8); }}")
    L += ["  }",
          "  for (b = BR) color(\"deepskyblue\") translate(b) sphere(R);",
         "}",
         "rotate([0, -TH, 0]) rig();",
         "fixed();"]
    return "\n".join(L) + "\n", d


def anim_frames(p=P, n=40, amps=None):
    """scripted balls, swing after swing (default: nominal, then the smallest working). QUEUE balls wait at the bowl's
    bottom; the gate folds over them going back, then carries them along the ladder; past the end they drop onto the
    receiver and roll to its exit. As soon as the gate has passed the feed, the feed's front ball drops into the bowl
    behind it (and the next ones follow). If the swing turns before the end, the carried balls roll back to the bowl."""
    d = derived(p)
    amps = amps or [(p["SWING_NOM"], "nominal"), (p["SWING_MIN"], "smallest working")]
    Q = p["QUEUE"]
    bowl_x = [d["x_dip"] - (Q - 1 - k) * 2 * R for k in range(Q)]
    ball = lambda x: (x, p["TRACK_Y"], track_center_z(x, p, d))
    frames, state, t_recv, recv_on = [], "wait", 0, False
    for amp, lab in amps:
        th_a = math.asin(amp / p["PEND_L"])
        for i in range(n):
            ph = 2 * math.pi * i / n - math.pi / 2                  # start at the far -x end
            th, vel = th_a * math.sin(ph), math.cos(ph)
            gx, _ = to_world(p["U_C"], d["ball_z"], th, p)
            gate, bf, br = 0.0, [], []
            if state == "wait" and vel > 0 and gx + R + 1 >= bowl_x[0]:
                state = "push"
            if state == "push":
                xs_ = [gx + R + 1 + k * 2 * R for k in range(Q)]
                if vel < 0:                                          # turned before the end: back to the bowl
                    state = "wait"
                elif xs_[0] > d["x_end"] + R:
                    state, t_recv, recv_on = "recv", len(frames), True
                else:
                    bf += [ball(min(x, d["x_end"] + R)) for x in xs_]
            refilled = state != "push" or gx > d["xq"] + 3 * R
            if state in ("wait", "recv", "refill") or (state == "push" and refilled):
                if state != "push" or gx > d["xq"] + 3 * R:
                    bf += [ball(x) for x in bowl_x]                  # the bowl (refilled behind the gate)
            if state == "wait" and vel < 0 and abs(gx - d["x_dip"]) < 2 * R + 12:
                gate = d["fold_need"] + 4.0                          # folding over them on the way back
            if recv_on:
                k_t = len(frames) - t_recv
                for k in range(Q):
                    yy = d["recv_y0"] + R + 2 + min(1.0, k_t / 5) * (d["recv_exit_y"] - d["recv_y0"] - 2 * R - 4)
                    zz = d["recv_z0"] + 3 + R - (yy - d["recv_y0"]) * math.tan(math.radians(p["RECV_SLOPE"]))
                    br.append((p["U_C"] + 20 + k * 2 * R, yy, zz - p["PEND_L"]))
                if k_t > 8:
                    recv_on = False
                    if state == "recv":
                        state = "refill"
            if state == "refill" and vel < 0:
                state = "wait"
            frames.append(dict(th=math.degrees(th), gate=gate, bf=bf, br=br, label=f"{lab} swing +-{amp:.0f} mm",
                               state=state, gx=gx, vel=vel))
    return frames


def render(p=P):
    from PIL import Image, ImageDraw, ImageFont
    txt, d = scad_text(p)
    scad = HERE / "pickup.scad"
    scad.write_text(txt)
    tmp = Path("/tmp/claude-0/s/066910305780/scratchpad/pick")
    tmp.mkdir(parents=True, exist_ok=True)
    try:
        fnt = ImageFont.truetype("DejaVuSans.ttf", 14)
    except OSError:
        fnt = ImageFont.load_default()
    zc = d["ball_z"] - 25 - p["PEND_L"]
    cams = [(f"{(d['x_dip'] + d['x_end']) / 2 - 60:.0f},-60,{zc:.0f},0,0,0,600", "560,520"),          # from above
            (f"{d['x_dip']:.0f},-60,{zc:.0f},90,0,90,330", "440,520")]                                  # along x
    imgs = []
    for i, f in enumerate(anim_frames(p)):
        row = Image.new("RGB", (1000, 570), "white")
        x = 0
        for k, (cam, size) in enumerate(cams):
            out = tmp / f"p{k}_{i}.png"
            bl = lambda bb: "[" + ",".join(f"[{a:.2f},{b:.2f},{c:.2f}]" for a, b, c in bb) + "]"
            subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(out), f"--camera={cam}", f"--imgsize={size}",
                            "--projection=o", "--colorscheme=Tomorrow", "-D", f"TH={f['th']:.3f}", "-D",
                            f"GATE={f['gate']:.1f}", "-D", f"BF={bl(f['bf'])}", "-D", f"BR={bl(f['br'])}", str(scad)],
                           check=True, capture_output=True)
            row.paste(Image.open(out), (x, 50))
            x += int(size.split(",")[0])
        dr = ImageDraw.Draw(row)
        dr.text((8, 6), f"entry pickup (fixed ladder + rig C-frame: wire gate, receiver under): {f['label']}, "
                        f"rig {f['th']:+.1f} deg", fill="black", font=fnt)
        dr.text((8, 26), "ball motion SCRIPTED from the geometry, not simulated. Left: from above (wall at the bottom). "
                         "Right: looking along the swing (plywood left)", fill="gray", font=fnt)
        imgs.append(row)
    gif = HERE.parent / "views" / "pickup.gif"
    imgs[0].save(gif, save_all=True, append_images=imgs[1:], duration=int(1000 * p["PERIOD"] / 40), loop=0)
    imgs[8].save(HERE.parent / "views" / "pickup_still.png")
    return gif


if __name__ == "__main__" and "--anim" in sys.argv:
    print(render())


# ---------------------------------------------------------------- cut parts (ply3)
SL = 0.1                                            # slot clearance each side
BP_M5_X = 200.0                                      # the back plate's M5s at x = -+ this (world)
BRG_M3 = ((-7.0, -6.0), (-7.0, 4.0))                # the doubler's M3s about the gate's axle (x, z)
CF_TABS_SPINE = (-30.0, 30.0, 90.0)                 # the channel floor's tabs (rig x) into the spine
CF_TABS_WALL = (5.0, 60.0, 115.0)                   # ...and into its lane-side wall (clear of the openings at +-27)


def slot(cx, z0, z1):
    return box(cx - T / 2 - SL, z0, cx + T / 2 + SL, z1)


def parts(p=P):
    """2D outlines. Fixed parts in (world x along the track, world z + Z0); rig parts in their own planes."""
    d = derived(p)
    Z0 = d["r_ball"] + 40.0                         # world z offset so the fixed plates sit at positive z
    # (the fixed ladder, side feed and their supports are wire now: see wire_parts() and the bending template)
    # ---- rig: spine (x-z, rig z): channel wall, window for the receiver's exit, arm tower, standoff holes
    zch = d["ch_z_lane"]
    x0, x1 = p["CH_X0"] - 5, d["ch_x1"] + 5
    sp = box(x0, min(zch(p["CH_X0"]), 22.0) - 10, x1, zch(d["ch_x1"]) + d["ch_w"] * d["ch_ty"] + 2 * R + 8)
    sp = sp.union(box(p["U_C"] - 13, 0, p["U_C"] + 10, d["pin_z"] + 10)).union(box(-62, 18, 62, 92))
    sp = unary_union([sp, box(p["U_C"] - 30, 0, p["U_C"] + 10, d["recv_exit_z"] + 2 * R + 10)])   # tower joined below
    win = box(p["U_C"] - p["RECV_BEHIND"], d["recv_exit_z"], p["U_C"] + p["RECV_AHEAD"], d["recv_exit_z"] + 2 * R + 6)
    holes = unary_union([Point(sx * p["STANDOFF_X"], z).buffer(2.6, 32) for sx in (-1, 1) for z in (30.0, 80.0)])
    # floor slots: the channel floor (sloped 15 deg along x) tabs into the spine: slots follow the floor's slope
    def sloped_slots(ztop, xs_):
        return unary_union([Polygon([(x - 6 - SL, ztop(x - 6 - SL) - 3.2 - SL), (x + 6 + SL, ztop(x + 6 + SL) - 3.2 - SL),
                                     (x + 6 + SL, ztop(x + 6 + SL) + SL), (x - 6 - SL, ztop(x - 6 - SL) + SL)]) for x in xs_])
    fl_slots = sloped_slots(lambda x: zch(x) + d["ch_w"] * d["ch_ty"], CF_TABS_SPINE)
    # the receiver's sides drop into notches under the window (their skirts locate them in x and y)
    zrf = lambda y: d["recv_z0"] + (y - d["recv_y0"]) * -math.tan(math.radians(p["RECV_SLOPE"]))
    rs_notch = unary_union([box(x0_ - SL, zrf(d["spine_y1"] - T) - 8.3, x0_ + T + SL, d["recv_exit_z"] + 0.1)
                            for x0_ in (p["U_C"] - p["RECV_BEHIND"], p["U_C"] + p["RECV_AHEAD"] - T)])
    # the gate's bearing: axle hole through spine + doubler; 2 M3 hold the doubler on the spine's channel side
    ax = Point(p["U_C"], d["pin_z"]).buffer(p["GATE_WIRE"] / 2 + 0.2, 24)
    m3 = unary_union([Point(p["U_C"] + dx, d["pin_z"] + dz).buffer(1.6, 24) for dx, dz in BRG_M3])
    spine = sp.difference(unary_union([win, holes, fl_slots, ax, m3, rs_notch]))
    # bearing doubler (x-z, on the spine's channel side): axle hole; the crank tip's arc slot (folds 0..GATE_FOLD,
    # the slot's start is the stop that holds the gate while it pushes)
    rw = p["GATE_WIRE"] / 2
    arc = unary_union([Point(p["U_C"] + p["CRANK"] * math.sin(math.radians(a_)), d["pin_z"] - p["CRANK"] * math.cos(math.radians(a_)))
                       .buffer(rw + 0.35, 16) for a_ in np.arange(0, p["GATE_FOLD"] + 0.1, 2.0)])
    brg = box(p["U_C"] - 12, d["pin_z"] - 12.5, p["U_C"] + 12, d["pin_z"] + 10).difference(unary_union([ax, m3, arc]))
    # receiver floor (in its own sloped plane: x by the slope length), tabs into the side plates
    ly = (d["recv_exit_y"] - d["recv_y0"]) / math.cos(math.radians(p["RECV_SLOPE"]))
    rfloor = box(0, 0, p["RECV_BEHIND"] + p["RECV_AHEAD"] - 2 * T, ly).union(
        box(-T - 0.5, ly * 0.3, p["RECV_BEHIND"] + p["RECV_AHEAD"] - T + 0.5, ly * 0.6))
    # receiver sides (y-z, rig z): the floor's slot; the front one (ahead) tall = the catch wall; tabs into the spine
    def rside(h):
        zf_ = lambda y: d["recv_z0"] + (y - d["recv_y0"]) * -math.tan(math.radians(p["RECV_SLOPE"]))
        ys = np.linspace(d["recv_y0"], d["recv_exit_y"], 8)
        g = Polygon([(y, zf_(y) - 8) for y in ys] + [(y, zf_(y) + h) for y in ys[::-1]])
        a = d["recv_y0"] + 0.3 * (d["recv_exit_y"] - d["recv_y0"])
        b = d["recv_y0"] + 0.6 * (d["recv_exit_y"] - d["recv_y0"])
        sl = Polygon([(a, zf_(a) - 0.1 - SL), (b, zf_(b) - 0.1 - SL), (b, zf_(b) + 3 + SL), (a, zf_(a) + 3 + SL)])
        return g.difference(sl)
    rside_back, rside_front = rside(8.0), rside(2 * R + 8)
    # channel floor (flat, compound slope) and its lane-side wall with the two openings
    chl = d["ch_x1"] - p["CH_X0"]
    cfloor = box(0, 0, chl / math.cos(math.radians(p["CH_SLOPE_X"])), d["ch_w"] / math.cos(math.radians(p["CH_SLOPE_Y"])))
    wv = d["ch_w"] / math.cos(math.radians(p["CH_SLOPE_Y"]))
    ux = lambda x: (x - p["CH_X0"]) / math.cos(math.radians(p["CH_SLOPE_X"]))
    cfloor = cfloor.union(unary_union([box(ux(x) - 6, -T - 0.5, ux(x) + 6, 0.1) for x in CF_TABS_SPINE] +       # spine side
                                      [box(ux(x) - 6, wv - 0.1, ux(x) + 6, wv + T + 0.5) for x in CF_TABS_WALL]))  # wall side
    xs_c = np.linspace(p["CH_X0"], d["ch_x1"], 10)
    cw = Polygon([(x, zch(x) - 10) for x in xs_c] + [(x, zch(x) + 2 * R + 6) for x in xs_c[::-1]])
    cw = cw.difference(sloped_slots(zch, CF_TABS_WALL))
    # openings: their bottoms follow the floor's slope (0.5 under its top) so every corner keeps the full skirt under it
    def opening(xc):
        x0_, x1_ = xc - R - 1.5, xc + R + 1.5
        return Polygon([(x0_, zch(x0_) - 0.5), (x1_, zch(x1_) - 0.5), (x1_, 999), (x0_, 999)])
    cw = cw.difference(unary_union([opening(sx * p["LANE_X"]) for sx in (-1, 1)]))
    out = dict(pk_spine=spine, pk_brg=brg, pk_rfloor=rfloor,
               pk_rside_b=rside_back, pk_rside_f=rside_front, pk_cfloor=cfloor, pk_cwall=cw)
    return out, d


KIT = {"pickup_rig": [("pk_spine", 1), ("pk_brg", 1), ("pk_rfloor", 1), ("pk_rside_b", 1), ("pk_rside_f", 1),
                      ("pk_cfloor", 1), ("pk_cwall", 1)]}                                          # the C-frame


def draw_parts(ps, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as MP
    fig, axs = plt.subplots(3, 4, figsize=(20, 13))
    for ax, (n, g) in zip(axs.flat, ps.items()):
        for gg in getattr(g, "geoms", [g]):
            ax.add_patch(MP(list(gg.exterior.coords), fc="#e9d3b4", ec="k", lw=0.6))
            for r in gg.interiors:
                ax.add_patch(MP(list(r.coords), fc="white", ec="k", lw=0.5))
        b = g.bounds
        ax.set_xlim(b[0] - 3, b[2] + 3)
        ax.set_ylim(b[1] - 3, b[3] + 3)
        ax.set_aspect("equal")
        ax.set_title(f"{n} {b[2] - b[0]:.1f} x {b[3] - b[1]:.1f} ({g.geom_type})", fontsize=9)
        ax.tick_params(labelsize=6)
    rest = list(axs.flat)[len(ps):]
    for ax in rest:
        ax.axis("off")
    if rest:                                    # the gate's wire: bending template (1:1 in mm, seen along x)
        ax = rest[0]
        ax.axis("on")
        p, d = P, derived(P)
        gw = gate_wire(p, d, 0.0)
        ys_, zs_ = [g[1] - p["TRACK_Y"] for g in gw], [g[2] for g in gw]
        ax.plot(ys_, zs_, "-", color="darkorange", lw=3)
        names = ["bar end", "bar/leg", "leg/axle", "axle/crank", "crank/tip", "tip end"]
        for (yy, zz), nm in zip(zip(ys_, zs_), names):
            ax.plot(yy, zz, "k.", ms=4)
            ax.annotate(f"{nm} ({yy:.1f}, {zz:.1f})", (yy, zz), fontsize=6, xytext=(3, 3), textcoords="offset points")
        for y0, y1, c, lab in ((d["spine_y1"] - T, d["spine_y1"], "#e9d3b4", "spine"),
                               (d["spine_y1"], d["spine_y1"] + T, "#c9b394", "doubler")):
            ax.axvspan(y0 - p["TRACK_Y"], y1 - p["TRACK_Y"], color=c, alpha=0.8)
            ax.text((y0 + y1) / 2 - p["TRACK_Y"], 3, lab, rotation=90, fontsize=6, ha="center")
        ax.add_patch(plt.Circle((0, -p["GATE_AX"]), R, fc="none", ec="steelblue", ls="--"))
        ax.set_aspect("equal")
        ax.set_title(f"gate wire 14ga, bend template (y from the track centre, z from the axle), "
                     f"wire {sum(math.dist(gw[i][1:], gw[i + 1][1:]) for i in range(len(gw) - 1)):.0f} mm", fontsize=8)
        ax.tick_params(labelsize=6)
    fig.suptitle("Entry pickup parts (ply3): fixed ladder (rails x2, rungs x3, back plate, side-feed rails x2); rig C-frame "
                 "(spine, bearing doubler, receiver floor + sides, cascade channel floor + wall) + the gate's wire", fontsize=11)
    fig.tight_layout()
    fig.savefig(path, dpi=85)


if __name__ == "__main__" and ("--parts" in sys.argv or "--gcode" in sys.argv):
    ps, d = parts()
    draw_parts(ps, HERE.parent / "views" / "pickup_parts.png")
    for n, g in ps.items():
        print(f"{n:11s} {g.geom_type:12s} {g.bounds[2] - g.bounds[0]:6.1f} x {g.bounds[3] - g.bounds[1]:6.1f}")
    if "--gcode" in sys.argv:
        from laser_parts import gcode  # noqa: F401
        import quickplate
        import ala_carte
        out = HERE.parent / "parts" / "pickup"
        out.mkdir(parents=True, exist_ok=True)
        files = {n: quickplate.save_part(out / f"{n}.json", g, name=n) for n, g in ps.items()}
        for kit, items in KIT.items():
            for pl_ in quickplate.plate([files[n] for n, k in items for _ in range(k)], (300, 290), "ply3",
                                        HERE.parent / "gcode", kit, verbose=False):
                print(f"{pl_.name} ({len(pl_.name)} ch): ~{ala_carte.cut_time(pl_):.1f} min")
