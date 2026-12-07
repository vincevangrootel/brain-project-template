# tell

`/{{COMMAND_PREFIX}}:tell <name> <message>`. Read once per session before the first run.

1. Resolve the name: `_tools/agent-git.sh recipients` prints every valid one. Match spoken names case-insensitively ("Alex" is `alex`). A name not in the list: ask what the user meant, suggest the closest, write nothing until it is resolved.
2. Write `_config/notices/YYYY-MM-DD-topic-slug.md` as `_config/notices/README.md` says: front matter with `to`, `from` (this user) and `date`, what changed in two or three lines, what to do as numbered steps, the ack line.
3. An unacknowledged notice to the same person on the same topic exists: update that one instead.
4. Show the text to the user before committing. On their yes: commit on `main` in the main checkout and `save`. A CONFLICT: as in push, step 6.
5. Say it is sent and that it shows at the start of each recipient's next session.
