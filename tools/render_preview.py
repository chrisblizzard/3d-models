"""Render an STL to a preview PNG: two angled views and an end view, shaded.

Usage: python3 tools/render_preview.py <model.stl> [<preview.png>]
The PNG defaults to preview.png next to the STL. Needs trimesh and matplotlib.
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import trimesh  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402

VIEWS = [((25, -60), "front-left"), ((20, 40), "back-right"), ((0, -90), "end, looking along Y")]
LIGHT = np.array([0.4, -0.5, 0.8])


def render(stl, png):
    mesh = trimesh.load(stl)
    lo, hi = mesh.bounds
    center = (lo + hi) / 2
    half = (hi - lo).max() / 2 * 1.05
    shade = np.clip(mesh.face_normals @ (LIGHT / np.linalg.norm(LIGHT)), 0.15, 1)
    colors = plt.cm.Blues(0.3 + 0.6 * shade)
    fig = plt.figure(figsize=(12, 4.5))
    for i, ((elev, azim), title) in enumerate(VIEWS):
        ax = fig.add_subplot(1, len(VIEWS), i + 1, projection="3d")
        ax.add_collection3d(Poly3DCollection(mesh.triangles, facecolors=colors, edgecolor="none"))
        for set_lim, c in zip((ax.set_xlim, ax.set_ylim, ax.set_zlim), center):
            set_lim(c - half, c + half)
        ax.set_box_aspect((1, 1, 1))
        ax.view_init(elev, azim)
        ax.set_title(title)
        ax.set_xlabel("X (mm)")
        ax.set_ylabel("Y (mm)")
    fig.suptitle(f"{os.path.basename(stl)}  —  "
                 f"{(hi - lo)[0]:.1f} × {(hi - lo)[1]:.1f} × {(hi - lo)[2]:.1f} mm")
    fig.savefig(png, dpi=90, bbox_inches="tight")


if __name__ == "__main__":
    stl = sys.argv[1]
    render(stl, sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(stl), "preview.png"))
