"""Slide 10: the P-F curve. How much warning did we get?"""
from style import *
import numpy as np

CARD = "#181D26"


def X(day):
    return 5.5 + day * 11 / 60


def health(day):
    return 1 - 0.85 * max((day + 50) / 50, 0) ** 1.8


def on_curve(day):
    return np.array([X(day), -2.3 + 3.8 * health(day), 0])


class S10_PFCurve(MarkedSlide):
    def clear_all(self):
        self.play(*[FadeOut(m) for m in self.mobjects if m is not self.end_dot])

    def construct(self):
        # 1: the curve
        self.next_slide(notes="(1 min) Many failures do not arrive at once. The condition falls gradually. "
                              "P is the first point where we can detect it. F is the point where the pump "
                              "no longer does its job.")
        title = headline("How much warning do we get?")
        o = np.array([-5.6, -2.5, 0])
        ax = VMobject().set_points_as_corners([o + UP * 4.6, o, o + RIGHT * 11.4]).set_stroke(MUTED, 2)
        ylab = label("condition", 22, MUTED).rotate(PI / 2).next_to(ax, LEFT, buff=0.2)
        xlab = label("time", 22, MUTED).next_to(ax, DOWN, buff=0.15)
        line = VMobject().set_points_smoothly([on_curve(d) for d in np.linspace(-60, 0, 60)]
                                              ).set_stroke(FLOW, 6)
        p = Dot(on_curve(-42), radius=0.13, color=GOLD)
        f = Dot(on_curve(0), radius=0.13, color=BAD)
        p_text = label("P: we can detect it", 26, GOLD).next_to(p, UP, buff=0.25)
        f_text = label("F: it fails", 26, BAD).next_to(f, RIGHT, buff=0.15)
        self.play(*draw_title(title))
        self.play(Create(ax), FadeIn(ylab, xlab))
        self.play(Create(line), run_time=2.5)
        self.play(FadeIn(p, scale=3), FadeIn(p_text))
        self.play(FadeIn(f, scale=3), FadeIn(f_text))
        self.mark_end()

        # 2: the interval
        self.next_slide(notes="(0.5 min) The time between them is the P-F interval. It is all the time "
                              "we have to notice, decide, get parts and act.")
        y = -1.9
        span = DoubleArrow([X(-42), y, 0], [X(0), y, 0], color=GOLD, buff=0, stroke_width=4,
                           max_tip_length_to_length_ratio=0.04)
        drops = VGroup(*[DashedLine(on_curve(d), [X(d), y, 0], color=MUTED) for d in (-42, 0)])
        span_text = label("P-F interval", 30, GOLD).next_to(span, UP, buff=0.12)
        self.play(Create(drops), GrowFromCenter(span), FadeIn(span_text))
        self.mark_end()

        # 3: ways of seeing it
        self.next_slide(notes="(1 min) The better the method, the earlier we see it, and the longer the "
                              "interval. This order is typical for a bearing, but it differs from one "
                              "failure mode to another.")
        self.play(FadeOut(span, drops, span_text, p_text, f_text, p, f))
        signs = VGroup()
        for day, name, side in [(-42, "vibration analysis", UP), (-30, "oil analysis", UP),
                                (-18, "noise", UR), (-8, "hot to touch", UR), (0, "seized", RIGHT)]:
            dot = Dot(on_curve(day), radius=0.11, color=BAD if day == 0 else GOLD)
            signs.add(VGroup(dot, label(name, 24).next_to(dot, side, buff=0.15)))
        for sign in signs:
            self.play(FadeIn(sign, scale=1.5), run_time=0.7)
        self.mark_end()

        # 4: our story
        self.next_slide(notes="(1 min) Put our pump on it. Condition Monitoring raised the work order on "
                              "day -42. The pump failed at 02:10 on day 0. At least six weeks of warning.")
        self.play(FadeOut(signs, title, xlab))
        title = headline("P-101A gave us six weeks")
        days = VGroup(*[label(str(d), 20, MUTED).move_to([X(d), -2.8, 0]) for d in (-60, -42, -30, -18, 0)])
        day_word = label("day", 20, MUTED).move_to([X(-51), -2.8, 0])
        p = Dot(on_curve(-42), radius=0.13, color=GOLD)
        f = Dot(on_curve(0), radius=0.13, color=BAD)
        p_text = label("Day -42: CM raises the work order", 24, GOLD).next_to(p, UP, buff=0.25)
        f_text = label("02:10", 28, BAD).next_to(f, UP, buff=0.3)
        self.play(*draw_title(title))
        self.play(FadeIn(days, day_word))
        self.play(FadeIn(p, scale=3), FadeIn(p_text))
        self.play(FadeIn(f, scale=3), FadeIn(f_text))
        self.mark_end()

        # 5: what we did with the warning
        self.next_slide(notes="(1.5 min) The detection worked. Look at what happened to the warning. "
                              "Wash-downs were routine, so water could get in well before the day -30 "
                              "example we showed.")
        events = VGroup()
        for day, text, y in [(-40, "Day -40\nrated low priority", -0.5),
                             (-25, "Day -25\nonly the oil changed", -1.55),
                             (-18, "Day -18\nno spare part", -0.6)]:
            words = label(text, 22).move_to([X(day), y, 0])
            link = Line(words.get_top() + UP * 0.08, on_curve(day), color=BAD, stroke_width=2)
            events.add(VGroup(link, Dot(on_curve(day), radius=0.08, color=BAD), words))
        for event in events:
            self.play(FadeIn(event, shift=UP * 0.2))
        self.mark_end()

        # 6-7: how often to check
        self.next_slide(notes="(1.5 min) How often should we check? Take 42 days as the interval, and "
                              "take the unlucky case: a check just before point P. Every two months can "
                              "miss the failure completely.")
        self.clear_all()
        title = headline("How often must we check?")
        self.play(*draw_title(title))

        def row(y, name, checks):
            base = Line([X(-60), y, 0], [X(0), y, 0], color=MUTED, stroke_width=3)
            window = Line([X(-42), y, 0], [X(0), y, 0], color=GOLD, stroke_width=10)
            ticks = VGroup(*[Triangle(color=FLOW, fill_color=FLOW, fill_opacity=1).scale(0.13).rotate(PI)
                             .move_to([X(d), y + 0.25, 0]) for d in checks])
            words = label(name, 24).move_to([X(-60), y + 0.6, 0], aligned_edge=LEFT)
            return VGroup(base, window, words), ticks

        def result(y, text, colour):
            return label(text, 24, colour).move_to([X(0), y + 0.6, 0], aligned_edge=RIGHT)

        legend = VGroup(label("gold: the 42 days of warning", 22, GOLD),
                        label("triangle: a check", 22, FLOW)).arrange(RIGHT, buff=1.2).to_edge(DOWN, buff=0.4)
        base, ticks = row(1.3, "every 60 days", [-42.2])
        verdict = result(1.3, "next check comes too late", BAD)
        self.play(FadeIn(base, legend))
        self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.3) for t in ticks]))
        self.play(FadeIn(verdict))
        self.mark_end()

        self.next_slide(notes="(1.5 min) Monthly: we find it, with 12 days left. Is that enough to get a "
                              "part and plan the job? Weekly leaves 35 days.")
        for y, name, checks, text, colour in [
            (-0.3, "every 30 days", [-42.2, -12.2], "found with 12 days left", GOLD),
            (-1.9, "every 7 days", [-42.2 + 7 * i for i in range(7)], "found with 35 days left", GOOD),
        ]:
            base, ticks = row(y, name, checks)
            self.play(FadeIn(base))
            self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.3) for t in ticks], lag_ratio=0.2))
            self.play(FadeIn(result(y, text, colour)))
        self.mark_end()

        # 8: the rules
        self.next_slide(notes="(1.5 min) Two tests. The interval between checks must be shorter than the "
                              "P-F interval; half of it is a common starting point. And what is left "
                              "must be enough to act. Use the shortest realistic P-F interval: one event "
                              "does not tell us what it is.")
        self.clear_all()
        title = headline("Two tests for a monitoring task")
        rules = VGroup(
            label("1. Check more often than the P-F interval.", 34),
            label("2. The time left after finding it\nmust be enough to act.", 34, align=LEFT),
        ).arrange(DOWN, buff=0.9, aligned_edge=LEFT)
        self.play(*draw_title(title))
        for rule in rules:
            self.play(FadeIn(rule, shift=RIGHT * 0.3))
        self.mark_end()

        # 9: a warning needs a rule
        self.next_slide(notes="(1.5 min) This is the hand-off that broke. Agree the rule before the next "
                              "warning, with a name and a time limit against each step. Levels and actions "
                              "here are a proposal to discuss.")
        self.clear_all()
        title = headline("A warning needs a rule")
        steps = [("CM", "states the fault and the time left", FLOW),
                 ("Planning", "sets priority, counting the standby's health", FLOW),
                 ("Stores", "confirms the spare, or orders it", FLOW),
                 ("Production", "proves the standby, then releases the pump", FLOW)]
        cards = VGroup()
        for who, what, colour in steps:
            frame = RoundedRectangle(width=11.5, height=0.85, corner_radius=0.1, stroke_color=colour,
                                     fill_color=CARD, fill_opacity=1)
            name = label(who, 30, GOLD).move_to(frame.get_left() + RIGHT * 0.4, aligned_edge=LEFT)
            text = label(what, 28).move_to(frame.get_left() + RIGHT * 3.2, aligned_edge=LEFT)
            cards.add(VGroup(frame, name, text))
        cards.arrange(DOWN, buff=0.3).shift(DOWN * 0.3)
        self.play(*draw_title(title))
        for card in cards:
            self.play(FadeIn(card, shift=UP * 0.2))
        self.mark_end()

        # 10: bridge
        self.next_slide(notes="(0.5 min) Pause. Then ask: how much warning did P-101B give?")
        self.clear_all()
        first = label("P-101A gave a warning.", 44, GOLD).shift(UP * 0.7)
        second = label("P-101B gave none.", 44, BAD).shift(DOWN * 0.7)
        self.play(Write(first))
        self.play(Write(second))
        self.mark_end()
