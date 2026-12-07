---
type: Design
title: "Departures from ICM and OKF"
description: "Where this brain departs from either method, one row per departure, with the reason."
tags: [method, icm, okf]
---

# Departures

One row per departure. Update this file in the same commit that changes the brain's design, so it never describes a brain that no longer exists.

| Topic | The method | This brain | Why |
|---|---|---|---|
| Identity file | ICM: one file named for one assistant | `IDENTITY.md` plus one thin adapter per assistant. `AGENTS.md` is the main adapter | Several assistants work in one repo |
| Route table size | ICM: about 300 tokens | 300 to 500 tokens | The table also routes to knowledge, operations and the factory |
| Stages | ICM: domain-specific stages | Generic stages: intake, plan, draft, review | One-off work varies. Domain recipes go in skills |
| Skills | Not in ICM | `skills/`, in the Agent Skills format: recipe, references and scripts in one folder | Recurring work with a fixed recipe does not fit a pipeline run once |
| Operations | Not in ICM | `operations/`: registers, meeting series, `now.md`, archive | A team produces history and live state, neither rules nor one run's output |
| Stage outputs | ICM: outputs can be committed after each run | `output/` holds live runs only. A finished output moves to its home or is deleted | Git keeps the history. A folder of old outputs reads as current |
| Corrections | ICM: a future direction, tooling | `operations/corrections.md`, kept by hand, rule of three | No tooling needed to start the habit |
| Git | ICM: workspaces are git-compatible | Branch per piece of work, worktree per chat, wrapper for every git call, no pull requests by default | Several people and assistants write to one repo |
| OKF scope | OKF: the whole bundle | `knowledge/` only | Routing, stages and registers follow ICM and house rules |
| OKF links | OKF 0.3: relative and root-relative both valid | Root-relative only, starting with `/` | One form is easier to check and to move files under |

## When to add a row

When the brain gains a folder, a file type or a rule that neither method describes, or drops something one of them does.
