#!/usr/bin/env python3
"""Open actions of one owner, as the snapshot.json a personal focus list reads.
Optional, Claude only: the focus list is an artifact page. See the review command, Part 2.

Usage, from the repo root or a worktree:
  python3 skills/brain/brain-commands/scripts/focus_snapshot.py --me Alex > /tmp/focus/snapshot.json

An action counts when its Status is Open and the Owner column holds the name,
alone or with others. Rules for the register: operations/actions.md.
"""

import argparse
import datetime
import json
import re
import sys

DATE = re.compile(r"\d{4}-\d\d-\d\d")
LINK = re.compile(r"\[([^\]]+)\]\([^)]+\)")
CELL = re.compile(r"(?<!\\)\|")


def clean(text):
    return LINK.sub(r"\1", text).strip()


def rows(path, me):
    out = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if not re.match(r"^\| A\d+ ", line):
                continue
            cells = [c.strip().replace("\\|", "|") for c in CELL.split(line.strip().strip("|"))]
            if len(cells) < 8:
                continue
            num, action, owner, due, belongs, status = cells[:6]
            if status != "Open" or me.lower() not in owner.lower():
                continue
            m = DATE.match(due)
            out.append(
                {
                    "id": num,
                    "text": clean(action),
                    "owner": owner,
                    "belongs": clean(belongs),
                    "due": m.group(0) if m else "",
                    "dueNote": due[10:].lstrip("., ") if m else "",
                }
            )
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--me", required=True, help="First name as in the Owner column")
    ap.add_argument("--register", default="operations/actions.md")
    args = ap.parse_args()
    data = {
        "asof": datetime.date.today().isoformat(),
        "me": args.me,
        "actions": rows(args.register, args.me),
    }
    json.dump(data, sys.stdout, ensure_ascii=False, separators=(",", ":"))


if __name__ == "__main__":
    main()
