# Authoring sources and limits

Checked October 29, 2026. These references informed package compatibility and integration
instructions; they do not certify the example screen or prove this workflow is optimal.
The workflow, templates, renderer and example are original package assets. No third-party
skill text, screenshots, fonts or audio are redistributed.

- Claude Code skills: https://code.claude.com/docs/en/skills
  Consulted for entry-file structure, supporting resources, standard upload frontmatter,
  scope/name conflicts and account-synced skills. Use the installed runtime's current behavior.
- Claude Help, custom skill creation: https://support.claude.com/en/articles/12512198-how-to-create-custom-skills
  Consulted for a named skill folder inside a ZIP and upload testing. This package uses
  uppercase SKILL.md, compatible with the Agent Skills/Claude Code convention.
- Claude Help, using skills: https://support.claude.com/en/articles/12512180-use-skills-in-claude
  Consulted for upload, enable/disable/delete and account sync guidance. Interface labels may
  differ. Uploading does not install Mobbin, Figma or app dependencies.
- Mobbin official search guidance: https://raw.githubusercontent.com/mobbin/skills/main/skills/search/SKILL.md
  Consulted for task-focused search descriptions and inspecting available screen/flow tools.
  The live installed schema and current provider instructions take precedence over examples.

Only Agent Skills-standard frontmatter fields are used in the upload archive. No automatic
shell injection, pre-approved tools, hooks, agent forks or external packages are configured.
Local Claude Code-only options may be configured separately by the user, not silently added
to an account-upload package. No live Claude, account upload, MCP or Figma test was run here.


## Figma additions in 2.1.0 (checked October 29, 2026)

- https://developers.figma.com/docs/figma-mcp-server/write-to-canvas/
  Native canvas editing, Auto Layout/components, plan/edit access, account-font constraints,
  draft/duplicate safety and beta-quality limitations.
- https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/
  Actual tool roles: use_figma, html_to_figma, generate_figma_design, design-context and
  screenshot reads. Tool names are guidance, not invented callable schemas.
- https://developers.figma.com/docs/figma-mcp-server/code-to-canvas/
  Editable captured layers versus design-system-native structures; remote-only write routes;
  final frame link can return to the agent for later implementation.
- https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/
  Official remote server/plugin setup. No account/plugin installation is performed here.
- https://help.figma.com/hc/en-us/articles/39166810751895-Figma-skills-for-MCP
  Official figma-use and other Figma skills; reuse installed guidance rather than copying it.

The new code validates local export/return records and gate ordering; it cannot connect to,
read, write or certify a remote Figma file on its own. Live editability and MCP execution
must be checked in the user's authenticated Claude Code environment.

- https://developers.figma.com/docs/figma-mcp-server/structure-figma-file/
  Named layers, Auto Layout, components, variables and resizing checks support the return
  handoff. These are export quality requirements, not proof that all generated code works.

## 2.2.0 provenance and compatibility check

The user approved workflow recommendations 1, 3, 4 and 5 from the preceding discussion, but
not recommendation 2. These are authored workflow choices, not empirically validated claims
about design outcomes. No transcript text or third-party screenshots are bundled. This release
does not claim the second requested video was transcribed or analyzed.

Rechecked October 29, 2026:
- https://support.claude.com/en/articles/12512198-how-to-create-custom-skills
  Upload ZIP root/metadata and progressive-disclosure guidance.
- https://code.claude.com/docs/en/skills
  SKILL.md entry point, supporting files and command invocation.
- https://developers.figma.com/docs/figma-mcp-server/write-to-canvas/
  Native editable design structure and scope of remote authoring; no live call here.

These checks are documentation review, not proof of live upload, authenticated tool access
or model adherence. Research and refinement records are not evidence of real customer testing.
