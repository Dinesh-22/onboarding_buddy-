# Research: Conversational Interface and Themes

## Visual direction

**Decision**: Use a restrained, original knowledge-assistant aesthetic: a compact branded header, calm neutral surfaces, a single conversational column, distinct user and assistant treatments, visible source rows, and a composer anchored within the layout. Use consistent spacing, soft but controlled borders, and a teal or green accent that connects to the current app. Keep light and dark palettes as coordinated variants. Avoid mimicking proprietary logos, exact layouts, and visual assets.

**Rationale**: The ui-ux-pro-max design-system search recommended a minimal documentation-oriented style with clear hierarchy and high contrast. The user's conversational use case calls for the chat surface rather than the search result's landing-page sections. This is an original visual direction informed by the existing app.

**Alternatives considered**: A large FAQ landing page adds steps to the primary question flow. A heavy component framework and remote font dependency add complexity to a single-page app.

## Themes and accessibility

**Decision**: Define semantic CSS tokens for background, surfaces, text, muted text, border, action, focus, and error in both themes. Use device preference when no valid explicit selection exists; remember explicit light/dark choice in local storage with storage errors caught. Test contrast on actual rendered color pairs, targeting at least 4.5:1 for normal text and 3:1 for large text and necessary non-text controls. Preserve visible keyboard focus, accessible control names, normal browser zoom, and reduced-motion preference.

**Rationale**: Semantic tokens improve parity between themes; the ui-ux-pro-max guidance emphasizes contrast, focus, reflow, and reduced motion. Theme storage is a preference only and carries no secrets.

**Alternatives considered**: Inverting the entire page leads to inconsistent contrast. Following only system settings does not fulfill explicit user selection.

## Conversation and error flow

**Decision**: Use a native labeled textarea, submit button, ordered conversation region, and one polite status announcement for pending/success/error. Enter submits; Shift+Enter inserts a newline. Permit only one request at a time, retain the failed question, and provide a retry control that resends exactly that question without adding another user message. Render content with text nodes and preserve all citations. Scroll new messages into view only when the reader is already near the bottom; otherwise offer an explicit jump-to-latest control.

**Rationale**: Sequential requests preserve ordering and prevent accidental duplication. Text-only rendering protects against document-derived markup. A nonintrusive scroll policy lets users read earlier answers.

**Alternatives considered**: Automatically scrolling on every response disrupts reading. Resending conversation history would change the current service behavior.

## Responsive validation

**Decision**: Use a flexible single column and mobile-first gutters, with a readable bounded message width and a composer that stays reachable without hiding content or focused controls. Test 320, 768, and 1440 CSS-pixel widths, keyboard operation, long unbroken strings, zoom/reflow, both themes, storage failures, and reduced motion. Mock provider responses for browser tests.

**Rationale**: The project already serves a small packaged page. The ui-ux-pro-max guidance prioritizes readable text, mobile reflow, accessible touch targets, and unobscured focus.

**Alternatives considered**: A fixed desktop sidebar or separate mobile UI adds navigation and complexity beyond the requested scope.
