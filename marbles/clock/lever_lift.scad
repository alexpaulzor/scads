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
// Drive: a frame stub 150 to the -x side of the pivot; ONE 8 mm rod (P08 pivots, springs at the anchor) to the top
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
R = 275.0; XP = 30; PITCH = 529.0;
ZS_STRIP = R * sin(180 - acos(49.5 / R));      // strip height above an arm's pivot (217.8)
D_TOP = ZS_STRIP - 12;                          // top arm set so the ball it strips lands AT the pendulum pivot (frame catch)
PSI_BOT = 259.6; PSI_TOP = 93.5; PSI_MID = (PSI_BOT + PSI_TOP) / 2;
REACH = 15.3;                             // stops reached by +-15.3 deg of swing (crank 40, anchor 150)
GAIN = (PSI_BOT - PSI_TOP) / (2 * REACH);
CR = 60; CRK = norm([60, 5]); AX = -226;                     // crank 60 (on the beam), anchor 226 off the pivot: stops by +-15.3
RB = 19.05 / 2;
N = 2;
function clamp(v, a, b) = min(max(v, a), b);
function psi_a(x) = clamp(PSI_MID - GAIN * x, PSI_TOP, PSI_BOT);      // y- arms: top at +TH
function depth(k) = D_TOP + (N - 1 - k) * PITCH;                     // k 0 = bottom arm; the top arm's pivot is 205.8 below the pendulum pivot
function side(k) = (k % 2 == 0) ? -1 : 1;
function psi(k) = psi_a(side(k) < 0 ? th : -th);
function up(k) = (side(k) < 0 ? thdot : -thdot) > 0;                 // arm k moving bottom -> top
function cupang(k) = side(k) < 0 ? -CUP_ANG : CUP_ANG;                // the y- arm is the same part turned over (mirrored in this view)
function crank(k) = psi(k) - cupang(k) + (side(k) < 0 ? atan2(-5, -60) : atan2(5, 60));   // the SK8 stub's angle
CUP_ANG = atan2(15, 269);                 // cup (s 350, n 40) from the pivot (s 81, n 25), KP08-side up

module beam(l, w = 15) { cube([l, w, w]); }
module ball() { color("SteelBlue") sphere(r = RB, $fn = 24); }

// one arm in its own frame: pivot at the origin, the cup at (222.5, 20) (angle CUP_ANG); y = the arm's side
module arm(s, crank_out) {
    // frame: the pivot at the origin, x along the beam toward the magnet, z across toward the KP08 edge.
    // beam centreline at z -25 (KP08 bore 25 off it), from x -81 (short end) to x 319
    color("Silver") translate([-81, s > 0 ? 20 : -40, -35]) cube([400, 20, 20]);
    color("DimGray") translate([-27.5, s > 0 ? 20 : -40, -15]) cube([55, 20, 10]);                     // KP08 (approx)
    cx = crank_out ? -60 : 60;                                                                         // crank SK8
    color("DimGray") translate([cx - 21, s > 0 ? 20 : -40, -15]) cube([42, 20, 10]);
    color("Gainsboro") translate([cx, 0, 5]) rotate([90, 0, 0]) cylinder(d = 8, h = 90, center = true, $fn = 12);
    // magnet holder 100 x 100 at the far end, bottom edge flush with the beam's far edge, cup on the KP08 side
    color("BurlyWood", .9) translate([319 - 100, s > 0 ? 14.74 : -20, -45]) cube([100, 5.26, 100]);
    color("Black") translate([269, s > 0 ? 14.6 : -14.6, 15]) rotate([90, 0, 0]) cylinder(r = 6, h = 1, center = true, $fn = 24);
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
    translate([-260, 40, 180]) cube([520, 20, 20]);                                    // top beam (y+ side)
    translate([-10, 40, -20]) cube([20, 20, 200]);                                     // post down to the pivot
    translate([0, 10, 0]) rotate([-90, 0, 0]) cylinder(d = 8, h = 40, $fn = 16);       // pendulum pivot, from the y+ side
    // frame-fixed catch at the pivot + downhill chute (the start of the track / clock)
    translate([-36, -12.6, -RB - 3]) cube([26, 25.2, 3]);
    translate([-36, -12.6, -RB - 3]) rotate([0, 6, 0]) translate([-300, 0, 0]) cube([300, 25.2, 3]);
    translate([-38.6, -12.6, -RB - 3]) cube([2.6, 25.2, 3]);
    translate([AX, 0, 0]) rotate([90, 0, 0]) cylinder(d = 8, h = 120, center = true, $fn = 16);   // drive anchor stub
    translate([AX - 10, -70, -10]) cube([20, 20, 210]);
}
// fabric catch funnel (fixed), under the hopper
color("Khaki", .15) translate([0, 0, -depth(0) - 260]) cylinder(r1 = 40, r2 = 300, h = 160, $fn = 32);

// ---------------- pendulum
rotate([0, th, 0]) {
    color("LightSlateGray") translate([-10, -10, -depth(0) - 230]) cube([20, 20, depth(0) + 330]);   // F (runs ~100 above the pivot)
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
        color("Orange") translate([L * 0.45, 0, 0]) rotate([0, 90, 0]) cylinder(d = 14, h = 40, $fn = 12);   // spring
    }
}
rod([AX, 0], pin(N - 1), -45, "Crimson");
for (k = [0 : N - 2]) rod(pin(k + 1), pin(k), (k % 2 == 0) ? 45 : -45, "RoyalBlue");
// ball on the frame catch while the top arm is at its top stop
if (psi(N - 1) <= PSI_TOP + 0.5) translate([-19.5, 0, 0]) ball();
