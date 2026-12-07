# Meeting capture: user manual

Turns your recorded meetings into notes, on a schedule, without you asking each time. One branch per meeting. You read the report and land what is right with `/{{COMMAND_PREFIX}}:push`.

Set it up: connect your meeting recorder in your assistant, then ask "set up meeting capture for me". The assistant builds the task from `_config/owners/meeting-capture-task-template.md` and lists it in your owner file. Your assistant must be able to run scheduled tasks: `_config/assistants/`.

Private meetings are skipped. A meeting two of you recorded becomes one note.
