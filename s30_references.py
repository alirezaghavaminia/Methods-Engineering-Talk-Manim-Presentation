"""Resources, references and further reading."""
from style import *

PAGES = [
    ("Further reading: the two methods", [
        ("D. L. Gano, Apollo Root Cause Analysis: A New Way of Thinking",
         "3rd edition, 2007. Causes, evidence and solutions."),
        ("F. S. Nowlan and H. F. Heap, Reliability-Centered Maintenance",
         "1978, report AD-A066579, free from apps.dtic.mil. The six failure patterns."),
        ("J. Moubray, Reliability-centred Maintenance (RCM II)",
         "2nd edition, 1997. Seven questions, decision diagram, P-F, failure-finding."),
    ], "(0.5 min) Start with Moubray if you want one book on RCM, and with Gano for RCA."),
    ("Standards", [
        ("SAE JA1011 (revised 2024) and SAE JA1012 (2011)",
         "What a process must do to be called RCM, and a guide to it."),
        ("IEC 60300-3-11:2009", "Application guide to reliability centred maintenance."),
        ("ISO 14224:2016", "How to collect reliability and maintenance data in oil and gas."),
    ], "(0.5 min) For CMMS colleagues, ISO 14224 is the most useful: failure modes and data fields."),
    ("Accident reports and tools", [
        ("Lord Cullen, The Public Inquiry into the Piper Alpha Disaster", "1990."),
        ("US Chemical Safety Board, BP Texas City investigation report",
         "2007, with videos, at csb.gov."),
        ("Made with Manim Community and Manim Slides",
         "manim.community   and   manim-slides.eertmans.be"),
    ], "(0.5 min) The Safety Board videos are short and good for a shift meeting."),
]


class S30_References(MarkedSlide):
    FADE = False

    def construct(self):
        title = None
        for heading, entries, notes in PAGES:
            self.next_slide(notes=notes)
            title = self.new_page(heading, title)
            for i, (main, detail) in enumerate(entries):
                y = 1.6 - 1.6 * i
                bar = Line([-6.4, y + 0.42, 0], [-6.4, y - 0.42, 0], color=FLOW, stroke_width=5)
                first = label(main, 30).move_to([-6.1, y + 0.23, 0], aligned_edge=LEFT)
                second = label(detail, 24, MUTED).move_to([-6.1, y - 0.25, 0], aligned_edge=LEFT)
                for m in (first, second):
                    if m.width > 12.6:
                        m.scale_to_fit_width(12.6).move_to([-6.1, m.get_y(), 0], aligned_edge=LEFT)
                self.play(Create(bar), FadeIn(first, second, shift=RIGHT * 0.2), run_time=0.8)
            self.mark_end()
