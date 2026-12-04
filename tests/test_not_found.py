from buddy.service import not_found


def test_missing_answer_points_to_eng():
    result = not_found()
    assert result.status == 'not_found'
    assert '#eng' in result.answer
    assert result.citations == []


def test_not_found_never_has_citations():
    assert not_found().model_dump()['citations'] == []
