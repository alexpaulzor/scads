// Whole pendulum lift as Claude understands it (2026-12-11): a sketch to check the layout, not a cut design.
//
// World: X = depth (+X toward the viewer, -X the wall), Y = swing (in the wall plane), Z up.
// Linkage: parallel four-bar from Alex's 48" 2020 bars: top axles 380 apart, shelf axles 380 apart, SK8s 1055 apart
// on each bar (both on the same face, so each bar is just offset 30 from its axle line). Axles turn in KP08s on the
// frame (top) and on the rig's shelf (bottom). Period ~2.00 s, +-300 at the rig bottom (lift_linkage_calc.html).
// Rig: turned 45 deg (rig x/y are the section Alex confirmed for pendulum_bottom.py: F spine at x 0, M's side beams at
// x +-40, lanes at x +-20, y through the layers), standing on the shelf. Rig +y (M's front keeper) faces the viewer.
// M drive: a static link from the top frame down to a crossbeam at M's bottom. Same length as the bars (1055 tall),
// its top pivot E = 57.3 sideways (swing direction) from plumb -> 34 stroke. M guided by a 400 x 8 rod with a
// linear bearing near each end, on the side opposite the crossbeam. The link and crossbeam are on the wall side so
// nothing hangs in front of the column.
// Loading: M's bottom position is solid; the loader comes in from F's back (rig -y), through F's keeper, into M's
// first open hole (30 above the solid spot, with M down). Top exit: not drawn yet.
//
//   python3 marbles/clock/pendulum_apparatus_render.py    -> marbles/views/pendulum_apparatus.png (4 views)

$fn = 24;
t_fixed = -1;
t = t_fixed >= 0 ? t_fixed : $t;

// ---- linkage
L = 1055;            // SK8 axle spacing on each bar
HALF = 190;          // axles at Y = +-HALF (380 apart, top and bottom)
AMP = 300;           // swing at the rig bottom
TH = asin(AMP / L);  // 16.52 deg
BAR = 1219.2;        // 48" bar, uncut
OB = 30;             // bar past the bottom axle
BAR_OFF = 30;        // bar centreline outward of its axle line (SK8 axis 20 off its base + half the bar)
X_BAR = 100;         // bars at X = +-X_BAR
X_KP = 80;           // KP08s at X = +-X_KP
// ---- rig and shelf
Z_PLATE = 30; PT = 6;
Z0 = Z_PLATE + PT;   // rig local z = 0 (top of the shelf plate)
Z_AX = Z0 + 20 + 15; // shelf axles: KP08 (centre 15) on a 2020 cross beam on the plate
ZP = Z_AX + L;       // top axles
RIG_ROT = -45;
T = 2.63; BALL = 19.05; HOLE = 21.2; PITCH = 30; NPOS = 32;
Z_F0 = 35;           // F hole k at rig z Z_F0 + 30k (k = 0, 1 solid); M hole k at Z_F0 + 15 + 30k + s (k = 0 solid)
RIG_H = 1000;
// ---- drive
E = 57.3;            // static link's top pivot, sideways from plumb (swing direction)
ZR_PIN = 45;         // crossbeam pin height on M (rig z, M at mid stroke)
X_PIN = -72;         // the static link swings in the plane X = X_PIN: wall side, clear of the rig and the bars
c45 = cos(45);
PIN_Y = c45 * (10 + 40);   // the crossbeam runs along -X (toward the wall) from M's -x side beam (rig (-40, 10))

// ---- motion
th = TH * sin(360 * t);
DY = L * sin(th); DZ = L * (1 - cos(th));
function s_of(a) = let(dx = L * sin(a) - E, ell = sqrt(E * E + L * L)) L - sqrt(ell * ell - dx * dx) - L * (1 - cos(a));
s = s_of(th);

module ext(len) difference() {                      // 2020 along +z
    translate([-10, -10, 0]) cube([20, 20, len]);
    for (r = [0, 90, 180, 270]) rotate([0, 0, r]) translate([7, -3, -1]) cube([4, 6, len + 2]);
}
module ext_x(x0, x1) translate([x0, 0, 0]) rotate([0, 90, 0]) ext(x1 - x0);
module ext_y(y0, y1) translate([0, y1, 0]) rotate([90, 0, 0]) ext(y1 - y0);
module rod_x(x0, x1, d = 8) translate([x0, 0, 0]) rotate([0, 90, 0]) cylinder(d = d, h = x1 - x0);
module kp08() color("#555") difference() { translate([-6.5, -27.5, -15]) cube([13, 55, 28]); rotate([0, 90, 0]) cylinder(d = 9, h = 20, center = true); }
module sk8(dir) color("#ccc") translate([-7, dir > 0 ? -12.8 : -20, -21]) cube([14, 32.8, 42]);   // axis at the origin, base toward +-Y

// ---------------------------------------------------------------- fixed frame (wall side and hangers not drawn)
module frame() {
    color("#222") for (sy = [-HALF, HALF]) translate([0, sy, ZP - 25]) ext_x(-X_KP - 10, X_KP + 10);   // KP08s sit on these
    for (sx = [-X_KP, X_KP], sy = [-HALF, HALF]) translate([sx, sy, ZP]) kp08();
    // the static link's top beam: along Y over X_PIN, on two short posts, above the pivot
    color("#222") {
        translate([X_PIN, 0, ZP + 40]) ext_y(-HALF - 10, HALF + 10);
        for (sy = [-HALF, HALF]) translate([X_PIN, sy, ZP - 15]) ext(45);
    }
    color("#888") translate([X_PIN - 3, PIN_Y + E - 8, Z0 + ZR_PIN + L]) cube([6, 16, ZP + 30 - (Z0 + ZR_PIN + L)]);   // hanger to the pivot
}

// ---------------------------------------------------------------- the four bars + axles
module links() {
    for (sy = [-HALF, HALF]) {
        A = [sy, ZP]; P = [sy + DY, Z_AX + DZ];
        color("silver") translate([0, sy, ZP]) rod_x(-X_BAR - 20, X_BAR + 20);
        for (sx = [-X_BAR, X_BAR]) {
            translate([sx, sy, ZP]) rotate([th, 0, 0]) {
                color("#2f6690") translate([0, sign(sy) * BAR_OFF, -L - OB]) ext(BAR);
                sk8(sign(sy)); translate([0, 0, -L]) sk8(sign(sy));
            }
        }
    }
}

// ---------------------------------------------------------------- the shelf (moves with the rig, never rotates)
module shelf() translate([0, DY, DZ]) {
    color("#b5733a") translate([-95, -HALF - 15, Z_PLATE]) cube([170, 2 * HALF + 30, PT]);
    color("#222") for (sy = [-HALF, HALF]) translate([0, sy, Z0 + 10]) ext_x(-X_KP - 10, X_KP + 10);
    for (sx = [-X_KP, X_KP], sy = [-HALF, HALF]) translate([sx, sy, Z_AX]) kp08();
    color("silver") for (sy = [-HALF, HALF]) translate([0, sy, Z_AX]) rod_x(-X_BAR - 20, X_BAR + 20);
}

// ---------------------------------------------------------------- the rig, in its own frame (x across, y layers, z up from the plate)
module plate_xz(x0, x1, y0, z0, z1, holes = [], col = "tan", a = 1)
    color(col, a) difference() {
        translate([x0, y0, z0]) cube([x1 - x0, T, z1 - z0]);
        for (h = holes) translate([h[0], y0 - 1, h[1]]) rotate([-90, 0, 0]) cylinder(d = HOLE, h = T + 2);
    }
module rig() {
    // F: spine, double sieve (+y face), double keeper (-y face, with the two loader holes)
    color("#bbb") ext(RIG_H);
    plate_xz(-35.9, 35.9, 10, Z_F0 - 15, Z_F0 - 15 + NPOS * PITCH,
             [for (k = [2 : NPOS - 1], x = [-20, 20]) [x, Z_F0 + PITCH * k]], "tan");
    plate_xz(-35.9, 35.9, -10 - T, Z_F0 - 15, Z_F0 - 15 + NPOS * PITCH,
             [for (x = [-20, 20]) [x, Z_F0 + 15 + PITCH - 17]], "burlywood", 0.8);
    // M (slides by s): side beams, single sieves (-y face, bottom spot solid), front keeper (+y), crossbeam, bearings
    translate([0, 0, s]) {
        for (sx = [-40, 40]) color("#ddd") translate([sx, 10, Z_F0]) ext(RIG_H - Z_F0 - 10);
        for (sg = [-1, 1])
            plate_xz(sg > 0 ? 4 : -50, sg > 0 ? 50 : -4, -T, Z_F0, Z_F0 + NPOS * PITCH,
                     [for (k = [1 : NPOS - 1]) [sg * 20, Z_F0 + 15 + PITCH * k]], "wheat");
        plate_xz(-50, 50, 20, Z_F0 + 30, Z_F0 + NPOS * PITCH, [], "LightCyan", 0.35);   // front keeper (clear)
        for (z = [70, 380]) color("#555") translate([50, 10 - 17, z]) cube([22, 34, 30]);   // linear bearings on M (+x side)
    }
    // guide: 400 rod in two SK8s on a post standing on the plate (rig side), opposite the crossbeam
    color("#222") translate([91, 10, 0]) ext(470);
    color("silver") translate([61, 10, 30]) cylinder(d = 8, h = 400);
    for (z = [40, 440]) color("#ccc") translate([81 - 32.8, 10 - 21, z - 7]) cube([32.8, 42, 14]);
    // loader stubs: from F's back (-y), sloping 3 deg down into M's first open hole (M down)
    for (x = [-20, 20]) color("sienna") translate([x, -10 - T, Z_F0 + 15 + PITCH - 17 - BALL / 2 - T]) rotate([-3, 0, 0])
        translate([-12, -150, 0]) { cube([24, 150, T]); for (w = [-12 - T, 12]) translate([w, 0, 0]) cube([T, 150, 16]); }
    // balls: the column in F's holes (M's at the ends of the stroke are 2 off), and two queued in each loader
    for (x = [-20, 20]) {
        for (k = [2 : NPOS - 2]) color("LightSteelBlue") translate([x, 5, Z_F0 + PITCH * k]) sphere(d = BALL);
        for (q = [0 : 2]) color("LightSteelBlue") translate([x, q == 0 ? 2 : -10 - T - 12 - 20 * q, Z_F0 + 15 + PITCH - 17 + s + 17 * (q == 0 ? 1 : 0) + (q > 0 ? (12 + 20 * q) * tan(3) : 0)]) sphere(d = BALL);
    }
}
module rig_world() translate([0, DY, DZ + Z0]) rotate([0, 0, RIG_ROT]) rig();

// crossbeam on M's -x side beam, along world -X (toward the wall) out to the pin (moves with the rig and M)
module crossbeam() translate([0, DY, DZ + Z0 + s]) {
    color("#ddd") translate([0, PIN_Y, ZR_PIN]) ext_x(X_PIN - 12, -c45 * 30);
    color("gold") translate([X_PIN, PIN_Y, ZR_PIN]) rod_x(-8, 4, 6);
}
// the static link: top pivot fixed, bottom on the pin
module static_link() {
    Q = [PIN_Y + E, Z0 + ZR_PIN + L];
    S = [PIN_Y + DY, Z0 + ZR_PIN + DZ + s];
    a = atan2(S[0] - Q[0], Q[1] - S[1]);
    color("gold") translate([X_PIN, Q[0], Q[1]]) rotate([a, 0, 0]) translate([0, 0, -norm(S - Q)]) cylinder(d = 8, h = norm(S - Q));
    color("gold") translate([X_PIN, Q[0], Q[1]]) rod_x(-8, 4, 6);
}

frame(); links(); shelf(); rig_world(); crossbeam(); static_link();
color("#e5e5e5") translate([-150, -520, -2]) cube([300, 1040, 2]);              // floor line

echo(str("TH ", TH, " | s at +end ", s_of(TH), " at -end ", s_of(-TH), " | stroke ", abs(s_of(TH) - s_of(-TH)),
         " | top axles z ", ZP, " | shelf axles z ", Z_AX, " | static link top pivot z ", Z0 + ZR_PIN + L,
         " | rig top z at rest ", Z0 + RIG_H, " | now th ", th, " s ", s));
