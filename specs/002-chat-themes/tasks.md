---
description: "Implementation tasks for the conversational interface and themes"
---

# Tasks: Conversational Interface and Themes

**Input**: Design documents in `specs/002-chat-themes/`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/chat-ui.md`
**Tests**: Write tests first and verify they fail before the corresponding behavior is implemented. Browser tests use mocked `/ask` responses and run without provider calls.

## Format: `[ID] [P?] [Story] Description`

`[P]` marks tasks that can be performed concurrently after prerequisites when files do not overlap. Story labels identify the user story. Paths are relative to the repository root.

## Phase 1: Setup

- [X] T001 Verify the existing application, browser automation availability, and baseline offline tests using `pyproject.toml`, `buddy/index.html`, and `tests/test_interfaces.py`.
- [X] T002 Establish a deterministic browser test harness with mocked `/ask` responses and no network dependency in `tests/browser_chat/`.

## Phase 2: Foundational

- [ ] T003 Write failing HTTP and packaging checks for serving the redesigned page and any packaged assets in `tests/test_interfaces.py`.
- [X] T004 Establish the semantic page structure, browser asset loading, and accessible labeled composer in `buddy/index.html` while retaining the existing `/ask` and CLI contracts in `buddy/api.py`.

## Phase 3: User Story 1 — Ask questions in a conversation (P1)

**Goal**: Show an ordered, usable chat with cited answers, loading, missing-answer, and retry states.

**Independent test**: Submit two questions with stubbed responses, confirm the ordered messages and citations, then exercise not-found and failure/retry paths.

### Tests

- [X] T005 [P] [US1] Write failing browser tests for two ordered turns, current-question-only requests, answer citations, and `not_found` with `#eng` in `tests/browser_chat/test_conversation.py`.
- [ ] T006 [P] [US1] Write failing browser tests for blank input, pending state, duplicate prevention, preserved draft, errors, retry without duplicate questions, and text-only rendering of hostile content in `tests/browser_chat/test_chat_states.py`.
- [ ] T007 [P] [US1] Write failing browser tests for Enter, Shift+Enter, reading older messages, and jump-to-latest behavior in `tests/browser_chat/test_chat_navigation.py`.

### Implementation

- [X] T008 [US1] Build the distinct Onboarding Buddy chat shell, conversation stream, question composer, and source presentation in `buddy/index.html` using [data-model.md](data-model.md#conversation) for `Conversation.messages` and `Conversation.draft` and [data-model.md](data-model.md#message) for `Message.role` and `Message.text`.
- [X] T009 [US1] Implement sequential submission, pending/answered/not-found/error transitions, safe text rendering, citations, preserved input, and exact-question retry in `buddy/index.html`, applying [data-model.md](data-model.md#conversation) to `Conversation.pending` and `Conversation.draft`, and [data-model.md](data-model.md#message) to `Message.state`, `Message.citations`, and `Message.question`.
- [X] T010 [US1] Implement composer keyboard handling, scroll-aware updates, and the jump-to-latest control in `buddy/index.html` according to `specs/002-chat-themes/contracts/chat-ui.md` and `specs/002-chat-themes/research.md`.

## Phase 4: User Story 2 — Choose an appearance (P1)

**Goal**: Provide accessible light and dark themes that follow the device by default and remember explicit selection.

**Independent test**: Toggle each theme, verify chat and draft remain intact, reload, and check persistence and blocked-storage fallback.

### Tests

- [X] T011 [P] [US2] Write failing browser tests for device preference, light fallback, explicit selection, reload persistence, invalid stored values, and blocked storage in `tests/browser_chat/test_themes.py`.
- [ ] T012 [P] [US2] Write failing browser tests for theme switching during a conversation and while a request is pending in `tests/browser_chat/test_theme_continuity.py`.

### Implementation

- [X] T013 [US2] Define coordinated light/dark semantic color tokens and a labeled theme control with visible states in `buddy/index.html`, following [data-model.md](data-model.md#theme-preference) for `Theme preference.selected`.
- [X] T014 [US2] Apply device preference, persist explicit theme choices, and handle unavailable storage in `buddy/index.html` according to [data-model.md](data-model.md#theme-preference) for `Theme preference.selected`.

## Phase 5: User Story 3 — Use the chat on different devices (P2)

**Goal**: Make the interface responsive, keyboard-operable, and accessible in both themes.

**Independent test**: At 320, 768, and 1440 pixels, use the keyboard to switch themes, submit a question, and inspect readable messages, sources, focus, and status feedback.

### Tests

- [ ] T015 [P] [US3] Write failing browser checks for 320/768/1440-pixel reflow, long content, 200% zoom, and unobscured input in `tests/browser_chat/test_responsive.py`.
- [ ] T016 [P] [US3] Write failing keyboard, accessible-name, focus, pending/error announcement, and reduced-motion checks in `tests/browser_chat/test_accessibility.py`.

### Implementation

- [X] T017 [US3] Implement responsive spacing, wrapping, readable message width, touch targets, and safe composer placement in `buddy/index.html`.
- [X] T018 [US3] Implement visible focus, semantic labels, a polite status region, reduced-motion support, and accessible pending/error states in `buddy/index.html`.
- [ ] T019 [US3] Verify both themes' rendered text, controls, and focus contrast and conduct keyboard and screen-reader checks against `specs/002-chat-themes/quickstart.md`; correct issues in `buddy/index.html`.

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T020 Run the complete offline suite using `uv run pytest -q` and browser tests in `tests/browser_chat/`, fixing regressions in `buddy/index.html` and related tests.
- [ ] T021 Execute `specs/002-chat-themes/quickstart.md`, including mocked responsive and interaction checks, and when live Gemini access is available run `uv run buddy eval` once to verify at least 18/20 golden cases without changing `evals/golden.jsonl`.
- [X] T022 Update browser usage and theme guidance in `README.md` and verify the packaged application includes `buddy/index.html` and any new assets.

## Dependencies & Execution Order

Setup (T001–T002) precedes the shared foundation (T003–T004). US1 follows the foundation and delivers the chat MVP. US2 can be developed after the foundation but must integrate after US1 where both touch `buddy/index.html`. US3 follows integration of US1 and US2 to verify the complete interface. Polish follows all stories. All tests are written and observed failing before their corresponding implementation.

## Parallel Examples

- US1: T005, T006, and T007 can be authored concurrently in separate test files.
- US2: T011 and T012 can be authored concurrently after the browser harness exists.
- US3: T015 and T016 can be authored concurrently after the browser harness exists.
- Implementation tasks that edit `buddy/index.html` run sequentially to avoid conflicts.

## Implementation Strategy

Complete setup, foundation, and US1 as the smallest independently testable conversational increment. Add theme behavior and validate it without losing conversation state, then finish responsive and accessibility work before treating the redesign as complete. Preserve the current grounded-answer service, existing citations, and 20-case evaluation expectations throughout.
