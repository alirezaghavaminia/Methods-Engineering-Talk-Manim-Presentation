"""Slide 8: from work orders to failure curves. All data is illustrative."""
from style import *
import numpy as np

CARD = "#181D26"
WEAR, FIT, DRY = "#FC6255", "#C792EA", "#F4A340"
MODE = {"W": ("faces worn", WEAR), "F": ("fitted wrongly", FIT), "D": ("ran dry", DRY),
        "P": ("replaced while still working", MUTED), "?": ('"pump repaired"', "#5A6270")}
# one seal position, 12 years: (months in service, why it came out)
LIVES = [(2, "F"), (26, "W"), (11, "D"), (24, "W"), (15, "?"), (1, "F"), (30, "D"), (27, "W"), (8, "P")]

# illustrative fleet records: failures in each 6-month age band, out of 100 seals
FLEET = {"W": [2, 2, 4, 12, 36, 30], "F": [18, 5, 4, 4, 3, 3], "D": [10, 9, 8, 7, 7, 6]}


def hazard(counts):
    running, out = 100, []
    for c in counts:
        out.append(c / running)
        running -= c
    return out


def bars(key, w, h, top=0.75):
    """Axes, bars and curve of 'chance of failing' by age band."""
    colour = MODE[key][1]
    ax = VMobject().set_points_as_corners([[0, h, 0], [0, 0, 0], [w, 0, 0]]).set_stroke(MUTED, 2)
    step = w / 6
    rects, tops = VGroup(), []
    for i, v in enumerate(hazard(FLEET[key])):
        r = Rectangle(width=step * 0.78, height=h * v / top, stroke_width=0, fill_color=colour,
                      fill_opacity=0.45)
        r.move_to([step * (i + 0.5), 0, 0], aligned_edge=DOWN)
        rects.add(r)
        tops.append(r.get_top())
    line = VMobject().set_points_smoothly(tops).set_stroke(colour, 5)
    return VGroup(ax, rects, line)


class S08_Records(MarkedSlide):
    def clear_all(self):
        self.play(*[FadeOut(m) for m in self.mobjects if m is not self.end_dot])

    def construct(self):
        X = lambda month: -6 + month / 12
        y0 = -0.4
        # 1: the timeline
        self.next_slide(notes="(1 min) Where do the curves come from? From ordinary records. Here are twelve "
                              "years on one part: the mechanical seal of P-101A. Every mark is a work order "
                              "where the seal came out. The data is illustrative.")
        title = headline("Where do these curves come from?")
        sub = label("P-101A mechanical seal: 12 years of work orders", 28, MUTED).shift(UP * 1.7)
        axis = Line([X(0), y0, 0], [X(144), y0, 0], color=MUTED, stroke_width=3)
        years = VGroup()
        for i in range(13):
            tick = Line(UP * 0.08, DOWN * 0.08, color=MUTED).move_to([X(12 * i), y0, 0])
            years.add(tick, label(str(i), 18, MUTED).next_to(tick, DOWN, buff=0.1))
        unit = label("years", 20, MUTED).next_to(years, DOWN, buff=0.15)
        ends = np.cumsum([m for m, _ in LIVES])
        marks = VGroup(*[Triangle(color=INK, fill_color=INK, fill_opacity=1).scale(0.14).rotate(PI)
                         .move_to([X(e), y0 + 0.28, 0]) for e in ends])
        self.play(*draw_title(title))
        self.play(FadeIn(sub), Create(axis), FadeIn(years, unit))
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.5) for m in marks], lag_ratio=0.35), run_time=3)
        self.mark_end()

        # 2: two work orders
        self.next_slide(notes="(1 min) Open two of these work orders. One tells us what happened. "
                              "The other tells us only that somebody did something.")

        def order(text, colour, x, mark):
            words = label(text, 24, align=LEFT)
            box = RoundedRectangle(width=words.width + 0.5, height=words.height + 0.45, corner_radius=0.1,
                                   stroke_color=colour, fill_color=CARD, fill_opacity=1)
            card = VGroup(box, words).move_to([x, -2.4, 0])
            link = Line(box.get_top(), [mark.get_x(), y0 - 0.55, 0], color=colour, stroke_width=2)
            return VGroup(link, card)

        good = order("Seal faces worn through.\nIn service: 26 months.", GOOD, -3.6, marks[1])
        bad = order("Pump repaired.", BAD, 2.0, marks[4])
        self.play(FadeIn(good, shift=UP * 0.2))
        self.play(FadeIn(bad, shift=UP * 0.2))
        self.mark_end()

        # 3: sort by failure mode
        self.next_slide(notes="(1 min) Sort each record by failure mode. Three modes here. Grey means "
                              "the seal was changed while still working. Dark means we cannot tell.")
        legend = VGroup(*[VGroup(Square(0.18, stroke_width=0, fill_color=c, fill_opacity=1),
                                 label(n, 22)).arrange(RIGHT, buff=0.12) for n, c in MODE.values()]
                        ).arrange(RIGHT, buff=0.5).shift(UP * 1.8)
        self.play(FadeOut(good, bad, sub))
        self.play(FadeIn(legend))
        self.play(LaggedStart(*[m.animate.set_color(MODE[c][1]) for m, (_, c) in zip(marks, LIVES)],
                              lag_ratio=0.2), run_time=2)
        self.mark_end()

        # 4: cut into lives
        self.next_slide(notes="(1 min) Cut the line at every mark. Each piece is one life: from fitting "
                              "a seal to taking it out.")
        start = np.concatenate([[0], ends[:-1]])
        chunks = VGroup()
        for s, (m, c), e, mark in zip(start, LIVES, ends, marks):
            seg = Line([X(s) + 0.03, y0, 0], [X(e) - 0.03, y0, 0], color=MODE[c][1], stroke_width=10)
            chunks.add(VGroup(seg, mark))
        self.play(*[Create(ch[0]) for ch in chunks], run_time=1.5)
        self.play(FadeOut(axis, years, unit),
                  *[ch.animate.shift(UP * (0.35 if i % 2 else -0.35)) for i, ch in enumerate(chunks)])
        self.mark_end()

        # 5: overlay on age
        self.next_slide(notes="(1.5 min) Now forget the calendar. Slide every life back so it starts at "
                              "age zero. The 'pump repaired' life cannot be used: we do not know which "
                              "mode it belongs to.")
        ax0, per = -5.0, 10 / 30
        order_keys = ["W", "F", "D", "P"]
        rows = sorted([i for i, (_, c) in enumerate(LIVES) if c != "?"],
                      key=lambda i: order_keys.index(LIVES[i][1]))
        age_axis = Line([ax0, -2.9, 0], [ax0 + 10, -2.9, 0], color=MUTED, stroke_width=3)
        ticks = VGroup()
        for m in range(0, 31, 6):
            tick = Line(UP * 0.08, DOWN * 0.08, color=MUTED).move_to([ax0 + m * per, -2.9, 0])
            ticks.add(tick, label(str(m), 18, MUTED).next_to(tick, DOWN, buff=0.1))
        age_unit = label("age of the seal, months", 20, MUTED).next_to(ticks, DOWN, buff=0.12)
        moves, row_y, previous = [], 1.1, None
        for i in rows:
            m, c = LIVES[i]
            row_y -= 0.36 if previous in (None, c) else 0.5
            previous = c
            seg = Line([ax0, row_y, 0], [ax0 + m * per, row_y, 0], color=MODE[c][1], stroke_width=10)
            moves += [Transform(chunks[i][0], seg),
                      chunks[i][1].animate.scale(0.8).move_to([ax0 + m * per + 0.2, row_y, 0])]
        unknown = chunks[LIVES.index((15, "?"))]
        self.play(FadeOut(unknown, shift=DOWN))
        self.play(*moves, Create(age_axis), FadeIn(ticks, age_unit), run_time=2.5)
        self.mark_end()

        # 6: more records
        self.next_slide(notes="(1 min) Nine lives are far too few to draw a curve. Add the same seal in "
                              "the same service on other pumps, over more years. Say 100 lives per mode.")
        self.clear_all()
        title = headline("Add more lives: identical seals, same service")
        self.play(*draw_title(title))
        rng = np.random.default_rng(3)
        lanes = {}
        for key, y in zip("WFD", (1.2, -0.4, -2.0)):
            dots = VGroup()
            for band, count in enumerate(FLEET[key]):
                for _ in range(count):
                    age = (band + rng.uniform(0.05, 0.95)) * 6
                    dots.add(Dot([-3.8 + age * 9.6 / 36, y + rng.uniform(-0.42, 0.42), 0],
                                 radius=0.04, color=MODE[key][1]))
            lanes[key] = VGroup(label(MODE[key][0], 24, MODE[key][1]).move_to([-5.5, y, 0]), dots)
        ticks = VGroup(*[label(str(m), 18, MUTED).move_to([-3.8 + m * 9.6 / 36, -2.9, 0])
                         for m in range(0, 37, 6)])
        unit = label("age at failure, months", 20, MUTED).move_to([1, -3.35, 0])
        note = label("one dot = one failure", 20, MUTED).move_to([4.9, 2.1, 0])
        self.play(FadeIn(ticks, unit, note))
        for key in "WFD":
            self.play(FadeIn(lanes[key][0]), LaggedStart(*[FadeIn(d, scale=3) for d in lanes[key][1]],
                                                         lag_ratio=0.02), run_time=1.5)
        self.mark_end()

        # 7: count by age band
        self.next_slide(notes="(2 min) Take one mode: worn faces. In each six-month band, divide the number "
                              "that failed by the number still running when the band began. That is the "
                              "chance of failing at that age. Do the example aloud.")
        self.clear_all()
        title = headline("Count, band by band: faces worn")
        origin = np.array([-5.0, -2.5, 0])
        w, h = 10.0, 4.2
        plot = bars("W", w, h).shift(origin)
        ax, rects, line = plot
        names = VGroup(*[label(f"{6 * i}-{6 * i + 6}", 20, MUTED).move_to(origin + [w / 6 * (i + 0.5), -0.3, 0])
                         for i in range(6)])
        unit = label("age, months", 20, MUTED).move_to(origin + [w / 2, -0.75, 0])
        ylab = label("chance of failing", 22, MUTED).rotate(PI / 2).next_to(ax, LEFT, buff=0.2)
        values = VGroup(*[label(f"{round(v * 100)}%", 24).next_to(r, UP, buff=0.1)
                          for v, r in zip(hazard(FLEET["W"]), rects)])
        self.play(*draw_title(title))
        self.play(Create(ax), FadeIn(names, unit, ylab))
        for r, v in zip(rects, values):
            self.play(GrowFromEdge(r, DOWN), FadeIn(v), run_time=0.6)
        example = label("At 24 months, 80 seals were still running.\n36 failed by 30 months: 36 / 80 = 45%",
                        28, GOLD).move_to([-1.4, 1.3, 0])
        self.play(FadeIn(example))
        self.play(Indicate(rects[4], color=GOLD))
        self.mark_end()

        # 8: the curve appears
        self.next_slide(notes="(0.5 min) Join the tops. This is pattern B, wear-out.")
        found = label("Pattern B: wear-out", 32, WEAR).move_to([-2.4, 0.2, 0])
        values.set_z_index(3)
        self.play(Create(line), run_time=2)
        self.play(FadeIn(found, shift=UP * 0.2))
        self.mark_end()

        # 9: three modes, three curves
        self.next_slide(notes="(1.5 min) Do the same for the other two. One part, three failure modes, "
                              "three different curves, and three different actions.")
        self.clear_all()
        title = headline("One part. Three failure modes. Three curves.")
        self.play(*draw_title(title))
        info = [("W", "B: wear-out", "Replace on age,\nor monitor"),
                ("F", "F: early failures", "Improve fitting and\ncommissioning"),
                ("D", "E: same at any age", "Protect against\ndry running")]
        for i, (key, pattern, action) in enumerate(info):
            x = -4.6 + 4.6 * i
            colour = MODE[key][1]
            small = bars(key, 3.6, 2.2).shift([x - 1.8, -0.9, 0])
            text = VGroup(label(MODE[key][0], 30, colour).move_to([x, 2.0, 0]),
                          label(pattern, 26).move_to([x, -1.35, 0]),
                          label(action, 24, GOOD).move_to([x, -2.4, 0]))
            self.play(FadeIn(text[0], small[0]), *[GrowFromEdge(r, DOWN) for r in small[1]])
            self.play(Create(small[2]), FadeIn(text[1:]))
        self.mark_end()

        # 10: what makes it honest
        self.next_slide(notes="(1.5 min) Three traps. First, seals removed while still working must be "
                              "counted as survivors up to that age; drop them and the part looks worse than "
                              "it is. Second, count running time: a standby pump ages little while idle, "
                              "though it can still deteriorate. Third, a few failures cannot fix a shape. "
                              "A reliability engineer would fit a Weibull curve and state the uncertainty.")
        self.clear_all()
        title = headline("To get an honest curve")
        rules = VGroup(
            label("Count the seals that did not fail: they survived to that age.", 30),
            label("Measure age in running hours, not calendar time.", 30),
            label("One curve for one failure mode, in one kind of service.", 30),
            label("Few failures give a weak curve. Say how sure we are.", 30),
        ).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        self.play(*draw_title(title))
        for rule in rules:
            self.play(FadeIn(rule, shift=RIGHT * 0.3))
        self.mark_end()

        # 11: the ask
        self.next_slide(notes="(1 min) This is the ask to everyone who touches a work order. Five items, "
                              "a minute to record. 'Pump repaired' gives none of them.")
        self.clear_all()
        title = headline("No record, no curve", color=GOLD)
        fields = ["Which part", "How it failed", "Why, if known", "Running hours", "Failed, or still working"]
        boxes = VGroup()
        for f in fields:
            words = label(f, 30)
            box = RoundedRectangle(width=6.4, height=0.75, corner_radius=0.1, stroke_color=GOOD,
                                   fill_color=CARD, fill_opacity=1)
            boxes.add(VGroup(box, words))
        boxes.arrange(DOWN, buff=0.18).shift(DOWN * 0.3)
        last = label('"Pump repaired" tells us none of these.', 28, BAD).to_edge(DOWN, buff=0.35)
        self.play(*draw_title(title))
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in boxes], lag_ratio=0.3), run_time=2.5)
        self.play(FadeIn(last))
        self.mark_end()
