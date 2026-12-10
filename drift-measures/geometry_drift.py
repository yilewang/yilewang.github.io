"""
GeometryDrift: two kinds of drift, side by side.
  left   the shape of the code is preserved (it only turns and shifts)
  right  the shape itself changes
A rotation (Procrustes alignment) fixes the first and cannot fix the second.

Render:   manim -pqh geometry_drift.py GeometryDrift
Needs scipy. No LaTeX needed (all labels use Text).

The percentages on screen are computed from the points, not typed in:
    removed = 1 - (mismatch after the best rotation) / (mismatch before)
"""
import numpy as np
from manim import *
from scipy.linalg import orthogonal_procrustes

config.background_color = WHITE
INK = "#1f2430"
GREY = "#8a8f99"
FONT = "Sans"
COLOURS = [RED, ORANGE, GREEN, BLUE, PURPLE]
LEFT_C, RIGHT_C = LEFT * 3.5, RIGHT * 3.5       # centres of the two panels


def T(text, size=24, color=INK, **kw):
    return Text(text, font=FONT, font_size=size, color=color, **kw)


def rotation_matrix_about(axis, angle):
    return rotation_matrix(angle, axis)          # manim helper, 3x3


def best_rotation(a, b):
    """Rotation r with (a @ r) as close as possible to b. Rows are centred points."""
    r, _ = orthogonal_procrustes(a, b)
    if np.linalg.det(r) < 0:                     # keep it a rotation, not a mirror image
        u, _, vt = np.linalg.svd(a.T @ b)
        u[:, -1] *= -1
        r = u @ vt
    return r


def align(drifted, original):
    """Best-fit rotation (plus shift) of `drifted` onto `original`.
    Returns the aligned points and the share of the mismatch that was removed."""
    a = drifted - drifted.mean(axis=0)
    b = original - original.mean(axis=0)
    r = best_rotation(a, b)
    before = np.sum((a - b) ** 2)
    after = np.sum((a @ r - b) ** 2)
    return a @ r + original.mean(axis=0), 1 - after / before


class GeometryDrift(ThreeDScene):
    def construct(self):
        rng = np.random.default_rng(8979)        # picked so that rotation cannot help on the right
        # Camera looks from the front, so LEFT / RIGHT in space are left / right on screen.
        self.set_camera_orientation(phi=70 * DEGREES, theta=-90 * DEGREES)

        # ------------------------------------------------- Day-1 shape ---
        ang = PI / 2 + TAU * np.arange(5) / 5
        e1 = np.array([1.0, 0.0, 0.0])
        e2 = np.array([0.0, 0.5, 0.87])
        e2 /= np.linalg.norm(e2)
        shape = 1.15 * (np.outer(np.cos(ang), e1) + np.outer(np.sin(ang), e2))    # (5, 3)
        edges = [(i, (i + 1) % 5) for i in range(5)]

        def make_axes(centre):
            return ThreeDAxes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], z_range=[-3, 3, 1],
                              x_length=5, y_length=5, z_length=5,
                              axis_config={"color": GREY, "stroke_width": 1.5, "tip_length": 0.2,
                                           "include_ticks": False}).scale(0.6).shift(centre)

        def make_ghost(centre):
            pts = shape + centre
            return VGroup(
                *[Line(pts[i], pts[j], color=GREY, stroke_width=3).set_stroke(opacity=0.55) for i, j in edges],
                *[Dot3D(p, radius=0.07, color=GREY).set_opacity(0.35) for p in pts])

        def make_dots(centre):
            return VGroup(*[Dot3D(p, radius=0.1, color=c) for p, c in zip(shape + centre, COLOURS)])

        axes_l, axes_r = make_axes(LEFT_C), make_axes(RIGHT_C)
        ghost_l, ghost_r = make_ghost(LEFT_C), make_ghost(RIGHT_C)

        # left: dots and edges move together as one rigid body
        dots_l = make_dots(LEFT_C)
        edges_l = VGroup(*[Line3D(dots_l[i].get_center(), dots_l[j].get_center(), thickness=0.018,
                                  color=INK, resolution=8) for i, j in edges])
        body_l = VGroup(edges_l, dots_l)

        # right: every dot moves on its own, the edges follow the dots
        dots_r = make_dots(RIGHT_C)
        edges_r = always_redraw(lambda: VGroup(*[
            Line3D(dots_r[i].get_center(), dots_r[j].get_center() + 1e-4 * OUT, thickness=0.018,
                   color=INK, resolution=8) for i, j in edges]))

        # ------------------------------------------------ flat overlays ---
        def flat(mob):
            self.add_fixed_in_frame_mobjects(mob)
            self.remove(mob)
            return mob

        title_l = flat(T("Geometry preserved", 28, weight=BOLD).move_to([-3.5, 3.4, 0]))
        title_r = flat(T("Geometry NOT preserved", 28, weight=BOLD).move_to([3.5, 3.4, 0]))
        key = flat(T("grey = the shape on Day 1", 18, GREY).move_to([0, 2.75, 0]))
        day_texts = [flat(T(f"Day {d}", 30, weight=BOLD).move_to([0, 3.4, 0])) for d in (1, 2, 3, 4)]

        self.play(FadeIn(title_l), FadeIn(title_r), FadeIn(axes_l), FadeIn(axes_r), run_time=0.9)
        self.play(FadeIn(ghost_l), FadeIn(ghost_r), FadeIn(body_l), FadeIn(dots_r), FadeIn(key),
                  FadeIn(day_texts[0]), run_time=0.9)
        self.add(edges_r)
        self.wait(1.0)

        def middle_of(dots):                     # centroid of the five dots
            return np.mean([d.get_center() for d in dots], axis=0)

        # ---------------------------------------------- three days of drift ---
        spin_axis = np.array([0.35, -0.75, 0.55])
        spin_axis /= np.linalg.norm(spin_axis)
        nudges = [np.array([0.12, 0, 0.08]), np.array([0.1, 0, -0.06]), np.array([-0.05, 0, 0.1])]

        # right: final offsets; RED and BLUE end up in each other's place
        final = shape + rng.normal(0, 0.45, (5, 3))
        final[0] = shape[3] + rng.normal(0, 0.15, 3)
        final[3] = shape[0] + rng.normal(0, 0.15, 3)

        for day in (1, 2, 3):
            grow = day / 3
            right_moves = [dots_r[i].animate.move_to(RIGHT_C + shape[i] + grow * (final[i] - shape[i]))
                           for i in range(5)]
            self.play(Rotate(body_l, 30 * DEGREES, axis=spin_axis, about_point=middle_of(dots_l)),
                      *right_moves, FadeOut(day_texts[day - 1]), FadeIn(day_texts[day]), run_time=1.5)
            self.play(body_l.animate.shift(nudges[day - 1]), run_time=0.4)
            self.wait(0.3)

        # ------------------------------------- left: Procrustes rotates back ---
        drift_l = np.array([d.get_center() for d in dots_l])
        _, removed_l = align(drift_l, shape + LEFT_C)
        arrow = flat(CurvedArrow([-6.3, -1.4, 0], [-5.25, -2.4, 0], angle=1.2, color=INK, stroke_width=4,
                                 tip_length=0.2))
        arrow_text = flat(T("Procrustes: rotate back", 20).move_to([-3.5, -2.4, 0]))
        self.play(Create(arrow), FadeIn(arrow_text), run_time=0.8)
        self.play(body_l.animate.shift(-sum(nudges)), run_time=0.6)
        self.play(Rotate(body_l, -90 * DEGREES, axis=spin_axis, about_point=middle_of(dots_l)), run_time=1.8)
        label_l = flat(T(f"drift removed by rotation ≈ {100 * removed_l:.0f}%", 22, GREEN_E, weight=BOLD)
                       .move_to([-3.5, -2.9, 0]))
        self.play(FadeIn(label_l), run_time=0.6)
        self.wait(0.6)

        # ------------------------------ right: the best rotation does not help ---
        def fit_back(label_text, colour, y=-2.9):
            now = np.array([d.get_center() for d in dots_r])
            target, removed = align(now, shape + RIGHT_C)
            self.play(*[dots_r[i].animate.move_to(target[i]) for i in range(5)], run_time=1.8)
            gaps = VGroup(*[DashedLine(target[i], RIGHT_C + shape[i], color=RED_E, stroke_width=3,
                                       dash_length=0.07) for i in range(5)])
            label = flat(T(label_text.format(100 * removed), 22, colour, weight=BOLD, line_spacing=0.9)
                         .move_to([3.5, y, 0]))
            self.play(Create(gaps), FadeIn(label), run_time=0.9)
            return gaps, label

        fit_text = flat(T("best-fit rotation back", 20).move_to([3.5, -2.4, 0]))
        self.play(FadeIn(fit_text), run_time=0.5)
        gaps_r, label_r = fit_back("drift removed by rotation ≈ {:.0f}%", RED_E)
        self.wait(0.8)

        caption = flat(T("If drift is only a rotation, the code can be re-aligned.\n"
                         "If the shape changes, the code is rewritten.", 22, line_spacing=0.9)
                       .move_to([0, -3.4, 0]))
        self.play(FadeOut(arrow), FadeOut(arrow_text), FadeOut(fit_text),
                  label_l.animate.shift(UP * 0.5), label_r.animate.shift(UP * 0.5),
                  FadeIn(caption), run_time=0.9)
        self.wait(3.0)

        # ------------------------- optional last beat: a case in between ---
        # Half way: part of the drift is a rotation, the rest changes the shape.
        turn = rotation_matrix_about(spin_axis, 60 * DEGREES)
        rotated = shape @ turn.T

        def middle(beta):
            return rotated + beta * (final - shape)
        lo, hi = 0.0, 3.0                        # find the mix where rotation removes half
        for _ in range(40):
            mid = (lo + hi) / 2
            if align(middle(mid), shape)[1] > 0.5:
                lo = mid
            else:
                hi = mid
        mixed = middle((lo + hi) / 2)

        title_m = flat(T("Geometry partly preserved", 28, weight=BOLD).move_to([3.5, 3.4, 0]))
        self.play(FadeOut(gaps_r), FadeOut(label_r), FadeOut(title_r), FadeIn(title_m),
                  *[dots_r[i].animate.move_to(RIGHT_C + shape[i]) for i in range(5)], run_time=1.0)
        self.play(*[dots_r[i].animate.move_to(RIGHT_C + mixed[i]) for i in range(5)], run_time=1.6)
        self.wait(0.3)
        fit_back("partly preserved (≈ {:.0f}%,\ne.g. bauer, marks movie)", ORANGE, y=-2.35)
        self.wait(3.0)
