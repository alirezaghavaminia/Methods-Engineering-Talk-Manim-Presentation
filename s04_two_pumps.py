from style import *
import numpy as np

STEEL = "#8A93A3"
AMINE = FLOW
GAS = "#C9A86A"

# layout
AX, BX, PY = -4.6, -2.0, -2.6      # pump centres
HEADER_Y, RISER_X, NOZZLE_Y = -1.45, 0.4, 2.0
TX, TW, TOP, BOTTOM = 3.0, 2.2, 2.7, -2.9   # tower


def pipe(points, inside=BG):
    """A wide pipe: steel wall with a hollow (or filled) bore."""
    wall = VMobject().set_points_as_corners(points).set_stroke(STEEL, 26)
    bore = VMobject().set_points_as_corners(points).set_stroke(inside, 17)
    return VGroup(wall, bore)


def pump(x):
    casing = Circle(radius=0.42, color=INK, stroke_width=4).set_fill(BG, 1)
    vanes = VGroup(*[
        ArcBetweenPoints(ORIGIN, 0.3 * RIGHT, angle=PI / 2, color=INK, stroke_width=3)
        .rotate(i * TAU / 6, about_point=ORIGIN) for i in range(6)
    ])
    hub = Dot(radius=0.06, color=INK)
    base = VGroup(
        Line([-0.28, -0.31, 0], [-0.45, -0.6, 0]),
        Line([0.28, -0.31, 0], [0.45, -0.6, 0]),
        Line([-0.6, -0.6, 0], [0.6, -0.6, 0]),
    ).set_stroke(INK, 3)
    return VGroup(casing, vanes, hub, base).shift([x, PY, 0])


def tower():
    half = TW / 2
    shell = RoundedRectangle(width=TW, height=TOP - BOTTOM, corner_radius=0.8,
                             color=INK, stroke_width=4)
    shell.move_to([TX, (TOP + BOTTOM) / 2, 0])
    trays = VGroup(*[
        DashedLine([TX - half, y, 0], [TX + half, y, 0], dash_length=0.12,
                   color=STEEL, stroke_width=2)
        for y in (0.7, -0.1, -0.9, -1.7)
    ])
    header = Line([TX - half, NOZZLE_Y, 0], [TX + 0.5, NOZZLE_Y, 0], color=STEEL, stroke_width=10)
    nozzles = VGroup(*[
        Triangle(color=STEEL, fill_opacity=1).scale(0.08).rotate(PI)
        .move_to([TX + dx, NOZZLE_Y - 0.1, 0]) for dx in (-0.65, -0.2, 0.25)
    ])
    gas_in = Arrow([TX + 2.3, -2.1, 0], [TX + half, -2.1, 0], buff=0, color=GAS)
    gas_out = Arrow([TX, TOP, 0], [TX, TOP + 0.75, 0], buff=0, color=GOOD)
    return VGroup(shell, trays, header, nozzles), gas_in, gas_out


def switch():
    slot = RoundedRectangle(width=1.1, height=0.46, corner_radius=0.23, color=INK, stroke_width=3)
    knob = Dot(radius=0.18, color=STEEL).move_to(slot.get_left() + 0.24 * RIGHT)
    off = label("OFF", 18, MUTED).next_to(slot, LEFT, buff=0.12)
    on = label("ON", 18, MUTED).next_to(slot, RIGHT, buff=0.12)
    title = label("P-101B start", 20).next_to(slot, UP, buff=0.14)
    lamp = Dot(radius=0.11, color=MUTED).next_to(slot, DOWN, buff=0.14)
    group = VGroup(slot, knob, off, on, title, lamp).move_to([BX - 0.1, -0.2, 0])
    return group, slot, knob, lamp


def clock():
    face = Circle(radius=0.55, color=BAD, stroke_width=5)
    ticks = VGroup(*[
        Line(0.44 * UP, 0.52 * UP, color=INK, stroke_width=2)
        .rotate(-i * TAU / 12, about_point=ORIGIN) for i in range(12)
    ])
    hour = Line(ORIGIN, 0.28 * UP, color=INK, stroke_width=5).rotate(-TAU * (2 + 10 / 60) / 12, about_point=ORIGIN)
    minute = Line(ORIGIN, 0.42 * UP, color=INK, stroke_width=3).rotate(-TAU * 10 / 60, about_point=ORIGIN)
    dial = VGroup(face, ticks, hour, minute)
    digits = label("02:10", 48, BAD).next_to(dial, RIGHT, buff=0.3)
    return VGroup(dial, digits).to_corner(UL, buff=0.5)


class S04_TwoPumps(MarkedSlide):
    TIMES = [1, 0.5, 0.5, 1]
    def construct(self):
        vessel, gas_in, gas_out = tower()
        a, b = pump(AX), pump(BX)
        wall_x = TX - TW / 2
        out_y = PY + 0.42
        route = [[AX, out_y, 0], [AX, HEADER_Y, 0], [RISER_X, HEADER_Y, 0],
                 [RISER_X, NOZZLE_Y, 0], [wall_x, NOZZLE_Y, 0]]
        main_pipe = pipe(route)
        branch = pipe([[BX, out_y, 0], [BX, HEADER_Y - 0.09, 0]])
        fluid = VMobject().set_points_as_corners(route).set_stroke(AMINE, 17)

        tags = VGroup(
            label("P-101A  duty", 20).next_to(a, DOWN, buff=0.15),
            label("P-101B  standby", 20).next_to(b, DOWN, buff=0.15),
        )
        names = VGroup(
            label("Amine\nabsorber", 24, MUTED).move_to([TX, 0.3, 0]).set_z_index(3),
            label("Sour gas", 22, GAS).next_to(gas_in, UP, buff=0.1).shift(0.25 * RIGHT),
            label("Lean amine", 22, AMINE).next_to([RISER_X, 1.3, 0], LEFT, buff=0.3),
        )
        names[0].add_background_rectangle(color=BG, opacity=0.85, buff=0.1)
        sweet = label("Sweet gas", 22, GOOD).next_to(gas_out, RIGHT, buff=0.2)

        # moving amine: bubbles in the pipe and a shower in the tower
        t = ValueTracker(0)

        def bubbles():
            return VGroup(*[
                Dot(fluid.point_from_proportion((i / 14 + 0.12 * t.get_value()) % 1),
                    radius=0.045, color=WHITE)
                for i in range(14)
            ])

        rng = np.random.default_rng(1)
        seeds = [(dx, rng.uniform(-0.22, 0.22), rng.random())
                 for dx in (-0.65, -0.2, 0.25) for _ in range(22)]

        def shower():
            drops = VGroup()
            for dx, spread, phase in seeds:
                f = (phase + 0.55 * t.get_value()) % 1
                x = TX + dx + spread * (0.3 + 0.7 * f)
                y = NOZZLE_Y - 0.2 - 3.6 * f
                drops.add(Line([x, y, 0], [x, y - 0.09, 0], color=AMINE, stroke_width=4))
            return drops

        # Step 1: a normal night
        self.next_slide(notes=(
            "Night shift. Sour gas enters the bottom of the absorber. Lean amine "
            "showers down from the top and removes the H2S and CO2. P-101A keeps "
            "that shower running; P-101B stands ready."))
        self.play(Create(vessel), Create(gas_in), Create(gas_out), run_time=1.5)
        self.play(Create(main_pipe), Create(branch), run_time=1.5)
        self.play(FadeIn(a, b, tags, names, sweet))
        self.play(Create(fluid), run_time=1.5)
        flowing, rain = always_redraw(bubbles), always_redraw(shower)
        self.add(flowing, rain)
        spin_a = a[1]
        self.play(
            t.animate.set_value(5),
            Rotate(spin_a, -5 * TAU, about_point=a[2].get_center()),
            run_time=5, rate_func=linear,
        )
        self.mark_end()

        # Step 2: A fails (small shake), flow stops, then the clock appears
        self.next_slide(notes="P-101A seizes. The amine shower stops. It is 02:10.")
        home = a.get_center()
        self.play(
            UpdateFromAlphaFunc(a, lambda m, al: m.move_to(
                home + RIGHT * 0.07 * np.sin(16 * PI * al) * (1 - al))),
            a[0:3].animate.set_color(BAD),
            run_time=1.2, rate_func=linear,
        )
        a[0].set_fill(BG, 1)
        flowing.clear_updaters()
        rain.clear_updaters()
        self.play(
            FadeOut(flowing), FadeOut(rain, shift=DOWN * 0.8),
            Uncreate(fluid),
            gas_out.animate.set_color(BAD),
            Transform(sweet, label("Gas not treated", 22, BAD).next_to(gas_out, RIGHT, buff=0.2)),
            run_time=2,
        )
        self.play(FadeIn(clock(), scale=1.4))
        self.mark_end()

        # Step 3: the switch for B
        self.next_slide(notes=(
            "The operator does what anyone would do and starts the standby, P-101B. "
            "Nothing happens. He tries again. Still nothing."))
        panel, slot, knob, lamp = switch()
        left, right = knob.get_center(), slot.get_right() + 0.24 * LEFT
        self.play(FadeIn(panel, shift=UP * 0.3))
        for _ in range(2):
            self.play(knob.animate.move_to(right).set_color(GOOD), run_time=0.5)
            self.wait(1)
            self.play(knob.animate.move_to(left).set_color(STEEL), run_time=0.4)
        self.play(knob.animate.move_to(right).set_color(GOOD), run_time=0.5)
        self.wait(0.8)
        self.play(
            lamp.animate.set_color(BAD),
            b[0:3].animate.set_color(MUTED),
            FadeIn(label("No response", 24, BAD).next_to(panel, UP, buff=0.2)),
        )
        b[0].set_fill(BG, 1)
        self.mark_end()

        # Step 4: the question
        self.next_slide(notes=(
            "Ask: Whose failure is this? Everyone writes down ONE department and "
            "keeps the paper. No comments yet. We return to it at the very end."))
        flowing.set_opacity(0)
        self.play(*[FadeOut(m) for m in self.mobjects])
        question = label("Whose failure is this?", 60)
        task = label("Write down one department. Keep the paper.", 28, MUTED)
        VGroup(question, task).arrange(DOWN, buff=0.6)
        self.play(Write(question), run_time=2)
        self.play(FadeIn(task))
        self.mark_end()
