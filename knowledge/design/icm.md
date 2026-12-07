---
type: Design
title: "Interpretable Context Methodology in this brain"
description: "What ICM says, in short, and what this brain takes from it."
tags: [method, icm]
resource: https://arxiv.org/abs/2603.16021
---

# Interpretable Context Methodology

Source: Van Clief and McDermott, *Interpretable Context Methodology: Folder Structure as Agentic Architecture*, [arXiv 2603.16021](https://arxiv.org/abs/2603.16021). The paper is CC BY 4.0. The protocol and example workspaces: [GitHub](https://github.com/RinDig/Interpretable-Context-Methodology-ICM-). Section numbers below refer to the paper.

## What it is

A way to run a multi-step AI workflow with folders and plain files instead of an orchestration framework. Numbered folders are stages. A markdown file tells the assistant what to do at each stage. Local scripts do the work that needs no AI. Built for work that is sequential, reviewed by a person at each step, and repeated with different input. (Abstract, 1, 5.1)

## Five principles

| Principle | Means |
|---|---|
| One stage, one job | A stage does one step and writes to its own folder |
| Plain text as the interface | Stages hand over markdown or JSON |
| Layered context loading | A stage loads only what it needs |
| Every output is an edit surface | A person can change any output before the next stage reads it |
| Configure the factory, not the product | Set the workspace up once. Every run reuses it |

(3.1)

## Five layers

| Layer | File | Question | Size |
|---|---|---|---|
| 0 | Identity file | Where am I? | About 800 tokens |
| 1 | Workspace `CONTEXT.md` | Where do I go? | About 300 tokens |
| 2 | Stage `CONTEXT.md` | What do I do? | 200 to 500 tokens |
| 3 | Reference material | What rules apply? | 500 to 2,000 tokens |
| 4 | Working artifacts | What am I working with? | Varies |

A stage loads 2,000 to 8,000 tokens in total, against 30,000 to 50,000 for one prompt with everything. A large reference collection may route inside itself with its own index. (3.2)

## Stage contracts

Inputs, Process, Outputs. The Inputs table names exactly which files to load. The contract is the assistant's instruction and the person's documentation at once. Output of stage N is the input of stage N+1. (3.2, 3.3)

## Setup questionnaire

A workspace is configured once through a questionnaire. Here: `SETUP.md`. (3.2)

## Limits the paper names

- Tested on one model family. Model-agnostic by design, not by test. (4.6, 5.4)
- Not for agents in tight loops, many users running one pipeline at once, or automatic branching mid-pipeline. (5.2)

## Edit the source

Editing an output fixes one run. Editing the source fixes every run. A recurring edit means a contract or reference file is underspecified. The paper proposes surfacing a source change at three repeats. Here: `operations/corrections.md`. (6.3)

Where this brain departs: [Departures](/design/departures.md).
