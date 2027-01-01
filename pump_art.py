"""Small drawings shared by several slides."""
from style import *
import numpy as np


def impeller(radius=1.0, colour=FLOW, blades=6):
    ring = Circle(radius=radius, color=MUTED, stroke_width=4)
    hub = Circle(radius=radius * 0.18, color=colour, fill_color=colour, fill_opacity=1)
    vanes = VGroup()
    for i in range(blades):
        pts = []
        for t in np.linspace(0, 1, 20):
            r = radius * (0.18 + 0.72 * t)
            a = i * TAU / blades + 1.3 * t
            pts.append([r * np.cos(a), r * np.sin(a), 0])
        vanes.add(VMobject().set_points_smoothly(pts).set_stroke(colour, 5))
    return VGroup(ring, vanes, hub)
