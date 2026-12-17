# Operations Center — architecture and validation plan

**Status:** Proposed architecture. No runtime implementation is claimed.
**Design constraint:** The existing terminal and its privacy boundaries are assets to preserve.

## 1. Logical components

| Component | Responsibility | Must not become |
|---|---|---|
| Desktop shell | Window, panels, navigation, local app lifecycle | An implicit grant of shell authority |
| Conversation surface | Present the user's existing ChatGPT experience or another explicitly selected AI surface | An unofficial API client or UI scraper masquerading as supported integration |
| World Seed context | Supply operating rules, project pointers, and relevant durable records through authorized mechanisms | A promise that a URL alone grants private repository access |
| Proposal parser | Recognize a structured, explicitly marked operation proposal | A parser that treats arbitrary assistant prose as executable |
| Approval UI | Display exact content, purpose, target, working directory, effects, and risk | The sole enforcement point |
| Local policy/bridge | Validate request, caller, package identity, approval, allowlist, timeout, and output limits | An unrestricted remote shell |
| Terminal adapter | Route an approved operation to the existing journaled PTY or a separately managed process | A silent replacement for the operator's terminal |
| Evidence adapter | Return exit status and bounded output; link to local journal/handoff evidence | Automatic publication of raw terminal output |
| GitHub | Store reviewed design, source, decisions, and explicitly published evidence | A live execution authority |

## 2. Preferred candidate topology

Tauri is the current preferred desktop-shell candidate for investigation. Its web front end could render the panels while its native backend provides a controlled local interface. The Tauri backend should expose a small command API with explicit types and validation; the front end should not receive a generic shell-execution primitive.

The terminal adapter should initially be a separate, narrow component. This keeps the desktop shell replaceable and allows the same contract to be tested through a Firefox extension/native-messaging host if that proves simpler.

![Operations Center architecture](diagrams/operations-center-architecture.svg)

### Candidate bridge options

**Tauri native backend**
- Advantage: one packaged desktop application; native backend and web UI share a defined application boundary.
- Risk: careless shell-plugin configuration can expose broad process execution. Tauri's shell plugin supports scopes for programs and arguments, and dangerous capabilities are blocked by default until enabled; configuration still needs security review.
- Open question: can the existing journaled terminal be attached through a clean, tested interface without disrupting interactive behavior?

**Firefox WebExtension + Native Messaging**
- Advantage: Firefox provides a documented extension-to-native-host channel. The extension can exchange JSON messages with a local program over stdin/stdout; the host manifest restricts which extension IDs may connect.
- Risk: the content page cannot call native messaging directly; a background extension component must mediate. Installation and updates require native host registration.
- Open question: does this deliver a lower-friction and more maintainable result than Tauri on Bucky?

**Localhost WebSocket or HTTP bridge**
- Advantage: simple browser-neutral request/stream interface; useful for a prototype and potentially other local clients.
- Risk: localhost is not automatically a trust boundary. Origin validation, authentication, CSRF protections, binding only to loopback, request authorization, and lifecycle management are required.
- Open question: whether the browser's local-network and secure-context rules complicate the chosen deployment.

**Named pipes / FIFOs**
- Advantage: simple local inter-process transport and a direct expression of the user's pipe idea.
- Risk: ordinary browser JavaScript cannot open arbitrary local FIFOs. A native helper is still required, and FIFOs are less convenient for structured multi-client sessions and reconnection.
- Use: internal transport behind the local bridge, not the browser-facing interface.

## 3. Conversation integration is a separate problem

The terminal bridge and the AI conversation surface are independent design problems.

A Tauri webview can display web content, but that fact alone does not establish that the official ChatGPT application supports embedding, persistent authentication in an embedded webview, or programmatic control by another application. Do not assume that an iframe, DOM automation, cookie sharing, or UI scraping is supported or reliable.

Possible paths to investigate:
1. Keep ChatGPT in the user's normal browser and use a companion desktop console for local terminal, approvals, and evidence.
2. Use a Tauri shell with an external-browser handoff or a separately opened ChatGPT window.
3. Investigate whether an officially supported integration surface exists for the desired conversation workflow.
4. Only if the owner later chooses it, build a separate model-API client. This is a distinct product and billing path, not a requirement for local terminal integration.

A ChatGPT subscription and API usage are separate products/billing paths. The project must not silently introduce API spend. A direct model API integration would require explicit choice, credential handling, and cost controls.

## 4. Structured proposal contract

The initial proposal format should be data, not an arbitrary block of prose. A proposal should include:

- schema version;
- immutable proposal ID;
- issuer/source and conversation or task reference where available;
- human-readable purpose and expected outcome;
- target machine and project;
- working directory;
- operation identifier and arguments;
- exact command preview if a shell command is involved;
- declared effect class: read-only, bounded write, network, destructive, privileged, or unknown;
- timeout and output-size limits;
- creation time and expiry;
- content digest.

The local host validates the schema and policy before showing an approval request. The UI displays the canonical command and all material metadata. The human approves that exact digest. The host recomputes the digest immediately before execution and rejects any mismatch, expiry, replay, or policy violation.

Do not treat a Markdown code fence, natural-language instruction, issue comment, or arbitrary file as an executable package. A proposal transport can be a file, local message, or GitHub artifact, but transport is not authority.

## 5. Approval and execution state machine

![Human approval and evidence loop](diagrams/approval-execution-loop.svg)

Suggested states:

1. **Received** — request arrived; no action has been authorized.
2. **Validated** — schema, source, expiry, policy, target, and digest are valid.
3. **Presented** — the exact operation and risks are visible to the human.
4. **Approved** — an explicit human action is bound to the digest.
5. **Executing** — the local executor runs only that approved operation.
6. **Completed / Failed / Interrupted / Timed out** — actual process outcome is recorded.
7. **Evidence reviewed** — output is inspected for secrets and relevance.
8. **Published (optional)** — only a deliberately reviewed derivative is sent to an authorized private repository.

Every state transition should be recorded. No approval carries forward to a different proposal. A failed or interrupted operation does not trigger an automatic retry.

## 6. Security and privacy boundaries

### Threats to address

- malicious or compromised conversation content attempting to induce command execution;
- a forged or replayed proposal;
- content changed after the operator reviewed it;
- an extension or webview with broader permissions than intended;
- another local process attempting to call the bridge;
- accidental exposure of a local service to the network;
- command injection through arguments, paths, shell quoting, or environment variables;
- secrets appearing in stdout/stderr or journal records;
- excessive output, hung processes, or resource exhaustion;
- an interrupted bridge leaving a process running without a clear status;
- GitHub access or a changed repository artifact being mistaken for human approval.

### Required controls before any execution prototype

- Local host validates every request independently of the UI.
- Explicit caller authentication/registration; reject unknown origins or extension IDs.
- Bind any network listener to loopback only; authenticate each session and defend against cross-origin requests.
- Prefer named operations and typed arguments. Do not expose arbitrary shell strings as the default interface.
- If a shell command is eventually permitted, use a separate, explicit policy class with strict argument handling and no implicit privilege escalation.
- Approval is a one-time authorization for one exact content digest and one target.
- Recompute digest at execution time; reject changed, expired, replayed, or duplicate requests.
- Require fresh approval for each operation; no hidden command chains or unattended continuation.
- Enforce timeouts, output caps, cancellation, and clear process lifecycle tracking.
- Keep secrets out of proposals and GitHub. Treat output as sensitive until reviewed.
- Keep raw journals local. Only a bounded, reviewed derivative may be published through the existing explicit handoff mechanism.
- Fail closed on uncertainty, bridge failure, journal failure, malformed data, or missing approval.

## 7. Integration with the existing terminal journal

The existing World Seed terminal journal already provides two distinct capture modes:
- command-scoped journaling for explicitly wrapped commands;
- opt-in interactive PTY journaling for a whole enrolled shell session.

The interactive journal records local JSONL events and raw output. It is not a browser bridge and does not automatically publish its contents. World Seed See is a separate explicit snapshot mechanism. The reviewed handoff workflow prepares a bounded report, requires inspection and deliberate publication, and verifies the exact uploaded report by reading it back.

The first integration should be **read-only/review-only**:
- identify the active journaled terminal session;
- show journal health and session identity;
- display a proposed command without sending it;
- optionally provide a deliberate copy action;
- retrieve only explicitly selected, bounded output;
- do not change the journal format or auto-publish raw output.

Only after that passes should a separately reviewed execution prototype be considered.

## 8. Staged validation plan

| Stage | Demonstration | Acceptance evidence | Explicitly excluded |
|---|---|---|---|
| 0. Inventory | Inspect terminal launcher, journal schema, prompt/profile, handoff, World Seed See, GitHub pointers | Current-state map and tests/limitations | Any behavior change |
| 1. Transport spike | Exchange a harmless ping/version JSON message between desktop/extension and local host | Caller allowlist, malformed-message rejection, clean disconnect, no shell access | Process execution |
| 2. Review-only UI | Display a synthetic proposal and its digest | Exact rendering, reject/approve state recording; approval does not execute | Shell execution |
| 3. Journal read path | Retrieve a selected synthetic journal session or safe test output | Correct session identity, bounded output, no raw publication | Live arbitrary terminal access |
| 4. Controlled executor spike | Run one predeclared harmless operation in a disposable test workspace | Local enforcement, exact-digest approval, exit status, timeout, cancellation, journal evidence | General shell, privilege escalation, unattended chains |
| 5. Integration rehearsal | Complete the full propose → approve → execute → observe → review loop | Repeatable test report, failure-mode tests, privacy review, rollback | Production enablement |
| 6. Owner acceptance | Review architecture, threat model, usability, and residual risks | Explicit owner decision | Automatic rollout |

## 9. Exit criteria for a first useful version

A first useful version is not “the AI has a terminal.” It is a trustworthy, inspectable handoff system that can:
- show exactly what is proposed;
- show why, where, and with what expected effects;
- obtain a human approval tied to immutable content;
- execute only within a documented local policy;
- return actual exit status and bounded output;
- preserve local journal evidence;
- allow a human-reviewed derivative to be published;
- fail closed and recover cleanly.

No implementation should be described as accepted until those behaviors are demonstrated on the target machine.
