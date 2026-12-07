# Gemini CLI and Antigravity CLI

## Instruction file

Verified 2026-12-07, [Gemini CLI GEMINI.md docs](https://geminicli.com/docs/cli/gemini-md/), [Antigravity CLI migration](https://antigravity.google/docs/cli/gcli-migration/).

- Gemini CLI reads `GEMINI.md` by default. It reads `AGENTS.md` when `context.fileName` lists it in `settings.json`. Do not list `CONTEXT.md` there: it is the route table, read in order, not a context file.
- Since 18 June 2026 Gemini CLI serves only paid API keys and Gemini Code Assist Standard or Enterprise. Other users moved to Antigravity CLI.
- Antigravity CLI reads `GEMINI.md` and `AGENTS.md` in the working folder, and `~/.gemini/GEMINI.md`.
- So `GEMINI.md` in this repo is a pointer to `AGENTS.md`, with no import, so nothing loads twice.

## Project definition

None. The CLI reads the files from the repo.

## Push path

The wrapper, token mode, from the person's machine.

## Scheduled tasks

Not verified yet. Verify against the current documentation at setup or at first use, and write the date and source here.

## Known behaviour

No cold-open test recorded yet.
