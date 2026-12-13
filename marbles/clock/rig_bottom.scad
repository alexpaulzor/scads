// The bottom of the lift rig (2026-12-13, v2), to plan the entry around. Guesses are marked CHECK.
// Rig frame (the rig hangs turned 45 deg to the swing; the pendulum itself is not drawn):
//   x across (lanes at x = +-20), y through the layers (-y = M's keeper side), z up, z = 0 at M's BOTTOM AT MID-STROKE.
// Names: F = the two 1 m side beams (fixed to the rig); M = the sliding centre spine.
// Layers (section confirmed for pendulum_bottom.py, today's names):
//   M keeper (71.8)  on M's -y face  y -12.63 .. -10      F sieves (46)  on F's -y faces  y -2.63 .. 0   holes at x +-20
//   M sieve (71.8)   on M's +y face  y  10 .. 12.63       F keeper (100) on F's +y faces  y 20 .. 22.63
// M's bottom: a new CENTRE KEEPER section (one hole pair, the rest solid) with a KP08 bolted through it into M's -y
// slot, its base turned so both bolts go into M, the bottoms of M, the keeper section and the KP08 flush. The KP08's
// bearing is swivelled so its 8 mm shaft runs parallel to the pendulum axis (45 deg in this frame), out toward -x -y,
// to the SK8 at the foot of the centre lift link (the static drive link).
// Sieve phasing (M hole k at F hole k + 15 + s): the ball loads into M's lowest hole (z 15 at mid-stroke) when M is
// lowest, rides up 34 and hops into F's hole at z 30, so F's sieve needs no hole below 30.
//
//   python3 marbles/clock/rig_bottom_render.py     -> marbles/views/rig_bottom.png

s = 0;                      // M's position in its stroke, -17 .. +17 (0 = mid)
show_keeper_m = true;       // false: hide M's keeper (and centre section) to see behind it
show_sweep = true;          // ghosts of the KP08 / shaft / SK8 / link over M's stroke and the swing
cut_z = 1e3;                // draw only below this z (for a plan view)

T = 2.63; BALL = 19.05; HOLE = 21.2; PITCH = 30; STROKE = 34;
SHOW_H = 230;
LINK_TILT = 16.52;          // the link turns this much either way vs the rig over the swing (380 / 380, 1055 SK8s, +-300)

// ---- cross beam that F stands on (CHECK)
XB_L = 200;
XB_Y = 10;                  // its centreline (y); 20 puts its -y face at y 10, so M can pass below its top
XB_TOP = -22;               // its top (F stands on it); M's bottom reaches -17
// ---- F
F_X = 40;
F_HOLE0 = 30;               // F sieves' lowest hole (see phasing above)
// ---- M's bottom hardware
CK_L = 90;                  // centre keeper section length (3 positions; the plain M keeper continues above it)
KP_L = 55; KP_J = 42; KP_A = 13; KP_H = 29; KP_H1 = 15; KP_BASE = 5;   // KP08: length, bolt spacing, width, height, bore height, base
KP_SIDE = -1;               // +1: the KP08 on M's +y face (through M's sieve), shaft out toward +x +y past a slot in F's
                            // keeper, M's keeper side left clear for the entry; -1: on M's keeper side (the old layout)
SHAFT_ROT = KP_SIDE > 0 ? 45 : 225;   // shaft direction out of the bearing, degrees about z from +x
SPACER = 0;                 // M5 spacers between M's keeper section and the KP08 (KP_SIDE -1): clearance for the left drop pocket
FK_SLOT_W = KP_A + 4;       // F keeper's centre slot (for KP_SIDE +1): width, and up to the KP08's top at M highest + 3
SHAFT_OUT = 80;             // from the bore centre to its outer end (CHECK)
SHAFT_IN = 8;
SK8_D = 70;                 // SK8 centre along the shaft from the bore centre (CHECK)
LINK_SIDE = 1;               // which side of the shaft the link's SK8 base faces (+1 / -1) (CHECK)
LINK_H = 160;               // how much of the link to draw

// ---- ENTRY (v1, fixed to F): an elevated slanted floor above everything M carries, two drop pockets, two landings
show_entry = true;
YK = -10 - T;               // M keeper's outer face
POCKET = 20;                // pocket depth in front of the keeper: the floor's low edge stops this far out
Y_EDGE = YK - POCKET;
FLOOR_ANG = 30;
Z_LOW = KP_L + STROKE / 2 + 3 + T / cos(FLOOR_ANG) + 0.4;   // floor top at its low edge: its underside clears the KP08 top at M highest by 3
FLOOR_RUN = 30;             // floor / beams along the slope (the left beam must stay clear of the link's swing)
LANE_IN = 10; LANE_OUT = 30.2;   // lane walls (|x|): 20.2 wide, centred on the holes at +-20; inner walls clear the KP08 (6.5) by 0.87
WALL_IN_Y = YK - 13.4;      // the inner pocket walls stop here (clear of the shaft)
LAND_ANG = 10;              // landings tilt this much down toward the keeper
LAND_Z0 = 15 - STROKE / 2 - BALL / 2;   // landing top at the keeper: a ball on it is centred on the hole with M lowest
module ext(len) difference() {
    translate([-10, -10, 0]) cube([20, 20, len]);
    for (r = [0, 90, 180, 270]) rotate([0, 0, r]) translate([7, -3, -1]) cube([4, 6, len + 2]);
}
module plate_xz(x0, x1, y0, z0, z1, holes = [], m5 = [], col = "tan", a = 1)
    color(col, a) difference() {
        translate([x0, y0, z0]) cube([x1 - x0, T, z1 - z0]);
        for (h = holes) translate([h[0], y0 - 1, h[1]]) rotate([-90, 0, 0]) cylinder(d = HOLE, h = T + 2, $fn = 48);
        for (h = m5) translate([h[0], y0 - 1, h[1]]) rotate([-90, 0, 0]) cylinder(d = 5, h = T + 2, $fn = 16);
    }
FACE = KP_SIDE > 0 ? 10 + T : -10 - T;          // the face the KP08 base sits on (over the sieve or the keeper section)
SP = KP_SIDE < 0 ? SPACER : 0;
BORE = [0, FACE + KP_SIDE * (SP + KP_H1), KP_L / 2];   // KP08 bore centre (M at mid-stroke), M-relative
FK_SLOT_TOP = KP_L + STROKE / 2 + 3;
SDIR = [cos(SHAFT_ROT), sin(SHAFT_ROT), 0];
SK8_C = BORE + SK8_D * SDIR;
LPERP = LINK_SIDE * [-SDIR[1], SDIR[0], 0];     // horizontal, square to the shaft: where the link sits beside the SK8
// KP08 on M's -y face over the centre keeper: base 55 along z (both bolts into M), bore along x 15 off the base
module kp08() {
    color("#555") difference() {
        union() {
            translate([-KP_A / 2, KP_SIDE > 0 ? FACE : FACE - SP - KP_BASE, 0]) cube([KP_A, KP_BASE, KP_L]);
            translate(BORE) rotate([0, 90, 0]) cylinder(d = 2 * (KP_H - KP_H1), h = KP_A, center = true, $fn = 32);
            translate([-KP_A / 2, KP_SIDE > 0 ? FACE + KP_BASE - 0.1 : BORE[1], BORE[2] - 10]) cube([KP_A, KP_H1 - KP_BASE + 0.1, 20]);
        }
        translate(BORE) rotate([0, 90, 0]) cylinder(d = 9, h = 20, center = true, $fn = 16);
    }
    if (SP > 0) color("gold") for (z = [(KP_L - KP_J) / 2, (KP_L + KP_J) / 2]) translate([0, FACE, z]) rotate([90, 0, 0]) cylinder(d = 8, h = SP, $fn = 6);
}
module shaft() color("silver") translate(BORE) rotate([0, 0, SHAFT_ROT]) translate([-SHAFT_IN, 0, 0]) rotate([0, 90, 0]) cylinder(d = 8, h = SHAFT_IN + SHAFT_OUT, $fn = 16);
// SK8 clamping the shaft; its base on the link's face; the link (2020) beside it, turned by tilt (deg) in the swing plane
module sk8_link(tilt = 0) translate(SK8_C) rotate([0, 0, SHAFT_ROT]) rotate([-LINK_SIDE * tilt, 0, 0]) {
    color("#ccc") translate([-7, -21, -12.8]) rotate([0, 0, 0]) translate([0, 0, 0]) cube([14, 42, 32.8]) ;
    color("#2f6690") translate([0, LINK_SIDE * 30, 0]) ext(LINK_H);
}
module m_hardware(tilt = 0) { kp08(); shaft(); sk8_link(tilt); }

module entry() {
    fz = function (y) Z_LOW + (Y_EDGE - y) * tan(FLOOR_ANG);       // floor top
    ye = Y_EDGE - FLOOR_RUN * cos(FLOOR_ANG);
    // floor plate (under the beams) and the beams + centre divider on it, all along the slope
    for (spec = [[-50, 50, -T, "sandybrown"], [-50, -30, 20, "#222"], [30, 50, 20, "#222"], [-LANE_IN, LANE_IN, 20, "#444"]])
        color(spec[3]) translate([spec[0], Y_EDGE, Z_LOW]) rotate([-FLOOR_ANG, 0, 0]) translate([0, -FLOOR_RUN, min(0, spec[2])])
            cube([spec[1] - spec[0], FLOOR_RUN, abs(spec[2])]);
    for (sx = [-1, 1]) {
        // pocket walls (fixed to F via the floor): outer full depth, inner short of the shaft
        color("wheat") translate([sx > 0 ? LANE_OUT : -LANE_OUT - T, Y_EDGE, LAND_Z0 - 4]) cube([T, YK - 1 - Y_EDGE, Z_LOW - 3 - LAND_Z0 + 4]);
        color("wheat") translate([sx > 0 ? LANE_IN - T : -LANE_IN, WALL_IN_Y, LAND_Z0 - 4]) cube([T, YK - 1 - WALL_IN_Y, Z_LOW - 3 - LAND_Z0 + 4]);
        // landing, tilted down toward the keeper
        color("peru") translate([sx > 0 ? LANE_IN : -LANE_OUT, YK - 1, LAND_Z0]) rotate([-LAND_ANG, 0, 0]) translate([0, -POCKET + 1, -T])
            cube([LANE_OUT - LANE_IN, POCKET - 1, T]);
        // a ball on the floor's edge and one on the landing
        color("LightSteelBlue") translate([sx * 20, Y_EDGE - 6, Z_LOW + BALL / 2 + 2]) sphere(d = BALL, $fn = 24);
        color("SteelBlue") translate([sx * 20, YK - 1 - BALL / 2, LAND_Z0 + BALL / 2 + 0.3]) sphere(d = BALL, $fn = 24);
    }
}

intersection() {
    union() {
        if (show_entry) entry();
        // cross beam
        color("#222") translate([-XB_L / 2, XB_Y, XB_TOP - 10]) rotate([0, 90, 0]) ext(XB_L);
        // F
        for (sx = [-1, 1]) color("#bbb") translate([sx * F_X, 10, XB_TOP]) ext(SHOW_H - XB_TOP);
        for (sx = [-1, 1]) plate_xz(sx > 0 ? 4 : -50, sx > 0 ? 50 : -4, -T, XB_TOP, SHOW_H,
                                    [for (k = [0 : 6]) [sx * 20, F_HOLE0 + PITCH * k]], [], "wheat");
        if (KP_SIDE > 0) color("LightCyan", 0.35) difference() {               // F keeper with the centre slot
            translate([-50, 20, XB_TOP]) cube([100, T, SHOW_H - XB_TOP]);
            translate([-FK_SLOT_W / 2, 19, XB_TOP - 1]) cube([FK_SLOT_W, T + 2, FK_SLOT_TOP - XB_TOP + 1]);
        } else plate_xz(-50, 50, 20, XB_TOP, SHOW_H, [], [], "LightCyan", 0.35);
        // M, moving by s
        translate([0, 0, s]) {
            color("#ddd") ext(SHOW_H);
            plate_xz(-35.9, 35.9, 10, 0, SHOW_H, [for (k = [0 : 6], x = [-20, 20]) [x, 15 + PITCH * k]],
                     KP_SIDE > 0 ? [[0, (KP_L - KP_J) / 2], [0, (KP_L + KP_J) / 2]] : [], "tan");
            if (show_keeper_m) {
                plate_xz(-35.9, 35.9, -10 - T, 0, CK_L, [[-20, 15], [20, 15]],
                         KP_SIDE > 0 ? [] : [[0, (KP_L - KP_J) / 2], [0, (KP_L + KP_J) / 2]], "peru");
                plate_xz(-35.9, 35.9, -10 - T, CK_L, SHOW_H, [], [], "burlywood", 0.9);
            }
            m_hardware(0);
        }
        // the column: balls in F's holes; the loaded ball in M's lowest hole
        for (x = [-20, 20], k = [0 : 5]) color("LightSteelBlue") translate([x, 5, F_HOLE0 + PITCH * k]) sphere(d = BALL, $fn = 24);
        for (x = [-20, 20]) color("SteelBlue") translate([x, 5, 15 + s]) sphere(d = BALL, $fn = 24);
        if (KP_SIDE < 0) for (x = [-20, 20]) color("LimeGreen", 0.25) translate([x, -10 - T - BALL / 2 - 1, -12]) cylinder(d = BALL, h = 110, $fn = 32);   // drop pockets
        if (show_sweep) for (ss = [-STROKE / 2, STROKE / 2], tl = [-LINK_TILT, LINK_TILT]) translate([0, 0, ss]) color("Crimson", 0.18) m_hardware(tl);
    }
    translate([-500, -500, -500]) cube([1000, 1000, 500 + cut_z]);
}
echo(str("entry: floor low edge top z ", Z_LOW, " at y ", Y_EDGE, ", far end z ", Z_LOW + FLOOR_RUN * sin(FLOOR_ANG),
         " at y ", Y_EDGE - FLOOR_RUN * cos(FLOOR_ANG), "; landing top at the keeper z ", LAND_Z0, "; drop (ball centre) ",
         Z_LOW + BALL / 2 - (LAND_Z0 + BALL / 2)));
echo(str("KP08 bore z ", BORE[2], " (", BORE[2] - STROKE / 2, " .. ", BORE[2] + STROKE / 2, " over the stroke), shaft sweeps z ",
         BORE[2] - STROKE / 2 - 4, " .. ", BORE[2] + STROKE / 2 + 4, "; SK8 centre at x ", SK8_C[0], " y ", SK8_C[1],
         "; KP08 reaches y ", FACE + KP_SIDE * (SP + KP_H), " (spacers ", SP, ")", "; F keeper slot ", FK_SLOT_W, " wide up to z ", FK_SLOT_TOP, "; M keeper entry holes at z 15 (", 15 - STROKE / 2, " with M lowest)"));
