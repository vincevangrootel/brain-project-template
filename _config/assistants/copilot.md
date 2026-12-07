# GitHub Copilot

## Instruction file

Verified 2026-12-07, [Copilot custom instructions support](https://docs.github.com/en/copilot/reference/custom-instructions-support).

- Copilot CLI and the cloud agent read `.github/copilot-instructions.md`, path-specific `.github/instructions/*.instructions.md`, and the agent files `AGENTS.md`, `CLAUDE.md` and `GEMINI.md`.
- The documentation does not say which file wins when several exist. So the adapters never disagree.
- Personal instructions in `~/.copilot/`. Personal, never the source of truth.

## Project definition

None. Copilot reads the files from the repo.

## Push path

The wrapper, token mode, from the person's terminal.

## Scheduled tasks

Not verified yet. Verify against the current documentation at setup or at first use, and write the date and source here.

## Known behaviour

No cold-open test recorded yet.
