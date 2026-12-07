# Owners

What is personal to each team member: accounts, machines, personal tools, scheduled tasks. Rules and skills are shared and live elsewhere. This folder says who runs what.

| File | Owner |
|---|---|
| {{OWNER_ROWS}} | |

`owner-template.md`, `owner-template.env` and `meeting-capture-task-template.md` are templates, not owners.

## The file name is the name

Each owner has two files named after their branch prefix, the first name in lower case: `alex.md` and `alex.env`. That name is used everywhere a person is addressed:

- Branches: `alex/<topic>`.
- Notices: `to: alex`. `_tools/agent-git.sh recipients` lists every name.
- Commands: `/{{COMMAND_PREFIX}}:tell alex ...`.

A new owner copies both templates, fills them in, and adds a row above. That is all it takes to be reachable.

| File | Holds | Tracked |
|---|---|---|
| `<name>.env` | Public git identity only: name, no-reply address, branch prefix. Copied to `_local/owner.env` by `init` | Yes. Never a token |
| `<name>.md` | Accounts, machines, personal tools, scheduled tasks, the assistant log | Yes |

## Rules

- Rules never say "the other owner". They name a role, a person or `all`, so they still read correctly when the team grows.
- The brain works without any personal tool. What a personal tool holds stays personal until its owner puts it in the repo.
- A group action lives in `operations/actions.md`. A personal to-do points at it, and the register row may point back.
- The owner file says, per personal tool, what an assistant may do with it: read only, or also write.
- A scheduled task belongs to one owner. It runs in that owner's assistant account, with their credentials, and commits as them. The owner file lists each task: name, schedule, what it does.
- A shared rule changes in the repo first, then in each owner's tasks and setup. A notice tells `all`.
- A meeting recorded by two owners gets one record. Rule: `operations/meetings/README.md`.
