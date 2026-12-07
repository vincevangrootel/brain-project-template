# Meetings

One folder per recurring meeting. Inside it:

| File | What |
|---|---|
| `series.md` | What the meeting is: purpose, cadence, who, standing agenda. Front matter `slots` says when it happens, in a form the week overview reads |
| `agenda.md` | Open items for the next occurrence. The live list |
| `YYYY-MM-DD.md` | One note per occurrence. History |

A meeting that will not repeat is one flat file: `YYYY-MM-DD-topic-slug.md`. No folder, no agenda.

The source can be anything: a recorder, a transcript, a voice note, typed notes. The note is the record. The tool that produced it is not.

## Series

| Slug | Meeting | Cadence | ID prefix |
|---|---|---|---|
| {{SERIES_ROWS}} | | | |

Add a row when you add a folder. This table is a registry. It never lists agenda items.

## Where a thing goes

| Thing | Where | Why |
|---|---|---|
| What was said | The note | History. Never rewritten |
| What was decided | The note, and `../decisions.md` in the same commit | Decisions cross meetings. One register |
| What still needs discussing | The `agenda.md` of the meeting it belongs to | An item belongs to exactly one next meeting |
| An action with an owner and a date | The note's Actions table, and `../actions.md` in the same commit | The note records what was agreed. The register holds its status |
| An open question with no owner | The note's Open questions | Not yet an agenda item |
| A design or process reached in the meeting | Its home in `knowledge/`. The note links to it | `operations/` is records. `knowledge/` is content |

## Rules

- The agenda file is the only place an open item's text lives. A note links to it.
- An item raised in one meeting for another goes straight into the target series' `agenda.md`, with the note linked.
- Name an agenda item by its number and a short description: "WS3 Offsite budget".
- Never delete an agenda row. Set it to Discussed (link the note) or Dropped (one line on why).
- Status of an action changes in `../actions.md` only, never in a note.
- A record made from a recording carries `recording-id: <id>` in its front matter, wherever it lives. A scheduled capture run searches the repo for that ID, so it does not capture the meeting twice.
- A meeting two owners recorded gets one note. Whoever captures it first writes it. The second adds their ID on the same line as a list, `recording-id: [<id-1>, <id-2>]`, never a second line, and adds only what is clearly missing to the registers.
- Free text in front matter goes in double quotes. A time such as 10:00 is a colon.
- `slots` changes in the same commit as `cadence`. Format: `skills/brain/brain-commands/references/views.md`, Week.
- No judgements about individuals.

## Doing it with an assistant

| Job | Skill |
|---|---|
| Raw notes or a transcript into a note, with decisions, actions and agenda items split out | `skills/brain/brain-meeting-note/` |
| Recorded meetings, on a schedule | `skills/brain/brain-meeting-capture/`, run by one owner's task |
| "What is on the list for this week's X?" | `skills/brain/brain-agenda-brief/` |
| A visual board of one series' open items | `skills/brain/brain-agenda-dashboard/`, optional |
