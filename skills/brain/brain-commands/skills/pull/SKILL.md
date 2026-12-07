---
name: pull
description: Gets the latest main in the {{REPO_NAME}} brain mid-session and shows notices for the user. Use for /{{COMMAND_PREFIX}}:pull, or when the user says get the latest, update from main.
---

# /{{COMMAND_PREFIX}}:pull

Gets the latest `main` and shows the notices addressed to you.

Work in the {{REPO_NAME}} folder: the connected folder, or the repo root. Every git command goes through `_tools/agent-git.sh`. Plain git skips the credentials, the notices and the conflict handling. A chat that changes files has its own worktree, `_wt/<topic-slug>/`, made with `open`. Run every command for that work from inside it. The rules live in `_config/git-workflow.md`, What you say. That file wins if it and this one disagree.

## Needs

| What | If missing |
|---|---|
| `_tools/agent-git.sh` in the repo | **Hard blocker**. Read `_config/agent-access.md` |

## Steps

1. `_tools/agent-git.sh sync`, from this chat's worktree if it has one. Show any NOTICE first. It updates the main checkout and says how far this worktree is behind. The worktree takes in `main` at `finish`.
2. Report in two or three lines: what came in (commit subjects, newest first), and whether a branch of yours still waits for `/{{COMMAND_PREFIX}}:push`.
