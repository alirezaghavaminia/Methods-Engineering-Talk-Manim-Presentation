from style import *
import numpy as np

XS = [-5.1, -1.7, 1.7, 5.1]
TOP, LOW = 0.9, -1.85
CARD = "#181D26"

# step: (title, owner, position)
STEPS = {
    1: ("Notice", "Production", (XS[0], TOP)),
    2: ("Diagnose", "CM", (XS[1], TOP)),
    3: ("Prioritise", "Production, Planning", (XS[2], TOP)),
    4: ("Plan", "Planning", (XS[3], TOP)),
    5: ("Execute", "Maintenance crews", (XS[3], LOW)),
    6: ("Record", "Crews, CMMS", (XS[2], LOW)),
    7: ("Analyse", "Methods: RCA, RCM", (XS[1], LOW)),
    8: ("Improve tasks", "Methods, CMMS", (XS[0], LOW)),
}

# the order of the story: step, when, what went wrong, colour, speaker notes
BREAKS = [
    (6, "Day -60", '"Pump Repaired"', BAD,
     "Sixty days out, the record says only Pump Repaired. No cause, so nothing to learn from."),
    (2, "Day -42 to -7", "no time-left estimate", GOLD,
     "CM did warn us. But the warning never said how long we had."),
    (3, "Day -40", "priority too low", BAD,
     "The priority followed today's flow, not the risk."),
    (1, "Day -35", "test run postponed", BAD,
     "The one check that could have found the dead standby was postponed."),
    (4, "Day -18", "no spare isolator", BAD,
     "The job waited for a part that was never listed as critical."),
    (5, "Day -18 to 02:10", "repair never done", BAD,
     "So the repair was never done."),
    (8, "Day -35 onwards", "no overdue alert", BAD,
     "One thing you did not see in the story: nothing alerted us that the test was overdue."),
]


def box(n):
    title, owner, (x, y) = STEPS[n]
    frame = RoundedRectangle(width=2.9, height=2.0, corner_radius=0.15, color=MUTED,
                             fill_color=CARD, fill_opacity=1).move_to([x, y, 0])
    head = label(f"{n}. {title}", 24).move_to([x, y + 0.65, 0])
    who = label(owner, 18, MUTED).move_to([x, y + 0.27, 0])
    return VGroup(frame, head, who)


def arrows():
    out = VGroup()
    for a in range(1, 9):
        b = a % 8 + 1
        p, q = [np.array([*STEPS[k][2], 0]) for k in (a, b)]
        way = normalize(q - p)
        half = 1.45 if abs(way[0]) > 0.5 else 1.0
        out.add(Arrow(p + way * half, q - way * half, buff=0.02, color=MUTED,
                      stroke_width=4, max_tip_length_to_length_ratio=0.35))
    return out


class S06_HandOffs(MarkedSlide):
    TIMES = [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1, 1]
    def construct(self):
        boxes = {n: box(n) for n in STEPS}
        links = arrows()
        title = headline("A failure is prevented only if every hand-off works", 32)
        sub = label("How work should flow", 22, MUTED).next_to(title, DOWN, buff=0.2)

        # Step 1: build the map
        self.next_slide(notes="This is how work is supposed to flow. Step 8 feeds step 1, "
                              "so weak information anywhere weakens the next cycle.")
        self.play(*draw_title(title))
        self.play(FadeIn(sub))
        for n in range(1, 9):
            self.play(FadeIn(boxes[n]), GrowArrow(links[n - 1]), run_time=0.45)
        self.mark_end()

        # One click for each broken hand-off
        for i, (n, when, what, colour, notes) in enumerate(BREAKS):
            self.next_slide(notes=notes)
            if i == 0:
                self.play(Transform(sub, label("What happened with P-101", 22, BAD).move_to(sub)))
            frame = boxes[n][0]
            x, y = STEPS[n][2]
            fault = label(what, 20, colour).move_to([x, y - 0.25, 0])
            date = label(when, 16, MUTED).move_to([x, y - 0.7, 0])
            self.play(frame.animate.set_stroke(colour, 6), run_time=0.6)
            self.play(pulse(boxes[n]),
                      FadeIn(fault, shift=UP * 0.2), FadeIn(date))
            self.mark_end()

        # Methods needs everything before it
        self.next_slide(notes="Methods analyses at step 7. It can only work with what steps 1 to 6 give it.")
        need = label("needs steps 1 to 6", 20, FLOW).move_to([XS[1], LOW - 0.25, 0])
        self.play(boxes[7][0].animate.set_stroke(FLOW, 6), FadeIn(need))
        for n in range(1, 7):
            spark = Dot(radius=0.12, color=FLOW).move_to(links[n - 1].get_start())
            self.play(spark.animate.move_to(links[n - 1].get_end()), run_time=0.35, rate_func=linear)
            self.remove(spark)
        self.mark_end()

        # The key line
        self.next_slide(notes="Say it slowly, then pause. We return to this map at the end.")
        self.play(*[FadeOut(m) for m in self.mobjects])
        first = label("The pump did not fail at 02:10.", 44)
        second = label("It failed in the hand-offs, over the previous 60 days.", 36, GOLD)
        VGroup(first, second).arrange(DOWN, buff=0.6)
        self.play(FadeIn(first))
        self.wait(1)
        self.play(FadeIn(second, shift=UP * 0.2))
        self.mark_end()
