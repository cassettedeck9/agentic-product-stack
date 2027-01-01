---
artifact_type: product_foundations
framework_version: '3.0'
product: BillWise
initiative_type: new_feature_concept
status: DRAFT FOR REVIEW (made-up example)
owner: hypothetical_product_team
updated: 2026-11-06
parent_product_foundations: null
---

# BillWise — Product Foundations (V3)

> **Made-up example.** BillWise, its customers, the numbers and the choices are invented to show what a strong strategy file looks like.
>
> **Product at a glance:** A proposed, paycheck-aware bill-planning experience that helps a person distinguish money on hand from commitments due before their next reliable inflow.

## A. Page one: the six answers

| Question | Answer | Mark |
| --- | --- | --- |
| **Vision:** What better future are we creating? | People can see what they've already promised to pay, and make everyday spending choices without rebuilding their finances from memory. | Proposed |
| **Customers:** Who is it for, and what are they trying to do? | People paid on a regular cycle with several recurring bills. Before payday, they want to know if they can spend now and still cover what's due. | Proposed |
| **The problem:** What's really standing in their way? | The balance looks available, but some of it is already spoken for. The bills are scattered, so people have to guess. | Proposed |
| **Strategic choices:** Where will we play, and how will we win? | Focus on the days before payday, not the whole budget. Win with a short view that's easy to check and honest about what's missing. We give up full budgeting and moving money automatically. | Proposed |
| **Success:** How will we know it's working? | People know what's still due before payday, with less checking, and can tell a confirmed bill from an estimate. | Proposed |
| **Principles:** What won't we trade away? | Be truthful before being precise. Let people correct the record. Help without shame. | Proposed |

**What would change our mind:** People mostly want to move a due date, not see their bills more clearly. Next decision: approve this bet, or widen it to moving bills too.

---

## 1. Strategic setting, vision, and reason to exist

**Situation:** Many personal finance experiences display the current balance and recent transactions more prominently than future scheduled commitments; an affected customer must combine several sources to determine whether a purchase fits before payday.

**Vision:** A world where everyday decisions are grounded in an honest view of near-term commitments and uncertainty, without requiring the person to become a budget analyst.

**Mission:** Translate fragmented money signals into clear, trustworthy, human-reviewable decisions over the next meaningful period.

**Crux / core strategic obstacle:** Useful near-term predictions require enough coverage to reduce mental work, but overconfident predictions can cause harm. Solving for completeness without trustworthy explanations is not success.

**Why now:** Account aggregation, recurring transaction detection, and conversational support might reduce the burden.

**Why us:** Nothing hard to copy yet. We could earn it with a record of corrections that makes each person's view more accurate over time.

**Other ways to see it:** (a) The real problem is not understanding bills but the lack of money to cover them; (b) customers already manage fine with a calendar; (c) what they need is to *change a due date*, not to view a prediction.

## 2. Opportunity and market context

**Opportunity thesis:** A group of customers faces frequent, consequential decisions whose difficulty comes from reconciling near-term bills with a visible balance.

**Sizing:** Not sized. This example has no real market numbers, so it doesn't make one up.

| Customer's current alternative | What works | Where we might help | Why they may prefer status quo |
|---|---|---|---|
| Balance + memory | Immediate and familiar | Unrecorded future bills are invisible | No setup or new app |
| Calendar / notes | Personal and controllable | Manual maintenance and reconciliation | No opaque algorithms |
| Spreadsheet | Flexible, auditable | Significant maintenance | Full control |
| Conventional budget view | Broader financial context | May not answer the immediate payday question | Existing habit and investment |
| Doing nothing / delaying spending | Low effort or cautious | Sacrificed opportunities / lingering uncertainty | No trust or security risk |

**Competitive differentiation:** The real rivals are habits: the balance, the calendar and memory. We win when checking us is faster than doing the math.

## 3. Customer selection, segments, and stakeholders

**Primary segment:** People with predictable pay timing, several variable or fixed obligations, and a habit of checking their balance before discretionary spending. Prioritize by *need intensity and recurring moment*, not salary band or age.

**Made-up customer:** Jordan receives pay on alternate Fridays, pays rent and utilities on different dates, and occasionally opens multiple portals before deciding on a discretionary purchase. Jordan does not want to maintain monthly spending categories.

**Potentially underserved segment:** Workers with variable income may face greater uncertainty but also greater prediction risk; so don't write them off. Explore a manual planning horizon or other honest alternative.

**Proposed non-targets:** Small-business cash management, bill collections, debt negotiation, multi-person financial administration.

**Stakeholder relationship:** At first, end user and decision-maker may be the same. If this becomes a financial-institution feature, product/business sponsors, risk owners, and support teams become additional stakeholders; their interests are not interchangeable with customer needs.

## 4. Customer situation and journey

**SCN-01 — The Wednesday before payday.** Jordan sees $680 in a checking account and wants to buy a $90 household item. A car payment and utility bill may still post before Friday. Jordan checks a calendar and biller app, tries to remember last month’s variable amount, and postpones the purchase because the available balance feels ambiguous.

| Phase | Action | Thought | Emotion or risk | Potential opportunity |
|---|---|---|---|---|
| Trigger | Sees item and bank balance | “Is that actually available?” | Uncertainty | Surface upcoming obligations |
| Reconstruction | Checks billers, notes, mental arithmetic | “What hasn't cleared?” | Frustration and effort | Consolidate, with limitations |
| Decision | Delays purchase or guesses | “I hope I didn't forget one.” | Anxiety | Explain what is and isn't known |
| Aftermath | Rechecks after payday | “Was that necessary?” | Relief or distrust | Learn which signals were useful |

## 5. Problem architecture and villain

**Villain:** The balance looks like money they can spend, but some of it is already promised to bills. People are expected to know which bills, or work it out themselves.

| ID | Opportunity / problem | Cause | Why it matters | Existing workaround |
|---|---|---|---|---|
| OPP-01 | Cannot confidently distinguish committed vs. available money | Balance is backward-looking | Misjudged or avoided spending | Mental subtraction |
| OPP-02 | Cannot easily see what has not yet posted | Bill details are distributed | Repeated checking | Biller portals and notes |
| OPP-03 | A full budget feels too heavy for one decision | Tools demand maintenance | Abandonment or avoidance | No formal plan |
| OPP-04 | Cannot tell which bill predictions to trust | Insufficient provenance / coverage | Misleading confidence | Independent verification |

**Proposed opportunity order:** OPP-01 and OPP-04 together: usefulness without trustworthy interpretation is a failure. OPP-02 is enabling; OPP-03 motivates a lighter approach.

**Counter-theory:** The central need may be negotiating timing or increasing resources; if so, change the bet instead of making a more attractive forecast.

## 6. Jobs to Be Done and progress

**JOB-01 (primary):** When I am considering spending before my next reliable inflow, I want to know which obligations are still outstanding and how complete that view is, so I can make a personally appropriate decision with less manual reconciliation.

**Functional progress:** Recognize outstanding commitments and distinguish them from current available cash.

**Emotional progress:** Replace uncertain guessing with confidence proportional to actual data quality; preserve dignity when the numbers are tight.

**Social progress:** Feel dependable when deciding about household commitments, without needing to explain repeated financial checking to others.

**JOB-02:** Review and correct a bill estimate. **JOB-03:** Recognize missing accounts or irregular income. **JOB-04:** Understand how the remaining amount was derived. **JOB-05:** Recognize when no financial decision can responsibly be made from the available information.

**How the customer defines success:** Can answer the specific upcoming-obligation question accurately, explain what's missing, and decide without checking multiple sources in common cases.

## 7. Value proposition and differentiation

**Positioning thesis:** For people facing a before-payday spending decision, BillWise offers a quick, reviewable view of near-term commitments and uncertainty, rather than a comprehensive budgeting workflow or an unexplained 'safe to spend' number.

| Job / pain | Proposed benefit | Better than today because |
|---|---|---|
| JOB-01 / OPP-01 | Understand committed money in context | No mental math from the balance |
| JOB-02 / OPP-02 | Review upcoming bills together | One place, not several billers and a calendar |
| JOB-04 / OPP-04 | See freshness, omission and reasoning | You can see what's confirmed, what's estimated and what's missing |

**Reasons to believe:** The view shows its work, and people can correct it.

**Adoption friction:** Sensitive account connections, unfamiliar estimation logic, correction burden, occasional missing data, and preference for established habits. **Switching:** The product must deliver meaningful benefit quickly and repeatedly to justify additional trust and effort.

**Promise limits:** Do not claim perfect forecasting, guaranteed overdraft prevention, or authority to tell a person what they can afford.

## 8. Strategic choices and coherence

**Winning aspiration:** Make the everyday “Can this wait until payday?” decision materially clearer and less burdensome, while preserving accuracy and agency.

**Where to play:** Short-horizon cash flow decisions; people with recurring obligations and meaningful timing uncertainty; first explore the moment before an optional purchase.

**How to win:** A focused horizon, understandable obligation summary, corrections by the user, and explicit treatment of missing information rather than broad, opaque budgeting automation.

| ID | Choose | Instead of | Reason and revisit trigger |
|---|---|---|---|
| STR-01 | Next meaningful inflow as default horizon | Month-long budget as entry point | Matches the moment people ask; change if they keep asking about the whole month |
| STR-02 | Calibrated uncertainty | Single unqualified 'safe to spend' number | Trust outweighs superficial simplicity; change only if a single number can be made safe |
| STR-03 | Reviewable predictions | Autonomous money actions | Keeps people in charge; change if moving bills turns out to be the core need |
| STR-04 | Narrow customer/job focus | Serving every budgeting problem | Keeps the promise sharp; expand once people come back every pay cycle |

**Coherent chain:** A precisely timed customer question → a short horizon → limited set of obligations → human correction and uncertainty transparency → faster, more reliable decision.

**Sequence [not roadmap]:** Win the question before payday first. Then irregular income. Only then consider more scenarios or automation.

## 9. Outcomes, business logic, and measurement

**OUT-01 — Customer:** More accurate recognition of bills due before the next inflow, faster reconstruction of the situation, and appropriate uncertainty awareness.

**OUT-02 — Business:** Repeated, earned usefulness could contribute to product preference and long-term trust.

**How it adds up:** Surfacing and correcting expected bills (OPP-01/02/04) → greater job success (JOB-01) → better decision quality and lower effort (OUT-01) → higher customer trust/preference (OUT-02).

| ID | Signal | Operational definition | Baseline | Risk / countermetric |
|---|---|---|---|---|
| MET-01 | Decision comprehension | % answering scenario questions correctly about outstanding obligations | Not measured yet | Guessing / overconfidence |
| MET-02 | Trust calibration | % correctly distinguishing confirmed, estimated, and missing commitments | Not measured yet | False certainty |
| MET-03 | Effort reduction | Time and number of external checks needed to complete comparable decision task | Not measured yet | Users silently omitting checks they still need |
| MET-04 | Repeated usefulness | Self-reported and observed value across pay cycles | Not measured yet | Habitual anxious rechecking |
| MET-05 | Reliability | Rate and consequence of materially missed or incorrect obligations | Not measured yet | Financial harm |

**Targets:** Not set yet.

**Anti-metric:** Session frequency alone is insufficient; anxious repeated checking could signal the product is failing.

## 10. Experience philosophy and boundaries

| ID | Proposed principle | Meaningful tradeoff |
|---|---|---|
| PRIN-01 | Truthful clarity beats precision theater | Leave out an exact number we can't stand behind, even if it looks more useful |
| PRIN-02 | Explain consequential figures | Spend interface space on provenance before decorative detail |
| PRIN-03 | Let people correct the record | Accept review friction to avoid silently wrong inferences |
| PRIN-04 | Help without shame | Present funding gaps as information, not moral failure |
| PRIN-05 | Progressive depth | Lead with an understandable decision summary; allow drill-down for scrutiny |

**Character:** Calm, nonjudgmental, candid about uncertainty, respectful of agency.

**Anti-vision:** An automated financial authority that declares a purchase “safe” based on incomplete data, or manipulates customers into checking more frequently.

**Hard-boundary status:** No organization-specific legal, policy, or technical approval is documented. Sensitive data handling, accessibility, financial-impact review, and claims compliance need their actual owners and source references before production use.

## 11. Scenarios and strategic scope

**SCN-01 — The normal case:** Recorded balance $680; anticipated car payment $240, utilities $110; chosen buffer $100. Arithmetic remainder above these stated commitments and buffer = $230. **This $230 is neither a guaranteed balance nor authorization to spend; omitted items may change it.**

**SCN-02 — Missing linked account:** One recurring bill is paid elsewhere. Success means disclosing the coverage gap and avoiding a falsely comprehensive total.

**SCN-03 — Incorrect bill prediction:** A utility bill was already paid or is higher than expected. Success means easy review, correction, and explanation of what changed.

**SCN-04 — Irregular inflow:** The next payday cannot be reliably predicted. Success means honest uncertainty and a useful fallback, not a fictitious inflow date.

**SCN-05 — Obligations exceed funds:** Success means accurately communicating the shortfall without shaming or implying that visibility solves lack of money.

**Strategic non-goals:** Payment automation, transfers, bill negotiation, debt restructuring, comprehensive long-term projections, guaranteed fee avoidance.

**Different possible value mechanisms [not a chosen UI]:** Calendar/timeline of obligations, checklist of coverage, balance decomposition, guided decision scenario, or an uncertainty-first explanation. Compare before selecting.

## 12. What the bets rest on

| ID | We're betting that | Why we believe it | What would change our mind |
|---|---|---|---|
| BET-01 | The days before payday are a frequent, painful moment | That's when the balance and the bills disagree most | People rarely get caught out, or it costs them little |
| BET-02 | The next payday is a better horizon than a monthly budget | The question people ask is "can this wait until Friday?" | People keep asking about the whole month |
| BET-03 | A view that admits what's missing earns more trust than one clean number | One wrong "safe to spend" would lose people for good | People find the caveats more worrying than helpful |
| BET-04 | Correcting an estimate is easier than keeping a spreadsheet | It's one bill at a time, when it matters | Corrections pile up and people stop making them |
| BET-05 | Seeing the bills is the problem, not only paying them | The information exists, scattered across billers | People mostly want to move a due date |

**Sources:** None. This is a made-up example.

**The best case against us:** A calendar or a bank notification costs nothing and is already trusted. Or people may want to reschedule a bill, not see it more clearly.

## 13. Open questions and decisions

| Question | What it could change | Who decides |
|---|---|---|
| Is the job seeing the bills, or being able to move them? | The core problem and how we win | Product lead |
| Which view is easiest to understand: a timeline, a checklist or a breakdown of the balance? | The first experience | Product and design leads |
| How complete does the bill data have to be before we show a number? | The promise, and what we refuse to show | Product, data and risk leads |

**The next decision:** Whether to approve this bet: win the days before payday with a short, honest view of what's already promised.

---

### Framework influences, not product evidence

- Richard Rumelt, strategic diagnosis + guiding policy + coherent action: https://profilebooks.com/wp-content/uploads/wpallimport/files/PDFs/9781847657466_preview.pdf
- Roger L. Martin, Strategy Choice Cascade: https://rogerlmartin.com/thought-pillars/strategy
- Marty Cagan, vision vs strategy and four product risks: https://www.svpg.com/vision-vs-strategy/ and https://www.svpg.com/four-big-risks/
- Teresa Torres, opportunities → solutions → assumption tests: https://www.producttalk.org/opportunity-solution-trees/
- Strategyzer, customer jobs/pains/gains and value proposition: https://www.strategyzer.com/library/the-value-proposition-canvas
- Nielsen Norman Group, JTBD and research-grounded customer journeys: https://www.nngroup.com/articles/personas-jobs-be-done/ and https://www.nngroup.com/articles/journey-mapping-101/
