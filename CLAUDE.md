# scads

The marble clock lives in `marbles/clock`. Read `marbles/clock/HANDOFF.md` ("Rules for every stream") before
designing or cutting anything. It holds Alex's part rules:
- extra mount holes at every corner and edge midpoint, half a beam width in;
- 50 mm or beam-multiple plate sizes;
- holes exactly the screw size (M3 = 3.00);
- holes into beams, slots on the thing mounted to;
- no fiddly tabbed walls, beams as the interfaces;
- one G-code file per part when cutting from scrap.

## Machine area and stock (Alex, 2026-12-25)

- **Cutting area: the full 400 x 300 mm** (X x Y). This replaces the older "Y < 292", "Y <= 292.5" and
  "X <= 379" limits. A 290 or 292 sheet size in an older script is a safe margin; leave it.
- **Stock is only 12" or 300 mm square, so lay out for 300 x 300 by default.** Treat a sheet as 300 mm
  even when it is sold as 12" (304.8 mm). No single part may need more than 300 mm in either direction.
- **Work zero: the front button now sets it at machine X1 Y1** (Alex, 2026-12-25; it was X21 Y8). The laser is now
  mounted in the spindle cuff with a 3D-printed holder. By arithmetic, X0 Y0 then has 400 - 1 = 399 mm of X and
  300 - 1 = 299 mm of Y ahead of it, and only about 1 mm behind it: no negative coordinates from the button's zero.
- **Keep cuts within 290 mm in Y until the far end is re-tested.** With the old mount the Y limit switch tripped at
  machine Y 294.453 and 298.219 (jigsawzall notes); whether it still does is not known.
