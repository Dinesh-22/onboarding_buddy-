import pytest
from pydantic import ValidationError
from buddy.models import Question, Reply


def test_question_rejects_blank():
    with pytest.raises(ValidationError):
        Question(question='  ')


def test_answer_requires_citation():
    with pytest.raises(ValidationError):
        Reply(answer='yes', status='answered', citations=[])

from buddy.config import load_settings


def test_invalid_threshold_is_rejected(monkeypatch):
    monkeypatch.setenv('BUDDY_SIMILARITY_THRESHOLD', 'NaN')
    with pytest.raises(ValueError):
        load_settings()


def test_reply_rejects_not_found_with_citation():
    with pytest.raises(ValidationError):
        Reply(answer='missing', status='not_found', citations=[{'file': 'a.md', 'heading': 'H'}])
