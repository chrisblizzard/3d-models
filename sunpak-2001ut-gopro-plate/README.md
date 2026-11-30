# Sunpak 2001UT GoPro quick-release plate

A quick-release plate for the Sunpak 2001UT tripod head with a GoPro 3-prong mount on
top. The plate is a dovetail that slides into the head's channel and is held by the
head's rotating clip.

![preview](preview.png)

## Files

| File | What it is |
|---|---|
| `sunpak35_gopro_plate.stl` | Ready to slice |
| `sunpak35_gopro_plate.step` | Solid for import into any CAD tool (no parametric history) |
| `Sunpak35GoProPlate/` | Fusion script that builds the plate as a parametric design |
| `sunpak35_gopro_plate.scad` | OpenSCAD source with the same parameters |
| `build_cadquery.py` | CadQuery script that generates the STL and STEP |

## Dimensions

All in mm. These values fit the author's 2001UT head after test prints.

| Parameter | Value | Meaning |
|---|---|---|
| `BaseW` | 36.8 | Dovetail width at the bottom, across the slanted sides |
| `BaseL` | 35.6 | Length between the vertical ends (slide direction) |
| `BaseH` | 8 | Dovetail height (channel depth) |
| `TopAng` | 121° | Inside top angle of the dovetail trapezoid; top face ≈ 27.2 wide |
| `RiserH` | 15 | Height of the riser lifting the GoPro mount above the plate, so the thumbscrew knob clears it |
| `RiserInset` / `RiserNeckH` | 2 / 3 | The riser is a pedestal tapering from the plate top (inset 2 from its edges) up to the mount's footprint, then a 3-high straight neck under the fingers |
| `MountAngle` | 90° | GoPro pivot axis across the slide, so the camera points along the handle |
| `FingerT` / `FingerGap` | 3.05 / 3.3 | GoPro finger thickness and gap |
| `FingerR` / `PivotH` / `HoleD` | 7.5 / 8.9 / 5.1 | Finger radius, hole height above the top of the riser, hole diameter |
| `BossR` / `NutBossT` | 6.5 / 2.4 | Nut-side boss radius and thickness |
| `NutF2F` / `NutDepth` | 8.1 / 2.4 | Hex pocket across flats and depth, for the GoPro thumbscrew nut |

The GoPro dimensions match a known-good reference mount.

## Building

- **Fusion:** Utilities → Add-Ins → Scripts and Add-Ins → **+** → choose the
  `Sunpak35GoProPlate` folder → Run. It opens a new design; change dimensions under
  Modify → Change Parameters. The model is Z-up, so in a Y-up document it lies on its side.
- **OpenSCAD:** edit the parameters at the top of the `.scad` and export.
- **CadQuery:** `python3 build_cadquery.py` writes the STL and STEP; its parameters are
  at the top of the script.

The three sources share parameter names. Changing a dimension means changing it in each
source you use and regenerating the STL and STEP.

## Printing

Print base-down; no supports are needed.
