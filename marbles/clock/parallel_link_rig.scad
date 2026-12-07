// Parallel-link lift rig (sketch, not a cut design). The 1 m lift rig (F + M + sieves) hangs on two swing
// frames, front and back. Each frame = a top 8 mm shaft in pillow blocks on the fixed frame + two 2020 side bars
// (outside the rig) + a bottom 8 mm shaft fixed to the rig's yoke. Top shafts 2A apart, bottom shafts 2A apart,
// all bars the same length -> the 4 pivots are always a parallelogram -> the rig moves but never rotates.
// M (the sliding half of the lift) is driven by a lever fixed to the back-right bar at its lower pivot: the bar
// turns +-TH relative to the rig, so the lever tip moves M up and down +-STROKE/2.
//
// Axes: x along the shafts, y = swing, z up. View > Animate (FPS 10, Steps 40), or:
//   python3 marbles/clock/parallel_link_render.py   -> marbles/views/parallel_link_rig.gif
//
// Numbers: bar length L for a 2 s period with 2020 bars (0.572 kg each incl. bearing) and a rig of 3.44 kg
// (3 x 1 m 2020 at 0.5 kg, 40 balls x 28.4 g, 50 M5 + T-nut, ~0.3 kg wood, yoke + shafts): L = 1084.2.
// ASSUMED: pivots 30 below the 48" frame top, rig bottom at z 30, shafts at y +-60.

t_fixed = -1;
t = t_fixed >= 0 ? t_fixed : $t;

FRAME = 1219.2;               // 48" black frame
Z_PIV = FRAME - 30;           // top shafts
L = 1084.2;                   // pivot to pivot
A = 60;                       // shafts at y = +-A
SWING = 300;                  // 600 mm end to end at the rig
TH = asin(SWING / L);         // 16.06 deg
STROKE = 34;
LEVER = STROKE / 2 / sin(TH); // 61.4
X_BAR = 76;                   // side bars' centre plane
RIG_BOT = 30;
RIG = 1000;
BALL = 19.05;

ang = TH * sin(360 * t);
dy = L * sin(ang);
dz = L * (1 - cos(ang));
m_up = -LEVER * sin(ang);     // M relative to F (lever tip height change)

module ext2020(len) { // 2020 profile along +z, centred on x/y
    difference() {
        translate([-10, -10, 0]) cube([20, 20, len]);
        for (r = [0, 90, 180, 270]) rotate([0, 0, r]) translate([7, -3, -1]) cube([4, 6, len + 2]);
    }
}
module shaft_x(x0, x1) { translate([x0, 0, 0]) rotate([0, 90, 0]) cylinder(d = 8, h = x1 - x0, $fn = 24); }

// ---------------- fixed frame ----------------
color("#222") {
    translate([-160, 0, FRAME - 10]) rotate([0, 90, 0]) ext2020(320);             // top bar
    translate([-160, 0, -10]) rotate([0, 90, 0]) ext2020(320);                    // bottom bar
}
color("BurlyWood") translate([-110, -A - 25, FRAME - 20 - 6]) cube([220, 2 * A + 50, 6]);   // pivot plate under the top bar
for (s = [-A, A]) {
    color("silver") translate([0, s, Z_PIV]) shaft_x(-X_BAR - 25, X_BAR + 25);
    for (x = [-X_BAR - 22, X_BAR + 22]) color("#444") translate([x - 7, s - 16, Z_PIV - 13]) cube([14, 32, 26 + 7]);  // pillow blocks
}

// ---------------- swing bars ----------------
for (s = [-A, A]) for (x = [-X_BAR, X_BAR])
    translate([x, s, Z_PIV]) rotate([ang, 0, 0]) {
        color("SteelBlue") translate([0, 0, -L - 15]) ext2020(L + 30);
        // M lever: on the back-right bar only, fixed to it at the lower pivot, horizontal toward -y at rest
        if (s > 0 && x > 0) color("Crimson") translate([-10 - 3, -LEVER - 6, -L - 6]) cube([3, LEVER + 12, 12]);
    }

// ---------------- the rig (translates by dy, dz; never rotates) ----------------
translate([0, dy, dz]) {
    // F: one 2020 spine
    color("#bbb") translate([0, 0, RIG_BOT]) ext2020(RIG);
    // M: two 2020 side beams, 10 toward +y, slide up/down by m_up
    for (x = [-40, 40]) color("#ddd") translate([x, 10, RIG_BOT + 40 + m_up]) ext2020(RIG - 60);
    // sieves / keepers, see-through (schematic)
    color("Tan", 0.35) {
        translate([-36, -10 - 2.63, RIG_BOT + 20]) cube([72, 2.63, RIG - 20]);           // F keeper
        translate([-50, 20, RIG_BOT + 60 + m_up]) cube([100, 2.63, RIG - 80]);           // M keeper
    }
    // balls in the two lanes (static here; the real lift steps them up)
    for (x = [-20, 20], k = [0 : 2 : 30]) color("LightSteelBlue") translate([x, 5, RIG_BOT + 45 + 30 * k]) sphere(d = BALL, $fn = 16);
    // yoke: front plate on F + two side plates carrying both bottom shafts
    color("Peru") {
        translate([-64, -10 - 2.63 - 6, Z_PIV - L - 20]) cube([128, 6, 40]);
        for (x = [-64, 58]) translate([x, -A - 14, Z_PIV - L - 14]) cube([6, 2 * A + 28, 28]);
    }
    for (s = [-A, A]) color("silver") translate([0, s, Z_PIV - L]) shaft_x(-X_BAR - 15, X_BAR + 15);
    // drop link: from the lever tip (moves with the bar) up to a tab on M's right beam
    tip_y = A - LEVER * cos(ang);  // in the rig frame (lever pivots on the rig's shaft)
    tip_z = Z_PIV - L - LEVER * sin(ang);
    color("Crimson") translate([X_BAR - 14.5, tip_y - 1.5 + 0, tip_z]) cube([3, 3, 70]);
    color("#ddd") translate([40, tip_y - 6, tip_z + 64]) cube([X_BAR - 40 - 11, 12, 6]);
}
