from chart import *

ACT_HERE = ["rule", "noest", "spare", "spray", "worn", "follow", "postp", "alert"]

STEPS = [
    ("Why did A seize? It was kept running, and its bearing was badly damaged.",
     ["a", "run", "dam"], ["run", "dam"]),
    ("Why was it still running? The repair was not done, and the shift left it on duty.",
     ["run", "duty", "norep"], ["duty", "norep"]),
    ("Why was the repair not done? It was rated low, and there was no spare.",
     ["norep", "low", "spare"], ["low", "spare"]),
    ("Why rated low? The rule looks past the standby, and nobody said how long was left.",
     ["low", "rule", "noest"], ["rule", "noest"]),
    ("Why was the bearing damaged? Water got in, and it was allowed to keep getting in.",
     ["dam", "enter", "stay"], ["enter", "stay"]),
    ("Water needed both: a spray AND a worn isolator.",
     ["enter", "spray", "worn"], ["spray", "worn"]),
    ("The lab gave us a chance. We changed the oil and did not look for the source.",
     ["stay", "change", "follow"], ["change", "follow"]),
    ("Now the standby. Its starter failed, and the fault stayed hidden.",
     ["b", "starter", "hidden"], ["starter", "hidden"]),
    ("Why hidden? A postponed test, no indication, and no alert.",
     ["hidden", "postp", "noind", "alert"], ["postp", "noind", "alert"]),
    ("Why postponed? The unit was busy, and people believe changeovers cause trips. That is a misbelief.",
     ["postp", "busy", "belief"], ["busy", "belief"]),
]


class S09_RealityChart(ChartSlide):
    TIMES = [1, 0.5, 0.5, 0.5, 1, 0.5, 0.5, 0.5, 0.5, 0.5, 1, 0.5, 0.5]
    def construct(self):
        self.build_chart()
        band = Rectangle(width=14.3, height=1.05, stroke_width=0, fill_color=BG, fill_opacity=1)
        band.to_edge(UP, buff=0).set_z_index(5)
        floor = Rectangle(width=13.4, height=0.5, stroke_width=0, fill_color=BG, fill_opacity=1)
        floor.to_corner(DL, buff=0).set_z_index(5)  # stops short of the gold dot
        title = headline("RealityChart: P-101").set_z_index(6)
        caveat = text("Teaching case: the evidence is illustrative", 16, MUTED).to_corner(DL, buff=0.15)
        caveat.set_z_index(6)

        self.next_slide(notes="Start with the primary effect, with no 'who'. It needs two causes: "
                              "A seized, and B was not available. With either pump working, we keep the flow.")
        self.add(band, floor)
        self.play(*draw_title(title))
        self.play(FadeIn(caveat))
        self.look_at(["top", "a", "b"])
        self.reveal(["top", "a", "b"])
        self.mark_end()

        for notes, frame, new in STEPS:
            self.next_slide(notes=notes)
            self.look_at(frame)
            self.reveal(new)
            self.mark_end()

        self.next_slide(notes="The whole chart. Let the room look in silence for four seconds.")
        self.look_at(list(NODES))
        self.wait(4)
        self.mark_end()

        self.next_slide(notes="One event, many places to act.")
        closing = headline("One event. Many places to act.").set_z_index(6)
        self.play(LaggedStart(*[Create(r) for r in self.rings(ACT_HERE)], lag_ratio=0.3), run_time=3)
        self.play(FadeOut(title))
        self.play(*draw_title(closing))
        self.mark_end()
