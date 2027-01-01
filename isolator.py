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
    """Upper half of the labyrinth, enlarged. Water tries to travel from right to left."""
    title = label("Inside the bearing isolator", 34).to_edge(UP, buff=0.4)
    shaft = block(-4.4, 4.4, -2.6, -1.9, METAL)
    stator_base = block(-2.0, 2.0, 1.2, 1.9, METAL)
    rotor_base = block(-2.0, 2.0, -1.9, -1.2, ROTOR)
    stator = VGroup(*[block(x - 0.3, x + 0.3, -1.0, 1.2, METAL) for x in (-0.4, 1.2)])
    rotor = VGroup(*[block(x - 0.3, x + 0.3, -1.2, 1.0, ROTOR) for x in (-1.2, 0.4)])
    names = VGroup(
        label("Oil side", 28, GOLD).move_to([-3.6, 0.4, 0]),
        label("Wash-down water", 28, FLOW).move_to([4.1, 0.7, 0]),
        label("Fixed ring (in the housing)", 22, MUTED).next_to(stator_base, UP, buff=0.14),
        label("Rotating ring (on the shaft)", 22, ROTOR).move_to([4.2, -1.45, 0]),
    )
    sump = block(-3.9, -2.05, -1.9, -1.35, OIL).set_stroke(width=0)
    state = label("Healthy: a narrow, winding path. The water drains back out.", 28, GOOD).to_edge(DOWN, buff=0.35)
    scene.play(FadeIn(title, shaft, sump), FadeIn(stator_base, stator, shift=DOWN * 0.5),
               FadeIn(rotor_base, rotor, shift=UP * 0.5), run_time=1.5)
    scene.play(FadeIn(names, state))

    def drops():
        return VGroup(*[Dot([3.0 + 0.3 * i, 0, 0], radius=0.08, color=FLOW) for i in range(6)]).set_z_index(3)

    def route(*points):
        return VMobject().set_points_as_corners([np.array([x, y, 0]) for x, y in points])

    # healthy: the water goes a short way in, falls, and leaves again
    back = route((3.0, 0), (1.72, 0), (1.72, -1.08), (3.4, -1.08))
    water = drops()
    scene.play(FadeIn(water))
    scene.play(LaggedStart(*[MoveAlongPath(d, back) for d in water], lag_ratio=0.15), run_time=3)
    scene.play(FadeOut(water))

    # worn: the teeth get thinner and shorter, and the path opens
    worn = [p.animate.stretch_to_fit_width(0.3).stretch_to_fit_height(1.7).align_to(p, UP) for p in stator]
    worn += [p.animate.stretch_to_fit_width(0.3).stretch_to_fit_height(1.7).align_to(p, DOWN) for p in rotor]
    new_state = label("Worn: the gaps open, and water reaches the oil.", 28, BAD).move_to(state)
    scene.play(*worn, Transform(state, new_state), run_time=1.5)
    way = [(3.0, 0), (1.7, 0), (1.7, -0.9), (0.8, -0.9), (0.8, 0.85), (0.0, 0.85), (0.0, -0.9),
           (-0.8, -0.9), (-0.8, 0.85), (-1.75, 0.85), (-1.75, -1.0), (-2.5, -1.45)]
    trace = DashedVMobject(route(*way).set_stroke(FLOW, 3, opacity=0.6), num_dashes=60)
    scene.play(Create(trace), run_time=1.5)
    water = drops()
    scene.play(FadeIn(water))
    scene.play(LaggedStart(*[MoveAlongPath(d, route(*way)) for d in water], lag_ratio=0.12), run_time=4)
    wet = block(-3.9, -2.05, -1.9, -1.68, FLOW).set_stroke(width=0)
    scene.play(FadeOut(water, target_position=wet), FadeIn(wet),
               FadeIn(label("Water in the oil", 26, FLOW).move_to([-3.4, -0.95, 0])))
