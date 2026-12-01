# Common components

Parts meant to be built into other designs. Each folder's README gives its dimensions and
how to pull it into OpenSCAD, CadQuery or Fusion.

| Folder | What it is | Reuse as |
|---|---|---|
| [`gopro-mount/`](gopro-mount/) | GoPro 3-prong mount (female side) with a hex pocket for the thumbscrew nut | OpenSCAD `gopro_mount(deck, angle)`, CadQuery `gopro_mount(deck, angle)`, Fusion script |
| [`sunpak-2001ut-plate/`](sunpak-2001ut-plate/) | Bare Sunpak 2001UT quick-release plate; build on its top face at z = 8 | OpenSCAD `sunpak_plate()`, CadQuery `sunpak_plate()`, Fusion script |

To add a component, give it a folder here with a README, its sources, a generated
STL and STEP, and a `preview.png` from `tools/render_preview.py` shown at the top of the
README, and add a row to this table and to the table in the repository's top-level
README.
