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

// stair supports: in each spoke's radial plane; lap n there at r = R_RING + P (k/8 + n), z = DOWN (k/8 + n).
// Each lap rests on a tread; between laps a riser goes up DOWN at the lap's outside... a stair climbing outward.
module stair(k) {
    a = 360 * k / NSP;
    f = k / NSP;
    n_max = floor((R_OUT - R_RING) / P - f);
    pts = concat(
        [[R_RING + P * f - P * 0.35, 0, DOWN * f - WIRE]],                                  // a short lead in
        [for (n = [0:n_max]) each [[R_RING + P * (f + n), 0, DOWN * (f + n) - WIRE],             // under lap n
                                   [R_RING + P * (f + n) + P * 0.5, 0, DOWN * (f + n) - WIRE],   // tread out to mid-gap
                                   [R_RING + P * (f + n) + P * 0.5, 0, DOWN * (f + n + 1) - WIRE]]]  // riser up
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
