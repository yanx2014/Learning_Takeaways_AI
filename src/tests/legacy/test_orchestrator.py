import json
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[3] / "Runtime" / "Skill"
sys.path.insert(0, str(ROOT))

from learning_takeaways.orchestration.takeaway_orchestrator.config import OrchestratorConfig, ProviderConfig, load_config
from learning_takeaways.orchestration.takeaway_orchestrator.contracts import FIELDS
from learning_takeaways.orchestration.takeaway_orchestrator.workflow import Orchestrator, load_source, _chunks, plan_groups


SOURCE = {
    "question_number": 1,
    "question": "A service must decouple producers from consumers. Which design should it use?",
    "correct_answers": ["Use a queue."],
    "explanation": "Use a queue to decouple producers and consumers.",
    "links": [],
}

GENERATION = {
    "question_number": 1,
    "takeaway": {
        "situation": "A service must decouple producers from consumers.",
        "solution": "Use a queue.",
        "cs_concepts": ["queue"],
        "agentic_engineering_concepts": [],
        "recommendations": ["Use a queue to decouple producers and consumers."],
        "links": [],
    },
    "evidence": [
        {"claim_id": "q1_s1", "field_path": "takeaway.situation", "claim_type": "fact",
         "claim_text": "A service must decouple producers from consumers.",
         "quotation": "A service must decouple producers from consumers.", "quotation_source": "question"},
        {"claim_id": "q1_sol1", "field_path": "takeaway.solution", "claim_type": "fact",
         "claim_text": "Use a queue.", "quotation": "Use a queue.", "quotation_source": "correct_answer"},
        {"claim_id": "q1_cs1", "field_path": "takeaway.cs_concepts", "claim_type": "fact",
         "claim_text": "queue", "quotation": "queue", "quotation_source": "explanation"},
        {"claim_id": "q1_rec1", "field_path": "takeaway.recommendations", "claim_type": "recommendation",
         "claim_text": "Use a queue to decouple producers and consumers.",
         "quotation": "Use a queue to decouple producers and consumers.", "quotation_source": "explanation",
         "recommendation_classification": "PRACTICAL_GUIDANCE"},
    ],
}


class FakeGenerator:
    def __init__(self, events=None):
        self.calls = []
        self.events = events if events is not None else []

    def generate_json(self, **kwargs):
        self.calls.append(kwargs)
        field = kwargs['payload']['current_field']
        self.events.append(('generation',field))
        data = json.loads(json.dumps(GENERATION))
        return {'question_number':1,'field_path':field,
                'value':data['takeaway'][field.split('.')[1]],
                'evidence':[r for r in data['evidence'] if r['field_path']==field]}


class FakeVerifier:
    def __init__(self, fail_first=False, events=None):
        self.calls = []
        self.fail_first = fail_first
        self.events = events if events is not None else []

    def generate_json(self, **kwargs):
        self.calls.append(kwargs)
        payload = kwargs["payload"]
        self.events.append(('review',payload['field_path']))
        if self.fail_first and len(self.calls) == 1:
            return {"field_path": payload["field_path"], "issues": [], "claim_results": [{"claim_id": "extra"}]}
        return {
            "field_path": payload["field_path"],
            "issues": [],
            "claim_results": [
                {"claim_id": item["claim_id"], "semantic_status": "EXECUTED", "relevance_score": 100,
                 "relevance_explanation": "The quotation directly supports the claim."}
                for item in payload["evidence"]
            ],
        }


class OrchestratorTests(unittest.TestCase):
    def config(self, root):
        provider = ProviderConfig()
        return OrchestratorConfig(provider, provider, pathlib.Path(root) / "out", pathlib.Path(root) / "state")

    def test_default_provider_is_local_ollama_qwen(self):
        config = load_config(None, {})
        self.assertEqual(config.generator.kind, "ollama")
        self.assertEqual(config.generator.model, "qwen3.5:4b")
        self.assertEqual(config.generator.base_url, "http://localhost:11434")
        self.assertEqual(config.generator.timeout_seconds, 900.0)
        self.assertEqual(config.generator.max_output_tokens, 3072)
        self.assertFalse(config.generator.ollama_think)

    def test_runtime_limits_can_be_overridden(self):
        config = load_config(None, {"timeout_seconds": 1200, "max_output_tokens": 2048})
        for provider in (config.generator, config.verifier):
            self.assertEqual(provider.timeout_seconds, 1200.0)
            self.assertEqual(provider.max_output_tokens, 2048)

    def test_batch_and_worker_limits_are_enforced_before_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = self.config(tmp)
            for group_size, max_workers in [(4, 1), (1, 6), (0, 1), (1, 0)]:
                invalid = OrchestratorConfig(base.generator, base.verifier, base.output_root,
                                             base.state_root, group_size=group_size, max_workers=max_workers)
                with self.assertRaises(ValueError):
                    invalid.validate()
            runner = Orchestrator(base, generator=FakeGenerator(), verifier=FakeVerifier())
            for questions in ([2, 1], list(range(1, 17)), [True], [1, 3, 5, 7, 9, 11]):
                with self.assertRaises(ValueError):
                    runner.run('nonexistent.json', questions)
            self.assertEqual(list(_chunks([1, 2, 4, 5, 6, 8], 3)), [[1, 2], [4, 5, 6], [8]])
            self.assertEqual(plan_groups([1, 2, 4, 5], 3)[1], [[1, 2], [4, 5]])
            with self.assertRaises(ValueError):
                plan_groups(list(range(1, 17)), 3)
            with self.assertRaisesRegex(ValueError, 'Resume questions'):
                runner.run('nonexistent.json', [1], resume_completed=[2])
            self.assertFalse(base.state_root.exists())

    def test_load_source_selects_only_requested_question(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "source.json"
            path.write_text(json.dumps([SOURCE, {**SOURCE, "question_number": 2}]), encoding="utf-8")
            selected = load_source(path, [2])
            self.assertEqual([x["question_number"] for x in selected], [2])

    def test_load_source_rejects_duplicate_question_identity(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / 'source.json'
            path.write_text(json.dumps([SOURCE, SOURCE]), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Duplicate question identity'):
                load_source(path, [1])

    def test_dry_run_uses_same_bounded_job_plan(self):
        from learning_takeaways.orchestration.takeaway_orchestrator.cli import build_parser
        from contextlib import redirect_stdout
        from io import StringIO
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / 'source.json'
            path.write_text(json.dumps([{**SOURCE, 'question_number': n} for n in (1, 2, 4)]), encoding='utf-8')
            parser = build_parser()
            args = parser.parse_args(['dry-run', '--source', str(path), '--questions', '1', '2', '4'])
            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(args.func(args), 0)
            self.assertEqual(json.loads(output.getvalue())['planned_jobs'], [[1, 2], [4]])
            args = parser.parse_args(['dry-run', '--source', str(path), '--questions'] + [str(n) for n in range(1, 17)])
            with self.assertRaises(ValueError):
                args.func(args)

    def test_different_model_provenance_is_rejected_before_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = self.config(tmp)
            config = OrchestratorConfig(base.generator, ProviderConfig(model='other-model'),
                                        base.output_root, base.state_root)
            runner = Orchestrator(config, generator=FakeGenerator(), verifier=FakeVerifier())
            with self.assertRaisesRegex(ValueError, 'provenance'):
                runner.run('nonexistent.json', [1])
            self.assertFalse(base.state_root.exists())

    def test_end_to_end_and_field_isolation(self):
        with tempfile.TemporaryDirectory() as tmp:
            source_path = pathlib.Path(tmp) / "source.json"
            source_path.write_text(json.dumps([SOURCE]), encoding="utf-8")
            events=[]
            generator, verifier = FakeGenerator(events), FakeVerifier(events=events)
            result = Orchestrator(self.config(tmp), generator=generator, verifier=verifier).run(source_path, [1])
            self.assertEqual(result.completed, (1,))
            self.assertFalse(result.failed)
            final_path = pathlib.Path(tmp) / "out/question_1/question_1_evidence.json"
            final = json.loads(final_path.read_text(encoding="utf-8"))
            self.assertEqual(final["independent_verification"]["execution_mode"], "SEQUENTIAL_SAME_MODEL")
            self.assertNotEqual(final['overall_verification']['verdict'], 'PASS')
            self.assertEqual(len(verifier.calls), 5)
            self.assertEqual(events,[(phase,field) for field in FIELDS for phase in ('generation','review')])
            self.assertEqual([x["payload"]["current_field"] for x in generator.calls], list(FIELDS))
            for call, field in zip(verifier.calls, FIELDS):
                payload = call["payload"]
                self.assertEqual(payload["field_path"], field)
                self.assertEqual({x["field_path"] for x in payload["evidence"]}, {field} if payload["evidence"] else set())
                self.assertNotIn("takeaway", payload)
            outputs = list((pathlib.Path(tmp) / "out/question_1").iterdir())
            self.assertEqual({x.name for x in outputs}, {"question_1_evidence.json", "question_1_takeaways.md", "question_1_evidence.md"})
            self.assertFalse((pathlib.Path(tmp) / "out/execution_matrix.csv").exists())
            self.assertFalse((result.state_dir / "execution_matrix.json").exists())

    def test_malformed_verifier_response_is_retried(self):
        with tempfile.TemporaryDirectory() as tmp:
            source_path = pathlib.Path(tmp) / "source.json"
            source_path.write_text(json.dumps([SOURCE]), encoding="utf-8")
            verifier = FakeVerifier(fail_first=True)
            result = Orchestrator(self.config(tmp), generator=FakeGenerator(), verifier=verifier).run(source_path, [1])
            self.assertFalse(result.failed)
            final = json.loads((pathlib.Path(tmp) / "out/question_1/question_1_evidence.json").read_text(encoding="utf-8"))
            self.assertTrue(any(x["element"] == FIELDS[0] for x in final["retry_log"]))

    def test_exhausted_verifier_forbids_independent_mode(self):
        class AlwaysBad:
            def generate_json(self, **kwargs):
                return {"bad": True}

        with tempfile.TemporaryDirectory() as tmp:
            source_path = pathlib.Path(tmp) / "source.json"
            source_path.write_text(json.dumps([SOURCE]), encoding="utf-8")
            result = Orchestrator(self.config(tmp), generator=FakeGenerator(), verifier=AlwaysBad()).run(source_path, [1])
            self.assertIn(1,result.failed)
            self.assertFalse((pathlib.Path(tmp) / "out/question_1/question_1_evidence.json").exists())
            state=json.loads((result.state_dir / "question_1/semantic_stages.json").read_text(encoding="utf-8"))
            self.assertEqual(state["status"],"REVIEW_PENDING")
            self.assertEqual(list(state["fields"]),[FIELDS[0]])

    def test_pending_review_resume_does_not_regenerate_saved_field(self):
        class Unavailable:
            def generate_json(self, **kwargs):
                return {"bad":True}
        with tempfile.TemporaryDirectory() as tmp:
            source_path = pathlib.Path(tmp) / "source.json"
            source_path.write_text(json.dumps([SOURCE]),encoding="utf-8")
            generator = FakeGenerator()
            first = Orchestrator(self.config(tmp),generator=generator,verifier=Unavailable()).run(
                source_path,[1],run_id="resume-test")
            self.assertIn(1,first.failed)
            self.assertEqual(len(generator.calls),1)
            second = Orchestrator(self.config(tmp),generator=generator,verifier=FakeVerifier()).run(
                source_path,[1],run_id="resume-test")
            self.assertEqual(second.completed,(1,))
            self.assertFalse(second.failed)
            self.assertEqual([x['payload']['current_field'] for x in generator.calls],list(FIELDS))
            final = json.loads((pathlib.Path(tmp)/"out/question_1/question_1_evidence.json").read_text(encoding="utf-8"))
            self.assertEqual(final['schema_version'],'3.0.0')
            self.assertEqual(len(final['retry_log']),4)

    def test_completed_resume_checks_source_and_all_artifact_hashes(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = pathlib.Path(tmp) / 'source.json'
            source.write_text(json.dumps([SOURCE]), encoding='utf-8')
            generator = FakeGenerator()
            runner = Orchestrator(self.config(tmp), generator=generator, verifier=FakeVerifier())
            first = runner.run(source, [1], run_id='resume-integrity')
            self.assertEqual(first.completed, (1,))
            self.assertEqual(runner.run(source, [1], run_id='resume-integrity', resume_completed=[1]).completed, (1,))
            self.assertEqual(len(generator.calls), 5)
            output = pathlib.Path(tmp) / 'out/question_1/question_1_takeaways.md'
            output.write_text('changed', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'artifacts changed'):
                runner.run(source, [1], run_id='resume-integrity', resume_completed=[1])
            output.unlink()
            with self.assertRaisesRegex(ValueError, 'missing or unsafe'):
                runner.run(source, [1], run_id='resume-integrity', resume_completed=[1])
            source.write_text(json.dumps([{**SOURCE, 'question': 'Changed source'}]), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'manifest identity'):
                runner.run(source, [1], run_id='resume-integrity', resume_completed=[1])

    def test_existing_unowned_output_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = pathlib.Path(tmp) / 'source.json'
            source.write_text(json.dumps([SOURCE]), encoding='utf-8')
            output = pathlib.Path(tmp) / 'out/question_1'
            output.mkdir(parents=True)
            existing = output / 'foreign.txt'
            existing.write_text('leave intact', encoding='utf-8')
            generator = FakeGenerator()
            result = Orchestrator(self.config(tmp), generator=generator, verifier=FakeVerifier()).run(source, [1])
            self.assertIn('reconciliation is required', result.failed[1])
            self.assertEqual(existing.read_text(encoding='utf-8'), 'leave intact')
            self.assertEqual(generator.calls, [])

    def test_source_change_during_extraction_stops_before_writes(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp:
            source = pathlib.Path(tmp) / 'source.json'
            source.write_text(json.dumps([SOURCE]), encoding='utf-8')
            def changing_source(path, numbers):
                values = load_source(path, numbers)
                source.write_text(json.dumps([{**SOURCE, 'question': 'changed'}]), encoding='utf-8')
                return values
            runner = Orchestrator(self.config(tmp), generator=FakeGenerator(), verifier=FakeVerifier())
            with patch('learning_takeaways.orchestration.takeaway_orchestrator.workflow.load_source', changing_source):
                with self.assertRaisesRegex(ValueError, 'Source changed'):
                    runner.run(source, [1])
            self.assertFalse(runner.config.state_root.exists())

    def test_resume_rejects_path_traversal_before_reading_manifest(self):
        from learning_takeaways.orchestration.takeaway_orchestrator.cli import build_parser
        args = build_parser().parse_args(['resume', '--run-id', '../other', '--state-root', 'missing'])
        with self.assertRaisesRegex(ValueError, 'Invalid run identifier'):
            args.func(args)

    def test_interrupted_manifest_write_preserves_previous_version(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / 'manifest.json'
            path.write_bytes(b'{"old": true}\n')
            runner = Orchestrator(self.config(tmp), generator=FakeGenerator(), verifier=FakeVerifier())
            with patch('learning_takeaways.hooks.cleanup.os.replace', side_effect=OSError('interrupted')):
                with self.assertRaisesRegex(OSError, 'interrupted'):
                    runner._write_manifest(path, {'new': True})
            self.assertEqual(path.read_bytes(), b'{"old": true}\n')
            self.assertEqual([item.name for item in pathlib.Path(tmp).iterdir()], ['manifest.json'])

    def test_valid_not_executed_claim_forbids_independent_mode(self):
        class NotExecutedVerifier:
            def generate_json(self, **kwargs):
                payload = kwargs["payload"]
                return {
                    "field_path": payload["field_path"], "issues": [],
                    "claim_results": [
                        {"claim_id": item["claim_id"], "semantic_status": "NOT_EXECUTED",
                         "relevance_score": None, "relevance_explanation": "Semantic assessment could not run."}
                        for item in payload["evidence"]
                    ],
                }

        with tempfile.TemporaryDirectory() as tmp:
            source_path = pathlib.Path(tmp) / "source.json"
            source_path.write_text(json.dumps([SOURCE]), encoding="utf-8")
            result = Orchestrator(self.config(tmp), generator=FakeGenerator(), verifier=NotExecutedVerifier()).run(source_path, [1])
            self.assertIn(1,result.failed)
            self.assertFalse((pathlib.Path(tmp) / "out/question_1/question_1_evidence.json").exists())
            state=json.loads((result.state_dir / "question_1/semantic_stages.json").read_text(encoding="utf-8"))
            self.assertEqual(state["status"],"REVIEW_PENDING")
            self.assertEqual(state["current_field"],FIELDS[1])


if __name__ == "__main__":
    unittest.main()
