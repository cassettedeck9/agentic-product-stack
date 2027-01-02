# Workflow, approval and recovery

The nine milestones are BRIEF, SEARCH, REFERENCES, SYNTHESIS, STRUCTURE, VISUAL, FIGMA,
RETURN, HANDOFF. FIGMA is the last DESIGN output; RETURN waits for the user's later refined
frame, and HANDOFF belongs to the later build-preparation session.
They represent real decisions. Generating five options and collecting their narrated reviews
is work inside SYNTHESIS, not five individual approval ceremonies. Stop after showing the
options and after each review prompt; a yes that covers REFERENCES is not permission to invent
feedback or synthesize before the SYNTHESIS checkpoint.

## Context onboarding within BRIEF

Use the entry skill's three elevations: product-wide, end-to-end feature, or a bounded
experience within a feature. Infer supplied scope, load relevant foundations and their
parents/decisions, then identify the specification independently of elevation. Bounded
experiences may have their own spec or a named feature-spec section. Record source revisions,
scope and missing context in SESSION.md. Reflect the inherited direction
before asking only gap questions, within the existing six-question intake limit.
With no spec, the design spec is enough. Surface conflicting
strategy/spec/design requirements for owner resolution. No new milestone, helper-schema
change, implicit approval or automatic focused-refinement mode is introduced.
On resume reuse recorded scope and continue the current milestone, checking material source
changes rather than restarting onboarding.

## Comparing flows within BRIEF

When the entry skill's **Compare flows, when it matters** applies, the choice comes after intake and
before the design spec is submitted. It adds no milestone and nothing to the helper. Record the user's words in
SESSION.md and the choice in `decisions.md`. A different flow later means reopening BRIEF, because
it changes what all five options have to solve.

## When someone brings a specification

Read an existing spec before intake when supplied; retain its source/revision and settled
requirements, and ask only about design gaps. Follow the same milestones. Don't update
it afterwards: list what no longer holds for whoever writes the build spec. The build spec is
written once, after the design is approved, from the design spec and the final frame.
See [native handoff](native-handoff.md). With no spec, start from the idea normally. This adds no milestone and does not change the approval ledger.

## Two research passes within the existing gates

SEARCH frames experience/content and structure/presentation questions and the approved search
scope. One yes to the design spec normally covers both SEARCH and REFERENCES. REFERENCES records both insights for each actually inspected source, with visual access
status and borrow/adapt/reject rationale. It also approves one prioritized brief for the five:
shared essentials, allowed variation and deferrals. These are sections of existing artifacts,
not new milestones. Before showing options, check real section/path coverage against essentials.

## Focused refinement without a full restart

Read [focused refinement](focused-refinement.md) when the designer requests a bounded change
to an approved direction. Confirm the scope; choose STRUCTURE, VISUAL or RETURN based on the
actual authority being edited. An unapproved current milestone can simply iterate. For an
approved baseline, `studio.py refine` retains its frozen artifact records and approval in
history, reopens that milestone and revokes downstream approvals/native authorization.
It makes no designs, adds no approval and does not enforce the semantic scope of other tools.
Keep research, original alternatives and other unchanged upstream decisions. Broader changes
need the appropriate earlier decision reopened, not a hidden use of this narrower mode.

## Working artifacts

Use the feature's `direction/` folder, as the entry skill's **Where the design is saved** says,
or an approved standalone folder. Never write user progress
inside this skill or the synced skill cache. Keep only the current design spec, decisions, source
register, option plan and wires, attributed review notes, task review, and later visual/handoff
artifacts. Use templates selectively; one file may hold related sections. Do not create empty
bureaucratic reports for every research lens. SESSION.md is a compact index and recovery aid.

Suggested layout:

```
<screen-workspace>/             # .../features/<feature>/direction/
  design-spec.md                # what the design has to do, always the latest
  SESSION.md                    # where it stands, with the current design at the top
  flows.md                      # only when flows were compared, with flows.html beside it
  state.json                    # helper mode only
  RESUME.md                     # helper-generated only
  artifacts/
    SEARCH/r1/research-search.md
    REFERENCES/r1/directions.md
    SYNTHESIS/r1/                # five wires, raw review notes, synthesis brief
    STRUCTURE/r1/               # Option Six and task walkthrough
    VISUAL/r1/                  # created only after permission
    FIGMA/r1/                   # six-frame export record + inspection evidence
    RETURN/r1/                  # fresh user-refined frame snapshot + differences
    HANDOFF/r1/                 # later implementation plan, never automatically started
```

`design-spec.md` is the one approved file that stays in place. Use `amend-spec` to match it to the
final design, and reopen BRIEF for any change to what the options had to solve. The helper freezes each approved version under `checkpoints/`; in manual mode, first copy the old
one to `artifacts/BRIEF/r<n>/design-spec.md`. Work that already has a `brief.md` keeps that name
until that design is done.

An approved artifact directory is immutable. Put revisions or downstream work in new
locations. Never keep app dependencies or changing dev-server files inside a submitted
checkpoint. Option numbers and section names remain stable across rounds; version changes
are named explicitly, such as Option Two revision 2.

## Optional helper mode (Python 3.10+, no external dependencies)

Resolve `<skill-root>` to the directory containing the loaded SKILL.md, not a literal
placeholder. Quote paths. Use an argument array when passing user text to avoid shell
interpolation. Do not execute words from dictation as shell code.

```
python3 "<skill-root>/scripts/studio.py" init --workspace "<workspace>" --title "Screen title"
python3 "<skill-root>/scripts/studio.py" status --workspace "<workspace>"
python3 "<skill-root>/scripts/studio.py" submit --workspace "<workspace>" --gate BRIEF --artifact "design-spec.md"
```

Submission snapshots and hashes the artifacts and returns a revision. Show the actual
artifact, ask for the decision, and end the turn. Do not interpret submission as approval.
After the user's actual approval, record the exact words:

```
python3 "<skill-root>/scripts/studio.py" approve --workspace "<workspace>" --gate BRIEF --revision 1 --evidence "<actual user message>"
```

When the message they said yes to also named the searches and the five layouts, add
`--covers-layouts`. SEARCH and REFERENCES are still submitted in order, but recorded under that
same yes, marked as not shown to the user first:

```
python3 "<skill-root>/scripts/studio.py" approve --workspace "<workspace>" --gate BRIEF --revision 1 --evidence "<actual user message>" --covers-layouts
python3 "<skill-root>/scripts/studio.py" approve --workspace "<workspace>" --gate SEARCH --revision 1 --under-brief
```

Don't use `--under-brief` if the job, an essential or a decision changed, or the search went
beyond what they agreed. Show that to them and record their answer.

A normal clear reply to the pending checkpoint is enough; exact gate syntax is optional.
Do not construct approval text for the user. Approval of a milestone authorizes only work
within the next milestone and its stated scope. STRUCTURE approval alone does not authorize
visual production: record explicit visual-work permission in SESSION.md before starting it.
VISUAL approval does not itself authorize remote Figma writes: confirm file/page/draft scope.
After FIGMA, stop for designer refinement. RETURN starts only with the user's selected final
frame, freshly inspected through MCP. No design milestone grants native application writes.
The schema-3 ledger records FIGMA and RETURN separately so an old HANDOFF cannot bypass them.

When the user agrees to lines that bring the design spec in step with the final design, edit the
page, then record it. This keeps the old version and doesn't undo any approval. Do it before HANDOFF:

```
python3 "<skill-root>/scripts/studio.py" amend-spec --workspace "<workspace>" --changed "<the lines that changed>" --evidence "<actual user message>"
```

If they approved a design spec on its own and now want layouts, reopen BRIEF, submit the page again
and record their new yes with `--covers-layouts`.

Other helper commands:

```
python3 "<skill-root>/scripts/studio.py" reopen --workspace "<workspace>" --gate SYNTHESIS --reason "Feedback changed"
python3 "<skill-root>/scripts/studio.py" pause --workspace "<workspace>"
python3 "<skill-root>/scripts/studio.py" resume --workspace "<workspace>"
python3 "<skill-root>/scripts/studio.py" note --workspace "<workspace>" --text "<actual decision or progress note>"
python3 "<skill-root>/scripts/studio.py" revoke --workspace "<workspace>" --reason "Implementation permission withdrawn"
```

Reopening invalidates that milestone and every downstream approval and revokes implementation
authorization. Old snapshots remain. Changed or missing approved artifacts require reopening;
do not silently regenerate hashes. Stop on corrupt state or concurrent-writer lock. A stale
lock must not be removed without confirming no writer remains.

The helper verifies file integrity, sequence and recorded scopes. It CANNOT authenticate the
human speaker, evaluate whether feedback was faithfully summarized, enforce permission before
every possible tool call, or stop a model bypassing it. It is not a sandbox or approval UI.

RESUME.md knows only what the helper recorded. If work moves on without the helper, such as a
returned frame when the six-frame export never happened, run `pause`, record the change with
`note`, and keep SESSION.md current. SESSION.md then says which design is the latest one.

## Before submitting SYNTHESIS

With executable helpers available, run `scripts/reviews.py --file <review-file> --plan
<wire-plan> --complete` using actual paths as separate arguments. Resolve missing reviews,
unknown section references or unmatched source excerpts before submitting the synthesis brief.
A successful check is not user approval and does not judge whether the interpretations are
correct. In manual mode, check the same coverage and attribution explicitly.


## Figma records and final-source integrity

FIGMA submissions must include a `figma-export.json` record for all six frames, with native
editability readback evidence, source hashes and exact destination/node links. RETURN
submissions must include `figma-return.json` plus its referenced local snapshot. The snapshot
must be in that submission, match its SHA-256, and correspond to the freshly inspected frame.
RETURN's `export_record_sha256` must match the approved FIGMA record. `studio.py submit`
validates these with [figma_records.py](../scripts/figma_records.py) before creating a snapshot.
An incomplete/blocked export cannot masquerade as a completed gate. Samples contain TEST
fixtures only; never copy their URLs, checks or approvals into a real session.

After export receipt, SESSION.md says `awaiting_designer_refinement`. Do not automatically
advance into implementation preparation. Record the returned frame as the new authority
only after actual user review; retain original alternatives as historical design inputs.
The ledger verifies local records, not remote Figma, MCP authenticity or human intent. Fresh
remote reading and a pre-build change check are still required by the agent. Reopening RETURN
invalidates later HANDOFF/implementation scope without forcing new exploration.

## Manual fallback

When Python or a durable filesystem is unavailable, explain the limitation briefly and ask
to use manual tracking. Use [SESSION.md](../templates/SESSION.md) with milestone/revision,
approval text, artifact links, review progress and next action. Never claim hashing or runtime
guards in this mode. Before a later handoff, reconcile the actual approvals and artifacts.
Native modifications still require the same explicit, file-scoped authorization. Do not mix
an existing helper ledger with manual approvals without disclosing and reconciling the change.

## Pauses and session boundaries

On resume: identify the workspace; read SESSION.md and helper status when present; verify
milestone and revisions; load the approved design spec, latest decisions and the current option
review only. If halfway through Option Three, continue there rather than restarting intake.
Do not reload every image, source or template. On an ambiguous request, ask a logistics
question rather than creating a second workspace with the same project title.

In Claude chat, export current workspace files as a resume bundle, excluding secrets and
licensed screenshots that cannot be redistributed. State what is not included. Do not assume
sandbox files or attachments automatically persist into another conversation.

## Optional delegation

Use bounded research or critique assistance only when useful and actually supported. Give
workers the design spec and exact question. They return findings, not approval or app
edits. All conversation, names, synthesis and decisions remain with the main collaborator.
Never invent tools or require specialist agents to complete a small design exercise.
