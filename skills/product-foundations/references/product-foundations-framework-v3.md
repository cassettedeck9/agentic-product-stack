---
artifact_type: product_foundations
framework_version: '3.0'
product: '[Product or initiative]'
initiative_type: '[new product | feature | enhancement]'
status: draft
owner: '[name or role]'
updated: '[YYYY-MM-DD]'
parent_product_foundations: '[link or none]'
---

# Product Foundations — [Product / Initiative]

> **Purpose:** An enduring, decision-quality account of *why this product should exist, whom it serves, the progress it creates, how we intend to win, and what we will not do*. It should be useful to a new product leader, designer, researcher, or engineer without an AI workflow.
>
> **Working rule:** A strategy is a set of bets. Say what we believe, why, and what would change our mind. Mark an answer `Proposed` until its owner says yes, then `Approved`. Link the facts you researched, and never make one up.
>
> **Scope rule:** For a feature, inherit product-level vision, positioning, and principles; write only the new opportunity, customer context, outcomes, and choices. Depth is proportional to the stakes.

## A. Page one: the six answers

*Someone who reads only this page should know who the product is for, how it wins, and what we're betting on. Write it last, from the sections below, and keep it to one page.*

| Question | Answer | Mark |
| --- | --- | --- |
| **Vision:** What better future are we creating? | [What's different for people in about five years, without naming a feature, and why now.] | Proposed |
| **Customers:** Who is it for, and what are they trying to do? | [One group first, their moment, and what they're trying to get done.] | Proposed |
| **The problem:** What's really standing in their way? | [The one thing most in their way, in their words if you have them.] | Proposed |
| **Strategic choices:** Where will we play, and how will we win? | [Where we focus, how we win there, and what we give up for it.] | Proposed |
| **Success:** How will we know it's working? | [A change in people's lives that you could see, before any business result.] | Proposed |
| **Principles:** What won't we trade away? | [The one to three rules that settle the hardest arguments. Section 10 has the rest.] | Proposed |

**What would change our mind:** [The one thing that would make us rethink this bet, and the next decision.]

**How to fill it in**

- One to three plain sentences per answer. Leave IDs, sources and frameworks to the sections below.
- **All six are the owner's to decide,** including who it's for and what the problem is. Mark each `Proposed` until the owner approves that answer, then `Approved`. Use `Open` if nobody has answered yet.
- Approved means "this is the bet we're making". It doesn't have to be proven first.
- Page one says nothing that the sections below don't. When a section changes, update page one in the same edit.
- **An older file may use other marks,** such as `Hypothesis` or `Limited evidence`. Read `Unknown` as `Open`, and the evidence labels as `Proposed`. Change them only when the owner next reviews the page.

In `decisions.md`, `Approved` is `APPROVED CHOICE` and `Proposed` is `PROPOSED CHOICE`.

---

## 1. Strategic setting, vision, and reason to exist

**Strategic setting:** What change in customer circumstances, market behavior, technology, competition, or organizational priorities creates the opportunity? Distinguish enduring drivers from temporary trends, and link what you researched.

**Vision:** Describe the customer’s improved world without mentioning UI components, implementation, or a release. Say where this could be in about five years, not only what the first release does. Test: Would the statement survive a complete redesign of the solution? Would it still be worth wanting if the first release went perfectly?

**Mission / role:** What will this product consistently do to advance that vision? How does it relate to any parent product/company strategy?

**Why now:** What is the cost of waiting? What newly makes progress possible? If there's no special reason for now, say so.

**Strategic diagnosis / crux:** What specific obstacle must be overcome? Why have existing approaches not solved it?

**Alternative diagnosis:** What other explanation might be equally plausible, and why are we betting on ours?

**Quality bar:** The vision is something to want. The diagnosis is specific enough to disagree with. The mission is the lasting role. The timing is a reason and not hype.

## 2. Opportunity and market context

**Opportunity thesis:** Who is underserved, in which concrete situations, with what frequency and consequence?

**Opportunity sizing:** Reach, severity, frequency, and economic importance. Use real numbers and say where they came from. Without one, describe the size in words. Never make up a market figure.

**Alternatives and competitive frame:** Include doing nothing, human workarounds, adjacent products, and direct competitors. Compare on the customer's desired outcome, not just feature checklists.

**Structural forces:** Adoption channels, potential distribution advantage, network effects, regulation, privacy expectations, switching friction, and category conventions (only those relevant).

**What must be true:** Name the conditions under which the opportunity is sufficiently important to pursue.

## 3. Customer selection, segments, and stakeholders

**Primary customer segment:** Define by behavior, situation, motivation, and need intensity, not only demographics.

**Customer’s entry moment:** What just happened that makes the problem urgent? What are they trying to decide or accomplish now?

**Secondary, underserved, and excluded segments:** Who differs, how, and why choose not to target some segments at first?

**Distinct stakeholders:** Separate user, buyer/payer, approver, administrator, and beneficiary if not the same person.

**Access and inclusion:** Relevant financial, language, disability, household, digital-literacy, or other circumstances without stereotyping.

**Why them:** What makes us believe this group is the right one to bet on?

## 4. Customer situation and current journey

Give at least one **specific recent real customer story** if you have one. Otherwise write a scenario, and say once that it's made up.

| Phase | Customer action | Thought/question | Emotion or risk | Workaround/touchpoint |
|---|---|---|---|---|
| Trigger | | | | |
| Attempt | | | | |
| Decision | | | | |
| Aftermath | | | | |

**Breakdowns:** Where do time, effort, uncertainty, cost, risk, or trust accumulate? What is merely inconvenient versus consequential?

**Non-obvious behavior:** What do customers do that surprised us?

## 5. Problem architecture, pains, gains, and the villain

**Villain:** [What gets in their way, in words the customer or your team would say out loud. It's an obstacle, not a person. Describe it. Don't give it a name.]

**Literal problem statement:** [Who experiences what barrier, in what circumstance, with what observable consequence?]

| ID | Need / pain / desired gain | Underlying cause | Severity / frequency | Present workaround | Why we believe it |
|---|---|---|---|---|---|
| OPP-01 | | | | | |

**Opportunity priority rationale:** Explicitly justify the top 1–3 opportunities using severity, frequency, dissatisfaction with alternatives, and strategic fit.

**Counter-theory:** What if the problem is not awareness/information but inability to act, lack of resources, low motivation, or something else?

## 6. Jobs to Be Done and customer progress

**Core functional job (JOB-01):** When [circumstance/trigger], I want to [progress independent of solution], so I can [meaningful outcome].

**Emotional job:** What does the person want to stop feeling, start feeling, or feel *appropriately* based on reality?

**Social job (if relevant):** What relationship, identity, or reputation outcome matters?

**Supporting jobs:** What must the customer learn, decide, coordinate, recover from, or verify?

**Desired outcome criteria:** How would *the customer* recognize excellent progress? Include time, effort, predictability, accuracy, confidence, cost, or access as relevant.

**Important distinction:** A job is not a proposed feature. “Know what remains due” can be a job; “tap the Bills tab” cannot.

## 7. Value proposition and meaningful differentiation

**Customer promise:** For [segment in situation], [product] helps [job] by [distinct approach], unlike [best current alternative], with [meaningful benefit].

| Priority job / need | Customer gain | Why better than current alternative? | What would change our mind? |
|---|---|---|---|
| JOB-01 / OPP-01 | | | |

**Reasons to believe, and why us:** Actual capabilities, real customer stories, distribution advantages or an insight others don't have—not a generic list of adjectives.

**Hard to copy:** What would a rival be unable to match in a few months, and what builds it up over time? A feature usually isn't it. If there's nothing yet, say so, say how the strategy could earn something in the first two years, and list it as an open question.

**Adoption / switching calculus:** What must the customer stop doing, learn, trust, connect, pay, or risk? What habits or switching costs defend their current alternative?

**Positioning boundaries:** What we will explicitly not claim, and whom we will not try to serve.

## 8. Strategic choices and coherent product thesis

**The bet:** What do we believe that most others in this space don't? If this was chosen from several strategies, link them and say why the others lost.

**Winning aspiration:** What valuable result are we trying to create for customers and the business?

**Where to play:** Which segment, moment, geography/channel, and problem space get priority?

**How to win:** Which differentiated approach or advantage are we betting on?

**Required capabilities (strategic, not technical specifications):** What must be true of our product/service to deliver that advantage?

**Reinforcing choices:** How do the chosen segment, problem, differentiation, and experience principles strengthen one another?

**Tradeoff ledger:**

| Choice | We choose | Instead of | Why / condition for changing |
|---|---|---|---|
| STR-01 | | | |

**Strategic sequence:** What do we need to earn first, then next, before expanding? Do not present proposed horizons as committed roadmaps.

**Anti-strategy:** Which tempting adjacent opportunities do we intentionally decline?

## 9. Outcomes, value exchange, and causal logic

**Customer outcome (OUT-01):** Observable change in the person's ability, behavior, confidence *calibration*, or lived result—not number of features shipped.

**Business outcome (OUT-02):** Plausible, specific business benefit, plus the value exchange linking it to customer success (retention, preference, engagement of a helpful kind, revenue, cost reduction, etc.).

**Causal chain:** `OPP-01 relieved → JOB-01 completed → OUT-01 improved → OUT-02 improved`. Say why you believe each link.

| ID | Outcome / metric | Operational definition | Baseline | Target | Source / owner | Countermetric |
|---|---|---|---|---|---|---|
| MET-01 | | | Not measured yet | Not set yet | | |

**Leading indicators:** What observable early behavior indicates the job was completed?

**Guardrails:** What seemingly positive signal could conceal harm, confusion, anxiety, low quality, exclusion, or an incentive mismatch?

**Decision thresholds:** Who will set them and when? Do not invent KPIs to make a strategy look mature.

## 10. Experience philosophy, principles, and hard boundaries

List 3–6 product principles phrased as **decision rules**, each with the tradeoff it resolves.

| ID | Principle | Why it matters | Example when it changes a decision | Status |
|---|---|---|---|---|
| PRIN-01 | | | | PROPOSED |

**Brand/experience character:** The desired emotional texture and relationship with the customer, grounded in the situation.

**Trust, agency, dignity, inclusion:** Which are core to this product and why?

**Non-negotiable boundaries:** Record only genuine approved policy, safety, or business constraints with a source and owner; unresolved concerns are risks, not phantom requirements.

**Anti-vision:** What product behavior would violate the intended promise even if it increased engagement?

## 11. Strategic scenarios and boundaries of scope

Include 2–5 representative customer situations, especially a successful normal case, an excluded/underserved case, and a failure/degraded-data case.

| ID | Situation | Meaningful customer decision | Success state | What could go wrong | Relevant job/outcome |
|---|---|---|---|---|---|
| SCN-01 | | | | | JOB-01 / OUT-01 |

**Strategic non-goals:** What belongs to adjacent products or later opportunities rather than this bet?

**Possible value mechanisms:** Multiple ways the product might deliver value, without pretending one implementation is selected.

**What matters most now:** What's essential to deliver the promise, and what can wait?

## 12. What the bets rest on

| ID | We're betting that | Why we believe it | What would change our mind |
|---|---|---|---|
| BET-01 | | | |

Put the bet that matters most first. Three to five is usually enough. A reason can be something customers said, something you researched, experience or a conviction. Say which in a few words.

**Sources:** Link anything you researched, with its date. Keep real quotes exact, and say who said them.

**The best case against us:** What would a smart person who disagrees say?

## 13. Open questions and decisions

**Open questions:** Up to three, the ones that could change a choice first.

| Question | What it could change | Who decides |
|---|---|---|
| | | |

**Next product decision:** [One question, its owner, and the real alternatives.]

**Decision history:** Record major proposed, approved, rejected, or superseded strategic choices with date, owner and rationale.

---

## Quality standard: The 10 tests

A strong foundations document lets a reader answer, without guessing:

1. What better world are we trying to create? (Vision)
2. What hard problem explains why we have not already reached it? (Diagnosis)
3. Which customers and moments will we serve first—and why those? (Focus)
4. What are customers doing, thinking, and feeling *today*? (Grounded context)
5. What is the fundamental job, root cause, and villain? (Problem clarity)
6. Why is our proposed approach better than what they can already do? (Differentiation)
7. Which strategic choices reinforce one another, and what do we say no to? (Coherence)
8. How will customer progress turn into business value, and how will we notice harm? (Outcomes)
9. Which principles should resolve a hard design decision? (Product character)
10. What are we betting on, why, and what would change our mind? (Clear bets)

Use a rubric of `STRONG`, `PARTIAL`, `MISSING`, or `NOT APPLICABLE` for each test. Never turn it into a completion percentage.

### Right-size by initiative

- **New product or strategic pivot:** Complete all relevant sections; document market context and strategic tradeoffs in depth.
- **Significant new feature:** Inherit vision and overarching strategy, expand Sections 3–13 only where they change.
- **Small enhancement or experiment:** Page one, customer moment, job, outcome, boundary, the bet and the next decision may be sufficient.

### Research basis (where the methods come from)

- Richard Rumelt, *Good Strategy/Bad Strategy* — diagnosis, guiding policy, coherent action: https://profilebooks.com/wp-content/uploads/wpallimport/files/PDFs/9781847657466_preview.pdf
- Roger L. Martin, *Strategy Choice Cascade* — aspiration, where to play, how to win, capabilities and management systems: https://rogerlmartin.com/thought-pillars/strategy
- Silicon Valley Product Group, *Vision vs. Strategy* and *Product Strategy Overview*: https://www.svpg.com/vision-vs-strategy/ and https://www.svpg.com/product-strategy-overview/
- Teresa Torres, *Opportunity Solution Trees*: https://www.producttalk.org/opportunity-solution-trees/
- Strategyzer, *Value Proposition Canvas*: https://www.strategyzer.com/library/the-value-proposition-canvas
- Nielsen Norman Group, *Personas vs. Jobs-to-Be-Done* and *Journey Mapping 101*: https://www.nngroup.com/articles/personas-jobs-be-done/ and https://www.nngroup.com/articles/journey-mapping-101/
- Silicon Valley Product Group, *Four Big Risks*: https://www.svpg.com/four-big-risks/
- Teresa Torres, *Don't Use Generative AI to Replace Discovery with Real Humans*: https://www.producttalk.org/generative-ai-discovery/

**Note:** This is a practical synthesis, not a template formally endorsed by any of the referenced authors.
