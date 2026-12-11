"""
Short clips for a talk, one scene per clip (plain Manim, no slide add-on).

    manim -qh --fps 30 clips.py Clip01TuningCurve

Clip 01: one tuning curve on top; below it a rat with a recording device makes
one slow pass along a straight track. A vertical line follows the rat, so the
x-axis of the curve (the stimulus) reads as "where the rat is".
"""
import numpy as np
from manim import *

from scenes import ACCENT, BG, INK, MUTED, T
from slides import FOLLOW, LinearDriftModel

P_LEFT, P_WIDTH = -4.6, 9.2      # left edge and width shared by plot and track
PASS_TIME = 10                   # seconds for the rat's single pass along the track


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

        # ---- the tuning curve (simply there from the first frame) --------
        x_axis = Line([P_LEFT, BASE, 0], [P_LEFT + P_WIDTH, BASE, 0], color=MUTED, stroke_width=2)
        y_axis = Line([P_LEFT, BASE, 0], [P_LEFT, BASE + TALL + 0.35, 0], color=MUTED, stroke_width=2)
        curve = VMobject(color=INK, stroke_width=5).set_points_smoothly(
            np.column_stack([xs, BASE + rate * TALL, np.zeros(n)]))
        y_label = T("firing rate", 20, MUTED).rotate(PI / 2).move_to([P_LEFT - 0.4, BASE + TALL / 2, 0])
        x_label = T("stimulus", 20, MUTED).move_to([0, BASE - 0.4, 0])
        x_label.add_background_rectangle(color=BG, opacity=1, buff=0.1).set_z_index(3)

        # ---- the track and the rat: one slow pass, left to right ---------
        # the track spans exactly the stimulus axis of the plot above it
        track = Rectangle(width=P_WIDTH, height=0.46, color=INK, stroke_width=2,
                          fill_color="#2a303b", fill_opacity=1
                          ).move_to([P_LEFT + P_WIDTH / 2, TRACK_Y, 0])
        rat = make_rat(1.1).set_z_index(5)
        # the rat stays fully on the track: its device stops short of each end
        back = rat[5].get_x() - rat.get_left()[0] + 0.06
        front = rat.get_right()[0] - rat[5].get_x() + 0.06
        line = Line(ORIGIN, UP, color=ACCENT, stroke_width=2.5).set_opacity(0.8)
        where = ValueTracker(0.0)            # 0 = start of the track, 1 = end

        def follow(_m=None):
            x = P_LEFT + back + where.get_value() * (P_WIDTH - back - front)
            rat.move_to([x, TRACK_Y, 0])
            rat.shift(RIGHT * (x - rat[5].get_x()))      # the recording device sits at x
            line.put_start_and_end_on([x, TRACK_Y, 0], [x, BASE + TALL + 0.35, 0])

        runner = Mobject()
        runner.add_updater(follow)
        follow()
        self.add(runner, x_axis, y_axis, curve, y_label, x_label, track, line, rat)
        self.wait(0.5)
        self.play(where.animate(rate_func=linear).set_value(1), run_time=PASS_TIME)
        self.wait(0.5)
