---
series: {{series-slug}}
# Keep the double quotes on name and cadence. A time such as 10:00 is a colon, and an unquoted colon breaks the front matter.
name: "{{Meeting name}}"
cadence: "{{e.g. weekly, Tuesday 10:00, 60 min}}"
id-prefix: {{2 or 3 letters, e.g. WS}}
# When it happens, in the form the week overview reads. Change it with cadence. Format: skills/brain/brain-commands/references/views.md, Week.
slots: "{{e.g. Tue 10:00-11:00 every 1w}}"
---

# {{Meeting name}}

## Purpose

{{One or two lines: why this meeting exists and what it is for. If it stops producing this, it should be cancelled.}}

## Who

Names spelled as in `knowledge/people/`.

| Name | Role in this meeting | Standing or occasional |
|---|---|---|
| {{Name}} | {{Role}} | Standing |

## Where

{{Room, or the video link that is the same for everyone}}

## Standing agenda

{{The part that repeats every time, in order. Leave it short. If nothing repeats, write "None, the agenda is built from open items each time."}}

1. {{Item}}

## Out of scope

- {{What deliberately does not belong here, and which meeting it belongs to instead.}}

## Notes

Occurrences live in this folder as `YYYY-MM-DD.md`. Open items live in `agenda.md`.
