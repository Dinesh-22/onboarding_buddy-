import json
from fastapi.testclient import TestClient
from buddy.index import build_index
from buddy.models import Reply
from buddy.service import answer_question


class Fake:
    def __init__(self):
        self.generated = 0

    def embed(self, text):
        if text == 'unrelated':
            return [0.0, 1.0] + [0.0] * 510
        return [1.0] + [0.0] * 511

    def answer(self, question, chunks):
        self.generated += 1
        return Reply(answer='Unknown', citations=[], status='not_found')


def test_below_threshold_skips_answer_generation(tmp_path):
    docs = tmp_path / 'docs'
    docs.mkdir()
    (docs / 'a.md').write_text('# A\n## Info\nContent')
    path = tmp_path / 'index.json'
    fake = Fake()
    build_index(docs, path, fake)
    reply = answer_question('unrelated', fake, path, 0.3)
    assert reply.status == 'not_found' and '#eng' in reply.answer
    assert fake.generated == 0
    assert answer_question('related', fake, path, 0.3).status == 'not_found'
    assert fake.generated == 1


def test_cli_http_same_missing_answer(monkeypatch, capsys):
    import sys
    import buddy.api as api
    import buddy.cli as cli
    from buddy.service import not_found
    for module in (api, cli):
        monkeypatch.setattr(module, 'OpenAIAdapter', lambda key: object())
        monkeypatch.setattr(module, 'answer_question', lambda *args: not_found())
    monkeypatch.setattr(sys, 'argv', ['buddy', 'ask', 'unknown'])
    assert cli.main() == 0
    cli_reply = json.loads(capsys.readouterr().out)
    with TestClient(api.app) as client:
        response = client.post('/ask', json={'question': 'unknown'})
    assert response.status_code == 200
    assert response.json() == cli_reply
