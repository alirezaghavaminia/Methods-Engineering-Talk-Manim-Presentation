"""When do we run an RCA, and how does one go wrong?"""
from style import *
import numpy as np

YES = ["A failure that keeps coming back", "A safety or environmental event",
       "A high-cost failure", "A hidden failure found when needed"]
NO = ["A one-off with an obvious cause", "A cheap part run to failure on purpose"]
TRAPS = [("Jumping to a solution", "A fix is agreed before the chart is finished."),
         ("Stopping at human error", "A person is named, the conditions stay."),
         ("Weak evidence", "Everyone believes it, nobody can show it."),
         ("No owner", "A fine chart, then nothing changes.")]


class S11_WhenRCA(MarkedSlide):
    def construct(self):
        self.next_slide(notes="(1 min) We cannot run a full RCA for every work order. Agree the "
                              "triggers in advance, so the decision does not depend on who shouts "
                              "loudest. These are proposals: set our own cost and downtime limits.")
        title = headline("When do we run an RCA?")
        funnel = Polygon([-1.6, 1.4, 0], [1.6, 1.4, 0], [0.45, -0.4, 0], [0.45, -1.4, 0],
                         [-0.45, -1.4, 0], [-0.45, -0.4, 0], color=FLOW, fill_color=CARD, fill_opacity=1)
        rng = np.random.default_rng(1)
        dots = VGroup(*[Dot([rng.uniform(-2.8, 2.8), rng.uniform(1.8, 2.4), 0], radius=0.07,
                            color=GOLD if i % 6 == 0 else MUTED) for i in range(42)])
        many = label("many work orders", 26, MUTED).move_to([-4.6, 2.0, 0])
        few = label("a few full RCAs", 28, GOLD).move_to([3.1, -2.4, 0])
        self.play(*draw_title(title))
        self.play(FadeIn(dots, shift=DOWN * 0.4), FadeIn(many))
        self.play(Create(funnel))
        out = [d for i, d in enumerate(dots) if i % 6 == 0]
        stay = [d for i, d in enumerate(dots) if i % 6 != 0]
        self.play(*[d.animate.move_to([(j - 3) * 0.28, -2.4, 0]) for j, d in enumerate(out)],
                  *[d.animate.move_to([rng.uniform(-1, 1), rng.uniform(0.5, 1.2), 0]) for d in stay],
                  run_time=2.5)
        self.play(FadeIn(few))
        self.mark_end()

        self.next_slide(notes="(1 min) The first trigger is the one that would have caught us: a pump "
                              "that keeps coming back.")
        title = self.new_page("Triggers", title)
        yes = VGroup(*[card(t, 6.3, GOLD, 26) for t in YES]).arrange(DOWN, buff=0.25).move_to([-3.3, -0.1, 0])
        no = VGroup(*[card(t, 6.3, MUTED, 24, ink=MUTED) for t in NO]).arrange(DOWN, buff=0.25)
        no.move_to([3.3, 0, 0]).align_to(yes, UP)
        yes_head = label("Run one", 30, GOLD).next_to(yes, UP, buff=0.25)
        no_head = label("A short record is enough", 30, MUTED).next_to(no, UP, buff=0.25)
        self.play(FadeIn(yes_head))
        for c in yes:
            self.play(FadeIn(c, shift=RIGHT * 0.4), run_time=0.7)
        self.play(FadeIn(no_head), *[FadeIn(c, shift=LEFT * 0.4) for c in no])
        self.mark_end()

        self.next_slide(notes="(1.5 min) Four ways to waste an RCA. Ask which one the room has seen.")
        title = self.new_page("Four ways to waste an RCA", title)
        traps = VGroup()
        for i, (head, text) in enumerate(TRAPS):
            frame = RoundedRectangle(width=6.3, height=2.0, corner_radius=0.12, stroke_color=BAD,
                                     fill_color=CARD, fill_opacity=1)
            frame.move_to([-3.35 if i % 2 == 0 else 3.35, 0.7 if i < 2 else -1.7, 0])
            traps.add(VGroup(frame, label(head, 30, BAD).move_to(frame).shift(UP * 0.4),
                             label(text, 22).move_to(frame).shift(DOWN * 0.35)))
        for trap in traps:
            self.play(GrowFromCenter(trap), run_time=0.8)
        self.mark_end()
