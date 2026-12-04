import unittest
import tempfile
import json
from pathlib import Path
from unittest.mock import patch
import sys
PROJECT_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / 'src'))
from learning_takeaways.migrations.historical_refresh import runner
from learning_takeaways.orchestration import codex_pipeline
from learning_takeaways.migrations.historical_refresh.markdown_patch import concepts,replace_concepts,add_missing_links,patch_full_exam
from learning_takeaways.migrations.historical_refresh.concept_review import validate
from learning_takeaways.migrations.historical_refresh.link_completion import compare

RAW=(b'# Question 1\r\n## Situation\r\nunchanged\r\n## CS Concepts\r\n\r\n- queue\r\n'
     b'\r\nVerification: **SUPPORTED** (100/100)\r\n## Agentic Engineering Concepts\r\n\r\n'
     b'- agent\r\n- irrelevant\r\n\r\nVerification: **SUPPORTED** (99/100)\r\n'
     b'## Links\r\n\r\n- None\r\n\r\n## Overall Verification\r\nstays\r\n')


class RefreshTests(unittest.TestCase):
    def test_existing_terms_only(self):
        original=concepts(RAW)
        decision={'agentic':['agent'],'cs':['queue'],'remove':['irrelevant'],'uncertain':[]}
        self.assertEqual(validate(original,decision),{'agentic':['agent'],'cs':['queue']})
        decision['cs'].append('invented')
        with self.assertRaises(ValueError):validate(original,decision)

    def test_ambiguity_retains_original_category_for_audit(self):
        decision={'agentic':['agent'],'cs':['queue'],'remove':[],'uncertain':['irrelevant']}
        self.assertEqual(validate(concepts(RAW),decision),
                         {'agentic':['agent','irrelevant'],'cs':['queue']})

    def test_patch_preserves_unrelated_sections_and_empty_category(self):
        edited=replace_concepts(RAW,{'cs':['queue','agent'],'agentic':[]})
        self.assertIn(b'## Situation\r\nunchanged\r\n',edited)
        self.assertIn(b'## Overall Verification\r\nstays',edited)
        self.assertIn(b'- None\r\n',edited)
        self.assertIn(b'Historical verification of previous classification:',edited)

    def test_link_addition_is_idempotent(self):
        link={'title':'Docs','url':'https://example.com/doc','source_sections':['references']}
        edited,missing=add_missing_links(RAW,[link])
        self.assertEqual(missing,[link['url']])
        again,missing=add_missing_links(edited,[link])
        self.assertEqual(again,edited)
        self.assertEqual(missing,[])

    def test_indexed_link_isolation_and_parentheses(self):
        source = ('# Question 1\n## Explanation\n[One](<https://example.com/a_(b)>)\n'
                  '# Question 2\n## Explanation\n[Two](https://example.com/other)\n')
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'source.md'
            path.write_text(source, encoding='utf-8')
            first = compare(RAW, path, 1)
            self.assertEqual([x['url'] for x in first['missing']], ['https://example.com/a_(b)'])
            edited, _ = add_missing_links(RAW, first['missing'])
            self.assertEqual(compare(edited, path, 1)['missing'], [])
            self.assertEqual(compare(edited, path, 1)['unexpected'], [])
            self.assertNotIn(b'example.com/other', edited)

    def test_duplicate_and_unexpected_links_reported(self):
        raw = RAW.replace(b'- None', b'- [A](https://example.com/a)\r\n- [A](https://example.com/a)')
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'source.md'
            path.write_text('# Question 1\n## Explanation\nNo links.\n', encoding='utf-8')
            result = compare(raw, path, 1)
            self.assertEqual(result['duplicates'], ['https://example.com/a'])
            self.assertEqual(result['unexpected'], ['https://example.com/a'])

    def test_interrupted_transaction_rolls_back(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            first, second = base/'first.md', base/'second.md'
            first.write_bytes(b'one'); second.write_bytes(b'two')
            real_write = runner.atomic_write
            def failing_write(path, data):
                if Path(path) == second and data == b'changed two':
                    raise OSError('simulated interruption')
                return real_write(path, data)
            with patch.object(runner, 'atomic_write', side_effect=failing_write):
                with self.assertRaises(OSError):
                    runner.apply_transaction([(first, runner.sha256(b'one'), b'changed one'),
                                              (second, runner.sha256(b'two'), b'changed two')], base/'stage')
            self.assertEqual(first.read_bytes(), b'one')
            self.assertEqual(second.read_bytes(), b'two')
            self.assertEqual(runner.recover_transaction(base/'stage')['phase'], 'rolled_back')

    def test_recover_after_process_exit_and_remove_own_stage(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            path = base/'output.md'; path.write_bytes(b'after')
            stage = base/'transaction'; stage.mkdir()
            (stage/'0.backup').write_bytes(b'before')
            leftover = path.with_name(path.name+'.historical-refresh-stage')
            leftover.write_bytes(b'partially written')
            journal = {'phase':'prepared','files':[{'path':str(path), 'backup':'0.backup',
                       'before':runner.sha256(b'before'),'after':runner.sha256(b'after')}]}
            (stage/'journal.json').write_text(json.dumps(journal), encoding='utf-8')
            self.assertEqual(runner.recover_transaction(stage)['phase'], 'rolled_back')
            self.assertEqual(path.read_bytes(), b'before')
            self.assertFalse(leftover.exists())

    def test_move_both_directions_remove_and_reject_omission(self):
        original = {'agentic': ['queue', 'agent'], 'cs': ['tools', 'noise']}
        decision = {'agentic': ['agent', 'tools'], 'cs': ['queue'],
                    'remove': ['noise'], 'uncertain': []}
        self.assertEqual(validate(original, decision),
                         {'agentic': ['agent', 'tools'], 'cs': ['queue']})
        decision['remove'] = []
        with self.assertRaises(ValueError):
            validate(original, decision)

    def test_duplicate_and_empty_results(self):
        original = {'agentic': ['noise', 'noise'], 'cs': ['other']}
        decision = {'agentic': [], 'cs': [], 'remove': ['noise', 'other'], 'uncertain': []}
        self.assertEqual(validate(original, decision), {'agentic': [], 'cs': []})

    def test_brackets_in_link_title_are_preserved(self):
        link = {'title':'Docs [API]', 'url':'https://example.com/a_(b)', 'source_sections':['question']}
        edited, _ = add_missing_links(RAW, [link])
        self.assertIn(b'Docs \\[API\\]', edited)
        self.assertEqual(add_missing_links(edited, [link])[1], [])

    def test_full_exam_patch_matches_question_and_preserves_neighbors(self):
        assignments = {'agentic': ['agent'], 'cs': ['queue']}
        links = [{'title': 'A', 'url': 'https://example.com/a', 'source_sections': ['question']}]
        second = RAW.replace(b'# Question 1', b'# Question 2', 1)
        full = b'Preface\r\n' + RAW + second
        edited = patch_full_exam(full, 1, assignments, links)
        question, _ = add_missing_links(replace_concepts(RAW, assignments), links)
        self.assertEqual(edited, b'Preface\r\n' + question + second)
        with self.assertRaises(ValueError):
            patch_full_exam(RAW + RAW, 1, assignments, links)

    def test_build_changes_checks_and_updates_both_copies(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            source, question, full = base/'source.md', base/'question.md', base/'full.md'
            source.write_text('# Question 1\n## Explanation\n[A](https://example.com/a)\n', encoding='utf-8')
            question.write_bytes(RAW); full.write_bytes(b'Preface\r\n'+RAW)
            original = concepts(RAW)
            decision = {'agentic':['agent'], 'cs':['queue'], 'remove':['irrelevant'], 'uncertain':[]}
            link_data = compare(RAW, source, 1)
            row = {'exam':'E', 'number':1, 'source':str(source), 'question_file':str(question),
                   'question_sha256':runner.sha256(RAW), 'full_file':str(full),
                   'full_sha256':runner.sha256(full.read_bytes())}
            record = {**row, 'decision':decision, 'accepted':validate(original,decision),
                      'links':link_data['links'], 'link_metadata':link_data['metadata']}
            changes = runner.build_changes({'decisions':{'E:1':record}}, [row])
            self.assertEqual(len(changes), 2)
            by_path = {path: data for path, _, data in changes}
            self.assertEqual(by_path[full], b'Preface\r\n'+by_path[question])
            self.assertEqual(question.read_bytes(), RAW)

    def test_scheduler_retries_app_server_timeout(self):
        item = {'status':'BLOCKED', 'errors':[{'error':'Timed out after 157s waiting for app-server'}]}
        self.assertTrue(codex_pipeline.retryable_block(item))

    def test_scheduler_accepts_parenthesized_remote_links(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            markdown = base/'full.md'
            markdown.write_text('[Remote](<https://example.com/a_(b)>)\n', encoding='utf-8')
            codex_pipeline.validate_links(base, markdown)

if __name__=='__main__':unittest.main()
