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
Then the heat map and the track shrink to the left and a network appears on the right:
a column of drifting neurons joined straight to the behavior (a small chart). The
heat map is sorted again, and drifts again: the neurons change, yet the behavior
stays the same.
"""
import numpy as np
from manim import *

from drift_model import DAYS, FOLLOW, N_START, WIDTH, LinearDriftModel
from scenes import ACCENT, BG, INK, MUTED, T, heat_rgb

FIXED_NAME = "fixed decoder"      # the small grey label of the decoder line in the behavior chart

P_LEFT, P_WIDTH = -4.6, 9.2      # left edge and width shared by plot, track and heat map
PASS_TIME = 5                    # seconds for the rat's single pass along the track

# layout before (Video 1) and after (end of Video 2) the move up
BASE_0, TALL_0, TRACK_0 = 0.3, 2.8, -2.3
BASE_1, TALL_1, TRACK_1 = 2.05, 1.5, 1.35
TRACK_TOP = 3.25                 # where the track rests while the heat map plays
HEAT_TOP, HEAT_H = 2.6, 5.7      # heat map: top edge and height
WAVE_TIME = 3.5                  # seconds for the heat map to spread out row by row
DRIFT_TIME = 12                  # seconds for the heat map to drift over all the days
# late in Video 2 the heat map and the track get narrower (same height) and move left, to make
# room for a network: widths are scaled by SQUEEZE around ANCHOR, then everything moves by MOVE
SQUEEZE, ANCHOR, MOVE = 0.62, np.array([-4.6, -0.25, 0.0]), np.array([-1.45, 0.0, 0.0])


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


def make_mouse_face(width=1.3):
    """The face of a mouse, seen from the front: big round ears, eyes, nose and whiskers."""
    fur, pink, dark = "#eceef2", "#ffb3c1", "#1a1d24"
    ears = VGroup()
    for side in (-1, 1):
        ears.add(Circle(radius=0.36, color=fur, fill_opacity=1, stroke_width=0).move_to([side * 0.5, 0.42, 0]),
                 Circle(radius=0.22, color=pink, fill_opacity=1, stroke_width=0).move_to([side * 0.5, 0.42, 0]))
    head = Ellipse(width=1.15, height=1.0, color=fur, fill_opacity=1, stroke_width=0)
    eyes = VGroup(*[Dot([side * 0.24, 0.08, 0], radius=0.075, color=dark) for side in (-1, 1)])
    shine = VGroup(*[Dot([side * 0.24 + 0.025, 0.105, 0], radius=0.022, color=WHITE) for side in (-1, 1)])
    nose = Ellipse(width=0.17, height=0.12, color=pink, fill_opacity=1, stroke_width=0).move_to([0, -0.2, 0])
    mouth = VGroup(ArcBetweenPoints([0, -0.26, 0], [-0.13, -0.33, 0], angle=-1.2, color=dark, stroke_width=2),
                   ArcBetweenPoints([0, -0.26, 0], [0.13, -0.33, 0], angle=1.2, color=dark, stroke_width=2))
    whiskers = VGroup(*[Line([side * 0.2, -0.22, 0], [side * 0.72, -0.22 + tilt, 0], color="#aeb4bf",
                             stroke_width=1.6) for side in (-1, 1) for tilt in (0.12, 0.0, -0.12)])
    face = VGroup(ears, head, whiskers, eyes, shine, nose, mouth)
    return face.scale(width / face.width)


def make_steady_chart(width=1.5):
    """A small chart of performance over time: the line wobbles, but stays at the same level.

    Returns the chart and a function `run(phase)` that lets time pass (the line scrolls by).
    """
    axes = VGroup(Line([-0.6, -0.45, 0], [-0.6, 0.5, 0]), Line([-0.6, -0.45, 0], [0.7, -0.45, 0]))
    axes.set_stroke(MUTED, 2.5)
    level = DashedLine([-0.6, 0.24, 0], [0.7, 0.24, 0], color=MUTED, stroke_width=1.5, dash_length=0.06)
    level.set_opacity(0.6)
    line = VMobject(color=ACCENT, stroke_width=4)
    dot = Dot(radius=0.07, color=ACCENT)
    chart = VGroup(axes, level, line, dot)
    chart.scale(width / axes.width)

    def wobble(u):                               # small ups and downs around zero
        return (0.5 * np.sin(1.7 * u) + 0.3 * np.sin(3.1 * u + 1.0) + 0.2 * np.sin(5.3 * u + 2.0))

    def run(phase):
        corner, wide, tall = axes[1].get_start(), axes[1].get_length(), axes[0].get_length()
        xs = np.linspace(0.06, 0.9, 40)
        # the trace scrolls to the left; it is flat at first, and the ups and downs come in from the right
        def value(x):
            u = phase + 9 * x
            grow = np.clip((u - 9.6) / 2.5, 0, 1)
            return 0.725 + 0.085 * grow * grow * (3 - 2 * grow) * wobble(u)
        points = [corner + [wide * x, tall * value(x), 0] for x in xs]
        line.set_points_smoothly(points)
        dot.move_to(points[-1])                  # the newest value

    run(0.0)
    return chart, run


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
        self.squeeze = ValueTracker(0.0)         # 0 = full size, 1 = shrunk to the left (Video 2)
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

    def zoom(self):
        return lerp(1.0, SQUEEZE, self.squeeze.get_value())

    def view(self, point):
        """Where `point` ends up once the picture has shrunk to the left."""
        p = np.array(point, dtype=float)
        p[0] = ANCHOR[0] + self.zoom() * (p[0] - ANCHOR[0])            # only the width shrinks
        return p + self.squeeze.get_value() * MOVE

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
        k = self.zoom()
        self.track.stretch_to_fit_width(P_WIDTH * k)
        self.track.move_to(self.view([P_LEFT + P_WIDTH / 2, track_y, 0]))
        x = P_LEFT + self.where.get_value() * P_WIDTH          # the full length of the axis
        shape = self.rat_shape.copy()
        if self.faces_left:
            shape.rotate(PI)
        spot = self.view([x, track_y, 0])
        self.rat.become(shape.move_to(spot))
        self.rat.shift(RIGHT * (spot[0] - self.rat[5].get_x()))      # the recording device sits at x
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

        source = [lambda: model.activity(day.get_value())]       # what the heat map shows right now

        def paint(_m=None):
            rgb = heat_rgb(source[0]())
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

        # 5. the heat map and the track get narrower (same height) and move left, and a network
        #    appears on the right: a column of drifting neurons as tall as the heat map, joined
        #    straight to the behavior (a small chart with a flat line)
        self.play(Group(*rows, frame).animate.stretch(SQUEEZE, 0, about_point=ANCHOR).shift(MOVE),
                  y_label.animate.shift(MOVE),
                  x_label.animate.move_to([ANCHOR[0] + SQUEEZE * P_WIDTH / 2 + MOVE[0], x_label.get_y(), 0]),
                  stage.squeeze.animate.set_value(1.0), run_time=1.6)

        net_y = HEAT_TOP - HEAT_H / 2             # the network is centred on the heat map
        n_cells = 12
        chosen = np.linspace(2, n_rows - 3, n_cells).astype(int)       # the neurons that are drawn
        pref10, gain10 = model.pref[-1, :n_rows], model.gain[-1, :n_rows]
        top_gain = float(model.gain[:, :n_rows].max())

        def column(x, n, gap, radius):
            return VGroup(*[Circle(radius=radius, color=INK, stroke_width=2.5, fill_color=INK, fill_opacity=0.3)
                            .move_to([x, net_y + ((n - 1) / 2 - j) * gap, 0]) for j in range(n)])

        cells = column(0.65, n_cells, HEAT_H / n_cells, 0.16)          # top to bottom of the heat map
        mouse, run_chart = make_steady_chart(2.0)                  # behavior: steady performance
        mouse.move_to([4.6, net_y, 0])
        run_chart(0.0)
        # the behavior line itself is held back: it is only shown by the last click of this video,
        # after the fixed decoder (first what one would expect, then the surprise)
        trace = VGroup(mouse[2], mouse[3])
        mouse.remove(*trace)
        entry = mouse.get_left() + LEFT * 0.12                     # where the lines meet the chart
        # the drifting neurons connect straight to the behavior
        wires_1 = VGroup(*[Line(c.get_right(), entry, stroke_width=1.6, color=INK).set_stroke(opacity=0.3)
                           for c in cells])
        labels = VGroup(Paragraph("drifting", "neurons", font="Inter", font_size=22, color=MUTED,
                                  alignment="center").next_to(cells, UP, buff=0.2),
                        T("behavior", 22, MUTED).next_to(mouse, UP, buff=0.35))
        rng = np.random.default_rng(7)
        rng.uniform(0, 1, (5, n_cells))           # (kept so that the random turnover below stays the same)
        gain_now = [gain10]

        # Each circle reads its own row of the heat map: how strongly that neuron fires right now
        # (the peak of its row). An S-shaped curve sharpens the contrast, so a change in the row
        # shows up as a clear change in brightness.
        def squash(x, middle, steep):
            return 1 / (1 + np.exp(-steep * (x - middle)))

        def cell_values(rows):                    # rows: what the heat map shows now
            return squash(rows[chosen].max(axis=1) / top_gain, 0.45, 11)

        def light_up(_m=None):                    # brighter circle and brighter line = more active
            v = cell_values(source[0]())
            for c, line, value in zip(cells, wires_1, v):
                c.set_fill(INK, 0.04 + 0.96 * value)
                line.set_stroke(opacity=0.07 + 0.75 * value)

        light_up()
        self.play(LaggedStart(*[GrowFromCenter(c) for c in cells], lag_ratio=0.06), FadeIn(labels[0]),
                  run_time=1.0)
        self.play(Create(wires_1, lag_ratio=0.03), FadeIn(mouse, scale=0.6), FadeIn(labels[1]), run_time=1.3)
        self.wait(0.5)
        pause()

        # 6. sort the heat map again: neurons ordered by where they fire now (silent ones last)
        awake = gain10 > 0.3
        order = sorted(range(n_rows), key=lambda k: (not awake[k], pref10[k]))
        rank = np.empty(n_rows, dtype=int)
        rank[order] = np.arange(n_rows)
        sorting = ValueTracker(0.0)

        def sort_rows(_m=None):
            for k in range(n_rows):
                rows[k].set_y(lerp(slot_y(k), slot_y(rank[k]), smooth(sorting.get_value())))

        sorter = Mobject()
        sorter.add_updater(sort_rows)
        self.add(sorter)
        self.play(sorting.animate(rate_func=linear).set_value(1), run_time=2.2)
        sorter.clear_updaters()
        self.wait(0.5)
        pause()

        # 7. and it drifts again, this time as a real turnover: one neuron after another stops
        #    firing at its old place and starts firing at a new, random place (or falls silent, or
        #    wakes up). The neurons that drive the behavior change, yet the behavior stays
        #    the same.
        length = 2 * np.pi
        new_pref = rng.uniform(0.04, 0.96, n_rows) * length          # anywhere on the track
        on_next = np.where(awake, rng.random(n_rows) < 0.7, rng.random(n_rows) < 0.6)
        new_gain = np.where(on_next, rng.uniform(0.6, 1.0, n_rows) * top_gain, 0.0)
        switch_at = rng.uniform(0.0, 0.72, n_rows)                   # when each neuron changes over
        again = ValueTracker(0.0)                                    # 0 = before, 1 = all changed

        def bumps(pref, gain):
            return gain[:, None] * np.exp(-(model.theta[None] - pref[:, None]) ** 2 / (2 * WIDTH ** 2))

        old_map, new_map = bumps(pref10, gain10), bumps(new_pref, new_gain)

        def second_drift():
            w = np.clip((again.get_value() - switch_at) / 0.28, 0, 1)
            w = w * w * (3 - 2 * w)                                  # ease in and out
            gain_now[0] = (1 - w) * gain10 + w * new_gain
            return (1 - w)[:, None] * old_map + w[:, None] * new_map

        source[0] = second_drift
        def tick(_m=None):                        # circles change (the behavior line runs on, not shown yet)
            light_up()
            run_chart(16 * again.get_value())

        lighter = Mobject()
        lighter.add_updater(tick)
        self.add(lighter)
        self.play(again.animate(rate_func=linear).set_value(1.0), run_time=8)
        pause()

        # 7b. one more click, after the drift: a thin grey line is drawn into the (still empty)
        #     behavior chart. It is what a decoder that was fixed before the drift would have read
        #     out: it starts at the dashed level and falls away. This is what one would expect.
        chart_axes = mouse[0]
        corner, wide, tall = chart_axes[1].get_start(), chart_axes[1].get_length(), chart_axes[0].get_length()

        def fall(x):
            return 0.725 - 0.53 / (1 + np.exp(-(x - 0.5) / 0.085)) + 0.012 * np.sin(38 * x)

        fixed = DashedVMobject(
            VMobject().set_points_smoothly([corner + np.array([wide * x, tall * fall(x), 0])
                                            for x in np.linspace(0.06, 0.9, 60)]),
            num_dashes=26, dashed_ratio=0.6).set_stroke(MUTED, 2.5)
        fixed.set_z_index(-1)                                        # under the behavior line
        # to the right of where the dashed line ends, on two lines so it stays inside the frame
        fixed_label = VGroup(*[T(w, 18, MUTED) for w in FIXED_NAME.split(" ")]).arrange(DOWN, buff=0.07, aligned_edge=LEFT)
        fixed_label.next_to(corner + np.array([wide * 0.9, tall * fall(0.9), 0]), RIGHT, buff=0.14)
        # it is simply there after the click (the page shows this short piece's last frame at once)
        lighter.clear_updaters()
        self.add(fixed, fixed_label)
        self.wait(0.3)
        pause()

        # 7c. the next click is the surprise: the behavior line appears, and it has stayed at its level
        run_chart(16.0)
        self.add(trace)
        self.wait(0.3)
        pause()

        # 8. three pieces that can play round and round, the same but for the lines in the chart:
        #    with both lines (after the last click), with the fixed decoder only (after its click),
        #    and with an empty chart (after the drift, before those clicks).
        #    a piece that can play round and round until the next click: the turnover goes on,
        #    through three more random states and back to where this piece started, so that its
        #    last frame is its first frame. The behavior line wobbles on at the same level.
        states = [(new_pref, new_gain)]
        for _ in range(3):
            on = rng.random(n_rows) < 0.65
            states.append((rng.uniform(0.04, 0.96, n_rows) * length,
                           np.where(on, rng.uniform(0.6, 1.0, n_rows) * top_gain, 0.0)))
        states.append(states[0])
        maps = [bumps(pr, g) for pr, g in states]
        switches = [rng.uniform(0.0, 0.72, n_rows) for _ in range(4)]
        around = ValueTracker(0.0)                                   # 0 to 4: four turnovers

        def loop_drift():
            v = min(around.get_value(), 3.999999)
            k, part = int(v), v - int(v)
            w = np.clip((part - switches[k]) / 0.28, 0, 1)
            w = w * w * (3 - 2 * w)
            gain_now[0] = (1 - w) * states[k][1] + w * states[k + 1][1]
            return (1 - w)[:, None] * maps[k] + w[:, None] * maps[k + 1]

        source[0] = loop_drift

        def tick_loop(_m=None):                  # the wobble repeats exactly after 20 pi
            light_up()
            run_chart(16.0 + 20 * np.pi * around.get_value() / 4)

        lighter.clear_updaters()
        lighter.add_updater(tick_loop)
        self.play(around.animate(rate_func=linear).set_value(4.0), run_time=31.4)   # behavior and fixed decoder
        pause()
        self.remove(trace)
        around.set_value(0.0)
        tick_loop()
        self.play(around.animate(rate_func=linear).set_value(4.0), run_time=31.4)   # the fixed decoder only
        pause()
        self.remove(fixed, fixed_label)
        around.set_value(0.0)
        tick_loop()
        self.play(around.animate(rate_func=linear).set_value(4.0), run_time=31.4)   # an empty chart
        lighter.clear_updaters()


class Video1(Scene):
    def construct(self):
        video1(self)


class Video2(Scene):
    def construct(self):
        video2(self)
