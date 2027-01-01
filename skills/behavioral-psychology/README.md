# Behavioral Psychology

Design for how people really act. It works out what's stopping people, picks up to three known effects that help, and turns each into a yes-or-no check. You decide where helpful turns pushy.

## Use it

1. Open a session in your product's project.
2. Type `/behavioral-psychology`, then show it what you're working on:

   ```text
   /behavioral-psychology People open our upgrade page and leave. Here's a screenshot.
   ```

   Or just say it: "Why don't people finish setting this up?"
3. It tells you what it thinks is stopping people, shows you the checks, and asks where to draw the line. Then it suggests changes, and updates the picture of your design to match, or tells you it's out of date.

In Codex, ask it to use the Behavioral Psychology skill.

| To | Say |
| --- | --- |
| Audit a product | "Go through our app and tell me what could be better." |
| Fix a step | "People leave on this screen. Why?" |
| Bring people back | "Why would anyone open this again tomorrow?" |
| Check a design | "Is any of this pushy?" |
| Understand something you love | "Why does this work so well?" |

## Two ways to use it

- **Work on one thing.** Bring a question or a design. It helps in discovery, when you're working out what stops people, in design, when you need something to design to, and in development, when you want to check what was built.
- **Audit what exists.** Point it at a live product or website. It goes through the real flows and brings back up to three opportunities at each level, plus anything that's already too pushy. You pick one to work on.

  ```text
  /behavioral-psychology Audit our app. Go through sign-up, a normal day and upgrading.
  ```

An audit only comments on what it opened, and says what it couldn't reach. It won't create accounts, buy or send anything without your yes.

## Three levels

The same idea does a different job at each one. It works out the level from what you show it, and asks if it can't tell.

| Level | Ask it | You get |
| --- | --- | --- |
| **Product** | "What would make this a habit?" | Principles to weigh against your strategy |
| **Feature** | "Why do people try this once and stop?" | Checks the whole feature has to pass |
| **One step** | "Why do people leave on this screen?" | Checks for that screen, and the words to change |

A line you draw for the product holds for everything inside it.

## Who does what

| AI | You |
| --- | --- |
| Suggests what's stopping people | Say if that's right |
| Picks the effects, with a source for each | Question any of them |
| Turns each into a check | Decide where helpful turns pushy |
| Suggests changes, with the words to use | Pick what to build |

## What it won't do

It won't deceive people, even if you ask. That covers fake reviews, made-up progress, false deadlines, hidden costs and making it hard to leave. It offers the honest version instead. How pushy to be beyond that is up to you.

## What it knows

[54 effects](references/effects.md), each with how to use it at the levels where it fits, when it becomes a trick, and a link to the research. Each one says how strong the evidence is, because some famous ones haven't held up well.

It covers patterns that apply to any product. For what's particular to one field, such as how people feel about money, research that field first. The skill reads `research/domain.md` if you have one.

## What it saves

It saves what you decide at the level it's about:

```text
docs/product-wiki/products/your-product/
├── behavior-audit.md           An audit: the best opportunities at each level
├── behavior.md                 The whole product: principles, and the lines you drew
└── features/your-feature/
    └── behavior.md             A feature and its steps: what's stopping people, and the checks
```

## Works with

- **Design Direction** reads the checks before it explores designs.
- **Score to Beat** can add them to its list of what great looks like.
- **Inspiration Board** keeps the examples. This skill can suggest why one works.

## Install

Copy this whole folder to one of these places, then start a new session:

- `~/.claude/skills/behavioral-psychology/` to use it in every project on your computer
- `<your-project>/.claude/skills/behavioral-psychology/` to share it with one project
- `<your-project>/.agents/skills/behavioral-psychology/` for Codex
