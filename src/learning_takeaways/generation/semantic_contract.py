"""One authoritative definition and ordering for the five semantic stages."""
from __future__ import annotations

from copy import deepcopy
import re

STAGE_ORDER = (
    'takeaway.agentic_engineering_concepts', 'takeaway.cs_concepts',
    'takeaway.situation', 'takeaway.solution', 'takeaway.recommendations',
)
CONCEPT_DEFINITIONS = """Neither category has a minimum number of concepts. Return [] when the source genuinely
contains no relevant concepts in that category. Do not invent, broaden, or move unrelated
terms to fill it. An empty category still needs an immediate omission review.
Agentic engineering concepts concern how AI agents or model-driven systems reason,
use tools, coordinate, retain context, receive permissions, or interact with people.
Exclude general computing mechanisms merely used inside an agent application.
CS concepts are general computing principles, structures, and techniques meaningful
without an AI agent: data formats, algorithms, parsing, testing, concurrency,
protocols, and validation. Exclude agent behavior or orchestration already classified
as agentic engineering. Classify by meaning in this question, not by isolated keywords.
Keep exact source terms. Do not duplicate a concept across the two categories.
For ambiguity, explain the choice in its evidence/review rather than duplicating it.
"""


def stage_schema(base, field):
    key = field.split('.', 1)[1]
    return {'type':'object', 'additionalProperties':False,
            'required':['question_number','field_path','value','evidence'],
            'properties':{'question_number':{'type':'integer','minimum':1},
                          'field_path':{'type':'string','enum':[field]},
                          'value':deepcopy(base['properties']['takeaway']['properties'][key]),
                          'evidence':deepcopy(base['properties']['evidence'])}}


def stage_prompt(number, source, field, accepted, error=None, review_outcomes=None):
    import json
    return f"""Generate exactly one stage for Question {number}: {field}.
The enforced order is agentic engineering concepts, CS concepts, situation,
solution, recommendations, then deterministic link extraction by code.
Each semantic field is validated and reviewed immediately before the next field begins,
including when its generated value is []. Previously reviewed values remain fixed;
a recorded review flag does not mean that value is fully supported.
{CONCEPT_DEFINITIONS}
Use only the supplied source. Do not generate links, scores, or verdicts.
Situation is one concise sentence describing the core problem, excluding an action request.
Solution is one concise sentence preserving all material constraints and technical terms.
Recommendations come only from explanation. Exclude capability facts. Use the allowed
recommendation classifications without inferring attribution. Empty lists require checking
for omissions. Every concept must be an exact source term.
Return question_number, field_path, value, and evidence for this field only.
Every sentence clause, concept, or recommendation needs one atomic evidence record:
claim_id, field_path, claim_type, claim_text, quotation, quotation_source,
and recommendation_classification only for recommendations (otherwise null if schema requires it).
Use IDs beginning q{number}_{field.split('.')[-1]}_. Quotations must be exact source text.
Sentence claim_text must be a contiguous span of value; list claims must equal an item.
Keep previously accepted fields fixed and avoid cross-category duplicates.
Accepted fields: {json.dumps(accepted, ensure_ascii=False)}
Prior field review outcomes: {json.dumps(review_outcomes or {}, ensure_ascii=False)}
Source: {json.dumps(source, ensure_ascii=False)}
Previous attempt error: {error or 'none'}
Return only JSON matching the supplied schema."""


def validate_stage(response, number, field, source, accepted):
    from learning_takeaways.generation.finalize_takeaway import source_sections, lookup_source_text, RECOMMENDATION_CLASSIFICATIONS
    if set(response) != {'question_number','field_path','value','evidence'}:
        raise ValueError('Stage must contain exactly question_number, field_path, value, evidence')
    if response['question_number'] != number or response['field_path'] != field:
        raise ValueError('Stage question or field mismatch')
    key = field.split('.')[1]
    value,records = response['value'],response['evidence']
    if key in {'situation','solution'}:
        if not isinstance(value,str) or not value.strip() or not records:
            raise ValueError('Sentence stage requires a nonempty value and evidence')
    elif not isinstance(value,list) or any(not isinstance(x,str) or not x.strip() for x in value):
        raise ValueError('List stage requires nonempty string items')
    def norm(x): return re.sub(r'\s+',' ',x).strip().casefold()
    if isinstance(value,list) and len({norm(x) for x in value}) != len(value):
        raise ValueError('Duplicate stage list items')
    if key == 'cs_concepts' and {norm(x) for x in value} & {norm(x) for x in accepted.get('agentic_engineering_concepts',[])}:
        raise ValueError('CS concepts duplicate accepted agentic concepts')
    ids=set()
    sections=source_sections(source)
    for r in records:
        if r.get('field_path') != field or not isinstance(r.get('claim_id'),str) or not r['claim_id'].startswith(f'q{number}_') or r['claim_id'] in ids:
            raise ValueError('Wrong field or missing/duplicate claim ID in stage')
        ids.add(r['claim_id'])
        if lookup_source_text(sections,r.get('quotation',''),r.get('quotation_source','')) != 'EXACT_MATCH':
            raise ValueError('Stage quotation is not an exact source match')
        claim=r.get('claim_text','')
        if not claim or (isinstance(value,str) and norm(claim) not in norm(value)) or (isinstance(value,list) and claim not in value):
            raise ValueError('Claim must be a span of its sentence or equal a list item')
        if key == 'recommendations':
            if r.get('claim_type')!='recommendation' or r.get('quotation_source')!='explanation' or r.get('recommendation_classification') not in RECOMMENDATION_CLASSIFICATIONS:
                raise ValueError('Invalid recommendation provenance, type, or classification')
        elif r.get('claim_type') not in {'fact','inference'}:
            raise ValueError('Non-recommendation record requires fact/inference type')
        if key != 'recommendations': r.pop('recommendation_classification',None)
    if isinstance(value,list):
        for item in value:
            if sum(r.get('claim_text')==item for r in records)!=1:
                raise ValueError('Every list item requires exactly one evidence record')
    if key in {'cs_concepts','agentic_engineering_concepts'}:
        text='\n'.join([source['question'],*source['correct_answers'],source['explanation']])
        if any(norm(x) not in norm(text) for x in value):
            raise ValueError('Concept is not a verbatim source term')
    return value,records
