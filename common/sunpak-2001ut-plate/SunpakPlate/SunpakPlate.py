"""
Bare Sunpak 2001UT quick-release plate -- parametric Fusion script.

Run: Utilities > Add-Ins > Scripts and Add-Ins > "+" > pick this folder > Run.
Creates a NEW design with User Parameters (Modify > Change Parameters) and a named
dovetail sketch. Build other parts on the plate's top face at z = BaseH.

Frame: plate bottom on XY, Z up, slide direction = Y. In a Y-up document it will look
like it is lying on its side.
"""
import adsk.core, adsk.fusion, traceback

MM = 0.1  # Fusion API internal units are cm

PARAMS = [
    ('BaseW',  '36.8 mm', 'mm',  'Dovetail width at the bottom, across the slanted sides'),
    ('BaseL',  '35.6 mm', 'mm',  'Length between the vertical ends (slide direction)'),
    ('BaseH',  '8 mm',    'mm',  'Dovetail height (channel depth)'),
    ('TopAng', '121 deg', 'deg', 'Inside top angle of the dovetail trapezoid'),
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


def run(context):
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
        ups.add('TopW', VI('BaseW - 2*BaseH*tan(TopAng - 90 deg)'), 'mm', 'Top face width (derived)')

        g = lambda n: ups.itemByName(n).value * 10.0  # mm
        BaseW, BaseH, TopW = g('BaseW'), g('BaseH'), g('TopW')
        ext = comp.features.extrudeFeatures
        NewBody = adsk.fusion.FeatureOperations.NewBodyFeatureOperation

        # Dovetail: trapezoid on XZ, extruded along Y
        sk = comp.sketches.add(comp.xZConstructionPlane); sk.name = 'Dovetail Profile'
        L = sk.sketchCurves.sketchLines
        b, t = BaseW / 2, TopW / 2
        lb = L.addByTwoPoints(S(sk, P(-b, 0, 0)), S(sk, P(b, 0, 0)))
        lr = L.addByTwoPoints(lb.endSketchPoint, S(sk, P(t, 0, BaseH)))
        lt = L.addByTwoPoints(lr.endSketchPoint, S(sk, P(-t, 0, BaseH)))
        L.addByTwoPoints(lt.endSketchPoint, lb.startSketchPoint)
        gc = sk.geometricConstraints
        gc.addHorizontal(lb); gc.addHorizontal(lt)
        gc.addCoincident(sk.originPoint, lb)
        o = sk.originPoint
        dim_dist(sk, o, lb.startSketchPoint, True, 'BaseW/2')
        dim_dist(sk, o, lb.endSketchPoint, True, 'BaseW/2')
        dim_dist(sk, o, lt.startSketchPoint, True, 'TopW/2')
        dim_dist(sk, o, lt.endSketchPoint, True, 'TopW/2')
        dim_dist(sk, o, lt.startSketchPoint, False, 'BaseH')
        ei = ext.createInput(sk.profiles.item(0), NewBody)
        ei.setSymmetricExtent(VI('BaseL'), True)
        f = ext.add(ei); f.name = 'Dovetail Base'
        f.bodies.item(0).name = 'QR Plate'

        app.activeViewport.fit()
        ui.messageBox('Plate built.\nEdit dimensions via Modify > Change Parameters.')
    except Exception:
        if ui:
            ui.messageBox('Failed:\n{}'.format(traceback.format_exc()))
