"""
Manim animation of representational drift, Day 1 -> Day 10.

Scenes
------
DriftMain      three panels (task / neurons / readout) + a few followed neurons,
               then the "re-sort the neurons" trick on Day 10.
DriftGeometry  3D view: the activity ring warps a lot in directions the
               readout cannot see, and also in directions it can.

Render both and join them with:   ./render.sh
(no LaTeX needed - all labels use plain Text)
"""
import colorsys

import numpy as np
from manim import *

from drift_model import DAYS, FOLLOW_SET, N, P, READOUT_RADIUS, DriftModel

# ----------------------------------------------------------------- style ---
BG = "#0e1116"
INK = "#e6e9ef"
MUTED = "#8b93a1"
ACCENT = "#ffd166"
FOLLOW_COLORS = ["#ffd166", "#4cc9f0", "#80ed99", "#ff8fa3"]   # one per followed neuron
FONT = "Inter"
config.background_color = BG

MAGMA = np.array([
    [0, 0, 4], [29, 17, 71], [81, 18, 124], [130, 38, 129], [183, 55, 121],
    [231, 82, 99], [252, 137, 97], [254, 196, 136], [252, 253, 191],
], dtype=float)
VMIN, VMAX = 0.40, 1.45      # activity range shown by the heat map


def heat_rgb(values):
    """Map activity values to magma colours (uint8, shape (..., 3))."""
    v = np.clip((np.asarray(values) - VMIN) / (VMAX - VMIN), 0, 1) * (len(MAGMA) - 1)
    lo = np.clip(np.floor(v).astype(int), 0, len(MAGMA) - 2)
    f = (v - lo)[..., None]
    return ((1 - f) * MAGMA[lo] + f * MAGMA[lo + 1]).astype(np.uint8)


def pos_color(theta):
    """One colour per track position, shared by every panel."""
    r, g, b = colorsys.hsv_to_rgb((theta / (2 * np.pi)) % 1.0, 0.62, 1.0)
    return rgb_to_color([r, g, b])


def T(text, size=22, color=INK, weight=NORMAL):
    return Text(text, font=FONT, font_size=size, color=color, weight=weight)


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


# ================================================================ scene 1 ==
class DriftMain(Scene):
    def construct(self):
        model = DriftModel()
        day = ValueTracker(1.0)
        self.lap = 0.0                      # mouse position, in laps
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

        # ---------------------------------------------- left: the track ---
        PY = 0.72                                   # centre height of panels
        tc = np.array([-4.95, PY, 0.0])
        R = 1.15
        track = VGroup(*[
            Arc(radius=R, start_angle=a, angle=2 * np.pi / 72 + 0.01,
                color=pos_color(a), stroke_width=9).move_arc_center_to(tc)
            for a in np.linspace(0, 2 * np.pi, 72, endpoint=False)])
        mouse = Dot(radius=0.13, color=WHITE).set_z_index(5)
        guess = Circle(radius=0.2, color=ACCENT, stroke_width=3.5).set_z_index(4)
        guess_old = Circle(radius=0.2, color=MUTED, stroke_width=3.5).set_z_index(3)
        leg1 = VGroup(Dot(radius=0.08, color=WHITE), T("animal", 15, MUTED)).arrange(RIGHT, buff=0.12)
        leg2 = VGroup(Circle(radius=0.09, color=ACCENT, stroke_width=3),
                      T("re-tuned readout", 15, MUTED)).arrange(RIGHT, buff=0.12)
        leg3 = VGroup(Circle(radius=0.09, color=MUTED, stroke_width=3),
                      T("frozen readout", 15, MUTED)).arrange(RIGHT, buff=0.12)
        legend = VGroup(leg1, leg2, leg3).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to(tc)
        t_title = T("The task", 24, weight=BOLD).move_to([tc[0], 2.5, 0])
        t_sub = T("same lap, every day", 17, MUTED).move_to([tc[0], -1.0, 0])

        # ------------------------------------------- middle: heat map ---
        HW, HH = 3.7, 2.75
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
        h_title = T("The neurons", 24, weight=BOLD).move_to([0, 2.5, 0])
        h_x = T("position on the track", 17, MUTED).move_to([0, -1.0, 0])
        h_y = T("neurons, sorted by Day 1", 17, MUTED).rotate(PI / 2).move_to([-HW / 2 - 0.3, PY, 0])
        h_y2 = T("same neurons, sorted by Day 10", 17, ACCENT).rotate(PI / 2).move_to(h_y)
        sweep = Line(UP * HH / 2, DOWN * HH / 2, color=WHITE, stroke_width=1.5).set_opacity(0.55)
        marks = VGroup(*[Rectangle(width=HW + 0.1, height=row_h + 0.05, color=c, stroke_width=2.5).set_z_index(6)
                         for c in FOLLOW_COLORS])
        for mk, i in zip(marks, FOLLOW_SET):
            mk.add_updater(lambda m, i=i: m.move_to(rows[i].get_center()))

        # --------------------------------------------- right: readout ---
        S = 2.75
        rc = np.array([4.95, PY, 0.0])
        box = Square(S, color=MUTED, stroke_width=1.5).move_to(rc)
        diag = DashedLine(rc + [-S / 2, -S / 2, 0], rc + [S / 2, S / 2, 0], color=MUTED,
                          stroke_width=1.5, dash_length=0.08)
        true0, _ = model.decoded_trials(1)
        dots = VGroup(*[Dot(radius=0.055, color=pos_color(a)) for a in true0])
        dots_old = VGroup(*[Dot(radius=0.045, color="#aab1bd") for _ in true0])
        r_title = T("The readout", 24, weight=BOLD).move_to([rc[0], 2.5, 0])
        r_x = T("true position", 17, MUTED).move_to([rc[0], -1.0, 0])
        r_y = T("decoded position", 17, MUTED).rotate(PI / 2).move_to([rc[0] - S / 2 - 0.3, PY, 0])
        err_text = day_stack(
            lambda d: T(f"re-tuned (color): {model.mean_error_deg(d, 'tuned'):.0f}° off", 15, INK),
            lambda m: m.move_to(rc + [-S / 2 + 0.12, S / 2 - 0.2, 0], aligned_edge=LEFT))
        err_old = day_stack(
            lambda d: T(f"frozen (gray): {model.mean_error_deg(d, 'frozen'):.0f}° off", 15, "#aab1bd"),
            lambda m: m.move_to(rc + [-S / 2 + 0.12, S / 2 - 0.46, 0], aligned_edge=LEFT))

        # ------------------------------ bottom: a few neurons' curves ---
        n_f = len(FOLLOW_SET)
        PW, GAP, CH = 2.75, 0.55, 0.8
        base_y = -2.88
        starts = [-(n_f * PW + (n_f - 1) * GAP) / 2 + j * (PW + GAP) for j in range(n_f)]

        def curve_points(values, x0):
            x = x0 + np.arange(P + 1) / P * PW
            v = np.append(values, values[0])
            y = base_y + np.clip((v - VMIN) / (VMAX - VMIN), 0, 1.05) * CH
            return np.column_stack([x, y, np.zeros(P + 1)])

        day1 = model.activity(1)
        baseline = VGroup(*[Line([x0, base_y, 0], [x0 + PW, base_y, 0], color=MUTED, stroke_width=1.5)
                            for x0 in starts])
        ghost = VGroup(*[
            DashedVMobject(VMobject(color=MUTED, stroke_width=2).set_points_as_corners(
                curve_points(day1[i], x0)), num_dashes=50)
            for i, x0 in zip(FOLLOW_SET, starts)])
        curves = VGroup(*[VMobject(color=c, stroke_width=4) for c in FOLLOW_COLORS])
        c_title = VGroup(T(f"Follow {n_f} neurons", 20, INK, BOLD),
                         T("(the outlined rows)   ·   dashed = Day 1 tuning", 16, MUTED))
        c_title.arrange(RIGHT, buff=0.2).move_to([0, -1.62, 0])

        def make_note(i, color):
            def note(d):
                if model.gain[d - 1, i] < 0.2:
                    return T("almost silent", 17, MUTED)
                return T(f"fires near {model.peak_deg(d, i):.0f}°", 17, color)
            return note
        notes = [day_stack(make_note(i, c), lambda m, x0=x0: m.move_to([x0 + PW / 2, base_y - 0.24, 0]))
                 for i, c, x0 in zip(FOLLOW_SET, FOLLOW_COLORS, starts)]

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
            for cv, i, x0 in zip(curves, FOLLOW_SET, starts):
                cv.set_points_as_corners(curve_points(x[i], x0))

            true, err = model.decoded_trials(t, "tuned")
            _, err_f = model.decoded_trials(t, "frozen")
            for group, errs in ((dots, err), (dots_old, err_f)):
                for dot, a, e in zip(group, true, errs):
                    u = a / (2 * np.pi)
                    v = float(np.clip(u + e / (2 * np.pi), 0, 1))
                    dot.move_to(rc + [(u - 0.5) * S, (v - 0.5) * S, 0])

            mouse.move_to(tc + R * np.array([np.cos(ang), np.sin(ang), 0]))
            j = int(self.lap * len(true)) % len(true)
            ga = ang + err[j]
            guess.move_to(tc + R * np.array([np.cos(ga), np.sin(ga), 0]))
            gf = ang + err_f[j]
            guess_old.move_to(tc + R * np.array([np.cos(gf), np.sin(gf), 0]))
            sweep.move_to([hc[0] - HW / 2 + self.lap * HW, hc[1], 0])

            for group in (day_text, err_text, err_old, *notes):
                show_only(group, k)
            for j2, tick in enumerate(ticks):
                tick.set_color(ACCENT if j2 <= k else MUTED)

        driver = Mobject()
        driver.add_updater(refresh)
        refresh()

        caption_pos = [0, -3.72, 0]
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
            day_text, ticks, track, legend, t_title, t_sub, heat, frame, h_title, h_x, h_y,
            box, diag, dots_old, dots, r_title, r_x, r_y, err_text, err_old, baseline, ghost, curves,
            c_title, *notes, mouse, guess_old, guess, sweep, marks)
        self.add(driver)
        self.play(FadeIn(everything), run_time=1.0)
        self.play(*say("Day 1: each neuron fires at its own spot on the track."), run_time=0.6)
        self.wait(2.6)
        self.play(*say("A readout listens to all of them and tells where the animal is."),
                  run_time=0.6)
        self.wait(2.6)

        # -------------------------------------------------- Days 2..10 ---
        lines = {
            2: "Now the days go by. Same track, same behavior...",
            4: "...but neurons shift their favorite spot, fade out, or switch on.",
            6: "A readout frozen on Day 1 (gray) drifts off target.",
            8: "A readout that re-tunes a little each day (color) stays accurate.",
            10: "One neuron does not stand for one thing forever.",
        }
        for d in range(2, DAYS + 1):
            anims = [day.animate(rate_func=smooth).set_value(d)]
            if d in lines:
                anims += say(lines[d])
            self.play(*anims, run_time=1.5)
            self.wait(0.9)
        self.wait(0.6)

        # ---------------------------------------------- re-sort trick ---
        self.play(*say("Sorted the Day 1 way, Day 10 looks like a mess."), run_time=0.6)
        self.wait(2.0)
        order = model.order_by_day(DAYS)
        moves = [rows[i].animate.set_y(slot_y(k)) for k, i in enumerate(order)]
        self.play(*moves, FadeOut(h_y), FadeIn(h_y2),
                  *say("Re-sort the same neurons by where they fire today...", ACCENT),
                  run_time=2.4)
        self.wait(0.8)
        self.play(*say("...and the map is back. It is just carried by different neurons.", ACCENT),
                  run_time=0.6)
        self.wait(3.2)
        for mk in marks:
            mk.clear_updaters()
        driver.clear_updaters()
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)


# ================================================================ scene 2 ==
class DriftGeometry(ThreeDScene):
    def construct(self):
        model = DriftModel()
        day = ValueTracker(1.0)
        theta = model.theta
        RAD, FLOOR, LIFT = 1.9, -1.35, 1.15     # ring size, floor height, z scale

        self.set_camera_orientation(phi=66 * DEGREES, theta=-55 * DEGREES, zoom=0.95)
        self.camera.frame_center = np.array([0.0, 0.0, -0.1])

        # fixed (2D) labels
        head = T("Where does the drift go?", 34, weight=BOLD).to_edge(UP, buff=0.35)
        day_text = day_stack(lambda d: T(f"Day {d}", 34, ACCENT, BOLD),
                             lambda m: m.to_corner(UL, buff=0.5).shift(DOWN * 0.9))
        key = VGroup(
            T("bright ring: activity of all the neurons", 18, INK),
            T("its shadow on the floor: what a frozen readout sees", 18, INK),
            T("white circle: the shadow on Day 1", 18, MUTED),
            T("up / down: a direction that readout is blind to", 18, MUTED),
        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT).to_corner(DL, buff=0.45).shift(UP * 0.8)
        self.add_fixed_in_frame_mobjects(head, day_text, key)
        self.remove(head, day_text, key)

        # floor = the readout plane
        floor = Square(2 * RAD + 1.6, color=MUTED, stroke_width=1.5,
                       fill_color="#1a2030", fill_opacity=0.55).shift(OUT * FLOOR)
        day1 = Circle(radius=RAD, stroke_width=2.5).set_stroke(WHITE, opacity=0.7).shift(OUT * FLOOR)
        c = RAD + 0.8
        up = Arrow([-c, c, FLOOR], [-c, c, FLOOR + 2.6], color=MUTED, stroke_width=3,
                   buff=0, max_tip_length_to_length_ratio=0.08)

        ring = VGroup(*[Line(ORIGIN, RIGHT, color=pos_color(a), stroke_width=8) for a in theta])
        shadow = VGroup(*[Line(ORIGIN, RIGHT, color=pos_color(a), stroke_width=5).set_opacity(0.6)
                          for a in theta])
        drop_idx = list(range(0, P, 3))
        drops = VGroup(*[Line(ORIGIN, RIGHT, color=pos_color(theta[i]), stroke_width=1.5).set_opacity(0.5)
                         for i in drop_idx])

        def refresh(_m=None):
            t = day.get_value()
            seen = model.readout(t, "frozen") / READOUT_RADIUS * RAD      # (2, P)
            top = np.column_stack([seen[0], seen[1], LIFT * model.hidden_height(t)])
            low = top.copy()
            low[:, 2] = FLOOR
            for i in range(P):
                k = (i + 1) % P
                ring[i].put_start_and_end_on(top[i], top[k] + 1e-6)
                shadow[i].put_start_and_end_on(low[i], low[k] + 1e-6)
            for seg, i in zip(drops, drop_idx):
                seg.put_start_and_end_on(low[i], top[i] + OUT * 1e-4)
            show_only(day_text, int(np.clip(round(t), 1, DAYS)) - 1)

        driver = Mobject()
        driver.add_updater(refresh)
        refresh()

        self.caption = None

        def say(text, color=INK):
            new = T(text, 24, color).to_edge(DOWN, buff=0.3)
            self.add_fixed_in_frame_mobjects(new)
            self.remove(new)
            anims = [FadeIn(new)]
            if self.caption is not None:
                anims.append(FadeOut(self.caption))
            self.caption = new
            return anims

        self.add(driver)
        self.begin_ambient_camera_rotation(rate=0.07)
        self.play(FadeIn(head), FadeIn(floor), FadeIn(day1), FadeIn(up), run_time=0.8)
        self.play(FadeIn(ring), FadeIn(shadow), FadeIn(drops), FadeIn(day_text), FadeIn(key),
                  run_time=0.8)
        self.play(*say("Day 1: the ring sits right above its shadow."), run_time=0.5)
        self.wait(2.2)
        lines = {2: "The ring bends up and down: drift the readout cannot see.",
                 5: "But the shadow changes too: some drift leaks into what the readout sees.",
                 8: "That leak is why a frozen readout drifts off target."}
        for d in range(2, DAYS + 1):
            anims = [day.animate(rate_func=smooth).set_value(d)]
            if d in lines:
                anims += say(lines[d])
            self.play(*anims, run_time=1.3)
            self.wait(0.7)
        self.play(*say("Drift is partly hidden, partly not. Re-tuning the readout covers the rest.", ACCENT),
                  run_time=0.6)
        self.wait(3.8)
        driver.clear_updaters()
        self.stop_ambient_camera_rotation()
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
