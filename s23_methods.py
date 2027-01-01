"""The methods engineer and the four branches."""
from style import *
import numpy as np

BRANCHES = [("Planning", "job plans, spares, timing", "clear requests, honest priorities", FLOW),
            ("CMMS", "history, failure codes, alerts", "complete work order closure", "#C792EA"),
            ("Condition Monitoring", "early warning, time to act", "running data, feedback on findings", GOLD),
            ("Methods", "RCA, RCM, better tasks", "everything the others know", GOOD)]
WORK = ["Root cause analysis", "RCM and task review", "Bad actor analysis", "Critical spares",
        "Job plans and procedures", "Changes and projects", "Data quality and KPIs", "Coaching teams"]


class S23_Methods(MarkedSlide):
    def construct(self):
        self.next_slide(notes="(1 min) Maintenance Planning and Methods has four branches. None of them "
                              "works alone.")
        title = headline("Four branches, one system")
        pos = [np.array(p) for p in ([-3.6, 1.0, 0], [3.6, 1.0, 0], [-3.6, -1.9, 0], [3.6, -1.9, 0])]
        boxes = VGroup()
        for (name, gives, needs, colour), p in zip(BRANCHES, pos):
            frame = RoundedRectangle(width=6.4, height=2.2, corner_radius=0.15, stroke_color=colour,
                                     fill_color=CARD, fill_opacity=1).move_to(p)
            boxes.add(VGroup(frame, label(name, 34, colour).move_to(p + UP * 0.65)))
        self.play(*draw_title(title))
        self.play(LaggedStart(*[GrowFromCenter(b) for b in boxes], lag_ratio=0.3), run_time=2.5)
        self.mark_end()

        gives, needs = VGroup(), VGroup()
        for (_, g, n, _), p in zip(BRANCHES, pos):
            gives.add(label("gives: " + g, 23).move_to(p + DOWN * 0.05))
            needs.add(label("needs: " + n, 23, MUTED).move_to(p + DOWN * 0.6))
        self.next_slide(notes="(1 min) What each branch gives.")
        for g in gives:
            self.play(FadeIn(g, shift=UP * 0.15), run_time=0.7)
        self.mark_end()
        self.next_slide(notes="(1.5 min) And what each needs. Read Methods last: we cannot do RCA or RCM "
                              "without what the others hold.")
        for n in needs:
            self.play(FadeIn(n, shift=UP * 0.15), run_time=0.7)
        self.play(pulse(VGroup(boxes[3], gives[3], needs[3]), 1.05), run_time=1.2)
        self.mark_end()

        self.next_slide(notes="(1.5 min) The role is wider than the two methods we saw today. Keep only "
                              "what matches our job description. Methods coordinates and recommends; "
                              "others still own their decisions.")
        title = self.new_page("What a methods engineer does", title)
        hub = card("Methods", 2.8, GOOD, 36, 1.2).shift(DOWN * 0.3)
        nodes, links = VGroup(), VGroup()
        for i, w in enumerate(WORK):
            a = PI / 2 - (i + 0.5) * TAU / len(WORK)
            p = np.array([4.8 * np.cos(a), 2.4 * np.sin(a) - 0.3, 0])
            nodes.add(card(w, 3.6, FLOW, 24, 0.7).move_to(p))
            links.add(Line(hub.get_center(), p, color=MUTED).set_z_index(-1))
        self.play(GrowFromCenter(hub))
        self.play(LaggedStart(*[AnimationGroup(Create(l), FadeIn(n, scale=0.6))
                                for l, n in zip(links, nodes)], lag_ratio=0.2), run_time=3)
        self.mark_end()
