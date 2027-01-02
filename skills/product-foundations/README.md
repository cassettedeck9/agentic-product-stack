# Product Foundations Skill — v2.9

One canonical, reusable **Product Foundations Skill** for discovering, researching, and refining durable product strategy. It preserves the V3 13-domain content standard and supports both new products and feature-level deltas.

**The workflow:** Assistant-led discovery → Optional agreed research → Synthesize a strategic draft → Owner review → Durable product/feature context. Research and downstream design/build planning are separate requests, not mandatory stages.

**For a new product:** Rough vision → One deep dive and a competitive review → Choose between three strategies → Your choice becomes page one. You can skip ahead to a draft at any point.

## What you get

A strategy file, `foundations.md`, and a start page, `INDEX.md`: one short page with the strategy and the rules in force, which every builder's AI reads first.

In `foundations.md`, page one is six answers: vision, customers, the problem, strategic choices, success and principles. Each one is a bet, marked proposed until you approve it. The detail behind them follows in the same file, in 13 sections that are all laid out the same way: in short, what we know, what we're betting, what it means for us and still open.

For a product, you also get a first sketch: the whole product in simple black and white screens, drawn from the strategy alone. It's there to react to, and nobody has approved it. Core Experiences redraws it once you have a roadmap. The page needs that skill installed too. Without it, you get a table in the chat.

## One source of truth, multiple hosts

The instructions live in [`SKILL.md`](SKILL.md). Everything in `adapters/` is a host-specific setup guide; **there is no second divergent discovery Skill**. The V3 content rubric is in [`references/product-foundations-framework-v3.md`](references/product-foundations-framework-v3.md). BillWise is a **fictional** quality illustration, not a real product.

### Which setup should I use?

**ChatGPT direct Skill upload (where eligible):** [adapters/chatgpt-direct.md](adapters/chatgpt-direct.md). Current OpenAI documentation lists eligible Business, Enterprise, Healthcare and Edu accounts, subject to access/controls. Availability isn't guaranteed for personal plans. Skill execution in **Live Voice** has not been confirmed in published docs.

**ChatGPT Project fallback for Voice:** [adapters/chatgpt-project.md](adapters/chatgpt-project.md). Use the Project instructions with the V3 reference attached and start a natural Voice conversation. This is the most predictable workaround if Skills cannot be accessed in Voice.

**Claude Code:** [adapters/claude-code.md](adapters/claude-code.md). Copy the entire `product-foundations` Skill folder to `.claude/skills/product-foundations/` and invoke `/product-foundations`. Use the same canonical Skill. If the docs are for your repository, store them separately at `docs/product-wiki/`.

For exact starter phrasing see [adapters/kickoff-prompts.md](adapters/kickoff-prompts.md).

## What is inside?

- `SKILL.md` — main methodology; three phases, all modes, quality/approval guardrails, wiki handoff.
- `references/product-foundations-framework-v3.md` — complete V3 framework: the six answers on page one, then 13 sections.
- `references/` — research playbook, quality gates, handoff paths, and how decisions and files stay in step.
- `scripts/check_start_page.py` — checks that the start page matches your decisions. Needs Python 3.
- `templates/` — new-product, feature, the start page, the three strategies, research brief/findings, and session checkpoint Markdown.
- `examples/` — full fictional BillWise V3 strategy and feature delta.
- `adapters/` — direct ChatGPT installation, ChatGPT Project fallback, Claude Code, and kickoff phrases.

## What to say

Start simply: **“Let's start Product Foundations. I have a new product idea.”** Or: **“Let's start Product Foundations for a feature. Here's the parent foundations.”**

The assistant drives coverage across the relevant V3 dimensions, asks one focused question at a time, contributes its own ideas, and drafts from the available context. Research happens only when agreed. During voice discovery, keep responses brief and batch authorized saves at substantial topic boundaries, explicit requests and wrap-up. Output preserves vision, strategy, context and reasoning; practical prototype/test plans and implementation artifacts are outside scope. The source of truth for real strategy is the actual Git repository, not this Skill package or a conversation.

## A product wiki in your repository

```text
docs/product-wiki/
├── INDEX.md                     the start page every builder's AI reads first
├── reference/product-foundations-framework-v3.md
└── products/
    └── <product>/
        ├── foundations.md
        ├── research/            strategies.md is the three you chose from
        ├── decisions.md
        ├── first-sketch.md      a guess at the whole product, and the page made from it
        └── features/<feature>/foundations.md
```

The Skill **does not** automatically upload Markdown into GitHub. Use Claude Code in the repo or another authorized integration to review and write files, update links, and commit/push with explicit or standing authorization, without repeatedly requesting permission already granted. Inherit parent context for feature documents without copying entire strategy sections.

## Good to know

- ChatGPT's upload and voice features vary by plan, and this skill hasn't been tested with them. Claude Code and Codex are the best places to use it.
- It doesn't publish to GitHub, contact customers or approve anything for you.

## Install

Copy this whole folder to one of these places, then start a new session:

- `~/.claude/skills/product-foundations/` to use it in every project on your computer
- `<your-project>/.claude/skills/product-foundations/` to share it with one project
- `<your-project>/.agents/skills/product-foundations/` for Codex

Version: **2.9** · 2027-01-01

Revision 2.9: draws a first sketch of the whole product from the strategy, so you can see it before you approve it.

Revision 2.7: treats every answer as a bet you approve. The labels for how strong the evidence is are gone. Each bet says why you believe it and what would change your mind.

Revision 2.8: every section has the same five parts in the same order, with shorter names. What you researched and what you're betting on are now apart. The old section names changed, but their numbers didn't.

Revision 2.6: writes a start page for every builder's AI, and keeps it in step with your decisions.

Revision 2.5: for a new product, sets a rough vision, researches the field and the rivals, then asks you to choose between three different strategies. The vision reaches about five years out, and the skill presses on what would be hard to copy.

Revision 2.4: asks early what you've tried and what you've decided against, and aims to offer a draft within about eight questions.

Revision 2.3: asks you to approve the strategy before design starts, asks how things get in and what the first open looks like, and keeps your files in step when a decision changes.

Revision 2.2: every strategy opens with six marked answers on one page, in place of the earlier brief. The 13 sections are unchanged, apart from “why us”, which moved into Section 7.

Official documentation: https://help.openai.com/en/articles/20001066-skills-in-chatgpt · https://help.openai.com/en/articles/20001274-chatgpt-voice · https://code.claude.com/docs/en/skills
