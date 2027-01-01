# Story Mapping

Work through one part of your product before you design it. AI tells the story of one person using it, from start to end. You correct it, then you find what could go wrong, pick the moments that matter most and decide what's in the first version.

## Use it

1. Open a session in your product's project.
2. Type `/story-mapping` and name the experience:

   ```text
   /story-mapping The morning, from core-experiences.md
   ```

   Or just say, "Walk me through what happens when someone signs up."
3. Tell it what it got wrong in the story.
4. Answer one question at a time. The map changes as you go.

In Codex, ask it to use the Story Mapping skill.

It's most useful just before you design something with several steps. If there are only one or two, skip it.

## What you get

A story map on its own page. It reads from left to right, with the steps that matter most in yellow. Under each part of the story is what's in the first version, what happens when it goes wrong, and what can come later.

The first version is always whole. It gets someone all the way to the end, and every part of it works well. To make it smaller, you serve fewer people or situations.

## Who does what

| AI | You |
| --- | --- |
| Tells the story | Say what it got wrong |
| Brings what could go wrong, and what to do about it | Say what really would |
| Suggests the moments that matter most | Choose |
| Draws the line for the first version, with the case against | Decide |

The person in the story is made up. It isn't research.

## What it saves

```text
docs/product-wiki/products/your-product/features/the-experience/
├── story-map.md      The text file. Change this one
└── story-map.html    The page, made from it. Open it in a browser
```

The page is made by a small Python 3 script, with nothing to install. Without Python, you get a table in the chat.

## Works with

- **Core Experiences** maps the whole product. This works through one part of it, and the two pages link to each other.
- **Inspiration Board** collects examples for the steps in yellow.
- **Design Direction** designs to the map.

See [a worked example](examples/the-morning.md).

## Install

Copy this whole folder to one of these places, then start a new session:

- `~/.claude/skills/story-mapping/` to use it in every project on your computer
- `<your-project>/.claude/skills/story-mapping/` to share it with one project
- `<your-project>/.agents/skills/story-mapping/` for Codex
