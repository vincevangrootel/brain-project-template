# Claude

Claude Code (terminal, desktop, web), and the Claude apps with projects and connected folders.

## Instruction file

Verified 2026-12-07, [Claude Code memory docs](https://code.claude.com/docs/en/memory).

- Claude Code reads `CLAUDE.md`. It reads `AGENTS.md` directly only when no `CLAUDE.md` exists (from v2.1.277). With both present it reads `CLAUDE.md` only, unless `CLAUDE.md` imports `@AGENTS.md`.
- So `CLAUDE.md` in this repo is one import line plus a pointer. It works on every version.
- Claude Code does not read `AGENTS.override.md` or `AGENTS.local.md`.

## Project definition

For a Claude project with a connected folder. Every owner pastes the same text.

Name: `{{REPO_NAME}}`

Description:
```
{{PURPOSE}}
```

Instructions:
```
Work in the connected folder {{REPO_NAME}}. Start every session by reading IDENTITY.md, then
CONTEXT.md, then my owner file and operations/now.md. Follow the route table. Do not glob the
repo and do not summarise the tree. At the start of a session that will commit, request delete
permission on the repo folder first. Every git command goes through _tools/agent-git.sh. Read
_config/agent-access.md before saying you cannot push. Skills live in skills/ in the repo.
I may dictate by voice. Read transcription errors in context and follow my latest request.
```

Documents: none. The project points at the repo. Repo content pasted into a project goes stale.

## Push path

| Where | Push |
|---|---|
| Claude Code on the person's machine | The wrapper, token mode |
| Claude Code on the web, or a chat with no folder | The wrapper, session mode. The session needs push access to the repository. `_tools/agent-git.sh init <name>` once per session |
| A desktop chat with a connected folder whose shell blocks push | Optional: the `brain-git` helper server below. Else the person runs `finish` in a terminal |

### Optional: the brain-git helper server

`_tools/brain-git-mcp.ts` is a small local server that the Claude desktop app starts on the person's computer, outside the sandbox. It runs only `list`, `save` and `finish` of the wrapper, with the person's own token. It takes no free-form commands.

1. Install Bun. Find its full path: `which bun`, or `where.exe bun` on Windows.
2. Claude desktop app, Settings, Developer, Edit Config. Add under `mcpServers`:
   ```
   "brain-git": {
     "command": "/full/path/to/bun",
     "args": ["/full/path/to/{{REPO_NAME}}/_tools/brain-git-mcp.ts", "/full/path/to/{{REPO_NAME}}"]
   }
   ```
   On Windows, write every backslash twice. If Git Bash is not in the default place, add `"env": {"BRAIN_BASH": "<path to bash.exe>"}`.
3. Restart the app. Ask the assistant to call `list`.

### The command plugin

`skills/brain/brain-commands/` is a Claude plugin. Its name is the command prefix, so the commands read `/{{COMMAND_PREFIX}}:push`.

- Claude Code: `/plugin marketplace add {{REPO_SLUG}}`, then `/plugin install {{COMMAND_PREFIX}}@{{REPO_NAME}}`. The marketplace file is `.claude-plugin/marketplace.json` at the repo root.
- Claude desktop or web: Customize, Plugins, Add marketplace, `{{REPO_SLUG}}`, then install. A private repo needs the Claude GitHub App on it. Or upload a zip of the folder on the same page: `cd skills/brain/brain-commands && zip -r /tmp/{{COMMAND_PREFIX}}-plugin.zip . -x '*.pyc' -x '__pycache__/*'`. Verified 2026-12-07 against [Install plugins](https://claude.com/docs/cowork/guide/plugins).
- Update: Update on the marketplace in the app, `/plugin marketplace update {{REPO_NAME}}` in Claude Code.
- Check: type `/{{COMMAND_PREFIX}}:`. Nine commands show.
- The plugin is the one skill installed per person. Every other skill stays in the repo only.

## Scheduled tasks

Claude can run scheduled tasks in the person's account. A task belongs to one owner, runs with their credentials and commits as them. The task text sets up access and then points at a skill, so the rules change in one place. Template: `_config/owners/meeting-capture-task-template.md`. List each task in the owner file.

## Known behaviour

- A desktop chat with a connected folder may allow clone and fetch but block push from its shell. Symptom: 403, then "Push rejected, main moved" twice. Use the push path above.
- Without delete permission on the folder, git lock files stay behind and block git in the person's own terminal too.
- A worktree made in a sandbox holds the sandbox path. `finish` from the person's terminal then cannot remove it. Harmless: the next `sync` cleans it.
- A skill copied into a Claude account is picked before the repo version and goes stale. Keep skills in the repo only.
