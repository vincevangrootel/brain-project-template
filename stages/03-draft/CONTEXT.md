# 03-draft

Layer 2 contract. Load only the Inputs table. Do not load other stages.

## Inputs

| Layer | Path | When | Why |
|---|---|---|---|
| 4 | `../02-plan/output/` | always | the accepted plan |
| 4 | `../01-intake/output/` | the plan points at it | source facts |
| 3 | `../../_config/voice.md` | always | how it reads |
| 3 | `../../_config/expectations.md` | always | the bar |
| 3 | the files the plan's Knowledge section names | the plan names them | what is true |
| 3 | `../../operations/decisions.md` | the plan names decision numbers | those rows only |

## Process

Produce the artifact the plan names. Follow `voice.md`. Stay inside the plan's scope.

State nothing as fact that the named knowledge files or decisions do not say. An Active decision overrides a knowledge file. If the draft needs something the files do not cover, say so at the top of the draft instead of choosing.

The plan is silent on a choice: pick the smallest option and note it at the top. Do not expand scope.

## Outputs

- `{topic-slug}-draft.md` in `output/`, or the file name the plan gives.

Stop. Do not start the next stage.
