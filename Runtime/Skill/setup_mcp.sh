#!/usr/bin/env bash
set -euo pipefail
MAIN="$HOME/.claude/skills/extract_qa_and_create_lessons"
VENV="$HOME/.claude/venvs/takeaway-validation-tools"
if [[ ! -f "$MAIN/checklist_tracker_server.py" ]]; then
  echo "Main skill not installed at $MAIN. Run install.sh first." >&2
  exit 2
fi
python3 -m venv "$VENV"
"$VENV/bin/python" -m pip install -r "$MAIN/requirements.txt"
if command -v claude >/dev/null 2>&1; then
  if claude mcp list 2>/dev/null | grep -q 'takeaway-validation-tools'; then
    echo "MCP server name already appears registered. Review it and update manually if needed. No overwrite attempted."
  else
    claude mcp add --scope user --transport stdio takeaway-validation-tools -- "$VENV/bin/python" "$MAIN/checklist_tracker_server.py"
    echo "Registered MCP server takeaway-validation-tools. Restart Claude Code if needed."
  fi
else
  echo "Claude CLI not found. Register the server manually using:"
  echo "claude mcp add --scope user --transport stdio takeaway-validation-tools -- $VENV/bin/python $MAIN/checklist_tracker_server.py"
fi
