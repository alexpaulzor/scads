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

ENTRY = "v3";               // "v3" (the split feeder) | "v4" (A-up, BOTTOM_LOADING.md)
s = 0;                      // M's position in its stroke, -17 .. +17 (0 = mid)
tilt = 0;                   // the link's tilt vs the rig (deg, +-LINK_TILT over the swing)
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
CK_L = ENTRY == "v4" ? 110 : 90;   // centre keeper section's top (the plain M keeper continues above it)
CK_Z0 = 15 - PITCH;         // ...and its bottom: solid, one hole pitch below its hole pair (z 15), i.e. 15 below M's bottom
TNUT_L = 10;                // M5 2020 T-nut length
CK_SLOT = 1.5;              // KP08 upper bolt: a slot +- this along M (z) for the bolt spacing
CK_HOLE_UP = 2.5;           // v4: the centre keeper's entry holes run this much taller upward
CK_HOLE_W = 23.2;           // v4: and this wide (lateral tolerance ±2.07 instead of ±1.07)
KP_L = 55; KP_J = 42; KP_A = 13; KP_H = 29; KP_H1 = 15; KP_BASE = 5;   // KP08: length, bolt spacing, width, height, bore height, base
// ENTRY: "v3" = the split feeder around the KP08 (cut 12-14); "v4" = A-up (BOTTOM_LOADING.md): the KP08 bolted KP_UP
// higher on M, one straight two-lane floor under it on a rolled 1515 x 100 crossbeam
KP_UP = ENTRY == "v4" ? 30 : 0;   // KP08 raised on M's slot (v4): its base clears the entry's centre ridge at the deepest stroke
KP_Z0 = TNUT_L / 2 - (KP_L - KP_J) / 2 + KP_UP;   // KP08 base bottom (M-relative); v3: its lower T-nut flush with M's bottom
KP_BOLTS = [KP_Z0 + (KP_L - KP_J) / 2, KP_Z0 + (KP_L + KP_J) / 2];   // KP08 bolt heights (M-relative)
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
// KEEPER LAYERS: M's keeper (and its centre section) as 1 or 2 layers of ply3. With 2, M's keeper face is T further out,
// the KP08 (same spacers) and the whole entry sit T further out too: the side plates' holes into F are slots F_SLOT long
// toward F, so the SAME cut parts fit either way (single: bolt at the slot's front end; double: T along it).
KEEPER_LAYERS = 1;
KT = KEEPER_LAYERS * T;     // keeper thickness
DY = -(KEEPER_LAYERS - 1) * T;   // the entry's shift (y) from its single-layer position
F_SLOT = 3.5;               // side plates' slots into F: this much longer than the hole, toward F
RELIEF = 24;                // a 2nd layer's marble holes (relief): keeps the full ~19 deg passing angle of one layer
YK = -10 - KT;              // M keeper's outer face
GAP_X = KP_A / 2 + 1.5;     // the crossing gap's half-width (KP08 13 wide + 1.5 each side)
LANE_IN = 10; LANE_OUT = 30;     // lane walls (|x|): 20 wide on the holes at +-20 (the posts' faces); inner walls clear the KP08 by 0.87
POCKET = 20;                // pocket depth (y) in front of the keeper
Z_Q = KP_Z0 + KP_L - STROKE / 2 + 0.5;   // right floor top at the crossing: level with the KP08's top when M is down (+0.5)
// RIGHT floor support: a 1515 x 50 RAIL against the inside of the right side plate (x 35..50), sloped Q_TILT_Y (down
// toward the keeper; M3 through the side plate's pivot hole near the keeper + an arc slot at its far end into the rail's
// side slot). The floor bolts FLAT onto the rail's top slot (M3, through slots running across), set to overhang the
// rail's OUTER face by R2_OV: that edge bears on the side plate above the rail, so tightening the side screws pulls the
// rail's bottom edge against the plate and props a triangle open at its top: rail + floor roll down toward the crossing
// by Q_TILT_X = atan(R2_OV / RH).
RH = 15;                    // rail height (1515)
Q_TILT_Y = 8;
Q_TILT_X = 5;
R2_OV = RH * tan(Q_TILT_X); // floor overhang past the rail's outer face for that roll
R2_Y0 = POCKET + T + 1;     // rail starts this far out from y0 (clear of the right back wall)
R2_L = 50;                  // rail length (a stock 50)
FB_L = 50;                  // fence beams (1515 x 50)
Q_DEPTH = POCKET + 5 + FB_L + 15;   // floor depth: crossing window, then the gap fence beam (50), then the far fence beam (15)
FL_SLOT = 3;                // floor slots: +- this across (x) about the rail's top slot (overhang 0 .. 3 -> roll 0 .. 11 deg)
R2_ARC = 4;                 // side plate arc slot: +- this many degrees of slope
FENCE_H = 30;               // side plate stands this far above the floor's highest corner
GF_IN = T + 0.3;            // gap fence beam (under the floor): this far in from the floor's inner edge, room for the gap wall
GW_X = GAP_X + 0.1;         // gap wall panel (vertical, in the floor's notch): its inner face x (sloped frame)
GW_SCREW_Y = [-40, -65];    // gap wall screws (sloped-frame y): out past the KP08 (it reaches y -46.6), heads face it
// rail frame (inside the sloped frame): origin on the rail's outer bottom edge (the pivot line on the side plate),
// rolled Q_TILT_X; rail x -15..0, z 0..15; floor x R2_XL..R2_OV, z RH..RH+T
R2_XL = (GAP_X - 50 + (RH + T) * sin(Q_TILT_X)) / cos(Q_TILT_X);   // floor's inner edge, top corner at x GAP_X
R2_ZP = -(R2_XL * sin(Q_TILT_X) + (RH + T) * cos(Q_TILT_X));       // pivot line z (sloped frame; floor's top inner edge = 0)
function rfx(xg) = (xg - 50 + (RH + T / 2) * sin(Q_TILT_X)) / cos(Q_TILT_X);   // a sloped-frame x on the floor -> rail frame x
SIDE_TOP = (R2_OV - R2_XL) * sin(Q_TILT_X) + Q_DEPTH * sin(Q_TILT_Y) + FENCE_H;   // side plate top over Z_Q
R2_PIV = [50, -R2_Y0 - 10, R2_ZP + RH / 2];             // side plate pivot hole into the rail's side slot (sloped frame)
LAND_ANG = 10;
LAND_Z0 = 15 - STROKE / 2 - BALL / 2;   // landing top at the keeper: a ball on it is centred on its hole with M lowest
// LANDING PEGS: the ball's landing is an M5 x 15 screwed into each post's inner-face slot (x +-30, the slot at the post's
// centre y), left standing out into the lane; its top at LAND_Z0, so a ball on it is centred on M's hole with M lowest.
// (Alternative: an L bracket on the post face as a shelf.)
PEG_L = 15; PEG_IN = 6;     // screw length; how much of it is inside the slot (lip + T-nut)
PEG_Z = LAND_Z0 - 9.5 / 2;  // peg axis height: the ball rests on the screw head (9.5 dia), its top at LAND_Z0
YP0 = YK - 1;               // the posts' front faces (1 off the moving keeper); back faces 20 further out
POST_Z0 = -25; POST_Z1 = POST_Z0 + 100;   // left post (2020 x 100): its slot reaches below the landing peg
// right post (2020 x 100) under the floor's keeper end; its -x face is the lane wall; the floor rests on its top
RP_Z1 = Z_Q + (30 - GAP_X) * tan(Q_TILT_X) - T / cos(Q_TILT_X) - 0.5; RP_Z0 = RP_Z1 - 100;
SP_Z0 = XB_TOP;             // side plates' bottom (on the black cross beam's top)
BW_Z0 = LAND_Z0 - 6;        // back walls' bottom edge: below the landing peg, so a ball can't roll out under
explode = 0;                // 0 .. 1: pull the entry's parts apart
module ex(v) translate(explode * v) children();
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
FACE = KP_SIDE > 0 ? 10 + T : -10 - KT;          // the face the KP08 base sits on (over the sieve or the keeper section)
SP = KP_SIDE < 0 ? SPACER : 0;
BORE = [0, FACE + KP_SIDE * (SP + KP_H1), KP_Z0 + KP_L / 2];   // KP08 bore centre (M at mid-stroke), M-relative
BW_NOTCH = 4;                                 // left back wall stops this far short of x -10 (the shaft sweeps by)
NOTCH_Z = BORE[2] + STROKE / 2 + 4 + 3;      // walls notched below this where the shaft sweeps (its top + 3)...
NOTCH_Z0 = BORE[2] - STROKE / 2 - max(4, SHAFT_PLATE[0] / 2) - 3;   // ...and above this (its bottom - 3): the corners join below
FK_SLOT_TOP = KP_Z0 + KP_L + STROKE / 2 + 3;
SDIR = [cos(SHAFT_ROT), sin(SHAFT_ROT), 0];
RW_NOTCH_Y = BORE[1] - (SHAFT_IN + SHAFT_PLATE[1]) * SDIR[1] + SHAFT_PLATE[0] / 2 + 2;   // right inner wall notched to here (y)
SK8_C = BORE + SK8_D * SDIR;
LPERP = LINK_SIDE * [-SDIR[1], SDIR[0], 0];     // horizontal, square to the shaft: where the link sits beside the SK8
// KP08 on M's -y face over the centre keeper: base 55 along z (both bolts into M), bore along x 15 off the base
module kp08() {
    color("#555") difference() {
        union() {
            translate([-KP_A / 2, KP_SIDE > 0 ? FACE : FACE - SP - KP_BASE, KP_Z0]) cube([KP_A, KP_BASE, KP_L]);
            translate(BORE) rotate([0, 90, 0]) cylinder(d = 2 * (KP_H - KP_H1), h = KP_A, center = true, $fn = 32);
            translate([-KP_A / 2, KP_SIDE > 0 ? FACE + KP_BASE - 0.1 : BORE[1], BORE[2] - 10]) cube([KP_A, KP_H1 - KP_BASE + 0.1, 20]);
        }
        translate(BORE) rotate([0, 90, 0]) cylinder(d = 9, h = 20, center = true, $fn = 16);
    }
    if (SP > 0) color("gold") for (z = KP_BOLTS) translate([0, FACE, z]) rotate([90, 0, 0]) cylinder(d = 8, h = SP, $fn = 6);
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

// ---- part-type colours (legend in the renders)
C_2020 = "#2a9d8f";  C_1515 = "#e76f51";  C_SIDE = "#e9c46a";  C_BACK = "#8ab17d";  C_FLOOR = "#b5838d";
C_CK = "#f4a3c0";  C_WALL = "#a8dadc";  C_BRKT = "#6d597a";  C_M5 = "#264653";    C_M3 = "#9aa5b1";    C_NUT5 = "#c9a227"; C_NUT3 = "#ffd166";
// ---- extrusions
module ext15(len) difference() {
    translate([-7.5, -7.5, 0]) cube([15, 15, len]);
    for (r = [0, 90, 180, 270]) rotate([0, 0, r]) translate([4.5, -1.7, -1]) cube([3.1, 3.4, len + 2]);
}
// ---- fasteners: P on the host beam's face, n out of the beam through the plate (thickness tp), sl along the beam's
// slot. m 5: M5 button head (ISO 7380, 9.5 x 2.75) + 2020 T-nut; m 3: M3 button head (5.7 x 1.65) + 1515 T-nut.
// nut = false: the screw goes into the beam's END thread. Exploded: the screw flies out past the plate (Ep), the T-nut
// sits just off the beam (Eb), a dashed line shows the path.
module orient(P, n, sl) multmatrix([[cross(sl, n)[0], sl[0], n[0], P[0]], [cross(sl, n)[1], sl[1], n[1], P[1]],
                                    [cross(sl, n)[2], sl[2], n[2], P[2]], [0, 0, 0, 1]]) children();
module fst(P, n, sl, Ep = [0, 0, 0], Eb = [0, 0, 0], m = 3, L = 8, tp = T, nut = true) {
    hd = m == 5 ? [9.5, 2.75] : [5.7, 1.65];
    translate(explode * (Ep + 25 * n)) orient(P, n, sl) color(m == 5 ? C_M5 : C_M3) {
        translate([0, 0, tp]) cylinder(d = hd[0], h = hd[1], $fn = 20);
        translate([0, 0, tp - L]) cylinder(d = m, h = L, $fn = 12);
    }
    if (nut) translate(explode * (Eb + 9 * n)) orient(P, n, sl) color(m == 5 ? C_NUT5 : C_NUT3)
        if (m == 5) translate([-3, -5, -4.5]) cube([6, 10, 3.5]); else translate([-2, -3.5, -3.2]) cube([4, 7, 2.5]);
    if (explode > 0) color("#d62828") {
        A = P + explode * (Ep + 25 * n) + (tp - L) * n;
        H = P + explode * Ep + tp / 2 * n;
        B = P + explode * (Eb + (nut ? 9 : 0) * n) - (nut ? 3 : 0) * n;
        dashed(A, H); dashed(H, B);
    }
}
// a screw in a beam's END thread with its head captured in another beam's slot: P on the slotted beam's face, n into
// the threaded beam; Et: the threaded beam's explode vector
module fst_slot(P, n, sl, Et = [0, 0, 0], Eh = [0, 0, 0]) {
    translate(explode * Et) orient(P, n, sl) color(C_M3) {
        translate([0, 0, -3.5]) cylinder(d = 5.7, h = 1.65, $fn = 20);
        translate([0, 0, -2]) cylinder(d = 3, h = 10, $fn = 12);
    }
    if (explode > 0) color("#d62828") dashed(P + explode * Et - 2 * n, P + explode * Eh);
}
module dashed(a, b, dash = 2.5, gap = 2, d = 0.7) {
    L = norm(b - a);
    if (L > 0.01) for (t = [0 : dash + gap : L]) hull() {
        translate(a + (b - a) * t / L) sphere(d = d, $fn = 6);
        translate(a + (b - a) * min(t + dash, L) / L) sphere(d = d, $fn = 6);
    }
}
// L bracket (1515): corner at the origin, one leg up +z on the plane x = 0..-3... drawn as two 15-wide legs:
// leg A along -x (lies on z -3..0), leg B along -z (lies on x -3..0)... both in the frame given
module lbracket() color(C_BRKT) difference() {
    union() { translate([-17, -7.5, -3]) cube([17, 15, 3]); translate([-3, -7.5, -17]) cube([3, 15, 17]); }
    translate([-10, 0, -4]) cylinder(d = 3.4, h = 5, $fn = 12);
    translate([-4, 0, -10]) rotate([0, 90, 0]) cylinder(d = 3.4, h = 5, $fn = 12);
}
module SF() translate([0, YK - 1, Z_Q]) rotate([-Q_TILT_Y, 0, 0]) children();         // sloped frame (right floor)
module RF() translate([50, 0, R2_ZP]) rotate([0, -Q_TILT_X, 0]) children();          // rail frame, inside SF
module LF() translate([0, YK - 1, LAND_Z0]) rotate([-LAND_ANG, 0, 0]) children();     // landing frame (top of the landing beams = z 0)
FLOOR_SLOTS_Y = [-R2_Y0 - 12, -R2_Y0 - R2_L + 12];                                    // floor slots (y in SF / RF)
GF_X0 = R2_XL + GF_IN;                                                               // gap fence beam's inner side (RF x)
FF_Y0 = -Q_DEPTH;                                                                    // far fence beam's outer side (RF y)
// ---- the ply parts (assembled position)
FL_TRIM = 0.5;              // floor's keeper edge trimmed back: its high outer corner leans 0.34 toward the keeper (slope + roll)
module floor_rf() translate([R2_XL, -Q_DEPTH, RH]) difference() {
        cube([R2_OV - R2_XL, Q_DEPTH - FL_TRIM, T]);
        translate([-1, Q_DEPTH - POCKET, -1]) cube([rfx(LANE_OUT) - R2_XL + 1, POCKET + 1, T + 2]);
        for (yy = FLOOR_SLOTS_Y) hull() for (du = [-FL_SLOT, FL_SLOT])
            translate([-7.5 - R2_XL + du, Q_DEPTH + yy, -1]) cylinder(d = 3, h = T + 2, $fn = 16);
        for (h = [[GF_IN + 7.5, 15 + FB_L - 12], [GF_IN + 7.5, 15 + 12], [10, 7.5], [35, 7.5]])
            translate([h[0], h[1], -1]) cylinder(d = 3, h = T + 2, $fn = 12);
        translate([-1, -1, -1]) cube([GF_IN + 1, Q_DEPTH - POCKET + 2, T + 2]);   // notch for the gap wall (through to the pocket opening)
    }
// fence WALLS: small ply panels screwed to the side slots of the fence beams under the floor, standing FENCE_H above it
module gap_wall_sf() difference() {                    // sloped frame, vertical
    translate([GW_X, -Q_DEPTH, -RH - T - 3]) cube([T, Q_DEPTH - POCKET - 5, RH + T + 3 + FENCE_H]);
    for (yy = GW_SCREW_Y) translate([GW_X - 1, yy, -T - 7.5]) rotate([0, 90, 0]) cylinder(d = 3, h = T + 2, $fn = 12);
    // notch at its far bottom corner for the far fence beam passing under the floor (+0.5 all round)
    RF() translate([-FB_L - 0.5, FF_Y0 - 0.5, -0.5]) cube([FB_L + 1, 15 + 1, RH + 0.5]);
}
module far_wall_rf() difference() {                    // rail frame, on the far beam's outer face
    translate([R2_XL, FF_Y0 - T, 0]) cube([-R2_XL, T, RH + T + FENCE_H]);
    for (xx = [R2_XL + 12, -12]) translate([xx, FF_Y0 - T - 1, RH - 7.5]) rotate([-90, 0, 0]) cylinder(d = 3, h = T + 2, $fn = 12);
}
module side_plate_r() difference() {
        translate([50, (YK - 1) - Q_DEPTH - 20, SP_Z0]) cube([T, Q_DEPTH + 20 - (YK - 1) + 20 + DY, Z_Q + SIDE_TOP - SP_Z0]);
        for (z = [SP_Z0 + 10, RP_Z1 - 10]) {
            translate([51, YP0 - 10, z]) rotate([0, 90, 0]) cylinder(d = 5, h = 20, center = true, $fn = 16);
            hull() for (yy = [10 + DY, 10 + DY + F_SLOT]) translate([51, yy, z]) rotate([0, 90, 0]) cylinder(d = 5, h = 20, center = true, $fn = 16);   // slot into F
        }
        SF() translate([49, 0, 0]) {
            translate([0, R2_PIV[1], R2_PIV[2]]) rotate([0, 90, 0]) cylinder(d = 3, h = T + 2, $fn = 16);
            for (a = [-R2_ARC : 1 : R2_ARC - 1]) hull() for (b = [a, a + 1])
                translate([0, R2_PIV[1], R2_PIV[2]]) rotate([b, 0, 0]) translate([0, -(R2_L - 20), 0]) rotate([0, 90, 0]) cylinder(d = 3, h = T + 2, $fn = 16);
        }
        SF() RF() translate([-1, FF_Y0 + 7.5, RH - 7.5]) rotate([0, 90, 0]) cylinder(d = 3, h = T + 4, $fn = 12);   // far fence beam end
    }
module back_wall_r() difference() {
        translate([LANE_IN, YP0 - 20 - T, BW_Z0]) cube([50 - LANE_IN, T, RP_Z1 - BW_Z0]);
        for (z = [BW_Z0 + 10, RP_Z1 - 10]) translate([40, YP0 - 20 - T - 1, z]) rotate([-90, 0, 0]) cylinder(d = 5, h = T + 2, $fn = 16);
    }
module side_plate_l() difference() {
        translate([-50 - T, YP0 - 20, SP_Z0]) cube([T, 20 - (YP0 - 20) + 0.1 + DY, POST_Z1 - SP_Z0]);
        for (z = [SP_Z0 + 10, POST_Z1 - 10]) {
            translate([-51, YP0 - 10, z]) rotate([0, 90, 0]) cylinder(d = 5, h = 20, center = true, $fn = 16);
            hull() for (yy = [10 + DY, 10 + DY + F_SLOT]) translate([-51, yy, z]) rotate([0, 90, 0]) cylinder(d = 5, h = 20, center = true, $fn = 16);   // slot into F
        }
    }
module back_wall_l() difference() {
        translate([-50, YP0 - 20 - T, BW_Z0]) cube([50 - LANE_IN - BW_NOTCH, T, POST_Z1 - BW_Z0]);   // stops BW_NOTCH short of x -10 (the shaft)
        for (z = [BW_Z0 + 10, POST_Z1 - 10]) translate([-40, YP0 - 20 - T - 1, z]) rotate([-90, 0, 0]) cylinder(d = 5, h = T + 2, $fn = 16);
    }
// CENTRE KEEPER SECTION (on M's keeper face, moves with M): one marble hole pair (z 15), solid down to CK_Z0; the KP08's
// lower bolt a round M5 (its T-nut flush with M's bottom), the upper a slot; one more M5 into M's slot above the KP08
module centre_keeper() difference() {
    centre_keeper_layer(1);
}
// layer k (1 = on M; 2 = outside it, with RELIEF holes for the marbles, same bolt holes)
module centre_keeper_layer(k) difference() {
    y = -10 - k * T;
    translate([-35.9, y, CK_Z0]) cube([71.8, T, CK_L - CK_Z0]);
    // the entry hole: a slot CK_HOLE_UP taller upward (v4), so its top rim can't pinch a half-entered ball on the floor
    // v4: also CK_HOLE_W wide (it doesn't carry the ball, M's sieve does), so M's side-play can't miss it
    for (x = [-20, 20]) hull() for (dz = [0, ENTRY == "v4" ? CK_HOLE_UP : 0]) translate([x, y - 1, 15 + dz]) rotate([-90, 0, 0])
        cylinder(d = k == 1 ? (ENTRY == "v4" ? CK_HOLE_W : HOLE) : max(RELIEF, ENTRY == "v4" ? CK_HOLE_W : 0), h = T + 2, $fn = 64);
    for (z = [KP_BOLTS[0], CK_L - 12]) translate([0, y - 1, z]) rotate([-90, 0, 0]) cylinder(d = 5, h = T + 2, $fn = 24);
    hull() for (dz = [-CK_SLOT, CK_SLOT]) translate([0, y - 1, KP_BOLTS[1] + dz]) rotate([-90, 0, 0]) cylinder(d = 5, h = T + 2, $fn = 24);
}
// ---- the rig around the entry (F fixed; M moving: its body, its keeper side, its hardware)
module f_group() {
        for (sx = [-1, 1]) color("#bbb") translate([sx * F_X, 10, XB_TOP]) ext(SHOW_H - XB_TOP);
        for (sx = [-1, 1]) plate_xz(sx > 0 ? 4 : -50, sx > 0 ? 50 : -4, -T, XB_TOP, SHOW_H,
                                    [for (k = [0 : 6]) [sx * 20, F_HOLE0 + PITCH * k]], [], "wheat");
        if (KP_SIDE > 0) color("LightCyan", 0.35) difference() {               // F keeper with the centre slot
            translate([-50, 20, XB_TOP]) cube([100, T, SHOW_H - XB_TOP]);
            translate([-FK_SLOT_W / 2, 19, XB_TOP - 1]) cube([FK_SLOT_W, T + 2, FK_SLOT_TOP - XB_TOP + 1]);
        } else plate_xz(-50, 50, 20, XB_TOP, SHOW_H, [], [], "LightCyan", 0.35);
}
module m_body() {
    color("#ddd") ext(SHOW_H);
    plate_xz(-35.9, 35.9, 10, 0, SHOW_H, [for (k = [0 : 6], x = [-20, 20]) [x, 15 + PITCH * k]],
             KP_SIDE > 0 ? [for (z = KP_BOLTS) [0, z]] : [], "tan");
}
module m_keeper() { color(C_CK) for (k = [1 : KEEPER_LAYERS]) centre_keeper_layer(k); plate_xz(-35.9, 35.9, -10 - KT, CK_L, SHOW_H, [], [], "burlywood", 0.9); }
module posts() {
    translate([30, YP0 - 20, RP_Z0]) cube([20, 20, 100]);
    translate([-50, YP0 - 20, POST_Z0]) cube([20, 20, POST_Z1 - POST_Z0]);
}
// sections at sec_z for 2D plots (part = "sec_entry" | "sec_posts" | "sec_f" | "sec_m_body" | "sec_m_keeper" | "sec_m_hw")
sec_z = 12;
show_balls = true;
// ================= ENTRY v4 (A-up): one straight two-lane floor under the raised KP08 =================
// Built for the worst case (see A_UP_SPEC.md and the log): keeper 1 or 2 layers, the entry anywhere along the 3.5 F
// slots (E_EXTRA, <= 0, on top of the layer shift DY), stroke 34 +- 2, link tilt +- 18. Height is set on install in F's
// vertical slots; V4_ZF below is the nominal for gap 1 at 10 deg.
E_EXTRA = 0;                // extra slide of the whole entry away from M (y), within the F slots (checks only)
V4_Y0 = YK - 1 + E_EXTRA;   // the entry's front plane (posts' front faces, the floor's front edge)
V4_ANG = 10;                // floor slope toward M (the crossbeam's roll)
V4_W = 60;                  // floor width, between the posts' inner faces (x -30 .. 30)
V4_D = 19.6;                // floor depth (its back-bottom corner leans T sin(ang) out at the back wall)
V4_POST_L = 50;             // posts: 2020 x 50
V4_WALL_Y = V4_Y0 - 20;     // back wall's front face = the posts' back faces
// ball centre above the floor's front edge when it rests on the slope against M's keeper (gap g)
function v4_zc(g, a) = (BALL / 2 - g) * tan(a) + (BALL / 2) / cos(a);
V4_BALL_OVER = 1.2;         // aim the resting ball's centre this far above the hole's (M lowest): balances the climb / pinch margins
V4_ZF = (15 - STROKE / 2) + V4_BALL_OVER - v4_zc(1, V4_ANG);   // floor front edge top (g 1, nominal stroke)
V4_XB_Y = -V4_D / 2;        // crossbeam centre (LF y), under the floor
V4_WALL_H = 45;             // back wall: this far above the floor's back edge
// the CENTRE RIDGE: NL ply layers stacked from the back wall forward (vertical), the lanes' inner walls at x +-10, a 35 deg
// roof (nothing can rest on it), 2 off the floor (the floor's screws sit under it); 2 M3 through the back wall and all
// layers, nuts in hex pockets in the front layer
V4_GUIDE_X = 8.4;           // lane guide screws: lanes' inner edges at x ±9.9 (M3)
V4_GUIDE_ROWS = [-5.5, -9]; // their two rows (LF y from the floor's front edge), level with the ball's centre (5–8.5 back by gap); 5.5 keeps 4 of wood to the edge and the
                            // leaning screw top (10 tall, 10°) 1.7 + 1 clear of the keeper; the ball's centre is ~6–9.5 back
V4_GUIDE_H = 10;            // screw tops above the floor
V4_NL = 6;                  // 6 layers: the front face sits 4.2 back, room for the bolts' nuts on it (2.8 clear of the keeper)
V4_RIDGE_X = 10;            // lane inner walls (lanes 20 wide to the posts' faces at 30)
V4_RIDGE_WALL = 12;         // wall top above the local floor (the ball touches it at its centre, ~11.2 up)
V4_RIDGE_ROOF = 30;         // roof slope (deg): beats the swing's ±14° sideways tilt by 16°
V4_RIDGE_GAP = 2;           // ridge bottom above the floor (screw heads under it; too thin for a ball)
V4_RIDGE_BOLT = [[-5, 10.5], [5, 10.5]];   // M3 through-bolts (back wall → all layers, nut on the front face): x, height above the floor's front edge
function v4_floor_z(y) = V4_ZF + (V4_Y0 - y) * tan(V4_ANG);   // the floor's top at y (vertical section)
KP_HOUSE_R0 = KP_H - KP_H1; // KP08 housing radius
KH_BOT = BORE[2] - KP_HOUSE_R0 - STROKE / 2;   // the KP08 housing's bottom at M-lowest (rig z)
V4_POST_Z0 = V4_ZF - T + V4_D * sin(V4_ANG);   // posts' bottom: on the crossbeam (its high side)
V4_STROKE_X = 1;            // the stroke can run up to 34 + 2: M dips 1 lower
V4_NOTCH = [-15, 8.5];      // back wall's centre notch (x), under the KP08 housing and round the shaft (it crosses further -x the further back the wall sits: entry slid 3.5 back → x -11.3)
module LF4() translate([0, V4_Y0, V4_ZF]) rotate([-V4_ANG, 0, 0]) children();   // the floor's frame (top at its front edge = 0)
module v4_floor_lf() difference() {
    translate([-V4_W / 2, -V4_D, -T]) cube([V4_W, V4_D, T]);
    for (x = [-20, 20]) translate([x, V4_XB_Y, -T - 1]) cylinder(d = 3, h = T + 2, $fn = 12);   // M3 into the crossbeam
    // lane guides: a 2 x 2 grid of M3 (up through the floor, nuts on top); put ONE screw per lane, the two in different
    // rows (staggered): a ball on two screw tops has only two contacts and rolls off; a ball in the middle gets shaken
    // into a lane by the swing's sideways tilt
    // (a slot per side spanning both rows: the rows are only 3.5 apart, too close for two holes)
    for (x = [-V4_GUIDE_X, V4_GUIDE_X]) hull() for (y = V4_GUIDE_ROWS) translate([x, y, -T - 1]) cylinder(d = 3, h = T + 2, $fn = 12);
}
function v4_layer_y(i) = V4_WALL_Y + i * T;   // layer i's back face (i = 0 against the back wall)
module v4_ridge_layer(i) difference() {
    y0 = v4_layer_y(i);
    zb = v4_floor_z(y0) + V4_RIDGE_GAP;                     // its back face sits over the higher floor
    zw = v4_floor_z(y0 + T) + V4_RIDGE_WALL;
    zp = zw + V4_RIDGE_X * tan(V4_RIDGE_ROOF);
    translate([0, y0 + T, 0]) rotate([90, 0, 0]) linear_extrude(T)
        polygon([[-V4_RIDGE_X, zb], [V4_RIDGE_X, zb], [V4_RIDGE_X, zw], [0, zp], [-V4_RIDGE_X, zw]]);
    for (b = V4_RIDGE_BOLT) translate([b[0], y0 - 1, V4_ZF + b[1]]) rotate([-90, 0, 0]) cylinder(d = 3, h = T + 2, $fn = 12);
}
module v4_back_wall() difference() {
    z0 = V4_POST_Z0; z1 = V4_ZF + V4_D * sin(V4_ANG) + V4_WALL_H;
    translate([-50, V4_WALL_Y - T, z0]) cube([100, T, z1 - z0]);
    translate([V4_NOTCH[0], V4_WALL_Y - T - 1, KH_BOT - V4_STROKE_X - 1.5]) cube([V4_NOTCH[1] - V4_NOTCH[0], T + 2, 200]);   // stroke up to +2 longer
    for (x = [-40, 40], z = [z0 + 10, z0 + V4_POST_L - 10]) translate([x, V4_WALL_Y - T - 1, z]) rotate([-90, 0, 0]) cylinder(d = 5, h = T + 2, $fn = 16);
}
module v4_side_plate(sx) difference() {
    xf = sx > 0 ? 50 : -50 - T;
    z0 = V4_POST_Z0 - 25; z1 = V4_POST_Z0 + V4_POST_L;
    translate([xf, V4_WALL_Y, z0]) cube([T, 20 + DY + E_EXTRA - V4_WALL_Y, z1 - z0]);
    for (z = [V4_POST_Z0 + 10, V4_POST_Z0 + V4_POST_L - 10]) {
        translate([sx * 51, V4_Y0 - 10, z]) rotate([0, 90, 0]) cylinder(d = 5, h = 20, center = true, $fn = 16);       // post
        hull() for (yy = [10 + DY + E_EXTRA, 10 + DY + E_EXTRA + F_SLOT]) translate([sx * 51, yy, z]) rotate([0, 90, 0]) cylinder(d = 5, h = 20, center = true, $fn = 16);   // F slot
    }
    LF4() translate([sx * 49, V4_XB_Y, -T - 7.5]) rotate([0, 90, 0]) cylinder(d = 3, h = 20, center = true, $fn = 12);   // crossbeam end
}
// POST CAP (3D print): a 45° wedge on each post's top, falling into the lane, so no ball can rest on the flat 2020 end;
// one M5 into the post's end bore (tap it, or a self-tapper)
module v4_post_cap(sx) difference() {
    translate([sx > 0 ? 30 : -50, V4_WALL_Y, 0]) rotate([90, 0, 0]) translate([0, 0, -20]) linear_extrude(20)
        polygon(sx > 0 ? [[0, 0], [20, 0], [20, 20], [0, 1]] : [[0, 0], [20, 0], [20, 1], [0, 20]]);
    translate([sx * 40, V4_WALL_Y + 10, -1]) cylinder(d = 5.4, h = 30, $fn = 24);
    translate([sx * 40, V4_WALL_Y + 10, 6]) cylinder(d = 10, h = 30, $fn = 32);    // counterbore for the M5 head
}
// SKEW (checks): the entry turned about its front edge's centre, as it can end up from bolts set unevenly in the slots
V4_YAW = 0; V4_ROLL = 0; V4_PITCH = 0;
module entry_v4() translate([0, V4_Y0, V4_ZF]) rotate([V4_PITCH, V4_ROLL, V4_YAW]) translate([0, -V4_Y0, -V4_ZF]) entry_v4_body();
module entry_v4_body() {
    LF4() {
        // crossbeam drawn 0.05 short at each end so its end faces don't z-fight with the side plates (the part is 100)
        color(C_1515) translate([-49.95, V4_XB_Y, -T - 7.5]) rotate([0, 90, 0]) ext15(99.9);
        color(C_FLOOR) v4_floor_lf();
    }
    LF4() color(C_M3) for (g = [[-V4_GUIDE_X, V4_GUIDE_ROWS[0]], [V4_GUIDE_X, V4_GUIDE_ROWS[1]]]) translate([g[0], g[1], -T - 3]) cylinder(d = 3, h = T + 3 + V4_GUIDE_H, $fn = 12);
    for (sx = [-1, 1]) {
        color(C_2020) translate([sx > 0 ? 30 : -50, V4_WALL_Y, V4_POST_Z0]) cube([20, 20, V4_POST_L]);
        color(C_SIDE) v4_side_plate(sx);
    }
    color(C_BACK) v4_back_wall();
    if (show_balls) for (x = [-20, 20]) color("LightSteelBlue")
        translate([x, YK - BALL / 2, V4_ZF + v4_zc(YK - V4_Y0, V4_ANG)]) sphere(d = BALL, $fn = 24);   // at rest against the keeper
}
// flat for cutting (cut at mid-thickness): part = "side_plate_r" | "side_plate_l" | "back_wall_r" | "back_wall_l" | "floor"
part = "";
module flat(name) projection(cut = true) {
    if (name == "side_plate_r") multmatrix([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, -50 - T / 2]]) side_plate_r();
    if (name == "side_plate_l") multmatrix([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 50 + T / 2]]) side_plate_l();
    if (name == "back_wall_r") multmatrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, -(YP0 - 20 - T / 2)]]) back_wall_r();
    if (name == "back_wall_l") multmatrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, -(YP0 - 20 - T / 2)]]) back_wall_l();
    if (name == "floor") translate([0, 0, -RH - T / 2]) floor_rf();
    if (name == "sec_entry") translate([0, 0, -sec_z]) { if (ENTRY == "v4") entry_v4(); else entry(); }
    if (name == "sec_posts") translate([0, 0, -sec_z]) posts();
    if (name == "sec_f") translate([0, 0, -sec_z]) f_group();
    if (name == "sec_m_body") translate([0, 0, s - sec_z]) m_body();
    if (name == "sec_m_keeper") translate([0, 0, s - sec_z]) m_keeper();
    if (name == "sec_m_hw") translate([0, 0, s - sec_z]) m_hardware(tilt);
    if (name == "v4_floor") translate([0, 0, T / 2]) v4_floor_lf();
    if (len(name) > 9 && name[0] == "v" && name[3] == "r" && name[4] == "i") let(i = ord(name[9]) - 48)   // "v4_ridge_<i>"
        multmatrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, -(v4_layer_y(i) + T / 2)]]) v4_ridge_layer(i);
    if (name == "v4_back_wall") multmatrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, -(V4_WALL_Y - T / 2)]]) v4_back_wall();
    if (name == "v4_side_plate") multmatrix([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, -50 - T / 2]]) v4_side_plate(1);
    if (name == "gap_wall") multmatrix([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, -GW_X - T / 2]]) gap_wall_sf();
    if (name == "far_wall") multmatrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, -FF_Y0 + T / 2]]) far_wall_rf();
    if (name == "centre_keeper") multmatrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 10 + T / 2]]) centre_keeper();
    if (name == "centre_keeper_2") multmatrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 10 + 1.5 * T]]) centre_keeper_layer(2);
}
module entry() {
    y0 = YK - 1;                                         // everything fixed stops 1 off the moving keeper
    ER = [60, 0, 0]; EL = [-60, 0, 0]; EB = [0, -45, 0]; ERAIL = [25, 0, -10]; EFL = [0, 0, 45];
    EGF = [-25, 0, -40]; EFF = [0, -30, -40]; EGW = [-55, 0, 30]; EFW = [0, -70, 30]; ELB = [0, 0, -45]; EBR = [0, 0, -80]; ESK = 25;
    // ===== RIGHT: floor, rail and fence beams (rail frame, rolled with the floor)
    SF() RF() {
        ex(ERAIL) color(C_1515) translate([-7.5, -R2_Y0, 7.5]) rotate([90, 0, 0]) ext15(R2_L);
        // floor: flat on the rail, overhanging its outer face by R2_OV; open over the right pocket; slots across
        // over the rail's top slot; holes for the M3s up into the fence beams
        ex(EFL) color(C_FLOOR) floor_rf();
        for (yy = FLOOR_SLOTS_Y) fst([-7.5, yy, RH], [0, 0, 1], [0, 1, 0], EFL, ERAIL);
        // far fence beam: 1515 x 50 UNDER the floor's far end, end-screwed through the side plate (M3)
        ex(EFF) color(C_1515) translate([0, FF_Y0 + 7.5, RH - 7.5]) rotate([0, -90, 0]) ext15(FB_L);
        fst([0, FF_Y0 + 7.5, RH - 7.5], [1, 0, 0], [0, 1, 0], ER, EFF, nut = false);
        // gap fence beam: 1515 x 50 UNDER the floor's inner edge beyond the crossing window; its far end screwed (head
        // in the far beam's slot)
        ex(EGF) color(C_1515) translate([GF_X0 + 7.5, FF_Y0 + 15, RH - 7.5]) rotate([-90, 0, 0]) ext15(FB_L);
        fst_slot([GF_X0 + 7.5, FF_Y0 + 15, RH - 7.5], [0, 1, 0], [1, 0, 0], EGF, EFF);
        // floor M3s down into both beams' top slots
        for (yy = [FF_Y0 + 15 + 12, FF_Y0 + 15 + FB_L - 12]) fst([GF_X0 + 7.5, yy, RH], [0, 0, 1], [0, 1, 0], EFL, EGF);
        for (xx = [R2_XL + 10, R2_XL + 35]) fst([xx, FF_Y0 + 7.5, RH], [0, 0, 1], [1, 0, 0], EFL, EFF);
        // far wall on the far beam's outer face
        ex(EFW) color(C_WALL) far_wall_rf();
        for (xx = [R2_XL + 12, -12]) fst([xx, FF_Y0, RH - 7.5], [0, -1, 0], [1, 0, 0], EFW, EFF);
    }
    // gap wall: vertical, in the floor's notch, screwed into the gap beam's inner side slot (heads toward the gap)
    SF() {
        ex(EGW) color(C_WALL) gap_wall_sf();
        for (yy = GW_SCREW_Y) fst([GW_X + T, yy, -T - 7.5], [-1, 0, 0], [0, 1, 0], EGW, EGF);
    }
    // side plate M3s into the rail's side slot (pivot, arc slot)
    SF() for (yy = [R2_PIV[1], R2_PIV[1] - (R2_L - 20)]) fst([50, yy, R2_PIV[2]], [1, 0, 0], [0, 1, 0], ER, ERAIL);
    // right side plate on F's +x outer face: M5 x 2 into F's slot (y 10), x 2 into the post; M3 pivot + arc slot into
    // the rail; M3 into the far fence's end
    ex(ER) color(C_SIDE) side_plate_r();
    for (yy = [10, YP0 - 10], z = [SP_Z0 + 10, RP_Z1 - 10]) fst([50, yy, z], [1, 0, 0], [0, 0, 1], ER, m = 5);
    // right post (2020 x 100)
    color(C_2020) translate([30, YP0 - 20, RP_Z0]) cube([20, 20, 100]);
    // right back wall: M5 x 2 into the post's back face; its bottom edge on the landing beam
    ex(EB) color(C_BACK) back_wall_r();
    for (z = [BW_Z0 + 10, RP_Z1 - 10]) fst([40, YP0 - 20, z], [0, -1, 0], [0, 0, 1], EB, m = 5);
    // ===== LEFT: side plate, post (2020 x 100), back wall
    color(C_2020) translate([-50, YP0 - 20, POST_Z0]) cube([20, 20, POST_Z1 - POST_Z0]);
    ex(EL) color(C_SIDE) side_plate_l();
    for (yy = [10, YP0 - 10], z = [SP_Z0 + 10, POST_Z1 - 10]) fst([-50, yy, z], [-1, 0, 0], [0, 0, 1], EL, m = 5);
    // left back wall: M5 x 2 into the post's back face; open notch at its inner end where the shaft sweeps
    ex(EB) color(C_BACK) back_wall_l();
    for (z = [BW_Z0 + 10, POST_Z1 - 10]) fst([-40, YP0 - 20, z], [0, -1, 0], [0, 0, 1], EB, m = 5);
    // ===== BOTH: landing pegs (M5 x 15 into the posts' inner-face slots, the head at the tip, in the lane)
    for (sx = [-1, 1]) {
        P = [sx * 30, YP0 - 10, PEG_Z];
        color(C_M5) {
            translate(P + [-sx * (PEG_L - PEG_IN), 0, 0]) rotate([0, sx * 90, 0]) cylinder(d = 5, h = PEG_L, $fn = 12);
            translate(P + [-sx * (PEG_L - PEG_IN), 0, 0]) rotate([0, -sx * 90, 0]) cylinder(d = 9.5, h = 2.75, $fn = 20);
        }
        color(C_NUT5) translate(P + [sx * 4.5, 0, 0]) cube([3.5, 6, 10], center = true);
    }
    // balls: queued on the right floor, stacked in the right pocket, one crossing, one on the left landing beam
    if (explode == 0 && show_balls) for (q = [[20, y0 - BALL / 2 - 0.3, LAND_Z0 + BALL / 2 + 0.3], [20, y0 - BALL / 2 - 0.3, LAND_Z0 + 1.5 * BALL + 0.3],
              [36, y0 - POCKET - 14, Z_Q + BALL / 2 + 3], [28, y0 - POCKET - 22, Z_Q + BALL / 2 + 4.5], [0, y0 - BALL / 2 - 0.5, Z_Q + 6],
              [-20, y0 - BALL / 2 - 0.3, LAND_Z0 + BALL / 2 + 0.3]])
        color("LightSteelBlue") translate(q) sphere(d = BALL, $fn = 24);
}

if (part == "v4_post_cap_stl") translate([-40, -V4_WALL_Y - 10, 0]) v4_post_cap(1);   // 3D, for printing
else if (part != "") flat(part); else intersection() {
    union() {
        if (show_entry) { if (ENTRY == "v4") entry_v4(); else entry(); }
        if (show_rig) {
        // cross beam
        if (ENTRY != "v4") color("#222") translate([-XB_L / 2, XB_Y, XB_TOP - 10]) rotate([0, 90, 0]) ext(XB_L);   // removed in the real build (12-15)
        f_group();
        translate([0, 0, s]) { m_body(); if (show_keeper_m) m_keeper(); m_hardware(tilt); }
        } else translate([0, 0, s]) m_hardware(tilt);
        if (show_rig) {
        // the column: balls in F's holes; the loaded ball in M's lowest hole
        for (x = [-20, 20], k = [0 : 5]) color("LightSteelBlue") translate([x, 5, F_HOLE0 + PITCH * k]) sphere(d = BALL, $fn = 24);
        for (x = [-20, 20]) color("SteelBlue") translate([x, 5, 15 + s]) sphere(d = BALL, $fn = 24);
        if (KP_SIDE < 0) for (x = [-20, 20]) color("LimeGreen", 0.25) translate([x, -10 - KT - BALL / 2 - 1, -12]) cylinder(d = BALL, h = 110, $fn = 32);   // drop pockets
        }
        if (show_sweep) for (ss = [-STROKE / 2, STROKE / 2], tl = [-LINK_TILT, LINK_TILT]) translate([0, 0, ss]) color("Crimson", 0.18) m_hardware(tl);
    }
    translate([-500, -500, -500]) cube([1000, 1000, 500 + cut_z]);
}
echo(str("entry v2: right floor top z ", Z_Q, " at the crossing (KP08 top with M down ", KP_Z0 + KP_L - STROKE / 2, ", M up ", KP_Z0 + KP_L + STROKE / 2,
         "); crossing gap +-", GAP_X, "; landings z ", LAND_Z0, " at the keeper; drop from the floor ", Z_Q - LAND_Z0, " (ball centre)"));
echo(str("KP08 bore z ", BORE[2], " (", BORE[2] - STROKE / 2, " .. ", BORE[2] + STROKE / 2, " over the stroke), shaft sweeps z ",
         BORE[2] - STROKE / 2 - 4, " .. ", BORE[2] + STROKE / 2 + 4, "; SK8 centre at x ", SK8_C[0], " y ", SK8_C[1],
         "; KP08 reaches y ", FACE + KP_SIDE * (SP + KP_H), " (spacers ", SP, ")", "; F keeper slot ", FK_SLOT_W, " wide up to z ", FK_SLOT_TOP, "; landing pegs: M5 axis z ", PEG_Z, ", reaching x +-", 30 - (PEG_L - PEG_IN) - 2.75, "; right floor roll ", Q_TILT_X, " from a ", R2_OV, " overhang past the rail; right post z ", RP_Z0, " .. ", RP_Z1, "; M keeper entry holes at z 15 (", 15 - STROKE / 2, " with M lowest)"));
