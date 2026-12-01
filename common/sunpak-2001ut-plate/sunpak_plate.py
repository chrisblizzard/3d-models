"""Bare Sunpak 2001UT quick-release plate for CadQuery.

Import sunpak_plate() into another design and build on its top face (z = BASE_H), or
run this file to write sunpak_plate.step / sunpak_plate.stl.
"""
import math
import cadquery as cq

BASE_W = 36.8    # dovetail width at the bottom, across the slanted sides
BASE_L = 35.6    # length between the vertical ends (slide direction, Y)
BASE_H = 8.0     # dovetail height (channel depth)
TOP_ANG = 121.0  # inside top angle of the dovetail trapezoid, degrees


def top_width():
    """Width of the plate's top face, across the slanted sides."""
    return BASE_W - 2 * BASE_H * math.tan(math.radians(TOP_ANG - 90))


def sunpak_plate():
    """Plate with its bottom on z=0, centered on the origin, sliding along Y."""
    tw = top_width()
    return (cq.Workplane("XZ")
            .polyline([(-BASE_W / 2, 0), (BASE_W / 2, 0), (tw / 2, BASE_H), (-tw / 2, BASE_H)])
            .close().extrude(BASE_L / 2, both=True))


if __name__ == "__main__":
    body = sunpak_plate()
    cq.exporters.export(body, "sunpak_plate.step")
    cq.exporters.export(body, "sunpak_plate.stl", tolerance=0.01, angularTolerance=0.1)
