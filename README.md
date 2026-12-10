# 3d-models

3D-printable models with their parametric sources. Each model lives in its own folder
with a README, ready-to-slice STL, a STEP, and the sources that generate them (Fusion
script, OpenSCAD, CadQuery).

## Models

| Folder | What it is |
|---|---|
| [`sunpak-2001ut-gopro-plate/`](sunpak-2001ut-gopro-plate/) | Quick-release plate for the Sunpak 2001UT tripod head with a GoPro 3-prong mount |
| [`theragun-skadis-hanger/`](theragun-skadis-hanger/) | IKEA SKÅDIS hanger that holds a Theragun by the inside corner of its handle, with a finned 45° rib, on three flat-plane pegs |

## Common components

Reusable parts for building into other designs live in [`common/`](common/).

| Folder | What it is |
|---|---|
| [`common/gopro-mount/`](common/gopro-mount/) | GoPro 3-prong mount (female side, with hex nut pocket) as an OpenSCAD module, a CadQuery function and a Fusion script, plus a standalone version on a 25 × 25 × 5 mm base |
| [`common/sunpak-2001ut-plate/`](common/sunpak-2001ut-plate/) | Bare Sunpak 2001UT quick-release plate (the dovetail that fits the head), to build other parts on |
| [`common/skadis-hook-flat-plane/`](common/skadis-hook-flat-plane/) | Filleted IKEA SKÅDIS pegboard hooks for the flat back of a part, with the board's slot grid as a helper |
| [`common/skadis-hook-ng-step/`](common/skadis-hook-ng-step/) | GP's Skadis Hook NG (CC BY 4.0, by GP on Printables): a printed two-slot SKÅDIS clip whose spine slides into channels in a part, with a channel-cutting helper and an example receiver |

## Conventions

- Models by other people keep their license and credit in their folder's README; check
  it before reusing or sharing them.

- Dimensions are in millimetres, with Z up and the print bed on the XY plane.
- Each source keeps its parameters at the top, under the same names across OpenSCAD,
  CadQuery and Fusion.
- The STL and STEP in a folder are generated from its sources; change a source, then
  regenerate them.
- Every model folder has a `preview.png`, shown at the top of its README. Regenerate it
  after changing the STL with `python3 tools/render_preview.py <folder>/<model>.stl`
  (needs `trimesh` and `matplotlib`).

## License

Copyright © 2026 Christopher Blizzard. Licensed under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE): you may share
and adapt these models, including commercially, as long as you give credit, link the
license, and say what you changed.

[`common/skadis-hook-ng-step/`](common/skadis-hook-ng-step/) is based on GP's Skadis
Hook NG, also CC BY 4.0; credit GP for it as its README describes.
