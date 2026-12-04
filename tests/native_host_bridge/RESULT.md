# Native subagent bridge test

Tested 2026-12-04 at approximately 15:18 UTC using the active Codex desktop
conversation. The Python probe is `src/tests/integration/native_host_live_probe.py`;
its deterministic fixture tests are `src/tests/integration/test_native_host_live_probe.py`.

## Live result

The Python process emitted this request and waited for stdin:

```json
{"type":"native_subagent_probe","nonce":"d57ed9bb2adfb23001886d83fc39c41e","question_range":[1,1],"question":"What is 17 + 25?"}
```

The parent assistant used the Codex collaboration tool to start one native
subagent, relayed the request, and received the following actual response:

```json
{"nonce":"d57ed9bb2adfb23001886d83fc39c41e","question_range":[1,1],"answer":42}
```

The parent relayed that response to the waiting Python process. The process
returned `{"accepted":true,"host_mediated":true}` and exited 0. The expected
answer was included in the subagent prompt; this is a transport test, not a
test of reasoning quality. No project outputs or conversations were deleted.

## Automated fixture results

`python -m pytest -q -p no:cacheprovider src/tests/integration/test_native_host_live_probe.py`
passed two tests. They exercise acceptance of a matching response and rejection
of a mismatched nonce using synthetic input; they do not call a real subagent.

## Python-launched ephemeral CLI attempt

Python also launched `codex exec --ephemeral --enable multi_agent_v2 --sandbox
read-only --skip-git-repo-check --json` with a request to start one native
subagent, wait for its answer, and make no file edits. The installed CLI lists
`multi_agent_v2` as a stable feature that was disabled by default; this test
enabled it only for the invocation.

The first attempt could not initialize because the sandbox denied access to
Codex's state database. A second attempt outside that sandbox started an
ephemeral session, but the native spawn failed: the host reported that the
session's thread context could not be loaded because no rollout was found.
The agent reported no subagent response. The CLI process itself returned exit 0,
so exit status alone is not evidence that native dispatch succeeded. No
persistent worker chat was intentionally created, and no files were deleted.

**FAIL:** this particular Python-launched ephemeral CLI configuration did not
successfully invoke a native subagent. Its result does not establish whether
other supported configurations could work.

## Scope and limitations

**PASS:** an active assistant can mediate one request and response between a
Python process and a real native subagent.

**NOT ESTABLISHED:** Python-initiated automatic native dispatch without an
assistant relaying messages, production scheduler integration, concurrent
jobs, cancellation, status, crash recovery, permissions, model/effort selection,
or field-level reviews. The live test does not meet the production bridge
acceptance criteria in `docs/LATEST_APPROVED_PLAN.md`. Production execution
must remain guarded until those capabilities are implemented and verified.
