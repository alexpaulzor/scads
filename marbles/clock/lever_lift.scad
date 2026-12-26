// Lever lift on the pendulum, "as we have it now" (2026-12-25). Animate with $t (one pendulum period).
// World: pendulum pivot at the origin, x across, y along the rods, z up. Units mm.
// F (2020) hangs from the pivot and swings +-TH in the x-z plane (the disc/lever plane).
// REV 2 (Alex): arms = 2020 x 400 (the y- arms are the same part turned over), M5 hardware, no cantilever plate. One arm build for both sides:
//   KP08 on one edge face, bore 81 from the beam's short end (on ~5 mm of washers so its bore lines up with the SK8's);
//   crank pin = an 8 mm stub in an SK8 on the SAME edge, 60 from the KP08: toward the short end on the y- arms
//   (flush with the end), toward the magnet on the y+ arms; magnet holder (f106-f108, 100x100, M5) at the far end,
//   flag on the KP08 side, so the cup is 275 from the pivot.
// 2 arms on alternating sides of F, 529 apart: lift 1058 (add an arm: +529).
// Stops: psi 259.6 (bottom: the cup at F, ready at the shelf) and 93.5 (top: the cup 33 past F, F strips the ball).
// REV 3 drive (chain_drive_layout.py): #40 chain held by the frame along r 232.3; on F, two 15T idlers + the 26T on
// the top arm's axle (U wrap, plane y -51). Gain 4.41, rigid (no stops). The lower arm follows by a rigid crossed link.
// (old) Drive: a frame stub 150 to the -x side of the pivot; ONE 8 mm rod (P08 pivots, springs at the anchor) to the top
// arm's crank pin (40 from its pivot). Each arm drives the one below by a crossed link (crank pins on opposite sides
// of the fulcrums, links in the outer planes y +-45), each with a spring for the ~7 mm mismatch + overtravel.
// Top: the top arm strips the ball onto a FRAME-FIXED catch + chute at the pendulum pivot (it moves only +-7 there):
// the start of the downhill track and the clock. The pivot axle is held from the y+ side only (clear of the top arm).
// Shelves (2020 stub + side plates) 12 below each strip point; hopper at the bottom; fabric catch funnel below.
T = $t;            // override with -D T=... for frames
t = T;
TH = 20;                                  // pendulum amplitude
th = TH * sin(360 * t);
thdot = cos(360 * t);
R = 266.0; XP = 30; PITCH = 510.7;          // REV 5: 3 arms, cup 266 from each arm's pivot
ZS_STRIP = R * sin(180 - acos(49.5 / R));      // strip height above an arm's pivot
D_TOP = 149.4;                                  // REV 5: top arm pivot; its drop lands ~100 ABOVE the pendulum pivot on a frame catch
Z_CATCH = -D_TOP + ZS_STRIP - 12;               // the top drop (ball centre) on the frame catch, ~+100 above the pivot
PSI_BOT = 259.4; PSI_TOP = 93.6; PSI_MID = (PSI_BOT + PSI_TOP) / 2;
GAIN = 4.35;                              // REV 5: 68T + chain line 640 (chain_kin): span 166 by +-19.1; drawn linear here
CR = 60; CRK = norm([60, 5]); AX = -226;                     // crank 60 (on the beam), anchor 226 off the pivot: stops by +-15.3
RB = 19.05 / 2;
N = 3;                                    // arms: k 0 bottom (y-), 1 middle (y+, on the chain), 2 top (y-)
function clamp(v, a, b) = min(max(v, a), b);
function psi_a(x) = PSI_MID - GAIN * x;                              // y- arms: top at +TH (rigid: ends move with the swing)
function depth(k) = D_TOP + (N - 1 - k) * PITCH;                     // k 0 = bottom arm
function side(k) = (k % 2 == 0) ? -1 : 1;
function psi(k) = psi_a(side(k) < 0 ? th : -th);
function up(k) = (side(k) < 0 ? thdot : -thdot) > 0;                 // arm k moving bottom -> top
function cupang(k) = side(k) < 0 ? -CUP_ANG : CUP_ANG;                // the y- arm is the same part turned over (mirrored in this view)
function crank(k) = psi(k) - cupang(k) + (side(k) < 0 ? atan2(-1, -60) : atan2(1, 60));   // the SK8 stub's angle
CUP_ANG = atan2(11, 265.8);                 // cup (s 350, n 40) from the pivot (s 81, n 29: KP08 on ~4 mm of washers)

module beam(l, w = 15) { cube([l, w, w]); }
module ball() { color("SteelBlue") sphere(r = RB, $fn = 24); }

// one arm in its own frame: pivot at the origin, the cup at (222.5, 20) (angle CUP_ANG); y = the arm's side
module arm(s, crank_out) {
    // frame: the pivot at the origin, x along the beam toward the magnet, z across toward the KP08 edge.
    // beam centreline at z -25 (KP08 bore 25 off it), from x -81 (short end) to x 319
    color("Silver") translate([-81, s > 0 ? 20 : -40, -39]) cube([400, 20, 20]);
    color("DimGray") translate([-27.5, s > 0 ? 20 : -40, -19]) cube([55, 20, 14]);                     // KP08 on ~4 mm washers (approx)
    cx = crank_out ? -60 : 60;                                                                         // crank SK8
    color("DimGray") translate([cx - 21, s > 0 ? 20 : -40, -19]) cube([42, 20, 14]);
    color("Gainsboro") translate([cx, 0, 1]) rotate([90, 0, 0]) cylinder(d = 8, h = 90, center = true, $fn = 12);
    // magnet holder 100 x 100 at the far end, bottom edge flush with the beam's far edge, cup on the KP08 side
    color("BurlyWood", .9) translate([265.8 - 50, s > 0 ? 14.74 : -20, -49]) cube([100, 5.26, 100]);
    color("Black") translate([265.8, s > 0 ? 14.6 : -14.6, 11]) rotate([90, 0, 0]) cylinder(r = 6, h = 1, center = true, $fn = 24);
}

module shelf(z, deliver_side) {
    // 2020 stub from F's -x face, floor at z; side plates on F's +-y faces (tall on the delivering side), end cap
    color("Silver") translate([-34, -10, z - 20]) cube([24, 20, 20]);
    for (s = [-1, 1]) color(s == deliver_side ? "Peru" : "OliveDrab")
        translate([-34, s > 0 ? 10 : -12.63, z - 20]) cube([44, 2.63, 20 + (s == deliver_side ? 4 : 0)]);
    color("SaddleBrown") translate([-36.63, -10, z - 20]) cube([2.63, 20, 23]);
}

// ---------------- fixed frame
color("DarkSlateGray") {
    translate([-300, 40, 330]) cube([600, 20, 20]);                                    // top beam (y+ side), above the top arm's sweep
    translate([-10, 40, -20]) cube([20, 20, 350]);                                     // post down to the pivot
    translate([0, 10, 0]) rotate([-90, 0, 0]) cylinder(d = 8, h = 40, $fn = 16);       // pendulum pivot, from the y+ side
    // frame-fixed catch at the pivot + downhill chute (the start of the track / clock)
    translate([-50, -12.6, Z_CATCH - RB - 3]) cube([40, 25.2, 3]);                       // wide: F's face moves +-15 here
    translate([-50, -12.6, Z_CATCH - RB - 3]) rotate([0, 6, 0]) translate([-300, 0, 0]) cube([300, 25.2, 3]);
    translate([-52.6, -12.6, Z_CATCH - RB - 3]) cube([2.6, 25.2, 3]);
    translate([-10, -12.6, Z_CATCH - RB - 3]) cube([3, 25.2, 40]);                       // stop wall: strips the top arm's ball (F isn't up here)
    translate([AX, 0, 0]) rotate([90, 0, 0]) cylinder(d = 8, h = 120, center = true, $fn = 16);   // drive anchor stub
    translate([AX - 10, -70, 330]) cube([20, 20, 20]);
}
// fabric catch funnel (fixed), under the hopper
color("Khaki", .15) translate([0, 0, -depth(0) - 260]) cylinder(r1 = 40, r2 = 300, h = 160, $fn = 32);

// ---------------- pendulum
rotate([0, th, 0]) {
    color("LightSlateGray") translate([-10, -10, -depth(0) - 290]) cube([20, 20, depth(0) + 300]);   // F: from the pivot down (NOT above it)
    // hopper at the bottom arm's pickup point
    color("Gold", .6) translate([-80, -22, -depth(0) - 217.8 - 25]) cube([70, 44, 30]);
    for (k = [0 : N - 1]) {
        z0 = -depth(k); s = side(k);
        color("DimGray") translate([10, -7, z0 - 21]) cube([33.5, 14, 42]);                       // SK8
        color("Gainsboro") translate([XP, 0, z0]) rotate([90, 0, 0]) cylinder(d = 8, h = 80, center = true, $fn = 16);
        translate([XP, 0, z0]) rotate([0, -(psi(k) - cupang(k)), 0]) mirror([0, 0, s < 0 ? 1 : 0]) arm(s, s < 0);
        // (no crank plate: the pin is the SK8 stub on the beam)
        cp = [XP + CRK * cos(crank(k)), z0 + CRK * sin(crank(k))];
        // the ball rides the cup on the way up
        if (up(k) && psi(k) > PSI_TOP + 0.5 && psi(k) < PSI_BOT - 0.5)
            translate([XP + R * cos(psi(k)), s * (14.6 - 7.4), z0 + R * sin(psi(k))]) ball();
        // shelf above this arm (the top arm's is the exit)
        zs = z0 + R * sin(180 - acos(49.5 / R)) - 12;
        if (k < N - 1) shelf(zs - RB, s);
        if (k < N - 1 && psi(k) <= PSI_TOP + 0.5) translate([-19.5, -s * 6.2, zs]) ball();     // hand-off moment: this arm at its top stop, the next at its bottom
    }
    translate([-19.5, -6.2, -depth(0) - 217.8]) ball();       // waiting in the hopper
}

// ---------------- drive: anchor rod to the top arm, crossed links down the chain (world coords)
function pin(k) = let(z0 = -depth(k), a = crank(k), p = [XP + CRK * cos(a), z0 + CRK * sin(a)])
    [p[0] * cos(th) + p[1] * sin(th), -p[0] * sin(th) + p[1] * cos(th)];
module rod(a, b, y, c) {
    v = b - a; L = norm(v); ang = atan2(v[1], v[0]);
    translate([a[0], y, a[1]]) rotate([0, -ang, 0]) {
        color(c) rotate([0, 90, 0]) cylinder(d = 8, h = L, $fn = 12);
    }
}
for (k = [0 : N - 2]) rod(pin(k + 1), pin(k), (k % 2 == 0) ? 45 : -45, "RoyalBlue");
// ---------------- chain drive (REV 4: taut, idlers on r RHO_L + RI at +-20 deg, ends: left rigid, right spring)
RS = 137.5; RI = 30.54; RHO_L = 640; YC = 51; KC = 1; DA = 16;    // REV 5: 68T on the MIDDLE arm (y+), chain line r 640, idlers +-16;          // chain plane on the TOP arm's side (y+), outboard of it
AS = atan2(XP, depth(KC));                                                     // the 26T's radial line from the down-vertical
function onr(r, a) = [r * sin(a), -r * cos(a)];
IDL = [onr(RHO_L + RI, AS - DA), onr(RHO_L + RI, AS + DA)];
function w(p) = [p[0] * cos(th) + p[1] * sin(th), -p[0] * sin(th) + p[1] * cos(th)];      // F frame -> world
rotate([0, th, 0]) {
    translate([XP, YC, -depth(KC)]) rotate([0, -(psi(KC)), 0]) rotate([90, 0, 0]) {
        color("Peru") cylinder(r = RS + 2.6, h = 7.9, center = true, $fn = 68);
        color("SaddleBrown") cylinder(r = 30, h = 13.2, center = true, $fn = 32);                  // caps
        color("Black") translate([RS - 4, 0, 0]) cylinder(r = 3, h = 9, center = true, $fn = 8);   // mark (shows rotation)
    }
    for (c = IDL) translate([c[0], YC, c[1]]) rotate([90, 0, 0]) { color("Peru") cylinder(r = RI + 2.4, h = 7.9, center = true, $fn = 15); color("SaddleBrown") cylinder(r = 23.5, h = 13.2, center = true, $fn = 24); }
    // the U (moves with F): legs from the idlers down to the 26T, wrap under it
    color("DimGray") for (k = [0, 1]) hull() { translate([XP + (k == 0 ? -RS : RS), YC, -depth(KC)]) cube([4, 8, 1], center = true); translate([IDL[k][0] + (k == 0 ? RI : -RI) * 0.7, YC, IDL[k][1] - RI * 0.5]) cube([4, 8, 1], center = true); }
    color("DimGray") translate([XP, YC, -depth(KC)]) rotate([90, 0, 0]) difference() { cylinder(r = RS + 2, h = 8, center = true, $fn = 48); cylinder(r = RS - 2, h = 9, center = true, $fn = 48); translate([-RS - 5, 0, -5]) cube([2 * RS + 10, RS + 5, 10]); }
}
// free spans (frame): anchors on r RHO_L at +-60 deg from the 26T's line, to the idler tops (world); left rigid, right spring
for (k = [0, 1]) {
    a = onr(RHO_L, AS + (k == 0 ? -(DA + 40) : DA + 40));
    t = w(onr(RHO_L, AS + (k == 0 ? -DA : DA)));
    v = t - a; L = norm(v); ang = atan2(v[1], v[0]);
    color("DimGray") translate([a[0], YC, a[1]]) rotate([0, -ang, 0]) translate([0, -4, -2]) cube([L, 8, 4]);
    color(k == 0 ? "Black" : "Red") translate([a[0] - 8, YC - 8, a[1] - 8]) cube([16, 16, 16]);      // black = rigid bolt, red = spring
}
// ball on the frame catch while the top arm is at its top stop
if (psi(N - 1) <= PSI_TOP + 0.5) translate([-19.5, 0, Z_CATCH]) ball();
