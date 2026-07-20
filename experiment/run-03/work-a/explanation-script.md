# Explanation Script — Gradient Descent

## Prize
To find the lowest point of a landscape you can never see, the tilt under your feet is enough — its direction tells you where to step, its steepness tells you how far, and its flatness tells you when you've arrived; that repeated feel-and-step is gradient descent, and it is how machines turn "how wrong am I?" into learning.

## Base case
One walker on one foggy hillside (a single smooth valley). The ground under his feet tilts down to the left; he steps left; he is now lower. Child test: "He couldn't see anything, but the ground sloped down that way, so he stepped that way, and he ended up lower." Passes — "downhill at a point" is lived experience (everyone has stood on a slope), so no recursion is needed. The fog is load-bearing: it makes the landscape picture honest about locality (you only ever know the ground underfoot).

## Misconception inventory
1. **"To find the lowest point, you have to see (or check) the whole landscape."** Persuasive because with eyes, that is exactly how everyone finds the low spot of a valley — you look. Staged in BEAT 2 as the honest survey attempt (its counter grinds while coverage crawls); dies in BEAT 6 when the walker settles at the bottom and the fog lifts: he found it in eight touches of the ground, having never seen the curve at all.
2. **"Bigger steps get you to the bottom faster."** Persuasive because on a real hike, bolder strides do cover ground faster. Dies in BEAT 7: the multiplier is cranked up, and the walker overshoots the bottom, lands on the steeper far wall, takes an even bigger step back, and bounces *up and out* of the valley — visibly worse than walking.

## Variation plan
B1 OPENING(itch) · B2 STRUGGLE(survey costs) · B3 BUT(the unused fact underfoot) · B4 BASE(one step) · B5 THEREFORE-repeat(steepness sets stride) · B6 CONTRAST/KILL-1(arrival: flat = done; fog lifts) · B7 CONTRAST/KILL-2(step multiplier cranked — one aspect varies) · B8 NAME(gradient, learning rate, update rule as caption) · B9 GENERALIZE/PRIZE(same curve, axes relabeled: knob vs wrongness). One variation per beat: B7 varies only the multiplier; B9 varies only the meaning of the axes; nothing else moves.

---

## Beats

### BEAT 1 — Lost in the fog   [OPENING]
- **STAGE:** A fog-covered terrain in side view (Landscape representation); a walker standing on it at one spot; only a small circle of ground around his feet is visible through the fog.
- **EVENT:** The fog settles over everything except the patch underfoot. Somewhere below is the lowest point of the valley.
- **SAY:** "You're on a hillside in fog so thick it will never lift. Somewhere below you is the lowest point of the valley. All you can ever know is the ground under your own feet — how would you find the bottom?"
- **VIEWER:** predict: "how would YOU find the bottom, feeling only your feet?"

### BEAT 2 — The honest survey   [THEREFORE try the obvious: check everywhere]
- **STAGE:** The foggy terrain; a survey probe visiting spot after spot, leaving a height mark at each; a check-counter. (Three elements.)
- **EVENT:** The probe measures spot 1, 2, 3… the counter grinds to 20, 30, 40 — and the marks have barely covered a corner of the terrain.
- **SAY:** "The obvious plan: measure the height everywhere and pick the smallest. Forty checks in, you've covered a sliver of one path — and a real landscape stretches in more directions than this one."
- **VIEWER:** watch — feel the counter

### BEAT 3 — Your feet already know something   [BUT you're ignoring what's underfoot]
- **STAGE:** The walker's feet, close up, in their circle of visible ground; the patch of ground is visibly tilted.
- **EVENT:** The patch under his feet tilts — one edge low, one edge high. Nothing else changes.
- **SAY:** "But you're ignoring the one thing the fog can't hide: the ground you're standing on is *tilted*. Which way should you step?"
- **VIEWER:** predict: "which way should he step?"

### BEAT 4 — One step downhill   [THEREFORE step where the tilt points]
- **STAGE:** The walker on the foggy slope; the tilted patch underfoot; a height marker showing his altitude. (Three elements.)
- **EVENT:** He steps toward the low edge of the patch — and his altitude drops. One step, one event.
- **SAY:** "Step toward the low side. That's it — you're lower than you were, and you never needed to see anything."
- **VIEWER:** resolve

### BEAT 5 — Let the steepness set your stride   [THEREFORE repeat it]
- **STAGE:** The walker descending through fog; his trail of steps; the tilt of the patch underfoot at each stop.
- **EVENT:** Step after step. Where the ground is steep, his strides are long; as the ground flattens, his strides shrink on their own.
- **SAY:** "Now repeat — and let the steepness set your stride. Steep ground means the bottom is far, so move boldly; gentle ground means it may be near, so tread carefully. Watch the steps shrink by themselves."
- **VIEWER:** watch

### BEAT 6 — The ground says 'stop'   [THEREFORE flat means you've arrived]
- **STAGE:** The walker at the valley floor; his patch now perfectly level; then the fog lifting to reveal the whole curve and his trail. (Three elements.)
- **EVENT:** The tilt shrinks to zero, his stride shrinks to nothing, he settles. The fog lifts: the trail shows eight touches of the ground, straight down to the true bottom.
- **SAY:** "At the bottom, the ground is flat — zero tilt, zero stride. Nobody told you to stop; the ground did. Eight touches of the earth. The survey was heading for hundreds, and you never saw the valley at all."
- **VIEWER:** resolve
- **KILLS:** "you must see or check the whole landscape to find its lowest point" — the bottom is found before the fog ever lifts; eight felt spots versus a grinding survey counter, on screen.

### BEAT 7 — Bolder strides, faster bottom?   [BUT wouldn't bigger steps be faster?]
- **STAGE:** The same valley, now visible; the walker back at the start; a stride-multiplier dial. (Three elements.)
- **EVENT:** The dial is cranked up. The first giant step flies *past* the bottom onto the far wall — steeper there, so the next step back is even bigger — he bounces wall to wall, climbing higher each time, out of the valley. The dial turns back down; he walks calmly to the bottom and settles.
- **SAY:** "If steps scaled to steepness work, wouldn't a bigger multiplier be faster? Crank it up — and watch: overshoot the bottom, land on steeper ground, bounce back harder, and climb right out of the valley. Boldness has a speed limit."
- **VIEWER:** predict: "crank the stride multiplier — does he reach the bottom faster?" → resolve
- **KILLS:** "bigger steps get you there faster" — the overshoot-and-escape happens on screen, then the modest dial calmly wins.

### BEAT 8 — The recipe gets its name   [THEREFORE name what you've been doing]
- **STAGE:** The valley with the successful trail; the recipe landing as a caption beneath it, word by word, on a replay of one step.
- **EVENT:** One step replays slowly; the caption assembles under it: new spot = old spot − stride × tilt. Then the names land: the tilt is the *gradient*; the stride multiplier is the *learning rate*; walking down the tilt is *gradient descent*.
- **SAY:** "You already know the whole recipe: your new spot is your old spot, minus your stride times the tilt. The tilt's proper name is the gradient. The stride dial is the learning rate. And this walk is gradient descent."
- **VIEWER:** watch
- *(Symbols-last: the update rule is a caption on a step the viewer has already watched eight times; both names land on pictures that already exist.)*

### BEAT 9 — The valley was never dirt   [THEREFORE it works on any landscape you can feel — the prize]
- **STAGE:** The same curve and trail; the axis labels morph — the ground axis becomes "a knob you can turn", the height axis becomes "how wrong the machine's guess is". Nothing else changes.
- **EVENT:** Only the labels change; the curve, the trail, and the settled walker stay exactly where they were.
- **SAY:** "Nothing in the recipe cared that the valley was dirt. Make the ground a knob inside a machine, and the height how wrong its guesses are — and the same walk turns the knob until the wrongness bottoms out. Every time a machine learns, this walker is inside it: feel the tilt, step downhill, stop when it's flat."
- **VIEWER:** resolve

---

## Gates checklist

- [x] **Spine** — OPENING(fog itch) → THEREFORE(try surveying) → BUT(feet already know) → THEREFORE(one step down) → THEREFORE(repeat, steepness sets stride) → THEREFORE(flat = arrived; fog lifts) → BUT(bigger steps faster?) → THEREFORE(name the recipe) → THEREFORE(relabel the axes: the prize). Causal read-through holds; zero AND-THENs.
- [x] **Child** — each beat retellable ("the ground was flat so he knew he was at the bottom"; "he took giant steps and bounced out of the valley"); each joint too ("so of course he kept stepping").
- [x] **Floor** — fog, standing on a slope, stepping, stride length: lived experience only. No graphs, functions, or derivatives assumed.
- [x] **Base-case** — the single felt-tilt step (B4) precedes all repetition, naming, and generalization.
- [x] **One-variation** — B7 varies only the stride multiplier (same valley, same start); B9 varies only the axis meaning (same curve, same trail).
- [x] **Budget** — max three interacting elements per beat (B2: probe, marks, counter; B6: walker, level patch, lifting fog; B7: walker, valley, dial).
- [x] **Steelman-refute** — "bigger steps are faster" staged in its most persuasive form (steepness-scaled steps *already* worked, so more seems better) and dies by visible divergence in B7, before the recipe is fully named.
- [x] **Struggle** — B2 runs the honest survey and makes its cost felt (grinding counter, crawling coverage) before any cleverness.
- [x] **Viewer-work** — predictions at B1 (how would you find it), B3 (which way to step), B7 (faster or not?) — three commits, each with a pause before resolution.
- [x] **Purge** — no local-minima caveat (a second prize — cut), no history, no 3D surface tour, no code. Nine beats, one spine.
- [x] **Symbols-last** — the update rule and the words "gradient", "learning rate", "gradient descent" all land in B8, after eight watched steps (picture) and the plain words "tilt" and "stride" (names).

## Handoff to manim-craft

| Scene | Beats | Title (from the beat that lands the scene's idea) | Space (2D/3D + one-line justification) | Representation | Anchor visual that persists |
|---|---|---|---|---|---|
| 1 | 1–3 | "Your feet already know something" | 2D — one valley in side view is where tilt-at-a-point is legible; depth would decorate, not explain | Landscape + agent, fog for locality | The valley curve under fog + the walker dot with his visible ground-patch (one object each; morph, never rebuild) |
| 2 | 4–6 | "The ground says 'stop'" | 2D | Landscape + agent | Same valley + walker + growing step-trail; the fog is one object that lifts at the end |
| 3 | 7–9 | "The walk gets its name" | 2D | Landscape + agent (axes relabeled at the end) | Same valley, now visible, + walker + trail; the update-rule caption lands beneath and stays |
