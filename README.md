# 3d-models

3D-printable models with their parametric sources. Each model lives in its own folder
with a README, ready-to-slice STL, a STEP, and the sources that generate them (Fusion
script, OpenSCAD, CadQuery).

## Models

| Folder | What it is |
|---|---|
| [`sunpak-2001ut-gopro-plate/`](sunpak-2001ut-gopro-plate/) | Quick-release plate for the Sunpak 2001UT tripod head with a GoPro 3-prong mount |

## Common components

Reusable parts for building into other designs live in [`common/`](common/).

| Folder | What it is |
|---|---|
| [`common/gopro-mount/`](common/gopro-mount/) | GoPro 3-prong mount (female side, with hex nut pocket) as an OpenSCAD module, a CadQuery function and a Fusion script, plus a standalone version on a 25 × 25 × 5 mm base |

## Conventions

- Dimensions are in millimetres, with Z up and the print bed on the XY plane.
- Each source keeps its parameters at the top, under the same names across OpenSCAD,
  CadQuery and Fusion.
- The STL and STEP in a folder are generated from its sources; change a source, then
  regenerate them.
