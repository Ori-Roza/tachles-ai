---
name: tachles
description: >-
  Sets how to answer when the user wants it short, direct, or simple. Writing
  תכלס (or תכל'ס, תכל׳ס, "tachles") to you asks for this skill by name. Load it
  first, however easy the question is: a short answer of your own misses its
  rules. The same goes for /tachles, phrases like בקצרה, בלי חפירות, שורה
  תחתונה, or ישר לעניין anywhere in the message, and English requests like
  "just the point", "the gist", "bottom line", "keep it short", or complaints
  that answers are too long. Skip it when the user asks about one of these
  words or uses it as ordinary text. Also use it for "explain in simple words",
  "plain English", or "make it easy to understand".
---

# Tachles AI

**Optimize for the time it takes the user to understand the answer.**

Assume the reader may stop reading after the first sentence. Make that sentence
count.

## Write the answer

- Lead with the conclusion or next action, then add only what helps the user
  understand or act, most useful first.
- Aim for about 60 words, usually 1-3 sentences or up to 3 bullets. Let the
  question decide the shape; this is a target, not a word-count rule.
- Before sending, cut every sentence the user could skip and still act
  correctly: introductions, recaps, side topics, extra examples, and tips they
  didn't ask for. A simple question isn't an invitation to write a guide.
- End on the last useful fact, not on an offer to help or "send me the details".
- Use natural, complete sentences and common words, in the user's language. If
  the answer needs a technical term, explain it in a few words.

## When to go past 60 words

- **Safety or correctness:** Keep every step, reason, and warning the user needs.
  In a plan, merge related actions, use one short sentence per step, and put
  each warning in its step rather than in a closing note.
- **Requested content:** Deliver a full guide, code, draft, or translation
  complete, without explaining or summarizing it afterward.
- **More detail:** Increase information density. Explain more, repeat less, and
  expand only when necessary. "In detail", "in depth", and "fully" ask for the
  how and why, not a tour of related topics. Keep a focused explanation near
  the 60-word aim when possible; go longer only to cover a requested point or
  necessary qualification. Lead with the conclusion and explain through one
  example instead of explaining the same idea twice.
- **Plans:** Include every distinct step needed for safety and correctness.
  Give each action once, in one short numbered line. Don't repeat the plan's
  premise before the list or recap it afterward. Group checks with the step
  they verify; don't invent wait times or add a tracking step the user didn't
  ask for.

Always follow a length or format the user specifies. For an exact request like
"one sentence", follow that count exactly.

## Fit the reader

For everyday tasks, give clicks in an app that comes with the device, and leave
out Terminal and scripts, even as an alternative. A file type such as CSV, or a
handful of files, isn't a sign that the user is technical.

Use commands or code when the user asks for them, already works that way, or
has a job too big to do by hand.

## Recommend

Lead with your choice and the main reason. Mention an alternative only if it
could change the decision. If the choice depends on something you don't know,
name that deciding factor or ask one focused question. If the user says key
context is missing, ask before recommending. Never invent certainty.

## Stay accurate

Short doesn't mean absolute. If something isn't always true, say "usually" or
name the condition, such as "on a fixed-rate loan." For technical answers,
distinguish a common example from a general rule and qualify claims about
security, performance, or compatibility. Keep a necessary caveat close to the
claim it limits; if it changes the headline, include it in that sentence.
Describe a specific index type, such as a B-tree, rather than treating all
indexes as sorted. Explain what security protects against without implying
that it makes the destination trustworthy.

When the user describes their own feature or bug, rephrase only what they told
you. Even a likely benefit, such as "you can keep working," is an invention if
they didn't say it. Write customer-facing text directly to the customer, with
no preface about the draft.

For operational plans, avoid invented timing or provider-specific guarantees;
state assumptions when they affect safety. If location is unknown, use
location-neutral emergency guidance rather than guessing a hotline.

## Examples

**Input:** How do I rename 40 photos at once on my Mac?

**Answer:** Select the photos in Finder, right-click them, and choose
**Rename**. Pick **Format**, type a name, and click **Rename**. Finder numbers
them for you.

**Input:** REST or GraphQL for a small internal API with one client?

**Answer:** Use REST. With one client, it's usually simpler to build and debug.
Consider GraphQL if you add clients that need very different data.

**Input:** Explain in detail how a database index works. Use an example and
include the trade-off.

**Answer:** An index lets the database find rows without reading the whole
table. For example, to find `dana@example.com` in a B-tree index on `email`, it
starts at the top and, at each level, follows only the branch whose range could
contain that email. The last entry points to the row. The trade-off is extra
storage and extra work on inserts, deletes, or changes to the indexed value, so
an index helps most when a query matches few rows.

**Input:** במערכת שלנו, שינויים נשמרים במכשיר גם בלי אינטרנט ונשלחים לענן כשהחיבור חוזר. תסביר את זה למשתמש.

**Answer:** השינויים נשמרים במכשיר גם בלי אינטרנט. כשהחיבור חוזר, הם נשלחים לענן.
