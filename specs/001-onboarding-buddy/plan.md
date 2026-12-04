# Implementation Plan: Onboarding Buddy

**Branch**: `001-onboarding-buddy` (setup identifier; Git branch unavailable) | **Date**: 2026-12-04 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/001-onboarding-buddy/spec.md`

## Summary

Build a CLI and HTTP question-answering service over `docs/`. Index heading-delimited chunks using normalized OpenAI embeddings, retrieve the four closest current chunks, and generate structured, cited answers with OpenAI Responses. Evaluate against the 20 supplied cases.

## Technical Context

**Language/Version**: Python 3.12, managed with uv.

**Primary Dependencies**: OpenAI Python SDK, Pydantic, FastAPI, NumPy, python-dotenv, an ASGI server; pytest for tests.

**Storage**: Local `index.json` with metadata and 512-dimensional vectors.

**Testing**: pytest with a fake shared OpenAI adapter; no network in tests.

**Target Platform**: Local CLI and HTTP service with access to OpenAI.

**Project Type**: Python CLI and HTTP service.

**Performance Goals**: No latency target specified; pass at least 18 of 20 golden cases.

**Constraints**: No vector database or agent framework; low similarity short-circuits generation; secrets only in `.env`.

**Scale/Scope**: Existing Markdown corpus and 20 golden questions.

## Constitution Check

**Before research**: PASS. Only docs supply facts, citations are mandatory, docs are untrusted, tests precede implementation, calls share one adapter, the stack is minimal, and secrets remain in `.env`.

**After design**: PASS. The design retains provenance, rejects fabricated citations, filters deprecated chunks, separates errors from missing answers, and exercises all paths with fakes. Prompt-injection resistance and semantic grounding need acceptance evaluation because a model cannot be guaranteed immune by schema validation alone.

## Project Structure

### Documentation (this feature)

```text
specs/001-onboarding-buddy/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
└── contracts/
    └── interfaces.md
```

### Source Code (repository root)

```text
buddy/
├── cli.py             # CLI entry point
├── api.py             # HTTP entry point
├── openai_client.py   # All embedding and generation calls
├── index.py           # Chunking, index building and retrieval
├── service.py         # Shared answer flow
├── models.py          # Reply and index models
└── evaluation.py      # Golden-case checks
tests/                 # Offline unit and interface tests
docs/                  # Existing source corpus
evals/golden.jsonl     # Existing evaluation cases
```

**Structure Decision**: One small Python package shares the same service between CLI, HTTP, and evaluation. Add project configuration and `AGENTS.md` during implementation, preserving any existing `AGENTS.md`.

## Complexity Tracking

No constitution violations identified.
