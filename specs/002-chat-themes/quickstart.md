# Quickstart Validation

After implementation, from the repository root run `uv sync --extra test` and `uv run pytest -q`. Offline tests must use fakes and require no provider calls.

Start the service with `uv run uvicorn buddy.api:app --host 127.0.0.1 --port 8000` and open `http://127.0.0.1:8000/`. For repeatable browser checks, intercept `/ask` and return fixtures instead of calling Gemini.

1. Submit two questions and verify ordered questions and answers, each source file and heading, and the current-question-only request body.
2. Return a `not_found` fixture and verify the `#eng` suggestion and absence of citations. Return an error, confirm visible feedback and retry, and verify retry produces no duplicate question.
3. Switch light to dark and back with keyboard only. Reload after choosing a theme and verify persistence. Repeat with storage blocked and with both device preferences.
4. At 320, 768, and 1440 CSS pixels, test long messages and citations, visible focus, input and send controls, no page-level horizontal overflow, and a composer that does not cover content. Check reduced motion and 200% text zoom.
5. Verify contrast for normal and large text, non-text controls and focus indicators in both themes; check screen-reader announcement of pending, reply, and error.
6. When configured live provider access is available, run `uv run buddy eval` once and verify at least 18 of 20 cases pass. This may incur provider charges.

See [chat interface contract](contracts/chat-ui.md) and [data model](data-model.md) for state and interaction details.
