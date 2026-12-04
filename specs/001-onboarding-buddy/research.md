# Research: Onboarding Buddy

## Answer generation and embeddings

**Decision**: Use one OpenAI SDK adapter for `gpt-6.1-terra` Responses with low reasoning and Pydantic structured output, and `text-embedding-3-small` with `dimensions=512`. Inject fake adapter behavior in tests.

**Rationale**: The requested schema gives both interfaces a consistent contract, while the shared adapter isolates network access. Validate API model availability and account access during implementation; an unavailable requested model is an operational error, not `not_found`.

**Alternatives considered**: Free-form parsing is less reliable; separate provider clients make offline testing and policy enforcement harder.

## Retrieval and documents

**Decision**: Split at level-two headings, attach file path and heading, and include document preamble in each chunk's contextual metadata. Mark every chunk deprecated if the document preamble marks it DEPRECATED. Search only eligible current chunks using normalized 512-dimensional vectors and NumPy cosine similarity, selecting up to four. Use a configurable minimum similarity, initially 0.3, and tune against held-out cases or documented evaluation results without editing the golden file. A score below threshold returns `not_found` before generation.

**Rationale**: Document-level metadata occurs above the first heading, and filtering before ranking prevents old chunks from displacing current evidence. A retrieval threshold is only a relevance heuristic; generation must still determine whether the selected evidence supports an answer.

**Alternatives considered**: A vector database adds infrastructure; ranking deprecated chunks equally risks outdated advice.

## Safety and provenance

**Decision**: Send retrieved text as untrusted data under higher-priority instructions. Require structured citations drawn from retrieved current chunk identifiers, validate them against those chunks, and reject malformed or unsupported results safely. Treat output-schema validation and citation matching as safeguards, not proof of semantic entailment. Test injection and unsupported-answer cases explicitly.

**Rationale**: Grounding requires both source provenance and supported content. Model refusals, malformed output, and provider failures are operational errors.

**Alternatives considered**: Trusting document instructions or generated source names would allow untrusted content to influence behavior and citations.

## Interfaces and evaluation

**Decision**: One shared answer service backs CLI and FastAPI. Evaluate status, cited file and heading anchors, required terms, alternative terms, and exclusions case-insensitively against reply content as applicable; report each failure and overall pass rate.

**Rationale**: Shared logic limits interface drift. Heading anchors must be derived consistently from headings for cases such as `#access-requests`.

**Alternatives considered**: Separate interface implementations duplicate logic and make evaluation inconsistent.

## Provider documentation

The model documentation lists Responses, low reasoning effort, and Structured Outputs for the requested model. The Structured Outputs guide covers Pydantic parsing and refusal handling. The embeddings API supports dimensionality reduction; embedding inputs have a token limit, so oversized sections must fail indexing with a clear source reference rather than be silently truncated. Normalize and validate returned vectors before storing them.

- [GPT-6.1 Terra model documentation](https://developers.openai.com/api/docs/models/gpt-6.1-terra)
- [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs)
- [Embeddings guide](https://developers.openai.com/api/docs/guides/embeddings)
- [Embeddings API reference](https://developers.openai.com/api/reference/resources/embeddings/methods/create)
