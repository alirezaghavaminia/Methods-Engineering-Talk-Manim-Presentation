"""Shared settings for every slide."""
from manim import *
from manim_slides import Slide

BG = "#0E1116"
INK = "#ECECEC"
MUTED = "#8E96A3"
FLOW = "#58C4DD"
GOOD = "#83C167"
BAD = "#FC6255"
GOLD = "#F4D345"
FONT = "Segoe UI"

config.background_color = BG


_TEX = {"\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "$": r"\$", "&": r"\&",
        "%": r"\%", "#": r"\#", "_": r"\_", "^": r"\^{}", "~": r"\~{}",
        "<": r"\textless{}", ">": r"\textgreater{}"}


def _tex(line):
    out = "".join(_TEX.get(ch, ch) for ch in line)
    parts = out.split('"')                      # straight quotes -> TeX quotes
    return "".join(p + ("" if i == len(parts) - 1 else "``" if i % 2 == 0 else "''")
                   for i, p in enumerate(parts))


def label(text, size=28, color=INK, italic=False, sans=False, align=ORIGIN):
    """Text in LaTeX fonts (the 3Blue1Brown look). Use \n for a new line."""
    lines = []
    for line in text.split("\n"):
        body = _tex(line)
        if sans:
            body = r"\textsf{" + body + "}"
        if italic:
            body = r"\textit{" + body + "}"
        lines.append(Tex(body, font_size=size * 1.15, color=color))
    return VGroup(*lines).arrange(DOWN, buff=size * 0.004, aligned_edge=align)


def headline(text, size=40, color=INK):
    """A title with an underline. Show it with: self.play(*draw_title(h))"""
    words = label(text, size, color)
    rule = Line(LEFT, RIGHT, color=FLOW, stroke_width=3).set_width(words.width + 0.3)
    rule.next_to(words, DOWN, buff=0.14)
    return VGroup(words, rule).to_edge(UP, buff=0.3)


def draw_title(title):
    return Write(title[0], run_time=1.5), Create(title[1], run_time=1.5)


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
