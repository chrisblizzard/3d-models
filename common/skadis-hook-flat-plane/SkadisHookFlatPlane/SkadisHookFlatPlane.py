"""
IKEA SKADIS hooks on a flat plane -- parametric Fusion script.

Run: Utilities > Add-Ins > Scripts and Add-Ins > "+" > pick this folder > Run.
Creates a NEW design: a test plate with three hooks (two PitchX apart along the top,
one centered between them PitchZ lower), with User Parameters (Modify > Change
Parameters), named sketches and a feature timeline.

Frame: the plate's back face is the XZ plane. The hooks stick out on one side of it and
the plate is on the other. Each tab hangs below its stem in model Z, so a part modeled
this way hangs on the board with its model Z pointing down. A hook's position
(HookXn, HookZn) is the center of its stem across X and the top of its stem in Z.

To reuse: copy the hook features onto your own flat face, or build your part on the
plate's front face.
"""
import adsk.core, adsk.fusion, traceback

MM = 0.1  # Fusion API internal units are cm

PARAMS = [
    ('PlateW',      '50 mm',  'mm', 'Test plate width'),
    ('PlateH',      '40 mm',  'mm', 'Test plate height'),
    ('PlateT',      '3 mm',   'mm', 'Test plate thickness'),
    ('HookW',       '4.7 mm', 'mm', 'Hook width across the slot (slot is 5)'),
    ('StemH',       '7.5 mm', 'mm', 'Stem height'),
    ('StemL',       '5.2 mm', 'mm', 'Stem length: board thickness (5) + clearance'),
    ('TabH',        '14 mm',  'mm', 'Tab height, from the stem top down'),
    ('TabT',        '5.2 mm', 'mm', 'Tab thickness'),
    ('BaseFillet',  '1 mm',   'mm', 'Fillet where the stem meets the plate'),
    ('InnerFillet', '1 mm',   'mm', 'Fillet between the stem bottom and the tab'),
    ('TabEdgeR',    '1 mm',   'mm', 'Rounding on the tab back edges'),
    ('PitchX',      '40 mm',  'mm', 'SKADIS slot pitch across a row'),
    ('PitchZ',      '20 mm',  'mm', 'SKADIS row pitch (alternate rows shift PitchX/2)'),
    ('HookX1',      '5 mm',   'mm', 'Hook 1 stem center X'),
    ('HookZ1',      '37 mm',  'mm', 'Hook 1 stem top Z'),
]
DERIVED = [
    ('HookX2', 'HookX1 + PitchX',   'Hook 2: same row as hook 1'),
    ('HookZ2', 'HookZ1',            ''),
    ('HookX3', 'HookX1 + PitchX/2', 'Hook 3: next row down, shifted half a pitch'),
    ('HookZ3', 'HookZ1 - PitchZ',   ''),
]


def VI(expr):
    return adsk.core.ValueInput.createByString(expr)


def P(x, y, z=0.0):
    return adsk.core.Point3D.create(x * MM, y * MM, z * MM)


def S(sk, pt):
    p = sk.modelToSketchSpace(pt)
    p.z = 0
    return p


def dim_dist(sk, p1, p2, horizontal, expr):
    o = (adsk.fusion.DimensionOrientations.HorizontalDimensionOrientation if horizontal
         else adsk.fusion.DimensionOrientations.VerticalDimensionOrientation)
    a, b = p1.geometry, p2.geometry
    txt = adsk.core.Point3D.create((a.x + b.x) / 2 + 0.3, (a.y + b.y) / 2 + 0.3, 0)
    d = sk.sketchDimensions.addDistanceDimension(p1, p2, o, txt)
    d.parameter.expression = expr
    return d


def plate_rect(sk, W, H):
    """Rectangle from the sketch origin to (W, H) in model X/Z, dimensioned PlateW x PlateH."""
    L = sk.sketchCurves.sketchLines
    o = sk.originPoint
    l1 = L.addByTwoPoints(o, S(sk, P(W, 0, 0)))
    l2 = L.addByTwoPoints(l1.endSketchPoint, S(sk, P(W, 0, H)))
    l3 = L.addByTwoPoints(l2.endSketchPoint, S(sk, P(0, 0, H)))
    l4 = L.addByTwoPoints(l3.endSketchPoint, o)
    gc = sk.geometricConstraints
    gc.addHorizontal(l1); gc.addHorizontal(l3); gc.addVertical(l2); gc.addVertical(l4)
    dim_dist(sk, o, l2.endSketchPoint, True, 'PlateW')
    dim_dist(sk, o, l2.endSketchPoint, False, 'PlateH')


def stadium(sk, x, z, h, x_name, z_name, h_name):
    """Vertical stadium HookW wide and h tall, its top at z, centered on x."""
    r = HOOK_W / 2
    L = sk.sketchCurves.sketchLines
    A = sk.sketchCurves.sketchArcs
    lr = L.addByTwoPoints(S(sk, P(x + r, 0, z - h + r)), S(sk, P(x + r, 0, z - r)))
    ll = L.addByTwoPoints(S(sk, P(x - r, 0, z - r)), S(sk, P(x - r, 0, z - h + r)))
    top = A.addByThreePoints(lr.endSketchPoint, S(sk, P(x, 0, z)), ll.startSketchPoint)
    bot = A.addByThreePoints(ll.endSketchPoint, S(sk, P(x, 0, z - h)), lr.startSketchPoint)
    gc = sk.geometricConstraints
    gc.addVertical(lr); gc.addVertical(ll)
    for arc in (top, bot):
        for ln in (lr, ll):
            try: gc.addTangent(arc, ln)
            except Exception: pass
    o = sk.originPoint
    dim_dist(sk, o, lr.startSketchPoint, True, '%s + HookW/2' % x_name)
    dim_dist(sk, o, ll.startSketchPoint, True, '%s - HookW/2' % x_name)
    dim_dist(sk, o, lr.startSketchPoint, False, '%s - %s + HookW/2' % (z_name, h_name))
    dim_dist(sk, o, lr.endSketchPoint, False, '%s - HookW/2' % z_name)


HOOK_W = 4.7  # replaced in run() by the parameter value


def run(context):
    global HOOK_W
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
        design = adsk.fusion.Design.cast(app.activeProduct)
        design.designType = adsk.fusion.DesignTypes.ParametricDesignType
        comp = design.rootComponent
        ups = design.userParameters
        for n, e, u, c in PARAMS:
            ups.add(n, VI(e), u, c)
        for n, e, c in DERIVED:
            ups.add(n, VI(e), 'mm', c)
        g = lambda n: ups.itemByName(n).value * 10.0  # mm
        HOOK_W = g('HookW')
        StemH, StemL, TabH, TabT = g('StemH'), g('StemL'), g('TabH'), g('TabT')
        hooks = [(i, g('HookX%d' % i), g('HookZ%d' % i)) for i in (1, 2, 3)]

        ext = comp.features.extrudeFeatures
        NewBody = adsk.fusion.FeatureOperations.NewBodyFeatureOperation
        Join = adsk.fusion.FeatureOperations.JoinFeatureOperation
        POS = adsk.fusion.ExtentDirections.PositiveExtentDirection
        NEG = adsk.fusion.ExtentDirections.NegativeExtentDirection
        Dist = adsk.fusion.DistanceExtentDefinition

        # ---------- 1. Plate, on the negative side of the XZ plane
        sk = comp.sketches.add(comp.xZConstructionPlane); sk.name = 'Plate'
        plate_rect(sk, g('PlateW'), g('PlateH'))
        ei = ext.createInput(sk.profiles.item(0), NewBody)
        ei.setOneSideExtent(Dist.create(VI('PlateT')), NEG)
        f = ext.add(ei); f.name = 'Plate'
        f.bodies.item(0).name = 'SKADIS Hook Plate'

        # ---------- 2. Stems, on the positive side of the XZ plane
        sk = comp.sketches.add(comp.xZConstructionPlane); sk.name = 'Hook Stems'
        for i, x, z in hooks:
            stadium(sk, x, z, StemH, 'HookX%d' % i, 'HookZ%d' % i, 'StemH')
        profs = adsk.core.ObjectCollection.create()
        for p in sk.profiles: profs.add(p)
        ei = ext.createInput(profs, Join)
        ei.setOneSideExtent(Dist.create(VI('StemL')), POS)
        ext.add(ei).name = 'Hook Stems'

        # ---------- 3. Tabs, from the end of the stems
        pi = comp.constructionPlanes.createInput()
        pi.setByOffset(comp.xZConstructionPlane, VI('StemL'))
        tabPl = comp.constructionPlanes.add(pi); tabPl.name = 'Board Back Plane'
        sk = comp.sketches.add(tabPl); sk.name = 'Hook Tabs'
        for i, x, z in hooks:
            stadium(sk, x, z, TabH, 'HookX%d' % i, 'HookZ%d' % i, 'TabH')
        profs = adsk.core.ObjectCollection.create()
        for p in sk.profiles: profs.add(p)
        ei = ext.createInput(profs, Join)
        ei.setOneSideExtent(Dist.create(VI('TabT')), POS)
        ext.add(ei).name = 'Hook Tabs'

        # ---------- 4. Fillets. Edges are found by where they lie; |y| is the distance
        # from the plate's back face along the hooks.
        eps = 0.02  # mm

        def edges_at(depth, zlo_off, zhi_off):
            """Edges at |y| = depth within each hook, between zlo_off and zhi_off below its top."""
            col = adsk.core.ObjectCollection.create()
            for e in comp.bRepBodies.item(0).edges:
                bb = e.boundingBox
                y0, y1 = abs(bb.minPoint.y) * 10, abs(bb.maxPoint.y) * 10
                if abs(y0 - depth) > eps or abs(y1 - depth) > eps:
                    continue
                x0, x1 = bb.minPoint.x * 10, bb.maxPoint.x * 10
                z0, z1 = bb.minPoint.z * 10, bb.maxPoint.z * 10
                for _, hx, hz in hooks:
                    if (x0 >= hx - HOOK_W / 2 - eps and x1 <= hx + HOOK_W / 2 + eps and
                            z0 >= hz - zhi_off - eps and z1 <= hz - zlo_off + eps):
                        col.add(e)
                        break
            return col

        def fillet(edges, expr, name):
            if edges.count == 0:
                return
            fi = comp.features.filletFeatures.createInput()
            try:
                fi.edgeSetInputs.addConstantRadiusEdgeSet(edges, VI(expr), False)
            except Exception:
                fi.addConstantRadiusEdgeSet(edges, VI(expr), False)
            comp.features.filletFeatures.add(fi).name = name

        fillet(edges_at(StemL + TabT, 0, TabH), 'TabEdgeR', 'Tab Edge Round')
        fillet(edges_at(StemL, StemH / 2, StemH), 'InnerFillet', 'Stem-Tab Fillet')
        fillet(edges_at(0, 0, StemH), 'BaseFillet', 'Stem Base Fillet')

        app.activeViewport.fit()
        ui.messageBox('Plate built.\nEdit dimensions via Modify > Change Parameters.')
    except Exception:
        if ui:
            ui.messageBox('Failed:\n{}'.format(traceback.format_exc()))
