# Domain Deep Dive

Learn a space well enough to be different in it. AI starts with the domains you already know matter, suggests ones you might not think of, and brings back the few findings that should change how you discover, design or build. You decide what applies.

## Start one

1. Open a session in your product's project.
2. Type `/domain-deep-dive`, then say what you're building and any domains you have in mind:

   ```text
   /domain-deep-dive We're building a to-do app. I want to look at habits and why people feel so busy. What else should we look at?
   ```

   Or just say it: "What should we know about this space before we pick a direction?"
3. It suggests more domains, says which it would do first, and asks which to include.

In Codex, ask it to use the Domain Deep Dive skill.

| To | Say |
| --- | --- |
| Get ideas you wouldn't have had | "What should we look into that we haven't thought of?" |
| Research one | "Do a deep dive on why people avoid their own lists." |
| Decide what applies | "Go through the findings with me." |
| Look again | "Is this dive still true?" |

## Who does what

| AI | You |
| --- | --- |
| Suggests domains, from new research, other approaches, authors, books and neighboring fields | Name the ones you know, and pick which to include |
| Researches one theme at a time, for and against | Say what you know that it can't |
| Keeps three to five findings, each with its source | Decide what applies, and why |
| Has a separate AI check the sources | |

## What it saves

Beside your product's foundations:

```text
docs/product-wiki/products/your-product/research/
├── domain.md            What applies to you, on one page
└── domain/
    └── <theme>.md       One page per dive
```

## Works with

- **Product Foundations** and **Design Direction** read `domain.md` on their own.
- **Product Outcomes** reads everything in `research/`.

It doesn't profile competitors, and it doesn't check one screen against general psychology. It covers what's particular to your field.

## What you need

An app that can search the web and open pages. A `foundations.md` from [Product Foundations](../product-foundations/README.md) helps, but a few sentences will do. Many papers only show their abstract, and the dive says when that's all it read.

## Install

Copy this whole folder to one of these places, then start a new session:

- `~/.claude/skills/domain-deep-dive/` to use it in every project on your computer
- `<your-project>/.claude/skills/domain-deep-dive/` to share it with one project
- `<your-project>/.agents/skills/domain-deep-dive/` for Codex
