#!/usr/bin/env bash
# Inspect the isolated checkout without staging or changing the remote.
set -euo pipefail
project_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd -P)"
checkout="${1:-$project_root/.repo-preparation/remote-checkout}"
if [[ ! -d "$checkout/.git" ]]; then
  printf 'No Git checkout at %s\n' "$checkout" >&2
  exit 2
fi
branch="$(git -C "$checkout" branch --show-current)"
if [[ "$branch" != 'create_lessons' ]]; then
  printf 'Expected branch create_lessons; found %s\n' "$branch" >&2
  exit 2
fi
printf 'Branch: %s\n' "$branch"
git -C "$checkout" remote -v
git -C "$checkout" status --short
git -C "$checkout" log -1 --oneline
