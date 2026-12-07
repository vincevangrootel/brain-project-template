---
name: tell
description: Leaves a notice in the {{REPO_NAME}} brain for one owner, several, or all. Use for /{{COMMAND_PREFIX}}:tell followed by a name and a message, or when the user says tell Alex, let Alex know, notify Alex. The text is shown to the user before it is sent.
argument-hint: "<name> <message>"
---

# /{{COMMAND_PREFIX}}:tell

`/{{COMMAND_PREFIX}}:tell <name> <message>`. A notice for one owner, several (`alex, sam`) or `all`. You see the text before it is sent.

Work in the {{REPO_NAME}} folder: the connected folder, or the repo root. Every git command goes through `_tools/agent-git.sh`. Plain git skips the credentials, the notices and the conflict handling. A chat that changes files has its own worktree, `_wt/<topic-slug>/`, made with `open`. Run every command for that work from inside it. The rules live in `_config/git-workflow.md`, What you say. That file wins if it and this one disagree.

## Needs

| What | If missing |
|---|---|
| `_tools/agent-git.sh` in the repo | **Hard blocker**. Read `_config/agent-access.md` |
| An owner file in `_config/owners/` for each recipient | Say the name is unknown. `_tools/agent-git.sh recipients` lists them |

Read `skills/brain/brain-commands/references/tell.md` once per session, then follow it.
