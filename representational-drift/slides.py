"""
Slide deck (Manim Slides): from one tuning curve to the drifting heat map.

    manim-slides render slides.py DriftSlides
    manim-slides convert DriftSlides output/drift_slides.pptx

One PowerPoint slide per step:
    1  one neuron's tuning curve
    2  the curve becomes a strip of colour
    3  the strip becomes one row of the heat map (all neurons)
    4  a straight track appears on top; the mouse runs there and back
    5  the mouse keeps running (loops until the next click)
    6  the days go by: the heat map drifts
    7  the same neurons are re-sorted by where they fire on the last day
No day labels are drawn: they are added by hand in PowerPoint.
"""
import numpy as np
from manim import *
from manim_slides import Slide

from drift_model import DAYS, N, N_START, P, SEED, DriftModel
from scenes import ACCENT, INK, MUTED, T, heat_rgb, make_mouse

FOLLOW = 22           # the neuron whose tuning curve opens the deck
WIDTH = 0.42          # width of a tuning bump (track length = 2 * pi)
SPREAD = 1.5          # how much further bumps wander than on the round track
TRIP = 4.4            # seconds for the mouse to run there and back


class LinearDriftModel(DriftModel):
    """Same drift as DriftModel, but on a straight track (no wrap-around)."""

    def __init__(self, seed=SEED):
        super().__init__(seed)
        length = 2 * np.pi
        walk = SPREAD * (self.pref - self.pref[0])
        start = np.concatenate([np.linspace(0.06, 0.94, N_START) * length,
                                self.pref[0, N_START:]])
        p = np.abs(start + walk) % (2 * length)          # bounce off both ends
        self.pref = np.where(p > length, 2 * length - p, p)
        self.theta = np.linspace(0, length, P)

    def activity(self, t):
        pref = self._interp(self.pref, t)[:, None]
        gain = self._interp(self.gain, t)[:, None]
        return gain * np.exp(-(self.theta[None] - pref) ** 2 / (2 * WIDTH ** 2))


class DriftSlides(Slide):
    def construct(self):
        self.wait_time_between_slides = 0.1
        model = LinearDriftModel()
        day = ValueTracker(1.0)
        trip = ValueTracker(0.0)            # mouse: 0 -> 1 is there and back

        HW, HH = 8.4, 4.2                   # heat map width and height
        hc = np.array([0.25, -0.75, 0.0])   # heat map centre
        left, row_h = hc[0] - HW / 2, HH / N
        LABEL_Y = hc[1] - HH / 2 - 0.35
        TRACK_Y = 2.25

        def slot_y(k):
            return hc[1] + HH / 2 - (k + 0.5) * row_h

        def x_at(frac):                      # screen x of a track position 0-1
            return left + (0.5 + frac * (P - 1)) / P * HW

        # ------------------------------------------------ heat map rows ---
        rows = []
        for i in range(N):
            im = ImageMobject(np.zeros((1, P, 4), dtype=np.uint8))
            im.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
            im.stretch_to_fit_width(HW).stretch_to_fit_height(row_h * 1.06)
            im.move_to([hc[0], slot_y(i), 0])
            rows.append(im)

        def paint(_m=None):
            rgb = heat_rgb(model.activity(day.get_value()))
            for i, im in enumerate(rows):
                im.pixel_array[0, :, :3] = rgb[i]
                im.pixel_array[0, :, 3] = 255

        painter = Mobject()
        painter.add_updater(paint)
        paint()
        self.add(painter)

        frame = Rectangle(width=HW + 0.04, height=HH + 0.04, color=MUTED,
                          stroke_width=1.5).move_to(hc)
        x_label = T("position on the track", 20, MUTED).move_to([hc[0], LABEL_Y, 0])
        ends = VGroup(T("start", 17, MUTED).move_to([left + 0.3, LABEL_Y, 0]),
                      T("end", 17, MUTED).move_to([left + HW - 0.25, LABEL_Y, 0]))
        y_label = T("neurons, sorted by where they fire", 18, MUTED).rotate(PI / 2)
        y_label.move_to([left - 0.35, hc[1], 0])
        y_label2 = T("same neurons, sorted again today", 18, ACCENT).rotate(PI / 2)
        y_label2.move_to(y_label)

        # ------------------------------------- slide 1: one tuning curve ---
        rate = model.activity(1)[FOLLOW]
        BASE, TALL, STRIP_Y, STRIP_H = -1.7, 3.0, -2.25, 0.42
        xs = np.array([x_at(j / (P - 1)) for j in range(P)])
        squash = ValueTracker(1.0)          # 1 = full curve, 0 = flat, on the strip

        def curve_points():
            s = squash.get_value()
            y = s * (BASE + rate * TALL) + (1 - s) * STRIP_Y
            return np.column_stack([xs, y, np.zeros(P)])

        curve = VMobject(color=INK, stroke_width=5).set_points_smoothly(curve_points())
        x_axis = Line([left, BASE, 0], [left + HW, BASE, 0], color=MUTED, stroke_width=2)
        y_axis = Line([left, BASE, 0], [left, BASE + TALL + 0.3, 0], color=MUTED, stroke_width=2)
        rate_label = T("firing rate", 20, MUTED).rotate(PI / 2).move_to([left - 0.35, BASE + TALL / 2, 0])
        peak_x = xs[int(np.argmax(rate))]
        one = T("one neuron", 22, INK).move_to([peak_x + 1.5, BASE + TALL * 0.8, 0])

        self.play(Create(x_axis), Create(y_axis), FadeIn(rate_label), FadeIn(x_label),
                  FadeIn(ends), run_time=0.8)
        self.play(Create(curve), FadeIn(one), run_time=1.4)
        self.next_slide()

        # ------------------------- slide 2: the curve becomes a strip ---
        strip = rows[FOLLOW]
        strip.stretch_to_fit_height(STRIP_H).move_to([hc[0], STRIP_Y, 0])
        self.play(FadeIn(strip), run_time=0.9)
        self.wait(0.5)
        curve.add_updater(lambda m: m.set_points_smoothly(curve_points()))
        self.play(squash.animate.set_value(0), FadeOut(x_axis), FadeOut(y_axis),
                  FadeOut(rate_label), FadeOut(one), run_time=1.3)
        curve.clear_updaters()
        self.play(FadeOut(curve), run_time=0.5)
        self.next_slide()

        # ---------------- slide 3: the strip is one row of the heat map ---
        self.play(strip.animate.stretch_to_fit_height(row_h * 1.06)
                  .move_to([hc[0], slot_y(FOLLOW), 0]), run_time=1.2)
        others = [rows[i] for i in range(N) if i != FOLLOW]
        self.play(LaggedStart(*[FadeIn(r) for r in others], lag_ratio=0.03),
                  FadeIn(frame), FadeIn(y_label), run_time=2.2)
        pointer = Triangle(color=ACCENT, fill_opacity=1, stroke_width=0).scale(0.09).rotate(PI / 2)
        outline = Rectangle(width=HW + 0.02, height=row_h * 1.3, color=ACCENT, stroke_width=1.5)
        pointer.add_updater(lambda m: m.move_to([left + HW + 0.2, strip.get_y(), 0]))
        outline.add_updater(lambda m: m.move_to(strip))
        self.play(FadeIn(pointer), FadeIn(outline), run_time=0.5)
        self.next_slide()

        # ---------------------------- slide 4: the track and the mouse ---
        track = RoundedRectangle(width=HW + 0.5, height=0.62, corner_radius=0.31,
                                 color=MUTED, stroke_width=1.5, fill_color="#1a1f28",
                                 fill_opacity=1).move_to([hc[0], TRACK_Y, 0])
        track_label = T("the track", 18, MUTED).next_to(track, LEFT, buff=0.25)
        mouse_shape = make_mouse(0.8).set_z_index(5)
        animal = mouse_shape.copy()
        sweep = Line(ORIGIN, DOWN, color=WHITE, stroke_width=2).set_opacity(0.55)

        def run(_m=None):
            u = trip.get_value() % 1.0
            frac = 2 * u if u < 0.5 else 2 - 2 * u
            x = x_at(frac)
            shape = mouse_shape.copy() if u < 0.5 else mouse_shape.copy().rotate(PI)
            animal.become(shape.move_to([x, TRACK_Y, 0]))
            sweep.put_start_and_end_on([x, TRACK_Y - 0.31, 0], [x, hc[1] - HH / 2, 0])

        runner = Mobject()
        runner.add_updater(run)
        run()
        self.play(FadeIn(track), FadeIn(track_label), run_time=0.8)
        self.add(runner)
        self.play(FadeIn(animal), FadeIn(sweep), run_time=0.5)
        self.play(trip.animate(rate_func=linear).set_value(1), run_time=TRIP)
        self.next_slide(loop=True)

        # --------------------- slide 5: keeps running until next click ---
        self.play(trip.animate(rate_func=linear).set_value(2), run_time=TRIP)
        self.next_slide()

        # -------------------------------------- slide 6: the days go by ---
        self.play(day.animate(rate_func=linear).set_value(DAYS),
                  trip.animate(rate_func=linear).set_value(6), run_time=4 * TRIP)
        self.next_slide()

        # ---------------------------------------- slide 7: sort again ---
        order = model.order_by_day(DAYS)
        moves = [rows[i].animate.set_y(slot_y(k)) for k, i in enumerate(order)]
        self.play(*moves, FadeOut(y_label), FadeIn(y_label2),
                  trip.animate(rate_func=linear).set_value(6 + 2.6 / TRIP), run_time=2.6)
        self.play(trip.animate(rate_func=linear).set_value(7), run_time=TRIP - 2.6)
