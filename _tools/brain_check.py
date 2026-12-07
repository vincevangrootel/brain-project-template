#!/usr/bin/env python3
"""Run the checks a brain must pass. Stdlib only. Run from the repo root:

    python3 _tools/brain_check.py            a brain in use: every check
    python3 _tools/brain_check.py --setup    skip the placeholder check (before SETUP.md is done)
    python3 _tools/brain_check.py --git      also run _tools/agent-git.sh check

Exit code 0 when every check passes, 1 otherwise. The checks are listed in SETUP.md, Checks.
Two checks are by hand and are only reminded here: the cold-open test per assistant, and the
search for references to other brains.
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMITS = {"IDENTITY.md": 880, "CONTEXT.md": 550}  # tokens: about 800, and 300 to 500, plus 10 percent
SLOT = re.compile(r"\{\{[A-Za-z_ ]+\}\}")
TEMPLATES = re.compile(r"(^|/)(_template-[^/]*|[^/]*-template\.[a-z]+)$")
SKIP_DIRS = {".git", "_wt", "_local", "node_modules", "__pycache__"}
RESERVED = {"index.md", "log.md"}
# Double braces that are not setup slots: the convention itself, and a runtime marker in a skill.
NOT_SLOTS = {
    ("_config/conventions.md", "{{LIKE_THIS}}"),
    ("skills/brain/brain-agenda-dashboard/references/template.html", "{{TITLE}}"),
    ("skills/brain/brain-agenda-dashboard/scripts/build_dashboard.py", "{{TITLE}}"),
}


def tracked():
    try:
        out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--cached", "--others", "--exclude-standard"], capture_output=True, text=True, check=True).stdout
        return [ROOT / p for p in out.splitlines()]
    except (subprocess.CalledProcessError, FileNotFoundError):
        return [p for p in ROOT.rglob("*") if p.is_file() and not (set(p.relative_to(ROOT).parts) & SKIP_DIRS)]


def rel(p):
    return p.relative_to(ROOT).as_posix()


def tokens(path):
    return len(path.read_text(encoding="utf-8")) // 4


def front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return m.group(1) if m else None


def check_slots(files, fails):
    for p in files:
        r = rel(p)
        if TEMPLATES.search(r) or r in ("_tools/brain_check.py", "_tools/fill-slots.sh"):
            continue
        if p.suffix not in (".md", ".env", ".json", ".sh", ".py", ".ts", ".html", ".txt", ""):
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for n, line in enumerate(text.splitlines(), 1):
            for m in SLOT.finditer(line):
                if (r, m.group(0)) in NOT_SLOTS:
                    continue
                fails.append(f"slot {m.group(0)} left in {r}:{n}")


def check_sizes(fails):
    for name, limit in LIMITS.items():
        p = ROOT / name
        if not p.exists():
            fails.append(f"{name} is missing")
            continue
        t = tokens(p)
        if t > limit:
            fails.append(f"{name} is about {t} tokens, over {limit}")


def check_knowledge(fails):
    base = ROOT / "knowledge"
    if not base.is_dir():
        fails.append("knowledge/ is missing")
        return
    for d in [base] + [p for p in base.rglob("*") if p.is_dir()]:
        if not (d / "index.md").exists():
            fails.append(f"no index.md in {rel(d)}/")
    for p in base.rglob("*.md"):
        if p.name in RESERVED:
            if p.name == "index.md" and p.parent != base and front_matter(p.read_text(encoding="utf-8")):
                fails.append(f"{rel(p)} has front matter. Only the root index.md may")
            continue
        fm = front_matter(p.read_text(encoding="utf-8"))
        if fm is None:
            fails.append(f"{rel(p)} has no front matter")
            continue
        if not re.search(r"^type:\s*\S", fm, re.M):
            fails.append(f"{rel(p)} has no type in its front matter")
        for line in fm.splitlines():
            k, sep, v = line.partition(":")
            v = v.strip()
            if sep and v and v[0] not in "\"'[{" and ": " in v:
                fails.append(f"{rel(p)}: unquoted colon in '{k.strip()}'")


def check_routes(fails):
    p = ROOT / "CONTEXT.md"
    if not p.exists():
        return
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|") or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 3 or cells[0] in ("User wants",):
            continue
        for path in re.findall(r"`([^`]+)`", cells[-1]):
            if any(ch in path for ch in "<{*") or " " in path or "/" not in path:
                continue
            if not (ROOT / path).exists():
                fails.append(f"route table points at {path}, which does not exist")


def check_adapters(fails):
    claude = ROOT / "CLAUDE.md"
    if claude.exists() and "@AGENTS.md" not in claude.read_text(encoding="utf-8"):
        fails.append("CLAUDE.md does not import @AGENTS.md")
    for name in ("AGENTS.md", "CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md"):
        if not (ROOT / name).exists():
            fails.append(f"adapter {name} is missing")


def check_git(fails):
    r = subprocess.run(["bash", str(ROOT / "_tools" / "agent-git.sh"), "check"], capture_output=True, text=True, cwd=ROOT)
    if r.returncode != 0 or "auth:     ok" not in r.stdout:
        fails.append("_tools/agent-git.sh check did not pass: " + (r.stdout + r.stderr).strip().splitlines()[-1])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--setup", action="store_true", help="skip the placeholder check")
    ap.add_argument("--git", action="store_true", help="also run the wrapper check")
    a = ap.parse_args()
    fails = []
    files = tracked()
    if not a.setup:
        check_slots(files, fails)
    check_sizes(fails)
    check_knowledge(fails)
    check_routes(fails)
    check_adapters(fails)
    if a.git:
        check_git(fails)
    for f in fails:
        print("FAIL " + f)
    print(f"{len(fails)} failed." if fails else "All automatic checks pass.")
    print("By hand: the cold-open test per assistant, and the search for references to other brains (SETUP.md, Checks).")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
