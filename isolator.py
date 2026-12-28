"""Two schematic screens: where the bearing isolator sits, and how it fails."""
from style import *
import numpy as np

METAL = "#8A93A3"
ROTOR = "#5B7C99"
OIL = "#8A6A2F"


def block(x0, x1, y0, y1, colour, opacity=1.0):
    return Rectangle(width=x1 - x0, height=y1 - y0, stroke_width=2, stroke_color=INK,
                     fill_color=colour, fill_opacity=opacity).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])


def callout(text, at, to, colour=INK):
    tag = label(text, 22, colour).move_to(at)
    start = tag.get_top() if to[1] > at[1] else tag.get_bottom()
    return VGroup(tag, Line(start, to, color=colour, stroke_width=2, buff=0.08))


def pump_section():
    shaft = block(-4.4, 4.6, -0.17, 0.17, METAL)
    casing = Circle(radius=1.25, color=INK).move_to([-4.4, 0, 0])
    impeller = VGroup(*[Line(ORIGIN, 0.8 * UP, color=FLOW, stroke_width=7)
                        .rotate(i * TAU / 6, about_point=ORIGIN) for i in range(6)]).shift(LEFT * 4.4)
    mech = VGroup(block(-2.85, -2.45, 0.17, 0.6, ROTOR), block(-2.85, -2.45, -0.6, -0.17, ROTOR))
    oil = block(-1.3, 2.7, -1.15, -0.55, OIL).set_stroke(width=0)
    housing = block(-1.3, 2.7, -1.15, 1.15, METAL, 0)
    bearings = VGroup()
    for x in (-0.55, 1.95):
        for y in (0.45, -0.45):
            bearings.add(Square(0.56, color=INK).move_to([x, y, 0]),
                         Circle(radius=0.2, color=INK, fill_opacity=0.6).move_to([x, y, 0]))
    isolators = VGroup(*[block(x - 0.16, x + 0.16, y - 0.24, y + 0.24, GOLD)
                         for x in (-1.3, 2.7) for y in (0.41, -0.41)])
    coupling = VGroup(block(3.9, 4.25, -0.55, 0.55, METAL), block(4.35, 4.7, -0.55, 0.55, METAL))
    drawing = VGroup(casing, impeller, oil, housing, shaft, mech, bearings, coupling, isolators)
    labels = VGroup(
        callout("Pump casing", [-4.4, 2.0, 0], [-4.4, 1.25, 0]),
        callout("Mechanical seal", [-2.7, -2.0, 0], [-2.65, -0.6, 0]),
        callout("Bearings", [0.7, 2.0, 0], [-0.55, 0.73, 0]),
        callout("Oil", [0.7, -2.0, 0], [0.7, -0.95, 0], GOLD),
        callout("Coupling to motor", [4.4, -2.0, 0], [4.3, -0.55, 0]),
        callout("Bearing isolator", [3.4, 2.0, 0], [2.7, 0.65, 0], GOLD),
    )
    return drawing, labels, isolators


def show_pump(scene):
    drawing, labels, isolators = pump_section()
    title = label("P-101A: simplified section", 30).to_edge(UP, buff=0.4)
    scene.play(FadeIn(title), Create(drawing), run_time=2.5)
    scene.play(FadeIn(labels[:-1]))
    scene.play(FadeIn(labels[-1]))
    scene.play(Indicate(isolators, scale_factor=1.25, color=GOLD), run_time=1.5)


def show_isolator(scene):
    title = label("Inside the bearing isolator", 30).to_edge(UP, buff=0.4)
    shaft = block(-2.2, 2.2, -2.5, -1.8, METAL)
    stator = VGroup(block(-1.5, 1.5, 1.25, 1.85, METAL),
                    block(-0.95, -0.65, -0.6, 1.25, METAL), block(0.25, 0.55, -0.6, 1.25, METAL))
    rotor = VGroup(block(-1.5, 1.5, -1.8, -1.05, ROTOR),
                   block(-0.35, -0.05, -1.05, 0.8, ROTOR), block(0.85, 1.15, -1.05, 0.8, ROTOR))
    names = VGroup(
        label("Oil side", 26, GOLD).move_to([-3.8, 0.3, 0]),
        label("Wash-down water", 26, FLOW).move_to([4.2, 0.9, 0]),
        label("Fixed ring (housing)", 20, MUTED).next_to(stator, UP, buff=0.12),
        label("Rotating ring (shaft)", 20, MUTED).move_to([3.3, -1.4, 0]),
    )
    state = label("Healthy: narrow, winding gap", 26, GOOD).to_edge(DOWN, buff=0.45)
    scene.play(FadeIn(title, stator, rotor, shaft, names, state))

    def drops():
        return VGroup(*[Dot([3.3 + 0.35 * i, 0.15 * (i % 2), 0], radius=0.09, color=FLOW)
                        for i in range(5)])

    # healthy: the water is stopped and drains away
    water = drops()
    scene.play(FadeIn(water))
    scene.play(*[d.animate.move_to([1.35, -0.2, 0]) for d in water], run_time=1.5)
    scene.play(*[d.animate.move_to([1.75, -1.6, 0]).set_opacity(0) for d in water], run_time=1.2)

    # worn: the teeth wear short and the water gets through
    worn = [p.animate.stretch_to_fit_height(0.75).align_to(p, UP) for p in stator[1:]]
    worn += [p.animate.stretch_to_fit_height(0.75).align_to(p, DOWN) for p in rotor[1:]]
    scene.play(*worn, Transform(state, label("Worn: the gap opens", 26, BAD).move_to(state)), run_time=1.5)
    water = drops()
    scene.play(FadeIn(water))
    path = VMobject().set_points_as_corners(
        [np.array(p) for p in ([3.3, 0, 0], [1.3, 0, 0], [0.2, 0.1, 0], [-1.2, 0, 0], [-2.4, -0.4, 0])])
    scene.play(LaggedStart(*[MoveAlongPath(d, path) for d in water], lag_ratio=0.2), run_time=3)
    pool = block(-3.6, -1.9, -0.95, -0.55, FLOW).set_stroke(width=0)
    scene.play(*[d.animate.move_to(pool).set_opacity(0) for d in water], FadeIn(pool),
               FadeIn(label("Water in the oil", 24, FLOW).next_to(pool, DOWN, buff=0.15)))
