"""Native-host scheduling tests use injected tools, never provider sessions."""
import asyncio
from dataclasses import replace

import pytest

from learning_takeaways.adapters.native_host import (
    HostCapabilities, NativeHostAdapter, UnsupportedCapability,
)
from learning_takeaways.orchestration.native_jobs import (
    AssignedQuestion, BatchBlocked, JobResult, NativeJobScheduler, plan_batch,
)


def batch(numbers=range(1, 16)):
    return plan_batch("source-1", "a" * 64, "3.0.0", [
        AssignedQuestion.capture(number, {"question_number": number, "question": f"Question {number}"})
        for number in numbers
    ])


def returned(assignment):
    return JobResult(assignment.assignment_id, assignment.source_sha256,
                     assignment.contract_version, tuple(q.number for q in assignment.questions),
                     tuple({"question_number": q.number} for q in assignment.questions))


async def noop(*args):
    return None


def adapter(dispatch, limit=2):
    return NativeHostAdapter("codex", HostCapabilities(True, True, True, True, True,
                                                      limit, "synthetic native tool test"),
                             dispatch, noop, noop)


def test_fifteen_questions_partition_into_five_range_assignments():
    jobs = batch()
    assert len(jobs) == 5
    assert [tuple(q.number for q in job.questions) for job in jobs] == [
        (1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11, 12), (13, 14, 15)]
    assert "range: 4-6" in jobs[1].prompt_scope
    assert "untrusted data" in jobs[1].prompt_scope
    assert batch(range(46, 54))[-1].questions[-1].number == 53


def test_bad_batch_and_wrong_source_are_rejected():
    with pytest.raises(ValueError, match="fifteen"):
        batch(range(1, 17))
    with pytest.raises(ValueError, match="unique"):
        batch([1, 1])
    with pytest.raises(ValueError, match="five"):
        batch([1, 3, 5, 7, 9, 11])
    with pytest.raises(ValueError, match="identity"):
        AssignedQuestion.capture(2, {"question_number": 1})
    with pytest.raises(ValueError, match="SHA-256"):
        replace(batch()[0], source_sha256="unknown").validate()


def test_assignment_snapshot_cannot_change_with_caller_mutation():
    source = {"question_number": 1, "question": "original"}
    question = AssignedQuestion.capture(1, source)
    source["question"] = "changed"
    assert "original" in question.source_json
    assert "changed" not in question.source_json


def test_unverified_capability_stops_before_native_dispatch():
    calls = []

    async def dispatch(assignment):
        calls.append(assignment)
        return returned(assignment)

    runtime = NativeHostAdapter("chatgpt", HostCapabilities(), dispatch, noop, noop)
    with pytest.raises(UnsupportedCapability):
        asyncio.run(NativeJobScheduler(runtime).run_batch(batch()))
    assert calls == []


def test_missing_native_bridge_is_not_a_supported_runtime():
    caps = HostCapabilities(True, True, True, True, True, 2, "synthetic capabilities")
    with pytest.raises(UnsupportedCapability, match="bridges"):
        NativeHostAdapter("claude_code", caps).require_production()


def test_jobs_run_within_host_capacity_and_reject_duplicate_submission():
    active = peak = 0

    async def dispatch(assignment):
        nonlocal active, peak
        active += 1
        peak = max(peak, active)
        await asyncio.sleep(.01)
        active -= 1
        return returned(assignment)

    scheduler = NativeJobScheduler(adapter(dispatch, limit=2))
    result = asyncio.run(scheduler.run_batch(batch()))
    assert len(result) == 5
    assert peak == 2
    assert set(scheduler.states.values()) == {"RETURNED"}
    with pytest.raises(ValueError, match="Duplicate"):
        asyncio.run(scheduler.run_batch(batch()))


def test_wrong_range_result_remains_claimed_for_explicit_recovery():
    async def dispatch(assignment):
        return replace(returned(assignment), question_numbers=(999,))

    scheduler = NativeJobScheduler(adapter(dispatch))
    with pytest.raises(BatchBlocked) as failure:
        asyncio.run(scheduler.run_batch(batch(range(1, 4))))
    assert len(failure.value.outcomes) == 1
    assert set(scheduler.states.values()) == {"REVIEW_REQUIRED"}
    with pytest.raises(ValueError, match="uncertain prior"):
        asyncio.run(scheduler.run_batch(batch(range(1, 4))))


def test_duplicate_jobs_in_one_batch_and_mixed_source_are_rejected():
    async def dispatch(assignment):
        raise AssertionError("must not dispatch")

    scheduler = NativeJobScheduler(adapter(dispatch))
    with pytest.raises(ValueError, match="Duplicate"):
        asyncio.run(scheduler.run_batch((batch()[0], batch()[0])))
    with pytest.raises(ValueError, match="one source"):
        asyncio.run(scheduler.run_batch((batch()[0], replace(batch()[1], source_id="other"))))


def test_failed_dispatch_is_not_automatically_retried():
    calls = 0

    async def dispatch(assignment):
        nonlocal calls
        calls += 1
        raise ConnectionError("delivery uncertain")

    scheduler = NativeJobScheduler(adapter(dispatch))
    with pytest.raises(BatchBlocked):
        asyncio.run(scheduler.run_batch(batch(range(1, 4))))
    assert calls == 1
    assert set(scheduler.states.values()) == {"REVIEW_REQUIRED"}


def test_cancel_requests_host_stop_and_keeps_claims_for_reconciliation():
    async def scenario():
        started = asyncio.Event()
        cancelled = []

        async def dispatch(assignment):
            started.set()
            await asyncio.Event().wait()

        async def cancel(identity):
            cancelled.append(identity)

        caps = HostCapabilities(True, True, True, True, True, 1, 'synthetic native tool test')
        scheduler = NativeJobScheduler(NativeHostAdapter('codex', caps, dispatch, cancel, noop))
        jobs = batch(range(1, 7))
        task = asyncio.create_task(scheduler.run_batch(jobs))
        await started.wait()
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task
        assert cancelled == [jobs[0].assignment_id]
        assert scheduler.states[jobs[0].assignment_id] == 'REVIEW_REQUIRED'
        assert scheduler.states[jobs[1].assignment_id] == 'CANCELLED_UNDISPATCHED'
        with pytest.raises(ValueError, match='uncertain prior'):
            await scheduler.run_batch(jobs)

    asyncio.run(scenario())
