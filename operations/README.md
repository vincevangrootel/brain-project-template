# Operations

What happened and what is open. `knowledge/` says how things are. If a record and a knowledge file disagree, the knowledge file is the current rule unless `decisions.md` holds a newer decision.

## Contents

| Path | What |
|---|---|
| `now.md` | What is in flight. Read at session start, updated at session end |
| `actions.md` | Every action someone still has to do, and what came of it |
| `decisions.md` | Every decision, and whether it still stands |
| `corrections.md` | Every edit to an assistant's output that should change a source file |
| `meetings/` | One folder per recurring meeting: what it is, its agenda, one note per occurrence |
| `archive/` | Closed actions and replaced decisions, moved out of the live registers |

## Three live registers, one rule each

| File | Is the live state of | Rule |
|---|---|---|
| `actions.md` | What someone still has to do | One row per action. A number never reused. Newest first. Never delete a row, change its status |
| `decisions.md` | What has been decided | One row per decision. A replaced decision is marked Replaced, never removed |
| `meetings/<series>/agenda.md` | What still needs discussing | An open item's text lives in exactly one agenda |

Everything else is history. A record is never rewritten to match a later decision.

## Rules

- Dated files: `YYYY-MM-DD.md` inside a series folder, `YYYY-MM-DD-topic-slug.md` anywhere flat.
- Every action in a meeting note enters `actions.md` in the same commit. Every decision enters `decisions.md` in the same commit.
- Name an action, decision or agenda item by its number and its text, never the number alone.
- No judgements about individuals. Name people only where an action or decision needs it.

## Tracker

{{TRACKER}}

Default: none. The action register is the only place for actions. A brain that uses an external tracker names it here. An action too big for one row then moves there: status In tracker, the link in Outcome, and the row is no longer updated.

## Archive

Closed actions (Done, Dropped, Moved, In tracker) and Replaced decisions whose closing date is older than {{ARCHIVE_AGE}} move to `archive/`, so the live registers stay small.

1. Once a month, or when a register passes 300 rows, cut the qualifying rows.
2. Paste them into `archive/YYYY-MM-DD-actions.md` or `archive/YYYY-MM-DD-decisions.md`, under the same header as the register.
3. One commit: `operations: archive YYYY-MM-DD`. Numbers stay. A link to an archived row points at the archive file.
