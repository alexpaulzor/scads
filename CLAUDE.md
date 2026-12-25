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
  "X <= 379" limits. A 290 or 292 sheet size in an older script is a leftover margin, not a machine limit.
- **Stock is only 12" or 300 mm square, so lay out for 300 x 300 by default.** Treat a sheet as 300 mm
  even when it is sold as 12" (304.8 mm). No single part may need more than 300 mm in either direction.
- **Not confirmed:** `custom_setups/anolex/_reset.gcode` in cnc_vibes still sets the work zero at machine X21 Y8,
  and the old limits were 400 - 21 and 300 - 8. Ask Alex whether the button changed before a job relies on
  Y above 292 from that zero.
