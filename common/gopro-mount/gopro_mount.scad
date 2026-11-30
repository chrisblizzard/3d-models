// GoPro 3-prong mount on a square base.
// Reuse in another design with:  use <path/to/gopro_mount.scad>
//   then call gopro_mount(deck=<z of the surface>, angle=<rotation about Z>).
// Rendering this file directly builds the mount on a square base.

BaseS = 25;   // base side
BaseH = 5;    // base height

FingerT   = 3.05;  // finger thickness
FingerGap = 3.3;   // gap between fingers
FingerR   = 7.5;   // finger outer radius
PivotH    = 8.9;   // hole center above the deck
HoleD     = 5.1;   // thumbscrew hole
BossR     = 6.5;   // nut-side boss radius
BossDrop  = 0.5;   // boss arc center below the pivot
NutBossT  = 2.4;   // boss thickness
NutF2F    = 8.1;   // hex pocket across flats
NutDepth  = 2.4;   // hex pocket depth
Embed     = 1;     // mount extends this far below the deck, to fuse with the base
$fn = 96;

// Flat-bottomed U in XZ with a round top, from y0 to y1
module _u(R, zc, y0, y1, zb) {
  translate([0, y1, 0]) rotate([90,0,0]) linear_extrude(y1 - y0)
    hull() { translate([-R, zb]) square([2*R, 0.01]);
             translate([0, zc]) circle(r=R); }
}

// Mount standing on z=deck. angle 0: hole axis along Y, nut boss on +Y.
module gopro_mount(deck=0, angle=0) {
  fw = 3*FingerT + 2*FingerGap;
  zc = deck + PivotH;
  rotate([0,0,angle]) difference() {
    union() {
      _u(FingerR, zc, -fw/2, fw/2, deck - Embed);
      _u(BossR, zc - BossDrop, fw/2 - 0.01, fw/2 + NutBossT, deck - Embed);
    }
    for (s=[1,-1])
      translate([-FingerR-1, s>0 ? FingerT/2 : -FingerT/2-FingerGap, deck])
        cube([2*FingerR+2, FingerGap, PivotH+FingerR+2]);
    translate([0, 50, zc]) rotate([90,0,0]) cylinder(d=HoleD, h=100);
    translate([0, fw/2 + NutBossT + 0.01, zc]) rotate([90,0,0])
      cylinder(d=NutF2F/cos(30), h=NutDepth+0.01, $fn=6);
  }
}

translate([-BaseS/2, -BaseS/2, 0]) cube([BaseS, BaseS, BaseH]);
gopro_mount(deck=BaseH);
