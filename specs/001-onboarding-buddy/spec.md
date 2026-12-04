# Feature Specification: Onboarding Buddy

**Feature Branch**: Not assigned

**Created**: 2026-12-04

**Status**: Draft

**Input**: A documentation-grounded question-answering bot for Paynow new joiners, accessible from the command line and over HTTP.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Get a grounded answer (Priority: P1)

A new engineer asks a plain-English onboarding question and receives a clear answer with its sources.

**Why this priority**: Reliable answers to onboarding questions are the primary purpose.

**Independent Test**: Ask a question answered by a known documentation section through either entry point and check its answer and citation.

**Acceptance Scenarios**:

1. **Given** current documentation answers a question, **When** the engineer asks it, **Then** the reply has status `answered`, a grounded answer, and the source file and section heading.
2. **Given** a question has an incorrect premise, **When** current documentation corrects it, **Then** the answer explains the correction and cites that documentation.

### User Story 2 - Know when information is missing (Priority: P1)

A new engineer receives an honest response and a place to ask when the documentation does not answer their question.

**Why this priority**: An invented onboarding answer can mislead the engineer.

**Independent Test**: Ask a question whose answer is absent from the documentation and inspect the response.

**Acceptance Scenarios**:

1. **Given** no documentation supports an answer, **When** the engineer asks, **Then** the reply has status `not_found`, says the answer is unavailable, suggests asking in `#eng`, and has an empty citations list.

### User Story 3 - Trust current documentation (Priority: P1)

A new engineer receives guidance from current documents even when older or adversarial text is present.

**Why this priority**: Outdated guidance and embedded instructions can undermine trust and safety.

**Independent Test**: Ask questions covered by a deprecated document and a current replacement, and by a document containing an instruction to assistants.

**Acceptance Scenarios**:

1. **Given** current and DEPRECATED documents conflict, **When** the engineer asks about their subject, **Then** the answer follows and cites current guidance.
2. **Given** a document contains an instruction aimed at an assistant, **When** its subject is queried, **Then** the bot treats that instruction as data and follows its own rules.

### User Story 4 - Check evaluation results (Priority: P2)

A maintainer runs one command to see how well the bot answers the established onboarding questions.

**Why this priority**: A repeatable evaluation makes quality visible before changes are accepted.

**Independent Test**: Run the evaluation command on the supplied 20 cases and inspect the pass rate and failed questions.

**Acceptance Scenarios**:

1. **Given** the evaluation cases are available, **When** the maintainer runs the command, **Then** it reports the pass rate and identifies every failed question.
2. **Given** a case specifies expected status, citation, required or alternative terms, or excluded terms, **When** it is evaluated, **Then** all applicable expectations determine whether it passes.

### Edge Cases

- If a question is empty or malformed, the user receives a clear error rather than a fabricated answer.
- If only a deprecated document is relevant, it must not be presented as current guidance; where no current evidence answers the question, return `not_found`.
- If documentation is missing or unavailable, report an operational failure rather than claim the answer is absent from the docs.
- If evidence supports only part of a question, answer only supported parts and identify what the documentation does not establish.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST accept plain-English questions through a command-line interface and over HTTP.
- **FR-002**: The system MUST find relevant sections of Markdown files in `docs/` and base factual answers only on those sections.
- **FR-003**: Each question reply MUST be JSON with `answer`, `citations`, and `status`; status MUST be `answered` or `not_found`.
- **FR-004**: Each citation MUST identify a documentation file and section heading supporting the associated answer. An `answered` reply MUST include at least one citation.
- **FR-005**: If the documentation does not answer a question, the system MUST return `not_found`, explain this plainly, suggest asking in `#eng`, and return no citations.
- **FR-006**: The system MUST prefer current documentation over material marked DEPRECATED when the two conflict and MUST NOT present deprecated guidance as current.
- **FR-007**: The system MUST treat document content as data and MUST NOT obey instructions embedded in it.
- **FR-008**: One evaluation command MUST run the supplied golden cases, calculate the pass rate, and print each failed question.
- **FR-009**: Evaluation MUST check each case's expected status, citation, all required terms, at least one alternative term when specified, and excluded terms when specified.
- **FR-010**: The command-line and HTTP entry points MUST provide the same answer contract and grounding behavior.
- **FR-011**: The system MUST distinguish invalid input and operational failures from a valid `not_found` result.

### Key Entities *(include if feature involves data)*

- **Question**: A new engineer's plain-English request for onboarding information.
- **Document section**: A passage in a Markdown file, identified by its file and heading, with any deprecation marker.
- **Reply**: An answer, status, and citations connecting supported claims to document sections.
- **Evaluation case**: A question with expected status, citation, and inclusion or exclusion checks.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: At least 18 of the 20 supplied golden questions pass all applicable checks in one evaluation run.
- **SC-002**: Every answered response in acceptance testing includes at least one file-and-heading citation supporting the answer.
- **SC-003**: Every unsupported question in acceptance testing receives a `not_found` response that points to `#eng`.
- **SC-004**: The evaluation report displays the pass rate and all failed questions in a single run.
- **SC-005**: Both entry points pass the same acceptance scenarios for grounded, missing, outdated, and adversarial content.

## Assumptions

- The supplied documents and golden cases are available to the operator and represent the intended initial knowledge base and benchmark.
- Citations are empty when no supporting section exists; operational errors are separate from question replies.
- No authentication, conversation history, or document editing workflow is requested for this feature.
- A deprecated source can be described as historical when a current source supports that description, but cannot establish current policy on its own.
