# Task walkthrough before visual design

Use the approved design spec's customer situations, not new invented tasks that make the layout look
good. Start after Option Six has been shown and the designer has had a chance to react. A brief
approval to walk through tasks is conversational, not a new formal ledger milestone.

For each main task, identify entry conditions, what the customer sees first, needed information,
action path, expected outcome and failure/recovery issue. Trace these through named sections.
Record a concrete structural observation rather than a generic score. Distinguish pass on paper,
barrier, assumption, and needs customer testing. This is a heuristic/task review, not a usability
study and not evidence that actual users completed anything.

When a critical state exposes a structural weakness, draw only the relevant companion. Do not
expand every original concept into all states. For example, a first-time task may require an
empty-state wire for Option Six even if the original comparison used populated connections.

Then have a separate AI walk the same tasks. Give a helper (a subagent) that hasn't seen this
conversation [the judge's note](../templates/judge.md) with only the current wire and the approved
design spec. Compare its paths with yours, and add what it found to the walkthrough, marked as the
judge's. Where it couldn't finish a task that you could, treat that as a barrier until the wire
shows otherwise. Its findings are proposals for the designer, never changes or approvals. Run it
again after agreed changes to the structure. If the app has no helpers, go through its questions
yourself and tell the designer that nobody else checked it.

Propose structural fixes and explain their impact. Get agreement before applying changes to
the selected structure; then show the actual revised wire. Reopening a substantial upstream
assumption or explicit synthesis direction requires returning to the relevant checkpoint.

In focused refinement, review the changed section/path and the essential tasks that depend
on it rather than rerunning every early activity. Reuse the shared requirements; a new feature
or changed outcome needs an explicit scope decision. This does not replace customer testing.

When the project has `synthetic-users/users.md`, usually in the product's `research/` folder,
read it and walk the main tasks as those people too. Give each one a situation, such as in a
hurry or using one hand. Label what they do as synthetic and a gut check. Their file says
where each line came from. Never edit it because of a walkthrough.

## Structural decision

First record any rule the user agreed along the way, as the entry skill's **Rules agreed in
design go back to the strategy** describes.

Use [structure](../templates/structure.md) and [task walkthrough](../templates/task-walkthrough.md).
Approval covers outcome, content, hierarchy, key actions, critical states and acknowledged
assumptions. Mark which aspects are fixed and what is open for visual exploration.

Ask one natural checkpoint question: "Is this the layout to take into visual design?" Say
beside it that a yes covers both the layout and starting on the look.
If the user only approves the layout, stop there; do not infer permission to start on the look.
The user can finish the engagement with an approved rough wire and never build a prototype.
