"""What P-101 is for: the amine loop, simplified."""
from style import *
from pump_art import impeller
import numpy as np

SOUR, SWEET, RICH, LEAN = "#FF9F43", "#9BD8F0", "#C792EA", GOOD


def path(*points):
    return VMobject().set_points_as_corners([np.array([x, y, 0]) for x, y in points])


def pipe(colour, *points):
    line = path(*points).set_stroke(colour, 5)
    tip = Arrow(line.get_points()[-1] - 0.45 * normalize(line.get_points()[-1] - np.array([*points[-2], 0])),
                line.get_points()[-1], buff=0, color=colour, max_tip_length_to_length_ratio=0.6)
    return VGroup(line, tip)


def column(x, name):
    shell = RoundedRectangle(width=1.3, height=3.6, corner_radius=0.6, color=INK,
                             fill_color=CARD, fill_opacity=1).move_to([x, -0.1, 0])
    trays = VGroup(*[Line([x - 0.5, y, 0], [x + 0.5, y, 0], color=MUTED, stroke_width=2)
                     for y in (-0.9, -0.3, 0.3, 0.9)])
    text = label(name, 22).rotate(PI / 2).move_to(shell)
    text_bg = Rectangle(width=0.4, height=text.height + 0.2, stroke_width=0,
                        fill_color=CARD, fill_opacity=1).move_to(text)
    return VGroup(shell, trays, text_bg, text)


def flow(scene, routes, colours, count=7, time=4):
    """Dots travel once along each route."""
    moves, dots = [], []
    for route, colour in zip(routes, colours):
        group = [Dot(radius=0.08, color=colour).move_to(route.get_start()).set_z_index(3)
                 for _ in range(count)]
        dots += group
        moves.append(LaggedStart(*[MoveAlongPath(d, route, rate_func=linear) for d in group],
                                 lag_ratio=0.15))
    scene.play(*moves, run_time=time)
    scene.play(*[FadeOut(d) for d in dots], run_time=0.4)


class S03_AmineLoop(MarkedSlide):
    def construct(self):
        title = headline("What does P-101 do?")
        absorber, regen = column(-4.3, "Absorber"), column(3.3, "Regenerator")

        sour = [(-6.6, -1.3), (-4.95, -1.3)]
        sweet = [(-4.3, 1.7), (-4.3, 2.25), (-6.4, 2.25)]
        rich = [(-3.65, -1.55), (0.6, -1.55), (0.6, 0.9), (2.65, 0.9)]
        acid = [(3.3, 1.7), (3.3, 2.25), (5.6, 2.25)]
        lean = [(3.3, -1.9), (3.3, -2.55), (-2.4, -2.55), (-2.4, 1.2), (-3.65, 1.2)]

        sour_pipe, sweet_pipe = pipe(SOUR, *sour), pipe(SWEET, *sweet)
        sour_name = label("sour gas\n(H2S, CO2)", 22, SOUR).move_to([-6.0, -0.55, 0])
        sweet_name = label("clean gas", 22, SWEET).move_to([-6.0, 1.85, 0])

        self.next_slide(notes="(0.5 min) Natural gas arrives sour: it carries H2S, which is toxic and "
                              "corrosive, and CO2. The absorber removes them.")
        self.play(*draw_title(title))
        self.play(FadeIn(absorber), Create(sour_pipe), FadeIn(sour_name))
        self.play(Create(sweet_pipe), FadeIn(sweet_name))
        flow(self, [path(*sour, (-4.3, -1.3), *sweet)], [SOUR], time=3.5)
        self.mark_end()

        rich_pipe, lean_pipe, acid_pipe = pipe(RICH, *rich), pipe(LEAN, *lean), pipe(MUTED, *acid)
        rich_name = label("rich amine:\nfull of H2S, CO2", 22, RICH).move_to([-0.8, -0.95, 0])
        lean_name = label("lean amine:\nclean again", 22, LEAN).move_to([-0.9, 0.7, 0])
        acid_name = label("acid gas removed", 22, MUTED).move_to([5.3, 1.85, 0])

        self.next_slide(notes="(0.5 min) The liquid that does the cleaning is amine. Lean means clean, "
                              "rich means loaded. The regenerator heats the rich amine and drives the "
                              "gases out, so the same amine goes round again.")
        self.play(FadeIn(regen), Create(rich_pipe), FadeIn(rich_name), run_time=1.5)
        self.play(Create(acid_pipe), FadeIn(acid_name))
        self.play(Create(lean_pipe), FadeIn(lean_name), run_time=1.5)
        flow(self, [path(*rich), path(*lean)], [RICH, LEAN])
        self.mark_end()

        spare = path((1.9, -2.55), (1.9, -3.35), (-0.3, -3.35), (-0.3, -2.55)).set_stroke(MUTED, 4)
        a = impeller(0.33).move_to([0.8, -2.55, 0]).set_z_index(2)
        b = impeller(0.33, MUTED).move_to([0.8, -3.35, 0]).set_z_index(2)
        a_back = Circle(0.33, stroke_width=0, fill_color=BG, fill_opacity=1).move_to(a).set_z_index(1)
        b_back = a_back.copy().move_to(b)
        a_name = label("P-101A: duty", 22, GOOD).move_to([0.8, -2.0, 0])
        b_name = label("P-101B: standby", 22, MUTED).move_to([3.6, -3.35, 0])

        self.next_slide(notes="(0.5 min) The absorber works at high pressure, so a pump must push the "
                              "lean amine back up. That is P-101. One runs, one waits.")
        self.play(FadeIn(a_back, a, a_name, shift=UP * 0.2))
        self.play(Create(spare), FadeIn(b_back, b, b_name))
        self.play(Rotate(a[1], -3 * TAU, about_point=a.get_center(), rate_func=linear), run_time=3)
        self.mark_end()

        note = label("No pump, no lean amine: the gas is not cleaned.", 27, BAD).move_to([-0.4, 2.2, 0])
        self.next_slide(notes="(0.5 min) This is the simplified picture: exchangers, flash drum, filters "
                              "and coolers are left out. If the flow stops, the gas goes off "
                              "specification within a short time, and Production must cut rate or stop.")
        self.play(a.animate.set_color(BAD), lean_pipe.animate.set_color("#3A4250"),
                  lean_name.animate.set_color(MUTED), a_name.animate.set_color(BAD))
        self.play(sweet_pipe.animate.set_color(SOUR), sweet_name.animate.set_color(SOUR), FadeIn(note))
        flow(self, [path(*sour, (-4.3, -1.3), *sweet)], [SOUR], time=3)
        self.mark_end()
