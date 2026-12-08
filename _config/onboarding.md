# Onboarding

For an assistant bringing a new person, a new machine or a new assistant onto this brain.

The person points their assistant at the repo folder and says: "Read `_config/onboarding.md` and walk me through it one step at a time." The assistant drives the steps. After each step it stops and waits for the person to confirm it worked. Each step assumes the one before it worked.

What the person does by hand, nothing can do for them: create their own account and token, accept the invitation, connect folders and tools in their own assistant.

## 1. Access to the repo

- An owner invites the person as a collaborator on the hosting provider, by email or username. The person accepts.
- The person clones the repo, or connects the folder in their assistant app.
- The assistant reads `IDENTITY.md` and `CONTEXT.md`. Nothing else yet.

## 2. The files that set the bar

Read `_config/expectations.md`, `_config/voice.md`, `_config/conventions.md` and `_config/git-workflow.md`. They are short. Everything is measured against them, so read them before writing anything.

## 3. Git access for the assistant

Follow `_config/agent-access.md`. Check the token table first: owner and collaborator need a different kind. First create the owner identity, because `init` reads it:

1. Copy `_config/owners/owner-template.env` to `_config/owners/<first-name>.env`. Fill in the name and the no-reply address. The file name is the branch prefix.
2. `_tools/agent-git.sh init <first-name>`.
3. Token mode: write `_local/credentials` as `agent-access.md` says. Session mode: nothing.
4. `_tools/agent-git.sh check` prints `auth: ok`.

If the assistant needs delete permission on the repo folder, grant it now and at the start of every session that commits.

## 4. The owner file

Copy `_config/owners/owner-template.md` to `_config/owners/<first-name>.md` and fill it in, with the assistant:

- Accounts and sources: the hosting provider username, the assistants used.
- Machines: which, and where the repo lives on each.
- The four personal slots: to-do client, meeting recorder, email, calendar. All optional. For each, what the assistant may do: read only, or also write.
- Scheduled tasks: none yet.

Add a row to `_config/owners/README.md`. From the moment the file is on `main`, others can reach the person with `/{{COMMAND_PREFIX}}:tell <first-name>`.

If the team keeps a people file for its members, the person also writes their own in `knowledge/people/`.

## 5. The commands

- Claude: install the command plugin as `_config/assistants/claude.md` says. Remove any copy of a repo skill from your own account first: a personal copy goes stale and is picked before the repo version.
- Chat products with a project definition: paste the one in `_config/assistants/<assistant>.md`, Project definition. Everyone on the same assistant uses the same definition.
- Every assistant: the spoken forms in `_config/git-workflow.md`, What you say, work without a plugin.

Test: `/{{COMMAND_PREFIX}}:pull`, or "get the latest". It ends on `main` and shows any notices for the person.

Record which instruction file this assistant read, and the date, in `_config/assistants/<assistant>.md`. Verify against the tool's current documentation, do not assume.

## 6. The file store

An owner shares the file store folder named in `_config/files.md` with the person. The person opens one link from a knowledge file and checks it resolves.

## 7. Bring in what your assistant already holds

Work the team needs often sits in the person's own assistant account: project files, project instructions, the assistant's memory, chats with decisions, generated files. Bring it into the repo before the person starts here. After that, the repo is the copy that counts.

1. List what is there. The person opens what the assistant cannot see by itself.
2. Give each item a home: text in `knowledge/` or `operations/`, a decision or open question in its register, a writing rule in `_config/voice.md`, a recurring recipe in `skills/`, a binary in the file store at the mirrored path with a link from the markdown. Personal or unrelated items stay out.
3. Show the person the list, with the home for each item and what stays out. Write only after they agree.
4. Commit it as one topic, for example `knowledge: bring in from <assistant>`.

## 8. A first small commit on `main`

Something small and real: the owner file is a good one. The assistant commits it and the person types `/{{COMMAND_PREFIX}}:push`. Then `/{{COMMAND_PREFIX}}:tell all <first-name> is on board`.

## The cold-open test

Before the person starts real work, test the assistant. Open the repo in a new session with no instructions and ask one question, such as "Which clients do we have?". Pass: it read `IDENTITY.md`, `CONTEXT.md` and one file, and nothing else. Fail: write what it did in the owner file log and in `_config/assistants/<assistant>.md`, Known behaviour.

## Done when

- `_tools/agent-git.sh check` prints `auth: ok`.
- The owner file is on `main`, with a row in `_config/owners/README.md`.
- The cold-open test passed, or its failure is recorded.
- What the person's assistant already held is in the repo, or they said there is nothing.
- One commit of the new person is on `main`.
