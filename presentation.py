from manim import *
from manim_slides import Slide

class MarkedSlide(Slide):
    def setup(self):
        super().setup()
        self.end_dot = Dot(radius=0.06, color=YELLOW).to_corner(DR, buff=0.2)

    def next_slide(self, *args, **kwargs):
        super().next_slide(*args, **kwargs)
        self.remove(self.end_dot)

    def mark_end(self):
        self.add(self.end_dot)
        self.wait(0.1)

class Example(MarkedSlide):
    def construct(self):
        self.next_slide(notes="Narration for step 1.")
        self.play(Create(Square()))
        self.mark_end()

        self.next_slide(notes="Narration for step 2.")
        self.play(FadeOut(*self.mobjects))
        self.mark_end()