# Design-to-Build Handoff

**Keep the design intent. Make the handoff verifiable.**

A reusable skill for packaging an approved design into a versioned, agent-neutral input for technical specification. It follows Design Direction. It does not replace discovery, design exploration, or implementation planning.

## Where it fits

**Design approval → Design-to-Build Handoff → repository-aware specification → spec approval → tickets → build → fidelity review.**

The design agent captures experience decisions, interactions, data semantics, references and acceptance criteria. The receiving engineer inspects the actual application and owns architecture, technical tradeoffs and implementation planning. Matt Pocock's engineering skills are separate dependencies, not bundled or automatically invoked.

## Use

Make the complete folder available to the agent and ask:

> Package this approved design for Claude Code using the Design-to-Build Handoff Skill.

The same contract can be received by Codex or a human engineer. The included Claude Code prompt is an adapter, not a dependency of the design contract. In another host, follow the installed skill's actual invocation mechanism rather than assuming slash commands transfer.

## Complete package

- `SKILL.md`: instructions, approval boundaries and truthful delivery rules.
- `assets/`: design contract, decision log, receiver prompt, manifest and visual QA templates.
- `references/`: quality gates and data-integrity guidance.
- `scripts/validate_package.py`: offline structural checks; Python 3.10+ recommended, standard library only.

Install the entire folder. Generated feature packages belong in their application repository, for example `docs/design/<feature>-vN/`, not in this reusable skill.

## Check a package

```bash
python3 <skill-folder>/scripts/validate_package.py path/to/your/package
```

A pass only means the files are complete and match. People still check that the design was approved, looks right and can be built. If something is missing, it says `BLOCKED_ASSETS` instead of pretending the package is ready.

## Install

Copy this whole folder to one of these places, then start a new session:

- `~/.claude/skills/design-to-build-handoff/` to use it in every project on your computer
- `<your-project>/.claude/skills/design-to-build-handoff/` to share it with one project
- `<your-project>/.agents/skills/design-to-build-handoff/` for Codex
