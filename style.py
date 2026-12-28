"""Shared settings for every slide."""
from manim import *
from manim_slides import Slide

BG = "#0E1116"
INK = "#ECECEC"
MUTED = "#6B7280"
FLOW = "#58C4DD"
GOOD = "#83C167"
BAD = "#FC6255"
GOLD = "#F4D345"
FONT = "Segoe UI"

config.background_color = BG


def label(text, size=28, color=INK, **kwargs):
    return Text(text, font=FONT, font_size=size, color=color, **kwargs)


class MarkedSlide(Slide):
    """Shows a tiny circle bottom-right when an animation has finished."""

    def setup(self):
        super().setup()
        self.end_dot = Dot(radius=0.06, color=GOLD).to_corner(DR, buff=0.2)

    def next_slide(self, *args, **kwargs):
        super().next_slide(*args, **kwargs)
        self.remove(self.end_dot)

    def mark_end(self):
        self.add(self.end_dot)
        self.wait(0.1)
