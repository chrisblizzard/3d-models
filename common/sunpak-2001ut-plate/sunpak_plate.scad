// Bare Sunpak 2001UT quick-release plate.
// Reuse in another design with:  use <path/to/sunpak_plate.scad>
//   then call sunpak_plate(); and build on its top face at z = BaseH.
// Rendering this file directly builds the plate on its own.

BaseW  = 36.8;  // dovetail width at the bottom, across the slanted sides
BaseL  = 35.6;  // length between the vertical ends (slide direction, Y)
BaseH  = 8;     // dovetail height (channel depth)
TopAng = 121;   // inside top angle of the dovetail trapezoid

// Width of the plate's top face, across the slanted sides
function sunpak_top_width() = BaseW - 2*BaseH*tan(TopAng - 90);

// Plate with its bottom on z=0, centered on the origin, sliding along Y
module sunpak_plate() {
  tw = sunpak_top_width();
  rotate([90,0,0]) linear_extrude(BaseL, center=true)
    polygon([[-BaseW/2,0],[BaseW/2,0],[tw/2,BaseH],[-tw/2,BaseH]]);
}

sunpak_plate();
