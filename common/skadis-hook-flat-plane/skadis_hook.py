"""IKEA SKADIS hooks for the back of a flat plane, for CadQuery.

Frame: the flat back face is the XZ plane at y = 0 and the hooks stick out toward -Y
(into the board). Each hook is a stem through the slot and a tab behind the board; the
tab hangs below the stem in model Z, so a part modeled this way hangs on the board
with its model Z pointing down. A hook's position (x, z) is the center of its stem
across X and the top of its stem in Z.

Import skadis_hooks() and skadis_grid() into another design, or run this file to build a
test plate with three hooks and write skadis_hook_test.step / skadis_hook_test.stl.
"""
import cadquery as cq

HOOK_W = 4.7        # hook width across the slot (slot is 5)
STEM_H = 7.5        # stem height
STEM_L = 5.2        # stem length = board thickness (5) + clearance
TAB_H = 14.0        # tab height, from the stem top down
TAB_T = 5.2         # tab thickness
BASE_FILLET = 1.0   # fillet where the stem meets the flat plane
INNER_FILLET = 1.0  # fillet in the corner between the stem bottom and the tab
TAB_EDGE_R = 1.0    # rounding on the tab's back edges

PITCH_X = 40.0      # slot pitch across a row
PITCH_Z = 20.0      # row pitch; alternate rows shift PITCH_X / 2


def skadis_grid(cols, rows, x0=0.0, z0=0.0, stagger_first=False):
    """Hook positions on the SKADIS slot grid.

    Row r is at z0 + r * PITCH_Z; every other row is shifted PITCH_X / 2.
    stagger_first shifts the first row instead of the second.
    """
    pts = []
    for r in range(rows):
        shift = (PITCH_X / 2) if (r % 2 == 1) != stagger_first else 0.0
        for c in range(cols):
            pts.append((x0 + shift + c * PITCH_X, z0 + r * PITCH_Z))
    return pts


def _stadium(x, z, h, y0, length):
    """Vertical stadium HOOK_W wide and h tall hanging below z, extruded from y = y0 toward -Y."""
    return (cq.Workplane("XZ", origin=(0, y0, 0)).center(x, z - h / 2)
            .slot2D(h, HOOK_W, angle=90).extrude(length))


def _edges_in(body, lo, hi):
    return body.edges(cq.selectors.BoxSelector(lo, hi))


def skadis_hooks(body, positions):
    """Union hooks onto body at positions and fillet them. body's back face is y = 0."""
    eps = 0.05
    for x, z in positions:
        body = body.union(_stadium(x, z, STEM_H, 0, STEM_L))
        body = body.union(_stadium(x, z, TAB_H, -STEM_L, TAB_T))
    for x, z in positions:
        xl, xh = x - HOOK_W / 2 - eps, x + HOOK_W / 2 + eps
        yb = -(STEM_L + TAB_T)
        if TAB_EDGE_R > 0:
            body = _edges_in(body, (xl, yb - eps, z - TAB_H - eps), (xh, yb + eps, z + eps)).fillet(TAB_EDGE_R)
        if INNER_FILLET > 0:
            body = _edges_in(body, (xl, -STEM_L - eps, z - STEM_H - eps),
                             (xh, -STEM_L + eps, z - STEM_H / 2)).fillet(INNER_FILLET)
        if BASE_FILLET > 0:
            body = _edges_in(body, (xl, -eps, z - STEM_H - eps), (xh, eps, z + eps)).fillet(BASE_FILLET)
    return body


if __name__ == "__main__":
    PLATE_W, PLATE_H, PLATE_T = 50.0, 40.0, 3.0
    plate = cq.Workplane("XY").box(PLATE_W, PLATE_T, PLATE_H, centered=False)
    # two hooks 40 apart along the top, one centered between them 20 lower
    hooks = [(5, 37), (45, 37), (25, 17)]
    body = skadis_hooks(plate, hooks)
    cq.exporters.export(body, "skadis_hook_test.step")
    cq.exporters.export(body, "skadis_hook_test.stl", tolerance=0.01, angularTolerance=0.1)
    print("valid", body.val().isValid(), "solids", body.solids().size())
