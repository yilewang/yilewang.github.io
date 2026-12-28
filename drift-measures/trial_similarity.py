"""
TrialSimilarity: trials recorded on the same day look alike; the more days
apart two trials are, the less alike they look.

Render:   manim -pqh trial_similarity.py TrialSimilarity
No LaTeX needed (labels use Text, the number uses DecimalNumber with Text).
"""
import numpy as np
from manim import *

config.background_color = WHITE
INK = "#1f2430"
GREY = "#7a7f8a"
LIGHT = "#e3e5ea"           # colour of "no activity" / "not similar"
FONT = "Sans"

N = 20                      # neurons in a population vector
DAYS = [1, 2, 7, 14, 28]
TRIALS_PER_DAY = 3


def T(text, size=24, color=INK, **kw):
    return Text(text, font=FONT, font_size=size, color=color, **kw)


class SansText(Text):
    """Text in the scene font, so DecimalNumber can draw digits without LaTeX."""
    def __init__(self, text, **kwargs):
        kwargs.setdefault("font", FONT)
        super().__init__(text, **kwargs)


def cosine(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))


def population_column(values, side=0.2):
    """A population vector drawn as a column of small squares (grey -> blue)."""
    col = VGroup(*[
        Square(side, stroke_color=WHITE, stroke_width=1,
               fill_color=interpolate_color(ManimColor(LIGHT), BLUE, float(np.clip(v, 0, 1))),
               fill_opacity=1)
        for v in values])
    return col.arrange(DOWN, buff=0)


class TrialSimilarity(Scene):
    def construct(self):
        np.random.seed(1)
        # ---------------------------------------------------- the data ---
        # Two activity patterns that use different neurons. Over the days the
        # population slides from the first pattern towards the second.
        group = np.random.permutation(N) < N // 2
        base = np.where(group, 0.25 + 0.75 * np.random.rand(N), 0.0)      # Day-1 pattern
        other = np.where(~group, 0.25 + 0.75 * np.random.rand(N), 0.0)    # where it is heading
        other *= np.linalg.norm(base) / np.linalg.norm(other)

        def drift(day):                               # grows steadily with the number of days
            angle = np.radians(100) * (day - 1) / (DAYS[-1] - 1)
            return (np.cos(angle) - 1) * base + np.sin(angle) * other

        def trial(day, noise):
            return np.clip(base + drift(day) + noise * np.random.normal(size=N), 0, None)

        NOISE = 0.15          # small trial-to-trial noise: two Day-1 trials are ~0.95 alike
        day1 = trial(1, NOISE)
        repeat = trial(1, NOISE)
        day7 = trial(7, NOISE)
        day28 = trial(28, NOISE)

        # ============================================ part 1: two columns ==
        cx = -5.1
        col_a = population_column(day1).move_to([cx - 0.55, 0.55, 0])
        col_b = population_column(repeat).move_to([cx + 0.55, 0.55, 0])
        name_a = T("Day 1", 20).next_to(col_a, UP, buff=0.2)
        name_b = T("Day 1\nagain", 20, line_spacing=0.8).next_to(col_b, UP, buff=0.2)
        head = T("Two trials, same stimulus", 22, weight=BOLD).move_to([cx, 3.45, 0])
        side_note = T("20 neurons", 16, GREY).rotate(PI / 2).next_to(col_a, LEFT, buff=0.2)

        sim = ValueTracker(cosine(day1, repeat))
        sim_text = T("cosine similarity =", 20)
        sim_num = DecimalNumber(sim.get_value(), num_decimal_places=2, mob_class=SansText,
                                font_size=30, color=BLUE_E)
        sim_num.add_updater(lambda m: m.set_value(sim.get_value()))
        sim_row = VGroup(sim_text, sim_num).arrange(RIGHT, buff=0.15).move_to([cx, -2.05, 0])
        sim_num.add_updater(lambda m: m.next_to(sim_text, RIGHT, buff=0.15))

        self.play(FadeIn(head), FadeIn(col_a), FadeIn(name_a), FadeIn(side_note), run_time=0.9)
        self.play(FadeIn(col_b), FadeIn(name_b), run_time=0.7)
        self.play(FadeIn(sim_row), run_time=0.6)
        self.wait(1.2)
        for label, values in (("Day 7", day7), ("Day 28", day28)):
            new_col = population_column(values).move_to(col_b)
            new_name = T(label, 20).next_to(new_col, UP, buff=0.2)
            self.play(Transform(col_b, new_col), Transform(name_b, new_name),
                      sim.animate.set_value(cosine(day1, values)), run_time=1.5)
            self.wait(1.0)

        # ====================================== part 2: similarity matrix ==
        trials, trial_day = [], []
        for d in DAYS:
            for _ in range(TRIALS_PER_DAY):
                trials.append(trial(d, NOISE))
                trial_day.append(d)
        n = len(trials)
        S = np.array([[cosine(a, b) for b in trials] for a in trials])
        lo = S.min()

        cell = 0.2
        mx, my = 1.9, 1.35                               # centre of the matrix
        cells = VGroup()
        for i in range(n):
            for j in range(n):
                shade = (S[i, j] - lo) / (1 - lo)
                cells.add(Square(cell, stroke_width=0, fill_opacity=1,
                                 fill_color=interpolate_color(ManimColor(LIGHT), BLUE, shade))
                          .move_to([mx + (j - (n - 1) / 2) * cell, my - (i - (n - 1) / 2) * cell, 0]))
        half = n * cell / 2
        dividers = VGroup()
        for k in range(0, n + 1, TRIALS_PER_DAY):
            off = -half + k * cell
            dividers.add(Line([mx + off, my + half, 0], [mx + off, my - half, 0], color=WHITE, stroke_width=2.5))
            dividers.add(Line([mx - half, my - off, 0], [mx + half, my - off, 0], color=WHITE, stroke_width=2.5))
        day_ticks = VGroup()
        for b, d in enumerate(DAYS):
            pos = -half + (b + 0.5) * TRIALS_PER_DAY * cell
            day_ticks.add(T(str(d), 16, GREY).move_to([mx + pos, my + half + 0.2, 0]))
            day_ticks.add(T(str(d), 16, GREY).move_to([mx - half - 0.25, my - pos, 0]))
        m_title = T("Every trial against every trial", 22, weight=BOLD).move_to([mx, 3.45, 0])
        m_sub = T("day", 16, GREY).move_to([mx - half - 0.25, my + half + 0.2, 0])
        bar = VGroup(*[Square(0.2, stroke_width=0, fill_opacity=1,
                              fill_color=interpolate_color(ManimColor(LIGHT), BLUE, f))
                       for f in np.linspace(1, 0, 8)]).arrange(DOWN, buff=0).move_to([mx + half + 0.55, my, 0])
        bar_text = VGroup(T("alike", 15, GREY).next_to(bar, UP, buff=0.1),
                          T("not\nalike", 15, GREY, line_spacing=0.8).next_to(bar, DOWN, buff=0.1))

        self.play(FadeIn(m_title), FadeIn(day_ticks), FadeIn(m_sub), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.004), run_time=2.0)
        self.play(FadeIn(dividers), FadeIn(bar), FadeIn(bar_text), run_time=0.6)
        self.wait(1.0)

        # ---- similarity against days apart ----
        gaps = {}
        for i in range(n):
            for j in range(i + 1, n):
                gaps.setdefault(abs(trial_day[i] - trial_day[j]), []).append(S[i, j])
        gap_x = sorted(gaps)
        gap_y = [float(np.mean(gaps[g])) for g in gap_x]

        ax = Axes(x_range=[0, 30, 10], y_range=[0, 1, 0.5], x_length=4.2, y_length=1.5,
                  axis_config={"color": INK, "stroke_width": 2, "include_tip": False}).move_to([mx + 0.15, -1.85, 0])
        ax_text = VGroup(
            T("days apart", 16).next_to(ax, DOWN, buff=0.32),
            T("similarity", 16).rotate(PI / 2).next_to(ax, LEFT, buff=0.42),
            *[T(str(x), 14, GREY).next_to(ax.c2p(x, 0), DOWN, buff=0.1) for x in (0, 10, 20, 30)],
            *[T(str(y), 14, GREY).next_to(ax.c2p(0, y), LEFT, buff=0.1) for y in (0, 1)],
        )
        points = VGroup(*[Dot(ax.c2p(x, y), radius=0.06, color=BLUE_E) for x, y in zip(gap_x, gap_y)])
        self.play(FadeIn(ax), FadeIn(ax_text), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(p, scale=2) for p in points], lag_ratio=0.25), run_time=2.0)

        caption = T("Trials on the same day look alike. The more days apart, the less alike.", 24)
        caption.move_to([0, -3.55, 0])
        self.play(FadeIn(caption), run_time=0.8)
        self.wait(3.0)
