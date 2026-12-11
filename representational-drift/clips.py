"""
Short clips for a talk, one scene per clip (plain Manim, no slide add-on).

    manim -qh --fps 30 clips.py Clip01TuningCurve

Clip 01: one neuron's tuning curve on top; below it a rat with a recording
device runs on a straight track. A vertical line follows the rat, so the
x-axis of the curve reads as "where the rat is".
"""
import numpy as np
from manim import *

from scenes import ACCENT, INK, MUTED, T
from slides import FOLLOW, LinearDriftModel

P_LEFT, P_WIDTH = -4.6, 9.2      # left edge and width shared by plot and track
ONE_WAY = 2.6                    # seconds for the rat to run one length


def make_rat(length=1.9):
    """A top-down rat with a small recording device on its head, facing right."""
    fur, pink, device = "#eceef2", "#ffb3c1", "#3a86ff"
    tail = ArcBetweenPoints([-0.38, 0, 0], [-0.95, 0.10, 0], angle=-0.9, color=pink, stroke_width=4)
    body = Ellipse(width=0.74, height=0.36, color=fur, fill_opacity=1, stroke_width=0).shift(LEFT * 0.08)
    head = Ellipse(width=0.36, height=0.26, color=fur, fill_opacity=1, stroke_width=0).shift(RIGHT * 0.33)
    ears = VGroup(*[Circle(radius=0.075, color=pink, fill_opacity=1, stroke_width=0).move_to([0.24, y, 0])
                    for y in (0.14, -0.14)])
    nose = Dot([0.52, 0, 0], radius=0.03, color=pink)
    box = RoundedRectangle(width=0.2, height=0.17, corner_radius=0.03, color=WHITE, stroke_width=1.5,
                           fill_color=device, fill_opacity=1).move_to([0.27, 0, 0])
    light = Dot([0.27, 0, 0], radius=0.03, color="#7CFFB2")
    rat = VGroup(tail, ears, body, head, nose, box, light)
    return rat.scale(length / rat.width)


class Clip01TuningCurve(Scene):
    def construct(self):
        model = LinearDriftModel()
        rate = model.activity(1)[FOLLOW]
        n = len(rate)
        BASE, TALL, TRACK_Y = 0.3, 2.8, -2.3
        xs = P_LEFT + np.arange(n) / (n - 1) * P_WIDTH

        def rate_at(frac):
            return float(np.interp(frac * (n - 1), np.arange(n), rate))

        # ---- the tuning curve -------------------------------------------
        x_axis = Line([P_LEFT, BASE, 0], [P_LEFT + P_WIDTH, BASE, 0], color=MUTED, stroke_width=2)
        y_axis = Line([P_LEFT, BASE, 0], [P_LEFT, BASE + TALL + 0.35, 0], color=MUTED, stroke_width=2)
        curve = VMobject(color=INK, stroke_width=5).set_points_smoothly(
            np.column_stack([xs, BASE + rate * TALL, np.zeros(n)]))
        y_label = T("firing rate", 20, MUTED).rotate(PI / 2).move_to([P_LEFT - 0.4, BASE + TALL / 2, 0])
        x_label = T("position on the track", 20, MUTED).move_to([0, BASE - 0.4, 0])
        tag = T("one neuron", 22, INK).move_to([xs[int(np.argmax(rate))] + 1.6, BASE + TALL * 0.8, 0])

        # ---- the track and the rat --------------------------------------
        track = RoundedRectangle(width=P_WIDTH + 1.5, height=1.1, corner_radius=0.55, color=MUTED,
                                 stroke_width=1.5, fill_color="#1a1f28", fill_opacity=1
                                 ).move_to([0, TRACK_Y, 0])
        rat_shape = make_rat().set_z_index(5)
        rat = rat_shape.copy()
        line = Line(ORIGIN, UP, color=ACCENT, stroke_width=2.5).set_opacity(0.8)
        dot = Dot(radius=0.1, color=ACCENT).set_z_index(6)
        trip = ValueTracker(0.0)             # 0 -> 1 is there and back

        def run(_m=None):
            u = trip.get_value() % 1.0
            frac = 2 * u if u < 0.5 else 2 - 2 * u
            x = P_LEFT + frac * P_WIDTH
            shape = rat_shape.copy() if u < 0.5 else rat_shape.copy().rotate(PI)
            rat.become(shape.move_to([x, TRACK_Y, 0]))
            line.put_start_and_end_on([x, TRACK_Y + 0.55, 0], [x, BASE + TALL + 0.35, 0])
            dot.move_to([x, BASE + rate_at(frac) * TALL, 0])

        runner = Mobject()
        runner.add_updater(run)
        run()

        self.play(Create(x_axis), Create(y_axis), FadeIn(y_label), FadeIn(x_label), run_time=0.8)
        self.play(Create(curve), FadeIn(tag), run_time=1.4)
        self.play(FadeIn(track), run_time=0.7)
        self.add(runner)
        self.play(FadeIn(rat), FadeIn(line), FadeIn(dot), run_time=0.6)
        self.play(trip.animate(rate_func=linear).set_value(2), run_time=4 * ONE_WAY)
        self.wait(0.4)
