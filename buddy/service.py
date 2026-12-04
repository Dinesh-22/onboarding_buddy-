from buddy.index import load_index, search
from buddy.models import Question, Reply


def not_found():
    return Reply(answer='The docs do not contain that answer. Please ask in #eng.', citations=[], status='not_found')


def answer_question(question, adapter, index_path, threshold):
    question = Question(question=question).question
    chunks = load_index(index_path)
    matches = search(chunks, adapter.embed(question))
    if not matches or matches[0][1] < threshold:
        return not_found()
    sections = [{key: chunk[key] for key in ('file', 'heading', 'text')} for chunk, _ in matches]
    reply = Reply.model_validate(adapter.answer(question, sections))
    if reply.status == 'not_found':
        return not_found()
    allowed = {(section['file'], section['heading']) for section in sections}
    if any((citation.file, citation.heading) not in allowed for citation in reply.citations):
        raise ValueError('Invalid answer citation')
    return reply
