# Data Model: Onboarding Buddy

## Document chunk

- `file`: path relative to `docs/`; `heading`: exact level-two heading text.
- `text`: section content and relevant document preamble context; `deprecated`: document or section deprecation indicator.
- `vector`: finite, normalized array of exactly 512 numbers. Validate dimensions and norm on index build/load; reject malformed or zero vectors as operational errors.
- Preserve document preamble as context for each section. For a document with no level-two headings, create one chunk using its level-one title as heading; reject or report a document with no usable heading. Preserve lower-level headings within their parent section.

## Index

A JSON object containing a format version, embedding model, dimensions, and chunks. Build completely in a temporary file and replace the previous index atomically only after successful embedding and validation. Missing, corrupt, incompatible, or empty indexes are operational errors. Rebuild when source documents change.

## Question and reply

A question is a nonempty trimmed string. A reply has `answer` (nonempty string), `status` (`answered` or `not_found`), and `citations` (list of `{file, heading}`). `answered` requires at least one citation to an eligible retrieved chunk. `not_found` has no citations and directs users to `#eng`. Partially supported answers identify missing parts and cite supported claims.

## Evaluation case and result

Each JSONL case contains `id`, `question`, `expect`, `cite`, `include_all`, `include_any`, and `exclude`. A result records case ID, question, pass/fail, and failed checks. Compare normalized text case-insensitively; resolve a citation heading to a Markdown-style anchor when checking anchor expectations. Empty expected citation or term lists impose no corresponding check.
