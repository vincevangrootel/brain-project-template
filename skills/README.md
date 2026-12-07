# Skills

Recurring work with a fixed recipe: a report, a mail, a deck we produce again and again. Each skill is a folder with a `SKILL.md` (the recipe), plus `scripts/`, `references/` and a `README.md` for people when it needs them. The format is Agent Skills: front matter with `name` and `description`, then the recipe.

Skills are plain files. Any assistant can follow one.

The repo is the only copy. Do not add a skill from this folder to a personal assistant account: that copy goes stale and is picked before the repo version. The one exception is the command plugin, installed per person on purpose.

## How an assistant uses this

1. Find the skill in the index below that matches the request.
2. Read its `SKILL.md` and follow it. Load only the files it names.
3. No skill matches: go back to `CONTEXT.md` and use the stages.

Run scripts from the repo root. Paths in each `SKILL.md` are written from there.

## Structure

```
skills/
├── README.md            this index
└── <topic>/             one folder per topic
    ├── references/      files two or more skills in the topic read
    └── <topic>-<what>/  one skill
        ├── SKILL.md
        ├── README.md    for people, optional
        ├── scripts/
        └── references/  files only this skill reads
```

A skill folder repeats its topic, `brain/brain-meeting-note`, on purpose. Tools flatten skills into one list, so the name must be unique on its own. The command plugin is the exception: its commands are short (`push`, `pull`) because the plugin name is the prefix.

New topic: a folder and a section below. New skill: a row, in the same commit as the skill. A skill that relies on a plugin or connector: a row in `_config/plugins.md` first.

## Index

### brain: working with this brain

| Skill | Produces | When |
|---|---|---|
| `brain-commands` (a plugin, one skill per command) | `/{{COMMAND_PREFIX}}:pull`, `push`, `changes`, `tell`, `ack`, `week`, `review`, `actions`, `help` | Every session |
| `brain-meeting-note` | One meeting note from any material, plus the decision, action and agenda rows that come out of it | After a meeting |
| `brain-meeting-capture` | The same, from a meeting recorder, on a schedule, one branch per meeting | Scheduled, per owner |
| `brain-agenda-brief` | A proposed agenda for the next occurrence of a recurring meeting | Before a meeting |
| `brain-agenda-dashboard` | Optional. A board of one series' open items, as a single HTML file | On request |

{{DOMAIN_SKILLS}}
