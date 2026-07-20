# Gradient Descent — shot from explanation-script.md (professor skill), 3 scenes.
#
# STORYBOARD (beats from the Explanation Script; Moves named per manim-craft)
#
#   Scene 1  FogScene      "Lost in the fog"            beats 1-3
#     B1 OPENING   fog + walker + lit ground patch; the itch (predict #1)
#                  Move: establish w/ LaggedStart fog; Ticker later
#     B2 STRUGGLE  ghost surveyor probes spot after spot; check-counter grinds
#                  Move: Ticker (Text-become) + LaggedStart tick marks
#     B3 BUT       Rack-Focus onto the walker's feet; the patch is tilted;
#                  two candidate arrows; predict #2. Scene ends on the question.
#
#   Scene 2  DescentScene  "The ground says 'stop'"     beats 4-6
#     B4 BASE      downhill arrow wins; ONE step; altitude ticker drops
#     B5 REPEAT    7 more steps, stride := eta * slope, strides shrink on their
#                  own. Moves: Trace-Build (footprints), Ticker (altitude, felt)
#     B6 ARRIVAL   patch flattens, stride -> 0; FOG LIFTS: the local patch GROWS
#                  into the whole curve (Morph-Don't-Fade — the reveal extends
#                  the anchor, never rebuilds it). KILL #1: felt 8 vs survey 40.
#
#   Scene 3  StrideScene   "The walk gets its name"     beats 7-9
#     B7 KILL#2    stride dial cranked x8: honest simulated divergence — wall to
#                  wall, each landing higher, flung out over the rim. Dial back,
#                  calm rerun settles. Move: Trace-Build (red bounce path).
#     B8 NAME      one slow replay step; formula lands in the sky as a caption
#                  of the event; names: gradient / learning rate / title morphs
#                  to "Gradient Descent" (FadeTransform — Morph-Don't-Fade).
#     B9 PRIZE     only the axis labels change: knob / how-wrong. Walker pulses.
#
# SPACE: 2D side elevation, static camera.
#   3D treatment considered (Surface bowl, Orbit-Reveal, Collapse-Dimension) and
#   rejected: the script's mechanism is "tilt felt underfoot" — in 3D the tilt
#   is a 2-vector (budget of three broken at first contact); the fog/locality
#   device cannot be rendered honestly in Cairo 3D; and the professor handoff
#   table fixes 2D ("one valley in side view is where tilt-at-a-point is
#   legible; depth would decorate, not explain").
#
# LaTeX is broken on this machine -> Text + unicode everywhere (landmines §4).
#
# Render:  manim -ql gradient_descent.py FogScene DescentScene StrideScene

import math
import sys

import numpy as np
from manim import *

sys.path.insert(0, "/Users/albi/Projects/manim-craft/skill/manim-craft/scripts")
from craft import lint

# ---------------------------------------------------------------- terrain ---
X_MIN, X_MAX = -5.8, 5.8
M = 0.9            # x of the true minimum
FLOOR = -2.2       # y of the valley floor
CL, CR = 0.0958, 0.187   # gentle left wall (the walk), steep right wall (the bounce)

ETA_CALM, ETA_BOLD = 1.8, 8.0
START_X = -4.5
RIDE = 0.13        # walker center sits this far above the ground

TERRAIN_COL = LIGHT_BROWN
DIRT_COL = DARK_BROWN
WALKER_COL = YELLOW_A
PATCH_COL = YELLOW_B
SURVEY_COL = BLUE_C
TRAIL_COL = TEAL_B
BOUNCE_COL = RED_B


def f(x):
    dx = x - M
    c = CL if dx < 0 else CR
    return FLOOR + c * dx * dx


def df(x):
    dx = x - M
    c = CL if dx < 0 else CR
    return 2 * c * dx


def gd(x0, eta, n_max=20):
    xs = [x0]
    for _ in range(n_max):
        x = xs[-1] - eta * df(xs[-1])
        xs.append(x)
        if not (X_MIN <= x <= X_MAX):
            break
    return xs


CALM_XS = gd(START_X, ETA_CALM, 8)          # 8 shrinking strides, settles
BOLD_XS = gd(START_X, ETA_BOLD)             # diverges, exits over the left rim


def terrain(x0, x1, color=TERRAIN_COL, width=3.0):
    x0, x1 = max(X_MIN, x0), min(X_MAX, x1)
    xs = np.linspace(x0, x1, 72)
    vm = VMobject(stroke_color=color, stroke_width=width)
    vm.set_points_smoothly([np.array([x, f(x), 0.0]) for x in xs])
    return vm


def ground_pt(x):
    return np.array([x, f(x) + RIDE, 0.0])


def dirt_fill():
    xs = np.linspace(X_MIN, X_MAX, 90)
    pts = [np.array([x, f(x), 0.0]) for x in xs]
    pts += [np.array([X_MAX, -2.6, 0.0]), np.array([X_MIN, -2.6, 0.0])]
    poly = Polygon(*pts, stroke_width=0, fill_color=DIRT_COL, fill_opacity=0.35)
    poly.set_z_index(-2)
    return poly


# ----------------------------------------------------------------- helpers ---
def make_walker(glow=1.0):
    """Bright dot + layered warm glow = a headlamp in fog."""
    dot = Dot(radius=0.11, color=WALKER_COL, z_index=6)
    glows = VGroup(*[
        Circle(radius=r, stroke_width=0, fill_color=WALKER_COL, fill_opacity=o * glow)
        for r, o in [(0.35, 0.20), (0.62, 0.10), (0.95, 0.05)]
    ])
    glows.set_z_index(5)
    w = VGroup(glows, dot)
    w.move_to(ground_pt(START_X))
    return w


def make_patch(walker):
    """The lit arc of ground under the walker's feet — the only world he knows."""
    def build():
        wx = walker.get_center()[0]
        seg = terrain(wx - 0.85, wx + 0.85, color=PATCH_COL, width=5.0)
        seg.set_z_index(2)
        return seg
    return always_redraw(build)


def make_fog(seed=7):
    """Drifting translucent blobs. Ambient linear motion (dt updaters)."""
    rng = np.random.default_rng(seed)
    blobs = VGroup()
    for _ in range(11):
        w = rng.uniform(3.0, 6.5)
        h = rng.uniform(1.1, 2.4)
        cx = rng.uniform(-6.5, 6.5)
        cy = rng.uniform(-2.6, 3.2)
        op = rng.uniform(0.07, 0.15)
        e = Ellipse(width=w, height=h, stroke_width=0,
                    fill_color=GREY_C, fill_opacity=op)
        e.move_to([cx, cy, 0])
        e.phase = rng.uniform(0, TAU)
        e.speed = rng.uniform(0.15, 0.3)
        e.base_x = cx
        e.clock = 0.0
        def drift(m, dt):
            m.clock += dt
            m.set_x(m.base_x + 0.6 * math.sin(m.speed * m.clock + m.phase))
        e.add_updater(drift)
        e.set_z_index(3)
        blobs.add(e)
    return blobs


def make_title(s):
    return Text(s, font_size=34, weight=BOLD).to_edge(UP, buff=0.35)


def make_caption(s):
    t = Text(s, font_size=24, line_spacing=0.9, color=GREY_A)
    if t.width > 12.8:
        t.scale_to_fit_width(12.8)
    t.move_to([0, -3.05, 0])
    t.set_z_index(10)
    return t


def swap_caption(scene, old, s, say=None, rt=0.8):
    """The narration slot is ONE continuous object (Morph-Don't-Fade)."""
    new = make_caption(s)
    if say is not None:
        try:
            scene.add_subcaption(say, duration=max(2.0, rt + 1.5))
        except Exception:
            pass
    if old is None:
        scene.play(FadeIn(new, shift=UP * 0.2), run_time=rt)
    else:
        scene.play(FadeTransform(old, new), run_time=rt)
    return new


def ticker(prefix, value_fn, font_size=24, color=WHITE, anchor=LEFT):
    """Text-become ticker (DecimalNumber is LaTeX-based; landmines §4).
    anchor: which edge stays put as the digits change width."""
    t = Text(f"{prefix}{value_fn()}", font_size=font_size, color=color)
    t.set_z_index(10)
    def upd(m):
        m.become(Text(f"{prefix}{value_fn()}", font_size=font_size, color=color)
                 .move_to(m, aligned_edge=anchor).set_z_index(10))
    t.add_updater(upd)
    return t


def lint_beat(scene, label, *extra):
    """craft.lint, ignoring ValueTrackers (play() adds them to the scene and
    their 'position' is their value) and any intentional off-frame extras."""
    trackers = [m for m in scene.mobjects if isinstance(m, ValueTracker)]
    lint(scene, label, ignore=(*trackers, *extra))


def downhill_arrow(x, direction, color=GREY_B, length=0.95):
    """Arrow near the feet along the tangent; direction=+1 downhill-right.
    Lifted off the ground line so it never overlaps the lit patch."""
    g = np.array([1.0, df(x), 0.0]) * direction
    g = g / np.linalg.norm(g)
    a = ground_pt(x) + np.array([0, 0.42, 0])
    ar = Arrow(a + g * 0.45, a + g * (0.45 + length), buff=0,
               stroke_width=6, color=color, max_tip_length_to_length_ratio=0.25)
    ar.set_z_index(4)
    return ar


def hop_path(x0, x1, y_extra=0.0):
    """A leap through the air between two ground points (bold run)."""
    p0, p1 = ground_pt(x0), ground_pt(x1)
    peak_y = min(max(p0[1], p1[1]) + 0.45 + 0.16 * abs(x1 - x0) + y_extra, 2.45)
    mid = np.array([(x0 + x1) / 2, peak_y, 0.0])
    vm = VMobject()
    vm.set_points_smoothly([p0, mid, p1])
    return vm


def survey_positions():
    return np.linspace(-5.7, -2.29, 40)


# ============================================================== SCENE 1 =====
class FogScene(Scene):
    """Beats 1-3: the itch, the honest survey, the tilt underfoot."""

    def construct(self):
        title = make_title("Lost in the fog")
        title.set_z_index(10)

        fog = make_fog()
        walker = make_walker()
        patch = make_patch(walker)

        # ---- B1  OPENING ----------------------------------------------------
        self.add(fog)                      # background atmosphere only
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.8)
        self.play(FadeIn(walker, scale=1.3), Create(patch), run_time=1.2)
        cap = swap_caption(
            self, None,
            "You're on a hillside, in fog that will never lift.",
            say="You're on a hillside in fog so thick it will never lift.")
        self.wait(1.4)
        cap = swap_caption(
            self, cap,
            "Somewhere below is the valley's lowest point. All you can ever know\n"
            "is the ground under your own feet. How would you find the bottom?",
            say=("Somewhere below you is the lowest point of the valley. All you can "
                 "ever know is the ground under your own feet — how would you find "
                 "the bottom?"))
        self.play(Indicate(walker[1], scale_factor=1.6), run_time=1.0)
        self.wait(1.8)                                   # predict #1 — commit
        lint_beat(self, "S1 B1 opening", fog, *fog)

        # ---- B2  STRUGGLE: the survey ---------------------------------------
        ghost = walker[1].copy().set_opacity(0.55)
        ghost.set_z_index(4)
        probes = survey_positions()
        ticks = VGroup(*[
            Dot(ground_pt(x) - np.array([0, RIDE - 0.02, 0]), radius=0.045,
                color=SURVEY_COL, fill_opacity=0.9)
            for x in probes
        ])
        ticks.set_z_index(2)

        checked = ValueTracker(0)
        counter = ticker("checks: ", lambda: int(checked.get_value()),
                         color=SURVEY_COL, anchor=RIGHT)
        counter.to_corner(UR, buff=0.4)

        cap = swap_caption(
            self, cap,
            "The obvious plan: measure everywhere, pick the smallest.",
            say=("The obvious plan: measure the height everywhere and pick the "
                 "smallest."))
        self.play(ghost.animate.move_to(ground_pt(probes[0])), run_time=0.7)
        self.play(FadeIn(counter, shift=DOWN * 0.15), run_time=0.5)

        # ghost grinds along, mechanically (linear = conveyor feel)
        gx = ValueTracker(probes[0])
        ghost.add_updater(lambda m: m.move_to(ground_pt(gx.get_value())))
        self.play(
            gx.animate.set_value(probes[-1]),
            checked.animate.set_value(40),
            LaggedStart(*[FadeIn(t, scale=0.4) for t in ticks], lag_ratio=0.9),
            run_time=4.0, rate_func=linear,
        )
        ghost.clear_updaters()
        counter.clear_updaters()
        cap = swap_caption(
            self, cap,
            "Forty checks in — you've covered a sliver of one hillside,\n"
            "and a real landscape stretches in more directions than this one.",
            say=("Forty checks in, you've covered a sliver of one path — and a real "
                 "landscape stretches in more directions than this one."))
        self.wait(1.2)
        lint_beat(self, "S1 B2 survey", fog, *fog)

        # ---- B3  BUT: the tilt underfoot ------------------------------------
        # Rack-Focus: dim the failed survey, keep it as context (the corpse).
        svy = VGroup(ghost, ticks, counter)
        self.play(svy.animate.set_opacity(0.22), run_time=0.9)
        arrow_up = downhill_arrow(START_X, -1)     # uphill candidate
        arrow_dn = downhill_arrow(START_X, +1)     # downhill candidate
        cap = swap_caption(
            self, cap,
            "But the fog can't hide one thing: the ground you're standing on\n"
            "is tilted. Which way should you step?",
            say=("But you're ignoring the one thing the fog can't hide: the ground "
                 "you're standing on is tilted. Which way should you step?"))
        self.play(
            Indicate(patch, scale_factor=1.12, color=YELLOW),
            run_time=1.2,
        )
        self.play(GrowArrow(arrow_up), GrowArrow(arrow_dn), run_time=0.9)
        self.wait(2.0)                                   # predict #2 — commit
        lint_beat(self, "S1 B3 tilt", fog, *fog, svy)
        self.wait(0.4)


# ============================================================== SCENE 2 =====
class DescentScene(Scene):
    """Beats 4-6: one step, the shrinking strides, arrival and the fog lift."""

    def construct(self):
        title = make_title("The ground says “stop”")
        title.set_z_index(10)

        # --- re-establish scene 1's final state (anchor continuity) ----------
        fog = make_fog()                               # same seed, same fog
        walker = make_walker()
        patch = make_patch(walker)
        probes = survey_positions()
        ticks = VGroup(*[
            Dot(ground_pt(x) - np.array([0, RIDE - 0.02, 0]), radius=0.045,
                color=SURVEY_COL, fill_opacity=0.9)
            for x in probes
        ]).set_opacity(0.22)
        ticks.set_z_index(2)
        survey_note = Text("checks: 40", font_size=24, color=SURVEY_COL)
        survey_note.to_corner(UR, buff=0.4).set_opacity(0.22).set_z_index(10)
        arrow_up = downhill_arrow(START_X, -1)
        arrow_dn = downhill_arrow(START_X, +1)
        self.add(fog, ticks, survey_note, walker, patch, arrow_up, arrow_dn, title)

        # ---- B4  BASE: one step downhill ------------------------------------
        cap = swap_caption(
            self, None,
            "Toward the low side.",
            say="Step toward the low side.")
        self.play(
            arrow_dn.animate.set_color(YELLOW),
            FadeOut(arrow_up, shift=UP * 0.3),
            run_time=0.8,
        )
        self.play(Flash(arrow_dn.get_end(), color=YELLOW, flash_radius=0.5),
                  run_time=0.6)

        altitude = ticker(
            "height: ",
            lambda: f"{walker.get_center()[1] - RIDE - FLOOR:.2f}",
            color=WALKER_COL)
        altitude.to_corner(UL, buff=0.4)
        self.play(FadeIn(altitude, shift=DOWN * 0.15), run_time=0.5)

        footprints = VGroup()
        felt = ValueTracker(0)
        felt_counter = ticker("ground felt: ", lambda: int(felt.get_value()),
                              color=PATCH_COL)
        felt_counter.next_to(altitude, DOWN, buff=0.2, aligned_edge=LEFT)

        def step_anim(i, rt, extra=()):
            """One honest GD step: slide along the ground, leave a footprint."""
            x0, x1 = CALM_XS[i], CALM_XS[i + 1]
            path = terrain(min(x0, x1), max(x0, x1)).shift(UP * RIDE)
            if x1 < x0:
                path.reverse_points()
            fp = Dot(ground_pt(x0) - np.array([0, RIDE - 0.03, 0]),
                     radius=0.05, color=TRAIL_COL, fill_opacity=0.95)
            fp.set_z_index(3)
            footprints.add(fp)
            self.play(
                MoveAlongPath(walker, path),
                FadeIn(fp, scale=0.4),
                felt.animate.set_value(i + 1),
                *extra,
                run_time=rt, rate_func=rush_into,
            )

        step_anim(0, 1.1, extra=(FadeOut(arrow_dn),))
        cap = swap_caption(
            self, cap,
            "That's it — you're lower, and you never needed to see anything.",
            say="That's it — you're lower than you were, and you never needed to "
                "see anything.")
        self.wait(1.0)
        lint_beat(self, "S2 B4 first step", fog, *fog)

        # ---- B5  REPEAT: steepness sets the stride --------------------------
        cap = swap_caption(
            self, cap,
            "Repeat — and let the steepness set your stride. Steep ground: the\n"
            "bottom is far, stride boldly. Gentle ground: it may be near, tread soft.",
            say=("Now repeat — and let the steepness set your stride. Steep ground "
                 "means the bottom is far, so move boldly; gentle ground means it "
                 "may be near, so tread carefully."))
        self.play(FadeIn(felt_counter, shift=DOWN * 0.15), run_time=0.5)
        for i in range(1, 4):
            step_anim(i, 0.75 - 0.08 * i)
            self.wait(0.12)
        cap = swap_caption(
            self, cap,
            "Watch the strides shrink on their own.",
            say="Watch the steps shrink by themselves.", rt=0.6)
        for i in range(4, 8):
            step_anim(i, 0.5)
            self.wait(0.1)
        self.wait(0.6)
        lint_beat(self, "S2 B5 strides shrink", fog, *fog)

        # ---- B6  ARRIVAL: flat means done; the fog lifts ---------------------
        cap = swap_caption(
            self, cap,
            "At the bottom the ground is flat — zero tilt, zero stride.\n"
            "Nobody told you to stop. The ground did.",
            say=("At the bottom, the ground is flat — zero tilt, zero stride. "
                 "Nobody told you to stop; the ground did."))
        self.play(Indicate(patch, scale_factor=1.1, color=YELLOW), run_time=1.2)
        self.wait(1.2)

        # The reveal: the KNOWN patch grows into the WHOLE curve (one object
        # of knowledge extending — Morph-Don't-Fade), the fog dissolves.
        wx = walker.get_center()[0]
        reveal_r = ValueTracker(0.85)
        full_curve = always_redraw(lambda: terrain(
            wx - reveal_r.get_value(), wx + reveal_r.get_value()))
        full_curve.set_z_index(1)
        self.add(full_curve)
        dirt = dirt_fill().set_opacity(0)
        self.add(dirt)
        altitude.clear_updaters()
        self.play(
            reveal_r.animate.set_value(13.0),
            *[b.animate.set_opacity(0) for b in fog],
            run_time=2.6,
        )
        full_curve.clear_updaters()
        self.play(dirt.animate.set_fill(opacity=0.35),
                  FadeOut(ticks), run_time=0.9)
        felt_counter.clear_updaters()
        survey_vs = Text("(the survey: 40 checks — one sliver)",
                         font_size=22, color=SURVEY_COL)
        survey_vs.set_opacity(0.6).set_z_index(10)
        survey_vs.next_to(felt_counter, DOWN, buff=0.18, aligned_edge=LEFT)
        cap = swap_caption(
            self, cap,
            "Eight touches of the earth — the survey was heading for hundreds.\n"
            "You found the bottom without ever seeing the valley.",
            say=("Eight touches of the earth. The survey was heading for hundreds, "
                 "and you never saw the valley at all."))
        self.play(
            Circumscribe(felt_counter, color=PATCH_COL, buff=0.12),
            FadeIn(survey_vs, shift=DOWN * 0.15),
            FadeOut(survey_note),
            run_time=1.4,
        )
        self.wait(2.0)
        lint_beat(self, "S2 B6 reveal", fog, *fog)


# ============================================================== SCENE 3 =====
class StrideScene(Scene):
    """Beats 7-9: the too-bold stride dies, the walk gets its name, the prize."""

    def construct(self):
        title = make_title("Bolder strides, faster?")
        title.set_z_index(10)

        # --- re-establish scene 2's final state (anchor continuity) ----------
        curve = terrain(X_MIN, X_MAX).set_z_index(1)
        dirt = dirt_fill()
        walker = make_walker(glow=0.55)          # headlamp dimmer: no more fog
        walker.move_to(ground_pt(CALM_XS[-1]))
        patch = make_patch(walker)
        footprints = VGroup(*[
            Dot(ground_pt(x) - np.array([0, RIDE - 0.03, 0]), radius=0.05,
                color=TRAIL_COL, fill_opacity=0.95)
            for x in CALM_XS[:-1]
        ])
        footprints.set_z_index(3)
        self.add(dirt, curve, footprints, walker, patch, title)

        # ---- B7  KILL #2: crank the stride dial ------------------------------
        dial_track = Line([-6.3, 3.1, 0], [-4.5, 3.1, 0],
                          stroke_width=4, color=GREY_C).set_z_index(10)
        dial_marker = Dot(radius=0.09, color=PATCH_COL).set_z_index(11)
        eta_to_t = lambda eta: (eta - 1.0) / 9.0
        dial_marker.move_to(dial_track.point_from_proportion(eta_to_t(ETA_CALM)))
        dial_value = Text("×1.8", font_size=24, color=PATCH_COL)
        dial_value.next_to(dial_track, RIGHT, buff=0.25).set_z_index(10)
        dial_name = Text("stride dial", font_size=22, color=GREY_B)
        dial_name.next_to(dial_track, DOWN, buff=0.15).set_z_index(10)
        dial = VGroup(dial_track, dial_marker, dial_value, dial_name)

        cap = swap_caption(
            self, None,
            "If steepness sets the stride, wouldn't a bigger multiplier be faster?",
            say=("If steps scaled to steepness work, wouldn't a bigger multiplier "
                 "be faster?"))
        self.play(FadeIn(dial, shift=DOWN * 0.2), run_time=0.8)

        # walker returns to the start (one variation: ONLY the dial changes)
        back = hop_path(CALM_XS[-1], START_X, y_extra=0.4)
        self.play(MoveAlongPath(walker, back),
                  footprints.animate.set_opacity(0.3),
                  run_time=1.1, rate_func=smooth)

        new_val = Text("×8.0", font_size=24, color=BOUNCE_COL)
        new_val.move_to(dial_value, aligned_edge=LEFT).set_z_index(10)
        self.play(
            dial_marker.animate
                .move_to(dial_track.point_from_proportion(eta_to_t(ETA_BOLD)))
                .set_color(BOUNCE_COL),
            FadeTransform(dial_value, new_val),
            run_time=1.0,
        )
        dial_value = new_val
        self.play(Circumscribe(VGroup(dial_track, dial_value),
                               color=BOUNCE_COL, buff=0.15), run_time=0.8)
        self.wait(1.4)                                   # predict #3 — commit

        # honest divergence: simulated with eta=8, every hop is real dynamics
        bounce_trace = TracedPath(walker[1].get_center,
                                  stroke_color=BOUNCE_COL, stroke_width=3.5)
        bounce_trace.set_z_index(2)
        self.add(bounce_trace)
        cap = swap_caption(
            self, cap,
            "Past the bottom, onto the steeper far wall — each bounce bigger,\n"
            "each landing higher…",
            say=("Crank it up — and watch: overshoot the bottom, land on steeper "
                 "ground, bounce back harder…"), rt=0.6)
        run_times = [1.1, 0.9, 0.65, 0.6, 0.55, 0.5, 0.5]
        for i, rt in enumerate(run_times):
            self.play(MoveAlongPath(walker, hop_path(BOLD_XS[i], BOLD_XS[i + 1])),
                      run_time=rt, rate_func=rush_into)
        # final hop: flung clean out of the valley, over the left rim
        p_exit = VMobject()
        p_exit.set_points_smoothly([ground_pt(BOLD_XS[7]),
                                    np.array([-1.0, 2.2, 0.0]),
                                    np.array([-7.6, 4.3, 0.0])])
        cap = swap_caption(self, cap, "…and out of the valley.",
                           say="…and he climbs right out of the valley.", rt=0.5)
        # the lit patch is "the ground under HIS feet" — no walker, no patch
        # (and off the curve's domain the always_redraw would extrapolate)
        self.play(MoveAlongPath(walker, p_exit), FadeOut(patch), run_time=0.8,
                  rate_func=rush_into)
        bounce_trace.clear_updaters()
        self.remove(walker)              # already off-frame — nothing pops
        self.wait(0.8)
        lint_beat(self, "S3 B7 divergence", bounce_trace)
        # (bounce_trace intentionally runs off-frame: the escape IS the point)

        # dial back down; the calm walk wins
        calm_val = Text("×1.8", font_size=24, color=PATCH_COL)
        calm_val.move_to(dial_value, aligned_edge=LEFT).set_z_index(10)
        self.play(
            dial_marker.animate
                .move_to(dial_track.point_from_proportion(eta_to_t(ETA_CALM)))
                .set_color(PATCH_COL),
            FadeTransform(dial_value, calm_val),
            bounce_trace.animate.set_stroke(opacity=0.18),
            run_time=1.0,
        )
        dial_value = calm_val
        walker.move_to(np.array([START_X, 3.4, 0.0]))
        patch.update(0)                  # rebuild at the landing x before FadeIn
        self.play(FadeIn(walker), walker.animate.move_to(ground_pt(START_X)),
                  FadeIn(patch),
                  run_time=0.7, rate_func=rush_into)
        cap = swap_caption(
            self, cap,
            "Boldness has a speed limit. Dial it back —\n"
            "and the walk settles at the true bottom.",
            say=("Boldness has a speed limit. Dial it back down, and the walk "
                 "settles calmly at the true bottom."))
        for i in range(8):
            x0, x1 = CALM_XS[i], CALM_XS[i + 1]
            path = terrain(min(x0, x1), max(x0, x1)).shift(UP * RIDE)
            if x1 < x0:
                path.reverse_points()
            self.play(MoveAlongPath(walker, path),
                      run_time=max(0.3, 0.5 - 0.03 * i), rate_func=rush_into)
        self.play(footprints.animate.set_opacity(0.95), run_time=0.5)
        self.wait(1.0)
        lint_beat(self, "S3 B7 calm rerun", bounce_trace)

        # ---- B8  NAME: the recipe was already yours ---------------------------
        new_title = make_title("Gradient Descent").set_z_index(10)
        cap = swap_caption(
            self, cap,
            "You already know the whole recipe:",
            say="You already know the whole recipe.")
        # the failed bold run has served its purpose — clear the sky for the
        # formula (its corpse was context for B7 only)
        self.play(FadeTransform(title, new_title),
                  FadeOut(bounce_trace), run_time=1.0)
        title = new_title

        # one slow replay step, instrumented: tilt wedge + stride arrow
        gx0, gx1 = CALM_XS[1], CALM_XS[2]
        ghost = Dot(radius=0.11, color=WALKER_COL, fill_opacity=0.9)
        ghost.set_z_index(6).move_to(ground_pt(gx0))
        tangent = np.array([1.0, df(gx0), 0.0])
        tangent = tangent / np.linalg.norm(tangent)
        wedge = Line(ground_pt(gx0) - tangent * 0.7, ground_pt(gx0) + tangent * 0.7,
                     stroke_width=5, color=TEAL_B).set_z_index(4)
        wedge_lab = Text("tilt", font_size=22, color=TEAL_B)
        wedge_lab.next_to(wedge.get_start(), DL, buff=0.12).set_z_index(10)
        stride_y = f(gx0) + 0.85
        stride_arrow = Arrow([gx0, stride_y, 0], [gx1, stride_y, 0], buff=0,
                             stroke_width=5, color=PATCH_COL,
                             max_tip_length_to_length_ratio=0.18).set_z_index(4)
        stride_lab = Text("stride", font_size=22, color=PATCH_COL)
        stride_lab.next_to(stride_arrow, UP, buff=0.12).set_z_index(10)

        self.play(FadeIn(ghost, scale=1.4), Create(wedge),
                  FadeIn(wedge_lab), run_time=0.9)
        replay = terrain(gx0, gx1).shift(UP * RIDE)
        self.play(MoveAlongPath(ghost, replay), GrowArrow(stride_arrow),
                  FadeIn(stride_lab), run_time=1.6, rate_func=smooth)

        formula = Text("new spot  =  old spot  −  stride × tilt",
                       font_size=30, color=WHITE).set_z_index(10)
        formula.move_to([0.8, 1.75, 0])
        name1 = Text("the tilt is the gradient", font_size=24,
                     color=TEAL_B).set_z_index(10)
        name2 = Text("the stride dial is the learning rate", font_size=24,
                     color=PATCH_COL).set_z_index(10)
        name1.next_to(formula, DOWN, buff=0.3)
        name2.next_to(name1, DOWN, buff=0.22)
        self.play(Write(formula), run_time=1.8)
        self.wait(0.8)
        cap = swap_caption(
            self, cap,
            "The tilt is the gradient. The stride dial is the learning rate.\n"
            "And the walk is gradient descent.",
            say=("The tilt's proper name is the gradient. The stride dial is the "
                 "learning rate. And this walk is gradient descent."))
        self.play(FadeIn(name1, shift=DOWN * 0.15), run_time=0.7)
        self.play(FadeIn(name2, shift=DOWN * 0.15), run_time=0.7)
        self.wait(1.4)
        self.play(FadeOut(ghost), FadeOut(wedge), FadeOut(wedge_lab),
                  FadeOut(stride_arrow), FadeOut(stride_lab), run_time=0.7)
        lint_beat(self, "S3 B8 name", bounce_trace)

        # ---- B9  PRIZE: the valley was never dirt ----------------------------
        axis_h = Arrow([-5.5, -2.62, 0], [5.5, -2.62, 0], buff=0,
                       stroke_width=3, color=GREY_B,
                       max_tip_length_to_length_ratio=0.02).set_z_index(4)
        axis_h_lab = Text("a knob you can turn", font_size=24, color=GREY_A)
        axis_h_lab.move_to([4.35, -2.32, 0]).set_z_index(10)
        axis_v = Arrow([-6.15, -2.62, 0], [-6.15, 2.3, 0], buff=0,
                       stroke_width=3, color=GREY_B,
                       max_tip_length_to_length_ratio=0.04).set_z_index(4)
        axis_v_lab = Text("how wrong the guess is", font_size=24, color=GREY_A)
        # sits beside the axis tip, clear of the stride-dial block above it
        axis_v_lab.move_to([-4.35, 2.3, 0]).set_z_index(10)

        cap = swap_caption(
            self, cap,
            "Nothing here cared that the valley was dirt. Make the ground a knob,\n"
            "make the height how wrong a machine's guess is — same walk.",
            say=("Nothing in the recipe cared that the valley was dirt. Make the "
                 "ground a knob inside a machine, and the height how wrong its "
                 "guesses are — and the same walk turns the knob until the "
                 "wrongness bottoms out."))
        self.play(GrowArrow(axis_h), Write(axis_h_lab), run_time=1.4)
        self.play(GrowArrow(axis_v), Write(axis_v_lab), run_time=1.4)
        self.wait(1.2)
        cap = swap_caption(
            self, cap,
            "Every time a machine learns, this walker is inside it:\n"
            "feel the tilt, step downhill, stop when it's flat.",
            say=("Every time a machine learns, this walker is inside it: feel the "
                 "tilt, step downhill, stop when it's flat."))
        self.play(Indicate(walker[1], scale_factor=1.7, color=WALKER_COL),
                  run_time=1.2)
        self.wait(2.2)
        lint_beat(self, "S3 B9 prize", bounce_trace)
