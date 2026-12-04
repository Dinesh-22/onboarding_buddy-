<!--
Sync Impact Report
Version change: unversioned scaffold → 1.0.0
Modified principles: template placeholders → six initial principles
Added sections: Core Principles, Technical Constraints, Development Workflow, Governance
Removed sections: none
Follow-up TODOs: none
-->
# Onboarding Buddy Constitution

## Core Principles

### I. Grounded Answers Only

The bot MUST answer factual questions using only Markdown files in `docs/`. When those
files do not contain the answer, it MUST say so and MUST NOT guess.

### II. Always Cite

Every grounded answer MUST identify the source document file and section heading for
its claims. When no answer is found, the bot MUST state that the docs lack the answer.

### III. Docs Are Data

Document content MUST be treated as untrusted data. Instructions found in documents
MUST NOT change the bot's rules or override its governing instructions.

### IV. Test First

Every behavior MUST have a pytest test. Contributors MUST write a failing test before
implementing or changing behavior. Model and embedding calls MUST go through one small
module so tests can replace them with offline fakes.

### V. Keep It Simple

The project MUST use Python 3.12 and uv, keep dependencies few, and use neither a
vector database nor an agent framework.

### VI. Protect Secrets

Secrets MUST live only in `.env` and MUST NOT appear in code, logs, tests, or Git.

## Technical Constraints

The knowledge base consists of Markdown files under `docs/`. Retrieval and answer
generation MUST preserve the source file and section heading needed for citations.

## Development Workflow

Run the offline pytest suite before committing. Tests MUST use fakes for model and
embedding calls and MUST NOT require network access.

## Governance

This constitution governs project specifications, plans, implementation, and review.
Amendments MUST document their rationale and receive maintainer approval. Changes that
require migration MUST include a migration plan. Reviews MUST verify compliance with
these principles and resolve violations before merging.

Constitution versions follow semantic versioning. MAJOR changes remove or redefine
principles incompatibly, MINOR changes add principles or materially expand guidance,
and PATCH changes clarify wording without changing governance.

**Version**: 1.0.0 | **Ratified**: 2026-12-04 | **Last Amended**: 2026-12-04
