#!/usr/bin/env python3
"""Build the agenda dashboard for one meeting series.

Run from the repo root:
    python3 skills/brain/brain-agenda-dashboard/scripts/build_dashboard.py weekly-sync

Reads   operations/meetings/<series>/agenda.md, operations/meetings/<series>/series.md,
        operations/actions.md, and the curation file
        skills/brain/brain-agenda-dashboard/references/<series>.json
Writes  operations/meetings/<series>/dashboard.html
Python 3.8 or newer, standard library only.
"""

import argparse
import datetime
import json
import os
import re
import sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def rows(path, prefix):
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if re.match(r"^\| " + prefix + r"\d+ \|", line):
                out.append([x.strip() for x in line.strip().strip("|").split("|")])
    return out


def clean(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    return s.replace("\u2014", ",").replace("\u2013", "-")


def front(path, key):
    with open(path, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^" + key + r':\s*"?(.*?)"?\s*$', line)
            if m:
                return m.group(1)
    return ""


def first_sentence(text, limit=80):
    s = re.split(r"(?<=[.?!:])\s", text, maxsplit=1)[0].rstrip(".:")
    return s if len(s) <= limit else s[: limit - 3].rstrip() + "..."


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("series", help="series folder name, for example weekly-sync")
    ap.add_argument("--date", help="today, YYYY-MM-DD. Default: the system date")
    a = ap.parse_args()

    today = datetime.date.fromisoformat(a.date) if a.date else datetime.date.today()
    folder = os.path.join("operations", "meetings", a.series)
    agenda = os.path.join(folder, "agenda.md")
    series = os.path.join(folder, "series.md")
    if not os.path.isfile(agenda):
        sys.exit("No agenda at " + agenda + ". Run from the repo root, with a series folder name.")
    prefix = front(series, "id-prefix") or sys.exit("No id-prefix in " + series)
    name = front(series, "name") or a.series
    updated = front(agenda, "updated")

    cur_path = os.path.join(SKILL, "references", a.series + ".json")
    cur = json.load(open(cur_path, encoding="utf-8")) if os.path.isfile(cur_path) else {}
    themes = cur.get("themes", [])
    flags = cur.get("flags", {})
    meta = cur.get("items", {})

    actions = {r[0]: r for r in rows(os.path.join("operations", "actions.md"), "A")}

    def overdue(due, status):
        m = re.match(r"(\d{4}-\d{2}-\d{2})", due)
        return status == "Open" and m is not None and datetime.date.fromisoformat(m.group(1)) < today

    items, unsorted = [], []
    for r in rows(agenda, prefix):
        refs = sorted(set(re.findall(r"\bA\d+\b", r[1])), key=lambda x: int(x[1:]))
        linked = []
        for ref in refs:
            if ref in actions:
                x = actions[ref]
                linked.append(
                    dict(
                        id=ref,
                        text=clean(x[1]),
                        owner=x[2],
                        belongs=clean(x[4]),
                        due=x[3],
                        status=x[5],
                        overdue=overdue(x[3], x[5]),
                    )
                )
        st = r[5]
        status = "Open" if st in ("Open", "Scheduled") else ("Dropped" if st.startswith("Dropped") else "Discussed")
        m = meta.get(r[0], {})
        if status == "Open" and not m:
            unsorted.append(r[0])
        try:
            age = (today - datetime.date.fromisoformat(r[3])).days
        except ValueError:
            age = 0
        items.append(
            dict(
                id=r[0],
                n=int(r[0][len(prefix) :]),
                title=clean(m.get("title") or first_sentence(clean(r[1]))),
                theme=m.get("theme", "unsorted"),
                flag=m.get("flag", "unsorted"),
                next=clean(m.get("next", "")),
                text=clean(r[1]),
                by=r[2],
                on=r[3],
                age=age,
                src=clean(r[4]),
                status=status,
                raw_status=st,
                outcome=clean(r[6]) if len(r) > 6 else "",
                actions=linked,
            )
        )

    if unsorted:
        themes = themes + [
            {"key": "unsorted", "name": "Not sorted yet", "note": "Add these items to the curation file."}
        ]
        flags = dict(flags, unsorted="Not sorted yet")

    data = dict(
        series=a.series,
        name=name,
        prefix=prefix,
        today=today.isoformat(),
        weekday=today.strftime("%a"),
        updated=updated,
        themes=themes,
        flags=flags,
        items=items,
    )
    tpl = open(os.path.join(SKILL, "references", "template.html"), encoding="utf-8").read()
    out = tpl.replace("/*DATA*/null", json.dumps(data, ensure_ascii=False)).replace("{{TITLE}}", name + " Open Items")
    dest = os.path.join(folder, "dashboard.html")
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    n_open = sum(i["status"] == "Open" for i in items)
    print("Wrote %s: %d items, %d open." % (dest, len(items), n_open))
    if unsorted:
        print("Not in the curation file yet: " + ", ".join(unsorted))
    gone = sorted(set(meta) - {i["id"] for i in items if i["status"] == "Open"}, key=lambda x: int(x[len(prefix) :]))
    if gone:
        print("In the curation file but no longer open (can be removed): " + ", ".join(gone))


if __name__ == "__main__":
    main()
