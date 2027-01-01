# {{FEATURE_NAME}} — Design Handoff {{VERSION}}

**Status:** {{READY_FOR_SPEC | BLOCKED_ASSETS | REVIEW_REQUIRED}}  
**Design approval:** {{approved by user / pending / unknown}}  
**Prepared on:** {{YYYY-MM-DD}}  
**Build target:** {{repo and app stack, if known}}  
**Final source:** {{relative link to approved prototype/design file}}  
**Final renders:** {{links to final-version renders; distinguish inspiration}}  

> **Authority:** Approved final prototype and final-version renders define visual/interaction fidelity; this document defines approved product intent and data semantics; the implementation repository defines architecture. Document conflicts and request review, do not silently reinterpret the feature.
>
> **Evidence limits:** {{what was verified, what was inferred, what is missing}}

## 1. Outcome and user problem

- User / context:
- Primary JTBD:
- Questions the user should answer:
- Explicitly out of scope:

## 2. Design intent and decisions

| ID | Decision | Rationale | Source/evidence | Don't reopen without |
|---|---|---|---|---|
| D-01 | | | | Product approval |

See `DECISION_LOG.md` for alternatives considered and revisions.

## 3. Experience map

| Screen / view | Purpose | Default state | Actions / navigation | Linked reference |
|---|---|---|---|---|
| | | | | |

## 4. Interaction contracts

Specify behavior for: navigation; filter scope; timeframe/date handling; selected point/day/month; drilldown/back behavior; edit/confirmation; state persistence; drawers/overlays; keyboard/touch/accessibility.

| ID | Trigger | Visible result | Data/scope behavior | Error or empty fallback | Evidence |
|---|---|---|---|---|---|
| I-01 | | | | | |

## 5. UI and accessibility constraints

- Hierarchy and viewport composition:
- Type, color, spacing, elevation and component conventions:
- Mobile/tablet/desktop handling:
- Contrast, labels, focus/touch targets, screen reader and reduced motion:
- Differences between inspiration screenshots and approved final UI:

## 6. Data contract and truthfulness

For **each metric** use the following table. Omit unneeded financial columns only when genuinely irrelevant.

| Metric | Definition/formula | Source | Scope | Freshness / coverage | Included / excluded | Missing-data behavior | Drilldown |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

- Demo/synthetic data provenance:
- Real-time vs posted vs pending vs planned distinctions:
- Timezone, date boundaries and period comparison rules:
- Whether historical snapshots can truly be reconstructed:

## 7. Edge-state matrix

| Case | Expected user-visible behavior | Not allowed |
|---|---|---|
| No accounts | | |
| Partial records | | |
| Sync stale | | |
| Provider field absent | | |
| Empty result / zero value | | |
| Calculation mismatch | | |

## 8. Acceptance criteria and evidence

Each criterion must state an observable result, conditions and a verification method. Link back to decisions/interactions/screens. Avoid appearance-only assertions with no screenshot or test anchor.

| AC | Given / when / then | Reference | Verification | Status |
|---|---|---|---|---|
| AC-01 | | | Manual/native screenshot or automated test | Not tested |

## 9. Open engineering questions

Questions to resolve by inspecting the real repository, providers and test data. Do **not** treat these as permission to change the approved experience.

1. {{question}}

## 10. Delivery requirements

- Implement as {{target platform}} using current app architecture; do not embed HTML solely because the prototype is HTML.
- Preserve approved behavior; propose changes as explicit design exceptions.
- Verify real-data coverage and no production demo leakage.
- Capture implementation screenshots and test evidence against `reference/`.
- Follow `CLAUDE_CODE_KICKOFF.md`, first reviewing `/to-spec`, then `/to-tickets` if appropriate.

## 11. Handoff readiness

- Manifest validation: {{passed/blocked}}
- Manual fidelity review: {{passed/not yet performed}}
- Unresolved blockers: {{specific paths/unknowns}}
