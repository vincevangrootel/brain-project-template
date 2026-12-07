---
name: changes
description: Summarises what changed in the {{REPO_NAME}} brain since the user's last session, by area, then branches not yet landed and notices. Use for /{{COMMAND_PREFIX}}:changes, or when the user says what changed, what's new, catch me up, updates. A period can follow, for example since Monday.
argument-hint: "[period, for example since Monday]"
---

# /{{COMMAND_PREFIX}}:changes

What changed in the repo since your last session. A period can follow: `/{{COMMAND_PREFIX}}:changes since Monday`.

Work in the {{REPO_NAME}} folder: the connected folder, or the repo root. Every git command goes through `_tools/agent-git.sh`. Plain git skips the credentials, the notices and the conflict handling. A chat that changes files has its own worktree, `_wt/<topic-slug>/`, made with `open`. Run every command for that work from inside it. The rules live in `_config/git-workflow.md`, What you say. That file wins if it and this one disagree.

## Needs

| What | If missing |
|---|---|
| `_tools/agent-git.sh` in the repo | **Hard blocker**. Read `_config/agent-access.md` |

Read `skills/brain/brain-commands/references/changes.md` once per session, then follow it.
