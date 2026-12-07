# Meeting capture task template

For the assistant that sets up a scheduled meeting-capture task for one owner. The owner connects their meeting recorder in their assistant and asks for meeting capture. The assistant then:

1. Creates a scheduled task in the owner's assistant account with the text below, slots filled from the owner's files. Default: weekdays, twice a day.
2. Gives the task access to the repo: session mode where the assistant supports it, else the owner's repo folder.
3. Adds the task row to the owner file, and sets the meeting recorder row in Personal tools.

The task text only sets up access and then points at the meeting-capture skill. All processing rules live in that skill. Change the skill, not the tasks. Change this text only when the set-up itself changes, and then update every owner's task and send a notice to `all`.

| Slot | Example |
|---|---|
| `<OWNER>` | Alex |
| `<OWNER_SLUG>` | alex |

## Task text

```
Meeting capture for <OWNER> (owner: <OWNER_SLUG>), into the brain repository {{REPO_SLUG}}.
This run is unattended. It saves branches and reports. It never runs finish, never pushes to
main, and never writes to any other system.

Credential rules, from _config/agent-access.md: never print, echo or cat a credentials file.
Never run a script under bash -x. Never use the git store credential helper. Never run plain git
in the repo and never git config inside it. Every git command goes through _tools/agent-git.sh.

1. Get the repo. Prefer session mode: clone {{REPO_SLUG}} with the session's own login, then
   _tools/agent-git.sh init <OWNER_SLUG> and check. Do not move a token off a machine for this
   run: an unattended run that does so and then calls git over the network can be blocked.
   No access: stop and report "No access to the brain, meeting capture skipped".
2. Read any notices check prints and follow those addressed to assistants. Do not ack them.
3. Read skills/brain/brain-meeting-capture/SKILL.md and follow it, with owner <OWNER_SLUG>.
   File missing on main: stop, report "Meeting capture skill not on main" and notify.
4. Could not complete: report what failed and notify.
```
