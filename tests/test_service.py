import pytest
from buddy.index import build_index
from buddy.models import Reply, Citation
from buddy.service import answer_question


class Fake:
    def embed(self, text):
        return [1.0] + [0.0] * 511

    def answer(self, question, chunks):
        return Reply(answer='Ask the lead. Other details are not documented.', status='answered', citations=[Citation(file=chunks[0]['file'], heading=chunks[0]['heading'])])


def test_grounded_partial_answer_has_valid_citation(tmp_path):
    docs = tmp_path / 'docs'
    docs.mkdir()
    (docs / 'a.md').write_text('# A\n## Access\nAsk the lead.')
    path = tmp_path / 'index.json'
    adapter = Fake()
    build_index(docs, path, adapter)
    reply = answer_question('How?', adapter, path, 0.3)
    assert reply.status == 'answered'
    assert reply.citations[0].file == 'a.md'
    assert 'not documented' in reply.answer


def test_missing_index_is_an_operational_error(tmp_path):
    with pytest.raises(FileNotFoundError):
        answer_question('question', Fake(), tmp_path / 'missing.json', 0.3)


def test_corrected_premise_and_malformed_response(tmp_path):
    docs = tmp_path / 'docs'
    docs.mkdir()
    (docs / 'a.md').write_text('# Deployment\n## Current\nJenkins was switched off.')
    path = tmp_path / 'index.json'
    class Correcting(Fake):
        def answer(self, question, chunks):
            return {'answer': 'Jenkins was switched off.', 'status': 'answered', 'citations': [{'file': 'a.md', 'heading': 'Current'}]}
    adapter = Correcting()
    build_index(docs, path, adapter)
    assert 'switched off' in answer_question('Where is Jenkins?', adapter, path, 0.3).answer
    class Malformed(Correcting):
        def answer(self, question, chunks):
            return {'answer': 'Yes', 'status': 'answered', 'citations': []}
    with pytest.raises(ValueError):
        answer_question('Where?', Malformed(), path, 0.3)
