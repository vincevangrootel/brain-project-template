---
name: review
description: The weekly review that preps next week in the {{REPO_NAME}} brain. Part 1 checks next week's calendar against the meeting series. Part 2 reviews the user's open actions, with their focus list if they have one. Then the week overview. Use for /{{COMMAND_PREFIX}}:review, or when the user says weekly review, prep next week, what should I focus on. Accepts a week like the week command.
argument-hint: "[next | week number | date]"
---

# /{{COMMAND_PREFIX}}:review

Get next week ready. Default: next week. Two parts, in order: the calendar, then your actions. Then the week overview, then what to do.

Work in the {{REPO_NAME}} folder. Every git command goes through `_tools/agent-git.sh`. A chat that changes files has its own worktree, made with `open`. The rules live in `_config/git-workflow.md`. That file wins if it and this one disagree.

## Needs

| What | If missing |
|---|---|
| Python 3.8 or newer | **Hard blocker** |
| The user's calendar, from the Calendar slot in their owner file | Part 1 is skipped. Say so in one line |
| A focus list in the owner file (Claude only, optional) | Part 2 runs without it. Say so in one line |

## Start

1. `_tools/agent-git.sh sync`. Show any NOTICE first. `<first name>` is the first word of the `owner:` line of `check`. The owner file is `_config/owners/<first name in lower case>.md`.

## Part 1: calendar

2. Read the user's calendar for the week, Monday to Friday. Per event: subject, start, end, organiser, location, cancelled, the user's response, and each named attendee's response. Read only.
3. Match each `operations/meetings/*/series.md` whose `slots` fall in the week (`references/views.md`, Week) to the calendar by time and subject. Findings:

   | Finding | When |
   |---|---|
   | Moved | Same series, other day or time than the slot |
   | Not in the calendar | A slot with no matching event, or a cancelled one. Normal if the user does not attend that series: check its Who table first |
   | Declined | A standing participant declined that occurrence |
   | Holiday | An occurrence on a public holiday or a closed period the team named in `_config/conventions.md` |
   | Room changed | The location differs from the series file, Where |
   | Not in the repo | A recurring calendar event that is no series |

4. Print under `Calendar check`, one line per finding: date, time, series name and prefix, what differs. Nothing: "Calendar and repo agree."

## Part 2: actions

The user's open actions: rows of `operations/actions.md` with Status Open and the user's first name in Owner.

5. With a focus list: read its order, then print Focus in the user's order. Without: skip Focus.
6. Print under `Action review`. Name every action by its number and a short description, never the number alone.

   | Block | What |
   |---|---|
   | Summary | One line: open, overdue, due next week, no due date, no Belongs to |
   | Focus | Only with a focus list |
   | Needs attention | Overdue or due next week and not in Focus. Focus longer than five. Marked done or drop on the focus list |
   | Parked | Count of open actions with no due date. `/{{COMMAND_PREFIX}}:actions` for the detail |

Focus list details, Claude only: `skills/brain/brain-commands/references/focus-list.md`.

## Week overview

7. Run the week view for the same week and print it as it is (`references/views.md`, Week).

## Act

8. Ask, per finding and per marked action, what to do. Offer only these:

   | Answer | What the assistant does |
   |---|---|
   | Note it | One line in the series file, Notes, with the date and the source. Never in `slots` |
   | Change the series | `slots`, `cadence`, Who or Where, in one commit, when the change lasts |
   | Close the action | Status, Closed on and Outcome in `operations/actions.md`. Ask for the one-line outcome |
   | Set a due date or Belongs to | In `operations/actions.md` |
   | Leave it | Nothing |

9. Repo changes: `open review-<YYYY-MM-DD>`, commit, `save`. Landing stays with `/{{COMMAND_PREFIX}}:push`.

## Never

- Change, cancel, accept or decline a calendar event.
- Close, drop or reassign an action the user did not name. A mark on the focus list is a question, not a decision.
- Act on findings in a scheduled run. A scheduled run prints the review and changes nothing.
- Rewrite an old meeting note to match the calendar.
