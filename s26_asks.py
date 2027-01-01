"""What we ask of each group, and how we will know it works."""
from style import *

PLEDGES = [("Production", "A postponed test run gets a new date and an owner.", FLOW),
           ("Maintenance", "No work order closes without a failure cause.", "#C792EA"),
           ("Planning", "A CM warning is planned with its parts, or escalated.", "#F4A340"),
           ("CMMS", "Overdue protective tasks raise an alert.", "#3D7DD8"),
           ("Condition Monitoring", "Every warning states how long we have.", GOLD),
           ("HSE", "We confirm which failures can harm people or the environment.", BAD),
           ("Methods", "Everyone who gives data hears what it changed.", GOOD)]
MEASURES = [("Overdue protective tasks", -1), ("Repeat failures on bad actors", -1),
            ("Mean time between failures", 1), ("Mean time to repair", -1),
            ("Work orders closed with a cause", 1)]


class S26_Asks(MarkedSlide):
    def construct(self):
        self.next_slide(notes="(2 min) One pledge each. These are proposals: agree each with the head of "
                              "the department before showing it. Read Methods last, so we promise "
                              "something back.")
        title = headline("One pledge from each of us")
        rows = VGroup()
        for i, (who, what, colour) in enumerate(PLEDGES):
            y = 2.0 - i * 0.76
            rows.add(VGroup(card(who, 3.5, colour, 25, 0.64).move_to([-5.0, y, 0]),
                            label(what, 26).move_to([-2.9, y, 0], aligned_edge=LEFT)))
        self.play(*draw_title(title))
        for row in rows:
            self.play(FadeIn(row[0], shift=RIGHT * 0.4), Write(row[1]), run_time=1.1)
        self.mark_end()

        self.next_slide(notes="(1.5 min) Measure a baseline before we start, or we cannot show a change. "
                              "Look at these every month.")
        title = self.new_page("How we will know it works", title)
        items = VGroup()
        for i, (name, way) in enumerate(MEASURES):
            y = 1.7 - i * 0.95
            colour = GOOD
            arrow = Arrow([0, -0.35 * way, 0], [0, 0.35 * way, 0], buff=0, color=colour,
                          max_tip_length_to_length_ratio=0.4).move_to([3.9, y, 0])
            items.add(VGroup(card(name, 7.6, MUTED, 28, 0.75).move_to([-1.0, y, 0]), arrow,
                             label("up" if way > 0 else "down", 26, colour).move_to([4.8, y, 0])))
        for item in items:
            self.play(FadeIn(item[0]), GrowArrow(item[1]), FadeIn(item[2]), run_time=0.7)
        self.mark_end()
