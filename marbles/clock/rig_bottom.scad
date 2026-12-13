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
show_sweep = true;
show_rig = true;            // false: hide F, M, the keepers and the cross beam (exploded parts views)
show_link = true;          // ghosts of the KP08 / shaft / SK8 / link over M's stroke and the swing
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
SPACER = 5;                 // M5 spacers between M's keeper section and the KP08 (KP_SIDE -1): clearance for the left drop pocket
FK_SLOT_W = KP_A + 4;       // F keeper's centre slot (for KP_SIDE +1): width, and up to the KP08's top at M highest + 3
SHAFT_OUT = 80;             // from the bore centre to its outer end (CHECK)
SHAFT_IN = KP_A / 2;        // shaft ends flush with the bearing's back face...
SHAFT_PLATE = [12, 3];      // ...with a flat plate on its end: diameter (CHECK), thickness
SK8_D = 70;                 // SK8 centre along the shaft from the bore centre (CHECK)
LINK_SIDE = 1;               // which side of the shaft the link's SK8 base faces (+1 / -1) (CHECK)
LINK_H = 160;               // how much of the link to draw

// ---- ENTRY (v2, fixed to F): balls queue on a RIGHT floor level with the KP08's top when M is down; the right pocket
// fills first (drop hole in the floor over it); the overflow crosses LEFT over the gap the KP08 rises through (open only
// when M is down: when M is up the KP08 stands in the gap) and drops into an enclosed LEFT pocket. Both pockets end in a
// landing at their hole. Open above the KP08 (a ball caught on it is lifted and rolls off).
show_entry = true;
YK = -10 - T;               // M keeper's outer face
GAP_X = KP_A / 2 + 1.5;     // the crossing gap's half-width (KP08 13 wide + 1.5 each side)
LANE_IN = 10; LANE_OUT = 30.2;   // lane walls (|x|): 20.2 wide on the holes at +-20; inner walls clear the KP08 by 0.87
POCKET = 20;                // pocket depth (y) in front of the keeper
Z_Q = KP_L - STROKE / 2 + 0.5;   // right floor top at the crossing: level with the KP08's top when M is down (+0.5)
// RIGHT floor support: a short 2020 RAIL inside the right side plate (in line with F, x 30..50), sloped Q_TILT_Y (down
// toward the keeper; side plate pivot hole near the keeper + an arc slot at its far end into the rail's side slot). The
// floor bolts FLAT onto the rail's top slot through slots running across (x), so it can be set to overhang the rail's
// OUTER face by R2_OV: that edge bears on the side plate above the rail, so tightening the side bolt pulls the rail's
// bottom edge against the plate and props a triangle open at its top: rail + floor roll down toward the crossing by
// Q_TILT_X = atan(R2_OV / 20) (1.75 -> 5 deg, 2.63 -> 7.5 deg).
Q_TILT_Y = 8;
Q_TILT_X = 5;
R2_OV = 20 * tan(Q_TILT_X); // floor overhang past the rail's outer face for that roll
R2_Y0 = POCKET + T + 1;     // rail starts this far out from y0 (clear of the right pocket's far wall)
R2_L = 50;                  // rail length (a stock 50)
Q_DEPTH = R2_Y0 + R2_L + 1; // right floor reaches this far out from the keeper
FL_SLOT = 6;                // floor slots: +- this across (x) about the rail's top slot
R2_ARC = 4;                 // side plate arc slot: +- this many degrees of slope
FENCE_H = 30;               // gap / far fences stand this far above the right floor's top surface
// rail frame (inside the sloped frame): origin on the rail's outer bottom edge (the pivot line on the side plate),
// rolled Q_TILT_X; rail x -20..0, z 0..20; floor x R2_XL..R2_OV, z 20..20+T
R2_XL = (GAP_X - 50 + (20 + T) * sin(Q_TILT_X)) / cos(Q_TILT_X);   // floor's inner edge, top corner at x GAP_X
R2_ZP = -(R2_XL * sin(Q_TILT_X) + (20 + T) * cos(Q_TILT_X));       // pivot line z (sloped frame; floor's top inner edge = 0)
function rfx(xg) = (xg - 50 + (20 + T / 2) * sin(Q_TILT_X)) / cos(Q_TILT_X);   // a sloped-frame x on the floor -> rail frame x
SIDE_TOP = (R2_OV - R2_XL) * sin(Q_TILT_X) + Q_DEPTH * sin(Q_TILT_Y) + FENCE_H;   // side plate top over Z_Q
R2_PIV = [50, -R2_Y0 - 10, R2_ZP + 10];                 // side plate pivot hole into the rail's side slot (sloped frame)
LAND_ANG = 10;
LAND_Z0 = 15 - STROKE / 2 - BALL / 2;   // landing top at the keeper: a ball on it is centred on its hole with M lowest
YP0 = YK - 1;               // the left post's front face (1 off the moving keeper); its back face 20 further out
POST_Z0 = LAND_Z0 - 6; POST_Z1 = POST_Z0 + 100;   // the left post's ends (a stock 100)
// RIGHT pocket: a 2020 POST mirroring the left one (x 30..50, a stock 50), its top just under the floor; its -x face is
// the lane's outer wall; the right back wall bolts to its back face; the floor rests on its top by the keeper
RP_Z1 = Z_Q + (30 - GAP_X) * tan(Q_TILT_X) - T / cos(Q_TILT_X) - 0.5; RP_Z0 = RP_Z1 - 50;
explode = 0;                // 0 .. 1: pull the entry's parts apart
module ex(v) translate(explode * v) children();
BW_NOTCH = 4;               // back wall: notch this far in from the KP08-side wall
KW_NOTCH = 7;               // KP08-side wall: notch this far in from the back wall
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
NOTCH_Z = BORE[2] + STROKE / 2 + 4 + 3;      // walls notched below this where the shaft sweeps (its top + 3)
FK_SLOT_TOP = KP_L + STROKE / 2 + 3;
SDIR = [cos(SHAFT_ROT), sin(SHAFT_ROT), 0];
RW_NOTCH_Y = BORE[1] - (SHAFT_IN + SHAFT_PLATE[1]) * SDIR[1] + SHAFT_PLATE[0] / 2 + 2;   // right inner wall notched to here (y)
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
module shaft() color("silver") translate(BORE) rotate([0, 0, SHAFT_ROT]) translate([-SHAFT_IN, 0, 0]) rotate([0, 90, 0]) {
    cylinder(d = 8, h = SHAFT_IN + SHAFT_OUT, $fn = 16);
    translate([0, 0, -SHAFT_PLATE[1]]) cylinder(d = SHAFT_PLATE[0], h = SHAFT_PLATE[1], $fn = 24);
}
// SK8 clamping the shaft; its base on the link's face; the link (2020) beside it, turned by tilt (deg) in the swing plane
module sk8_link(tilt = 0) translate(SK8_C) rotate([0, 0, SHAFT_ROT]) rotate([-LINK_SIDE * tilt, 0, 0]) {
    color("#ccc") translate([-7, -21, -12.8]) rotate([0, 0, 0]) translate([0, 0, 0]) cube([14, 42, 32.8]) ;
    if (show_link) color("#2f6690") translate([0, LINK_SIDE * 30, 0]) ext(LINK_H);
}
module m_hardware(tilt = 0) { kp08(); shaft(); sk8_link(tilt); }

module entry() {
    y0 = YK - 1;                                         // everything fixed stops 1 off the moving keeper
    // ===== RIGHT: side plate, sloped rail, floor (rolled by its overhang on the plate), fences, post, pocket walls, landing
    // floor + rail + fences, in the sloped frame (Y tilt) at the floor's inner edge by the keeper
    translate([0, y0, Z_Q]) rotate([-Q_TILT_Y, 0, 0]) {
        translate([50, 0, R2_ZP]) rotate([0, -Q_TILT_X, 0]) {           // rail frame: rolled about the rail's outer bottom edge
            ex([25, 0, -10]) color("#222") translate([-10, -R2_Y0, 10]) rotate([90, 0, 0]) ext(R2_L);
            // floor, flat on the rail, overhanging its outer face by R2_OV; open over the right pocket (the inner wall's
            // top is the crossing lip there); slots across over the rail's top slot
            ex([0, 0, 45]) color("sandybrown") translate([R2_XL, -Q_DEPTH, 20]) difference() {
                cube([R2_OV - R2_XL, Q_DEPTH, T]);
                translate([-1, Q_DEPTH - POCKET, -1]) cube([rfx(LANE_OUT) - R2_XL + 1, POCKET + 1, T + 2]);
                for (yy = [Q_DEPTH - R2_Y0 - 12, Q_DEPTH - R2_Y0 - R2_L + 12]) hull() for (du = [-FL_SLOT, FL_SLOT])
                    translate([-10 - R2_XL + du, yy, -1]) cylinder(d = 5, h = T + 2, $fn = 16);
            }
            ex([0, -30, 80]) color("wheat", 0.8) translate([R2_XL, -Q_DEPTH - T, 20]) cube([R2_OV - R2_XL, T, T + FENCE_H]);   // far fence
        }
        // gap fence beyond the crossing window: VERTICAL (x GAP_X .. +T) so it can't lean into the KP08's path
        ex([-20, 0, 80]) color("wheat") translate([GAP_X, -Q_DEPTH, -T - 1]) cube([T, Q_DEPTH - POCKET - 2, T + 1 + FENCE_H]);
    }
    // right side plate on F's +x outer face: 2 bolts into F's slot (y 10), 2 into the post, the pivot hole + arc slot into the rail
    ex([60, 0, 0]) color("BurlyWood") difference() {
        translate([50, y0 - Q_DEPTH - 5, RP_Z0]) cube([T, Q_DEPTH + 5 - y0 + 20, Z_Q + SIDE_TOP - RP_Z0]);
        for (z = [RP_Z0 + 10, RP_Z1 - 10]) translate([51, 10, z]) rotate([0, 90, 0]) cylinder(d = 5, h = 20, center = true, $fn = 16);
        for (z = [RP_Z0 + 10, RP_Z1 - 10]) translate([51, YP0 - 10, z]) rotate([0, 90, 0]) cylinder(d = 5, h = 20, center = true, $fn = 16);
        translate([0, y0, Z_Q]) rotate([-Q_TILT_Y, 0, 0]) translate([49, 0, 0]) {
            translate([0, R2_PIV[1], R2_PIV[2]]) rotate([0, 90, 0]) cylinder(d = 5, h = T + 2, $fn = 16);
            for (a = [-R2_ARC : 1 : R2_ARC - 1]) hull() for (b = [a, a + 1])
                translate([0, R2_PIV[1], R2_PIV[2]]) rotate([b, 0, 0]) translate([0, -(R2_L - 20), 0]) rotate([0, 90, 0]) cylinder(d = 5, h = T + 2, $fn = 16);
        }
    }
    // right post (2020 x 50)
    ex([0, 0, 0]) color("#222") translate([30, YP0 - 20, RP_Z0]) cube([20, 20, 50]);
    // right back wall: bolted to the post's back face, from the inner wall to x 50, landing to the floor
    ex([0, -45, 0]) color("wheat") difference() {
        translate([LANE_IN - T, YP0 - 20 - T, LAND_Z0 - 4]) cube([50 - LANE_IN + T, T, RP_Z1 - LAND_Z0 + 4]);
        for (z = [RP_Z0 + 10, RP_Z1 - 10]) translate([40, YP0 - 20 - T - 1, z]) rotate([-90, 0, 0]) cylinder(d = 5, h = T + 2, $fn = 16);
    }
    // right inner wall: its top is the crossing lip (floor level); notched where the shaft's end plate sweeps
    ex([-30, 0, 0]) color("wheat") difference() {
        translate([LANE_IN - T, YP0 - 20, LAND_Z0 - 4]) cube([T, 20 + (y0 - YP0) + 1, Z_Q - LAND_Z0 + 4]);
        translate([LANE_IN - T - 1, YP0 - 20 - 1, LAND_Z0 - 5]) cube([T + 2, RW_NOTCH_Y - (YP0 - 20) + 1, NOTCH_Z - LAND_Z0 + 5]);
    }
    // ===== LEFT: side plate, post (2020 x 100), back wall, KP08-side wall, landing
    ex([0, 0, 0]) color("#222") translate([-50, YP0 - 20, POST_Z0]) cube([20, 20, POST_Z1 - POST_Z0]);
    ex([-60, 0, 0]) color("BurlyWood") difference() {
        translate([-50 - T, YP0 - 20, POST_Z0]) cube([T, 20 - (YP0 - 20) + 0.1, POST_Z1 - POST_Z0]);
        for (yy = [10, YP0 - 10], z = [POST_Z0 + 10, POST_Z1 - 10]) translate([-51, yy, z]) rotate([0, 90, 0]) cylinder(d = 5, h = 20, center = true, $fn = 16);
    }
    ex([0, -45, 0]) color("wheat") difference() {
        translate([-50, YP0 - 20 - T, LAND_Z0 - 4]) cube([50 - LANE_IN + T, T, POST_Z1 - LAND_Z0 + 4]);
        translate([-LANE_IN - BW_NOTCH, YP0 - 20 - T - 1, LAND_Z0 - 5]) cube([BW_NOTCH + T + 1, T + 2, NOTCH_Z - LAND_Z0 + 5]);
        for (z = [POST_Z0 + 10, POST_Z1 - 10]) translate([-40, YP0 - 20 - T - 1, z]) rotate([-90, 0, 0]) cylinder(d = 5, h = T + 2, $fn = 16);
    }
    ex([30, 0, 0]) color("wheat") difference() {
        translate([-LANE_IN, YP0 - 20, LAND_Z0 - 4]) cube([T, 20 + (y0 - YP0) + 1, Z_Q - 0.5 - LAND_Z0 + 4]);
        translate([-LANE_IN - 1, YP0 - 20 - 1, LAND_Z0 - 5]) cube([T + 2, KW_NOTCH + 1, NOTCH_Z - LAND_Z0 + 5]);
    }
    // landings (the only "floor" on the left: the crossing ball falls straight into the enclosed left pocket)
    for (sx = [-1, 1]) ex([0, 0, -45]) color("peru") translate([sx > 0 ? LANE_IN : -LANE_OUT, y0, LAND_Z0]) rotate([-LAND_ANG, 0, 0])
        translate([0, -POCKET, -T]) cube([LANE_OUT - LANE_IN, POCKET, T]);
    // balls: queued on the right floor, stacked in the right pocket, one crossing, one on the left landing
    if (explode == 0) for (q = [[20, y0 - BALL / 2 - 0.3, LAND_Z0 + BALL / 2 + 0.3], [20, y0 - BALL / 2 - 0.3, LAND_Z0 + 1.5 * BALL + 0.3],
              [36, y0 - POCKET - 14, Z_Q + BALL / 2 + 3], [24, y0 - POCKET - 22, Z_Q + BALL / 2 + 4.5], [0, y0 - BALL / 2 - 0.5, Z_Q + 6],
              [-20, y0 - BALL / 2 - 0.3, LAND_Z0 + BALL / 2 + 0.3]])
        color("LightSteelBlue") translate(q) sphere(d = BALL, $fn = 24);
}

intersection() {
    union() {
        if (show_entry) entry();
        if (show_rig) {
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
        } else translate([0, 0, s]) m_hardware(0);
        if (show_rig) {
        // the column: balls in F's holes; the loaded ball in M's lowest hole
        for (x = [-20, 20], k = [0 : 5]) color("LightSteelBlue") translate([x, 5, F_HOLE0 + PITCH * k]) sphere(d = BALL, $fn = 24);
        for (x = [-20, 20]) color("SteelBlue") translate([x, 5, 15 + s]) sphere(d = BALL, $fn = 24);
        if (KP_SIDE < 0) for (x = [-20, 20]) color("LimeGreen", 0.25) translate([x, -10 - T - BALL / 2 - 1, -12]) cylinder(d = BALL, h = 110, $fn = 32);   // drop pockets
        }
        if (show_sweep) for (ss = [-STROKE / 2, STROKE / 2], tl = [-LINK_TILT, LINK_TILT]) translate([0, 0, ss]) color("Crimson", 0.18) m_hardware(tl);
    }
    translate([-500, -500, -500]) cube([1000, 1000, 500 + cut_z]);
}
echo(str("entry v2: right floor top z ", Z_Q, " at the crossing (KP08 top with M down ", KP_L - STROKE / 2, ", M up ", KP_L + STROKE / 2,
         "); crossing gap +-", GAP_X, "; landings z ", LAND_Z0, " at the keeper; drop from the floor ", Z_Q - LAND_Z0, " (ball centre)"));
echo(str("KP08 bore z ", BORE[2], " (", BORE[2] - STROKE / 2, " .. ", BORE[2] + STROKE / 2, " over the stroke), shaft sweeps z ",
         BORE[2] - STROKE / 2 - 4, " .. ", BORE[2] + STROKE / 2 + 4, "; SK8 centre at x ", SK8_C[0], " y ", SK8_C[1],
         "; KP08 reaches y ", FACE + KP_SIDE * (SP + KP_H), " (spacers ", SP, ")", "; F keeper slot ", FK_SLOT_W, " wide up to z ", FK_SLOT_TOP, "; right floor roll ", Q_TILT_X, " from a ", R2_OV, " overhang past the rail; right inner wall notched to y ", RW_NOTCH_Y, "; M keeper entry holes at z 15 (", 15 - STROKE / 2, " with M lowest)"));
