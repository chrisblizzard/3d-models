# GP's Skadis Hook NG (IKEA SKÅDIS)

A two-hook clip for IKEA SKÅDIS pegboards: a flat profile that hooks into two slots in
the same column and gives a vertical spine on the front of the board to attach other
parts to.

![preview](preview.png)

## Attribution and license

**"GP's Skadis Hook NG + STEP"** by **GP** ([@GP_166926](https://www.printables.com/@GP_166926)),
from <https://www.printables.com/model/304196-gps-skadis-hook-ng-step>, is licensed under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
The author marks it as their own original creation.

Changes: GP's model files are unmodified, renamed from `Skadis Hook NG.step` and
`Skadis Hook NG.stl` to `skadis_hook_ng.step` and `skadis_hook_ng.stl`. Added for this
repository: `preview.png`, rendered from the STL; `skadis_hook_ng.py`, which cuts
receiver channels for the hook into a part; an example receiver plate
(`skadis_hook_ng_example.*`); and `example-preview.png`, which shows that plate with
copies of GP's hook in it.

The receiver channel's size, entry chamfer and boss follow GP's
**"Skadis Shelf + STEP"** (<https://www.printables.com/model/304195-skadis-shelf-step>),
also by GP and also [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), which
takes this hook the same way.

The license allows copying, adapting and commercial use, as long as you credit GP,
link the license, and say what you changed. Keep this section with the files, and carry
the credit into anything you make from them.

## Files

| File | What it is |
|---|---|
| `skadis_hook_ng.step` | GP's STEP export (from Fusion); imports as an editable solid, without parametric history |
| `skadis_hook_ng.stl` | GP's STL, ready to slice |
| `preview.png` | The hook, rendered from the STL |
| `skadis_hook_ng.py` | CadQuery: `ng_receivers()` cuts channels for the hook into a part, `ng_grid()` spaces them, `ng_hook()` places the hook for fit checks; run it to build the example |
| `skadis_hook_ng_example.stl` / `.step` | Example receiver: a 50 × 30 back plate, 2 thick, with two channels 40 apart |
| `example-preview.png` | The example plate with GP's hooks slid into its channels |

## Shape and dimensions

Measured from the files, in mm. The part is a flat profile in the XZ plane, 4.8 thick in
Y (the slot is 5 wide), with Z up as mounted. X runs through the board, from the back
(x = 0) to the front (x = 12).

| Feature | Value |
|---|---|
| Overall | 12 (through the board) × 4.8 (across the slot) × 51 (tall) |
| Hooks | Two, 40 apart vertically, so they use two slots in the same column |
| Board gap in each hook | 5.0 wide (x = 4 to 9), with a 2.5-radius rounded top; no clearance over a nominal 5 board |
| Rear tabs | 4 deep, reaching 11 below each hook's top |
| Front spine | 3 thick (x = 9 to 12) and 50 long, rounded at the bottom; this is what other parts attach to |

Each hook's top bar rests in a slot with the board's material sitting in the gap and the
tab hanging down behind the board. Weight on the spine is held by the two hooks and by
the spine bearing on the front of the board.

## How a part takes the hook

![example](example-preview.png)

The hook is printed on its own and hung on the board first. The part has a vertical
channel in its back for each hook, open at the top and bottom, and is lowered onto the
hooks so each hook's front spine slides up into a channel. The part's back then sits
against the board. The example plate shows this with two hooks.

| Feature | Value |
|---|---|
| Channel | 5.0 wide (the hook is 4.8), 3.0 deep (the spine is 3), through the part's full height |
| Entry chamfer | 0.3 on the channel's bottom opening, where the spine enters |
| Boss | 10 wide and 5 deep from the back face, edges rounded 1.5, so a part with a thin back wall (2 in the example and GP's shelf) keeps 2 behind each channel |

The hook is 51 tall, so on a part shorter than that it hangs out below, as in the
example (30 tall).

## Spacing

Channels go where the board's slots are:

- **Across a row:** 40 apart center to center. The example has channels at x = 5 and
  45; GP's shelf has two 160 apart.
- **Down a column:** each hook uses two slots 40 apart, so the next hook in the same
  column starts 80 lower.
- **Staggered columns:** SKÅDIS has a second set of slots shifted 20 across and 20 up,
  so a hook can also go 20 across and 20 (or 60) up or down from another.

In the example's frame (the same as `common/skadis-hook-flat-plane`), the part's flat
back face is the XZ plane at y = 0, the part is on the +Y side, Z is up as mounted, and
the board is on the −Y side. A channel's position is its center across X.

## Using it

- **CadQuery:** put this folder on the import path, then
  `from skadis_hook_ng import ng_receivers` and
  `body = ng_receivers(body, [5, 45], z_bottom, z_top)` with your part's back face on
  y = 0. It adds the bosses and cuts the channels from `z_bottom` to `z_top`. Use
  `ng_hook(x, z)` to place GP's hook in a channel for a fit check; don't union it.
- **Fusion or other CAD:** cut a 5.0 × 3.0 channel up through the part's back for each
  hook, with the spacing above, and thicken the back to at least 5 around it. Import
  GP's STEP to check the fit.
- **Printing:** print GP's hooks from the STL, lying flat. Print the part however suits
  it; the channels are vertical, so they print cleanly standing up.

Because the board gap has no clearance, a board on the thick side of its ±0.2 tolerance
may need a firm push.
