# Repository preparation

The main project workspace contains exams, state, logs and evaluation material.
The ignored `.repo-preparation/remote-checkout` is a separate checkout of the
requested `create_lessons` branch. The user has requested inclusion of the
course and the four output types, subject to security review.

From Git Bash at the project root:

```bash
# Inspect branch, remote, changes and current commit; no Git mutation.
bash scripts/bash/check-checkout.sh

# Run fixture checks from the prepared checkout.
cd .repo-preparation/remote-checkout
python -m pytest src/tests -q

# Examine exact changes before staging selected files.
git status --short
git diff -- README.md
```

Prepare an explicit file inventory and review it for source data, personal
paths, credentials and generated outputs. Stage only reviewed paths with
`git add -- <path>`, inspect `git diff --cached` and `git diff --cached --check`,
and commit a tested checkpoint. Verify the destination branch and remote before
`git push origin create_lessons`. Do not use blanket staging. Review examples,
exam inputs, output files, and course contents before inclusion. The course
contains a nested Git repository; copy reviewed course files without its `.git`
metadata rather than accidentally committing a gitlink. The course is separate
material and its example Python is exempt from the first-party `src/` layout.

The initial checkpoint is incomplete work: provider integration, production
CSV migration, safe cleanup and release checks still need completion. Create
the PR only after final validation; the user retains the merge decision.
