"""The title card that opens each of the four parts."""
from style import *


class SectionSlide(MarkedSlide):
    PART = 0            # 0..3, see SECTIONS in style.py
    QUESTION = ""
    INSIDE = []
    NOTES = ""

    def construct(self):
        name, colour = SECTIONS[self.PART][:2]
        stops = VGroup(*[card(n, 2.7, c, 26) for n, c, *_ in SECTIONS]).arrange(RIGHT, buff=0.6)
        stops.to_edge(UP, buff=0.7)
        arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.08, color=MUTED)
                          for a, b in zip(stops, stops[1:])])
        part = label(f"Part {self.PART + 1} of 4", 28, MUTED).move_to(UP * 1.15)
        big = label(name, 76, colour).move_to(UP * 0.2)
        rule = Line(LEFT, RIGHT, color=colour, stroke_width=4).set_width(big.width + 0.5)
        rule.next_to(big, DOWN, buff=0.22)
        question = label(self.QUESTION, 34).move_to(DOWN * 1.4)
        inside = label("   |   ".join(self.INSIDE), 22, MUTED).move_to(DOWN * 2.6)
        if inside.width > 13:
            inside.scale_to_fit_width(13)

        self.next_slide(notes=self.NOTES)
        self.play(FadeIn(stops, arrows), run_time=0.8)
        others = [s for i, s in enumerate(stops) if i != self.PART]
        self.play(*[s.animate.set_opacity(0.25) for s in others], arrows.animate.set_opacity(0.25),
                  pulse(stops[self.PART], 1.15))
        self.play(FadeIn(part), TransformFromCopy(stops[self.PART][1], big), run_time=1.2)
        self.play(Create(rule), FadeIn(question, shift=UP * 0.2))
        self.play(FadeIn(inside))
        self.mark_end()
