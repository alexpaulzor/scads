// The bottom of the lift rig as Claude understands it (2026-12-13), to plan the entry around. Every dimension marked
// "CHECK" is a guess: correct it and re-render. Rig frame (it hangs turned 45 deg to the swing; that's ignored here):
//   x across the rig (lanes at x = +-20), y through the layers (-y = M's keeper side, where the entry goes), z up from
//   the bottom of the cross beam.
// Names as Alex uses them now: F = the two 1 m side beams (fixed to the rig, standing on the cross beam);
// M = the sliding centre spine (its double keeper with the centre-spine holes is on its -y face).
// Layers (from the section confirmed for pendulum_bottom.py, names swapped to today's):
//   M keeper  (71.8 wide)  on M's -y face          y -12.63 .. -10
//   F sieves  (46 wide)    on F's -y faces         y  -2.63 ..   0    holes at x +-20
//   M sieve   (71.8 wide)  on M's +y face          y  10    ..  12.63 holes at x +-20
//   F keeper  (100 wide)   on F's +y faces         y  20    ..  22.63
//
//   python3 marbles/clock/rig_bottom_render.py     -> marbles/views/rig_bottom.png (3 views)

s = 0;                      // M's position in its stroke, -17 .. +17 (0 = mid)
show_keeper_m = true;       // false: hide M's keeper to see the sieves and balls behind it

T = 2.63; BALL = 19.05; HOLE = 21.2; PITCH = 30;
SHOW_H = 260;               // how much of the rig to draw (z)

// ---- the cross beam F stands on (CHECK: length, which way it runs, where it sits in y)
XB_L = 200;                 // "20 cm or so"
XB_Y = 10;                  // its centreline in y (under F's beams, y 0..20)
// ---- the rig's pivot pillow blocks on top of the cross beam (CHECK: x positions, how they're turned)
PIV_X = [-80, 80];
PIV_ROT = 45;               // bearing / shaft direction, degrees about z from +x (the pendulum axis, 45 deg to the rig)
PIV_SHAFT = 70;             // 8 mm shaft length through each
// ---- F (side beams)
F_X = 40;                   // centres at x = +-40, y 0..20
F_Z0 = 20;                  // standing on the cross beam
// ---- M (spine) and its stroke
M_Z0 = 45;                  // M's bottom end at mid-stroke (CHECK)
STROKE = 34;
// ---- the pillow block at M's bottom, on its keeper (-y) face (CHECK: height, which way the shaft points, its length)
MKP_Z = M_Z0 + 15;          // bore centre, at mid-stroke
MKP_ROT = 45;               // the bearing turned in its housing: shaft direction, degrees about z from +x
MKP_SHAFT_IN = 10;          // shaft sticking out on the +x side of the bearing... (along its own axis)
MKP_SHAFT_OUT = 50;         // ...and on the -x side
// ---- sieve holes (CHECK: heights)
F_HOLE0 = 60;               // F sieves' lowest hole centre
M_HOLE0 = F_HOLE0 + 15;     // M sieve's lowest hole centre at mid-stroke (half a pitch up)
M_KEEP_Z0 = M_Z0;           // M keeper's bottom edge (moves with M)

module ext(len) difference() {                                    // 2020 along +z, from z 0
    translate([-10, -10, 0]) cube([20, 20, len]);
    for (r = [0, 90, 180, 270]) rotate([0, 0, r]) translate([7, -3, -1]) cube([4, 6, len + 2]);
}
module plate_xz(x0, x1, y0, z0, z1, holes = [], col = "tan", a = 1)
    color(col, a) difference() {
        translate([x0, y0, z0]) cube([x1 - x0, T, z1 - z0]);
        for (h = holes) translate([h[0], y0 - 1, h[1]]) rotate([-90, 0, 0]) cylinder(d = HOLE, h = T + 2, $fn = 48);
    }
// KP08: base on a face, bore 15 off it. Drawn with its base on the plane y = 0 facing -y, bore along x, then placed.
module kp08(shaft_rot = 0, sin_ = 10, sout = 50) {
    color("#555") difference() {
        union() { translate([-27.5, -5, -7]) cube([55, 5, 14]); translate([0, -15, 0]) rotate([0, 90, 0]) cylinder(d = 26, h = 13, center = true, $fn = 32); }
        translate([0, -15, 0]) rotate([0, 90, 0]) cylinder(d = 9, h = 20, center = true, $fn = 16);
        for (x = [-21, 21]) translate([x, 1, 0]) rotate([90, 0, 0]) cylinder(d = 5, h = 8, $fn = 12);
    }
    color("silver") translate([0, -15, 0]) rotate([0, 0, shaft_rot]) translate([-sout, 0, 0]) rotate([0, 90, 0]) cylinder(d = 8, h = sin_ + sout, $fn = 16);
}

// cross beam + pivot blocks
color("#222") translate([-XB_L / 2, XB_Y, 10]) rotate([0, 90, 0]) ext(XB_L);
for (x = PIV_X) translate([x, XB_Y, 20]) rotate([0, 0, 0]) {
    color("#555") translate([-6.5, -27.5, 0]) cube([13, 55, 28]);
    color("silver") translate([0, 0, 15]) rotate([0, 0, PIV_ROT]) rotate([0, 90, 0]) translate([0, 0, -PIV_SHAFT / 2]) cylinder(d = 8, h = PIV_SHAFT, $fn = 16);
}
// F: side beams, their sieves (-y) and keeper (+y)
for (sx = [-1, 1]) color("#bbb") translate([sx * F_X, 10, F_Z0]) ext(SHOW_H - F_Z0);
for (sx = [-1, 1]) plate_xz(sx > 0 ? 4 : -50, sx > 0 ? 50 : -4, -T, F_Z0, SHOW_H,
                            [for (k = [0 : 6]) [sx * 20, F_HOLE0 + PITCH * k]], "wheat");
plate_xz(-50, 50, 20, F_Z0 + 30, SHOW_H, [], "LightCyan", 0.35);
// M: spine, sieve (+y), keeper (-y), its pillow block, all moving by s
translate([0, 0, s]) {
    color("#ddd") translate([0, 0, M_Z0]) ext(SHOW_H - M_Z0);
    plate_xz(-35.9, 35.9, 10, M_Z0, SHOW_H, [for (k = [0 : 6], x = [-20, 20]) [x, M_HOLE0 + PITCH * k]], "tan");
    if (show_keeper_m) plate_xz(-35.9, 35.9, -10 - T, M_KEEP_Z0 + 30, SHOW_H, [], "burlywood", 0.9);
    translate([0, -10 - (show_keeper_m ? 0 : 0), MKP_Z]) kp08(MKP_ROT, MKP_SHAFT_IN, MKP_SHAFT_OUT);
}
// balls in F's holes (the column), one at the bottom
for (x = [-20, 20], k = [0 : 5]) color("LightSteelBlue") translate([x, 5, F_HOLE0 + PITCH * k]) sphere(d = BALL, $fn = 24);
echo(str("M bottom at z ", M_Z0 + s, ", M pillow block bore at z ", MKP_Z + s, " (M at ", s, ")"));
