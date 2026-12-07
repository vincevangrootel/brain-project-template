#!/usr/bin/env python3
"""Tests for brain_views.py. Builds a tiny repo in a temp folder.
Run: python3 skills/brain/brain-commands/scripts/test_brain_views.py
"""

import contextlib
import datetime as dt
import io
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import brain_views as bv  # noqa: E402

HEAD = "| # | Action | Owner | Due | Belongs to | Status | Closed on | Outcome |\n|---|---|---|---|---|---|---|---|\n"
ACTIONS = (
    HEAD
    + "\n".join(
        [
            "| A4 | Overdue thing. [Alpha](meetings/alpha/2026-09-01.md) | Alex | 2026-10-01 | example-client | Open |  |  |",
            "| A3 | Due on Friday | Sam | 2026-10-16 | offsite | Open |  |  |",
            "| A2 | Old, no date. Second sentence. [Alpha](meetings/alpha/2026-08-01.md) | Alex, Sam |  Not set |  | Open |  |  |",
            "| A1 | Closed | Alex | Not set | offsite | Done | 2026-10-02 | Sent |",
            "| A5 | Tracked one | Sam | Not set | offsite | In tracker | 2026-10-03 | [T-9](https://x/T-9) |",
        ]
    )
    + "\n"
)
SERIES = '---\nseries: alpha\nname: "Alpha Meeting"\ncadence: "every 2 weeks"\nslots: "Thu 10:00-10:30 every 2w from 2026-10-01"\nid-prefix: AL\n---\n# Alpha\n'
AGENDA = (
    "| # | Item | Raised by | Raised on | Raised in | Status | Discussed in |\n|---|---|---|---|---|---|---|\n"
    "| AL2 | New item. More. | Alex | 2026-10-10 | n | Scheduled 2026-10-15 | |\n"
    "| AL1 | Old item | Alex | 2026-09-01 | n | Open | |\n"
    "| AL0 | Done item | Alex | 2026-08-01 | n | Discussed | |\n"
)


def make_repo():
    root = Path(tempfile.mkdtemp())
    (root / "operations" / "meetings" / "alpha").mkdir(parents=True)
    (root / "_config").mkdir()
    (root / "_config" / "brain.env").write_text("COMMAND_PREFIX=xyz\n", encoding="utf-8")
    (root / "operations" / "actions.md").write_text("---\nupdated: x\n---\n\n## Register\n\n" + ACTIONS, encoding="utf-8")
    (root / "operations" / "meetings" / "alpha" / "series.md").write_text(SERIES, encoding="utf-8")
    (root / "operations" / "meetings" / "alpha" / "agenda.md").write_text(AGENDA, encoding="utf-8")
    (root / "operations" / "meetings" / "alpha" / "2026-10-01.md").write_text("note", encoding="utf-8")
    return root


TODAY = dt.date(2026, 10, 14)


class Views(unittest.TestCase):
    def setUp(self):
        self.root = make_repo()
        bv.PREFIX = bv.read_prefix(self.root)

    def week(self, monday=dt.date(2026, 10, 12)):
        return bv.week_view(self.root, TODAY, monday, "Alex")

    def test_prefix_from_brain_env(self):
        self.assertEqual(bv.PREFIX, "xyz")
        self.assertIn("`/xyz:actions`", self.week())

    def test_week_title_and_meeting(self):
        out = self.week()
        self.assertIn("# Week 42: Mon 2026-10-12 to Fri 2026-10-16", out)
        self.assertIn("**Thu 2026-10-15**", out)
        self.assertIn("10:00-10:30 Alpha Meeting (AL): 2 open items, 1 carried", out)
        self.assertIn("Scheduled: AL2 New item.", out)

    def test_week_off_rhythm_has_no_meeting(self):
        meetings = self.week(dt.date(2026, 10, 19)).split("## Yours")[0]
        self.assertNotIn("Alpha Meeting", meetings)

    def test_week_actions(self):
        out = self.week()
        yours, others = out.split("## Others")
        self.assertIn("| A4 | Overdue thing | Alex | example-client | 2026-10-01 |", yours)
        self.assertIn("### Due this week (0)", yours)
        self.assertIn("| A3 | Due on Friday | Sam | offsite | 2026-10-16 |", others)
        self.assertIn("0 open actions without an owner, 1 open action without a Belongs to", out)

    def test_actions_sections_and_dedupe(self):
        out = bv.actions_view(self.root, TODAY, "Alex", "", "", False, False)
        self.assertIn("3 open, 2 yours (Alex). 1 in tracker", out)
        self.assertIn("### Overdue (1)", out)
        self.assertIn("### Due in the next 7 workdays (until 2026-10-23) (1)", out)
        self.assertIn("## Needs a call: no owner or no Belongs to (1)", out)
        self.assertIn("| A2 | Old, no date | Alex, Sam | none |", out)
        self.assertIn("## Stale (0)", out)
        self.assertIn("| A5 | Tracked one | Sam | offsite |", out)

    def test_stale_reads_the_note_date_in_the_action(self):
        rows = bv.load_actions(self.root, [])
        a2 = [a for a in rows if a.num == "A2"][0]
        self.assertEqual(a2.source_date, dt.date(2026, 8, 1))

    def test_filters(self):
        out = bv.actions_view(self.root, TODAY, "Alex", "sam", "", False, False)
        self.assertNotIn("A4", out)
        self.assertIn("A3", out)
        out = bv.actions_view(self.root, TODAY, "Alex", "", "example-client", False, False)
        self.assertIn("A4", out)
        self.assertNotIn("| A3 ", out)

    def test_workdays_skip_weekends(self):
        self.assertEqual(bv.add_workdays(dt.date(2026, 10, 14), 7), dt.date(2026, 10, 23))
        self.assertEqual(bv.add_workdays(dt.date(2026, 10, 16), 1), dt.date(2026, 10, 19))

    def test_overdue_only_and_no_me(self):
        out = bv.actions_view(self.root, TODAY, "", "", "", True, False)
        self.assertIn("## Everyone", out)
        self.assertIn("### Overdue (1)", out)
        self.assertNotIn("### Due in", out)

    def test_main_runs(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            bv.main(["actions", "--root", str(self.root), "--today", "2026-10-14", "--all"])
        self.assertIn("## In tracker (1)", buf.getvalue())

    def test_conflict_markers_stop(self):
        p = self.root / "operations" / "actions.md"
        p.write_text(p.read_text() + "<<<<<<< x\n", encoding="utf-8")
        with self.assertRaises(SystemExit):
            bv.actions_view(self.root, TODAY, "", "", "", False, False)

    def test_missing_slots_is_reported(self):
        p = self.root / "operations" / "meetings" / "alpha" / "series.md"
        p.write_text(SERIES.replace('slots: "Thu 10:00-10:30 every 2w from 2026-10-01"\n', ""), encoding="utf-8")
        self.assertIn("no 'slots'", self.week())


class Help(unittest.TestCase):
    """Every command folder is in help.md, and the other way round."""

    def test_commands_match(self):
        plugin = Path(__file__).parent.parent
        top = (plugin / "references" / "help.md").read_text(encoding="utf-8").split("## Say it in words")[0]
        in_help = set(re.findall(r"^\| `/\{\{COMMAND_PREFIX\}\}:(\w+)|^\| `/[a-z0-9-]+:(\w+)", top, re.M))
        in_help = {a or b for a, b in in_help}
        in_skills = {p.parent.name for p in (plugin / "skills").glob("*/SKILL.md")}
        self.assertEqual(in_skills, in_help)

    def test_skill_names_match_folder(self):
        plugin = Path(__file__).parent.parent
        for p in (plugin / "skills").glob("*/SKILL.md"):
            name = re.search(r"^name: (\S+)$", p.read_text(encoding="utf-8"), re.M).group(1)
            self.assertEqual(name, p.parent.name)


if __name__ == "__main__":
    unittest.main()
