---
title: "Action register"
updated: "{{SETUP_DATE}}"
---

# Action register

Every action someone still has to do, newest first. This is the live state of an action. The note that agreed it stays as the record and is not edited.

Add a row in the same commit as the note that agreed it. Never delete a row. Change its status. Name an action by its number and its text: "A12 Book the venue for the spring offsite".

## Columns

| Column | What goes in |
|---|---|
| # | A1, A2, and so on. Never reused |
| Action | What, in one sentence. End with a link to the note that agreed it, when there is one |
| Owner | First names, comma separated. "Not set" until someone takes it |
| Due | YYYY-MM-DD, or "Not set" |
| Belongs to | What it serves: a client, an engagement, a meeting series or a workstream. A slug or a link |
| Status | See below |
| Closed on | YYYY-MM-DD, when the status leaves Open |
| Outcome | One line and a link. Never the reasoning |

## Status

| Status | Means | Also fill in |
|---|---|---|
| Open | Agreed, not done | |
| Done | Finished | Closed on, Outcome |
| Dropped | Will not be done | Closed on, Outcome: one line on why |
| Moved | Replaced by another action here | Closed on, Outcome: the new action's number and text |
| In tracker | Only when `README.md`, Tracker, names one. The tracker holds it from here | Closed on, Outcome: the tracker link |

## Outcome

The result lives where that kind of thing lives. The outcome says where.

| The action produced | Save it in | Outcome says |
|---|---|---|
| Nothing beyond "done" | Nothing else | What was done, for example "Sent" |
| A decision | `decisions.md`, next number | "See D4 Venue is the river hall" |
| Something to discuss | The `agenda.md` of the meeting it belongs to | "Raised as WS3 Offsite budget" |
| A document, a page, a rule | Its home in the repo or the file store | A link |

## Register

| # | Action | Owner | Due | Belongs to | Status | Closed on | Outcome |
|---|---|---|---|---|---|---|---|
