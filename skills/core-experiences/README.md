# Core Experiences

Work out what your whole product needs to be, before you design any of it. AI draws the main experiences from your strategy and roadmap, then talks them through with you until you can look at one page and say, "Yes, that's the product."

## Use it

1. Open a session in your product's project, ideally with a strategy and a roadmap in it.
2. Type `/core-experiences`, or say, "What do we need to build for this?"
3. It draws a first version and shows you the page.
4. Answer one question at a time. The page changes as you go.

In Codex, ask it to use the Core Experiences skill.

## What you get

One page, with:

- **Every experience,** from getting started to settings, in the order someone meets them.
- **Where each one begins and ends,** and the roadmap problem it helps with.
- **Simple black and white screens** under each one, with the words written out, so you can read your way through the product.
- **What changed since the first sketch,** if Product Foundations drew you one.
- **The one to three you want to be the best at,** in yellow.
- **A build order,** and the questions that are still open.

It stays high up. The words are a first guess, and nobody's deciding the layout or the look yet.

## Who does what

| AI | You |
| --- | --- |
| Draws the first version from your files | Say what's missing or wrong |
| Suggests what to join, split or move, with the case against | Choose |
| Recommends where to be the best | Decide |
| Redraws the page after each answer | Say when it's the product |

## What it saves

```text
docs/product-wiki/products/your-product/
├── core-experiences.md      The text file. Change this one
└── core-experiences.html    The page, made from it. Open it in a browser
```

The page is made by a small Python 3 script, with nothing to install. Without Python, you get a table in the chat.

## Works with

- **Product Foundations** ends with a first sketch of the product. This skill redraws it once you know more.
- **Product Outcomes** says which problems come first.
- **Inspiration Board** comes before it, and shows what great looks like. Without a board, it still works.
- **Story Mapping** works through one experience step by step, on its own page, linked from this one.
- **Design Direction** comes next, for the experience you'll design first. It reads where that one begins and ends.

See [a worked example](examples/to-do-app.md).

## Install

Copy this whole folder to one of these places, then start a new session:

- `~/.claude/skills/core-experiences/` to use it in every project on your computer
- `<your-project>/.claude/skills/core-experiences/` to share it with one project
- `<your-project>/.agents/skills/core-experiences/` for Codex
