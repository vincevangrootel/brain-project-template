---
name: push
description: Lands finished work on main in the {{REPO_NAME}} brain. Runs only when the user types /{{COMMAND_PREFIX}}:push, never from a sentence. When several branches wait, it asks which. A conflict is shown and resolved in this chat.
disable-model-invocation: true
---

# /{{COMMAND_PREFIX}}:push

Lands finished work on `main`.

Typing the command is the approval. Do not ask "are you sure". A run ends in one of three ways: the work is on `main` and pushed, a conflict is shown to the user, or there was nothing to push.

Work in the {{REPO_NAME}} folder: the connected folder, or the repo root. Every git command goes through `_tools/agent-git.sh`. Plain git skips the credentials, the notices and the conflict handling. A chat that changes files has its own worktree, `_wt/<topic-slug>/`, made with `open`. Run every command for that work from inside it. The rules live in `_config/git-workflow.md`, What you say. That file wins if it and this one disagree.

## Needs

| What | If missing |
|---|---|
| `_tools/agent-git.sh` in the repo | **Hard blocker**. Read `_config/agent-access.md` |

## Steps

1. `_tools/agent-git.sh check`. Show any NOTICE first.
2. Find what waits. This chat opened a worktree: that one. Otherwise `_tools/agent-git.sh list`. Nothing waiting and nothing uncommitted: say "Nothing to push" and stop.
3. No worktree of this chat and more than one waiting: list them, one line each, and ask which. A worktree another chat may still use: say so before landing it.
4. Uncommitted changes that belong to this work: commit them, message per `_config/conventions.md`.
5. Tell the user in one or two lines what goes onto `main`. Then, from inside the worktree, `save`, then `finish`.
6. A CONFLICT block (exit code 3): stop everything else. Show the user, per file, what `main` has, what this branch has, and who changed it on `main`. Propose a resolution and let the user pick. Another owner's text is theirs to defend. Once the user decides: edit the files, remove the markers, `continue`. Not now: `abort`, and say the work is still on its branch.
7. Done: say which commit is now on `main` and that the worktree is removed.

Already on `main` with a committed small change: `save` pushes it. Same report.

The push is blocked by the environment (403, then "Push rejected, main moved" twice): stop, do not retry. Give the commit, branch and folder, and the push path from `_config/assistants/`. Else the user runs `_tools/agent-git.sh finish` in a terminal in that folder.

Words like "done" or "ship it" never run this skill. Answer: "Type /{{COMMAND_PREFIX}}:push to land it on main."
