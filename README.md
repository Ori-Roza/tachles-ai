# Tachles AI

**Short answers. Simple words. The point first.**

Tachles AI is an Agent Skill for people who want useful answers without long
explanations. Short is the default, not a hard limit: it keeps the detail
needed for the user's request, safety, and correctness. Simple wording does
not mean less detail.

## What it does

- Leads with the answer or next action.
- Uses plain language and matches the user's language.
- Simplifies wording without assuming the user wants less detail.
- Skips introductions, repetition, tangents, and unsolicited advice.
- Keeps essential steps and caveats; expands when asked or needed.

## Examples

Each row uses the same input for both answers. All examples are in English
except the marked Hebrew example. Long normal-agent answers are shown as
excerpts; `…` marks omitted text.

| Input | Normal agent — without Tachles | Tachles agent — with Tachles |
|---|---|---|
| **Quick fact:** What does a cache do? | **Excerpt:** A cache keeps copies of data that are expensive to get, such as database queries, API responses, or computed results, in fast storage. When the same data is requested again, it's served from the cache, so the slow source isn't hit again. That cuts latency and load.<br><br>Trade-offs include stale data and memory use; a TTL or eviction policy can help. … | A cache stores frequently used data so the system can return it faster. It uses memory and can serve outdated data unless it's refreshed or expires. |
| **Short technical explanation:** What does a database index do? | **Excerpt:** A database index is a separate data structure that maps column values to row locations. With it, the database can find matching rows without scanning the whole table.<br><br>Most indexes are B-trees, so lookups take O(log n) instead of O(n). Indexes also speed up common `WHERE`, `JOIN`, and `ORDER BY` queries, but use storage and slow writes. … | An index helps the database find matching rows without scanning the whole table. It speeds up searches, but uses storage and can slow down writes. |
| **Bug explanation:** Checkout fails when the optional apartment number is blank. The backend treated it as required; we fixed validation. Explain this to a product manager. | Checkout failed because the backend expected an apartment number even though the field was optional. We updated validation to accept a blank value. Customers can now complete checkout without entering an apartment number. | Checkout failed because the system treated the optional apartment number as required. We changed validation so customers can leave it blank. |
| **Hebrew example:** במערכת שלנו, שינויים נשמרים במכשיר גם בלי אינטרנט ונשלחים לענן כשהחיבור חוזר. הסבר את זה למשתמש. | השינויים נשמרים במכשיר גם כשאין חיבור לאינטרנט. כשהחיבור חוזר, המכשיר מסנכרן אותם עם הענן כדי שהמידע יתעדכן שם. | השינויים נשמרים במכשיר גם בלי חיבור. כשהאינטרנט חוזר, הם נשלחים לענן. |
| **More than three steps:** Give me a safe, step-by-step plan to rotate API keys in production without downtime. | **Excerpt:** 1. Inventory every use: services, cron jobs, CI, webhooks, and partner integrations. Note where each secret is stored and how services load it.<br>2. Confirm dual-key support; otherwise plan a cutover window.<br>3. Generate a least-privilege key and keep the old one active.<br>4. Store the new key as a new secret version.<br>5. Update verifiers first, then roll out clients gradually, including workers and scheduled jobs.<br>…<br>8. Confirm the old key is idle for a set window before revoking it.<br>9. Disable it before deleting if the provider allows it. | 1. Inventory every key user and confirm both keys can be active together.<br>2. Create and store the new least-privilege key; keep the old one active.<br>3. Switch verifiers, then move workloads in batches.<br>4. Verify all workloads and errors; keep rollback available.<br>5. Revoke the old key only after no use remains. |
| **Explicit detail request:** Explain in detail how a database index works. Use an example and include the trade-off. | **Excerpt:** With no index on email, the database runs a sequential scan. It reads every page and checks every row. That's O(n): 10 million comparisons to return one row.<br><br>An index is a separate structure holding sorted column values and row locations. Most indexes are B-trees; with 10 million rows, the tree is often only 3–4 levels deep. A lookup follows those levels to the matching row, roughly O(log n) instead of O(n).<br><br>Indexes also help with range queries and sorting. The trade-off is extra storage and slower writes because each change may require an index update. … | An index is an ordered lookup structure for a column. For example, an index on `email` lets a database find one customer without checking every row; a B-tree narrows the search in a few steps. Indexes also help with ranges and sorting. They use storage and make writes slower because the database must update them. |

## Use the skill

Place this folder in an Agent Skills location supported by your AI tool. The
exact installation path and activation behavior depend on the tool. `SKILL.md`
contains the instructions; `evals/evals.json` contains prompts for checking
brevity, requested detail, multiple steps, language matching, and important
caveats.

### Slash command

The skill is portable; slash commands depend on each AI tool, so `/tachles`
uses a small adapter where needed:

- **GitHub Copilot CLI:** Install in `~/.copilot/skills/tachles-ai/`, then use
  `/tachles`. Run `/skills reload` in an open session to refresh it.
- **Claude Code:** Install in `~/.claude/skills/tachles-ai/`, then use
  `/tachles`.
- **OpenCode:** Install in `~/.config/opencode/skills/tachles-ai/` and copy
  `opencode/commands/tachles.md` to `~/.config/opencode/commands/tachles.md`.
  Restart OpenCode, then use `/tachles`.

## Files

```text
tachles-ai/
├── README.md
├── SKILL.md
├── opencode/
│   └── commands/
│       └── tachles.md
└── evals/
    └── evals.json
```
