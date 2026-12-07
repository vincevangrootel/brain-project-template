# /{{COMMAND_PREFIX}}:help

Everything the command plugin can do. Brackets are optional. Angle brackets are for you to fill in.

| Command | What it does | Examples |
|---|---|---|
| `/{{COMMAND_PREFIX}}:help` | This list | `/{{COMMAND_PREFIX}}:help` |
| `/{{COMMAND_PREFIX}}:pull` | Gets the latest `main` and shows notices for you. Every session does this at its start | `/{{COMMAND_PREFIX}}:pull` |
| `/{{COMMAND_PREFIX}}:push` | Lands finished work on `main`. Tells you first what goes in. Asks which branch when several wait | `/{{COMMAND_PREFIX}}:push` |
| `/{{COMMAND_PREFIX}}:changes [period]` | What changed, by area. Then what waits to land and what is due for you | `/{{COMMAND_PREFIX}}:changes`, `/{{COMMAND_PREFIX}}:changes since Monday` |
| `/{{COMMAND_PREFIX}}:tell <name> <message>` | A notice for one owner, several (`alex, sam`) or `all`. You see the text before it is sent | `/{{COMMAND_PREFIX}}:tell alex the offsite moved to Friday` |
| `/{{COMMAND_PREFIX}}:ack [notice]` | Acknowledges a notice you have acted on. It stops showing on every machine | `/{{COMMAND_PREFIX}}:ack`, `/{{COMMAND_PREFIX}}:ack 2026-03-02-new-template` |
| `/{{COMMAND_PREFIX}}:week [which]` | The week overview, Monday to Friday: meetings with open items, your actions and the others' overdue or due, what needs a call, what is waiting | `/{{COMMAND_PREFIX}}:week`, `/{{COMMAND_PREFIX}}:week next`, `/{{COMMAND_PREFIX}}:week 12` |
| `/{{COMMAND_PREFIX}}:review [which]` | The weekly review. Next week's calendar against the meeting series, your open actions, then the week overview, and what to do per finding | `/{{COMMAND_PREFIX}}:review`, `/{{COMMAND_PREFIX}}:review 12` |
| `/{{COMMAND_PREFIX}}:actions [filter]` | The open actions: yours and the others', overdue and due in the next 7 workdays, then needs a call, stale, the rest by what they belong to | `/{{COMMAND_PREFIX}}:actions`, `/{{COMMAND_PREFIX}}:actions mine`, `/{{COMMAND_PREFIX}}:actions sam`, `/{{COMMAND_PREFIX}}:actions example-client`, `/{{COMMAND_PREFIX}}:actions overdue`, `/{{COMMAND_PREFIX}}:actions all` |
| `/{{COMMAND_PREFIX}}:actions review` | The same list, then a walk through it, five at a time. The register is updated and committed | `/{{COMMAND_PREFIX}}:actions review` |

## Say it in words

The same actions work as plain sentences. A word that can mean two things gets a question first. The full list: `_config/git-workflow.md`, Spoken forms.

## Without a command

| Moment | What happens |
|---|---|
| Start of a session that touches the repo | Delete permission where needed, then `check` and `sync`. Notices first |
| Start of work that changes files | A worktree of its own for this chat |
| Each finished change | Committed on its branch and saved |
| A small change done in one go | Committed on `main` and pushed at once, and you are told |
| End of a session | `operations/now.md` and your owner file log updated |
