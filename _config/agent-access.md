# Assistant access to git

How an assistant pushes to this repo on a person's behalf. One convention for every owner and every assistant. If an assistant cannot push, one of the pieces below is missing. Read this file, including the table at the end, before saying you cannot push.

## Where the credentials live

```
_local/                  per machine, gitignored, never committed
├── owner.env            who the assistant commits as
└── credentials          https://<handle>:<token>@github.com
_config/owners/<name>.env   public identity only: name, no-reply address, branch prefix
_tools/agent-git.sh      the wrapper, same for everyone
_tools/agent-cred.sh     read-only credential helper
```

`_local/`, never `.git/` and never a tracked file. `.git/` is on the do-not-explore list, so a later session cannot find a token hidden there. `_local/` is named here, and this file is in the route table.

The wrapper copies `_config/owners/<name>.env` to `_local/owner.env` on first use (`init <name>`).

## Two modes

| Mode | When | Credentials |
|---|---|---|
| Token | A machine with the repo on disk | `_local/credentials`, one line |
| Session | A cloud session that already has the person's login to the hosting provider | None. No `_local/credentials` file. The wrapper uses the session's login |

A `_local/credentials` file switches the wrapper to token mode. Never write a token into a cloud clone.

## The shape of the credentials file

One line, nothing else:

```
https://<handle>:<token>@github.com
```

The helper matches the whole line, `@github.com` included. Without that suffix the helper matches nothing and git falls back to a username prompt. The error looks like an expired token. It is not: append the suffix, do not rotate. Write the file with the `printf` below, which cannot lose the suffix, never by hand in an editor.

Never read, print or echo this file. Diagnose it by shape only: byte count, number of `@` characters, and whether the line ends in `@github.com`. Whatever an assistant reads lands in a transcript.

```bash
wc -c < _local/credentials
tr -cd '@' < _local/credentials | wc -c
grep -c '@github\.com$' _local/credentials    # must print 1
```

## Which token

Depends on whether you own the repository or are a collaborator on it.

| Who | Token | Scope |
|---|---|---|
| The account that owns the repository | Fine-grained | This repository only. Contents: read and write |
| A collaborator | Classic | `repo` |

A fine-grained token only reaches repositories owned by the account that made it. A collaborator's fine-grained token authenticates and then gets 404 on push. That is the symptom, not a permission to keep debugging. Moving the repository into an organisation lets everyone use fine-grained tokens.

Give every token the same fixed expiry date, so they roll over together, and set a reminder two weeks before.

## Set it up once per machine

1. Create the token your row allows.
2. Write it without printing it. Mac: `pbpaste`. Windows Git Bash: `cat /dev/clipboard`.
   ```bash
   printf 'https://YOUR_HANDLE:%s@github.com\n' "$(pbpaste)" > _local/credentials
   chmod 600 _local/credentials
   ```
3. `_tools/agent-git.sh init <your-name>`. It writes `_local/owner.env` from your owner `.env` file.
4. `_tools/agent-git.sh check`. It prints the identity and `auth: ok`, never the token.

## Rules that are not negotiable

- Never run `git config` inside the repo. The wrapper sets identity per call.
- Never use the `store` credential helper. It writes session credentials back into the file and corrupts it. `agent-cred.sh` answers `get` only.
- Commits use the hosting provider's no-reply address. A private address is rejected.
- Never read, print or echo the credentials file. Pipe the token, never display it.
- The wrapper quotes every path. A repo path with a space otherwise breaks the credential helper.
- Never force-push `main`.
- Rotate on expiry: redo step 2. Nothing else changes.

## Assistant environments

Some environments allow clone and fetch but block push from their shell. `_config/assistants/<assistant>.md`, Push path, records what works per assistant. The fallback is always the same: the person opens a terminal in the worktree folder and runs `_tools/agent-git.sh finish`, or `save`.

- An assistant session that will commit needs permission to delete files in the repo folder, because git removes its own lock files on every commit. Request it at the start of the session, not after git fails.
- Work in the folder the person connected. Do not copy the repo elsewhere and edit the copy: you end up with two copies and push the older one.
- An unattended run that moves credentials off a machine and then makes a network git call can be blocked as data leaving the machine. Prefer session mode for scheduled runs. A run that was blocked stays blocked: never retry it another way. Run it attended.

## When it goes wrong

| Symptom | Cause | Fix |
|---|---|---|
| `could not read Username for 'https://github.com'` | Plain `git`, not the wrapper | `_tools/agent-git.sh git ...` |
| The same, and `check` says `auth: FAILED`, with a correct handle and a fresh token | The credentials line lacks `@github.com` | Append the suffix. Do not rotate |
| The same, after rewriting the file | Written by hand or in an editor | Rewrite with the `printf`, then the `grep -c` must print `1` |
| `auth: FAILED` | Token expired or wrong handle | Redo step 2 |
| `check` passes, then 404 on push | A collaborator's fine-grained token | See Which token |
| Push rejected, GH007 | Commit email is not the no-reply address | Fix `OWNER_EMAIL`, amend the commit |
| The credentials file stopped working after a session | Something used the `store` helper | Redo step 2. Find what bypassed the wrapper |
| CONFLICT block, exit code 3 | `main` changed the same lines | Show the user. Resolve together, `continue`, or `abort`. `git-workflow.md`, Conflicts |
| `A CONFLICT is open in this folder` | An earlier `save` or `finish` stopped | `git diff` there, show the user, `continue` or `abort` |
| `fatal: not a git repository` inside `_wt/...` | The worktree link holds another session's path | Run any wrapper command once, such as `check` |
| Files change under a chat, or a branch switches by itself | Two chats in the main checkout | One worktree per chat: `open` |
| `.git/index.lock` or another `.lock` exists, git hangs or says File exists | A git process died, or the session had no delete permission | Check nothing is running, then delete the lock |
| `agent-cred.sh: not found` on a path with a space | An old wrapper that does not quote the path | Pull `main` |
| 403 on `save` or `finish`, "Push rejected, main moved" twice | The environment blocks push from its shell. `main` did not move | Do not retry. Use the push path in `_config/assistants/`. Else the person runs `finish` in a terminal |
| `is not a working tree` and `Could not remove _wt/...` after `finish` from a terminal | The worktree was made in another environment | Nothing. The work is on `main`. The next `sync` removes the leftover |
| `Missing _local/owner.env` in a fresh clone | `_local/` is never in git | `_tools/agent-git.sh init <your-name>` |
| `auth: FAILED` in session mode | The session has no push access to this repository | Give the session push access, or reconnect the hosting provider in the assistant's settings |
| Clone or push denied as data leaving the machine, in an unattended run | Credentials staged, then a network git call | Not a fault to fix. Run it attended |
| The assistant says it cannot push and offers a script | It never read this file | Point it here |
