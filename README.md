# Onboarding Buddy

Onboarding Buddy helps new Paynow engineers find answers in the company Markdown documentation. It searches relevant sections, generates an answer grounded in those sections, and displays citations with the source file and heading. Paynow is a fictional company used in this starter project.

## Features

- A browser chat with light and dark themes, session conversation history, and source citations.
- A command-line interface and HTTP endpoint for asking questions.
- A clear `not_found` response that directs unanswered questions to `#eng`.
- A local JSON index of document embeddings and a 20-question evaluation set.
- Offline tests with fake model and embedding clients.

Each question is answered independently. The browser displays earlier messages during the current page session, but does not send them as conversation context.

## Prerequisites

- Python 3.12 and [uv](https://docs.astral.sh/uv/).
- A Gemini API key and access to the configured generation and embedding models. Free-tier availability and quotas depend on your account.

## Setup

1. Install the project and test dependencies:

   ```bash
   uv sync --extra test
   ```

2. Create a local `.env` file from `.env.example` and add your Gemini API key:

   ```dotenv
   GEMINI_API_KEY=your_key_here
   BUDDY_SIMILARITY_THRESHOLD=0.3
   ```

   Keep `.env` private and out of version control.

3. Build the document index:

   ```bash
   uv run buddy index
   ```

   Rebuild the index after changing the documentation or embedding model. Indexing calls Gemini and is subject to provider quotas and pricing.

## Run the application

Start the web server:

```bash
uv run uvicorn buddy.api:app --host 127.0.0.1 --port 8000
```

Open <http://127.0.0.1:8000/>. Use the theme control to switch appearances. Press Enter to send a question and Shift+Enter to add a new line.

You can also ask from the command line:

```bash
uv run buddy ask "How do I request staging database access?"
```

Or call the HTTP endpoint:

```bash
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"How do I request staging database access?"}'
```

Responses are JSON objects with `answer`, `citations`, and `status` fields. Interactive API documentation is available at <http://127.0.0.1:8000/docs> while the server is running.

## Testing and evaluation

Run the offline test suite:

```bash
uv run pytest -q
```

Run the live golden evaluation after building the index:

```bash
uv run buddy eval
```

The evaluation prints the pass rate and failed questions. It calls Gemini and is subject to provider quotas and pricing.

## Project structure

- `buddy/` contains the Python service, command-line interface, provider adapter, index logic, and browser page.
- `docs/` contains the Markdown knowledge base.
- `evals/golden.jsonl` contains the evaluation questions and expected checks.
- `tests/` contains offline tests and browser checks.
- `specs/` contains the feature specifications, plans, and task lists.

See [AGENTS.md](AGENTS.md) for contributor instructions.
