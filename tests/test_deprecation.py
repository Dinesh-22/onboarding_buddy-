from buddy.index import split_document, search


def test_deprecated_section_and_current_document_are_distinguished():
    sections = split_document('a.md', '# Guide\n## Old (DEPRECATED)\nOld policy\n## Current\nNew policy')
    assert [s['deprecated'] for s in sections] == [True, False]
    for section in sections:
        section['vector'] = [1.0] + [0.0] * 511
    assert [c['heading'] for c, _ in search(sections, [1.0] + [0.0] * 511)] == ['Current']
