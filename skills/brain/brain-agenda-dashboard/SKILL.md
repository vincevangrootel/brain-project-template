---
name: brain-agenda-dashboard
description: >
  Optional. Builds or refreshes a visual board of the open agenda items of one recurring meeting,
  with the actions linked to each item. Writes operations/meetings/<series>/dashboard.html. Use
  when someone asks for the dashboard, board or overview of a meeting's open items.
---

# Agenda dashboard

One HTML page per series: the open agenda items on a board by theme, each with a short title, its age, its state, the next step and the linked actions. Closed items are a table at the bottom.

The page is a view. An item's text lives only in `agenda.md`. Never edit an item in the page or the curation file instead.

## Inputs

| Input | Where from |
|---|---|
| The series | The person |
| Open and closed items | `operations/meetings/<series>/agenda.md` |
| Series name and prefix | `operations/meetings/<series>/series.md`, front matter `name` and `id-prefix` |
| Linked actions | `operations/actions.md`, every action number named in the item text |
| Short title, theme, flag, next step | `references/<series>.json`, the curation file. Shape: `references/example-series.json` |
| Layout | `references/template.html`. Not edited per run |

Load nothing else.

## Steps

1. `_tools/agent-git.sh sync`, then `open agenda-dashboard-<date>` and work in that worktree.
2. From the worktree root: `python3 skills/brain/brain-agenda-dashboard/scripts/build_dashboard.py <series>`.
3. Read the last lines of the output.
   - "Not in the curation file yet": per item, read its row in `agenda.md` and add an entry: `title` (at most 8 words), `theme`, `flag`, `next` (one or two sentences, only what the item or its actions say). Show the new entries to the person before running step 2 again.
   - "No longer open": remove those entries.
   - Check each remaining `next` against the item text. Change only what the text supports.
4. Run step 2 again until neither list prints.
5. Commit `dashboard.html` and the curation file together, then `save`. Landing stays with `/{{COMMAND_PREFIX}}:push`.

## Rules

- Flags say what the item waits for. Keep the set small.
- A theme note or next step states facts from the files. No guesses about what someone will do.
- No em dashes.
- The page shows its build date. A page not rebuilt after an agenda change is stale.
