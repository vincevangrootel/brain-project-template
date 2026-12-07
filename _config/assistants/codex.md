# Codex

## Instruction file

Verified 2026-12-07, [Codex AGENTS.md guide](https://developers.openai.com/codex/guides/agents-md).

- Reads `AGENTS.override.md`, else `AGENTS.md`, one per folder, from the repository root down to the working folder. Later files override earlier ones.
- Combined instructions stop at 32 KiB by default (`project_doc_max_bytes`). Keep `AGENTS.md` small.
- Also reads a personal `AGENTS.md` in `~/.codex`. Personal, never the source of truth.

## Project definition

None. Codex reads `AGENTS.md` from the repo.

## Push path

The wrapper, token mode, from the person's machine. In a cloud task: session mode if the task has push access, else the person runs `finish` in a terminal.

## Scheduled tasks

Not verified yet. Verify against the current documentation at setup or at first use, and write the date and source here.

## Known behaviour

No cold-open test recorded yet.
