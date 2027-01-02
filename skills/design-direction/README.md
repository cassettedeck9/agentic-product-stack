# Design Direction

**Explore the possibilities. Keep the design yours.**

A designer-led way to get from a design problem to a finished screen. AI researches and draws five layouts, you critique them, and together you shape a sixth.

## The experience

- Begin at **product-wide**, **end-to-end feature**, or **bounded experience** scope. Read linked strategy and any applicable specification; no starting wireframe is required.
- Ask no more than **six adaptive, open-ended questions** one at a time; respect prior decisions.
- For an experience you want to be the best at, or when there's a real choice, **compare two or three flows** first. Each one shows its screens, what's on them and where each tap goes, in plain words. Everything else goes straight on with one flow.
- Write a one-page **design spec**: who it's for, the key moments, what each screen needs and what's out of scope. One yes covers it, the research and the five layouts.
- Research **experience/content** and **structure/presentation**, using authorized reference tools and direct, adjacent, or analogous examples; make borrow/adapt/reject choices explicit.
- Develop **five meaningfully divergent structures** from the same essentials, drawn side by side as **detailed black and white screens**; capture narrated critique and obtain synthesis approval before drawing **Option Six**.
- Check real customer task scenarios, obtain distinct visual-work approval, refine and conduct embedded design critique.
- When a write-capable Figma connection is available and authorized, export the six actual options as **editable design layers**, verify the result, and stop for human fine-tuning.
- On return, freshly inspect the chosen final frame, bring the design spec in step with it, and prepare a build handoff. **No app writes are authorized by design approval alone.**

## Usage

Type `/design-direction` in Claude Code, or ask Codex to use the Design Direction skill. Session work is saved in your project, in the feature's own `direction/` folder beside its strategy. One "Current design" link in the product wiki's `INDEX.md` always opens the latest agreed design.

## What you need

Nothing extra for research and layouts. The helper scripts use Python 3.10 or later, with nothing to install. Figma and Mobbin are separate: connect them yourself if you want editable Figma layers or Mobbin's examples. A Figma connection that can only read can't create layers.

## Known limits

- It brings back one finished Figma frame, so a flow with several screens takes more than one pass.
- Approving a design doesn't approve building it.

## Install

Copy this whole folder to one of these places, then start a new session:

- `~/.claude/skills/design-direction/` to use it in every project on your computer
- `<your-project>/.claude/skills/design-direction/` to share it with one project
- `<your-project>/.agents/skills/design-direction/` for Codex
