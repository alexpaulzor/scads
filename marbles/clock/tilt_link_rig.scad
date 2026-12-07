// "Leaning" four-bar lift rig (sketch, not a cut design). Like the parallel-link rig, but the two top pivots are a
// little wider apart (2*B) than the two pivots on the rig (2*b). The rig then leans INTO the swing: at each end
// the outer end of every sieve is lower (real tilt), and the stop-and-reverse throws the balls the same way.
// B = b is the plain parallel-link rig (no real tilt). Too wide a B and the rig falls over (see NOTES / the sweep).
//
// Axes: x along the pivots, y = swing, z up. Animate: View > Animate (FPS 10, Steps 40), or
//   python3 marbles/clock/tilt_link_render.py      -> marbles/views/tilt_link_rig.gif
//
// Defaults (from the sweep, rig 3.44 kg, 2020 bars): L 900, b 60, B 75 -> period ~1.96 s, real tilt +5.7 deg at
// the ends, effective downhill 24.0 (bottom) .. 30.3 (top) deg. Q0 = link angle at the end of the swing for a
// +-300 move of the rig bottom (computed by the sweep for these numbers).

t_fixed = -1;
t = t_fixed >= 0 ? t_fixed : $t;

FRAME = 1219.2;
Z_PIV = FRAME - 30;
L = 900;
B = 75;                 // top pivots at y = +-B (slotted plate: 60 = parallel ... ~100)
b = 60;                 // rig pivots at y = +-b
Q0 = 22.2605;           // deg, left link angle at the +y end (from the sweep)
RIG = 1000;
LV = sqrt(L * L - (B - b) * (B - b));
Z_ATT = Z_PIV - LV;     // rig pivots at rest
RIG_BOT = 30;
HATT = Z_ATT - RIG_BOT; // rig pivots this far above the rig bottom (259)
X_BAR = 76;
STROKE = 34;
BALL = 19.05;
T0 = asin((B - b) / L);

// ---- four-bar solve (open branch), for the left link angle a (deg) ----
function p1(a) = [-B + L * sin(a), Z_PIV - L * cos(a)];
function p2(a) = let(P = p1(a), Q = [B, Z_PIV], v = Q - P, d = norm(v), r = 2 * b,
                     aa = (r * r - L * L + d * d) / (2 * d), h = sqrt(max(r * r - aa * aa, 0)),
                     base = P + aa * v / d, n = [-v[1], v[0]] / d,
                     c1 = base + h * n, c2 = base - h * n) c1[0] > c2[0] ? c1 : c2;     // open branch: the rig pivot to the right of p1
function phi(a) = let(P = p1(a), R = p2(a)) atan2(R[1] - P[1], R[0] - P[0]);
function barang(Q, P) = atan2(P[0] - Q[0], Q[1] - P[1]);      // rotation about x of a bar hanging from Q to P
function rel(a) = barang([B, Z_PIV], p2(a)) - phi(a);          // back-right bar relative to the rig
REL0 = rel(T0);
Q2E = barang([B, Z_PIV], p2(Q0));                             // right link angle at the +y end
QM = -Q2E;                                                     // left link angle at the -y end (symmetry)
LEVER = STROKE / 2 / sin(max(abs(rel(Q0) - REL0), abs(rel(QM) - REL0)));

s = sin(360 * t);
a = s >= 0 ? T0 + (Q0 - T0) * s : T0 + (T0 - QM) * s;

module ext2020(len) {
    difference() {
        translate([-10, -10, 0]) cube([20, 20, len]);
        for (r = [0, 90, 180, 270]) rotate([0, 0, r]) translate([7, -3, -1]) cube([4, 6, len + 2]);
    }
}
module shaft_x(x0, x1) { translate([x0, 0, 0]) rotate([0, 90, 0]) cylinder(d = 8, h = x1 - x0, $fn = 24); }

// fixed frame
color("#222") {
    translate([-160, 0, FRAME - 10]) rotate([0, 90, 0]) ext2020(320);
    translate([-160, 0, -10]) rotate([0, 90, 0]) ext2020(320);
}
color("BurlyWood") translate([-110, -B - 30, FRAME - 20 - 6]) cube([220, 2 * B + 60, 6]);
for (sy = [-B, B]) {
    color("silver") translate([0, sy, Z_PIV]) shaft_x(-X_BAR - 25, X_BAR + 25);
    for (x = [-X_BAR - 22, X_BAR + 22]) color("#444") translate([x - 7, sy - 16, Z_PIV - 13]) cube([14, 32, 33]);
}

module moving(a) {
    P = p1(a); R = p2(a); f = phi(a); r = rel(a) - REL0;
    m_up = -LEVER * sin(r);
    for (x = [-X_BAR, X_BAR]) {
        translate([x, -B, Z_PIV]) rotate([barang([-B, Z_PIV], P), 0, 0]) color("SteelBlue") translate([0, 0, -L - 15]) ext2020(L + 30);
        translate([x, B, Z_PIV]) rotate([barang([B, Z_PIV], R), 0, 0]) color("SteelBlue") translate([0, 0, -L - 15]) ext2020(L + 30);
    }
    // rig frame: origin midway between the rig pivots, rotated by phi about x
    translate([0, (P[0] + R[0]) / 2, (P[1] + R[1]) / 2]) rotate([f, 0, 0]) {
        color("#bbb") translate([0, 0, -HATT]) ext2020(RIG);                                   // F
        for (x = [-40, 40]) color("#ddd") translate([x, 10, -HATT + 40 + m_up]) ext2020(RIG - 60);   // M
        color("Tan", 0.35) {
            translate([-36, -12.63, -HATT + 20]) cube([72, 2.63, RIG - 20]);
            translate([-50, 20, -HATT + 60 + m_up]) cube([100, 2.63, RIG - 80]);
        }
        for (x = [-20, 20], k = [0 : 2 : 30]) color("LightSteelBlue") translate([x, 5, -HATT + 45 + 30 * k]) sphere(d = BALL, $fn = 16);
        color("Peru") {
            translate([-64, -18.6, -20]) cube([128, 6, 40]);
            for (x = [-64, 58]) translate([x, -b - 14, -14]) cube([6, 2 * b + 28, 28]);
        }
        for (sy = [-b, b]) color("silver") translate([0, sy, 0]) shaft_x(-X_BAR - 15, X_BAR + 15);
        // lever on the back-right bar (turns r vs the rig) + drop link up to M
        tip = [b - LEVER * cos(r), -LEVER * sin(r)];
        color("Crimson") {
            hull() { translate([X_BAR - 13, b, 0]) rotate([0, 90, 0]) cylinder(d = 12, h = 3); translate([X_BAR - 13, tip[0], tip[1]]) rotate([0, 90, 0]) cylinder(d = 10, h = 3); }
            translate([X_BAR - 16, tip[0] - 1.5, tip[1]]) cube([3, 3, 70]);
        }
        color("#ddd") translate([40, tip[0] - 6, tip[1] + 64]) cube([X_BAR - 40 - 14, 12, 6]);
    }
}
moving(a);
echo(str("LEVER ", LEVER, " HATT ", HATT, " rel+ ", rel(Q0) - REL0, " rel- ", rel(QM) - REL0));
