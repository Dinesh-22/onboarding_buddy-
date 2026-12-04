# Interface Contracts

## Question response

Both entry points return the same JSON shape for valid questions:

```json
{"answer":"Ask your team lead for access.","citations":[{"file":"access/databases.md","heading":"Access requests"}],"status":"answered"}
```

An unsupported question returns `{"answer":"The docs do not contain that answer. Please ask in #eng.","citations":[],"status":"not_found"}`. Citations use paths relative to `docs/` and heading text without Markdown markers.

## HTTP

`POST /ask` accepts `{"question":"How do I request access?"}` and returns a question response with HTTP 200. Blank or malformed input returns HTTP 422; index or provider failures return HTTP 503 with a generic error object. Errors never masquerade as `not_found` and never expose secrets.

## CLI

- `buddy index` rebuilds `index.json`; failures return nonzero exit status.
- `buddy ask "question"` prints one question response as JSON on stdout; invalid input or operational failure reports a generic error to stderr and exits nonzero.
- `buddy eval` evaluates all cases in `evals/golden.jsonl`, prints the pass count, total, percentage, and each failed question with failed checks. A failed case or operational error produces a nonzero exit status.
