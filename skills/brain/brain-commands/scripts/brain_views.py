#!/usr/bin/env python3
"""Fixed-layout views for the week and actions commands of the brain.

Reads the repo files only: operations/actions.md, operations/meetings/*/series.md,
agenda.md and the dated notes. Prints markdown for the chat. Stdlib only.

Run from the repo root (or a worktree):
    python3 skills/brain/brain-commands/scripts/brain_views.py week [--next | --week N | --date YYYY-MM-DD] [--me NAME]
    python3 skills/brain/brain-commands/scripts/brain_views.py actions [--me NAME] [--owner NAME] [--belongs SLUG]
                                                                      [--overdue] [--all]

Both accept --today YYYY-MM-DD (tests, dry runs) and --root PATH.
The command prefix in the output comes from _config/brain.env.
The layout lives in skills/brain/brain-commands/references/views.md. Change both together.
"""

import argparse
import datetime as dt
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
STALE_DAYS = 28
SOON_WORKDAYS = 7
DATE = r"\d{4}-\d{2}-\d{2}"
COLS = 8  # #, Action, Owner, Due, Belongs to, Status, Closed on, Outcome
PREFIX = "brain"


def read_prefix(root):
    env = Path(root) / "_config" / "brain.env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if line.startswith("COMMAND_PREFIX="):
                v = line.split("=", 1)[1].strip()
                if v and "{{" not in v:
                    return v
    return "brain"


def cmd(name):
    return f"`/{PREFIX}:{name}`"


# ---------- parsing ----------


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line)]


def front_matter(text):
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    fm = {}
    if m:
        for line in m.group(1).splitlines():
            k, sep, v = line.partition(":")
            if sep:
                fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm


def plain(text):
    """Markdown links to their text, backticks and bold removed."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return text.replace("`", "").replace("**", "").strip()


def link_text(cell):
    m = re.search(r"\[([^\]]+)\]\([^)]*\)", cell)
    return m.group(1).strip() if m else cell.strip()


def short(text, n=100):
    t = plain(text)
    m = re.match(r"^(.+?[.!?])(\s|$)", t)
    if m and len(m.group(1)) >= 12:
        t = m.group(1)
    t = t.rstrip(".")
    if len(t) > n:
        t = t[: n - 1].rsplit(" ", 1)[0].rstrip(",;:") + "..."
    return t


def to_date(s):
    m = re.match(DATE, s.strip()) if s else None
    return dt.date.fromisoformat(m.group(0)) if m else None


def monday_of(d):
    return d - dt.timedelta(days=d.weekday())


def add_workdays(d, n):
    """The date n workdays after d. Saturdays and Sundays do not count. Public holidays are not known."""
    while n > 0:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            n -= 1
    return d


def due_blocks(out, op, today, end, me, used, due_label, cols, overdue_only=False):
    """Yours first, then Others. Each: Overdue, then due from today to end. An action shows once."""
    if me:
        groups = [(f"Yours ({me})", [a for a in op if a.mine(me)]), ("Others", [a for a in op if not a.mine(me)])]
    else:
        groups = [("Everyone", op)]
    for title, rows in groups:
        out.append(f"## {title}")
        subs = [("Overdue", lambda a: a.due and a.due < today)]
        if not overdue_only:
            subs.append((due_label, lambda a: a.due and today <= a.due <= end))
        for sub, sel in subs:
            rs = [a for a in rows if sel(a) and a.num not in used]
            used.update(a.num for a in rs)
            out.append(f"### {sub} ({len(rs)})")
            out.extend(table(sorted(rs, key=sort_key(me)), cols) or ["None."])
            out.append("")


def count(n, word):
    return f"{n} {word}" + ("" if n == 1 else "s")


def fmt_day(d):
    return f"{DAYS[d.weekday()]} {d.isoformat()}"


# ---------- actions ----------


@dataclass
class Action:
    num: str
    text: str
    owner: str
    due: dt.date
    due_raw: str
    belongs: str
    status: str
    outcome: str
    source_date: dt.date

    @property
    def n(self):
        return int(self.num[1:])

    def owners(self):
        return [o.strip() for o in self.owner.split(",") if o.strip()]

    def has_owner(self):
        return bool(self.owners()) and self.owner.lower() != "not set"

    def mine(self, me):
        return bool(me) and any(o.lower().startswith(me.lower()) for o in self.owners())


def load_actions(root, warnings):
    path = root / "operations" / "actions.md"
    if not path.exists():
        sys.exit(f"Not found: {path}. Run from the repo root.")
    text = path.read_text(encoding="utf-8")
    if re.search(r"^(<<<<<<<|>>>>>>>)", text, re.M):
        sys.exit("operations/actions.md has conflict markers. Resolve the conflict first.")
    rows = []
    for line in text.splitlines():
        if not re.match(r"^\|\s*A\d+\s*\|", line):
            continue
        c = split_row(line)
        if len(c) != COLS:
            warnings.append(f"{c[0]}: {len(c)} cells, expected {COLS}. Row skipped.")
            continue
        links = re.findall(r"\]\(([^)]*)\)", c[1])
        dated = [m.group(0) for u in links if (m := re.search(DATE, u))]
        rows.append(
            Action(
                num=c[0],
                text=c[1],
                owner=c[2],
                due=to_date(c[3]),
                due_raw=c[3],
                belongs=link_text(c[4]),
                status=c[5],
                outcome=c[7],
                source_date=to_date(dated[0]) if dated else None,
            )
        )
    return rows


def flags(a):
    f = []
    if not a.has_owner():
        f.append("no owner")
    if not a.belongs:
        f.append("no belongs to")
    if a.due is None:
        f.append("no due date")
    return ", ".join(f)


def action_text(a):
    return short(a.text)


def table(rows, cols=("A", "Action", "Owner", "Belongs to", "Due", "Flags")):
    if not rows:
        return []
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for a in rows:
        cells = {
            "A": a.num,
            "Action": action_text(a),
            "Owner": a.owner or "none",
            "Belongs to": a.belongs or "none",
            "Due": a.due.isoformat() if a.due else "not set",
            "Flags": flags(a),
            "Age": f"{AGE[a.num]} days" if a.num in AGE else "",
        }
        out.append("| " + " | ".join(cells[c] for c in cols) + " |")
    return out


AGE = {}


def sort_key(me):
    return lambda a: (not a.mine(me), a.due or dt.date.max, -a.n)


# ---------- meetings ----------

SLOT = re.compile(
    r"^(?P<day>Mon|Tue|Wed|Thu|Fri|Sat|Sun)\s+(?P<start>\d\d:\d\d)(?:-(?P<end>\d\d:\d\d))?\s+every\s+(?P<n>\d+)w"
    r"(?:\s+from\s+(?P<from>" + DATE + r"))?(?:\s+until\s+(?P<until>" + DATE + r"))?$"
)
ON = re.compile(r"^on\s+(?P<date>" + DATE + r")(?:\s+(?P<start>\d\d:\d\d)(?:-(?P<end>\d\d:\d\d))?)?$")


@dataclass
class Item:
    id: str
    text: str
    raised_on: dt.date
    state: str
    sched_date: dt.date
    sched_time: str


@dataclass
class Series:
    slug: str
    name: str
    prefix: str
    slots_raw: str
    notes: list = field(default_factory=list)
    items: list = field(default_factory=list)


def load_series(root, warnings):
    base = root / "operations" / "meetings"
    out = []
    for d in sorted(p for p in base.iterdir() if p.is_dir()):
        sf = d / "series.md"
        if not sf.exists():
            continue
        fm = front_matter(sf.read_text(encoding="utf-8"))
        s = Series(d.name, fm.get("name", d.name), fm.get("id-prefix", ""), fm.get("slots", ""))
        s.notes = sorted(
            dt.date.fromisoformat(m.group(1)) for f in d.iterdir() if (m := re.match(r"^(" + DATE + r")\.md$", f.name))
        )
        af = d / "agenda.md"
        if af.exists():
            for line in af.read_text(encoding="utf-8").splitlines():
                if not re.match(r"^\|\s*[A-Z]{1,3}\d+\s*\|", line):
                    continue
                c = split_row(line)
                if len(c) < 6:
                    warnings.append(f"{d.name}/agenda.md {c[0]}: {len(c)} cells, expected 7. Row skipped.")
                    continue
                st = c[5]
                m = re.match(r"^(Open|Scheduled|Discussed|Dropped)\b\s*(?:(" + DATE + r"))?\s*(\d\d:\d\d)?", st)
                if not m:
                    warnings.append(f"{d.name}/agenda.md {c[0]}: unknown status '{st}'.")
                    continue
                s.items.append(Item(c[0], c[1], to_date(c[3]), m.group(1), to_date(m.group(2) or ""), m.group(3) or ""))
        out.append(s)
    return out


def occurrences(s, monday, warnings):
    """[(date, start, end, extra)] for this series in the week starting monday."""
    res = []
    raw = s.slots_raw.strip()
    if not raw:
        warnings.append(f"{s.name}: no 'slots' in series.md front matter. Not in the week view.")
        return res
    if raw.lower() == "irregular":
        return res
    for part in [p.strip() for p in raw.split(";") if p.strip()]:
        on = ON.match(part)
        if on:
            d = dt.date.fromisoformat(on.group("date"))
            if monday <= d <= monday + dt.timedelta(days=6):
                res.append((d, on.group("start") or "", on.group("end") or "", False))
            continue
        m = SLOT.match(part)
        if not m:
            warnings.append(f"{s.name}: cannot read slot '{part}'.")
            continue
        n = int(m.group("n"))
        d = monday + dt.timedelta(days=DAYS.index(m.group("day")))
        if m.group("from"):
            f = dt.date.fromisoformat(m.group("from"))
            if d < f:
                continue
            if ((monday - monday_of(f)).days // 7) % n != 0:
                continue
        elif n > 1:
            warnings.append(f"{s.name}: slot '{part}' has no 'from' date. Rhythm unknown.")
            continue
        if m.group("until") and d > dt.date.fromisoformat(m.group("until")):
            continue
        res.append((d, m.group("start"), m.group("end") or "", False))
    return res


def week_view(root, today, monday, me):
    warnings = []
    actions = load_actions(root, warnings)
    series = load_series(root, warnings)
    sunday = monday + dt.timedelta(days=6)
    iso = monday.isocalendar()
    out = [f"# Week {iso[1]}: {fmt_day(monday)} to {fmt_day(monday + dt.timedelta(days=4))}", ""]
    out.append(
        f"Today is {fmt_day(today)}. Meetings come from each series' slots and last note. Moves and cancellations are not in the repo."
    )
    out.append("")

    # meetings per day
    by_day = {monday + dt.timedelta(days=i): [] for i in range(7)}
    for s in series:
        occ = occurrences(s, monday, warnings)
        slot_dates = {o[0] for o in occ}
        for it in s.items:
            if (
                it.state == "Scheduled"
                and it.sched_date
                and monday <= it.sched_date <= sunday
                and it.sched_date not in slot_dates
            ):
                occ.append((it.sched_date, it.sched_time, "", True))
                slot_dates.add(it.sched_date)
        for d, start, end, extra in occ:
            by_day[d].append((start, s, end, extra))
    out.append("## Meetings")
    for d in sorted(by_day):
        if not by_day[d] and d.weekday() > 4:
            continue
        mark = " (past)" if d < today else " (today)" if d == today else ""
        out.append(f"**{fmt_day(d)}**{mark}")
        if not by_day[d]:
            out.append("- No meeting from the series")
        for start, s, end, extra in sorted(by_day[d], key=lambda x: x[0] or "99"):
            when = f"{start}-{end}" if start and end else start or "time not set"
            label = f"{when} {s.name} ({s.prefix})" + (", extra, an item is scheduled for this date" if extra else "")
            if d < today:
                out.append(f"- {label}")
                continue
            last = s.notes[-1] if s.notes else None
            live = [i for i in s.items if i.state in ("Open", "Scheduled")]
            carried = [i for i in live if last and i.raised_on and i.raised_on < last]
            line = f"- {label}: {count(len(live), 'open item')}, {len(carried)} carried"
            out.append(line)
            for it in live:
                if it.state == "Scheduled" and it.sched_date == d:
                    out.append(f"  - Scheduled: {it.id} {short(it.text, 70)}")
    irregular = [s for s in series if s.slots_raw.strip().lower() == "irregular"]
    if irregular:
        out.append("**No fixed date**")
    for s in irregular:
        last = s.notes[-1].isoformat() if s.notes else "never"
        out.append(f"- Irregular, check the calendar: {s.name} ({s.prefix}), last held {last}")
    out.append("")

    # actions
    op = [a for a in actions if a.status == "Open"]
    due_blocks(out, op, today, sunday, me, set(), "Due this week", ("A", "Action", "Owner", "Belongs to", "Due"))

    # needs a call
    no_owner = [a for a in op if not a.has_owner()]
    no_belongs = [a for a in op if not a.belongs]
    past_sched = [
        (s, i) for s in series for i in s.items if i.state == "Scheduled" and i.sched_date and i.sched_date < today
    ]
    out.append("## Needs a call")
    out.append(
        f"- {count(len(no_owner), 'open action')} without an owner, {count(len(no_belongs), 'open action')} without a Belongs to. Detail: {cmd('actions')}."
    )
    if past_sched:
        out.append("- Agenda items still Scheduled for a date that has passed:")
        for s, i in past_sched:
            out.append(f"  - {i.id} {short(i.text, 70)} (scheduled {i.sched_date.isoformat()}, {s.name})")
    else:
        out.append("- No agenda item is Scheduled for a past date.")
    out += footer(warnings)
    return "\n".join(out)


def footer(warnings):
    if not warnings:
        return []
    return ["", "## Could not read"] + [f"- {w}" for w in warnings]


# ---------- actions view ----------


def actions_view(root, today, me, owner, belongs, only_overdue, show_all):
    warnings = []
    allrows = load_actions(root, warnings)
    for a in allrows:
        if a.source_date:
            AGE[a.num] = (today - a.source_date).days

    def keep(a):
        if owner and not any(o.lower().startswith(owner.lower()) for o in a.owners()):
            return False
        if belongs and belongs.lower() not in a.belongs.lower():
            return False
        return True

    rows = [a for a in allrows if keep(a)]
    op = [a for a in rows if a.status == "Open"]
    tracked = [a for a in rows if a.status == "In tracker"]
    scope = []
    if owner:
        scope.append(f"owner {owner}")
    if belongs:
        scope.append(f"belongs to {belongs}")
    out = [f"# Open actions, {today.isoformat()}" + (f" ({', '.join(scope)})" if scope else ""), ""]
    mine = [a for a in op if a.mine(me)]
    line = f"{len(op)} open"
    if me:
        line += f", {len(mine)} yours ({me})"
    line += f". {len(tracked)} in tracker, tracked there. Overdue means due before today. Workdays are Monday to Friday, public holidays not counted. Stale means no due date and the source note is over {STALE_DAYS} days old."
    out += [line, ""]

    used = set()

    def section(title, rs, cols):
        rs = [a for a in rs if a.num not in used]
        used.update(a.num for a in rs)
        out.append(f"## {title} ({len(rs)})")
        out.extend(table(sorted(rs, key=sort_key(me)), cols) or ["None."])
        out.append("")

    cols = ("A", "Action", "Owner", "Belongs to", "Due", "Flags")
    end = add_workdays(today, SOON_WORKDAYS)
    label = f"Due in the next {SOON_WORKDAYS} workdays (until {end.isoformat()})"
    due_blocks(out, op, today, end, me, used, label, cols, only_overdue)
    if not only_overdue:
        section(
            "Needs a call: no owner or no Belongs to",
            [a for a in op if not a.has_owner() or not a.belongs],
            cols,
        )
        stale = [a for a in op if a.due is None and a.num in AGE and AGE[a.num] > STALE_DAYS]
        stale = sorted(stale, key=lambda a: (not a.mine(me), -AGE[a.num], -a.n))
        rs = [a for a in stale if a.num not in used]
        used.update(a.num for a in rs)
        out.append(f"## Stale ({len(rs)})")
        out.extend(table(rs, ("A", "Action", "Owner", "Belongs to", "Age", "Flags")) or ["None."])
        out.append("")

        rest = [a for a in op if a.num not in used]
        groups = {}
        for a in rest:
            groups.setdefault(a.belongs or "none", []).append(a)
        out.append(f"## The rest, by what it belongs to ({len(rest)})")
        if show_all:
            for k in sorted(groups, key=lambda k: (-len(groups[k]), k)):
                out.append(f"**{k}** ({len(groups[k])})")
                out.extend(table(sorted(groups[k], key=sort_key(me)), ("A", "Action", "Owner", "Due")))
                out.append("")
        else:
            for k in sorted(groups, key=lambda k: (-len(groups[k]), k)):
                out.append(f"- {k}: {len(groups[k])}")
            out.append(f"Full list: {cmd('actions all')}.")
            out.append("")
        if tracked:
            out.append(f"## In tracker ({len(tracked)})")
            out.append("Status lives in the tracker. Not checked here.")
            out.extend(table(sorted(tracked, key=lambda a: -a.n), ("A", "Action", "Owner", "Belongs to")))
            out.append("")
    return "\n".join(out + footer(warnings)).rstrip() + "\n"


# ---------- main ----------


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("week", "actions"):
        sp = sub.add_parser(name)
        sp.add_argument("--root", default=".")
        sp.add_argument("--today")
        sp.add_argument("--me", default="")
    w = sub.choices["week"]
    w.add_argument("--next", action="store_true")
    w.add_argument("--week", type=int)
    w.add_argument("--date")
    a = sub.choices["actions"]
    a.add_argument("--owner", default="")
    a.add_argument("--belongs", default="")
    a.add_argument("--overdue", action="store_true")
    a.add_argument("--all", action="store_true")
    args = p.parse_args(argv)

    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    root = Path(args.root)
    global PREFIX
    PREFIX = read_prefix(root)

    if args.cmd == "week":
        if args.date:
            monday = monday_of(dt.date.fromisoformat(args.date))
        elif args.week:
            monday = dt.date.fromisocalendar(today.isocalendar()[0], args.week, 1)
        else:
            monday = monday_of(today) + dt.timedelta(days=7 if args.next else 0)
        print(week_view(root, today, monday, args.me))
    else:
        print(actions_view(root, today, args.me, args.owner, args.belongs, args.overdue, args.all))


if __name__ == "__main__":
    main()
