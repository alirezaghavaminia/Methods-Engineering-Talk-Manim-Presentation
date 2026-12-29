from style import *
import numpy as np
import textwrap

INKD = "#111111"
KINDS = {"effect": ("Primary Effect", "#0A6FE0", WHITE), "action": ("Action", "#EC1C24", WHITE),
         "condition": ("Condition", "#008000", WHITE)}
W, H = 3.2, 1.6
COL, ROW = 5.1, 1.85

# key: (parent, column, row, kind, cause, evidence, end of the path)
NODES = {
    "top":     (None, 0, 3.6, "effect", "Lean amine flow lost", "DCS trend", None),
    "a":       ("top", 1, 1.6, "action", "P-101A seized", "Inspection", None),
    "kept":    ("a", 2, 0.5, "action", "A kept in service while failing", "Run hours, work order", None),
    "prio":    ("kept", 3, 0, "action", "Repair given low priority", "Work order, Day -40", "more"),
    "spare":   ("kept", 3, 1, "condition", "No spare isolator", "Stores record", "more"),
    "bearing": ("a", 2, 2.7, "condition", "Bearing damaged", "Failed part, vibration", None),
    "turn":    ("bearing", 3, 2, "action", "Shaft turning under load", "Motor current", "stop"),
    "water":   ("bearing", 3, 3.5, "condition", "Water in the oil", "Lab report, Day -25", None),
    "spray":   ("water", 4, 3, "action", "Hose sprayed the housing", "Operator statement", "more"),
    "worn":    ("water", 4, 4, "condition", "Isolator worn", "Removed part", "more"),
    "b":       ("top", 1, 5.6, "condition", "P-101B did not start", "Shift log", None),
    "start":   ("b", 2, 5, "action", "Operator switched on P-101B", "Shift log", "stop"),
    "starter": ("b", 2, 6, "condition", "Starter already failed", "Electrical test", "more"),
    "hidden":  ("b", 2, 7.5, "condition", "Fault not found before 02:10", "Test records", None),
    "postp":   ("hidden", 3, 7, "action", "Test run postponed", "Test log, Day -35", "more"),
    "alert":   ("hidden", 3, 8, "condition", "No overdue alert", "CMMS settings", "more"),
}
ACT_HERE = ["prio", "spare", "spray", "worn", "postp", "alert"]


def pos(key):
    _, col, row, *_ = NODES[key]
    return np.array([col * COL, -row * ROW, 0])


def text(t, size, colour=INKD, **kw):
    return label(t, size, colour, sans=True, **kw)


def card(key):
    _, _, _, kind, cause, evidence, _ = NODES[key]
    name, colour, ink = KINDS[kind]
    box = Rectangle(width=W, height=H, stroke_color=INKD, stroke_width=2, fill_color=WHITE, fill_opacity=1)
    bar = Rectangle(width=W, height=0.38, stroke_width=0, fill_color=colour, fill_opacity=1)
    bar.align_to(box, UP)
    head = text(name, 20, ink).move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.12)
    body = text(textwrap.fill(cause, 22), 21, align=LEFT)
    if body.width > W - 0.2:
        body.scale_to_fit_width(W - 0.2)
    body.move_to(box).shift(UP * 0.04).align_to(box, LEFT).shift(RIGHT * 0.12)
    pill = RoundedRectangle(width=W - 0.3, height=0.34, corner_radius=0.16, stroke_color="#555555",
                            stroke_width=1.5, fill_color="#E2E2E2", fill_opacity=1)
    pill.align_to(box, DOWN).shift(UP * 0.1)
    tick = Square(0.17, stroke_color=INKD, stroke_width=1, fill_color="#FFEB00", fill_opacity=1)
    tick.move_to(pill).align_to(pill, LEFT).shift(RIGHT * 0.14)
    proof = text(evidence, 16).next_to(tick, RIGHT, buff=0.1)
    return VGroup(box, bar, head, body, pill, tick, proof).shift(pos(key))


def rule(points):
    return VMobject().set_points_as_corners([np.array(p) for p in points]).set_stroke("#444444", 2.5)


def caused_by(start):
    """The short line and the 'Caused By' box to the right of a card."""
    line = rule([start, start + RIGHT * 0.25])
    box = Rectangle(width=0.72, height=0.55, stroke_color=INKD, stroke_width=1.5,
                    fill_color=WHITE, fill_opacity=1).next_to(line, RIGHT, buff=0)
    words = text("Caused\nBy", 14).move_to(box)
    return VGroup(line, box, words)


def stub(key):                      # belongs to a parent card
    return caused_by(pos(key) + RIGHT * W / 2)


def wire(key):                      # from the parent's 'Caused By' to this card
    start = pos(NODES[key][0]) + RIGHT * (W / 2 + 0.97)
    end = pos(key) + LEFT * W / 2
    mid = start[0] + 0.4
    return rule([start, [mid, start[1], 0], [mid, end[1], 0], end])


def ending(key):
    """STOP sign, or the yellow 'more information needed' triangle."""
    by = caused_by(pos(key) + RIGHT * W / 2)
    start = by.get_right()
    line = rule([start, start + RIGHT * 0.3])
    if NODES[key][6] == "stop":
        sign = RegularPolygon(8, color="#B00000", fill_color="#F0545C", fill_opacity=1,
                              stroke_width=2).scale(0.34).rotate(PI / 8)
        mark, note = text("STOP", 14, WHITE), "Desired\ncondition"
    else:
        sign = Triangle(color=INKD, fill_color="#FFEB00", fill_opacity=1, stroke_width=2).scale(0.4)
        mark, note = text("?", 24), "More info\nneeded"
    sign.next_to(line, RIGHT, buff=0)
    mark.move_to(sign.get_center() if NODES[key][6] == "stop" else sign.get_center_of_mass())
    words = text(note, 14).next_to(sign, RIGHT, buff=0.1)
    return VGroup(by, line, sign, mark, words)


class S05_RealityChart(MarkedSlide):
    def construct(self):
        world = {}
        for k, node in NODES.items():
            world[k] = card(k)
            if node[0]:
                world["wire " + k] = wire(k)
                world.setdefault("stub " + node[0], stub(node[0]))
            if node[6]:
                world["end " + k] = ending(k)
        shown = {}                          # name -> what is on screen
        view = [1.0, ORIGIN]                # scale, world point at screen centre

        def place(name):
            s, c = view
            return world[name].copy().shift(-c).scale(s, about_point=ORIGIN, scale_stroke=True
                                                      ).shift(DOWN * 0.45)

        def look_at(keys):
            """Move our 'camera' so that these cards fill the screen."""
            pts = np.array([pos(k) for k in keys])
            lo = pts.min(axis=0) - [W / 2, H / 2, 0]
            hi = pts.max(axis=0) + [W / 2, H / 2, 0]
            for k in keys:
                if NODES[k][6]:
                    hi[0] = max(hi[0], pos(k)[0] + W / 2 + 3.0)
            view[0] = min(13.4 / (hi[0] - lo[0]), 6.0 / (hi[1] - lo[1]), 1.2)
            view[1] = (lo + hi) / 2
            if shown:
                self.play(*[Transform(m, place(n)) for n, m in shown.items()], run_time=1.5)

        def add(name, animation):
            if name not in shown:
                shown[name] = place(name)
                self.play(animation(shown[name]), run_time=0.45)

        def reveal(keys):
            for k in keys:
                parent = NODES[k][0]
                if parent:
                    add("stub " + parent, FadeIn)
                    add("wire " + k, Create)
                add(k, FadeIn)
                if NODES[k][6]:
                    add("end " + k, FadeIn)

        paper = Rectangle(width=15, height=9, stroke_width=0, fill_color=WHITE, fill_opacity=1).set_z_index(-10)
        band = Rectangle(width=14.3, height=1.05, stroke_width=0, fill_color=WHITE, fill_opacity=1)
        band.to_edge(UP, buff=0).set_z_index(5)
        title = headline("RealityChart: P-101", color=INKD).set_z_index(6)
        caveat = text("Teaching case: the evidence is illustrative", 16, "#666666")
        caveat.to_corner(DL, buff=0.15).add_background_rectangle(color=WHITE, opacity=1, buff=0.05).set_z_index(6)

        def step(notes, frame, new):
            self.next_slide(notes=notes)
            look_at(frame)
            reveal(new)
            self.mark_end()

        self.next_slide(notes="Start with the primary effect, with no 'who'. It needs two causes: "
                              "A seized, and B did not start. With either pump working, we keep the flow.")
        self.play(FadeIn(paper, band))
        self.play(*draw_title(title))
        self.play(FadeIn(caveat))
        look_at(["top", "a", "b"])
        reveal(["top", "a", "b"])
        self.mark_end()

        step("Why did A seize? The bearing was damaged, and we kept running it.",
             ["a", "kept", "bearing"], ["kept", "bearing"])
        step("Why was it kept running? Low priority, and no spare.",
             ["kept", "prio", "spare"], ["prio", "spare"])
        step("Why was the bearing damaged? A turning shaft, and water in the oil.",
             ["bearing", "turn", "water"], ["turn", "water"])
        step("Water needed both: a spray AND a worn isolator. Why was it worn? We do not know: "
             "the last record says only Pump Repaired.",
             ["water", "spray", "worn"], ["spray", "worn"])
        step("Now the other branch. The operator asked B to start, the starter had already failed, "
             "and nobody had found the fault.",
             ["b", "start", "starter", "hidden"], ["start", "starter", "hidden"])
        step("The fault stayed hidden because the test was postponed and nothing reminded us.",
             ["hidden", "postp", "alert"], ["postp", "alert"])

        self.next_slide(notes="The whole chart. Let the room look in silence for four seconds.")
        look_at(list(NODES))
        self.wait(4)
        self.mark_end()

        self.next_slide(notes="One event, six places to act. A single chain of five whys would "
                              "have followed one path and missed the others.")
        rings = VGroup(*[SurroundingRectangle(shown[k], color="#FF8C00", buff=0.05, stroke_width=6)
                         for k in ACT_HERE])
        closing = headline("One event. Six places to act.", color=INKD).set_z_index(6)
        self.play(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.4), run_time=3)
        self.play(FadeOut(title))
        self.play(*draw_title(closing))
        self.mark_end()
