"""What a calendar cannot see or stop: a game for the room."""
from style import *

HIDDEN = [("Relief valve stuck closed", "bench test it, or redesign"),
          ("Gas detector blocked or poisoned", "function test with test gas"),
          ("Low-level trip, impulse line plugged", "proof test the whole loop")]
CALENDAR = [("Electronic card fails at random", "stock a spare, or add redundancy"),
            ("Seal destroyed by dry running", "low-flow protection, start-up procedure"),
            ("Cavitation far from design point", "operating limits, or a process change"),
            ("Failure just after an overhaul", "less intrusive work, quality checks"),
            ("Seal fails again and again by design", "redesign, through management of change")]


class S20_CannotSee(MarkedSlide):
    def rows(self, items, colour, top, gap):
        cases, answers = VGroup(), VGroup()
        for i, (case, answer) in enumerate(items):
            y = top - i * gap
            cases.add(card(case, 6.0, colour, 26, 0.75).move_to([-3.6, y, 0]))
            answers.add(VGroup(card(answer, 6.0, GOOD, 24, 0.75).move_to([3.6, y, 0])))
        hidden = VGroup(*[card("?", 6.0, MUTED, 30, 0.75, MUTED).move_to(a) for a in answers])
        return cases, hidden, answers

    def round(self, cases, hidden, answers):
        for c, h in zip(cases, hidden):
            self.play(FadeIn(c, shift=RIGHT * 0.4), FadeIn(h), run_time=0.6)

    def reveal(self, hidden, answers):
        for h, a in zip(hidden, answers):
            self.play(h.animate.stretch(0.02, 1), run_time=0.3)
            flat = a.copy().stretch(0.02, 1)
            self.remove(h)
            self.play(ReplacementTransform(flat, a), run_time=0.35)

    def construct(self):
        self.next_slide(notes="(1 min) A game. For each case, ask: would we notice this in normal duty? "
                              "Take answers before clicking. The routes depend on our own site data.")
        title = headline("Failures nobody sees")
        cases, hidden, answers = self.rows(HIDDEN, BAD, 1.4, 1.2)
        self.play(*draw_title(title))
        self.round(cases, hidden, answers)
        self.mark_end()

        self.next_slide(notes="(1 min) All three are hidden: the answer is a test that proves the whole "
                              "function, with the result written down, not just 'OK'.")
        self.reveal(hidden, answers)
        self.mark_end()

        self.next_slide(notes="(1.5 min) Now failures where a calendar does not help. For each, ask: "
                              "what would help instead?")
        title = self.new_page("Failures a calendar cannot prevent", title)
        cases, hidden, answers = self.rows(CALENDAR, GOLD, 1.8, 0.95)
        self.round(cases, hidden, answers)
        self.mark_end()

        self.next_slide(notes="(1.5 min) Notice how often the answer lives outside maintenance: how the "
                              "pump is started, where it runs, how it is designed.")
        self.reveal(hidden, answers)
        self.mark_end()

        self.next_slide(notes="(0.5 min) And one we should allow to fail: a cheap indicator lamp with no "
                              "safety or operating effect.")
        title = self.new_page("Run to failure is a decision", title)
        glow = Circle(radius=0.9, color=GOLD, fill_color=GOLD, fill_opacity=0.9).shift(UP * 0.4)
        halo = VGroup(*[Line(UP * 1.15, UP * 1.5, color=GOLD).shift(UP * 0.4).rotate(i * TAU / 10, about_point=UP * 0.4)
                        for i in range(10)])
        base = Rectangle(width=0.9, height=0.55, color=MUTED, fill_color=CARD, fill_opacity=1).next_to(glow, DOWN, buff=0)
        text = label("No safety effect, no production effect, cheap to replace.", 30).shift(DOWN * 2.2)
        self.play(GrowFromCenter(glow), Create(base), FadeIn(halo))
        self.play(FadeIn(text))
        self.play(glow.animate.set_fill(MUTED, 0.15).set_stroke(MUTED), FadeOut(halo), run_time=1.5)
        self.mark_end()
