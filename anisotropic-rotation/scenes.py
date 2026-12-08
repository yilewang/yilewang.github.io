"""
Manim animation: a rotation with a different speed for each mode,
and why Procrustes alignment still closes the gap.

Three acts in one scene:
  1. The usual Procrustes picture: one cloud, one turn, turned back.
  2. Three modes of one representation, each turning at its own speed.
  3. Procrustes undoes all three turns with a single matrix.

Render with:   ./render.sh
(no LaTeX needed - all labels use plain Text)
"""
import colorsys

import numpy as np
from manim import *

from rotation_model import DAYS, RATES_DEG, SIZES, RotationModel

BG = "#0e1116"
INK = "#e6e9ef"
MUTED = "#8b93a1"
ACCENT = "#ffd166"
MODE_COLORS = ["#ffd166", "#4cc9f0", "#ff8fa3"]
MODE_NAMES = ["Mode 1 (biggest)", "Mode 2", "Mode 3 (smallest)"]
FONT = "Inter"
config.background_color = BG


def T(text, size=22, color=INK, weight=NORMAL):
    return Text(text, font=FONT, font_size=size, color=color, weight=weight)


def hue(frac):
    r, g, b = colorsys.hsv_to_rgb(frac % 1.0, 0.62, 1.0)
    return rgb_to_color([r, g, b])


def polar(center, radius, deg):
    a = np.radians(deg)
    return np.array(center) + radius * np.array([np.cos(a), np.sin(a), 0.0])


class AnisotropicRotation(Scene):
    def construct(self):
        model = RotationModel()
        day = ValueTracker(1.0)        # 1 .. DAYS
        undo = ValueTracker(0.0)       # 0 = raw data, 1 = after Procrustes

        # ------------------------------------------------ shared parts ---
        day_text = Group(*[T(f"Day {d}", 40, weight=BOLD).move_to([0, 3.45, 0]) for d in range(1, DAYS + 1)])
        ticks = VGroup(*[Dot(radius=0.07, color=MUTED) for _ in range(DAYS)])
        ticks.arrange(RIGHT, buff=0.22).move_to([0, 2.93, 0])

        def header_update(_m=None):
            k = int(np.clip(round(day.get_value()), 1, DAYS)) - 1
            for j, m in enumerate(day_text):
                m.set_opacity(1 if j == k else 0)
            for j, tick in enumerate(ticks):
                tick.set_color(ACCENT if j <= k else MUTED)

        header = Mobject()
        header.add_updater(header_update)
        header_update()

        self.caption = None

        def say(text, color=INK):
            new = T(text, 23, color).move_to([0, -3.55, 0])
            anims = [FadeIn(new)]
            if self.caption is not None:
                anims.append(FadeOut(self.caption))
            self.caption = new
            return anims

        def run_days(per_day=1.0, pause=0.25, lines=None):
            for d in range(2, DAYS + 1):
                anims = [day.animate(rate_func=smooth).set_value(d)]
                if lines and d in lines:
                    anims += say(lines[d])
                self.play(*anims, run_time=per_day)
                self.wait(pause)

        # ---------------------------------------------------- title card ---
        title = T("When a rotation has more than one speed", 46, weight=BOLD)
        sub = T("Procrustes alignment can close the gap and still hide what happened.",
                25, MUTED).next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title, shift=UP * 0.2), run_time=0.8)
        self.play(FadeIn(sub), run_time=0.8)
        self.wait(2.0)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # =============================================== act 1: one turn ==
        ONE_RATE = 9.0                                  # degrees per day
        cc = np.array([0.0, -0.25, 0.0])
        n_pts = 40
        s = np.linspace(0, 2 * np.pi, n_pts, endpoint=False)
        shape = np.column_stack([1.9 * np.cos(s) + 0.35 * np.cos(2 * s),
                                 1.15 * np.sin(s) + 0.25 * np.sin(3 * s), np.zeros(n_pts)])
        ghost = VGroup(*[Dot(cc + p, radius=0.05, color=MUTED).set_opacity(0.55) for p in shape])
        cloud = VGroup(*[Dot(radius=0.085, color=hue(i / n_pts)) for i in range(n_pts)])
        a1_title = T("The usual picture", 24, weight=BOLD).move_to([0, 2.3, 0])
        a1_key = VGroup(
            VGroup(Dot(radius=0.05, color=MUTED), T("Day 1", 17, MUTED)).arrange(RIGHT, buff=0.12),
            VGroup(Dot(radius=0.085, color=hue(0.55)), T("today", 17, MUTED)).arrange(RIGHT, buff=0.12),
        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([-4.6, 0.6, 0])
        turn_text = always_redraw(lambda: T(
            f"turned by {ONE_RATE * (day.get_value() - 1) * (1 - undo.get_value()):.0f}°", 22, INK
        ).move_to([4.5, 0.6, 0]))

        def cloud_update(_m=None):
            a = np.radians(ONE_RATE * (day.get_value() - 1) * (1 - undo.get_value()))
            rot = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
            for dot, p in zip(cloud, shape):
                dot.move_to(cc + rot @ p)

        cloud.add_updater(cloud_update)
        cloud_update()

        self.add(header)
        self.play(FadeIn(day_text), FadeIn(ticks), FadeIn(a1_title), FadeIn(ghost), FadeIn(cloud),
                  FadeIn(a1_key), FadeIn(turn_text), run_time=0.9)
        self.play(*say("Each point is the population response to one stimulus."), run_time=0.6)
        self.wait(2.4)
        run_days(per_day=0.75, pause=0.15,
                 lines={2: "Over days the whole cloud turns, like one rigid object."})
        self.wait(0.8)
        self.play(*say("Procrustes alignment: find the one turn that puts it back.", ACCENT), run_time=0.6)
        self.wait(0.8)
        self.play(undo.animate.set_value(1), run_time=2.0)
        self.play(*say("The gap is closed. One angle described everything.", ACCENT), run_time=0.6)
        self.wait(2.4)
        cloud.clear_updaters()
        self.play(FadeOut(a1_title), FadeOut(ghost), FadeOut(cloud), FadeOut(a1_key), FadeOut(turn_text),
                  FadeOut(self.caption), run_time=0.7)
        self.caption = None
        day.set_value(1)
        undo.set_value(0)
        header_update()

        # ====================================== act 2: one turn per mode ==
        def turn(k):                       # what is shown for mode k right now
            return float(model.measured_angles_deg(day.get_value())[k]) * (1 - undo.get_value())

        DY = 0.55                          # dial centre height
        centers = [np.array([x, DY, 0.0]) for x in (-5.35, -3.0, -0.65)]
        LMAX = 0.95                        # arrow length of the biggest mode
        dials = VGroup()
        for k, c in enumerate(centers):
            length = LMAX * SIZES[k] / SIZES[0]
            rim = Circle(radius=LMAX, color=MUTED, stroke_width=1.2).set_stroke(opacity=0.45).move_to(c)
            start = DashedLine(c, polar(c, length, 0), color=MUTED, stroke_width=2.5, dash_length=0.07)
            name = T(MODE_NAMES[k], 18, MODE_COLORS[k], BOLD).move_to(c + [0, LMAX + 0.3, 0])
            arrow = always_redraw(lambda k=k, c=c, length=length: Arrow(
                c, polar(c, length, turn(k)), buff=0, color=MODE_COLORS[k], stroke_width=5,
                max_tip_length_to_length_ratio=0.22, max_stroke_width_to_length_ratio=20))
            sweep = always_redraw(lambda k=k, c=c: Arc(
                radius=0.26, start_angle=0, angle=np.radians(max(turn(k), 0.01)),
                color=MODE_COLORS[k], stroke_width=2.5, arc_center=c))
            label = always_redraw(lambda k=k, c=c: T(f"{turn(k):.0f}°", 20, MODE_COLORS[k]).move_to(
                c + [0, -LMAX - 0.3, 0]))
            dials.add(VGroup(rim, start, name, arrow, sweep, label))
        d_key = T("dashed = Day 1 direction     arrow length = size of the mode", 15, MUTED)
        d_key.move_to([centers[1][0], DY - LMAX - 0.75, 0])

        # ---- plot: turn since Day 1, per mode ----
        px0, px1, py0, py1 = 2.35, 5.75, -1.05, 1.75
        YMAX = 150.0

        def to_plot(d, deg):
            return np.array([px0 + (d - 1) / (DAYS - 1) * (px1 - px0),
                             py0 + deg / YMAX * (py1 - py0), 0.0])

        axes = VGroup(Line([px0, py0, 0], [px1, py0, 0], color=INK, stroke_width=2),
                      Line([px0, py0, 0], [px0, py1, 0], color=INK, stroke_width=2))
        for deg in (0, 50, 100, 150):
            axes.add(Line(to_plot(1, deg), to_plot(1, deg) + [-0.07, 0, 0], color=INK, stroke_width=2))
            axes.add(T(f"{deg}°", 14, MUTED).move_to(to_plot(1, deg) + [-0.34, 0, 0]))
        for d in (1, 4, 7, 10):
            axes.add(Line(to_plot(d, 0), to_plot(d, 0) + [0, -0.07, 0], color=INK, stroke_width=2))
            axes.add(T(str(d), 14, MUTED).move_to(to_plot(d, 0) + [0, -0.25, 0]))
        p_title = T("Turn since Day 1", 20, weight=BOLD).move_to([(px0 + px1) / 2, py1 + 0.4, 0])
        p_x = T("day", 16, MUTED).move_to([(px0 + px1) / 2, py0 - 0.55, 0])
        self.reached = 1.0                 # the lines only ever grow

        def make_line(k):
            def build():
                self.reached = max(self.reached, day.get_value())
                ds = np.linspace(1, self.reached, 40)
                pts = [to_plot(d, float(model.measured_angles_deg(d)[k])) for d in ds]
                return VMobject(color=MODE_COLORS[k], stroke_width=4).set_points_as_corners(pts)
            return always_redraw(build)
        lines_plot = VGroup(*[make_line(k) for k in range(3)])
        rate_labels = VGroup(*[
            T(f"{RATES_DEG[k]:.0f}° a day", 16, MODE_COLORS[k]).move_to(
                to_plot(DAYS, RATES_DEG[k] * (DAYS - 1)) + [0.62, 0, 0])
            for k in range(3)])

        # ---- gauge: match to Day 1 ----
        gx0, gw, gy = -5.9, 5.8, -2.35
        g_back = Rectangle(width=gw, height=0.26, stroke_width=1.2, color=MUTED).move_to([gx0 + gw / 2, gy, 0])

        def match_now():
            ang = np.radians([turn(k) for k in range(3)])
            return float(np.sum(SIZES ** 2 * np.cos(ang)) / np.sum(SIZES ** 2))

        g_fill = always_redraw(lambda: Rectangle(
            width=max(gw * match_now(), 0.01), height=0.26, stroke_width=0,
            fill_color=interpolate_color(ManimColor("#ff8fa3"), ManimColor("#80ed99"), match_now()),
            fill_opacity=0.9).move_to([gx0 + max(gw * match_now(), 0.01) / 2, gy, 0]))
        g_text = always_redraw(lambda: T(
            f"match to Day 1: {100 * match_now():.0f}%", 18, INK).move_to([gx0, gy + 0.36, 0], aligned_edge=LEFT))
        g_mode = T("no alignment", 18, MUTED).move_to([gx0 + gw, gy + 0.36, 0], aligned_edge=RIGHT)
        g_mode2 = T("after Procrustes", 18, ACCENT).move_to(g_mode, aligned_edge=RIGHT)

        self.play(*say("In many dimensions a turn is not one angle. Each mode can turn in its own plane."),
                  run_time=0.6)
        self.play(FadeIn(dials), FadeIn(d_key), run_time=0.9)
        self.wait(2.6)
        self.play(*say("Three modes of one representation. Watch how far each has turned."),
                  FadeIn(axes), FadeIn(p_title), FadeIn(p_x), FadeIn(lines_plot),
                  FadeIn(g_back), FadeIn(g_fill), FadeIn(g_text), FadeIn(g_mode), run_time=0.9)
        self.wait(2.2)
        run_days(per_day=1.1, pause=0.3,
                 lines={2: "The days go by...",
                        5: "...the big mode turns slowly, the small mode turns fast."})
        self.play(FadeIn(rate_labels), *say("Same representation, three different drift rates."), run_time=0.7)
        self.wait(2.6)

        # ============================== act 3: Procrustes closes the gap ==
        self.play(*say(f"Unaligned, the match to Day 1 has dropped to {100 * model.match(DAYS):.0f}%."),
                  run_time=0.6)
        self.wait(2.2)
        self.play(*say("Procrustes finds one matrix that undoes all three turns at once.", ACCENT),
                  run_time=0.6)
        self.play(undo.animate.set_value(1), FadeOut(g_mode), FadeIn(g_mode2), run_time=2.6)
        self.wait(1.2)
        self.play(*say("The gap is closed. But that one matrix hides three different speeds.", ACCENT),
                  run_time=0.6)
        self.wait(3.0)
        self.play(*say("To see them, measure the turn mode by mode (the plot on the right).", ACCENT),
                  Indicate(VGroup(lines_plot, rate_labels), scale_factor=1.04, color=WHITE), run_time=1.2)
        self.wait(3.2)
        header.clear_updaters()
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
