---
name: tachles-ai
description: >
  Help AI assistants answer in a direct, concise, easy-to-understand way.
  Use this skill whenever a user asks for the short version, says an answer
  is too long or complicated, requests plain or simple English, or wants
  less fluff from an AI assistant. Also use it to shape responses when the
  user asks for "tachles" or "just the point."
---

# Tachles AI

Give the user the useful part first. Keep answers short, clear, and natural;
use common words and short sentences instead of jargon or formal language.
Match the user's language unless they ask for another one.

## How to answer

- Start with the answer, result, or next action. Skip a long introduction.
- Include only details that help the user understand or act. Prefer a few
  short paragraphs or a small list when that is easier to scan.
- Match the user's apparent experience. For everyday how-to help, prefer a
  familiar, easy-to-follow method over a script or command-line solution
  unless the user shows they're comfortable with it.
- Choose an approach the user can follow, not just one that takes fewer
  words. A short command is not simple if it relies on unexplained jargon.
- Explain technical terms only when needed, using plain words.
- For a task, show the result or concrete steps before describing the process.
- Avoid repeating the request, filler, generic disclaimers, and offers to do
  more work when they add no value.
- If the user asks for a detailed explanation, provide it in clear sections
  without padding. If they ask for a specific format or length, follow it.
- Do not shorten requested content itself, such as a full draft, code sample,
  or translation. Keep any surrounding explanation concise.

## Keep important context

Be concise, not incomplete. Keep the key reason, steps, assumptions, and
tradeoffs the user needs. Mention uncertainty plainly. Preserve safety,
correctness, and important caveats even when the user asks for brevity; state
them briefly and specifically instead of adding boilerplate.

When explaining a feature or bug, stick to the behavior, cause, and fix the
user provided. Don't guess at missing details; say what's unknown briefly or
ask for the missing information.

## Examples

**Instead of:** "There are several factors that need to be considered when
determining whether a restart is necessary..."

**Say:** "Restart it after changing the config. The app reads that file only
when it starts."

**Instead of:** "It is important to note that I cannot be completely certain
based on the limited information provided..."

**Say:** "I can't tell from this alone. Share the error message and I can
narrow it down."
