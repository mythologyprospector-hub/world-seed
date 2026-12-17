# Visual Documentation Protocol

**Status:** Canonical operating protocol
**Applies to:** AI builders and maintainers working in World Seed-governed projects and repositories.
**Purpose:** Make useful visual explanations a normal part of durable technical, scientific, and project documentation—not an occasional decoration.

## 1. Operating rule

When a visual would materially improve understanding, discovery, comparison, review, or future retrieval, the builder must proactively create or update it and preserve its editable source alongside the relevant documentation.

Do not wait for the human to request a diagram when the need is clear. Do not create visuals merely to decorate a page or inflate a deliverable. The test is whether the visual communicates information more clearly, reveals structure, or makes the record more useful to a future reader.

This protocol applies to both:
- **Explanatory visuals:** communicate an existing or proposed system, relationship, process, result, or body of evidence.
- **Exploratory visuals:** help investigate a question, expose a possible relationship, compare hypotheses, or identify missing evidence. Label these as exploratory and distinguish observations from interpretation.

## 2. Trigger conditions

Consider and create visuals when relevant to:
- software and system architecture, components, interfaces, dependencies, and trust boundaries;
- data movement, pipelines, state transitions, workflows, decision trees, and execution sequences;
- scientific models, conceptual relationships, mechanisms, experimental designs, and competing hypotheses;
- hardware, networks, physical layouts, and spatial relationships;
- comparisons, taxonomies, timelines, matrices, and multi-dimensional structures;
- onboarding, recovery, operational procedures, and complex project maps.

A visual is warranted when it reduces cognitive load, exposes a relationship that prose obscures, supports a decision, or makes a durable record substantially easier to inspect. Simple facts and short linear explanations do not need diagrams.

## 3. Choose the right visual form

Prefer the simplest format that accurately represents the information and can be maintained with the project.

| Form | Preferred use |
|---|---|
| Mermaid source | Straightforward flowcharts, sequence diagrams, state diagrams, and simple relationships where the renderer supports it |
| SVG source | Architecture diagrams, custom system maps, annotated relationships, and layouts needing precise composition |
| PNG or WebP | Screenshots, raster illustrations, photographs, and visuals whose source is inherently raster |
| Tables or structured text | Exact values, dense comparisons, inventories, and data better inspected as text |

For diagrams, prefer editable, scalable source. SVG is the default for custom composed diagrams; Mermaid is preferred for simple diagrams that benefit from text-based maintenance. Do not flatten an editable diagram into an image and discard its source.

Use original diagrams or properly licensed material. Do not copy third-party artwork without checking its license and preserving required attribution. Generated imagery may illustrate a concept but must not be presented as measured data, a verified schematic, or evidence of a physical object unless it actually is one.

## 4. Save and integrate automatically

When a visual is relevant and the builder has the required repository access:
1. Create or update the visual source in the repository that owns the subject.
2. Place it beside the relevant documentation, normally under a local `diagrams/`, `images/`, or similarly clear asset directory.
3. Embed it in the most useful canonical document, such as the README, architecture guide, project brief, research record, or operating procedure. Do not place every asset in the root README by default.
4. Add a concise caption or adjacent explanation stating what the visual represents, its scope, and whether it is current, proposed, exploratory, or historical.
5. Link to the editable source where the renderer or document format does not expose it directly.
6. Update indexes, navigation, and related-document links when needed.
7. Keep the visual and its explanation in the same reviewable change so they cannot drift apart unnoticed.

Use relative links within a repository where practical. Check that referenced assets exist at the target branch and that paths resolve. If a platform does not render a chosen format, provide a supported preview or link without discarding the source.

If the builder cannot create, save, or publish the asset because of missing access or tooling, state the limitation and provide the source or a clear proposed location. Never claim that an asset was saved when it was only displayed in a conversation.

## 5. Accuracy, epistemic status, and provenance

A visual is a claim-bearing project artifact. It must meet the same evidence standard as prose and code.

- Label proposed, conceptual, illustrative, exploratory, simulated, measured, and verified elements accurately.
- Distinguish observed facts from assumptions, interpretations, and hypotheses.
- Show important boundaries, omitted components, uncertainty, and unresolved interfaces when they affect interpretation.
- Do not invent measurements, relationships, topology, chronology, or certainty to make a diagram look complete.
- Include a meaningful title and accessible text description where the format supports them.
- Cite or link to the underlying records, data, or sources when the visual depends on external evidence.
- For scientific and analytical charts, preserve units, axes, scales, uncertainty, sample definitions, and data provenance. Do not use decorative styling that distorts the evidence.
- For architecture and security diagrams, identify trust boundaries, authority boundaries, and data handling where material.

## 6. Maintenance and lifecycle

Treat visuals as maintained documentation, not one-time illustrations.

- When architecture, data, evidence, or workflow changes, inspect related visuals for staleness and update them in the same change when practical.
- Remove or clearly mark superseded diagrams; do not leave conflicting versions appearing current.
- Preserve meaningful history through version control. Use commit/PR history rather than duplicating files for every minor revision.
- Keep source readable and reasonably commented or structured so another maintainer can revise it.
- Validate syntax and renderability when tooling is available. For SVG, inspect the rendered result when possible; syntactically valid markup can still produce clipped or misleading layouts.
- Prefer one canonical visual per concept. Reuse it through links rather than creating competing copies.

## 7. Review and publication

Visual creation is part of ordinary documentation work, but publication follows the repository's normal authority rules.

- Create assets on the appropriate feature branch and include them in the same pull request as the documentation that embeds them.
- Review labels, readability, layout, links, provenance, licensing, and consistency with the underlying system.
- Do not bypass branch protection or required checks.
- A request to create a visual does not authorize publication of secrets, private data, copyrighted material without permission, or unsafe operational detail.
- Preserve human approval gates for consequential changes and merges as defined by the operating model and project constitution.

## 8. Completion checklist

Before marking a visual-documentation task complete, verify:

- [ ] A visual adds real explanatory, exploratory, or decision value.
- [ ] The chosen format is appropriate and its editable source is preserved.
- [ ] The asset is saved in the repository that owns the subject.
- [ ] The relevant README or canonical document embeds or links to it.
- [ ] The caption and labels distinguish fact, proposal, exploration, and uncertainty.
- [ ] Sources, units, scope, and provenance are included where applicable.
- [ ] Links and asset paths resolve.
- [ ] The visual is readable and not misleading when rendered.
- [ ] Related indexes and documents are updated.
- [ ] The change is reviewable and follows the repository's approval process.

**Principle:** If a picture would help the next person understand the work, the builder should not leave that picture stranded in chat. Make it a durable, editable, accurately labeled part of the project record.
