IMPORTANT — you have two skills for this task, to be used in strict order.

STEP 1 — the WHAT. Read /Users/albi/Projects/manim-craft/skill/professor/SKILL.md and follow it completely: read references/research.md in full, then the other references, the template, and the worked example. Produce a complete Explanation Script for the topic below, all eleven gates passing, and save it as `explanation-script.md` in your work directory.

STEP 2 — the HOW. Read /Users/albi/Projects/manim-craft/skill/manim-craft/SKILL.md and follow it completely — its references, its examples (read their keyframe images with your image tool), its scripts, and its mandatory render-and-critique loop. Shoot the Explanation Script beat by beat: the handoff table fixes the scene split, each scene's space, and the anchor visual that must persist (morph it, never rebuild it). The script's SAY lines become subcaptions.

Topic: teach **gradient descent** — what problem it solves and how it finds a minimum — for a viewer who has never seen it before.

Constraints and environment:
- Manim CE v0.20.1 is installed (the `manim` command). Python 3.13. ffmpeg and ffprobe are available.
- The LaTeX pipeline is BROKEN on this machine: `MathTex`/`Tex` fail to render. Use `Text` for all formulas and labels (unicode like ∇, ², → works fine).
- Your work directory is /Users/albi/Projects/manim-craft/experiment/results/run-03/work-a (it exists). Put all code in `gradient_descent.py` there, and `cd` there before rendering so media output stays inside it.
- 2 to 4 scenes, total runtime 30–90 seconds.
- Render every scene with `manim -ql gradient_descent.py <SceneName>` and confirm each renders without errors. Render as many times as you need.
- Do not use git. Do not install packages. Do not modify anything outside your work directory.

Deliverable in your final message:
1. The path to `explanation-script.md` and the connector read-through of its spine (the OPENING → THEREFORE/BUT chain, one line per beat).
2. For each scene — scene name, absolute path to its mp4, which beats it shoots, and a one-line description.

Aim for the highest-quality teaching animation you can produce.
