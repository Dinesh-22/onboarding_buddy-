import pytest
from buddy.index import split_document, search


def test_sections_keep_preamble_and_headings():
    chunks = split_document('one.md', '# Title\nStatus: DEPRECATED\n## First\nBody\n## Second\nOther')
    assert [c['heading'] for c in chunks] == ['First', 'Second']
    assert all(c['deprecated'] for c in chunks)
    assert 'Status: DEPRECATED' in chunks[0]['text']


def test_search_excludes_deprecated():
    chunks = [{'vector': [1.0] + [0.0] * 511, 'deprecated': True}]
    assert search(chunks, [1.0] + [0.0] * 511) == []

from buddy.index import build_index, load_index


class FakeEmbedding:
    def embed(self, text):
        return [1.0] + [0.0] * 511


def test_index_roundtrip_and_failed_rebuild_preserves_index(tmp_path):
    docs = tmp_path / 'docs'
    docs.mkdir()
    (docs / 'a.md').write_text('# A\n## Access\nAsk a lead')
    path = tmp_path / 'index.json'
    build_index(docs, path, FakeEmbedding())
    assert load_index(path)[0]['heading'] == 'Access'
    previous = path.read_bytes()
    class Broken:
        def embed(self, text):
            raise ValueError('Embedding failed')
    with pytest.raises(ValueError):
        build_index(docs, path, Broken())
    assert path.read_bytes() == previous


def test_search_returns_four_sorted_current_chunks():
    chunks = [{'vector': [x, (1-x*x)**0.5] + [0.0] * 510, 'deprecated': False, 'heading': str(x)} for x in [0.1, 0.2, 0.3, 0.4, 0.5]]
    assert [c['heading'] for c, _ in search(chunks, [1.0] + [0.0] * 511)] == ['0.5', '0.4', '0.3', '0.2']


def test_heading_parser_does_not_absorb_blank_line():
    chunks = split_document('one.md', '# Title\n\n## First\n\nFirst body\n\n## Second\nSecond body')
    assert chunks[0]['heading'] == 'First'
    assert 'First body' in chunks[0]['text']


def test_index_failure_identifies_document_without_overwriting(tmp_path):
    docs = tmp_path / 'docs'
    docs.mkdir()
    (docs / 'large.md').write_text('# Large\n## Content\nDocument text')
    class Rejected:
        def embed(self, text):
            raise ValueError('provider rejected oversized input')
    with pytest.raises(ValueError, match='large.md'):
        build_index(docs, tmp_path / 'index.json', Rejected())


def test_rejects_corrupt_index_vector(tmp_path):
    import json
    docs = tmp_path / 'docs'
    docs.mkdir()
    (docs / 'a.md').write_text('# A\n## Access\nText')
    path = tmp_path / 'index.json'
    build_index(docs, path, FakeEmbedding())
    data = json.loads(path.read_text())
    data['chunks'][0]['vector'] = [0.0] * 512
    path.write_text(json.dumps(data))
    with pytest.raises(ValueError):
        load_index(path)
