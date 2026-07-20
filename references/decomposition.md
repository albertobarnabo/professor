# Decomposition — the BASE → VARY → NAME engine

How to split something hard until every piece — and every joint between pieces — could be narrated by a child.

## The three questions

For the concept you must explain, ask in order:

1. **What is the basic case?** The smallest fully concrete instance where the mechanism is visible *as an event*. Not "an array of n elements" — 1,000 dictionary pages. Not "a differentiable function" — one hill you can roll a ball down. Real numbers. Real objects. Something happens.
2. **Is it clear?** Definition of clear: a child who just watched it could narrate what happened and why, in their own words. Not "would they follow it" — *could they retell it*.
3. **How does it generalize?** What was incidental about the base case (safe to vary) and what was essential (the invariant that IS the concept)?

## The recursion

If question 2 fails — the base case itself contains something a child couldn't narrate — that something is a **sub-concept**, and it needs its own BASE → VARY → NAME pass *earlier in the chain*.

> Explaining gradient descent? Base case: a ball on one hill rolls to the bottom. Clear? Only if "downhill at a point" is clear. Is *that* clear? For one hill, yes — a child has stood on a slope. So no recursion needed.
> Explaining backpropagation? Base case needs "gradient". Gradient's base case needs "slope at a point". Recurse twice; the chain walks back up: slope → gradient → backprop.

Decomposition is exactly this recursion. The finished script is a walk through the tree of base cases along one spine — deepest prerequisite first, each NAME becoming vocabulary the next level may use. This is also the only "audience adaptation" this skill does: the recursion bottoms out at lived experience (the universal floor), not at an assumed curriculum.

## The joints: THEREFORE and BUT

The user of your script — the viewer — remembers the *connections*, not the beats (causal chains are memory-privileged; research.md §10). So connections are designed objects, chosen from a closed set:

| Connector | Meaning | Use when |
|---|---|---|
| **THEREFORE** | consequence | the previous beat's event *forces* this beat's question or step |
| **BUT** | complication | the previous beat's success hits a wall, or a persuasive idea fails |
| **SO THE QUESTION IS** | tension handoff | the previous beat opened a gap the next beat will fill |

Banned: *and then, also, next, another thing, by the way, interestingly*. Each of those is a spine break: it means you are listing, not explaining.

**The joint test:** each connection must itself pass the child test. "THEREFORE we look at the middle page" passes only if the previous beat makes middle-checking feel *inevitable* to a child. If you need a paragraph to justify a joint, a beat is missing.

## The variation sequence

From variation theory (research.md §5): a concept is learned as the invariant under variation, and the order matters.

1. **BASE** — one concrete case, mechanism visible. *(fixed case, aspect present)*
2. **CONTRAST** — same case, critical aspect removed or negated: the mechanism visibly fails or vanishes. This is where the viewer discerns what the aspect *does*. *(fixed case, aspect varies)* — the naive attempt and the misconception refutation usually live here.
3. **GENERALIZE** — new case (bigger, different surface, extreme), same mechanism: the viewer sees it wasn't a trick of the example. *(case varies, aspect fixed)*
4. **NAME** — the invariant, now visible across variations, receives its name; then its symbol, as a caption on a picture that already exists.

**One-variation rule:** each beat varies exactly one thing. A beat that changes the case AND the aspect teaches nothing — the viewer cannot tell which change caused what.

**Extreme cases are cheap contrast.** Crank one parameter to its limit (step size enormous; array size one million; probability zero). The mechanism's role becomes self-evident at the extremes.

## The pre-training move

When a mechanism genuinely needs four or more interacting parts (budget of three, research.md §7): spend one beat that *only introduces the players* — names and positions, no mechanism. Then run the mechanism beat with all parts already familiar. Evidence: pre-training principle, d≈0.46. Signature: "Three things on stage: the ball, the slope, the step size. Watch the step size."

## The audits

Run as scripts, not vibes:

- **Connector read-through.** Delete beat bodies; read `OPENING → BUT → THEREFORE → …` with beat names. A stranger should reconstruct the argument.
- **Retell audit.** For each beat, write the one sentence a child would say after watching it. Can't write it → beat too big or too abstract.
- **Variation audit.** Label every beat BASE / CONTRAST / GENERALIZE / NAME / STRUGGLE / KILL. Unlabelable beats are off-spine — cut. Two labels on one beat — split.
- **Count audit.** Per beat, list the on-stage elements whose *interaction* the viewer must track. >3 → pre-train or split.
- **Symbol audit.** Scan SAY and STAGE for notation (=, ×, ², Greek, O(·), jargon). Each must postdate its picture and its name.
