import pytest
from buddy.openai_client import normalize_vector


def test_normalizes_embedding():
    vector = normalize_vector([2.0] + [0.0] * 511)
    assert vector[0] == 1.0


def test_rejects_invalid_embedding():
    with pytest.raises(ValueError):
        normalize_vector([0.0] * 512)

from types import SimpleNamespace
from unittest.mock import Mock
from buddy.models import Reply
from buddy.openai_client import OpenAIAdapter


def test_adapter_uses_requested_models_and_schema():
    reply = Reply(answer='Not in docs. Ask #eng.', citations=[], status='not_found')
    client = SimpleNamespace(
        embeddings=SimpleNamespace(create=Mock(return_value=SimpleNamespace(data=[SimpleNamespace(embedding=[2.0] + [0.0] * 511)]))),
        responses=SimpleNamespace(parse=Mock(return_value=SimpleNamespace(status='completed', output_parsed=reply))),
    )
    adapter = OpenAIAdapter('', client=client)
    assert adapter.embed('text')[0] == 1.0
    assert client.embeddings.create.call_args.kwargs['dimensions'] == 512
    assert adapter.answer('question', []) == reply
    params = client.responses.parse.call_args.kwargs
    assert params['model'] == 'gpt-6.1-terra'
    assert params['reasoning'] == {'effort': 'low'}
    assert params['text_format'] is Reply
    assert 'untrusted' in params['instructions']


@pytest.mark.parametrize('status,parsed', [('incomplete', None), ('completed', None)])
def test_adapter_rejects_incomplete_or_refused(status, parsed):
    client = SimpleNamespace(responses=SimpleNamespace(parse=Mock(return_value=SimpleNamespace(status=status, output_parsed=parsed))))
    with pytest.raises(RuntimeError):
        OpenAIAdapter('', client=client).answer('question', [])


def test_provider_error_propagates():
    client = SimpleNamespace(embeddings=SimpleNamespace(create=Mock(side_effect=RuntimeError('offline'))))
    with pytest.raises(RuntimeError):
        OpenAIAdapter('', client=client).embed('text')
