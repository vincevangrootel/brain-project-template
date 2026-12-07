# Meeting note: reference

Companion to [SKILL.md](SKILL.md).

## Front matter rules

- A note made from a recording carries the recorder's meeting ID: `recording-id: <id>`. A scheduled capture run searches the whole repo for that ID to know the meeting is captured. The same line goes on any record made from that recording, also outside `operations/meetings/`. One meeting, one record.
- Two recordings of one meeting: one list on the same line, `recording-id: [<id-1>, <id-2>]`. Never a second `recording-id:` line.
- Free text values (meeting, attendees, source, name, cadence) go in double quotes, as the template shows. A colon inside an unquoted value, such as "Sam (notes: day two)" or "10:00", breaks the front matter. A double quote inside the value becomes `\"`.
