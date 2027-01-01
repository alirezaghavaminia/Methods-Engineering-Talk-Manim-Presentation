"""Back to the first question, and the close."""
from style import *
from pump_art import impeller
import numpy as np

PEOPLE = ["Production", "HSE", "Planning", "CMMS", "Condition Monitoring", "Maintenance", "Methods"]


class S28_Close(MarkedSlide):
    def construct(self):
        self.next_slide(notes="(1 min) Take out the paper from the start. Would you write the same "
                              "department now?")
        first = label("Whose failure is this?", 52)
        then = label("Look at your paper again.", 30, MUTED).shift(DOWN * 1.1)
        self.play(Write(first), run_time=2)
        self.play(FadeIn(then))
        self.mark_end()

        self.next_slide(notes="(1 min) Every group held a piece. So every group holds part of the answer.")
        pump = impeller(0.9)
        nodes, spokes = VGroup(), VGroup()
        points = []
        for i, name in enumerate(PEOPLE):
            a = PI / 2 - i * TAU / len(PEOPLE)
            p = np.array([4.6 * np.cos(a), 2.8 * np.sin(a), 0])
            points.append(p)
            nodes.add(card(name, 3.0, GOOD, 24, 0.65).move_to(p))
            spokes.add(Line(ORIGIN, p, color=MUTED, buff=1.0).set_z_index(-1))
        self.play(FadeOut(then), ReplacementTransform(first, pump))
        self.play(LaggedStart(*[AnimationGroup(Create(s), FadeIn(n, scale=0.6))
                                for s, n in zip(spokes, nodes)], lag_ratio=0.2), run_time=2.5)
        ring = Polygon(*points, color=GOOD, stroke_width=4).set_z_index(-1)
        self.play(Create(ring), Rotate(pump[1], -TAU, about_point=ORIGIN), run_time=2.5)
        self.mark_end()

        self.next_slide(notes="(1 min) Say it slowly. Then stop.")
        words = VGroup(label("Reliability is not created by one department.", 40),
                       label("It is created by the quality of our decisions\nand the strength of our collaboration.",
                             36, GOLD)).arrange(DOWN, buff=0.7)
        self.play(FadeOut(nodes, spokes, ring), pump.animate.scale(0.6).to_edge(UP, buff=0.5))
        self.play(Write(words[0]), run_time=2)
        self.play(Write(words[1]), run_time=3)
        self.mark_end()

        self.next_slide(notes="Open the floor. The appendix that follows has the templates.")
        last = VGroup(label("We don't just maintain equipment.", 38, MUTED),
                      label("We engineer the way it is maintained.", 44),
                      label("Questions and discussion", 34, FLOW)).arrange(DOWN, buff=0.6).shift(DOWN * 0.3)
        self.play(ReplacementTransform(words, last[:2]))
        self.play(FadeIn(last[2], shift=UP * 0.2), Rotate(pump[1], -TAU, about_point=pump.get_center()),
                  run_time=2)
        self.mark_end()
