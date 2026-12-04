from fastapi.testclient import TestClient
from buddy.api import app
from buddy.models import Reply, Citation


def test_http_answer_and_validation(monkeypatch):
    import buddy.api as api
    monkeypatch.setattr(api, 'OpenAIAdapter', lambda key: object())
    monkeypatch.setattr(api, 'answer_question', lambda *args: Reply(answer='Ask your lead', status='answered', citations=[Citation(file='a.md', heading='Access')]))
    with TestClient(app) as client:
        response = client.post('/ask', json={'question': 'How?'})
        assert response.status_code == 200
        assert response.json()['citations'][0]['heading'] == 'Access'
        assert client.post('/ask', json={'question': '  '}).status_code == 422


def test_http_provider_failure_is_503(monkeypatch):
    import buddy.api as api
    monkeypatch.setattr(api, 'OpenAIAdapter', lambda key: object())
    def fail(*args):
        raise RuntimeError('provider error')
    monkeypatch.setattr(api, 'answer_question', fail)
    with TestClient(app) as client:
        response = client.post('/ask', json={'question': 'How?'})
    assert response.status_code == 503
    assert 'provider error' not in response.text


def test_cli_valid_and_failed_requests(monkeypatch, capsys):
    import sys
    import buddy.cli as cli
    monkeypatch.setattr(cli, 'OpenAIAdapter', lambda key: object())
    monkeypatch.setattr(cli, 'answer_question', lambda *args: Reply(answer='Yes', status='answered', citations=[Citation(file='a.md', heading='Access')]))
    monkeypatch.setattr(sys, 'argv', ['buddy', 'ask', 'How?'])
    assert cli.main() == 0
    assert '"status":"answered"' in capsys.readouterr().out
    def fail(*args):
        raise RuntimeError('secret provider detail')
    monkeypatch.setattr(cli, 'answer_question', fail)
    assert cli.main() == 1
    assert 'secret provider detail' not in capsys.readouterr().err


def test_browser_home_and_favicon():
    with TestClient(app) as client:
        response = client.get('/')
        assert response.status_code == 200
        assert 'text/html' in response.headers['content-type']
        assert 'Onboarding Buddy' in response.text
        assert 'fetch(' in response.text and '/ask' in response.text
        assert client.get('/favicon.ico').status_code == 204


def test_chat_page_has_semantic_composer_and_theme_controls():
    with TestClient(app) as client:
        response = client.get('/')
    assert response.status_code == 200
    assert 'id="conversation"' in response.text
    assert 'for="question"' in response.text
    assert 'id="theme-toggle"' in response.text
    assert 'role="status"' in response.text


def test_dark_theme_uses_pure_black_background():
    from importlib.resources import files
    page = files('buddy').joinpath('index.html').read_text(encoding='utf-8')
    assert '--bg:#000000' in page
