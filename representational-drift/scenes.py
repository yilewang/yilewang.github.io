"""
Manim animation of representational drift, Day 1 -> Day 10.

One scene, three columns:
    the task (same every day) | heat map of all neurons | 20 stacked tuning curves
followed by the "re-sort the neurons" step on Day 10.

Render with:   ./render.sh
(no LaTeX needed - all labels use plain Text)
"""
import colorsys

import numpy as np
from manim import *

from drift_model import DAYS, N, P, DriftModel

# ----------------------------------------------------------------- style ---
BG = "#0e1116"
INK = "#e6e9ef"
MUTED = "#8b93a1"
ACCENT = "#ffd166"
SHOWN = 20          # how many neurons get a tuning curve in the third column
FONT = "Inter"
config.background_color = BG

MAGMA = np.array([
    [0, 0, 4], [29, 17, 71], [81, 18, 124], [130, 38, 129], [183, 55, 121],
    [231, 82, 99], [252, 137, 97], [254, 196, 136], [252, 253, 191],
], dtype=float)


def heat_rgb(values):
    """Map activity values (0-1) to magma colours (uint8, shape (..., 3))."""
    v = np.clip(np.asarray(values), 0, 1) * (len(MAGMA) - 1)
    lo = np.clip(np.floor(v).astype(int), 0, len(MAGMA) - 2)
    f = (v - lo)[..., None]
    return ((1 - f) * MAGMA[lo] + f * MAGMA[lo + 1]).astype(np.uint8)


def pos_color(theta):
    """One colour per track position."""
    r, g, b = colorsys.hsv_to_rgb((theta / (2 * np.pi)) % 1.0, 0.62, 1.0)
    return rgb_to_color([r, g, b])


def T(text, size=22, color=INK, weight=NORMAL):
    return Text(text, font=FONT, font_size=size, color=color, weight=weight)


def make_mouse(length=0.62):
    """A small top-down mouse drawn from simple shapes, facing right."""
    fur, pink = "#f2f3f5", "#ffb3c1"
    tail = ArcBetweenPoints([-0.30, 0, 0], [-0.62, 0.10, 0], angle=-1.2, color=pink, stroke_width=3)
    body = Ellipse(width=0.52, height=0.32, color=fur, fill_opacity=1, stroke_width=0).shift(LEFT * 0.06)
    head = Ellipse(width=0.30, height=0.24, color=fur, fill_opacity=1, stroke_width=0).shift(RIGHT * 0.22)
    ears = VGroup(*[Circle(radius=0.075, color=pink, fill_opacity=1, stroke_width=0).move_to([0.14, y, 0])
                    for y in (0.13, -0.13)])
    nose = Dot([0.37, 0, 0], radius=0.03, color=pink)
    mouse = VGroup(tail, ears, body, head, nose)
    mouse.scale(length / mouse.width)
    return mouse


def day_stack(make, where):
    """Ten texts (one per day) at the same place; show one at a time."""
    group = Group(*[make(d) for d in range(1, DAYS + 1)])
    for m in group:
        where(m)
        m.set_opacity(0)
    return group


def show_only(group, k):
    for j, m in enumerate(group):
        m.set_opacity(1 if j == k else 0)


class DriftMain(Scene):
    def construct(self):
        model = DriftModel()
        day = ValueTracker(1.0)
        self.lap = 0.0                      # animal position, in laps
        LAP_TIME = 2.4

        # ---------------------------------------------------- title card ---
        title = T("Representational drift", 52, weight=BOLD)
        sub = T("The behavior stays the same. The neurons underneath keep changing.",
                26, MUTED).next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title, shift=UP * 0.2), run_time=0.8)
        self.play(FadeIn(sub), run_time=0.8)
        self.wait(1.8)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # -------------------------------------------------------- header ---
        day_text = day_stack(lambda d: T(f"Day {d}", 40, weight=BOLD),
                             lambda m: m.move_to([0, 3.45, 0]))
        ticks = VGroup(*[Dot(radius=0.07, color=MUTED) for _ in range(DAYS)])
        ticks.arrange(RIGHT, buff=0.22).move_to([0, 2.93, 0])

        PY = -0.2                # centre height of the three columns
        HH = 4.3                 # their height
        TITLE_Y, LABEL_Y = 2.35, -2.72

        # ------------------------------------------------ 1: the task ---
        tc = np.array([-4.95, PY, 0.0])
        R = 1.45
        track = VGroup(*[
            Arc(radius=R, start_angle=a, angle=2 * np.pi / 72 + 0.01,
                color=pos_color(a), stroke_width=12).move_arc_center_to(tc)
            for a in np.linspace(0, 2 * np.pi, 72, endpoint=False)])
        mouse_shape = make_mouse(0.95).set_z_index(5)
        animal = mouse_shape.copy()
        t_title = T("The task", 24, weight=BOLD).move_to([tc[0], TITLE_Y, 0])
        t_mid = T("one lap", 18, MUTED).move_to(tc)
        t_sub = T("same lap, every day", 17, MUTED).move_to([tc[0], LABEL_Y, 0])

        # ---------------------------------------------- 2: heat map ---
        HW = 4.3
        hc = np.array([0.0, PY, 0.0])
        row_h = HH / N

        def slot_y(k):                               # y of the k-th row slot
            return hc[1] + HH / 2 - (k + 0.5) * row_h

        rows = []
        for i in range(N):
            im = ImageMobject(np.zeros((1, P, 4), dtype=np.uint8))
            im.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
            im.stretch_to_fit_width(HW).stretch_to_fit_height(row_h * 1.06)
            im.move_to([hc[0], slot_y(i), 0])
            rows.append(im)
        heat = Group(*rows)
        frame = Rectangle(width=HW + 0.04, height=HH + 0.04, color=MUTED, stroke_width=1.5).move_to(hc)
        h_title = T("All the neurons", 24, weight=BOLD).move_to([0, TITLE_Y, 0])
        h_x = T("position on the track", 17, MUTED).move_to([0, LABEL_Y, 0])
        h_y = T("neurons, sorted by Day 1", 17, MUTED).rotate(PI / 2).move_to([-HW / 2 - 0.3, PY, 0])
        h_y2 = T("same neurons, sorted by Day 10", 17, ACCENT).rotate(PI / 2).move_to(h_y)
        sweep = Line(UP * HH / 2, DOWN * HH / 2, color=WHITE, stroke_width=1.5).set_opacity(0.5)

        # ------------------------------- 3: stacked tuning curves ---
        # SHOWN neurons, evenly picked from the heat map rows, top to bottom.
        shown = [int(round(v)) for v in np.linspace(0, N - 1, SHOWN)]
        PW = 3.5
        px0 = 4.95 - PW / 2
        slot = HH / SHOWN
        CH = slot * 1.4                               # height of a full-strength bump

        def trace_y(k):                               # baseline of the k-th trace slot
            return PY + HH / 2 - (k + 1) * slot + 0.03

        def curve_points(values, base):
            x = px0 + np.arange(P + 1) / P * PW
            v = np.append(values, values[0])
            return np.column_stack([x, base + v * CH, np.zeros(P + 1)])

        guides = VGroup(*[Line([px0, trace_y(k), 0], [px0 + PW, trace_y(k), 0],
                               color=MUTED, stroke_width=1).set_opacity(0.35) for k in range(SHOWN)])
        # an invisible anchor per trace; moving it moves the trace (used by the re-sort)
        anchors = [Dot(radius=0.01).set_opacity(0).move_to([px0, trace_y(k), 0]) for k in range(SHOWN)]
        curves = VGroup(*[VMobject(color=INK, stroke_width=2.6) for _ in shown])
        axis = Line([px0, PY - HH / 2, 0], [px0 + PW, PY - HH / 2, 0], color=INK, stroke_width=2)
        tick_marks = VGroup()
        for deg in (0, 90, 180, 270, 360):
            x = px0 + deg / 360 * PW
            tick_marks.add(Line([x, PY - HH / 2, 0], [x, PY - HH / 2 - 0.08, 0], color=INK, stroke_width=2))
            tick_marks.add(T(f"{deg}°", 14, MUTED).move_to([x, PY - HH / 2 - 0.25, 0]))
        band = Rectangle(width=0.14, height=HH, stroke_width=0, fill_color="#4cc9f0", fill_opacity=0.28)
        c_title = T(f"{SHOWN} of these neurons", 24, weight=BOLD).move_to([4.95, TITLE_Y, 0])
        c_x = T("position on the track", 17, MUTED).move_to([4.95, LABEL_Y - 0.15, 0])
        c_y = T("neuron", 17, MUTED).rotate(PI / 2).move_to([px0 - 0.3, PY, 0])

        # ---------------------------------------------- live updating ---
        def refresh(_m=None, dt=0):
            t = day.get_value()
            k = int(np.clip(round(t), 1, DAYS)) - 1
            self.lap = (self.lap + dt / LAP_TIME) % 1.0
            ang = self.lap * 2 * np.pi

            x = model.activity(t)
            rgb = heat_rgb(x)
            for i, im in enumerate(rows):
                im.pixel_array[0, :, :3] = rgb[i]
                im.pixel_array[0, :, 3] = 255
            for cv, i, an in zip(curves, shown, anchors):
                cv.set_points_as_corners(curve_points(x[i], an.get_y()))

            animal.become(mouse_shape.copy().rotate(ang + PI / 2)      # face the way it runs
                          .move_to(tc + R * np.array([np.cos(ang), np.sin(ang), 0])))
            band.move_to([px0 + self.lap * PW, PY, 0])
            sweep.move_to([hc[0] - HW / 2 + self.lap * HW, hc[1], 0])

            for group in (day_text,):
                show_only(group, k)
            for j, tick in enumerate(ticks):
                tick.set_color(ACCENT if j <= k else MUTED)

        driver = Mobject()
        driver.add_updater(refresh)
        refresh()

        caption_pos = [0, -3.62, 0]
        self.caption = None

        def say(text, color=INK):
            new = T(text, 23, color).move_to(caption_pos)
            anims = [FadeIn(new)]
            if self.caption is not None:
                anims.append(FadeOut(self.caption))
            self.caption = new
            return anims

        # ------------------------------------------------------- Day 1 ---
        everything = Group(
            day_text, ticks, track, t_title, t_mid, t_sub, heat, frame, h_title, h_x, h_y,
            band, guides, curves, axis, tick_marks, c_title, c_x, c_y, *anchors, animal, sweep)
        self.add(driver)
        self.play(FadeIn(everything), run_time=1.0)
        self.play(*say("Day 1: each neuron fires at its own spot on the track."), run_time=0.6)
        self.wait(2.6)
        self.play(*say("As the mouse runs, a marker shows its position in all three views."),
                  run_time=0.6)
        self.wait(3.2)

        # -------------------------------------------------- Days 2..10 ---
        lines = {
            2: "Now the days go by. Same track, same behavior...",
            4: "...but neurons shift their favorite spot, fade out, or switch on.",
            8: "One neuron does not stand for one thing forever.",
        }
        for d in range(2, DAYS + 1):
            anims = [day.animate(rate_func=smooth).set_value(d)]
            if d in lines:
                anims += say(lines[d])
            self.play(*anims, run_time=1.5)
            self.wait(0.9)
        self.wait(0.6)

        # ---------------------------------------------- re-sort step ---
        self.play(*say("Sorted the Day 1 way, Day 10 looks like a mess."), run_time=0.6)
        self.wait(2.0)
        order = model.order_by_day(DAYS)
        moves = [rows[i].animate.set_y(slot_y(k)) for k, i in enumerate(order)]
        # the stacked traces follow the same new order
        rank = {int(i): k for k, i in enumerate(order)}
        new_slot = np.argsort(np.argsort([rank[i] for i in shown]))
        moves += [an.animate.set_y(trace_y(int(k))) for an, k in zip(anchors, new_slot)]
        self.play(*moves, FadeOut(h_y), FadeIn(h_y2),
                  *say("Re-sort the same neurons by where they fire today...", ACCENT),
                  run_time=2.4)
        self.wait(0.8)
        self.play(*say("...and the map is back. It is just carried by different neurons.", ACCENT),
                  run_time=0.6)
        self.wait(3.2)
        driver.clear_updaters()
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
