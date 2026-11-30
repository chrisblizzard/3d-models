# GoPro 3-prong mount

A GoPro 3-prong mount (the female side, which takes a camera or accessory's two fingers)
on a 25 × 25 × 5 mm square base, plus the mount on its own as a reusable part.

![preview](preview.png)

## Files

| File | What it is |
|---|---|
| `gopro_mount.stl` | The mount on the square base, ready to slice |
| `gopro_mount.step` | The same solid for import into any CAD tool (no parametric history) |
| `GoProMount/` | Fusion script that builds it as a parametric design |
| `gopro_mount.scad` | OpenSCAD source; defines a `gopro_mount()` module |
| `gopro_mount.py` | CadQuery source; defines a `gopro_mount()` function and builds the STL and STEP when run |

## Dimensions

All in mm. They match a known-good reference mount, and the Sunpak plate in
`sunpak-2001ut-gopro-plate/` uses the same values.

| Parameter | Value | Meaning |
|---|---|---|
| `FingerT` / `FingerGap` | 3.05 / 3.3 | Finger thickness and gap |
| `FingerR` | 7.5 | Finger outer radius |
| `PivotH` | 8.9 | Hole center above the surface the mount stands on |
| `HoleD` | 5.1 | Thumbscrew hole |
| `BossR` / `BossDrop` / `NutBossT` | 6.5 / 0.5 / 2.4 | Nut-side boss radius, its arc center below the pivot, thickness |
| `NutF2F` / `NutDepth` | 8.1 / 2.4 | Hex pocket across flats and depth, for the thumbscrew nut |
| `Embed` | 1 | The mount extends this far below its deck, so it fuses with whatever it stands on |
| `BaseS` / `BaseH` | 25 / 5 | Square base side and height |

The hole axis runs along Y, with the nut boss on the +Y side; rotate the mount about Z
to point it another way.

## Reusing the mount

- **OpenSCAD:** `use <../../common/gopro-mount/gopro_mount.scad>` (path relative to your
  file), then `gopro_mount(deck=<z of the top surface>, angle=<degrees about Z>);`.
  `use` imports the module without rendering this file's base.
- **CadQuery:** put this folder on the import path, then
  `from gopro_mount import gopro_mount` and
  `body = body.union(gopro_mount(deck=<z>, angle=<degrees>))`.
- **Fusion:** run the script, then copy its GoPro features or derive the "GoPro Mount"
  body into another design. Its parameters are under Modify → Change Parameters, and
  `MountAngle` rotates the mount.

## Printing

Print base-down; no supports are needed.
