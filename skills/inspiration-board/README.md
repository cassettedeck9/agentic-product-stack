# Inspiration Board

A library of great design for your product, and a small board of examples for each piece of work. AI finds, crops and tags the pictures. You star what you love. When it designs a new screen, it starts with its own idea, then uses the few examples that fit to sharpen it. It names the source behind every choice.

- **Patterns** are real screens that solve the same problem. They help with layout, flow and wording.
- **Sparks** are posters, objects, charts and unusual screens. Each one teaches an idea you can try.

## Build a library

1. Open a session in the project you're designing for.
2. Say what it's for:

   ```text
   /inspiration-board Build an inspiration library for our product.
   ```

3. It reads your strategy, gathers and crops pictures from public pages, and makes a page you can browse.
4. Star what you love, tap "Copy my picks", and paste the list back.

Already saving screenshots? Send them all at once. You don't need to sort or explain them.

## Start a board

1. Open a session in the project you're designing for.
2. Type `/inspiration-board`, then say what it's for:

   ```text
   /inspiration-board Start a board for finishing sign-up.
   ```

   Or just say it: "Start an inspiration board for finishing sign-up."
3. It asks what you already love and why, one question at a time.

In Codex, ask it to use the Inspiration Board skill.

| To | Say |
| --- | --- |
| Save something | "Save this boarding pass. It works because what you need next is the biggest thing on it." |
| Find more | "Find more examples for finishing sign-up." |
| Use it | "What on the board fits this screen?" |
| Tidy it | "Clean up the board." |

You can send a screenshot, a link or a sentence.

## Who does what

| AI | You |
| --- | --- |
| Finds, crops and tags pictures for the library | Star what you love |
| Says what makes each one great | Correct it when it's wrong |
| Suggests more from three places: your industry, the same feature in other products, and anywhere else | Pick what stays |
| Suggests five to eight for a screen, or two or three for each key moment in a flow, with a job for each | Say yes, or swap some |
| Suggests what to merge or cut | Say yes or no |

## What it saves

One library for the product, and a board for each body of work, in your project's `inspiration/` folder:

```text
inspiration/
├── library/
│   ├── library.jsonl      One line per picture
│   ├── index.html         The page you browse and star
│   └── img/               The pictures
└── finishing-sign-up/
    ├── board.md            One line per example
    ├── boarding-pass.md    One example: what makes it great, why it works, when not to use it
    └── boarding-pass.png   Its picture, if there is one
```

Other companies' screenshots belong in a private repo. Never publish them.

## Works with

**Competitive Review** gives it a head start. It saves your rivals' best screens to the library, so this skill can look mostly beyond them. You still pick what goes on a board.

These look for a board on their own:

- **Design Remix** starts its inventory with the screens on your board.
- **Design Direction** names a real example behind each layout.
- **Score to Beat** shows its judge what a 9 looks like.

## What you need

Python 3, to make the library page. Looking at many pictures at once and cropping them also uses Pillow, a common Python picture tool. It asks before installing that. It uses Mobbin or another library only if you've already connected it. Without one, it works from public pages and what you send.

## Install

Copy this whole folder to one of these places, then start a new session:

- `~/.claude/skills/inspiration-board/` to use it in every project on your computer
- `<your-project>/.claude/skills/inspiration-board/` to share it with one project
- `<your-project>/.agents/skills/inspiration-board/` for Codex
