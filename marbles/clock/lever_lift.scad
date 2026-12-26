// Lever lift on the pendulum. REV 6 (2026-12-26, after red team 3). Animate with -D T=... (one pendulum period).
// World: pendulum pivot at the origin, x across, y along the axles, z up. Units mm.
// F (2020) hangs from the pivot only (nothing above it) and swings +-TH in the x-z plane.
// 3 arms (2020 x 400, M5, KP08 81 from the short end), cup R 266, pitch 510.7: pivots 149.4 / 660.1 / 1170.8 below the pivot.
// Lift 1532: pickup z -1432.2 (hopper) to the top drop z +100 onto Alex's FRAME catch (zone drawn at x +12, see report).
// Drive: #40 chain on a 68T (r 137.5) on the MIDDLE arm (y+), chain line r 640 on the frame, 15T idlers +-16 on F, plane YC 53.
// Followers (top, bottom; y- side): drawn as an exact mirror of the middle arm. NOTE: the rigid crossed links drawn here
// CANNOT do that above +-19.1 deg (dead centre, red team 3 B1). See MAKEIT_3ARM.md for the two fixes (cord drums / stops+clutch).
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
CR = 60; CRK = norm([60, 5]);                                // crank 60 (on the beam)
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
}
// Alex's frame-fixed catch: only its ZONE is drawn. The top cup crosses the strip point near world x +12, z +101, and
// overtravels to about x +69 at +-20 swing; the stripper must sit near x +12 and inside y +-10 (holder face at y -14.7).
color("Orange", .25) translate([2, -10, Z_CATCH - 20]) cube([20, 20, 40]);
// fabric catch funnel (fixed), under the hopper
color("Khaki", .15) translate([0, 0, -depth(0) - ZS_STRIP - 45]) cylinder(r1 = 40, r2 = 300, h = 160, $fn = 32);

// ---------------- pendulum
rotate([0, th, 0]) {
    color("LightSlateGray") translate([-10, -10, -depth(0) - 290]) cube([20, 20, depth(0) + 300]);   // F: from the pivot down (NOT above it)
    // hopper at the bottom arm's pickup point
    color("Gold", .6) translate([-80, -22, -depth(0) - ZS_STRIP - 25]) cube([70, 44, 30]);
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
    translate([-19.5, -6.2, -depth(0) - ZS_STRIP]) ball();       // waiting in the hopper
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
RS = 137.5; RI = 30.54; RHO_L = 640; YC = 53; KC = 1; DA = 16;    // 68T on the MIDDLE arm (y+), chain line r 640, idlers +-16, plane 53 (tooth face 9 off the arm)
AS = atan2(XP, depth(KC));                                                     // the 26T's radial line from the down-vertical
function onr(r, a) = [r * sin(a), -r * cos(a)];
IDL = [onr(RHO_L + RI, AS - DA), onr(RHO_L + RI, AS + DA)];
function w(p) = [p[0] * cos(th) + p[1] * sin(th), -p[0] * sin(th) + p[1] * cos(th)];      // F frame -> world
rotate([0, th, 0]) {
    translate([XP, YC, -depth(KC)]) rotate([0, -(psi(KC)), 0]) rotate([90, 0, 0]) {
        color("Peru") cylinder(r = RS + 2.6, h = 7.9, center = true, $fn = 68);
        color("SaddleBrown") cylinder(r = 35, h = 13.2, center = true, $fn = 32);                  // caps r 35 (s26_cap)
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
if (psi(N - 1) <= PSI_TOP + 0.5) translate([12, 0, Z_CATCH]) ball();
