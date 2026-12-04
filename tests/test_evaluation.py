from buddy.evaluation import check_case
from buddy.models import Reply, Citation


def test_checks_citations_and_anchor():
    case = {'expect': 'answered', 'cite': 'access/databases.md', 'include_all': ['#access-requests'], 'include_any': ['lead'], 'exclude': ['self-approve']}
    reply = Reply(answer='Ask your lead', status='answered', citations=[Citation(file='access/databases.md', heading='Access requests')])
    assert check_case(case, reply) == []


def test_failed_checks_are_reported_case_insensitively():
    case = {'expect': 'not_found', 'cite': 'other.md', 'include_all': ['missing'], 'include_any': ['elephant', 'giraffe'], 'exclude': ['LEAD']}
    reply = Reply(answer='Ask your lead', status='answered', citations=[Citation(file='access/databases.md', heading='Access requests')])
    assert set(check_case(case, reply)) == {'status', 'citation', 'include_all', 'include_any', 'exclude'}


def test_empty_checks_are_optional():
    case = {'expect': 'not_found', 'cite': '', 'include_all': [], 'include_any': [], 'exclude': []}
    reply = Reply(answer='Ask #eng', status='not_found', citations=[])
    assert check_case(case, reply) == []
