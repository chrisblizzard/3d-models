import cadquery as cq, math
BaseW=36.8; BaseL=35.6; BaseH=8; TopAng=121
FingerT=3.05; FingerGap=3.3; FingerR=7.5; PivotH=8.9; GapFloor=0; HoleD=5.1
MountAngle=90; Embed=1; RiserH=15; RiserNeckH=3; RiserInset=2
BossR=6.5; BossDrop=0.5; NutBossT=2.4; NutF2F=8.1; NutDepth=2.4
FingerW=3*FingerT+2*FingerGap
TopW=BaseW-2*BaseH*math.tan(math.radians(TopAng-90)); zc=BaseH+RiserH+PivotH
def u(R,zcc,y0,y1):  # U profile in XZ spanning y0..y1
    return (cq.Workplane("XZ",origin=(0,y1,0)).moveTo(-R,BaseH-Embed).lineTo(R,BaseH-Embed).lineTo(R,zcc)
            .threePointArc((0,zcc+R),(-R,zcc)).close().extrude(y1-y0))
body=(cq.Workplane("XZ").polyline([(-BaseW/2,0),(BaseW/2,0),(TopW/2,BaseH),(-TopW/2,BaseH)]).close()
      .extrude(BaseL/2,both=True))
ped=(cq.Workplane("XY").workplane(offset=BaseH).rect(TopW-2*RiserInset,BaseL-2*RiserInset)
     .workplane(offset=RiserH-RiserNeckH).rect(FingerW+2*NutBossT,2*FingerR).loft(combine=True))
body=body.union(ped)
mount=u(FingerR,zc,-FingerW/2,FingerW/2)
for s_ in (1,-1):
    mount=mount.cut(cq.Workplane("XY").box(2*FingerR+2,FingerGap,FingerR+PivotH+5,centered=(True,True,False))
                  .translate((0,s_*(FingerT/2+FingerGap/2),BaseH+RiserH+GapFloor)))
mount=mount.union(u(BossR,zc-BossDrop,FingerW/2,FingerW/2+NutBossT))
mount=mount.cut(cq.Workplane("XZ",origin=(0,50,0)).center(0,zc).circle(HoleD/2).extrude(100))
y1=FingerW/2+NutBossT
mount=mount.cut(cq.Workplane("XZ",origin=(0,y1+0.01,0)).center(0,zc).polygon(6,NutF2F/math.cos(math.pi/6)).extrude(NutDepth+0.01))
body=body.union(mount.rotate((0,0,0),(0,0,1),MountAngle))
bb=body.val().BoundingBox(); print("bbox",round(bb.xlen,2),round(bb.ylen,2),round(bb.zlen,2),"valid",body.val().isValid(),"topW",round(TopW,2))
cq.exporters.export(body,"sunpak35_gopro_plate.step")
cq.exporters.export(body,"sunpak35_gopro_plate.stl",tolerance=0.01,angularTolerance=0.1)
