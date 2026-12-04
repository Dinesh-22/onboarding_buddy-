# Data Model: Conversational Interface and Themes

## Conversation

- `messages`: ordered, in-memory list for the current page session. Reload starts a new conversation.
- `pending`: at most one active request. Each submitted nonempty trimmed question produces one user message and one assistant response state.
- `draft`: current composer text. Preserve it on theme changes and failed requests.

## Message

- `role`: `user` or `assistant`.
- `text`: plain text shown to the user. Render as text, including document-derived content.
- `state`: assistant response is `pending`, `answered`, `not_found`, or `error`.
- `citations`: list of source `{file, heading}` for answered responses; empty for `not_found` or failures. Display every returned citation with its answer.
- `question`: the exact submitted question associated with a pending or failed assistant response, so retry resends it without duplicating the user message.

Transitions: submit → pending → answered / not_found / error; retry moves error → pending. Reject empty questions before submission. Clear the draft after successful submission and restore the failed question if necessary without overwriting new text.

## Theme preference

- `selected`: explicit `light` or `dark`, stored on the current device. Absent or invalid values use the system preference; unavailable preference defaults to light.
- Changes update the interface immediately. Catch storage access errors and keep the current choice in memory for the page session. Do not persist conversation content or secrets.
