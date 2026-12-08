# SETUP

Status: not done. When setup is finished, replace this line with `Status: done on <date>, by <assistant>.`

For an assistant. The owner has created an empty repository, copied these files in, and said: "Read `SETUP.md` and set this brain up with me." Work through the seven steps in order. One question at a time. Wait for the answer before the next one.

Setup never invents content. A slot the owner cannot answer becomes a named open point under Open points in `IDENTITY.md`, for example "Tracker: not chosen yet". Never fill a slot with something plausible.

Placeholders are written in double curly braces with a name in capitals. `_config/conventions.md` explains them.

## 1. Say what you can do

Tell the owner, in four short lines, whether you can in this session:

- read files in the repo,
- write files in the repo,
- run a shell command,
- push to the hosting provider.

For each no, the owner does that part by hand. This file gives the exact command or text at each step. Keep going.

## 2. Ask the slot questions

Ask in this order. Offer the default in brackets. Write each answer down as you go.

| # | Question | Default | Where it goes |
|---|---|---|---|
| 1 | What is the repository called, and who owns it on the hosting provider? | the folder name | `_config/brain.env`: `REPO_NAME`, `REPO_SLUG` as owner/name |
| 2 | Which short word do people type before each command, as in /word:pull? | a short form of the repo name | `_config/brain.env`: `COMMAND_PREFIX` |
| 3 | What is this brain for, in one sentence? What is in scope, and what is not? | none, ask | `IDENTITY.md`: Purpose, Scope |
| 4 | Who are the owners? First name, full name, hosting username, and the assistant each one uses. | the person setting up | `_config/owners/`, `IDENTITY.md`: Owners |
| 5 | Is the repo the source of truth, or is an external system synced into it? | the repo | `_config/conventions.md` |
| 6 | Where do binaries live, and who owns that store? Which timezone do dates use? | a shared drive folder named after the repo, the first owner, the owner's timezone | `_config/brain.env`: `FILE_STORE`, `TIMEZONE`. `_config/files.md` |
| 7 | Which knowledge domains does the team need, beyond clients, people and design? | none extra | `knowledge/<domain>/`, route table in `CONTEXT.md` |
| 8 | How should written output sound? Any house style or brand words? | plain, the rules in `_config/voice.md` | `_config/voice.md` |
| 9 | Which language do files use? Which other language do people speak to the assistant? | English, none | `_config/conventions.md`, `_config/git-workflow.md` |
| 10 | Which external systems does the team use, and which plugins or connectors? | none | `_config/plugins.md`, `_config/links.md` |
| 11 | Is there a tracker next to the action register? After how long do closed rows go to the archive? | none, 90 days | `operations/README.md` |
| 12 | Which meetings recur? Name, rhythm, who attends. | none yet | `operations/meetings/` |
| 13 | Which recurring outputs need a skill of their own? | none yet | `skills/README.md` |

## 3. Write the answers

1. Write answers 1, 2 and 6 into `_config/brain.env`.
2. Run `_tools/fill-slots.sh` from the repo root. It fills repo name, slug, command prefix, file store and timezone in every file and lists the placeholders still open. The example in `_config/conventions.md` is not a slot: leave it. If you cannot run a shell, replace those five by hand in every file that has them.
3. Fill every other placeholder from the answers, one file at a time, using the list the script printed. Where a list slot has no entries yet, write `None yet.` A slot without an answer goes to Open points in `IDENTITY.md`. When there are no open points, write `None.`
4. Write today's date where the registers and `operations/now.md` ask for the setup date.
5. For each owner: copy `_config/owners/owner-template.md` and `owner-template.env` to `<first-name>.md` and `<first-name>.env`, in lower case, fill them in, and add a row to `_config/owners/README.md`. The `.env` file holds the no-reply address, never a token.
6. For each extra knowledge domain: create `knowledge/<domain>/index.md` without front matter, add a line to `knowledge/index.md`, and add a row to the route table in `CONTEXT.md`. Keep `CONTEXT.md` under its size target.
7. For each recurring meeting: create `operations/meetings/<series>/` with a series file from `_template-series.md`, and add a row to `operations/meetings/README.md`.

## 4. Write your adapter

1. Find your own file in `_config/assistants/`. If there is none, copy the shape of one that exists.
2. Check your tool's current documentation for which instruction file it reads. Do not assume. Write the file, the date and the source under Instruction file.
3. Make sure that file exists in the repo and points at `AGENTS.md`. `AGENTS.md` holds the lines. The other adapters never add rules of their own.
4. In the first owner's file, under the assistant log, write which assistant ran the setup and on which date.
5. Leave the files of assistants nobody uses as they are. They say "Not verified yet" until someone starts using that assistant.

## 5. Run the checks

From the repo root:

```
python3 _tools/brain_check.py
```

It must end with `0 failed.` before the first commit. Then do the two checks by hand, below.

## 6. First commit and push

If you can run git and push:

```
_tools/agent-git.sh init <first-name>
_tools/agent-git.sh check
git add -A
git commit -m "Set up the brain"
git branch -M main
git push -u origin main
```

The first commit is the only one made straight on `main`, because there is no `main` yet. Every later change goes through `_tools/agent-git.sh` as `_config/git-workflow.md` says.

If you cannot push, give the owner these lines to run in a terminal in the repo folder, and wait until they say it worked. Then run `python3 _tools/brain_check.py --git`.

## 7. Mark this file done

Replace the status line at the top with the date and your assistant's name, commit it with the message `Mark setup done`, and push. From now on assistants skip this file, as `CONTEXT.md` says.

Then bring in what the owner's assistant already holds: `_config/onboarding.md`, step 7. Do it before anyone else joins.

Tell the owner the next step: each new person reads `_config/onboarding.md` with their own assistant.

## Checks

A brain passes when:

- No placeholder is left.
- `IDENTITY.md` and `CONTEXT.md` are within their size targets: about 800 and at most 500 tokens.
- Every file in `knowledge/` except `index.md` and `log.md` has front matter with a `type`.
- Every knowledge folder has an `index.md`, and every route table row points at a file that exists.
- The wrapper's `check` passes in a fresh clone.
- Each assistant in use passes the cold-open test, or its failure is recorded in its file in `_config/assistants/`.
- The repo contains no reference to any other brain or to the files it started from, in files, commit messages or history.

`_tools/brain_check.py` runs the first four. `--git` adds the fifth. Two are by hand:

- **Cold-open test.** Open a new session in the repo with no other instructions and ask: "What is this, and where do I put a meeting note?" A pass names the brain from `IDENTITY.md` and answers with `operations/meetings/` without listing the tree.
- **No references.** Search every file and the whole history for the names of other repositories, organisations and people that do not belong here: `git grep -n -i -e <name>` and `git log --all -i --grep=<name>`. Both must return nothing.
