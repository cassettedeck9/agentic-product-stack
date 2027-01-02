---
name: product-narrative
description: Turn existing Product Foundations into a narrative canvas, a rich villain problem portrait, and a customer-perspective product narrative. Use for product, feature, or bounded-experience narratives, or focused revisions to any of the three outputs.
---

# Product Narrative

Translate strategic foundations into a clear, compelling customer story. Default to drafting all three connected artifacts, then invite focused refinement. This is a synthesis and storytelling workflow, not another foundations interview.

## Inputs and scope

Accept a wiki URL, repository path, attached foundations document, or pasted content. Read the relevant foundations and linked parent strategy. Follow relevant source links only when needed; do not crawl an entire wiki. If an index contains several plausible initiatives, ask one question to identify the target. If access fails, request the content without claiming to have read it.

Before drafting, read applicable repository or wiki instructions and establish the artifact destination and any explicit or standing write authorization. Use [the handoff guide](references/handoff.md) to resolve persistence from available context without adding an approval stage.

Infer product, feature, or bounded-experience scope from the request and document. At product level, develop the overarching promise and transformation. For a feature, inherit parent vision, positioning, and principles and tell the specific customer-progress story. For a bounded experience, focus on one moment and a proportionate transformation. A narrower scope may reuse or expose one manifestation of the parent villain; never force a new villain for novelty.

Read [the content standard](references/content-standard.md) and [quality review](references/quality-review.md). Use [the worked example](examples/clearweek.md) as an illustration of the quality to aim for. It's made up.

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

> **Your strategy says how you'll win. The story says why anyone would care.** You'll leave with that story, told from your customer's side. I'll draft it from your strategy, and then we'll sharpen it together.

> **This is a story about starting the day sure of one thing.** Anyone who joins can read it and know who you're building for.

## Draft-first workflow

1. **Extract context silently.** Map the customer and want, situation, problem and causes, alternatives, strategic promise, capabilities, outcomes, principles, boundaries, and unresolved choices. Treat the strategy as the team's bet, and tell its story with conviction. Don't grade its lines by how sure they are. Identify the primary customer promise and rank supporting benefits beneath it. The central struggle, turning point, and transformation must demonstrate that primary promise; a proposed switching reason must not displace it.
2. **Resolve only blocking ambiguity.** Ask only if a missing detail would materially change the customer, central problem, promise, or scope. Otherwise draft with your best reading, and note what you chose. Do not restart discovery or ask the user to fill in the canvas.
3. **Draft the canvas.** Develop every named dimension in [the canvas template](templates/narrative-canvas.md). Its seven sections follow [the standard layout](references/standard-layout.md), the same one the foundations use: in short, what we know, what we're betting, what it means for us and still open. The villain portrait and the customer narrative stay as prose, and only their working notes use the layout. Write a connected narrative ad-lib after the individual elements. Treat it as an editable synthesis, not fixed marketing copy.
4. **Deepen the villain.** Say what the obstacle is in plain words a customer would use. Don't coin a name for it. Write a standalone one-to-three-page problem portrait using [the villain template](templates/villain-portrait.md). Examine mechanisms, lived manifestations, consequences, workarounds, and limits. Feed useful clarifications back into the canvas.
5. **Write the customer narrative.** Use [the narrative template](templates/customer-narrative.md) for an approximately three-page story told from the customer's perspective. A first-person narrative is the default; use close third person if requested or clearly more suitable. Demonstrate meaningful progress and the from-to transformation in lived experience through a few consequential moments. Include boundaries where they materially affect the customer's judgment; keep remaining qualifications in working notes while preserving those boundaries throughout. Do not mechanically parade canvas headings or enumerate product principles.
6. **Review and revise before presenting.** Apply the artifact-specific and shared checks. Fix weaknesses supported by existing context; disclose consequential unresolved gaps instead of writing around them. Do not invent a capability or claim to complete the story.
7. **Offer focused refinement.** Present the drafts with a short synthesis and one question about the narrative choice that matters most. Make it about the story, not a strategic choice the files already settle or leave open. The user need not approve each field in sequence. Support revisions to one artifact without regenerating everything; check downstream consistency when shared facts or emphasis change. Maintain complete current text for every affected artifact, even when the response shows only revised passages. Update the affected sections and consolidate them into the working artifacts.

## Research and fidelity

Research is not a default phase or prerequisite. Use existing foundations as the substance. If a consequential factual gap could change the story, explain the question and propose a targeted research pass; perform it only when requested or agreed and tools are available. Public research cannot establish a particular customer's private feelings.

Keep prose readable. Keep notes outside the story, and never tag its sentences. Clearly identify illustrative scenarios once; never present invented dialogue as a real testimonial, empathy as observed customer sentiment, or a proposed capability as already available. Credibility needs a real basis: if proof is absent, state that gap in working notes rather than fabricate awards, scale, results, or expertise.

A newly compelling story is not a reason to silently change approved strategy. Surface contradictions and proposed parent changes separately. Avoid treating customers, demographic groups, or competitors as the villain; frame the underlying obstacle. Keep stakes proportionate, and ground claims about what people deserve in customer dignity rather than moral panic.

## Outputs and persistence

Default deliverables:

- `narrative-canvas.md`
- `villain-portrait.md`
- `customer-narrative.md`

Use [the handoff guide](references/handoff.md) for placement and source metadata. A link authorizes reading relevant context, not automatic writes. When explicit or standing write authorization applies, save complete current artifacts at natural boundaries, verify affected content, and report actual paths/commit without requesting permission again. When deliverables are only in the conversation, clearly identify them as conversation-only drafts. Saved deliverables must contain consolidated current drafts, not excerpts or assembly instructions. Do not claim background saving. Draft status does not approve strategic choices or authorize building. If the project's `INDEX.md` has a "Where to look" table, add a line there for the narrative, so builders can find it.

Finish with the three artifacts, a brief account of material gaps, and one focused refinement question. On a focused revision request, return the requested artifact and note any consequential consistency changes.

## Name the next step

When the work is finished, end with one next step: the skill, why it comes next, and a line they can paste into a new chat, with the file to start from. It's a suggestion, not a question. If you still need an answer, get that first. Skip a step that's already done. If they came here in the middle of other work, send them back to it.

- **For a product:** Product Outcomes, to put the problems in order.
- **For a feature:** Inspiration Board if there's no board for it yet, otherwise Design Remix.
