# /{{COMMAND_PREFIX}}: user manual

The commands of the {{REPO_NAME}} brain. This file is for people. The assistant reads each `SKILL.md`.

## What it does

1. Moves work in and out of the repo: `push` lands finished work, `pull` gets the latest.
2. Tells you what changed (`changes`), lets you leave a notice (`tell`) and close one (`ack`).
3. Shows your week (`week`) and the open actions (`actions`), in the same layout every time. Preps next week against your calendar (`review`).
4. Walks you through the open actions and updates the register (`actions review`).
5. Lists everything (`help`).

Not for writing meeting notes or other content. Those have their own skills in `skills/`.

## Commands

The full table with examples: `references/help.md`. Typing `/{{COMMAND_PREFIX}}:` in the slash list shows all nine. The same actions work as plain sentences, also without the plugin: `_config/git-workflow.md`, What you say.

## Install

Claude only. Other assistants use the spoken forms. Steps: `_config/assistants/claude.md`, The command plugin. When the plugin changes on `main`, reinstall it. The change comes with a notice.

## Files

| Path | What |
|---|---|
| `skills/<command>/SKILL.md` | One per command |
| `references/` | Procedures the commands read once per session |
| `scripts/brain_views.py` | The week and actions views. Tests: `scripts/test_brain_views.py` |
| `scripts/focus_snapshot.py`, `assets/focus-list.html` | The optional focus list, Claude only |
