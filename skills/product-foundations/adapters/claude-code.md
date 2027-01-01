# Claude Code adapter — same canonical Skill

The installed Claude Code skill uses the **same exact** `SKILL.md` and supporting references. No duplicate companion-skill instruction set is necessary.

- Copy the **entire** `product-foundations/` folder into `<repo>/.claude/skills/product-foundations/` (project-specific), or `~/.claude/skills/product-foundations/` (personal). This results in `<repo>/.claude/skills/product-foundations/SKILL.md`.
- In Claude Code, use `/product-foundations` to conduct discovery, check existing foundations or apply them to a proposed design/build task. Claude Code may also select a Skill based on context.
- The repository, **not** the Skill's examples folder, is the source of truth for your actual strategy. Keep approved files in `docs/product-wiki/` (see `../references/handoff.md`).
- For a build task, supply the product/feature name. Ask Claude to read both feature and parent foundations and summarize intent, strategic boundaries, and open questions before touching the code.
- The Skill does not change the repository until you authorize a write, and it must not commit/push without permission. It must ask before changes to the approved strategy.

Docs: https://code.claude.com/docs/en/skills
