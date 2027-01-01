# Handoff quality gates

A package is not ready just because it includes a polished Markdown description. Review these checks before asking an engineering agent to write a technical spec.

## Gate A: identity and approval

- Final approved **version** is named; no intermediate design is presented as final.
- Known disagreements about the design are resolved or marked `REVIEW_REQUIRED`.
- Approval claim has actual evidence; reviewer enthusiasm or assistant score is not authorization to freeze.

## Gate B: evidence and provenance

- `MANIFEST.json` lists each required artifact with relative path, `role`, `required`, `status`, and optional SHA-256.
- Every `status: present` file exists and, when hash is supplied, matches the hash.
- Referenced external files are accessible and explicitly linked; unsupported links are not represented as included files.
- Final renders, competing options, and inspiration references are labeled differently.
- No fabricated source code, screenshot, or screenshot of a different version is passed off as the approved artifact.

## Gate C: product semantics

- Goals and primary user questions are explicit.
- Approved decisions, reasons, alternatives, and non-goals are documented.
- Each screen/state is traceable to a visible artifact or an explicitly stated product decision.
- All tap, toggle, chart, date, filtering, and drilldown behaviors are defined or marked open.
- Accessibility and target devices are included where relevant.

## Gate D: data and trustworthy behavior

- Every user-facing metric has a definition, included/excluded rules, scope, source, freshness, coverage, and missing-data behavior.
- Demo values never get represented as live values; predictive, planned, pending, posted, scheduled, and reported are distinct.
- Historical snapshots are not invented or interpolated as observed facts.
- Credit-card balances are not equated with interest-bearing debt unless data proves that.
- See `data-integrity.md` for finance-specific checks.

## Gate E: transferability and implementation

- Receiver can understand the package without chat access.
- Source prototype is a fidelity reference, not necessarily the target runtime.
- Target repo's architecture and installed skills must be inspected, not assumed.
- Engineering questions stay questions, not pre-solved technical requirements.
- Kickoff prompt requests a spec review gate and small vertical tickets where appropriate.

## Outcomes

- `READY_FOR_SPEC`: A–E passed; assets verified; no material contradictory intent.
- `BLOCKED_ASSETS`: Required approved prototype/design evidence or essential render is missing or mismatched. Deliver partial package and exact recovery instructions; **do not trigger `/to-spec` yet**.
- `REVIEW_REQUIRED`: Design approval, key behavior, or material interpretation is unresolved. Deliver a draft and decision list; **do not imply approved implementation**.

Run the script for file checks and perform manual gates in addition. A green script result is not proof of quality or authorization.
