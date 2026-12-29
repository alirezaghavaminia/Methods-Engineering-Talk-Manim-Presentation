from style import *
import textwrap

CARD = "#181D26"
ORANGE = "#FF9F43"
WIDTHS = [3.0, 4.9, 2.3, 3.3]
LEFT_EDGE = -sum(WIDTHS) / 2

# cause, proposed action, owner, how we check
ROWS = [
    ("Repair given low priority", "Priority rule includes the health of the standby",
     "Planning, Production", "Monthly review of priorities"),
    ("No spare isolator", "List it as a critical spare, with a minimum stock",
     "Planning, Stores", "Stock count"),
    ("Hose sprayed the housing", "No water jet on bearing housings. Find out why it runs hot",
     "Operations", "Field rounds"),
    ("Isolator worn", "Inspect it at every bearing job and record what failed",
     "Maintenance, CMMS", "Failure mode on closed work orders"),
    ("Test run postponed", "Postponing needs approval and a new date",
     "Operations", "Test runs done on time"),
    ("No overdue alert", "CMMS alerts when a standby test is overdue",
     "CMMS", "Trigger one test alert"),
]


def cells(values, y, colours, size=19):
    out, x = VGroup(), LEFT_EDGE
    for value, width, colour in zip(values, WIDTHS, colours):
        words = label(textwrap.fill(value, int(width * 8.5)), size, colour, align=LEFT)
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


class S06_Solutions(MarkedSlide):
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
        title = headline("Six proposed actions")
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
            "A planned changeover is safer than finding a dead standby at night.",
            "The system should remind us, so memory is not the barrier.",
        ]
        for i, row in enumerate(ROWS):
            if i:
                self.next_slide(notes=notes[i])
            y = 1.38 - 0.84 * i
            stripe = Rectangle(width=sum(WIDTHS), height=0.78, stroke_width=0,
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

        # Step 9: one possible 5 Whys
        self.next_slide(notes="Now the same event with a quick 5 Whys, the way it is often done: "
                              "one answer to each why.")
        self.play(*[FadeOut(m) for m in self.mobjects])
        title = headline("One possible 5 Whys")
        chain = ["P-101A seized", "Bearing damaged", "Water in the oil", "Hose sprayed the housing",
                 "Operator error", "Action: retrain the operator"]
        boxes = VGroup(*[node(t, BAD if i >= 4 else MUTED, [-3.3, 2.0 - 0.95 * i, 0])
                         for i, t in enumerate(chain)])
        arrows = VGroup(*[Arrow(a.get_bottom(), b.get_top(), buff=0.02, color=MUTED, stroke_width=4,
                                max_tip_length_to_length_ratio=0.45)
                          for a, b in zip(boxes[:-1], boxes[1:])])
        self.play(*draw_title(title))
        self.play(FadeIn(boxes[0]))
        for arrow, box in zip(arrows, boxes[1:]):
            self.play(GrowArrow(arrow), FadeIn(box), run_time=0.55)
        self.mark_end()

        # Step 10: what that path never visited
        self.next_slide(notes="The causes this path never visited. The standby branch is missing completely.")
        missed_title = label("Never reached:", 28, GOLD).move_to([3.2, 2.2, 0])
        missed = VGroup(*[node(t, GOLD, ORIGIN) for t in (
            "Repair given low priority", "No spare isolator", "Isolator worn",
            "Test run postponed", "No overdue alert")]).arrange(DOWN, buff=0.22).move_to([3.2, -0.65, 0])
        self.play(FadeIn(missed_title))
        self.play(LaggedStart(*[FadeIn(m, shift=LEFT * 0.4) for m in missed], lag_ratio=0.4), run_time=3)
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
