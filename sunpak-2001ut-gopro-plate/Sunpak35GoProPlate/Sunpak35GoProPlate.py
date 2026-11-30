"""
Sunpak 35 mm dovetail QR plate with GoPro 3-prong mount -- parametric Fusion script.

Run: Utilities > Add-Ins > Scripts and Add-Ins > "+" > pick this folder > Run.
Creates a NEW design with User Parameters (Modify > Change Parameters), named sketches,
and a feature timeline. Edit a parameter and everything rebuilds.

Frame: plate bottom on XY, Z up, slide direction = Y. The GoPro mount is built as its
own body (hole axis = Y), rotated by MountAngle about Z, then joined to the base.
MountAngle 90 deg = hole axis across the slide; 0 deg = along the slide.
(In a Y-up document it will look like it's lying on its side -- irrelevant for printing.)

  BaseW / BaseL / BaseH   dovetail bottom width, slide length, height
  TopAng                  inside top angle of the dovetail trapezoid
  Finger* / PivotH / HoleD   GoPro 3-prong geometry
  RiserH / RiserNeckH / RiserInset
                          riser under the mount: a tapered pedestal from the plate top
                          (inset by RiserInset) up to the mount footprint, then a
                          straight neck of RiserNeckH with the fingers' footprint.
                          The pedestal top is laid out for MountAngle 90 deg.
  BossR / BossDrop / NutBossT  smaller boss on the nut side
  NutF2F / NutDepth       hex pocket for the GoPro thumbscrew nut
"""
import adsk.core, adsk.fusion, traceback, math

MM = 0.1  # Fusion API internal units are cm

PARAMS = [
    ('BaseW',     '36.8 mm',   'mm',  'Dovetail bottom width'),
    ('BaseL',     '35.6 mm',   'mm',  'Length along slide direction (vertical ends)'),
    ('BaseH',     '8 mm',    'mm',  'Dovetail height (channel depth)'),
    ('TopAng',    '121 deg', 'deg', 'Inside top angle of trapezoid'),
    ('MountAngle','90 deg',  'deg', 'GoPro mount rotation about Z (0 = hole along slide)'),
    ('RiserH',    '15 mm',   'mm',  'Height of the riser lifting the GoPro mount above the plate top'),
    ('RiserNeckH','3 mm',    'mm',  'Straight section at the top of the riser, for thumbscrew knob clearance'),
    ('RiserInset','2 mm',    'mm',  'Inset of the riser foot from the plate top edges'),
    ('Embed',     '1 mm',    'mm',  'How far the mount is sunk into the base'),
    ('FingerT',   '3.05 mm', 'mm',  'GoPro finger thickness'),
    ('FingerGap', '3.3 mm',  'mm',  'Gap between fingers'),
    ('FingerR',   '7.5 mm',  'mm',  'Finger outer radius'),
    ('PivotH',    '8.9 mm',  'mm',  'Hole center height above plate top'),
    ('GapFloor',  '0 mm',    'mm',  'Material left at bottom of finger gaps'),
    ('HoleD',     '5.1 mm',  'mm',  'Thumbscrew hole'),
    ('BossR',     '6.5 mm',  'mm',  'Nut boss radius'),
    ('BossDrop',  '0.5 mm',  'mm',  'Nut boss arc center below pivot'),
    ('NutBossT',  '2.4 mm',  'mm',  'Nut boss thickness'),
    ('NutF2F',    '8.1 mm',  'mm',  'Hex pocket across flats'),
    ('NutDepth',  '2.4 mm',  'mm',  'Hex pocket depth'),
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


def rect(sk, c1, c2, exprs):
    """Rectangle from model corners c1/c2; exprs = abs distances from sketch origin
    (horiz c1, vert c1, horiz c2, vert c2)."""
    a, c = S(sk, c1), S(sk, c2)
    L = sk.sketchCurves.sketchLines
    l1 = L.addByTwoPoints(a, adsk.core.Point3D.create(c.x, a.y, 0))
    l2 = L.addByTwoPoints(l1.endSketchPoint, c)
    l3 = L.addByTwoPoints(l2.endSketchPoint, adsk.core.Point3D.create(a.x, c.y, 0))
    L.addByTwoPoints(l3.endSketchPoint, l1.startSketchPoint)
    gc = sk.geometricConstraints
    gc.addHorizontal(l1); gc.addHorizontal(l3)
    gc.addVertical(l2); gc.addVertical(L.item(L.count - 1))
    o = sk.originPoint
    p1, p2 = l1.startSketchPoint, l2.endSketchPoint
    dim_dist(sk, o, p1, True, exprs[0]); dim_dist(sk, o, p1, False, exprs[1])
    dim_dist(sk, o, p2, True, exprs[2]); dim_dist(sk, o, p2, False, exprs[3])


def u_profile(sk, R, zb, zc, R_expr, zb_expr, zc_expr):
    """Flat-bottom U with semicircular top, centered on x=0, on an XZ-parallel sketch.
    Returns the arc (its center point is the pivot)."""
    L = sk.sketchCurves.sketchLines
    l1 = L.addByTwoPoints(S(sk, P(-R, 0, zb)), S(sk, P(R, 0, zb)))
    l2 = L.addByTwoPoints(l1.endSketchPoint, S(sk, P(R, 0, zc)))
    l3 = L.addByTwoPoints(S(sk, P(-R, 0, zc)), l1.startSketchPoint)
    arc = sk.sketchCurves.sketchArcs.addByThreePoints(
        l2.endSketchPoint, S(sk, P(0, 0, zc + R)), l3.startSketchPoint)
    gc = sk.geometricConstraints
    gc.addHorizontal(l1); gc.addVertical(l2); gc.addVertical(l3)
    for ln in (l2, l3):
        try: gc.addTangent(arc, ln)
        except Exception: pass
    o = sk.originPoint
    dim_dist(sk, o, l1.startSketchPoint, True, R_expr)
    dim_dist(sk, o, l1.endSketchPoint, True, R_expr)
    dim_dist(sk, o, l1.startSketchPoint, False, zb_expr)
    try: dim_dist(sk, o, arc.centerSketchPoint, False, zc_expr)
    except Exception: pass
    return arc


def offset_plane(comp, base, expr, name):
    pi = comp.constructionPlanes.createInput()
    pi.setByOffset(base, VI(expr))
    pl = comp.constructionPlanes.add(pi)
    pl.name = name
    return pl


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
        ups.add('TopW', VI('BaseW - 2*BaseH*tan(TopAng - 90 deg)'), 'mm', 'Dovetail top width (derived)')
        ups.add('FingerW', VI('3*FingerT + 2*FingerGap'), 'mm', 'Total width of 3 fingers (derived)')

        g = lambda n: ups.itemByName(n).value * 10.0  # mm
        BaseW, BaseL, BaseH, TopW = g('BaseW'), g('BaseL'), g('BaseH'), g('TopW')
        FingerT, FingerGap, FingerR = g('FingerT'), g('FingerGap'), g('FingerR')
        PivotH, GapFloor, FingerW = g('PivotH'), g('GapFloor'), g('FingerW')
        BossR, BossDrop = g('BossR'), g('BossDrop')
        NutF2F = g('NutF2F')
        Embed, RiserH = g('Embed'), g('RiserH')
        zc = BaseH + RiserH + PivotH
        ext = comp.features.extrudeFeatures
        NewBody = adsk.fusion.FeatureOperations.NewBodyFeatureOperation
        Join = adsk.fusion.FeatureOperations.JoinFeatureOperation
        Cut = adsk.fusion.FeatureOperations.CutFeatureOperation
        POS = adsk.fusion.ExtentDirections.PositiveExtentDirection
        NEG = adsk.fusion.ExtentDirections.NegativeExtentDirection
        Dist = adsk.fusion.DistanceExtentDefinition

        # ---------- 1. Dovetail base: trapezoid on XZ, extruded along Y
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
        base = f.bodies.item(0); base.name = 'QR Plate'

        # ---------- 2. Riser pedestal: loft from the plate top to the mount footprint.
        # The top rectangle is symmetric about the mount so it fits either nut-boss side.
        footPl = offset_plane(comp, comp.xYConstructionPlane, 'BaseH', 'Riser Foot Plane')
        sk = comp.sketches.add(footPl); sk.name = 'Riser Foot'
        fx, fy = TopW / 2 - g('RiserInset'), BaseL / 2 - g('RiserInset')
        rect(sk, P(-fx, -fy, BaseH), P(fx, fy, BaseH),
             ('TopW/2 - RiserInset', 'BaseL/2 - RiserInset', 'TopW/2 - RiserInset', 'BaseL/2 - RiserInset'))
        foot = sk.profiles.item(0)
        zt = BaseH + RiserH - g('RiserNeckH')
        topPl = offset_plane(comp, comp.xYConstructionPlane, 'BaseH + RiserH - RiserNeckH', 'Riser Top Plane')
        sk = comp.sketches.add(topPl); sk.name = 'Riser Top'
        tx, ty = FingerW / 2 + g('NutBossT'), FingerR
        rect(sk, P(-tx, -ty, zt), P(tx, ty, zt),
             ('FingerW/2 + NutBossT', 'FingerR', 'FingerW/2 + NutBossT', 'FingerR'))
        li = comp.features.loftFeatures.createInput(Join)
        li.loftSections.add(foot)
        li.loftSections.add(sk.profiles.item(0))
        try:
            li.participantBodies = [base]
        except Exception:
            pass
        comp.features.loftFeatures.add(li).name = 'Riser Pedestal'

        # ---------- 3. GoPro finger block (3 fingers, hole axis = Y)
        sk = comp.sketches.add(comp.xZConstructionPlane); sk.name = 'GoPro Finger Profile'
        fingerArc = u_profile(sk, FingerR, BaseH - Embed, zc, 'FingerR', 'BaseH - Embed', 'BaseH + RiserH + PivotH')
        ei = ext.createInput(sk.profiles.item(0), NewBody)
        ei.setSymmetricExtent(VI('FingerW'), True)
        f = ext.add(ei); f.name = 'GoPro Finger Block'
        mount = f.bodies.item(0); mount.name = 'GoPro Mount'

        def on_mount(ei, name):
            ei.participantBodies = [mount]
            f = ext.add(ei); f.name = name
            return f.bodies.item(0) if f.bodies.count else mount

        # ---------- 4. Finger gaps
        gapPl = offset_plane(comp, comp.xYConstructionPlane, 'BaseH + RiserH + GapFloor', 'Gap Floor Plane')
        sk = comp.sketches.add(gapPl); sk.name = 'Finger Gaps'
        zg = BaseH + RiserH + GapFloor
        x = FingerR + 1
        for s in (1, -1):
            rect(sk, P(-x, s * FingerT / 2, zg), P(x, s * (FingerT / 2 + FingerGap), zg),
                 ('FingerR + 1 mm', 'FingerT/2', 'FingerR + 1 mm', 'FingerT/2 + FingerGap'))
        profs = adsk.core.ObjectCollection.create()
        for p in sk.profiles: profs.add(p)
        ei = ext.createInput(profs, Cut)
        ei.setOneSideExtent(Dist.create(VI('PivotH + FingerR + 2 mm')), POS)
        mount = on_mount(ei, 'Finger Gaps')

        # ---------- 5. Nut boss on one outer finger
        bossPl = offset_plane(comp, comp.xZConstructionPlane, 'FingerW/2', 'Finger Outer Face Plane')
        sk = comp.sketches.add(bossPl); sk.name = 'Nut Boss Profile'
        u_profile(sk, BossR, BaseH - Embed, zc - BossDrop, 'BossR', 'BaseH - Embed', 'BaseH + RiserH + PivotH - BossDrop')
        ei = ext.createInput(sk.profiles.item(0), Join)
        ei.setOneSideExtent(Dist.create(VI('NutBossT')), POS)
        mount = on_mount(ei, 'Nut Boss')

        # ---------- 6. Thumbscrew hole (through all)
        sk = comp.sketches.add(comp.xZConstructionPlane); sk.name = 'Thumbscrew Hole'
        c = sk.project(fingerArc.centerSketchPoint).item(0)
        circ = sk.sketchCurves.sketchCircles.addByCenterRadius(c, g('HoleD') / 2 * MM)
        sk.sketchDimensions.addDiameterDimension(
            circ, adsk.core.Point3D.create(c.geometry.x + 0.5, c.geometry.y + 0.5, 0)
        ).parameter.expression = 'HoleD'
        ei = ext.createInput(sk.profiles.item(0), Cut)
        ei.setAllExtent(adsk.fusion.ExtentDirections.SymmetricExtentDirection)
        mount = on_mount(ei, 'Thumbscrew Hole')

        # ---------- 7. Hex nut pocket (flats top/bottom)
        hexPl = offset_plane(comp, comp.xZConstructionPlane, 'FingerW/2 + NutBossT', 'Nut Face Plane')
        sk = comp.sketches.add(hexPl); sk.name = 'Nut Hex'
        c = sk.project(fingerArc.centerSketchPoint).item(0)
        cx, cy = c.geometry.x, c.geometry.y
        cc = sk.sketchCurves.sketchCircles.addByCenterRadius(c, NutF2F / 2 * MM)
        cc.isConstruction = True
        sk.sketchDimensions.addDiameterDimension(
            cc, adsk.core.Point3D.create(cx + 0.6, cy + 0.6, 0)).parameter.expression = 'NutF2F'
        Rc = NutF2F / 2 / math.cos(math.pi / 6) * MM
        pts = [adsk.core.Point3D.create(cx + Rc * math.cos(k * math.pi / 3),
                                        cy + Rc * math.sin(k * math.pi / 3), 0) for k in range(6)]
        L = sk.sketchCurves.sketchLines
        lines = [L.addByTwoPoints(pts[0], pts[1])]
        for k in range(1, 5):
            lines.append(L.addByTwoPoints(lines[-1].endSketchPoint, pts[k + 1]))
        lines.append(L.addByTwoPoints(lines[-1].endSketchPoint, lines[0].startSketchPoint))
        gc = sk.geometricConstraints
        for ln in lines:
            try: gc.addTangent(ln, cc)
            except Exception: pass
        for ln in lines[1:]:
            try: gc.addEqual(lines[0], ln)
            except Exception: pass
        try: gc.addHorizontal(lines[1])
        except Exception: pass
        ei = ext.createInput(sk.profiles.item(0), Cut)
        ei.setOneSideExtent(Dist.create(VI('NutDepth')), NEG)
        mount = on_mount(ei, 'Nut Pocket')

        # ---------- 8. Rotate the mount about Z, then join it to the base
        mv = comp.features.moveFeatures
        coll = adsk.core.ObjectCollection.create(); coll.add(mount)
        try:
            mi = mv.createInput2(coll)
        except Exception:
            mi = mv.createInput(coll, adsk.core.Matrix3D.create())
        mi.defineAsRotate(comp.zConstructionAxis, VI('MountAngle'))
        mv.add(mi).name = 'Rotate GoPro Mount'
        tools = adsk.core.ObjectCollection.create(); tools.add(mount)
        ci = comp.features.combineFeatures.createInput(base, tools)
        ci.operation = Join
        comp.features.combineFeatures.add(ci).name = 'Join Mount to Base'

        app.activeViewport.fit()
        ui.messageBox('Plate built.\nEdit dimensions via Modify > Change Parameters.')
    except Exception:
        if ui:
            ui.messageBox('Failed:\n{}'.format(traceback.format_exc()))
