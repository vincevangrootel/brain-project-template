# ChatGPT

A browser chat with no file access to the repo. The person attaches or pastes. Codex, which reads the repo, has its own file.

## Instruction file

None. ChatGPT does not walk a folder. A project instruction points at the repo.

## Project definition

Every owner uses the same definition.

Name: `{{REPO_NAME}}`

Instructions:
```
You work for a team whose shared brain is a git repository, {{REPO_NAME}}. You cannot read it.
I attach the files you need. Read IDENTITY.md, then CONTEXT.md, then the one file the route
points at. Work one stage at a time. Do not invent files that were not attached. When you
produce something, I save it into the repo. Write plain text, no em dashes.
```

Documents to attach to the project: `IDENTITY.md`, `CONTEXT.md`, `_config/expectations.md`, `_config/voice.md`, `_config/conventions.md`, `_config/glossary.md`. Replace them when they change on `main`.

Each run: attach the stage `CONTEXT.md` or the `SKILL.md`, and the files it names.

## Push path

None. The person, or another assistant with file access, saves the output into the repo and commits.

## Scheduled tasks

Not used for the brain.

## Known behaviour

- Attached copies go stale. A notice to `all` when one of the attached files changes.
