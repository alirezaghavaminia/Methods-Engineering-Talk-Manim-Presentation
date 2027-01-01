"""Hidden failures and how often to test the standby."""
from style import *
import numpy as np


class S19_Standby(MarkedSlide):
    def construct(self):
        o = np.array([-5.4, -2.4, 0])
        W, H = 11.0, 4.3
        P = lambda t, p: o + np.array([t / 24 * W, p / 0.3 * H, 0])  # t in weeks
        risk = lambda t: 1 - np.exp(-t / 52)                        # schematic: MTBF one year

        def saw(interval, colour):
            teeth, start = VGroup(), 0
            while start < 24:
                end = min(start + interval, 24)
                pts = [P(t, risk(t - start)) for t in np.linspace(start, end, 30)]
                teeth.add(VMobject().set_points_as_corners(pts).set_stroke(colour, 5))
                if end < 24:
                    teeth.add(DashedLine(P(end, risk(end - start)), P(end, 0), color=colour, stroke_width=2))
                start = end
            return teeth

        self.next_slide(notes="(1 min) P-101B stands idle. Its starter can fail at any time and nothing "
                              "tells us. The longer since we last proved it, the less we can trust it.")
        title = headline("Is the standby really there?")
        ax = VMobject().set_points_as_corners([o + UP * H, o, o + RIGHT * W]).set_stroke(MUTED, 2)
        ylab = label("chance B is already failed", 22, MUTED).rotate(PI / 2).next_to(ax, LEFT, buff=0.15)
        xlab = label("weeks", 22, MUTED).next_to(ax, DOWN, buff=0.45)
        weeks = VGroup(*[label(str(w), 18, MUTED).move_to(P(w, 0) + DOWN * 0.25) for w in range(0, 25, 4)])
        never = VMobject().set_points_smoothly([P(t, risk(t)) for t in np.linspace(0, 19, 30)]).set_stroke(BAD, 5)
        never_text = label("never tested", 26, BAD).next_to(never.get_end(), RIGHT, buff=0.15)
        self.play(*draw_title(title))
        self.play(Create(ax), FadeIn(ylab, xlab, weeks))
        self.play(Create(never), run_time=3)
        self.play(FadeIn(never_text))
        self.mark_end()

        self.next_slide(notes="(1 min) A test tells us the truth and, if we repair what we find, the "
                              "chance drops back. This is the saw-tooth of a tested standby.")
        monthly = saw(4, FLOW)
        text = label("tested every 4 weeks", 26, FLOW).move_to(P(18, 0.16))
        self.play(never.animate.set_stroke(opacity=0.35), never_text.animate.set_opacity(0.35))
        self.play(Create(monthly), run_time=4, rate_func=linear)
        self.play(FadeIn(text))
        self.mark_end()

        self.next_slide(notes="(1 min) Stretch the interval, or keep postponing, and the teeth grow "
                              "taller. A postponed test is not a small thing.")
        longer = saw(12, GOLD)
        longer_text = label("every 12 weeks", 26, GOLD).move_to(P(20, 0.24))
        self.play(ReplacementTransform(monthly, longer), ReplacementTransform(text, longer_text), run_time=2.5)
        self.mark_end()

        self.next_slide(notes="(1.5 min) For a single standby with random failures and an interval much "
                              "shorter than its mean time between failures, the average chance of finding "
                              "it failed is half the interval divided by that mean time.")
        self.play(*[FadeOut(m) for m in (ax, ylab, xlab, weeks, never, never_text, longer, longer_text)])
        second = headline("How often should we test?")
        self.play(ReplacementTransform(title, second))
        tri = Polygon([-4.5, -1.5, 0], [0.5, -1.5, 0], [0.5, 1.0, 0], color=FLOW, fill_opacity=0.25)
        base = label("test interval T", 26).next_to(tri, DOWN, buff=0.2)
        peak = label("peak: about T / MTBF", 26, GOLD).next_to(tri, RIGHT, buff=0.3).align_to(tri, UP)
        mid = DashedLine([-4.5, -0.25, 0], [0.5, -0.25, 0], color=GOOD)
        avg = label("average: half the peak", 26, GOOD).next_to(mid, RIGHT, buff=0.3)
        self.play(FadeIn(tri), FadeIn(base))
        self.play(FadeIn(peak))
        self.play(Create(mid), FadeIn(avg))
        self.mark_end()

        self.next_slide(notes="(1.5 min) Turn it round. Choose how much unavailability we accept, and "
                              "the interval follows. MTBF here is that of the standby, the protective "
                              "device, not of the duty pump.")
        first = label("unavailability  =  T / (2 x MTBF of the standby)", 34).shift(UP * 1.2)
        turned = label("T  =  2 x accepted unavailability x MTBF of the standby", 34, GOLD).shift(DOWN * 0.1)
        self.play(FadeOut(peak, avg, base, mid), ReplacementTransform(tri, first))
        self.play(TransformFromCopy(first, turned), run_time=1.5)
        self.mark_end()

        self.next_slide(notes="(1.5 min) A worked example with invented figures. Ask Production and HSE "
                              "what unavailability they accept: that is their decision.")
        steps = VGroup(label("Standby MTBF: 4 years", 30), label("Accepted unavailability: 2%", 30),
                       label("T = 2 x 0.02 x 4 years = 0.16 years", 30),
                       label("about 8 weeks", 40, GOOD)).arrange(DOWN, buff=0.4).shift(DOWN * 0.4)
        self.play(FadeOut(first), turned.animate.move_to(UP * 1.9).scale(0.85))
        for step in steps:
            self.play(FadeIn(step, shift=UP * 0.2))
        self.mark_end()

        self.next_slide(notes="(1 min) Our weekly test is more frequent than this example needs. The "
                              "problem in our story was not the interval. The test was postponed, with "
                              "no new date and no alert.")
        third = headline("A test that counts")
        self.play(FadeOut(steps, turned), ReplacementTransform(second, third))
        rules = VGroup(*[card(t, 10.5, c, 30) for t, c in [
            ("Start it, and prove it delivers flow", FLOW),
            ("Record the result, and repair what it finds", FLOW),
            ("Postponed means a new date and an owner", GOLD),
            ("Testing too often also wears and disturbs", MUTED)]]).arrange(DOWN, buff=0.35).shift(DOWN * 0.3)
        for rule in rules:
            self.play(FadeIn(rule, shift=UP * 0.2))
        self.mark_end()
