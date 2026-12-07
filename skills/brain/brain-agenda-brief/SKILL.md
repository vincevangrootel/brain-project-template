---
name: brain-agenda-brief
description: >
  Answer "what is on the list for this week's X?" for any recurring meeting. Reads the series'
  open agenda items, its standing agenda, its open actions and the loose ends from recent notes,
  and proposes an agenda. Use when someone prepares a meeting or asks what still needs
  discussing with a named person or group.
---

# Agenda brief

Prepares one occurrence of one recurring meeting. Read only, unless the person asks for the agenda to be written into the next note.

The answer comes out of the files. If nothing is open, say so. A brief that invents plausible topics is worse than a short one.

## Inputs

| Input | Where from |
|---|---|
| Which meeting, which date | The person. Default: the next occurrence |
| The series | `operations/meetings/<slug>/series.md` |
| Open items | `operations/meetings/<slug>/agenda.md` |
| Loose ends | The last two or three dated notes in that folder |
| Open actions | Rows in `operations/actions.md` with status Open whose Belongs to is this series, or whose Action links a note in this folder |
| Which series exist | `operations/meetings/README.md` |

Load nothing else. Read `decisions.md` only for a decision an item names, and then only that row.

## Steps

1. **Resolve the meeting.** Match the words to a slug in the registry. No match: say which series exist and stop. Never guess between two.
2. **Gather four piles, in order.** Standing agenda. Open items (Open or Scheduled), with how long each has been open. Open actions, past due first, with owner and due date. Open questions from recent notes that nobody picked up. An item in two piles is reported once, in the higher pile.
3. **Propose.** Carried and overdue first, with how long they have been sitting. Then the other open items, newest first, each with who raised it, when, and what is asked of the room. Then the standing agenda as the frame. Then what is not ready: items without owner or answer, to chase before the meeting. If `series.md` gives a duration, say how many fit and which you would hold over, as a judgement. Attribute every item to its file.
4. **Offer, do not write.** Output goes to the person in chat. A file only on request: a pre-filled note from `_template-note.md` in the series folder, with the proposed agenda under Notes. Nothing in `agenda.md` changes when a meeting is prepared.

## Do not

- Add a topic that is not in a file. A gap is a question.
- Merge two related items. Say they are related, keep both.
- Pull in items from another series.
- Report on how a person is doing.
