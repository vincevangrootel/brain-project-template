#!/usr/bin/env bash
# Fill the setup slots that come straight from _config/brain.env, in every tracked text file:
# {{REPO_NAME}}, {{REPO_SLUG}}, {{COMMAND_PREFIX}}, {{FILE_STORE}}, {{TIMEZONE}}.
# Run once by SETUP.md, from the repo root, after brain.env is filled. Other slots are filled by
# the assistant with the owner, one by one. Lists what is left at the end.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
ENV="_config/brain.env"
val() { sed -n "s/^$1=//p" "$ENV" | head -n 1; }
for k in REPO_NAME REPO_SLUG COMMAND_PREFIX FILE_STORE TIMEZONE; do
  v="$(val "$k")"
  case "$v" in ''|*'{{'*) echo "Fill $k in $ENV first."; exit 1;; esac
done
git ls-files -z --cached --others --exclude-standard | while IFS= read -r -d '' f; do
  [ -f "$f" ] || continue
  case "$f" in _tools/fill-slots.sh) continue;; esac
  grep -Iq . "$f" 2>/dev/null || continue
  grep -q '{{' "$f" || continue
  for k in REPO_NAME REPO_SLUG COMMAND_PREFIX FILE_STORE TIMEZONE; do
    v="$(val "$k" | sed 's/[&|]/\\&/g')"
    sed -i.bak "s|{{$k}}|$v|g" "$f" && rm -f "$f.bak"
  done
done
echo "Filled the slots from $ENV. Slots still open:"
left="$(git grep --untracked -n -o '{{[A-Z_]*}}' -- . ':(exclude)_config/owners/*-template.*' ':(exclude)operations/meetings/_template-*' ':(exclude)_tools/fill-slots.sh' ':(exclude)_tools/brain_check.py' ':(exclude)skills/brain/brain-agenda-dashboard/*' || true)"
if [ -n "$left" ]; then printf '%s\n' "$left"; else echo "None."; fi
