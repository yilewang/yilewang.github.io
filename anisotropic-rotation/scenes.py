"""
Manim animation (3D): one rigid rotation of a cloud can move its three main
axes by different amounts, and Procrustes alignment still brings them all back.

Two acts in one scene:
  1. turn around the diagonal    -> all three axes move by the same angle
  2. turn around an axis close to mode 1 -> each axis moves a different angle
Each act ends with Procrustes rotating the cloud back onto Day 1.

Render with:   ./render.sh
(no LaTeX needed - all labels use plain Text)
"""
import numpy as np
from manim import *

from rotation_model import CASES, DAYS, LENGTHS, RotationModel, rotation_about

BG = "#0e1116"
INK = "#e6e9ef"
MUTED = "#8b93a1"
ACCENT = "#ffd166"
MODE_COLORS = ["#ffd166", "#4cc9f0", "#ff8fa3"]
MODE_NAMES = ["Mode 1 · long", "Mode 2 · medium", "Mode 3 · short"]
FONT = "Inter"
config.background_color = BG


def T(text, size=22, color=INK, weight=NORMAL):
    return Text(text, font=FONT, font_size=size, color=color, weight=weight)


class AnisotropicRotation(ThreeDScene):
    def construct(self):
        model = RotationModel()
        day = ValueTracker(1.0)        # 1 .. DAYS
        undo = ValueTracker(0.0)       # 0 = raw data, 1 = after Procrustes
        self.case = "same"

        def shown_day():               # Procrustes "rewinds" the turn
            return 1 + (day.get_value() - 1) * (1 - undo.get_value())

        def R_now():
            axis, total = CASES[self.case]
            return rotation_about(axis, total * (shown_day() - 1) / (DAYS - 1))

        self.set_camera_orientation(phi=66 * DEGREES, theta=-42 * DEGREES, zoom=1.3)
        self.camera.frame_center = np.array([0.0, 0.0, -0.15])

        # ------------------------------------------------- 2D overlays ---
        day_text = Group(*[T(f"Day {d}", 40, weight=BOLD).move_to([0, 3.45, 0]) for d in range(1, DAYS + 1)])
        ticks = VGroup(*[Dot(radius=0.07, color=MUTED) for _ in range(DAYS)])
        ticks.arrange(RIGHT, buff=0.22).move_to([0, 2.93, 0])

        # read-out on the right: how far each axis is from its Day-1 direction
        rows_y = [1.25, 0.25, -0.75]
        ro_title = T("Angle from Day 1", 20, weight=BOLD).move_to([4.2, 2.0, 0], aligned_edge=LEFT)
        names = VGroup(*[T(MODE_NAMES[k], 19, MODE_COLORS[k], BOLD).move_to([4.2, rows_y[k], 0], aligned_edge=LEFT)
                         for k in range(3)])

        def angle_stack(case, k):
            g = Group(*[T(f"{model.axis_angles_deg(case, d)[k]:.0f}°", 30, MODE_COLORS[k], BOLD)
                        .move_to([4.2, rows_y[k] - 0.42, 0], aligned_edge=LEFT) for d in range(1, DAYS + 1)])
            for m in g:
                m.set_opacity(0)
            return g
        angles = {case: [angle_stack(case, k) for k in range(3)] for case in CASES}
        key = VGroup(
            T("dashed = where the axis", 15, MUTED),
            T("pointed on Day 1", 15, MUTED),
            T("shaded fan = how far it moved", 15, MUTED),
            T("white line = what the cloud", 15, MUTED),
            T("turns around", 15, MUTED),
        ).arrange(DOWN, buff=0.07, aligned_edge=LEFT).move_to([-6.7, 0.9, 0], aligned_edge=LEFT)

        overlays = [day_text, ticks, ro_title, names, key] + [g for c in CASES for g in angles[c]]
        self.add_fixed_in_frame_mobjects(*overlays)
        self.remove(*overlays)
        for m in day_text:
            m.set_opacity(0)

        # ---------------------------------------------------- 3D parts ---
        X1 = model.X1                                               # (3, P)
        tips = [np.eye(3)[k] * LENGTHS[k] for k in range(3)]        # Day-1 axis tips
        u = np.linspace(0, 2 * np.pi, 49)
        rings1 = []                                                 # outline of the cloud
        for i, j in ((0, 1), (0, 2), (1, 2)):
            ring = np.zeros((len(u), 3))
            ring[:, i] = 0.8 * LENGTHS[i] * np.cos(u)
            ring[:, j] = 0.8 * LENGTHS[j] * np.sin(u)
            rings1.append(ring)

        ghost_axes = VGroup(*[DashedLine(ORIGIN, tips[k], color=MODE_COLORS[k], stroke_width=4, dash_length=0.1)
                              .set_stroke(opacity=0.75) for k in range(3)])
        spin_axis = Line(ORIGIN, RIGHT, color=WHITE, stroke_width=2.5).set_stroke(opacity=0.75)

        points = VGroup(*[Dot(radius=0.035, color="#c8ccd4").set_opacity(0.55) for _ in range(X1.shape[1])])
        rings = VGroup(*[VMobject(color=INK, stroke_width=1.5).set_stroke(opacity=0.35) for _ in rings1])
        arrows = VGroup(*[Line(ORIGIN, RIGHT, color=MODE_COLORS[k], stroke_width=8) for k in range(3)])
        heads = VGroup(*[Dot(radius=0.09, color=MODE_COLORS[k]) for k in range(3)])
        # a shaded fan between each axis today and the same axis on Day 1
        trails = VGroup(*[VMobject(stroke_color=MODE_COLORS[k], stroke_width=2.5, fill_color=MODE_COLORS[k],
                                   fill_opacity=0.3) for k in range(3)])

        def refresh(_m=None):
            r = R_now()
            axis, total = CASES[self.case]
            n = np.asarray(axis, float) / np.linalg.norm(axis)
            spin_axis.put_start_and_end_on(-2.9 * n, 2.9 * n)
            moved = r @ X1
            for dot, p in zip(points, moved.T):
                dot.move_to(p)
            for ring, r1 in zip(rings, rings1):
                ring.set_points_as_corners(r1 @ r.T)
            now_deg = total * (shown_day() - 1) / (DAYS - 1)
            for k in range(3):
                tip = r @ tips[k]
                arrows[k].put_start_and_end_on(ORIGIN, tip + 1e-6)
                heads[k].move_to(tip)
                a, b = tips[k] / LENGTHS[k], tip / LENGTHS[k]
                phi = np.arccos(np.clip(a @ b, -1, 1))
                if phi < 1e-3:
                    fan = [ORIGIN, 1e-3 * a, ORIGIN]
                else:
                    fan = [ORIGIN] + [0.8 * LENGTHS[k] * (np.sin((1 - f) * phi) * a + np.sin(f * phi) * b)
                                      / np.sin(phi) for f in np.linspace(0, 1, 24)] + [ORIGIN]
                trails[k].set_points_as_corners(fan)
            # overlays
            d_real = int(np.clip(round(day.get_value()), 1, DAYS)) - 1
            d_show = int(np.clip(round(shown_day()), 1, DAYS)) - 1
            for j, m in enumerate(day_text):
                m.set_opacity(1 if j == d_real else 0)
            for j, tick in enumerate(ticks):
                tick.set_color(ACCENT if j <= d_real else MUTED)
            for case in CASES:
                for stack in angles[case]:
                    for j, m in enumerate(stack):
                        m.set_opacity(1 if (case == self.case and j == d_show) else 0)

        driver = Mobject()
        driver.add_updater(refresh)

        self.caption = None

        def say(text, color=INK):
            new = T(text, 23, color).move_to([0, -3.55, 0])
            self.add_fixed_in_frame_mobjects(new)
            self.remove(new)
            anims = [FadeIn(new)]
            if self.caption is not None:
                anims.append(FadeOut(self.caption))
            self.caption = new
            return anims

        def run_days(per_day, pause, lines=None):
            for d in range(2, DAYS + 1):
                anims = [day.animate(rate_func=smooth).set_value(d)]
                if lines and d in lines:
                    anims += say(lines[d])
                self.play(*anims, run_time=per_day)
                self.wait(pause)

        # ---------------------------------------------------- title card ---
        title = T("One rotation, three different angles", 46, weight=BOLD)
        sub = T("Why each mode can drift by a different amount, and Procrustes still fixes it.",
                25, MUTED).next_to(title, DOWN, buff=0.35)
        self.add_fixed_in_frame_mobjects(title, sub)
        self.remove(title, sub)
        self.play(FadeIn(title), run_time=0.8)
        self.play(FadeIn(sub), run_time=0.8)
        self.wait(2.0)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # ------------------------------------------------- set the stage ---
        refresh()
        self.add(driver)
        self.play(FadeIn(day_text), FadeIn(ticks), FadeIn(points), FadeIn(rings), run_time=0.9)
        self.play(*say("Day 1: a cloud of responses. Each dot is one stimulus."), run_time=0.6)
        self.wait(2.0)
        self.play(FadeIn(arrows), FadeIn(heads), FadeIn(ghost_axes),
                  FadeIn(ro_title), FadeIn(names), *[FadeIn(g) for g in angles["same"]],
                  *say("Its three main axes are the modes: long, medium and short."), run_time=0.9)
        self.wait(2.6)

        # ===================================== act 1: same angle for all ==
        self.play(FadeIn(spin_axis), FadeIn(trails), FadeIn(key),
                  *say("Turn the whole cloud, as one rigid object, around the white line."), run_time=0.8)
        self.wait(1.6)
        run_days(0.8, 0.15, lines={5: "Here every axis moves by the same amount."})
        self.wait(1.6)
        self.play(*say("Procrustes: find the one rotation that puts the cloud back on Day 1.", ACCENT),
                  run_time=0.6)
        self.play(undo.animate.set_value(1), run_time=2.2)
        self.wait(1.0)

        # ============================== act 2: a different angle per mode ==
        self.play(FadeOut(spin_axis), FadeOut(trails), *[FadeOut(g) for g in angles["same"]],
                  *say("Now start again, and turn around a different line: one close to mode 1."),
                  run_time=0.7)
        self.case = "different"
        day.set_value(1)
        undo.set_value(0)
        refresh()
        self.play(FadeIn(spin_axis), FadeIn(trails), *[FadeIn(g) for g in angles["different"]], run_time=0.8)
        self.wait(1.8)
        run_days(1.1, 0.3, lines={3: "Still one rigid rotation. Nothing is stretched.",
                                  7: "But mode 1 barely moves, while mode 3 swings far."})
        self.wait(0.6)
        a = model.axis_angles_deg("different", DAYS)
        self.play(*say(f"Three axes, three different angles: {a[0]:.0f}°, {a[1]:.0f}° and {a[2]:.0f}°."),
                  run_time=0.6)
        self.move_camera(theta=-5 * DEGREES, run_time=3.0)          # look around the result
        self.move_camera(theta=-42 * DEGREES, run_time=2.4)
        self.play(*say("It is still a single rotation, so Procrustes can undo it.", ACCENT), run_time=0.6)
        self.wait(0.8)
        self.play(undo.animate.set_value(1), run_time=3.0)
        self.play(*say("All three axes are back, although each one had moved a different amount.", ACCENT),
                  run_time=0.6)
        self.wait(3.4)
        driver.clear_updaters()
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
