# Editable Figma export → designer refinement → fresh return

Figma is the final deliverable of the DESIGN phase. RETURN and HANDOFF are later re-entry
steps, not permission to continue automatically after exporting. The user edits in Figma;
Claude implements only after the user returns the chosen frame and approves scoped changes.

## 1. Capability and destination preflight

Inspect the actual connected tools, supported file types, permissions and installed official
Figma skills. Check read/write availability early, without mutating a file or interrupting
intake with setup work. Missing access does not block early ideation; disclose it and resolve
before export. A configuration entry, read-only get_design_context, or a desktop connection
is not evidence that writing to Figma works. Never invent a tool or its arguments.

Current official docs (checked 2026-10-29) describe these REMOTE-server routes:

| Available capability | Route and limitations |
|---|---|
| `use_figma` | Preferred: create native Figma Design frames/text/layout through the Plugin API, using installed `figma-use` instructions. Supports structured canvas editing and design-system reuse. |
| `html_to_figma` | Convert self-contained HTML into plain editable design layers, not automatically library components/variables. Use only after explaining and accepting this route; inspect and repair structure before declaring completion. |
| `generate_figma_design` | Capture live browser UI into editable layers; not automatic component/library reuse. Capture a clean view of each actual screen, not the review chrome or SVG/image screenshot. Requires an authorized temporary browser/capture setup. |
| Read-only tools, or no authenticated write route | Stop at export with a specific blocker. Ask to enable the official remote server or supported write-capable access. Do not claim success, install a third-party workaround, or substitute screenshots. |

Native write-to-canvas currently requires a supported plan, edit access and the remote MCP;
a Full seat is required for writing outside drafts. Recheck actual entitlement/docs when used.
The official plugin includes Figma's skills, but installing this Design Direction ZIP does NOT
install/authenticate that plugin. Ask before changing MCP/plugin configuration. Do not remove
an existing desktop server automatically; disambiguate the remote tools by their actual names.

Read the exact destination first: the user's Figma Design file/page link, or explicit consent
to create a new draft in the chosen account/team. Confirm scope in normal conversation:
"Add a new Design Direction page in this file containing these six options; leave existing
content and permissions unchanged." Choose a draft/duplicate rather than a shared production
library. Do not guess the account/team or silently create in a different destination.

## 2. Export scope and fidelity

- Options One–Five are the actual explored alternatives, not reconstructed summaries.
- Option Six is the latest agreed synthesis/refinement. Preserve the stored earlier rough
  synthesis locally; export its latest approved visual version when one exists.
- The first five can remain rough while Six is visually refined. Label fidelity accurately;
  never manufacture five polished variants simply to make the exports look alike.
- Default to one representative state for each. Include only already-approved decision-critical
  companions, separately labeled; no exhaustive state matrix or automatic extra designs.
- The designer may choose to finish visual work in Figma. Record explicit VISUAL deferral with
  their exact words, export the approved rough designs, and require a genuine RETURN review
  before any implementation. "Stop at structure" alone is not permission to write to Figma.

In the approved page create two clearly named areas: **01 · Alternatives — Options One–Five**
and **02 · Synthesis — Option Six**. Keep stable numbers/titles, for example
`Option Three — Institution Hub` and `Option Six — Synthesized Direction`.
Use the same frame dimensions for comparable base states unless a documented design reason
requires otherwise. Preserve stable section names as meaningful nested frame/layer names.
Put review annotations, rationale and state labels OUTSIDE the customer-facing screen.
User-facing headers need not use the annotation names.

Export native content directly from the actual plan/artifacts when possible. Plugin-API code
used through the MCP is design-authoring machinery, not native-app implementation. It does
not authorize writing app files or installing a React prototype. Load fonts available to the
Figma account before creating text. Disclose missing fonts and get an agreed replacement;
never outline text or upload font files to make it appear editable. Reuse existing components
and variables only when accessible and genuinely applicable. Do not invent library IDs or
unnecessarily detach components. Preserve editability without forcing over-engineered variants.

## 3. Definition of editable — verify each of the six

A successful tool call or a canvas screenshot is insufficient. Read back the created frame
IDs and inspect native node structure AND rendered appearance for every option:

- Copy is editable TextNodes, not paths, rasterized text or a single imported screen image.
- Containers, cards, controls and shapes are individually selectable/editable native layers;
  meaningful grouping is preserved. Actual photo/illustration fills may remain images.
- Sections retain stable names. Text can be edited; spacing, order and relevant sizing can be
  adjusted. Use sensible Auto Layout for repeatable groups, lists and primary containers.
- Check resizing/text wrapping and font availability. Do not claim Auto Layout is present
  merely because a browser export exists. Apply corrections within the authorized new page.
- Compare the result with the actual local option: content, hierarchy, viewport, important
  spacing, clipping, missing elements and critical state. Report any conversion differences.
- A FigJam diagram, Figma Make/code layer, screenshot, or a whole-screen flattened SVG does
  not meet this deliverable. SVG upload is only suitable for genuine vector artwork; do not
  use a picture of the included screens as a whole-screen editable-text substitute.

Prefer small scoped edits and readback. Avoid batch writes that silently truncate results.
Keep partial frame IDs in a progress log; when retrying inspect those nodes first. Do not
blindly duplicate six frames on every retry, overwrite designer edits, or delete old content.
If a frame is incomplete, mark it partial and repair or explain the blocker. Record completion
only when all six pass. If the connected tools cannot inspect required structure, state that
verification is pending; do not certify "fully editable" based on appearance alone.

Use [figma-export.md](../templates/figma-export.md) and the machine record
[figma-export.json](../templates/figma-export.json). Record actual file/page/frame links,
option IDs, source artifact/hash/revision, fidelity, section names, actual MCP inspection
references, and known issues. Complete checks are attestations, not an independent remote audit.

With helpers, validate and submit the FIGMA artifact directory containing `figma-export.json`.
The ledger requires all six, valid matched Figma node links and editability evidence. It hashes
LOCAL records only; it cannot prove what is in a remote file or authenticate a human.

## 4. Stop for the designer — no automatic build

Present the six frame links and a brief quality report. Say where the recommended Sixth is,
that the five alternatives remain available, and that the designer can edit any frame or
make a working duplicate. Do not create a seventh concept by default. Preserve local export
snapshots; do not keep re-exporting after manual edits. Exporting never changes sharing access.

Ask the user to review receipt/editability; after confirmation record FIGMA approval. Then
wait at RETURN with action `awaiting_designer_refinement` in SESSION.md. The user may return
immediately and confirm the export plus supply the final frame in one message; separate
records still distinguish export receipt from final design approval. Never create approval
text for them. Do not prepare an app implementation from the unrefined export in the meantime.

Provide the [return prompt](../prompts/RETURN_FROM_FIGMA.txt). The return need not be the
sixth exported node: the user chooses the exact frame, including a duplicate in another file.

## 5. Return from Figma — fresh design authority

On the user's return, read the exact linked frame through the currently available MCP. Use
current `get_design_context` and `get_screenshot`, or equivalent native inspection available
in the actual connection. Large files: inspect the selected frame and children in bounded
chunks; do not blindly fetch the whole page. Do not claim access merely because a link exists.

Capture a dated local snapshot of the returned frame's actual structure/content and visual
reference, with exact node/file identity and source revision/version when available. A
screenshot alone is not enough to reconstruct typography, variables, component links and
layout rules reliably; read the structured content too. Never overwrite the FIGMA export
record or pretend human modifications are accidental drift to repair.

Compare the returned frame with its exported source when identifiable. Summarize only the
meaningful changes: hierarchy, named sections, copy, controls, spacing/tokens, interactions
and data implications. Distinguish "observed in Figma" from inferred behaviors. The returned
frame is the candidate source of truth, not a reason to silently discard confirmed business
requirements or earlier customer-task constraints. Ask only about material conflicts.
Where the frame drops or reverses something already decided, the decision is the default. Show
those together as one list and ask once, such as "Put these four back?" Don't go through them
one by one, and don't make the user defend a decision again.

When a human edit changes structure, perform a focused task recheck and record the newly
approved decision at RETURN, explicitly superseding the prior affected design decisions.
Preserve old approvals as history; the new RETURN approval governs the build. For a broad
problem/outcome change, offer reopening BRIEF/STRUCTURE instead of quietly stretching scope.
This does not require rerunning the five-option review for a small visual refinement.

Fill [figma-return.md](../templates/figma-return.md) and [figma-return.json](../templates/figma-return.json).
Include the hash of the frozen export record and a local snapshot file/hash in the RETURN
artifact submission. Validate with `scripts/figma_records.py` or let studio.py validate at
submission. Show the readback and ask for confirmation of this exact frame as implementation
source. This is design acceptance, not permission to write app files.

Record any rule the changes settled in `decisions.md`, and list the files that now disagree. See
the entry skill's **Rules agreed in design go back to the strategy**.

Check the frame against `design-spec.md` and show the lines it changed in the same message that
asks for confirmation. Once confirmed, fix those lines and record them, as the entry skill's **Keep
the design spec true** describes.

Once confirmed, also replace the one "Current design" link in INDEX.md and SESSION.md, as the entry
skill's **Where the design is saved** describes, and give the user that link.

## Scoped changes to a previously accepted frame

Follow [focused refinement](focused-refinement.md) for a bounded designer-requested change.
Once RETURN has been accepted, any agent change needs separate design-write permission,
reopening RETURN and revoking downstream HANDOFF/build scope. Freshly inspect the current
frame and retain the old snapshot. Never replace the human-refined authority with old local
Option Six. A targeted RETURN refinement does not force six new alternatives or overwrite
the historical six-frame receipt. Approve the freshly inspected changed result before HANDOFF.

## 6. Later build execution

Only now prepare HANDOFF from the fresh returned frame; see [native handoff](native-handoff.md).
Bring forward original tasks, research and required states alongside the updated design.
Use genuine code mappings when available, but do not treat generated web React/Tailwind as
production React Native. Map to the actual Expo/native codebase and its accessibility rules.

After HANDOFF approval request separate exact-file implementation authorization. Immediately
before executing it, re-read/recheck the selected Figma frame (or documented revision) and
compare against the accepted RETURN snapshot. The local ledger cannot detect remote edits.
Any meaningful change requires a refreshed RETURN review/HANDOFF and renewed write scope;
no unnecessary six-concept restart. If freshness/access cannot be verified, stop and explain.
Do not overwrite manual Figma edits as part of implementation unless expressly authorized.

## Official sources

Checked 2026-10-29. Names and entitlement may change; actual exposed schemas control execution.
- https://developers.figma.com/docs/figma-mcp-server/write-to-canvas/
- https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/
- https://developers.figma.com/docs/figma-mcp-server/code-to-canvas/
- https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/
- https://help.figma.com/hc/en-us/articles/39166810751895-Figma-skills-for-MCP
