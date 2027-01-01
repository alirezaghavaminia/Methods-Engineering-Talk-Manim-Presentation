"""RCM, work and RCA as one living loop."""
from style import *
import numpy as np

STEPS = [("RCM\nchooses tasks", FLOW), ("Planning and\nCMMS set them up", "#C792EA"),
         ("Crews and CM\ndo the work", GOLD), ("Failures and\nfindings recorded", "#F4A340"),
         ("RCA finds\nthe causes", BAD), ("Methods updates\nthe strategy", GOOD)]


class S24_Loop(MarkedSlide):
    def construct(self):
        self.next_slide(notes="(1 min) RCM looks ahead and RCA looks back. Joined, they make a loop.")
        title = headline("Two methods, one loop")
        R = 2.45
        centre = DOWN * 0.45
        angles = [PI / 2 - i * TAU / 6 for i in range(6)]
        pos = [centre + np.array([R * 1.9 * np.cos(a), R * np.sin(a), 0]) for a in angles]
        nodes = VGroup(*[card(t, 3.2, c, 24, 1.05).move_to(p) for (t, c), p in zip(STEPS, pos)])
        arrows = VGroup()
        for i in range(6):
            a, b = pos[i], pos[(i + 1) % 6]
            d = (b - a) / np.linalg.norm(b - a)
            dx, dy = np.abs(b - a)[:2]
            cut = min(1.75 / max(dx, 1e-6), 0.65 / max(dy, 1e-6))  # fraction hidden by a card
            arrows.add(Arrow(a + (b - a) * cut, b - (b - a) * cut, buff=0.05, color=MUTED,
                             max_tip_length_to_length_ratio=0.3))
        self.play(*draw_title(title))
        self.play(FadeIn(nodes[0], scale=0.6))
        for i in range(5):
            self.play(Create(arrows[i]), FadeIn(nodes[i + 1], scale=0.6), run_time=0.8)
        self.play(Create(arrows[5]))
        self.mark_end()

        self.next_slide(notes="(1.5 min) Follow one piece of information round the loop. A bearing finding "
                              "today changes a task, a spare list and an alert tomorrow.")
        dot = Dot(radius=0.17, color=WHITE).set_z_index(5).move_to(pos[0])
        word = label("one finding", 28, WHITE).move_to(centre)
        self.play(FadeIn(dot), FadeIn(word))
        for i in range(1, 7):
            self.play(dot.animate.move_to(pos[i % 6]), pulse(nodes[i % 6], 1.12),
                      run_time=0.9)
        self.mark_end()

        self.next_slide(notes="(1.5 min) The loop breaks at its weakest link. In our story it broke at "
                              "recording, so analysis had little to work with. Ask the room which link is "
                              "weakest here today.")
        second = headline("A loop is as strong as its weakest link")
        self.play(ReplacementTransform(title, second), FadeOut(dot, word))
        broken = DashedLine(arrows[3].get_start(), arrows[3].get_end(), color=BAD, stroke_width=9,
                            dash_length=0.09)
        cross = Cross(Square(0.55), stroke_color=BAD, stroke_width=10).move_to(arrows[3].get_center() + UP * 0.55)
        note = label('"Pump repaired"', 30, BAD).move_to(centre)
        self.play(ReplacementTransform(arrows[3], broken), Create(cross), FadeIn(note))
        self.play(*[n.animate.set_opacity(0.45) for n in (nodes[4], nodes[5], nodes[0])], run_time=2)
        self.mark_end()
