# Contributing to Tachles AI

Thanks for trying Tachles. The goal is to reduce reading time without sacrificing correctness or necessary context.

## Share feedback

Open an issue with your agent/client version, model, exact prompt, activation method (explicit `/tachles` or natural language), expected behavior and actual answer. If possible, include a baseline answer without the skill. Remove secrets, private prompts and personal information before sharing.

## Propose a change

- Keep changes focused and explain which user problem they solve.
- For skill changes, add representative positive and negative cases and test for missing caveats, accuracy and completeness, not just word count.
- Keep development cases separate from fresh evaluation cases. Do not tune against a holdout and then report it as unseen.
- Document models, settings and evaluation limitations. See [benchmark methodology](evals/METHODOLOGY.md).
- For documentation changes, verify installation paths, commands and links.

Open a pull request describing the change and what you actually tested. Do not include credentials or private data.
