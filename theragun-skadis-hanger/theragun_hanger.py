"""SKADIS hanger for a Theragun, hung by the inside corner of its triangular handle.

Frame: the back plate's back face (against the board) is the XZ plane at y = 0, the
hanger is on the +Y side, Z is up as mounted, and the SKADIS pegs stick out toward -Y.
They come from common/skadis-hook-flat-plane.

The hook is a cradle seen from the side: a half circle that the 33.5 handle tube sits
in, its axis running along X (parallel to the board). The handle hangs by the inside of
a corner, which is curved 10 across the hook, so the cradle's floor is the inside of a
bent tube: curved to the handle's 16.75 radius along Y and domed to the corner's 10
radius across X. Under the cradle, a web joins it to the back plate, and its underside is
a 45 degree rib running from the cradle's far side down to the plate, so the part prints
standing up without supports.

A second, print-only part steadies the print: a thin support fin standing on the bed
beside the hanger's fin, following its bottom edge a small gap away, joined to it only
by thin horizontal tines that snap off after printing. It has a wide foot for bed
contact and a rounded top corner. Both parts are written together to theragun_hanger.3mf as two parts of one
object, already in place for PrusaSlicer.

Run this file to write theragun_hanger.step / .stl, theragun_hanger_support.stl and
theragun_hanger.3mf.
"""
import math
import os
import sys

import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "common", "skadis-hook-flat-plane"))
from skadis_hook import skadis_hooks  # noqa: E402

HANDLE_D = 33.5      # handle tube diameter: the cradle's inside diameter
CORNER_R = 10.0      # inside radius of the handle's corner, where it hangs
HOOK_W = 2 * CORNER_R  # hook width across X; the dome spans it
RING_T = 5.0         # cradle wall thickness
HOOK_OFFSET = 16.0   # from the board to where the handle's back sits in the cradle;
                     # the Theragun's body below is wider than its handle
RIB_ANGLE = 45.0     # underside rib angle from horizontal
FIN_DEPTH = HOOK_W / 2  # the fin's triangle: base HOOK_W, sides at 45 degrees

PLATE_W = 50.0       # back plate width; the two top pegs are 40 apart
PLATE_T = 4.0        # back plate thickness
PEG_TOP_INSET = 3.0  # from the plate's top to the top pegs' stem tops
PEG_DROP = 20.0      # bottom peg: one staggered row below the top pegs, centered

SUPPORT_T = 1.0      # print support fin thickness: two lines of a 0.4 nozzle
SUPPORT_GAP = 0.4    # horizontal gap between the support fin and the hanger's fin edge
SUPPORT_START = 3.0  # the support fin starts this far in front of the plate
SUPPORT_TOP_R = 2.0  # rounding on the support fin's top corner
FOOT_W = 6.0         # foot width across X on the bed
FOOT_H = 0.6         # foot's flat height before it tapers to the fin
TINE_W = 0.5         # tine width across X
TINE_H = 0.5         # tine height
TINE_PITCH = 6.0     # vertical spacing between tines
TINE_INTO = 1.0      # how far each tine reaches into the hanger's fin, past its knife edge
TINE_INTO_SUPPORT = 0.3  # how far each tine reaches into the support fin


def build():
    ri = HANDLE_D / 2
    ro = ri + RING_T
    yc = HOOK_OFFSET + ri                   # cradle axis, from the board
    zc = 0.0                                # cradle axis height; the plate top is level with it
    a = math.radians(RIB_ANGLE)
    yf = yc + ro                            # the hook's outside face
    # The rib runs through the point where the cradle's outside would reach RIB_ANGLE,
    # and down toward the board at that angle until it meets the plate. It meets the
    # outside face at the knee.
    yt, zt = yc + ro * math.sin(a), zc - ro * math.cos(a)
    zk = zt + (yf - yt) * math.tan(a)       # knee
    zb = zt - (yt - PLATE_T) * math.tan(a)  # where the rib meets the plate

    # Web and hook in one profile: plate front, top, outside face, knee, rib.
    web = (cq.Workplane("YZ", origin=(-HOOK_W / 2, 0, 0))
           .polyline([(PLATE_T - 0.01, zc), (yf, zc), (yf, zk), (PLATE_T - 0.01, zb)]).close()
           .extrude(HOOK_W))

    # Fin: a triangle (base HOOK_W on the outside face, apex FIN_DEPTH out) swept down
    # the outside face to the knee, then along the rib and on into the plate.
    tri = (cq.Workplane("XY", origin=(0, 0, zc))
           .polyline([(-HOOK_W / 2, yf - 0.5), (HOOK_W / 2, yf - 0.5), (0, yf + FIN_DEPTH)]).close())
    path = cq.Wire.makePolygon([cq.Vector(0, yf, zc), cq.Vector(0, yf, zk),
                                cq.Vector(0, -20.0, zk - (yf + 20.0) * math.tan(a))])
    fin = tri.sweep(cq.Workplane("XY").add(path), transition="right")
    fin = fin.intersect(cq.Workplane("XY").box(4 * HOOK_W, 200, 400, centered=(True, False, True)))  # y >= 0
    zlow = fin.val().BoundingBox().zmin

    plate = (cq.Workplane("XY").box(PLATE_W, PLATE_T, zc - zlow, centered=False)
             .translate((-PLATE_W / 2, 0, zlow)))
    body = plate.union(web).union(fin)

    # Open the cradle: the handle tube, straight, cut along X ...
    tube = cq.Workplane("YZ", origin=(-HOOK_W, 0, 0)).center(yc, zc).circle(ri).extrude(2 * HOOK_W)
    above = cq.Workplane("XY").box(2 * HOOK_W, 2 * ri, ro + 1, centered=(True, True, False)).translate((0, yc, zc))
    body = body.cut(tube).cut(above)
    # ... and the handle's corner: a tube of radius ri bent around a point CORNER_R below
    # the cradle floor, with its bend axis along Y. Only its upper half is cut.
    zbend = zc - ri - CORNER_R
    torus = cq.Solid.makeTorus(CORNER_R + ri, ri, pnt=cq.Vector(0, yc, zbend), dir=cq.Vector(0, 1, 0))
    upper = cq.Workplane("XY").box(4 * (CORNER_R + ri), 2 * ri + 2, 2 * (CORNER_R + ri) + 2,
                                   centered=(True, True, False)).translate((0, yc, zbend)).val()
    body = body.cut(cq.Workplane("XY").add(torus.intersect(upper)))

    # SKADIS pegs: two across the top, 40 apart, and one centered a staggered row below.
    zp = zc - PEG_TOP_INSET
    body = skadis_hooks(body, [(-20.0, zp), (20.0, zp), (0.0, zp - PEG_DROP)])
    # The fin's bottom edge along the rib, and the corner where it meets the edge running
    # up the outside face, in the final frame (bottom on z = 0).
    yk_edge = yf + FIN_DEPTH
    zk_edge = zk - FIN_DEPTH * math.cos(a) + (FIN_DEPTH - FIN_DEPTH * math.sin(a)) * math.tan(a) - zlow
    edge = dict(angle=a, y_corner=yk_edge, z_corner=zk_edge)
    return body.translate((0, 0, -zlow)), edge  # bottom on z = 0


def edge_z(edge, y):
    """Height of the fin's bottom edge at y, along the rib."""
    return edge["z_corner"] - (edge["y_corner"] - y) * math.tan(edge["angle"])


def edge_y(edge, z):
    """Where the fin's bottom edge is at height z, along the rib."""
    return edge["y_corner"] - (edge["z_corner"] - z) / math.tan(edge["angle"])


def build_support(edge):
    """Print-only support fin beside the hanger's fin edge, in the YZ plane at x = 0.

    Its sloped top runs SUPPORT_GAP (measured horizontally) beside the edge, from
    SUPPORT_START in front of the plate to under the corner where the edge turns up the
    hook's outside face. Horizontal tines, TINE_W x TINE_H, bridge the gap every
    TINE_PITCH up, so each prints in the same layers as the edge it touches.
    """
    g = SUPPORT_GAP
    y0, y1 = PLATE_T + SUPPORT_START, edge["y_corner"] + g
    top = lambda y: edge_z(edge, y - g)
    pts = [(y0, 0.0), (y1, 0.0), (y1, top(y1)), (y0, top(y0))]
    fin = (cq.Workplane("YZ", origin=(-SUPPORT_T / 2, 0, 0)).polyline(pts).close()
           .extrude(SUPPORT_T))
    z1 = top(y1)
    fin = fin.edges(cq.selectors.BoxSelector((-1, y1 - 0.01, z1 - 0.01), (1, y1 + 0.01, z1 + 0.01))) \
             .fillet(SUPPORT_TOP_R)
    # Foot: flat FOOT_W wide on the bed, tapering at 45 degrees up to the fin.
    taper = (FOOT_W - SUPPORT_T) / 2
    foot = (cq.Workplane("XZ", origin=(0, y1, 0))
            .polyline([(-FOOT_W / 2, 0), (FOOT_W / 2, 0), (FOOT_W / 2, FOOT_H),
                       (SUPPORT_T / 2, FOOT_H + taper), (-SUPPORT_T / 2, FOOT_H + taper),
                       (-FOOT_W / 2, FOOT_H)]).close()
            .extrude(y1 - y0))
    body = fin.union(foot)
    # Tines: horizontal bars from inside the support fin, across the gap, into the edge.
    zs = []
    z = math.ceil((top(y0) + 1.0) / TINE_PITCH) * TINE_PITCH
    while z + TINE_H < top(y1) - SUPPORT_TOP_R - 1.0:
        zs.append(z)
        z += TINE_PITCH
    for z in zs:
        ye = edge_y(edge, z + TINE_H)           # the edge at the tine's top
        tine = (cq.Workplane("XY").box(TINE_W, TINE_INTO + g + TINE_H + TINE_INTO_SUPPORT, TINE_H,
                                       centered=(True, False, False))
                .translate((0, ye - TINE_INTO, z)))
        body = body.union(tine)
    return body, zs


def write_3mf(path, parts, object_name):
    """Write parts [(name, trimesh)] as ModelPart volumes of one PrusaSlicer object, in place."""
    import zipfile
    ident = "1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"
    verts, tris, vols = [], [], []
    for name, mesh in parts:
        off, first = len(verts), len(tris)
        verts += mesh.vertices.tolist()
        tris += (mesh.faces + off).tolist()
        vols.append((name, first, len(tris) - 1))
    vx = "".join(f'     <vertex x="{v[0]:.6f}" y="{v[1]:.6f}" z="{v[2]:.6f}"/>\n' for v in verts)
    tx = "".join(f'     <triangle v1="{t[0]}" v2="{t[1]}" v3="{t[2]}"/>\n' for t in tris)
    model = f"""<?xml version="1.0" encoding="UTF-8"?>
<model unit="millimeter" xml:lang="en-US"
  xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
  xmlns:slic3rpe="http://schemas.slic3r.org/3mf/2017/06">
 <metadata name="slic3rpe:Version3mf">1</metadata>
 <resources>
  <object id="1" type="model">
   <mesh>
    <vertices>
{vx}    </vertices>
    <triangles>
{tx}    </triangles>
   </mesh>
  </object>
 </resources>
 <build><item objectid="1" transform="1 0 0 0 1 0 0 0 1 0 0 0"/></build>
</model>"""
    vol_xml = "\n".join(f"""  <volume firstid="{a}" lastid="{b}">
   <metadata type="volume" key="name" value="{n}"/>
   <metadata type="volume" key="volume_type" value="ModelPart"/>
   <metadata type="volume" key="matrix" value="{ident}"/>
   <metadata type="volume" key="extruder" value="1"/>
   <mesh edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>
  </volume>""" for n, a, b in vols)
    config = f"""<?xml version="1.0" encoding="UTF-8"?>
<config>
 <object id="1" instances_count="1">
  <metadata type="object" key="name" value="{object_name}"/>
{vol_xml}
 </object>
</config>"""
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", """<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
 <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
 <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
</Types>""")
        zf.writestr("_rels/.rels", """<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
 <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
</Relationships>""")
        zf.writestr("3D/3dmodel.model", model)
        zf.writestr("Metadata/Slic3r_PE_model.config", config)


if __name__ == "__main__":
    import trimesh
    b, edge = build()
    v = b.val()
    bb = v.BoundingBox()
    print("valid", v.isValid(), "solids", b.solids().size(),
          "size", round(bb.xlen, 2), round(bb.ylen, 2), round(bb.zlen, 2))
    sup, tines = build_support(edge)
    print("support valid", sup.val().isValid(), "solids", sup.solids().size(),
          "tines at z", [round(z, 1) for z in tines])
    out = lambda n: os.path.join(HERE, n)
    cq.exporters.export(b, out("theragun_hanger.step"))
    cq.exporters.export(b, out("theragun_hanger.stl"), tolerance=0.01, angularTolerance=0.1)
    cq.exporters.export(sup, out("theragun_hanger_support.stl"), tolerance=0.01, angularTolerance=0.1)
    write_3mf(out("theragun_hanger.3mf"),
              [("Hanger", trimesh.load(out("theragun_hanger.stl"))),
               ("Print support (remove after printing)", trimesh.load(out("theragun_hanger_support.stl")))],
              "Theragun SKADIS hanger")
