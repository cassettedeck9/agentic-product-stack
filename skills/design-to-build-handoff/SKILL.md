---
name: design-to-build-handoff
description: Package an approved, iteratively designed feature or product prototype into a portable, versioned design-to-engineering handoff for Claude Code, another coding agent, or human developers. Use when the user says "package this for Claude Code", "handoff this design", "prepare for engineering", or wants to move from ChatGPT design iteration into a spec-to-tickets workflow. Do not use to prematurely freeze an unapproved design or to substitute for implementation planning in the target repository.
---

# Design-to-Build Handoff

## Purpose and boundaries

Convert **approved design intent** into a portable implementation input. The origin of the work may be an HTML prototype, mobile app design, Figma link, static comps, or a conversation with decisions. The receiver may use Claude Code and Matt Pocock's `/to-spec` and `/to-tickets` workflow, but the handoff is **agent-neutral**.

**This skill owns:** fidelity to approved UX, decisions and rationale, visual references, interactions and states, data semantics, acceptance criteria, asset provenance, packaging, and validation.

**The engineering agent owns:** codebase discovery, architecture, technical tradeoffs, test seams, integration specifics, implementation spec and tickets. Never disguise unverified technical assumptions as established decisions.

**Stop condition:** handoff package is either `READY_FOR_SPEC` (complete and locally verifiable) or `BLOCKED_ASSETS`/`REVIEW_REQUIRED` (exported honestly, with specific blockers). A document alone does not establish a complete handoff.

## When to run

- The user explicitly approves or chooses a prototype/design and asks to hand it off.
- The user wants a standardized artifact for a coding agent to receive their design work.
- A later version supersedes a prior handoff; preserve prior decisions where still valid, identify changes.

Do **not** run merely because someone asks for a critique, exploration, prototype, or alternative design. If there is no approved final version, create a draft decision summary and mark `REVIEW_REQUIRED` rather than claiming the design is frozen.

## Ask only what's new

- **Read before you ask.** Start with the project's `INDEX.md` if there is one. Then read the files this skill names, plus the product's `decisions.md` and the feature's folder if they exist. Skip anything marked as replaced or out of date.
- **Never ask what's already answered,** in a file or in this conversation. Say the answer you're using in a few words, so they can correct it. If a file says something is undecided, leave it unless you can't finish without it.
- **If something new clashes with a decision,** show both and ask, "Is this still right?"
- **Ask one question in each message,** and put it last. When people get two, they often answer one. They can still answer or comment on as much as they like. A draft or a set of options to react to counts as one question, but give a choice only they can make its own message.
- **If they answer something else,** ask again only if you can't go on without it. Otherwise use your best guess and say so. A guess or a silence is never their yes.
- **Save what they mention in passing.** If a later step will need it, like "we don't have a design system", put it in the file you're saving.

## Sound like this

Sound like a partner with conviction: short, plain and sure. The lift comes from their idea and what they decide. So no jokes, pep talk, praise for an answer or exclamation marks.

- **Open** with one bold line on why this work matters. Then say what they'll leave with, and how it will go, so they don't get lost. End on your first question, and make it easy to answer. If you can start without one, start.
- **Finish** by saying back what they decided, in bold and in their words, and what follows from it. Then give the file and the next step.
- **Keep everything between plain.** A choice, a price, a risk or bad news gets simple words and no build-up.
- **Only say what's true.** If nothing was decided, or something is still missing, lead with that. Never call a proposal a decision.

Skip the opening for a small request, or when they're picking up earlier work. When Product Workflow is running, it does the opening and the finish.

These show the sound. Write yours from what this person really said and decided:

> **You made the hard calls. None of them should get lost on the way to code.** You'll leave with one package that says what you chose and why. I'll gather what you approved, ask about any gaps, and check that nothing is missing.

> **One task, with the reason under it: that's what gets built.** Every decision behind it is in the package, and it's ready to plan from.

## Required inputs (use what is already known; do not reinterview)

1. Feature name, approved version, and whether approval is explicit or inferred.
2. Final design source artifact(s): actual prototype file, design file/export, or screenshots. Distinguish **final-version renders** from **inspiration references**.
3. The feature's `direction/design-spec.md`, if there is one: who it's for, the key moments, what each screen needs, what's out of scope and what's still open. If its status doesn't say it matches the final design, compare the two and ask about what differs, one question at a time.
4. Known product/design decisions, rejected directions, intended task/outcome, and existing app constraints.
5. Target repository and technology, **if known**. Otherwise leave them open for the receiving engineer.
6. Any data/integration caveats that would otherwise lead to misleading behavior.

If a referenced artifact cannot be accessed, do not invent or reproduce it from memory as if it were original. Mark missing, preserve known intent, and state the exact recovery action.

## Workflow

### 1 — Freeze and reconcile design intent

- Identify the **latest approved** version and distinguish it from exploratory intermediate versions.
- Extract decisions with rationale, tradeoffs, explicit non-goals, and open questions. Prefer concrete user-observable behavior over speculative implementation details.
- Track product requirements separately from designer opinions, user-provided facts, inferred requirements, and engineering assumptions.
- Record any contradiction across screenshots, conversation, and code; do not silently pick whichever is most convenient.
- Apply authority precedence: **approved final prototype + final-version renders for visual/interaction fidelity**; **handoff narrative for meaning, semantics, constraints**; **target repository for technical architecture**. Conflicts require explicit exceptions, not unilateral redesign.

### 2 — Inventory the evidence

Locate every intended artifact and verify its *actual* local existence or an explicit accessible external reference. Check version and identity. Important roles include:

- Source prototype or authoritative design export
- Final mobile/desktop (where applicable) renders and key interactive states
- Original approved design constraints and relevant reference materials, clearly distinguished from final comps
- Data fixtures (if used) and disclaimers about synthetic data

Never claim an image is a final prototype render if it is a reference-app screenshot. Do not assume a sandbox path works just because a prior conversation contains a link. Use a clear missing-asset record.

### 3 — Ask what engineering needs first

Look for anything engineering can't plan around, before you package. Two are easy to miss: **how things get into the product**, and **what a button or link opens** when nobody has drawn it. If the files don't say, ask about the biggest one now, not in a list at the end. Then ask the next, one message at a time, and stop when the rest can wait. "We don't know yet" is a fine answer. Record it as an open question, and say what it holds up.

### 4 — Produce the package

Create a named, versioned folder using `assets/DESIGN_HANDOFF_TEMPLATE.md` and `assets/DECISION_LOG_TEMPLATE.md`:

```text
<feature>-design-handoff-v<version>/
  DESIGN_HANDOFF.md           # product/design contract
  DECISION_LOG.md             # what was chosen, why, alternatives, revision notes
  CLAUDE_CODE_KICKOFF.md      # receiver-specific prompt; agent-neutral contract stays above
  MANIFEST.json              # precise provenance and required assets
  prototype/                 # actual design source files if available
  reference/                 # final-version rendered views and state captures
```

Do not create fake placeholder files to trick the manifest checker. If a file is unavailable, list the intended path in the manifest with `status: "missing"` and keep the package blocked. Optionally include `VISUAL_QA.md` based on `assets/VISUAL_QA_TEMPLATE.md`.

**DESIGN_HANDOFF must cover:**

1. Purpose/JTBD and key user questions
2. Approved version, status, authority hierarchy, and evidence limits
3. Information architecture, screen/interaction inventory, and state transitions
4. Behavior contracts: filters, drilldowns, selections, periods, defaults, persistence, loading/empty/error states
5. Visual system and fidelity constraints, including accessibility and viewport considerations
6. Exact data semantics, source/coverage/freshness, exclusions, calculations, and truthful fallbacks (when applicable)
7. Explicit non-goals and decisions not to reopen
8. Testable acceptance criteria and traceability from each requirement to evidence and a verification method
9. Genuine open implementation questions, clearly separated from settled design decisions

The handoff is **not** an engineering spec. Do not preempt data model, migration, routing architecture, or implementation ticket choices before inspecting the destination repo.

### 5 — Prepare the receiver prompt

Fill `assets/CLAUDE_CODE_KICKOFF_TEMPLATE.md`, replacing example placeholders with actual paths. The prompt must instruct the receiving agent to:

- Read the complete handoff + assets and inspect the actual codebase and installed skills.
- Check whether required artifacts are missing before beginning specification.
- Preserve UX and data semantics, identify codebase/provider constraints, and propose explicit exceptions for approval.
- Use `/to-spec` **only if** the repository has that skill and the feature merits multi-session planning. The installed skill definition is authoritative. `/to-spec` is a decision record, not an invitation to repeat design discovery.
- Pause at spec approval. After approval, use `/to-tickets` (when appropriate) for small dependency-aware **vertical** slices; then implementation and visual QA.

Never claim that adding a GitHub file gives Claude Code access to this chat history. The package must stand independently.

### 6 — Validate and report status

Read `references/quality-gates.md`, then verify:

- Visual source matches the approved version.
- All required assets in `MANIFEST.json` exist and hashes match.
- Copy, interaction, calculation, and incomplete-data behavior reconcile between handoff and evidence.
- No sample balance, transaction, due date, forecast, or illustrative chart is described as live data.
- The handoff contains enough information to operate without this conversation.
- The kickoff prompt does not ask for a fresh redesign or automatically approve technical deviations.

If Python is available, run:

```bash
python3 skills/design-to-build-handoff/scripts/validate_package.py <feature-folder>
```

The command above assumes the Product Skills repository root; after installation, use the corresponding installed skill path.

The validator confirms declared paths and document structure; **it cannot determine visual fidelity, business truth, or user approval**. Complete the manual review as well. If the script returns `BLOCKED_ASSETS`, show those blockers and label the package accordingly.

### 7 — Deliver with a truthful handoff summary

Provide the package link or exact file paths **only after checking they exist**. State the status (`READY_FOR_SPEC`, `BLOCKED_ASSETS`, or `REVIEW_REQUIRED`), what's included, what's missing, and the user's next action. Do not claim upload to GitHub or installation into ChatGPT unless an actual tool confirmed it.

## Name the next step

When the work is finished, end with one next step: the skill, why it comes next, and a line they can paste into a new chat, with the file to start from. It's a suggestion, not a question. If you still need an answer, get that first. Skip a step that's already done. If they came here in the middle of other work, send them back to it.

- **`READY_FOR_SPEC`:** the engineering agent, in the product's own repository, starting from `CLAUDE_CODE_KICKOFF.md`. It plans first and builds nothing until the plan is approved.
- **`REVIEW_REQUIRED`:** Design Direction, to settle the design or get the yes that's missing.
- **`BLOCKED_ASSETS`:** the missing file, and who has it. Then run this skill again.

## Sensible output defaults

- Markdown + assets + JSON manifest in a ZIP is the default portable form.
- Keep a changelog and version field; do not overwrite prior approved versions without an explicit replacement request.
- Make references relative so the package can move between GitHub repos and coding agents.
- For native app builds, HTML is an interaction reference, **not** a directive to use a WebView.
- Respect user privacy; redact credentials, access tokens, customer data, and sensitive identifiers from exports. Use synthetic fixtures labeled as such.
- Use realistic fidelity validation, not unsupported numeric design scores.

## Supporting files

- `assets/DESIGN_HANDOFF_TEMPLATE.md` — required design contract structure
- `assets/DECISION_LOG_TEMPLATE.md` — reviewable rationale and version changes
- `assets/CLAUDE_CODE_KICKOFF_TEMPLATE.md` — ready-to-adapt prompt for Claude Code
- `assets/MANIFEST_TEMPLATE.json` — manifest schema example
- `assets/VISUAL_QA_TEMPLATE.md` — implementation review loop
- `references/quality-gates.md` — ready/blocked rules and manual checks
- `references/data-integrity.md` — additional rules for finance and other time-sensitive data experiences
- `scripts/validate_package.py` — offline package validation
