---
name: ack
description: Acknowledges a notice in the {{REPO_NAME}} brain once the user has done what it asks, so it stops showing on every machine. Use for /{{COMMAND_PREFIX}}:ack, or when the user says done with that notice, I did it, acknowledge it.
argument-hint: "[notice id]"
---

# /{{COMMAND_PREFIX}}:ack

Acknowledges a notice. Without an id: the notices shown to you this session, one at a time.

Work in the {{REPO_NAME}} folder: the connected folder, or the repo root. Every git command goes through `_tools/agent-git.sh`. Plain git skips the credentials, the notices and the conflict handling. A chat that changes files has its own worktree, `_wt/<topic-slug>/`, made with `open`. Run every command for that work from inside it. The rules live in `_config/git-workflow.md`, What you say. That file wins if it and this one disagree.

## Needs

| What | If missing |
|---|---|
| `_tools/agent-git.sh` in the repo | **Hard blocker**. Read `_config/agent-access.md` |

## Steps

1. `_tools/agent-git.sh check`. It prints every unacknowledged NOTICE for this user.
2. An id given: that notice. None: list the open notices, one line each (id and topic), and ask which.
3. Ask whether the steps in it are done. Run `ack` only on the user's yes. A notice that asks for no action needs only the yes.
4. `_tools/agent-git.sh ack <notice-id>`, from the main checkout. It commits the id to `_config/notices/seen/<name>.txt` on `main` and pushes.
5. Say it is acknowledged and no longer shows, on any machine.

Never acknowledge a notice the user did not confirm, and never one addressed to someone else.
