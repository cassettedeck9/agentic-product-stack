# Drawing the layouts

Two scripts, both plain Python with nothing to install. Neither makes JavaScript, forms, a server or an
app. People react in the conversation, by voice or text. Another drawing tool is fine too.

- **`screens_page.py`** makes detailed black and white phone screens. Use this one.
- **`render_wires.py`** draws plain boxes from the plan alone. Use it only when you can't write HTML,
  or someone asks for something rougher. It also checks the plan for both.

## Detailed screens

```
python3 scripts/screens_page.py --plan examples/morning-layouts/plan.json --screens examples/morning-layouts --out /actual/new/layouts
```

Write the plan (below), then one small HTML file for each option: `option-1.html` to `option-5.html`,
or `option-6.html` alone for the sixth. Each holds only what's inside the phone. The script adds the
phone, the time (`"time": "7:04"` in the plan), the shared style, the captions and a page for each option
with its parts named. Then open the page, look at it, and fix anything cut off or crowded.

Mark each part with `data-section="…"`, using the section IDs in the plan. A section you don't mark is
listed under the drawing as not on this screen, so leave one out only when it's a tap away.

| To draw | Write |
| --- | --- |
| Words | `<div class="title">`, `title big`, `title small`, `strong`, `note` |
| Buttons | `<div class="button">Done</div>`, `button quiet`, `button plain` |
| Somewhere to type | `<div class="field">Add something</div>`, `field large` |
| A list | `<div class="item"><div class="circle"></div><div>Library books<small>Due today</small></div></div>` |
| Ticks and switches | `circle`, `circle on`, `square`, `switch`, `switch on` |
| A card, or a pile of them | `card`, with `card behind` twice before it for a pile |
| A sheet pulled up from the bottom | `sheet`, last on the screen |
| A bar at the bottom | `<div class="tabs"><div class="on">…</div><div>…</div></div>` |
| A person, a label, a photo | `<div class="person">ML</div>`, `person big`, `pill`, `photo` |
| Progress | `<div class="bar"><div style="width:40%"></div></div>` |
| An icon | `<i data-icon="check"></i>`. A wrong name lists them all. |
| Arranging | `row`, `apart`, `stack`, `fill` (pushes the rest down), `gap-s`, `gap`, `gap-l`, `line` |

Use a `style` for size and position only. The script refuses color, links, pictures, scripts and forms,
and says which line to fix. Don't change `screens.css` for one option: the shared style is what makes the
comparison fair.

If an option has a critical companion, draw it in `option-2-also-1.html`. It shows on that option's page.

## Plain boxes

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
same parts.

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
