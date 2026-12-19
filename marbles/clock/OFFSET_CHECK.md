# Ring lift, offset layout: step-through collision check

Real geometry (the cut outlines, a 2020 with ASSUMED slot 6.2/1.8/11.0/6.1), lane 34.0, pitch 50.0, stroke 75.0, ring 16.0 x 2.05. Fold limit on the real parts: 79.00 deg. A ball in a ring: 14.07 from F's face, +0.12 front-back of its ring's centre line, 10.05 above the ring.

A clearance is the gap between surfaces; contacts that carry load (a ball in its ring, a ring on its rest edge, a ring's wire in its notch) read about 0. Negative = overlap.

| frame | s | M | worst clearance | between | largest fold | jams |
|---|---|---|---|---|---|---|
| 0 | -37.5 | up | -0.02 | ball 0 - ring F0 | 0.0 | - |
| 1 | -31.2 | up | -0.02 | ball 0 - ring F0 | 0.0 | - |
| 2 | -25.0 | up | -0.02 | ball 2 - ring F2 | 6.0 | - |
| 3 | -18.8 | up | -3.07 | ball 2 - ring M2 | 0.0 | ball 2 falls |
| 4 | -12.5 | up | -3.61 | ball 0 - ring M0 | 25.0 | ball 0 falls; ball 1 falls |
| 5 | -6.2 | up | -0.02 | ball 0 - ring F0 | 2.0 | - |
| 6 | +0.0 | up | -0.02 | ball 0 - ring F0 | 0.0 | - |
| 7 | +6.2 | up | -0.02 | ball 0 - ring F0 | 0.0 | - |
| 8 | +12.5 | up | -0.02 | ball 0 - ring F0 | 0.0 | - |
| 9 | +18.8 | up | -0.02 | ball 0 - ring F0 | 0.0 | - |
| 10 | +25.0 | up | -0.02 | ball 0 - ring F0 | 6.0 | - |
| 11 | +31.2 | up | -2.93 | ball 1 - ring M0 | 0.0 | ball 1 falls; ball 2 falls |
| 12 | +37.5 | up | -0.02 | ball 1 - ring F1 | 25.5 | - |
| 13 | +31.2 | down | -18.77 | ball 0 - ball 4 | 43.5 | - |
| 14 | +25.0 | down | -18.77 | ball 0 - ball 4 | 6.0 | ball 2 falls |
| 15 | +18.8 | down | -18.77 | ball 0 - ball 4 | 0.0 | - |
| 16 | +12.5 | down | -18.77 | ball 0 - ball 4 | 0.0 | - |
| 17 | +6.2 | down | -18.77 | ball 0 - ball 4 | 0.0 | - |
| 18 | +0.0 | down | -18.77 | ball 0 - ball 4 | 0.0 | - |
| 19 | -6.2 | down | -18.77 | ball 0 - ball 4 | 2.5 | - |
| 20 | -12.5 | down | -18.77 | ball 0 - ball 4 | 25.5 | - |
| 21 | -18.8 | down | -18.77 | ball 0 - ball 4 | 43.5 | - |
| 22 | -25.0 | down | -19.02 | ball 0 - ball 4 | 6.0 | ball 2 falls |
| 23 | -31.2 | down | -18.79 | ball 0 - ball 4 | 0.0 | - |
| 24 | -37.5 | down | -18.79 | ball 0 - ball 4 | 0.0 | - |

Smallest clearance over the whole cycle, by kind (contact = under 0.05, a part carrying load or resting on a stop; gap = nothing touching, the near misses):

| kind | clearance | between | frame |
|---|---|---|---|
| ball-ball (contact) | -19.02 | ball 0 - ball 4 | 22 |
| ball-ball (gap) | +26.62 | ball 1 - ball 2 | 4 |
| ball-part (contact) | -0.02 | ball 1 - F strip0 z32 | 3 |
| ball-ring (contact) | -3.61 | ball 0 - ring M0 | 4 |
| ball-ring (gap) | +0.05 | ball 3 - ring M3 | 21 |
| ring-part (contact) | -0.00 | ring F0 - F plate | 0 |
| ring-part (gap) | +0.06 | ring F3 - F plate | 2 |
| ring-ring (contact) | +0.04 | ring M3 - ring F3 | 2 |
| ring-ring (gap) | +4.33 | ring M0 - ring F0 | 1 |

Hand-over drops (a ball rolling off a tilting ring into the other cup):

- frame 3 to 4: ball 2 drops 1.6, moves -0.3 across and -0.3 front-back
- frame 4 to 5: ball 0 drops 4.4, moves -1.6 across and +0.3 front-back
- frame 4 to 5: ball 1 drops 4.4, moves -1.6 across and +0.3 front-back
- frame 6 to 7: ball 3 drops 22.0, moves -2.9 across and +0.7 front-back
- frame 11 to 12: ball 1 drops 1.6, moves -0.3 across and +0.3 front-back
- frame 11 to 12: ball 2 drops 1.6, moves -0.3 across and +0.4 front-back
- frame 13 to 14: ball 3 drops 3.9, moves -1.5 across and +0.1 front-back
- frame 14 to 15: ball 1 drops 0.5, moves -0.1 across and +0.3 front-back
- frame 14 to 15: ball 2 drops 0.5, moves -0.1 across and +0.3 front-back
- frame 14 to 15: ball 3 drops 0.5, moves -0.1 across and +0.3 front-back
- frame 22 to 23: ball 0 drops 0.5, moves -0.1 across and +0.6 front-back
- frame 22 to 23: ball 1 drops 0.5, moves -0.1 across and +0.3 front-back
- frame 22 to 23: ball 2 drops 0.5, moves -0.1 across and +0.3 front-back
- frame 22 to 23: ball 4 drops 0.5, moves -0.1 across and +0.3 front-back

Overlaps below -0.05 mm: 17
- frame 3: ball 2 - ring M2 -3.07
- frame 4: ball 0 - ring M0 -3.61
- frame 4: ball 1 - ring M1 -3.61
- frame 11: ball 1 - ring M0 -2.93
- frame 11: ball 2 - ring M1 -2.92
- frame 13: ball 0 - ball 4 -18.77
- frame 14: ball 0 - ball 4 -18.77
- frame 15: ball 0 - ball 4 -18.77
- frame 16: ball 0 - ball 4 -18.77
- frame 17: ball 0 - ball 4 -18.77
- frame 18: ball 0 - ball 4 -18.77
- frame 19: ball 0 - ball 4 -18.77
- frame 20: ball 0 - ball 4 -18.77
- frame 21: ball 0 - ball 4 -18.77
- frame 22: ball 0 - ball 4 -19.02
- frame 23: ball 0 - ball 4 -18.79
- frame 24: ball 0 - ball 4 -18.79
