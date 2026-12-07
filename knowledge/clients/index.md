# Clients

One line per client. "Which clients do we have?" is answered here.

* {{CLIENT_LINES}}

A client file: `/clients/<client-slug>.md`, type `Client`. It holds who they are, sector, contacts as links to people files, status, and a link to the client's folder in the file store as `resource`.

```
---
type: Client
title: "Example Client"
description: "One line on who they are and what we do for them."
tags: [example]
resource: https://link-to-the-folder-in-the-file-store
---
```
