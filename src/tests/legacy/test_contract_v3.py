"""Deterministic regression checks; no live model calls or evaluation-folder reads."""
import copy
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
sys.path.insert(0,str(ROOT/'src'))
sys.path.insert(0,str(ROOT/'Runtime'/'Skill'))
from learning_takeaways.extraction.question_links import extract_question_links, extract_file, provenance_errors
from learning_takeaways.migrations.remove_link_verification_lines import transform, migrate, reconciled_hashes
from learning_takeaways.generation.semantic_contract import STAGE_ORDER, validate_stage
from learning_takeaways.generation.stage_execution import StageExecution, StageBlocked
from learning_takeaways.generation import finalize_takeaway as finalizer
from learning_takeaways.orchestration import codex_pipeline as pipeline

MD = '''# Question 1

A service must decouple producers from consumers. Which design should it use?

## Correct answer(s)

- Use a queue.

## Explanation

Use a queue to decouple producers and consumers.

## Links

- [Docs](https://docs.example/queue) (references)
'''
TAKEAWAY = {'agentic_engineering_concepts':[], 'cs_concepts':['queue'],
            'situation':'A service must decouple producers from consumers.',
            'solution':'Use a queue.', 'recommendations':['Use a queue to decouple producers and consumers.']}


def stage_response(field):
    value=TAKEAWAY[field.split('.')[1]]
    values=value if isinstance(value,list) else [value]
    section={'takeaway.situation':'question','takeaway.solution':'correct_answer'}.get(field,'explanation')
    records=[]
    for i,item in enumerate(values):
        record={'claim_id':f'q1_{field.split(".")[1]}_{i}', 'field_path':field,
                'claim_type':'recommendation' if field.endswith('recommendations') else 'fact',
                'claim_text':item,'quotation':item,'quotation_source':section,
                'recommendation_classification':'PRACTICAL_GUIDANCE' if field.endswith('recommendations') else None}
        records.append(record)
    return {'question_number':1,'field_path':field,'value':value,'evidence':records}


class LinksTests(unittest.TestCase):
    def test_markdown_boundaries_references_duplicates_and_html(self):
        text=MD.replace('- [Docs](https://docs.example/queue) (references)', '''[Docs][q]
[Duplicate](https://docs.example/queue)
<a href="https://docs.example/html">HTML</a>

[q]: https://docs.example/queue
```
# Question 999
[fake](https://bad.example/code)
```
''') + '\n# Question 2\n\n[other](https://bad.example/next)\n'
        links,meta=extract_question_links(text,1)
        self.assertEqual([x['url'] for x in links],['https://docs.example/queue','https://docs.example/html'])
        self.assertEqual(meta['question_end'],text.index('# Question 2'))
        self.assertEqual(len(meta['occurrences']),3)
        for item in meta['occurrences']:
            self.assertTrue(meta['question_start']<=item['start']<item['end']<=meta['question_end'])

    def test_no_cross_question_reference_resolution(self):
        text='# Question 1\n[x][local]\n\n# Question 2\n[local]: https://bad.example/next\n'
        self.assertEqual(extract_question_links(text,1)[0],[])

    def test_duplicate_and_missing_boundaries_fail(self):
        for text,number in [(MD+MD,1),(MD,2)]:
            with self.assertRaises(ValueError):extract_question_links(text,number)

    def test_balanced_urls_and_unicode_offsets(self):
        text=MD.replace('https://docs.example/queue','https://docs.example/f(x)').replace('A service','A café service')
        links,meta=extract_question_links(text,1)
        self.assertEqual(links[0]['url'],'https://docs.example/f(x)')
        self.assertEqual(meta['question_end'],len(text))

    def test_html_question_isolation_and_reference_sections(self):
        def q(n,url):
            return f'<div class="question-result-pane-wrapper"><div class="question-header-collapsed-text">Question {n}</div><div id="overall-explanation"><p>References:</p><p><a href="{url}">Doc</a></p></div></div>'
        text=q(1,'https://docs.example/one')+q(2,'https://bad.example/next')
        links,meta=extract_question_links(text,1,format='html')
        self.assertEqual(links,[{'title':'Doc','url':'https://docs.example/one','source_sections':['references']}])
        self.assertEqual(meta['question_end'],text.index('<div class="question-result-pane-wrapper">',1))
        with self.assertRaises(ValueError):extract_question_links(text+q(1,'https://bad.example/dup'),1,format='html')
        with self.assertRaises(ValueError):extract_question_links(text[:-6],2,format='html')

    def test_json_preserves_supported_handoff(self):
        record={'question_number':1,'question':'Q','correct_answers':['A'],'explanation':'E',
                'links':[{'title':'T','url':'https://docs.example/one','source_sections':['references']}]}
        links,meta=extract_question_links(json.dumps([record]),1,format='json')
        self.assertEqual(links,record['links'])
        self.assertEqual(meta['format'],'json')


class PipelineTests(unittest.TestCase):
    def test_main_pipeline_enforces_stages_and_only_five_reviews(self):
        with tempfile.TemporaryDirectory() as tmp:
            work=Path(tmp);source=work/'input.md';source.write_text(MD,encoding='utf-8')
            from learning_takeaways.extraction import extraction_io
            record=extraction_io.parse_markdown(MD,str(source))[0]
            record['_link_source_path']=str(source)
            extraction=work/'input.json';extraction.write_text(json.dumps(record),encoding='utf-8')
            calls=[]
            class Runtime:
                def start_thread(self,**kwargs):return f'thread-{len(calls)}'
                def run_turn(self,thread,prompt,output_schema,timeout):
                    if 'value' in output_schema['properties']:
                        field=output_schema['properties']['field_path']['enum'][0]
                        calls.append(('generation',field))
                        response=stage_response(field)
                        for accepted in STAGE_ORDER[:list(STAGE_ORDER).index(field)]:
                            self_assert=accepted.split('.')[1]
                            assert self_assert in prompt
                    else:
                        # The single field is stated immediately after "Field:".
                        import re
                        field=re.search(r'Field path: (takeaway\.\w+)',prompt)[1]
                        calls.append(('review',field))
                        response={'field_path':field,'issues':[],'claim_results':[
                            {'claim_id':r['claim_id'],'semantic_status':'EXECUTED','relevance_score':100,
                             'relevance_explanation':'The source directly supports the claim.'}
                            for r in stage_response(field)['evidence']]}
                    return SimpleNamespace(final_message=json.dumps(response),turn_id='turn',
                                           notifications=[],token_usage=None)
            with patch.object(pipeline,'register_job_thread'),patch.object(pipeline,'SEMANTIC_TURN_LOCK',work/'lock'):
                pipeline.process_semantic_question(Runtime(),{},1,extraction,work/'out',work/'staging',1,3)
            self.assertEqual(calls, [(phase,f) for f in STAGE_ORDER for phase in ('generation','review')])
            final=json.loads((work/'out/Question_001_evidence.json').read_text(encoding='utf-8'))
            finalizer.validate_final_document(final,ROOT/'Runtime/Skill/takeaway_output_schema.json')
            self.assertEqual(final['schema_version'],'3.0.0')
            self.assertEqual(len(final['independent_verification']['field_results']),5)
            self.assertFalse(any(r['field_path']=='takeaway.links' for r in final['evidence']))
            self.assertEqual(final['overall_verification']['score'],100)
            self.assertEqual(final['overall_verification']['verdict'],'NEEDS_HUMAN_REVIEW')
            md=(work/'out/Question_001_takeaways.md').read_text(encoding='utf-8')
            self.assertNotIn('Verification:',md.split('## Links')[1].split('## Overall')[0])
            self.assertEqual(len(finalizer.build_execution_matrix([final])['questions']),1)
            from learning_takeaways.verification import checklist_tracker_server as tracker
            updated_source=json.loads(extraction.read_text(encoding='utf-8'))
            self.assertTrue(tracker._has_evidence(final,'links',finalizer.source_sections(updated_source)))
            self.assertTrue(tracker._has_evidence(final,'evidence_quotations',finalizer.source_sections(updated_source)))
            self.assertTrue(tracker._has_evidence(final,'independent_verification',finalizer.source_sections(updated_source)))
            bad=copy.deepcopy(final);bad['link_extraction']['question_end']=1
            with self.assertRaises(ValueError):finalizer.validate_final_document(bad,ROOT/'Runtime/Skill/takeaway_output_schema.json')
            bad=copy.deepcopy(final);bad['independent_verification']['field_results'].append({'field_path':'takeaway.links'})
            with self.assertRaises(ValueError):finalizer.validate_final_document(bad,ROOT/'Runtime/Skill/takeaway_output_schema.json')

    def test_cross_category_duplicate_rejected(self):
        record={'question':'queue','correct_answers':['queue'],'explanation':'queue','links':[]}
        with self.assertRaises(ValueError):
            validate_stage(stage_response('takeaway.cs_concepts'),1,'takeaway.cs_concepts',record,{'agentic_engineering_concepts':['queue']})


class StageExecutionTests(unittest.TestCase):
    identity = {'runtime':'test','model':'fake','effort':'low'}

    def source(self):
        from learning_takeaways.extraction import extraction_io
        return extraction_io.parse_markdown(MD)[0]

    def engine(self,tmp,source=None,attempts=2):
        return StageExecution(Path(tmp)/'stages.json',source or self.source(),self.identity,max_attempts=attempts)

    def run_callbacks(self,events,*,responses=None,score=100,issues=None):
        def generate(field,accepted,outcomes,error):
            events.append(('generation',field))
            index=list(STAGE_ORDER).index(field)
            self.assertEqual(list(accepted),[x.split('.')[1] for x in STAGE_ORDER[:index]])
            self.assertEqual(list(outcomes),list(STAGE_ORDER[:index]))
            return copy.deepcopy(responses[field] if responses else stage_response(field))
        def review(field,generated,accepted,outcomes,error):
            events.append(('review',field))
            self.assertNotIn(field.split('.')[1],accepted)
            return {'field_path':field,'issues':issues.get(field,[]) if issues else [],
                    'claim_results':[{'claim_id':r['claim_id'],'semantic_status':'EXECUTED',
                                      'relevance_score':score,
                                      'relevance_explanation':'The quotation supports this claim.'}
                                     for r in generated['evidence']]}
        return generate,review

    def test_interruption_resumes_review_without_repeating_generation(self):
        with tempfile.TemporaryDirectory() as tmp:
            events=[];generate,healthy_review=self.run_callbacks(events)
            def interrupted(*args):
                events.append(('interrupted_review',args[0]))
                raise KeyboardInterrupt()
            engine=self.engine(tmp)
            with self.assertRaises(KeyboardInterrupt):engine.run(generate,interrupted,pipeline.generation_schema())
            state=json.loads(engine.path.read_text(encoding='utf-8'))
            self.assertEqual(state['phase'],'REVIEW')
            self.assertEqual(state['status'],'REVIEW_PENDING')
            self.assertEqual(state['fields'][STAGE_ORDER[0]]['status'],'GENERATED')
            resumed = self.engine(tmp)
            with self.assertRaises(StageBlocked):
                resumed.run(generate,healthy_review,pipeline.generation_schema())
            # The fixture knows the interrupted callback did not deliver a review.
            resumed.resolve_uncertain_delivery(confirmed_not_delivered=True)
            resumed.run(generate,healthy_review,pipeline.generation_schema())
            self.assertEqual(events.count(('generation',STAGE_ORDER[0])),1)
            self.assertEqual(events[2],('review',STAGE_ORDER[0]))
            self.assertEqual(events[3],('generation',STAGE_ORDER[1]))

    def test_completed_sequence_is_replayed_without_model_calls(self):
        with tempfile.TemporaryDirectory() as tmp:
            events=[];generate,review=self.run_callbacks(events)
            first=self.engine(tmp).run(generate,review,pipeline.generation_schema())
            count=len(events)
            second=self.engine(tmp).run(generate,review,pipeline.generation_schema())
            self.assertEqual(first,second)
            self.assertEqual(len(events),count)

    def test_exhausted_review_stops_next_stage_and_can_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            events=[];generate,review=self.run_callbacks(events)
            def malformed(field,*args):
                events.append(('bad_review',field))
                return {'bad':True}
            engine=self.engine(tmp)
            with self.assertRaises(StageBlocked):engine.run(generate,malformed,pipeline.generation_schema())
            self.assertEqual(events,[('generation',STAGE_ORDER[0])]+[('bad_review',STAGE_ORDER[0])]*2)
            self.assertEqual(engine.state['status'],'REVIEW_PENDING')
            self.assertEqual(list(engine.state['fields']),[STAGE_ORDER[0]])
            self.engine(tmp).run(generate,review,pipeline.generation_schema())
            self.assertEqual(events.count(('generation',STAGE_ORDER[0])),1)
            self.assertEqual(len(engine.output_retry_log),2)
            self.assertNotIn('phase',engine.output_retry_log[0])

    def test_not_executed_review_is_preserved_and_stops_progress(self):
        with tempfile.TemporaryDirectory() as tmp:
            responses={f:stage_response(f) for f in STAGE_ORDER}
            responses[STAGE_ORDER[0]]={'question_number':1,'field_path':STAGE_ORDER[0],
                'value':['AI agent'],'evidence':[{'claim_id':'q1_agentic_0','field_path':STAGE_ORDER[0],
                'claim_type':'fact','claim_text':'AI agent','quotation':'AI agent','quotation_source':'question',
                'recommendation_classification':None}]}
            source=self.source();source['question']='An AI agent uses tools.'
            events=[];generate,_=self.run_callbacks(events,responses=responses)
            def unavailable(field,generated,*args):
                events.append(('review',field))
                return {'field_path':field,'issues':[], 'claim_results':[
                    {'claim_id':r['claim_id'],'semantic_status':'NOT_EXECUTED','relevance_score':None,
                     'relevance_explanation':'The verifier capability is unavailable.'} for r in generated['evidence']]}
            engine=self.engine(tmp,source)
            with self.assertRaises(StageBlocked):engine.run(generate,unavailable,pipeline.generation_schema())
            self.assertEqual(events,[('generation',STAGE_ORDER[0]),('review',STAGE_ORDER[0])])
            saved=json.loads(engine.path.read_text(encoding='utf-8'))
            self.assertEqual(saved['fields'][STAGE_ORDER[0]]['last_review_response']['claim_results'][0]['semantic_status'],'NOT_EXECUTED')

    def test_low_score_is_not_retried_and_is_visible_to_next_field(self):
        with tempfile.TemporaryDirectory() as tmp:
            events=[];generate,review=self.run_callbacks(events,score=78)
            seen=[]
            def inspect(field,accepted,outcomes,error):
                if field==STAGE_ORDER[2]:
                    seen.append(outcomes[STAGE_ORDER[1]])
                return generate(field,accepted,outcomes,error)
            engine=self.engine(tmp);engine.run(inspect,review,pipeline.generation_schema())
            self.assertEqual(len(events),10)
            self.assertEqual(engine.output_retry_log,[])
            self.assertEqual(seen[0]['score'],78)
            self.assertEqual(seen[0]['verdict'],'NEEDS_HUMAN_REVIEW')

    def test_empty_category_with_omission_is_flagged_without_forced_terms(self):
        with tempfile.TemporaryDirectory() as tmp:
            responses={f:stage_response(f) for f in STAGE_ORDER}
            responses[STAGE_ORDER[1]]['value']=[];responses[STAGE_ORDER[1]]['evidence']=[]
            events=[];generate,review=self.run_callbacks(events,responses=responses,
                issues={STAGE_ORDER[1]:['The source includes queue as a relevant CS concept.']})
            engine=self.engine(tmp);accepted,records,_=engine.run(generate,review,pipeline.generation_schema())
            self.assertEqual(accepted['cs_concepts'],[])
            self.assertFalse(any(r['field_path']==STAGE_ORDER[1] for r in records))
            outcome=engine.state['fields'][STAGE_ORDER[1]]['outcome']
            self.assertEqual(outcome['verdict'],'NEEDS_HUMAN_REVIEW')
            self.assertTrue(outcome['issues'])

    def test_both_concept_categories_can_be_genuinely_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            source={'question_number':1,'question':'A team needs a meeting date.',
                    'correct_answers':['Choose Friday.'],
                    'explanation':'Choose Friday because everyone is available.','links':[]}
            responses={}
            for field in STAGE_ORDER:
                value=[] if field in STAGE_ORDER[:2] else {
                    'takeaway.situation':source['question'],
                    'takeaway.solution':source['correct_answers'][0],
                    'takeaway.recommendations':[source['explanation']]}[field]
                records=[]
                for i,text in enumerate(value if isinstance(value,list) else [value]):
                    section={'takeaway.situation':'question','takeaway.solution':'correct_answer'}.get(field,'explanation')
                    records.append({'claim_id':f'q1_{field.split(".")[1]}_{i}','field_path':field,
                        'claim_type':'recommendation' if field.endswith('recommendations') else 'fact',
                        'claim_text':text,'quotation':text,'quotation_source':section,
                        'recommendation_classification':'PRACTICAL_GUIDANCE' if field.endswith('recommendations') else None})
                responses[field]={'question_number':1,'field_path':field,'value':value,'evidence':records}
            events=[];generate,review=self.run_callbacks(events,responses=responses)
            engine=self.engine(tmp,source);accepted,records,_=engine.run(generate,review,pipeline.generation_schema())
            self.assertEqual(accepted['agentic_engineering_concepts'],[])
            self.assertEqual(accepted['cs_concepts'],[])
            self.assertEqual(events,[(phase,f) for f in STAGE_ORDER for phase in ('generation','review')])
            for f in STAGE_ORDER[:2]:
                self.assertEqual(engine.state['fields'][f]['outcome']['verdict'],'SUPPORTED')
                self.assertEqual(engine.state['fields'][f]['review']['claim_results'],[])
                self.assertFalse(any(r['field_path']==f for r in records))

    def test_old_sequence_changed_source_and_changed_model_are_not_reused(self):
        with tempfile.TemporaryDirectory() as tmp:
            engine=self.engine(tmp)
            state=copy.deepcopy(engine.state);state['sequence_version']='generate-all-then-review'
            engine.path.write_text(json.dumps(state),encoding='utf-8')
            with self.assertRaises(StageBlocked):self.engine(tmp)
            engine.save()
            source=self.source();source['explanation']+=' Changed source.'
            with self.assertRaises(StageBlocked):self.engine(tmp,source)
            with self.assertRaises(StageBlocked):StageExecution(engine.path,self.source(),{'model':'different'})


class MigrationTests(unittest.TestCase):
    def test_byte_preservation_crlf_and_multiple_questions(self):
        raw=b'\xef\xbb\xbf# Question 1\r\n## Situation\r\nVerification: **SUPPORTED** (100/100)\r\n## Links\r\n- [X](https://x.example)\r\nVerification: **NEEDS_HUMAN_REVIEW** (75/100)\r\n## Overall Verification\r\nkeep\r\n'
        expected=raw.replace(b'Verification: **NEEDS_HUMAN_REVIEW** (75/100)\r\n',b'')
        actual,spans=transform(raw)
        self.assertEqual(actual,expected)
        self.assertEqual(len(spans),1)
        self.assertEqual(transform(actual),(actual,[]))
        full=raw+raw.replace(b'Question 1',b'Question 2')
        self.assertEqual(len(transform(full)[1]),2)

    def test_preview_apply_receipt_and_exclusions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);p=root/'Outputs/exam/Question_001_takeaways.md';p.parent.mkdir(parents=True)
            raw=b'# Question 1\n## Links\nVerification: **SUPPORTED** (100/100)\n'
            p.write_bytes(raw)
            evidence=p.with_name('Question_001_evidence.md');evidence.write_bytes(raw)
            outside=root/'tests/model evaluation/Question_001_takeaways.md';outside.parent.mkdir(parents=True);outside.write_bytes(raw)
            self.assertEqual(migrate(root)['files_changed'],1)
            self.assertEqual(p.read_bytes(),raw)
            self.assertEqual(migrate(root,True)['lines_removed'],1)
            self.assertEqual(migrate(root,True)['files_changed'],0)
            self.assertEqual(evidence.read_bytes(),raw)
            self.assertEqual(outside.read_bytes(),raw)
            import hashlib
            entry={'Question_001_takeaways.md':{'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':len(p.read_bytes()),'estimated_tokens':1}}
            reconciled=reconciled_hashes(p.parent,entry,root)
            self.assertEqual(reconciled[p.name]['sha256'],hashlib.sha256(raw).hexdigest())


if __name__=='__main__':unittest.main()
