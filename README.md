# Tachles AI

**Short answers. Simple words. The point first.**

Tachles AI is an Agent Skill for people who want useful answers without long
explanations. It aims for **1–3 short sentences or up to 3 brief bullets**,
while keeping details that matter for safety and correctness.

## What it does

- Leads with the answer or next action.
- Uses plain language and matches the user's language.
- Skips introductions, repetition, tangents, and unsolicited advice.
- Keeps essential steps and caveats; expands when the user asks for detail.

## Examples

All examples below are in English.

### Quick explanation

**Input:** What does a cache do?

**Tachles AI:** A cache keeps recently used data nearby so the system can load
it faster.

### Feature explanation

**Input:** In our app, archiving a user makes them inactive, but they can be
reactivated later. Explain this to a customer.

**Tachles AI:** Archiving makes the user inactive, but you can reactivate them
later.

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

**Input:** Explain how a database index works, with an example.

**Tachles AI:**
- An index is like the index at the back of a book: it helps you find a topic
  without reading every page.
- A database uses it to find matching rows without scanning the whole table.
- This speeds up lookups, but indexes use storage and can slow down writes.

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
