---
okf_version: "0.3"
title: "{{REPO_NAME}} knowledge"
description: "{{KNOWLEDGE_DESCRIPTION}}"
---

# How this folder works

This folder is an Open Knowledge Format bundle. Every file except `index.md` and `log.md` starts with front matter that has a `type`. Each folder has an `index.md` with one line per file or subfolder. Links between knowledge files start at this folder: `/clients/example-client.md`. Rules: [OKF in this brain](/design/okf.md).

A knowledge domain is one folder with its own `index.md`. The route table points at the index. The index points at one file.

# Domains

* [Clients](/clients/) - one file per client
* [People](/people/) - one file per person
* [Design](/design/) - how this brain is built and why
