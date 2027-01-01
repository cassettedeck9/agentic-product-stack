# Updating Design Direction safely

2.2.0 is a complete replacement, not an appended prompt. Keep the name `design-direction` and
confirm the loaded metadata/body says `2.2.0`. Do not merge retired v1 assets, state controls
or old native-handoff instructions into it. Replacing the skill does not migrate workspaces.

## Account upload and local files

Keep the old ZIP as backup. Replace the old personal uploaded skill with the complete new ZIP.
If no replacement action is available, remove only that personal skill entry and upload/enable
the new archive. Do not delete app files or `.design-direction/` workspaces. Avoid two enabled
versions; start a fresh session and confirm the loaded version. See [installation](../README.md#install).

A same-named local skill may take precedence. Inspect `/skills` and its origin; use the
qualified account-synced name when appropriate. Back up an old local installation OUTSIDE
skill-discovery directories, then replace its whole folder only with user permission. Do not
edit synced cache files. No MCP, Figma, app or workspace changes run merely from uploading.

## Existing 2.1.0 work: schema 3 stays compatible

No migration is required. Read the existing ledger and verify its real artifacts as usual;
loading this release must not mutate it. Note package version 2.2.0 in SESSION without changing
historical approvals or the recorded version of old events. New workspaces use version 2.2.0.

Use the new research distinctions and shared priorities when those stages are still open.
For already-approved research, reuse valid evidence and summarize it in the current unapproved
artifact only if helpful. Do not rewrite frozen sources or require a retrospective research
ceremony just to fill new fields. Changed outcomes or requirements need an explicit reopened
decision, while unchanged approved work does not. The focused-refinement helper records its
baseline, consent and downstream revocation under 2.2.0 without inventing previous approvals.

## Existing 2.0.0 work: explicit upgrade, no repeated design exercise

The new helper uses schema 3 with FIGMA and RETURN between VISUAL and HANDOFF. A schema-2
ledger must not be renamed by hand or interpreted as having already approved those stages.
With the user's explicit consent, run the included migration:

```
python3 "<skill-root>/scripts/studio.py" migrate-v2 --workspace "<workspace>" --evidence "<actual user consent>"
```

The helper verifies schema/version, old order and local artifact integrity. It writes an
exact backup to `migrations/v2.0.0-original-state.json`, preserves unchanged BRIEF through
VISUAL history, adds pending FIGMA and RETURN gates, and revokes old HANDOFF and native-write
authorization. Old handoff snapshots remain; new submissions use higher revisions. It does
not edit designs, export to Figma or create user approvals. It refuses corrupt/stale inputs,
a second migration, or a preexisting backup; resolve those issues rather than force overwrite.

A paused workflow stays paused. Read status and resume only at the user's request. Update
SESSION.md to version 2.2.0/schema 3, add the Figma fields, and keep existing intake/review notes.
Do not re-ask the six intake questions, rerender all five options or repeat accepted critique
merely because the package changed. Reuse the approved artifacts; new Figma destination and
export/return decisions are genuinely new. Never import sample fixture approvals.

Without executable helpers, preserve the old manual record and create a clearly versioned
2.2.0 session entry. List what remains approved, the two new pending steps, and revoked build
scope, with the user's actual agreement. Disclose that this has no runtime integrity guards.

## Existing v1 or unknown work

v1's numbered gates and medium-fidelity gallery are not equivalent to the v2 workflow. Preserve
the old workspace; with permission start a separate workspace and bring forward useful briefs,
research and feedback as historical evidence. New approvals stay pending. Do not require a
new interview for facts already answered or promote old polished screens into an approved
rough structure. Unknown schemas require inspection, not guessed conversion.
