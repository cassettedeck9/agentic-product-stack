# Optional rough-wire document renderer

This replaces the v1 React gallery. It produces SVG box wires and an inert HTML overview/focus
page. There is no JavaScript, form, component picker, state toolbar, bank action, audio capture,
server, npm install or application build. Normal dictation stays in the Claude conversation.
Using a drawing tool instead is fine; do not let this renderer dictate the information architecture.

## Run from the skill directory

```
python3 scripts/render_wires.py --plan examples/linked-accounts-plan.json --validate-only
python3 scripts/render_wires.py --plan examples/linked-accounts-plan.json --out /actual/new/design-preview
```

Use an actual NEW workspace output directory, not the placeholder above. It refuses an
existing output path. Open index.html in a browser or display individual SVGs. No server needed.
The example is fictional, not the user's approved design spec or live Mobbin research. A real project
must generate its own plan after approval, using its actual goals, sources and directions.

## Plan vocabulary

`schema_version: 2`; `kind: exploration` requires five ordered concepts `option-1` through
`option-5`. `kind: synthesis` requires only `option-6`, which must not be generated before
synthesis-brief approval. The renderer cannot enforce conversational approval itself.

`title`, `scenario` and `fixtures` describe the shared comparison context. `essential_requirements`
contains objects with unique `id` and `text`. Each concept's `covers` lists the requirements it
addresses. Validation checks IDs, not whether the design truly satisfies the tasks.

`section_registry` maps stable internal IDs to short `name` and `purpose`. These names appear
beside the wire as review annotations. Each concept supplies `name`, `hypothesis`, `tradeoff`,
`covers`, and a `sections` list in the intended hierarchy. A section has its registry `section`
ID plus `body` (text lines) and/or `groups` (objects containing label and body lines).

Change ordering, grouping, information priority and action context; do not merely rename the
same boxes. This deliberately simple stacked/nested box vocabulary is not a full design tool.
Use another artifact method for split layouts, navigation maps or other richer structures.

`critical_companions` is normally empty. Each item must have `name`, `why_decision_relevant`
and its own sections. At most two companions per option without an actual
`state_expansion_approval` string. They are linked only from the focus page, not displayed
as an all-states comparison. This guard checks rationale presence, not its quality or authenticity.

## Dictated reviews

Copy templates/reviews.json into the project workspace. Populate it from actual messages,
not user selections in a form. The user can speak naturally and compare any sections.

```
python3 scripts/reviews.py --file /actual/workspace/reviews.json --plan /actual/workspace/plan.json
python3 scripts/reviews.py --file /actual/workspace/reviews.json --plan /actual/workspace/plan.json --complete
```

`--complete` requires all five to be reviewed or explicitly skipped with user-message evidence.
Valid records still do NOT authorize synthesis; present the synthesis brief and wait for approval.
The example review JSON contains synthetic demonstration comments only.
