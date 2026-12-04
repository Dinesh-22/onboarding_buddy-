import json
import re


def anchor(heading):
    value = re.sub(r'[^\w\- ]', '', heading.lower())
    return '#' + value.replace(' ', '-')


def check_case(case, reply):
    failures = []
    if reply.status != case['expect']:
        failures.append('status')
    if case.get('cite') and not any(c.file.lower() == case['cite'].lower() for c in reply.citations):
        failures.append('citation')
    text = ' '.join([reply.answer] + [f'{c.file} {c.heading} {anchor(c.heading)}' for c in reply.citations]).casefold()
    if any(term.casefold() not in text for term in case.get('include_all', [])):
        failures.append('include_all')
    alternatives = case.get('include_any', [])
    if alternatives and not any(term.casefold() in text for term in alternatives):
        failures.append('include_any')
    if any(term.casefold() in text for term in case.get('exclude', [])):
        failures.append('exclude')
    return failures


def evaluate(path, ask):
    with open(path, encoding='utf-8') as handle:
        cases = [json.loads(line) for line in handle if line.strip()]
    if not cases:
        raise ValueError('No evaluation cases')
    results = []
    for case in cases:
        failures = check_case(case, ask(case['question']))
        results.append((case, failures))
    return results
