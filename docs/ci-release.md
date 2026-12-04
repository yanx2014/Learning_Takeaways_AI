# CI and release controls

Pull requests, `main` pushes and version-tag pushes run fixture tests on Windows
and Linux with Python 3.10 and 3.11. CI performs targeted lint, release-tool
formatting, Bash syntax checks, builds the Python distributions and skill
bundles, and inspects archives for selected unsafe paths and credential patterns.
It does not invoke models, delete chats or run against real exam data.
The tracked-path check requires first-party Python under `src/`; separately owned
course examples under `CCDV_F_Coourse/` are the documented exception.

Only direct CI dependencies are pinned in `requirements-ci.txt`; transitive
dependencies and their hashes are not locked. The formatting check covers the
release tooling, not the whole legacy source tree. Archive scanning detects
common patterns, not every sensitive value. Review package contents before a
release. Hosted Windows/Linux execution is not proven until the workflows run.

A push of a `vMAJOR.MINOR.PATCH` tag starts the same test matrix. A release job
then requires the `release` GitHub environment, validates the tag against the
installed package version, builds and scans the distributions and publishes a
GitHub release with generated notes. Configure environment protection and
reviewers in GitHub as appropriate; repository administrators control that
setting. No PyPI publication is configured. A mismatched tag, failing tests,
unsafe archive or denied environment blocks publication.

To rehearse locally, install the pinned direct dependencies in a dedicated
environment, install the project, run `python -m pytest src/tests -q`, then:

```bash
python -m build --no-isolation
python -m learning_takeaways.tooling.build_skills --project . --output dist/skills
python -m learning_takeaways.tooling.release_artifacts dist
```

These commands build and inspect local files and do not call a model or publish.
