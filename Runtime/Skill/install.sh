#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# Do not create a partial legacy installation after the Python package moved.
for required in "$ROOT/finalize_takeaway.py" "$ROOT/merge_verifier_result.py"; do
  if [[ ! -f "$required" ]]; then
    echo "Legacy installer unavailable during package migration; see docs/terminal-controls.md." >&2
    exit 2
  fi
done
SKILLS_DIR="$HOME/.claude/skills"
AGENTS_DIR="$HOME/.claude/agents"
MAIN="$SKILLS_DIR/extract_qa_and_create_lessons"
VERIFY="$SKILLS_DIR/takeaway-evidence-verifier"
EXTRACT="$SKILLS_DIR/extract_qa"
mkdir -p "$SKILLS_DIR" "$AGENTS_DIR"
for target in "$MAIN" "$VERIFY" "$EXTRACT" "$AGENTS_DIR/question-analysis-worker.md" "$AGENTS_DIR/takeaway-evidence-verifier.md"; do
  if [[ -e "$target" ]]; then
    echo "Refusing to overwrite existing: $target" >&2
    exit 2
  fi
done
mkdir -p "$MAIN" "$VERIFY" "$EXTRACT"
cp -R "$ROOT/schemas" "$MAIN/schemas"
cp "$ROOT/SKILL.md" "$ROOT/extract_qa.py" "$ROOT/extraction_io.py" "$ROOT/extract_qa_function.md" "$ROOT/extract_qa_output_format.md" "$ROOT/extract_qa_tool_schema.json" "$ROOT/takeaway_output_schema.json" "$ROOT/execution_matrix.schema.json" "$ROOT/checklist_tracker_server.py" "$ROOT/finalize_takeaway.py" "$ROOT/merge_verifier_result.py" "$ROOT/requirements.txt" "$ROOT/README.md" "$ROOT/tools_verify_field_contract.md" "$ROOT/BATCH_SIZE_GUIDANCE.md" "$ROOT/CHATGPT_WORKFLOW.md" "$ROOT/CHATGPT_TOKEN_BUDGET.md" "$ROOT/requirements-chatgpt.txt" "$ROOT/BUILD_VALIDATION.md" "$MAIN/"
cp "$ROOT/subskills/takeaway-evidence-verifier/SKILL.md" "$VERIFY/SKILL.md"
cp "$ROOT/skills/extract_qa/SKILL.md" "$EXTRACT/SKILL.md"
cp "$ROOT/extract_qa.py" "$ROOT/extraction_io.py" "$ROOT/extract_qa_function.md" "$ROOT/extract_qa_output_format.md" "$ROOT/extract_qa_tool_schema.json" "$EXTRACT/"
cp "$ROOT/agents/question-analysis-worker.md" "$AGENTS_DIR/question-analysis-worker.md"
cp "$ROOT/agents/takeaway-evidence-verifier.md" "$AGENTS_DIR/takeaway-evidence-verifier.md"
echo "Installed skill and agents."
echo "Next: run bash setup_mcp.sh to create the MCP virtual environment, install dependencies, and register the server."
