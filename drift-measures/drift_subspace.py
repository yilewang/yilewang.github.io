"""DriftSubspace: does drift fall inside the Day-1 coding subspace, or outside it?
Render:  manim -pqh drift_subspace.py DriftSubspace

MathTex is used if LaTeX is installed, plain text otherwise. Last bars: example values.
"""
import shutil
import numpy as np
from manim import *

config.background_color = WHITE
INK, SOFT = "#1b1f24", "#6b7280"
Text.set_default(color=INK, font_size=24, font="DejaVu Sans")
HAS_LATEX = shutil.which("latex") is not None


def unit(v):
    v = np.array(v, dtype=float)
    return v / np.linalg.norm(v)


NORMAL = unit([0.3, -0.25, 1.0])                 # the null-space direction
U1 = unit(np.cross([0, 1, 0], NORMAL))
U2 = np.cross(NORMAL, U1)
U = np.stack([U1, U2])                           # rows span the coding subspace
STIM = np.array([[1.5, 0.5], [-0.6, 1.5], [-1.5, -0.6], [0.6, -1.5]]) @ U
COLORS = [RED, ORANGE, GREEN, BLUE]


def alpha(deltas):
    """Share of drift energy that lies inside the coding subspace."""
    d = np.atleast_2d(deltas)
    return float(np.sum((d @ U.T) ** 2) / np.sum(d ** 2))


def arrow(a, b, color, k=1.0, thick=0.02):
    return Arrow3D(a, b, color=color, thickness=thick * k, height=0.3 * k,
                   base_radius=0.09 * k, resolution=8)


def plane_patch(centre, k):
    corners = [centre + k * 2.4 * (a * U1 + b * U2)
               for a, b in [(1, 1), (-1, 1), (-1, -1), (1, -1)]]
    return Polygon(*corners, fill_color=BLUE_B, fill_opacity=0.25,
                   stroke_color=BLUE_D, stroke_width=1.5)


def formula():
    if HAS_LATEX:
        return MathTex(r"\alpha = \frac{\lVert U^\top \Delta \rVert^2}"
                       r"{\lVert \Delta \rVert^2}", color=INK).scale(0.9)
    top, bottom = Text("‖Uᵀ Δ‖²", font_size=26), Text("‖Δ‖²", font_size=26)
    bar = Line(LEFT, RIGHT, color=INK, stroke_width=2).set_width(top.width + 0.2)
    frac = VGroup(top, bar, bottom).arrange(DOWN, buff=0.12)
    return VGroup(Text("α =", font_size=28), frac).arrange(RIGHT, buff=0.2)


def hatched(w, h, step=0.11):
    box = Rectangle(width=w, height=h, color=SOFT, stroke_width=2)
    lines = VGroup()
    for t in np.arange(-h, w, step):
        a, b = max(t, 0), min(t + h, w)
        if b > a:
            lines.add(Line([a - w / 2, a - t - h / 2, 0], [b - w / 2, b - t - h / 2, 0],
                           color=SOFT, stroke_width=1.5))
    return VGroup(box, lines)


class DriftSubspace(ThreeDScene):
    def fix(self, *mobs):
        """Register flat overlays; they are faded in later."""
        self.add_fixed_in_frame_mobjects(*mobs)
        self.remove(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def tag(self, text, point, offset=ORIGIN, size=20, color=INK):
        """A flat label that follows a 3D point, shifted by `offset` on screen."""
        label = self.fix(Text(text, font_size=size, color=color, line_spacing=0.8))
        spot = lambda: self.camera.project_point(point) * [1, 1, 0] + offset
        label.add_updater(lambda m: m.move_to(spot()))
        return label.move_to(spot())

    def construct(self):
        np.random.seed(2)
        self.part_1_and_2()
        self.part_3()
        self.part_4()

    # ---------------------------------------------------- parts 1 and 2
    def part_1_and_2(self):
        S, C = 0.8, 0.4 * IN                     # size and centre of the 3D plot
        P = lambda v: C + S * np.asarray(v, dtype=float)
        self.set_camera_orientation(phi=66 * DEGREES, theta=-50 * DEGREES, zoom=0.95)
        self.begin_ambient_camera_rotation(rate=0.07)

        axes = ThreeDAxes(x_range=[-3, 3], y_range=[-3, 3], z_range=[-3, 3],
                          x_length=6 * S, y_length=6 * S, z_length=6 * S,
                          axis_config=dict(color=SOFT, stroke_width=2,
                                           include_ticks=False)).shift(C)
        names = VGroup(*[self.tag(f"Neuron {i + 1}", P(3.5 * np.eye(3)[i]), color=SOFT)
                         for i in range(3)])
        dots = VGroup(*[Dot3D(P(s), radius=0.09, color=c) for s, c in zip(STIM, COLORS)])
        patch = plane_patch(C, S)
        title = self.fix(Text("Day-1 stimulus subspace (coding directions)",
                              font_size=28, color=BLUE_E).to_edge(UP, buff=0.35))
        normal = arrow(P(0 * NORMAL), P(2.6 * NORMAL), SOFT, thick=0.012)
        normal_tag = self.tag("null space\n(invisible to a Day-1 readout)",
                              P(2.6 * NORMAL), LEFT * 2.3 + UP * 0.25, color=SOFT)

        self.play(FadeIn(axes), FadeIn(names), run_time=1)
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.2),
                  run_time=1)
        self.play(FadeIn(patch), FadeIn(title), run_time=1.5)
        self.play(FadeIn(normal), FadeIn(normal_tag), run_time=1.2)
        self.wait(2.6)

        # one stimulus drifts; split its drift into two parts
        start = STIM[0]
        d_in, d_null = 1.5 * unit(-0.4 * U1 + U2), 1.4 * NORMAL
        delta = d_in + d_null
        ghost = Dot3D(P(start), radius=0.09, color=RED).set_opacity(0.3)
        day = self.fix(Text("Day 1  →  Day k", font_size=28).to_edge(UP, buff=0.35))
        self.add(ghost)
        self.play(FadeOut(title), FadeOut(normal_tag), FadeOut(normal), FadeIn(day),
                  *[d.animate.set_opacity(0.25) for d in dots[1:]], run_time=0.8)
        self.play(dots[0].animate.move_to(P(start + delta)), run_time=1.5)
        drift = arrow(P(start), P(start + delta), BLACK, thick=0.035)
        drift_tag = self.tag("Δ", P(start + 0.5 * delta), LEFT * 0.35 + UP * 0.1, size=30)
        self.play(FadeIn(drift), FadeIn(drift_tag), run_time=0.8)

        drop = DashedLine(P(start + delta), P(start + d_in), color=SOFT, stroke_width=3)
        inside = arrow(P(start), P(start + d_in), BLUE_D)
        outside = arrow(P(start), P(start + d_null), GREY)
        inside_tag = self.tag("in-subspace part", P(start + d_in), RIGHT * 1.25 + DOWN * 0.2,
                              color=BLUE_E)
        outside_tag = self.tag("null-space part", P(start + d_null), LEFT * 1.15 + UP * 0.2,
                               color=SOFT)
        self.play(Create(drop), run_time=0.8)
        self.play(FadeIn(inside), FadeIn(inside_tag), run_time=0.9)
        self.play(FadeIn(outside), FadeIn(outside_tag), run_time=0.9)

        maths = formula().move_to([4.9, 2.3, 0])
        note = Text("share of drift energy\ninside the coding subspace", font_size=20,
                    color=SOFT, line_spacing=0.8).next_to(maths, DOWN, buff=0.3)
        here = Text(f"for this arrow: α = {alpha(delta):.2f}", font_size=20
                    ).next_to(note, DOWN, buff=0.25)
        self.fix(maths, note, here)
        self.play(FadeIn(maths), FadeIn(note), run_time=1)
        self.play(FadeIn(here), run_time=0.6)
        self.wait(2.4)
        self.stop_ambient_camera_rotation()
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)

    # ------------------------------------------------- part 3: 3 worlds
    def part_3(self):
        self.set_camera_orientation(phi=62 * DEGREES, theta=-90 * DEGREES, zoom=1)
        k, chance = 0.6, 2 / 3                   # chance = 2 of the 3 directions
        in_plane = np.array([unit(np.random.randn(2)) for _ in STIM]) @ U
        draws = [np.array([unit(np.random.randn(3)) for _ in STIM]) for _ in range(200)]
        random = min(draws, key=lambda d: abs(alpha(d) - chance))   # a typical draw
        worlds = [
            ("Inside", 1.3 * in_plane, None),
            ("Null space", np.outer([1.5, 1.0, 1.3, 1.1], NORMAL),
             "a Day-1 readout would not notice"),
            ("Random", 1.3 * random,
             "chance = what independent drift\nper neuron would give"
             f"\n(here: 2 of 3 directions ≈ {chance:.2f})"),
        ]
        head = self.fix(Text("Three possible worlds", font_size=30).to_edge(UP, buff=0.3))
        self.play(FadeIn(head), run_time=0.5)
        for x, (name, deltas, note) in zip([-4.5, 0, 4.5], worlds):
            centre = np.array([x, 0, 0.9])
            starts = [centre + k * s for s in STIM]
            ends = [s + k * d for s, d in zip(starts, deltas)]
            patch = plane_patch(centre, k)
            ghosts = VGroup(*[Dot3D(s, radius=0.05, color=c, resolution=6).set_opacity(0.35)
                              for s, c in zip(starts, COLORS)])
            dots = VGroup(*[Dot3D(s, radius=0.07, color=c, resolution=6)
                            for s, c in zip(starts, COLORS)])
            arrows = VGroup(*[arrow(s, e, INK, k=0.7) for s, e in zip(starts, ends)])

            a, w = alpha(deltas), 2.6
            left = np.array([x - w / 2, -1.75, 0])
            label = Text(name, font_size=26).move_to([x, 2.55, 0])
            track = Rectangle(width=w, height=0.24, color=SOFT, stroke_width=2
                              ).move_to(left, aligned_edge=LEFT)
            fill = Rectangle(width=max(w * a, 0.02), height=0.24, stroke_width=0,
                             fill_color=BLUE_D, fill_opacity=1
                             ).move_to(left, aligned_edge=LEFT)
            value = Text(f"α ≈ {a:.2f}", font_size=22).next_to(track, UP, buff=0.12)
            ends_01 = VGroup(Text("0", font_size=16, color=SOFT).next_to(track, LEFT, buff=0.1),
                             Text("1", font_size=16, color=SOFT).next_to(track, RIGHT, buff=0.1))
            extra = VGroup()
            if name == "Random":
                mark = left + RIGHT * w * chance
                extra.add(DashedLine(mark + UP * 0.3, mark + DOWN * 0.3, color=RED_E,
                                     stroke_width=3, dash_length=0.07))
            if note:
                extra.add(Text(note, font_size=17, color=SOFT, line_spacing=0.8
                               ).next_to(track, DOWN, buff=0.3))
            self.fix(label, track, fill, value, ends_01, extra)

            self.play(FadeIn(patch), FadeIn(ghosts), FadeIn(dots), FadeIn(label),
                      run_time=0.7)
            self.play(*[d.animate.move_to(e) for d, e in zip(dots, ends)],
                      FadeIn(arrows), run_time=1.2)
            self.play(FadeIn(track), FadeIn(ends_01), GrowFromEdge(fill, LEFT),
                      FadeIn(value), run_time=0.8)
            self.play(FadeIn(extra), run_time=0.5)
            self.wait(0.3)
        self.wait(0.8)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.7)

    # ------------------------------------------------ part 4: takeaway
    def part_4(self):
        base, scale, width = -1.3, 9.0, 0.6      # chart floor, height per 1.0, bar width
        examples = [("Dataset A", 0.28, 0.23), ("Dataset B", 0.31, 0.26),
                    ("Dataset C", 0.22, 0.19)]   # made-up example values
        chart = VGroup(Line([-4.3, base, 0], [4.3, base, 0], color=INK, stroke_width=2),
                       Line([-4.3, base, 0], [-4.3, base + 0.4 * scale, 0], color=INK,
                            stroke_width=2))
        for v in (0, 0.2, 0.4):
            chart.add(Text(f"{v:.1f}", font_size=16, color=SOFT
                           ).next_to([-4.3, base + v * scale, 0], LEFT, buff=0.12))
        bars = VGroup()
        for x, (name, seen, by_chance) in zip([-2.6, 0, 2.6], examples):
            floor_l, floor_r = np.array([x - 0.38, base, 0]), np.array([x + 0.38, base, 0])
            a = Rectangle(width=width, height=seen * scale, stroke_width=0,
                          fill_color=BLUE_D, fill_opacity=1).move_to(floor_l, aligned_edge=DOWN)
            b = hatched(width, by_chance * scale).move_to(floor_r, aligned_edge=DOWN)
            bars.add(VGroup(a, b, Text(f"{seen:.2f}", font_size=18).next_to(a, UP, buff=0.08),
                            Text(f"{by_chance:.2f}", font_size=18, color=SOFT
                                 ).next_to(b, UP, buff=0.08)))
            chart.add(Text(name, font_size=20).move_to([x, base - 0.3, 0]))
        key = VGroup(Square(0.22, stroke_width=0, fill_color=BLUE_D, fill_opacity=1),
                     Text("observed α", font_size=18), hatched(0.22, 0.22, step=0.07),
                     Text("chance", font_size=18)).arrange(RIGHT, buff=0.15)
        key.move_to([2.9, base + 0.4 * scale, 0])
        title = Text("Share of drift inside the coding subspace (example values)"
                     ).to_edge(UP, buff=0.35)
        caption = Text("Across datasets, drift is neither confined to the coding subspace "
                       "nor hidden from it.\nIt falls there about as often as chance, "
                       "with a slight preference for the top coding directions.",
                       font_size=21, line_spacing=0.9).to_edge(DOWN, buff=0.3)
        self.fix(chart, bars, key, title, caption)
        self.play(FadeIn(chart), FadeIn(title), FadeIn(key), run_time=0.7)
        self.play(LaggedStart(*[GrowFromEdge(g, DOWN) for g in bars], lag_ratio=0.25),
                  run_time=1.3)
        self.play(FadeIn(caption), run_time=0.7)
        self.wait(3.3)
