from style import *
import numpy as np
import textwrap

CARD = "#181D26"
ORANGE = "#FF9F43"
COLOURS = {"effect": BAD, "action": ORANGE, "condition": FLOW, "unknown": GOLD}
W, H = 3.1, 1.5

# key: (parent, x, level, kind, cause, evidence)
NODES = {
    "top":     (None, 0.0, 0, "effect", "Lean amine flow lost", "DCS trend, 02:10"),
    "a":       ("top", -6.0, 1, "condition", "P-101A seized", "Damaged bearing on inspection"),
    "b":       ("top", 6.0, 1, "condition", "P-101B did not start", "Shift log"),
    "kept":    ("a", -10.0, 2, "action", "A kept in service while failing", "Run hours, open work order"),
    "bearing": ("a", -3.4, 2, "condition", "Bearing damaged", "Vibration trend, failed part"),
    "prio":    ("kept", -11.7, 3, "action", "Repair given low priority", "Work order, Day -40"),
    "spare":   ("kept", -8.3, 3, "condition", "No spare isolator", "Stores record"),
    "turn":    ("bearing", -5.0, 3, "action", "Shaft turning under load", "Motor current"),
    "water":   ("bearing", -1.6, 3, "condition", "Water in the oil", "Lab report, Day -25"),
    "spray":   ("water", -3.3, 4, "action", "Hose sprayed the housing", "Operator interview"),
    "worn":    ("water", 0.1, 4, "condition", "Isolator worn", "Removed part"),
    "why":     ("worn", 0.1, 5, "unknown", "Why was it worn?  ?", 'Record says "Pump Repaired"'),
    "start":   ("b", 2.4, 2, "action", "Start switched on", "Shift log"),
    "starter": ("b", 5.8, 2, "condition", "Starter already failed", "Electrical test"),
    "hidden":  ("b", 10.2, 2, "condition", "Fault not found before 02:10", "No test since before Day -35"),
    "fault":   ("starter", 5.8, 3, "unknown", "Why did it fail?  ?", "Not yet examined"),
    "postp":   ("hidden", 9.2, 3, "action", "Test run postponed", "Test log, Day -35"),
    "alert":   ("hidden", 12.6, 3, "condition", "No overdue alert", "CMMS settings"),
}
ACT_HERE = ["prio", "spare", "spray", "worn", "postp", "alert"]


def world(key):
    _, x, level, *_ = NODES[key]
    return np.array([x, -2.3 * level, 0])


def make_node(key):
    _, _, _, kind, cause, evidence = NODES[key]
    frame = RoundedRectangle(width=W, height=H, corner_radius=0.14, color=COLOURS[kind],
                             fill_color=CARD, fill_opacity=1, stroke_width=5)
    head = VGroup(*[label(t, 24) for t in textwrap.wrap(cause, 20)]).arrange(DOWN, buff=0.08)
    proof = label(textwrap.fill(evidence, 30), 16, "#9CA3AF", slant=ITALIC, line_spacing=0.8)
    words = VGroup(head, proof).arrange(DOWN, buff=0.14)
    if words.width > W - 0.25:
        words.scale_to_fit_width(W - 0.25)
    return VGroup(frame, words).move_to(world(key))


def make_link(key):
    top = world(NODES[key][0]) + DOWN * H / 2
    low = world(key) + UP * H / 2
    mid = (top[1] + low[1]) / 2
    path = [top, [top[0], mid, 0], [low[0], mid, 0], low]
    return VMobject().set_points_as_corners([np.array(p) for p in path]).set_stroke(MUTED, 3)


class S05_RealityChart(MarkedSlide):
    def construct(self):
        base = {k: make_node(k) for k in NODES}
        wires = {k: make_link(k) for k in NODES if NODES[k][0]}
        shown, on_screen = [], {}
        view = [1.0, ORIGIN]                     # scale, world point at screen centre

        def place(mob):
            s, c = view
            return mob.copy().shift(-c).scale(s, about_point=ORIGIN).shift(DOWN * 0.35)

        def look_at(keys):
            """Move our 'camera' so that these nodes fill the screen."""
            pts = np.array([world(k) for k in keys])
            lo, hi = pts.min(axis=0), pts.max(axis=0)
            s = min(13.2 / (hi[0] - lo[0] + W), 5.8 / (hi[1] - lo[1] + H), 1.25)
            view[0], view[1] = s, (lo + hi) / 2
            moves = [Transform(on_screen[k], place(base[k])) for k in shown]
            moves += [Transform(on_screen["~" + k], place(wires[k])) for k in shown if k in wires]
            if moves:
                self.play(*moves, run_time=1.2)

        def reveal(*keys):
            for k in keys:
                anims = []
                if k in wires:
                    on_screen["~" + k] = place(wires[k])
                    anims.append(Create(on_screen["~" + k]))
                on_screen[k] = place(base[k])
                anims.append(FadeIn(on_screen[k], shift=DOWN * 0.15))
                self.play(*anims, run_time=0.8)
                shown.append(k)

        header = VGroup(Rectangle(width=14.3, height=0.95, stroke_width=0, fill_color=BG, fill_opacity=1))
        title = label("RealityChart: P-101", 30)
        key = VGroup(label("Action", 20, ORANGE), label("Condition", 20, FLOW),
                     label("Unknown ?", 20, GOLD)).arrange(RIGHT, buff=0.4)
        header.to_edge(UP, buff=0)
        title.move_to(header).to_edge(LEFT, buff=0.4)
        key.move_to(header).to_edge(RIGHT, buff=0.4)
        header.add(title, key).set_z_index(5)
        caveat = label("Teaching case: the evidence is illustrative", 16, MUTED).to_corner(DL, buff=0.2)
        caveat.set_z_index(5)

        def step(notes, frame_keys, *new):
            self.next_slide(notes=notes)
            look_at(frame_keys)
            reveal(*new)
            self.mark_end()

        # Step 1
        self.next_slide(notes="Start with the effect, with no 'who'. It needs two causes: A seized, "
                              "and B did not start. With either pump working, we keep the flow.")
        view[0], view[1] = 0.9, (world("top") + world("a") + world("top") + world("b")) / 4
        self.play(FadeIn(header, caveat))
        reveal("top", "a", "b")
        self.mark_end()

        step("Why did A seize? The bearing was damaged, and we kept running it.",
             ["a", "kept", "bearing"], "kept", "bearing")
        step("Why was it kept running? The priority was low, and there was no spare.",
             ["kept", "prio", "spare", "a"], "prio", "spare")
        step("Why was the bearing damaged? A turning shaft, and water in the oil.",
             ["bearing", "turn", "water"], "turn", "water")
        step("Water needed both: a spray AND a worn isolator. Why was it worn? We do not know, "
             "because the last record says only Pump Repaired.",
             ["water", "spray", "worn", "why"], "spray", "worn", "why")
        step("Now the other branch. Someone asked B to start, the starter had already failed, "
             "and nobody had found the fault.",
             ["b", "start", "hidden"], "start", "starter", "hidden")
        step("We do not yet know why the starter failed: that is an open question. It stayed "
             "hidden because the test was postponed and nothing reminded us.",
             ["hidden", "starter", "fault", "postp", "alert"], "fault", "postp", "alert")

        # The whole picture
        self.next_slide(notes="The whole chart. Let the room look in silence for four seconds.")
        look_at(list(NODES))
        self.wait(4)
        self.mark_end()

        # Places to act
        self.next_slide(notes="One event, six places to act. A single chain of five whys would "
                              "have followed one path and missed the others.")
        rings = VGroup(*[SurroundingRectangle(on_screen[k], color=GOOD, buff=0.08, stroke_width=6,
                                              corner_radius=0.1) for k in ACT_HERE])
        self.play(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.4), run_time=3)
        line = label("One event. Six places to act.", 30, GOOD)
        line.move_to(title).align_to(title, LEFT).set_z_index(6)
        self.play(FadeOut(title), FadeIn(line, shift=UP * 0.2))
        self.mark_end()
