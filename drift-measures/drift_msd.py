"""
DriftMSD: the population response to one stimulus wanders away from where it
was on Day 1, and the squared distance (MSD) grows and then levels off.

Render:   manim -pqh drift_msd.py DriftMSD
No LaTeX needed (all labels use Text).

Note on the slow rotation: the 3D plot sits in the left half of the screen.
Manim's ambient camera rotation turns the camera around the screen centre,
which would swing an off-centre plot across the screen. So the camera stays
still and the 3D plot turns around its own vertical axis instead. On screen
it looks the same.
"""
import numpy as np
from manim import *

config.background_color = WHITE
INK = "#1f2430"
GREY = "#7a7f8a"
FONT = "Sans"

DAYS = [1, 2, 7, 14, 28]
SPIN_RATE = 0.05            # radians per second, like begin_ambient_camera_rotation(rate=0.05)
UNIT = 0.7                  # screen length of one axis unit


def T(text, size=24, color=INK, **kw):
    return Text(text, font=FONT, font_size=size, color=color, **kw)


class DriftMSD(ThreeDScene):
    def construct(self):
        np.random.seed(0)
        # ------------------------------------------------ the random walk ---
        # Each step is shorter than the one before, so the distance levels off.
        centre0 = np.array([-1.3, -1.0, -0.8])
        heading = np.array([1.0, 0.8, 0.6])
        heading /= np.linalg.norm(heading)
        step_sizes = [1.5, 1.2, 0.7, 0.35]
        centres = [centre0]
        for size in step_sizes:
            direction = heading + 0.7 * np.random.normal(size=3)
            centres.append(centres[-1] + size * direction / np.linalg.norm(direction))
        centres = np.array(centres)
        sq_dist = np.sum((centres - centre0) ** 2, axis=1)
        offsets = np.random.normal(0, 0.3, size=(15, 3))          # trials around the centre

        # ------------------------------------------------------ 3D side ---
        self.set_camera_orientation(phi=68 * DEGREES, theta=-50 * DEGREES)
        rot = self.camera.get_rotation_matrix()
        HOME = -3.5 * rot[0] + 0.25 * rot[1]       # the point in space that shows up left of centre
        self.spin = 0.0
        walk = ValueTracker(0.0)                   # 0 = Day 1 ... 4 = Day 28

        def place(p):
            """Data coordinates -> position in the scene (includes the slow spin)."""
            c, s = np.cos(self.spin), np.sin(self.spin)
            x, y, z = np.asarray(p, float) * UNIT
            return HOME + np.array([c * x - s * y, s * x + c * y, z])

        def centre_now():
            w = walk.get_value()
            k = min(int(w), len(centres) - 2)
            return centres[k] + (w - k) * (centres[k + 1] - centres[k])

        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], z_range=[-3, 3, 1],
                          x_length=6 * UNIT, y_length=6 * UNIT, z_length=6 * UNIT,
                          axis_config={"color": INK, "stroke_width": 2, "tip_length": 0.18}).move_to(HOME)
        label_at = [(3.9, 0, 0), (0, 3.9, 0), (0, 0, 3.7)]
        axis_labels = VGroup(*[T(f"Neuron {i + 1}", 20) for i in range(3)])
        self.add_fixed_orientation_mobjects(*axis_labels)
        self.remove(*axis_labels)

        centre = Dot3D(place(centre0), radius=0.1, color=BLUE)
        cloud = VGroup(*[Dot3D(place(centre0 + o), radius=0.05, color=BLUE) for o in offsets])
        start_mark = Dot3D(place(centre0), radius=0.06, color=GREY)
        trail = VMobject(stroke_color=GREY, stroke_width=4, stroke_opacity=0.55)    # faded path of the centre
        ruler = always_redraw(lambda: DashedLine(
            place(centre0), place(centre_now()) + 1e-4 * OUT, color=INK, stroke_width=3, dash_length=0.1))

        def drive(_m, dt):
            self.spin += dt * SPIN_RATE
            axes.rotate(dt * SPIN_RATE, axis=OUT, about_point=HOME)
            for lab, p in zip(axis_labels, label_at):
                lab.move_to(place(p))
            w = walk.get_value()
            now = centre_now()
            colour = interpolate_color(BLUE, RED, w / (len(DAYS) - 1))
            centre.move_to(place(now)).set_color(colour)
            for dot, o in zip(cloud, offsets):
                dot.move_to(place(now + o)).set_color(colour)
            start_mark.move_to(place(centre0))
            path = [place(c) for c in centres[: int(w) + 1]] + [place(now)]
            trail.set_points_as_corners(path if len(path) > 1 else [path[0], path[0] + 1e-4 * OUT])

        driver = Mobject()
        driver.add_updater(drive)
        drive(driver, 0)

        # ---------------------------------------------- flat, fixed parts ---
        def flat(*mobs):
            self.add_fixed_in_frame_mobjects(*mobs)
            self.remove(*mobs)
            return mobs[0] if len(mobs) == 1 else mobs

        day_label = flat(T("Day 1", 40, weight=BOLD).move_to([-5.6, 3.3, 0]))
        ruler_key = flat(VGroup(DashedLine(ORIGIN, RIGHT * 0.7, color=INK, stroke_width=3, dash_length=0.1),
                                T("distance moved", 20)).arrange(RIGHT, buff=0.2).move_to([-3.5, -2.7, 0]))
        plot = Axes(x_range=[0, 30, 5], y_range=[0, 15, 5], x_length=4.6, y_length=3.6,
                    axis_config={"color": INK, "stroke_width": 2, "include_tip": False}).move_to([3.7, 0.3, 0])
        plot_text = VGroup(
            T("days between sessions", 20).next_to(plot, DOWN, buff=0.5),
            T("MSD", 20).rotate(PI / 2).next_to(plot, LEFT, buff=0.55),
            T("How far from Day 1", 24, weight=BOLD).next_to(plot, UP, buff=0.4),
            *[T(str(x), 16, GREY).next_to(plot.c2p(x, 0), DOWN, buff=0.15) for x in (0, 10, 20, 30)],
            *[T(str(y), 16, GREY).next_to(plot.c2p(0, y), LEFT, buff=0.15) for y in (0, 5, 10, 15)],
        )
        flat(plot, plot_text)
        caption = flat(T("Same stimulus, same neurons. The population response drifts "
                         "further apart as days pass.", 22).move_to([0, -3.5, 0]))

        # ----------------------------------------------------------- go ---
        self.add(driver)
        self.play(FadeIn(axes), FadeIn(axis_labels), FadeIn(day_label), FadeIn(plot), FadeIn(plot_text),
                  run_time=1.2)
        self.play(FadeIn(centre), FadeIn(cloud), FadeIn(start_mark), run_time=0.8)
        first = flat(Dot(plot.c2p(0, 0), radius=0.09, color=BLUE))
        self.add(trail, ruler)
        self.play(FadeIn(first), FadeIn(ruler_key), run_time=0.6)
        self.wait(0.8)

        for k in range(1, len(DAYS)):
            colour = interpolate_color(BLUE, RED, k / (len(DAYS) - 1))
            new_label = flat(T(f"Day {DAYS[k]}", 40, weight=BOLD).move_to([-5.6, 3.3, 0]))
            self.play(walk.animate.set_value(k), FadeOut(day_label), FadeIn(new_label), run_time=1.8)
            day_label = new_label
            dot = flat(Dot(plot.c2p(DAYS[k] - 1, sq_dist[k]), radius=0.09, color=colour))
            self.play(FadeIn(dot, scale=2.5), run_time=0.6)
            self.wait(0.5)

        curve = flat(VMobject(color=INK, stroke_width=3).set_points_smoothly(
            [plot.c2p(DAYS[k] - 1, sq_dist[k]) for k in range(len(DAYS))]))
        self.play(Create(curve), run_time=1.4)
        self.play(FadeIn(caption), run_time=0.8)
        self.wait(3.0)
