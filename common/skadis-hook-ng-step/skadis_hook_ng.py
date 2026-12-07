"""Receiver channels for GP's Skadis Hook NG, for CadQuery.

GP's hook (skadis_hook_ng.step, by GP, CC BY 4.0; see README.md) is printed on its own
and hung on the board. A part takes it in a vertical channel in its back: the hook's
3-deep front spine slides into the channel as the part is lowered onto the hook. The
channel size and boss follow GP's Skadis Shelf, which uses the same hook.

Frame (the same as common/skadis-hook-flat-plane): the part's flat back face is the XZ
plane at y = 0, the part is on the +Y side, Z is up as mounted, and the board is on the
-Y side. A channel's position x is its center across X (the slot's width).

Import ng_receivers(), ng_hook() and ng_grid() into another design, or run this file to
build an example receiver plate and write skadis_hook_ng_example.step / .stl.
"""
import os
import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
STEP = os.path.join(HERE, "skadis_hook_ng.step")

CHANNEL_W = 5.0       # channel width; the hook is 4.8 thick
CHANNEL_D = 3.0       # channel depth into the part; the hook's spine is 3 deep
ENTRY_CHAMFER = 0.3   # chamfer on the channel's bottom opening, where the spine enters
BOSS_W = 10.0         # boss around the channel, across X
BOSS_D = 5.0          # boss depth from the back face: CHANNEL_D plus a 2 wall
BOSS_R = 1.5          # rounding on the boss's front edges

HOOK_T = 4.8          # GP's hook: thickness across the slot
HOOK_DEPTH = 12.0     # GP's hook: from its back to the front of its spine
SPINE_D = 3.0         # GP's hook: spine depth
HOOK_H = 51.0         # GP's hook: overall height; its two hooks are 40 apart

PITCH_X = 40.0        # slot pitch across a row, and between slots in a column
STACK_Z = 80.0        # a hook uses two slots in one column (40 apart), so the next hook
                      # down the same column starts 80 lower


def ng_grid(cols, rows, x0=0.0, z0=0.0):
    """Positions: cols PITCH_X apart across, rows STACK_Z apart down.

    For neighbouring staggered columns, add positions shifted PITCH_X / 2 across and
    PITCH_X / 2 (one row) up or down.
    """
    return [(x0 + c * PITCH_X, z0 - r * STACK_Z) for r in range(rows) for c in range(cols)]


def ng_receivers(body, xs, z_bottom, z_top):
    """Add a boss and cut a channel at each x, running from z_bottom to z_top.

    body's back face is y = 0. The channel is open at both ends; the hook's spine enters
    at the bottom, so that opening is chamfered.
    """
    h = z_top - z_bottom
    for x in xs:
        boss = (cq.Workplane("XY").box(BOSS_W, BOSS_D, h, centered=(True, False, False))
                .edges("|Z and >Y").fillet(BOSS_R).translate((x, 0, z_bottom)))
        body = body.union(boss)
    for x in xs:
        chan = (cq.Workplane("XY").box(CHANNEL_W, CHANNEL_D + 1, h + 2, centered=(True, False, False))
                .translate((x, -1, z_bottom - 1)))
        body = body.cut(chan)
        if ENTRY_CHAMFER > 0:
            c = ENTRY_CHAMFER
            flare = (cq.Workplane("XY", origin=(0, -1, z_bottom - 1))
                     .rect(CHANNEL_W + 2 * c + 2, CHANNEL_D + 1 + c + 1, centered=(True, False))
                     .workplane(offset=1 + c).rect(CHANNEL_W, CHANNEL_D + 1, centered=(True, False))
                     .loft().translate((x, 0, 0)))
            body = body.cut(flare)
    return body


def ng_hook(x, z):
    """GP's hook with its spine in a channel at x and its top at z, for previews and fit
    checks. The hook prints separately; don't union it with the part."""
    hook = cq.importers.importStep(STEP)
    # The STEP has the profile in its XZ plane, thickness along Y (0..4.8), the back at
    # x = 0 and the spine's front at x = 12, top at z = 0. Rotate it so its thickness
    # runs along X and its depth along Y, with the spine in y = 0..3.
    hook = hook.rotate((0, 0, 0), (0, 0, 1), 90)       # (x, y) -> (-y, x)
    return hook.translate((x + HOOK_T / 2, -(HOOK_DEPTH - SPINE_D), z))


if __name__ == "__main__":
    # Example: a 50 wide, 30 tall back plate with 2 thick walls, like GP's shelf, and two
    # receivers 40 apart. The hooks hang 21 below it (they are 51 tall).
    PLATE_W, PLATE_H, WALL = 50.0, 30.0, 2.0
    xs = [5.0, 45.0]
    plate = cq.Workplane("XY").box(PLATE_W, WALL, PLATE_H, centered=False)
    body = ng_receivers(plate, xs, 0.0, PLATE_H)
    cq.exporters.export(body, os.path.join(HERE, "skadis_hook_ng_example.step"))
    cq.exporters.export(body, os.path.join(HERE, "skadis_hook_ng_example.stl"),
                        tolerance=0.01, angularTolerance=0.1)
    print("valid", body.val().isValid(), "solids", body.solids().size())
    # Assembly for the preview only: the plate with the hooks slid in, tops level.
    asm = cq.Compound.makeCompound([body.val()] + [ng_hook(x, PLATE_H).val() for x in xs])
    cq.exporters.export(cq.Workplane("XY").add(asm), os.path.join(HERE, "example_with_hooks.stl"),
                        tolerance=0.01, angularTolerance=0.1)
