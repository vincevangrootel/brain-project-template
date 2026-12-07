# Notices

A notice tells one owner, several or `all` something they must know or do once. The wrapper shows it at the start of every session of that person until they acknowledge it. It is how a change made in one session reaches the others without a meeting.

## When to write one

- Someone must act once by hand: update a project definition, reinstall the plugin, set up a task.
- A rule changed and their next session will work with it.
- Not for news that needs no action. That goes in the commit message, and `/{{COMMAND_PREFIX}}:changes` finds it.

A step that keeps coming back in notices belongs in `_config/onboarding.md` or `SETUP.md` instead.

## How

`/{{COMMAND_PREFIX}}:tell <name> <message>`, or "tell Alex ...". The assistant writes the file, shows it, commits it on `main` and saves.

File: `_config/notices/YYYY-MM-DD-topic-slug.md`.

```
---
to: alex
from: sam
date: 2026-03-02
---
What changed, in two or three lines.

What to do, as numbered steps. Only what the reader does.

Done? /{{COMMAND_PREFIX}}:ack YYYY-MM-DD-topic-slug
```

| Field | Values |
|---|---|
| `to` | One or more owner names, comma separated, or `all`. No `to` means all |
| `from` | Who asked for it |
| `date` | The day it was written |

## Who can receive a notice

Every owner with a file in `_config/owners/`. The file name is the name: `alex.md` means `to: alex`. `_tools/agent-git.sh recipients` prints the list. An unknown name is a question to the sender, never a notice nobody sees.

## Acknowledging

`/{{COMMAND_PREFIX}}:ack <notice-id>`, or `_tools/agent-git.sh ack <notice-id>`. The assistant runs it only after the reader confirms it is done. The id goes into `_config/notices/seen/<name>.txt` on `main`, so one ack counts on every machine and session of that person.

## Rules

- One notice, one topic.
- Never delete a notice. It is the record that the ask was made.
- Update an unacknowledged notice rather than stacking a second one on the same topic.
