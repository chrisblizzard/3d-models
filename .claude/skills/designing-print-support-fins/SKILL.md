---
name: designing-print-support-fins
description: Use when a 3D-printed part stands on a narrow footprint, is tall or reaches far out over the bed, is long enough to twist or warp, or has an overhang or knife edge that prints poorly, and slicer-generated supports would waste material or scar faces. Covers FDM, PrusaSlicer, 3MF, STL, CadQuery, OpenSCAD.
---

# Designing print support fins

## Overview

A support fin is a thin wall modeled as a second part, standing on the bed beside the
printed part and joined to it only by small horizontal tines. It prints with the part,
snaps off, and prints the same on any printer, for far less material than slicer
supports.

The rules follow <https://www.youtube.com/watch?v=vnn4XeKQobs>; timestamps below.

## When to use

- The part stands on a narrow edge and is tall or cantilevered over the bed.
- An overhang or knife edge prints poorly even within 45°.

**Fins on both sides:** if the footprint in a direction is under about a fifth of the
part's height, or the part is long enough to twist, brace both sides of that direction,
not only under the overhang.

**Not for** small round overhangs such as the undersides of pegs or holes; paint slicer
supports on those.

## Quick reference

| Rule | Value | Video |
|---|---|---|
| Tines horizontal, printing in the part's layers | 0 slope | [08:03](https://www.youtube.com/watch?v=vnn4XeKQobs&t=483s) |
| Tine section | about 0.5 × 0.5 | [11:21](https://www.youtube.com/watch?v=vnn4XeKQobs&t=681s), [16:06](https://www.youtube.com/watch?v=vnn4XeKQobs&t=966s) |
| Gap, fin to part | about 0.4 (two 0.2 layers), horizontal | — |
| Fin thickness | two extrusion lines (1.0 at 0.4 nozzle) | — |
| Fin top | rounded, never pointed | [09:07](https://www.youtube.com/watch?v=vnn4XeKQobs&t=547s) |
| Base | as wide as possible: a foot tapering at 45° to the fin | [05:08](https://www.youtube.com/watch?v=vnn4XeKQobs&t=308s) |
| Contact | on the part's edges or corners, not mid-face | [13:26](https://www.youtube.com/watch?v=vnn4XeKQobs&t=806s) |
| Narrow footprint or long part | fins on both sides of that direction | [14:03](https://www.youtube.com/watch?v=vnn4XeKQobs&t=843s) |
| Where it lives | in the CAD model, not slicer-generated | [06:06](https://www.youtube.com/watch?v=vnn4XeKQobs&t=366s), [14:49](https://www.youtube.com/watch?v=vnn4XeKQobs&t=889s) |

## Implementation

1. Follow the part's edge with the fin's top, offset by the gap.
2. Space tines every few mm up the fin (6 works). Reach each one into the part until it
   meets material at least one extrusion line wide (about 1 past a knife edge), and
   about 0.3 into the fin.
3. Check: intersecting part and fin overlaps only at the tines, each about its full
   section; a cross-section through the tines shows the gap and bars.
4. Write part and fin as two `ModelPart` volumes of one object in a 3MF, in place, plus
   an STL of each; name the fin's volume as a support to remove.

Worked example: `theragun-skadis-hanger/theragun_hanger.py`, `build_support()` and
`write_3mf()`.

## Common mistakes

| Mistake | Result | Fix |
|---|---|---|
| Tine only touches a knife edge | Slicer drops the sliver; tine never connects | Reach into material one line wide |
| Sloped or vertical teeth instead of tines | Delamination, extra retractions | Horizontal tines |
| Gap under one layer | Fin fuses to the part along its length | About 0.4 |
| Part and fin as separate slicer objects | Slicer moves them apart; tines don't fuse | Parts of one object in a 3MF |
