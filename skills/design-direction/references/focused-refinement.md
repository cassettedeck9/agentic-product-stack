# Focused refinement of an approved direction

Purpose: improve a bounded section or presentation issue without restarting a completed
exploration. This mode is optional and designer-directed. It adds no new main milestones.
It is not a way to skip unresolved problem framing, the five-option default, Figma return,
or application-write authorization.

## Recognize and agree scope

A request such as "This approved Accounts section feels repetitive; simplify it without
changing the grouping" is a candidate. Inspect the actual approved baseline and ask for
agreement to focused scope before making changes. Do not infer baseline approval from a
polished screenshot or infer narrowing permission from a vague "make it better."

Record a compact [refinement note](../templates/focused-refinement.md) in SESSION.md or an
artifact: baseline ID/revision and authority, named section(s), specific problem, success
check, fixed decisions, allowable changes and the user's actual permission. The user can
dictate freely. Ask one targeted open question only if needed; do not restart a six-question
intake or convert the conversation into a mandatory form.

Default to the full five-option workflow for a new page, a new customer outcome or an
unresolved overall structure. A significant structural rethink belongs at its original
decision gate. Explain scope drift before proposing a larger exploration; do not silently
run five alternatives or silently redesign unrelated sections.

## Work inside the correct existing milestone

| Baseline/change | Route |
|---|---|
| Current milestone not yet approved | Iterate there under the agreed scope; no false approval just to unlock this mode. |
| Approved rough Option Six, bounded improvement preserving the agreed direction | Reopen STRUCTURE; keep BRIEF/SEARCH/REFERENCES/SYNTHESIS and original five intact. Review only affected tasks before reapproval. |
| Approved visual design, structure unchanged | Reopen VISUAL. Do not reopen intake, research or five-option review. Preserve explicit visual-work permission or request it if absent. |
| Figma export delivered but no final frame returned yet | Treat the designer's selected frame as a candidate RETURN. Freshly inspect it; obtain exact design-write permission before any requested edit. Never overwrite human edits by syncing the old Sixth. |
| Accepted final Figma frame needs a small refinement | Reopen RETURN, invalidate HANDOFF/build scope, inspect the live frame afresh and preserve the previous snapshot. Scope design writes separately. |
| Customer outcome, essential requirements, domain behavior or organizing principle changes materially | Explain why bounded refinement no longer fits; agree which earlier gate to reopen. No automatic full reset. |

For an external approved design without matching Design Direction history, inspect it read-only
and ask to reconcile the missing context before writing. Do not fabricate six alternatives,
backfill approvals, or silently downgrade the all-six delivery requirement. If the user wants
standalone design-only refinement, explicitly agree that separate limited scope and track it
manually; do not call it a completed full Design Direction run or authorize a native build from
it. The normal build route still requires the agreed Figma-return and handoff approvals.

## Optional helper: preserve the approved baseline and revoke downstream authority

For an already-approved STRUCTURE, VISUAL or RETURN milestone, AFTER actual scope approval:

```
python3 "<skill-root>/scripts/studio.py" refine --workspace "<workspace>" --gate VISUAL --scope "<agreed named sections, problem, fixed decisions, allowed changes>" --evidence "<actual user permission>"
```

Use actual values, safely pass arguments, and respect tool permissions. This verifies local
integrity and the approved baseline, preserves its frozen record in the event history,
reopens the affected gate and invalidates downstream approvals and build authorization. It
makes NO changes to designs, remote Figma or app files. It does not assess whether proposed
changes are truly bounded, authenticate approval, or enforce scope on other tools.

For a still-open gate, use a normal `note` and a new artifact revision rather than `refine`.
Paused work stays stopped until the user resumes. Do not alter baseline snapshots. In manual
tracking record the same baseline, agreement and revocations without claiming runtime guards.

## Make one bounded improvement, then show it

Reuse the approved outcome, requirements, relevant reference decisions, stable section names,
scenario and fidelity. Review source notes already available. Research only a decision-changing
gap, with a bounded search scope agreed as part of this refinement; do not run broad Mobbin
searches merely because this mode was invoked. No new required tool or separate prototyping
service. Preserve an accessible before image/frame and the actual changed revision.

Present one proposed revision by default, a brief rationale, and its effect on the agreed
customer task. A second alternative is optional only when a meaningful unresolved choice
warrants it and the user agrees. Never automatically regenerate all five or make a seventh
concept. Call the result a new revision of its existing option/frame, retaining section names.

Accept long-form narrated feedback. Show the actual result, check affected tasks and essentials,
and request approval at the existing milestone. Permission to try a fix is NOT approval of
the resulting design. If a change breaks a fixed requirement, disclose it; get a scope decision
rather than hide the change or force it through.

## Continue without losing the Figma endpoint

Before the first export, keep the original five available and export all six actual designs
at their existing fidelity once ready. Refinement does not require polishing the alternatives.
If VISUAL/STRUCTURE changes after a previous export, preserve all old remote frames and manual
edits. Create a newly authorized revision in a draft/duplicate or other confirmed target;
reverify all six and create a fresh FIGMA receipt. Unchanged alternatives can be referenced
without creating duplicate copies; do not mutate a frozen old receipt to fake recertification.

After a final frame has been returned, a RETURN refinement stays on the user-selected authority:
it does not require re-exporting the historical alternatives. Inspect the exact revised frame
again, reconcile task effects, obtain new RETURN approval, refresh HANDOFF and request separate
build authorization. Source freshness, editability and destination checks remain unchanged.
