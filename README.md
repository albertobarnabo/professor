<p align="center">
  <img src="assets/professor-hero.png" alt="Professor hero image" width="280" />
</p>

# professor

**A Claude skill that designs explanations before anything gets produced.**

Most explanations fail in known, measured ways: they present only the correct idea (which produces confidence, not learning), they let the learner stay passive (near-zero retention), they open abstract (nothing to attach to), they include interesting asides (measurably worse), they overload working memory (collapse). This skill is a procedure that avoids those failures, and every rule in it traces to an experiment.

The output is an **Explanation Script**: a single causal spine of beats, each one small enough for a child to retell, with stage directions and narration. Something else produces it — an animator, a slide deck, a chalk talk, a blog post.

## The engine: BASE → VARY → NAME

Ask three questions, in order, and recurse when the answer is no:

1. **What is the basic case?** The smallest fully concrete instance where the mechanism is visible *as an event*. Not "an array of n elements" — 1,000 dictionary pages. Not "a differentiable function" — one hill you can roll a ball down.
2. **Is it clear?** Definition: a child who just watched it could *retell* what happened and why. If the base case itself contains something they couldn't narrate, that thing is a sub-concept and needs its own BASE → VARY → NAME pass earlier in the chain. **This recursion is the decomposition.**
3. **How does it generalize?** What was incidental (safe to vary) and what was essential (the invariant that IS the concept)?

Then vary exactly one thing per beat — the concept is whatever survives — and only at the end attach the name, and after the name, the symbol.

## The rules that matter most

- **One spine.** Beats connect by THEREFORE or BUT. Never "and then", "also", "by the way". If the connectors alone don't tell a causal story, you are listing, not explaining.
- **The universal floor.** Don't model the audience. Assume no topic background; assume only lived experience — holding, dropping, filling, walking, searching, comparing. (Concreteness fading works for low *and* high prior-knowledge learners, so grounding low costs experts nothing.)
- **Wrong ideas die on screen.** Stage the most persuasive misconception, let the viewer lean toward it, then let it visibly fail. A misconception mentioned is a misconception installed.
- **The struggle comes first.** The honest naive attempt runs and *costs* something before the clever idea appears. Explanation lands as relief from felt effort.
- **The viewer works.** At least twice, pose a question the viewer commits to before the resolution.
- **Symbols last.** Picture → name → symbol. A formula is a summary of a memory, never an introduction.
- **Budget of three.** At most three interacting elements per beat — that is what working memory holds.

Eleven evidence-tagged gates reject scripts that break these.

## The evidence

Every rule is sourced in [references/research.md](references/research.md), with effect sizes:

| Finding | Evidence |
|---|---|
| Cutting off-topic material is the biggest single win | Mayer's coherence principle: 23/23 experiments, median **d ≈ 0.86** |
| Concrete → abstract beats every other order, for all prior-knowledge levels | [Fyfe & McNeil, concreteness-fading review](https://link.springer.com/article/10.1007/s10648-014-9249-3) |
| Correct-only explanations produce confidence without learning; staging misconceptions ~doubles it | [Muller's PhD + JCAL 2008](https://www.veritasium.com/publications) (the design core of Veritasium) |
| Attempting before being taught beats being taught first | [Sinha & Kapur meta-analysis](https://journals.sagepub.com/doi/10.3102/00346543211019105) — 53 studies, 166 comparisons |
| Concepts are learned as invariants under controlled variation | Marton's variation theory |
| Explanations fail when the learner is passive | [Wittwer & Renkl](https://www.tandfonline.com/doi/abs/10.1080/00461520701756420) |
| ~3–4 interacting elements max; segmenting **d ≈ 0.70**, pre-training **d ≈ 0.46** | Sweller's CLT; Mayer's principles |
| Abstract thought is grounded in embodied schemas | Lakoff & Núñez; grounded cognition |

## Install

```bash
git clone <this repo> && cd professor
ln -s "$(pwd)" ~/.claude/skills/professor
```

Then:

> Read SKILL.md and produce an Explanation Script for **how hash tables achieve O(1) lookup**.

The skill is medium-independent. Hand the finished script to a person, to a slide deck, or to an animation skill such as [manim-craft](https://github.com/albertobarnabo/manim-craft) — a separate project, deliberately decoupled: either skill works without the other.

## Does it work?

Four versions of the same task (*teach gradient descent to a newcomer*) were produced by fresh agents with clean context and identical environments, differing only in which skills they followed. Three independent judges — shuffled anonymous labels, three lenses (newcomer comprehension, visual craft, explanation design) — ranked them:

| Lens | Best → worst |
|---|---|
| Newcomer comprehension | **professor v2** > professor v1 > craft-only > no skills |
| Visual & motion craft | **professor v2** > professor v1 > no skills > craft-only |
| Explanation design | **professor v2** > professor v1 > no skills > craft-only |

**The designed explanations won unanimously — including on pure visual craft.** Production polish applied to an *undesigned* explanation ranked below using no skills at all on two of three lenses: a designed world gives the visuals something coherent to be.

Full write-up with contact sheets, per-tier analysis, judge notes, metrics and caveats: [**docs/progression.md**](docs/progression.md).

<p align="center">
  <img src="docs/img/tier4-frame.png" width="72%" alt="fog lifted, eight touch points down the valley, ground felt 8 versus survey 40 checks">
</p>
<p align="center"><sub>From the winning script's third scene: "Eight touches of the earth — the survey was heading for hundreds. You found the bottom without ever seeing the valley."</sub></p>

Caveats, stated plainly: n = 1 per condition, judges were Claude agents (same model family as the work), judging was from stills rather than motion, and the conditions were produced chronologically. Converging evidence, not a controlled result.

## Repo map

```
SKILL.md               the doctrine, the method, the eleven gates
references/
  research.md          the evidence base — read once, in full
  decomposition.md     BASE→VARY→NAME, the recursion, connectors, audits
  representations.md   the universal floor + catalog of concrete pictures
templates/
  explanation-script.md   the output format
examples/
  binary-search-script.md      worked example, all gates passing
  gradient-descent-script.md   the script that won the four-way comparison
experiment/            per-arm prompts and the run artifacts behind docs/progression.md
docs/                  progression write-up + images
```

## Status

- [x] v2: rebuilt on the learning-science literature after v1 proved too thin
- [x] Two worked examples, gates checked
- [x] Four-way judged comparison — designed explanations win unanimously
- [ ] Blind human judging on an unseen topic; more reps; non-animation media (deck, prose)
