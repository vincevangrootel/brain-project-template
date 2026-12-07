---
type: Design
title: "Lessons built into this brain"
description: "Rules learned from running a shared brain, each with its reason. The operational ones are also written where they apply."
tags: [design, lessons]
---

# Lessons

Each lesson is a rule and its reason. Where it applies is named after it. Add a lesson when a mistake costs time twice, in the same commit as the fix.

## Git access for assistants

| Rule | Reason | Also in |
|---|---|---|
| Credentials live in the gitignored `_local/`, never in `.git/` or a tracked file | A later session cannot find a token hidden in `.git/`, which is on the do-not-explore list | `_config/agent-access.md` |
| The credentials file is one line ending in `@github.com`. A broken file is repaired by appending the suffix, not by rotating | Without the suffix the helper matches nothing, and the error wrongly suggests an expired token | `_config/agent-access.md` |
| Never read, print or echo the credentials file. Diagnose it by shape: byte count, number of `@`, the ending | Whatever an assistant reads lands in a transcript | `_config/agent-access.md` |
| Never use the `store` credential helper | It writes session credentials back into the file and corrupts it | `_config/agent-access.md` |
| Never run `git config` inside the repo | The wrapper sets identity per call. A repo config leaks into the person's own terminal | `_config/agent-access.md` |
| Commits use the hosting provider's no-reply address | A private address is rejected on push | `_config/agent-access.md` |
| Each owner has a tracked file with public git identity only, copied to `_local/` on first use | A fresh clone or cloud session can start without anyone typing the identity again | `_config/owners/README.md` |
| The wrapper quotes every path | A repo path with a space breaks the credential helper | `_tools/agent-git.sh` |
| `_config/assistants/` records the push path per assistant. The fallback is the person's terminal | Some environments allow clone and fetch but block push from their shell | `_config/assistants/` |
| A session that will commit asks for delete permission on the repo folder at the start | Git removes its own lock files. Without the permission they stay behind and block git everywhere | `_config/agent-access.md` |
| A stale `.git/index.lock`: check nothing is running, then delete it | It means a git process died or a session lacked delete permission | `_config/agent-access.md` |
| `_config/agent-access.md` ends with a symptom, cause and fix table, read before saying "cannot push" | The same failures recur. An assistant that never read the table improvises a script | `_config/agent-access.md` |
| Never force-push `main` | Others build on it | `_config/git-workflow.md` |
| A collaborator uses a classic token, the repository owner a fine-grained one | A collaborator's fine-grained token authenticates and then gets 404 | `_config/agent-access.md` |
| An unattended run does not move credentials off a machine before a network git call | Such a run can be blocked as data leaving the machine, and stays blocked | `_config/agent-access.md` |

## Working together

| Rule | Reason | Also in |
|---|---|---|
| One worktree per chat | Two chats in one checkout switch files under each other | `_config/git-workflow.md` |
| Shared registers get small commits on `main`, or one chat at a time | Worktrees do not stop two chats changing the same lines | `_config/git-workflow.md` |
| Landing on `main` runs only when the person types the command. "Done" gets the answer "type the command" | Landing is the one step that is hard to undo | `_config/git-workflow.md` |
| Rules name a role, a person or `all`, never "the other owner" | Rules must still read correctly when the team grows | `_config/owners/README.md` |
| When owners disagree, both positions go in the file | An assistant that picks a winner takes a decision that was not its own | `_config/expectations.md` |
| A rule changes in the repo first, then in each person's setup, announced with a notice | Otherwise two people quietly run two different assistants | `_config/notices/README.md` |
| Pull requests are optional and off by default | In a small team they held work up more often than they caught anything | `_config/git-workflow.md` |
| A manual step that keeps returning in notices becomes a setup or onboarding step | A notice reaches the people there now, not the next person | `_config/onboarding.md` |
| Every person on the same assistant uses the same project definition | Otherwise two people get two different assistants without noticing | `_config/assistants/` |

## Content

| Rule | Reason | Also in |
|---|---|---|
| Stage contracts name the knowledge files they depend on | Otherwise knowledge reaches an assistant only through instructions pasted elsewhere | `stages/*/CONTEXT.md` |
| Keep stages for one-off deliverables. Recurring work goes through skills | Generic stages see little use. Recurring work has a fixed recipe | `IDENTITY.md` |
| Skills live only in the repo. The command plugin is the one exception | A copy in a personal account goes stale and is picked before the repo version | `skills/README.md` |
| A skill's folder name repeats its topic | Tools flatten skills into one list, so the name must be unique on its own | `skills/README.md` |
| Never a bare number: an action, agenda item or decision gets a short description | Two days later nobody remembers what the number was | `_config/voice.md` |
| A design reached in a meeting does not live in the meeting note. The note links to where it landed | A note is history, not a place to look things up | `operations/meetings/README.md` |
| A recorded meeting carries the recorder's meeting ID in its front matter. Two recordings of one meeting: one note with both IDs | A scheduled run searches for the ID so it does not capture a meeting twice | `operations/meetings/README.md` |
| Free text in front matter goes in double quotes | An unquoted colon breaks it | `_config/conventions.md` |
| `_assets/` holds only small files a skill reads by exact path. Everything else goes to the file store | Git keeps every binary in every clone forever | `_assets/README.md` |
| No links into a file store that differ per user | They break for everyone else and when a file moves | `_config/files.md` |
| `now.md` is read at session start and updated at session end, or it is not kept | A stale current-state file is worse than none | `operations/now.md` |
| A correction changes the source file, at the latest at the third repeat | Fixing the output fixes one run. Fixing the rule fixes every run | `operations/corrections.md` |
| Registers have an archive rule from day one | An unbounded register becomes too large to load and to review | `operations/README.md` |
| Which file each assistant reads is verified against current documentation, with the date | It changes over time, and an assumption fails silently | `_config/assistants/` |
