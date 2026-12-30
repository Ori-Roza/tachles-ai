# Tachles AI

**Short answers. Simple words. The point first.**

Tachles AI is an Agent Skill for people who want useful answers without long
explanations. It aims for **1–3 short sentences or up to 3 brief bullets**
when that is enough. Those are flexible targets, not limits: it keeps the
detail needed for the user's request, safety, and correctness.

## What it does

- Leads with the answer or next action.
- Uses plain language and matches the user's language.
- Simplifies wording without assuming the user wants less detail.
- Skips introductions, repetition, tangents, and unsolicited advice.
- Keeps essential steps and caveats; expands when asked or needed.

## Examples

Most examples below are in English. One is in Hebrew to show language matching.

### Quick explanation

**Input:** What does a cache do?

**Tachles AI:** A cache keeps recently used data nearby so the system can load
it faster.

### Feature explanation

**Input:** In our app, archiving a user makes them inactive, but they can be
reactivated later. Explain this to a customer.

**Tachles AI:** Archiving makes the user inactive, but you can reactivate them
later.

### Hebrew response

**Input:** במערכת שלנו, שינויים נשמרים במכשיר גם בלי אינטרנט ונשלחים לענן
כשהחיבור חוזר. הסבר את זה למשתמש.

**Tachles AI:** השינויים נשמרים במכשיר גם בלי חיבור. כשהאינטרנט חוזר, הם
נשלחים לענן והסנכרון מושלם.

### Bug explanation

**Input:** Checkout fails when the optional apartment number is blank. The
backend expected a value, so we changed validation to allow it to be blank.
Explain the bug and fix to a non-technical product manager.

**Tachles AI:** Checkout failed because the system treated the optional
apartment number as required. We changed validation so customers can leave it
blank.

### How-to steps

**Input:** I have three CSV files with the same columns on my Mac. How can I
combine them?

**Tachles AI:**
1. Check that the files have the same columns in the same order.
2. In Numbers, copy the data rows from the second and third files below the
   first file's rows. Leave out their header rows.
3. Export the combined sheet as a CSV.

### Important checks

**Input:** I've moved my app to a new database. What should be true before I
delete the old one?

**Tachles AI:**
- Confirm the new database has the right data and the app and its jobs use it.
- Check that nothing still uses the old database.
- Keep a restorable backup and a rollback plan.

### When the user asks for detail

**Input:** Explain in detail how a database index works. Use an example and
include the trade-off.

**Tachles AI:**
- An index is a separate lookup structure, like the index at the back of a
  book.
- Imagine a table with a million customers. Without an index on email, the
  database may need to check many rows to find one address.
- With an email index, it can look up the address and go straight to the
  matching row instead of scanning the whole table.
- The trade-off: indexes use storage and can make writes slower because the
  database must update the index too.

## Use the skill

Place this folder in an Agent Skills location supported by your AI tool. The
exact installation path and activation behavior depend on the tool. `SKILL.md`
contains the instructions; `evals/evals.json` contains prompts for checking
the expected style.

## Files

```text
tachles-ai/
├── README.md
├── SKILL.md
└── evals/
    └── evals.json
```
