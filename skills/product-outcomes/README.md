# Product Outcomes

A durable roadmap of the problems to solve and the outcomes you aim to drive. It's a strategic point of view, so features stay out of it. AI recommends an order and defends it, and you decide.

## Start a roadmap

1. Open a session in your product's project.
2. Type `/product-outcomes`, then say what it's for:

   ```text
   /product-outcomes Create a roadmap from our foundations.
   ```

   Or just say it: "What problems should we focus on first?"
3. It reads your strategy, does its own research, and comes back with a recommended order and one question.

In Codex, ask it to use the Product Outcomes skill.

| To | Say |
| --- | --- |
| Start from strategy | "Create a roadmap from our foundations." |
| Start from a feature list | "Here's our backlog. What problems are behind it?" |
| Sharpen a problem | "What's the villain here, and how does it show up for them?" |
| Challenge it | "Why isn't trust first?" |
| Update it | "We learned something new. Does the order change?" |
| Change your mind | "Actually, let's not do that anymore." It offers to fix every file that says the old thing |

## Who does what

| AI | You |
| --- | --- |
| Names the problems, and the outcome for each | Say what's missing or wrong |
| Defines each one: the villain, when it takes hold, what it costs, how it feels and what people should be able to expect | Correct what doesn't sound like your customers |
| Researches what could change the order | Share what only you know |
| Recommends an order, with the best case against it | Decide what comes first, and what waits |
| Records what moved, and why | Approve it |

## What now, next and later mean

They show where you put your attention, not what ships when. A problem can stay in "now" through many different solutions. It moves when its outcome improves, the strategy changes or you learn something new.

## What it saves

The roadmap, beside your foundations. When you make or change a decision, it goes in `decisions.md` too:

```text
docs/product-wiki/products/your-product/
├── foundations.md
├── roadmap.md      The order and why, then each problem defined, with its outcome
└── decisions.md    What's decided, what it replaced, and any files left to update
```

## What you need

Your strategy. A `foundations.md` from [Product Foundations](../product-foundations/README.md) is best, but a few sentences will do. You don't need customer data. If you have feedback, paste it in, and it will use it.

It doesn't connect to product analytics or feedback tools yet.

## Install

Copy this whole folder to one of these places, then start a new session:

- `~/.claude/skills/product-outcomes/` to use it in every project on your computer
- `<your-project>/.claude/skills/product-outcomes/` to share it with one project
- `<your-project>/.agents/skills/product-outcomes/` for Codex
