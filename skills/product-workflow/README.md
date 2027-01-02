# Product Workflow

Start here if you want the whole path. It takes an idea from a first thought to a design that's ready to build, in seven steps. It shows you the whole path first, tells you which step you're on, runs the right skill for it, and hands over to the next.

## Start it

1. Open a session in your project's folder, even if it's empty.
2. Type `/product-workflow`, and say your idea in a sentence:

   ```text
   /product-workflow I have an idea for a to-do app that tells you what to do first.
   ```

   Or just say it: "Take my idea through the full product workflow."

In Codex, ask it to use the Product Workflow skill.

| To | Say |
| --- | --- |
| Start with an idea | "I have an idea for..." |
| Start with what you have | "We already have a strategy. Take it from here." |
| Pick it up again | "Where were we?" |
| Skip a step | "Skip this one." |
| Go back | "I want to change the strategy." |

## The seven steps

| Step | Skill | You end up with |
| --- | --- | --- |
| 1 | [Product Foundations](../product-foundations/README.md) | A rough vision |
| 2 | [Competitive Review](../competitive-review/README.md) | What's out there, **a strategy you approve**, and a first sketch of the product |
| 3 | [Product Outcomes](../product-outcomes/README.md) | A roadmap of problems to solve |
| 4 | [Inspiration Board](../inspiration-board/README.md) | Examples of what great looks like, for the problems that come first |
| 5 | [Core Experiences](../core-experiences/README.md) | The whole product on one page, and what to design first |
| 6 | [Design Direction](../design-direction/README.md) | **A design you approve** |
| 7 | [Design-to-Build Handoff](../design-to-build-handoff/README.md) | Everything an engineer or AI needs to build it |

Each step is a skill you can also use on its own.

The other seven are detours. It offers one when something in your project says it would help, and you can say no: [Domain Deep Dive](../domain-deep-dive/README.md), [Product Narrative](../product-narrative/README.md), [Story Mapping](../story-mapping/README.md), [Design Remix](../design-remix/README.md), [Behavioral Psychology](../behavioral-psychology/README.md), [Synthetic Users](../synthetic-users/README.md) and [Score to Beat](../score-to-beat/README.md).

## What it saves

Each skill saves its own files. This one adds `workflow.md`, beside your `foundations.md`, with the step you're on and what you've decided so far. You can stop, start a fresh chat another day, and pick up at the same step.

## Where it stops

At a design that's ready to build. It doesn't write code.

## Install

It runs the other skills, so install them all. Copy the whole `skills/` set, not only this folder, to one of these places, then start a new session:

- `~/.claude/skills/` to use them in every project on your computer
- `<your-project>/.claude/skills/` to share them with one project
- `<your-project>/.agents/skills/` for Codex
