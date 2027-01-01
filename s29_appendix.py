"""Appendix: templates to use after the talk. Skip unless asked."""
from style import *

SHEETS = [
    ("A1  Closing a work order", [3.6, 9.4],
     [("Field", "Example"), ("Part", "drive-end bearing"), ("Damage", "pitting, seized"),
      ("Cause, if known", "water in the oil, worn isolator"), ("Running hours", "read from the motor counter"),
      ("Work done", "bearing and isolator replaced"), ("Still working?", "no: failed in service")],
     "Appendix. Agree these fields with CMMS before asking crews to fill them."),
    ("A2  RCM worksheet: two real modes", [3.6, 4.7, 4.7],
     [("Question", "P-101A bearing", "P-101B starter"), ("Function", "deliver amine", "start on demand"),
      ("Failure mode", "water in oil, seizes", "starter does not close"), ("Noticed?", "yes", "no: hidden"),
      ("Consequence", "operational", "hidden"), ("Task", "vibration and oil checks", "test start"),
      ("Owner", "CM, Maintenance", "Production")],
     "Appendix. Intervals are not shown: set them from our own P-F and MTBF data."),
    ("A3  RCA on one page", [4.0, 9.0],
     [("Step", "Write down"), ("Problem", "what, when, where, how much; never \"who\""),
      ("Causes", "an action and a condition for each effect"), ("Evidence", "what shows each cause"),
      ("Unknowns", "mark with \"?\" and give an owner"), ("Actions", "cause, action, owner, date"),
      ("Check", "when and how we know it worked")],
     "Appendix."),
    ("A4  Words used today", [3.6, 9.4],
     [("Word", "Meaning"), ("Functional failure", "it no longer does what is required"),
      ("Failure mode", "what causes that loss"), ("Hidden failure", "not noticed in normal duty"),
      ("P-F interval", "from detectable to failed"), ("MTBF", "mean time between failures"),
      ("RCM and RCA", "look ahead, and look back")],
     "Appendix."),
]


def table(widths, rows):
    out = VGroup()
    left = -sum(widths) / 2
    for r, row in enumerate(rows):
        y = 1.9 - r * 0.72
        back = Rectangle(width=sum(widths), height=0.66, stroke_width=0, fill_color=CARD if r else "#26303D",
                         fill_opacity=1).move_to([0, y, 0])
        cells, x = VGroup(), left
        for c, (text, w) in enumerate(zip(row, widths)):
            colour = MUTED if r == 0 else GOLD if c == 0 else INK
            cells.add(label(text, 25, colour, strut=True).move_to([x + 0.2, y, 0], aligned_edge=LEFT))
            x += w
        out.add(VGroup(back, cells))
    return out


class S29_Appendix(MarkedSlide):
    def construct(self):
        title, old = None, None
        for heading, widths, rows, notes in SHEETS:
            self.next_slide(notes=notes)
            title = self.new_page(heading, title)
            for row in table(widths, rows):
                self.play(FadeIn(row, shift=UP * 0.1), run_time=0.35)
            self.mark_end()
