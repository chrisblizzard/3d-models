# IKEA SKÅDIS hooks for a flat plane

Hooks that go on the flat back of a part so it hangs on an IKEA SKÅDIS pegboard, plus a
test plate with three of them. Each hook is a stem that passes through a slot and a
tab that sits behind the board. Fillets where the stem meets the part and between the
stem and the tab keep the hooks from snapping off the back.

![preview](preview.png)

## Files

| File | What it is |
|---|---|
| `skadis_hook_test.stl` | Test plate, 50 × 40 × 3, with three hooks (two 40 apart along the top, one centered 20 below), ready to slice |
| `skadis_hook_test.step` | The same solid for import into any CAD tool (no parametric history) |
| `SkadisHookFlatPlane/` | Fusion script that builds the test plate as a parametric design |
| `skadis_hook.scad` | OpenSCAD source; defines `skadis_hook()`, `skadis_hooks()` and `skadis_grid()` |
| `skadis_hook.py` | CadQuery source; defines `skadis_hooks()` and `skadis_grid()`, and builds the STL and STEP when run |

## The board

IKEA SKÅDIS slots are 5 × 15 mm with fully rounded ends, in a 5 mm thick board. They
are 40 mm apart center to center across a row and between rows, with a second set of
slots shifted 20 mm across and 20 mm up, so neighbouring rows are 20 mm apart and
offset by half a pitch. Real boards measure slightly larger (about 5.2 × 15.2) and the
thickness varies by about ±0.2.

## The hook

All in mm. The hook comes from a known-good design; the fillets are the strength fix.

| Parameter | Value | Meaning |
|---|---|---|
| `HookW` | 4.7 | Width across the slot (0.3 under the 5 slot), with ends rounded to `HookW/2` |
| `StemH` / `StemL` | 7.5 / 5.2 | Stem height, and length through the board (5 + 0.2 clearance) |
| `TabH` / `TabT` | 14 / 5.2 | Tab height from the stem top down, and thickness |
| `BaseFillet` | 1 | Fillet where the stem meets the flat plane |
| `InnerFillet` | 1 | Fillet in the corner between the stem bottom and the tab |
| `TabEdgeR` | 1 | Rounding on the tab's back edges, to ease it into the slot |
| `PitchX` / `PitchZ` | 40 / 20 | Slot pitch across a row, and row pitch; alternate rows shift `PitchX/2` |

The stem and tab share their top edge, and the tab hangs down behind the board, as on
IKEA's own fittings and GP's hook. Z is up as mounted. To hang a part, push the hooks
through the slots near their tops and let the part drop: each stem settles on the bottom
of its slot, and the part's weight levers its top away from the board, which the tabs
catch on the board's back face.

## Coordinates

The flat back face is the XZ plane at y = 0, Z is up as mounted, and the hooks stick out
toward −Y. A hook's position `(x, z)` is the center of its stem across X and the top of its stem in Z.
Space hooks on the board's grid with `skadis_grid(cols, rows, x0, z0)`: row `r` is at
`z0 + r × 20` and every other row is shifted 20 across.

## Reusing the hooks

- **OpenSCAD:** `use <../../common/skadis-hook-flat-plane/skadis_hook.scad>` (path
  relative to your file), then with your part's back face on y = 0:
  `skadis_hooks(skadis_grid(2, 1, 5, 37));` for two hooks 40 apart, or
  `skadis_hook(x, z);` for one.
- **CadQuery:** put this folder on the import path, then
  `from skadis_hook import skadis_hooks, skadis_grid` and
  `body = skadis_hooks(body, skadis_grid(2, 1, x0=5, z0=37))` with the body's back face on
  y = 0. It adds the hooks and their fillets.
- **Fusion:** run the script and build your part on the plate's front face, or copy the
  hook features onto your own flat face. Hooks 2 and 3 are placed from hook 1 by
  `PitchX` and `PitchZ` (hook 3 is a row below), so moving `HookX1` / `HookZ1` moves
  all three.

## Printing

Print the test plate standing on its bottom edge, so each layer runs the full length of
the stem and tab. Printed lying flat, the stems are built up in layers stacked along
their length and snap off between layers where they meet the plate.
