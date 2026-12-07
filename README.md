# Brain project template

A brain is a git repository of plain text that gives every person and every AI assistant on a team the same map, the same rules and the same record. Any assistant that can read files and run a shell command can work in it: Claude, Codex, Copilot, Gemini and others. This template is the neutral starting point for a new brain, for a client, a team or an organisation.

It holds no client content and no person names. Examples use invented names.

## How it works

An assistant reads little, in a fixed order, and never walks the whole tree.

```mermaid
flowchart LR
    A[Adapter<br/>AGENTS.md, CLAUDE.md,<br/>GEMINI.md, copilot] --> B[IDENTITY.md<br/>where am I]
    B --> C[CONTEXT.md<br/>where do I go]
    C --> D[Owner file<br/>and now.md]
    D --> E{The task}
    E -->|one-off work| F[A stage contract<br/>stages/NN/CONTEXT.md]
    E -->|recurring work| G[A skill<br/>skills/.../SKILL.md]
    E -->|a question| H[One knowledge index,<br/>then one file]
    F --> I[Only the files<br/>the contract names]
    G --> I
```

Every thing has one home.

```mermaid
flowchart TD
    T[Something new] --> Q1{Is it a rule<br/>about how we work?}
    Q1 -->|yes| C1[_config/]
    Q1 -->|no| Q2{Does it say<br/>how things are?}
    Q2 -->|yes| K[knowledge/domain/<br/>with front matter]
    Q2 -->|no| Q3{Did it happen,<br/>or is it still open?}
    Q3 -->|yes| O[operations/<br/>register, meeting, now.md]
    Q3 -->|no| Q4{Is it a recipe<br/>we run again?}
    Q4 -->|yes| S[skills/]
    Q4 -->|no| Q5{Is it text?}
    Q5 -->|yes| ST[stages/NN/output/<br/>until it finds a home]
    Q5 -->|no| FS[The file store,<br/>at the mirrored path]
```

## Folder map

| Folder | Holds |
|---|---|
| `IDENTITY.md` | Layer 0: name, owners, purpose, map, hard rules |
| `CONTEXT.md` | Layer 1: the route table |
| `AGENTS.md` and the other adapters | The entry point per assistant. All point at the same rules |
| `_config/` | The factory: conventions, the bar, voice, git workflow, access, onboarding, owners, notices, per-assistant notes |
| `_tools/` | The git wrapper, the setup and check scripts |
| `_assets/` | Small binaries a skill reads by exact path |
| `knowledge/` | What we know, as an Open Knowledge Format bundle: clients, people, design, and domains added at setup |
| `operations/` | What happened and what is open: actions, decisions, corrections, meetings, `now.md`, archive |
| `stages/` | One-off work: intake, plan, draft, review |
| `skills/` | Recurring work with a fixed recipe, and the command plugin |

Binaries live outside git, in a file store folder that mirrors the repo.

## Start here

- **I am starting a new brain.** Create an empty repository, copy these files in as the first commit, point an assistant at it and say: "Read `SETUP.md` and set this brain up with me."
- **I am joining a brain.** Point your assistant at the folder and say: "Read `_config/onboarding.md` and walk me through it one step at a time."

Daily use, once set up:

1. Open the repo in your assistant. It reads the identity file, the route table, your owner file and `now.md`.
2. Ask for what you need. The assistant routes to one stage, one skill or one file.
3. Work in progress goes on a branch, one worktree per chat, saved as you go.
4. Finished: type the push command. The work lands on `main`.

## The method

The brain combines two public methods and records where it departs from each.

- **Interpretable Context Methodology** (ICM), Van Clief and McDermott, [arXiv 2603.16021](https://arxiv.org/abs/2603.16021): the five layers, the identity and route files, stage contracts, one folder per knowledge domain with its own index, the setup questionnaire.
- **Open Knowledge Format** (OKF), [specification](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md): front matter with a `type` on every knowledge file, `index.md` per folder, links from the bundle root, `resource` for the underlying file.

Summaries, departures and the lessons built in: [`knowledge/design/`](knowledge/design/index.md).

## Commands

With command prefix `xyz`, set in `_config/brain.env`:

| Command | Does |
|---|---|
| `/xyz:pull` | Gets the latest `main` and shows notices |
| `/xyz:push` | Lands finished work on `main`. Runs only when typed |
| `/xyz:changes` | What changed since your last session |
| `/xyz:tell <name> <message>` | A notice for one person, several, or all |
| `/xyz:ack` | Acknowledges a notice |
| `/xyz:week` | The week overview: meetings, actions overdue and due |
| `/xyz:review` | The weekly review: next week's calendar against the meetings, then the week |
| `/xyz:actions` | The open actions, and a review walk-through |
| `/xyz:help` | Every command with examples |

Every command also works without the plugin, as a wrapper call or a spoken sentence: `_config/git-workflow.md`, What you say.

### Install the command plugin

The commands come from a Claude plugin in `skills/brain/brain-commands/`. The repo is its own marketplace: `.claude-plugin/marketplace.json` at the root lists the plugin. Each person installs it once, in each Claude product they use.

| Where | How |
|---|---|
| Claude Code | `/plugin marketplace add owner/brain-example`, then `/plugin install xyz@brain-example` |
| Claude desktop or web | Customize, Plugins, Add marketplace. Enter `owner/brain-example`, then install `xyz`. A private repo needs the Claude GitHub App installed on it. Without the app: upload a zip of the plugin folder on the same Plugins page |
| Other assistants | No plugin. Use the spoken forms or the wrapper |

- Check: type `/xyz:`. Nine commands show.
- Update: when the plugin changes on `main`, a notice says so. In the app, click Update on the marketplace. In Claude Code, `/plugin marketplace update brain-example`.
- Make the zip: `cd skills/brain/brain-commands && zip -r ../../../xyz-plugin.zip . -x '*.pyc' -x '__pycache__/*'`. Do not commit the zip.
- Details and known behaviour: `_config/assistants/claude.md`, The command plugin.
