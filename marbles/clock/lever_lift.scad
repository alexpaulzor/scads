// Lever lift on the pendulum, "as we have it now" (2026-12-25). Animate with $t (one pendulum period).
// World: pendulum pivot at the origin, x across, y along the rods, z up. Units mm.
// F (2020) hangs from the pivot and swings +-TH in the x-z plane (the disc/lever plane).
// 3 arms (1515 x 300) alternate sides of F, 424 apart (lift ~1.27 m). Each turns on an 8 mm rod: SK8 on F's +x face;
// KP08 on the arm + a 50 mm sister 1515 with a 2nd KP08. The magnet holder (f103-f105, 100x100) sits at the far end,
// flag on the KP08 side, so the cup is 223.4 from the pivot.
// Stops: psi 257.2 (bottom: the cup at F, ready at the shelf) and 94.3 (top: the cup past F, F strips the ball).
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
R = 223.4; XP = 30; PITCH = 423.7;
ZS_STRIP = R * sin(180 - acos(49.5 / R));      // strip height above an arm's pivot (217.8)
D_TOP = ZS_STRIP - 12;                          // top arm set so the ball it strips lands AT the pendulum pivot (frame catch)
PSI_BOT = 257.2; PSI_TOP = 94.3; PSI_MID = (PSI_BOT + PSI_TOP) / 2;
REACH = 15.3;                             // stops reached by +-15.3 deg of swing (crank 40, anchor 150)
GAIN = (PSI_BOT - PSI_TOP) / (2 * REACH);
CR = 40; AX = -150;
RB = 19.05 / 2;
N = 3;
function clamp(v, a, b) = min(max(v, a), b);
function psi_a(x) = clamp(PSI_MID - GAIN * x, PSI_TOP, PSI_BOT);      // y- arms: top at +TH
function depth(k) = D_TOP + (N - 1 - k) * PITCH;                     // k 0 = bottom arm; the top arm's pivot is 205.8 below the pendulum pivot
function side(k) = (k % 2 == 0) ? -1 : 1;
function psi(k) = psi_a(side(k) < 0 ? th : -th);
function up(k) = (side(k) < 0 ? thdot : -thdot) > 0;                 // arm k moving bottom -> top
function crank(k) = psi(k) - PSI_MID + (side(k) < 0 ? 0 : 180);       // y-: past the fulcrum; y+: magnet side
CUP_ANG = atan2(20, 222.5);

module beam(l, w = 15) { cube([l, w, w]); }
module ball() { color("SteelBlue") sphere(r = RB, $fn = 24); }

// one arm in its own frame: pivot at the origin, the cup at (222.5, 20) (angle CUP_ANG); y = the arm's side
module arm(s) {
    // 1515 arm: centreline from the KP08 end; pivot at (27.5 along, 22.5 across)
    {
        color("Silver") translate([-27.5, s > 0 ? 20 : -35, -22.5 - 7.5]) cube([300, 15, 15]);
        color("DimGray") translate([-27.5, s > 0 ? 20 : -35, -7.5 - 15]) cube([55, 15, 7.5]);            // KP08 (approx)
        color("Silver") translate([-27.5, s > 0 ? 6 : -19, -22.5 - 7.5]) cube([50, 13, 15]);            // sister 1515
        // magnet holder: 100 x 100, bottom edge flush with the arm's far edge, cup on the KP08 side
        color("BurlyWood", .9) translate([222.5 - 50, s > 0 ? 14.74 : -20, -22.5 - 7.5]) cube([100, 5.26, 100]);
        color("Black") translate([222.5, s > 0 ? 14.6 : -14.6, 20]) rotate([90, 0, 0]) cylinder(r = 6, h = 1, center = true, $fn = 24);
    }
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
        translate([XP, 0, z0]) rotate([0, -(psi(k) - CUP_ANG), 0]) arm(s);
        // crank plate + pin
        cp = [XP + CR * cos(crank(k)), z0 + CR * sin(crank(k))];
        color("Tan") hull() { translate([XP, s * 9, z0]) rotate([90, 0, 0]) cylinder(r = 10, h = 2.63, center = true); translate([cp[0], s * 9, cp[1]]) rotate([90, 0, 0]) cylinder(r = 8, h = 2.63, center = true); }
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
function pin(k) = let(z0 = -depth(k), a = crank(k), p = [XP + CR * cos(a), z0 + CR * sin(a)])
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
