# 04-review

Layer 2 contract. Load only the Inputs table. Do not load other stages.

## Inputs

| Layer | Path | When | Why |
|---|---|---|---|
| 4 | `../03-draft/output/` | always | the draft under review |
| 4 | `../02-plan/output/` | always | what done meant |
| 3 | `../../_config/expectations.md` | always | the shared bar |
| 3 | `../../_config/voice.md` | always | how it should read |
| 3 | the files the plan's Knowledge section names | the plan names them | check the draft's claims |
| 3 | `../../operations/decisions.md` | the plan names decision numbers | those rows only |

## Process

Check the draft against the plan, `expectations.md` and `voice.md`.

One criterion per factual claim the draft makes about a client, a person, a rule or a decision. Pass when the named file or decision says it. Fail when it contradicts them or they are silent. Quote the line you checked.

Write a checklist: pass or fail per criterion. A fail gets a concrete edit.

Do not rewrite the draft unless the person said "fix it here". Default: list the edits.

If the person then edits the output for a reason that will come back, add a row to `operations/corrections.md`.

## Outputs

- `{topic-slug}-review.md` in `output/`.

Stop. Do not start the next stage.
