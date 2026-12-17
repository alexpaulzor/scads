// Pawl lift test section (2026-12-17 concept): two lanes, M (centre) moving against F (the two sides).
// Numbers come from pawl_lift_geom.py (pawl_lift_params.scad); this file only draws.
//
//   y: front (-) .. back (+). M's three plates on M's front face; F's three liners between the F beams behind M,
//   on F's backing (on F's back faces). Lanes: the 20 gaps between M's side faces and F's inner faces, x = +-20.
//   Every ball leans on M's front plates; pawls reach past its centre: M's from the front at |x| 26.5, F's from the
//   back at |x| 13.5. Entry floor + ramp from the back, under F's liners; exit at the top over a shelf at the back.
include <pawl_lift_params.scad>

s = -STROKE / 2;          // M's position in its stroke (-STROKE/2 lowest .. +STROKE/2 highest)
EX = 0;                   // explode 0..1
CUT = "none";             // "none" | "x+" (drop x > LANE_X: see F's pawls) | "x-" (drop x < LANE_X: see M's) | "z" (drop above Z_CUT)
Z_CUT = 64;
GHOST_M = false;          // M's plates drawn see-through
SHOW_BALLS = true;
ONLY = "all";             // "all" | "cart_m" / "cart_f" (one pawl, its pin and pieces of its three layers, for close-ups)
HIDE_FR = false;          // hide the right F beam (side views into the right lane)
HIDE_MPAWLS = false;
$fn = 40;

NK = 4;                   // M pawls k = 0..3; F pawls at 30, 60, 90; entry at 0; exit over 120
F_TIPS = [30, 60, 90];
M_Z0 = -28; M_Z1 = 118;   // M plates' extent (at s = 0)
M_W = 71.8;               // M plates' width (the old double keeper width)
F_Z0 = 20; F_Z1 = 110;    // F liners / backing extent
F_LW = 59.6;              // liners' width (between the F beams)
ENTRY_ZC = 6;             // a waiting ball's centre on the entry floor
FLOOR_A = 8;              // entry floor slope (deg)
SHELF_Z = 118;
C_M = ["#f6bd60", "#f4a261", "#e9965a"]; C_MPAWL = "#e76f51";
C_F = ["#a9d6e5", "#8ecae6", "#76b8d6"]; C_FB = "#219ebc"; C_FPAWL = "#126782";
C_PIN = "#444"; C_BALL = "#c8c8c8"; C_AL = "#b8bcc2"; C_RAMP = "#b5838d"; C_EXIT = "#6d597a"; C_BOLT = "#264653";

function ex(v) = v * EX;
function m_tip(k) = k * P + M_B + s;
function m_pin(k) = m_tip(k) - TIP_UP;
function f_pin(i) = F_TIPS[i] - TIP_UP;

module ext2020(z0, z1) { // 2020 with its four slots, drawn simply
    difference() {
        translate([-10, -10, z0]) cube([20, 20, z1 - z0]);
        for (r = [0, 90, 180, 270]) rotate([0, 0, r]) translate([7, -3, z0 - 1]) cube([4, 6, z1 - z0 + 2]);
    }
}

module pawl2d(a) {
    difference() {
        rotate(a) hull() { circle(HUB_R); translate([ARM, 0]) circle(TIP_R); }
        circle(d = PIN_D + 0.25);
    }
}

// a pawl, its pin at (x, y_pin, z_pin); sgn +1: M's (reaches +y), -1: F's (reaches -y)
module pawl(x, y_pin, z_pin, sgn, a = A0, col = C_MPAWL) {
    color(col) translate([x, y_pin, z_pin])
        multmatrix([[0, 0, 1, 0], [sgn, 0, 0, 0], [0, 1, 0, 0]]) linear_extrude(T, center = true) pawl2d(a);
    color(C_PIN) translate([x - 6, y_pin, z_pin]) rotate([0, 90, 0]) cylinder(d = PIN_D, h = 12, $fn = 16);
}

// one plate layer (xz), y from y0 (thickness T toward +y), with pawl slots; layer = "face" | "pin" | "back"
module layer(x0, x1, z0, z1, y0, pawls, layer, bolts = [], m3 = []) {
    sl = layer == "face" ? SLOT_FACE : layer == "pin" ? SLOT_PIN : SLOT_BACK;
    difference() {
        translate([x0, y0, z0]) cube([x1 - x0, T, z1 - z0]);
        for (p = pawls) {     // p = [x, z_pin]
            lo = layer == "face" ? STOP_V : sl[0] - 0.4;
            translate([p[0] - T / 2 - 0.25, y0 - 1, p[1] + lo]) cube([T + 0.5, T + 2, sl[1] + 0.4 - lo]);
            if (layer == "pin") translate([p[0] - 6.2, y0 - 1, p[1] - 1.15]) cube([12.4, T + 2, 2.3]);
        }
        for (b = bolts) translate([b[0], y0 - 1, b[1]]) rotate([-90, 0, 0]) cylinder(d = 5.2, h = T + 2);
        for (b = m3) translate([b[0], y0 - 1, b[1]]) rotate([-90, 0, 0]) cylinder(d = 3.2, h = T + 2);
    }
}

module bolt5(x, y, z, dir = -1) { color(C_BOLT) translate([x, y, z]) rotate([dir < 0 ? 90 : -90, 0, 0]) cylinder(d = 9.5, h = 2.75); }

// ---------------- M (moves with s)
M_BOLTS = [[0, -12], [0, 48], [0, 108]];
module m_side() {
    pw = [for (k = [0 : NK - 1]) for (sx = [-1, 1]) [sx * (LANE_X + M_PAWL_DX), m_pin(k) - s]];
    translate([0, 0, s]) {
        if (ONLY == "all") color(C_AL) ext2020(-45, 150);
        names = ["face", "pin", "back"];
        for (i = [0 : 2]) {
            y0 = M_FACE_Y - (i + 1) * T;
            translate([0, -ex(18 * (i + 1)), 0])
                if (GHOST_M) %layer(-M_W / 2, M_W / 2, M_Z0, M_Z1, y0, pw, names[i], M_BOLTS);
                else color(C_M[i]) layer(-M_W / 2, M_W / 2, M_Z0, M_Z1, y0, pw, names[i], M_BOLTS);
        }
        if (!GHOST_M) for (b = M_BOLTS) translate([0, -ex(60), 0]) bolt5(b[0], M_FACE_Y - 3 * T, b[1]);
    }
    if (!HIDE_MPAWLS) for (k = [0 : NK - 1]) for (sx = [-1, 1])
        translate([0, -ex(40), 0]) pawl(sx * (LANE_X + M_PAWL_DX), M_PIN_Y, m_pin(k), 1, A0, C_MPAWL);
}

// ---------------- F (fixed)
F_BOLTS = [for (sx = [-1, 1]) for (z = [30, 70, 104]) [sx * 40, z]];
F_M3 = [for (sx = [-1, 1]) for (z = [42, 72, 102]) [sx * 24, z]];
module f_side() {
    for (sx = [-1, 1]) if (!(HIDE_FR && sx > 0)) color(C_AL) translate([sx * 40, 10, 0]) ext2020(-30, 165);
    pw = [for (i = [0 : 2]) for (sx = [-1, 1]) [sx * (LANE_X + F_PAWL_DX), f_pin(i)]];
    names = ["face", "pin", "back"];
    for (i = [0 : 2]) translate([0, ex(18 * (i + 1)), 0])
        color(C_F[i]) layer(-F_LW / 2, F_LW / 2, F_Z0, F_Z1, F_FACE_Y + i * T, pw, names[i], [], F_M3);
    translate([0, ex(72), 0]) color(C_FB) layer(-50, 50, F_Z0, F_Z1, 20, [], "face", F_BOLTS, F_M3);
    for (b = F_BOLTS) translate([0, ex(90), 0]) bolt5(b[0], 20 + T, b[1], 1);
    for (b = F_M3) translate([0, ex(90), 0]) color(C_BOLT) translate([b[0], 20 + T, b[1]]) rotate([-90, 0, 0]) cylinder(d = 5.5, h = 2.4, $fn = 6);
    for (i = [0 : 2]) for (sx = [-1, 1])
        translate([0, ex(40), 0]) pawl(sx * (LANE_X + F_PAWL_DX), F_PIN_Y, f_pin(i), -1, A0, C_FPAWL);
}

// ---------------- entry: floor + ramp from the back (under F's liners), one per lane; fences
module entry() {
    z_at = function(y) ENTRY_ZC - R + (y - BALL_Y) * tan(FLOOR_A);
    for (sx = [-1, 1]) translate([0, ex(30), -ex(30)]) {
        color(C_RAMP) translate([0, BALL_Y, z_at(BALL_Y)]) rotate([FLOOR_A, 0, 0]) translate([0, 0, -T])
            linear_extrude(T) polygon(sx > 0 ?
                [[11, -9.5 - BALL_Y], [24.6, -9.5 - BALL_Y], [24.6, 4.5 - BALL_Y], [29.6, 4.5 - BALL_Y], [29.6, 75], [11, 75]] :
                [[-11, -9.5 - BALL_Y], [-24.6, -9.5 - BALL_Y], [-24.6, 4.5 - BALL_Y], [-29.6, 4.5 - BALL_Y], [-29.6, 75], [-11, 75]]);
        // fences behind M (inner) and behind the F beam (outer)
        color(C_RAMP) for (f = [[sx * 10.5 - (sx > 0 ? T : 0), 11], [sx * 29.6 + (sx > 0 ? 0 : -T), 21]])
            translate([f[0], f[1], z_at(f[1]) - 4]) cube([T, 75 - f[1], 26]);
    }
    // the 1515 crossbeam the ramps lie on
    translate([0, ex(30), -ex(30)]) color("#e76f51") translate([-40, 55, z_at(62.5) - T - 15]) cube([80, 15, 15]);
}

// ---------------- exit: shelf at the back (over F's liners), deflector ribs (lean the top ball back), bridge
module exit_parts() {
    translate([0, ex(20), ex(40)]) {
        for (sx = [-1, 1]) color(C_EXIT) translate([0, 9.6, SHELF_Z]) rotate([-7, 0, 0]) translate([sx > 0 ? 10.5 : -29.6, 0, -T]) cube([19.1, 60, T]);
        // deflector: ribs (yz) hanging from the bridge; lower edge 45 deg, front low
        for (sx = [-1, 1]) for (rx = [13, 20, 23.5]) color(C_EXIT) translate([sx * rx - T / 2, 0, 0])
            rotate([90, 0, 90]) linear_extrude(T) polygon([[-9.5, 135], [8, 152.5], [8, 168], [-9.5, 168]]);
        // bridge: on the F beams' tops, a window for M
        color(C_EXIT) translate([0, 0, 168]) linear_extrude(T) difference() {
            translate([-50, -12]) square([100, 32]);
            translate([-11.5, -11.5]) square([23, 23]);
        }
    }
}

module balls() {
    zs = s <= 0 ? [ENTRY_ZC, F_TIPS[0] + ZC_F, F_TIPS[1] + ZC_F, F_TIPS[2] + ZC_F]
                : [for (k = [0 : NK - 1]) m_tip(k) + ZC_M];
    for (sx = [-1, 1]) for (z = zs) color(C_BALL) translate([sx * LANE_X, BALL_Y, z]) sphere(R, $fn = 48);
}

module all() {
    m_side();
    if (ONLY == "all") { f_side(); entry(); exit_parts(); if (SHOW_BALLS) balls(); }
}

module cut() {
    if (CUT == "x+") intersection() { children(); translate([-200, -200, -200]) cube([200 + LANE_X, 400, 600]); }
    else if (CUT == "x-") intersection() { children(); translate([LANE_X, -200, -200]) cube([200, 400, 600]); }
    else if (CUT == "z") intersection() { children(); translate([-200, -200, -200]) cube([400, 400, 200 + Z_CUT]); }
    else children();
}

// close-ups: one pawl (lane x +20, M's pawl k = 1 / F's pawl at 60) and 25 x 40 pieces of its three layers
module cartridge(side) {
    px = side == "M" ? LANE_X + M_PAWL_DX : LANE_X + F_PAWL_DX;
    zp = side == "M" ? m_pin(1) : f_pin(1);
    sgn = side == "M" ? -1 : 1;
    names = ["face", "pin", "back"];
    cols = side == "M" ? C_M : C_F;
    for (i = [0 : 2]) {
        y0 = side == "M" ? M_FACE_Y - (i + 1) * T : F_FACE_Y + i * T;
        translate([0, sgn * 14 * (i + 1), 0]) color(cols[i]) layer(px - 12, px + 12, zp - 12, zp + 26, y0, [[px, zp]], names[i]);
    }
    translate([0, -sgn * 10, 0]) pawl(px, side == "M" ? M_PIN_Y : F_PIN_Y, zp, side == "M" ? 1 : -1, A0, side == "M" ? C_MPAWL : C_FPAWL);
}

if (ONLY == "cart_m") cartridge("M");
else if (ONLY == "cart_f") cartridge("F");
else cut() all();
