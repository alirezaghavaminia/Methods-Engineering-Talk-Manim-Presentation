"""Replay the 60 days, with one change at each step."""
from style import *
import numpy as np

# day, what changes, who
REPLAY = [(-60, "The job closes with a cause. The isolator becomes a critical spare.", "Maintenance, CMMS, Methods"),
          (-42, "The warning says how long is left: weeks.", "CM"),
          (-40, "Priority is set by consequence, counting the standby.", "Planning, Production"),
          (-35, "The postponed test gets a new date. It finds the bad starter.", "Production, CMMS"),
          (-25, "Water in the oil raises one question: from where?", "Lab, CM, Production"),
          (-18, "The isolator is in stock. The repair is planned.", "Planning, Stores")]


class S25_Replay(MarkedSlide):
    def construct(self):
        X = lambda day: 5.8 + day * 11.6 / 60
        y = -2.3
        line = Line([X(-60), y, 0], [X(0), y, 0], color=MUTED, stroke_width=4)
        ticks = VGroup()
        for d in (-60, -50, -40, -30, -20, -10, 0):
            ticks.add(Line(UP * 0.1, DOWN * 0.1, color=MUTED).move_to([X(d), y, 0]),
                      label("02:10" if d == 0 else str(d), 18, MUTED).move_to([X(d), y - 0.35, 0]))
        marker = Triangle(color=GOOD, fill_color=GOOD, fill_opacity=1).scale(0.17).rotate(PI)
        marker.move_to([X(-60), y + 0.33, 0])

        def gauge(name, x, colour=GOOD):
            back = Rectangle(width=2.6, height=0.28, color=MUTED, stroke_width=2)
            fill = Rectangle(width=2.6, height=0.28, stroke_width=0, fill_color=colour, fill_opacity=1)
            return VGroup(label(name, 24).next_to(back, LEFT, buff=0.2), back, fill).move_to([x, 2.1, 0])

        def event(day, what, who):
            words = card(what, 11.5, GOOD, 30, 1.1).shift(UP * 0.4)
            owner = label(who, 28, GOLD).next_to(words, DOWN, buff=0.3)
            when = label(f"Day {day}", 36).next_to(words, UP, buff=0.25)
            return VGroup(words, owner, when)

        title = headline("Replay: the same 60 days")
        gauges = VGroup(gauge("P-101A", -3.2), gauge("P-101B", 3.6))
        previous = None
        for i, (day, what, who) in enumerate(REPLAY):
            self.next_slide(notes="(0.5 min) One change. Ask the named group: could we really do this?"
                            if i else "(1 min) Same pump, same people, same days. Only one thing changes "
                                      "at each step.")
            if i == 0:
                self.play(*draw_title(title))
                self.play(Create(line), FadeIn(ticks, marker, gauges))
            self.play(marker.animate.move_to([X(day), y + 0.33, 0]))
            now = event(day, what, who)
            if previous:
                self.play(ReplacementTransform(previous, now))
            else:
                self.play(FadeIn(now, shift=UP * 0.3))
            mark = Dot([X(day), y, 0], radius=0.1, color=GOOD)
            self.play(FadeIn(mark, scale=3), run_time=0.5)
            previous = now
            self.mark_end()

        self.next_slide(notes="(1 min) Let it be silent for a few seconds.")
        calm = VGroup(label("02:10", 72, GOOD), label("Nothing happens. It is an ordinary night.", 36)
                      ).arrange(DOWN, buff=0.4).shift(UP * 0.1)
        self.play(marker.animate.move_to([X(0), y + 0.33, 0]), run_time=1.5)
        self.play(ReplacementTransform(previous, calm), run_time=1.5)
        self.mark_end()
