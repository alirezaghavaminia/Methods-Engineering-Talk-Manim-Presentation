"""Slide 7: what should have protected us? The six failure patterns."""
from style import *
import numpy as np

CARD = "#181D26"

# name: (shape of "chance of failing" against age 0..1, share %)
PATTERNS = {
    "A": (lambda t: 0.18 + 0.7 * np.exp(-14 * t) + 0.75 * max(t - 0.65, 0) ** 2 / 0.1225, 4),
    "B": (lambda t: 0.2 + 0.05 * t + 0.7 * max(t - 0.68, 0) ** 2 / 0.1024, 2),
    "C": (lambda t: 0.12 + 0.65 * t, 5),
    "D": (lambda t: 0.55 - 0.45 * np.exp(-11 * t), 7),
    "E": (lambda t: 0.45, 14),
    "F": (lambda t: 0.22 + 0.7 * np.exp(-10 * t), 68),
}
MEANING = {"A": "bathtub", "B": "wear-out", "C": "slow rise",
           "D": "quick rise, then flat", "E": "same at any age", "F": "early failures, then flat"}


def axes(w, h):
    return VMobject().set_points_as_corners([[0, h, 0], [0, 0, 0], [w, 0, 0]]).set_stroke(MUTED, 2)


def curve(f, w, h, colour=FLOW, width=4):
    pts = [[t * w, f(t) * h, 0] for t in np.linspace(0, 1, 120)]
    return VMobject().set_points_as_corners(pts).set_stroke(colour, width)


def panel(key, centre):
    box = RoundedRectangle(width=4.3, height=2.45, corner_radius=0.1, stroke_color="#343C49",
                           stroke_width=2, fill_color=CARD, fill_opacity=1)
    ax = axes(3.7, 1.25)
    line = curve(PATTERNS[key][0], 3.7, 1.25)
    plot = VGroup(ax, line)
    plot.shift(box.get_bottom() + UP * 0.22 - ax.get_bottom())
    name = label(f"{key}: {MEANING[key]}", 19).move_to(box.get_top() + DOWN * 0.28)
    name.align_to(box, LEFT).shift(RIGHT * 0.18)
    return VGroup(box, name, ax, line).shift(centre)


class S07_SixPatterns(MarkedSlide):
    def construct(self):
        # 1: bridge from the RCA
        self.next_slide(notes="(1 min) We can fix the causes we found. But we found them only because "
                              "the pump failed. Apollo looks back. RCM looks ahead: how can this asset "
                              "fail, what would it cost us, and which task can manage it?")
        title = headline("What should have protected us?")
        back = label("Apollo RCA looks back, after a failure.", 32, MUTED).shift(UP * 0.5)
        ahead = label("RCM looks ahead, before it.", 32, GOLD).shift(DOWN * 0.5)
        self.play(*draw_title(title))
        self.play(FadeIn(back, shift=UP * 0.2))
        self.play(FadeIn(ahead, shift=UP * 0.2))
        self.mark_end()

        # 2: the bathtub everyone believes
        self.next_slide(notes="(1 min) Ask: who has seen this curve? Most of us carry it in our heads: "
                              "some failures when new, then a calm period, then wear-out.")
        self.play(FadeOut(title, back, ahead))
        title = headline("When do things fail?")
        w, h = 9.0, 3.8
        origin = np.array([-4.5, -2.4, 0])
        big_ax = axes(w, h).shift(origin)
        tub = curve(PATTERNS["A"][0], w, h, FLOW, 6).shift(origin)
        ylab = label("chance of failing", 22, MUTED).rotate(PI / 2).next_to(big_ax, LEFT, buff=0.2)
        xlab = label("age", 22, MUTED).next_to(big_ax, DOWN, buff=0.15)
        zones = VGroup(*[label(t, 24).move_to(origin + [x * w, y * h, 0]) for t, x, y in
                         [("early failures", 0.17, 0.62), ("useful life", 0.46, 0.33),
                          ("wear-out", 0.78, 0.66)]])
        self.play(*draw_title(title))
        self.play(Create(big_ax), FadeIn(ylab, xlab))
        self.play(Create(tub), run_time=2.5)
        self.play(LaggedStart(*[FadeIn(z) for z in zones], lag_ratio=0.5))
        self.mark_end()

        # 3: the rule it leads to
        self.next_slide(notes="(0.5 min) If this curve is true for everything, the answer is easy: "
                              "overhaul or replace just before wear-out.")
        cut = DashedLine(origin + [0.66 * w, 0, 0], origin + [0.66 * w, h * 0.95, 0], color=GOLD)
        cut_text = label("overhaul here?", 26, GOLD).next_to(cut, UP, buff=0.1)
        self.play(Create(cut), FadeIn(cut_text))
        self.mark_end()

        # 4: six patterns, shares hidden
        self.next_slide(notes="(2 min) In 1978, Nowlan and Heap of United Airlines reported six shapes, "
                              "not one. Ask the room: out of 100 aircraft components, how many followed "
                              "the bathtub? Collect three or four guesses before clicking.")
        new_title = headline("Nowlan and Heap, 1978: six patterns")
        spots = [np.array([x, y, 0]) for y in (0.95, -1.7) for x in (-4.55, 0, 4.55)]
        panels = {k: panel(k, spots[i]) for i, k in enumerate(PATTERNS)}
        a = panels["A"]
        self.play(FadeOut(cut, cut_text, zones, ylab, xlab, title))
        self.play(*draw_title(new_title))
        self.play(FadeIn(a[0], a[1]), ReplacementTransform(big_ax, a[2]),
                  ReplacementTransform(tub, a[3]), run_time=1.8)
        self.add(a[2], a[3])  # keep the curve in front of its box
        for k in "BCDEF":
            p = panels[k]
            self.play(FadeIn(p[0], p[1], p[2]), Create(p[3]), run_time=0.8)
        how = label("How many of 100 components follow the bathtub?", 28, GOLD).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(how))
        self.mark_end()

        shares = {k: label(f"{PATTERNS[k][1]}%", 34, GOLD).move_to(p[0].get_corner(UR) + [-0.6, -0.32, 0])
                  for k, p in panels.items()}

        # 5: the bathtub's share
        self.next_slide(notes="(0.5 min) Four. Pause here.")
        self.play(FadeOut(how))
        self.play(FadeIn(shares["A"], scale=2.5))
        self.play(Indicate(shares["A"], color=GOLD))
        self.mark_end()

        # 6: the rest
        self.next_slide(notes="(1 min) The largest is F: trouble when new, then flat. Nearly seven in ten.")
        for k in "BCDEF":
            self.play(FadeIn(shares[k], scale=1.8), run_time=0.6)
        self.play(Indicate(panels["F"], color=GOLD, scale_factor=1.06))
        self.mark_end()

        # 7: age-related or not
        self.next_slide(notes="(1.5 min) A, B and C get more likely to fail with age: 11 percent. "
                              "Only A and B, 6 percent, have a clear wear-out point where a fixed "
                              "replacement age makes sense. The other 89 percent have no wear-out.")
        top = SurroundingRectangle(VGroup(*[panels[k][0] for k in "ABC"]), color=BAD, buff=0.07, stroke_width=5)
        bottom = SurroundingRectangle(VGroup(*[panels[k][0] for k in "DEF"]), color=GOOD, buff=0.07, stroke_width=5)
        summary = VGroup(label("Red: rises with age, 11%", 28, BAD),
                         label("Green: no wear-out, 89%", 28, GOOD)).arrange(RIGHT, buff=1.2)
        summary.to_edge(DOWN, buff=0.35)
        self.play(Create(top), FadeIn(summary[0]))
        self.play(Create(bottom), FadeIn(summary[1]))
        self.mark_end()

        # 8: overhaul can bring back early failures
        self.next_slide(notes="(1.5 min) Look at F again. If we strip and rebuild an item like this, "
                              "we can put it back at the start of the curve: a wrong fit, dirt, "
                              "a damaged seal, misalignment.")
        self.play(FadeOut(*self.mobjects_without_dot()))
        title = headline("An overhaul can restart the trouble")
        origin = np.array([-5.5, -2.0, 0])
        ax = axes(11, 3.6).shift(origin)
        decay = lambda t: 0.22 + 0.68 * np.exp(-14 * t)
        saw = VGroup(*[curve(lambda u, i=i: decay(u / 3), 11 / 3, 3.6, FLOW, 6).shift(origin + [i * 11 / 3, 0, 0])
                       for i in range(3)])
        jumps = VGroup()
        for i in (1, 2):
            x = origin[0] + i * 11 / 3
            line = DashedLine([x, origin[1] + 3.6 * decay(1 / 3), 0], [x, origin[1] + 3.6 * 0.9, 0], color=BAD)
            jumps.add(VGroup(line, label("overhaul", 24, BAD).next_to(line, UP, buff=0.1)))
        xlab = label("running time", 22, MUTED).next_to(ax, DOWN, buff=0.15)
        ylab = label("chance of failing", 22, MUTED).rotate(PI / 2).next_to(ax, LEFT, buff=0.2)
        self.play(*draw_title(title))
        self.play(Create(ax), FadeIn(xlab, ylab))
        self.play(Create(saw[0]), run_time=1.5)
        for i in (1, 2):
            self.play(Create(jumps[i - 1]), run_time=0.8)
            self.play(Create(saw[i]), run_time=1.2)
        self.mark_end()

        # 9: the caution
        self.next_slide(notes="(1 min) Be honest: these are airline components from the 1960s and 70s. "
                              "Our pumps and valves will have other shares. Parts that erode, corrode or "
                              "fatigue can show clear wear-out. The lesson is to check before we schedule.")
        self.play(FadeOut(*self.mobjects_without_dot()))
        lines = VGroup(
            label("These shares come from airline components, not from our plant.", 30, MUTED),
            label("Wear, corrosion and fatigue can still follow age.", 30, MUTED),
            label("Before we schedule an overhaul, we check:\ndoes this failure really depend on age?", 36, GOLD),
        ).arrange(DOWN, buff=0.8)
        for line in lines:
            self.play(FadeIn(line, shift=UP * 0.2))
        self.mark_end()

        # 10: back to our pump
        self.next_slide(notes="(1.5 min) Ask the room first. Our bearing failed because water got into "
                              "the oil. That can happen to a new bearing as easily as to an old one, so a "
                              "yearly replacement is no reliable protection. Watch its condition and remove "
                              "the water. Next: how would we know the pattern for our own parts?")
        self.play(FadeOut(lines))
        title = headline("Back to P-101A")
        ask = label("Would a new bearing every year have saved us?", 36).shift(UP * 1.1)
        no = label("Not reliably. Water can damage a new bearing too.", 32, BAD).shift(DOWN * 0.2)
        then = label("Keep water out, and watch the bearing's condition.", 32, GOOD).shift(DOWN * 1.4)
        self.play(*draw_title(title))
        self.play(Write(ask))
        self.play(FadeIn(no, shift=UP * 0.2))
        self.play(FadeIn(then, shift=UP * 0.2))
        self.mark_end()

    def mobjects_without_dot(self):
        return [m for m in self.mobjects if m is not self.end_dot]
