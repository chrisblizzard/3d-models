// Sunpak 35 mm dovetail QR plate + GoPro 3-prong mount (parametric)
// Plate bottom on Z=0, slides along Y, GoPro hole axis along Y. All mm.
BaseW     = 36.8;   // dovetail bottom width
BaseL     = 35.6;   // length along slide direction (vertical ends)
BaseH     = 8;     // dovetail height (channel depth)
TopAng    = 121;   // inside top angle of trapezoid
MountAngle= 90;    // GoPro mount rotation about Z (0 = hole along slide)
RiserH    = 15;    // riser lifting the mount above the plate top
RiserNeckH= 3;     // straight section at the top of the riser (knob clearance)
RiserInset= 2;     // riser foot inset from the plate top edges
Embed     = 1;     // mount sunk into base
FingerT   = 3.05;  // GoPro finger thickness
FingerGap = 3.3;   // gap between fingers
FingerR   = 7.5;   // finger outer radius
PivotH    = 8.9;   // hole center above plate top
GapFloor  = 0;     // material left under the gaps
HoleD     = 5.1;   // thumbscrew hole
BossR     = 6.5;   // nut boss radius
BossDrop  = 0.5;   // boss arc center below pivot
NutBossT  = 2.4;   // nut boss thickness
NutF2F    = 8.1;   // hex pocket across flats
NutDepth  = 2.4;   // hex pocket depth
$fn = 96;

FingerW = 3*FingerT + 2*FingerGap;
TopW    = BaseW - 2*BaseH*tan(TopAng - 90);
zc      = BaseH + RiserH + PivotH;

// U profile in XZ (flat bottom at BaseH, round top), extruded from y0 to y1
module u(R, zcc, y0, y1) {
  translate([0, y1, 0]) rotate([90,0,0]) linear_extrude(y1 - y0)
    hull() { translate([-R, BaseH-Embed]) square([2*R, 0.01]);
             translate([0, zcc]) circle(r=R); }
}

module mount() {
  difference() {
    union() {
      u(FingerR, zc, -FingerW/2, FingerW/2);
      u(BossR, zc - BossDrop, FingerW/2 - 0.01, FingerW/2 + NutBossT);
    }
    for (s=[1,-1])
      translate([-FingerR-1, s>0 ? FingerT/2 : -FingerT/2-FingerGap, BaseH+RiserH+GapFloor])
        cube([2*FingerR+2, FingerGap, PivotH+FingerR+2]);
    translate([0, 50, zc]) rotate([90,0,0]) cylinder(d=HoleD, h=100);
    translate([0, FingerW/2 + NutBossT + 0.01, zc]) rotate([90,0,0])
      cylinder(d=NutF2F/cos(30), h=NutDepth+0.01, $fn=6);
  }
}

union() {
  rotate([90,0,0]) linear_extrude(BaseL, center=true)
    polygon([[-BaseW/2,0],[BaseW/2,0],[TopW/2,BaseH],[-TopW/2,BaseH]]);
  // riser pedestal: plate top (inset) up to the mount footprint
  hull() {
    translate([0,0,BaseH]) linear_extrude(0.01)
      square([TopW - 2*RiserInset, BaseL - 2*RiserInset], center=true);
    translate([0,0,BaseH + RiserH - RiserNeckH - 0.01]) linear_extrude(0.01)
      square([FingerW + 2*NutBossT, 2*FingerR], center=true);
  }
  rotate([0,0,MountAngle]) mount();
}
