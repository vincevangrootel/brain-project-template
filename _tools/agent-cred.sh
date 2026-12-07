#!/bin/sh
# Read-only git credential helper for _tools/agent-git.sh. Answers "get" for github.com from _local/credentials.
# Ignores store and erase on purpose: nothing is ever written back into the file,
# so proxy or session credentials can never overwrite the token.
[ "$1" = "get" ] || exit 0
ROOT=$(cd "$(dirname "$0")/.." && pwd)
sed -n 's|^https://\([^:]*\):\([^@]*\)@github\.com$|username=\1\npassword=\2|p' "$ROOT/_local/credentials"
