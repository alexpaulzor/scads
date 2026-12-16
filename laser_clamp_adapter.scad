// LaserTree 10W (40 x 40 square body) -> 65 mm router clamp adapter, 3D printed in two halves.
//
// The clamp (65 bore, 40 tall) squeezes a round adapter onto the laser body, so the laser sits as stiff as the router
// did, right on the Z plate. The adapter is split through the body's centre, parallel to the laser's screw face:
//   SCREW half: covers the screw face; an "asterisk" of M3 slots (8 directions, starting 5 mm out from a centre hole)
//               so at least two of the laser's M3 holes land in slots whatever their pattern. Counterbored from outside
//               so the heads sit below the round surface.
//   PLAIN half: just round, wraps the opposite side.
// The screws only hold the halves to the laser against vibration; the clamp does the locating. A SPLIT_GAP between the
// halves lets the clamp close them onto the body. A top FLANGE sits on the clamp, so the laser returns to the same
// height after every swap. Relief channels down the two split faces clear the JST tab (about 10 wide x 4 out) and the
// air fitting, so the adapter can go anywhere along the body.
//
// ASSUMED: the laser's M3 holes are on a face NEXT TO the air-hose face and the JST face (those two are opposite each
// other). If the holes are on the hose or JST face, set SCREW_FACE_ROT = 90.
//
//   openscad -o laser_adapter_screw.stl -D 'part="screw"' laser_clamp_adapter.scad
//   openscad -o laser_adapter_plain.stl -D 'part="plain"' laser_clamp_adapter.scad
// Print each half lying on its flat split face (no supports; the slots then print as vertical holes).

part = "assembly";          // [assembly, screw, plain]

BODY = 40.0;                // laser body, square
BODY_CLR = 0.2;             // per side: snug, the clamp closes the split gap
CLAMP_D = 65.0;
OD = CLAMP_D - 0.2;         // slides into the clamp
CLAMP_H = 40.0;             // the clamp ring's height = the adapter's body height
FLANGE_H = 5.0;
FLANGE_D = CLAMP_D + 5.0;   // 5 mm more in diameter than the clamp (2.5 mm lip)
SPLIT_GAP = 1.0;            // between the halves, so the clamp can squeeze them onto the body
RELIEF_W = 12.0;            // channel down the middle of each split face (JST tab ~10 wide, air fitting)
RELIEF_D = 5.0;             // how far it goes into the wall (tab sticks out ~4)
SCREW_FACE_ROT = 0;         // 0: screw face at -y (the hose / JST faces are +-x, cut by the split)

M3 = 3.2;                   // slot / hole width
HEAD_D = 6.2;               // counterbore for M3 socket / button heads
FLOOR = 3.0;                // plastic under the heads: with M3x6, 3 mm of thread goes into the laser
HOLE_Z = CLAMP_H / 2;       // the asterisk's centre height (middle of the clamp)
SLOT_R0 = M3 / 2 + 5.0 + M3 / 2;   // slot centre-line starts here: 5 mm of solid between the hole and each slot
SLOT_R1 = 15.0;             // ... and ends here (stays inside the 40 face)

H = CLAMP_H + FLANGE_H;
S = BODY + 2 * BODY_CLR;
$fn = 128;

module ring() {
    difference() {
        union() {
            cylinder(d = OD, h = CLAMP_H);
            translate([0, 0, CLAMP_H]) cylinder(d = FLANGE_D, h = FLANGE_H);
        }
        translate([-S / 2, -S / 2, -1]) cube([S, S, H + 2]);
        // relief channels on the two faces the split cuts through (x = +-S/2)
        for (sx = [-1, 1]) translate([sx * (S / 2 + RELIEF_D / 2 - 0.5) - RELIEF_D / 2 - 0.5, -RELIEF_W / 2, -1])
            cube([RELIEF_D + 1, RELIEF_W, H + 2]);
    }
}

module slot2d(r0, r1, w) {   // a stadium along +x from r0 to r1
    hull() { translate([r0, 0]) circle(d = w, $fn = 32); translate([r1, 0]) circle(d = w, $fn = 32); }
}
module asterisk(w) {         // in the face plane (x across the face, y = up the laser)
    circle(d = w, $fn = 32);
    for (a = [0 : 45 : 315]) rotate(a) slot2d(SLOT_R0, SLOT_R1, w);
}
// the screw face is at y = -S/2; its outward normal is -y. Asterisk drawn in x-z on that face.
module screw_cuts() {
    face_y = -S / 2;
    // through holes / slots: from inside the bore out past the surface
    translate([0, face_y + 0.01, HOLE_Z]) rotate([90, 0, 0]) linear_extrude(OD) asterisk(M3);
    // counterbores: from FLOOR out from the face, out past the surface
    translate([0, face_y - FLOOR, HOLE_Z]) rotate([90, 0, 0]) linear_extrude(OD) offset(r = (HEAD_D - M3) / 2) asterisk(M3);
}

module half(which) {
    rotate([0, 0, SCREW_FACE_ROT]) {
        if (which == "screw")
            difference() {
                intersection() { ring(); translate([-50, -50, -1]) cube([100, 50 - SPLIT_GAP / 2, H + 2]); }
                screw_cuts();
            }
        else
            intersection() { ring(); translate([-50, SPLIT_GAP / 2, -1]) cube([100, 50, H + 2]); }
    }
}

if (part == "assembly") {
    color("SteelBlue") half("screw");
    color("Orange") half("plain");
    %translate([-BODY / 2, -BODY / 2, -60]) cube([BODY, BODY, 150]);     // the laser body (150 tall)
}
if (part == "screw") rotate([-90, 0, 0]) translate([0, SPLIT_GAP / 2, 0]) half("screw");   // lying on its split face
if (part == "plain") rotate([90, 0, 0]) translate([0, -SPLIT_GAP / 2, 0]) half("plain");
