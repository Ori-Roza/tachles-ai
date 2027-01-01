# ⚡ Tachles AI

**Short answers. Simple words. The point first.**

An Agent Skill for people who want AI to get to the point. Ask for a short answer naturally or type `/tachles`. Get the essential information first, without losing the steps and warnings that matter.

Tachles (תכלס) means “to the point.”

[![GitHub stars](https://img.shields.io/github/stars/Ori-Roza/tachles-ai?style=flat)](https://github.com/Ori-Roza/tachles-ai/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent-Skill-5865F2)](SKILL.md)

**55% fewer words** (120 → 54 on average) in a small held-out benchmark on two models. No statistically significant change in quality pass rate was detected; completeness decreased slightly. [Results and limitations](#benchmark).

**Works with:** [Claude Code](#claude-code) · [OpenCode](#opencode) · [GitHub Copilot CLI](#github-copilot-cli) (documented installation paths; see benchmark limits).

[Quick start](#quick-install) · [Examples](#more-examples) · [Benchmark](#benchmark) · [Contribute](CONTRIBUTING.md)

## Quick install

With Node.js and npm installed:

```bash
npx skills add Ori-Roza/tachles-ai
```

Select `tachles`, your agent and installation scope when prompted. Skill discovery (`--list`) and a global Claude Code installation were verified in an isolated environment on January 1, 2027 by the project's growth agent. Other installer targets and runtime activation were not verified in that test. The installer may send installation telemetry; review its prompts and documentation before proceeding.

For manual installation, including the OpenCode slash command, see [Install](#install).

## See the difference

The following examples are illustrative, not measured benchmark outputs.

### Can I leave my phone charging overnight?

| Normal agent | ⚡ Tachles AI |
|---|---|
| Yes, it's generally safe to leave your phone charging overnight. Modern smartphones have built-in circuitry that manages charging and prevents the battery from being overcharged.<br><br>That said, heat and long periods at 100% can contribute to battery aging over time. To reduce this, avoid charging under a pillow or blanket, and consider turning on your phone's optimized charging feature if it has one. | Yes. Modern phones prevent overcharging. To help the battery last longer, keep the phone cool and turn on optimized charging if it has it. |

### How do I combine three CSV files on my Mac?

| Normal agent | ⚡ Tachles AI |
|---|---|
| You can combine them in Terminal with a command, or open them in Numbers or Excel and copy the rows into one sheet. When copying, leave out the repeated header rows, then export the combined sheet as a CSV. | Open the first file in Numbers. Copy the data rows from the other two, without their headers, and paste them below the first file's rows. Choose **File > Export To > CSV**. |

## What it does

- Starts with the answer.
- Uses simple words and natural sentences, in your language.
- Makes a clear recommendation when you ask for one.
- Explains more when you ask for detail, without padding.
- Keeps the steps and warnings that matter.

## Install

The project is called `tachles-ai`, but the skill folder must be named
`tachles` to match the skill's name. These commands install it for your user. They assume Git and a shell with Unix-style paths.

### GitHub Copilot CLI

```bash
git clone https://github.com/Ori-Roza/tachles-ai.git ~/.copilot/skills/tachles
```

In an open session, run `/skills reload`.

### Claude Code

```bash
git clone https://github.com/Ori-Roza/tachles-ai.git ~/.claude/skills/tachles
```

If `/tachles` doesn't appear in an open session, restart Claude Code.

### OpenCode

OpenCode needs a small command file for `/tachles`:

```bash
git clone https://github.com/Ori-Roza/tachles-ai.git ~/.config/opencode/skills/tachles
mkdir -p ~/.config/opencode/commands
cp ~/.config/opencode/skills/tachles/opencode/commands/tachles.md ~/.config/opencode/commands/
```

Restart OpenCode.

**Updating?** Run `git pull --ff-only` in the installed `tachles` directory, then reload or restart your agent. For OpenCode, copy the command file again using the command above.

If you have an older `tachles-ai` skill folder, inspect it for local changes and remove or move it out of the skills directory so the skill isn't installed twice.

**Uninstall:** Move the installed `tachles` folder out of your agent's skills directory. For OpenCode, also remove the copied `tachles.md` command if it belongs to this project. Reload or restart the agent.


## Use

Type `/tachles` before your question:

```text
/tachles What does a cache do?
```

You can also just ask for it: "give me the gist", "just the point", "תכלס",
"בקצרה", or "בלי חפירות".

## Why not just say “be concise”?

Tachles is a reusable set of response instructions, not a new model. It puts correctness, explicit requests and necessary context ahead of brevity. It is intended for on-demand use: ask for detail whenever you need it. Automatic activation can vary by model and client; use `/tachles` for explicit activation.

## Benchmark

Measured, not illustrative. Each prompt runs with and without the skill in fresh
OpenCode sessions, on two models, and two blind judges score the answers.
Details: [evals/METHODOLOGY.md](evals/METHODOLOGY.md). Differences are
"with Tachles minus without"; brackets are 95% bootstrap intervals over prompts.

| Set | Prompts × models × runs | Mean words (without → with) | Words saved | Quality pass diff | Style pass diff |
|---|---|---|---|---|---|
| Hand-written, already seen during tuning | 54 × 2 × 1-3 | 341 → 189 | 44% [38, 50] | +2.9 pts [-2.7, +10.2] | +41 pts [32, 50] |
| Hand-written, fresh (not seen during tuning) | 24 × 2 × 2 | 120 → 54 | 55% [51, 58] | +3.1 pts [-2.1, +8.3] | +49 pts [35, 62] |

- Models: claude-opus-5.5 and gpt-6.1-sol. Judges: gemini-4-neon and grok-4.7.
- Quality intervals include 0: no quality gain or loss was detected. Answers did get slightly less complete (completeness 4.90 → 4.59 of 5 on the seen sets, 4.90 → 4.79 on the fresh set) and a few lost a caveat or next step.
- The prompts are diverse, hand-written, in English and Hebrew. They are not a representative sample of real usage.
- This version was not compared directly with the previous version, and its automatic activation was not re-measured. The previous version's activation on unseen prompts: gpt-6.1-sol 42/42, claude-opus-5.5 21/42, with no false activations seen in 84 negative prompts. Use `/tachles` for reliable activation.
- Small samples and model judges. Style pass checks the skill's own rules, so it is not a measure of answer quality.

## More examples

These comparisons are illustrative, not measured results.

### What does a cache do?

| Normal agent | ⚡ Tachles AI |
|---|---|
| A cache is a temporary storage layer that keeps copies of frequently used data somewhere faster to access than the original source. When the data is requested again, the system can return the cached copy instead of repeating a slow database query or network request. The main downside is that cached data can become outdated if the original changes. | A cache keeps copies of frequently used data nearby so it loads faster. The catch is that a copy can be out of date if the original changes. |

### Explain this bug to a product manager

> Checkout crashed when the optional apartment number was blank. The backend
> expected a value. We changed validation to allow a blank field.

| Normal agent | ⚡ Tachles AI |
|---|---|
| Customers who left the apartment number blank during checkout experienced a crash. Although the field was marked as optional, the backend was still written to expect a value, so it couldn't handle an empty one. We've updated the validation rules to accept a blank apartment number, which means customers can now leave that field empty when they check out. | Checkout crashed when customers left the optional apartment number blank, because our system still expected a value. We fixed that, so they can now leave it blank. |

### Should I use PostgreSQL or MongoDB for a small online store?

| Normal agent | ⚡ Tachles AI |
|---|---|
| Both can work well for an online store. PostgreSQL is a relational database, which suits structured, connected data such as customers, orders, and products. MongoDB stores flexible documents, which can help when records vary a lot in structure.<br><br>For a small store, I'd generally recommend PostgreSQL, because orders, customers, and products are closely related. MongoDB could be worth considering if most of your data is made up of varied documents that rarely need to be joined. | Use PostgreSQL. Customers, orders, and products are closely connected, and that's what it handles well. Consider MongoDB only if most of your data is varied documents that you rarely need to join. |

### במערכת שלנו, שינויים נשמרים במכשיר גם בלי אינטרנט ונשלחים לענן כשהחיבור חוזר. תסביר את זה למשתמש.

| Normal agent | ⚡ Tachles AI |
|---|---|
| גם כשאין לך חיבור לאינטרנט, השינויים שביצעת במערכת נשמרים במכשיר שלך. לאחר שהחיבור לאינטרנט חוזר, השינויים שנשמרו במכשיר נשלחים לענן. | השינויים נשמרים במכשיר גם בלי אינטרנט. כשהחיבור חוזר, הם נשלחים לענן. |

### Explain in detail how a database index works. Use an example and include the trade-off.

| Normal agent | ⚡ Tachles AI |
|---|---|
| A database index is a separate data structure that helps the database locate rows without scanning the entire table. Indexes come in several types, but B-trees are a common default. A B-tree stores the indexed values in sorted order across a hierarchy of pages.<br><br>For example, suppose a `users` table has an index on `email`, and you search for `dana@example.com`. Without the index, the database may need to check every row. With it, the database starts at the root page, compares the email with the ranges stored there, and follows the matching branch. It repeats this at each level until it reaches a leaf page, where the entry points to the row in the table.<br><br>The trade-off is that indexes take up storage and add work to inserts, deletes, and updates that affect indexed data. They also tend to help most when a query matches a small share of the rows. If it matches many, the database may choose to scan the table instead. | An index is a separate structure that helps the database find rows without reading the whole table. A common type is a B-tree, which keeps values in order.<br><br>**Example:** To find `dana@example.com` in a B-tree index on `email`, the database starts at the top. At each level, it follows the branch whose range could contain that email and skips the rest. The final entry points to the row.<br><br>**Trade-off:** The index uses storage, and writes that affect it take extra work. It pays off most when a query matches a small share of the rows. |

### Give me a safe plan to rotate an API key in production without downtime.

| Normal agent | ⚡ Tachles AI |
|---|---|
| To rotate an API key without downtime, both keys need to be valid during the transition.<br><br>1. Identify every service, scheduled job, and integration that uses the current key.<br>2. Confirm that your provider supports two active keys. If it doesn't, plan a short maintenance window, because a zero-downtime switch may not be possible.<br>3. Generate a new key with the same permissions the services need, and leave the old key active.<br>4. Store the new key in your secrets manager, and keep the old version available for rollback.<br>5. Update your services gradually, starting with a small group.<br>6. Monitor authentication errors, and switch back to the old key if problems appear.<br>7. Check usage logs to confirm that nothing is still using the old key, including infrequent jobs.<br>8. Revoke the old key. | Keep both keys active until everything uses the new one.<br><br>1. List everything that uses the key, including scheduled jobs.<br>2. Check that two keys can be active at once. If not, plan for a short outage.<br>3. Create the new key with the same access and store it securely.<br>4. Switch services gradually and watch for login errors. If something breaks, go back to the old key.<br>5. Revoke the old key only when the logs show nothing uses it. |

## Files

- `SKILL.md`: the instructions your AI assistant follows.
- `opencode/commands/tachles.md`: the `/tachles` command for OpenCode.
- `evals/evals.json`: development prompts and checks.
- `evals/bench/`: benchmark runner and the (now used) holdout set.
- `evals/METHODOLOGY.md`: how the benchmark works.

## Feedback and contributions

Try Tachles on your own questions. If it helps, consider starring the repository so others can discover it. If it misses important details, fails to activate, or makes an answer harder to use, [open an issue](https://github.com/Ori-Roza/tachles-ai/issues/new/choose). See [CONTRIBUTING.md](CONTRIBUTING.md) for how to share a reproducible example without exposing private data.

## License

[MIT](LICENSE).
