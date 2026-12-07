# CONTEXT

Layer 1. After `IDENTITY.md`, read this, then one file. Do not load all stages.

## Route

| User wants | Area | Load next |
|---|---|---|
| New request, dump, email, messy note | Stage | `stages/01-intake/CONTEXT.md` |
| Brief exists, need a plan | Stage | `stages/02-plan/CONTEXT.md` |
| Plan exists, make the artifact | Stage | `stages/03-draft/CONTEXT.md` |
| Draft exists, check the bar | Stage | `stages/04-review/CONTEXT.md` |
| Recurring output with a fixed recipe | Skill | `skills/README.md`, then one `SKILL.md` |
| A client: who, status, contacts | Knowledge | `knowledge/clients/index.md`, then one file |
| A person: role, organisation, contact | Knowledge | `knowledge/people/index.md`, then one file |
| How this brain is designed, why a rule exists | Knowledge | `knowledge/design/index.md`, then one file |
| What is in flight right now | Operations | `operations/now.md` |
| What we decided, which actions are open | Operations | `operations/README.md`, then one register |
| A meeting: agenda, or capturing one | Operations | `operations/meetings/README.md`, then one series folder |
| We corrected an assistant's output | Operations | `operations/corrections.md` |
| Pull, push, catch up, tell someone, the week | Commands | `_config/git-workflow.md`, What you say |
| Cannot push, token, credentials | Factory | `_config/agent-access.md` |
| New person, machine or assistant | Factory | `_config/onboarding.md` |
| Whose accounts, tools or scheduled tasks | Factory | `_config/owners/README.md`, then one owner file |
| Where a binary file lives | Factory | `_config/files.md` |
| Change how we work | Factory | edit `_config/`, then a notice to `all` |

If the user names a stage, go there. Raw material with no stage starts at 01-intake.

## Exclude

Never explore: `.git/`, `_local/` (never read or print it), `_wt/` of another chat, `README.md` (for people), `SETUP.md` once done, `_assets/` unless a skill names a file, other stages' contracts and `references/`, `operations/archive/` unless asked about the past.

## Handoff

A stage writes only to its own `output/`: `{topic-slug}-{artifact}.md`. A person reviews it before the next stage.
