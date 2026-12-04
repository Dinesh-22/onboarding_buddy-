import json
import os
import re
import tempfile
from pathlib import Path
import numpy as np
from buddy.openai_client import normalize_vector


def split_document(file, content):
    parts = re.split(r'^##\s+(.+?)\s*$', content, flags=re.MULTILINE)
    preamble = parts[0].strip()
    if len(parts) == 1:
        title = re.search(r'^#\s+(.+?)\s*$', content, re.MULTILINE)
        if not title:
            raise ValueError(f'Document has no heading: {file}')
        return [{'file': file, 'heading': title.group(1), 'text': preamble,
                 'deprecated': bool(re.search(r'\bDEPRECATED\b', preamble, re.I))}]
    document_deprecated = bool(re.search(r'\bDEPRECATED\b', preamble, re.I))
    return [{'file': file, 'heading': parts[i].strip(),
             'text': f'{preamble}\n\n## {parts[i].strip()}\n{parts[i + 1].strip()}',
             'deprecated': document_deprecated or bool(re.search(r'\bDEPRECATED\b', parts[i] + '\n' + parts[i + 1], re.I))}
            for i in range(1, len(parts), 2)]


def build_index(docs_path, index_path, adapter):
    docs_path, index_path = Path(docs_path), Path(index_path)
    if not docs_path.is_dir():
        raise ValueError('Documentation directory unavailable')
    chunks = []
    for path in sorted(docs_path.rglob('*.md')):
        for chunk in split_document(path.relative_to(docs_path).as_posix(), path.read_text(encoding='utf-8')):
            try:
                chunk['vector'] = normalize_vector(adapter.embed(chunk['text']))
            except Exception as exc:
                raise ValueError(f"Could not index {chunk['file']} / {chunk['heading']}") from exc
            chunks.append(chunk)
    if not chunks:
        raise ValueError('No documentation sections found')
    data = {'version': 1, 'model': 'gemini-embedding-001', 'dimensions': 512, 'chunks': chunks}
    name = None
    try:
        with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=index_path.parent, delete=False) as handle:
            name = handle.name
            json.dump(data, handle)
        os.replace(name, index_path)
    finally:
        if name and os.path.exists(name):
            os.unlink(name)


def load_index(path):
    with open(path, encoding='utf-8') as handle:
        data = json.load(handle)
    if data.get('version') != 1 or data.get('model') != 'gemini-embedding-001' or data.get('dimensions') != 512 or not data.get('chunks'):
        raise ValueError('Invalid index')
    for chunk in data['chunks']:
        if not all(isinstance(chunk.get(key), str) and chunk[key] for key in ('file', 'heading', 'text')) or not isinstance(chunk.get('deprecated'), bool):
            raise ValueError('Invalid index chunk')
        vector = np.asarray(chunk['vector'], dtype=float)
        if vector.shape != (512,) or not np.isfinite(vector).all() or not np.isclose(np.linalg.norm(vector), 1.0, atol=1e-5):
            raise ValueError('Invalid index vector')
    return data['chunks']


def search(chunks, vector):
    current = [chunk for chunk in chunks if not chunk['deprecated']]
    if not current:
        return []
    query = np.asarray(normalize_vector(vector))
    scores = np.asarray([chunk['vector'] for chunk in current]) @ query
    order = np.argsort(-scores, kind='stable')[:4]
    return [(current[int(i)], float(scores[i])) for i in order]
