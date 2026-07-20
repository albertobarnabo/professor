# Representations — the concrete pictures ideas live in

Choosing the picture IS the pedagogical act. The same idea is obvious in one representation and opaque in another. Choose per beat (usually one representation carries the whole script, with deliberate, earned switches).

## The universal floor

Every first picture must be built from experiences every human has had — this is what replaces audience modeling (research.md §2, §11). The floor vocabulary:

| Schema | Lived experience | Carries concepts like |
|---|---|---|
| **Container** | things go in, are in, come out | sets, membership, memory, scope, state |
| **Path** | walking from here to there, steps, distance | processes, iteration, convergence, traversal |
| **Up/down + falling** | height, slopes, things roll downhill | value, optimization, energy, order |
| **More-is-bigger** | piles, stacks, levels rising | quantity, accumulation, sums, growth |
| **Force & resistance** | pushing, friction, momentum | rates, damping, learning rate, inertia |
| **Balance** | scales, seesaws, evening out | equations, equilibrium, trade-offs, invariants |
| **Near/far** | reach, neighborhoods | similarity, locality, approximation |
| **Searching & hiding** | where could it be? it must be *somewhere* | search, elimination, probability mass |
| **Before/after** | events in order, cause then effect | sequence, causality, dependency |

A first picture that needs anything *not* on this floor (matrices, functions, syntax, even "graph") is standing on a prerequisite — recurse (decomposition.md) until it stands on the floor.

## The catalog

For each: what it makes **visible**, what it **hides** (know what your picture is lying about), and **how it wants to move** — the motion that makes its mechanism legible, whoever ends up producing it.

## Landscape (values as terrain heights)

- **Fits:** optimization, energy, loss functions, potential, stability.
- **Visible:** minima/maxima as physical places; descent as rolling; local vs global as valleys.
- **Hides:** dimensions beyond 2; the fact that nobody can *see* the whole landscape (pair with fog/headlamp or the metaphor silently overpromises).
- **Wants to move:** Orbit-Reveal (3D bowl), Collapse-Dimension (bowl → contour plot), Trace-Build (descent path).

## Agent-in-a-world (a walker/searcher making decisions)

- **Fits:** iterative algorithms, greedy strategies, local information, feedback loops.
- **Visible:** locality ("it only knows what it can feel"), decisions over time, progress.
- **Hides:** global structure; worst-case behavior (an agent shows *one* run).
- **Wants to move:** Trace-Build, Ticker (steps/cost counter), Rack-Focus (dim world, light agent).

## Zone-of-possibility (a region where the answer hides, shrinking)

- **Fits:** search, elimination, invariants, uncertainty, proofs by narrowing.
- **Visible:** information = eliminated territory; speed = shrink rate per question.
- **Hides:** the cost of maintaining the zone; what happens when the answer isn't there.
- **Wants to move:** Morph-Don't-Fade (the zone is ONE object that shrinks — never re-created), Rack-Focus.

## Space-transform (space itself moves)

- **Fits:** linear algebra, complex maps, change of coordinates, symmetries.
- **Visible:** a function's character everywhere at once; invariants (what doesn't move).
- **Hides:** individual elements; algorithmic/step-by-step views.
- **Wants to move:** Grid-Warp (this is its native pair), Establish-Push-In on a region that behaves interestingly.

## Machine / pipeline (boxes with inputs and outputs)

- **Fits:** functions, composition, layers, encapsulation, interfaces.
- **Visible:** what goes in/out; composition as plumbing; abstraction boundaries.
- **Hides:** internal mechanism (that's the point — open the box only when the chain demands it).
- **Wants to move:** Establish-Push-In (zoom into one box), Morph-Don't-Fade (box internals revealed in place).

## Flow & accumulation (stuff pouring, filling, draining)

- **Fits:** sums, integrals, probability mass, throughput, conservation, water problems.
- **Visible:** totals as levels; rates as flows; conservation as "it has to go somewhere".
- **Hides:** discreteness (a flow smooths over individual events).
- **Wants to move:** Trace-Build, Ticker (running total), rain/fill effects.

## Race / side-by-side (two strategies, same input, same clock)

- **Fits:** complexity comparisons, naive vs clever, trade-offs.
- **Visible:** the gap *as it grows*; where exactly the loser loses.
- **Hides:** constant factors; different inputs favoring different strategies.
- **Wants to move:** synchronized Tickers, split layout (layout.md regions), Rack-Focus on the divergence moment.

## Population / cloud (many dots behaving)

- **Fits:** statistics, distributions, expectation, randomized algorithms, emergent behavior.
- **Visible:** typical vs outlier; spread; convergence of aggregates.
- **Hides:** individual causal stories.
- **Wants to move:** LaggedStart ensembles, Ticker on aggregate stats, Rack-Focus one dot → zoom out to the cloud.

## Choosing

1. Ask: *what does the Aha's key mechanism physically do?* Eliminate → zone. Descend → landscape. Compose → machine. Compare → race.
2. Check the **hides** row: if the chain later needs exactly what the picture hides, either switch representations at that link (explicitly, with a bridge) or pick differently now.
3. One representation should carry ≥ 70% of the chain. Tourists get lost; residents build intuition.
