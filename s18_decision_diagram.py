"""The five kinds of task and the RCM2 decision diagram."""
from style import *
import numpy as np

XS = [-4.95, -1.65, 1.65, 4.95]
COLOURS = ["#3D7DD8", BAD, GOOD, GOLD]
HEADS = ["Hidden", "Safety or environment", "Operational", "Non-operational"]
ASKS = ["H: will anyone notice\nit in normal duty?", "S, E: can it injure, or\nbreak a legal limit?",
        "O: does it affect output\nor operating cost?", "N: only the cost\nof repair"]
TASKS = ["1. Monitor condition?", "2. Restore on schedule?", "3. Replace on schedule?"]
TYPES = [("On-condition", "Check for warning signs", "vibration on P-101A", FLOW),
         ("Scheduled restoration", "Overhaul at a set age", "re-lap worn seal faces", GOLD),
         ("Scheduled discard", "Replace at a set age", "change a filter element", "#F4A340"),
         ("Failure-finding", "Test that it still works", "start P-101B", "#3D7DD8"),
         ("No scheduled task", "Run to failure, or redesign", "panel indicator lamp", MUTED)]


class S18_Decision(MarkedSlide):
    def construct(self):
        self.next_slide(notes="(1.5 min) Only a few kinds of answer exist. Give the example for each. "
                              "Run to failure is a decision, not neglect.")
        title = headline("Only five kinds of answer")
        rows = VGroup()
        for i, (name, what, example, colour) in enumerate(TYPES):
            y = 1.7 - i * 1.05
            rows.add(VGroup(card(name, 4.0, colour, 28).move_to([-4.6, y, 0]),
                            label(what, 26).move_to([-2.2, y, 0], aligned_edge=LEFT),
                            label("e.g. " + example, 24, MUTED).move_to([2.7, y, 0], aligned_edge=LEFT)))
        self.play(*draw_title(title))
        for row in rows:
            self.play(FadeIn(row[0], shift=RIGHT * 0.3), FadeIn(row[1:]), run_time=0.8)
        self.mark_end()

        self.next_slide(notes="(1.5 min) This is our RCM2 decision diagram in English. First we sort by "
                              "consequence, left to right: hidden, safety or environment, operational, "
                              "non-operational.")
        title = self.new_page("First: which consequence?", title)

        def node(text, col, y, height=0.6, size=21, colour=None):
            return card(text, 3.0, colour or COLOURS[col], size, height).move_to([XS[col], y, 0])

        heads = VGroup(*[node(a, i, 1.85, 1.0, 20) for i, a in enumerate(ASKS)])
        names = VGroup(*[label(h, 22, COLOURS[i]).move_to([XS[i], 2.55, 0]) for i, h in enumerate(HEADS)])
        across = VGroup(*[Arrow(heads[i].get_right(), heads[i + 1].get_left(), buff=0.02, color=MUTED,
                                max_tip_length_to_length_ratio=0.6) for i in range(3)])
        for i in range(4):
            self.play(FadeIn(names[i], heads[i]), *([GrowArrow(across[i - 1])] if i else []), run_time=0.8)
        self.mark_end()

        self.next_slide(notes="(1 min) In every column we try the tasks in the same order. Each must be "
                              "technically possible AND worth doing. Take the first that passes.")
        second = headline("Then: is there a task worth doing?")
        self.play(ReplacementTransform(title, second))
        ys = [0.75, 0.0, -0.75]
        tasks = [[node(t, c, y) for t, y in zip(TASKS, ys)] for c in range(4)]
        drops = VGroup(*[Line(heads[c].get_bottom(), tasks[c][0].get_top(), color=COLOURS[c]) for c in range(4)])
        self.play(Create(drops))
        for r in range(3):
            self.play(*[FadeIn(tasks[c][r], shift=DOWN * 0.2) for c in range(4)], run_time=0.8)
        self.mark_end()

        self.next_slide(notes="(1 min) If none passes, each column has a default. For hidden failures: "
                              "a test. For safety: a combination of tasks, or redesign, which is then "
                              "compulsory. For the money columns: no scheduled maintenance is allowed.")
        third = headline("If not: the default action")
        self.play(ReplacementTransform(second, third))
        defaults = [node("4. Test it (failure-finding)", 0, -1.65),
                    node("4. A combination of tasks?", 1, -1.65),
                    node("No scheduled task", 2, -1.65), node("No scheduled task", 3, -1.65)]
        last = [node("If not possible: redesign\nwhere safety is at risk", 0, -2.6, 0.8, 19),
                node("If not: redesign\n(compulsory)", 1, -2.6, 0.8, 19),
                node("Redesign may pay", 2, -2.6, 0.8, 19), node("Redesign may pay", 3, -2.6, 0.8, 19)]
        self.play(*[FadeIn(d, shift=DOWN * 0.2) for d in defaults])
        self.play(*[FadeIn(d, shift=DOWN * 0.2) for d in last])
        self.mark_end()

        dot = Dot(radius=0.16, color=WHITE).set_z_index(8)

        def travel(points, run=0.7):
            for p in points:
                self.play(dot.animate.move_to(p), run_time=run)

        def ring(mob, colour=WHITE):
            r = SurroundingRectangle(mob, color=colour, buff=0.05, stroke_width=6).set_z_index(7)
            self.play(Create(r), run_time=0.6)
            return r

        self.next_slide(notes="(1.5 min) Follow P-101A, bearing damage. It is noticed: the pump stops. "
                              "No injury or legal breach assumed: confirm with HSE. It affects output "
                              "when there is no standby. Can we monitor it? Yes. Stop there.")
        fourth = headline("Follow P-101A: bearing damage")
        self.play(ReplacementTransform(third, fourth))
        dot.move_to(heads[0].get_left())
        self.add(dot)
        travel([heads[0].get_center(), heads[1].get_center(), heads[2].get_center(), tasks[2][0].get_center()])
        a_ring = ring(tasks[2][0])
        self.play(FadeOut(dot))
        self.mark_end()

        self.next_slide(notes="(1.5 min) Now P-101B, starter failure. Nobody notices while it is idle, so "
                              "it is hidden. No warning to monitor, and scheduled replacement does not help "
                              "a random electrical fault. So we test.")
        fifth = headline("Follow P-101B: starter failure")
        self.play(ReplacementTransform(fourth, fifth))
        dot.move_to(heads[0].get_left())
        self.play(FadeIn(dot))
        travel([heads[0].get_center()])
        crosses = VGroup()
        for r in range(3):
            travel([tasks[0][r].get_center()], 0.5)
            cross = Cross(tasks[0][r], stroke_color=BAD, stroke_width=4, scale_factor=0.8)
            self.play(Create(cross), run_time=0.4)
            crosses.add(cross)
        travel([defaults[0].get_center()])
        b_ring = ring(defaults[0])
        self.play(FadeOut(dot))
        self.mark_end()

        self.next_slide(notes="(0.5 min) Two pumps, identical, side by side, and two different answers. "
                              "The second protects the first.")
        closing = headline("Same pumps, different answers", color=GOLD)
        note = label("P-101B's test keeps the loss of P-101A a smaller problem", 24, WHITE).set_z_index(9)
        note.move_to([0, -3.35, 0])
        self.play(ReplacementTransform(fifth, closing), FadeOut(crosses))
        self.play(FadeIn(note, shift=UP * 0.2), Indicate(a_ring), Indicate(b_ring))
        self.mark_end()
