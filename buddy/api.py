from importlib.resources import files

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, Response
from buddy.config import load_settings
from buddy.models import Question, Reply
from buddy.openai_client import GeminiAdapter as OpenAIAdapter
from buddy.service import answer_question

app = FastAPI()


@app.get('/', response_class=HTMLResponse, include_in_schema=False)
def home():
    return files('buddy').joinpath('index.html').read_text(encoding='utf-8')


@app.get('/favicon.ico', include_in_schema=False)
def favicon():
    return Response(status_code=204)


@app.post('/ask', response_model=Reply)
def ask(request: Question):
    try:
        settings = load_settings()
        return answer_question(request.question, OpenAIAdapter(settings.api_key), settings.index_path, settings.threshold)
    except Exception:
        raise HTTPException(status_code=503, detail='Unable to answer question') from None
