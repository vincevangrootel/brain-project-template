---
name: brain-meeting-capture
description: >
  Process one owner's recent recorded meetings into the brain, unattended: find the meetings that
  belong here, skip the ones already captured, write a note per meeting with the meeting-note
  skill, one branch per meeting. Run by a scheduled task after it has set up repo access.
---

# Meeting capture

Every meeting an owner recorded that belongs to this brain gets processed: a note, its actions, decisions and agenda items in the registers, links to what it touches. The scheduled task sets up access and hands over to this file. All rules for the work live here, so a change is one commit and every owner's task follows it on its next run. The task text: `_config/owners/meeting-capture-task-template.md`.

Never share this skill outside the repo. It reads personal recordings.

## Needs

| What | If missing |
|---|---|
| `skills/brain/brain-meeting-note/` | **Hard blocker**. This skill does not write notes on its own |
| The owner's meeting recorder, connected in their assistant | Report "Recorder not connected" and stop |

## Inputs

| Input | From |
|---|---|
| Owner | The task text, as a slug |
| Owner details, recorder, what the assistant may do with it | `_config/owners/<owner>.md` |

## Rules for the run

- Unattended. Output is one branch per meeting, saved. Never `finish`, never push to `main`. The owner lands branches with `/{{COMMAND_PREFIX}}:push`.
- Never write to another system: no tracker items, no email, no messages. Suggestions go in the report.
- Every git command through `_tools/agent-git.sh`. Credential rules: `_config/agent-access.md`.
- A recorder's AI summary is a claim, not evidence. Never paste a transcript.

## Steps

1. **Find candidates.** The owner's recorded meetings of the last 3 days that have ended and have notes or a transcript. Skip meetings the recorder marks private: do not open them, do not name them in the report, count them. Keep only meetings that belong to this brain: a series in `operations/meetings/README.md`, or people in `knowledge/people/` on this brain's work. Nothing left: report "No new meetings" and stop without a notification.
2. **Deduplicate.** The recording ID anywhere on `main` (`grep -rl "<id>" . --include=*.md --exclude-dir=.git`), or on an unlanded branch (`_tools/agent-git.sh git grep -l "<id>" <ref> -- "*.md"` per remote ref): drop it. A record of the same meeting by another owner: do not write a second note. On a branch, add this ID to that record's `recording-id` list, and only what is clearly missing to the registers. Report it as merged.
3. **Process each meeting.** Read `IDENTITY.md`, `CONTEXT.md`, `_config/voice.md`, `operations/meetings/README.md` and `skills/brain/brain-meeting-note/SKILL.md`. Follow that skill exactly, with `source` set to the recorder and `recording-id: <id>`.
4. **One branch per meeting.** `sync`, then `start operations-<slug>-<YYYY-MM-DD>` in the run's own clone, write, commit `operations: <meeting> <date>`, `save`. Two branches that take the same next number: say so in the report. A meeting whose series, date or relevance is unclear: do not write it, list it.
5. **Report.** Short, for an owner who did not see the run. Per meeting: the branch, new actions per owner, actions closed, decisions, agenda items, what could not be determined. Then skipped and merged meetings. End with: "To land a branch: open a session and type /{{COMMAND_PREFIX}}:push." Notify only when a branch was saved, a meeting needs the owner's call, or the run failed.
