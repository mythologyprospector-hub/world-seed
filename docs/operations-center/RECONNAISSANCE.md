# Operations Center — reconnaissance record

**Research date:** 2026-12-17
**Status:** Initial desk research; no target-machine prototype has been run.
**Purpose:** Compare practical ways to connect a desktop/web interface to Bucky's existing local terminal while preserving a real human approval boundary.

## Findings

### 1. Tauri — preferred desktop-shell candidate

Tauri packages a web-based frontend with a native application backend. Its official shell plugin can spawn child processes, and its command scope can restrict which programs and arguments are permitted. Tauri documents that potentially dangerous plugin commands and scopes are blocked by default until enabled through capabilities.

Why it fits:
- A unified Linux desktop application is close to the intended experience.
- A native backend can expose a narrow typed interface to the frontend.
- The frontend can remain ordinary HTML/CSS/JavaScript.
- The local adapter can be separated from the visual shell.

Cautions:
- A broad shell permission would defeat the intended approval model.
- The shell plugin is not a security design by itself; capabilities, scope, caller validation, and backend policy still need review.
- Embedding the official ChatGPT website and retaining a supported authenticated session are separate unresolved questions.
- It is not yet known whether Tauri is easier than a Firefox extension for this operator's workflow.

Official references:
- [Tauri shell plugin](https://v2.tauri.app/plugin/shell/)
- [Tauri shell JavaScript API and command scopes](https://v2.tauri.app/reference/javascript/shell/)
- [Tauri process plugin permissions](https://v2.tauri.app/plugin/process/)

### 2. Firefox WebExtension + Native Messaging — strongest browser-native alternative

Mozilla's Native Messaging API lets an extension exchange JSON messages with a native application installed on the computer. The extension requests the nativeMessaging permission; the host manifest identifies the native program and allowlists extension IDs. The native application receives messages on stdin and sends responses on stdout. A background extension component mediates the connection; content scripts cannot call Native Messaging directly.

Why it fits:
- It is an established, documented browser-to-local-process channel.
- It avoids exposing a localhost TCP listener.
- Firefox can launch the host when the extension connects.
- The host can be a small Python program.

Cautions:
- Requires extension packaging/installation and a host manifest on the machine.
- The extension is a separate component from an ordinary webpage.
- The host must still implement its own command policy; Native Messaging is transport, not authorization.
- The user interface and local host have separate lifecycle and error handling.

Official references:
- [MDN: Native messaging](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/Native_messaging)
- [MDN: runtime.connectNative()](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/runtime/connectNative)

### 3. Localhost WebSocket or HTTP service — viable transport alternative

A local service can accept structured requests from a web interface and stream results back. WebSocket is attractive for long-lived, bidirectional status/output; HTTP is simpler for discrete requests.

Why it fits:
- Browser-neutral frontend.
- Straightforward to prototype.
- Can be reused by Tauri, Firefox, or another local client.

Cautions:
- A localhost listener is not automatically safe.
- Must bind only to loopback, validate Origin, authenticate clients, defend against CSRF/cross-origin access, constrain requests, and handle lifecycle/port conflicts.
- Browser local-network access and secure-context behavior must be tested in the chosen deployment.

This is a good fallback if the Tauri backend or Native Messaging host needs a stable local protocol, but it is not the default choice before a threat model.

### 4. Named pipes / FIFOs — useful internal plumbing, not browser access

A FIFO or Unix-domain socket can connect local processes without opening a TCP port. However, ordinary browser JavaScript cannot directly open arbitrary local named pipes. A native process still has to mediate. FIFOs are simple but less convenient than a framed JSON protocol for multiple clients, reconnection, and request correlation.

Use these as implementation details behind the bridge if useful, not as a way for a webpage to bypass browser security.

### 5. Puter.js — optional application/cloud services, not the local terminal bridge

Puter.js supports websites and Puter Apps. Puter Apps run in a web-based desktop environment and gain Puter-specific authentication, inter-app communication, and cloud filesystem integration. These are useful cloud/application capabilities, but they do not by themselves grant access to Bucky's local shell.

Puter.js can be included later if a concrete cloud service or deployment need appears. It is not required for the core local execution loop and may introduce an unnecessary external dependency.

Official references:
- [Puter.js supported platforms](https://docs.puter.com/supported-platforms/)
- [Puter.js getting started](https://docs.puter.com/getting-started/index)

### 6. WebUSB / Web Serial / WebHID — not the right solution for shell access

These browser APIs are designed for supported hardware/peripheral access. They do not grant a webpage general access to the host operating system, filesystem, or shell. They are not needed for the proposed terminal bridge.

## Comparative assessment

| Option | Local process access | Continuous output | Browser dependence | Main cost/risk | Current disposition |
|---|---|---|---|---|---|
| Tauri native backend | Yes, through explicit native commands | Yes, with designed event channel | Tauri/WebView runtime | Misconfigured native permissions | Preferred desktop-shell candidate |
| Firefox Native Messaging | Yes, via registered native host | Yes, connection-based messaging | Firefox extension APIs | Extension + host lifecycle | Strong alternative |
| Local WebSocket | Yes, through local service | Excellent | Browser networking | Local service attack surface | Viable fallback |
| HTTP localhost | Yes, through local service | Polling/SSE or request/response | Browser networking | Local service attack surface | Simple command API |
| Named pipe/FIFO | Local process only | Possible | Not directly browser-accessible | Native mediator still required | Internal option |
| Puter.js | Cloud services, not local shell | Cloud API-dependent | Puter/web platform | Extra platform dependency | Optional only |
| WebUSB/Web Serial/WebHID | Supported devices only | Device-dependent | Browser support/permissions | Wrong abstraction for shell | Not selected |

## ChatGPT and API billing distinction

The local terminal bridge does not require an OpenAI API key. A user can continue using the existing ChatGPT interface separately from the local execution application.

However, a custom application that independently sends prompts to OpenAI models would be an API client and would require API access and its own billing/credential controls. The ChatGPT website should not be assumed to be embeddable or programmatically controllable just because it can be opened in a webview. Officially supported integration paths must be checked before selecting a design.

Reference:
- [OpenAI API billing overview](https://help.openai.com/en/articles/8156019)

## Recommendation

1. Keep Tauri as the preferred desktop-shell candidate, not an irreversible selection.
2. Keep Firefox Native Messaging as the strongest alternative and compare it with a harmless transport spike.
3. Reuse the existing journaled terminal and handoff model; do not create a competing journal.
4. Do not use WebUSB as a shell bridge.
5. Do not add Puter.js unless a concrete cloud/platform requirement justifies it.
6. Treat ChatGPT conversation integration as a separate unresolved design problem.
7. Begin with read-only inventory and a review-only prototype. No shell execution until the threat model, approval binding, and local policy are tested.
