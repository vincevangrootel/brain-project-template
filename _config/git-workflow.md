# Git workflow

How people and assistants change this repo. Branches hold work in progress. Finished work lands on `main`. No pull requests by default: in a small team they held work up more often than they caught anything. Teammates read changes in the commit history.

## The loop

1. Pull `main` before you start.
2. Work in progress goes on a branch `<owner>/<topic-slug>`, for example `alex/spring-offsite-brief`. An assistant chat gets its own worktree, `_wt/<topic-slug>/`. Commit as often as you like and save the branch to the remote.
3. Finished: land the branch on `main` and push. The branch is deleted.
4. A small change done in one go, such as a register row or a typo, goes on `main` directly.
5. A conflict is shown to the user in the chat that hit it. The assistant never picks a side.

Land a branch only when the person says the work is final. Until then it stays on its branch.

## The wrapper

Assistants use `_tools/agent-git.sh`. It sets the identity per call, uses the credentials in `_local/`, shows notices and handles conflicts.

| Step | Command |
|---|---|
| Is the setup usable | `check` |
| Latest `main` in the main checkout | `sync` |
| Start work in progress | `open <topic-slug>`, then work only in `_wt/<topic-slug>/` |
| Commit | `git add <files>`, then `git commit -m "..."` through the wrapper |
| Save the branch to the remote | `save` |
| Land it on `main` | `finish` |
| What is open | `list` |
| After a conflict the user resolved | `continue` |
| After a conflict, back to before | `abort` |
| Acknowledge a notice | `ack <notice-id>` |
| Who can receive a notice | `recipients` |
| Remove leftovers of landed worktrees | `clean` |

Commit, `save` and `finish` run from inside the worktree. `finish` rebases the branch on the latest `main`, pushes `main`, and deletes the branch and its worktree.

## What you say

Commands for people. The plugin is named after this brain, so the prefix tells you which brain you are in.

| Command | What the assistant does |
|---|---|
| `/{{COMMAND_PREFIX}}:pull` | `sync`: the latest `main` and any notices for you. Every session already does this at its start |
| `/{{COMMAND_PREFIX}}:push` | Commit what is done, `save`, then `finish` from this chat's worktree. One or two lines first on what goes in. Several branches waiting and none in this chat: it asks which |
| `/{{COMMAND_PREFIX}}:changes [period]` | What changed since your last session, by area, then branches not yet landed and notices for you |
| `/{{COMMAND_PREFIX}}:tell <name> <message>` | A notice for one owner, several, or `all`. You see it before it is sent |
| `/{{COMMAND_PREFIX}}:ack [notice]` | Acknowledges a notice you have acted on |
| `/{{COMMAND_PREFIX}}:week [which]` | The week overview: meetings with open items, actions overdue and due, what needs a call |
| `/{{COMMAND_PREFIX}}:review [which]` | The weekly review: next week's calendar against the meeting series, your open actions, then the week overview |
| `/{{COMMAND_PREFIX}}:actions [filter]` | The open actions. `review` walks through them and updates the register |
| `/{{COMMAND_PREFIX}}:help` | Every command with examples |

Every command also works without the plugin: as the wrapper call above, or as a spoken form below.

### Spoken forms

| Command | Also means the same |
|---|---|
| push | None. Landing is hard to undo, so it runs only when typed. "Done" or "ship it" gets the answer: "Type /{{COMMAND_PREFIX}}:push to land it" |
| pull | get the latest, update from main |
| changes | what changed, what's new, catch me up, updates |
| tell | tell Alex, let Alex know, notify Alex (any owner's name) |
| ack | done with that notice, I did it |
| week | week overview, my week, how does my week look |
| review | weekly review, prep next week, what should I focus on |
| actions | open actions, what is open, review the actions |
| help | what can you do here, show the commands |

{{SPOKEN_FORMS_OTHER_LANGUAGE}}

- A word that can mean two things gets a question, not an action.
- A spoken form counts only when it is said to the assistant as an instruction, not inside a dictated note.

### Without a command

| Moment | What the assistant does |
|---|---|
| Start of a session that touches the repo | Delete permission where the environment needs it, then `check`, then `sync`. Notices first |
| Start of work that changes files | `open <topic-slug>`. From then on this chat works in `_wt/<topic-slug>/` |
| Each finished change | Commit on the branch and `save` |
| A small change done in one go | Commit on `main` in the main checkout and `save` at once, then say so |
| End of the session | Update `operations/now.md` and the owner file log, in the same commit as the work |

## Several chats at once

The main checkout is one folder. Two chats that switch branches in it switch the files under each other. So each chat that changes files gets its own worktree.

| Rule | Why |
|---|---|
| A chat that will change files runs `open` first and works only in its worktree | Its edits and branch cannot touch another chat's |
| The main checkout stays on `main`. Small direct commits happen there and are pushed at once | It is what every chat reads from |
| One topic, one worktree, one chat | Two chats in one worktree is the same problem again |
| `finish` removes the worktree. `list` shows what is open. `clean` removes leftovers | No stale folders |

Worktrees do not stop two chats from changing the same lines. Keep shared registers to small commits on `main`, or to one chat at a time.

## Conflicts

1. `save` on `main` or `finish` stops with a CONFLICT block, exit code 3: the folder, the files, who changed them on `main`, both versions. Nothing is on `main` yet.
2. The assistant shows the block to the user before anything else. It never picks a side, never runs `abort` without asking, never moves on with a conflict open.
3. The user decides per conflict. Another owner's text: ask them first.
4. The assistant edits the files to the agreed text and runs `continue`. It refuses while markers are left.
5. Not now: `abort`. Nothing landed. The work stays on its branch.

## Keeping each other informed

- The commit message says what changed.
- Something a teammate must act on once: a notice, `_config/notices/README.md`.
- A rule change: made in the repo first, then in each person's own setup, announced with a notice to `all`.
- Unsure whether a change is right: leave it on its branch and ask before `finish`.

## Pull requests

Off by default. A brain may switch them on in `_config/conventions.md` when the team grows or work needs review. Then the loop above ends with a pull request instead of `finish`.

## When it goes wrong

The table at the end of `agent-access.md`. Never force-push `main`. Pushed a secret or personal data: tell `all` at once and rotate the secret. Deleting the commit is not enough.
