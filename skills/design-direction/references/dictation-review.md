# Narrated critique and synthesis

The user speaks or types freely. The assistant does the classification; the user must not
fill out a table, choose components, assign scores or answer every section in order.
There is no audio capture or transcription service in this package. Use the user's supplied
message, including text they dictated through their normal interface.

## One option at a time, flexible order

Show the current wire and its section names. Ask:
"Talk me through Option Two. What works, what does not, and what would you like carried into
the next design? You can refer to the overall structure or any named section."
Stop and wait. Do not ask a checklist of separate section questions. Accept comparisons,
long answers, uncertainty and contradictions. The user can review all five in one message,
return to a previous one, change order, or explicitly skip an option. Track coverage behind
the scenes. Silence is not a skipped review.

After each review give a brief readback, ordinarily two or three sentences, and invite
correction without demanding a new approval gate. Acknowledge the actual interpretation,
not "great feedback" followed by an unexamined next option. Keep unresolved material
ambiguities, but do not interrupt every nuance with a question.

## Capture model

Use [review records](../templates/reviews.json), or an equivalent structured section in the
project notes. Preserve the actual dictation text or a stable message reference plus relevant
verbatim excerpts. Do not store credentials or unnecessary personal information. Record which
option revision was visible. Each feedback item has an ID, scope, user wording, interpretation,
strength and intended treatment:

- `direction`: explicit requirement or prohibition. "Keep institution grouping" / "Don't show balances."
- `preference`: positive or negative reaction, not automatically a hard requirement.
- `uncertainty`: tentative idea, open question or unresolved reference.

Classify treatment as keep, change, remove, explore or unresolved. These fields organize the
assistant's notes; NEVER display them as required user response choices. A later correction
supersedes prior feedback explicitly; keep the old record and supersession link. Never silently
rewrite the transcript. Don't classify "I like it" as "include unchanged."

For a cross-option statement, store it once with scopes identifying all affected option/section
references. Attribute it to the actual message. If the user says "the panel at the top," map it
to a named section only when unambiguous; otherwise ask a short targeted clarification before
letting that interpretation determine synthesis.

The optional `scripts/reviews.py` validates record completeness and source excerpts. It cannot
understand speech, judge interpretation, or verify identity. An explicit skipped review needs
its actual user request. All five slots must be reviewed or explicitly skipped before the
synthesis brief is submitted; never fabricate missing preferences.

## One consolidated brief, then approval

Use [synthesis brief](../templates/synthesis-brief.md). State the proposed organizing principle,
explicit must-carry/must-avoid directions, preferences to reconcile, conflicts, and unanswered
questions that could change the design. Include feedback IDs and originating sections behind
the scenes. The summary should be short enough to dictate a correction to easily.

Resolve conflicting preferences with design judgment and explain the tradeoff. Do not override
explicit direction silently. When a preference conflicts with an approved requirement, flag
it and ask which assumption to revise. External references cannot outrank the user's goals.
Do not create Option Six while this brief is awaiting approval.

## Coherent Option Six

After approval, create ONE new rough wire. Keep section names stable where purposes remain the
same. Provide a compact feedback-to-design mapping: carried forward, adapted, not included and
why. This mapping should account for every explicit direction, and explain meaningful adaptations
of preferences. Do not imply that a recommendation is final merely because it synthesized all
comments. Show Option Six, pause for reaction, then complete the task walkthrough before visual
work. Later dictated visual critique can reuse this method without generating five more options
unless requested.
