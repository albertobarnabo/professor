# Explanation Plan — Gradient Descent

## Aha
Gradient descent finds the lowest point of a landscape it can never see, by repeating one blind move — feel the tilt underfoot, step downhill, with the step sized by the steepness — until the ground goes flat and the steps shrink to nothing.

## Floor
Knows what a hill and a valley are; knows a ball rolls downhill; can read a simple curve as "height over position"; understands a knob/dial that can be turned. No calculus, no notation, no idea what "gradient", "loss", or "optimization" mean.

## Itch
A machine has one knob. Every knob position makes the machine some amount of *wrong* — too far left it's wrong one way, too far right it's wrong the other. Somewhere in between is the position where it's least wrong. There are millions of possible positions and each one costs a real measurement to test. How do you find the best position without trying them all?

## Chain

### Link 1 — Wrongness is height
- **Statement:** If we draw each knob position's wrongness as a height, all the positions together form a hilly landscape — and the best knob position is simply the lowest point.
- **Picture:** Landscape: a horizontal knob axis; above a few sample positions, "wrongness" rises as a bar/height; the heights sweep into a smooth valley-shaped curve. A marker on the curve IS the current knob setting.
- **Kills:** "Finding the best setting is a bookkeeping problem about settings." Reframed as geography: best = lowest, search = travel.
- **Opens:** Fine — then just look at the whole landscape and point at the lowest spot?

### Link 2 — The fog
- **Statement:** You can't see the landscape — every point's height costs one real measurement, and there are far too many points to measure them all.
- **Picture:** Fog rolls over the curve, hiding it. The naive attempt plays out: measure position after position, each one lighting a single dot, a measurement counter grinding upward while the valley floor stays hidden — the pain registers.
- **Kills:** "Just graph it and look." The graph is never given; each pixel of it is bought with a measurement.
- **Opens:** Standing at just one spot in the fog — what CAN you know?

### Link 3 — The tilt underfoot
- **Statement:** Standing at one spot, you can feel exactly one thing: which way the ground tilts, and how steeply.
- **Picture:** Agent-in-a-world layered on the landscape: a walker (dot) on the fogged curve; a short glowing ground-segment appears under its feet, tilted like the local slope. Everything else stays fog. (Feeling the tilt = two measurements a hair apart — cheap.)
- **Kills:** "You need the whole map before you can make a good move." One tilt is enough for one step.
- **Opens:** The tilt says which way is downhill — so step! But how big a step?

### Link 4 — Same-size steps bounce
- **Statement:** If every step is the same size, you march down fine — but at the bottom you step clean over it, then back over it, bouncing forever.
- **Picture:** Same walker, fixed-length hops downhill: good progress on the slope, then hop-over, hop-back, hop-over across the valley floor — a step counter keeps climbing while the walker gets no lower.
- **Kills:** "Any downhill rule reaches the bottom." The obvious rule (constant steps) provably never settles.
- **Opens:** Near the bottom you clearly need *small* steps — but in fog, how would you know you're near the bottom?

### Link 5 — The tilt tells you how far
- **Statement:** The tilt itself is the signal: steep ground means far from the bottom, so step big; gentle ground means close, so step small — let steepness set the step size.
- **Picture:** Contrast-pair on the same slope: at a steep spot the felt tilt-segment is sharply angled and the step-arrow is long; at a gentle spot the tilt-segment is nearly flat and the arrow is short. Steps now shrink on their own as ground flattens.
- **Kills:** "You'd need to see the bottom to know when to slow down." The one thing you can feel already encodes the distance-to-flat.
- **Opens:** Then just keep repeating it — where do you end up?

### Link 6 — Settle where it's flat
- **Statement:** Repeating feel-the-tilt, step-downhill again and again, the steps shrink to nothing exactly where the ground is flat — the bottom of the valley you're in — and this routine is called gradient descent.
- **Picture:** The full run: walker descends in ever-shrinking steps and settles; the fog lifts to reveal the whole curve and the path taken. Name lands on the finished picture: the felt tilt is the *gradient*, walking down it is *gradient descent*; the rule appears in words on the picture it summarizes: "new position = position − step factor × tilt".
- **Kills:** "You must know where the bottom is to find it." The stop condition is local too — flat ground stops you all by itself.
- **Opens:** nothing — lands the Aha.

## Payoff
Nobody ever saw the landscape. One knob-turner, feeling only the tilt under its feet and taking steps sized by that tilt, walked itself to the floor of its valley and stopped there on its own — because flat ground means zero tilt means zero step. That blind routine is gradient descent, and it is how machines with millions of knobs get tuned: not by seeing the whole map, but by feeling one slope at a time.

## Gates checklist

- [x] 5-year-old — every Statement repeatable ("draw how-wrong as how-high", "it's foggy", "feel which way it tilts", "same-size steps jump over the bottom", "steeper means step bigger", "keep going till it's flat")
- [x] One-new-thing — landscape / fog-cost / tilt / bounce / tilt-sized steps / settle+name: one each
- [x] Inevitability — each Opens is the next link's itch, read aloud and checked pairwise
- [x] Deletion — tested each: without 2, 3's "one spot" has no tension; without 4, 5's step-sizing answers an unasked question; without 5, 6's shrinking steps are unexplained
- [x] Representation-first — "gradient" and the word-rule appear only in Link 6, after five links of the picture they abbreviate; no symbols before that
- [x] Naive-first — two honest failures precede the clever ideas: measure-everywhere (Link 2) and constant steps (Link 4)
- [x] Itch coverage — see Inevitability; the opening itch (millions of positions, each costs a measurement) is opened before Link 1 answers anything

## Handoff to manim-craft

| Scene | Links | Title (= key Statement) | Space (2D/3D + why) | Representation | Suggested Moves |
|---|---|---|---|---|---|
| 1 | 1–2 | "Wrongness is height — but the landscape is in fog" | 2D — one knob = one axis; a 3D bowl adds a dimension the chain never uses | Landscape (knob axis → valley curve), then fog | Trace-Build (heights sweep into curve), Morph-Don't-Fade (bars → curve), Ticker (measurement counter), fog overlay |
| 2 | 3 | "One spot tells you one thing: the tilt underfoot" | 2D | Landscape + Agent-in-a-world (walker in fog) | Rack-Focus (dim fog world, light the walker + tilt segment), tilt segment as the only bright object |
| 3 | 4–5 | "Same-size steps bounce; tilt-sized steps settle" | 2D | Landscape + Agent, Contrast-Pair (naive vs clever stepping) | Trace-Build (hop paths), Ticker (step counter grinding during the bounce), Rack-Focus on the valley floor at the overshoot moment |
| 4 | 6 | "Repeat until flat — this is gradient descent" | 2D | Landscape + Agent; fog lifts for the reveal | Trace-Build (full descent path, shrinking steps), Morph-Don't-Fade (fog lifting = one object thinning), name + word-rule land as captions on the finished picture |
