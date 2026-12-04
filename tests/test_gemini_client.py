from types import SimpleNamespace
from unittest.mock import Mock
import pytest
from buddy.models import Reply
from buddy.openai_client import GeminiAdapter


def test_gemini_embedding_and_structured_answer():
    models = SimpleNamespace(
        embed_content=Mock(return_value=SimpleNamespace(embeddings=[SimpleNamespace(values=[2.0]+[0.0]*511)])),
        generate_content=Mock(return_value=SimpleNamespace(text='{"answer":"Ask #eng.","status":"not_found","citations":[]}')),
    )
    adapter = GeminiAdapter('test', client=SimpleNamespace(models=models))
    assert adapter.embed('question')[0] == 1.0
    assert models.embed_content.call_args.kwargs['model'] == 'gemini-embedding-001'
    assert adapter.answer('question', []).status == 'not_found'
    assert models.generate_content.call_args.kwargs['config']['response_mime_type'] == 'application/json'


def test_empty_gemini_answer_is_error():
    models = SimpleNamespace(generate_content=Mock(return_value=SimpleNamespace(text=None)))
    with pytest.raises(RuntimeError):
        GeminiAdapter('test', client=SimpleNamespace(models=models)).answer('question', [])


def test_transient_provider_error_retried(monkeypatch):
    from google.genai.errors import ServerError
    monkeypatch.setattr('buddy.openai_client.time.sleep', lambda _: None)
    method = Mock(side_effect=[ServerError(503, {'error': {'message': 'temporary'}}), SimpleNamespace(embeddings=[SimpleNamespace(values=[1.0]+[0.0]*511)])])
    adapter = GeminiAdapter('test', client=SimpleNamespace(models=SimpleNamespace(embed_content=method)))
    assert adapter.embed('text')[0] == 1.0
    assert method.call_count == 2
