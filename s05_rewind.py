from style import *
from isolator import show_pump, show_isolator
import numpy as np
import textwrap

CARD = "#181D26"


def health_colour(v):
    return GOOD if v > 0.6 else GOLD if v > 0.3 else BAD


def gauge(name, value, y, colour=None):
    """A small health bar for one pump."""
    tag = label(name, 20).move_to([3.6, y, 0])
    frame = Rectangle(width=2.0, height=0.22, color=MUTED, stroke_width=2).move_to([5.4, y, 0])
    fill = Rectangle(width=max(2.0 * value, 0.02), height=0.22, stroke_width=0,
                     fill_color=colour or health_colour(value), fill_opacity=1)
    fill.align_to(frame, LEFT).set_y(y)
    return VGroup(tag, fill, frame)


# ---- one simple drawing per moment ----
def lines(*pts, colour=INK, width=5):
    return VMobject().set_points_as_corners([np.array([x, y, 0]) for x, y in pts]).set_stroke(colour, width)


def work_order():
    sheet = RoundedRectangle(width=2.6, height=2.5, corner_radius=0.1, color=INK)
    rows = VGroup(*[lines((-0.7, y), (0.7, y), colour=MUTED) for y in (0.8, 0.45, 0.1)])
    text = label('"Pump Repaired"', 20, GOLD).move_to(DOWN * 0.5)
    return VGroup(sheet, rows, text)


def vibration():
    axes = lines((-1.6, 1.2), (-1.6, -1), (1.6, -1), colour=MUTED, width=3)
    xs = np.linspace(-1.5, 1.5, 140)
    wave = lines(*[(x, -0.2 + (0.08 + 0.09 * (x + 1.5) ** 2) * np.sin(22 * x)) for x in xs],
                 colour=GOLD, width=3)
    return VGroup(axes, wave)


def low_priority():
    rows = VGroup()
    for i, (txt, col) in enumerate([("HIGH", MUTED), ("MEDIUM", MUTED), ("LOW", GOLD)]):
        box = RoundedRectangle(width=2.4, height=0.6, corner_radius=0.1, color=col)
        rows.add(VGroup(box, label(txt, 24, col)).shift(DOWN * 0.8 * i))
    return rows.center()


def postponed_test():
    cal = VGroup(Rectangle(width=2.4, height=2.0, color=INK),
                 lines((-1.2, 0.5), (1.2, 0.5)),
                 label("TEST RUN  B", 22).move_to(UP * 0.75))
    cross = VGroup(lines((-0.7, 0.15), (0.7, -0.75), colour=BAD, width=8),
                   lines((-0.7, -0.75), (0.7, 0.15), colour=BAD, width=8))
    return VGroup(cal, cross)


def wash_down():
    hose = lines((-1.8, 1.0), (-1.0, 1.0), (-0.6, 0.7), colour=MUTED, width=14)
    spray = VGroup(*[DashedLine([-0.55, 0.65, 0], [0.5, y, 0], color=FLOW, dash_length=0.1)
                     for y in (0.3, -0.1, -0.5, -0.9)])
    housing = VGroup(Circle(radius=0.6, color=INK), Circle(radius=0.22, color=INK)).move_to([1.1, -0.4, 0])
    return VGroup(hose, spray, housing)


def oil_sample():
    def bottom(y_top):
        """The part of the round-bottomed tube below the level y_top."""
        r, cy = 0.47, -0.6
        a = np.arcsin((y_top - cy) / r)
        return [[r * np.cos(t), cy + r * np.sin(t), 0] for t in np.linspace(PI - a, TAU + a, 40)]

    water = Polygon(*bottom(-0.82), stroke_width=0, fill_color=FLOW, fill_opacity=1)
    oil_pts = [[-0.47, 0.4, 0]] + [[0.47 * np.cos(t), -0.6 + 0.47 * np.sin(t), 0]
                                   for t in np.linspace(PI, TAU, 40)] + [[0.47, 0.4, 0]]
    oil = Polygon(*oil_pts, stroke_width=0, fill_color="#8A6A2F", fill_opacity=1)
    glass = VGroup(lines((-0.5, 1.2), (-0.5, -0.6)), lines((0.5, -0.6), (0.5, 1.2)),
                   Arc(radius=0.5, start_angle=PI, angle=PI, color=INK, stroke_width=5).shift(DOWN * 0.6))
    tag = label("water", 22, FLOW).move_to([1.2, -0.9, 0])
    return VGroup(oil, water, glass, tag)


def empty_shelf():
    shelf = VGroup(*[lines((-1.6, y), (1.6, y)) for y in (0.8, -0.2, -1.2)],
                   lines((-1.6, 1.3), (-1.6, -1.2)), lines((1.6, 1.3), (1.6, -1.2)))
    parts = VGroup(*[Square(0.55, color=MUTED).move_to([x, y, 0])
                     for x, y in [(-1.0, 1.1), (0.1, 1.1), (1.0, 0.1), (-0.9, -0.9), (0.6, -0.9)]])
    missing = DashedVMobject(Circle(radius=0.34, color=BAD), num_dashes=16).move_to([-0.5, 0.2, 0])
    return VGroup(shelf, parts, missing)


def rising_trend():
    axes = lines((-1.6, 1.3), (-1.6, -1), (1.6, -1), colour=MUTED, width=3)
    trend = lines((-1.5, -0.8), (-0.8, -0.65), (-0.1, -0.45), (0.5, -0.05), (1.0, 0.5), (1.4, 1.2),
                  colour=BAD)
    q = label("How long left?", 24, GOLD).move_to([-0.3, 0.7, 0])
    return VGroup(axes, trend, q)


def dead_starter():
    box = RoundedRectangle(width=2.0, height=2.3, corner_radius=0.1, color=INK)
    title = label("B  STARTER", 20).move_to(UP * 0.8)
    contact = VGroup(lines((0, 0.45), (0, 0.1)), lines((0, 0.1), (0.4, -0.35), colour=BAD),
                     lines((0, -0.45), (0, -0.8)))
    lamp = Circle(radius=0.15, color=MUTED, fill_opacity=0.4).move_to([0.6, 0.4, 0])
    return VGroup(box, title, contact, lamp)


def both_down():
    pumps = VGroup()
    for name, col, x in (("A", BAD, -0.9), ("B", MUTED, 0.9)):
        pumps.add(VGroup(Circle(radius=0.6, color=col, stroke_width=6),
                         label(name, 36, col)).shift(RIGHT * x))
    return pumps


# date, event, who knows, why it seemed reasonable, drawing, health of A, day, notes
MOMENTS = [
    ("Day -60", 'A bearing job on P-101A is closed: "Pump Repaired".',
     "Maintenance, CMMS, Operations", "The pump was running again.", work_order, 1.0, -60,
     "Day minus 60, the day after the last repair. The work order is closed with two words. No cause is recorded."),
    ("Day -42", "Vibration starts to rise. CM raises a work order to repair the pump.",
     "Condition Monitoring", "The warning is given, so CM has done its job.", vibration, 0.8, -42,
     "Day minus 42. CM sees the first sign and raises a work order."),
    ("Day -40", "The work order gets a low priority.",
     "Planning, Production", "The pump still delivers full flow.", low_priority, 0.78, -40,
     "Two days later the work order is rated low. The pump still delivers full flow."),
    ("Day -35", "The weekly test run of P-101B is postponed.",
     "Shift crew", 'The unit is busy and the standby is "there". Operators believe most shutdowns happen during changeovers, so it is not "the right time".', postponed_test, 0.72, -35,
     "The standby test is postponed, with no new date and no alert. Many operators believe changeovers cause most shutdowns. It is a common misbelief."),
    ("Day -30", "A routine wash-down sprays the bearing housing.",
     "Operator", "It cools the equipment, and housekeeping is a good habit.", wash_down, 0.65, -30,
     "Wash-downs are routine; this is one example. The spray reaches the bearing housing of A."),
    ("Day -25", "The oil sample shows water. The oil is changed.",
     "Lab, CM", "Bad oil out, fresh oil in.", oil_sample, 0.55, -25,
     "The lab finds water. The oil is changed. Nobody asks where the water came from."),
    ("Day -18", "No spare bearing isolator. The job waits.",
     "Planning, Stores", "It was never listed as a critical spare.", empty_shelf, 0.45, -18,
     "The planner cannot find a spare bearing isolator, so the job waits."),
    ("Day -7", "Vibration is much higher, but no time estimate is given.",
     "CM, Planning", "The priority was already set.", rising_trend, 0.25, -7,
     "CM reports again. The report does not say how long is left."),
    ("Date unknown", "The motor starter of P-101B fails. No light, no alarm.",
     "Nobody", "There is nothing to notice.", dead_starter, 0.18, None,
     "Look at the gauge of B: still green. The pump is already dead, and nobody can see it."),
    ("02:10", "P-101A seizes. P-101B does not start.",
     "Everyone", "Now it is too late.", both_down, 0.0, 0,
     "And we are back at ten past two."),
]


def day_x(day):
    return interpolate(-5.5, 5.5, (day + 60) / 60)


def timeline():
    axis = Line([day_x(-60), -3.2, 0], [day_x(0), -3.2, 0], color=MUTED)
    ticks, names = VGroup(), VGroup()
    for d in range(-60, 1):
        big = d % 10 == 0
        ticks.add(Line(ORIGIN, UP * (0.2 if big else 0.08), color=INK if big else MUTED,
                       stroke_width=2).move_to([day_x(d), -3.2, 0], DOWN))
        if big:
            names.add(label(f"Day {d}" if d else "02:10", 18, MUTED).move_to([day_x(d), -3.45, 0]))
    return VGroup(axis, ticks, names)


def pointer(day):
    tri = Triangle(color=BAD, fill_opacity=1, stroke_width=0).rotate(PI).scale_to_fit_height(0.24)
    return tri.move_to([day_x(day), -2.83, 0])


TURN_M, TURN_H = 30, 5          # whole turns, so the hands finish on 02:10


class S05_Rewind(MarkedSlide):
    TIMES = [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1.5, 1, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5]
    def construct(self):
        # Step 1: wind the clock back 60 days
        centre = UP * 0.45
        face = Circle(radius=1.6, color=INK, stroke_width=5).shift(centre)
        ticks = VGroup(*[Line(1.38 * UP, 1.53 * UP, stroke_width=3).rotate(-i * TAU / 12, about_point=ORIGIN)
                         for i in range(12)]).shift(centre)
        p = ValueTracker(0)
        ease = rate_functions.ease_in_out_cubic

        def hand(turns, start, length, width):
            def draw():
                now = p.get_value()
                angle = start + TAU * turns * ease(now)
                sweep = TAU * turns * (ease(now) - ease(max(now - 0.012, 0)))
                sweep = min(sweep, 2.4)
                group = VGroup()
                for k in range(16, -1, -1):          # faint trailing copies = motion blur
                    if k and sweep < 0.03:
                        continue
                    group.add(Line(centre, centre + length * UP, stroke_width=width,
                                   stroke_opacity=1 if k == 0 else 0.3 * (1 - k / 17))
                              .rotate(angle - sweep * k / 16, about_point=centre))
                return group
            return always_redraw(draw)

        hour = hand(TURN_H, -TAU * (2 + 10 / 60) / 12, 0.85, 8)
        minute = hand(TURN_M, -TAU * 10 / 60, 1.3, 5)

        def counter():
            d = -round(60 * ease(p.get_value()))
            return label(f"Day {d}" if d else "02:10", 40, BAD).move_to(DOWN * 1.7)

        count = always_redraw(counter)
        line = timeline()
        marker = always_redraw(lambda: pointer(-60 * ease(p.get_value())))
        title = headline("Rewind: 60 days")

        self.next_slide(notes="Let us wind the clock back sixty days. Watch the same pumps, one moment at a time.")
        self.play(*draw_title(title))
        self.play(FadeIn(face, ticks, hour, minute, count, line, marker))
        self.wait(0.5)
        self.play(p.animate.set_value(1), run_time=6, rate_func=linear)
        self.mark_end()
        for m in (hour, minute, count, marker):
            m.clear_updaters()

        # Steps 2-11: one moment per click
        health_a = gauge("P-101A", 1.0, 3.4)
        health_b = gauge("P-101B", 1.0, 2.95)
        old = VGroup()
        resumed = False

        for i, (date, event, who, why, art, a, day, notes) in enumerate(MOMENTS):
            if not resumed:
                self.next_slide(notes=notes)
            resumed = False
            if i == 0:
                self.play(FadeOut(face, ticks, hour, minute, count, title))
                self.clear()
                self.add(line, marker)
                self.play(FadeIn(health_a, health_b))
            else:
                self.play(FadeOut(old, shift=LEFT * 0.5), run_time=0.5)

            heading = label(date, 44, BAD if date == "02:10" else INK).to_corner(UL, buff=0.5)
            drawing = art().move_to([-3.6, 0, 0])
            card = RoundedRectangle(width=7.0, height=4.4, corner_radius=0.2, stroke_width=0,
                                    fill_color=CARD, fill_opacity=1).move_to([2.6, 0, 0])
            def wrap(t, size, colour=INK):
                return label(textwrap.fill(t, 36), size, colour, align=LEFT)

            text = VGroup(
                wrap(event, 28),
                label("Who knows:  " + who, 24, FLOW),
                label("Why it seemed reasonable:", 20, MUTED),
                wrap(why, 24, GOLD),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
            if text.width > 6.4:
                text.scale_to_fit_width(6.4)
            text.move_to(card)
            old = VGroup(heading, drawing, card, text)

            if day is not None:          # the triangle moves first
                self.play(marker.animate.move_to(pointer(day)), run_time=1)
            self.play(FadeIn(heading), Create(drawing), run_time=1.2)
            self.play(FadeIn(card, text[0]))
            self.play(FadeIn(text[1:], shift=UP * 0.2))

            changes = [Transform(health_a, gauge("P-101A", a, 3.4))]
            if date == "02:10":
                changes.append(Transform(health_b, gauge("P-101B", 1.0, 2.95, MUTED)))
            self.play(*changes)
            self.mark_end()

            if art is wash_down:        # zoom in: how can water get into the oil?
                for show, note in (
                    (show_pump, "Where is the bearing isolator? It seals the shaft where it leaves the bearing housing. It is not the mechanical seal."),
                    (show_isolator, "A healthy isolator throws the water off. A worn one lets it through into the oil."),
                ):
                    self.next_slide(notes=note)
                    self.play(*[FadeOut(m) for m in self.mobjects])
                    show(self)
                    self.mark_end()
                self.next_slide(notes=MOMENTS[i + 1][-1])
                self.play(*[FadeOut(m) for m in self.mobjects])
                old = VGroup()
                self.play(FadeIn(health_a, health_b, line, marker))
                resumed = True

        # The two closing lines
        self.next_slide(notes="Pause. Let the room read it.")
        self.play(*[FadeOut(m) for m in self.mobjects])
        first = label("Nobody in this story did anything foolish.", 40)
        self.play(FadeIn(first))
        self.mark_end()

        self.next_slide(notes="Each person held one piece, and nobody held them all.")
        second = label("So how did it happen?", 40, GOLD).next_to(first, DOWN, buff=0.7)
        self.play(FadeIn(second, shift=UP * 0.3))
        self.mark_end()
