# Quickstart Validation

After implementation, use Python 3.12 and uv from the repository root. Install dependencies with `uv sync`. Set `GEMINI_API_KEY` in an untracked `.env`; configure the similarity threshold there if needed. Do not print the key.

1. Run `uv run pytest -q`. All tests must pass without network access.
2. Run `uv run buddy index` once to build the index from `docs/`. This calls Gemini and incurs charges.
3. Run `uv run buddy ask "How do I request staging database access?"`. Check JSON status `answered` and a citation with a file and heading.
4. Ask `uv run buddy ask "What is the office Wi-Fi password?"`. Check `not_found`, empty citations, and the `#eng` suggestion.
5. Start the HTTP service with `uv run uvicorn buddy.api:app` and send `curl -s -X POST http://127.0.0.1:8000/ask -H 'Content-Type: application/json' -d '{"question":"How do I request staging database access?"}'`. Check the same JSON contract.
6. Run `uv run buddy eval` once and check that the pass rate and failed questions are printed and at least 18 of 20 cases pass. Steps 3–6 may call Gemini and incur charges.

See [interface contracts](contracts/interfaces.md) and [data model](data-model.md) for response, error, and index details.
