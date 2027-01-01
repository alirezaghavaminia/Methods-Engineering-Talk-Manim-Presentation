from chart import *
import textwrap

ORANGE = "#FF9F43"
WIDTHS = [3.0, 4.9, 2.3, 3.3]
LEFT_EDGE = -sum(WIDTHS) / 2

# cause, proposed action, owner, how we check
ROWS = [
    ("Repair rated low priority", "Rule includes standby health. CM states the time left",
     "Planning, Production, CM", "Monthly review of priorities"),
    ("No spare isolator", "List it as a critical spare, with a minimum stock",
     "Planning, Stores", "Stock count"),
    ("Hose sprayed the housing", "No water jet on bearing housings. Find out why it runs hot",
     "Operations", "Field rounds"),
    ("Bearing isolator worn", "Inspect it at every bearing job and record what failed",
     "Maintenance, CMMS", "Failure mode on closed work orders"),
    ("No rule to trace water", "Water in oil starts a search for its source",
     "CM, Lab", "Each water result has a finding"),
    ("Weekly test postponed", "Explain the changeover belief. Postponing needs a new date",
     "Operations", "Test runs done on time"),
    ("No overdue-test alert", "CMMS alerts when a standby test is overdue",
     "CMMS", "Trigger one test alert"),
]


def cells(values, y, colours, size=21):
    out, x = VGroup(), LEFT_EDGE
    for value, width, colour in zip(values, WIDTHS, colours):
        words = label(textwrap.fill(value, int(width * 7.8)), size, colour, align=LEFT)
        if words.width > width - 0.25:
            words.scale_to_fit_width(width - 0.25)
        words.move_to([x + 0.15, y, 0], LEFT)
        out.add(words)
        x += width
    return out


def node(text, colour, at, width=4.2):
    frame = RoundedRectangle(width=width, height=0.7, corner_radius=0.1, color=colour,
                             fill_color=CARD, fill_opacity=1, stroke_width=4).move_to(at)
    words = label(text, 21).move_to(frame)
    if words.width > width - 0.3:
        words.scale_to_fit_width(width - 0.3)
    return VGroup(frame, words)


class S10_Solutions(ChartSlide):
    TIMES = [0.5, 1, 0.5, 1, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1, 0.5]
    def construct(self):
        # Step 1: what makes a solution good
        title = headline("Is it a good solution?")
        tests = VGroup(*[node(t, GOOD, ORIGIN, 7.5) for t in (
            "Does it prevent a repeat?", "Is it within our control?",
            "Does it meet our goals?", "Does it cause no new problem?")]).arrange(DOWN, buff=0.35).shift(DOWN * 0.5)
        self.next_slide(notes="Before we accept any action, it must pass four tests.")
        self.play(*draw_title(title))
        self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.3) for t in tests], lag_ratio=0.5), run_time=2.5)
        self.mark_end()

        # Steps 2-7: one row per click
        self.next_slide(notes="These are proposals to test with the owners, not decisions. First: priority.")
        self.play(FadeOut(title, tests))
        title = headline("Seven proposed actions")
        header = cells(["Cause", "Proposed action", "Owner", "How we check"], 2.15, [MUTED] * 4, 20)
        rule = Line([LEFT_EDGE, 1.82, 0], [-LEFT_EDGE, 1.82, 0], color=MUTED, stroke_width=2)
        self.play(*draw_title(title))
        self.play(FadeIn(header, rule))
        notes = [
            None,
            "The spare: a cheap part that stopped the job.",
            "Careful: the operator sprays to cool the pump. If we only ban the hose, we may create a new "
            "problem. A hot bearing housing is itself a warning.",
            "Record what failed, not just 'repaired'.",
            "Changing the oil removes the symptom, not the source.",
            "A planned changeover is safer than finding a dead standby at night.",
            "The system should remind us, so memory is not the barrier.",
        ]
        for i, row in enumerate(ROWS):
            if i:
                self.next_slide(notes=notes[i])
            y = 1.4 - 0.76 * i
            stripe = Rectangle(width=sum(WIDTHS), height=0.72, stroke_width=0,
                               fill_color=CARD, fill_opacity=1).move_to([0, y, 0])
            line = cells(row, y, [GOLD, INK, FLOW, INK])
            self.play(FadeIn(stripe), FadeIn(line[0]))
            self.play(FadeIn(line[1:], shift=RIGHT * 0.2))
            self.mark_end()

        # Step 8: what we still do not know
        self.next_slide(notes="Two questions are still open. A weekly test would find a dead starter, "
                              "but it would not stop the starter failing.")
        self.play(*[FadeOut(m) for m in self.mobjects])
        title = headline("Still unknown")
        open_q = VGroup(
            node("Why was the isolator worn?   Methods, Maintenance", GOLD, ORIGIN, 9.5),
            node("Why did the starter fail?   Electrical", GOLD, ORIGIN, 9.5),
        ).arrange(DOWN, buff=0.6)
        self.play(*draw_title(title))
        self.play(FadeIn(open_q, shift=UP * 0.3))
        self.mark_end()

        # 5 Whys, shown on the RealityChart
        self.next_slide(notes="Here is the whole chart again. Now imagine a quick 5 Whys, "
                              "with one answer to each why.")
        self.play(*[FadeOut(m) for m in self.mobjects])
        self.build_chart()
        chart = self.whole_chart()
        title = headline("What would 5 Whys follow?")
        self.play(*draw_title(title))
        self.play(FadeIn(chart), run_time=1.5)
        self.mark_end()

        self.next_slide(notes="Why did it seize? Bearing damage. Why? Water entered. Why? The hose.")
        path = ["a", "dam", "enter", "spray"]
        parts = set(path) | {"stub a", "stub dam", "stub enter", "wire dam", "wire enter", "wire spray"}
        others = [m for n, m in self.shown.items() if n not in parts]
        self.play(*[m.animate.fade(0.82) for m in others], run_time=1.5)
        for ring in self.rings(path):
            self.play(Create(ring.set_color(WHITE)), run_time=0.7)
            self.add(ring)
        self.mark_end()

        self.next_slide(notes="And there it usually stops: the operator. The action is retraining.")
        verdict = label("5 Whys stops here:\n\"operator error\"", 26, BAD).to_corner(DL, buff=0.35)
        arrow = Arrow(verdict.get_right(), self.shown["spray"].get_bottom(), color=BAD, buff=0.12)
        self.play(FadeIn(verdict), GrowArrow(arrow))
        self.mark_end()

        self.next_slide(notes="Everything dim is what that path never visited, "
                              "including the whole standby pump.")
        missed = ["rule", "noest", "spare", "worn", "follow", "postp", "alert"]
        glow = self.rings(missed)
        # bring the missed causes part of the way back, ringed in gold
        back = []
        for k in missed:
            target = self.place(k).fade(0.35)
            back.append(Transform(self.shown[k], target))
        closing = headline("What we might have missed", color=GOLD)
        self.play(FadeOut(title))
        self.play(*draw_title(closing))
        self.play(FadeOut(arrow), *back, LaggedStart(*[Create(r) for r in glow], lag_ratio=0.3), run_time=3)
        self.mark_end()

        # Step 11: the fair comparison
        self.next_slide(notes="5 Whys is a good tool for simple problems. The risk is using it on "
                              "a problem with several paths.")
        self.play(*[FadeOut(m) for m in self.mobjects])
        first = label("5 Whys: quick, good for simple problems.", 34)
        second = label("Apollo: for events with several causes that meet.", 34, GOLD)
        third = label('Ask "What made it possible?", not "Who did it?"', 30, FLOW)
        VGroup(first, second, third).arrange(DOWN, buff=0.7)
        for line in (first, second, third):
            self.play(FadeIn(line, shift=UP * 0.2))
        self.mark_end()
