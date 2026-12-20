# Akasha Scope and Execution Charter

**Status:** Owner-authorized exception proposed for review in this branch  
**Authorization date:** 2026-12-20  
**Authority:** The human owner explicitly authorized Akasha preparation and implementation as a bounded exception to the active World Seed factory freeze.  
**Governing boundary:** The World Seed factory acceptance trial remains active and unchanged.

## 1. Purpose

Prepare and build Akasha as an open-ended, evidence-centered discovery environment. Its purpose is not to optimize for a predetermined answer, score, topic list, or fixed ontology. It should make it easier to notice, investigate, connect, compare, and revisit things that may be worth discovering—including possibilities not anticipated when the system was designed.

The preparation effort covers the whole ecosystem Akasha may need: software, APIs, scientific and cultural data sources, archives, libraries, protocols, integration interfaces, storage, models, reusable code, test fixtures, and operational practices. The future workstation is one execution environment for this ecosystem, not the project itself.

## 2. Explicit scope exception

The owner authorizes Akasha preparation and implementation to proceed while the World Seed factory acceptance trial continues.

This exception permits:
- research and prior-art investigation;
- inventories and evidence-backed comparisons of software, services, APIs, datasets, archives, standards, protocols, models, and libraries;
- architecture and interface experiments that preserve uncertainty and avoid premature ontology;
- independent Akasha code, adapters, connectors, parsers, metadata models, provenance tools, indexing experiments, analysis components, and test harnesses;
- small, lawfully accessible sample datasets and synthetic fixtures;
- local development and testing on available hardware, including Bucky, where practical;
- a dedicated Akasha project lane with its own mission, records, tests, and reviewable changes.

This exception does **not**:
- change, weaken, delay, or replace the World Seed factory acceptance trial;
- authorize unrelated World Seed factory features, redesign, or cleanup;
- make Akasha a required dependency of the factory or vice versa;
- authorize merging pull requests, deleting or resetting repositories, changing security settings, or other separately gated consequential actions;
- authorize hardware purchases, subscriptions, paid cloud commitments, or spending;
- authorize bypassing access controls, paywalls, embargoes, licenses, data-use agreements, privacy protections, or platform terms;
- authorize collecting sensitive personal or controlled data without a separately established lawful basis and safeguards.

## 3. Separation from World Seed

World Seed remains the portable factory and operating machinery. Akasha is a mission-specific project and must own its own project canon, architecture, implementation, tests, data rules, and roadmap.

The Akasha lane must not modify the factory acceptance criteria or become entangled with the factory's disposable acceptance fixture. Shared machinery may be proposed for reuse only after its value and interface are demonstrated; integration into World Seed is outside this exception unless separately authorized.

The existing Akasha research-preparation documents may remain in this World Seed branch as the planning record for this authorized exception. Implementation should move into a dedicated project repository or other explicitly isolated project boundary before substantial code accumulates. Do not create hidden coupling by treating a documentation folder as a runtime project.

## 4. Discovery principles

- No lens owns the truth. Multiple investigative lenses may inspect the same phenomenon.
- Preserve evidence, inference, hypothesis, uncertainty, disagreement, and negative results as distinct things.
- Do not average away disagreement. Investigate what assumptions, methods, samples, or instruments explain it.
- Connect domains, investigative methods, evidence types, and findings; search for both convergent and complementary observations.
- Prefer falsifiable hypotheses and small informative tests over attractive narratives.
- Keep provenance attached to sources and derived results: custodian, stable identifier, version, retrieval date, query, license/access state, checksum, transformations, environment, and limitations.
- Treat indexes and caches as rebuildable unless evidence shows that they contain unique work.
- Preserve the ability to change the ontology, architecture, and direction when evidence warrants it.

## 5. Resource and access constraints

- Prefer free/open-source software and legitimate free-access sources; distinguish software licensing, data licensing, and access price.
- No subscription or required paid cloud service is part of the baseline.
- Use documented APIs and legitimate acquisition methods. Record quotas, authentication requirements, rate limits, terms, and costs.
- Keep credentials outside Git and ordinary project records, using approved local secret storage.
- Use synthetic or openly licensed samples for tests whenever possible.
- Record when a source is unavailable, incomplete, restricted, or only discoverable through metadata.
- The eventual workstation remains subject to the hard US $10,000 total landed-cost ceiling recorded in the hardware planning documents. This is not purchase authorization.

## 6. Initial work sequence

1. Establish the project boundary and inspect existing Akasha prior art before writing implementation code.
2. Convert the preparation inventories into a source-backed catalog with status, evidence date, access route, license, API/protocol, format, limitations, and next verification action.
3. Define minimal portable contracts for source records, observations, evidence, hypotheses, methods, provenance, and derived artifacts—without pretending these are Akasha's final ontology.
4. Build one thin vertical experiment: discover a legitimate source, retrieve a small sample, preserve its provenance and checksum, parse or normalize it, run one reproducible analysis, and record both result and limitations.
5. Add synthetic and negative tests for unavailable sources, malformed metadata, rate limits, changed schemas, duplicate records, license restrictions, and interrupted retrieval.
6. Reassess architecture from observed use. Expand only where experiments demonstrate value.

## 7. Evidence and acceptance

A catalog entry is not a verified working integration. A successful download is not a reproducible analysis. A passing unit test is not proof that a discovery method is useful.

For each component, report separately:
- proposed;
- researched;
- implemented;
- tested;
- verified against a real permitted source;
- demonstrated useful in an investigation.

Retain exact test commands, versions, fixtures, expected outcomes, failures, and limitations. Do not claim a connector or workflow works until its behavior has been exercised.

## 8. Approval boundaries

The owner has authorized the bounded Akasha exception described here. The steward may make ordinary reversible technical decisions within it and must preserve the owner's approval gate for consequential actions. Any material expansion beyond the stated resource, privacy, access, repository, or factory boundaries requires a new explicit decision.

**The factory trial continues. Akasha proceeds in parallel, independently, and without changing the factory's finish line.**
