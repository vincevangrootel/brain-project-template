---
title: "Corrections log"
updated: "{{SETUP_DATE}}"
---

# Corrections log

Editing an assistant's output fixes one run. Editing the source fixes every run. This log is how a correction moves from the first to the second.

## When to add a row

Whenever someone changes an assistant's output for a reason not specific to that run: a wrong term, a rule no file states, the wrong format, a missed step. Not a changed fact, a moved deadline or a matter of taste in one sentence.

An assistant that makes the edit on a person's instruction adds the row in the same commit. Do not reconstruct past corrections from memory.

## Columns

| Column | What goes in |
|---|---|
| # | K1, K2, and so on. Never reused |
| Date | YYYY-MM-DD |
| What changed | What the assistant wrote, and what it became. One line |
| Should have prevented it | The file whose rule was missing or unclear, or "none yet" |
| Pattern | A short tag that repeats across rows, such as `bare-number` |
| Status | Open, or Fixed with the commit that changed the source |

## The rule of three

1. When a pattern appears for the third time, change the source file named in the rows.
2. In the same commit, set every row with that pattern to Fixed, with the commit.
3. Never delete a row. The log answers "which correction put this rule here".

A single correction may change the source at once when the owners agree. Mark it Fixed the same way.

## Log

| # | Date | What changed | Should have prevented it | Pattern | Status |
|---|---|---|---|---|---|
