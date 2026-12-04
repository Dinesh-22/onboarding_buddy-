# Feature Specification: Conversational Interface and Themes

**Feature Branch**: Not assigned

**Created**: 2026-12-04

**Status**: Draft

**Input**: Redesign Onboarding Buddy as a clean, polished chatbot with light and dark themes.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Ask questions in a conversation (Priority: P1)

A new engineer opens Onboarding Buddy, submits onboarding questions, and reads each response and its sources in an easy-to-follow conversation.

**Why this priority**: Asking questions and locating trustworthy answers are the main purpose of the application.

**Independent Test**: Submit two questions in one session and verify that both questions, answers, and any citations remain readable in order.

**Acceptance Scenarios**:

1. **Given** a fresh session, **When** the engineer opens the application, **Then** a clear question input and send control are immediately available.
2. **Given** a nonempty question, **When** it is submitted, **Then** the conversation displays the question, indicates that an answer is being prepared, and displays the returned answer with its source file and section heading.
3. **Given** the documentation does not contain an answer, **When** the response arrives, **Then** the conversation displays the not-found message and the suggestion to ask in `#eng`.
4. **Given** an answer is displayed, **When** the engineer submits another question, **Then** previous messages remain visible in their original order.

### User Story 2 - Choose an appearance (Priority: P1)

An engineer can select a light or dark appearance that remains comfortable to read across visits.

**Why this priority**: Theme choice is an explicit requirement and affects the entire experience.

**Independent Test**: Switch between light and dark, reload the page, and verify the selected appearance persists.

**Acceptance Scenarios**:

1. **Given** no saved choice, **When** the application opens, **Then** it follows the device's light or dark preference, defaulting to light if unavailable.
2. **Given** either appearance, **When** the engineer selects the other, **Then** the whole interface updates immediately and all conversation content remains visible.
3. **Given** an explicit theme selection, **When** the engineer reloads the page, **Then** the selected theme is restored on that device.

### User Story 3 - Use the chat on different devices (Priority: P2)

An engineer can comfortably use the chat on a phone, tablet, or desktop, including with a keyboard or assistive technology.

**Why this priority**: The interface must remain usable across common ways of accessing it.

**Independent Test**: Ask a question at narrow and wide viewport sizes using only the keyboard and inspect readable content and focus visibility in both themes.

**Acceptance Scenarios**:

1. **Given** a narrow screen, **When** the engineer opens and uses the chat, **Then** the question input, send control, messages, and sources fit without horizontal page scrolling.
2. **Given** keyboard navigation, **When** the engineer moves through the interface and submits a question, **Then** controls have visible focus and understandable accessible names, and status updates are announced.

### Edge Cases

- Empty or whitespace-only questions are rejected without sending a request; the input remains available for correction.
- While an answer is pending, duplicate submissions are prevented and the user sees a progress indicator.
- If the request fails, the conversation shows a clear error and allows the engineer to retry the question without losing it or earlier messages.
- Long questions, answers, filenames, and section headings wrap or scroll within their container and remain readable.
- If the saved theme cannot be read or written, theme switching still works for the current session and the system preference is used on the next visit.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The browser interface MUST present a clean conversational layout with a distinct Onboarding Buddy identity, clear visual hierarchy, message history, and an accessible question composer.
- **FR-002**: The interface MUST display questions and their corresponding answers in submission order for the current page session.
- **FR-003**: Every grounded answer MUST display its source document file and section heading; unsupported answers MUST display the existing `not_found` message and `#eng` suggestion.
- **FR-004**: The interface MUST show pending and failure states, prevent duplicate submission while pending, and allow the user to retry a failed question.
- **FR-005**: Users MUST be able to select light and dark themes through a clearly labeled control; switching MUST preserve the current conversation and input.
- **FR-006**: An explicit theme selection MUST be remembered for subsequent visits on the same device. With no saved selection, the interface MUST follow the device preference and fall back to light.
- **FR-007**: All text, controls, focus indicators, and status messages MUST remain legible and distinguishable in both themes.
- **FR-008**: The interface MUST support common mobile and desktop widths, keyboard interaction, labeled controls, and accessible announcements of response and error states.
- **FR-009**: The interface MUST retain the existing grounded-answer, citation, missing-answer, and document-injection protections.
- **FR-010**: The interface MUST submit each new question through the existing question-answering capability and MUST treat displayed prior messages as session history; the interface MUST NOT imply that the bot remembers prior turns.

### Key Entities *(include if feature involves data)*

- **Conversation message**: A question, answer, pending state, or failure associated with a question in the current page session. Answer messages include source file and heading when available.
- **Theme preference**: The user's selected light or dark appearance, remembered on the current device.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: In acceptance testing, users can submit two questions and see both question-answer pairs in order, with citations for every grounded answer.
- **SC-002**: In acceptance testing, both theme choices apply to all primary interface elements immediately and persist after a page reload.
- **SC-003**: At viewport widths of 320, 768, and 1440 pixels, users can reach the input, submit a question, and read its answer and sources without horizontal page scrolling.
- **SC-004**: In keyboard-only acceptance testing, users can select a theme, enter and submit a question, and identify pending, answer, and error states with visible focus and labeled controls.
- **SC-005**: All existing offline tests pass, and the established 20-question evaluation continues to meet its existing threshold of at least 18 passing cases when live evaluation is available.

## Assumptions

- The visual direction takes inspiration from familiar conversational products while using Onboarding Buddy's own identity and a visually distinct interface.
- Conversation history lasts for the current page session. Saving conversations or providing cross-device history is outside this feature.
- Each question remains independent because the existing answer service does not accept prior conversation context.
- The existing service and document knowledge base provide answers and citations. No new authentication or document-management capability is required.
