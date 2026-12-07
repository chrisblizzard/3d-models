# Theragun SKÅDIS hanger

Hangs a Theragun on an IKEA SKÅDIS pegboard by the inside corner of its triangular
handle. Three SKÅDIS pegs in a triangle carry it: two across the top and one below.

![preview](preview.png)

## Files

| File | What it is |
|---|---|
| `theragun_hanger.3mf` | For PrusaSlicer: the hanger and its print support as two parts of one object, in place. Slice this |
| `theragun_hanger.stl` | The hanger alone |
| `theragun_hanger_support.stl` | The print support alone, in the same position |
| `theragun_hanger.step` | The hanger for import into any CAD tool (no parametric history) |
| `theragun_hanger.py` | CadQuery source; run it to rebuild all of the above |
| `print-preview.png` | The hanger with its print support |

## How it holds the Theragun

The hook is a half-circle cradle with its axis parallel to the board. The Theragun hangs
with the handle's triangle parallel to the board and one corner at the top. The hook
passes through the triangle under that corner, and the handle's tube rests in the
cradle.

The cradle's floor matches the inside of that corner: it curves to the tube's 33.5
diameter along the hook, and it is domed to the corner's 10 radius across the hook's
width. That makes it the inside of a bent tube, so the handle seats in it instead of
resting on an edge. The dome spans the whole 20 width of the hook.

The Theragun's body is wider than its handle below the corner, so the cradle sits out
from the board: the handle's back rests 16 from the board.

A solid web joins the cradle to the back plate. The hook's outside is a flat vertical
face down to a knee, and from there the web's underside is a 45° rib down to the plate.

A fin stiffens the hook's outer side. Seen from above, its section is a triangle with
45° sides: 20 wide at the base against the hook, reaching 10 out. It runs straight
down the outside face to the knee, then follows the rib down into the plate. Along the
rib its faces slope about 30° from vertical, so every overhang on the part stays at 45°
or less.

## Dimensions

All in mm. Z is up as mounted, the back plate's back (against the board) is y = 0, and
the hanger is on the +Y side.

| Parameter | Value | Meaning |
|---|---|---|
| `HANDLE_D` | 33.5 | Handle tube diameter: the cradle's inside diameter |
| `CORNER_R` | 10 | Inside radius of the handle's corner: the dome across the hook |
| `HOOK_W` | 20 | Hook width, `2 × CORNER_R` so the dome spans it |
| `RING_T` | 5 | Cradle wall thickness |
| `HOOK_OFFSET` | 16 | From the board to where the handle's back sits in the cradle |
| `RIB_ANGLE` | 45° | Underside rib angle from horizontal |
| `FIN_DEPTH` | 10 | How far the fin's triangle reaches out from the hook: `HOOK_W / 2`, for 45° sides |
| `PLATE_W` / `PLATE_T` | 50 / 4 | Back plate width and thickness |
| Pegs | — | Two 40 apart across the top, 3 below the plate's top; one centered 20 below them (the board's next staggered row) |

Overall it is 50 wide, 77.7 tall, and reaches 64.5 out from the board (54.5 to the
hook's outside face, plus the 10 fin), with 10.4 of pegs behind it. The cradle's top is
level with the top of the plate, and the plate runs down to where the fin meets it.

The pegs come from [`common/skadis-hook-flat-plane`](../common/skadis-hook-flat-plane/),
with its 1 fillets.

## Printing

![print setup](print-preview.png)

Print it standing up, as it hangs: the plate's bottom edge on the bed, and the cradle
opening upward. The pegs then print along their length, which is how they are
strongest. Every overhang on the hanger is 45° or less, apart from the undersides of the
pegs' stems.

The part stands on a narrow footprint (the plate's 4-thick edge) and reaches 64.5 out
over the bed, so `theragun_hanger.3mf` includes a print-only support fin, built into the
model rather than left to the slicer:

- **One thin fin** stands on the bed beside the hanger's fin, following its bottom edge
  along the rib 0.4 away (measured horizontally), so the two never touch directly.
- **Horizontal tines** join them: 0.5 × 0.5 bars every 6 up, nine in all, reaching 1
  into the hanger's fin. Being horizontal, each prints in the same layers as the part it
  touches. They land on the fin's bottom edge, not on a face, so the marks they leave
  are on an edge, and they are thin enough to snap or rub off.
- **A wide foot** gives it bed contact: 6 wide and 0.6 tall, tapering at 45° up to the
  fin, along its whole length.
- **A rounded top**: its top corner is rounded instead of coming to a point.

Both are parts of one object in the 3MF, so PrusaSlicer slices them together and the
tines join them.

| Support parameter | Value | Meaning |
|---|---|---|
| `SUPPORT_T` | 1.0 | Support fin thickness: two lines of a 0.4 nozzle |
| `SUPPORT_GAP` | 0.4 | Horizontal gap between the support fin and the hanger's fin edge |
| `SUPPORT_START` | 3 | The support fin starts 3 in front of the plate |
| `SUPPORT_TOP_R` | 2 | Rounding on its top corner |
| `FOOT_W` / `FOOT_H` | 6 / 0.6 | Foot width on the bed, and its flat height before the 45° taper |
| `TINE_W` / `TINE_H` | 0.5 / 0.5 | Tine section |
| `TINE_PITCH` | 6 | Vertical spacing between tines |
| `TINE_INTO` | 1.0 | How far each tine reaches into the hanger's fin, past its knife edge, so it fuses with printed material |

The support design follows common practice for support fins built into a model:
horizontal tines about 0.5 square, rounded fin tops, a wide base, and contact on edges
rather than faces.

Add slicer supports for the pegs' stems if you want them (for example, painted on in
PrusaSlicer). A brim helps the plate's narrow edge and the support wall stay down.

Where the dome dips at the cradle's edges, the floor between it and the rib is thinnest:
3.3 at the far side of the cradle, at the edges of the hook where the fin is thin.

## Hanging it

Push the pegs through the slots near their tops and let the hanger drop so the stems
settle on the bottoms of the slots. Then hang the Theragun by its handle's corner.
