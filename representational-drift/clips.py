"""
Short clips for a talk, one scene per clip (plain Manim, no slide add-on).

    manim -qh --fps 30 clips.py Video1
    manim -qh --fps 30 clips.py Video2

Video 1: one tuning curve on top; below it a rat with a recording device makes
one pass along a straight track. A vertical line rises from the device, so the
x-axis of the curve (the stimulus) reads as "where the rat is".

Video 2 starts on the last frame of Video 1. The plot and track move up, the
rat walks back to the start, the tuning curve turns into one row of colour (the
middle row, because it peaks mid-track), the other neurons spread out above and
below it to make the heat map, and then the heat map drifts over the days.
Last, a small circle appears at the end of every row (one neuron each) and all of
them connect to a smaller layer of neurons: the downstream region.
"""
import numpy as np
from manim import *

from drift_model import DAYS, FOLLOW, N_START, LinearDriftModel
from scenes import ACCENT, BG, INK, MUTED, T, heat_rgb

P_LEFT, P_WIDTH = -4.6, 9.2      # left edge and width shared by plot, track and heat map
PASS_TIME = 5                    # seconds for the rat's single pass along the track

# layout before (Video 1) and after (end of Video 2) the move up
BASE_0, TALL_0, TRACK_0 = 0.3, 2.8, -2.3
BASE_1, TALL_1, TRACK_1 = 2.05, 1.5, 1.35
TRACK_TOP = 3.25                 # where the track rests while the heat map plays
HEAT_TOP, HEAT_H = 2.6, 5.7      # heat map: top edge and height
WAVE_TIME = 3.5                  # seconds for the heat map to spread out row by row
DRIFT_TIME = 12                  # seconds for the heat map to drift over all the days


def lerp(a, b, t):
    return a + (b - a) * t


def make_rat(length=1.1):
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
    rat = VGroup(tail, ears, body, head, nose, box, light)      # box is rat[5]
    return rat.scale(length / rat.width)


class Stage:
    """The tuning-curve plot, the track, the rat and its vertical line.

    `where` is the rat's place on the track (0 = start, 1 = end) and `up`
    slides the whole picture from the Video 1 layout (0) to the raised one (1).
    """

    def __init__(self, where=0.0, up=0.0):
        self.model = LinearDriftModel()
        self.rate = self.model.activity(1)[FOLLOW]
        n = len(self.rate)
        self.xs = P_LEFT + np.arange(n) / (n - 1) * P_WIDTH
        self.where, self.up = ValueTracker(where), ValueTracker(up)
        self.lift = ValueTracker(0.0)            # extra rise of the track (Video 2)
        self.faces_left = False

        self.x_axis = Line(LEFT, RIGHT, color=MUTED, stroke_width=2)
        self.y_axis = Line(DOWN, UP, color=MUTED, stroke_width=2)
        self.curve = VMobject(color=INK, stroke_width=5)
        self.y_label = T("firing rate", 20, MUTED).rotate(PI / 2)
        self.x_label = T("stimulus", 20, MUTED)
        self.x_label.add_background_rectangle(color=BG, opacity=1, buff=0.1).set_z_index(3)
        self.track = Rectangle(width=P_WIDTH, height=0.46, color=INK, stroke_width=2,
                               fill_color="#2a303b", fill_opacity=1)
        self.rat_shape = make_rat().set_z_index(5)
        self.rat = self.rat_shape.copy()
        self.line = Line(ORIGIN, UP, color=ACCENT, stroke_width=2.5).set_opacity(0.8)

        self.driver = Mobject()
        self.driver.add_updater(self.place)
        self.place()

    def base(self):
        return lerp(BASE_0, BASE_1, self.up.get_value())

    def tall(self):
        return lerp(TALL_0, TALL_1, self.up.get_value())

    def track_y(self):
        return lerp(TRACK_0, TRACK_1, self.up.get_value()) + self.lift.get_value()

    def curve_points(self, base, tall):
        return np.column_stack([self.xs, base + self.rate * tall, np.zeros(len(self.xs))])

    def place(self, _m=None):
        base, tall, track_y = self.base(), self.tall(), self.track_y()
        top = base + tall * 1.125
        self.x_axis.put_start_and_end_on([P_LEFT, base, 0], [P_LEFT + P_WIDTH, base, 0])
        self.y_axis.put_start_and_end_on([P_LEFT, base, 0], [P_LEFT, top, 0])
        self.curve.set_points_smoothly(self.curve_points(base, tall))
        self.y_label.move_to([P_LEFT - 0.4, base + tall / 2, 0])
        self.x_label.move_to([0, base - 0.4, 0])
        self.track.move_to([P_LEFT + P_WIDTH / 2, track_y, 0])
        x = P_LEFT + self.where.get_value() * P_WIDTH          # the full length of the axis
        shape = self.rat_shape.copy()
        if self.faces_left:
            shape.rotate(PI)
        self.rat.become(shape.move_to([x, track_y, 0]))
        self.rat.shift(RIGHT * (x - self.rat[5].get_x()))      # the recording device sits at x
        self.line.put_start_and_end_on([x, track_y, 0], [x, top, 0])

    def parts(self):
        """Everything, with the driver first so that all of it is redrawn each frame."""
        return [self.driver, self.x_axis, self.y_axis, self.curve, self.y_label, self.x_label,
                self.track, self.line, self.rat]


def video1(self):
    """Body of Video 1; `self` is the scene."""
    if True:
        stage = Stage(where=0.0)
        self.add(*stage.parts())
        self.wait(0.5)
        self.play(stage.where.animate(rate_func=linear).set_value(1), run_time=PASS_TIME)
        self.wait(0.5)


def video2(self, pause=lambda: None, lead=0.4):
    """Body of Video 2; `pause` is called at each point where a talk would stop.
    `lead` is how long the last frame of Video 1 is held before anything changes."""
    if True:
        self.clear()
        stage = Stage(where=1.0)                 # exactly the last frame of Video 1
        model = stage.model
        self.add(*stage.parts())
        if lead:
            self.wait(lead)

        # 1. the yellow line goes away at once; then the plot and the track move up
        #    while the rat slides back to the start (still facing forward)
        self.play(FadeOut(stage.line), run_time=0.15)
        self.play(stage.up.animate.set_value(1), stage.where.animate.set_value(0),
                  FadeOut(stage.x_label), run_time=1.8)
        self.wait(0.2)
        pause()

        # ---- the heat map: neurons sorted by where they fire on Day 1 ----
        day = ValueTracker(1.0)
        n_rows, n_cols = N_START, len(stage.rate)
        row_h = HEAT_H / n_rows
        centre_x = P_LEFT + P_WIDTH / 2

        def slot_y(k):
            return HEAT_TOP - (k + 0.5) * row_h

        rows = []
        for k in range(n_rows):
            im = ImageMobject(np.zeros((1, n_cols, 4), dtype=np.uint8))
            im.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
            im.stretch_to_fit_width(P_WIDTH).stretch_to_fit_height(row_h * 1.06)
            rows.append(im.move_to([centre_x, slot_y(k), 0]))

        shown = np.zeros(n_rows)                  # how visible each row is, 0 to 1

        def paint(_m=None):
            rgb = heat_rgb(model.activity(day.get_value()))
            for k, im in enumerate(rows):
                im.pixel_array[0, :, :3] = rgb[k]
                im.pixel_array[0, :, 3] = int(255 * shown[k])

        painter = Mobject()
        painter.add_updater(paint)
        paint()
        self.add(painter)

        # 2. the tuning curve turns into one row of colour, in a single move, and is gone.
        #    It peaks mid-track, so its row is in the middle of the heat map.
        ROW_Y = slot_y(FOLLOW)
        morph = ValueTracker(0.0)

        def flatness():                                              # 0 = full curve, 1 = flat
            return smooth(np.clip((morph.get_value() - 0.35) / 0.65, 0, 1))

        def twin_points():
            return stage.curve_points(lerp(BASE_1, ROW_Y, smooth(morph.get_value())),
                                      TALL_1 * (1 - flatness()))

        twin = VMobject(color=INK, stroke_width=5).set_points_smoothly(twin_points())
        twin.add_updater(lambda m: m.set_points_smoothly(twin_points()))
        strip = rows[FOLLOW]

        def colour_in(_m):                        # the colour comes in as the curve flattens
            shown[FOLLOW] = flatness()
            paint()

        strip.add_updater(colour_in)
        self.remove(stage.curve)
        self.add(strip, twin)
        self.play(morph.animate(rate_func=linear).set_value(1),
                  FadeOut(stage.x_axis), FadeOut(stage.y_axis), FadeOut(stage.y_label), run_time=1.6)
        twin.clear_updaters()
        strip.clear_updaters()
        shown[FOLLOW] = 1
        # the track and the rat settle at the top and stay there
        self.play(FadeOut(twin), stage.lift.animate.set_value(TRACK_TOP - TRACK_1), run_time=0.7)

        # only that one row for now, clearly marked
        pointer = Triangle(color=ACCENT, fill_opacity=1, stroke_width=0).scale(0.1).rotate(PI / 2)
        pointer.move_to([P_LEFT + P_WIDTH + 0.22, ROW_Y, 0])
        outline = Rectangle(width=P_WIDTH + 0.04, height=row_h * 1.5, color=ACCENT, stroke_width=1.8
                            ).move_to([centre_x, ROW_Y, 0]).set_z_index(4)
        frame = Rectangle(width=P_WIDTH + 0.04, height=HEAT_H + 0.04, color=MUTED, stroke_width=1.5
                          ).move_to([centre_x, HEAT_TOP - HEAT_H / 2, 0])
        y_label = T("neurons", 20, MUTED).rotate(PI / 2).move_to([P_LEFT - 0.4, HEAT_TOP - HEAT_H / 2, 0])
        x_label = T("stimulus", 20, MUTED).move_to([0, HEAT_TOP - HEAT_H - 0.35, 0])
        self.play(FadeIn(pointer), FadeIn(outline), FadeIn(frame), FadeIn(y_label), FadeIn(x_label),
                  run_time=0.6)
        self.wait(1.0)
        pause()

        # 3. the other neurons arrive row by row, as a wave travelling up and down from that row
        front = ValueTracker(0.0)                 # how many rows away the wave has reached
        others = [k for k in range(n_rows) if k != FOLLOW]

        def wave(_m=None):
            for k in others:
                side = np.sign(k - FOLLOW)
                arrived = smooth(np.clip((front.get_value() - abs(k - FOLLOW) + 1) / 2.5, 0, 1))
                shown[k] = arrived                # each row slides out from under its neighbour
                rows[k].set_y(slot_y(k) + side * (1 - arrived) * 2.5 * row_h)

            paint()

        waver = Mobject()
        waver.add_updater(wave)
        wave()
        self.add(waver, *[rows[k] for k in others])
        far = max(FOLLOW, n_rows - 1 - FOLLOW) + 2
        self.play(front.animate(rate_func=linear).set_value(far), run_time=WAVE_TIME)
        waver.clear_updaters()
        self.wait(0.6)
        pause()
        self.play(FadeOut(outline), FadeOut(pointer), run_time=0.6)   # the yellow marks go away
        self.wait(0.8)

        # 4. the days go by: the pattern drifts
        self.play(day.animate(rate_func=linear).set_value(DAYS), run_time=DRIFT_TIME)
        self.wait(1.0)
        pause()

        # 5. every row is one neuron: a small circle at the end of each row, and all of them
        #    send their signal on to a smaller group of neurons, the downstream region
        cell_x, down_x, n_down = P_LEFT + P_WIDTH + 0.32, 6.1, 7
        cells = VGroup(*[Circle(radius=row_h * 0.4, color=INK, stroke_width=1.2, fill_color=INK,
                                fill_opacity=0.35).move_to([cell_x, slot_y(k), 0]) for k in range(n_rows)])
        mid_y = HEAT_TOP - HEAT_H / 2
        down = VGroup(*[Circle(radius=0.15, color=ACCENT, stroke_width=2, fill_color=ACCENT,
                               fill_opacity=0.3).move_to([down_x, mid_y + (j - (n_down - 1) / 2) * 0.62, 0])
                        for j in range(n_down)])
        wires = VGroup(*[VGroup(*[Line(c.get_right(), d.get_left(), stroke_width=0.7, color=INK)
                                  .set_stroke(opacity=0.22) for d in down]) for c in cells])
        down_label = Paragraph("downstream", "region", font="Inter", font_size=17, color=MUTED,
                               alignment="center").next_to(down, UP, buff=0.3)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in cells], lag_ratio=0.04), run_time=1.6)
        self.wait(0.3)
        self.play(LaggedStart(*[Create(w, lag_ratio=0) for w in wires], lag_ratio=0.03),
                  LaggedStart(*[GrowFromCenter(d) for d in down], lag_ratio=0.1),
                  FadeIn(down_label), run_time=2.4)
        self.wait(0.6)


class Video1(Scene):
    def construct(self):
        video1(self)


class Video2(Scene):
    def construct(self):
        video2(self)
