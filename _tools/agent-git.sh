#!/usr/bin/env bash
# Git wrapper for an assistant working in this brain. Reads the repo name from _config/brain.env,
# its identity from _local/owner.env and its token from _local/credentials, all in the main
# checkout, the last two outside git. See _config/agent-access.md.
#
#   _tools/agent-git.sh init <owner>       fresh clone only: write _local/owner.env from _config/owners/<owner>.env
#   _tools/agent-git.sh check              is the setup usable
#   _tools/agent-git.sh sync               main checkout: switch to main and pull the latest
#   _tools/agent-git.sh open <topic-slug>  a worktree _wt/<topic-slug> on branch {owner}/<topic-slug>,
#                                          one per chat. The chat works only in that folder
#   _tools/agent-git.sh list               the worktrees and branches waiting to land
#   _tools/agent-git.sh start <topic-slug> old way: branch in the current folder. Only for a
#                                          throwaway clone with one agent in it (scheduled tasks)
#   _tools/agent-git.sh git <args...>      git as the owner, with the token
#   _tools/agent-git.sh save               on a branch: save it to GitHub. On main: rebase on the latest main, push
#   _tools/agent-git.sh finish             land this branch on main, push, delete the branch and its worktree
#   _tools/agent-git.sh continue           after a CONFLICT the user resolved: carry on with save or finish
#   _tools/agent-git.sh abort              after a CONFLICT: back to before save or finish, nothing landed
#   _tools/agent-git.sh clean              remove worktrees finish could not remove (work already on main)
#   _tools/agent-git.sh ack <notice-id>    stop showing a notice from _config/notices/ to this owner, everywhere
#   _tools/agent-git.sh recipients         who can receive a notice: one name per owner file, plus all
#
# Commands act on the folder you run them from: the main checkout, or a worktree under _wt/.
# A conflict is never resolved or dropped silently. The wrapper stops, keeps the conflict in that
# folder only, and prints a CONFLICT block the agent must show to the user in the same chat.
# Branches hold work in progress. Finished work goes to main with finish. No pull requests.
# See _config/git-workflow.md.
set -euo pipefail
# Run from a temp copy. finish removes the worktree this script may live in. Bash reads a script
# while it runs, and on some mounted folders a running file cannot be deleted, so removing the
# worktree failed halfway and bash ended with "error reading input file". The copy avoids both.
if [ -z "${AGENT_GIT_COPY:-}" ]; then
  AGENT_GIT_SELF="$(cd "$(dirname "$0")/.." && pwd)"
  AGENT_GIT_COPY="$(mktemp "${TMPDIR:-/tmp}/agent-git.XXXXXX")"
  cp "$0" "$AGENT_GIT_COPY"
  export AGENT_GIT_SELF AGENT_GIT_COPY
  exec bash "$AGENT_GIT_COPY" "$@"
fi
trap 'rm -f "$AGENT_GIT_COPY"' EXIT
SELF="$AGENT_GIT_SELF"
# Worktrees always live at <main>/_wt/<slug>. A copy of this script inside one finds main two up.
if [ -f "$SELF/.git" ]; then MAIN="$(cd "$SELF/../.." && pwd)"; else MAIN="$SELF"; fi
ENV_FILE="$MAIN/_local/owner.env"
CRED="$MAIN/_local/credentials"
BRAIN_ENV="$MAIN/_config/brain.env"
REPO_NAME="$(sed -n 's/^REPO_NAME=//p' "$BRAIN_ENV" 2>/dev/null | head -n 1)"
REPO_NAME="${REPO_NAME:-$(basename "$MAIN")}"
# Owner names: every <name>.env in _config/owners/ except the template.
owner_names() {
  local f n out=""
  for f in "$MAIN"/_config/owners/*.env; do
    [ -e "$f" ] || continue
    n="$(basename "$f" .env)"; [ "$n" = owner-template ] && continue
    out="$out $n"
  done
  printf '%s' "${out# }"
}

# init <owner>: a fresh clone (a cloud session) has no _local/. Write owner.env from the
# committed identity in _config/owners/<owner>.env. Names and noreply addresses only, no token.
if [ "${1:-}" = init ]; then
  [ $# -ge 2 ] || { echo "usage: agent-git.sh init <owner>   ($(owner_names))"; exit 1; }
  SRC="$MAIN/_config/owners/$2.env"
  [ -f "$SRC" ] && [ "$2" != owner-template ] || { echo "No $SRC. Owners: $(owner_names)"; exit 1; }
  [ -f "$ENV_FILE" ] && { echo "$ENV_FILE exists already. Not overwritten."; exit 0; }
  mkdir -p "$MAIN/_local"; cp "$SRC" "$ENV_FILE"
  # A fresh clone has no record of acknowledged notices. Mark those older than 14 days as seen,
  # so the session shows recent notices only. Older ones were handled on the owner's own machine.
  CUT="$(date -d '14 days ago' +%Y-%m-%d 2>/dev/null || date -v-14d +%Y-%m-%d)"
  for f in "$MAIN"/_config/notices/[0-9]*.md; do
    [ -e "$f" ] || continue; id="$(basename "$f" .md)"
    [[ "${id:0:10}" < "$CUT" ]] && echo "$id" >> "$MAIN/_local/notices-seen"
  done
  echo "Wrote $ENV_FILE for $2. Notices dated before $CUT marked as seen. Next: check."
  exit 0
fi

[ -f "$ENV_FILE" ] || { echo "Missing $ENV_FILE. In a fresh clone or cloud session run: _tools/agent-git.sh init <owner>. Else see _config/agent-access.md."; exit 1; }
# No _local/credentials: session mode. Git uses the credentials the environment already provides,
# such as the hosting-provider login of a cloud assistant session. The wrapper never writes or stores them.
if [ -f "$CRED" ]; then AUTH=token; else AUTH=session; fi
# shellcheck disable=SC1090
. "$ENV_FILE"
: "${OWNER_NAME:?set OWNER_NAME in _local/owner.env}"
: "${OWNER_EMAIL:?set OWNER_EMAIL in _local/owner.env}"
# Branch prefix: BRANCH_PREFIX in owner.env, else the first name in lower case.
PREFIX="${BRANCH_PREFIX:-$(printf '%s' "${OWNER_NAME%% *}" | tr '[:upper:]' '[:lower:]')}"

ID=(-c user.name="$OWNER_NAME" -c user.email="$OWNER_EMAIL")
if [ "$AUTH" = token ]; then
  CR=(-c "credential.https://github.com.helper=" \
      -c "credential.https://github.com.helper=!'$MAIN/_tools/agent-cred.sh'")
else
  CR=()
fi
export GIT_TERMINAL_PROMPT=0

# Worktree links. Git writes absolute paths, and a sandboxed assistant session and the person's own
# machine see the folder at a different path. So on every run: the worktree's .git file points to main with a relative path,
# which works everywhere, and main's back-link gets this run's absolute path.
fix_worktrees() {
  local d name admin want
  [ -d "$MAIN/.git" ] || return 0
  for d in "$MAIN"/_wt/*/; do
    [ -f "$d.git" ] || continue
    name="$(sed -n 's#^gitdir: .*/worktrees/##p' "$d.git")"
    [ -n "$name" ] || continue
    admin="$MAIN/.git/worktrees/$name"
    [ -d "$admin" ] || continue
    want="gitdir: ../../.git/worktrees/$name"
    [ "$(cat "$d.git")" = "$want" ] || printf '%s\n' "$want" > "$d.git"
    want="${d%/}/.git"
    [ "$(cat "$admin/gitdir" 2>/dev/null)" = "$want" ] || printf '%s\n' "$want" > "$admin/gitdir"
  done
  # _wt/ stays out of git even on a main that predates the .gitignore line.
  mkdir -p "$MAIN/.git/info"
  grep -qxF '_wt/' "$MAIN/.git/info/exclude" 2>/dev/null || echo '_wt/' >> "$MAIN/.git/info/exclude"
}
fix_worktrees

# The folder this command acts on: the worktree or main checkout you are standing in.
HERE="$(git -C "$PWD" rev-parse --show-toplevel 2>/dev/null || true)"
# Git for Windows prints C:/Users/..., Git Bash spells $MAIN as /c/Users/... . Normalise through
# pwd, or the case below never matches and save or finish acts on the main checkout.
[ -n "$HERE" ] && HERE="$(cd "$HERE" && pwd)"
case "$HERE" in
  "$MAIN"|"$MAIN"/_wt/*) WT="$HERE" ;;
  *) WT="$SELF" ;;
esac
[ -f "$WT/.git" ] && IN_WT=1 || IN_WT=0
rel() { [ "$1" = "$MAIN" ] && printf 'the main checkout' || printf '%s' "${1#"$MAIN"/}"; }

# ${CR[@]+...}: CR is empty in session mode, and macOS bash 3.2 calls an empty array unbound under set -u.
G()  { git "${ID[@]}" ${CR[@]+"${CR[@]}"} -C "$MAIN" "$@"; }   # main checkout
GW() { git "${ID[@]}" ${CR[@]+"${CR[@]}"} -C "$WT" "$@"; }     # the folder this command acts on

# One-time notices. Every file in _config/notices/ (except README.md) is shown on each run until
# this owner acknowledges it. A notice may start with front matter; "to:" names who sees it
# (owner names, or all). No "to:" means all. Matched against the branch prefix of this owner.
# Acknowledged ids live in _config/notices/seen/<owner>.txt, committed, so an ack counts on every
# machine and web session of that owner. _local/notices-seen is the old per-machine list, still read.
SEEN="$MAIN/_local/notices-seen"
ACKS="$MAIN/_config/notices/seen/$PREFIX.txt"
seen() { grep -qxF "$1" "$ACKS" "$SEEN" 2>/dev/null; }
notice_to() {  # prints the to: value of a notice, or "all"
  awk 'NR==1 && $0!="---" {exit} NR>1 && $0=="---" {exit} NR>1 && /^to:/ {sub(/^to:[ ]*/,""); print; found=1; exit} END {if (!found) print "all"}' "$1"
}
notice_body() {  # the notice without its front matter
  awk 'NR==1 && $0=="---" {fm=1; next} fm && $0=="---" {fm=0; next} !fm' "$1"
}
show_notices() {
  local f id to
  for f in "$MAIN"/_config/notices/*.md; do
    [ -e "$f" ] || continue
    id="$(basename "$f" .md)"
    [ "$id" = README ] && continue
    seen "$id" && continue
    to="$(notice_to "$f" | tr '[:upper:]' '[:lower:]')"
    case ",${to// /}," in *",all,"*|*",$PREFIX,"*) ;; *) continue;; esac
    {
      echo "================================================================"
      echo "NOTICE $id. Agents: show this to the user before continuing."
      echo "================================================================"
      notice_body "$f"
      echo "----------------------------------------------------------------"
      echo "Once done: _tools/agent-git.sh ack $id"
      echo "================================================================"
    } >&2
  done
}
[ "${1:-}" = ack ] || show_notices
# Notice recipients: every file in _config/owners/ except README.md and *-template.md. The file name is
# the owner's branch prefix. Adding an owner file makes that user reachable, nothing else to edit.
recipients() {
  local f n
  for f in "$MAIN"/_config/owners/*.md; do
    [ -e "$f" ] || continue
    n="$(basename "$f" .md)"
    case "$n" in README|*-template) continue;; esac
    echo "$n"
  done
  echo all
}
slug() { git -C "$MAIN" remote get-url origin | sed -E 's#.*github\.com[:/]##; s#\.git$##'; }
branch() { git -C "${1:-$WT}" rev-parse --abbrev-ref HEAD; }
gitdir() { git -C "$WT" rev-parse --absolute-git-dir; }
PENDING() { printf '%s/brain-pending' "$(gitdir)"; }
rebasing() { local g; g="$(gitdir)"; [ -d "$g/rebase-merge" ] || [ -d "$g/rebase-apply" ]; }

# The conflict stop. The rebase stays in progress in this folder only: main on GitHub is untouched,
# other chats in other worktrees are untouched. The agent shows this block to the user and resolves
# it with them, in this chat.
conflict_block() {
  local what="$1" f n
  echo "================================================================"
  echo "CONFLICT. Agents: stop here and show this to the user in this chat."
  echo "Do not pick a side on your own. Do not run anything else first."
  echo "================================================================"
  echo "Folder:  $(rel "$WT")"
  echo "Doing:   $what"
  echo "Branch:  $(cat "$(gitdir)/rebase-merge/head-name" 2>/dev/null | sed 's#^refs/heads/##' || branch)"
  echo "Main has changed the same lines. Nothing is on main yet."
  echo
  echo "Conflicted files, with who changed them on main:"
  GW diff --name-only --diff-filter=U | while read -r f; do
    echo "  $f"
    GW log -3 --format='      main: %h %an, %ar: %s' ORIG_HEAD..origin/main -- "$f" 2>/dev/null \
      || GW log -3 --format='      main: %h %an, %ar: %s' origin/main -- "$f"
  done
  echo
  echo "Both versions, per file (<<<<<<< main side, >>>>>>> this branch):"
  GW diff --diff-filter=U | head -n 400
  n="$(GW diff --diff-filter=U | wc -l | tr -d ' ')"
  [ "$n" -gt 400 ] && echo "... $((n - 400)) more lines. Open the files for the rest."
  echo "----------------------------------------------------------------"
  echo "Next, with the user:"
  echo "  1. Agree per conflict which text stays. Ask the other owner if it is their text."
  echo "  2. Edit the files in $(rel "$WT") to that text. Remove every <<<<<<< ======= >>>>>>> line."
  echo "  3. _tools/agent-git.sh continue    carries on with $what"
  echo "  Or: _tools/agent-git.sh abort      back to before $what, nothing landed"
  echo "================================================================"
}

# Rebase the current folder on origin/main. On a conflict: CONFLICT block, exit 3, rebase kept.
rebase_on_main() {  # $1: what we are doing, for the block
  GW fetch origin --prune
  if ! GW rebase --autostash origin/main; then
    if rebasing; then conflict_block "$1"; exit 3; fi
    echo "Rebase failed and no conflict is open. Run _tools/agent-git.sh list and read the output above."
    exit 1
  fi
}

# Push the current folder's HEAD to main. Rebases on the latest main first. One retry for a race.
# shellcheck disable=SC2034 # try only counts the two attempts.
push_head_to_main() {  # $1: what we are doing
  local try
  for try in 1 2; do
    rebase_on_main "$1"
    if GW push origin HEAD:main; then echo "Pushed main at $(git -C "$WT" rev-parse --short HEAD)."; return 0; fi
    echo "Push rejected, main moved. Rebasing again."
  done
  echo "Push failed twice. Run _tools/agent-git.sh sync, then save or finish again."
  exit 1
}

# Bring the main checkout up to origin/main without touching anyone's uncommitted edits there.
refresh_main_checkout() {
  [ "$(branch "$MAIN")" = main ] || { echo "Main checkout is on $(branch "$MAIN"), not updated."; return 0; }
  G fetch origin --prune >/dev/null 2>&1 || true
  if G merge --ff-only --quiet origin/main 2>/dev/null; then
    echo "Main checkout at $(git -C "$MAIN" rev-parse --short HEAD)."
  else
    echo "Main checkout not updated: it has local commits or edits in the way. Run sync there when it is free."
  fi
}

# On the mounted folder git can drop the worktree's registration and then fail to delete every file
# ("Directory not empty"). What is left is a plain copy of work already on main. Remove it, but only
# a folder directly under _wt/ that git no longer knows as a worktree.
# Remove worktrees that finish left behind: detached, clean, already on main. Never a chat's open
# work. Typical case: finish run from a terminal on the user's own computer pushes fine, then
# cannot remove a worktree that a sandboxed session created, because its link holds the sandbox path. sync runs
# this quietly, so every session starts without leftovers. Prints only what it removed.
clean_landed() {
  local d
  for d in "$MAIN"/_wt/*/; do
    [ -d "$d" ] || continue
    d="${d%/}"
    remove_orphan "$d" 2>/dev/null && [ ! -e "$d" ] && { echo "Removed $(rel "$d"), a leftover of a landed worktree."; continue; }
    [ -f "$d/.git" ] || continue
    [ "$IN_WT" = 1 ] && [ "$d" = "$WT" ] && continue
    git -C "$d" symbolic-ref -q HEAD >/dev/null 2>&1 && continue
    [ -z "$(git -C "$d" status --porcelain 2>/dev/null)" ] || continue
    git -C "$MAIN" merge-base --is-ancestor "$(git -C "$d" rev-parse HEAD 2>/dev/null)" origin/main 2>/dev/null || continue
    G worktree unlock "$d" >/dev/null 2>&1 || true
    G worktree remove "$d" >/dev/null 2>&1 && echo "Removed $(rel "$d"), its work is on main."
  done
  G worktree prune >/dev/null 2>&1 || true
}

remove_orphan() {
  local dir="$1" name
  case "$dir" in "$MAIN"/_wt/?*) ;; *) return 1;; esac
  [ -d "$dir" ] || return 0
  name="$(sed -n 's#^gitdir: .*/worktrees/##p' "$dir/.git" 2>/dev/null)"
  [ -n "$name" ] && [ -d "$MAIN/.git/worktrees/$name" ] && return 1
  rm -rf "$dir"
}

# Landing, after the rebase is done: push, then remove branch and worktree.
land() {
  local B="$1"
  push_head_to_main "finish"
  rm -f "$(PENDING)"
  G ls-remote --exit-code --heads origin "$B" >/dev/null 2>&1 && G push origin --delete "$B" >/dev/null 2>&1 || true
  if [ "$IN_WT" = 1 ]; then
    local dir="$WT"
    WT="$MAIN"
    G worktree unlock "$dir" 2>/dev/null || true
    if G worktree remove "$dir" || remove_orphan "$dir"; then
      echo "Removed worktree $(rel "$dir"). This chat has no worktree now."
    else
      # Only with its own .git: without it, git -C finds the main checkout one level up and
      # detaches main instead.
      [ -e "$dir/.git" ] && git -C "$dir" checkout --quiet --detach 2>/dev/null || true
      echo "Could not remove $(rel "$dir"). Run _tools/agent-git.sh clean later. The work is on main."
    fi
    G branch -D "$B" >/dev/null 2>&1 || true
    refresh_main_checkout
  else
    G checkout main
    G merge --ff-only origin/main
    G branch -D "$B"
  fi
  echo "Landed $B on main and deleted the branch."
}

finish() {
  local B; B="$(branch)"
  if [ "$B" = main ]; then printf 'save\n' > "$(PENDING)"; push_head_to_main "save"; rm -f "$(PENDING)"; return 0; fi
  [ -z "$(git -C "$WT" status --porcelain)" ] || { echo "Uncommitted changes on $B in $(rel "$WT"). Commit them first."; exit 1; }
  printf 'finish %s\n' "$B" > "$(PENDING)"
  land "$B"
}

case "${1:-}" in
  check)
    echo "owner:    $OWNER_NAME <$OWNER_EMAIL>"
    echo "repo:     $(slug)"
    echo "folder:   $( [ "$IN_WT" = 1 ] && echo "worktree $(rel "$WT")" || echo "main checkout")"
    echo "branch:   $(branch)"
    case "$OWNER_EMAIL" in *users.noreply.github.com) ;; *) echo "WARNING: not a GitHub noreply address, pushes will be rejected with GH007";; esac
    recipients | grep -xF "$PREFIX" >/dev/null || echo "WARNING: no _config/owners/$PREFIX.md, so no notice can be addressed to you. See _config/onboarding.md, step 5."
    rebasing && echo "WARNING: a CONFLICT is open in this folder. Show it to the user: git diff. Then continue or abort."
    # shellcheck disable=SC2015 # echo cannot fail here, so || only runs when ls-remote fails.
    if [ "$AUTH" = token ]; then
      G ls-remote --exit-code origin HEAD >/dev/null \
        && echo "auth:     ok (token in _local/credentials)" || { echo "auth:     FAILED, token missing or expired"; exit 1; }
    else
      G ls-remote --exit-code origin HEAD >/dev/null \
        && echo "auth:     ok (session credentials, no _local/credentials)" \
        || { echo "auth:     FAILED. No _local/credentials and the session has no GitHub access to this repo. Web session: add the repo with push access. Else see _config/agent-access.md."; exit 1; }
    fi
    ;;
  sync)
    G fetch origin --prune
    [ "$(branch "$MAIN")" = main ] || G checkout main
    G pull --rebase --autostash origin main
    echo "On main at $(git -C "$MAIN" rev-parse --short HEAD)."
    clean_landed
    if [ "$IN_WT" = 1 ]; then
      n="$(git -C "$WT" rev-list --count HEAD..origin/main)"
      echo "This worktree, $(rel "$WT") on $(branch), is $n commits behind main. It takes them in at finish."
    fi
    ;;
  open)
    [ $# -ge 2 ] || { echo 'usage: agent-git.sh open <topic-slug>'; exit 1; }
    T="${2#"$PREFIX"/}"; NEW="$PREFIX/$T"; DIR="$MAIN/_wt/$T"
    if [ -e "$DIR" ]; then
      echo "Worktree $(rel "$DIR") already exists, on $(branch "$DIR")."
      echo "Another chat may be working in it. Use it only if this chat takes over that work."
      echo "WORKTREE $DIR"
      exit 0
    fi
    G fetch origin --prune
    refresh_main_checkout
    mkdir -p "$MAIN/_wt"
    if git -C "$MAIN" show-ref --verify --quiet "refs/heads/$NEW"; then
      G worktree add "$DIR" "$NEW"
    elif git -C "$MAIN" show-ref --verify --quiet "refs/remotes/origin/$NEW"; then
      G worktree add --track -b "$NEW" "$DIR" "origin/$NEW"
    else
      G worktree add --no-track -b "$NEW" "$DIR" origin/main
    fi
    G worktree lock --reason "$REPO_NAME chat worktree, removed by finish" "$DIR"
    fix_worktrees
    echo "Worktree $(rel "$DIR") on $NEW, from main at $(git -C "$DIR" rev-parse --short origin/main)."
    echo "This chat works only in that folder from now on: every edit, every commit, every wrapper call."
    echo "Save with save, land with finish, both run from inside it."
    echo "WORKTREE $DIR"
    ;;
  list)
    G fetch origin --prune >/dev/null 2>&1 || true
    echo "Main checkout: $(branch "$MAIN") at $(git -C "$MAIN" rev-parse --short HEAD)$( [ -n "$(git -C "$MAIN" status --porcelain)" ] && echo ", uncommitted edits")"
    found=0
    for d in "$MAIN"/_wt/*/; do
      [ -f "$d.git" ] || continue
      found=1; d="${d%/}"
      g="$(git -C "$d" rev-parse --absolute-git-dir)"
      b="$(sed 's#^refs/heads/##' "$g/rebase-merge/head-name" 2>/dev/null || git -C "$d" rev-parse --abbrev-ref HEAD)"
      ahead="$(git -C "$d" rev-list --count origin/main..HEAD)"
      behind="$(git -C "$d" rev-list --count HEAD..origin/main)"
      state=""
      [ -n "$(git -C "$d" status --porcelain)" ] && state="$state, uncommitted edits"
      { [ -d "$g/rebase-merge" ] || [ -d "$g/rebase-apply" ]; } && state="$state, CONFLICT open"
      echo "  $(rel "$d")  $b  $ahead ahead, $behind behind main, last commit $(git -C "$d" log -1 --format=%ar)$state"
    done
    [ "$found" = 1 ] || echo "  No worktrees."
    echo "Branches on GitHub not on main yet:"
    git -C "$MAIN" for-each-ref --format='%(refname:short)' refs/remotes/origin \
      | grep -v -e '^origin/main$' -e '^origin/HEAD$' -e '^origin$' | while read -r r; do
        [ "$(git -C "$MAIN" rev-list --count origin/main.."$r")" -gt 0 ] || continue
        echo "  ${r#origin/}  $(git -C "$MAIN" log -1 --format='%an, %ar' "$r")"
      done || true
    ;;
  start)
    [ $# -ge 2 ] || { echo 'usage: agent-git.sh start <topic-slug>'; exit 1; }
    [ -z "$(git -C "$WT" status --porcelain)" ] || { echo "Uncommitted edits in this folder, maybe another chat's. Nothing changed. In the shared folder use: _tools/agent-git.sh open <topic-slug>"; exit 1; }
    T="${2#"$PREFIX"/}"; NEW="$PREFIX/$T"
    git -C "$WT" show-ref --verify --quiet "refs/heads/$NEW" && { echo "Branch $NEW already exists. Switch to it with: _tools/agent-git.sh git checkout $NEW"; exit 1; }
    GW fetch origin --prune
    [ "$(branch)" = main ] || GW checkout main
    GW pull --rebase --autostash origin main
    GW checkout -b "$NEW"
    echo "On $NEW, from main at $(git -C "$WT" rev-parse --short HEAD). Save with save, land with finish."
    [ -d "$MAIN/_wt" ] && echo "Note: this folder has chat worktrees. Other chats should use open, not start."
    ;;
  git)
    shift
    exec git "${ID[@]}" ${CR[@]+"${CR[@]}"} "$@";;
  save|push)
    rebasing && { echo "A CONFLICT is open in this folder. Resolve it with the user, then continue, or abort."; exit 1; }
    B="$(branch)"
    if [ "$B" = main ]; then printf 'save\n' > "$(PENDING)"; push_head_to_main "save"; rm -f "$(PENDING)"
    else GW push -u origin "$B"; echo "Saved $B to GitHub. Not on main yet. Land it with: _tools/agent-git.sh finish"; fi
    ;;
  finish)
    rebasing && { echo "A CONFLICT is open in this folder. Resolve it with the user, then continue, or abort."; exit 1; }
    finish
    ;;
  continue)
    rebasing || { echo "No conflict open in $(rel "$WT"). Nothing to continue."; exit 1; }
    left=""
    while read -r f; do
      [ -n "$f" ] || continue
      grep -qE '^(<<<<<<<|>>>>>>>)( |$)|^=======$' "$WT/$f" && left="$left $f"
    done < <(git -C "$WT" diff --name-only --diff-filter=U)
    [ -z "$left" ] || { echo "Conflict markers still in:$left. Resolve them with the user first."; exit 1; }
    git -C "$WT" diff --name-only --diff-filter=U | while read -r f; do [ -n "$f" ] && GW add -- "$f"; done
    if ! GIT_EDITOR=true GW rebase --continue; then
      if rebasing; then conflict_block "$(cut -d' ' -f1 "$(PENDING)" 2>/dev/null || echo finish)"; exit 3; fi
      exit 1
    fi
    P="$(cat "$(PENDING)" 2>/dev/null || true)"
    case "$P" in
      save)       push_head_to_main "save"; rm -f "$(PENDING)" ;;
      "finish "*) land "${P#finish }" ;;
      *)          echo "Rebase done. Run save or finish again." ;;
    esac
    ;;
  abort)
    rebasing || { echo "No conflict open in $(rel "$WT"). Nothing to abort."; exit 1; }
    GW rebase --abort
    rm -f "$(PENDING)"
    echo "Back to where $(rel "$WT") was before. Nothing landed. The work is still on $(branch)."
    ;;
  clean)
    G fetch origin --prune >/dev/null 2>&1 || true
    clean_landed
    echo "Clean done. Run list to see what is left."
    ;;
  ack)
    [ $# -ge 2 ] || { echo 'usage: agent-git.sh ack <notice-id>'; exit 1; }
    [ -f "$MAIN/_config/notices/$2.md" ] || { echo "No notice $2 in _config/notices/."; exit 1; }
    seen "$2" && { echo "Notice $2 was already acknowledged by $PREFIX."; exit 0; }
    # The ack is a commit on main, made in the main checkout, so every machine of this owner sees it.
    [ "$(branch "$MAIN")" = main ] || { echo "Main checkout is on $(branch "$MAIN"), not main. Run sync, then ack again."; exit 1; }
    WT="$MAIN"; IN_WT=0
    mkdir -p "$(dirname "$ACKS")"
    echo "$2" >> "$ACKS"
    G add -- "$ACKS"
    G commit -q -m "notices: $PREFIX acknowledged $2" -- "$ACKS"
    printf 'save\n' > "$(PENDING)"; push_head_to_main "ack"; rm -f "$(PENDING)"
    echo "Notice $2 acknowledged for $PREFIX, on every machine."
    ;;
  recipients)
    recipients
    ;;
  pr)
    echo "No pull requests by default (_config/git-workflow.md). Land a finished branch on main with: _tools/agent-git.sh finish"
    exit 1;;
  *) echo 'usage: agent-git.sh check | sync | open <topic-slug> | list | git <args> | save | finish | continue | abort | clean | start <topic-slug> | ack <notice-id> | recipients'; exit 1;;
esac
