// Top exit to a fixed back track, concept (2026-12-21). All mm.
// Frame: pivot at the origin, its axis along Y; X along the swing; Y toward the viewer (+) / plywood (-); Z up.
// The rig turns about Y, so every point on it keeps its Y: the exit tray's mouth slides along a FLAT fixed wall
// (a plane of constant Y) and only lets balls out where the wall stops, at the +X end of the swing.
TH = 0;            // rig angle, deg (+ = bottom toward +X)
S = 0;             // M's slide along F, mm (+ up)
R_MOUTH = 200;     // pivot to the tray mouth (ASSUMED until measured)
EDGE_X = 25;       // the wall stops here (world X): the mouth fully clears it from the smallest working swing up
BALLS_RIG = [];    // [[x, y, z]] in rig coordinates
BALLS_FIX = [];    // [[x, y, z]] in frame coordinates
HIDE_BAR = 0;      // top view: hide the top cross bar over the mouth
$fn = 24;
R = 19.05 / 2;
Y0 = -20;          // lift y -> frame Y (F walls face the plywood at Y -22.6)
MOUTH_Y = -60;     // the tray's mouth plane; the wall's rig-side face is 1 mm beyond it
WALL_Y = MOUTH_Y - 1;

module beam(x0, x1, y0, y1, z0, z1, c) { color(c) translate([x0, y0, z0]) cube([x1 - x0, y1 - y0, z1 - z0]); }

module rig() {
    rotate([0, -TH, 0]) {
        // F: two 2040s, their walls on the plywood side; M between them, sliding
        for (sx = [-1, 1]) beam(sx > 0 ? 44 : -64, sx > 0 ? 64 : -44, Y0 + 2.63, Y0 + 42.63, -1050, -110, "silver");
        translate([0, 0, S]) beam(-10, 10, Y0 - 10, Y0 + 30, -1040, -150, "lightgray");
        for (sx = [-1, 1]) beam(sx > 0 ? 6 : -64, sx > 0 ? 64 : -6, Y0 - 2.63, Y0 + 2.63, -1050, -110, "burlywood");
        translate([0, 0, S]) beam(-48, 48, Y0 + 30, Y0 + 35.26, -1040, -150, "tan");
        if (!HIDE_BAR) beam(-100, 100, Y0 - 10, Y0 + 50, -110, -70, "silver");         // top cross bar
        // exit tray: both lanes' top exits drop onto it; floor falls to the rig's centre line and toward the plywood
        color("peru") {
            hull() { translate([-45, Y0 - 3, -R_MOUTH + 8]) cube([90, 2, 2]);
                     translate([-11, MOUTH_Y, -R_MOUTH - 4]) cube([22, 2, 2]); }
            for (sx = [-1, 1]) hull() { translate([sx * 46 - 1, Y0 - 3, -R_MOUTH + 8]) cube([2, 2, 25]);
                                        translate([sx * 12 - 1, MOUTH_Y, -R_MOUTH - 4]) cube([2, 2, 25]); }
        }
        for (b = BALLS_RIG) color("steelblue") translate(b) sphere(R);
    }
}

module fixed() {
    // the flat wall: covers every place the mouth goes except beyond EDGE_X
    color("sienna", 0.85) translate([-170, WALL_Y - 3, -R_MOUTH - 40]) cube([170 + EDGE_X, 3, 60]);
    // back track: starts at the wall's edge, floor 3 below the mouth at the edge, falling along +X
    color("saddlebrown") hull() {
        translate([EDGE_X, WALL_Y - 26, -R_MOUTH - 8]) cube([1, 26, 3]);
        translate([EDGE_X + 260, WALL_Y - 26, -R_MOUTH - 8 - 260 * tan(6)]) cube([1, 26, 3]);
    }
    color("saddlebrown") hull() {                                                      // its far wall (plywood side)
        translate([EDGE_X, WALL_Y - 29, -R_MOUTH - 8]) cube([1, 3, 25]);
        translate([EDGE_X + 260, WALL_Y - 29, -R_MOUTH - 8 - 260 * tan(6)]) cube([1, 3, 25]);
    }
    for (b = BALLS_FIX) color("royalblue") translate(b) sphere(R);
    color("dimgray") rotate([90, 0, 0]) cylinder(d = 8, h = 120, center = true);           // pivot shaft
}

rig();
fixed();
