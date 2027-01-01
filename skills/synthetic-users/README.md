# Synthetic Users

Three to five made-up people who stay with your product from the first idea to the working build. They show you where someone could get stuck, and what to ask real customers. They get more accurate as you learn from real ones.

They aren't customers, and every file says so.

## Start

1. Open a session in your product's project.
2. Type `/synthetic-users`, then say what you need:

   ```text
   /synthetic-users Build the users for our product.
   ```

   Or just say it: "Will people get this?"
3. It reads your foundations, asks a few questions one at a time, and suggests who should be in the group.

In Codex, ask it to use the Synthetic Users skill.

| To | Say |
| --- | --- |
| Build the group | "Build synthetic users from our foundations." |
| Try the working product | "Send them through sign-up." |
| Get a gut check on a design | "What would they trip on in this prototype?" |
| Prepare for interviews | "What should we ask our customers?" |
| Update them | "Here are notes from three interviews. Who changes?" |

## Who does what

| AI | You |
| --- | --- |
| Suggests people who'd act differently | Decide who stays, and correct what's off |
| Says where a line came from, if it came from somewhere real | Share what you know about real customers |
| Checks each one against something real | Say what's known, if anything is |
| Uses the product as each of them, and repeats each problem | Decide what to fix |
| Suggests questions | Ask real customers |

## Who they are, and the day they're having

Each person stays the same. Every run adds a situation: an expert, in a hurry, never done this, doesn't trust you, using one hand, or can't see the screen.

## How far to trust them

| Used on | Trust it as |
| --- | --- |
| The working product | A list of problems you can repeat for yourself |
| A sketch or prototype | A gut check |
| An idea | Practice for real interviews |

Only something real changes who they are. A synthetic run never does.

## What it saves

```text
docs/product-wiki/products/your-product/research/synthetic-users/
├── users.md       Everyone, one line each
├── maya.md        One short file per person, with a change log
└── runs/          What happened each time, with pictures
```

## Works with

These look for the users on their own:

- **Design Direction** walks its chosen layout through as each of them.
- **Product Foundations** uses them to choose what to research.

## What you need

A few sentences about who the product is for. A `foundations.md` from [Product Foundations](../product-foundations/README.md) is better, and real feedback is better still. To use the working product, the AI needs a browser it can control. Without one, give it screenshots.

## Install

Copy this whole folder to one of these places, then start a new session:

- `~/.claude/skills/synthetic-users/` to use it in every project on your computer
- `<your-project>/.claude/skills/synthetic-users/` to share it with one project
- `<your-project>/.agents/skills/synthetic-users/` for Codex
