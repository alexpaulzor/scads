// Ring lift test section (2026-12-18): two lanes, M (centre) against the two F beams, all in one plane (y = 0).
// Plain soldered 14ga rings hooked through notches in doubled ply strips in the lane-facing slots; face plates with
// a window per ring (the window's bottom edge is the rest stop). Numbers and the simulated cycle come from
// ring_lift_geom.py (ring_lift_params.scad); this file only draws.
include <ring_lift_params.scad>

FRAME = 0;                // 0 .. NF-1 (the cycle: M up, then down)
EX = 0;                   // explode 0..1
HIDE_FR = false;          // hide the right F beam and its strip/plate (look into the right lane from +x)
ONLY = "all";             // "all" | "cassette" (one strip segment + its plate + rings + screws, exploded)
SHOW_EXIT = true;
$fn = 36;

s = FR_S[FRAME];
A = FR_A[FRAME];          // ring angles: M0..M(NK-1), F0..F(NK-1)
XM = 10; XF = 10 + W;     // right lane: M's face, F's face
SEG = 2 * P;              // strip / plate segment: two ring positions, joints half-way between rings
C_AL = "#b8bcc2"; C_SA = "#d4a373"; C_SB = "#c08a55"; C_PL = "#e9c46a"; C_RING = "#c9553b"; C_BALL = "#d8d8d8";
C_BOLT = "#264653"; C_TNUT = "#7f8c8d"; C_EXIT = "#6d597a"; C_RAMP = "#b5838d";
function ex(v) = v * EX;
function mz(k) = k * P + B + s;
function fz(k) = k * P;

module ext2020(z0, z1) {
    difference() {
        translate([-10, -10, z0]) cube([20, 20, z1 - z0]);
        for (r = [0, 90, 180, 270]) rotate([0, 0, r]) translate([7, -3.1, z0 - 1]) cube([4, 6.2, z1 - z0 + 2]);
    }
}

// one ring: pivot (back wire centre) at p, reaching sx (+1: +x), folded a degrees
module ring(p, sx, a) {
    translate(p) rotate([0, sx > 0 ? -a : a, 0]) translate([sx * D / 2, 0, 0])
        color(C_RING) rotate_extrude($fn = 48) translate([D / 2, 0]) circle(RW, $fn = 12);
}

// a strip segment (two ply3 layers on edge) on a face at xface facing sx, covering z0..z0+SEG, ring notches at zr
module strip_segment(xface, sx, z0, zr, layer) {
    x_in = xface - sx * SLOT_DEPTH;            // the slot bottom
    y0 = layer == 0 ? -T : 0;
    color(layer == 0 ? C_SA : C_SB) difference() {
        translate([min(x_in, xface + sx * STRIP_TOP), y0, z0]) cube([SLOT_DEPTH + STRIP_TOP, T, SEG - 0.3]);
        for (z = zr) translate([min(x_in, xface + sx * (XP + 1.15)) - 0.01, y0 - 1, z - 1.15])
            cube([SLOT_DEPTH + XP + 1.15 + 0.02, T + 2, 2.3]);
        for (zj = [z0, z0 + SEG]) translate([min(xface + sx * (STRIP_TOP - 2.75), xface + sx * STRIP_TOP) - 0.01, y0 - 1, zj - 5])
            cube([2.77, T + 2, 10]);
    }
}

module plate_segment(xface, sx, z0, zr) {
    color(C_PL) difference() {
        translate([min(xface, xface + sx * PLATE), -20, z0]) cube([PLATE, 40, SEG - 0.3]);
        translate([min(xface, xface + sx * PLATE) - 1, -T - 0.1, z0 - 1]) cube([PLATE + 2, 2 * T + 0.2, SEG + 2]);
        for (z = zr) translate([min(xface, xface + sx * PLATE) - 1, -WIN[0], z + WIN[1]]) cube([PLATE + 2, 2 * WIN[0], WIN[2] - WIN[1]]);
        for (zj = [z0, z0 + SEG]) translate([xface, 0, zj]) rotate([0, 90, 0]) cylinder(d = 10.2, h = 2 * PLATE + 2, center = true);
    }
}

module joint_screw(xface, sx, zj) {
    color(C_BOLT) translate([xface + sx * (STRIP_TOP - 2.75 / 2), 0, zj]) rotate([0, 90, 0]) cylinder(d = 9.5, h = 2.75, center = true);
    color("#555") translate([xface + sx * (STRIP_TOP - 2.75 / 2), 0, zj]) rotate([0, sx > 0 ? -90 : 90, 0]) cylinder(d = 5, h = 10);
    color(C_TNUT) translate([min(xface - sx * SLOT_DEPTH, xface - sx * (SLOT_DEPTH - 4)), -5, zj - 5]) cube([4, 10, 10]);
}

// everything on one lane-facing face: strip segments + plates + screws + rings
module face_parts(xface, sx, zrings, angs, seg_z0s, explode_dir) {
    for (z0 = seg_z0s) {
        zr = [for (z = zrings) if (z > z0 && z < z0 + SEG) z];
        translate([sx * ex(26), 0, 0]) { strip_segment(xface, sx, z0, zr, 0); }
        translate([sx * ex(26), ex(14), 0]) strip_segment(xface, sx, z0, zr, 1);
        translate([sx * ex(12), 0, 0]) plate_segment(xface, sx, z0, zr);
        for (zj = [z0, z0 + SEG]) translate([sx * ex(40), 0, 0]) joint_screw(xface, sx, zj);
    }
    for (i = [0 : len(zrings) - 1]) translate([sx * ex(55), 0, 0]) ring([xface + sx * XP, 0, zrings[i]], sx, angs[i]);
}

module lane(mirror_x) {
    mz_list = [for (k = [0 : NK - 1]) mz(k)];
    fz_list = [for (k = [0 : NK - 1]) fz(k)];
    m_seg = [for (j = [0 : NK / 2 - 1]) B - P / 2 + j * SEG + s];
    f_seg = [for (j = [0 : NK / 2 - 1]) -P / 2 + j * SEG];
    face_parts(XM, 1, mz_list, [for (k = [0 : NK - 1]) A[k]], m_seg);
    if (!(HIDE_FR && !mirror_x)) {
        face_parts(XF, -1, fz_list, [for (k = [0 : NK - 1]) A[NK + k]], f_seg);
        color(C_AL) translate([XF + 10, 0, 0]) ext2020(-P / 2 - 10, (NK - 1) * P + P / 2 + 12);
    }
    // balls
    for (b = FR_B[FRAME]) color(C_BALL) translate([XM + b[0], 0, b[1]]) sphere(R, $fn = 40);
    // entry: a ramp from the back down onto F's ring 0 (the cup)
    color(C_RAMP) translate([XF - CF[0] - 9, 13, -1]) rotate([8, 0, 0]) translate([0, 0, -T]) cube([18, 60, T]);
    color(C_RAMP) for (dx = [-9 - T, 9]) translate([XF - CF[0] + dx, 13, -1]) rotate([8, 0, 0]) translate([0, 0, -T]) cube([T, 60, 22]);
    // exit (concept, not simulated): a 30° ceiling over the top ring pushes the top ball back (+y) over its ring's
    // rim, onto a shelf behind
    if (SHOW_EXIT) {
        top = (NK - 1) * P + B + S / 2;
        color(C_EXIT) translate([XM + 3, 0, 0]) multmatrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, tan(30), 1, top + 6.1]])
            translate([0, -10, 0]) cube([W - 6, 24, 3]);
        color(C_EXIT) translate([XM + 3, 13, top - 2]) rotate([-8, 0, 0]) translate([0, 0, -T]) cube([W - 6, 50, T]);
    }
}

module all() {
    color(C_AL) translate([0, 0, s]) ext2020(B - P - 10, (NK - 1) * P + B + P + 10);
    lane(false);
    mirror([1, 0, 0]) lane(true);
}

module cassette() {
    // one M strip segment (two layers), its plate, two rings, the two joint screws: exploded
    zr = [B, B + P];
    z0 = B - P / 2;
    translate([0, 0, 0]) strip_segment(XM, 1, z0, zr, 0);
    translate([0, 16, 0]) strip_segment(XM, 1, z0, zr, 1);
    translate([16, 0, 0]) plate_segment(XM, 1, z0, zr);
    for (z = zr) translate([36, 0, 0]) ring([XM + XP, 0, z], 1, 0);
    for (zj = [z0, z0 + SEG]) translate([28, 0, 0]) joint_screw(XM, 1, zj);
}

if (ONLY == "cassette") cassette(); else all();
