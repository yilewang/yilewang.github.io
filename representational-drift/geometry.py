"""
From tuning curves to a shape in neuron space, as click-through pieces (Manim Slides).

    manim-slides render --quality=h --fps 30 geometry.py Geometry
    python build_talk.py

1. Two tuning curves in the same axes (neuron 1, neuron 2), x-axis "stimuli". One colour bar
   at the bottom stands for the stimulus: sound frequency from low to high.
2. The plot folds into a new picture: neuron 1 on the x-axis, neuron 2 on the y-axis.
   The stimuli trace a shape there, coloured like the bar.
3. The tuning curves come back next to the shape, and the two are linked. Every neuron fires
   more, then less: the shape grows, then shrinks.
4. The neurons change what they respond to (each becomes a mix of the two): the shape turns
   and moves, but keeps its form.
5. The picture splits in two: "Geometry preserved" and "Geometry deformed".
6. Last piece (the web page cuts it into a left and a right half that play on their own):
   left, the shape turns and moves but keeps its form; right, the shape is bent out of form.
"""
import numpy as np
from manim import *
from manim_slides import Slide

from scenes import INK, MUTED, T

N = 120                                    # pieces each curve is drawn with
S = np.linspace(0, 1, N + 1)               # the stimulus, from low (0) to high (1)
# one colour that only gets lighter: dark blue for low sounds, near white for high ones
STOPS = ["#2a5488", "#3b82c4", "#6fb3ec", "#b5dcff", "#f4faff"]


def tone(s):
    x = float(np.clip(s, 0, 1)) * (len(STOPS) - 1)
    i = min(int(x), len(STOPS) - 2)
    return interpolate_color(ManimColor(STOPS[i]), ManimColor(STOPS[i + 1]), x - i)


def bump(centre, width):
    return np.exp(-0.5 * ((S - centre) / width) ** 2)


R1 = 0.10 + 0.65 * bump(0.36, 0.14)        # firing rate of neuron 1 for every stimulus
R2 = 0.10 + 0.65 * bump(0.64, 0.14)        # ... and of neuron 2
# what the two neurons do after a drift that does NOT keep the shape
R1_NEW = 0.12 + 0.60 * bump(0.24, 0.10) + 0.34 * bump(0.80, 0.09)
R2_NEW = 0.16 + 0.50 * bump(0.52, 0.26)
TURN, MOVE = 38 * DEGREES, np.array([0.18, 0.22])    # the drift that keeps the shape


def coloured_line(points, width=6):
    """A line through `points`, coloured from low to high along its length."""
    return VGroup(*[Line(points[i], points[i + 1], stroke_width=width, color=tone((i + 0.5) / N))
                    .set_cap_style(CapStyleType.ROUND) for i in range(N)])


def set_line(line, points):
    for i, piece in enumerate(line):
        piece.set_points_as_corners([points[i], points[i + 1]])


def corner(origin, width, height):
    """Two axes that meet at `origin`."""
    o = np.array([origin[0], origin[1], 0.0])
    return VGroup(Line(o, o + UP * height), Line(o, o + RIGHT * width)).set_stroke(MUTED, 2.5)


def colour_bar(left, y, width, height=0.22, parts=80):
    step = width / parts
    return VGroup(*[Rectangle(width=step * 1.08, height=height, stroke_width=0, fill_opacity=1,
                              fill_color=tone((k + 0.5) / parts)).move_to([left + (k + 0.5) * step, y, 0])
                    for k in range(parts)])


class Geometry(Slide):
    def construct(self):
        self.wait_time_between_slides = 0.1
        jobs = []                                   # things to redraw on every frame
        driver = Mobject()
        driver.add_updater(lambda m: [job() for job in jobs])
        self.add(driver)                            # first, so nothing is taken for a still picture

        # ---------------- 1. two tuning curves in the same axes ----------------
        W, H, LEFT_X, Y0 = 7.0, 3.9, -3.5, -1.55
        rates = (R1, R2)

        def on_plot(s_, r):
            return np.array([LEFT_X + s_ * W, Y0 + r * H / 0.85, 0.0])

        axes = corner((LEFT_X, Y0), W, H)
        curves = [coloured_line([on_plot(S[i], rates[k][i]) for i in range(N + 1)]) for k in range(2)]
        names = [T(f"neuron {k + 1}", 28).move_to(on_plot(S[np.argmax(rates[k])], rates[k].max()) + UP * 0.38)
                 for k in range(2)]
        rate_label = T("firing rate", 22, MUTED).rotate(PI / 2).move_to([LEFT_X - 0.35, Y0 + H / 2, 0])
        x_label = T("stimuli", 24, MUTED).move_to([0, Y0 - 0.35, 0])
        # one colour bar for the stimulus, bottom centre; it stays there for the whole slide
        BAR_Y = -3.0
        bar = colour_bar(LEFT_X, BAR_Y, W)
        low = T("low", 20, MUTED).move_to([LEFT_X - 0.45, BAR_Y, 0])
        high = T("high", 20, MUTED).move_to([LEFT_X + W + 0.5, BAR_Y, 0])
        what = T("sound frequency", 22, MUTED).move_to([0, BAR_Y - 0.42, 0])
        self.add(axes, *curves, *names, rate_label, x_label, bar, low, high, what)
        self.wait(0.3)

        # one stimulus at a time: the same sound gives one firing rate in each neuron
        s = ValueTracker(0.0)
        marks = VGroup(Line(ORIGIN, UP, stroke_width=2, color=INK).set_opacity(0.55),
                       Dot(radius=0.11, stroke_width=0), Dot(radius=0.11, stroke_width=0),
                       Triangle(color=INK, fill_opacity=1, stroke_width=0).scale(0.09).rotate(PI))

        def place_marks():
            v = s.get_value()
            x = LEFT_X + v * W
            marks[0].put_start_and_end_on([x, Y0, 0], [x, Y0 + H, 0])
            for k in range(2):
                marks[1 + k].move_to(on_plot(v, np.interp(v, S, rates[k]))).set_fill(tone(v), 1).set_stroke(WHITE, 2)
            marks[3].move_to([x, BAR_Y + 0.2, 0])
        place_marks()
        jobs.append(place_marks)
        self.play(FadeIn(marks), run_time=0.4)
        self.play(s.animate.set_value(1.0), run_time=3.5, rate_func=smooth)
        self.play(FadeOut(marks), run_time=0.4)
        jobs.clear()
        self.next_slide()

        # ---------------- 2. fold the plot into a new one: neuron 1 against neuron 2 ----------------
        SIDE, ORG = 4.6, np.array([-2.1, -1.95, 0.0])

        def in_space(r1, r2, origin=ORG, side=SIDE):
            return origin + side * np.array([r1, r2, 0.0])

        space_axes = corner(ORG, SIDE, SIDE)
        shape = coloured_line([in_space(R1[i], R2[i]) for i in range(N + 1)])
        x_name = T("neuron 1", 26).move_to(ORG + [SIDE / 2, -0.32, 0])
        y_name = T("neuron 2", 26).rotate(PI / 2).move_to(ORG + [-0.32, SIDE / 2, 0])
        self.play(
            Transform(curves[0], shape), Transform(curves[1], shape.copy()),
            Transform(axes, space_axes),
            Transform(names[0], x_name), Transform(names[1], y_name, path_arc=PI / 2),
            FadeOut(rate_label), FadeOut(x_label),
            run_time=3.2, rate_func=smooth)
        self.remove(curves[1])
        shape, space_axes, x_name, y_name = curves[0], axes, names[0], names[1]
        self.wait(0.3)

        # walk along the shape from low to high, with a pointer on the colour bar
        s.set_value(0.0)
        walker = Dot(radius=0.12, stroke_width=0)
        pointer = Triangle(color=INK, fill_opacity=1, stroke_width=0).scale(0.09).rotate(PI)

        def place_walker():
            v = s.get_value()
            walker.move_to(in_space(np.interp(v, S, R1), np.interp(v, S, R2)))
            walker.set_fill(tone(v), 1).set_stroke(WHITE, 2)
            pointer.move_to([LEFT_X + W * v, BAR_Y + 0.2, 0])
        place_walker()
        jobs.append(place_walker)
        self.play(FadeIn(walker), FadeIn(pointer), run_time=0.3)
        self.play(s.animate.set_value(1.0), run_time=3.0, rate_func=smooth)
        self.play(FadeOut(walker), FadeOut(pointer), run_time=0.3)
        jobs.clear()
        self.next_slide()

        # ---------------- 3 and 4. tuning curves and shape, side by side and linked ----------------
        start = np.array([[R1[i], R2[i]] for i in range(N + 1)])
        centre = start.mean(0)
        SHIFT = RIGHT * 3.3
        picture = VGroup(space_axes, x_name, y_name, shape)
        P_ORG = np.array([-6.1, ORG[1], 0.0])       # the small tuning plot: same height and scale as the shape's axes

        def on_small(s_, r):
            return P_ORG + np.array([s_ * SIDE, r * SIDE, 0.0])

        small_axes = corner(P_ORG, SIDE, SIDE)
        small = [coloured_line([on_small(S[i], start[i, k]) for i in range(N + 1)], width=5) for k in range(2)]
        tags = [T(f"neuron {k + 1}", 24) for k in range(2)]
        small_x = T("stimuli", 22, MUTED).move_to(P_ORG + [SIDE / 2, -0.32, 0])
        small_y = T("firing rate", 22, MUTED).rotate(PI / 2).move_to(P_ORG + [-0.32, SIDE / 2, 0])
        gain, turned = ValueTracker(1.0), ValueTracker(0.0)

        def rates_now():                             # what the two neurons do right now, for every stimulus
            a = turned.get_value() * TURN
            rot = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
            return ((start - centre) @ rot.T + centre + turned.get_value() * MOVE) * gain.get_value()

        def redraw_linked():
            now = rates_now()
            set_line(shape, [in_space(p[0], p[1], ORG + SHIFT) for p in now])
            for k in range(2):
                set_line(small[k], [on_small(S[i], now[i, k]) for i in range(N + 1)])
                top = int(np.argmax(now[:, k]))
                tags[k].move_to(on_small(S[top], now[top, k]) + UP * 0.3)
        self.play(picture.animate.shift(SHIFT), run_time=1.2, rate_func=smooth)
        redraw_linked()
        jobs.append(redraw_linked)
        self.play(FadeIn(small_axes), FadeIn(small_x), FadeIn(small_y), *[FadeIn(m) for m in small + tags],
                  run_time=0.8)
        ghost_shape = shape.copy().set_stroke(opacity=0.22)      # where the shape started
        self.add(ghost_shape)
        self.bring_to_front(shape)

        def caption(text):
            return T(text, 30, weight=BOLD).move_to([0, 3.45, 0])

        note = caption("Every neuron fires more: the shape grows")
        self.play(FadeIn(note), run_time=0.4)
        self.play(gain.animate.set_value(1.3), run_time=1.8, rate_func=smooth)
        self.wait(0.6)
        note_2 = caption("Every neuron fires less: the shape shrinks")
        self.play(FadeOut(note), FadeIn(note_2), run_time=0.4)
        self.play(gain.animate.set_value(0.7), run_time=2.2, rate_func=smooth)
        self.wait(0.6)
        self.play(gain.animate.set_value(1.0), FadeOut(note_2), run_time=1.2, rate_func=smooth)
        self.next_slide()

        note_3 = caption("Neurons change what they respond to: the shape turns, but keeps its form")
        self.play(FadeIn(note_3), run_time=0.4)
        self.play(turned.animate.set_value(1.0), run_time=3.5, rate_func=smooth)
        self.wait(1.2)
        self.next_slide()

        # back to the single picture, ready to split
        self.play(turned.animate.set_value(0.0), FadeOut(note_3), run_time=1.0, rate_func=smooth)
        jobs.clear()
        self.remove(ghost_shape)
        self.play(FadeOut(small_axes), FadeOut(small_x), FadeOut(small_y), *[FadeOut(m) for m in small + tags],
                  picture.animate.shift(-SHIFT), run_time=1.0, rate_func=smooth)

        # ---------------- 5. split into two cases ----------------
        right = VGroup(space_axes, x_name, y_name, shape)
        left = right.copy()
        self.add(left)
        titles = [T("Geometry preserved", 32, weight=BOLD).move_to([-3.55, 3.4, 0]),
                  T("Geometry deformed", 32, weight=BOLD).move_to([3.55, 3.4, 0])]
        self.play(left.animate.scale(0.84).move_to([-3.75, 0.45, 0]),
                  right.animate.scale(0.84).move_to([3.35, 0.45, 0]),
                  FadeIn(titles[0], shift=LEFT * 0.4), FadeIn(titles[1], shift=RIGHT * 0.4),
                  run_time=1.8, rate_func=smooth)
        self.wait(0.2)
        self.next_slide()

        # ---------------- 6. left keeps its shape, right loses it ----------------
        def frame_of(panel):                         # where a panel's axes start, and how long they are
            return panel[0][0].get_start(), panel[0][0].get_length()

        (org_l, side_l), (org_r, side_r) = frame_of(left), frame_of(right)
        turn = np.array([[np.cos(TURN), -np.sin(TURN)], [np.sin(TURN), np.cos(TURN)]])
        end = (start - centre) @ turn.T + centre + MOVE
        assert end.min() > 0.02 and end.max() < 0.98, (end.min(), end.max())
        bent = np.array([[R1_NEW[i], R2_NEW[i]] for i in range(N + 1)])
        for panel in (left, right):                  # a faint copy of the first shape stays behind
            ghost = panel[3].copy().set_stroke(opacity=0.22)
            self.add(ghost)
            self.bring_to_front(panel[3])
        t = ValueTracker(0.0)

        def move_shapes():
            v = t.get_value()
            a = v * TURN
            rot = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
            now = (start - centre) @ rot.T + centre + v * MOVE          # turned and moved, never bent
            set_line(left[3], [in_space(p[0], p[1], org_l, side_l) for p in now])
            now = start + v * (bent - start)
            set_line(right[3], [in_space(p[0], p[1], org_r, side_r) for p in now])
        jobs.append(move_shapes)
        self.wait(0.2)
        self.play(t.animate.set_value(1.0), run_time=3.0, rate_func=smooth)
        self.wait(0.4)
