---
name: actions
description: Prints the open actions of the {{REPO_NAME}} brain, sorted for review, and walks through them with the word review. Use for /{{COMMAND_PREFIX}}:actions, /{{COMMAND_PREFIX}}:actions review, or when the user says open actions, what is open, review the actions. Accepts mine, a name, what it belongs to, overdue or all.
argument-hint: "[mine | name | belongs-to | overdue | all | review]"
---

# /{{COMMAND_PREFIX}}:actions

The open actions, yours and the others'. Narrow or widen it: `mine`, a name, what it belongs to (a client, engagement, series or workstream slug), `overdue`, `all`.

`/{{COMMAND_PREFIX}}:actions review` prints the same list, then walks through it, five at a time. The register is updated from your answers and committed with one small commit.

Work in the {{REPO_NAME}} folder: the connected folder, or the repo root. Every git command goes through `_tools/agent-git.sh`. Plain git skips the credentials, the notices and the conflict handling. A chat that changes files has its own worktree, `_wt/<topic-slug>/`, made with `open`. Run every command for that work from inside it. The rules live in `_config/git-workflow.md`, What you say. That file wins if it and this one disagree.

## Needs

| What | If missing |
|---|---|
| Python 3.8 or newer | **Hard blocker** |

Read `skills/brain/brain-commands/references/views.md`, section Actions, once per session, then follow it.
