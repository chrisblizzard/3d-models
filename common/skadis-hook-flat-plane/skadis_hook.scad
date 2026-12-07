// IKEA SKADIS hooks for the back of a flat plane.
// Reuse in another design with:  use <path/to/skadis_hook.scad>
//   then  skadis_hooks(skadis_grid(cols, rows, x0, z0));  or  skadis_hook(x, z);
// Rendering this file directly builds a test plate with three hooks.
//
// Frame: the flat back face is the XZ plane at y = 0 and the hooks stick out toward
// -Y (into the board). Each hook is a stem through the slot and a tab behind the
// board; the tab hangs below the stem in model Z, so a part modeled this way hangs on
// the board with its model Z pointing down. A hook's position [x, z] is the center of
// its stem across X and the top of its stem in Z.

HookW       = 4.7;   // hook width across the slot (slot is 5)
StemH       = 7.5;   // stem height
StemL       = 5.2;   // stem length = board thickness (5) + clearance
TabH        = 14;    // tab height, from the stem top down
TabT        = 5.2;   // tab thickness
BaseFillet  = 1;     // fillet where the stem meets the flat plane
InnerFillet = 1;     // fillet in the corner between the stem bottom and the tab
TabEdgeR    = 1;     // rounding on the tab's back edges
PitchX      = 40;    // slot pitch across a row
PitchZ      = 20;    // row pitch; alternate rows shift PitchX / 2

PlateW = 50;  // test plate
PlateH = 40;
PlateT = 3;

$fn = 48;
Steps = 8;   // slices per fillet

// Hook positions on the SKADIS slot grid. Row r is at z0 + r*PitchZ; every other row
// is shifted PitchX/2. stagger_first shifts the first row instead of the second.
function skadis_grid(cols, rows, x0=0, z0=0, stagger_first=false) =
  [for (r=[0:rows-1]) for (c=[0:cols-1])
     [x0 + c*PitchX + (((r % 2 == 1) != stagger_first) ? PitchX/2 : 0), z0 + r*PitchZ]];

// Stadium HookW wide and h tall, bottom at z=0, in the XY plane of a 2D sketch
module _stadium2d(h, grow=0) {
  offset(delta=grow) hull() {
    translate([0, HookW/2]) circle(d=HookW);
    translate([0, h - HookW/2]) circle(d=HookW);
  }
}

// Thin slice of the stadium at depth y (y <= 0), grown by g
module _slice(h, y, g) {
  translate([0, y, 0]) rotate([90,0,0]) linear_extrude(0.001) _stadium2d(h, g);
}

// Prism of the stadium from y = y0 toward -Y for length
module _prism(h, y0, length) {
  translate([0, y0, 0]) rotate([90,0,0]) linear_extrude(length) _stadium2d(h);
}

// Point on a quarter round of radius r at angle a (0..90): [distance from the face,
// growth out from the wall]. a = 0 is where it meets the wall, a = 90 the face.
function _qr(r, a) = [r - r*sin(a), r - r*cos(a)];

// Concave fillet ring around a stadium of height h, against a face at y = y0, going
// toward -Y (dir = -1) or +Y (dir = +1)
module _fillet_ring(h, y0, r, dir) {
  for (i=[0:Steps-1]) hull()
    for (a=[90*i/Steps, 90*(i+1)/Steps]) let(q = _qr(r, a))
      _slice(h, y0 + dir*q[0], q[1]);
}

// One hook at [x, z]. Built with the stem and tab bottoms at 0 and the tab rising, then
// mirrored in Z so the stem top is at z and the tab hangs below it.
module skadis_hook(x, z) {
  translate([x, 0, z]) mirror([0,0,1]) {
    // stem
    _prism(StemH, 0, StemL);
    // tab, with its back edges rounded
    hull() {
      _prism(TabH, -StemL, TabT - TabEdgeR);
      for (i=[0:Steps]) let(q = _qr(TabEdgeR, 90*i/Steps))
        _slice(TabH, -StemL - TabT + q[0], -q[1]);
    }
    // fillet where the stem meets the flat plane
    if (BaseFillet > 0) _fillet_ring(StemH, -0.001, BaseFillet, -1);
    // fillet between the stem and the tab (the stem's bottom once mirrored), kept
    // inside the tab's outline
    if (InnerFillet > 0) intersection() {
      _fillet_ring(StemH, -StemL + 0.001, InnerFillet, 1);
      _prism(TabH, 0.01, StemL + 0.02);
    }
  }
}

module skadis_hooks(positions) {
  for (p = positions) skadis_hook(p[0], p[1]);
}

// Test plate: two hooks 40 apart along the top, one centered between them 20 lower
cube([PlateW, PlateT, PlateH]);
skadis_hooks([[5, 37], [45, 37], [25, 17]]);
