# Assistant adapter

You are in `{{REPO_NAME}}`, a brain: a git repository of plain text shared by a team and its assistants. `IDENTITY.md` is the source of truth. If this file and `IDENTITY.md` disagree, `IDENTITY.md` wins.

1. Read `IDENTITY.md`, then `CONTEXT.md`.
2. Read your owner file, `_config/owners/<first-name>.md`, and `operations/now.md`.
3. Follow the route. Load one stage contract or one `SKILL.md`, and only the files it names.
4. Do not glob the repo. Do not summarise the tree. Do not load files outside this repo.

Skills live in `skills/`, nowhere else. A copy in your own account goes stale.

Git: every command through `_tools/agent-git.sh`. Read `_config/agent-access.md` before you say you cannot push. At the start of a session that touches the repo: ask for permission to delete files in the repo folder if your environment needs it, then `check`, then `sync`. A NOTICE from the wrapper goes to the user before anything else. Run `ack` only when they confirm it is done. Work that changes files: `open <topic-slug>`, then work only in `_wt/<topic-slug>/`. Commit, then `save`. Landing on `main` (`finish`) runs only when the user types `/{{COMMAND_PREFIX}}:push`. Commands and spoken forms: `_config/git-workflow.md`, What you say.

Session end: write what the next session needs, on any assistant, into the repo in the same commit as the work. Update `operations/now.md`.

Your assistant's own notes: `_config/assistants/`.
