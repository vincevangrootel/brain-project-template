# IDENTITY

Brain: `{{REPO_NAME}}`
Owners: {{OWNERS}}. One file each in `_config/owners/`.
Purpose: {{PURPOSE}}
Scope: {{SCOPE}}
Language: see `_config/conventions.md`. Timezone: `_config/brain.env`.

This is Layer 0. Read it first, then `CONTEXT.md`, then your own owner file and `operations/now.md`. Then one file for the task. Do not walk the tree. Do not summarise it.

## Map

```
{{REPO_NAME}}/
├── IDENTITY.md       Layer 0: where am I
├── CONTEXT.md        Layer 1: where do I go
├── AGENTS.md         adapter for every assistant. CLAUDE.md, GEMINI.md, .github/ point at it
├── _config/          Layer 3: the factory. Rules, owners, notices, assistants
├── _tools/           the git wrapper and scripts
├── _assets/          small binaries a skill reads by exact path
├── knowledge/        what we know. One folder per domain, each with index.md
├── operations/       what happened and what is open: registers, meetings, now.md
├── stages/           one-off work: 01-intake, 02-plan, 03-draft, 04-review
└── skills/           recurring work with a fixed recipe. Index: skills/README.md
```

Binaries live outside git, in the file store named in `_config/files.md`. It mirrors these folders.

## How this brain is built

Layers, stages and the route table follow Interpretable Context Methodology. Knowledge files follow the Open Knowledge Format. Where the brain departs from either, and why: `knowledge/design/departures.md`.

Stages are for one-off work. Skills are for recurring work with a fixed recipe. Route to a skill when one fits.

## Hard rules

- Git owns the brain. What an assistant remembers in its own account is personal. Anything the next session needs goes into the repo, in the same commit as the work.
- Read only what the route and the stage or skill name. Never load another stage's contract "just in case".
- One home per thing. A record is never rewritten to match a later decision.
- A correction changes the source file, not only the output. `operations/corrections.md`.
- Never a bare number. An action, agenda item or decision is named with a short description.
- No judgements about individuals.
- Secrets never enter the repo. Credentials live in `_local/`, which git ignores.
- Every git command goes through `_tools/agent-git.sh`. Finished work lands on `main` only when a person types the push command.
- When unsure, stop and ask, or write the question into the output. Never fill a gap with plausible fiction.

## Open points

{{OPEN_POINTS}}
