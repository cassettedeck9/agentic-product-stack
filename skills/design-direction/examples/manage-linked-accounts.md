# Example: Manage Linked Accounts, starting with an idea

Everything here is illustrative: fictional institutions, synthetic dictated feedback and
proposed behavior. No real customer, app, Mobbin source or live approval is represented. The
JSON plans are rendering/test fixtures, not preapproved designs to substitute for a real project.

## 1. Start without a wireframe

User: "I need a place where customers understand which banks they connected and manage those connections."

Claude: "Tell me about what the customer should be able to understand or accomplish when they come here."

A long answer may mention monitoring, stale data, recovery, adding an institution and not
wanting balances here. Claude extracts those details, preserves nuance, and asks only the
next unanswered open question. It does not display four options or ask for a Figma export.
After no more than six questions, it writes a one-page design spec, shows it in a few lines with the searches it would run, and asks once:
"Shall I go ahead and draw five?"

Illustrative design spec, in short: existing customers need to see their linked accounts, understand connection
health, resolve issues, and find management controls. Linking another institution is accessible.
Essential: institutions/accounts, status scope, next action and management discoverability.
Secondary: access explanations and removal consequences. Excluded: account balances, spending
insights and a generic account-opening funnel. New customers also need a clear first-link path.
Account-versus-institution action semantics remain a technical assumption to confirm.

## 2. Targeted research and inspiration

Investigate object relationships, recovery scope and disclosure. Keep seven lenses in the
background; no forced seven-report output. Propose direct bank-connection management,
adjacent connected-app management and analogous device-health management searches.
The yes to the design spec named these searches, so there's no second pause. Inspect actual available Mobbin tools and images. Record
source limitations. Without access, explicitly ask to use a heuristic-only exercise; do not
pretend the sample concepts came from Mobbin.

Use two passes: first ask what information and next action make connection management useful;
then inspect how grouping, disclosure and action placement make those tasks understandable.
For each actual reference, retain an accessible visual/flow link, experience insight, structural
insight and limitation. A still screenshot cannot prove the reconnect flow works.

Illustrative reasoning (ideas, NOT observations from real Mobbin searches):
- Borrow a connection-level grouping principle if it clarifies action scope.
- Adapt an attention area so it does not repeat the same bank issue under every account.
- Reject a persistent desktop side panel for this mobile structure, while investigating whether
  a clearly reachable detail view serves the same task.
Use real source IDs only after inspection. Do not turn these examples into mandated findings.

At REFERENCES, curate the actual inspected examples and propose:
One — Familiar List; Two — Attention First; Three — Institution Hub; Four — Control First;
Five — Overview Then Detail. Draw them next, under the same yes, and say what shaped each one.

## 3. Five rough options, one shared scenario

The sample plan [linked-accounts-plan.json](linked-accounts-plan.json) uses Cedar (two
accounts, needs attention) and Harbor (one account, healthy). It explores account-first,
recovery-first, institution-first, control-first and progressive-disclosure structures.
All use the same four essential requirements and fictional account fixtures.

Shared must-solve brief: R1 identify accounts/institutions, R2 understand connection issue
scope and recovery path, R3 discover linking another institution, R4 find management details.
These are illustrative proposed priorities; the live user must confirm them. May vary:
organizing principle, prominence, grouping and disclosure. Deferred: balances, spending
insights, detailed loading/confirmation states and styling. No option gains a new capability
or loses a task merely to make its layout more attractive.

Before comparison check the actual paths: for example R4 may sit in Management Details in
One, or an explicit institution-details entry in Three. Declaring `covers: R4` alone does not
prove the wire actually provides that path. An appealing new feature is proposed separately;
it is not silently added to only the favorite option.

Annotations are Overview, Connection Health, Accounts, Link Account and Management Details.
A concept may merge health into institution grouping or omit a redundant overview; consistent
names do not force identical layouts. No polished buttons, five-state dropdown, picker or
simulated reconnect action is included. Default: zero extra exploration state wires.

Show all five, then focus Option One and invite an open-ended review. Stop for dictation.

## 4. Narrated review, not component shopping

Illustrative user comments:

- One: "The Overview feels quiet and clear ... Keep accounts grouped by institution in the new direction."
- Two: "Connection Health is helpful ... Only elevate the warning when there is an actionable issue."
- Three: "Definitely keep the institution grouping ... Recovery should stay visible at the bank level."
- Four: "Put access and removal details in a secondary place that is easy to find."
- Five: "The counts might repeat what I already see ... Don't make me go into a bank's detail page to add a different bank."

The complete synthetic messages and classifications are in
[linked-accounts-reviews.json](linked-accounts-reviews.json). The uncertainty about counts
is not transformed into a hard remove requirement. A preference for a quiet Overview is not
permission to copy it unchanged. Readbacks are short; no per-comment approval ceremony.

## 5. Synthesis brief and explicit pause

Propose: institution groups, a conditional actionable health message, quiet orientation,
linking available on the main page, and secondary discoverable management details.
Explain the tradeoff: avoid redundant warnings while keeping recovery scope obvious.
Account for each explicit direction with feedback IDs F2, F3, F4, F5, F6 and F8.

Ask for approval of this interpretation. DO NOT render Option Six merely because all reviews
are present. The example sixth plan is supplied only to illustrate the later artifact format.

## 6. Option Six and task walkthrough

After a real approval in a live session, draw the coherent rough direction. The illustrative
[option-six-plan.json](option-six-plan.json) shows grouped accounts and visible bank-level
recovery, with secondary management details. Show it and pause for the designer's reaction.

Walk through: find Cedar savings; understand that Cedar's connection issue affects two
accounts; find its recovery action; add a new bank without entering an existing bank's detail;
find where to review management consequences. The fact that real reconnection updates both
accounts must be confirmed with the actual integration; the wire does not prove it.

The new-customer task requires one critical companion for the selected direction: No
connections yet. It is not added to every original option. Confirm the first-link path and
necessary access explanation without a large state menu. Other implementation states remain
in the selected design's deferred backlog.

When the designer agrees to any structural fixes, show the updated rough wire. Request
STRUCTURE approval and explicit permission to proceed to visual design. "Approve structure;
stop here" ends the session without generating a high-fidelity screen.

## 7. Visual design, only when authorized

Use actual tokens/platform constraints and focused visual inspiration. Continue narrated
section-based critique. Show approved fixes in a new revision before final visual approval.
Do not start building. Request a Figma Design destination and write scope, then export all
six options: five rough alternatives plus the current synthesized direction. Preserve names.
Inspect every frame for live text, native UI layers, Auto Layout/resize behavior and visual
fidelity; a PNG is not the deliverable. Supply frame links and stop for manual refinement.

## 8. The designer's Figma pass

User edits Option Six or duplicates a different option; this is allowed. The skill keeps the
export record as history and waits. Illustrative later message: "Here's my final frame. I
removed the overview count, adjusted grouping and simplified the connection warning."

Read the linked node afresh through Figma MCP, including actual structure and screenshot.
Summarize what changed, perform a focused task recheck if grouping changed, and ask for
confirmation of the selected frame as implementation source. Do not rebuild the old local
Option Six or assume those example changes actually occurred.

## 9. Later build preparation

After RETURN approval prepare the native handoff from that accepted frame, with relevant
state coverage for this one design. HANDOFF approval still does not authorize app writes;
obtain a separate exact-file scope and recheck the live Figma frame before executing it.

At no point should synthetic example comments or implied approvals be copied into a live ledger.
