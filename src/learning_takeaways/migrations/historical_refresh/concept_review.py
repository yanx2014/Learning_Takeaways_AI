"""Constrain semantic classification to existing concept terms."""
from __future__ import annotations

import json
from collections import Counter

from learning_takeaways.generation.semantic_contract import CONCEPT_DEFINITIONS

SCHEMA={'type':'object','additionalProperties':False,'required':['agentic','cs','remove','uncertain'],
        'properties':{key:{'type':'array','items':{'type':'string'}} for key in ('agentic','cs','remove','uncertain')}}


def validate(original, decision):
    import jsonschema
    jsonschema.validate(decision,SCHEMA)
    given=original['agentic']+original['cs']
    allowed=set(given)
    proposed=sum((decision[k] for k in ('agentic','cs','remove','uncertain')),[])
    if set(proposed)!=allowed or len(proposed)!=len(set(proposed)):
        raise ValueError('Each existing term must occur exactly once in the decision; new terms are forbidden')
    result = {'agentic': list(decision['agentic']), 'cs': list(decision['cs'])}
    for term in decision['uncertain']:
        categories = [key for key in ('agentic', 'cs') if term in original[key]]
        if len(categories) != 1:
            raise ValueError('Ambiguous term has no unique original category: '+term)
        result[categories[0]].append(term)
    return result


def classify(runtime, original, exam, number, question_range=None):
    distinct=list(dict.fromkeys(original['agentic']+original['cs']))
    partition={'type':'object','additionalProperties':False,'required':['selected','remaining','uncertain'],
               'properties':{k:{'type':'array','items':{'type':'string'}} for k in ('selected','remaining','uncertain')}}
    def select(field, candidates):
        def verify(value):
            import jsonschema
            jsonschema.validate(value,partition)
            combined=value['selected']+value['remaining']+value['uncertain']
            if len(combined)!=len(set(combined)) or set(combined)!=set(candidates):
                missing = sorted(set(candidates) - set(combined))
                invented = sorted(set(combined) - set(candidates))
                duplicates = sorted(k for k, count in Counter(combined).items() if count > 1)
                raise ValueError(f'Use candidates only: missing={missing!r}; outside candidates={invented!r}; duplicates={duplicates!r}')
        def checked_turn(prompt):
            error = None
            for attempt in range(3):
                thread = runtime.start_thread(read_only=True, ephemeral=True)
                suffix = '' if error is None else '\nPrevious response was invalid: ' + error
                try:
                    turn = runtime.run_turn(thread, prompt + suffix, output_schema=partition, timeout=900)
                    for message in turn.notifications:
                        if message.get('method') != 'thread/tokenUsage/updated':
                            continue
                        usage = message.get('params', {}).get('tokenUsage', {})
                        window = usage.get('modelContextWindow')
                        last = usage.get('last', {})
                        used = int(last.get('inputTokens', 0)) + int(last.get('outputTokens', 0))
                        if window and used >= .45 * window:
                            runtime.compact(thread)
                            break
                    value = json.loads(turn.final_message)
                    verify(value)
                    return value
                except (ValueError, KeyError) as exc:
                    error = str(exc)
            raise ValueError(f'{field} classification failed validation after 3 attempts: {error}')
        prompt=f'''Job question range: {question_range or str(number)}. Choose only {field} concepts from the existing strings for {exam}, Question {number}.
{CONCEPT_DEFINITIONS}
Return exact strings in selected, remaining, or uncertain. Use every distinct string exactly once.
Do not invent or rewrite terms. A category may be empty. Candidates: {json.dumps(candidates,ensure_ascii=False)}'''
        prompt += '\nOriginal category lists, for context only; DO NOT include any item absent from Candidates: ' + json.dumps(original, ensure_ascii=False)
        proposal=checked_turn(prompt)
        prompt=f'''Job question range: {question_range or str(number)}. Immediately review the {field} classification for {exam}, Question {number}.
{CONCEPT_DEFINITIONS}
Check omitted and wrongly included terms. Return corrected selected, remaining, uncertain,
using each exact original candidate once. Candidates: {json.dumps(candidates,ensure_ascii=False)}
Proposed: {json.dumps(proposal,ensure_ascii=False)}'''
        prompt += '\nOriginal category lists, for context only; DO NOT include any item absent from Candidates: ' + json.dumps(original, ensure_ascii=False)
        reviewed=checked_turn(prompt)
        return reviewed
    agentic=select('agentic engineering',distinct)
    cs=select('CS',agentic['remaining'])
    result={'agentic':agentic['selected'],'cs':cs['selected'],'remove':cs['remaining'],
            'uncertain':agentic['uncertain']+cs['uncertain']}
    return validate(original,result),result
