"""The P-101 RealityChart, shared by slides 9 and 10."""
from style import *
import numpy as np
import textwrap

CARD = "#181D26"
EDGE = "#8E96A3"
KINDS = {"effect": ("Primary Effect", "#1B6FD0"), "action": ("Action", "#C9323A"),
         "condition": ("Condition", "#2E7D32")}
W, H = 3.2, 1.6
COL, ROW = 4.9, 1.75

# key: (parent, column, row, kind, cause, evidence, end of the path)
NODES = {
    "top":     (None, 0, 5.0, "effect", "Lean amine flow lost", "DCS trend", None),
    "a":       ("top", 1, 2.8, "action", "P-101A seized", "Strip-down report", None),
    "run":     ("a", 2, 1.2, "action", "P-101A kept running", "Run log", None),
    "duty":    ("run", 3, 0, "action", "Shift left P-101A on duty", "Shift log", "more"),
    "norep":   ("run", 3, 2, "condition", "Repair not done", "Open work order", None),
    "low":     ("norep", 4, 1.5, "action", "Repair rated low priority", "Work order, Day -40", None),
    "rule":    ("low", 5, 1, "condition", "Priority rule ignores standby health", "Priority procedure", "more"),
    "noest":   ("low", 5, 2, "condition", "CM gave no time-left estimate", "CM reports", "more"),
    "spare":   ("norep", 4, 3, "condition", "No spare isolator", "Stores record", "more"),
    "dam":     ("a", 2, 5.0, "condition", "Bearing badly damaged", "Failed part", None),
    "enter":   ("dam", 3, 4.5, "action", "Water entered the oil", "Lab report, Day -25", None),
    "spray":   ("enter", 4, 4, "action", "Hose sprayed the housing", "Operator statement", "more"),
    "worn":    ("enter", 4, 5, "condition", "Bearing isolator worn", "Removed part", "more"),
    "stay":    ("dam", 3, 6.5, "condition", "Water source not removed", "Spraying continued", None),
    "change":  ("stay", 4, 6, "action", "Only the oil was changed", "Work order, Day -25", "stop"),
    "follow":  ("stay", 4, 7, "condition", "No rule to trace water source", "Lab procedure", "more"),
    "b":       ("top", 1, 9.0, "condition", "P-101B not available", "Shift log", None),
    "starter": ("b", 2, 8, "action", "Motor starter failed", "Electrical test", "more"),
    "hidden":  ("b", 2, 10, "condition", "Starter fault stayed hidden", "No report before 02:10", None),
    "postp":   ("hidden", 3, 9, "action", "Weekly test postponed", "Test log, Day -35", None),
    "busy":    ("postp", 4, 8.5, "condition", "Unit was busy", "Shift log", "stop"),
    "belief":  ("postp", 4, 9.5, "condition", "Belief: changeovers cause trips", "Operator interviews", "more"),
    "noind":   ("hidden", 3, 10.6, "condition", "No indication of starter health", "Panel drawing", "more"),
    "alert":   ("hidden", 3, 11.6, "condition", "No overdue-test alert", "CMMS settings", "more"),
}


def pos(key):
    _, col, row, *_ = NODES[key]
    return np.array([col * COL, -row * ROW, 0])


def text(t, size, colour=INK, **kw):
    return label(t, size, colour, sans=True, **kw)


def card(key):
    _, _, _, kind, cause, evidence, _ = NODES[key]
    name, colour = KINDS[kind]
    box = Rectangle(width=W, height=H, stroke_color=colour, stroke_width=3, fill_color=CARD, fill_opacity=1)
    bar = Rectangle(width=W, height=0.38, stroke_width=0, fill_color=colour, fill_opacity=1).align_to(box, UP)
    head = text(name, 20, WHITE).move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.12)
    body = text(textwrap.fill(cause, 22), 21, align=LEFT)
    if body.width > W - 0.2:
        body.scale_to_fit_width(W - 0.2)
    body.move_to(box).shift(UP * 0.02).align_to(box, LEFT).shift(RIGHT * 0.12)
    pill = RoundedRectangle(width=W - 0.3, height=0.34, corner_radius=0.16, stroke_color=EDGE,
                            stroke_width=1.5, fill_color="#2A313D", fill_opacity=1)
    pill.align_to(box, DOWN).shift(UP * 0.1)
    tick = Square(0.17, stroke_width=0, fill_color=GOLD, fill_opacity=1)
    tick.move_to(pill).align_to(pill, LEFT).shift(RIGHT * 0.14)
    proof = text(evidence, 16).next_to(tick, RIGHT, buff=0.1)
    return VGroup(box, bar, head, body, pill, tick, proof).shift(pos(key))


def rule_line(points):
    return VMobject().set_points_as_corners([np.array(p) for p in points]).set_stroke(EDGE, 2.5)


def caused_by(start):
    line = rule_line([start, start + RIGHT * 0.25])
    box = Rectangle(width=0.72, height=0.55, stroke_color=EDGE, stroke_width=1.5,
                    fill_color=CARD, fill_opacity=1).next_to(line, RIGHT, buff=0)
    return VGroup(line, box, text("Caused\nBy", 14).move_to(box))


def wire(key):
    start = pos(NODES[key][0]) + RIGHT * (W / 2 + 0.97)
    end = pos(key) + LEFT * W / 2
    mid = start[0] + 0.35
    return rule_line([start, [mid, start[1], 0], [mid, end[1], 0], end])


def ending(key):
    by = caused_by(pos(key) + RIGHT * W / 2)
    line = rule_line([by.get_right(), by.get_right() + RIGHT * 0.3])
    stop = NODES[key][6] == "stop"
    if stop:
        sign = RegularPolygon(8, color="#FF8A8A", fill_color="#C9323A", fill_opacity=1,
                              stroke_width=2).scale(0.34).rotate(PI / 8)
        mark, note = text("STOP", 14, WHITE), "Desired\ncondition"
    else:
        sign = Triangle(color=GOLD, fill_color=GOLD, fill_opacity=1, stroke_width=2).scale(0.4)
        mark, note = text("?", 24, BG), "More info\nneeded"
    sign.next_to(line, RIGHT, buff=0)
    mark.move_to(sign.get_center() if stop else sign.get_center_of_mass())
    return VGroup(by, line, sign, mark, text(note, 14).next_to(sign, RIGHT, buff=0.1))


class ChartSlide(MarkedSlide):
    """A MarkedSlide with a RealityChart and a simple moving 'camera'."""

    def build_chart(self):
        self.world = {}
        for k, node in NODES.items():
            self.world[k] = card(k)
            if node[0]:
                self.world["wire " + k] = wire(k)
                self.world.setdefault("stub " + node[0], caused_by(pos(node[0]) + RIGHT * W / 2))
            if node[6]:
                self.world["end " + k] = ending(k)
        self.shown = {}
        self.view = [1.0, ORIGIN]

    def place(self, name):
        s, c = self.view
        return self.world[name].copy().shift(-c).scale(s, about_point=ORIGIN, scale_stroke=True
                                                       ).shift(DOWN * 0.45)

    def aim(self, keys):
        pts = np.array([pos(k) for k in keys])
        lo = pts.min(axis=0) - [W / 2, H / 2, 0]
        hi = pts.max(axis=0) + [W / 2, H / 2, 0]
        for k in keys:
            if NODES[k][6]:
                hi[0] = max(hi[0], pos(k)[0] + W / 2 + 2.9)
        self.view = [min(13.4 / (hi[0] - lo[0]), 6.0 / (hi[1] - lo[1]), 1.2), (lo + hi) / 2]

    def look_at(self, keys):
        self.aim(keys)
        if self.shown:
            self.play(*[Transform(m, self.place(n)) for n, m in self.shown.items()], run_time=1.5)

    def add_part(self, name, animation):
        if name not in self.shown:
            self.shown[name] = self.place(name)
            self.play(animation(self.shown[name]), run_time=0.4)

    def reveal(self, keys):
        for k in keys:
            parent = NODES[k][0]
            if parent:
                self.add_part("stub " + parent, FadeIn)
                self.add_part("wire " + k, Create)
            self.add_part(k, FadeIn)
            if NODES[k][6]:
                self.add_part("end " + k, FadeIn)

    def whole_chart(self):
        """Everything at once, not yet on screen."""
        self.aim(list(NODES))
        self.shown = {n: self.place(n) for n in self.world}
        return VGroup(*self.shown.values())

    def rings(self, keys):
        return VGroup(*[SurroundingRectangle(self.shown[k], color=GOLD, buff=0.05, stroke_width=5)
                        for k in keys])
