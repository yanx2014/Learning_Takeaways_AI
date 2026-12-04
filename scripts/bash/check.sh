#!/usr/bin/env bash
# Run fixture and regression checks without processing exams or invoking models.
set -euo pipefail
project_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd -P)"
cd -- "$project_root"
python -m pytest src/tests -q
