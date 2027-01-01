"""The same kind of gap, at a far higher cost. Deliberately quiet."""
from style import *

# Facts: Piper Alpha inquiry accounts; US CSB report 2005-04-I-TX.
CASES = [("Piper Alpha, 1988",
          ["A relief valve was off a standby pump for maintenance.",
           "The night shift was not told.",
           "The duty pump tripped, and the standby was started."],
          "167 people died.",
          "(1 min) Speak slowly. Pause after the number. The hand-off that failed was between permits "
          "and between shifts."),
         ("Texas City refinery, 2005",
          ["A work order said a level transmitter needed repair.",
           "The repair was put off until after start-up.",
           "The unit was started."],
          "15 people died.",
          "(1 min) This was one of many causes the US Chemical Safety Board found. Do not present it as "
          "the only one. Then let the room sit for a moment.")]


class S22_SameGap(MarkedSlide):
    def construct(self):
        previous = None
        for place, lines, toll, notes in CASES:
            self.next_slide(notes=notes)
            if previous:
                self.play(FadeOut(previous), run_time=1.2)
            title = label(place, 40).shift(UP * 2.3)
            body = VGroup(*[label(t, 32, MUTED) for t in lines]).arrange(DOWN, buff=0.55).shift(UP * 0.2)
            cost = label(toll, 36).shift(DOWN * 2.2)
            self.play(FadeIn(title), run_time=1.2)
            for line in body:
                self.play(FadeIn(line), run_time=1.2)
                self.wait(0.4)
            self.play(FadeIn(cost), run_time=1.5)
            self.mark_end()
            previous = VGroup(title, body, cost)

        self.next_slide(notes="(0.5 min) Our story cost a rate cut. The same kind of gap, between people "
                              "who each held part of the picture, can cost far more.")
        self.play(FadeOut(previous), run_time=1.2)
        line = label("Different plants, different scale.\nThe same kind of gap: something known was not handed on.", 34)
        self.play(FadeIn(line), run_time=1.5)
        self.mark_end()
