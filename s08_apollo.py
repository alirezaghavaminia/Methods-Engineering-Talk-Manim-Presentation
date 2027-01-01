from style import *
import numpy as np

CARD = "#181D26"
ORANGE = "#FF9F43"


def node(text, colour, at, width=3.2):
    frame = RoundedRectangle(width=width, height=0.95, corner_radius=0.12, color=colour,
                             fill_color=CARD, fill_opacity=1, stroke_width=4).move_to(at)
    words = label(text, 22).move_to(frame)
    if words.width > width - 0.3:
        words.scale_to_fit_width(width - 0.3)
    return VGroup(frame, words)


def link(a, b):
    """Arrow from an effect (a) to its cause (b): read it as 'caused by'."""
    return Arrow(a.get_bottom(), b.get_top(), buff=0.08, color=MUTED, stroke_width=4,
                 max_tip_length_to_length_ratio=0.18)


def flame():
    def tongue(colour, size):
        pts = [[0, 1.3, 0], [0.35, 0.55, 0], [0.62, -0.1, 0], [0.4, -0.65, 0], [0, -0.8, 0],
               [-0.4, -0.65, 0], [-0.62, -0.1, 0], [-0.25, 0.35, 0], [0, 1.3, 0]]
        shape = VMobject().set_points_smoothly([np.array(p) for p in pts])
        return shape.set_fill(colour, 1).set_stroke(width=0).scale(size)
    return VGroup(tongue(BAD, 1.0), tongue(ORANGE, 0.7).shift(DOWN * 0.2),
                  tongue(GOLD, 0.4).shift(DOWN * 0.38))


class S08_Apollo(MarkedSlide):
    TIMES = [0.5, 1, 0.5, 0.5, 1, 0.5, 0.5, 1.5]
    def heading(self, text):
        return headline(text, 36)

    def construct(self):
        # Step 1: the usual answer
        title = self.heading("What caused the fire?")
        fire = flame().move_to(UP * 0.6)
        match = node("Match struck  (action)", ORANGE, [-4.3, -1.9, 0])
        self.next_slide(notes="What caused this fire? Most people say: the match. "
                              "Let them answer before you click.")
        self.play(*draw_title(title))
        self.play(FadeIn(fire, scale=0.3))
        self.play(FadeIn(match, shift=UP * 0.3))
        self.mark_end()

        # Step 2: the conditions
        fuel = node("Fuel present  (condition)", FLOW, [0, -1.9, 0])
        air = node("Oxygen present  (condition)", FLOW, [4.3, -1.9, 0])
        joins = VGroup(*[Line(n.get_top(), fire.get_bottom(), color=MUTED, buff=0.1) for n in (match, fuel, air)])
        self.next_slide(notes="A match alone explains nothing. Fire needs the action AND the conditions, "
                              "together, at the same moment.")
        self.play(FadeIn(fuel, air, shift=UP * 0.3))
        self.play(Create(joins))
        self.mark_end()

        # Step 3: remove one
        self.next_slide(notes="Remove any one and there is no fire. Each one is a place where we can act.")
        cross = Cross(fuel, stroke_color=BAD, stroke_width=7)
        self.play(Create(cross))
        self.play(FadeOut(fire, scale=0.1), joins.animate.set_opacity(0.2),
                  Transform(title, self.heading("Remove any one: no fire")))
        self.mark_end()

        # Principle 1
        self.next_slide(notes="Principle one. Cause and effect are the same thing, seen from two sides. "
                              "Water in the oil is an effect of the worn isolator, and a cause of bearing damage.")
        self.play(*[FadeOut(m) for m in self.mobjects])
        title = self.heading("1.  Cause and effect are the same thing")
        top = node("Bearing damaged", BAD, [0, 1.6, 0])
        mid = node("Water in the oil", FLOW, [0, -0.2, 0])
        low = node("Isolator worn", FLOW, [0, -2.0, 0])
        first, second = link(top, mid), link(mid, low)
        self.play(*draw_title(title))
        self.play(FadeIn(top))
        self.play(GrowArrow(first), FadeIn(mid))
        as_cause = label("a CAUSE, seen from above", 22, GOLD).next_to(mid, RIGHT, buff=0.4)
        self.play(FadeIn(as_cause))
        self.play(GrowArrow(second), FadeIn(low))
        self.play(Transform(as_cause, label("and an EFFECT, seen from below", 22, GOLD)
                            .next_to(mid, RIGHT, buff=0.4)))
        self.mark_end()

        # Principle 2
        self.next_slide(notes="Principle two. Every effect needs at least one action and at least one "
                              "condition. Water gets in only if someone sprays AND the isolator is worn.")
        self.play(*[FadeOut(m) for m in self.mobjects])
        title = self.heading("2.  Every effect: at least one action AND one condition")
        effect = node("Water enters the oil", BAD, [0, 1.3, 0], 4.0)
        act = node("Hose sprays the housing", ORANGE, [-3.0, -1.2, 0], 4.0)
        cond = node("Isolator is worn", FLOW, [3.0, -1.2, 0], 4.0)
        kinds = VGroup(label("ACTION", 22, ORANGE).next_to(act, DOWN),
                       label("CONDITION", 22, FLOW).next_to(cond, DOWN))
        self.play(*draw_title(title))
        self.play(FadeIn(effect))
        self.play(GrowArrow(link(effect, act)), FadeIn(act, kinds[0]))
        self.play(GrowArrow(link(effect, cond)), FadeIn(cond, kinds[1]))
        self.mark_end()

        # Principle 3
        self.next_slide(notes="Principle three. Every cause has its own causes. We stop because we "
                              "choose to, or because we do not know yet. We never reach 'the' root.")
        self.play(*[FadeOut(m) for m in self.mobjects])
        title = self.heading("3.  The chain of causes never ends")
        chain = ["Pump seizes", "Bearing damaged", "Water in the oil", "Isolator worn", "Why?", "?"]
        items = VGroup(*[
            node(text, GOLD if text in ("Why?", "?") else FLOW, [-4.6 + 1.84 * i, 2.0 - 0.98 * i, 0])
            .scale(0.8)
            for i, text in enumerate(chain)
        ])
        links = VGroup(*[
            Arrow(a.get_right(), b.get_top(), buff=0.06, color=MUTED, stroke_width=3,
                  max_tip_length_to_length_ratio=0.2)
            for a, b in zip(items[:-1], items[1:])
        ])
        self.play(*draw_title(title))
        self.play(FadeIn(items[0]))
        for arrow, item in zip(links, items[1:]):
            self.play(GrowArrow(arrow), FadeIn(item), run_time=0.6)
        self.mark_end()

        # Principle 4
        self.next_slide(notes="Principle four. Causes must meet in the same place at the same time. "
                              "A hose on another day, or another pump, causes nothing here.")
        self.play(*[FadeOut(m) for m in self.mobjects])
        title = self.heading("4.  Causes must meet in the same place and time")
        water = node("Spray of water", ORANGE, [-4.0, 0.3, 0])
        gap = node("Worn gap", FLOW, [4.0, 0.3, 0])
        state = label("Apart: nothing happens", 28, MUTED).move_to(DOWN * 1.7)
        self.play(*draw_title(title))
        self.play(FadeIn(water, gap, state))
        self.wait(0.5)
        self.play(water.animate.move_to([-1.6, 0.3, 0]), gap.animate.move_to([1.6, 0.3, 0]), run_time=1.5)
        burst = Circle(radius=0.3, color=BAD, stroke_width=8).move_to([0, 0.3, 0])
        self.play(burst.animate.scale(4).set_stroke(opacity=0),
                  Transform(state, label("Same place, same time: water in the oil", 28, BAD).move_to(state)))
        self.remove(burst)
        self.mark_end()

        # The seven steps
        self.next_slide(notes="Seven steps. Note two things. The problem statement contains no 'who'. "
                              "And every cause needs evidence, or it gets a question mark.")
        self.play(*[FadeOut(m) for m in self.mobjects])
        title = self.heading("Apollo RCA in seven steps")
        steps = ["Define the problem  (no \"who\")", "Find the causes: actions and conditions",
                 "Draw the RealityChart", "Attach evidence to each cause",
                 "Check: necessary and sufficient?", "Choose effective solutions",
                 "Implement, track and verify"]
        stairs = VGroup()
        for i, text in enumerate(steps):
            bar = RoundedRectangle(width=7.4, height=0.64, corner_radius=0.1, color=MUTED,
                                   fill_color=CARD, fill_opacity=1).move_to([-2.4 + 0.75 * i, 1.9 - 0.76 * i, 0])
            words = label(f"{i + 1}.  {text}", 22).move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.3)
            stairs.add(VGroup(bar, words))
        self.play(*draw_title(title))
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.4) for s in stairs], lag_ratio=0.6), run_time=5)
        self.mark_end()
