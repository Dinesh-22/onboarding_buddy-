from types import SimpleNamespace
from buddy.models import Reply


def test_eval_reports_failed_questions(monkeypatch, capsys):
    import sys
    import buddy.cli as cli
    monkeypatch.setattr(cli, 'load_settings', lambda: SimpleNamespace(api_key='', index_path='unused', threshold=0.3))
    monkeypatch.setattr(cli, 'OpenAIAdapter', lambda key: object())
    monkeypatch.setattr(cli, 'evaluate', lambda path, ask: [({'id': 'q01', 'question': 'What?'}, ['status']), ({'id': 'q02', 'question': 'Why?'}, [])])
    monkeypatch.setattr(sys, 'argv', ['buddy', 'eval'])
    assert cli.main() == 1
    output = capsys.readouterr().out
    assert '1/2' in output and '50.0%' in output and 'What?' in output
