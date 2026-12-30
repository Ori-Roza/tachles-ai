# Benchmark methodology

- **Arms:** without Tachles, previous Tachles, current Tachles. Each answer comes from a fresh `opencode run` session.
- **Quality runs** use a bare config (`--pure`, only the tested skill). **Activation runs** keep the user's other plugins and skills, to see real behavior.
- **Activation** counts only a completed `skill` tool call named `tachles`. A short answer alone is not a load.
- **Judging:** two models (gemini-4-neon, grok-4.7) score each prompt's answers blind, in shuffled order, with no arm labels. Scores are averaged.
- **Dimensions** (only those that apply per prompt): accuracy, completeness, clarity, relevance, actionability, audience, instructions.
- **Quality pass** (fixed before running): accuracy, completeness, instructions ≥ 4; other scores ≥ 3.5; explicit checks met. Word count is never a quality criterion.
- **Style pass** is separate: answer first, no filler, length proportionate to the request.
- **Sets:** `evals.json` is the development set. The holdout (`bench/holdout-1-spent.json`) was written independently and sealed by hash before the refactor. It is now spent; future tuning needs a new unseen set.
- **Run:** `python3 evals/bench/benchmark.py run <cases.json> <out.json> --reps N --arms none,old,new`, then `report <out.json>`. It expects OpenCode configs built per arm (see script).
- **Limits:** two model families, small samples, model-based judges, probabilistic activation, Claude Code not tested.
