---
name: week
description: Prints the week overview for the {{REPO_NAME}} brain, with meetings and their open agenda items, actions overdue and due, and what needs a call. Use for /{{COMMAND_PREFIX}}:week, or when the user says week overview, my week, how does my week look. Accepts next, a week number or a date.
argument-hint: "[next | week number | date]"
---

# /{{COMMAND_PREFIX}}:week

The week overview, Monday to Friday. `/{{COMMAND_PREFIX}}:week next`, `/{{COMMAND_PREFIX}}:week 12` or a date for another week.

Work in the {{REPO_NAME}} folder: the connected folder, or the repo root. Every git command goes through `_tools/agent-git.sh`. Plain git skips the credentials, the notices and the conflict handling. A chat that changes files has its own worktree, `_wt/<topic-slug>/`, made with `open`. Run every command for that work from inside it. The rules live in `_config/git-workflow.md`, What you say. That file wins if it and this one disagree.

## Needs

| What | If missing |
|---|---|
| Python 3.8 or newer | **Hard blocker** |

Read `skills/brain/brain-commands/references/views.md`, section Week, once per session, then follow it.
