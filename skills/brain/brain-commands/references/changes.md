# changes

Read once per session before the first run. A summary of what changed, written for someone who was not there. Content first, git second.

1. `_tools/agent-git.sh sync`. Show any NOTICE first.
2. Period: since this user's last commit on `main`, or the last 7 days if that is shorter. The user may name another period.
3. Read the commits in that period and the files they changed. Summarise what changed, not which commits happened. Group by area, skip empty groups:

   | Area | Where | What to say |
   |---|---|---|
   | Now | `operations/now.md` | What started, what finished |
   | Meetings | `operations/meetings/` | Which meetings were captured, one line each on what came out |
   | Actions | `operations/actions.md` | New actions per owner, actions closed, anything now overdue |
   | Decisions | `operations/decisions.md` | New or replaced decisions, by number and text |
   | Agenda | `operations/meetings/*/agenda.md` | Items added per series |
   | Knowledge | `knowledge/` | New or changed files, per domain |
   | How we work | `_config/`, `skills/`, `_tools/` | Rule or tool changes that change what the user does |

4. Then, short:
   - Waiting to land: branches not yet on `main`, with owner and age.
   - For you: notices addressed to this user and not acknowledged, and open actions they own due within 7 days.
5. Ten lines or fewer when little changed. Link the files. No verdict on a teammate's work: what changed, not whether it was right. A verdict is the quickest way to lose trust in the update.
