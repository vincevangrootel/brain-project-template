# Assistants

One file per assistant, all with the same sections:

| Section | Holds |
|---|---|
| Instruction file | Which file this assistant reads, verified on which date, with the source |
| Project definition | For chat products: name, description and instructions to paste, and the few documents to attach. Never repo content |
| Push path | How this assistant pushes: the wrapper, a helper server, or the person's terminal |
| Scheduled tasks | Whether it can run them, and how |
| Known behaviour | What fails with this assistant, and the workaround |

Which file each assistant reads changes over time. Verify against the tool's current documentation at setup and when a cold-open test fails. Update the date.

Some assistants load several adapter files together, with no order between them. So the adapters never disagree: `AGENTS.md` holds the lines, the others point at it.

A new assistant: copy the shape of an existing file, verify, add a row to `_config/plugins.md` if it needs a plugin.
