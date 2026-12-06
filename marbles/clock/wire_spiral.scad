// Wire spiral, assembled: one 2.05 wire spiral (laps P apart, DOWN per lap: outer laps higher, the marble spirals down
// and in, riding on one lap and leaning out on the next one up), a centre ring (RING_ID inside), and 8 stair supports
// (one under each jig spoke, every lap sitting on a tread). Numbers as spiral_jig_schematic.py.
P = 14.90;          // lap pitch (spacer 12.6 + wire 2.05 + 0.25)
DOWN = 10.10;       // drop per lap (the 18 c-c stair comb: sqrt(18^2 - P^2))
WIRE = 2.05;
RING_ID = 20;
R_RING = RING_ID / 2 + WIRE / 2;
R_OUT = 143.3;      // outermost lap
NSP = 8;
BALL = 19.05;
show_balls = true;
$fn = 10;

TURNS = (R_OUT - R_RING) / P;
SEG = 64;                                   // segments per turn
function sp(t) = [ (R_RING + P * t) * cos(360 * t), (R_RING + P * t) * sin(360 * t), DOWN * t ];   // t in turns
module wire_path(pts) { for (i = [0:len(pts) - 2]) hull() { translate(pts[i]) sphere(d = WIRE); translate(pts[i + 1]) sphere(d = WIRE); } }

// the spiral
color("silver") wire_path([for (i = [0:ceil(TURNS * SEG)]) sp(min(i / SEG, TURNS))]);
// the centre ring
color("silver") translate([0, 0, 0]) rotate_extrude($fn = 48) translate([R_RING, 0]) circle(d = WIRE);

// stair supports: in each spoke's radial plane, lap n there at r_n = R_RING + P (k/8 + n), z_n = DOWN (k/8 + n).
// Every lap sits ON A CORNER: a riser comes up directly under it, the lap rests on the riser's top corner, and the
// tread runs out from there (under the groove, below the marble) to the foot of the next riser, under the next lap.
// So nothing of the support rises into the groove between laps.
module stair(k) {
    a = 360 * k / NSP;
    f = k / NSP;
    n_max = floor((R_OUT - R_RING) / P - f);
    r = function (n) R_RING + P * (f + n);
    z = function (n) DOWN * (f + n) - WIRE;                     // the corner under lap n (wires touching)
    pts = concat(
        [[r(0), 0, z(0) - DOWN * 0.6]],                          // a short leg up to the first corner
        [for (n = [0:n_max]) each concat([[r(n), 0, z(n)]],      // corner under lap n
                                         n < n_max ? [[r(n + 1), 0, z(n)]] : [[r(n) + P * 0.4, 0, z(n)]])]   // tread out
    );
    color("peru") rotate(a) wire_path(pts);
}
for (k = [0:NSP - 1]) stair(k);

// marbles: in the groove between lap n (support, inside / lower) and lap n+1 (guard, outside / higher)
h = sqrt(pow(BALL / 2 + WIRE / 2, 2) - pow(sqrt(P * P + DOWN * DOWN) / 2, 2));
D = sqrt(P * P + DOWN * DOWN);
module ball_at(t) {           // t: the support lap's position (turns)
    r = R_RING + P * t; z = DOWN * t;
    rc = r + P / 2 - h * DOWN / D; zc = z + DOWN / 2 + h * P / D;
    color("steelblue", 0.85) translate([rc * cos(360 * t), rc * sin(360 * t), zc]) sphere(d = BALL, $fn = 32);
}
if (show_balls) for (t = [1.1, 2.6, 4.35, 6.2, 7.5]) ball_at(t);
