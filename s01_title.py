"""Title slide."""
from style import *
from pump_art import impeller
import numpy as np

TITLE = "From one failure to reliability"
SUBTITLE = "How we find causes, choose tasks and work together"
PRESENTER = "Methods Engineering"        # put your name here

PEOPLE = ["Production", "HSE", "Planning", "CMMS", "Condition Monitoring", "Maintenance", "Methods"]


class S01_Title(MarkedSlide):
    def construct(self):
        self.next_slide(notes="(0.5 min) Welcome. Today is about one pump, and about how all of us "
                              "decide whether it fails.")
        pump = impeller(1.0).shift(UP * 1.9)
        title = label(TITLE, 52).shift(DOWN * 0.3)
        rule = Line(LEFT, RIGHT, color=FLOW).set_width(title.width + 0.4).next_to(title, DOWN, buff=0.2)
        sub = label(SUBTITLE, 30, MUTED).next_to(rule, DOWN, buff=0.35)
        who = label(PRESENTER, 26, GOLD).to_edge(DOWN, buff=0.7)
        self.play(Create(pump[0]), Create(pump[1]), FadeIn(pump[2]), run_time=1.5)
        self.play(Rotate(pump[1], -TAU, about_point=pump.get_center()), Write(title), run_time=2.5,
                  rate_func=smooth)
        self.play(Create(rule), FadeIn(sub, shift=UP * 0.2), FadeIn(who))
        self.mark_end()

        self.next_slide(notes="(0.5 min) One machine, seven groups. None of us can keep it reliable "
                              "alone. Keep that picture; we return to it at the end.")
        self.play(FadeOut(title, rule, sub, who), pump.animate.move_to(ORIGIN).scale(0.9))
        nodes, spokes = VGroup(), VGroup()
        for i, name in enumerate(PEOPLE):
            a = PI / 2 - i * TAU / len(PEOPLE)
            pos = np.array([4.6 * np.cos(a), 2.8 * np.sin(a), 0])
            node = card(name, 3.0, GOLD if name == "Methods" else FLOW, 24, 0.65).move_to(pos)
            nodes.add(node)
            spokes.add(Line(pump.get_center(), pos, color=MUTED, buff=1.0).set_z_index(-1))
        self.play(LaggedStart(*[AnimationGroup(Create(s), FadeIn(n, scale=0.6))
                                for s, n in zip(spokes, nodes)], lag_ratio=0.25), run_time=3)
        self.play(Rotate(pump[1], -TAU, about_point=pump.get_center()), run_time=2, rate_func=smooth)
        self.mark_end()

        self.next_slide(notes="(0.5 min) The path of the talk: a failure, its causes, how to protect "
                              "against the next one, and what each of us does.")
        stops = VGroup(*[card(t, 2.7, c, 26) for t, c in
                         [("The failure", BAD), ("Its causes", GOLD),
                          ("Protection", FLOW), ("Our part", GOOD)]]).arrange(RIGHT, buff=0.6)
        arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.08, color=MUTED)
                          for a, b in zip(stops, stops[1:])])
        self.play(FadeOut(spokes, nodes), ReplacementTransform(pump, stops[0]))
        for i in range(1, 4):
            self.play(GrowArrow(arrows[i - 1]), TransformFromCopy(stops[i - 1], stops[i]), run_time=0.8)
        self.mark_end()
