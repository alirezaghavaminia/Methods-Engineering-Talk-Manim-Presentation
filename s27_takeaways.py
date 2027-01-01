"""What to remember."""
from style import *

ITEMS = [
    ("A failure has several causes. Look for actions and conditions.", GOLD,
     "(0.5 min) From Apollo. Not one root, and not one person."),
    ("Write the function first. Failed means: no longer does what we need.", FLOW,
     "(0.5 min) From RCM. A running pump can already have failed."),
    ("Choose each task by its failure mode and its consequence.", FLOW,
     "(0.5 min) A calendar overhaul is only one possible answer, and often not the right one."),
    ("A hidden failure is found only by testing.", BAD,
     "(0.5 min) P-101B was dead and looked healthy."),
    ("Every warning and work order is a hand-off. Make it complete.", GOOD,
     "(0.5 min) This is the one that needs every department in the room."),
]


class S27_Takeaways(MarkedSlide):
    def construct(self):
        title = headline("Five things to take back")
        for i, (text, colour, notes) in enumerate(ITEMS):
            y = 1.75 - 1.12 * i
            ring = Circle(0.34, color=colour, stroke_width=4).move_to([-5.9, y, 0])
            number = label(str(i + 1), 28, colour).move_to(ring)
            words = label(text, 30).move_to([-5.2, y, 0], aligned_edge=LEFT)
            if words.width > 11.6:
                words.scale_to_fit_width(11.6)
            self.next_slide(notes=notes)
            if i == 0:
                self.play(*draw_title(title))
            self.play(Create(ring), FadeIn(number), run_time=0.6)
            self.play(FadeIn(words, shift=RIGHT * 0.3))
            self.mark_end()
