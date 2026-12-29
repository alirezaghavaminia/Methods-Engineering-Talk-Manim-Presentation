"""Slide 9: which asset first, what it must do, and the seven RCM questions."""
from style import *
import numpy as np

CARD = "#181D26"

QUESTIONS = [
    ("What must it do?", "Deliver the required lean amine flow to the absorber", "Process, Production"),
    ("How can it fail to do that?", "No flow, too little flow, or a leak", "All of us"),
    ("What causes each failure?", "Bearing seizes: water in the oil", "Maintenance, CMMS"),
    ("What happens when it does?", "Pump stops. No standby: the unit cuts rate", "Operations"),
    ("Why does it matter?", "Cost of repair, or lost production", "Production, HSE"),
    ("What task can predict or prevent it?", "Vibration and oil checks, with a rule to act", "CM, Maintenance"),
    ("And if there is no such task?", "Not needed here. P-101B needs a test run", "Methods, Operations"),
]


def box(text, width, colour, size=28, height=0.8):
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_color=colour,
                             fill_color=CARD, fill_opacity=1)
    return VGroup(frame, label(text, size).move_to(frame))


class S09_SevenQuestions(MarkedSlide):
    def clear_all(self):
        self.play(*[FadeOut(m) for m in self.mobjects if m is not self.end_dot])

    def construct(self):
        # 1: criticality
        self.next_slide(notes="(1 min) We cannot analyse every asset at once. A criticality assessment "
                              "ranks equipment by its effect on safety, environment and production. RCM "
                              "starts at the top. The ranking shown is illustrative: use our site's.")
        title = headline("Which asset first?")
        assets = [("P-101A/B  lean amine pumps", 5.4, GOLD), ("Sales gas compressor", 4.7, FLOW),
                  ("Cooling water pumps", 3.0, FLOW), ("Drain sump pump", 1.0, FLOW)]
        rows = VGroup()
        for i, (name, length, colour) in enumerate(assets):
            y = 1.2 - i * 1.0
            bar = Rectangle(width=length, height=0.55, stroke_width=0, fill_color=colour, fill_opacity=0.7)
            bar.move_to([-0.6, y, 0], aligned_edge=LEFT)
            rows.add(VGroup(label(name, 26).move_to([-0.9, y, 0], aligned_edge=RIGHT), bar))
        axis = label("criticality: safety, environment, production", 22, MUTED).move_to([2.0, -2.8, 0])
        self.play(*draw_title(title))
        for row in rows:
            self.play(FadeIn(row[0]), GrowFromEdge(row[1], LEFT), run_time=0.6)
        self.play(FadeIn(axis))
        self.mark_end()

        # 2: when has it failed?
        self.next_slide(notes="(1.5 min) Ask the room: when has P-101 failed? Ask one person from each "
                              "department. Expect different answers.")
        self.clear_all()
        title = headline("When has P-101 failed?")
        who = [("Production", "It cannot deliver the flow and pressure.", FLOW),
               ("HSE", "It leaks more than the limit.", BAD),
               ("Maintenance", "A part can no longer do its job.", "#C792EA"),
               ("Condition Monitoring", "Not yet. But the warning has started.", GOLD)]
        cards = VGroup()
        for i, (name, says, colour) in enumerate(who):
            frame = RoundedRectangle(width=6.3, height=1.7, corner_radius=0.1, stroke_color=colour,
                                     fill_color=CARD, fill_opacity=1)
            frame.move_to([-3.35 if i % 2 == 0 else 3.35, 0.7 if i < 2 else -1.4, 0])
            cards.add(VGroup(frame, label(name, 30, colour).move_to(frame).shift(UP * 0.35),
                             label(says, 24).move_to(frame).shift(DOWN * 0.3)))
        self.play(*draw_title(title))
        for card in cards:
            self.play(FadeIn(card, shift=UP * 0.2))
        self.mark_end()

        # 3: function first
        self.next_slide(notes="(1 min) RCM settles the argument by writing the function first, with a "
                              "number. The numbers here are placeholders: take them from the process "
                              "requirement, which can be lower than the pump's design rating.")
        self.clear_all()
        title = headline("Function first")
        sentence = label("Deliver at least 200 cubic metres per hour of lean amine\n"
                         "to the absorber, at the pressure it needs.", 34)
        sentence.shift(UP * 0.6)
        more = label("Also: keep the amine inside the pump.\n"
                     "P-101B: start and deliver when called.", 28, MUTED).shift(DOWN * 1.5)
        self.play(*draw_title(title))
        self.play(Write(sentence), run_time=2.5)
        self.play(FadeIn(more, shift=UP * 0.2))
        self.mark_end()

        # 4: running but failed
        self.next_slide(notes="(1.5 min) The pump is still running and making noise, yet it has failed: it "
                              "no longer does what the plant needs. This is a functional failure. The "
                              "standard decides, not whether the shaft turns.")
        self.clear_all()
        title = headline("Running, and yet failed")
        o = np.array([-5.0, -2.5, 0])
        ax = VMobject().set_points_as_corners([o + UP * 4.4, o, o + RIGHT * 10]).set_stroke(MUTED, 2)
        P = lambda t, q: o + np.array([t * 10, (q - 150) / 100 * 4.4, 0])
        need = DashedLine(P(0, 200), P(1, 200), color=BAD, stroke_width=4)
        need_text = label("required: 200", 24, BAD).next_to(P(0.12, 200), DOWN, buff=0.12)
        flow = lambda t: 235 - 60 * t ** 2.2
        line = VMobject().set_points_smoothly([P(t, flow(t)) for t in np.linspace(0, 1, 40)]
                                             ).set_stroke(FLOW, 5)
        cross = (35 / 60) ** (1 / 2.2)
        dot = Dot(P(cross, 200), radius=0.13, color=BAD)
        failed = label("functional failure", 28, BAD).next_to(dot, UP, buff=0.5).shift(RIGHT * 1.2)
        arrow = Arrow(failed.get_bottom(), dot.get_center(), color=BAD, buff=0.15)
        ylab = label("flow delivered", 22, MUTED).rotate(PI / 2).next_to(ax, LEFT, buff=0.2)
        xlab = label("time", 22, MUTED).next_to(ax, DOWN, buff=0.15)
        self.play(*draw_title(title))
        self.play(Create(ax), FadeIn(ylab, xlab))
        self.play(Create(need), FadeIn(need_text))
        self.play(Create(line), run_time=2.5)
        self.play(FadeIn(dot, scale=3), FadeIn(failed), GrowArrow(arrow))
        self.mark_end()

        # 5: the seven questions
        self.next_slide(notes="(1 min) Nowlan and Heap's work was developed for industry by John Moubray "
                              "as RCM2. It comes down to seven questions, asked in this order.")
        self.clear_all()
        title = headline("RCM2: seven questions")
        ys = [1.95 - 0.72 * i for i in range(7)]
        asks, answers, owners = VGroup(), VGroup(), VGroup()
        for i, ((q, a, who_), y) in enumerate(zip(QUESTIONS, ys)):
            strip = Rectangle(width=13.6, height=0.66, stroke_width=0, fill_color=CARD,
                              fill_opacity=1).move_to([0, y, 0])
            text = label(f"{i + 1}. {q}", 24).move_to([-6.6, y, 0], aligned_edge=LEFT)
            asks.add(VGroup(strip, text))
            answers.add(label(a, 22, FLOW).move_to([-0.6, y, 0], aligned_edge=LEFT))
            owners.add(label(who_, 24, GOLD).move_to([-0.6, y, 0], aligned_edge=LEFT))
        self.play(*draw_title(title))
        for ask in asks:
            self.play(FadeIn(ask, shift=RIGHT * 0.3), run_time=0.5)
        self.mark_end()

        # 6-8: the pump answers
        for group, notes in [
            ((0, 1), "(1 min) Now P-101A answers. Function, then the ways it can fail."),
            ((2, 3), "(1.5 min) The failure mode names a part and a cause. 'Pump failed' is not a "
                     "failure mode. The effect says what we would see."),
            ((4,), "(1.5 min) With a healthy standby, this is mainly a repair bill. Without it, we lose "
                   "production. Ask the process engineer whether off-specification gas also has a safety "
                   "or environmental consequence: that changes the decision path."),
            ((5, 6), "(1.5 min) The task comes only now, after the consequence. P-101B failed unseen, "
                     "so it needs a failure-finding task: a test run."),
        ]:
            self.next_slide(notes=notes)
            for i in group:
                self.play(Write(answers[i]), run_time=1.2)
            if group == (4,):
                ring = SurroundingRectangle(asks[4][0], color=GOLD, buff=0, stroke_width=4)
                self.play(Create(ring))
            self.mark_end()

        # 9: who holds each answer
        self.next_slide(notes="(1.5 min) Nobody can fill this page alone. Methods facilitates; the answers "
                              "are in your heads and your records.")
        closing = headline("Every answer is held by somebody here")
        self.play(FadeOut(title, ring, answers))
        self.play(*draw_title(closing))
        self.play(LaggedStart(*[FadeIn(w, shift=LEFT * 0.3) for w in owners], lag_ratio=0.25), run_time=2.5)
        self.mark_end()
