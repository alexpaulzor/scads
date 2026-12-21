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
  rig    C-FRAME at the rig's centre line, plywood side: an upper arm over the ladder carrying the GATE pin, a spine on
         the rig side, a lower jaw = RECEIVER tray running under the ladder. Bolted to both F walls on standoffs.
  rig    GATE: a 20 mm ring hanging on a pin along y. Swinging +x it bears on a stop and pushes the dip's balls up the
         rise and off the end; swinging -x it folds up over the next balls.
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
    SWING_MIN=277.0, SWING_NOM=305.0, SWING_MAX=610.0,   # at F's bottom end, each side (stroke 58 / 64 / 128)
    WALL_GAP=120.0,           # F's plywood-side face (lift y 2.63) to the wall
    QUEUE=2,                  # balls per push (two lanes: 1 each)
    END_FRAC=0.85,            # the ladder's end at this fraction of the smallest working swing (at its radius)
    PUSH_LEN=110.0,           # the push run before the rise (world x)
    RISE=8.0, RISE_LEN=40.0,  # the rise lifts the balls this far over the gate's arc in its last RISE_LEN
    DIP=3.0,                  # the dip's depth under the push run
    RAIL_GAP=14.0,            # rail plates' centre lines apart (ball centre 6.46 over their edges)
    RAIL_H=12.0,
    TRACK_Y=-80.0,            # ball centre line y (lift y)
    PICK_ABOVE=6.0,           # the receiver's exit floor this far over the channel's floor at its high end
    RECV_SLOPE=12.0,          # the receiver tray's slope toward the rig (deg)
    RECV_AHEAD=70.0,          # receiver reaches this far ahead (+x) of the gate
    RECV_BEHIND=10.0,
    GATE_D=20.0,              # the gate ring (same rings as the lift)
    CLR=1.5,                  # running clearance rig part <-> fixed part
    STANDOFF_X=54.0,          # the C-frame's standoffs: on the F walls' M5s (x = +-54, z 30 and 80)
    U_C=50.0,                 # the C-frame's (gate's) rig x
    LANE_X=27.0,              # the lanes' (entry ramps') rig x = +-
    CH_Y=-60.0,               # the cascade channel's centre line (lift y), between the C-frame and the ramps' tops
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
    # ladder: its rails' bottom (cross pieces) CLR over the receiver's far edge; ball centre RAIL_H + 6.46 over that
    lift = math.sqrt(R * R - (p["RAIL_GAP"] / 2) ** 2)
    d["rail_lift"] = lift
    u = max(p["RECV_AHEAD"], p["RECV_BEHIND"]) + abs(p["U_C"])            # a flat tray leaves the arc by u^2/2r
    d["ladder_bot_z"] = d["recv_z0"] + 3.0 + p["CLR"] + p["DIP"] + u * u / (2 * (p["PEND_L"] - d["recv_z0"]))
    d["ball_z"] = d["ladder_bot_z"] + p["RAIL_H"] + lift                    # ball centre on the push run (rig z)
    d["r_ball"] = p["PEND_L"] - d["ball_z"]                                 # its radius from the pivot
    d["arm_z"] = d["ball_z"] + R + p["RISE"] + 4.0                          # arm underside: over balls on the rise
    d["pin_z"] = d["ball_z"] - 2.0 + p["GATE_D"]                             # ring hangs to 2 under the ball centres
    th_min = math.asin(p["SWING_MIN"] / p["PEND_L"])
    d["x_end"] = p["U_C"] + p["END_FRAC"] * d["r_ball"] * math.sin(th_min)
    d["x_push0"] = d["x_end"] - p["RISE_LEN"] - p["PUSH_LEN"]
    d["x_dip"] = d["x_push0"] + (p["QUEUE"] - 0.5) * 2 * R
    d["wall_y"] = 2.63 - p["WALL_GAP"]
    return d


def track_center_z(x_world, p, d):
    """the ball centre's world height along the ladder (world z measured up from the pivot, so negative)"""
    rr = d["r_ball"]
    base = -math.sqrt(max(rr * rr - x_world * x_world, 1.0))              # concentric with the gate's foot
    rise = p["RISE"] * max(0.0, min(1.0, (x_world - (d["x_end"] - p["RISE_LEN"])) / p["RISE_LEN"])) ** 2
    dip = -p["DIP"] * max(0.0, 1 - abs(x_world - d["x_dip"]) / (p["QUEUE"] * R + 6))
    return base + rise + dip


def to_world(xr, zr, th, p):
    """rig (x, z from F's bottom) -> world (x, z from the pivot), rig turned th (rad, + = bottom toward +x)"""
    zz = zr - p["PEND_L"]
    return xr * math.cos(th) - zz * math.sin(th), xr * math.sin(th) + zz * math.cos(th)


def checks(p=P):
    """the rig's parts against the fixed ladder over every swing angle up to the maximum: receiver under the ladder,
    gate pin arm over it; and the timing/speeds of the hand-off"""
    d = derived(p)
    xs = np.linspace(d["x_push0"] - 40, d["x_end"], 200)
    lad_bot = [(x, track_center_z(x, p, d) - d["rail_lift"] - p["RAIL_H"]) for x in xs]
    lad_top = [(x, track_center_z(x, p, d) + R) for x in xs]               # balls on it
    th_max = math.asin(p["SWING_MAX"] / p["PEND_L"])
    worst_recv, worst_arm = 1e9, 1e9
    arm_z = d["arm_z"]                                                       # the gate arm's underside (rig z)
    for th in np.linspace(-th_max, th_max, 721):
        # receiver top surface near its far edge (rig z recv_z0 + 3), over x_rig in [-BEHIND, AHEAD]
        for xr in np.linspace(p["U_C"] - p["RECV_BEHIND"], p["U_C"] + p["RECV_AHEAD"], 23):
            xw, zw = to_world(xr, d["recv_z0"] + 3.0, th, p)
            if xs[0] <= xw <= xs[-1]:
                zl = np.interp(xw, [a for a, _ in lad_bot], [b for _, b in lad_bot])
                worst_recv = min(worst_recv, zl - zw)
            xw, zw = to_world(p["U_C"] + (xr - p["U_C"]) * 0.1, arm_z, th, p)
            if xs[0] <= xw <= xs[-1]:
                zt = np.interp(xw, [a for a, _ in lad_top], [b for _, b in lad_top])
                worst_arm = min(worst_arm, zw - zt)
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
    print(json.dumps({k: round(v, 2) for k, v in d.items() if not callable(v)}, indent=0))
    print(f"receiver under the ladder: worst gap {wr:.2f} mm (all swings to the maximum)")
    print(f"gate arm over the waiting balls: worst gap {wa:.2f} mm")
    for r in rows:
        print(f"{r[0]:10s} +-{r[1]:.0f}: gate at the end {r[2]:.0f} mm/s, past the end {r[3]:.2f} s")


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------- SCAD + scripted animation
def scad_text(p=P):
    d = derived(p)
    xs = np.linspace(d["x_push0"] - 60, d["x_end"], 80)
    top = [(x, track_center_z(x, p, d) - d["rail_lift"]) for x in xs]
    rail = top + [(x, z - p["RAIL_H"]) for x, z in top[::-1]]
    feed_xs = np.linspace(d["x_dip"] - 180, d["x_dip"], 30)
    fz0 = track_center_z(d["x_dip"], p, d) - d["rail_lift"] + 4
    feed = [(x, fz0 + (d["x_dip"] - x) * math.tan(math.radians(6))) for x in feed_xs]
    feed_poly = feed + [(x, z - 10) for x, z in feed[::-1]]
    yr0, yr1 = p["TRACK_Y"] - p["RAIL_GAP"] / 2, p["TRACK_Y"] + p["RAIL_GAP"] / 2
    yf = p["TRACK_Y"] - p["RAIL_GAP"] / 2 - 2 * R - 6
    pl = lambda pts: "[" + ",".join(f"[{x:.2f},{z:.2f}]" for x, z in pts) + "]"
    zf = lambda z: z - p["PEND_L"]                                           # rig z -> about the pivot
    L = [f"// entry pickup, generated by pickup.py. Do not edit.",
         "TH = 0; GATE = 0; BR = []; BF = []; HIDE_WALL = 1; $fn = 24;",
         f"R = {R}; PL = {p['PEND_L']}; T = {T};",
         "module xz(pts, y0, y1, c) { color(c) translate([0, y1, 0]) rotate([90, 0, 0]) linear_extrude(y1 - y0) polygon(pts); }",
         "module fixed() {",
         f"  xz({pl(rail)}, {yr0 - T / 2}, {yr0 + T / 2}, \"sienna\");",
         f"  xz({pl(rail)}, {yr1 - T / 2}, {yr1 + T / 2}, \"sienna\");",
         f"  for (x = [{xs[5]:.1f}, {xs[40]:.1f}, {xs[75]:.1f}]) color(\"saddlebrown\") translate([x - T / 2, {yr0 - 14:.2f}, "
         f"{track_center_z(xs[40], p, d) - d['rail_lift'] - p['RAIL_H']:.2f}]) cube([T, {yr1 - yr0 + 14 + T / 2:.2f}, 3]);",
         f"  xz([[{xs[0] - 10:.1f},{top[0][1] - 30:.1f}],[{xs[-1] + 10:.1f},{top[-1][1] - 30:.1f}],[{xs[-1] + 10:.1f},"
         f"{top[-1][1] + 15:.1f}],[{xs[0] - 10:.1f},{top[0][1] + 15:.1f}]], {yr0 - 14 - T:.2f}, {yr0 - 14:.2f}, \"peru\");",
         f"  xz({pl(feed_poly)}, {yf - 7:.2f}, {yf + 7:.2f}, \"burlywood\");",
         f"  if (!HIDE_WALL) color(\"tan\", 0.4) translate([-650, {d['wall_y'] - 5:.2f}, {zf(-40):.1f}]) cube([1300, 5, 260]);   // the wall",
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
         f"cube([{d['ch_x1'] - p['CH_X0'] + 10:.1f}, T, {d['arm_z'] + 12 - d['ramp_top_z'] + 15:.1f}]);",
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
         # gate arm (y-z plate) from the spine out over the track, with the ring's pin lug
         f"  color(\"olivedrab\") translate([{p['U_C'] - T / 2:.1f}, {p['TRACK_Y'] - 6:.2f}, {zf(d['arm_z']):.1f}]) "
         f"cube([T, {d['spine_y1'] - T - p['TRACK_Y'] + 6:.2f}, 12]);",
        # gate ring: hangs ACROSS the track (hoop in the y-z plane, its face toward the balls), pivoting on its top
        # wire (along y) under the arm; folded GATE deg (+ = its bottom swings up toward +x)
        f"  translate([{p['U_C']:.1f}, {p['TRACK_Y']:.2f}, {zf(d['pin_z']):.1f}]) rotate([0, -GATE, 0]) translate([0, 0, -{p['GATE_D'] / 2:.1f}]) "
        f"rotate([0, 90, 0]) color(\"darkorange\") rotate_extrude($fn = 40) translate([{p['GATE_D'] / 2:.1f}, 0]) circle(1.02, $fn = 10);",
         "  for (b = BR) color(\"deepskyblue\") translate(b) sphere(R);",
         "}",
         "rotate([0, -TH, 0]) rig();",
         "fixed();"]
    return "\n".join(L) + "\n", d


def anim_frames(p=P, n=40):
    """scripted balls over two swings (nominal, then the smallest working): QUEUE balls wait in the dip; the gate
    carries them along the push run and up the rise; past the end they drop onto the receiver and roll to its exit;
    after the gate has passed, the feed tips the next QUEUE balls into the dip"""
    d = derived(p)
    frames = []
    dip_balls = list(range(p["QUEUE"]))
    for amp, lab in ((p["SWING_NOM"], "nominal"), (p["SWING_MIN"], "smallest working")):
        th_a = math.asin(amp / p["PEND_L"])
        state = "wait"
        carried, t_recv = [], 0
        for i in range(n):
            ph = 2 * math.pi * i / n
            th = th_a * math.sin(ph)
            vel = math.cos(ph)
            gx, _ = to_world(p["U_C"], d["ball_z"], th, p)
            gate = 0.0
            bf, br = [], []
            if state == "wait":
                for k in range(p["QUEUE"]):
                    x = d["x_dip"] - (p["QUEUE"] - 1 - k) * 2 * R
                    if vel > 0 and gx + R >= x - 2 * R * (p["QUEUE"] - 1 - k) - 1:
                        state = "push"
                    bf.append((x, p["TRACK_Y"], track_center_z(x, p, d)))
                if vel < 0 and abs(gx - d["x_dip"]) < 3 * R:
                    gate = 70.0                                             # folding over them on the way back
            if state == "push":
                bf = []
                for k in range(p["QUEUE"]):
                    x = gx + R + 1 + k * 2 * R
                    if x > d["x_end"] + R:
                        state = "recv"
                    bf.append((min(x, d["x_end"] + R), p["TRACK_Y"], track_center_z(min(x, d["x_end"]), p, d)))
                if state == "recv":
                    bf, t_recv = [], i
            if state == "recv":
                k_t = i - t_recv
                for k in range(p["QUEUE"]):
                    yy = d["recv_y0"] + R + 2 + min(1.0, k_t / 5) * (d["recv_exit_y"] - d["recv_y0"] - 2 * R - 4)
                    zz = d["recv_z0"] + 3 + R - (yy - d["recv_y0"]) * math.tan(math.radians(p["RECV_SLOPE"]))
                    br.append((p["U_C"] + 20 + k * 2 * R, yy, zz - p["PEND_L"]))
                if k_t > 8:
                    state = "refill"
            if state == "refill" and vel < 0 and gx < d["x_dip"] - 3 * R:
                state = "wait"
            frames.append(dict(th=math.degrees(th), gate=gate, bf=bf, br=br, label=f"{lab} swing +-{amp:.0f} mm",
                               state=state))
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
        dr.text((8, 6), f"entry pickup (fixed ladder + rig C-frame: gate ring above, receiver under): {f['label']}, "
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
