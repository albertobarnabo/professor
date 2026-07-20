# From normal person to 3b1b — one task, four tiers

The same request — *"teach gradient descent to someone who has never seen it"* — given to the same model in four conditions, in chronological order of this project's development. Every tier is a fresh agent with clean context; the only thing that changes is which skills it follows.

| Tier | Condition | Scenes | Length | Where |
|---|---|---|---|---|
| 1 | **No skills** — what Claude does by default | 3 | 58 s | manim-craft repo, `run-01/arm-baseline/` |
| 2 | **manim-craft only** — HOW without WHAT | 3 | 64 s | manim-craft repo, `run-01/arm-skill/` |
| 3 | **professor v1 → manim-craft** — first WHAT/HOW split | 4 | 75 s | `experiment/run-02/work-a/` |
| 4 | **professor v2 → manim-craft** — research-grounded rebuild | 3 | 88 s | `experiment/run-03/work-a/` |

<p align="center">
  <img src="img/run01-baseline.png" width="49%" alt="Tier 1: flat 2D triptych comparing step sizes">
  <img src="img/run01-with-skill.png" width="49%" alt="Tier 2: 3D checkerboard loss surface with traced descent">
</p>
<p align="center">
  <img src="img/tier3-frame.png" width="49%" alt="Tier 3: Gradient Descent name landing over the fog world">
  <img src="img/tier4-frame.png" width="49%" alt="Tier 4: fog lifted, eight touch points, ground felt: 8 vs survey: 40">
</p>
<p align="center"><sub>One frame per tier, in order. Tier 4's frame is its thesis: "Eight touches of the earth — the survey was heading for hundreds."</sub></p>

## Watch them in order

The mp4s live in each tier's `media/videos/gradient_descent/480p15/` directory (render output is gitignored — re-render from each tier's `gradient_descent.py`, or watch locally):

```
tier 1  (manim-craft repo) arm-baseline:  TheProblem → TheRule → StepSize
tier 2  (manim-craft repo) arm-skill:     TheProblem → FollowTheSlope → LossLandscape
tier 3  experiment/run-02/work-a: WrongnessIsHeight → TheTiltUnderfoot → HowBigAStep → RepeatUntilFlat
tier 4  experiment/run-03/work-a: FogScene → DescentScene → StrideScene
```

## What changes at each step

### Tier 1 — the normal person

Competent and dead-on-arrival by this repo's standards: the method is *announced* ("The idea: always step downhill") rather than derived, the formula appears early, and nothing ever fails on screen except in the final step-size triptych — which is genuinely its best moment (three α values run to completion with verdicts: "too slow / converged ✓ / blew up ✗"). All fades, no morphs, no camera, one-third of the runtime is a held static frame.

### Tier 2 — better hands, same emptiness

The craft skill moved every mechanical needle (10 morphs, 5 camera operations, a 3D loss surface with an orbit and contour collapse) — and the human judge saw no real quality upgrade, which is what triggered the professor skill. The panel below was harsher: it ranked this tier **last on visual craft** — the 3D act "changes visual language entirely" mid-film, and the formula box appears before a single downhill step has been walked. Spectacle without design doesn't even win at spectacle.

### Tier 3 — the first professor

The WHAT/HOW split arrives: wrongness-as-height established first, measurements that *cost something*, a Rule A vs Rule B duel (fixed steps ring around the minimum forever; tilt-scaled steps settle), the name landing last. The panel called the duel "a textbook contrast" — and dinged the execution: garbled mid-transition captions, near-empty fog frames, dead beats. Design arrived before the craft could keep up with it.

<img src="img/tier3-sheet.png" alt="Tier 3 contact sheet">

### Tier 4 — the research-grounded professor

The v2 rebuild (evidence base: [research.md](../references/research.md)) produced [a script](../experiment/run-03/work-a/explanation-script.md) whose gates are visible in the film: an itch you can say out loud ("fog that will never lift — how would you find the bottom?"), the honest survey grinding a counter to 40 before any cleverness, the tilt underfoot as the one thing fog can't hide, strides that shrink on their own, arrival announced by the ground itself, the ×8 dial given a fair trial and flung out of the valley, and only then the names — gradient, learning rate, gradient descent — landing on pictures that already exist, before the final one-variation generalization: the axis labels become "a knob you can turn" and "how wrong the guess is" while curve, trail, and walker stay frozen.

<img src="img/tier4-sheet.png" alt="Tier 4 contact sheet">

## The judge panel

Three independent judges (fresh contexts), each shown the four films as contact sheets under shuffled anonymous labels, each judging through a different lens. They saw stills, not motion, and did not know which condition produced which film.

| Lens | Ranking (best → worst) |
|---|---|
| Newcomer comprehension | **tier 4** > tier 3 > tier 2 > tier 1 |
| Visual & motion craft | **tier 4** > tier 3 > tier 1 > tier 2 |
| Explanation design | **tier 4** > tier 3 > tier 1 > tier 2 |
| **Aggregate (rank points)** | **tier 4: 12** · tier 3: 9 · tier 1: 5 · tier 2: 4 |

Three results worth stating plainly:

1. **The pipeline tiers won unanimously**, on every lens, including pure visual craft — a designed world (fog, walker, stride dial) gives the visuals something coherent to *be*. The design is the craft.
2. **The craft-only tier came last overall** — below the no-skill baseline on two of three lenses. Mechanical polish applied to an unplanned explanation subtracted coherence instead of adding quality.
3. **The craft metrics inverted.** Tiers 3 and 4 chose justified 2D, so "camera operations" fell from 5 (tier 2) to 0 — while judged quality rose. The needles run-01 celebrated measure activity, not explanation.

| Metric | tier 1 | tier 2 | tier 3 | tier 4 |
|---|---|---|---|---|
| Morph-family / fade-family | 0 / 44 | 10 / 21 | 14 / 27 | 5 / 28 |
| Camera operations | 0 | 5 | 0 | 0 |
| Space | 2D | 3D | 2D (justified) | 2D (justified) |
| Updaters | 3 | 5 | 7 | 6 |
| Design artifact | — | — | [explanation-plan](../experiment/run-02/work-a/explanation-plan.md) (v1) | [explanation-script](../experiment/run-03/work-a/explanation-script.md) (v2) |

## What's still weak (the next round of work)

- ~~**Caption transitions garble.**~~ **Fixed (2026-07-15, render-verified):** all three naive swap patterns reproduced and shown garbled on frames; the sequential-swap rule is now manim-craft’s hard rule 10, landmines §12, with a verified `caption_slot.py` (manim-craft) helper.
- ~~**Fog readability.**~~ **Fixed (2026-07-15):** new `frame_lint.py` (manim-craft) checks *rendered* frames for sustained unreadable-dark stretches — calibrated to flag tier 4's fog opening (0–2.5 s) while passing both dark-background-but-readable ground-truth videos. Hard rule 12.
- ~~**The unused Moves.**~~ **Root cause fixed (2026-07-15):** unpinned HUD text doesn't drift during push-ins — it leaves the frame entirely, which is why agents downgraded camera moves. Render-verified `pin_to_frame.py` (manim-craft) holds HUD position and size through push-in/pan/restore; hard rule 11 now forbids downgrading a scripted close-up to opacity dimming.
- **Validity limits.** n = 1 per tier; the tiers are chronological, so later runs also benefited from a better-debugged harness; judges scored stills, not motion; and the judges are Claude agents — same model family as the work, so systematic taste bias is possible. This is a demonstration with converging evidence, not a controlled result.
