---
date: {{YYYY-MM-DD}}
series: {{series-slug, or omit for a one-off}}
# Keep the double quotes on meeting, attendees and source. Free text often holds a colon, and an unquoted colon breaks the front matter.
meeting: "{{Meeting name}}"
attendees: "{{names or roles}}"
source: "{{typed | recorder name | transcript | voice note | link}}"
# recording-id: one line only. One ID: recording-id: <id>. Two recordings of one meeting: recording-id: [<id-1>, <id-2>]. Not recorded: delete this line.
recording-id: {{recorder meeting ID}}
---

# {{Meeting name}}, {{date}}

## Purpose

{{One line: why we met. For a recurring meeting, only write this when it differed from the standing purpose.}}

## Notes

- {{What was discussed. Facts, not a transcript.}}

## Decisions

| Decision | Status |
|---|---|
| {{What was decided}} | Active |

Copy each decision to `../decisions.md` in the same commit. If it is not clear that something was actually decided, it is not a decision. Put it under Open questions.

## Actions

| # | Action | Owner | Due |
|---|---|---|---|
| {{A-number}} | {{What}} | {{Who}} | {{YYYY-MM-DD}} |

Copy each action to `../actions.md` in the same commit. The # is the register's A-number. Status is tracked there, not here.

## Raised for other meetings

| Item | For which meeting | Raised by |
|---|---|---|
| {{What needs discussing elsewhere}} | {{series slug}} | {{Who}} |

Each row also goes into that series' `agenda.md` in the same commit, linking back to this note.

## Open questions

- {{What still needs an answer, and who can give it.}}
