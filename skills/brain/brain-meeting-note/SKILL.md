---
name: brain-meeting-note
description: >
  Turn raw meeting material into one meeting note in operations/meetings/, and split out the
  decisions, actions and agenda items so each lands in its register. Use when someone pastes or
  points at notes from a meeting: a recorder export, a transcript, a voice dump, or a handful of
  bullets, and wants it captured.
---

# Meeting note

One meeting in, one note out, plus rows in the registers. Work in a worktree (`open`), land with `/{{COMMAND_PREFIX}}:push`.

The input is whatever the person has. Do not build anything around one tool's export: read the material, find the meeting, write our note. Keep the tool's name in `source` and drop its packaging.

## Inputs

| Input | Where from |
|---|---|
| The raw material | The person: pasted, a path, or a link |
| Which meeting, which date | The material, or the person. Ask when unsure |
| How the series works | `operations/meetings/<slug>/series.md` |
| What was already open | `operations/meetings/<slug>/agenda.md` |
| The rules | `operations/meetings/README.md` |
| Templates | `operations/meetings/_template-note.md`, `_template-agenda.md`, `_template-series.md` |
| Name spelling | `knowledge/people/index.md`, then the person's file |

Load no other knowledge. A note records what was said, not what the rule is.

## Steps

1. **Place the meeting.** Find the series and date. No folder yet: create it from the templates, add a row to the registry in `operations/meetings/README.md`, leave cadence and attendees as slots. Never invent a cadence. A one-off is a flat file. Two meetings in one dump: two notes.
2. **Separate what was said from what a tool concluded.** An AI summary that sounds decided is not evidence. Write only what the material supports. Attribute a position only where it is clearly someone's and it matters. Ambiguous and it changes the record: Open questions.
3. **Write the note.** Copy `_template-note.md` to `operations/meetings/<slug>/<YYYY-MM-DD>.md`. Facts, not a transcript. Purpose only when it differed from the standing purpose. No judgements about individuals. `_config/voice.md`. Front matter rules: [REFERENCE.md](REFERENCE.md).
4. **Decisions.** Something the room settled that changes what gets done. A row in the note and in `operations/decisions.md`, next number, newest first, note linked as Source. Not clearly settled: Unclear. Changes an earlier one: mark that row Replaced and link forward.
5. **Actions.** An owner and a date, or it is an open question. A row in `operations/actions.md`: next number, newest first, Open, the Action cell ends with a link to the note, Belongs to set to the series slug or what it serves. The same number in the note. Close the loop backwards: an earlier action the material shows finished or dropped gets its register row updated. Never edit an earlier note.
6. **Agenda items.** Into the `agenda.md` of the meeting it belongs to. Same meeting: a row here. Another meeting: a row there plus a "Raised for other meetings" row here. Next free number on the series prefix, status Open. Items this meeting discussed move to Discussed, linked to this note.
7. **Knowledge, not records.** A design or process reached in the meeting goes to its home in `knowledge/`, or becomes an agenda item where it must be agreed. The note says where it went, in two sentences and a link.
8. **Hand off.** Everything in one commit: `operations: <meeting> <date>`. Then `save`. Tell the person plainly what the material did not let you determine.

## Do not

- Paste a transcript into the repo.
- Turn an AI summary's confident phrasing into a decision.
- Restate an agenda item in a note. One place, linked.
- Rewrite an older note because a later meeting changed the answer.
- Record how someone performed.
