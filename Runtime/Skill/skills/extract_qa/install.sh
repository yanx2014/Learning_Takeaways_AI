#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [[ ! -f "$ROOT/../../extract_qa.py" ]]; then
  echo "Legacy extractor installer is unavailable during package migration; see docs/terminal-controls.md." >&2
  exit 2
fi
TARGET="$HOME/.claude/skills/extract_qa"
if [[ -e "$TARGET" ]]; then
  echo "Refusing to overwrite existing: $TARGET" >&2
  exit 2
fi
mkdir -p "$TARGET"
cp "$ROOT/SKILL.md" "$ROOT/../../extract_qa.py" "$ROOT/../../extract_qa_function.md" "$ROOT/../../extract_qa_output_format.md" "$ROOT/../../extract_qa_tool_schema.json" "$TARGET/"
echo "Installed extract_qa skill at $TARGET"
