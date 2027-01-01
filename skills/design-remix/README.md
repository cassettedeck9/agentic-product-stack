# Design Remix

**Turn a competitive inventory into strategic options.**

A reusable skill for surveying a product space, seeing the strongest competitor ideas in your own design system, and remixing them into new directions with a clear strategy behind them.

## Where it fits

**Product Foundations → Product Narrative (when useful) → Design Remix → Design Direction → Design-to-Build Handoff**

Design Remix looks across a whole product space and starts from what already exists. Design Direction goes deep on one defined design problem and develops five new structures. Use either on its own, or feed a remix into Design Direction.

## The process

1. **Scope** the feature areas, competitors, sources and design system.
2. **Inventory** the competitive space and mark up the screens.
3. **Pick** the screens worth translating.
4. **Translate** each one-to-one into your design system.
5. **Remix** the best parts into four new pages, each with a different way to win.
6. **Capture the strategy:** what is proven, what you will do better, and which new bets are worth exploring.
7. **Edit** the remixes into one coherent direction.
8. **Hand off** to deeper design work.

It records what you agree in your project's `decisions.md`, and corrects the files that disagree after one yes.

Steps 2 to 5 are deliberately model-driven to get ideas out. Step 6 is yours.

## Use

Install the complete folder, then ask:

> Use Design Remix. I'm exploring [feature area] for [product and customer]. Look at [competitors], use our design system at [location], and start with the inventory.

In Claude Code, invoke `/design-remix` once installed. 

## What you need

- **Reference screens:** your own screenshots, or a separately connected and authorized library such as Mobbin. This skill does not include or grant access to one.
- **A design system source** before translation: tokens, components, code, a Figma library or representative screens.

Default output is static HTML and Markdown. Editable Figma export is not part of this version.

## Complete package

- `SKILL.md`: the workflow, checkpoints and working rules.
- `references/`: guides for inventory, translation, remixing, Proven, Better, New, and recording decisions.
- `templates/`: scope, inventory, translation record, remix record, strategy brief and handoff.
- `examples/`: a fictional BillWise walkthrough.

## Install

Copy this whole folder to one of these places, then start a new session:

- `~/.claude/skills/design-remix/` to use it in every project on your computer
- `<your-project>/.claude/skills/design-remix/` to share it with one project
- `<your-project>/.agents/skills/design-remix/` for Codex

## Credit

"Proven, Better, New" is a product framework popularized by Mark Pincus, founder of Zynga. This skill applies the idea to design exploration in its own words and implies no endorsement. See [the guide](references/proven-better-new.md) for sources.
