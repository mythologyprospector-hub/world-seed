# Jimmy's Operations Center

**Status:** Architecture proposal / reconnaissance record. Not an implementation.
**Origin:** World Seed issue #115.
**Owner intent:** A unified, low-friction workspace for ChatGPT, World Seed, GitHub, Codex or other implementation agents, and Bucky's existing journaled terminal—while preserving explicit human authority over local execution.

## The idea

Build a personal desktop workspace that brings the reasoning surface and the local work surface together. The AI should be able to propose a bounded operation, the operator should see and approve the exact operation, Bucky should execute it through a controlled local interface, and the result should return with enough provenance to understand and preserve what happened.

The operator remains the approval authority. The application is a cockpit and communications layer, not an autonomous machine operator.

## Current architectural direction

Tauri is the preferred desktop-shell candidate for further investigation, not a final technology decision. A Tauri application could provide a web-based interface with a native local backend. Firefox Native Messaging is the strongest alternative if keeping the existing Firefox browser as the primary interface proves preferable. A localhost WebSocket service is another viable bridge pattern.

The existing World Seed terminal journal is a valuable foundation and should be reused rather than replaced without evidence. Its interactive PTY journal is local-only; separate explicit mechanisms create bounded terminal snapshots or reviewed private handoffs. These are not currently live ChatGPT connections.

## Architecture at a glance

![Operations Center architecture](diagrams/operations-center-architecture.svg)

## Human-approved execution loop

![Human approval and evidence loop](diagrams/approval-execution-loop.svg)

## Trust boundaries

![Trust boundaries](diagrams/trust-boundaries.svg)

## Design principles

1. **Proposal is not permission.** AI output, a GitHub artifact, or a fetched command package never executes merely because it exists.
2. **Approval binds to exact content.** The approval record must identify the exact command package, including a digest; any edit invalidates the approval.
3. **Local enforcement.** The local bridge enforces policy and approval. A front-end button alone is not a security boundary.
4. **Least privilege.** Prefer named, narrowly scoped operations over an unrestricted shell API.
5. **Preserve the journal.** Reuse the existing PTY/journal and reviewed-handoff machinery where it fits. Do not conflate local raw journals, bounded snapshots, and deliberately published handoffs.
6. **Fail closed.** Missing, malformed, stale, modified, untrusted, or unverifiable requests are rejected.
7. **No secret leakage.** Raw terminal output may contain credentials or personal information. Local capture remains private by default; publication requires separate review.
8. **Portable interface, replaceable adapter.** Keep the UI and command-package contract independent of the workstation-specific execution adapter.
9. **No assumed API requirement.** Using the user's existing ChatGPT interface is distinct from building an application that independently calls a model API. The latter would require a separately authorized API integration and billing.
10. **Evidence over claims.** Mark every capability as proposed, implemented, tested, or verified.

## Current facts versus open questions

### Existing, documented capabilities

- World Seed has an opt-in interactive PTY terminal session that records output locally.
- The terminal journal records session lifecycle, output, timestamps, working-directory context, output byte count/hash, and shell exit status.
- Raw journals remain local by default.
- Separate tools can prepare bounded snapshots or reviewed private handoffs; publication is deliberate and has read-back verification.
- Issue #115 already specifies a human-approved command-inbox concept and a detailed set of execution safeguards.

### Not yet demonstrated

- A live connection from a ChatGPT conversation to a custom desktop interface.
- A supported way to embed or control the official ChatGPT web application inside Tauri.
- A local bridge that accepts proposed commands and attaches them to the existing journaled terminal.
- End-to-end correlation among proposal, exact approval, execution, output, and GitHub evidence.
- A secure, tested command policy and failure-recovery implementation.

## Scope and authorization

This document is design research only. It does not authorize:
- installing Tauri, a browser extension, or a local bridge;
- changing Bucky's terminal profile or journal behavior;
- enabling shell access for an AI;
- adding credentials, API keys, or new paid services;
- publishing raw terminal records;
- changing permissions, network exposure, or existing security controls.

The next permitted work is inspection and a review-only prototype proposal. Any implementation or permission expansion follows the normal owner approval and review process.

## Related records

- [World Seed issue #115 — Unified AI Operations Center](https://github.com/mythologyprospector-hub/world-seed/issues/115)
- [Durable Terminal Journal](../../TERMINAL_JOURNAL.md)
- [Interactive terminal session documentation](../TERMINAL_SESSION.md)
- [Interactive terminal handoff](../INTERACTIVE_TERMINAL_HANDOFF.md)
- [Reconnaissance and technology comparison](RECONNAISSANCE.md)
- [Architecture and staged validation plan](ARCHITECTURE.md)
- [Architecture decision record](DECISIONS.md)
