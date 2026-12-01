# Sunpak 2001UT quick-release plate

The bare quick-release plate for the Sunpak 2001UT tripod head: just the dovetail that
slides into the head's channel and is held by its rotating clip. Build other parts on its
top face.

![preview](preview.png)

## Files

| File | What it is |
|---|---|
| `sunpak_plate.stl` | The bare plate, ready to slice |
| `sunpak_plate.step` | The same solid for import into any CAD tool (no parametric history) |
| `SunpakPlate/` | Fusion script that builds it as a parametric design |
| `sunpak_plate.scad` | OpenSCAD source; defines a `sunpak_plate()` module |
| `sunpak_plate.py` | CadQuery source; defines a `sunpak_plate()` function and builds the STL and STEP when run |

## Dimensions

All in mm. These fit the author's 2001UT head snugly after test prints, and match the
plate under `sunpak-2001ut-gopro-plate/`.

| Parameter | Value | Meaning |
|---|---|---|
| `BaseW` | 36.8 | Dovetail width at the bottom, across the slanted sides |
| `BaseL` | 35.6 | Length between the vertical ends (the slide direction, Y) |
| `BaseH` | 8 | Dovetail height (the channel depth) |
| `TopAng` | 121° | Inside top angle of the dovetail trapezoid |
| `TopW` | ≈ 27.2 | Top face width across the slanted sides (derived) |

The plate's bottom is on z = 0 and it is centered on the origin, so the top face is
the rectangle `TopW` × `BaseL` at z = `BaseH`. Keep anything built on it within that
face; the head's clip holds the plate at its ends.

## Reusing the plate

- **OpenSCAD:** `use <../../common/sunpak-2001ut-plate/sunpak_plate.scad>` (path relative
  to your file), then `sunpak_plate();` and build from `z = 8`.
  `sunpak_top_width()` returns `TopW`. `use` imports the module without rendering this
  file's plate.
- **CadQuery:** put this folder on the import path, then
  `from sunpak_plate import sunpak_plate, top_width, BASE_H` and union your part onto
  `sunpak_plate()` at `z = BASE_H`.
- **Fusion:** run the script and build on the top face, or copy its dovetail sketch and
  extrude into another design. Its parameters are under Modify → Change Parameters.

## Printing

Print base-down; no supports are needed.
