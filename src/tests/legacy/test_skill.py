import json
import pathlib
import sys
import tempfile
import unittest
import importlib.util
import shutil
import subprocess
from jsonschema import Draft202012Validator, FormatChecker

ROOT = pathlib.Path(__file__).resolve().parents[3] / "Runtime" / "Skill"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT.parent.parent / 'src'))
from learning_takeaways.extraction import extract_qa
from learning_takeaways.extraction import extraction_io
from learning_takeaways.verification import checklist_tracker_server as tracker
from learning_takeaways.generation import finalize_takeaway as finalizer
from learning_takeaways.generation import merge_verifier_result as verifier_merge


class ExtractorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = ROOT / "tests/fixtures/mini_udemy_results.html"
        cls.original_path = ROOT.parent.parent / "src/tests/fixtures/extract_qa_original.py"
        spec = importlib.util.spec_from_file_location("extract_original", cls.original_path)
        cls.original = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.original)

    def test_original_q1_content_preserved(self):
        old = self.original.extract_qa(str(self.html), [1])[0]
        new = extract_qa.extract_qa(str(self.html), [1])[0]
        for key in ("question_number", "question", "correct_answers", "explanation"):
            self.assertEqual(new[key], old[key], key)

    def test_reference_links_extracted_from_references(self):
        question = extract_qa.extract_qa(str(self.html), [1])[0]
        self.assertEqual(len(question["links"]), 2)
        self.assertIn("references", question["links"][-1]["source_sections"])
        self.assertTrue(all(link["url"].startswith("https://") for link in question["links"]))
        self.assertEqual(question["links"][0]["url"], "https://bad.example/incorrect")

    def test_request_validation(self):
        with self.assertRaises(ValueError):
            extract_qa.extract_qa(str(self.html), [])
        with self.assertRaises(ValueError):
            extract_qa.extract_qa(str(self.html), [0])

    def test_default_output_filename_uses_input_stem_and_label(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = pathlib.Path(tmp) / "my_quiz.html"
            shutil.copyfile(self.html, source)
            result = subprocess.run(
                [sys.executable, str(ROOT.parent.parent / "src" / "learning_takeaways" / "extraction" / "extract_qa.py"), str(source), "--question-range", "1", "--format", "markdown"],
                check=True, capture_output=True, text=True,
            )
            expected = pathlib.Path(tmp) / "my_quiz_extracted_questions.md"
            self.assertTrue(expected.is_file())
            self.assertEqual(pathlib.Path(json.loads(result.stdout)["output"]), expected)

    def test_full_mcq4_parity_if_available(self):
        full = pathlib.Path("/mnt/data/MCQ4 CCDVF.html")
        if not full.exists():
            self.skipTest("Original MCQ4 attachment is not available in this environment")
        nums = list(range(1, 54))
        old = self.original.extract_qa(str(full), nums)
        new = extract_qa.extract_qa(str(full), nums)
        self.assertEqual(len(new), 53)
        for a, b in zip(new, old):
            for key in ("question_number", "question", "correct_answers", "explanation"):
                self.assertEqual(a[key], b[key], f"Q{a['question_number']} {key}")
        self.assertEqual(len(new[0]["links"]), 3)


class ExtractionMarkdownTests(unittest.TestCase):
    def test_q3_markdown_parses_without_model_reconstruction(self):
        markdown = ROOT / "tests/fixtures/q3_extraction.md"
        parsed = extraction_io.parse_markdown(markdown.read_text(encoding="utf-8"))
        self.assertEqual(parsed[0]["question_number"], 3)
        self.assertEqual(len(parsed[0]["correct_answers"]), 2)
        self.assertEqual(len(parsed[0]["links"]), 3)
        self.assertEqual(parsed[0]["links"][0]["source_sections"], ["references"])

    def test_markdown_parser_rejects_missing_required_heading(self):
        with self.assertRaises(ValueError):
            extraction_io.parse_markdown("# Question 2\nPrompt\n## Correct answer(s)\n- Answer\n## Explanation\nText")


class TrackerTests(unittest.TestCase):
    def setUp(self):
        self.q = extract_qa.extract_qa(str(ROOT / "tests/fixtures/mini_udemy_results.html"), [1])[0]
        tracker.reset_tracker(1)

    def _record(self, field="takeaway.situation"):
        quote = "The SDK can pass undocumented parameters and should use trusted input."
        return {
            "claim_id": "s1", "field_path": field, "claim_type": "fact",
            "claim_text": "A service is blocked.", "quotation": quote,
            "quotation_source": "explanation",
            "verification": {"verdict": "NEEDS_HUMAN_REVIEW", "score": 80, "explanation": "Structurally present."},
        }

    def test_quote_lookup_exact_normalized_missing(self):
        source = tracker._source_sections(self.q)
        exact = tracker.lookup_source_text_logic(source, "The SDK can pass undocumented parameters and should use trusted input.", "explanation")
        self.assertEqual(exact["verdict"], "EXACT_MATCH")
        norm = tracker.lookup_source_text_logic(source, "The SDK can pass undocumented  parameters and should use trusted input.", "explanation")
        self.assertEqual(norm["verdict"], "NORMALIZED_ONLY")
        missing = tracker.lookup_source_text_logic(source, "nope", "explanation")
        self.assertEqual(missing["verdict"], "NOT_FOUND")

    def test_reset_and_update_incomplete(self):
        self.assertEqual(tracker.CHECKLIST_TRACKER["question_number"], 1)
        result = tracker.update_tracker("situation", {"takeaway": {"situation": "x"}, "evidence": []}, self.q)
        self.assertEqual(result["status"], "")
        self.assertFalse(tracker.global_completion()["complete"])

    def test_evidence_structural_complete_and_reset(self):
        partial = {"takeaway": {"situation": "A service is blocked."}, "evidence": [self._record()]}
        result = tracker.update_tracker("situation", partial, self.q)
        self.assertEqual(result["status"], "DONE")
        idle = tracker.reset_tracker(0)
        self.assertTrue(all(idle[key] == "" for key in tracker.TRACKED))

    def test_recommendation_tracker_requires_explanation_and_classification(self):
        quote = "The SDK can pass undocumented parameters and should use trusted input."
        recommendation = "Use trusted input when passing SDK parameters."
        partial = {
            "takeaway": {"recommendations": [recommendation]},
            "evidence": [{
                "claim_id": "rec1", "field_path": "takeaway.recommendations", "claim_type": "recommendation",
                "claim_text": recommendation, "quotation": quote, "quotation_source": "explanation",
                "recommendation_classification": "PRACTICAL_GUIDANCE",
                "verification": {"verdict": "NEEDS_HUMAN_REVIEW", "score": 80, "explanation": "Draft."},
            }],
        }
        partial["independent_verification"] = {"field_results": [{
            "field_path": "takeaway.recommendations", "assessment_status": "ASSESSED", "issues": []
        }]}
        self.assertEqual(tracker.update_tracker("recommendations", partial, self.q)["status"], "DONE")
        partial["independent_verification"]["field_results"][0]["assessment_status"] = "NOT_ASSESSED"
        self.assertEqual(tracker.update_tracker("recommendations", partial, self.q)["status"], "")
        partial["independent_verification"]["field_results"][0]["assessment_status"] = "ASSESSED"
        partial["independent_verification"]["field_results"][0].pop("assessment_status")
        self.assertEqual(tracker.update_tracker("recommendations", partial, self.q)["status"], "")
        partial["independent_verification"]["field_results"][0]["assessment_status"] = "ASSESSED"
        partial["evidence"][0]["quotation_source"] = "correct_answer"
        self.assertEqual(tracker.update_tracker("recommendations", partial, self.q)["status"], "")

    def test_execution_matrix_artifact_is_tracked_and_schema_validated(self):
        matrix = {"schema_version": "1.0.0", "questions": [{
            "question_number": 1, "claim_count": 2, "exact_match_count": 2,
            "semantic_checks_completed": 2, "supported_claim_count": 2,
            "score": 93, "execution_mode": "INDEPENDENT_AGENT", "overall_verdict": "PASS",
        }]}
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "execution_matrix.json"
            path.write_text(json.dumps(matrix), encoding="utf-8")
            result = tracker.update_tracker("execution_matrix", {"artifact_paths": {"execution_matrix": str(path)}}, self.q)
            self.assertEqual(result["status"], "DONE")

    def test_evidence_completeness_gate_and_global_completion(self):
        quote = "The SDK can pass undocumented parameters and should use trusted input."
        partial = {
            "takeaway": {"situation": "A service is blocked.", "solution": "Use a test environment.", "cs_concepts": [], "agentic_engineering_concepts": [], "recommendations": [], "links": []},
            "evidence": [
                {"claim_id": "s1", "field_path": "takeaway.situation", "claim_type": "fact", "claim_text": "A service is blocked.", "quotation": quote, "quotation_source": "explanation", "verification": {"verdict": "NEEDS_HUMAN_REVIEW", "score": 80, "explanation": "Awaiting independent review."}},
                {"claim_id": "s2", "field_path": "takeaway.solution", "claim_type": "fact", "claim_text": "Use a test environment.", "quotation": quote, "quotation_source": "explanation", "verification": {"verdict": "NEEDS_HUMAN_REVIEW", "score": 80, "explanation": "Awaiting independent review."}},
            ],
        }
        self.assertEqual(tracker.update_tracker("evidence_quotations", partial, self.q)["status"], "DONE")
        for key in tracker.TRACKED:
            tracker.CHECKLIST_TRACKER[key] = "DONE"
        self.assertTrue(tracker.global_completion()["complete"])
        tracker.reset_tracker(0)
        self.assertFalse(tracker.global_completion()["complete"])


class FinalizerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.q1 = extract_qa.extract_qa(str(ROOT / "tests/fixtures/mini_udemy_results.html"), [1])[0]

    def make_draft(self, text_verdict="EXACT_MATCH", relevance=94, relevance_explanation="The quotation explicitly describes the condition stated in the claim."):
        quote = "The SDK can pass undocumented parameters and should use trusted input."
        return {
            "question_number": 1,
            "takeaway": {"situation": "A service is blocked.", "solution": "Use trusted input.", "cs_concepts": [], "agentic_engineering_concepts": [], "recommendations": [], "links": []},
            "evidence": [
                {
                    "claim_id": "q1_s1", "field_path": "takeaway.situation", "claim_type": "fact",
                    "claim_text": "A service is blocked.", "quotation": quote, "quotation_source": "explanation",
                    "verification": {"verdict": "NEEDS_HUMAN_REVIEW", "score": 0, "explanation": "Draft."},
                    "verification_details": {"text_match_verdict": text_verdict, "relevance_score": relevance, "relevance_explanation": relevance_explanation, "semantic_status": "EXECUTED"},
                },
                {
                    "claim_id": "q1_sol1", "field_path": "takeaway.solution", "claim_type": "fact",
                    "claim_text": "Use trusted input.", "quotation": quote, "quotation_source": "explanation",
                    "verification": {"verdict": "NEEDS_HUMAN_REVIEW", "score": 0, "explanation": "Draft."},
                    "verification_details": {"text_match_verdict": "EXACT_MATCH", "relevance_score": 93, "relevance_explanation": "The source explicitly recommends trusted input.", "semantic_status": "EXECUTED"},
                },
            ],
            "independent_verification": {
                "executed": True, "status": "NOT_EXECUTED", "execution_mode": "INDEPENDENT_AGENT",
                "field_results": [{"field_path": field, "issues": []} for field in finalizer.FIELDS],
            },
            "retry_log": [],
            "overall_verification": {"verdict": "NEEDS_HUMAN_REVIEW", "score": 0, "human_review_required": True, "summary": "Draft"},
        }

    def with_recommendation(self, classification="PRACTICAL_GUIDANCE", recommendation="Use trusted input when passing SDK parameters."):
        draft = self.make_draft()
        draft["takeaway"]["recommendations"] = [recommendation]
        draft["evidence"].append({
            "claim_id": "q1_rec1", "field_path": "takeaway.recommendations", "claim_type": "recommendation",
            "claim_text": recommendation,
            "quotation": "The SDK can pass undocumented parameters and should use trusted input.",
            "quotation_source": "explanation",
            "recommendation_classification": classification,
            "verification": {"verdict": "NEEDS_HUMAN_REVIEW", "score": 0, "explanation": "Draft."},
            "verification_details": {"text_match_verdict": "EXACT_MATCH", "relevance_score": 95,
                                     "relevance_explanation": "The explanation explicitly recommends trusted input.",
                                     "semantic_status": "EXECUTED"},
        })
        return draft

    def test_recommendation_claim_requires_explanation_and_classification(self):
        draft = self.with_recommendation()
        doc = finalizer.finalize_document(draft, self.q1, "INDEPENDENT_AGENT")
        rec = next(x for x in doc["evidence"] if x["field_path"] == "takeaway.recommendations")
        self.assertEqual(rec["verification"]["verdict"], "SUPPORTED")
        self.assertEqual(doc["overall_verification"]["verdict"], "PASS")
        finalizer.validate_final_document(doc, ROOT / "takeaway_output_schema.json")
        md = finalizer.render_takeaways_md(doc)
        self.assertIn("| Recommendation | Classification |", md)
        self.assertIn("Use trusted input when passing SDK parameters.", md)
        self.assertIn("`PRACTICAL_GUIDANCE`", md)

    def test_recommendation_rendering_keeps_mandatory_classification_over_conditional_duplicate(self):
        draft = self.with_recommendation("ANTHROPIC_RECOMMENDATION")
        duplicate = dict(draft["evidence"][-1])
        duplicate["claim_id"] = "q1_rec2"
        duplicate["recommendation_classification"] = "PRACTICAL_GUIDANCE"
        draft["evidence"].append(duplicate)
        doc = finalizer.finalize_document(draft, self.q1, "INDEPENDENT_AGENT")
        md = finalizer.render_takeaways_md(doc)
        table = md.split("## Recommendations", 1)[1].split("## Links", 1)[0]
        self.assertEqual(table.count("Use trusted input when passing SDK parameters."), 1)
        self.assertIn("`ANTHROPIC_RECOMMENDATION`", table)
        self.assertNotIn("`PRACTICAL_GUIDANCE`", table)

    def test_recommendation_cannot_use_non_explanation_source(self):
        draft = self.with_recommendation()
        draft["evidence"][-1]["quotation_source"] = "correct_answer"
        errors = finalizer.coverage_errors(draft, self.q1)
        self.assertTrue(any("only the correct-answer explanation" in error for error in errors))

    def test_documentation_fact_is_not_a_valid_recommendation_classification(self):
        draft = self.with_recommendation("DOCUMENTATION_FACT")
        doc = finalizer.finalize_document(draft, self.q1, "INDEPENDENT_AGENT")
        self.assertNotEqual(doc["overall_verification"]["verdict"], "PASS")
        rec_result = next(x for x in doc["independent_verification"]["field_results"] if x["field_path"] == "takeaway.recommendations")
        self.assertTrue(any("invalid or missing classification" in issue for issue in rec_result["issues"]))

    def test_mandatory_recommendation_is_not_removed_for_solution_overlap(self):
        draft = self.with_recommendation("DOCUMENTATION_GUIDANCE", "Use trusted input.")
        draft["takeaway"]["solution"] = "Use trusted input."
        draft["evidence"][-1]["claim_text"] = "Use trusted input."
        self.assertEqual(finalizer.coverage_errors(draft, self.q1), [])

    def test_v13_q3_migration_preserves_19_claims_and_marks_recommendations_not_assessed(self):
        draft = json.loads((ROOT / "tests/fixtures/q3_v1_3_legacy_draft.json").read_text(encoding="utf-8"))
        source = json.loads((ROOT / "tests/fixtures/q3_extraction.json").read_text(encoding="utf-8"))[0]
        original_ids = [record["claim_id"] for record in draft["evidence"]]
        self.assertEqual(len(original_ids), 19)
        source_version = finalizer.prepare_document_contract(draft)
        self.assertEqual(source_version, "1.3.0")
        self.assertEqual([record["claim_id"] for record in draft["evidence"]], original_ids)
        self.assertEqual(draft["takeaway"]["recommendations"], [])
        rec_stage = next(x for x in draft["independent_verification"]["field_results"] if x["field_path"] == "takeaway.recommendations")
        self.assertEqual(rec_stage["assessment_status"], "NOT_ASSESSED")
        before_result_count = len(draft["independent_verification"]["field_results"])
        self.assertEqual(finalizer.prepare_document_contract(draft), "2.0.0")
        self.assertEqual(len(draft["independent_verification"]["field_results"]), before_result_count)
        doc = finalizer.finalize_document(draft, source, "NOT_EXECUTED")
        self.assertEqual(doc["schema_version"], "2.0.0")
        self.assertEqual(len(doc["evidence"]), 19)
        self.assertEqual([record["claim_id"] for record in doc["evidence"]], original_ids)
        self.assertEqual({r["verification_details"]["text_match_verdict"] for r in doc["evidence"]}, {"EXACT_MATCH"})
        self.assertEqual(sum(r["verification_details"]["semantic_status"] == "EXECUTED" for r in doc["evidence"]), 0)
        self.assertEqual(doc["overall_verification"]["verdict"], "NEEDS_HUMAN_REVIEW")
        matrix_row = finalizer.build_execution_matrix([doc])["questions"][0]
        self.assertEqual(matrix_row["claim_count"], 19)
        self.assertEqual(matrix_row["exact_match_count"], 19)
        self.assertEqual(matrix_row["semantic_checks_completed"], 0)
        self.assertEqual(matrix_row["supported_claim_count"], 0)
        self.assertEqual(matrix_row["score"], 0)
        rec_result = next(x for x in doc["independent_verification"]["field_results"] if x["field_path"] == "takeaway.recommendations")
        self.assertEqual(rec_result["assessment_status"], "NOT_ASSESSED")
        finalizer.validate_final_document(doc, ROOT / "takeaway_output_schema.json")

    def test_unversioned_v14_migration_preserves_explicit_legacy_unassessed_state(self):
        draft = json.loads((ROOT / "tests/fixtures/q3_legacy_draft.json").read_text(encoding="utf-8"))
        self.assertNotIn("schema_version", draft)
        self.assertIn("recommendations", draft["takeaway"])
        version = finalizer.prepare_document_contract(draft)
        self.assertEqual(version, "1.4.0")
        result = next(x for x in draft["independent_verification"]["field_results"] if x["field_path"] == "takeaway.recommendations")
        self.assertEqual(result["assessment_status"], "NOT_ASSESSED")

    def test_unversioned_v14_normal_field_result_is_marked_assessed(self):
        draft = self.make_draft()
        version = finalizer.prepare_document_contract(draft)
        self.assertEqual(version, "1.4.0")
        result = next(x for x in draft["independent_verification"]["field_results"] if x["field_path"] == "takeaway.recommendations")
        self.assertEqual(result["assessment_status"], "ASSESSED")

    def test_explicit_legacy_contract_versions_use_the_declared_migration_path(self):
        draft = json.loads((ROOT / "tests/fixtures/q3_v1_3_legacy_draft.json").read_text(encoding="utf-8"))
        draft["schema_version"] = "1.3.0"
        self.assertEqual(finalizer.prepare_document_contract(draft), "1.3.0")
        self.assertEqual(draft["schema_version"], "2.0.0")
        self.assertEqual(draft["takeaway"]["recommendations"], [])

    def test_v2_output_is_rejected_by_frozen_v13_and_v14_schemas(self):
        q1 = extract_qa.extract_qa(str(ROOT / "tests/fixtures/mini_udemy_results.html"), [1])[0]
        doc = finalizer.finalize_document(FinalizerTests().make_draft(), q1)
        for schema_path in (
            ROOT / "schemas/takeaway_output_v1.3.0.schema.json",
            ROOT / "schemas/takeaway_output_v1.4.0_unversioned.schema.json",
        ):
            schema = json.loads(schema_path.read_text())
            self.assertTrue(list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(doc)))

    def test_unknown_contract_version_is_rejected_without_mutation(self):
        draft = self.make_draft()
        draft["schema_version"] = "9.0.0"
        original = json.loads(json.dumps(draft))
        with self.assertRaisesRegex(ValueError, "Unsupported schema_version"):
            finalizer.prepare_document_contract(draft)
        self.assertEqual(draft, original)

    def test_null_schema_version_is_rejected_not_treated_as_unversioned(self):
        draft = self.make_draft()
        draft["schema_version"] = None
        with self.assertRaisesRegex(ValueError, "present but null"):
            finalizer.prepare_document_contract(draft)

    def test_unversioned_ambiguous_shape_is_rejected(self):
        draft = self.make_draft()
        draft["takeaway"].pop("recommendations")
        draft["evidence"][0]["field_path"] = "takeaway.recommendations"
        with self.assertRaises(ValueError):
            finalizer.prepare_document_contract(draft)

    def test_legacy_five_field_draft_is_migrated_without_false_recommendation_pass(self):
        draft = self.make_draft()
        draft["takeaway"].pop("recommendations")
        draft["independent_verification"]["field_results"] = [
            row for row in draft["independent_verification"]["field_results"]
            if row["field_path"] != "takeaway.recommendations"
        ]
        doc = finalizer.finalize_document(draft, self.q1, "INDEPENDENT_AGENT")
        self.assertEqual(doc["takeaway"]["recommendations"], [])
        rec_result = next(x for x in doc["independent_verification"]["field_results"] if x["field_path"] == "takeaway.recommendations")
        self.assertTrue(any("predates Recommendations" in issue for issue in rec_result["issues"]))
        self.assertEqual(rec_result["assessment_status"], "NOT_ASSESSED")
        self.assertEqual(doc["schema_version"], "2.0.0")
        self.assertEqual(doc["overall_verification"]["verdict"], "NEEDS_HUMAN_REVIEW")
        finalizer.validate_final_document(doc, ROOT / "takeaway_output_schema.json")

    def test_completed_empty_recommendations_table_says_none_identified(self):
        draft = self.make_draft()
        doc = finalizer.finalize_document(draft, self.q1, "INDEPENDENT_AGENT")
        self.assertEqual(
            next(x for x in doc["independent_verification"]["field_results"] if x["field_path"] == "takeaway.recommendations")["verdict"],
            "SUPPORTED",
        )
        md = finalizer.render_takeaways_md(doc)
        table = md.split("## Recommendations", 1)[1].split("## Links", 1)[0]
        self.assertIn("| No recommendations identified. | N/A |", table)

    def test_v2_recommendation_field_result_requires_explicit_assessment_status(self):
        draft = self.make_draft()
        draft["schema_version"] = "2.0.0"
        with self.assertRaisesRegex(ValueError, "must explicitly declare assessment_status"):
            finalizer.prepare_document_contract(draft)

    def test_not_assessed_recommendations_cannot_pass_even_without_issue_text(self):
        draft = self.make_draft()
        rec_result = next(
            x for x in draft["independent_verification"]["field_results"]
            if x["field_path"] == "takeaway.recommendations"
        )
        rec_result["assessment_status"] = "NOT_ASSESSED"
        rec_result["issues"] = []
        doc = finalizer.finalize_document(draft, self.q1, "INDEPENDENT_AGENT")
        result = next(
            x for x in doc["independent_verification"]["field_results"]
            if x["field_path"] == "takeaway.recommendations"
        )
        self.assertEqual(result["assessment_status"], "NOT_ASSESSED")
        self.assertEqual(result["verdict"], "NEEDS_HUMAN_REVIEW")
        self.assertFalse(doc["independent_verification"]["executed"])
        self.assertEqual(doc["overall_verification"]["verdict"], "NEEDS_HUMAN_REVIEW")
        self.assertTrue(any("has not been assessed" in issue for issue in result["issues"]))

    def test_legacy_recommendations_table_says_not_assessed_not_none_found(self):
        draft = json.loads((ROOT / "tests/fixtures/q3_legacy_draft.json").read_text(encoding="utf-8"))
        source = json.loads((ROOT / "tests/fixtures/q3_extraction.json").read_text(encoding="utf-8"))[0]
        doc = finalizer.finalize_document(draft, source, "NOT_EXECUTED")
        md = finalizer.render_takeaways_md(doc)
        table = md.split("## Recommendations", 1)[1].split("## Links", 1)[0]
        self.assertIn("| Not assessed. | N/A |", table)
        self.assertNotIn("No recommendations identified", table)

    def test_execution_matrix_counts_are_derived_from_final_evidence(self):
        q3draft = json.loads((ROOT / "tests/fixtures/q3_legacy_draft.json").read_text(encoding="utf-8"))
        q3source = json.loads((ROOT / "tests/fixtures/q3_extraction.json").read_text(encoding="utf-8"))[0]
        doc = finalizer.finalize_document(q3draft, q3source, "NOT_EXECUTED")
        matrix = finalizer.build_execution_matrix([doc])
        row = matrix["questions"][0]
        self.assertEqual(row["claim_count"], 19)
        self.assertEqual(row["exact_match_count"], 19)
        self.assertEqual(row["semantic_checks_completed"], 0)
        self.assertEqual(row["supported_claim_count"], 0)
        self.assertEqual(row["execution_mode"], "NOT_EXECUTED")
        self.assertEqual(row["overall_verdict"], "NEEDS_HUMAN_REVIEW")

    def test_execution_matrix_rejects_duplicate_claim_ids(self):
        one = finalizer.finalize_document(self.make_draft(), self.q1, "INDEPENDENT_AGENT")
        duplicate = json.loads(json.dumps(one))
        duplicate["evidence"][1]["claim_id"] = duplicate["evidence"][0]["claim_id"]
        with self.assertRaisesRegex(ValueError, "duplicate claim_id"):
            finalizer.execution_matrix_question(duplicate)

    def test_execution_matrix_sorts_questions_and_rejects_duplicates(self):
        one = finalizer.finalize_document(self.make_draft(), self.q1, "INDEPENDENT_AGENT")
        two = json.loads(json.dumps(one))
        two["question_number"] = 2
        matrix = finalizer.build_execution_matrix([two, one])
        self.assertEqual([x["question_number"] for x in matrix["questions"]], [1, 2])
        with self.assertRaises(ValueError):
            finalizer.build_execution_matrix([one, json.loads(json.dumps(one))])

    def test_execution_matrix_markdown_uses_ratio_columns(self):
        one = finalizer.finalize_document(self.make_draft(), self.q1, "INDEPENDENT_AGENT")
        md = finalizer.render_execution_matrix_md(finalizer.build_execution_matrix([one]))
        self.assertIn("| Question | Claims | Exact matches | Semantic checks | Supported claims | Score | Verification mode | Overall verdict |", md)
        self.assertIn("| 1 | 2 | 2/2 | 2/2 | 2/2 | 93/100 | `INDEPENDENT_AGENT` | `PASS` |", md)

    def test_migrate_cli_writes_structural_v2_draft_and_reports_source_version(self):
        with tempfile.TemporaryDirectory() as tmp:
            source_path = ROOT / "tests/fixtures/q3_v1_3_legacy_draft.json"
            output_path = pathlib.Path(tmp) / "migrated.json"
            result = subprocess.run([
                sys.executable, str(ROOT.parent.parent / "src" / "learning_takeaways" / "generation" / "finalize_takeaway.py"), "migrate",
                "--input", str(source_path), "--output", str(output_path),
            ], check=True, capture_output=True, text=True)
            document = json.loads(output_path.read_text())
            payload = json.loads(result.stdout)
            self.assertEqual(payload["source_contract_version"], "1.3.0")
            self.assertEqual(payload["target_contract_version"], "2.0.0")
            self.assertEqual(payload["migration_stage"], "STRUCTURAL_DRAFT_ONLY")
            self.assertEqual(document["schema_version"], "2.0.0")
            self.assertEqual(len(document["evidence"]), 19)

    def test_finalize_cli_writes_execution_matrix(self):
        with tempfile.TemporaryDirectory() as tmp:
            draft_path = pathlib.Path(tmp) / "draft.json"
            source_path = pathlib.Path(tmp) / "source.json"
            evidence_path = pathlib.Path(tmp) / "final_evidence.json"
            matrix_path = pathlib.Path(tmp) / "custom_matrix.json"
            takeaways_path = pathlib.Path(tmp) / "takeaways.md"
            evidence_md_path = pathlib.Path(tmp) / "evidence.md"
            draft_path.write_text(json.dumps(self.make_draft()), encoding="utf-8")
            source_path.write_text(json.dumps(self.q1), encoding="utf-8")
            result = subprocess.run([
                sys.executable, str(ROOT.parent.parent / "src" / "learning_takeaways" / "generation" / "finalize_takeaway.py"), "finalize",
                "--input", str(draft_path), "--source", str(source_path),
                "--output", str(evidence_path), "--takeaways-md", str(takeaways_path),
                "--evidence-md", str(evidence_md_path), "--matrix", str(matrix_path),
                "--execution-mode", "INDEPENDENT_AGENT",
            ], check=True, capture_output=True, text=True)
            self.assertTrue(evidence_path.is_file())
            self.assertTrue(takeaways_path.is_file())
            self.assertTrue(evidence_md_path.is_file())
            self.assertTrue(matrix_path.is_file())
            out = json.loads(result.stdout)
            self.assertEqual(out["execution_matrix_json"], str(matrix_path))
            self.assertEqual(json.loads(matrix_path.read_text())["questions"][0]["claim_count"], 2)

    def test_finalize_cli_does_not_create_matrix_by_default(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            draft, source = root / 'draft.json', root / 'source.json'
            draft.write_text(json.dumps(self.make_draft()), encoding='utf-8')
            source.write_text(json.dumps(self.q1), encoding='utf-8')
            result = subprocess.run([
                sys.executable, str(ROOT.parent.parent / 'src' / 'learning_takeaways' / 'generation' / 'finalize_takeaway.py'), 'finalize',
                '--input', str(draft), '--source', str(source), '--output', str(root / 'evidence.json'),
                '--execution-mode', 'INDEPENDENT_AGENT',
            ], check=True, capture_output=True, text=True)
            self.assertIsNone(json.loads(result.stdout)['execution_matrix_json'])
            self.assertFalse((root / 'execution_matrix.json').exists())

    def test_exact_match_and_relevance_can_support(self):
        doc = finalizer.finalize_document(self.make_draft(), self.q1)
        self.assertEqual(doc["evidence"][0]["verification"]["score"], 94)
        self.assertEqual(doc["evidence"][0]["verification"]["verdict"], "SUPPORTED")
        self.assertLessEqual(len(doc["evidence"][0]["verification"]["explanation"].split()), 20)
        self.assertEqual(doc["independent_verification"]["status"], "PASS")
        self.assertEqual(doc["overall_verification"]["verdict"], "PASS")
        finalizer.validate_final_document(doc, ROOT / "takeaway_output_schema.json")

    def test_chatgpt_sequential_same_model_can_never_claim_pass(self):
        draft = self.make_draft()
        doc = finalizer.finalize_document(draft, self.q1, "SEQUENTIAL_SAME_MODEL")
        self.assertTrue(doc["independent_verification"]["executed"])
        self.assertEqual(doc["independent_verification"]["status"], "NEEDS_HUMAN_REVIEW")
        self.assertEqual(doc["overall_verification"]["verdict"], "NEEDS_HUMAN_REVIEW")

    def test_normalized_only_is_never_supported(self):
        draft = self.make_draft("NORMALIZED_ONLY", 100)
        # Force whitespace-only difference against the exact source quotation.
        draft["evidence"][0]["quotation"] = "The SDK can pass undocumented  parameters and should use trusted input."
        doc = finalizer.finalize_document(draft, self.q1)
        record = doc["evidence"][0]
        self.assertEqual(record["verification_details"]["text_match_verdict"], "NORMALIZED_ONLY")
        self.assertEqual(record["verification"]["score"], 89)
        self.assertEqual(record["verification"]["verdict"], "NEEDS_HUMAN_REVIEW")

    def test_source_match_is_recalculated_not_trusted_from_model(self):
        draft = self.make_draft()
        draft["evidence"][0]["verification_details"]["text_match_verdict"] = "NOT_FOUND"
        doc = finalizer.finalize_document(draft, self.q1)
        self.assertEqual(doc["evidence"][0]["verification_details"]["text_match_verdict"], "EXACT_MATCH")

    def test_text_match_alone_does_not_pass_and_no_inflation(self):
        draft = self.make_draft("EXACT_MATCH", 12, "The quote does not support the stated claim.")
        doc = finalizer.finalize_document(draft, self.q1)
        self.assertEqual(doc["evidence"][0]["verification"]["score"], 12)
        self.assertEqual(doc["evidence"][0]["verification"]["verdict"], "UNSUPPORTED")
        self.assertEqual(doc["overall_verification"]["verdict"], "FAIL")

    def test_not_found_and_invalid_section_are_distinguished(self):
        draft = self.make_draft()
        draft["evidence"][0]["quotation"] = "quotation not present anywhere"
        doc = finalizer.finalize_document(draft, self.q1)
        self.assertEqual(doc["evidence"][0]["verification"]["verdict"], "QUOTE_NOT_FOUND")
        self.assertEqual(finalizer.lookup_source_text({"question": "source"}, "quote", "not_a_section"), "INVALID_SECTION")

    def test_invalid_source_section_is_preserved_as_a_deterministic_failure(self):
        draft = self.make_draft()
        draft["evidence"][0]["quotation_source"] = "typo_section"
        doc = finalizer.finalize_document(draft, self.q1)
        self.assertEqual(doc["evidence"][0]["verification_details"]["text_match_verdict"], "INVALID_SECTION")
        self.assertEqual(doc["evidence"][0]["verification"]["verdict"], "UNSUPPORTED")
        self.assertEqual(doc["overall_verification"]["verdict"], "FAIL")

    def test_missing_verifier_result_retains_full_not_executed_breakdown(self):
        draft = self.make_draft()
        del draft["independent_verification"]["field_results"][-1]
        doc = finalizer.finalize_document(draft, self.q1)
        self.assertFalse(doc["independent_verification"]["executed"])
        self.assertEqual(doc["independent_verification"]["status"], "NOT_EXECUTED")
        for record in doc["evidence"]:
            self.assertIn("verification_details", record)
            self.assertIn("semantic_status", record["verification_details"])
        finalizer.validate_final_document(doc, ROOT / "takeaway_output_schema.json")

    def test_claim_with_missing_semantic_result_is_not_deleted(self):
        draft = self.make_draft()
        draft["evidence"][0].pop("verification_details")
        doc = finalizer.finalize_document(draft, self.q1)
        details = doc["evidence"][0]["verification_details"]
        self.assertEqual(details["text_match_verdict"], "EXACT_MATCH")
        self.assertIsNone(details["relevance_score"])
        self.assertEqual(details["semantic_status"], "NOT_EXECUTED")
        self.assertEqual(doc["evidence"][0]["verification"]["verdict"], "NEEDS_HUMAN_REVIEW")

    def test_markdown_is_rendered_from_final_json_and_shows_not_executed(self):
        draft = self.make_draft()
        draft["evidence"][0].pop("verification_details")
        doc = finalizer.finalize_document(draft, self.q1)
        md = finalizer.render_evidence_md(doc)
        self.assertIn("Text match: **EXACT_MATCH**", md)
        self.assertIn("Semantic status: **NOT_EXECUTED**", md)
        self.assertIn("Semantic relevance: **N/A**", md)
        self.assertIn("Composite score: **0**/100", md)

    def test_q3_regression_all_19_claims_keep_complete_breakdown(self):
        draft = json.loads((ROOT / "tests/fixtures/q3_legacy_draft.json").read_text(encoding="utf-8"))
        source = json.loads((ROOT / "tests/fixtures/q3_extraction.json").read_text(encoding="utf-8"))[0]
        self.assertEqual(len(draft["evidence"]), 19)
        self.assertEqual(finalizer.coverage_errors(draft, source), [])
        doc = finalizer.finalize_document(draft, source, "NOT_EXECUTED")
        self.assertEqual(len(doc["evidence"]), 19)
        self.assertEqual({r["verification_details"]["text_match_verdict"] for r in doc["evidence"]}, {"EXACT_MATCH"})
        self.assertTrue(all(r["verification_details"]["semantic_status"] == "NOT_EXECUTED" for r in doc["evidence"]))
        self.assertTrue(all(r["verification_details"]["relevance_score"] is None for r in doc["evidence"]))
        self.assertEqual(doc["independent_verification"]["status"], "NOT_EXECUTED")
        self.assertEqual(doc["overall_verification"]["verdict"], "NEEDS_HUMAN_REVIEW")
        finalizer.validate_final_document(doc, ROOT / "takeaway_output_schema.json")

    def test_coverage_gate_detects_missing_concept_evidence(self):
        draft = self.make_draft()
        draft["takeaway"]["cs_concepts"] = ["Terraform"]
        errors = finalizer.coverage_errors(draft)
        self.assertTrue(any("Terraform" in e for e in errors))

    def test_extra_concept_evidence_is_rejected(self):
        draft = self.make_draft()
        draft["evidence"].append({
            "claim_id": "q1_extra_concept", "field_path": "takeaway.cs_concepts",
            "claim_type": "concept", "claim_text": "Terraform", "quotation": "The SDK can pass undocumented parameters and should use trusted input.",
            "quotation_source": "explanation", "verification_details": {
                "semantic_status": "EXECUTED", "relevance_score": 95,
                "relevance_explanation": "The source explicitly names the concept."
            }
        })
        errors = finalizer.coverage_errors(draft)
        self.assertTrue(any("extra evidence claim" in e and "cs_concepts" in e for e in errors))

    def test_extra_link_evidence_blocks_final_pass(self):
        draft = self.make_draft()
        draft["evidence"].append({
            "claim_id": "q1_extra_link", "field_path": "takeaway.links",
            "claim_type": "reference", "claim_text": "https://example.com/not-in-output",
            "quotation": "The SDK can pass undocumented parameters and should use trusted input.",
            "quotation_source": "explanation", "verification_details": {
                "semantic_status": "EXECUTED", "relevance_score": 99,
                "relevance_explanation": "This source link directly supports the takeaway."
            }
        })
        doc = finalizer.finalize_document(draft, self.q1, "INDEPENDENT_AGENT")
        self.assertNotEqual(doc["overall_verification"]["verdict"], "PASS")
        links_result = next(x for x in doc["independent_verification"]["field_results"] if x["field_path"] == "takeaway.links")
        self.assertTrue(any("extra evidence claim" in issue for issue in links_result["issues"]))

    def test_malformed_structure_audit_returns_errors_instead_of_crashing(self):
        errors = finalizer.coverage_errors({"takeaway": None, "evidence": [{"field_path": [], "claim_id": []}]})
        self.assertTrue(any("takeaway must be an object" in error for error in errors))
        self.assertTrue(any("unsupported field_path" in error for error in errors))
        self.assertTrue(any("non-empty claim_id" in error for error in errors))

    def test_duplicate_concepts_and_links_are_rejected(self):
        draft = self.make_draft()
        draft["takeaway"]["cs_concepts"] = ["API", "api"]
        draft["takeaway"]["agentic_engineering_concepts"] = ["API"]
        draft["takeaway"]["links"] = [
            {"title": "Reference", "url": "https://example.com/ref", "source_sections": ["references"]},
            {"title": "Reference", "url": "https://example.com/ref", "source_sections": ["references"]},
        ]
        draft["evidence"].extend([
            {"claim_id": "q1_api", "field_path": "takeaway.cs_concepts", "claim_type": "fact", "claim_text": "API", "quotation": "The SDK can pass undocumented parameters and should use trusted input.", "quotation_source": "explanation"},
            {"claim_id": "q1_link", "field_path": "takeaway.links", "claim_type": "fact", "claim_text": "https://example.com/ref", "quotation": "The SDK can pass undocumented parameters and should use trusted input.", "quotation_source": "explanation"},
        ])
        errors = finalizer.coverage_errors(draft)
        self.assertTrue(any("duplicate concept terms" in error for error in errors))
        self.assertTrue(any("duplicate URL" in error for error in errors))



class PackagingTests(unittest.TestCase):
    def test_install_script_copies_all_runtime_schemas_required_by_finalizer(self):
        install_script = (ROOT / "install.sh").read_text(encoding="utf-8")
        self.assertIn('"$ROOT/execution_matrix.schema.json"', install_script)
        self.assertIn('cp -R "$ROOT/schemas" "$MAIN/schemas"', install_script)
        self.assertTrue((ROOT / "schemas/takeaway_output_v1.3.0.schema.json").is_file())
        self.assertTrue((ROOT / "schemas/takeaway_output_v1.4.0_unversioned.schema.json").is_file())


class VerifierMergeTests(unittest.TestCase):
    def make_files(self, tmp):
        q1 = extract_qa.extract_qa(str(ROOT / "tests/fixtures/mini_udemy_results.html"), [1])[0]
        draft = FinalizerTests().make_draft()
        input_path = pathlib.Path(tmp) / "draft.json"
        response_path = pathlib.Path(tmp) / "response.json"
        output_path = pathlib.Path(tmp) / "merged.json"
        input_path.write_text(json.dumps(draft), encoding="utf-8")
        response = {
            "field_path": "takeaway.situation", "issues": [],
            "claim_results": [{
                "claim_id": "q1_s1", "semantic_status": "EXECUTED", "relevance_score": 95,
                "relevance_explanation": "The quotation directly supports the problem statement."
            }]
        }
        response_path.write_text(json.dumps(response), encoding="utf-8")
        return input_path, response_path, output_path, response, q1

    def test_merge_requires_exact_claim_id_set_and_preserves_quote_placeholder(self):
        with tempfile.TemporaryDirectory() as tmp:
            input_path, response_path, output_path, response, _ = self.make_files(tmp)
            result = verifier_merge.merge_response(str(input_path), str(response_path), "takeaway.situation", str(output_path))
            self.assertTrue(result["merged"])
            merged = json.loads(output_path.read_text())
            record = next(x for x in merged["evidence"] if x["claim_id"] == "q1_s1")
            self.assertEqual(record["verification_details"]["semantic_status"], "EXECUTED")
            self.assertEqual(record["verification_details"]["text_match_verdict"], "NOT_EXECUTED")
            response["claim_results"].append({
                "claim_id": "extra", "semantic_status": "EXECUTED", "relevance_score": 90,
                "relevance_explanation": "Extra result."
            })
            response_path.write_text(json.dumps(response), encoding="utf-8")
            with self.assertRaises(ValueError):
                verifier_merge.merge_response(str(input_path), str(response_path), "takeaway.situation", str(output_path))
            response["claim_results"] = []
            response_path.write_text(json.dumps(response), encoding="utf-8")
            with self.assertRaises(ValueError):
                verifier_merge.merge_response(str(input_path), str(response_path), "takeaway.situation", str(output_path))
            response["claim_results"] = [
                {"claim_id": "q1_s1", "semantic_status": "EXECUTED", "relevance_score": 95,
                 "relevance_explanation": "The quotation directly supports the problem statement."},
                {"claim_id": "q1_s1", "semantic_status": "EXECUTED", "relevance_score": 95,
                 "relevance_explanation": "Duplicate result for the same claim."},
            ]
            response_path.write_text(json.dumps(response), encoding="utf-8")
            with self.assertRaises(ValueError):
                verifier_merge.merge_response(str(input_path), str(response_path), "takeaway.situation", str(output_path))

    def test_mark_not_executed_retains_every_claim(self):
        with tempfile.TemporaryDirectory() as tmp:
            input_path, _, output_path, _, _ = self.make_files(tmp)
            result = verifier_merge.mark_not_executed(
                str(input_path), "takeaway.situation", "Verifier capability unavailable.", str(output_path)
            )
            self.assertEqual(result["claim_count"], 1)
            merged = json.loads(output_path.read_text())
            record = next(x for x in merged["evidence"] if x["claim_id"] == "q1_s1")
            self.assertEqual(record["verification_details"]["semantic_status"], "NOT_EXECUTED")
            self.assertIsNone(record["verification_details"]["relevance_score"])
            self.assertEqual(merged["independent_verification"]["execution_mode"], "NOT_EXECUTED")

    def test_mark_not_executed_does_not_promote_legacy_unassessed_recommendations(self):
        draft = json.loads((ROOT / "tests/fixtures/q3_v1_3_legacy_draft.json").read_text(encoding="utf-8"))
        finalizer.prepare_document_contract(draft)
        with tempfile.TemporaryDirectory() as tmp:
            input_path = pathlib.Path(tmp) / "draft.json"
            output_path = pathlib.Path(tmp) / "marked.json"
            input_path.write_text(json.dumps(draft), encoding="utf-8")
            verifier_merge.mark_not_executed(
                str(input_path), "takeaway.recommendations", "Verifier capability unavailable.", str(output_path)
            )
            marked = json.loads(output_path.read_text())
            result = next(x for x in marked["independent_verification"]["field_results"] if x["field_path"] == "takeaway.recommendations")
            self.assertEqual(result["assessment_status"], "NOT_ASSESSED")

    def test_recommendation_merge_records_assessment_status_separately_from_semantic_status(self):
        q1 = extract_qa.extract_qa(str(ROOT / "tests/fixtures/mini_udemy_results.html"), [1])[0]
        draft = FinalizerTests().with_recommendation()
        with tempfile.TemporaryDirectory() as tmp:
            input_path = pathlib.Path(tmp) / "draft.json"
            response_path = pathlib.Path(tmp) / "response.json"
            output_path = pathlib.Path(tmp) / "merged.json"
            input_path.write_text(json.dumps(draft), encoding="utf-8")
            response = {
                "field_path": "takeaway.recommendations", "issues": [],
                "claim_results": [{
                    "claim_id": "q1_rec1", "semantic_status": "NOT_EXECUTED", "relevance_score": None,
                    "relevance_explanation": "Verifier capability unavailable."
                }],
            }
            response_path.write_text(json.dumps(response), encoding="utf-8")
            verifier_merge.merge_response(str(input_path), str(response_path), "takeaway.recommendations", str(output_path))
            merged = json.loads(output_path.read_text())
            rec_result = next(x for x in merged["independent_verification"]["field_results"] if x["field_path"] == "takeaway.recommendations")
            self.assertEqual(rec_result["assessment_status"], "ASSESSED")
            self.assertEqual(merged["evidence"][-1]["verification_details"]["semantic_status"], "NOT_EXECUTED")

    def test_empty_field_requires_empty_result_list(self):
        with tempfile.TemporaryDirectory() as tmp:
            input_path, response_path, output_path, response, _ = self.make_files(tmp)
            response["field_path"] = "takeaway.cs_concepts"
            response["claim_results"] = []
            response_path.write_text(json.dumps(response), encoding="utf-8")
            result = verifier_merge.merge_response(str(input_path), str(response_path), "takeaway.cs_concepts", str(output_path))
            self.assertEqual(result["claim_count"], 0)


class SchemaTests(unittest.TestCase):
    def test_schema_is_valid_json(self):
        schema = json.loads((ROOT / "schemas/takeaway_output_v2.0.0.schema.json").read_text())
        self.assertIsNone(Draft202012Validator.check_schema(schema))

    def test_execution_matrix_schema_is_valid(self):
        schema = json.loads((ROOT / "execution_matrix.schema.json").read_text())
        self.assertIsNone(Draft202012Validator.check_schema(schema))

    def test_execution_matrix_rejects_counts_above_claim_total(self):
        doc = finalizer.finalize_document(FinalizerTests().make_draft(), extract_qa.extract_qa(str(ROOT / "tests/fixtures/mini_udemy_results.html"), [1])[0], "INDEPENDENT_AGENT")
        row = finalizer.execution_matrix_question(doc)
        row["exact_match_count"] = row["claim_count"] + 1
        with self.assertRaises(ValueError):
            finalizer.validate_execution_matrix({"schema_version": "1.0.0", "questions": [row]}, ROOT / "execution_matrix.schema.json")

    def test_tool_schema_valid_json(self):
        data = json.loads((ROOT / "extract_qa_tool_schema.json").read_text())
        self.assertEqual(data["name"], "extract_qa")

    def test_frozen_legacy_schema_snapshots_are_valid_and_separate(self):
        old_schema = json.loads((ROOT / "schemas/takeaway_output_v1.3.0.schema.json").read_text())
        v14_schema = json.loads((ROOT / "schemas/takeaway_output_v1.4.0_unversioned.schema.json").read_text())
        self.assertIsNone(Draft202012Validator.check_schema(old_schema))
        self.assertIsNone(Draft202012Validator.check_schema(v14_schema))
        self.assertEqual(old_schema["properties"]["evidence"]["items"]["properties"]["claim_type"]["enum"], ["fact", "inference"])
        self.assertEqual(len(old_schema["properties"]["independent_verification"]["properties"]["field_results"]["allOf"]), 5)
        self.assertEqual(len(v14_schema["properties"]["independent_verification"]["properties"]["field_results"]["allOf"]), 6)

    def test_current_schema_requires_contract_version_and_recommendation_assessment_status(self):
        q1 = extract_qa.extract_qa(str(ROOT / "tests/fixtures/mini_udemy_results.html"), [1])[0]
        doc = finalizer.finalize_document(FinalizerTests().make_draft(), q1)
        self.assertEqual(doc["schema_version"], "2.0.0")
        rec_result = next(x for x in doc["independent_verification"]["field_results"] if x["field_path"] == "takeaway.recommendations")
        self.assertEqual(rec_result["assessment_status"], "ASSESSED")
        missing_version = dict(doc)
        missing_version.pop("schema_version")
        with self.assertRaisesRegex(ValueError, "Unsupported finalized evidence version"):
            finalizer.validate_final_document(missing_version, ROOT / "takeaway_output_schema.json")
        missing_status = json.loads(json.dumps(doc))
        missing_status["independent_verification"]["field_results"] = [
            row for row in missing_status["independent_verification"]["field_results"]
            if row["field_path"] != "takeaway.recommendations"
        ] + [{"field_path":"takeaway.recommendations", "verdict":"NEEDS_HUMAN_REVIEW", "score":0, "explanation":"Review.", "issues":[]}]
        with self.assertRaises(ValueError):
            finalizer.validate_final_document(missing_status, ROOT / "takeaway_output_schema.json")

    def test_finalized_sample_schema(self):
        q1 = extract_qa.extract_qa(str(ROOT / "tests/fixtures/mini_udemy_results.html"), [1])[0]
        draft = FinalizerTests().make_draft()
        doc = finalizer.finalize_document(draft, q1)
        schema = json.loads((ROOT / "schemas/takeaway_output_v2.0.0.schema.json").read_text())
        errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(doc))
        self.assertEqual(errors, [])

    def test_schema_requires_complete_per_claim_verification_breakdown(self):
        q1 = extract_qa.extract_qa(str(ROOT / "tests/fixtures/mini_udemy_results.html"), [1])[0]
        doc = finalizer.finalize_document(FinalizerTests().make_draft(), q1)
        doc["evidence"][0].pop("verification_details")
        schema = json.loads((ROOT / "schemas/takeaway_output_v2.0.0.schema.json").read_text())
        errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(doc))
        self.assertTrue(any("verification_details" in e.message for e in errors))

    def test_schema_requires_exactly_one_result_for_each_field(self):
        q1 = extract_qa.extract_qa(str(ROOT / "tests/fixtures/mini_udemy_results.html"), [1])[0]
        doc = finalizer.finalize_document(FinalizerTests().make_draft(), q1)
        doc["independent_verification"]["field_results"] = [doc["independent_verification"]["field_results"][0]] * 6
        schema = json.loads((ROOT / "schemas/takeaway_output_v2.0.0.schema.json").read_text())
        errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(doc))
        self.assertTrue(errors)
        with self.assertRaises(ValueError):
            finalizer.validate_final_document(doc, ROOT / "takeaway_output_schema.json")


if __name__ == "__main__":
    unittest.main()
