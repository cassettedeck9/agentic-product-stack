# Native handoff and separate implementation authorization

Build a handoff only after FIGMA export and an approved RETURN review of the designer's
freshly inspected final Figma frame. VISUAL/Option Six approval or a Figma link alone is not
authority to start implementation. A visual deferral permits rough export for manual work;
it does not bypass the Figma-return gate. See [Figma round trip](figma-roundtrip.md).

Use the returned frame as the current design authority, preserving confirmed customer tasks,
data semantics and required behaviors. Record exact node/file link, observed-at time, local
snapshot/hash and any remote version available. Explicitly identify superseded local design
decisions. Resolve material conflicts with the designer; never silently revert human edits.
Do not implement with unresolved blocking design/technical uncertainty.

Inspect the actual React Native/Expo project read-only when it exists. Record current
framework/navigation versions, token/component conventions and constraints; use official
version-appropriate docs. Do not prescribe an unverified upgrade or library just to fit the
skill. In the absence of a project produce a portable plan, not invented app paths.

Use [handoff template](../templates/handoff.md): approved artifact revisions; customer tasks;
section-to-native component map; domain object/action scope; loading/empty/offline/error and
other relevant states for the SELECTED design; accessibility names/roles/focus; dynamic text,
keyboard, safe areas and platform navigation; data contracts; exact proposed files; tests;
known risks and ownership. A browser screenshot is not proof of native behavior.

State coverage now is separate from early exploration. Specify what is actually needed without
forcing the designer to inspect a giant menu. Privacy/security copy must match confirmed
behavior. Removing a connection, hiding an account, deleting data and canceling a payment are
not interchangeable concepts; confirm their real semantics with implementation owners.

## One build spec, written after the design

The build spec starts from two things that agree: `design-spec.md`, brought in step with the final
frame, and the frame itself. Check that the design spec's status says it matches the final design.
If someone brought an earlier specification, reread its current version and comments, keep its
nonvisual goals, data rules, authorization constraints, exclusions and acceptance checks, and list
what the design changed. Don't keep two versions. Resolve requirement
conflicts explicitly with the owner; do not treat Figma edits as automatic approval to change
product scope. Record which requirements changed, and keep unresolved blockers visible.

Give whoever writes the build spec the design spec, the final frame, `decisions.md` and that list,
then follow the configured tracker conventions. Do not duplicate conflicting build plans across artifacts.
Codex may prepare the spec and Claude Code may ticket/build from it without repeating intake.
Publishing follows the user's existing authorization; if blocked, supply an unsaved amendment
and state what remains unsaved. Handoff/spec approval still does not itself authorize app edits.

## Authorization

First approve HANDOFF. Then ask for separate authorization naming the exact app files and
allowed actions. No app edits, dependency installs, commits, deployment, real bank calls or
secret access are implicit. A design-only user can stop here.

With the helper, AFTER an actual authorization:

```
python3 "<skill-root>/scripts/studio.py" authorize --workspace "<workspace>" --revision 1 --project-root "<app-root>" --file "src/screens/Example.tsx" --evidence "<actual user authorization>"
python3 "<skill-root>/scripts/studio.py" check-path --workspace "<workspace>" --path "src/screens/Example.tsx"
```

Replace example paths with the actual approved file list. The helper records/checks scope
and changes no app files. It does not enforce operating-system or tool permissions. If scope
expands, stop and obtain new permission. Any reopened design approval revokes the recorded
implementation authorization. In manual mode record the same exact scope and limitations.

Immediately before app writes, recheck the current Figma source against the accepted RETURN
snapshot. Local integrity does not detect remote edits. If it changed materially, reopen
RETURN, refresh the plan and obtain renewed authorization. If it cannot be read, explain the
blocker rather than building from stale exports. Do not write back to Figma without permission.

After implementation, report actual test/build/device results, remaining gaps and any differences
from the approved design. Do not label untouched or untested capabilities as completed.
