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
except the marked Hebrew example.

| Input | Normal agent — without Tachles | Tachles agent — with Tachles |
|---|---|---|
| **Quick fact:** What does a cache do? | A cache is a temporary storage layer that keeps recently used data close to where it is needed. This can make the system respond faster. | A cache keeps recently used data nearby so the system can load it faster. |
| **Short technical explanation:** What does a database index do? | A database index is an extra data structure that helps locate rows without scanning the whole table. It can speed up searches, but it uses storage and may slow down writes. | An index helps the database find rows without scanning the whole table. It speeds up searches, but uses storage and can slow down writes. |
| **Bug explanation:** Checkout fails when the optional apartment number is blank. The backend treated it as required; we fixed validation. Explain this to a product manager. | Checkout failed because the backend expected an apartment number even though the field was optional. We updated validation to accept a blank value. Customers can now complete checkout without entering an apartment number. | Checkout failed because the system treated the optional apartment number as required. We changed validation so customers can leave it blank. |
| **Hebrew example:** במערכת שלנו, שינויים נשמרים במכשיר גם בלי אינטרנט ונשלחים לענן כשהחיבור חוזר. הסבר את זה למשתמש. | השינויים נשמרים במכשיר גם כשאין חיבור לאינטרנט. כשהחיבור חוזר, המכשיר מסנכרן אותם עם הענן כדי שהמידע יתעדכן שם. | השינויים נשמרים במכשיר גם בלי חיבור. כשהאינטרנט חוזר, הם נשלחים לענן. |
| **More than three steps:** Give me a safe, step-by-step plan to rotate API keys in production without downtime. | 1. Find every service that uses the key.<br>2. Create and test the replacement key.<br>3. Update and deploy each service.<br>4. Verify traffic and errors.<br>5. Revoke the old key after the rollout succeeds. | 1. List all key users.<br>2. Create and test a replacement; keep the old key active.<br>3. Switch services in batches and verify each one.<br>4. Keep rollback available.<br>5. Revoke the old key only after all services work with the new one. |
| **Explicit detail request:** Explain in detail how a database index works. Use an example and include the trade-off. | An index is a lookup structure the database keeps for selected columns. For example, with an index on email, a search can use that structure to find a customer instead of checking every row. This is especially helpful in large tables. The trade-off is extra storage and slower writes, because the database must update the index when data changes. | An index is a lookup structure for a column. If a customer table has an index on email, the database can find an email without checking every row. That speeds up searches, especially in large tables. The trade-off: the index uses storage and must be updated when data changes, which can slow down writes. |

## Use the skill

Place this folder in an Agent Skills location supported by your AI tool. The
exact installation path and activation behavior depend on the tool. `SKILL.md`
contains the instructions; `evals/evals.json` contains prompts for checking
brevity, requested detail, multiple steps, language matching, and important
caveats.

## Files

```text
tachles-ai/
├── README.md
├── SKILL.md
└── evals/
    └── evals.json
```
