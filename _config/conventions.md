# Conventions

How files, names and homes work in this brain.

## Names

- Brain: `{{REPO_NAME}}`, lower case, hyphens.
- Stages: `NN-name`, zero-padded.
- Files: lower case, hyphens. Dated records start with the date: `YYYY-MM-DD-topic-slug.md`.
- Stage outputs: `{topic-slug}-{artifact}.md`, for example `spring-offsite-brief.md`.
- Unfilled slots: `{{LIKE_THIS}}`. Fill them. Never send one to a client.

## Sizes

- `IDENTITY.md` about 800 tokens. `CONTEXT.md` 300 to 500 tokens.
- Stage contracts and `SKILL.md`: at most 80 lines.
- `_config/`, `knowledge/` and `references/` files: at most 200 lines. Split if longer.

## One home per thing

If a file fits two homes, it is two files.

| Kind | Home | Test |
|---|---|---|
| Rules about how we work | `_config/` | Changing it changes behaviour, not one output |
| What we know | `knowledge/<domain>/` | It describes how things are |
| What happened and what is open | `operations/` | It records a moment or a live state |
| One-off work in progress | `stages/NN-name/output/` | It leaves when the run is done |
| A recipe we run again and again | `skills/<topic>/<topic>-<what>/` | It has a fixed recipe |
| Data two or more skills in a topic read | `skills/<topic>/references/` | Two `SKILL.md` files name it |
| Small binary a skill reads by exact path | `_assets/` | Not text, and a skill points at it |
| Any other binary: contracts, decks, PDFs, photos | The file store, `_config/files.md` | Not text, and a person browses it |

A file only one skill reads stays in that skill's own `references/`.

## Stage outputs

`output/` holds live runs, not an archive. Every output moves to a permanent home or is deleted. Git keeps the history. An output with no home means it was not worth making, or a folder is missing. Say which.

## Source of truth

{{SOURCE_OF_TRUTH}}

Default: this repository. Text lives here. Copies elsewhere are pointers. If an external system is the source for some content, name it here, name the folder it is synced into, and change that system first.

## Front matter

- Free text values go in double quotes. An unquoted colon breaks the front matter.
- Values that look like numbers, dates you mean as text, or booleans go in double quotes.
- Knowledge files carry a `type`. Rules: `knowledge/index.md`.

## Commits

Message: `<area>: <what changed>`, for example `operations: weekly sync 2026-03-02` or `config: archive rule`. Write it for a teammate who did not see the session.

## Language

{{LANGUAGE}}

Match the person you work for. Spell names from the people file.
