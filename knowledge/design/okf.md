---
type: Design
title: "Open Knowledge Format in this brain"
description: "Which OKF rules the knowledge folder follows, checked against OKF 0.3."
tags: [method, okf]
resource: https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md
---

# Open Knowledge Format

Source: [OKF specification](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md), version 0.3, checked 2026-12-07. A directory of markdown files with YAML front matter. Check the version when this brain is set up, and update `okf_version` in `/index.md` when it changes.

## Scope

OKF applies to `knowledge/` only. Routing, stages and registers follow ICM and the house rules. The bundle root is `knowledge/`.

## Rules followed

| Rule | In this brain |
|---|---|
| Front matter on every concept, with a non-empty `type` | Every file in `knowledge/` except `index.md` and `log.md`. The brain check enforces it |
| `title`, `description`, `tags`, `resource` | Recommended. `resource` links the underlying file in the file store |
| `index.md` per folder, one line per entry | Every knowledge folder. The entry repeats the file's `description` |
| Only the root `index.md` has front matter | It carries `okf_version`, `title` and `description` |
| `index.md` and `log.md` are reserved names | Never used for a concept |
| Links resolve from the bundle root when they start with `/` | Links between knowledge files start at `/`, for example `/clients/example-client.md` |
| Values that look like numbers, dates meant as text, or booleans are quoted | Free text in front matter is always quoted |
| Unknown types are accepted | Each domain names its own types at setup |

## Not used yet

Provenance, trust, lifecycle and attested computations. A brain can add them later without breaking anything, because consumers must accept missing optional fields.
