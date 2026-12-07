# Common components

Parts meant to be built into other designs. Each folder's README gives its dimensions and
how to pull it into OpenSCAD, CadQuery or Fusion.

| Folder | What it is | Reuse as |
|---|---|---|
| [`gopro-mount/`](gopro-mount/) | GoPro 3-prong mount (female side) with a hex pocket for the thumbscrew nut | OpenSCAD `gopro_mount(deck, angle)`, CadQuery `gopro_mount(deck, angle)`, Fusion script |
| [`sunpak-2001ut-plate/`](sunpak-2001ut-plate/) | Bare Sunpak 2001UT quick-release plate; build on its top face at z = 8 | OpenSCAD `sunpak_plate()`, CadQuery `sunpak_plate()`, Fusion script |
| [`skadis-hook-flat-plane/`](skadis-hook-flat-plane/) | Filleted IKEA SKÅDIS hooks for the flat back of a part, plus the board's 40/20 slot grid | OpenSCAD `skadis_hooks(skadis_grid(...))`, CadQuery `skadis_hooks(body, skadis_grid(...))`, Fusion script |
| [`skadis-hook-ng-step/`](skadis-hook-ng-step/) | GP's Skadis Hook NG, a printed two-slot SKÅDIS clip whose spine slides into a channel in your part. By GP, CC BY 4.0; see its README for attribution | CadQuery `ng_receivers(body, xs, z_bottom, z_top)` cuts the channels; example receiver plate; GP's STL for the hooks |

To add a component, give it a folder here with a README, its sources, a generated
STL and STEP, and a `preview.png` from `tools/render_preview.py` shown at the top of the
README. For a model by someone else, the README also credits the author, links the
source and the license, and lists any changes, and add a row to this table and to the table in the repository's top-level
README.
