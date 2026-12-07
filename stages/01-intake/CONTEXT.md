# 01-intake

Layer 2 contract. Load only the Inputs table. Do not load other stages.

## Inputs

| Layer | Path | When | Why |
|---|---|---|---|
| 3 | `../../_config/expectations.md` | always | the bar for a brief |
| 3 | `../../_config/glossary.md` | a term is unclear | shared words |
| 3 | `../../knowledge/clients/index.md`, then one client file | the request names a client | who they are, which words they use |
| 3 | `../../knowledge/people/index.md`, then one person file | the request names a person | spelling, role |
| 4 | pasted or attached material | always | raw material |

## Process

Turn the raw material into a brief. Do not plan. Do not draft the deliverable.

Extract: who asked, who it is for, deadline, what success looks like, what is out of scope, which client or domain it touches, unknowns.

A missing fact goes under Unknowns. Never fill it with plausible fiction.

## Outputs

- `{topic-slug}-brief.md` in `output/`. Sections: For, Outcome, Out of scope, Constraints, Knowledge, Unknowns, Source notes. Knowledge names the client file or domain index that applies, or "none".

Stop. Do not start the next stage.
