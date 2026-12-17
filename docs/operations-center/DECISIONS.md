# Operations Center — architecture decision record

This record captures current preferences and unresolved decisions. A preference is not an implementation commitment.

## ADR-001 — Preserve the existing terminal journal

**Status:** Accepted design constraint.

The existing World Seed journal is the evidence source to integrate with. Do not replace it or weaken its local-first privacy model merely to simplify the console.

The command-scoped journal, interactive PTY journal, World Seed See snapshots, and reviewed private handoffs are distinct mechanisms. Preserve those distinctions in the UI and data model.

## ADR-002 — Tauri is the preferred desktop-shell candidate

**Status:** Provisional preference; not yet validated on Bucky.

Tauri appears to fit the desired single-window desktop experience while allowing a web frontend and native backend. Its process/shell capabilities must be narrowly scoped. The application must not expose unrestricted command execution to its frontend.

Reconsider if a Firefox extension with Native Messaging provides a materially simpler, safer, or more maintainable path.

## ADR-003 — Firefox Native Messaging is the strongest alternative bridge

**Status:** Retained alternative.

Mozilla's documented extension-to-native-host channel closely matches the desired local communication pipe. It avoids a localhost TCP listener but requires an extension, registered host manifest, and background-script mediation.

Run a harmless ping/version prototype before choosing between it and Tauri's native backend.

## ADR-004 — Do not use WebUSB as a terminal bridge

**Status:** Rejected for this purpose.

WebUSB and related browser APIs provide access to supported peripherals, not general host shell access. They solve a different problem.

## ADR-005 — Puter.js is optional, not foundational

**Status:** Deferred.

Puter.js may provide useful cloud filesystem, authentication, app hosting, inter-app communication, or AI services. None is required to connect the local terminal to a local desktop application. Avoid adding an external platform dependency without a demonstrated need.

## ADR-006 — No OpenAI API dependency in the initial design

**Status:** Accepted design constraint.

The first design should preserve the user's existing ChatGPT access rather than silently create a separate API client or API bill. Local command transport and journaling do not require model API calls.

A custom application that independently sends prompts to OpenAI would be a separate optional integration, requiring explicit owner choice, credentials, cost controls, and privacy review.

## ADR-007 — Conversation integration remains unresolved

**Status:** Open.

Do not assume that the official ChatGPT web application can be embedded in an iframe or Tauri webview with supported authentication and automation. Investigate supported integration options. A companion console alongside the normal ChatGPT browser session is an acceptable fallback if it preserves a reliable workflow.

## ADR-008 — Human approval is enforced locally and bound to exact content

**Status:** Accepted design constraint.

The UI presents an operation; the local policy/bridge independently validates it. Approval is a one-time authorization for one immutable proposal digest, target, and operation. Any content change, replay, expiry, or validation failure invalidates the approval. No hidden continuation or automatic retry.

## ADR-009 — First prototype is review-only

**Status:** Accepted staged approach.

The first prototype may display synthetic proposals, show exact commands and risk, and communicate with a local host. It must not execute shell commands. Execution is a later stage requiring a threat model, policy, tests, and explicit owner approval.

## Open decisions

- Tauri native backend or Firefox Native Messaging host?
- Should the first UI run inside a Tauri webview, a normal browser tab, or both?
- What is the smallest stable JSON proposal schema?
- Which read-only journal metadata can be exposed safely?
- How will the local host identify the enrolled journaled terminal session?
- What exact command classes, if any, will ever be permitted?
- What supported route, if any, can integrate the user's ChatGPT conversation without a separate API client?
- What is the recovery behavior if the UI, bridge, terminal, or journal fails independently?
