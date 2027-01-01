# {{FEATURE_NAME}} — Claude Code Kickoff

Run from the target repository **after** checking `MANIFEST.json` and ensuring it reports `READY_FOR_SPEC`.

## Phase 1: specification (paste into Claude Code)

```text
We are implementing an APPROVED design. This package is the design contract, not an invitation to redesign the feature.

Read these files in full:
- {{RELATIVE_PACKAGE_PATH}}/DESIGN_HANDOFF.md
- {{RELATIVE_PACKAGE_PATH}}/DECISION_LOG.md
- {{RELATIVE_PACKAGE_PATH}}/MANIFEST.json
- {{RELATIVE_PACKAGE_PATH}}/prototype/ (the approved source, if present)
- {{RELATIVE_PACKAGE_PATH}}/reference/ (approved final renders, if present)

First, verify required handoff assets are actually available; if missing, STOP and list the exact files needed. Distinguish screenshots of the approved design from inspiration references.

Then inspect the existing repository architecture, components, routes, data ingestion, integration permissions, historical coverage, data models, tests, and installed skills. Treat the repository as authority on current technical reality. Do not invent integrations or live data.

Preserve the approved UX and data semantics. Compare the handoff's decisions and acceptance criteria with what can be supported. Report conflicts and propose the smallest truthful fallback or explicit design exception, for product approval.

If the work spans multiple coding sessions and the repository has Matt Pocock's /to-spec installed, use its actual documented procedure to produce the implementation spec and agreed test seams. Otherwise follow the repository's existing planning workflow. Do not re-run product discovery or overwrite approved design decisions.

STOP after drafting the implementation spec and present:
1) a design-to-spec traceability summary;
2) technical gaps, uncertainties, and proposed exceptions;
3) data integrity and incomplete-data safeguards;
4) a list of acceptance criteria and verification evidence.

Do not implement before I review the spec.
```

## Phase 2: tickets (after spec approval)

```text
The implementation spec is approved, including explicitly recorded exceptions. Use /to-tickets if installed and appropriate. Follow the actual skill instructions. Break work into independently verifiable vertical slices, each tracing a complete user behavior across UI, data, services and tests. State blocking dependencies and acceptance criteria. STOP for my review before implementing.
```

## Phase 3: build / review (after ticket approval)

```text
Implement the approved tickets. Preserve design traceability. For each UI ticket, capture native screenshots and compare with approved renders; for data tickets, exercise real and incomplete coverage states. Record deliberate UX exceptions with approval. Do not claim parity on styling, interactions, or calculations without evidence. Return a concise implementation and discrepancy report for product-design review.
```
