# Phase 3 — Strategy handoff to the product wiki and build workflow

## Drafting outputs

At the end of a requested discovery/draft pass, prepare the applicable authorized outputs from the available context:

- `foundations.md`: decision-quality foundations, V3 structure (or justified feature delta), with each answer proposed or approved.
- `session-state.md`: current thesis, confirmed decisions, open questions, research stage and next question.
- `research-brief.md` / `research-findings.md` where research was performed or scoped.
- `decisions.md`: one file for the product and all its features, with what's in force, what was replaced and which files still need updating. See [decisions.md](decisions.md). A project that already has a `decision-log.md` keeps its rows: rename the file and fix the links to it.

## Saving to the repository

- Product: `docs/product-wiki/products/<product-slug>/foundations.md`.
- Feature: `docs/product-wiki/products/<product-slug>/features/<feature-slug>/foundations.md`.
- In the feature's frontmatter use `parent_product_foundations: ../../foundations.md` when it's nested one feature directory below `features/`, as in the included example.
- Keep research adjacent to the relevant product or feature as needed, and every decision in the product's `decisions.md`. Use relative Markdown links and stable IDs (`OPP`, `JOB`, `OUT`, `STR`, `BET`) so documents can cite each other.
- Keep `docs/product-wiki/INDEX.md` as [the start page](start-page.md) every builder's AI reads first. Human review is required for upgrades from `PROPOSED CHOICE` to `APPROVED CHOICE`.

## Consuming foundations from Claude Code

Before divergent design or a major feature implementation, Claude Code should read **parent + specific feature** foundations, then briefly state product intent, target customer/job, non-negotiable principles, key tradeoffs and open questions. It should ask or flag when a build choice conflicts with approved strategy; not silently rewrite that strategy. Load the research behind it only when a specific design/strategy question warrants it.

## What is intentionally not automated in v1

- No automatic ChatGPT-to-repository sync.
- No claiming a Claude Code Skill is installed or invoked by ChatGPT Voice.
- No continuous background research on a timer.
- AI's suggestions and research never become approved decisions on their own.

## Boundary of the handoff

Foundations deliver vision, strategy, context and reasoning. Keep the open questions without adding a practical prototype/test plan, research execution plan, roadmap or implementation instructions. Such artifacts require a separate explicit request. Feature foundations ladder to parent strategy and record the delta.

Batch authorized saves at substantial topic boundaries, explicit requests or wrap-up; use a single coherent multi-file commit when supported and verify affected content. A complete draft may leave questions open and remains DRAFT FOR REVIEW until owner approval. Do not automatically schedule research or move to design/build after saving.
