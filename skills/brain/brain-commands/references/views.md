# Views: week and actions

What the two views show, and in what shape, every time. `scripts/brain_views.py` produces the facts and the layout. The assistant prints its output as it is. Change this file and the script together.

Two rules behind both views:

- Same sections, same order, same columns, every run. A section with nothing in it says "None." It is never left out or renamed.
- The answer comes out of the files. The views never invent a meeting, an action or a date. What the files cannot tell is said in one line.

`<first name>` below is the first word of the `owner:` line of `_tools/agent-git.sh check`.

## Week

The overview of one working week, Monday to Friday. Default: this week. `next`, a week number (ISO week of this year), or a date (the week that holds it).

### Procedure

Read this file once per session before the first run.

1. `_tools/agent-git.sh sync`. Show any NOTICE first.
2. Run from the repo root or this chat's worktree:
   `python3 skills/brain/brain-commands/scripts/brain_views.py week --me <first name> [--next | --week N | --date YYYY-MM-DD]`
3. Print the output as it is. A script error or a "Could not read" block goes to the user as it is.
4. Add the last section, Waiting: notices to this user not yet acknowledged, and branches not yet on `main` (owner, age), from `check` and `list`. Nothing: "None."
5. End with one line: `/{{COMMAND_PREFIX}}:actions` for the detail, or an agenda brief of one meeting (`skills/brain/brain-agenda-brief/`).

| Section | Shows | From |
|---|---|---|
| Title | `Week 12: Mon 2026-03-16 to Fri 2026-03-20`, today's date, one line on the limits | The date |
| Meetings | Per day, each meeting with time, series name and prefix. Past days: name only. Today and later: open and carried items, plus items Scheduled for that date | `slots` in each `series.md`, `agenda.md`, the last dated note |
| Yours | Your open actions: Overdue, and Due this week. An action shared with someone counts as yours | `operations/actions.md` |
| Others | The same two blocks for every other open action | `operations/actions.md` |
| Needs a call | Open actions without owner or without what they belong to. Agenda items still Scheduled for a past date | `actions.md`, `agenda.md` |
| Waiting | Added by the assistant | `check` and `list` |

Definitions:

- **Meeting in the week**: a series slot that falls in the week. An agenda item Scheduled for a date with no slot adds an extra meeting on that date.
- **Open items**: agenda rows with status Open or Scheduled.
- **Carried**: an open item raised before the date of the series' last note.
- **Yours**: the Owner column holds your first name, alone or with others.
- **Overdue**: due before today. "Not set" is never overdue.

Limit, said every time: the week is the plan from the series files, not the calendar. Moves and cancellations are not in the repo. `/{{COMMAND_PREFIX}}:review` checks the calendar.

`slots`, in the front matter of each `series.md`, next to `cadence`:

| Form | Example | Means |
|---|---|---|
| Weekly | `Mon 10:00-10:30 every 1w` | Every Monday |
| Rhythm | `Thu 11:00-11:45 every 2w from 2026-03-05` | Every second Thursday from that week. `until 2026-12-31` ends it |
| Several | `Mon 10:00-10:30 every 1w; Thu 09:30-10:00 every 1w` | Separated by `;` |
| One date | `on 2026-04-15` or `on 2026-04-15 09:00-17:00` | Exactly that day |
| No pattern | `irregular` | Listed under "No fixed date", with the last note date |

A series without `slots` is reported under "Could not read".

## Actions

The review list of what is open. Default: every open action, the user's own first within a section.

### Procedure

1. `_tools/agent-git.sh sync`. Show any NOTICE first.
2. `python3 skills/brain/brain-commands/scripts/brain_views.py actions --me <first name> [filters]`.
3. Print the output as it is.
4. Not `review`: stop. `review`: continue with Review below.

| Section | Shows | Rule |
|---|---|---|
| Header | Open count, yours, how many In tracker | |
| Yours | Overdue, and Due in the next 7 workdays | Shared counts as yours |
| Others | The same two blocks for every other open action | |
| Needs a call | No owner, or no Belongs to | |
| Stale | No due date, and the note linked in the Action cell is over 28 days old | |
| The rest, by what it belongs to | Count per value. With `all`: the full table per value | |
| In tracker | Rows with status In tracker | Status lives in the tracker |

An action shows once, in the first section it qualifies for. The Flags column still says when it also lacks an owner, a Belongs to or a due date. 7 workdays are Monday to Friday from today. Public holidays are not known.

| Say | Script option |
|---|---|
| `mine` | `--owner <first name>` |
| a name, such as `sam` | `--owner sam` |
| what it belongs to, such as `example-client` | `--belongs example-client` |
| `overdue` | `--overdue` |
| `all` | `--all` |

### Review

The same list, then a walk through it. The aim: every open action ends the review with an owner, a Belongs to, a due date or a closing status.

1. Print the list.
2. Take the sections in order: Overdue, Due soon, Needs a call, Stale. At most five at a time. Per action one line: number, text, owner, due.
3. The user answers with one of:

   | Answer | What the assistant writes in `operations/actions.md` |
   |---|---|
   | Done, with outcome | Status Done, Closed on today, Outcome one line and a link |
   | Still open, new date | Due set |
   | Drop, with reason | Status Dropped, Closed on today, Outcome one line on why |
   | Change owner | Owner set |
   | Belongs to | Belongs to set |
   | Skip | Nothing |

4. An outcome that is a decision, a topic to discuss or a document goes where `actions.md`, Outcome, says. The assistant asks. It does not decide.
5. Never close, drop or reassign an action the user did not name. Never guess an owner.
6. One small commit at the end: `operations: actions review YYYY-MM-DD, 3 done, 1 dropped`. Straight on `main` in the main checkout when it is free, else through a worktree and `finish`. Then `save`.
7. Finish with two lines: what changed, and what is still open without a due date.

A review never edits a meeting note. Status lives in the register.
