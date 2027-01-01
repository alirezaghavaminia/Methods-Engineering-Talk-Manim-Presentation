"""One symptom, many failure modes: why the record must be specific."""
from style import *
import numpy as np

# failure mode, what would show it, what we would do
MODES = [
    ("Water in oil damages bearing", "oil sample, vibration", "keep water out, monitor", FLOW),
    ("Seal faces worn", "leak at the seal", "watch, plan replacement", GOLD),
    ("Impeller eroded", "flow and pressure trend", "performance check", GOOD),
    ("Coupling failed", "vibration, visual check", "alignment, inspection", "#C792EA"),
    ("Motor winding insulation failed", "insulation test", "electrical testing", "#F4A340"),
]


class S16_FailureModes(MarkedSlide):
    def construct(self):
        self.next_slide(notes="(1 min) Five words that RCM keeps apart. Read them along the pump: the "
                              "function, how it is lost, what causes the loss, what we would see, and why "
                              "it matters. A failure mode is the cause we can write a task against.")
        title = self.first_title = headline("The chain RCM follows")
        chain = VGroup()
        for (name, example, colour) in [("Function", "deliver amine", GOOD), ("Functional\nfailure", "no flow", "#F4A340"),
                                        ("Failure\nmode", "bearing seizes", FLOW), ("Effect", "unit cuts rate", MUTED),
                                        ("Consequence", "lost production", BAD)]:
            frame = RoundedRectangle(width=2.35, height=1.5, corner_radius=0.12, stroke_color=colour,
                                     fill_color=CARD, fill_opacity=1)
            chain.add(VGroup(frame, label(name, 26).move_to(frame),
                             label(example, 20, colour).next_to(frame, DOWN, buff=0.2)))
        chain.arrange(RIGHT, buff=0.42)
        arrows = VGroup(*[Arrow(a[0].get_right(), b[0].get_left(), buff=0.04, color=MUTED,
                                max_tip_length_to_length_ratio=0.45) for a, b in zip(chain, chain[1:])])
        self.play(*draw_title(title))
        self.play(FadeIn(chain[0]))
        for i in range(1, 5):
            self.play(GrowArrow(arrows[i - 1]), FadeIn(chain[i], shift=RIGHT * 0.3), run_time=0.8)
        self.mark_end()

        self.next_slide(notes="(1 min) Now stand in the control room. All we see is one symptom: the pump is out of service.")
        symptom = card("P-101 is out of service", 3.6, BAD, 30, 1.0).move_to([-4.8, -0.3, 0])
        title = headline("One symptom")
        keep = chain[1]
        rest = [c for c in chain if c is not keep]
        self.play(*[FadeOut(c) for c in rest], FadeOut(arrows), FadeOut(self.first_title[0], self.first_title[1]))
        self.play(ReplacementTransform(keep, symptom), *draw_title(title))
        self.mark_end()

        self.next_slide(notes="(1.5 min) Behind one symptom sit different failure modes. These are five "
                              "of many. Ask the room to add one.")
        second = headline("Many failure modes")
        nodes = VGroup(*[card(m[0], 4.7, m[3], 24, 0.75).move_to([0.6, 1.6 - i * 1.02, 0])
                         for i, m in enumerate(MODES)])
        links = VGroup(*[CubicBezier(symptom.get_right(), symptom.get_right() + RIGHT * 0.9,
                                     n.get_left() + LEFT * 0.9, n.get_left()).set_stroke(m[3], 3)
                         for n, m in zip(nodes, MODES)])
        self.play(ReplacementTransform(title, second))
        for link, node in zip(links, nodes):
            self.play(Create(link), TransformFromCopy(symptom, node), run_time=0.8)
        self.mark_end()

        self.next_slide(notes="(1.5 min) Different modes show themselves in different ways and need "
                              "different tasks. So one strategy for 'the pump' cannot work. The pairs "
                              "shown are typical examples, not a finished analysis.")
        third = headline("Each mode needs its own answer")
        self.play(ReplacementTransform(second, third), FadeOut(symptom, links),
                  nodes.animate.shift(LEFT * 4.8))
        shows = VGroup(*[label(m[1], 22, MUTED).move_to([0.0, n.get_y(), 0], aligned_edge=LEFT)
                         for n, m in zip(nodes, MODES)])
        tasks = VGroup(*[label(m[2], 22, m[3]).move_to([3.7, n.get_y(), 0], aligned_edge=LEFT)
                         for n, m in zip(nodes, MODES)])
        heads = VGroup(label("how it shows", 22, MUTED).move_to([0.0, 2.3, 0], aligned_edge=LEFT),
                       label("typical task", 22, INK).move_to([3.7, 2.3, 0], aligned_edge=LEFT))
        self.play(FadeIn(heads))
        for s, t in zip(shows, tasks):
            self.play(FadeIn(s, shift=RIGHT * 0.2), FadeIn(t, shift=RIGHT * 0.2), run_time=0.6)
        self.mark_end()

        self.next_slide(notes="(1 min) This is the request to everyone who closes a work order. A code "
                              "such as 'mechanical' cannot be analysed. Part, damage and cause can.")
        fourth = headline("What we write in the CMMS matters")
        self.play(*[FadeOut(m) for m in (nodes, shows, tasks, heads)], ReplacementTransform(third, fourth))
        poor = VGroup(*[card(t, 3.4, BAD, 30) for t in ["Mechanical", "Electrical", "Pump repaired"]]
                      ).arrange(DOWN, buff=0.4).move_to([-4.0, -0.3, 0])
        rich = VGroup()
        for i, (k, v) in enumerate([("Part", "drive-end bearing"), ("Damage", "surface pitting, seized"),
                                    ("Cause", "water in the oil"), ("Action", "bearing and isolator replaced")]):
            frame = RoundedRectangle(width=7.0, height=0.8, corner_radius=0.12, stroke_color=GOOD,
                                     fill_color=CARD, fill_opacity=1).move_to([2.3, 1.2 - i * 1.0, 0])
            rich.add(VGroup(frame, label(k, 26, GOLD).move_to(frame.get_left() + RIGHT * 0.3, aligned_edge=LEFT),
                            label(v, 26).move_to(frame.get_left() + RIGHT * 2.2, aligned_edge=LEFT)))
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.3) for c in poor], lag_ratio=0.3))
        arrow = Arrow(poor.get_right(), [-1.25, -0.3, 0], color=GOOD, buff=0.1)
        self.play(GrowArrow(arrow))
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rich], lag_ratio=0.3), run_time=2.5)
        self.mark_end()
