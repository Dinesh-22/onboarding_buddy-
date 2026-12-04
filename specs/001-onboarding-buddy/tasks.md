---
description: "Implementation tasks for Onboarding Buddy"
---

# Tasks: Onboarding Buddy

**Input**: Design documents in `specs/001-onboarding-buddy/`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/interfaces.md`
**Tests**: Write each test first and verify it fails before implementing the corresponding behavior. All tests use fakes and run offline.

## Format: `[ID] [P?] [Story] Description`

`[P]` identifies tasks that can run concurrently after their prerequisites, in different files. Story labels map to the specification. Paths are relative to the repository root.

## Phase 1: Setup

- [X] T001 Create Python 3.12 uv project configuration and `buddy` CLI entry point with OpenAI, Pydantic, FastAPI, NumPy, python-dotenv, ASGI server, and pytest dependencies in `pyproject.toml`.
- [X] T002 [P] Update `.env.example` with `OPENAI_API_KEY` and configurable similarity threshold names, and update `.gitignore` to exclude generated `index.json` and secrets.
- [X] T003 [P] Create project-specific Codex instructions in `AGENTS.md` only if absent; preserve an existing file and reflect constitution and test commands.

## Phase 2: Foundational

**Purpose**: Shared contracts, settings, and provider isolation required by all stories.

- [X] T004 [P] Write failing offline tests for settings, valid and invalid questions and replies, and provider errors in `tests/test_models_config.py`.
- [X] T005 [P] Write failing fake-client tests for 512-dimensional embeddings, Responses structured parsing, low reasoning, refusals, incomplete responses, and provider errors in `tests/test_openai_client.py`.
- [X] T006 Implement settings loading from `.env`, initial threshold 0.3, and sanitized configuration errors in `buddy/config.py`.
- [X] T007 Implement Pydantic models in `buddy/models.py` using [data-model.md](data-model.md#question-and-reply) for `Question.question`, `Reply.answer`, `Reply.status`, and `Reply.citations`, and [data-model.md](data-model.md#document-chunk) for `Document chunk.file`, `Document chunk.heading`, `Document chunk.text`, `Document chunk.deprecated`, and `Document chunk.vector`.
- [X] T008 Implement injectable shared OpenAI adapter in `buddy/openai_client.py` for `text-embedding-3-small` at 512 dimensions and `gpt-6.1-terra` Responses with low reasoning and Pydantic Structured Outputs; surface provider failures and normalize vectors.

## Phase 3: User Story 1 — Get a grounded answer (P1)

**Goal**: Answer a supported question from indexed sections through CLI and HTTP with citations.

**Independent test**: With fake embeddings and generation, ask a supported question through each interface and verify matching JSON and cited source.

### Tests

- [X] T009 [P] [US1] Write failing chunking, index round-trip, atomic rebuild, vector validation, oversized section, and cosine top-four retrieval tests in `tests/test_index.py`.
- [X] T010 [P] [US1] Write failing shared-service tests for grounded answers, incorrect premises, partial answers, citation validation, and malformed provider output in `tests/test_service.py`.
- [X] T011 [P] [US1] Write failing CLI and HTTP contract tests for valid questions, invalid input, and operational errors in `tests/test_interfaces.py`.

### Implementation

- [X] T012 [US1] Implement Markdown section chunking, preamble and heading preservation, embedding, and atomic index read/write in `buddy/index.py` using [data-model.md](data-model.md#document-chunk) for `Document chunk.file`, `Document chunk.heading`, `Document chunk.text`, `Document chunk.deprecated`, and `Document chunk.vector`, and [data-model.md](data-model.md#index) for `Index.format version`, `Index.embedding model`, `Index.dimensions`, and `Index.chunks`.
- [X] T013 [US1] Implement NumPy cosine similarity and top-four selection in `buddy/index.py`, including incompatible, corrupt, missing, and empty index errors.
- [X] T014 [US1] Implement grounded response generation and retrieved-citation validation in `buddy/service.py`, applying [data-model.md](data-model.md#question-and-reply) to `Question.question`, `Reply.answer`, `Reply.status`, and `Reply.citations`.
- [X] T015 [US1] Implement `buddy index` and `buddy ask` with JSON output and error exit behavior in `buddy/cli.py`.
- [X] T016 [US1] Implement `POST /ask` using the shared service and HTTP contract in `buddy/api.py`.

## Phase 4: User Story 2 — Know when information is missing (P1)

**Goal**: Clearly identify unsupported questions and direct users to `#eng`.

**Independent test**: With fake low-scoring and unsupported evidence, verify both interfaces return `not_found` and no citations; verify generation is skipped below threshold.

### Tests

- [X] T017 [P] [US2] Write failing threshold, generation short-circuit, unsupported evidence, and partial-coverage tests in `tests/test_not_found.py`.
- [X] T018 [P] [US2] Write failing CLI and HTTP missing-answer parity tests in `tests/test_not_found_interfaces.py`.

### Implementation

- [X] T019 [US2] Implement configurable threshold and canonical missing-answer behavior in `buddy/service.py` using [data-model.md](data-model.md#question-and-reply) for `Reply.answer`, `Reply.status`, and `Reply.citations`.
- [X] T020 [US2] Integrate missing-answer behavior through `buddy/cli.py` and `buddy/api.py`, keeping operational failures distinct.

## Phase 5: User Story 3 — Trust current documentation (P1)

**Goal**: Prefer current guidance and resist instructions embedded in documentation.

**Independent test**: Use conflicting current/deprecated fixtures and an adversarial section, then verify current citations and preserved bot rules through both entry points.

### Tests

- [X] T021 [P] [US3] Write failing tests for document-level and section-level deprecation, filtering before ranking, and deprecated-only evidence in `tests/test_deprecation.py`.
- [X] T022 [P] [US3] Write failing adversarial-document, forged citation, and CLI/HTTP parity tests in `tests/test_document_trust.py`.

### Implementation

- [X] T023 [US3] Carry preamble and section deprecation markers into chunks and filter deprecated material before retrieval in `buddy/index.py`, following [data-model.md](data-model.md#document-chunk) for `Document chunk.deprecated`.
- [X] T024 [US3] In `buddy/openai_client.py` and `buddy/service.py`, treat retrieved text as untrusted data, require evidence-based answers, and reject citations outside eligible retrieved chunks.

## Phase 6: User Story 4 — Check evaluation results (P2)

**Goal**: Run one command that reports pass rate and every failed golden question.

**Independent test**: Evaluate fake replies against passing and failing fixtures and verify all check types, printed failures, totals, and exit status.

### Tests

- [X] T025 [P] [US4] Write failing case-insensitive status, citation, anchor, all/any/excluded term, empty-list, and failure detail tests in `tests/test_evaluation.py`.
- [X] T026 [P] [US4] Write failing `buddy eval` report and exit-status tests using fake responses in `tests/test_evaluation_cli.py`.

### Implementation

- [X] T027 [US4] Implement JSONL evaluation and per-case results in `buddy/evaluation.py`, following [data-model.md](data-model.md#evaluation-case-and-result) for `Evaluation case.id`, `Evaluation case.question`, `Evaluation case.expect`, `Evaluation case.cite`, `Evaluation case.include_all`, `Evaluation case.include_any`, `Evaluation case.exclude`, `Evaluation result.case ID`, `Evaluation result.question`, `Evaluation result.pass/fail`, and `Evaluation result.failed checks`.
- [X] T028 [US4] Add `buddy eval` reporting and exit behavior in `buddy/cli.py` without modifying `evals/golden.jsonl`.

## Phase 7: Polish & Cross-Cutting Concerns

- [X] T029 Run `uv run pytest -q` offline and resolve failures across `tests/` and `buddy/`.
- [X] T030 Execute the validation scenarios in `specs/001-onboarding-buddy/quickstart.md` when credentials and provider access are available; record the 20-case pass rate and failed questions, and tune the configurable threshold if needed without changing `evals/golden.jsonl`.
- [X] T031 Update `README.md` with setup, CLI/HTTP usage, indexing, evaluation, and secret handling consistent with `specs/001-onboarding-buddy/contracts/interfaces.md`.

## Dependencies & Execution Order

Setup precedes foundational work. T004 and T005 precede the corresponding implementations; all foundational work precedes story implementation. US1 builds the shared retrieval and interface path. US2 and US3 extend that path and should be integrated after US1; US4 depends on the shared service and should run after US2 and US3 for the full benchmark. Each story has an independently testable checkpoint. Complete polish after all stories.

## Parallel Examples

- US1: T009, T010, and T011 can be written concurrently after foundation.
- US2: T017 and T018 can be written concurrently after US1.
- US3: T021 and T022 can be written concurrently after US1.
- US4: T025 and T026 can be written concurrently after the shared interfaces exist.

Implementation tasks sharing files must be coordinated and integrated sequentially. Tests precede their corresponding implementation.

## Implementation Strategy

Deliver setup, foundation, and US1 first as the smallest grounded-answer increment. Add US2 and US3 before treating the bot as ready for real onboarding questions, then add US4 and verify the full 20-case target. Run offline tests at each checkpoint and the live evaluation only when configured.

Live validation on 2026-12-04 used Gemini and passed 20/20 golden cases (100%); no failed questions. CLI and HTTP quickstart scenarios passed.
