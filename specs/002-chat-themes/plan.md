# Implementation Plan: Conversational Interface and Themes

**Branch**: `002-chat-themes` (feature identifier; no branch verified) | **Date**: 2026-12-04 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/002-chat-themes/spec.md`

## Summary

Redesign the existing browser page as a distinctive, polished Onboarding Buddy conversation. Keep a readable stream of independent questions and cited answers, a reliable composer with pending and retry states, and accessible light/dark themes remembered on the device. Preserve the existing `/ask` service and CLI.

## Technical Context

**Language/Version**: Python 3.12, uv, HTML, CSS, and browser JavaScript.

**Primary Dependencies**: Existing FastAPI/Pydantic service and browser platform APIs; pytest for offline tests. Browser validation may use an available browser automation tool with mocked `/ask` responses.

**Storage**: In-memory conversation for the page session; one non-sensitive theme preference in browser local storage. Existing document index and service remain unchanged.

**Testing**: Test-first pytest; offline browser interaction tests or an equivalent deterministic browser harness with stubbed responses; manual keyboard, responsive, contrast, and screen-reader checks.

**Target Platform**: Modern desktop and mobile browsers at widths 320, 768, and 1440 CSS pixels.

**Project Type**: Existing Python web service with a static browser interface and CLI.

**Performance Goals**: Immediate visible submission feedback, no page-level horizontal scrolling at target widths; preserve existing evaluation target of 18/20 when live access is available.

**Constraints**: No new framework or required network fonts; use existing `/ask` JSON contract and text-only DOM insertion for untrusted content. Visual design must be distinct from proprietary products.

**Scale/Scope**: Single chat surface, two themes, per-page-session conversation; no cross-turn model context or saved conversation history.

## Constitution Check

**Pre-research — PASS**: Continue using the existing grounded `/ask` flow, preserve citations and not-found guidance, render untrusted response data as text, write offline tests before implementation, avoid new agent frameworks, and keep secrets out of the browser.

**Post-design — PASS**: Proposed changes stay in presentation and local state, never instruct the model from documents, send only the current question, preserve `answer`, `citations`, and `status`, and keep existing offline and live evaluation gates. No governance exception is needed.

## Project Structure

### Documentation (this feature)

```text
specs/002-chat-themes/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
└── contracts/
    └── chat-ui.md
```

### Source Code (repository root)

```text
buddy/
├── index.html       # Browser markup, styles, and interaction logic
├── api.py           # Existing page and question endpoints
└── service.py       # Existing grounded answer flow
tests/
└── test_interfaces.py  # Existing HTTP contracts; extend offline coverage
```

**Structure Decision**: Evolve the packaged `buddy/index.html` using semantic HTML, CSS custom properties, and small browser-native JavaScript. Keep frontend assets packaged with `buddy` if separated. Add focused tests using existing test conventions and a browser harness available in the development environment.

## Complexity Tracking

No constitution violations identified.
