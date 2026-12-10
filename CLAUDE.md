# 3d-models

3D-printable models, each in its own folder, and reusable parts in `common/`. The
top-level `README.md` and `common/README.md` list them.

## Conventions

- **Frame:** millimetres, Z up as used or mounted, print bed on XY unless the README
  says otherwise. Wall-mounted parts put their back face (against the wall or board) on
  the XZ plane at y = 0, the part on +Y and anything reaching into the board on −Y;
  `common/skadis-hook-flat-plane` and `common/skadis-hook-ng-step` use this frame.
- **Sources:** each model has at least one parametric source (CadQuery, OpenSCAD or a
  Fusion script), parameters at the top, with matching names across sources. The STL,
  STEP and any 3MF are generated from them; regenerate after changing a source.
- **Previews:** every model folder has a `preview.png` at the top of its README, from
  `python3 tools/render_preview.py <folder>/<model>.stl`.
- **License:** the repository is CC BY 4.0 (`LICENSE`, the plain legal code, so
  GitHub detects it). A third-party model's folder README credits the title, author
  (linked), source, license (linked) and every change or addition, and the README's
  License section names it. Import only models whose license allows redistribution
  and is compatible with CC BY.
- **Indexes:** add each new model to `README.md`, and each component to
  `common/README.md` too.

## Checking a design

Before trusting a model: the solid is valid, one piece, and its STL watertight; key
dimensions, measured from the STL with ray probes or cross-sections, match the
parameters; mating parts don't overlap; and, for a print, nothing faces down steeper
than 45° unless it is meant to be supported.

## Print supports

For parts that need help on the bed, use the `designing-print-support-fins` skill in
`.claude/skills/`.

## Commits

Author commits with the owner's name and GitHub noreply address, with no Claude
attribution lines. Commit locally, then ask before pushing.
