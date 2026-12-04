"""Shared, resumable generate/validate/review/save sequence for one question.

Checkpoint data is temporary execution state, separate from output contract 3.0.0.
Each invocation has a bounded retry budget for malformed operations. An explicit
resume can retry a blocked operation without repeating previously completed work.
"""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
import os
from pathlib import Path
import tempfile

import jsonschema

from learning_takeaways.generation.semantic_contract import STAGE_ORDER, CONCEPT_DEFINITIONS, stage_schema, validate_stage

SEQUENCE_VERSION = 'generate-review-per-field-v1'


class StageBlocked(RuntimeError):
    pass


class StageQuotaExceeded(StageBlocked):
    """The provider has reported that the available quota is exhausted."""


class StageAuthenticationError(StageBlocked):
    """The provider has rejected credentials or authorization."""


class StageUncertainDelivery(StageBlocked):
    """A submitted call may have been accepted; automatic replay is unsafe."""


def _fingerprint(source, execution_identity):
    content = {k: source[k] for k in ('question_number','question','correct_answers','explanation')}
    path = source.get('_link_source_path')
    if path:
        content['source_path'] = str(Path(path).resolve())
        content['source_sha256'] = hashlib.sha256(Path(path).read_bytes()).hexdigest()
    else:
        content['links'] = source.get('links',[])
    payload = {'source':content,'execution':execution_identity,'sequence':SEQUENCE_VERSION,
               'order':STAGE_ORDER,'concept_definitions':CONCEPT_DEFINITIONS}
    return hashlib.sha256(json.dumps(payload,sort_keys=True,ensure_ascii=False).encode('utf-8')).hexdigest()


def annotate_review(records, response, field, source):
    """Validate complete review results and derive the field outcome without future fields."""
    from learning_takeaways.generation import finalize_takeaway as finalizer
    from learning_takeaways.generation.merge_verifier_result import validate_response
    mapping = validate_response({'schema_version':'3.0.0','evidence':records},response,field)
    if any(item['semantic_status'] != 'EXECUTED' for item in mapping.values()):
        raise StageBlocked(f'Review unavailable for {field}; no later field may start')
    annotated = deepcopy(records)
    sections = finalizer.source_sections(source)
    for record in annotated:
        details = mapping[record['claim_id']]
        text_match = finalizer.lookup_source_text(sections,record['quotation'],record['quotation_source'])
        score = finalizer.composite_score(text_match,details['relevance_score'])
        record['verification_details'] = {'text_match_verdict':text_match,**details}
        record['verification'] = {
            'verdict':finalizer.claim_verdict(text_match,score,details['relevance_score']),
            'score':score,'explanation':finalizer.claim_explanation(text_match,details['relevance_score'])}
    verdict,score,explanation = finalizer.field_verdict_from_claims(annotated,response['issues'],False)
    outcome = {'field_path':field,'verdict':verdict,'score':score,'explanation':explanation,
               'issues':deepcopy(response['issues'])}
    if field == 'takeaway.recommendations': outcome['assessment_status'] = 'ASSESSED'
    return annotated,outcome


def apply_reviews(draft, reviews, source):
    """Merge saved reviews during assembly; this performs no model calls."""
    outcomes = []
    for field in STAGE_ORDER:
        records = [r for r in draft['evidence'] if r['field_path']==field]
        annotated,outcome = annotate_review(records,reviews[field],field,source)
        by_id = {r['claim_id']:r for r in annotated}
        draft['evidence'] = [by_id.get(r['claim_id'],r) for r in draft['evidence']]
        outcomes.append(outcome)
    draft['independent_verification']['field_results'] = outcomes
    return draft


class StageExecution:
    def __init__(self, path, source, execution_identity, *, max_attempts=4, artifact_registry=None):
        if type(max_attempts) is not int or max_attempts < 1:
            raise ValueError('max_attempts must be a positive integer')
        self.path = Path(path)
        self.artifact_registry = artifact_registry
        self._registered_path = None
        self._checkpoint_created = False
        self._checkpoint_sha256 = None
        if artifact_registry is not None:
            try:
                self._registered_path = Path(os.path.abspath(self.path)).relative_to(artifact_registry.root).as_posix()
            except ValueError as exc:
                raise StageBlocked('Stage checkpoint is outside the artifact registry') from exc
        self.source = source
        self.max_attempts = max_attempts
        fingerprint = _fingerprint(source,execution_identity)
        if self.path.exists():
            raw = (artifact_registry.read(self._registered_path).decode('utf-8')
                   if artifact_registry is not None else self.path.read_text(encoding='utf-8'))
            state = json.loads(raw)
            self._checkpoint_created = True
            if artifact_registry is not None:
                self._checkpoint_sha256 = hashlib.sha256(raw.encode('utf-8')).hexdigest()
            if (state.get('checkpoint_version') != '1.0.0'
                    or state.get('question_number') != source['question_number']
                    or state.get('sequence_version') != SEQUENCE_VERSION
                    or state.get('fingerprint') != fingerprint):
                raise StageBlocked('Stage checkpoint is incompatible with this sequence, source, or runtime; '
                                   'retain it for inspection and start with a fresh temporary workspace')
            self.state = state
        else:
            self.state = {'checkpoint_version':'1.0.0','sequence_version':SEQUENCE_VERSION,
                          'fingerprint':fingerprint,'question_number':source['question_number'],
                          'status':'RUNNING','current_field':STAGE_ORDER[0],'phase':'GENERATION',
                          'fields':{},'retry_log':[],'runtime':{'telemetry':[],'thread_ids':[]}}
            self.save()

    def save(self):
        if self.artifact_registry is not None:
            content = (json.dumps(self.state, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
            if self._checkpoint_created:
                self._checkpoint_sha256 = self.artifact_registry.replace(
                    self._registered_path, content, expected_sha256=self._checkpoint_sha256)
            else:
                self._checkpoint_sha256 = self.artifact_registry.create(self._registered_path, content)
                self._checkpoint_created = True
            return
        self.path.parent.mkdir(parents=True,exist_ok=True)
        fd,name = tempfile.mkstemp(prefix='.'+self.path.name,suffix='.tmp',dir=self.path.parent)
        try:
            with os.fdopen(fd,'w',encoding='utf-8',newline='\n') as stream:
                json.dump(self.state,stream,ensure_ascii=False,indent=2)
                stream.write('\n');stream.flush();os.fsync(stream.fileno())
            os.replace(name,self.path)
        finally:
            if os.path.exists(name):os.unlink(name)

    def _failure(self, field, phase, attempt, error):
        self.state['retry_log'].append({'element':field,'phase':phase,'attempt':attempt,
                                        'status':'INVALID','detail':f'{phase}: {error}'})
        self.state['last_error'] = str(error)
        self.save()

    def _stop_provider_failure(self, field, phase, error):
        # Provider failures are not malformed responses and must not enter the
        # INVALID retry log or trigger another submission in this invocation.
        self.state.update(current_field=field, phase=phase.upper(),
                          status='REVIEW_PENDING' if phase == 'review' else 'BLOCKED',
                          last_error=str(error), last_error_kind=type(error).__name__)
        if isinstance(error, StageUncertainDelivery):
            self.state['uncertain_delivery'] = {'field': field, 'phase': phase}
        else:
            self.state.pop('uncertain_delivery', None)
        self.save()

    def _submit(self, field, phase, callback, *args):
        # Persist intent before dispatch. A crash or failed save after a response
        # leaves this marker on disk and prevents an unverified second call.
        self.state['uncertain_delivery'] = {'field': field, 'phase': phase}
        self.save()
        try:
            return callback(*args)
        except (StageQuotaExceeded, StageAuthenticationError, StageUncertainDelivery) as exc:
            self._stop_provider_failure(field, phase, exc)
            raise
        except Exception as exc:
            error = StageUncertainDelivery(f'{phase} delivery could not be established: {exc}')
            self._stop_provider_failure(field, phase, error)
            raise error from exc

    def _invalid_response(self, field, phase, attempt, error):
        # A returned but invalid response is safe to retry after recording it.
        self.state.pop('uncertain_delivery', None)
        self._failure(field, phase, attempt, error)

    def _save_accepted_response(self):
        marker = self.state.pop('uncertain_delivery')
        try:
            self.save()
        except BaseException:
            # The in-memory instance must be as conservative as the disk copy.
            self.state['uncertain_delivery'] = marker
            raise

    def resolve_uncertain_delivery(self, *, confirmed_not_delivered):
        """Permit explicit replay only after the caller verifies non-delivery.

        A caller must establish that fact externally; lack of a response alone
        does not establish it. Accepted remote output must instead be recovered
        through a separately validated workflow.
        """
        if confirmed_not_delivered is not True:
            raise StageBlocked('Uncertain delivery requires confirmed non-delivery')
        if 'uncertain_delivery' not in self.state:
            raise StageBlocked('No uncertain delivery requires resolution')
        self.state.pop('uncertain_delivery')
        self.state.pop('last_error_kind', None)
        self.save()

    @property
    def output_retry_log(self):
        # The richer temporary checkpoint must not change serialized contract 3.0.0.
        return [{k:deepcopy(v) for k,v in entry.items() if k != 'phase'}
                for entry in self.state['retry_log']]

    def run(self, generate, review, base_schema):
        if self.state.get('uncertain_delivery'):
            raise StageUncertainDelivery('Prior delivery is uncertain; resolve it before replay')
        accepted,records,outcomes,reviews = {},[],{},{}
        fields = self.state['fields']
        if set(fields)-set(STAGE_ORDER): raise StageBlocked('Unknown field in stage checkpoint')
        for index,field in enumerate(STAGE_ORDER):
            if field not in fields and any(x in fields for x in STAGE_ORDER[index+1:]):
                raise StageBlocked('Nonconsecutive stage checkpoint')
            entry = fields.setdefault(field,{'status':'PENDING'})
            if entry['status'] not in {'PENDING','GENERATED','REVIEWED'}:
                raise StageBlocked('Invalid field state in stage checkpoint')
            if entry['status'] != 'REVIEWED' and any(x in fields for x in STAGE_ORDER[index+1:]):
                raise StageBlocked('Later stage exists before the current review completed')
            self.state.update(current_field=field,status='RUNNING')
            if entry['status'] == 'PENDING':
                self.state['phase'] = 'GENERATION'
                self.save()
                error = None
                for attempt in range(1,self.max_attempts+1):
                    response = self._submit(field, 'generation', generate, field,
                                            deepcopy(accepted), deepcopy(outcomes), error)
                    try:
                        jsonschema.validate(response,stage_schema(base_schema,field))
                        value,items = validate_stage(deepcopy(response),self.source['question_number'],field,self.source,accepted)
                        if {r['claim_id'] for r in records} & {r['claim_id'] for r in items}:
                            raise ValueError('Duplicate claim IDs across generation stages')
                    except Exception as exc:
                        error = str(exc)
                        self._invalid_response(field,'generation',attempt,error)
                        continue
                    entry.update(status='GENERATED',generated=deepcopy(response))
                    self._save_accepted_response()
                    break
                else:
                    self.state['status'] = 'BLOCKED';self.save()
                    raise StageBlocked(f'Generation exhausted for {field}: {error}')
            # Validate saved data again before trusting an interrupted/replayed stage.
            response = deepcopy(entry['generated'])
            jsonschema.validate(response,stage_schema(base_schema,field))
            value,items = validate_stage(response,self.source['question_number'],field,self.source,accepted)
            if {r['claim_id'] for r in records} & {r['claim_id'] for r in items}:
                raise StageBlocked('Duplicate claim IDs in stage checkpoint')
            if entry['status'] != 'REVIEWED':
                self.state.update(phase='REVIEW',status='REVIEW_PENDING')
                self.save()  # Generated value survives interruption before/during review.
                error = None
                for attempt in range(1,self.max_attempts+1):
                    result = self._submit(field, 'review', review, field, deepcopy(response),
                                          deepcopy(accepted), deepcopy(outcomes), error)
                    try:
                        entry['last_review_response'] = deepcopy(result)
                        annotated,outcome = annotate_review(items,result,field,self.source)
                    except StageBlocked as exc:
                        self._invalid_response(field,'review',attempt,exc)
                        self.state['status'] = 'REVIEW_PENDING';self.save()
                        raise
                    except Exception as exc:
                        error = str(exc)
                        self._invalid_response(field,'review',attempt,error)
                        continue
                    entry.update(status='REVIEWED',review=deepcopy(result),outcome=outcome)
                    self._save_accepted_response()
                    break
                else:
                    self.state['status'] = 'REVIEW_PENDING';self.save()
                    raise StageBlocked(f'Review exhausted for {field}: {error}')
            annotated,outcome = annotate_review(items,entry['review'],field,self.source)
            accepted[field.split('.')[1]] = deepcopy(value)
            records.extend(items)
            reviews[field] = deepcopy(entry['review'])
            outcomes[field] = outcome
            self.state['phase'] = 'REVIEWED';self.save()
        self.state.update(status='SEMANTIC_COMPLETE',phase='LINK_EXTRACTION',current_field=None)
        self.state.pop('last_error',None)
        self.save()
        return accepted,records,reviews
