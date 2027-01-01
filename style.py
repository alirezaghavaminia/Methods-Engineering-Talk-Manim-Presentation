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


def label(text, size=28, color=INK, italic=False, sans=False, align=ORIGIN, strut=False):
    """Text in LaTeX fonts (the 3Blue1Brown look). Use \n for a new line."""
    lines = []
    for line in text.split("\n"):
        body = _tex(line)
        if sans:
            body = r"\textsf{" + body + "}"
        if italic:
            body = r"\textit{" + body + "}"
        if strut:
            # An invisible bar, as tall and deep as any letter, so that table cells
            # with and without descenders sit on the same baseline.
            tex = Tex(r"\textbar{} " + body, font_size=size * 1.15, color=color)
            tex[0][0].set_opacity(0)
        else:
            tex = Tex(body, font_size=size * 1.15, color=color)
        lines.append(tex)
    return VGroup(*lines).arrange(DOWN, buff=size * 0.004, aligned_edge=align)


def headline(text, size=40, color=INK):
    """A title with an underline. Show it with: self.play(*draw_title(h))"""
    words = label(text, size, color)
    rule = Line(LEFT, RIGHT, color=FLOW, stroke_width=3).set_width(words.width + 0.3)
    rule.next_to(words, DOWN, buff=0.14)
    return VGroup(words, rule).to_edge(UP, buff=0.3)


def draw_title(title):
    return Write(title[0], run_time=1.5), Create(title[1], run_time=1.5)


# The four parts of the talk: name, colour, first slide, last slide
SECTIONS = [("The failure", BAD, 2, 6), ("Its causes", GOLD, 7, 11),
            ("Protection", FLOW, 12, 20), ("Our part", GOOD, 21, 28)]

# Fade the screen out before the next slide starts. Set to False to switch it off.
FADE_BETWEEN_SLIDES = True


def pulse(mob, factor=1.07):
    """Draw the eye to a card without changing its colours."""
    return mob.animate(rate_func=there_and_back).scale(factor)


class MarkedSlide(Slide):
    """Shows a tiny circle bottom-right when an animation has finished."""

    TIMES = []          # minutes for each click, added to notes that have none
    FADE = True         # False on the very last slide

    def setup(self):
        super().setup()
        self.slide_no = int(type(self).__name__[1:3])   # class names start S01_, S02_ ...
        self.step = 0
        self.end_dot = self._tag()

    def next_slide(self, *args, **kwargs):
        notes = kwargs.get("notes")
        if notes and not notes.startswith("(") and self.step < len(self.TIMES):
            kwargs["notes"] = f"({self.TIMES[self.step]:g} min) {notes}"
        super().next_slide(*args, **kwargs)
        self.remove(self.end_dot)
        self.step += 1

    def _tag(self):
        """Gold dot plus the reference number, slide.click (for example 7.3)."""
        dot = Dot(radius=0.06, color=GOLD).to_corner(DR, buff=0.2)
        number = label(f"{self.slide_no}.{self.step}", 16, MUTED).next_to(dot, LEFT, buff=0.1)
        tag = VGroup(dot, number)
        if any(first <= self.slide_no <= last for *_, first, last in SECTIONS):
            # four small bars show which part of the talk we are in
            bars = VGroup(*[Line(ORIGIN, RIGHT * 0.2, stroke_width=4,
                                 color=colour if first <= self.slide_no <= last else "#3A4250")
                            for _, colour, first, last in SECTIONS]).arrange(RIGHT, buff=0.06)
            tag.add(bars.next_to(number, LEFT, buff=0.18))
        return tag.set_z_index(20)

    def mark_end(self):
        self.remove(self.end_dot)
        self.end_dot = self._tag()
        self.add(self.end_dot)
        self.wait(0.1)

    def tear_down(self):
        """One short fade, played automatically, so the next slide starts from a clean screen."""
        if FADE_BETWEEN_SLIDES and self.FADE and self.mobjects:
            self.next_slide(auto_next=True)
            self.remove(self.end_dot)
            if self.mobjects:
                self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        super().tear_down()

    # ---- shared transitions -------------------------------------------------
    def new_page(self, text, old_title=None, color=INK):
        """Clear the screen; the old title morphs into the new one."""
        title = headline(text, color=color)
        if old_title is not None:
            self.add(old_title)  # regroup the drawn title parts
        keep = [self.end_dot, old_title]
        rest = [m for m in self.mobjects if m not in keep]
        leaving = [FadeOut(m, shift=LEFT * 0.6) for m in rest]
        if old_title is None:
            if leaving:
                self.play(*leaving, run_time=0.8)
            self.play(*draw_title(title))
        else:
            self.play(*leaving, ReplacementTransform(old_title, title), run_time=1.2)
        return title


CARD = "#181D26"


def card(text, width, colour=FLOW, size=26, height=0.8, ink=INK):
    """A rounded box with centred text, the standard building block."""
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=colour,
                             stroke_width=3, fill_color=CARD, fill_opacity=1)
    words = label(text, size, ink)
    if words.width > width - 0.2:
        words.scale_to_fit_width(width - 0.2)
    return VGroup(frame, words.move_to(frame))
