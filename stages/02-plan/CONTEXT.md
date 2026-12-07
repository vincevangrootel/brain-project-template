# 02-plan

Layer 2 contract. Load only the Inputs table. Do not load other stages.

## Inputs

| Layer | Path | When | Why |
|---|---|---|---|
| 4 | `../01-intake/output/` | always | the accepted brief |
| 3 | `../../_config/expectations.md` | always | what a plan must contain |
| 3 | `../../_config/conventions.md` | always | names, homes |
| 3 | the domain `index.md` the brief's Knowledge section names | the brief names one | pick the knowledge files |
| 3 | `../../operations/decisions.md` | the work touches something decided | Active decisions that apply |

## Process

Read the accepted brief only. Write a plan: ordered steps, an owner per step (a person, the assistant, or someone else), the artifact 03 must produce, and the review criteria for 04.

The plan has a Knowledge section. It names the exact knowledge files 03 and 04 load, one or two, and the decision numbers with their text. These are the only knowledge files the next stages load.

Do not write the artifact. Do not reopen intake unless the brief is empty.

## Outputs

- `{topic-slug}-plan.md` in `output/`.

Stop. Do not start the next stage.
