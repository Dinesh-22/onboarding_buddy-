# Interface Contracts

## Existing service

`POST /ask` accepts `{"question":"..."}`. On success it returns `{"answer":"...","citations":[{"file":"...","heading":"..."}],"status":"answered"}` or a `not_found` reply with empty citations and a suggestion to ask in `#eng`. Invalid requests and service errors retain existing HTTP behavior. Only the new question is sent; previous messages are not sent as conversation context.

## Browser behavior

- `/` serves the conversational page. Theme selection applies to the page immediately and persists on the same device when storage is available.
- The composer has a visible label, a submit button, and supports Enter to send and Shift+Enter for a newline. Reject whitespace-only input. Disable duplicate submissions while a request is pending.
- Display the user question followed by one pending assistant response. Replace that state with the returned answer and all file-and-heading citations, or an inline error and retry action. Retry reuses the associated question and does not duplicate its user message.
- Display `not_found` content and its `#eng` suggestion without fabricating citations. Preserve previous messages during subsequent questions and theme changes.
- Render questions, answers, and citations as text. Announce state changes through a polite live region and retain meaningful keyboard focus. Error and disabled states are communicated without relying on color.
- If local storage is blocked, the interface continues operating with an in-memory theme choice. If the service is unavailable, the input and retry remain usable.
