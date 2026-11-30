"""GoPro 3-prong mount for CadQuery.

Import gopro_mount() into another design, or run this file to build the mount on a
square base and write gopro_mount.step / gopro_mount.stl.
"""
import math
import cadquery as cq

FINGER_T = 3.05     # finger thickness
FINGER_GAP = 3.3    # gap between fingers
FINGER_R = 7.5      # finger outer radius
PIVOT_H = 8.9       # hole center above the deck
HOLE_D = 5.1        # thumbscrew hole
BOSS_R = 6.5        # nut-side boss radius
BOSS_DROP = 0.5     # boss arc center below the pivot
NUT_BOSS_T = 2.4    # boss thickness
NUT_F2F = 8.1       # hex pocket across flats
NUT_DEPTH = 2.4     # hex pocket depth
EMBED = 1.0         # how far the mount extends below the deck, to fuse with the base


def _u(R, zc, y0, y1, zb):
    """Flat-bottomed U in XZ with a round top, extruded from y0 to y1."""
    return (cq.Workplane("XZ", origin=(0, y1, 0)).moveTo(-R, zb).lineTo(R, zb).lineTo(R, zc)
            .threePointArc((0, zc + R), (-R, zc)).close().extrude(y1 - y0))


def gopro_mount(deck=0.0, angle=0.0):
    """Mount standing on the plane z=deck, centered on the Z axis.

    angle 0 puts the hole axis along Y; the nut boss is on the +Y side.
    """
    fw = 3 * FINGER_T + 2 * FINGER_GAP
    zc = deck + PIVOT_H
    m = _u(FINGER_R, zc, -fw / 2, fw / 2, deck - EMBED)
    for s in (1, -1):
        m = m.cut(cq.Workplane("XY").box(2 * FINGER_R + 2, FINGER_GAP, FINGER_R + PIVOT_H + 5,
                                         centered=(True, True, False))
                  .translate((0, s * (FINGER_T / 2 + FINGER_GAP / 2), deck)))
    m = m.union(_u(BOSS_R, zc - BOSS_DROP, fw / 2, fw / 2 + NUT_BOSS_T, deck - EMBED))
    m = m.cut(cq.Workplane("XZ", origin=(0, 50, 0)).center(0, zc).circle(HOLE_D / 2).extrude(100))
    y1 = fw / 2 + NUT_BOSS_T
    m = m.cut(cq.Workplane("XZ", origin=(0, y1 + 0.01, 0)).center(0, zc)
              .polygon(6, NUT_F2F / math.cos(math.pi / 6)).extrude(NUT_DEPTH + 0.01))
    return m.rotate((0, 0, 0), (0, 0, 1), angle)


if __name__ == "__main__":
    BASE_S, BASE_H = 25.0, 5.0
    body = cq.Workplane("XY").box(BASE_S, BASE_S, BASE_H, centered=(True, True, False))
    body = body.union(gopro_mount(deck=BASE_H))
    cq.exporters.export(body, "gopro_mount.step")
    cq.exporters.export(body, "gopro_mount.stl", tolerance=0.01, angularTolerance=0.1)
