# Explanation Script — Binary Search (worked example)

A complete script, all gates passing. Study the *joints* as much as the beats: every connector is THEREFORE or BUT, every prediction is a question the viewer can say out loud, and the one symbol (log₂) arrives last, as a caption on a picture that already exists.

## Prize
Binary search is fast because every question destroys half of everything that's left — the speed lives in the shape of the questions, not in the speed of the computer.

## Base case
One concrete comparison: a 1,000-page dictionary, open at the middle page, looking for "lantern"; the middle says "mantle"; L < M, so 500 pages die at once. Child test: "they opened the middle, the word comes before it, so the whole back half can't have it." Passes — no recursion needed (alphabetical order is lived experience; the floor holds).

## Misconception inventory
1. **"To rule a page out, you have to look at it."** — persuasive because it's true of unsorted things (find your keys in a messy drawer). Dies in BEAT 5: 500 pages eliminated, 499 never seen.
2. **"Computers find things fast because they're fast."** — dies across BEATS 3 vs 7: the same computer grinding page-by-page vs asking ten half-killing questions.

## Variation plan
B1 OPENING · B2 BASE(zone) · B3 STRUGGLE · B4 SO-THE-QUESTION-IS · B5 CONTRAST/KILL (the base case above) · B6 THEREFORE-repeat · B7 GENERALIZE(n=1,000) · B8 GENERALIZE(n=1,000,000) · B9 NAME(log₂) · B10 PRIZE. One variation per beat: B5 varies *use of order* (aspect), B7–B8 vary *size* (case), nothing else moves.

---

## Beats

### BEAT 1 — One word, a thousand pages   [OPENING]
- **STAGE:** A wall of 1,000 page-spines (zone-of-possibility representation); one word floating: "lantern".
- **EVENT:** The word settles over the wall — it's hiding in there somewhere.
- **SAY:** "Somewhere in these thousand pages is the word 'lantern'. How many pages will you have to look at to find it?"
- **VIEWER:** predict: "how many looks? — commit to a number"

### BEAT 2 — Finding means shrinking   [BUT first, what does 'finding' even mean]
- **STAGE:** The wall; a glowing band covering all 1,000 pages.
- **EVENT:** The glow appears: "it could be anywhere in here." The glow IS where the word could still be.
- **SAY:** "Before we count looks, notice what finding really is: shrinking this glow until one page is left. Every look is only worth what it shrinks."
- **VIEWER:** watch

### BEAT 3 — The honest attempt   [THEREFORE try the obvious way]
- **STAGE:** The glow; a look-counter at zero. (Two elements.)
- **EVENT:** Page 1: no. Page 2: no. The glow shrinks one page per look; the counter grinds: 1, 2, 3… 40… the glow has barely moved.
- **SAY:** "Check pages one by one. Each look kills exactly one page. At this rate, 'lantern' might cost you nine hundred looks."
- **VIEWER:** watch — feel the counter

### BEAT 4 — The unused fact   [BUT we're ignoring something]
- **STAGE:** The wall; the alphabet becomes visible along the page edges — A…Z in order.
- **EVENT:** The ordering lights up. Nothing else changes.
- **SAY:** "But a dictionary isn't a messy drawer — it's in order. Could that order let one look kill more than one page?"
- **VIEWER:** predict: "how could sortedness help?"

### BEAT 5 — One look, five hundred corpses   [THEREFORE use it: the middle]
- **STAGE:** The glow; the middle page open, showing "mantle"; the word "lantern". (Three elements.)
- **EVENT:** L comes before M — and the entire back half of the glow dies at once: 500 pages, gone, *499 of them never looked at*.
- **SAY:** "Open the middle. 'Lantern' comes before 'mantle' — so it cannot be in the back half. Five hundred pages just died, and we only ever saw one."
- **VIEWER:** resolve
- **KILLS:** "you must look at a thing to rule it out" — 499 pages eliminated sight-unseen, on screen.

### BEAT 6 — Do it again   [THEREFORE repeat]
- **STAGE:** The glow, now 500 pages; the counter.
- **EVENT:** Middle of what's left → half dies: 250. Again: 125.
- **SAY:** "Nothing about that move was special to the first cut. Middle of what's left — half dies. Again."
- **VIEWER:** predict: "how many looks to get from 1,000 to one page?"

### BEAT 7 — Ten looks   [THEREFORE run it to the end]
- **STAGE:** The cascade: a column of bars 1000 → 500 → 250 → 125 → 63 → 32 → 16 → 8 → 4 → 2 → 1, one bar per look; the counter beside it.
- **EVENT:** The cascade builds; the counter stops at 10.
- **SAY:** "Ten looks. Your one-by-one counter was heading for nine hundred."
- **VIEWER:** resolve

### BEAT 8 — A thousand times bigger, ten looks more   [BUT was that luck of the size?]
- **STAGE:** The 1,000-cascade; next to it, a new wall: 1,000,000 pages.
- **EVENT:** The million-cascade builds — its column is only twice as tall. Counter: 20.
- **SAY:** "Make it a million pages — a thousand times more. The cascade only gets ten bars taller. Twenty looks."
- **VIEWER:** watch

### BEAT 9 — The name of the height   [SO THE QUESTION IS what to call that count]
- **STAGE:** The two cascades; a bracket measuring the height of each column.
- **EVENT:** The measured heights get labeled: "halvings until one — written log₂(n)". log₂(1,000) ≈ 10; log₂(1,000,000) ≈ 20.
- **SAY:** "That count — how many times you can halve n things before one remains — has a name: log base two. You just watched two of them get built."
- **VIEWER:** watch
- *(Symbols-last: log₂ lands as a caption on the cascade the viewer already watched twice.)*

### BEAT 10 — The speed was in the questions   [THEREFORE the prize]
- **STAGE:** Side by side: the grinding counter frozen near 900; the ten-bar cascade.
- **EVENT:** The question "which half?" pulses once over the cascade.
- **SAY:** "The computer never got faster. The *questions* did. 'Is this the page?' kills one page; 'which half?' kills five hundred — and only sorted things can answer it. That trade is binary search."
- **VIEWER:** resolve

---

## Gates checklist

- [x] **Spine** — OPENING → BUT(define) → THEREFORE(try) → BUT(unused fact) → THEREFORE(middle) → THEREFORE(repeat) → THEREFORE(to the end) → BUT(luck?) → SO-THE-QUESTION-IS(name) → THEREFORE(prize). Causal read-through holds; zero AND-THENs.
- [x] **Child** — each beat retellable ("they opened the middle and half the pages couldn't have it anymore"); each joint too ("so of course they did it again").
- [x] **Floor** — dictionary, alphabet, looking for a word: lived experience. No topic prerequisites.
- [x] **Base-case** — the single middle-page comparison (B5) precedes all generality.
- [x] **One-variation** — B5 varies use-of-order only; B7/B8 vary size only.
- [x] **Budget** — max three interacting elements (B5: glow, middle page, target word).
- [x] **Steelman-refute** — "must look to rule out" staged via the messy-drawer intuition, dies visibly in B5.
- [x] **Struggle** — B3 runs the honest scan and makes its cost felt before any cleverness.
- [x] **Viewer-work** — predictions at B1, B4, B6 (three commits, each with a pause).
- [x] **Purge** — no history, no code, no "fun fact". Ten beats, one spine.
- [x] **Symbols-last** — log₂ appears in B9, after its picture (B7/B8) and its plain name ("halvings until one").

## Handoff to production

| Scene | Beats | Title | Space (2D/3D + justification) | Representation | Anchor visual that persists |
|---|---|---|---|---|---|
| 1 | 1–3 | "Finding means shrinking" | 2D — a shelf of pages is inherently linear; depth would decorate, not explain | Zone-of-possibility | The glowing zone (one object, morphs only) |
| 2 | 4–6 | "One look, five hundred corpses" | 2D | Zone-of-possibility | The zone + look-counter |
| 3 | 7–10 | "Ten looks beat a thousand pages" | 2D | Cascade (second representation of the same halving — earned in B7) | The cascade column; log₂ label lands on it |
