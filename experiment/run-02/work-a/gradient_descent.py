"""Gradient Descent — four scenes animating the Explanation Plan (explanation-plan.md).

STORYBOARD (one chain link per scene/beat; representation: Landscape + Agent-in-a-world, 2D
justified: one knob = one axis; a 3D bowl adds a dimension the chain never uses).

Scene 1  WrongnessIsHeight  (links 1-2, ~21 s)
  beat 1  knob on an axis; turn it, measure wrongness -> a bar rises.  Focal: the bar.
          Move: GrowFromPoint bars, Ticker-free.  Care: "what IS this graph?"
  beat 2  sweep the knob across; the measuring dot traces the full curve (Trace-Build,
          Morph-Don't-Fade: the trace IS the curve).  Focal: the riding dot.
  beat 3  lowest point flagged green (concept reveal + Flash).  Focal: min dot.
  beat 4  fog rolls in (curve dims to 0.15), naive sampling: 12 bright dots, a
          measurements Ticker grinding, caption "never see the whole landscape".
          Closing tension (footer): standing at one spot — what CAN you know?

Scene 2  TheTiltUnderfoot  (link 3, ~14 s)
  beat 1  same foggy world; walker (glow dot) drops onto the left slope; its knob-shadow
          triangle rides the axis below (walker = knob).  Focal: walker.
  beat 2  headlamp: tiny bright arc of curve underfoot; Rack-Focus (world stays dim).
  beat 3  the felt tilt: ORANGE tangent tick grows underfoot, morphs into a downhill
          arrow whose LENGTH = steepness (visual grammar for the whole film).
          Closing tension: downhill is that way — but how big a step?

Scene 3  HowBigAStep  (links 4-5, ~26 s)
  beat 1  Rule A caption (red): same-size steps.  Mechanical uniform hops; steps Ticker.
  beat 2  the bounce: hops straddle the green min dot forever, Flash at each crossing,
          ticker grinds on, caption "bounces forever".  Focal: bouncing walker.
  beat 3  Rule B caption (green): step as big as the ground is steep.  Path A ghosts,
          walker flies back to start; feel(arrow)->hop loop, arrows shrinking; settles.
          Contrast-Pair: red ghost zigzag vs green settling path on the same floor.
          Closing tension: what decides exactly where it stops?

Scene 4  RepeatUntilFlat  (link 6, ~22 s)
  beat 1  fresh start from the OTHER side (generality): feel->step ritual, 7 shrinking
          hops (Trace-Build).  Focal: the rhythm itself.
  beat 2  flat tick at the bottom: zero tilt = zero step = it stops itself (pulse).
  beat 3  the fog lifts (Morph: fog thins away UP), whole curve + path revealed, Flash.
  beat 4  naming on the finished picture: title morphs to GRADIENT DESCENT, caption
          names the tilt "the gradient", footer lands the word-rule.  Opens nothing.
"""

import sys
import numpy as np

sys.path.insert(0, "/Users/albi/Projects/manim-craft/skill/manim-craft/scripts")

from manim import *  # noqa: E402
from craft import lint  # noqa: E402

# ---------------------------------------------------------------- the landscape
X_STAR = 6.0
ALPHA = 2.2                      # step factor for Rule B / scene 4


def f(x):
    return 0.55 + 0.115 * (x - X_STAR) ** 2


def fp(x):
    return 0.23 * (x - X_STAR)


GD_LEFT = [1.0, 3.53, 4.78, 5.397, 5.702, 5.853, 5.927, 5.964]
GD_RIGHT = [9.3, 7.63, 6.805, 6.398, 6.197, 6.097, 6.048, 6.024]
FIXED = [1.0, 2.1, 3.2, 4.3, 5.4, 6.5, 5.4, 6.5, 5.4, 6.5, 5.4, 6.5]

CURVE_COLOR = BLUE_B
FEEL_COLOR = ORANGE
RULE_A_COLOR = RED_B
RULE_B_COLOR = GREEN_B
CAP_Y = 2.35
FOOT_Y = -3.32


# ---------------------------------------------------------------- world builders
def make_axes():
    axes = Axes(
        x_range=(0, 10, 1), y_range=(0, 5, 1),
        x_length=11.0, y_length=4.6, tips=False,
        axis_config={"stroke_color": GREY_B, "stroke_width": 2, "include_ticks": False},
    )
    axes.to_edge(DOWN, buff=1.05)
    return axes


def make_labels(axes):
    xl = Text("knob position →", font_size=24, color=GREY_A)
    xl.move_to(axes.c2p(9.0, 0) + UP * 0.32)
    yl = Text("how wrong", font_size=24, color=GREY_A).rotate(90 * DEGREES)
    yl.next_to(axes.c2p(0, 3.4), LEFT, buff=0.18)
    return VGroup(xl, yl)


def make_curve(axes, opacity=1.0):
    c = axes.plot(f, x_range=[0, 10, 0.05], color=CURVE_COLOR, stroke_width=4)
    c.set_stroke(opacity=opacity)
    c.set_z_index(1.2)   # above the fog fills: terrain stays a faint hint, not a mystery
    return c


def make_title(s, font_size=34, color=WHITE):
    return Text(s, font_size=font_size, weight=BOLD, color=color).to_edge(UP, buff=0.42)


def make_caption(s, color=GREY_A):
    t = Text(s, font_size=26, color=color).move_to([0, CAP_Y, 0])
    t.set_z_index(6)
    return t


def make_footer(s):
    t = Text(s, font_size=26, color=YELLOW_B, slant=ITALIC).move_to([0, FOOT_Y, 0])
    t.set_z_index(6)
    return t


def make_fog():
    spec = [  # (x, y, w, h, opacity)
        (-4.6, 0.30, 3.2, 1.6, 0.30), (-2.6, -0.90, 3.4, 1.9, 0.26),
        (-0.8, 0.45, 3.6, 1.5, 0.30), (1.2, -0.75, 3.4, 2.0, 0.26),
        (3.0, 0.20, 3.2, 1.6, 0.30), (4.8, -0.90, 3.0, 1.8, 0.26),
        (-3.6, -1.95, 3.4, 1.4, 0.22), (0.2, -2.05, 3.8, 1.4, 0.22),
        (3.8, -1.95, 3.2, 1.4, 0.22), (-1.6, 1.15, 3.0, 1.1, 0.24),
        (2.2, 1.10, 3.0, 1.1, 0.24),
    ]
    puffs = VGroup()
    for x, y, w, h, op in spec:
        cloud = VGroup()
        for s, o in ((1.5, op * 0.30), (1.0, op * 0.85)):   # soft halo under the core
            ww = min(w * s, 2 * (6.45 - abs(x)))
            e = Ellipse(width=ww, height=h * s).set_fill(GREY_C, o).set_stroke(width=0)
            e.move_to([x, y, 0])
            cloud.add(e)
        puffs.add(cloud)
    puffs.set_z_index(1)
    return puffs


def make_min_dot(axes, opacity=1.0):
    d = Dot(axes.c2p(X_STAR, f(X_STAR)), radius=0.075, color=GREEN_A)
    d.set_opacity(opacity)
    d.set_z_index(2)
    return d


def make_walker(point):
    core = Dot(point, radius=0.10, color=YELLOW)
    g1 = Circle(radius=0.21).set_fill(YELLOW, 0.30).set_stroke(width=0).move_to(point)
    g2 = Circle(radius=0.36).set_fill(YELLOW, 0.12).set_stroke(width=0).move_to(point)
    w = VGroup(g2, g1, core)
    w.set_z_index(5)
    return w


def attach_knob_shadow(axes, walker):
    """The walker IS the knob: a triangle rides the x-axis under it."""
    axis_y = axes.c2p(0, 0)[1]
    tri = Triangle(fill_color=YELLOW_B, fill_opacity=1, stroke_width=0).scale(0.10)
    tri.set_z_index(3)
    tri.add_updater(lambda t: t.move_to([walker.get_center()[0], axis_y - 0.16, 0]))
    tri.update(0)                      # place it NOW (static renders never tick updaters)
    conn = always_redraw(lambda: Line(
        [walker.get_center()[0], axis_y, 0], walker.get_center(),
        stroke_color=GREY_B, stroke_width=1.5, stroke_opacity=0.45))
    conn.set_z_index(0.5)
    return tri, conn


def tangent_dir(axes, x):
    h = 0.01
    v = axes.c2p(x + h, f(x + h)) - axes.c2p(x - h, f(x - h))
    return v / np.linalg.norm(v)


def make_tick(axes, x, length=1.35):
    d = tangent_dir(axes, x)
    p = axes.c2p(x, f(x))
    t = Line(p - d * length / 2, p + d * length / 2,
             stroke_color=FEEL_COLOR, stroke_width=7)
    t.set_z_index(4)
    return t


def make_feel_arrow(axes, x, alpha=ALPHA, color=FEEL_COLOR):
    """Downhill arrow whose length = the planned step (alpha * steepness)."""
    dxu = -alpha * fp(x)
    p0 = axes.c2p(x, f(x))
    p1 = axes.c2p(x + dxu, f(x) + fp(x) * dxu)
    a = Arrow(p0, p1, buff=0, stroke_color=color, fill_color=color,
              stroke_width=6, max_tip_length_to_length_ratio=0.22)
    a.set_z_index(4)
    return a


def hop_path(axes, x0, x1):
    a = axes.c2p(x0, f(x0))
    b = axes.c2p(x1, f(x1))
    h = min(0.70, 0.20 + 0.15 * abs(b[0] - a[0]))
    return ParametricFunction(
        lambda t: (1 - t) * a + t * b + np.array([0.0, 1.0, 0.0]) * h * 4 * t * (1 - t),
        t_range=[0, 1])


def make_ticker(label, tracker, color=GREY_A):
    t = Text(f"{label}: {int(round(tracker.get_value()))}", font_size=26,
             color=color).to_corner(UR, buff=0.45)
    t.set_z_index(6)
    t.add_updater(lambda m: m.become(
        Text(f"{label}: {int(round(tracker.get_value()))}", font_size=26, color=color)
        .to_corner(UR, buff=0.45).set_z_index(6)))
    return t


def ghost_path(axes, xs, color, opacity=0.30):
    """Static polyline of hop arcs (for keyframe scenes)."""
    g = VGroup()
    for x0, x1 in zip(xs[:-1], xs[1:]):
        seg = hop_path(axes, x0, x1)
        seg.set_stroke(color, width=3, opacity=opacity)
        g.add(seg)
    g.set_z_index(1.5)
    return g


# =================================================================== SCENE 1
class WrongnessIsHeight(Scene):
    """Links 1-2: wrongness is height; the landscape hides in fog."""

    def construct(self):
        axes = make_axes()
        labels = make_labels(axes)
        title = make_title("Wrongness is height")

        # ---- beat 1: one knob, one measurement, one bar --------------------
        self.play(Write(title), run_time=0.9)
        self.play(Create(axes), FadeIn(labels), run_time=1.2)

        axis_y = axes.c2p(0, 0)[1]
        knob = Triangle(fill_color=YELLOW_B, fill_opacity=1, stroke_width=0).scale(0.10)
        knob.move_to([axes.c2p(1.6, 0)[0], axis_y - 0.16, 0])
        knob_label = Text("the knob", font_size=24, color=GREY_A)
        knob_label.next_to(knob, DOWN, buff=0.12)
        cap = make_caption("turn the knob, measure how wrong")
        self.play(GrowFromCenter(knob), FadeIn(knob_label, shift=UP * 0.2),
                  Write(cap), run_time=1.0)

        bars = VGroup()
        for i, x in enumerate((1.6, 7.6, 4.8)):
            bar = Line(axes.c2p(x, 0), axes.c2p(x, f(x)),
                       stroke_color=BLUE_C, stroke_width=10, stroke_opacity=0.9)
            top = Dot(axes.c2p(x, f(x)), radius=0.06, color=BLUE_A)
            bars.add(VGroup(bar, top))
            move = knob.animate.move_to([axes.c2p(x, 0)[0], axis_y - 0.16, 0])
            if i == 1:   # the label served its purpose; don't leave it orphaned
                self.play(move, FadeOut(knob_label), run_time=0.5)
            else:
                self.play(move, run_time=0.5)
            self.play(GrowFromPoint(bar, bar.get_start()), FadeIn(top), run_time=0.55)
        self.wait(0.4)
        lint(self, "s1 beat1: bars")

        # ---- beat 2: sweep -> the landscape (Trace-Build) ------------------
        cap2 = make_caption("measure everywhere → a landscape of wrongness")
        xk = ValueTracker(0.0)
        ride = Dot(axes.c2p(0, f(0)), radius=0.07, color=BLUE_A)
        ride.add_updater(lambda m: m.move_to(axes.c2p(xk.get_value(), f(xk.get_value()))))
        knob.add_updater(lambda m: m.move_to(
            [axes.c2p(xk.get_value(), 0)[0], axis_y - 0.16, 0]))
        conn = always_redraw(lambda: Line(
            [axes.c2p(xk.get_value(), 0)[0], axis_y, 0], ride.get_center(),
            stroke_color=GREY_B, stroke_width=1.5, stroke_opacity=0.45))
        partial = always_redraw(lambda: axes.plot(
            f, x_range=[0, max(xk.get_value(), 0.02), 0.05],
            color=CURVE_COLOR, stroke_width=4))

        self.play(FadeTransform(cap, cap2), run_time=0.7)
        self.add(partial, conn, ride)
        self.play(xk.animate.set_value(10.0), bars.animate.set_opacity(0.25),
                  run_time=4.0, rate_func=smooth)
        knob.clear_updaters()
        ride.clear_updaters()

        curve = make_curve(axes)
        self.add(curve)
        self.remove(partial)
        self.play(FadeOut(ride), FadeOut(conn), FadeOut(knob, shift=DOWN * 0.2),
                  run_time=0.5)
        self.wait(0.4)
        lint(self, "s1 beat2: landscape", ignore=(xk,))

        # ---- beat 3: the lowest point --------------------------------------
        min_dot = make_min_dot(axes)
        cap3 = make_caption("the best setting is the lowest point", color=GREEN_A)
        self.play(FadeTransform(cap2, cap3), FadeIn(min_dot, scale=3), run_time=1.2)
        self.play(Flash(min_dot, color=GREEN_A, flash_radius=0.35), run_time=0.8)
        self.wait(0.7)
        lint(self, "s1 beat3: min", ignore=(xk,))

        # ---- beat 4: fog + the naive attempt -------------------------------
        cap4 = make_caption("but every point costs one real measurement")
        fog = make_fog()
        self.play(FadeTransform(cap3, cap4),
                  FadeIn(fog, shift=RIGHT * 1.0, lag_ratio=0.06),
                  curve.animate.set_stroke(opacity=0.15),
                  bars.animate.set_opacity(0.0),
                  min_dot.animate.set_opacity(0.5),
                  run_time=2.2)
        self.remove(bars)

        n_tr = ValueTracker(0.0)
        counter = make_ticker("measurements", n_tr)
        samples = VGroup(*[
            Dot(axes.c2p(x, f(x)), radius=0.05, color=BLUE_A)
            for x in np.linspace(0.4, 4.0, 12)])
        samples.set_z_index(2)
        self.add(counter)
        self.play(LaggedStart(*[FadeIn(d, scale=2) for d in samples], lag_ratio=0.55),
                  n_tr.animate.set_value(12), run_time=2.6, rate_func=linear)
        cap5 = make_caption("you will never see the whole landscape")
        self.play(FadeTransform(cap4, cap5), run_time=0.8)
        self.wait(0.8)

        footer = make_footer("standing at one spot — what CAN you know?")
        self.play(Write(footer), run_time=1.1)
        self.wait(1.2)
        lint(self, "s1 beat4: fog + samples", ignore=(xk, n_tr))


# =================================================================== SCENE 2
class TheTiltUnderfoot(Scene):
    """Link 3: one spot tells you one thing — the tilt."""

    X0 = 1.6

    def construct(self):
        axes = make_axes()
        labels = make_labels(axes)
        curve = make_curve(axes, opacity=0.15)
        fog = make_fog()
        min_dot = make_min_dot(axes, opacity=0.5)
        title = make_title("One spot tells you: the tilt")

        # returning context enters quickly, together
        self.play(FadeIn(VGroup(axes, labels, curve, min_dot), run_time=0.7),
                  FadeIn(fog, run_time=0.7), Write(title, run_time=0.9))

        # ---- beat 1: the walker drops in ------------------------------------
        x0 = self.X0
        walker = make_walker(axes.c2p(x0, f(x0)))
        tri, conn = attach_knob_shadow(axes, walker)
        cap = make_caption("in the fog, you know only the ground underfoot")
        self.play(FadeIn(walker, shift=DOWN * 0.9), Write(cap), run_time=1.2)
        self.play(FadeIn(tri), Create(conn), run_time=0.6)
        self.wait(0.5)
        lint(self, "s2 beat1: walker")

        # ---- beat 2: headlamp — the only visible ground ---------------------
        patch = axes.plot(f, x_range=[x0 - 0.45, x0 + 0.45, 0.02],
                          color=BLUE_A, stroke_width=4)
        patch.set_z_index(2)
        glow = Ellipse(width=2.0, height=1.5).set_fill(YELLOW, 0.10).set_stroke(width=0)
        glow.move_to(walker.get_center()).set_z_index(1.6)
        self.play(FadeIn(glow), Create(patch), run_time=1.1)
        self.wait(0.5)
        lint(self, "s2 beat2: headlamp")

        # ---- beat 3: the felt tilt -> downhill arrow (the grammar) ----------
        tick = make_tick(axes, x0)
        cap2 = make_caption("the tilt: which way is down — and how steep",
                            color=FEEL_COLOR)
        self.play(GrowFromCenter(tick), FadeTransform(cap, cap2), run_time=1.3)
        self.wait(0.6)
        arrow = make_feel_arrow(axes, x0)
        self.play(ReplacementTransform(tick, arrow), run_time=1.0)
        self.play(Indicate(arrow, color=YELLOW, scale_factor=1.15), run_time=0.9)
        self.wait(0.5)

        footer = make_footer("so step downhill — but how big a step?")
        self.play(Write(footer), run_time=1.1)
        self.wait(1.3)
        lint(self, "s2 beat3: tilt arrow")


# =================================================================== SCENE 3
class HowBigAStep(Scene):
    """Links 4-5: same-size steps bounce; tilt-sized steps settle."""

    def construct(self):
        axes = make_axes()
        labels = make_labels(axes)
        curve = make_curve(axes, opacity=0.15)
        fog = make_fog()
        min_dot = make_min_dot(axes, opacity=0.55)
        title = make_title("How big should a step be?")

        self.play(FadeIn(VGroup(axes, labels, curve, min_dot), run_time=0.7),
                  FadeIn(fog, run_time=0.7), Write(title, run_time=0.9))

        # ---- beat 1: Rule A — same-size steps -------------------------------
        walker = make_walker(axes.c2p(FIXED[0], f(FIXED[0])))
        tri, conn = attach_knob_shadow(axes, walker)
        steps_tr = ValueTracker(0.0)
        ticker = make_ticker("steps", steps_tr)
        cap = make_caption("Rule A — every step the same size", color=RULE_A_COLOR)
        self.play(FadeIn(walker, shift=DOWN * 0.6), FadeIn(tri), Create(conn),
                  Write(cap), FadeIn(ticker), run_time=1.1)

        path_a = TracedPath(walker.get_center, stroke_color=RULE_A_COLOR, stroke_width=3)
        path_a.set_z_index(1.5)
        self.add(path_a)

        for k in range(1, 5):  # the march down: 1.0 -> 5.4
            self.play(MoveAlongPath(walker, hop_path(axes, FIXED[k - 1], FIXED[k])),
                      run_time=0.55)
            steps_tr.set_value(k)
        self.wait(0.3)
        lint(self, "s3 beat1: rule A march", ignore=(steps_tr,))

        # ---- beat 2: the bounce ---------------------------------------------
        cap2 = make_caption("it steps OVER the bottom… and bounces forever",
                            color=RULE_A_COLOR)
        self.play(MoveAlongPath(walker, hop_path(axes, FIXED[4], FIXED[5])),
                  FadeTransform(cap, cap2), run_time=0.6)
        steps_tr.set_value(5)
        self.play(Flash(min_dot, color=GREEN_A, flash_radius=0.4), run_time=0.5)
        rts = [0.5, 0.45, 0.4, 0.34, 0.3, 0.26]
        for i, k in enumerate(range(6, 12)):
            self.play(MoveAlongPath(walker, hop_path(axes, FIXED[k - 1], FIXED[k])),
                      run_time=rts[i])
            steps_tr.set_value(k)
        self.wait(0.6)
        lint(self, "s3 beat2: bounce", ignore=(steps_tr,))

        # ---- beat 3: Rule B — step as big as the slope is steep --------------
        path_a.clear_updaters()
        cap3 = make_caption("Rule B — step as big as the ground is steep",
                            color=RULE_B_COLOR)
        self.play(FadeTransform(cap2, cap3),
                  path_a.animate.set_stroke(opacity=0.30), run_time=1.0)
        self.play(walker.animate.move_to(axes.c2p(GD_LEFT[0], f(GD_LEFT[0]))),
                  run_time=0.9)
        steps_tr.set_value(0)

        path_b = TracedPath(walker.get_center, stroke_color=RULE_B_COLOR, stroke_width=4)
        path_b.set_z_index(1.6)
        self.add(path_b)

        hop_rts = [0.7, 0.6, 0.5, 0.42, 0.36, 0.3, 0.28]
        for k in range(1, 8):
            x0, x1 = GD_LEFT[k - 1], GD_LEFT[k]
            if abs(x1 - x0) > 0.25:      # feel first, while the step is visible
                arrow = make_feel_arrow(axes, x0, color=RULE_B_COLOR)
                self.play(GrowArrow(arrow), run_time=0.3)
                self.play(MoveAlongPath(walker, hop_path(axes, x0, x1)),
                          FadeOut(arrow), run_time=hop_rts[k - 1])
            else:
                self.play(MoveAlongPath(walker, hop_path(axes, x0, x1)),
                          run_time=hop_rts[k - 1])
            steps_tr.set_value(k)

        cap4 = make_caption("flatter ground → smaller steps: it settles",
                            color=RULE_B_COLOR)
        self.play(FadeTransform(cap3, cap4), run_time=0.9)
        self.play(walker.animate(rate_func=there_and_back).scale(1.25), run_time=0.8)
        self.wait(0.5)

        footer = make_footer("what decides exactly where it stops?")
        self.play(Write(footer), run_time=1.1)
        self.wait(1.3)
        lint(self, "s3 beat3: rule B settles", ignore=(steps_tr,))


# =================================================================== SCENE 4
class RepeatUntilFlat(Scene):
    """Link 6: repeat until flat — this is gradient descent."""

    def construct(self):
        axes = make_axes()
        labels = make_labels(axes)
        curve = make_curve(axes, opacity=0.15)
        fog = make_fog()
        min_dot = make_min_dot(axes, opacity=0.55)
        title = make_title("Repeat until the ground is flat")

        self.play(FadeIn(VGroup(axes, labels, curve, min_dot), run_time=0.7),
                  FadeIn(fog, run_time=0.7), Write(title, run_time=0.9))

        # ---- beat 1: the ritual, from the OTHER side -------------------------
        walker = make_walker(axes.c2p(GD_RIGHT[0], f(GD_RIGHT[0])))
        tri, conn = attach_knob_shadow(axes, walker)
        cap = make_caption("feel the tilt → step downhill → repeat")
        self.play(FadeIn(walker, shift=DOWN * 0.6), FadeIn(tri), Create(conn),
                  Write(cap), run_time=1.1)

        path = TracedPath(walker.get_center, stroke_color=RULE_B_COLOR, stroke_width=4)
        path.set_z_index(1.6)
        self.add(path)

        hop_rts = [0.6, 0.52, 0.45, 0.4, 0.34, 0.3, 0.26]
        for k in range(1, 8):
            x0, x1 = GD_RIGHT[k - 1], GD_RIGHT[k]
            if abs(x1 - x0) > 0.25:
                arrow = make_feel_arrow(axes, x0, color=FEEL_COLOR)
                self.play(GrowArrow(arrow), run_time=0.28)
                self.play(MoveAlongPath(walker, hop_path(axes, x0, x1)),
                          FadeOut(arrow), run_time=hop_rts[k - 1])
            else:
                self.play(MoveAlongPath(walker, hop_path(axes, x0, x1)),
                          run_time=hop_rts[k - 1])
        lint(self, "s4 beat1: descent")

        # ---- beat 2: flat ground stops you ----------------------------------
        flat_tick = make_tick(axes, GD_RIGHT[-1], length=1.2)
        cap2 = make_caption("flat ground: zero tilt, zero step — it stops itself",
                            color=FEEL_COLOR)
        self.play(GrowFromCenter(flat_tick), FadeTransform(cap, cap2), run_time=1.2)
        self.play(flat_tick.animate(rate_func=there_and_back).scale(1.3), run_time=0.9)
        self.wait(0.8)
        lint(self, "s4 beat2: flat stop")

        # ---- beat 3: the fog lifts -------------------------------------------
        path.clear_updaters()
        self.play(FadeOut(fog, shift=UP * 1.6, lag_ratio=0.05),
                  curve.animate.set_stroke(opacity=1.0),
                  min_dot.animate.set_opacity(1.0),
                  run_time=2.2)
        self.play(Flash(min_dot, color=GREEN_A, flash_radius=0.4), run_time=0.7)
        self.wait(0.7)
        lint(self, "s4 beat3: reveal")

        # ---- beat 4: the name lands on the finished picture -------------------
        new_title = make_title("Gradient Descent", font_size=40, color=YELLOW)
        cap3 = make_caption("the felt tilt is called the gradient", color=FEEL_COLOR)
        self.play(FadeTransform(title, new_title), FadeTransform(cap2, cap3),
                  run_time=1.4)
        self.wait(0.8)
        footer = make_footer("new position = old position − step factor × tilt")
        self.play(Write(footer), run_time=1.2)
        self.wait(0.6)
        cap4 = make_caption("this is how machines with millions of knobs learn")
        self.play(FadeTransform(cap3, cap4), run_time=1.0)
        self.wait(1.6)
        lint(self, "s4 beat4: naming")


# ============================================================= KEYFRAME SCENES
# Static final compositions of the densest beats — rendered with -s for the
# layout check before any motion exists.

class KF1(Scene):
    """Scene 1 beat 4: fog + naive samples + ticker + tension footer."""

    def construct(self):
        axes = make_axes()
        self.add(axes, make_labels(axes), make_curve(axes, 0.15), make_fog(),
                 make_min_dot(axes, 0.5), make_title("Wrongness is height"))
        samples = VGroup(*[Dot(axes.c2p(x, f(x)), radius=0.05, color=BLUE_A)
                           for x in np.linspace(0.4, 4.0, 12)])
        samples.set_z_index(2)
        tr = ValueTracker(12)
        self.add(samples, make_ticker("measurements", tr),
                 make_caption("you will never see the whole landscape"),
                 make_footer("standing at one spot — what CAN you know?"))
        lint(self, "KF1")


class KF2(Scene):
    """Scene 2 beat 3: walker + headlamp + tilt arrow."""

    def construct(self):
        axes = make_axes()
        x0 = TheTiltUnderfoot.X0
        self.add(axes, make_labels(axes), make_curve(axes, 0.15), make_fog(),
                 make_min_dot(axes, 0.5), make_title("One spot tells you: the tilt"))
        walker = make_walker(axes.c2p(x0, f(x0)))
        tri, conn = attach_knob_shadow(axes, walker)
        patch = axes.plot(f, x_range=[x0 - 0.45, x0 + 0.45, 0.02],
                          color=BLUE_A, stroke_width=4)
        patch.set_z_index(2)
        glow = Ellipse(width=2.0, height=1.5).set_fill(YELLOW, 0.10).set_stroke(width=0)
        glow.move_to(walker.get_center()).set_z_index(1.6)
        self.add(glow, patch, walker, tri, conn, make_feel_arrow(axes, x0),
                 make_caption("the tilt: which way is down — and how steep",
                              color=FEEL_COLOR),
                 make_footer("so step downhill — but how big a step?"))
        lint(self, "KF2")


class KF3(Scene):
    """Scene 3 beat 3 end: red ghost zigzag vs green settled path."""

    def construct(self):
        axes = make_axes()
        self.add(axes, make_labels(axes), make_curve(axes, 0.15), make_fog(),
                 make_min_dot(axes, 0.55), make_title("How big should a step be?"))
        self.add(ghost_path(axes, FIXED, RULE_A_COLOR, 0.30))
        gp = ghost_path(axes, GD_LEFT, RULE_B_COLOR, 1.0)
        gp.set_stroke(width=4)
        walker = make_walker(axes.c2p(GD_LEFT[-1], f(GD_LEFT[-1])))
        tri, conn = attach_knob_shadow(axes, walker)
        tr = ValueTracker(7)
        self.add(gp, walker, tri, conn, make_ticker("steps", tr),
                 make_caption("flatter ground → smaller steps: it settles",
                              color=RULE_B_COLOR),
                 make_footer("what decides exactly where it stops?"))
        lint(self, "KF3")


class KF4(Scene):
    """Scene 4 beat 4: revealed landscape + path + the name + the word-rule."""

    def construct(self):
        axes = make_axes()
        self.add(axes, make_labels(axes), make_curve(axes, 1.0),
                 make_min_dot(axes, 1.0),
                 make_title("Gradient Descent", font_size=40, color=YELLOW))
        gp = ghost_path(axes, GD_RIGHT, RULE_B_COLOR, 1.0)
        gp.set_stroke(width=4)
        walker = make_walker(axes.c2p(GD_RIGHT[-1], f(GD_RIGHT[-1])))
        tri, conn = attach_knob_shadow(axes, walker)
        self.add(gp, walker, tri, conn, make_tick(axes, GD_RIGHT[-1], length=1.2),
                 make_caption("this is how machines with millions of knobs learn"),
                 make_footer("new position = old position − step factor × tilt"))
        lint(self, "KF4")
